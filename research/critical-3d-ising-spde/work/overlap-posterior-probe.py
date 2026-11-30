"""Pool independent Gaussian-data batches from exact finite Ising posteriors."""

import argparse
import csv
import gzip
import math
import shutil
import statistics
from collections import defaultdict
from pathlib import Path

PREFIX = "overlap-posterior-probe"
ALL = ("dimer", "box8", "box12", "box16", "box18")
GROUPS = 48
STRENGTHS = (1 / 256, 1 / 16, 1 / 4, 1.0, 4.0)
SIZE = {
    "2x1x1_ind": 983040,
    "2x2x2": 983040,
    "2x2x3": 983040,
    "2x2x4": 491520,
    "3x3x2": 393216,
}


def read(path):
    with path.open(newline="") as source:
        yield from csv.DictReader(source)


def write(path, rows):
    with path.open("w", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {k: f"{v:.13g}" if isinstance(v, float) else v for k, v in row.items()}
            )


def merge(parts, destination, compressed):
    def copy(target):
        schema = None
        for p in parts:
            with p.open("rb") as source:
                h = source.readline()
                if schema is None:
                    schema = h
                    target.write(h)
                elif h != schema:
                    raise ValueError(f"inconsistent schema in {p}")
                shutil.copyfileobj(source, target)

    with destination.open("wb") as raw:
        if compressed:
            with gzip.GzipFile(filename="", fileobj=raw, mode="wb", mtime=0) as target:
                copy(target)
        else:
            copy(raw)


def est(items):
    values = list(items)
    return statistics.fmean(values), statistics.stdev(values) / math.sqrt(len(values))


def simpson(f, left, right, steps):
    dx = (right - left) / steps
    # First/last weights avoid evaluating denominators beyond the finite integration interval.
    return (
        dx
        / 3
        * (
            f(left)
            + f(right)
            + 4 * math.fsum(f(left + j * dx) for j in range(1, steps, 2))
            + 2 * math.fsum(f(left + j * dx) for j in range(2, steps, 2))
        )
    )


def scalar_risk(n, variance, s, prior):
    means = [math.sqrt(s / n) * (2 * k - n) for k in range(n + 1)]
    y = [(2 * k - n) / math.sqrt(variance) for k in range(n + 1)]

    def integrand(z):
        ps = [
            p * math.exp(-0.5 * (z - a) ** 2) / math.sqrt(2 * math.pi)
            for p, a in zip(prior, means)
        ]
        d = math.fsum(ps)
        m = math.fsum(p * u for p, u in zip(ps, y)) / d
        return math.fsum(p * (u - m) ** 2 for p, u in zip(ps, y))

    a, b = min(means) - 12, max(means) + 12
    result = simpson(integrand, a, b, 4096)
    if abs(result - simpson(integrand, a, b, 2048)) > 2.0e-10:
        raise ValueError("scalar quadrature convergence")
    return result


def independent_risks(s):
    gauss = lambda z: math.exp(-z * z / 2) / math.sqrt(2 * math.pi)
    return tuple(
        simpson(
            lambda z: gauss(z) / (math.cosh(offset + math.sqrt(s) * z) ** 2),
            -12,
            12,
            4096,
        )
        for offset in (s, 0)
    )


def expectation_table(rows):
    result = {}
    for k in rows[0]:
        if k not in ("shape", "time", "batch", "size"):
            mu, se = est(float(r[k]) for r in rows)
            result[k] = mu
            result[k + "_se"] = se
    return result


def squared_mean(vector_batches):
    """U-statistic of the squared vector mean and its whole-batch jackknife SE."""
    B = len(vector_batches)
    totals = list(map(math.fsum, zip(*vector_batches)))
    diagonal = math.fsum(math.fsum(x * x for x in v) for v in vector_batches)
    pairs = math.fsum(x * x for x in totals) - diagonal
    val = pairs / (B * (B - 1))
    jk = [
        (pairs - 2 * math.fsum(x * (s - x) for x, s in zip(v, totals)))
        / ((B - 1) * (B - 2))
        for v in vector_batches
    ]
    return val, statistics.stdev(jk) * (B - 1) / math.sqrt(B)


def positive_solve(matrix, rhs):
    n = len(rhs)
    lower = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            val = matrix[i][j] - math.fsum(lower[i][k] * lower[j][k] for k in range(j))
            lower[i][j] = math.sqrt(val) if i == j else val / lower[j][j]
    y = rhs.copy()
    for i in range(n):
        y[i] = (y[i] - math.fsum(lower[i][j] * y[j] for j in range(i))) / lower[i][i]
    for i in reversed(range(n)):
        y[i] = (y[i] - math.fsum(lower[j][i] * y[j] for j in range(i + 1, n))) / lower[
            i
        ][i]
    return y


