"""Path-clustered statistics for the reversible angular jump process.

One row of the output is an observable at one radius, angular mesh and clock.
``physical`` compares deterministic times t=u/S. ``early_profile`` refers to
the specified microscopic observation, whose physical time can depend on the
mesh. A suffix ``_minus_m8`` always means the displayed mesh minus mesh 8,
using the shared independent path IDs. Static angle moments in nonlinear
readouts are deleted together with all measurements having the same path ID.
The harmonic variance and fourth moment use the fixed, paired FK controls
``fk2 + harmonic2 - hard2`` and ``fk4 + harmonic4 - hard4`` before forming
the Hermite polynomial. Direct conditional-angle estimates remain in the table.
All standard errors condition on the supplied spatial source calibration.
"""

import argparse
from array import array
from collections import defaultdict
import csv
from dataclasses import dataclass, field
from functools import lru_cache
import gzip
from itertools import combinations
import math
import os
from pathlib import Path
import tempfile


OUT = Path(__file__).resolve().parents[1] / "output"
PREFIX = "rotor-trajectory-probe"
COLUMNS = ("R", "m", "comparison", "u", "metric", "estimate", "se", "paths")
STATIC = ("S", "hard2", "hard4", "harmonic2", "harmonic4", "g2", "g2sq", "g32", "g33",
          "lead2", "lead4", "jump4", "mid_jump4", "fk2", "fk4")
EARLY = ("t", "w2", "w4", "b", "b2", "w2b")
RAW = ("u", "t", "Z0", "Z", "Y0", "Y", "A", "B2", "B3", "B4", "Q2", "Q32", "Q33",
       "L2", "L4", "J4", "J6", "mid4", "Az2", "Ito3", "Jz2", "G0")


@dataclass
class Sample:
    names: tuple
    rows: dict = field(default_factory=dict)

    def add(self, path_id, values):
        if path_id in self.rows:
            raise ValueError(f"duplicate path {path_id} at one mesh and time")
        if tuple(values) != self.names:
            raise ValueError("inconsistent moment columns within one sample")
        if not all(math.isfinite(x) for x in values.values()):
            raise ValueError(f"nonfinite moment for path {path_id}")
        self.rows[path_id] = array("d", values.values())


def static_features(x):
    v_rb = x["fk2"] + (x["harmonic2"]-x["hard2"])
    four_rb = x["fk4"] + (x["harmonic4"]-x["hard4"])
    return {**x, "g2_path_squared": x["g2"]**2, "fk2_path_squared": x["fk2"]**2,
            "harmonic2_path_squared": x["harmonic2"]**2,
            "harmonic4_g2": x["harmonic4"]*x["g2"], "harmonic2_g2": x["harmonic2"]*x["g2"],
            "v_rb": v_rb, "four_rb": four_rb, "v_rb_path_squared": v_rb**2}


def early_features(x):
    return {**x, "w2_path_squared": x["w2"]**2, "b_path_squared": x["b"]**2}


def physical_features(x):
    z0, z, y0, y = x["Z0"], x["Z"], x["Y0"], x["Y"]
    a, t = x["A"], x["t"]
    d = z-z0
    n = x.get("N", d+a)
    n2, b = n*n, x["B2"]
    continuous_fourth = n2*n2 - 6*n2*b + 3*b*b
    jump_fourth = 4*n*x["B3"] + x["B4"]
    # The residual in the cubic restoring-force prediction is
    # 3*(p + v*d - E[Gamma(Z)]*t*z0). Store coefficients before estimating v.
    p, tz0 = x["Az2"]-z0*z0*n, t*z0
    return {
        "t": t, "d": d, "n": n, "a": a, "d2": d*d, "n2": n2, "a2": a*a,
        "na": n*a, "ad": a*d, "n4": n2*n2, "b": b, "b_sq": b*b,
        "fourth_cont": continuous_fourth, "fourth_jump": jump_fourth,
        "fourth_residual": continuous_fourth-jump_fourth, "four_nb3": 4*n*x["B3"],
        "b4": x["B4"], "decomp_r2": (d-(n-a))**2,
        "second_closure": n2+a*a-2*n*a-d*d,
        "ito_r2": (z**3-z0**3-3*x["Jz2"]-x["Ito3"])**2,
        "zz": z0*z, "yy": y0*y, "yz_d2": (y-y0)**2,
        "z3z": z0**3*z, "sym_z3z": z0*z*(z0*z0+z*z)/2,
        "z0n": z0*n, "z03n": z0**3*n,
        "Q2": x["Q2"], "Q32": x["Q32"], "Q33": x["Q33"],
        "L2": x["L2"], "L4": x["L4"], "J4": x["J4"], "J6": x["J6"], "mid4": x["mid4"],
        "g0": x["G0"], "g0_sq": x["G0"]**2,
        "p_sq": p*p, "tz0_sq": tz0*tz0, "pd": p*d, "ptz0": p*tz0, "dtz0": d*tz0,
        "z0p": z0*p, "z0d": z0*d, "tz02": t*z0*z0,
    }


