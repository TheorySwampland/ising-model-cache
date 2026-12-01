# /// script
# dependencies = ["numpy"]
# ///
"""Evaluate five fixed fourth-cumulant contractions from archived zero-field frames."""
import csv
import itertools
from pathlib import Path

import numpy as np


OUT = Path(__file__).resolve().parents[1] / "output"
CASES = {"half_same": "HHHH", "side_same": "AAAA", "side_two_two": "AABB",
         "corner_same": "CCCC", "four_corners": "CDEF"}
PATTERNS = ["MMMM", "HMMM", "AMMM", "CMMM", *CASES.values()]


def key(labels):
    return "".join(sorted(labels))


def geometry(length, coords, w):
    indices, masks, directions = {}, [], []
    dy, dz = (2 * coords[:, 1:] + 1 - length).T
    for y, z in ((dy, dz), (dz, dy)):
        for sy, sz in itertools.product((-1, 1), repeat=2):
            u, v = sy*y, sz*z
            a, b = 10*u <= -length, 10*u >= length
            lo, hi = 10*v <= -length, 10*v >= length
            mask = dict(M=np.ones(len(w)), H=(u < 0) + .5*(u == 0), A=a, B=b,
                        C=a & lo, D=a & hi, E=b & lo, F=b & hi)
            direction = {}
            for name, values in mask.items():
                values = np.asarray(values, dtype=float)
                code = values.tobytes()
                if code not in indices:
                    indices[code] = len(masks)
                    masks.append(values*w)
                direction[name] = indices[code]
            directions.append(direction)
    names = sorted({key(p) for p in PATTERNS} |
                   {key(pair) for p in PATTERNS for pair in itertools.combinations(p, 2)})
    orbit = {n: sorted({tuple(sorted(d[c] for c in n)) for d in directions}) for n in names}
    count = {t: sum(masks[directions[0][t]] > 0) for t in "HAC"}
    return np.stack(masks, axis=1), orbit, count


def compress(spins, weights, orbit, prob=None):
    obs = spins @ weights
    values = []
    for tuples in orbit.values():
        x = sum(np.prod(obs[:, labels], axis=1) for labels in tuples) / len(tuples)
        values.append(x.mean() if prob is None else prob @ x)
    return values


def source(length):
    if length == 4:
        def rows(suffix):
            with (OUT / f"tilted-cube-probe-exact-{suffix}.csv").open() as fp:
                return [r for r in csv.DictReader(fp) if int(r["L"]) == 4]
        def midpoint(r, col):
            return .5*(float(r[col+"_lo"]) + float(r[col+"_hi"]))
        sites = sorted((r for r in rows("sites") if float(r["a_lo"]) > 0), key=lambda r: int(r["site"]))
        states = rows("states")
        coords = np.array([[int(r[c]) for c in ("x", "y", "z")] for r in sites])
        w = np.array([midpoint(r, "raw_weight") for r in sites])
        weights, orbit, count = geometry(length, coords, w)
        spins = np.array([[int(s) for s in r["spins"].split()] for r in states])
        prob = np.array([midpoint(r,"physical_mass") for r in states])
        assert abs(prob.sum()-1) < 1e-13
        return orbit, count, np.array([compress(spins, weights, orbit, prob)]), np.ones(1), np.array([0])
    with np.load(OUT / f"tilted-cube-probe-spin.L{length}.npz") as f:
        w = f["w"]
        weights, orbit, count = geometry(length, f["coords"], w)
        values, sizes, strata = [], [], []
        for j, name in enumerate(("cal_packed", "packed")):
            for g in f[name]:
                bits = np.unpackbits(g.reshape(-1, g.shape[-1]), axis=1, count=len(w), bitorder="little")
                values.append(compress(2*bits.astype(float)-1, weights, orbit))
                sizes.append(len(g))
                strata.append(j)
    return orbit, count, np.array(values), np.array(sizes), np.array(strata)


def statistics(orbit, groups, sizes):
    wt = sizes / sizes.sum()
    col = {n: groups[:, i] for i, n in enumerate(orbit)}
    avg = {n: wt @ a for n, a in col.items()}
    def cross(a, b):
        a, b = key(a), key(b)
        if len(wt) == 1:
            return avg[a]*avg[b]
        return (avg[a]*avg[b] - (wt*wt) @ (col[a]*col[b])) / (1-wt@wt)
    def neg4(p):
        a,b,c,d = p
        return cross(a+b,c+d)+cross(a+c,b+d)+cross(a+d,b+c)-avg[key(p)]
    full = neg4("MMMM")
    masses = {n: neg4(n+"MMM")/full for n in "HAC"}
    assert abs(masses["H"]-.5) < 1.e-11
    out = []
    for p in CASES.values():
        mass = masses[p[0]]
        gamma, independent = neg4(p)/full, mass**4
        out.append([gamma, mass, independent, gamma-independent, gamma/independent-1,
                    neg4(p)/cross("MM","MM")])
    return np.array(out)


def analyze(length):
    orbit, count, groups, sizes, strata = source(length)
    raw = statistics(orbit, groups, sizes)
    point, var = raw.copy(), np.zeros((2, *raw.shape))
    for s in (0, 1):
        ids = np.flatnonzero(strata == s)
        if len(ids) < 2:
            continue
        replicas = []
        for i in ids:
            keep = np.arange(len(groups)) != i
            # Keep the original relative frame weights of both chain cohorts.
            size = sizes[keep].astype(float)
            size[strata[keep] == s] *= len(ids)/(len(ids)-1)
            replicas.append(statistics(orbit, groups[keep], size))
        replicas = np.array(replicas)
        point -= (len(ids)-1)*(replicas.mean(axis=0)-raw)
        var[s] = (len(ids)-1)*replicas.var(axis=0)
    columns = ["gamma", "root_mass", "root_product", "difference", "relative_difference", "absolute_cumulant"]
    output = []
    for k,(case, pattern) in enumerate(CASES.items()):
        row = dict(L=length, contraction=case, one_window_sites=int(count[pattern[0]]))
        for j,n in enumerate(columns):
            row[n] = point[k,j]
            row[n+"_se"] = np.sqrt(var[:,k,j].sum())
        row["difference_cal_se"], row["difference_eval_se"] = np.sqrt(var[:,k,3])
        output.append(row)
    return output


if __name__ == "__main__":
    rows = [r for length in (4,9,17,25) for r in analyze(length)]
    with (OUT/"tilted-four-window-probe.csv").open("w",newline="") as fp:
        writer = csv.DictWriter(fp, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