def walsh(masses):
    width = 1
    while width < len(masses):
        for start in range(0, len(masses), 2 * width):
            for i in range(start, start + width):
                a, b = masses[i], masses[i + width]
                masses[i], masses[i + width] = a + b, a - b
        width *= 2


def linear_crossing(masses, even_masses, N, chi, J, half_deficit, V):
    # Single-site sign conventions cancel in the even mark and pair transforms.
    walsh(masses)
    walsh(even_masses)
    g = [[masses[(1 << i) ^ (1 << j)] for j in range(N)] for i in range(N)]
    q = [[a * a for a in row] for row in g]
    f = [math.fsum(row) ** 2 / (N * chi) for row in g]
    dot = lambda a, b: math.fsum(x * y for x, y in zip(a, b))
    limit = dot(f, positive_solve(q, f))
    full_slope = -sum(math.fsum(row) ** 2 for row in q) / (J * V)
    genie_slope = -math.fsum(
        g[i][j] * g[j][k] * g[k][i]
        for i in range(N)
        for j in range(N)
        for k in range(N)
    ) / (J * V)
    weak_even = math.fsum(
        even_masses[(1 << i) ^ (1 << j)] ** 2 for i in range(N) for j in range(N)
    ) / (2 * J**2)
    if limit < half_deficit + 1e-12:
        return limit, "infinite", full_slope, genie_slope, weak_even

    def value(t):
        matrix = [
            [v + (J / t if i == j else 0.0) for j, v in enumerate(row)]
            for i, row in enumerate(q)
        ]
        return dot(f, positive_solve(matrix, f))

    lo, hi = 0.0, 1.0
    while value(hi) < half_deficit:
        hi *= 2
    for _ in range(60):
        mid = (lo + hi) / 2
        if value(mid) < half_deficit:
            lo = mid
        else:
            hi = mid
    return limit, (lo + hi) / 2, full_slope, genie_slope, weak_even


