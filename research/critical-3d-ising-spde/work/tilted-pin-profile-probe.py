# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""Contract archived zero-field spin frames into a one-root four-point profile."""
import csv
from pathlib import Path

import numpy as np
from scipy.fft import dctn


OUT = Path(__file__).resolve().parents[1] / "output"
PREFIX = "tilted-pin-profile-probe"


def read_csv(name):
    with (OUT / name).open() as handle:
        return list(csv.DictReader(handle))


def write_csv(name, rows):
    with (OUT / f"{PREFIX}.{name}.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def exact_four():
    def midpoint(row, key):
        return (float(row[key + "_lo"]) + float(row[key + "_hi"])) / 2

    sites = [r for r in read_csv("tilted-cube-probe-exact-sites.csv")
             if int(r["L"]) == 4 and float(r["a_lo"]) > 0]
    states = [r for r in read_csv("tilted-cube-probe-exact-states.csv") if int(r["L"]) == 4]
    coords = np.array([[int(r[k]) for k in ("x", "y", "z")] for r in sites])
    w = np.array([midpoint(r, "raw_weight") for r in sites])
    spins = np.array([[int(s) for s in r["spins"].split()] for r in states])
    mass = np.array([midpoint(r, "physical_mass") for r in states])
    assert np.isclose(mass.sum(), 1, atol=1e-15)
    raw = spins @ w
    v = mass @ raw**2
    moments = np.array([w * ((mass * raw**p) @ spins) for p in (1, 3)])
    return coords, w, np.array([v]), moments[:, None, :], moments[0] / v


def archive(length):
    path = OUT / f"tilted-cube-probe-spin.L{length}.npz"
    with np.load(path) as data:
        coords, w, v = data["coords"], data["w"], data["cal_v"]
        packed = data["packed"]
        installed = w * data["cal_g_sym"].mean(axis=0) / v.mean()
        assert not set(data["eval_ids"]) & set(data["cal_ids"])
        moments = []
        for index, chain in enumerate(packed):
            bits = np.unpackbits(chain.reshape(-1, chain.shape[-1]), axis=1,
                                 count=len(w), bitorder="little")
            spins = 2 * bits.astype(float) - 1
            raw = spins @ w
            moment = np.stack([w * (raw**p @ spins) / len(raw) for p in (1, 3)])
            assert np.allclose(moment.sum(axis=1), data["eval_raw_moments"][index, [1, 2]])
            moments.append(moment)
    return coords, w, v, np.stack(moments, axis=1), installed


def grouped_orbits(coords, length):
    transverse = np.sort(abs(2 * coords[:, 1:] + 1 - length), axis=1)
    labels, inverse = np.unique(np.column_stack((coords[:, 0], transverse)),
                                axis=0, return_inverse=True)
    return labels, [np.flatnonzero(inverse == k) for k in range(len(labels))]


def make_projection(moments, coords, length, cutoffs):
    grid = np.zeros((*moments.shape[:2], length, length, length))
    grid[:, :, *coords.T] = moments
    coeff = dctn(grid, axes=(-3, -2, -1), norm="ortho", workers=1)
    projections = {"sites": moments, "total": moments.sum(axis=2, keepdims=True)}
    for cutoff in cutoffs:
        s = slice(0, cutoff + 1)
        projections[cutoff] = coeff[:, :, s, s, s].reshape(*moments.shape[:2], -1)
    return projections


def chains_gram(pair):
    """Store chain-pair scalar products before taking distinct-chain U-statistics."""
    first, third = pair
    return np.stack((first @ first.T, first @ third.T, third @ third.T))


def cross(matrix, ids):
    selected = matrix[:, ids][:, :, ids]
    n = len(ids)
    if n == 1:
        return selected[:, 0, 0]
    return (selected.sum(axis=(1, 2)) - selected.trace(axis1=1, axis2=2)) / (n * (n - 1))


def evaluate(length, w, variance, moments, grams, cal, obs):
    values = variance[cal]
    v = values.mean()
    # Independent FK chains also remove calibration noise from V squared.
    v2 = v**2 - values.var(ddof=1) / len(values) if len(values) > 1 else v**2
    sites = moments[:, obs].mean(axis=1)
    numerator = 3 * v * sites[0] - sites[1]
    q = numerator / v**2
    pi = sites[0] / sites[0].sum()
    root = numerator / numerator.sum()
    diff = root - pi
    inner = {key: cross(gram, obs) for key, gram in grams.items()}

    def q_square(g):
        return 9 * v2 * g[0] - 6 * v * g[1] + g[2]

    ss = inner["sites"]
    norm_q = q_square(ss)
    norm_sum = q_square(inner["total"])
    h = length**3 * norm_q / norm_sum
    rel_pi = (3 * v * ss[0] - ss[1])**2 / (norm_q * ss[0])
    # Geometry-only direct source and a prespecified concentration contrast.
    rel_w = q_square(inner["w"]) / (norm_q * (w @ w))
    scalars = dict(d=q.sum(), h=h, uniform_efficiency=1/h, pi_efficiency=rel_pi,
                   source_efficiency=rel_w, contrast_weight=diff @ (w / w.max()))
    modes = {k: q_square(g) / norm_q for k, g in inner.items() if isinstance(k, int)}
    return np.concatenate((list(scalars.values()), list(modes.values()), q, pi, root, diff)), list(scalars), list(modes)


def analyze(length):
    coords, w, variance, moments, installed = exact_four() if length == 4 else archive(length)
    labels, orbits = grouped_orbits(coords, length)
    for ids in orbits:
        moments[..., ids] = moments[..., ids].mean(axis=-1, keepdims=True)
    cutoffs = sorted({min(length - 1, k) for k in (0, 1, 2, 4, 8)})
    projections = make_projection(moments, coords, length, cutoffs)
    projections["w"] = (moments @ w)[..., None]
    grams = {k: chains_gram(groups) for k, groups in projections.items()}
    ci, ei = np.arange(len(variance)), np.arange(moments.shape[1])

    def run(c, e):
        return evaluate(length, w, variance, moments, grams, c, e)

    raw, names, modes = run(ci, ei)
    point = raw.copy()
    err = []
    for ids, calibration in ((ci, True), (ei, False)):
        if len(ids) == 1:
            err.append(np.zeros_like(point))
            continue
        removed = [ids[ids != i] for i in ids]
        deletes = np.stack([run(r, ei)[0] if calibration else run(ci, r)[0] for r in removed])
        mean = deletes.mean(axis=0)
        # Separate delete-one strata remove the remaining leading nonlinear ratio bias.
        point -= (len(ids) - 1) * (mean - raw)
        err.append(np.sqrt((len(ids) - 1) * ((deletes - mean)**2).mean(axis=0)))
    total_se = np.hypot(*err)
    assert np.isclose(point[0], point[len(names)+len(modes):len(names)+len(modes)+len(w)].sum())
    if length == 4:
        assert np.allclose(point[[1, 2, 3, 4, 5]], [16, 1/16, 1, 1, 0], atol=1e-12)
    scalar_rows = []
    for i, name in enumerate(names):
        scalar_rows.append(dict(L=length, statistic=name, estimate=point[i], se=total_se[i],
                                cal_se=err[0][i], spin_se=err[1][i], before_ratio_jackknife=raw[i]))
    # Score the particular previously installed FK direction out of sample, with its V fixed.
    fixed = 3 * variance.mean() * moments[0] - moments[1]
    placed = fixed @ (installed / np.linalg.norm(installed))
    pair = np.stack((np.outer(placed, placed), fixed @ fixed.T))

    def installed_efficiency(ids):
        parallel, whole = cross(pair, ids)
        return parallel / whole

    raw_installed = installed_efficiency(ei)
    installed_eff, installed_se = raw_installed, 0.
    if len(ei) > 1:
        deletes = np.array([installed_efficiency(ei[ei != i]) for i in ei])
        installed_eff -= (len(ei)-1) * (deletes.mean() - raw_installed)
        installed_se = np.sqrt((len(ei)-1) * np.var(deletes))
    scalar_rows.append(dict(L=length, statistic="installed_pi_given_calibration", estimate=installed_eff,
                            se=installed_se, cal_se="", spin_se=installed_se, before_ratio_jackknife=raw_installed))
    mode_rows = []
    for i, mode in enumerate(modes, start=len(names)):
        even = mode // 2 + 1
        mode_rows.append(dict(L=length, max_frequency_index=mode, modes=(mode+1)**3,
                              symmetry_adapted_modes=(mode+1)*even*(even+1)//2,
                              cumulative_fraction=point[i], se=total_se[i], cal_se=err[0][i], spin_se=err[1][i]))
    base = len(names) + len(modes)
    orbit_rows = []
    for label, ids in zip(labels, orbits):
        i = ids[0]
        row = dict(L=length, x=int(label[0]), transverse_min=int(label[1]), transverse_max=int(label[2]),
                   multiplicity=len(ids), raw_weight=w[i])
        for j, name in enumerate(("q", "pi", "q_over_d", "q_over_d_minus_pi")):
            position = base + j*len(w) + i
            row[name], row[name + "_se"] = point[position], total_se[position]
        orbit_rows.append(row)
    return scalar_rows, mode_rows, orbit_rows


if __name__ == "__main__":
    outputs = [[], [], []]
    for length in (4, 9, 17, 25):
        for rows, extra in zip(outputs, analyze(length)):
            rows.extend(extra)
    for name, rows in zip(("summary", "mode", "orbit"), outputs):
        write_csv(name, rows)
