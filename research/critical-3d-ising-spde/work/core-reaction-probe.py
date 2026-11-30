"""Analyze frozen-profile heat-bath bounds and independent self-consistency batches."""

import argparse
import csv
import itertools
import math
import runpy
import statistics
from collections import Counter
from pathlib import Path

base = runpy.run_path(str(Path(__file__).with_name("annular-probe.py")))
lower, upper = base["lower"], base["upper"]
mean = statistics.fmean
prefix = "core-reaction-probe"


def read(path):
    with path.open(newline="") as file:
        return list(csv.DictReader(file))


def write(path, rows):
    with path.open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {
                    k: format(v, ".11g") if isinstance(v, float) else v
                    for k, v in row.items()
                }
            )


def thermodynamic_check():
    spins = list(itertools.product((-1, 1), repeat=3))
    beta, b = 0.221654626, (0.61, -0.14, 0.28)

    def objective(v, m):
        weights = [
            math.exp(
                beta * (s[0] * s[1] + s[1] * s[2])
                + sum((bi - v * mi) * si for bi, mi, si in zip(b, m, s))
            )
            for s in spins
        ]
        z = sum(weights)
        return math.log(z) + v * sum(mi * mi for mi in m) / 2, [
            sum(w * s[i] for s, w in zip(spins, weights)) / z for i in range(3)
        ]

    energies, norms = [], []
    for j in range(65):
        v = j / 128
        m = [0.0] * 3
        for _ in range(120):
            _, f = objective(v, m)
            m = [(mi + fi) / 2 for mi, fi in zip(m, f)]
        energies.append(objective(v, m)[0])
        norms.append(sum(mi * mi for mi in m))
    integral = (
        norms[0] + norms[-1] + 4 * sum(norms[1:-1:2]) + 2 * sum(norms[2:-1:2])
    ) / 384
    error = energies[-1] - energies[0] + integral / 2
    if abs(error) > 1e-8:
        raise ValueError("three-spin derivative of the minimum")
    return error


def vectors(rows, key, value, dim):
    result = {}
    for row in rows:
        group, j = int(row[key]), int(row["orbit"])
        target = result.setdefault(group, [None] * dim)
        if target[j] is not None:
            raise ValueError("duplicate orbit in batch")
        target[j] = float(row[value])
    if any(None in items for items in result.values()):
        raise ValueError("incomplete orbit batch")
    return list(result.values())