def read_samples(filename, kind):
    filename = Path(filename)
    required, feature = {"static": (STATIC, static_features), "early_profile": (EARLY, early_features),
                         "physical": (RAW, physical_features)}[kind]
    samples = {}
    opener = gzip.open if filename.suffix == ".gz" else open
    with opener(filename, "rt", newline="") as stream:
        reader = csv.DictReader(stream)
        missing = set(("R", "m", "path", *required)) - set(reader.fieldnames or ())
        if missing:
            raise ValueError(f"{filename.name} lacks {', '.join(sorted(missing))}")
        optional = {"static": ("jump6",), "early_profile": (), "physical": ("N",)}[kind]
        keys = (*required, *(k for k in optional if k in reader.fieldnames))
        for row in reader:
            radius, mesh, path_id = (int(row[k]) for k in ("R", "m", "path"))
            values = {k: float(row[k]) for k in keys}
            clock = (row.get("clock") or "physical") if kind == "physical" else kind
            u = values.get("u")
            if u is not None and (not math.isfinite(u) or u < 0):
                raise ValueError(f"invalid clock for path {path_id}")
            key = radius, mesh, clock, u
            moments = feature(values)
            if kind == "static":
                moments["mesh_size"] = float(mesh)
            if key not in samples:
                samples[key] = Sample(tuple(moments))
            samples[key].add(path_id, moments)
    return samples


def ratio(a, b):
    return a/b if b > 0 else math.nan


def root(x):
    return math.sqrt(max(0., x)) if math.isfinite(x) else math.nan


def independent_square(mean, mean_path_square, count):
    """Two factors from distinct independent paths, including spatial-average inputs."""
    return mean*mean - (mean_path_square-mean*mean)/(count-1) if count > 1 else math.nan


def cubic_quantities(v, bracket, cross, third, lead2, lead4, jump4, mid4, jump6=None, *, v_squared=None):
    v2 = v*v if v_squared is None else v_squared
    exact = third - 6*v*cross + 9*v2*bracket
    leading = 9*(lead4-2*v*lead2+v2*bracket)
    scale = 9*v2*bracket
    out = {
        "cubic_bracket": exact, "cubic_derivative_bracket": leading,
        "cubic_jump_difference": exact-leading,
        "cubic_bracket_binder": 2-ratio(exact, scale),
        "cubic_derivative_binder": 2-ratio(leading, scale),
        "cubic_jump_scaled": ratio(exact-leading, scale),
    }
    if jump6 is not None:
        midpoint = 3*v*jump4 - 12*mid4 - jump6/2
        out.update(cubic_midpoint_jump=midpoint, cubic_jump_reversal_gap=exact-leading-midpoint)
    return out


@lru_cache(maxsize=None)
def deletion_coefficients(mesh):
    angle = math.pi/mesh
    sine, cosine = math.sin(angle), math.cos(angle)
    alpha = mesh*sine/2
    eigenvalue = 4*mesh**2*sine**2
    # Uniform directed edges on the half-offset circle, with both directions.
    if mesh >= 8 and mesh % 2 == 0:
        g4 = 12*mesh**2*alpha**4*sine**4
        g6 = 40*mesh**2*alpha**6*sine**6
        g4mid = 2*mesh**2*alpha**6*sine**4*cosine**2
        var_x2, cov_x4_x2 = alpha**4/8, alpha**6/8
    else:
        if mesh < 4 or mesh % 2:
            raise ValueError("deletion reconstruction needs an even angular mesh of at least four sites")
        x = [alpha*math.sin((2*j+1)*angle) for j in range(mesh)]
        edges = [(y, x[(j+d) % mesh]) for j, y in enumerate(x) for d in (-1, 1)]
        g4 = mesh*math.fsum((z-y)**4 for y, z in edges)
        g6 = mesh*math.fsum((z-y)**6 for y, z in edges)
        g4mid = mesh*math.fsum((z-y)**4*((z+y)/2)**2 for y, z in edges)
        m2, m4, m6 = (math.fsum(y**p for y in x)/mesh for p in (2, 4, 6))
        var_x2, cov_x4_x2 = m4-m2*m2, m6-m4*m2
    return g4, g6, g4mid, var_x2, cov_x4_x2, 2*eigenvalue*math.cos(2*angle)


