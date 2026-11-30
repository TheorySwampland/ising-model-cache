# /// script
# dependencies = ["numpy"]
# ///
"""Pack FK batch measurements, compute independent-chain products, and fit finite sizes."""

import argparse
import csv
from itertools import combinations
from pathlib import Path

import numpy as np


BETA = 0.221654626
# Fixed analysis lengths chosen from the pilot timings, before examining any wall data.
SCHEDULE = {
    1: (64, 48, 256, [2]),
    12: (384, 48, 192, [6, 8, 12]),
    18: (512, 48, 128, [6, 8, 9, 12, 16, 18]),
    24: (512, 48, 128, [8, 12, 16, 20, 24]),
    30: (512, 40, 96, [12, 15, 16, 20, 24, 30]),
    36: (600, 40, 80, [12, 16, 18, 20, 24, 30, 36]),
    48: (768, 32, 48, [16, 20, 24, 30, 32, 36, 48]),
}
PAIR = list(combinations(range(4), 2))
RESERVE = 16


def orbit_geometry(h):
    pq = [(p, q) for p in range(h + 1) for q in range(p + 1)]
    mult = np.array([1 if p == 0 else 4 if q in (0, p) else 8 for p, q in pq])
    assert mult.sum() == (2 * h + 1) ** 2
    return np.array([p for p, _ in pq]), mult


def pack(source, archive):
    arrays = {}
    for h, (_, primary, sweeps, radii) in SCHEDULE.items():
        batches = primary if h == 1 else primary + RESERVE
        shell, _ = orbit_geometry(h)
        masses = np.full((len(radii), 4, batches, len(shell)), np.nan, dtype=np.float32)
        bonds = np.full((4, batches), np.nan, dtype=np.float64)
        with (source / f"profile-{h}.csv").open() as stream:
            for line in stream:
                box, radius, chain, batch, count, opened, rest = line.split(",", 6)
                box, radius, chain, batch, count = map(int, (box, radius, chain, batch, count))
                if batch >= batches:
                    break
                assert box == h and count == sweeps and 0 <= chain < 4
                index = radii.index(radius)
                values = np.fromstring(rest, sep=" ")
                assert len(values) == len(shell) and np.all(values >= 0)
                assert np.isnan(masses[index, chain, batch, 0])
                masses[index, chain, batch] = values
                opened = float(opened)
                assert 0 <= opened <= 1
                assert np.isnan(bonds[chain, batch]) or bonds[chain, batch] == opened
                bonds[chain, batch] = opened
        if np.any(np.isnan(masses)) or np.any(np.isnan(bonds)):
            raise ValueError(f"incomplete fixed production at H={h}")
        arrays[f"mass_{h}"] = masses
        arrays[f"bond_{h}"] = bonds
        arrays[f"radii_{h}"] = np.array(radii)
    np.savez_compressed(archive, **arrays)


def products(profile, weights, pairs=PAIR):
    # Last two axes are independent chains and wall orbits.
    terms = [np.sum(profile[..., a, :] * profile[..., b, :] * weights, axis=-1)
             for a, b in pairs]
    return np.mean(terms, axis=0)