def profile_summary(folder, L, validation="validate"):
    source = lambda suffix: folder / f"{prefix}.L{L}.{suffix}.csv"
    prof = read(source("profile"))
    D = len(prof)
    w = [int(r["multiplicity"]) for r in prof]
    n = sum(w)
    m = [float(r["frozen_m"]) for r in prof]
    fits = [[float(r[k]) for r in prof] for k in ("fit_plus", "fit_minus")]
    batch = vectors(read(source(validation)), "batch", "rb_mean", D)
    groups = len(batch)
    heat_rows = read(source("heat"))
    heat_lo = vectors(heat_rows, "block", "lower_mean", D)
    heat_hi = vectors(heat_rows, "block", "upper_mean", D)
    expected_groups = 48 if validation == "validate" else {4: 32, 6: 40}[L]
    if groups != expected_groups or any(int(r["trials"]) != 32 for r in heat_rows):
        raise ValueError("unexpected analysis unit")
    mu = [mean(x) for x in zip(*batch)]
    var = [statistics.variance(x) for x in zip(*batch)]
    delta = [y - x for x, y in zip(m, mu)]
    weighted = lambda x: sum(wj * y for wj, y in zip(w, x)) / n
    raw2 = weighted([x * x for x in delta])
    off_diag = raw2 - weighted(var) / groups
    # Leave out a whole validation history, retaining all cross-orbit dependence.
    jack = []
    for x in batch:
        jack.append(
            (
                groups * off_diag
                - 2
                * weighted(
                    [
                        ((groups * di - (xi - mi)) * (xi - mi)) / (groups - 1)
                        for di, xi, mi in zip(delta, x, m)
                    ]
                )
            )
            / (groups - 2)
        )
    jackse = statistics.stdev(jack) * (groups - 1) / math.sqrt(groups)
    heat_lower, heat_upper = (
        [mean(x) for x in zip(*heat_lo)],
        [mean(x) for x in zip(*heat_hi)],
    )
    orbits = []
    for j, row in enumerate(prof):
        orbits.append(
            dict(
                L=L,
                orbit=j,
                x=int(row["x"]),
                y=int(row["y"]),
                z=int(row["z"]),
                n=w[j],
                m=m[j],
                validation=mu[j],
                resid=delta[j],
                mcse=math.sqrt(var[j] / groups),
                heat_lower_T=heat_lower[j],
                heat_upper_T=heat_upper[j],
            )
        )
    metrics = dict(
        L=L,
        mobile=n,
        orbits=D,
        lower_v_sqrt_trG2=(8 / L**2) * math.sqrt(n),
        m_rms=math.sqrt(weighted([x * x for x in m])),
        fit_difference_rms=math.sqrt(weighted([(x + y) ** 2 for x, y in zip(*fits)])),
        raw_residual_rms=math.sqrt(raw2),
        noise_rms=math.sqrt(weighted(var) / groups),
        corrected_residual_square=off_diag,
        corrected_square_jack_se=jackse,
        average_orbit_se=weighted([math.sqrt(z / groups) for z in var]),
        max_abs_resid=max(map(abs, delta)),
        max_init_heat_gap=max(y - x for x, y in zip(heat_lower, heat_upper)),
    )
    regions = []
    for name, sel in [
        ("all", lambda r: True),
        ("core", lambda r: int(r["z"]) <= L),
        ("center", lambda r: int(r["z"]) == 0),
        ("outer_layer", lambda r: int(r["z"]) == 3 * L - 1),
        ("outer_corner", lambda r: int(r["x"]) == 3 * L - 1),
    ]:
        idx = [i for i, row in enumerate(prof) if sel(row)]
        mass = sum(w[i] for i in idx)
        avg = lambda x: sum(w[i] * x[i] for i in idx) / mass
        bv = [avg(x) for x in batch]
        lv = [avg(x) for x in heat_lo]
        hv = [avg(x) for x in heat_hi]
        se = lambda v: statistics.stdev(v) / math.sqrt(len(v))
        regions.append(
            dict(
                L=L,
                region=name,
                sites=mass,
                m=avg(m),
                fit_plus=avg(fits[0]),
                minus_reversed=-avg(fits[1]),
                mean_residual=mean(bv) - avg(m),
                batch_se=se(bv),
                start_split=mean(bv[::2]) - mean(bv[1::2]),
                start_split_se=math.hypot(se(bv[::2]), se(bv[1::2])),
                heat_low_T=mean(lv),
                heat_low_se=se(lv),
                heat_hi_T=mean(hv),
                heat_hi_se=se(hv),
            )
        )
    return orbits, metrics, regions