def summarize_case(part):
    path = lambda ext: Path(str(part) + "." + ext + ".csv")
    tab = list(read(path("exact")))
    shape = tab[0]["shape"]
    N = int(tab[0]["N"])
    V = float(tab[0]["overlap_sum_variance"])
    J = float(tab[0]["J"])
    D = float(tab[0]["spin_deficit"])
    physical = float(tab[0]["physical_variance"])
    prior = [0.0] * (N + 1)
    va = 0
    mask_count = 0
    spin_masses = []
    even_masses = []
    prior_even = 0
    prior_odd = 0
    for row in read(path("mask")):
        u = int(row["mask"])
        mass = float(row["overlap_prior"])
        prior[u.bit_count()] += mass
        A, Bs = float(row["theta_plus"]), float(row["theta_minus"])
        va += mass * (A - 1) ** 2
        prior_even += mass * ((A + Bs) / 2 - 1) ** 2
        prior_odd += mass * ((A - Bs) / 2) ** 2
        if u != mask_count:
            raise ValueError("mask order")
        spin_masses.append(float(row["spin_prior"]))
        even_masses.append(mass * ((A + Bs) / 2 - 1))
        mask_count += 1
    if mask_count != 2**N or abs(math.fsum(prior) - 1) > 1e-9:
        raise ValueError("mask law unavailable")
    chi = float(tab[0]["chi"])
    limit, t_cross, full_slope, genie_slope, weak_even = linear_crossing(
        spin_masses, even_masses, N, chi, J, D / 2, V
    )
    shape_row = dict(
        shape=shape,
        N=N,
        beta=float(tab[0]["beta"]),
        chi=chi,
        J=J,
        overlap_sum_variance=V,
        physical_variance=physical,
        D=D,
        L_infinity=D / 2,
        linear_L_infinity=limit,
        linear_budget_crossing_t=t_cross,
        mark_odd_variance_infinity=prior_odd,
        mark_even_variance_infinity=prior_even,
        finite_cov_floor=V / (N * chi) ** 2,
        full_risk_derivative0=full_slope,
        genie_risk_derivative0=genie_slope,
        genie_gain_derivative0=full_slope - genie_slope,
        weak_linear_L_minus_true_per_t_squared=weak_even,
    )
    batch = defaultdict(list)
    site = defaultdict(lambda: defaultdict(list))
    for r in read(path("batch")):
        batch[float(r["time"])].append(r)
    for r in read(path("site")):
        site[float(r["time"])][int(r["batch"])].append(r)
    if set(batch) != set(STRENGTHS) or set(site) != set(STRENGTHS):
        raise ValueError("missing strength")
    trace_rows = defaultdict(list)
    for row in read(path("trace")):
        trace_rows[float(row["time"])].append(row)
    traces = []
    risks = []
    marks = []
    white = []
    sites = []
    tests = []
    for ex in tab:
        t = float(ex["t"])
        s = float(ex["s"])
        lin = float(ex["linear_risk"])
        glin = float(ex["linear_genie_risk"])
        linL = float(ex["linear_L"])
        if t == 0:
            continue
        rows = batch[t]
        B = len(rows)
        nt = sum(int(r["size"]) for r in rows)
        if (
            B != GROUPS
            or nt
            != (3 * SIZE[shape] // 4 if N == 18 and t > STRENGTHS[0] else SIZE[shape])
            or sorted(int(r["batch"]) for r in rows) != list(range(B))
        ):
            raise ValueError(f"incomplete measurements {shape} {t}")
        r = expectation_table(rows)
        ident = dict(shape=shape, N=N, t=t, s=s, trials=nt)
        scalar = scalar_risk(N, V, s, prior)
        layer_corr = r["genie_gain"] / r["risk"]
        _, layer_corr_se = est(
            (float(v["genie_gain"]) - layer_corr * float(v["risk"])) / r["risk"]
            for v in rows
        )
        risks.append(
            dict(
                **ident,
                full_mmse=r["risk"],
                full_se=r["risk_se"],
                linear_mmse=lin,
                nonlinear_gain=r["nonlinear_gain"],
                nonlinear_gain_se=r["nonlinear_gain_se"],
                full_from_linear=lin - r["nonlinear_gain"],
                scalar_mmse=scalar,
                full_from_scalar=scalar - r["site_gain_over_scalar"],
                site_gain=r["site_gain_over_scalar"],
                site_gain_se=r["site_gain_over_scalar_se"],
                genie_mmse=r["genie_risk"],
                genie_se=r["genie_risk_se"],
                genie_linear_mmse=glin,
                genie_from_linear=glin - r["genie_nonlinear_gain"],
                genie_from_linear_se=r["genie_nonlinear_gain_se"],
                genie_linear_gain=r["genie_nonlinear_gain"],
                genie_linear_gain_se=r["genie_nonlinear_gain_se"],
                genie_gain=r["genie_gain"],
                genie_gain_se=r["genie_gain_se"],
                finite_noise_physical_mmse=physical * r["risk"],
                genie_fraction=r["genie_risk"] / r["risk"],
                layer_lag_one=layer_corr,
                layer_lag_one_se=layer_corr_se,
                single_site_sign_read_error=math.erfc(math.sqrt(s / 2)) / 2,
            )
        )
        bysite = site[t]
        vbatch = []
        derivatives = []
        for j in range(B):
            x = sorted(bysite[j], key=lambda k: int(k["site"]))
            if len(x) != N or int(x[0]["size"]) * 16 != int(rows[j]["size"]):
                raise ValueError("site count")
            # Spin flip swaps the plus and the signed-minus covariance vectors in law.
            vbatch.append(
                [(float(a["cov_plus"]) + float(a["cov_negative_minus"])) / 2 for a in x]
            )
            derivatives.append(sum(float(a["derivative_integrand"]) for a in x))
        hv, hse = squared_mean(vbatch)
        dl, ds = est(derivatives)
        H = s * hv
        for i in range(N):
            value, se = est(x[i] for x in vbatch)
            dx = int(ex["dx"])
            dy = int(ex["dy"])
            sites.append(
                dict(
                    **ident,
                    site=i,
                    x=i % dx,
                    y=(i // dx) % dy,
                    z=i // (dx * dy),
                    site_trials=nt // 16,
                    prior_cov=float(bysite[0][i]["prior_mark_cov"]),
                    mean_signed_site_cov=value,
                    se=se,
                )
            )
        marks.append(
            dict(
                **ident,
                D_half=D / 2,
                L_direct=r["L"],
                L_direct_se=r["L_se"],
                mean_posterior_cov=r["residual_L"],
                posterior_cov_se=r["residual_L_se"],
                L_from_tower=D / 2 - r["residual_L"],
                L_linear=linL,
                L_from_linear=linL + r["L_excess_over_linear"],
                nonlinear_L_difference=r["L_excess_over_linear"],
                nonlinear_L_se=r["L_excess_over_linear_se"],
                odd_nonlinear_sq=r["odd_extra"],
                odd_nonlinear_sq_se=r["odd_extra_se"],
                even_sq=r["even_square"],
                even_sq_se=r["even_square_se"],
                odd_sq=r["odd_square"],
                odd_sq_se=r["odd_square_se"],
                var_projected_plus=r["mark_var"],
                var_projected_plus_se=r["mark_var_se"],
                residual_projected_mark_variance=va - r["mark_var"],
                residual_physical_square_variance=2 - D / 2 - r["mark_var"],
                cov_plus_psi=r["post_cov_plus_psi"],
                cov_plus_psi_se=r["post_cov_plus_psi_se"],
                cov_negative_minus_psi=r["post_cov_minus_signed_psi"],
                cov_negative_minus_psi_se=r["post_cov_minus_signed_psi_se"],
                L_derivative=dl,
                L_derivative_se=ds,
                H1_site_norm=H,
                H1_se=s * hse,
                H1_cov_lower=H**2 / (4 * va),
                prior_mark_variance=va,
                site_trials=nt // 16,
            )
        )
        e2 = float(ex["white_weight_second"])
        white.append(
            dict(
                **ident,
                wrong_white_mmse=r["white_wrong_risk"],
                wrong_white_mmse_se=r["white_wrong_risk_se"],
                wrong_white_L=r["white_wrong_L"],
                wrong_white_L_se=r["white_wrong_L_se"],
                raw_importance_weight_mean=r["white_weight"],
                exact_se_weight_mean=math.sqrt(max(0.0, e2 - 1) / nt),
                weighted_risk_se_bound=N * N / V * math.sqrt(e2 / nt),
                raw_importance_risk=r["white_weighted_risk"],
                raw_importance_risk_empirical_se=r["white_weighted_risk_se"],
                raw_importance_L=r["white_weighted_L"],
                raw_importance_L_empirical_se=r["white_weighted_L_se"],
                exact_weight_second=e2,
                second_moment_ESS=nt / e2,
                KL_planted_to_white=r["planted_log_weight"],
                KL_planted_to_white_se=r["planted_log_weight_se"],
                KL_white_to_planted=-r["white_log_weight"],
                KL_white_to_planted_se=r["white_log_weight_se"],
            )
        )
        if any(
            float(x["residual_L"]) + 1e-11
            < shape_row["finite_cov_floor"] * float(x["risk"])
            for x in rows
        ):
            raise ValueError("conditional FKG diagonal lower bound")
        checks = {
            "total_variance": (r["phi2_tower"] - 1, r["phi2_tower_se"]),
            "marked_tower": (r["L_tower"] - D / 2, r["L_tower_se"]),
            "genie_tower": (r["genie_tower"], r["genie_tower_se"]),
        }
        for k, ref, terms in [
            ("full_linear", lin, ("risk", "nonlinear_gain")),
            ("genie_linear", glin, ("genie_risk", "genie_nonlinear_gain")),
            ("scalar_information", scalar, ("risk", "site_gain_over_scalar")),
        ]:
            error, se = est(sum(float(x[a]) for a in terms) - ref for x in rows)
            checks[k] = (error, se)
        if float(ex["beta"]) == 0:
            exact, white_exact = independent_risks(s)
            checks.update(
                beta0_mmse=(r["risk"] - exact, r["risk_se"]),
                beta0_white=(
                    r["white_wrong_risk"] - white_exact,
                    r["white_wrong_risk_se"],
                ),
                beta0_L=(r["L"] - (1 - exact) / N, r["L_se"]),
                beta0_genie_gain=(r["genie_gain"], r["genie_gain_se"]),
            )
        if float(ex["beta"]) == 0:
            fourth = simpson(
                lambda x: (
                    math.exp(-x * x / 2)
                    / math.sqrt(2 * math.pi)
                    / math.cosh(s + math.sqrt(s) * x) ** 4
                ),
                -12,
                12,
                4096,
            )
            checks.update(
                beta0_true_L_derivative=(dl - fourth, ds),
                beta0_H1=(H - s * exact**2 / N, s * hse),
            )
        trace_data = trace_rows[t]
        if (
            len(trace_data) != GROUPS
            or sum(int(x["size"]) for x in trace_data) != 12288
        ):
            raise ValueError("missing trace cross-check")
        tr, trse = est(float(x["trace_risk"]) for x in trace_data)
        gain, gainse = est(float(x["trace_nonlinear_gain"]) for x in trace_data)
        traces.append(
            dict(
                shape=shape,
                t=t,
                s=s,
                trials=12288,
                direct_trace_risk=tr,
                trace_se=trse,
                from_exact_linear=glin - gain,
                trace_gain=gain,
                trace_gain_se=gainse,
                original_genie=risks[-1]["genie_from_linear"],
            )
        )
        checks.update(
            independent_genie_trace=(
                tr - r["genie_risk"],
                math.hypot(trse, r["genie_risk_se"]),
            ),
            independent_genie_nonlinear_gain=(
                gain - r["genie_nonlinear_gain"],
                math.hypot(gainse, r["genie_nonlinear_gain_se"]),
            ),
        )
        for k, (err, se) in checks.items():
            Z = err / se if se > 1e-14 else 0.0
            if abs(err) > max(8 * se, 3e-9):
                raise ValueError(f"{shape}, t={t}, {k}: {err} +/- {se}")
            tests.append(
                dict(shape=shape, t=t, identity=k, error=err, paired_se=se, z_score=Z)
            )
    return risks, marks, white, sites, tests, [shape_row], traces


def run(parts, out, cases):
    if not out.is_dir():
        raise ValueError("output directory does not exist")
    summarized = [[], [], [], [], [], [], []]
    for case in cases:
        for aggregate, rows in zip(summarized, summarize_case(parts / case)):
            aggregate.extend(rows)
    for suffix, rows in zip(
        ("risk", "mark", "noise", "site", "calibration", "shape", "trace"), summarized
    ):
        write(out / f"{PREFIX}.{suffix}.csv", rows)
    for ext, gz in [
        ("exact", False),
        ("batch", True),
        ("site", True),
        ("mask", True),
        ("trace", True),
        ("record", False),
    ]:
        name = ext + "-batch" if ext in ("site", "trace") else ext
        paths = [parts / f"{case}.{ext}.csv" for case in cases]
        target = out / f"{PREFIX}.{name}.csv{'.gz' if gz else ''}"
        merge(paths, target, gz)


def figure(out, shape="3x3x2"):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    def selected(suffix):
        return [
            row for row in read(out / f"{PREFIX}.{suffix}.csv") if row["shape"] == shape
        ]

    risks, marks, shape_row = selected("risk"), selected("mark"), selected("shape")[0]
    t = [float(r["t"]) for r in risks]
    D = float(shape_row["L_infinity"])
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(8.6, 3.65), constrained_layout=True)
    for key, se, label, fmt, color in [
        ("full_mmse", "full_se", "Full posterior", "o-", "#244882"),
        ("genie_mmse", "genie_se", "One replica also known", "s-", "#177664"),
        ("linear_mmse", None, "Best linear", "^--", "#b46013"),
    ]:
        ax.errorbar(
            t,
            [float(r[key]) for r in risks],
            yerr=None if se is None else [2 * float(r[se]) for r in risks],
            fmt=fmt,
            markersize=4,
            linewidth=1.35,
            color=color,
            label=label,
        )
    ax.set(
        ylabel="Fraction of overlap variance remaining",
        ylim=(-0.03, 1.05),
        title="Overlap recovery",
    )
    bx.errorbar(
        t,
        [float(r["L_direct"]) / D for r in marks],
        yerr=[2 * float(r["L_direct_se"]) / D for r in marks],
        fmt="o-",
        color="#244882",
        label="Full posterior",
        linewidth=1.35,
        markersize=4,
    )
    bx.plot(
        t,
        [float(r["L_linear"]) / D for r in marks],
        "^--",
        color="#b46013",
        label="Linear mark fits",
        linewidth=1.35,
        markersize=4,
    )
    bx.axhline(
        1, color="#53565b", linewidth=0.9, linestyle=":", label="Exact Binder bound"
    )
    bx.set(
        ylabel="Covariance divided by D/2",
        ylim=(-0.04, None),
        title="Signed squared-source covariance",
    )
    for a in (ax, bx):
        a.set_xscale("log", base=2)
        a.set_xticks(t, ["1/256", "1/16", "1/4", "1", "4"])
        a.set_xlabel("Channel strength t")
        a.grid(axis="y", color="#d9dce2", linewidth=0.55)
        a.spines[["top", "right"]].set_visible(False)
        a.legend(loc="best", fontsize=8, frameon=False)
    fig.suptitle("Free " + shape.replace("x", " × ") + " Ising box", fontsize=13)
    fig.savefig(out / f"{PREFIX}.png", dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("parts", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--cases", nargs="+", choices=ALL, default=ALL)
    parser.add_argument("--figure", action="store_true")
    args = parser.parse_args()
    run(args.parts, args.out, args.cases)
    if args.figure:
        figure(args.out)