def jackknife(value, group):
    # The same contiguous times are left out in all four independent chains.
    nchain, n, norbit = value.shape
    assert n % group == 0
    blocks = value.reshape(nchain, n // group, group, norbit).mean(axis=2)
    return ((n * value.mean(axis=1)[:, None] - group * blocks) / (n - group)).swapaxes(0, 1)


def jackknife_se(values):
    return float(np.sqrt(len(values) - 1) * np.std(values))


def split_rhat(score):
    n = score.shape[1] // 2
    segments = score.reshape(-1, n)
    within = segments.var(axis=1, ddof=1).mean()
    between = segments.mean(axis=1).var(ddof=1)
    return float(np.sqrt((n - 1) / n + between / within))


def analyze_one(h, r, series, bond_series):
    shell, mult = orbit_geometry(h)
    primary = SCHEDULE[h][1]
    series = np.asarray(series, dtype=np.float64)
    value, bonds = series[:, :primary], bond_series[:, :primary]
    weights = mult * BETA**2 / r**4
    profile = value.mean(axis=1)
    b = products(profile, weights)
    # Main errors use groups of two native batches. The other grouping sizes audit them.
    leaves = jackknife(value, 2)
    errors = {g: jackknife_se(products(jackknife(value, g), weights)) for g in (1, 2, 4)}
    cold, hot = [(0, 2)], [(1, 3)]
    start_diff = products(profile, weights, cold) - products(profile, weights, hot)
    start_se = jackknife_se(products(leaves, weights, cold) - products(leaves, weights, hot))
    first, second = np.split(value, 2, axis=1)
    time_diff = products(first.mean(axis=1), weights) - products(second.mean(axis=1), weights)
    time_se = jackknife_se(products(jackknife(first, 2), weights)
                           - products(jackknife(second, 2), weights))
    core_weights = weights * (shell <= r)
    b_core = products(profile, core_weights)
    flux = BETA * np.sum(profile.mean(axis=0) * mult) / r**3
    wall_score = np.sum(value * mult, axis=2)
    reserve = series[:, primary:]
    later, later_se = np.nan, np.nan
    if reserve.shape[1]:
        later = products(reserve.mean(axis=1), weights)
        later_se = jackknife_se(products(jackknife(reserve, 2), weights))
    return dict(H=h, R=r, B=b, se=errors[2], se_g1=errors[1], se_g4=errors[4],
                B_core=b_core, B_core_se=jackknife_se(products(leaves, core_weights)),
                outer_fraction=1 - b_core / b, flux=flux,
                start_diff=start_diff, start_se=start_se, time_diff=time_diff, time_se=time_se,
                rhat_wall=split_rhat(wall_score), rhat_bond=split_rhat(bonds),
                bond=np.mean(bonds), reserve_B=later, reserve_se=later_se, batches=value.shape[1],
                sweeps_per_batch=SCHEDULE[h][2], burn=SCHEDULE[h][0])


def exact_calibration():
    # All spin configurations of the identical free 1 x 3 x 3 graph, direct Boltzmann sum.
    positions = [(y, z) for y in range(-1, 2) for z in range(-1, 2)]
    s = np.array([[1 if mask & (1 << j) else -1 for j in range(9)] for mask in range(512)])
    energy = np.zeros(len(s), dtype=np.int32)
    for i, (y, z) in enumerate(positions):
        for j, (v, w) in enumerate(positions[:i]):
            if abs(y - v) + abs(z - w) == 1:
                energy += s[:, i] * s[:, j]
    prob = np.exp(BETA * energy)
    prob /= prob.sum()
    def bump(x):
        return np.exp(1 - 1 / (1 - x * x)) if abs(x) < 1 else 0
    shape = np.array([bump(-1 / 3) * bump(4 * y / 5) * bump(4 * z / 5) for y, z in positions])
    r = np.sum(prob[:, None] * s * (s @ shape)[:, None], axis=0)
    return float(BETA**2 * np.sum(r**2) / 2**4)


def finite_size_fit(series, value="B", error="se", correction=False):
    r, b, se = np.array([[d["R"], d[value], d[error]] for d in series]).T
    x = np.column_stack((np.ones(len(r)), np.log(r)))
    if correction:
        x = np.column_stack((x, 1 / r))
    weighted = x / (se / b)[:, None]
    cov = np.linalg.inv(weighted.T @ weighted)
    fitted = cov @ (weighted.T @ (np.log(b) / (se / b)))
    chi = np.sum(((np.log(b) - x @ fitted) / (se / b))**2)
    return fitted[1], np.sqrt(cov[1, 1]), chi


def analyze(archive, output):
    rows = []
    with np.load(archive, allow_pickle=False) as records:
        for h, (_, _, _, radii) in SCHEDULE.items():
            assert radii == records[f"radii_{h}"].tolist()
            values, bonds = records[f"mass_{h}"], records[f"bond_{h}"]
            for r, value in zip(radii, values, strict=True):
                rows.append(analyze_one(h, r, value, bonds))
    with output.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: format(v, ".10g") if isinstance(v, float) else v
                             for k, v in row.items()})
    print(f"9-spin check: exact {exact_calibration():.9g}, "
          f"FK {rows[0]['B']:.9g} +/- {rows[0]['se']:.3g}")
    for aspect in [1, 1.5, 2]:
        series = [d for d in rows if d["H"] == aspect * d["R"]]
        slope, se, chi = finite_size_fit(series)
        print(f"H/R={aspect:g}, {[d['R'] for d in series]}: slope {slope:.4f} "
              f"+/- {se:.4f}, chi-square {chi:.2f}/{len(series)-2}")
        if aspect == 1.5:
            for label, result in [
                ("without smallest", finite_size_fit(series[1:])),
                ("with 1/R correction", finite_size_fit(series, correction=True)),
                ("reserve batches", finite_size_fit(series, "reserve_B", "reserve_se")),
            ]:
                print(f"  {label}: slope {result[0]:.4f} +/- {result[1]:.4f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("summary", type=Path)
    parser.add_argument("--pack", type=Path, help="directory of native profile-H.csv files")
    args = parser.parse_args()
    if args.pack:
        pack(args.pack, args.archive)
    analyze(args.archive, args.summary)