def arm_summary(folder, L):
    rows = read(folder / f"{prefix}.L{L}.arm.csv")
    n = len(rows)
    if n != {4: 3072, 6: 896}[L]:
        raise ValueError("production incomplete")
    for i, r in enumerate(rows):
        a, b, c, d = [int(r[k]) for k in ("low_T", "low_last", "high_last", "high_T")]
        if int(r["sample"]) != i or not 0 <= a <= b <= c <= d <= 2:
            raise ValueError("nested heat bounds")
    results = []
    for level, subset, low_col, high_col in [
        ("T", rows, "low_T", "high_T"),
        ("last", rows, "low_last", "high_last"),
        ("4T_fixed_half", rows[: n // 2], "low_last", "high_last"),
    ]:
        low = Counter(int(r[low_col]) for r in subset)
        high = Counter(int(r[high_col]) for r in subset)
        size = len(subset)
        for event, threshold in [("two_arms", 2), ("contact", 1)]:
            kl = sum(v for k, v in low.items() if k >= threshold)
            ku = sum(v for k, v in high.items() if k >= threshold)
            results.append(
                dict(
                    L=L,
                    stage=level,
                    event=event,
                    n=size,
                    low_success=kl,
                    high_success=ku,
                    low_rate=kl / size,
                    high_rate=ku / size,
                    low95=lower(kl, size, 0.025),
                    upper95=upper(ku, size, 0.025),
                    lower_simul95=lower(kl, size, 0.0125),
                    upper_simul95=upper(ku, size, 0.0125),
                    low_no=low[0],
                    low_single=low[1],
                    low_two=low[2],
                    high_no=high[0],
                    high_single=high[1],
                    high_two=high[2],
                    replayed=sum(int(r["replayed"]) for r in subset),
                    coalesced_T=sum(int(r["unequal_spins_T"]) == 0 for r in subset),
                    mean_unequal_spins_T=mean(
                        int(r["unequal_spins_T"]) for r in subset
                    ),
                )
            )
    return results


def compare_laws(folder, sizes, arm_rows):
    old = read(folder / "core-arm-probe.csv")
    comparisons = []
    for L in sizes:
        selected = [row for row in old if int(row["L"]) == L]
        ordinary = [row for row in selected if int(row["field"])]
        zero_old = [row for row in selected if not int(row["field"])]
        zero = read(folder / f"{prefix}.L{L}.zero.csv")
        if not zero or [int(row["sample"]) for row in zero] != list(range(len(zero))):
            raise ValueError("incomplete zero-field control")
        det = next(
            r
            for r in arm_rows
            if r["L"] == L
            and r["stage"] == "4T_fixed_half"
            and r["event"] == "two_arms"
        )
        zero_low = sum(int(r["low_last"]) == 2 for r in zero)
        zero_high = sum(int(r["high_last"]) == 2 for r in zero)
        arms = [
            (
                "ordinary",
                len(ordinary),
                None,
                sum(int(r["class_numeric"]) == 2 for r in ordinary),
            ),
            ("fitted_4T", det["n"], det["low_success"], det["high_success"]),
            ("zero", len(zero), zero_low, zero_high),
        ]
        final_path = folder / f"{prefix}.L{L}.refine.csv"
        if final_path.exists():
            refinements = read(final_path)
            if len(refinements) != det["n"]:
                raise ValueError("incomplete fixed half")
            for i, r in enumerate(refinements):
                l, u, rlo, rhi = (
                    int(r[k]) for k in ("low_4T", "high_4T", "low_final", "high_final")
                )
                if int(r["sample"]) != i or not l <= rlo <= rhi <= u:
                    raise ValueError("invalid 8T refinement")
            arms.append(
                (
                    "fitted_refined",
                    det["n"],
                    sum(int(r["low_final"]) == 2 for r in refinements),
                    sum(int(r["high_final"]) == 2 for r in refinements),
                )
            )
        for law, n, low_hits, high_hits in arms:
            kl = 0 if low_hits is None else low_hits
            comparisons.append(
                dict(
                    L=L,
                    law=law,
                    n=n,
                    low_hits="" if low_hits is None else low_hits,
                    high_hits=high_hits,
                    lower95=lower(kl, n, 0.005),
                    upper95=upper(high_hits, n, 0.005),
                    old_zero_T_upper_hits=sum(
                        int(r["class_numeric"]) == 2 for r in zero_old
                    ),
                    old_zero_T_n=len(zero_old),
                )
            )
    return comparisons


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("--radii", type=int, nargs="+", default=[4, 6])
    args = parser.parse_args()
    print("three_spin_thermodynamic_integral_error", thermodynamic_check())
    orbits, metrics, regions, arms = [], [], [], []
    for L in args.radii:
        a, b, c = profile_summary(args.folder, L)
        orbits.extend(a)
        metrics.append(b)
        regions.extend(c)
        arms.extend(arm_summary(args.folder, L))
    for suffix, rows in [
        ("residual", orbits),
        ("fit-summary", metrics),
        ("region", regions),
        ("summary", arms),
    ]:
        write(args.folder / f"{prefix}.{suffix}.csv", rows)
    if all((args.folder / f"{prefix}.L{L}.zero.csv").exists() for L in args.radii):
        write(
            args.folder / f"{prefix}.comparison.csv",
            compare_laws(args.folder, args.radii, arms),
        )
    if all((args.folder / f"{prefix}.L{L}.recheck.csv").exists() for L in args.radii):
        metrics, regions = [], []
        for L in args.radii:
            _, metric, region = profile_summary(args.folder, L, "recheck")
            metrics.append(metric)
            regions.extend(region)
        write(args.folder / f"{prefix}.recheck-summary.csv", metrics)
        write(args.folder / f"{prefix}.recheck-region.csv", regions)