def deletion_phase(s, v, v_sq):
    g4, g6, g4mid, var_x2, cov_x4_x2, factor = deletion_coefficients(round(s["mesh_size"]))
    b4, b6 = s["jump4"]/g4, s["jump6"]/g6
    u4 = (s["mid_jump4"]-g4mid*b6)/g4
    return ratio(factor*((6*u4-2*v*b4)*var_x2+b6*cov_x4_x2), v_sq*s["g2"])


def static_metrics(s):
    v, fourth, hard, g = s["v_rb"], s["four_rb"], s["fk2"], s["g2"]
    n = s["count"]
    hard_sq = independent_square(hard, s["fk2_path_squared"], n)
    v_sq = independent_square(v, s["v_rb_path_squared"], n)
    hard_deficit = 3*hard_sq-s["fk4"]
    harmonic_deficit = 3*v_sq-fourth
    gamma_var = s["g2sq"]-independent_square(g, s["g2_path_squared"], n)
    direct_v, direct_fourth = s["harmonic2"], s["harmonic4"]
    direct_sq = independent_square(direct_v, s["harmonic2_path_squared"], n)
    direct_binder = 3-ratio(direct_fourth, direct_sq)
    binder = 3-ratio(fourth, v_sq)
    out = {
        "source_square_sum": s["S"], "hard_variance": hard, "hard_fourth": s["fk4"],
        "hard_binder": 3-ratio(s["fk4"], hard_sq), "hard_deficit": hard_deficit,
        "harmonic_variance": v, "harmonic_variance_square": v_sq, "harmonic_fourth": fourth,
        "harmonic_binder": binder, "harmonic_deficit": harmonic_deficit,
        "harmonic_variance_direct": direct_v, "harmonic_fourth_direct": direct_fourth,
        "harmonic_binder_direct": direct_binder,
        "harmonic_deficit_direct": 3*direct_sq-direct_fourth,
        "variance_direct_minus_rb": direct_v-v, "fourth_direct_minus_rb": direct_fourth-fourth,
        "binder_direct_minus_rb": direct_binder-binder,
        "hard_deficit_over_harmonic_variance_sq": ratio(hard_deficit, v_sq),
        "spin_minus_fk_second": s["hard2"]-hard, "spin_minus_fk_fourth": s["hard4"]-s["fk4"],
        "mean_bracket_rate": g, "bracket_per_u": ratio(g, s["S"]),
        "bracket_rate_variance": gamma_var, "bracket_rate_cv": ratio(root(gamma_var), g),
    }
    out.update(cubic_quantities(v, g, s["g32"], s["g33"], s["lead2"], s["lead4"],
                                s["jump4"], s["mid_jump4"], s.get("jump6"), v_squared=v_sq))
    out["cubic_minus_harmonic_binder"] = out["cubic_bracket_binder"]-out["harmonic_binder"]
    out["cubic_minus_hard_target"] = out["cubic_bracket_binder"]-out["hard_deficit_over_harmonic_variance_sq"]
    # In the fixed-q conditional covariance the v² term cancels. The residual
    # sign contribution retains the fixed FK control in the full Binder target.
    within_phase = (s["lead4"]-s["harmonic4_g2"])-2*v*(s["lead2"]-s["harmonic2_g2"])
    out["cubic_clock_total_shift"] = out["cubic_derivative_binder"]-out["harmonic_binder"]
    out["cubic_clock_phase_shift"] = -ratio(within_phase, v_sq*g)
    out["cubic_clock_sign_shift"] = out["cubic_clock_total_shift"]-out["cubic_clock_phase_shift"]
    out["cubic_shift_closure"] = (out["cubic_minus_harmonic_binder"]-out["cubic_clock_phase_shift"]
                                  -out["cubic_clock_sign_shift"]+out["cubic_jump_scaled"])
    if "jump6" in s and "mesh_size" in s:
        out["cubic_clock_phase_from_deletions"] = deletion_phase(s, v, v_sq)
        out["cubic_clock_phase_deletion_gap"] = out["cubic_clock_phase_shift"]-out["cubic_clock_phase_from_deletions"]
    return out


def early_metrics(e):
    w2_sq = independent_square(e["w2"], e["w2_path_squared"], e["count"])
    b_sq = independent_square(e["b"], e["b_path_squared"], e["count"])
    kappa = e["w4"]-3*w2_sq
    var_b = e["b2"]-b_sq
    missing_jump = kappa-3*var_b
    return {
        "physical_time": e["t"], "winding_second": e["w2"], "winding_fourth": e["w4"],
        "winding_kappa4": kappa, "mean_bracket": e["b"], "bracket_variance": var_b,
        "three_bracket_variance": 3*var_b, "winding_jump_fourth": e["b"],
        "winding_continuous_gap": missing_jump, "winding_corrected_gap": missing_jump-e["b"],
        "winding_isometry_gap": e["w2"]-e["b"], "winding_reversal_gap": e["w2b"]-e["b2"],
        "winding_exponential_residual": e["w4"]-6*e["w2b"]+3*e["b2"]-e["b"],
    }


def physical_metrics(s, r, stationary=True):
    v, g = s["v_rb"], s["g2"]
    v_sq = independent_square(v, s["v_rb_path_squared"], s["count"])
    n = r["count"]
    b, d2, a2, n2 = r["b"], r["d2"], r["a2"], r["n2"]
    var_b = r["b_sq"]-independent_square(b, r["b_sq"], n)
    var_g0 = r["g0_sq"]-independent_square(r["g0"], r["g0_sq"], n)
    out = {
        "physical_time": r["t"], "delta_mean": r["d"], "martingale_mean": r["n"], "restoring_mean": r["a"],
        "delta_second": d2, "martingale_second": n2, "restoring_second": a2, "martingale_restoring": r["na"],
        "martingale_restoring_corr": ratio(r["na"], root(n2*a2)),
        "cancellation_fraction": 1-ratio(d2, b), "restoring_bracket_fraction": ratio(a2, b),
        "path_closure_rms": root(r["decomp_r2"]), "second_moment_closure": r["second_closure"],
        "martingale_isometry_gap": n2-b, "mean_bracket": b, "bracket_cv": ratio(root(var_b), b),
        "initial_bracket_rate_cv": ratio(root(var_g0), r["g0"]),
        "realized_bracket": r["Q2"], "realized_minus_predictable": r["Q2"]-b,
        "martingale_fourth": r["n4"], "martingale_excess": ratio(r["n4"], n2*n2)-3,
        "fourth_continuous_gap": r["fourth_cont"], "fourth_jump_4NB3": r["four_nb3"],
        "fourth_jump_B4": r["b4"], "fourth_jump_total": r["fourth_jump"],
        "fourth_corrected_gap": r["fourth_residual"], "fourth_corrected_scaled": ratio(r["fourth_residual"], b*b),
        "initial_martingale_cov": r["z0n"], "initial_cubic_martingale_cov": r["z03n"]-3*v*r["z0n"],
        "hard_increment_second": r["yz_d2"], "hard_lag_cov": r["yy"], "harmonic_lag_cov": r["zz"],
        "hard_lag_corr": ratio(r["yy"], s["fk2"]), "harmonic_lag_corr": ratio(r["zz"], v),
        "cubic_lag_forward": r["z3z"]-3*v*r["zz"], "cubic_jump_chain_rule_rms": root(r["ito_r2"]),
    }
    # Global sign reversal fixes the three means at zero. The raw second
    # moments above use that symmetry; these estimates also center the sample.
    if n > 1:
        factor = n/(n-1)
        var_n = factor*(n2-r["n"]**2)
        var_a = factor*(a2-r["a"]**2)
        cov_na = factor*(r["na"]-r["n"]*r["a"])
        out.update(martingale_variance=var_n, restoring_variance=var_a,
                   martingale_restoring_cov=cov_na,
                   martingale_restoring_corr_centered=ratio(cov_na, root(var_n*var_a)))
    else:
        out.update(martingale_variance=math.nan, restoring_variance=math.nan,
                   martingale_restoring_cov=math.nan, martingale_restoring_corr_centered=math.nan)
    out.update(cubic_quantities(v, r["Q2"], r["Q32"], r["Q33"], r["L2"], r["L4"],
                                r["J4"], r["mid4"], r["J6"], v_squared=v_sq))
    if stationary:
        static = static_metrics(s)
        out["reversible_NA_minus_A2"] = r["na"]-a2
        out["restoring_minus_increment_fraction"] = ratio(a2+d2-b, b)
        out["restoring_increment_cov"] = r["ad"]
        out["bracket_stationarity_gap"] = b-r["t"]*g
        out["harmonic_lag_energy_gap"] = d2-2*(v-r["zz"])
        out["cubic_lag_reversible"] = r["sym_z3z"]-3*v*r["zz"]
        out["cubic_minus_static_bracket"] = out["cubic_bracket_binder"]-static["cubic_bracket_binder"]
        out["cubic_minus_harmonic_binder"] = out["cubic_bracket_binder"]-static["harmonic_binder"]
        out["cubic_clock_total_shift"] = out["cubic_derivative_binder"]-static["harmonic_binder"]
        out["cubic_minus_hard_target"] = out["cubic_bracket_binder"]-static["hard_deficit_over_harmonic_variance_sq"]
        gap2 = (r["p_sq"]+v_sq*d2+g*g*r["tz0_sq"] + 2*v*r["pd"]
                - 2*g*r["ptz0"] - 2*v*g*r["dtz0"])
        out["cubic_restoring_gap_rms"] = 3*root(gap2)
        out["cubic_restoring_gap_on_initial"] = 3*ratio(r["z0p"]+v*r["z0d"]-g*r["tz02"], v)
    else:
        # At a random bracket stopping time time-reversal averaging and the
        # deterministic-time midpoint identity have no stationarity guarantee.
        out.pop("cubic_jump_reversal_gap")
    return out


@dataclass
class View:
    sample: Sample
    ids: set

    def means(self, group_of, groups):
        """Full means followed by means omitting each common deletion group."""
        width = len(self.sample.names)
        sums = [[0.]*width for _ in range(groups)]
        counts = [0]*groups
        for path_id in sorted(self.ids):
            group = group_of[path_id]
            counts[group] += 1
            total = sums[group]
            for j, value in enumerate(self.sample.rows[path_id]):
                total[j] += value
        all_sums = tuple(map(math.fsum, zip(*sums, strict=True)))
        n = len(self.ids)

        def as_means(values, size):
            result = {k: v/size for k, v in zip(self.sample.names, values, strict=True)}
            result["count"] = size
            return result

        result = [as_means(all_sums, n)]
        if groups > 1:
            for batch, count in zip(sums, counts, strict=True):
                result.append(as_means((x-y for x, y in zip(all_sums, batch, strict=True)), n-count))
        return result


def deletion_groups(views):
    # Stratify by membership so a small late window or a partly shared static
    # reference is represented across the deletions. One ID always has one group.
    membership = defaultdict(int)
    for j, view in enumerate(views):
        for path_id in view.ids:
            membership[path_id] |= 1 << j
    strata = defaultdict(list)
    for path_id, signature in membership.items():
        strata[signature].append(path_id)
    limit = min(32, min(len(v.ids) for v in views))
    groups = next((n for n in range(limit, 7, -1)
                   if all(len(ids) % n == 0 for ids in strata.values())), limit)
    labels = {}
    offset = 0
    for signature in sorted(strata):
        ids = sorted(strata[signature])
        for j, path_id in enumerate(ids):
            labels[path_id] = (offset+j) % groups
        offset = (offset+len(ids)) % groups
    # Tiny intersecting subsets can each occupy just one deletion group.
    # Merge to a single group in that case, leaving its error unidentified.
    if groups > 1 and any(len({labels[i] for i in v.ids}) < 2 for v in views):
        return {i: 0 for i in labels}, 1
    return labels, groups


def metric_function(clock):
    if clock == "static":
        return static_metrics
    if clock == "early_profile":
        return early_metrics
    return lambda s, r: physical_metrics(s, r, stationary=clock == "physical")


def evaluate(clock, first, second=()):
    views = [*first, *second]
    labels, groups = deletion_groups(views)
    moments = [v.means(labels, groups) for v in views]
    function = metric_function(clock)
    estimates = []
    for row in zip(*moments, strict=True):
        values = function(*row[:len(first)])
        if second:
            other = function(*row[len(first):])
            values = {k: z-other[k] for k, z in values.items() if k in other}
        estimates.append(values)
    for k, central in estimates[0].items():
        leave = [v[k] for v in estimates[1:]]
        se = math.nan
        if len(leave) > 1 and all(math.isfinite(v) for v in leave):
            avg = math.fsum(leave)/groups
            se = math.sqrt((groups-1)/groups * math.fsum((v-avg)**2 for v in leave))
        yield k, central, se


def append_metrics(rows, radius, mesh, clock, u, label, first, second=()):
    count = len(first[-1].ids)
    for name, value, error in evaluate(clock, first, second):
        rows.append(dict(zip(COLUMNS, (radius, mesh, label, "" if u is None else u,
                                       name, value, error, count), strict=True)))


def fixed_time(sample):
    index = sample.names.index("t")
    times = [row[index] for row in sample.rows.values()]
    if not math.isclose(min(times), max(times), rel_tol=1e-10, abs_tol=1e-12):
        raise ValueError("physical clock contains varying stop times; give stopped observations a separate clock label")
    return times[0]


def write_result(rows, filename):
    filename = Path(filename)
    with tempfile.NamedTemporaryFile(dir=filename.parent, delete=False) as tmp:
        temporary = Path(tmp.name)
    opener = gzip.open if filename.suffix == ".gz" else open
    try:
        with opener(temporary, "wt", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=COLUMNS, lineterminator="\n")
            writer.writeheader()
            for row in rows:
                writer.writerow({k: ("" if isinstance(v, float) and not math.isfinite(v) else v)
                                 for k, v in row.items()})
        os.chmod(temporary, 0o644)
        os.replace(temporary, filename)
    finally:
        temporary.unlink(missing_ok=True)


def summarize(raw, static, early, output=None):
    """Return long-form nominal estimates and path-clustered delete-group errors."""
    archive = read_samples(static, "static")
    for name, kind in ((raw, "physical"), (early, "early_profile")):
        more = read_samples(name, kind)
        if archive.keys() & more.keys():
            raise ValueError("overlapping input clock labels")
        archive.update(more)
    cells = defaultdict(dict)
    for (radius, mesh, clock, u), sample in archive.items():
        cells[radius, clock, u][mesh] = sample

    rows = []
    for (radius, clock, u), meshes in sorted(cells.items()):
        physical_times = {m: fixed_time(table) for m, table in meshes.items()} if clock == "physical" else {}

        def views(mesh, paths, static_paths=None):
            primary = View(meshes[mesh], paths)
            if clock in ("static", "early_profile"):
                return [primary]
            reference = archive[radius, mesh, "static", None]
            return [View(reference, set(reference.rows) if static_paths is None else static_paths), primary]

        for mesh, sample in sorted(meshes.items()):
            append_metrics(rows, radius, mesh, clock, u, clock, views(mesh, set(sample.rows)))
        for low, high in combinations(sorted(meshes), 2):
            paired = meshes[high].rows.keys() & meshes[low].rows.keys()
            if not paired:
                continue
            shared_static = None
            if clock not in ("static", "early_profile"):
                a = archive[radius, high, "static", None]
                b = archive[radius, low, "static", None]
                shared_static = a.rows.keys() & b.rows.keys()
                if not shared_static:
                    shared_static = None  # disjoint nuisance references retain independent deletions
            label = clock
            if clock == "physical" and not math.isclose(physical_times[high], physical_times[low],
                                                         rel_tol=1e-10, abs_tol=1e-12):
                label = "physical_profile"
            append_metrics(rows, radius, high, clock, u, f"{label}_minus_m{low}",
                           views(high, paired, shared_static), views(low, paired, shared_static))
    if output is not None:
        write_result(rows, output)
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", type=Path, default=OUT/(PREFIX+".csv.gz"))
    parser.add_argument("--static", type=Path, default=OUT/(PREFIX+".static.csv.gz"))
    parser.add_argument("--early", type=Path, default=OUT/(PREFIX+".winding.csv.gz"))
    parser.add_argument("--output", type=Path, default=OUT/(PREFIX+".summary.csv"))
    args = parser.parse_args()
    result = summarize(args.raw, args.static, args.early, args.output)
    print(f"Wrote {len(result)} mesh and paired-mesh estimates to {args.output}")
