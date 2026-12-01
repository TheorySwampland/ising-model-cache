"""Reconstruct sparse overlap posteriors from the independent thermal-chain records."""

import argparse
import csv
import gzip
import itertools
import math
import os
from pathlib import Path

# All linear algebra is intentionally single-thread, including on Apple Accelerate.
for key in (
    "VECLIB_MAXIMUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "OMP_NUM_THREADS",
    "MKL_NUM_THREADS",
):
    os.environ[key] = "1"
import numpy as np

NAME = "sparse-overlap-probe"
RADS = (8, 16, 24)
ALL_RADS = (*RADS, 40)
CHAIN_COUNT = {8: 48, 16: 48, 24: 48, 40: 18}
BURN = {8: 256, 16: 512, 24: 768, 40: 640}
MSETS = (4, 8, 12)
BLOCKS, MASKS = 8, 4096
SIZE = {8: 6144, 16: 2048, 24: 640, 40: 72}
RAW = np.dtype(
    [("header", "<i4", (4,)), ("stats", "<f8", (4,)), ("moment", "<f8", (MASKS, 3))]
)
IDS = np.arange(MASKS, dtype=np.int32)
DEG = np.array([int(i).bit_count() for i in IDS])
SEEDS = (611271, 823737)


def csvwrite(path, rows):
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow(
                {
                    k: format(x, ".17g") if isinstance(x, (float, np.floating)) else x
                    for k, x in row.items()
                }
            )


def dump_raw(parts, out, radii):
    archive = {}
    for R in radii:
        b = np.concatenate(
            [np.fromfile(parts / f"r{R}-w{w}.raw", dtype=RAW) for w in (0, 1)]
        )
        assert len(b) == CHAIN_COUNT[R] * BLOCKS
        b = b[np.argsort(b["header"][:, 1] * BLOCKS + b["header"][:, 2])]
        header = b["header"].reshape(CHAIN_COUNT[R], BLOCKS, 4)
        assert np.all(header[:, :, 0] == R) and np.all(
            header[:, :, 1] == np.arange(CHAIN_COUNT[R])[:, None]
        )
        assert np.all(header[:, :, 2] == np.arange(BLOCKS)) and np.all(
            header[:, :, 3] == SIZE[R]
        )
        archive[f"moment{R}"] = b["moment"].reshape(CHAIN_COUNT[R], BLOCKS, MASKS, 3)
        archive[f"stats{R}"] = b["stats"].reshape(CHAIN_COUNT[R], BLOCKS, 4)
    np.savez_compressed(out / f"{NAME}.block.npz", **archive)


def walsh(x):
    """Unnormalised symmetric Walsh transform, last dimension = sign masks."""
    x = np.asarray(x, dtype=float).copy()
    n = x.shape[-1]
    h = 1
    while h < n:
        a = x.reshape(-1, n // (2 * h), 2, h)
        left = a[:, :, 0, :].copy()
        a[:, :, 0, :] = left + a[:, :, 1, :]
        a[:, :, 1, :] = left - a[:, :, 1, :]
        h *= 2
    return x


def positions(R):
    return [
        (x, y, z)
        for x in (R // 4, 3 * R // 4)
        for y in (-R // 2, R // 2)
        for z in (-R // 4, R // 4)
    ] + [(x, 0, z) for x in (R // 4, 3 * R // 4) for z in (-R // 4, R // 4)]


def reflections():
    qs = positions(8)
    maps = []
    for sy, sz in itertools.product((1, -1), repeat=2):
        perm = [qs.index((x, sy * y, sz * z)) for x, y, z in qs]
        maps.append(sum(((IDS >> i) & 1) << j for i, j in enumerate(perm)))
    return maps


MAPS = reflections()


def symmetrize(x):
    return sum(x[:, idx, :] for idx in MAPS) / len(MAPS)


class Layer:
    """Sufficient totals for products of moments with all replica indices distinct."""

    def __init__(self, p):
        g, v, w = p[:, :, 0], p[:, :, 1], p[:, :, 2]
        V = w[:, :1]
        self.features = np.stack(
            (g, v, w, g * g, v * v, w * g, g * V, g * g * V), axis=1
        )

    def panel(self, ids):
        n = len(ids)
        g, v, w, g2, v2, wg, gv, g2v = self.features[ids].sum(axis=0)
        V = w[0]
        d = (g * g - g2) / (n * (n - 1))
        prod = (v * v - v2) / (n * (n - 1))
        cs = (w * g - wg) / (n * (n - 1)) - (
            g * g * V - g2 * V - 2 * gv * g + 2 * g2v
        ) / (n * (n - 1) * (n - 2))
        assert abs(d[0] - 1) < 1e-12 and abs(cs[0]) < 1e-11
        d[0] = 1
        cs[0] = 0
        prod[0] = 0
        return np.array((d, cs, prod))

    def plugin(self, ids):
        g, v, w = self.features[ids, :3, :].mean(axis=0)
        return np.array((g * g, g * (w - w[0] * g), v * v))


def panel_ids(n):
    # Assign an ordered/iid pair together, so each fixed panel is start-balanced.
    assert n % 6 == 0
    for seed in SEEDS:
        pairs = np.random.default_rng(seed).permutation(n // 2)
        yield [
            np.sort(np.column_stack((2 * j, 2 * j + 1)).ravel())
            for j in np.array_split(pairs, 3)
        ]


def subset_bases(m):
    n = 1 << m
    return [np.r_[0, np.where(DEG[:n] == 2)[0]], np.where(DEG[:n] == 1)[0]]


BASES = {m: subset_bases(m) for m in MSETS}


def minimize(d):
    low = float(np.min(d))
    if low <= 0:
        raise RuntimeError(f"negative sparse-data sign density {low}")
    return low


def regress(dhat, nhat, basis):
    G = dhat[np.bitwise_xor.outer(basis, basis)]
    return np.linalg.solve(G, nhat[basis])


def forecast(beta, base, n):
    v = np.zeros(n)
    v[base] = beta
    return walsh(v)


def inner_fold(group, train, m):
    """A/B crossed marked numerators, C independent law, two panels for held-out forecasts."""
    n = 1 << m
    a, b, c = [p[:, :n] for p in group]
    tr = train[:, :n]
    D, NH, NP = walsh(c)
    Dt, ht, pt = walsh(tr)
    minimize(D)
    minimize(Dt)
    targets = [("H", 1, NH, ht), ("P", 2, NP, pt)]
    out = {}
    for (name, k, test_num, fit_num), basis in zip(targets, BASES[m]):
        A, B = walsh(a[k]), walsh(b[k])
        full = np.mean(A * B / D)
        ba = regress(c[0], a[k], basis)
        bb = regress(c[0], b[k], basis)
        quadratic = (a[k, basis] @ bb + b[k, basis] @ ba) / 2
        ra = A / D - forecast(ba, basis, n)
        rb = B / D - forecast(bb, basis, n)
        excess = np.mean(D * ra * rb)
        if abs((full - quadratic) - excess) > 1e-14:
            raise RuntimeError("quadratic complement mismatch")
        next_masks = np.where(DEG[:n] == (4 if name == "H" else 3))[0]
        lead_a = a[k, next_masks].copy()
        lead_b = b[k, next_masks].copy()
        for j in basis:
            if j == 0:
                continue
            relevant = (next_masks & j) == j
            drest = c[0, next_masks[relevant] ^ j]
            lead_a[relevant] -= a[k, j] * drest
            lead_b[relevant] -= b[k, j] * drest
        leading = lead_a @ lead_b
        ft = fit_num / Dt
        f2 = forecast(regress(tr[0], tr[k], basis), basis, n)

        def score(f):
            return np.mean(2 * test_num * f - D * f * f)

        sf, s2 = score(ft), score(f2)
        out.update(
            {
                (name, "full"): full,
                (name, "quadratic"): quadratic,
                (name, "gain"): excess,
                (name, "fair_receiver"): np.mean(A * B / (D * D)),
                (name, "fair_numerator"): a[k] @ b[k],
                (name, "leading_gain"): leading,
                (name, "cv_full"): sf,
                (name, "cv_quadratic"): s2,
                (name, "cv_gain"): np.mean((ft - f2) * (2 * test_num - D * (ft + f2))),
            }
        )
    out.update(
        {
            ("law", "chi2"): a[0, 1:] @ b[0, 1:],
            ("law", "tv_cv"): np.mean(np.sign(Dt - 1) * (D - 1)) / 2,
        }
    )
    return out


def analyze_once(lay, rawstats, ids, members, radii_m=MSETS):
    allmom = lay.panel(ids)
    plugin = lay.plugin(ids)
    st = rawstats[ids].mean(axis=0)
    V, MF, chi, rawF = st
    common = {
        ("source", "V"): V,
        ("source", "fourth_normalized"): MF / V**2,
        ("source", "chi"): chi,
        ("source", "color_minus_direct_fourth"): (MF - rawF) / V**2,
    }
    res = {}
    for m in radii_m:
        n = 1 << m
        d = walsh(allmom[0, :n])
        dp = walsh(plugin[0, :n])
        minimize(dp)
        res.update({(m, *k): v for k, v in common.items()})
        res.update(
            {
                (m, "law", "tv"): np.abs(d - 1).mean() / 2,
                (m, "law", "min_density"): minimize(d),
                (m, "law", "max_density"): max(d),
                (m, "law", "pair_chi2"): np.sum(plugin[0, :n][DEG[:n] == 2] ** 2),
            }
        )
        for name, k in (("H", 1), ("P", 2)):
            pv = walsh(plugin[k, :n])
            res[m, name, "naive_plugin"] = np.mean(pv * pv / dp) / V**2
    fns = {}
    for rawpart in members:
        panels = [np.intersect1d(x, ids, assume_unique=True) for x in rawpart]
        mom = [lay.panel(i) for i in panels]
        for i in range(3):
            a = (i + 1) % 3
            b = (i + 2) % 3
            train = lay.panel(np.union1d(panels[a], panels[b]))
            for m in radii_m:
                fold = inner_fold((mom[a], mom[b], mom[i]), train, m)
                for (target, obs), value in fold.items():
                    fns[m, target, obs] = fns.get((m, target, obs), 0.0) + value
    count = 3 * len(members)
    for (m, target, obs), v in fns.items():
        res[m, target, obs] = v / count / (V**2 if target != "law" else 1)
    for m in radii_m:
        for target, total in (("H", MF / V**2 - 1), ("P", 1)):
            res[m, target, "variance_fraction"] = res[m, target, "full"] / total
            res[m, target, "gain_fraction"] = (
                res[m, target, "gain"] / res[m, target, "full"]
            )
            res[m, target, "remaining_variance"] = total - res[m, target, "full"]
        predicted = res[m, "P", "full"] - res[m, "H", "full"]
        res[m, "signed", "explained_covariance"] = predicted
        res[m, "signed", "remaining_covariance"] = (3 - MF / V**2) / 2 - predicted
    return res


def pack_energy(block, stats):
    p = symmetrize(block.mean(axis=1))
    s = stats.mean(axis=1)
    assert (
        np.max(abs(p[:, 0, 0] - 1)) < 1e-12
        and np.max(abs(p[:, 0, 2] - s[:, 0])) < 1e-12
    )
    lay = Layer(p)
    ids = np.arange(len(p))
    members = list(panel_ids(len(p)))
    ans = analyze_once(lay, s, ids, members)
    jk = [analyze_once(lay, s, np.delete(ids, j), members) for j in ids]

    def summary(k):
        dels = np.array([z[k] for z in jk])
        return dict(
            estimate=ans[k],
            chain_se=dels.std(ddof=1) * (len(jk) - 1) / np.sqrt(len(jk)),
            jackknife_bias=(len(jk) - 1) * (dels.mean() - ans[k]),
        )

    return {k: summary(k) for k in ans}, p, s


def publish_signs(R, p, s, outfiles):
    ids = np.arange(len(p))
    layer = Layer(p)
    moments_hdr, signs_hdr = outfiles

    def full(ii):
        V = s[ii, 0].mean()
        coeff = layer.panel(ii)
        coeff[1:] /= V
        raw = p[ii].mean(axis=0)
        return coeff, raw

    coeff, raw = full(ids)
    delete = [full(np.delete(ids, i)) for i in ids]

    def js(b):
        return b.std(axis=0, ddof=1) * (len(ids) - 1) / np.sqrt(len(ids))

    rawse = js(np.array([r for c, r in delete]))
    cse = js(np.array([c for c, r in delete]))
    for i in IDS:
        moments_hdr.writerow(
            [R, int(i), int(DEG[i]), *raw[i], *rawse[i], *coeff[:, i], *cse[:, i]]
        )
    for m in MSETS:
        n = 1 << m

        def profiles(c):
            a = walsh(c[:, :n])
            a[1:] /= a[:1]
            return a

        pred = profiles(coeff)
        err = js(np.array([profiles(c) for c, r in delete]))
        for z in range(n):
            signs_hdr.writerow([R, m, z, *pred[:, z], *err[:, z]])


def diagnostics(R, block, stats):
    # Each entry of this vector is a mean over correlated spatial orientations of one whole block.
    pair = DEG == 2
    one = DEG == 1
    avg_g = block[:, :, :, 0][:, :, pair].mean(axis=2)
    avg_v = block[:, :, :, 1][:, :, one].mean(axis=2)
    avg_w = block[:, :, :, 2][:, :, pair].mean(axis=2)
    V = stats[:, :, 0].mean()
    qbar = avg_g.mean()
    measures = {
        "source_V": stats[:, :, 0],
        "source_four": stats[:, :, 1],
        "box_chi": stats[:, :, 2],
        "query_pair_moment": avg_g,
        "source_query_single": avg_v,
        "connected_source_square_pair": avg_w - V * avg_g - qbar * (stats[:, :, 0] - V),
        "FK_minus_sampled_source_four": stats[:, :, 1] - stats[:, :, 3],
    }
    out = []
    for name, x in measures.items():
        row = dict(radius=R, observable=name)
        cs = x.mean(axis=1)
        for label, data in (
            ("late_minus_early", x[:, 4:].mean(axis=1) - x[:, :4].mean(axis=1)),
            ("ordered_minus_iid", cs[::2] - cs[1::2]),
            ("all", cs),
        ):
            row[label] = data.mean()
            row[label + "_se"] = data.std(ddof=1) / np.sqrt(len(data))
        out.append(row)
    return out


def wick_bounds(R, p, s):
    """Compute pair-input bounds from all matchings and the local energy floor."""
    V = s[:, 0]
    ff = p.mean(axis=0)
    # Compute the estimates and every chain deletion together.
    g = np.vstack([ff[:, 0], (len(p) * ff[:, 0] - p[:, :, 0]) / (len(p) - 1)])
    v = np.vstack([ff[:, 1], (len(p) * ff[:, 1] - p[:, :, 1]) / (len(p) - 1)])
    norm = np.r_[V.mean(), (V.sum() - V) / (len(V) - 1)]
    rho = v[:, 1 << np.arange(12)] / np.sqrt(norm[:, None])
    W = np.zeros_like(g)
    lo = np.zeros_like(g)
    W[:, 0] = 1
    lo[:, 0] = 1
    for d in np.where((DEG > 0) & (DEG % 2 == 0))[0]:
        i = (int(d) & -int(d)).bit_length() - 1
        rest = int(d) ^ (1 << i)
        pairs = np.array([1 << j for j in range(i + 1, 12) if rest & (1 << j)])
        A = g[:, (1 << i) ^ pairs]
        W[:, d] = (A * W[:, rest ^ pairs]).sum(axis=1)
        lo[:, d] = (A * lo[:, rest ^ pairs]).max(axis=1)
    U = np.zeros_like(g)
    P = np.zeros_like(g)
    for i in range(12):
        bit = 1 << i
        odd = IDS[((IDS & bit) > 0) & ((DEG % 2) == 1)]
        P[:, odd] += rho[:, i, None] * W[:, odd ^ bit]
        for j in range(i):
            bj = 1 << j
            even = IDS[((IDS & bit) > 0) & ((IDS & bj) > 0) & (DEG % 2 == 0)]
            U[:, even] += 2 * (rho[:, i] * rho[:, j])[:, None] * W[:, even ^ bit ^ bj]
    H = W * (W - lo + U)
    P *= P
    out = []
    for m in MSETS:
        n = 1 << m
        dmax = W[:, :n] ** 2
        dmax[:, 0] = 0
        floor = np.maximum(
            1 - dmax.sum(axis=1), (1 - np.tanh(6 * 0.221654626) ** 2) ** m
        )
        for name, arr in (("H", H), ("P", P)):
            A = arr[:, :n]
            mask = IDS[:n]
            bound = A.copy()
            bound[:, DEG[:n] <= 2] = 0
            low = np.where(DEG[:n] == (2 if name == "H" else 1))[0]
            for j in low:
                bound += A[:, j, None] * dmax[:, mask ^ j]

            def emit(what, x):
                out.append(
                    dict(
                        radius=R,
                        m=m,
                        target=name,
                        quantity=what,
                        estimate=x[0],
                        chain_se=x[1:].std(ddof=1) * (len(p) - 1) / np.sqrt(len(p)),
                    )
                )

            max_site = g[:, IDS[:n][DEG[:n] == 2]].max(axis=1)
            max_source = (rho[:, :m] ** 2).max(axis=1)
            emit("max_distinct_query_pair", max_site)
            emit("max_squared_source_query", max_source)
            emit("e", np.maximum(max_site, max_source))
            emit("law_density_floor", floor)
            emit("full_pair_bound", (A * A).sum(axis=1) / floor)
            emit("gain_pair_bound", (bound * bound).sum(axis=1) / floor)
    return out


def table_check():
    vertices = [(i, j, k) for i in range(2) for j in range(2) for k in range(2)]
    edges = [
        (i, j)
        for i, x in enumerate(vertices)
        for j, y in enumerate(vertices[:i])
        if sum(abs(a - b) for a, b in zip(x, y)) == 1
    ]
    spin = 1 - 2 * ((np.arange(256)[:, None] >> np.arange(8)) & 1)
    S = np.array([1, 3, 5, 7])
    w = np.array([0.32, 0, 0.19, 0, 0.49, 0, 0, 0])
    M = spin @ w
    signs = spin[:, S]
    basis = np.ones((len(M), 16))
    mask = np.arange(16)
    for i in range(4):
        basis[:, (mask & (1 << i)) > 0] *= signs[:, i, None]
    rnd = np.random.default_rng(356217)
    raw = rnd.uniform(0.1, 0.8, (7, 16, 3))
    raw[:, 0, 0] = 1
    raw[:, 0, 1] = 0
    tab_u = Layer(raw).panel(np.arange(7))
    for D in range(1, 16):
        g, v, w = raw[:, D, :].T
        V0 = raw[:, 0, 2]
        ab = list(itertools.permutations(range(7), 2))
        abc = list(itertools.permutations(range(7), 3))
        brute = [
            np.mean([g[i] * g[j] for i, j in ab]),
            np.mean([w[i] * g[j] for i, j in ab])
            - np.mean([g[i] * g[j] * V0[k] for i, j, k in abc]),
            np.mean([v[i] * v[j] for i, j in ab]),
        ]
        assert max(abs(tab_u[:, D] - brute)) < 2e-14
    print("distinct-chain pair and triple formulas agree with ordered enumeration")
    for beta in (0, 0.221654626):
        mass = np.exp(beta * sum(spin[:, i] * spin[:, j] for i, j in edges))
        mass /= mass.sum()
        V = mass @ M**2
        gf = mass @ basis
        v = (mass * M) @ basis
        w2 = (mass * M * M) @ basis
        coeff = np.array((gf * gf, (w2 / V - gf) * gf, v * v / V))
        profiles = walsh(coeff)
        # Physically tabulate all 65,536 independent replica pairs including true source labels.
        groups = ((signs[:, :, None] * signs.T[None, :, :]) < 0).astype(int)
        data = np.tensordot(groups, 1 << np.arange(4), axes=(1, 0))
        mass2 = np.outer(mass, mass)
        direct = np.array(
            [
                16
                * np.bincount(
                    data.ravel(), weights=(mass2 * value).ravel(), minlength=16
                )
                for value in (
                    np.ones_like(mass2),
                    ((M * M / V - 1)[:, None]),
                    np.outer(M, M) / V,
                )
            ]
        )
        assert np.max(np.abs(profiles - direct)) < 2e-12
        tab = np.array([gf * gf, (w2 - V * gf) * gf, v * v])
        trial = inner_fold((tab, tab, tab), tab, 4)
        # Eight independent, unqueried dummy signs let the four physical labels share
        # the production routine's full twelve-index matching tables.
        padding = np.zeros((6, MASKS, 3))
        padding[:, :16, :] = np.stack((gf, v, w2), axis=1)
        inputs = np.tile((V, mass @ M**4, 0.0, 0.0), (6, 1))
        bounds = {
            (r["target"], r["quantity"]): r["estimate"]
            for r in wick_bounds(8, padding, inputs)
            if r["m"] == 4
        }
        for name, k in (("H", 1), ("P", 2)):
            a = direct[k] / direct[0]
            d = direct[0]
            assert abs(trial[name, "full"] / V**2 - np.mean(d * a * a)) < 2e-12
            assert abs(trial[name, "cv_full"] - trial[name, "full"]) < 2e-12
            assert trial[name, "gain"] > -1e-15
            assert trial[name, "full"] / V**2 <= bounds[name, "full_pair_bound"] + 1e-13
            assert trial[name, "gain"] / V**2 <= bounds[name, "gain_pair_bound"] + 1e-13
            if beta == 0:
                assert np.max(np.abs(a)) < 1e-13
        print(
            f"cube_all_65536_replica_pairs beta={beta:.9f} m=4 normalization, projections and pair-input bounds pass"
        )


def summarize(out, radii):
    energy = []
    diag = []
    bounds = []
    source = []
    law = []
    numbers = []
    geometry = []
    with (
        np.load(out / f"{NAME}.block.npz") as raw,
        gzip.open(out / f"{NAME}.moment.csv.gz", "wt", newline="") as mf,
        gzip.open(out / f"{NAME}.posterior.csv.gz", "wt", newline="") as pf,
    ):
        mw, pw = csv.writer(mf), csv.writer(pf)
        mw.writerow(
            (
                "radius",
                "mask",
                "degree",
                "g",
                "v",
                "w",
                "g_se",
                "v_se",
                "w_se",
                "density_coeff",
                "H_coeff",
                "P_coeff",
                "density_coeff_se",
                "H_coeff_se",
                "P_coeff_se",
            )
        )
        pw.writerow(
            (
                "radius",
                "m",
                "minus_sign_mask",
                "density_vs_fair",
                "H_posterior",
                "P_posterior",
                "density_se",
                "H_se",
                "P_se",
            )
        )
        for R in radii:
            block = raw[f"moment{R}"]
            stats = raw[f"stats{R}"]
            rows, p, s = pack_energy(block, stats)
            for (m, target, observable), row in rows.items():
                if target == "source":
                    continue
                view = dict(
                    radius=R,
                    side=2 * R + 1,
                    m=m,
                    target=target,
                    quantity=observable,
                    **row,
                )
                (law if target == "law" else energy).append(view)

            def se(x):
                return x.std(ddof=1) / np.sqrt(len(x))

            v = s[:, 0]
            mfour = s[:, 1]
            chi = s[:, 2]
            N = (2 * R + 1) ** 3
            V = v.mean()
            Y4 = mfour.mean() / V**2
            X = chi.mean()
            source.append(
                dict(
                    radius=R,
                    side=2 * R + 1,
                    sites=N,
                    source_V=V,
                    source_V_se=se(v),
                    box_chi=X,
                    box_chi_se=se(chi),
                    J=X * X / N,
                    J_se=2 * X * se(chi) / N,
                    Y4=Y4,
                    Y4_se=se((mfour - Y4 * V * 2 * v) / V**2),
                    H_variance=Y4 - 1,
                    P_variance=1,
                    chains=CHAIN_COUNT[R],
                    blocks=BLOCKS,
                    retained_sweeps=CHAIN_COUNT[R] * BLOCKS * SIZE[R],
                )
            )
            for j, (x, y, z) in enumerate(positions(R)):
                vi = p[:, 1 << j, 1]
                r = vi.mean() / math.sqrt(V)
                influence = vi / math.sqrt(V) - r * v / (2 * V)
                geometry.append(
                    dict(
                        radius=R,
                        side=2 * R + 1,
                        index=j,
                        x=x,
                        y=y,
                        z=z,
                        first_budget=4 if j < 4 else 8 if j < 8 else 12,
                        source_query_correlation=r,
                        chain_se=se(influence),
                        product_single_coefficient=r * r,
                    )
                )
            publish_signs(R, p, s, (mw, pw))
            diag.extend(diagnostics(R, block, stats))
            bounds.extend(wick_bounds(R, p, s))
            for m in MSETS:
                for name in ("H", "P"):
                    row = {"radius": R, "side": 2 * R + 1, "m": m, "target": name}
                    for q in (
                        "full",
                        "quadratic",
                        "gain",
                        "cv_full",
                        "cv_gain",
                        "fair_receiver",
                        "leading_gain",
                        "naive_plugin",
                    ):
                        a = rows[m, name, q]
                        row[q] = a["estimate"]
                        row[q + "_se"] = a["chain_se"]
                    numbers.append(row)
            print("finished independent-chain reductions", R, flush=True)
    for suffix, rows in (
        ("energy", energy),
        ("summary", numbers),
        ("law", law),
        ("source", source),
        ("diagnostic", diag),
        ("bound", bounds),
        ("geometry", geometry),
    ):
        csvwrite(out / f"{NAME}.{suffix}.csv", rows)


def draw(out):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    with (out / f"{NAME}.summary.csv").open() as f:
        rows = list(csv.DictReader(f))
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.45), constrained_layout=True)
    for ax, (target, title) in zip(
        axes,
        (
            ("H", "Single-layer magnetization square"),
            ("P", "Product of layer magnetizations"),
        ),
    ):
        for m, color, marker in (
            (4, "#376393", "o"),
            (8, "#b36918", "s"),
            (12, "#16745a", "^"),
        ):
            rr = [
                r
                for r in rows
                if r["target"] == target
                and int(r["m"]) == m
                and int(r["radius"]) in RADS
            ]
            ax.errorbar(
                [int(r["side"]) for r in rr],
                [float(r["full"]) for r in rr],
                yerr=[2 * float(r["full_se"]) for r in rr],
                color=color,
                marker=marker,
                lw=1.4,
                ms=4.5,
                capsize=3,
                label=f"{m} query sites",
            )
        ax.set_yscale("log")
        ax.set_xlabel("Free box side length")
        ax.set_title(title, fontsize=11)
        ax.set_xticks([17, 33, 49])
        ax.grid(axis="y", which="major", color="#d8dbe1", lw=0.55)
        ax.spines[["right", "top"]].set_visible(False)
    axes[0].set_ylabel("Variance explained by all queried signs")
    axes[1].legend(frameon=False, fontsize=8)
    fig.savefig(out / f"{NAME}.png", dpi=180)
    plt.close(fig)


def prior_seconds(parts, radii):
    import re

    rows = []
    for R in radii:
        for w in (0, 1):
            note = (parts / f"r{R}-w{w}.cpu").read_text()
            sec = float(re.search(r"CPU=([0-9.]+)", note).group(1))
            rows.append(
                dict(
                    radius=R,
                    side=2 * R + 1,
                    first_chain=CHAIN_COUNT[R] // 2 * w,
                    single_core_seconds=sec,
                )
            )
    return rows


def run_chains(parts, binary, radii):
    import subprocess
    from concurrent.futures import ThreadPoolExecutor

    parts.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=2) as pool:
        for R in radii:
            cap = None
            if R == 40:
                used = sum(r["single_core_seconds"] for r in prior_seconds(parts, RADS))
                cap = int((4320 - 90 - used) // 2)
                if cap <= 0:
                    raise RuntimeError("no supplemental CPU allowance")

            def worker(w):
                count = CHAIN_COUNT[R] // 2
                target = parts / f"r{R}-w{w}.raw"
                cpu = parts / f"r{R}-w{w}.cpu"
                if target.exists():
                    raise FileExistsError(f"choose an empty parts directory: {target}")
                args = [
                    str(binary),
                    "sample",
                    str(R),
                    str(count * w),
                    str(count),
                    str(BURN[R]),
                    str(BLOCKS),
                    str(SIZE[R]),
                    str(target),
                ]
                if cap is not None:
                    args = [
                        "sh",
                        "-c",
                        'ulimit -t "$1"; shift; exec "$@"',
                        "sparse-cpu-cap",
                        str(cap),
                        *args,
                    ]
                with cpu.open("w") as f:
                    subprocess.run(args, check=True, stderr=f)

            list(pool.map(worker, (0, 1)))


def cost(parts, out):
    csvwrite(out / f"{NAME}.cost.csv", prior_seconds(parts, ALL_RADS))


def report(out):
    def read(which):
        with (out / f"{NAME}.{which}.csv").open() as f:
            return list(csv.DictReader(f))

    def entry(tab, R, m, target, quantity):
        return next(
            r
            for r in tab
            if int(r["radius"]) == R
            and int(r["m"]) == m
            and r["target"] == target
            and r["quantity"] == quantity
        )

    def fmt(val, se, digits=3):
        val, se = float(val), float(se)
        e = int(math.floor(math.log10(max(abs(val), se, 1e-100))))
        if -2 <= e <= 2:
            return f"{val:.{max(0, digits - e)}f} ± {se:.{max(0, digits - e)}f}"
        expr = str(e).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))
        return f"({val / 10**e:.{digits}f} ± {se / 10**e:.{digits}f}) × 10{expr}"

    e, law, src, bound, costs = [
        read(q) for q in ("energy", "law", "source", "bound", "cost")
    ]

    def met(tab, R, m, t, q):
        r = entry(tab, R, m, t, q)
        return fmt(r["estimate"], r["chain_se"])

    ef = lambda R, m, t, q: met(e, R, m, t, q)
    lf = lambda R, m, q: met(law, R, m, "law", q)
    bf = lambda R, m, t, q: met(bound, R, m, t, q)
    rows = []
    put = rows.append
    put("# 扩大三维自由盒中的远窗稀硬重叠查询")
    put("")
    put(
        f"在主计划的 49³ 自由盒，十二枚远窗符号对两层磁化之积解释的方差为 **{ef(24, 12, 'P', 'full')}**，对单层磁化平方为 **{ef(24, 12, 'H', 'full')}**。每次只读两份原自旋在同一指定格点上的乘积。平方目标的最优二次预测与乘积目标的最优一次预测已分别取得这两个方差的大部分。[完整结果和交叉检验](sparse-overlap-probe.energy.csv)"
    )
    put("")
    extra = next(r for r in src if int(r["radius"]) == 40)
    put(
        f"独立补充的 81³ 盒有 531,441 个格点，实测整盒 J 为 **{fmt(extra['J'], extra['J_se'])}**。十二枚查询对乘积解释的方差仍为 {ef(40, 12, 'P', 'full')}。这个较短的热窗对单层平方的解释方差只有约 1.5 个标准误。"
    )
    put("")
    put("![两个磁化目标的远窗预测随物理盒扩大的变化](sparse-overlap-probe.png)")
    put("")
    put("误差棒为两个独立整链标准误。三种查询数组嵌套，使用同一批无色热图。")
    put("")
    put("## 十二个位置和磁化归一")
    put("")
    put(
        r"计算在 \([-R,R]^3\) 的自由边界最近邻 Ising 模型上，取数值逆温度 \(\beta_*=0.221654626\)。源的中心为 \((-R/2,0,0)\)，半径为 \(R/2\)。单位化距离 \(s<1\) 时权重为 \(\exp(1-1/(1-s^2))\)，在球外取零。将权重总和归一为一，所得磁化记为 \(M\)，\(V=EM^2,\ Y=M/\sqrt V\)。目标为 \(H=Y_\sigma^2-1\)、\(P=Y_\sigma Y_\tau\)。两层原热样本独立。"
    )
    put("")
    put(
        r"先查 \((R/4,\pm R/2,\pm R/4)\) 的四点，再查 \((3R/4,\pm R/2,\pm R/4)\) 的四点，最后加入两个 \(x\) 平面上 \(y=0,z=\pm R/4\) 的四点。任意两查询点至少相距 \(R/2\)，查询窗与源支集至少相距 \(R/4\)。从 4 到 8 枚时增加的一组更远，从 8 到 12 枚时加入了靠近横向中央的点。三个固定查询数各自跨越全部盒长。[查询位置及对源的单点关联](sparse-overlap-probe.geometry.csv)"
    )
    put("")
    put(
        r"\(\chi=\mathrm{Var}(\sum_x\sigma_x)/(2R+1)^3\) 是整盒自由磁化率，\(J=\chi^2/(2R+1)^3\)。每个估计都同时传播源标尺的热误差。"
    )
    put("")
    put("| 盒边长 | 原源方差 V | 整盒 χ | 整盒 J | H 的方差 |")
    put("|---:|---:|---:|---:|---:|")
    for r in src:
        if int(r["radius"]) not in RADS:
            continue
        put(
            f"| {r['side']} | {fmt(r['source_V'], r['source_V_se'], 4)} | {fmt(r['box_chi'], r['box_chi_se'], 4)} | {fmt(r['J'], r['J_se'], 4)} | {fmt(r['H_variance'], r['Y4_se'], 4)} |"
        )
    put("")
    put(
        r"所有盒的 \(\operatorname{Var}P=1\)。下列数值均为预测的实际方差，\(H\) 的解释比例可用表中对应的 \(\operatorname{Var}H\) 换算。[源归一及抽样规模](sparse-overlap-probe.source.csv)"
    )
    put("")
    put("## 真实完整后验与二次预测")
    put("")
    put(
        r"令 \(F(z)=E[H\mid U=z]\) 或 \(E[P\mid U=z]\)，\(F_2\) 是在真实资料律中最优的至多二次多项式。\(\Delta=E[(F-F_2)^2]\) 正好是再给全部非线性预测所增加的解释方差。误差为一个整链标准误。"
    )
    put("")
    put("| 盒边长 | 查询数 | H 完整解释方差 | H 的 Δ | P 完整解释方差 | P 的 Δ |")
    put("|---:|---:|---:|---:|---:|---:|")
    for R in RADS:
        for m in MSETS:
            put(
                f"| {2 * R + 1} | {m} | {ef(R, m, 'H', 'full')} | {ef(R, m, 'H', 'gain')} | {ef(R, m, 'P', 'full')} | {ef(R, m, 'P', 'gain')} |"
            )
    put("")
    put(
        f"在 49³、十二枚查询时，把预测器用另外两组热链训练、再用留出的独立一组评价，平方目标新增的变分得分为 {ef(24, 12, 'H', 'cv_gain')}，乘积目标为 {ef(24, 12, 'P', 'cv_gain')}。两个分子独立取样，并在未参加训练的数据上计分，可避免把热噪声的平方当成信号。[含朴素代入和留出误差的对照](sparse-overlap-probe.summary.csv)"
    )
    put("")
    put(
        f"49³ 盒的十二位资料在真实边际下做最优低次回归，平方目标给出 {ef(24, 12, 'H', 'quadratic')}，乘积目标给出 {ef(24, 12, 'P', 'quadratic')}。允许任意非线性后，新增部分分别占完整解释方差的 {ef(24, 12, 'H', 'gain_fraction')} 和 {ef(24, 12, 'P', 'gain_fraction')}。由两项方差之差得到真实平方源预测的有符号协方差 {ef(24, 12, 'signed', 'explained_covariance')}。[真实资料律下的回归、协方差和比例](sparse-overlap-probe.energy.csv)"
    )
    put("")
    htest = entry(e, 24, 12, "H", "cv_gain")
    ptest = entry(e, 24, 12, "P", "cv_gain")
    put(
        f"在十二位查询的留出热链上，49³ 平方目标的高阶增益只有 {float(htest['estimate']) / float(htest['chain_se']):.2f} 个标准误，乘积为 {float(ptest['estimate']) / float(ptest['chain_se']):.1f} 个标准误。对平方的完整预测与对其极小高阶增量，当前抽样精度相差很大。"
    )
    put("")
    put("## 与独立公平符号的比较")
    put("")
    put(
        "独立公平签与物理源独立搭配时，两项目标的最佳解释方差都精确为零。下表把真实硬符号的整个边际分布同独立公平乘积律比较。若输入改用公平签却仍采用真实资料训练的接收器，其输出有表末两列的均方，输出与目标的协方差为零。"
    )
    put("")
    put(
        "| 十二枚的盒边长 | 与公平底的总变差 | 与公平底的卡方 | 公平输入时 H 接收器的均方 | 公平输入时 P 接收器的均方 |"
    )
    put("|---:|---:|---:|---:|---:|")
    for R in RADS:
        put(
            f"| {2 * R + 1} | {lf(R, 12, 'tv')} | {lf(R, 12, 'chi2')} | {ef(R, 12, 'H', 'fair_receiver')} | {ef(R, 12, 'P', 'fair_receiver')} |"
        )
    put("")
    put(
        f"49³ 盒的十二位边际相对公平底的最小密度估为 {lf(24, 12, 'min_density')}。用一批热链选取分辨真实资料与公平底的检验函数，再用独立链评估，总变差的这一变分下界估为 {lf(24, 12, 'tv_cv')}。[全部边际检验](sparse-overlap-probe.law.csv) · [各签配置的概率密度、两个后验及误差](sparse-overlap-probe.posterior.csv.gz)"
    )
    put("")
    put("## 有限图能保证的次数")
    put("")
    put(
        r"令 \(e\) 为不同查询点两点函数的最大值与 \((E[Y\sigma_i])^2\) 的最大值中较大者。固定查询数时，铁磁配对上盖和真资料分母给出乘积的完整解释方差为 \(O_m(e^2)\)，高于二次的收益为 \(O_m(e^6)\)，平方对应为 \(O_m(e^4)\) 与 \(O_m(e^8)\)。只需成对输入即可计算有限上盖。首项需三点或四点原自旋与源的联合矩。"
    )
    put("")
    put(
        "| 十二枚的盒边长 | H 的 Δ 首项 | H 的 Δ 成对上盖 | P 的 Δ 首项 | P 的 Δ 成对上盖 |"
    )
    put("|---:|---:|---:|---:|---:|")
    for R in RADS:
        put(
            f"| {2 * R + 1} | {ef(R, 12, 'H', 'leading_gain')} | {bf(R, 12, 'H', 'gain_pair_bound')} | {ef(R, 12, 'P', 'leading_gain')} | {bf(R, 12, 'P', 'gain_pair_bound')} |"
        )
    put("")
    put(
        r"界对真实总体参数严格成立。表中的上盖使用模拟的成对输入，误差随这些输入传播。宏观高斯化判据中的接收器查询数可以随尺度增长。这里的三个数各自固定，增长阵列的集体预测仍待检验。[有限图证明及高阶首项](../work/sparse-overlap-probe.md) · [原远窗恢复判据](../work/overlap-separated-noise.md)"
    )
    put("")
    put(
        f"在 49³、十二枚标签上，仅用查询点之间及查询点与源之间的成对数据，就得到全部乘积解释方差的总体上盖估计 {bf(24, 12, 'P', 'full_pair_bound')}。这一上盖的估计与完整符号计算共享单层热样本。[只含成对输入的数值界](sparse-overlap-probe.bound.csv)"
    )
    put("")
    put("## 十八条独立链的 81³ 扩展")
    put("")
    q = next(r for r in src if int(r["radius"]) == 40)
    put(
        f"17³ 和 33³ 的整盒 J 仍小于一。此后在更大盒的任何热读数出炉前，另锁定 81³ 的短运行，使用同一源与几何，最小查询间距为 20 格。它有十八条独立链，每链预热 640 次，再保留八块、每块 72 次。整盒 χ 为 {fmt(q['box_chi'], q['box_chi_se'])}，J 为 **{fmt(q['J'], q['J_se'])}**，源方差为 {fmt(q['source_V'], q['source_V_se'])}。"
    )
    put("")
    put("| 查询数 | H 解释方差 | H 的 Δ | P 解释方差 | P 的 Δ |")
    put("|---:|---:|---:|---:|---:|")
    for m in MSETS:
        put(
            f"| {m} | {ef(40, m, 'H', 'full')} | {ef(40, m, 'H', 'gain')} | {ef(40, m, 'P', 'full')} | {ef(40, m, 'P', 'gain')} |"
        )
    put("")
    put(
        f"十二枚的完整符号边际距公平底的总变差估为 {lf(40, 12, 'tv')}。短运行的标准误按十八条整链计算，高阶余量同时保留原始交叉乘积和独立留出值。点估计保留正负号，接近一个标准误的增量只能定位到该热分辨率。边长 81 只增加一个有限体积比较点。[扩展的真实估计与留出对照](sparse-overlap-probe.summary.csv)"
    )
    put("")
    put("## 热抽样与核验")
    put("")
    put(
        r"一张无色 FK 图上的各簇独立着色，全部 Walsh 系数按各簇内所查位置的奇偶完整积分。程序只抽单层真实零场热图。两份独立原自旋的因子用互不重合的热链估计，其余资料维数至多十二，按全部 \(2^m\) 种数据求和。每张图经过 48 种立方对称操作，操作之间的相关性保留在同一个统计单位。"
    )
    put("")
    sweeps = sum(int(r["retained_sweeps"]) for r in src)
    seconds = sum(float(r["single_core_seconds"]) for r in costs)
    put(
        f"三个主盒分别使用 48 条独立链，扩展盒使用 18 条。各半从全正或独立公平自旋开始，每链保留八个等长热窗，共 {sweeps:,} 次正式 SW 扫描。两工进程合计用去 {seconds:.1f} 单核 CPU 秒。有限图计算采用数值临界温度，热链的平衡误差由冷热初态、前后窗口和直接着色的四阶矩对照检验。标准误衡量抽样涨落，仍可能剩下热身偏差与有限自由壁效应。[冻结计划](sparse-overlap-probe.plan.txt) · [初态、窗口及直接着色核验](sparse-overlap-probe.diagnostic.csv) · [计时](sparse-overlap-probe.cost.csv)"
    )
    put("")
    put(
        r"五个固定簇、十二个标记的全部 \(2^{12}\) 个单层系数已用逐个枚举簇色验证。八点自由立方体在同一数值逆温度及 \(\beta=0\) 各枚举 65,536 个独立副本对，核验后验与回归。原始热数据保留每条链的每个时间块，未知源方差和资料密度均可重算。[精确校准](sparse-overlap-probe.check.txt) · [单层 Walsh 系数](sparse-overlap-probe.moment.csv.gz) · [分块热数据](sparse-overlap-probe.block.npz)"
    )
    put("")
    diagnostic = read("diagnostic")
    zscore = max(
        (abs(float(r[q]) / float(r[q + "_se"])), r["radius"], r["observable"], q)
        for r in diagnostic
        for q in ("late_minus_early", "ordered_minus_iid")
        if float(r[q + "_se"]) > 0
    )
    srcnames = {
        "source_V": "源方差",
        "source_four": "源四阶矩",
        "box_chi": "整盒磁化率",
        "query_pair_moment": "查询点两点函数",
        "source_query_single": "源与查询的关联",
        "connected_source_square_pair": "源平方与查询点对的连通关联",
        "FK_minus_sampled_source_four": "积分颜色与单次着色的四阶矩差",
    }
    which = "前后热窗" if zscore[3] == "late_minus_early" else "冷热初态"
    put(
        f"全部初态与时间窗比较中，最大标准化差出现在边长 {2 * int(zscore[1]) + 1} 的{srcnames[zscore[2]]}，{which}相差 {zscore[0]:.2f} 个标准误。不同诊断共享图样本。[完整热窗及初态诊断](sparse-overlap-probe.diagnostic.csv)"
    )
    put("")
    put("## 复算")
    put("")
    put(
        "在研究单元目录执行。抽样使用两个单线程工进程，写入一个新建的空目录。已有分块档也可以直接聚合。"
    )
    put("")
    put("~~~sh")
    put(
        "clang++ -O3 -std=c++17 -DNDEBUG work/sparse-overlap-probe.cpp -o /tmp/sparse-overlap"
    )
    put("/tmp/sparse-overlap check")
    put("uv run --no-project --with numpy python work/sparse-overlap-probe.py check")
    put('parts="$(mktemp -d)"')
    put(
        'uv run --no-project --with numpy python work/sparse-overlap-probe.py sample --parts "$parts" --binary /tmp/sparse-overlap'
    )
    put(
        'uv run --no-project --with numpy --with matplotlib python work/sparse-overlap-probe.py all --parts "$parts" --output output --publish'
    )
    put("~~~")
    (out / f"{NAME}.md").write_text("\n".join(rows) + "\n")


def audit(out):
    import re

    def rows(name):
        with (out / f"{NAME}.{name}.csv").open() as f:
            return list(csv.DictReader(f))

    src = rows("source")
    summ = rows("summary")
    assert sum(int(r["retained_sweeps"]) for r in src) == 3401856
    assert sum(CHAIN_COUNT[R] * BLOCKS for R in ALL_RADS) == 1296
    assert len(summ) == 2 * len(ALL_RADS) * len(MSETS) and len(
        rows("geometry")
    ) == 12 * len(ALL_RADS)
    for r in summ:
        full, quad, gain = (float(r[k]) for k in ("full", "quadratic", "gain"))
        assert abs(full - quad - gain) < 1e-12 * abs(full) + 1e-19
    rawmaps = {}
    with gzip.open(out / f"{NAME}.posterior.csv.gz", "rt") as f:
        for x in csv.DictReader(f):
            key = (int(x["radius"]), int(x["m"]))
            rawmaps.setdefault(key, []).append(
                [float(x[k]) for k in ("density_vs_fair", "H_posterior", "P_posterior")]
            )
    for (R, m), vals in rawmaps.items():
        d, h, p = np.transpose(vals)
        assert len(d) == 1 << m and np.min(d) > 0 and abs(d.mean() - 1) < 2e-12
        assert max(abs((d * h).mean()), abs((d * p).mean())) < 2e-10
        assert np.max(abs(h - h[::-1])) < 2e-11 and np.max(abs(p + p[::-1])) < 2e-11
    assert len(rawmaps) == len(MSETS) * len(ALL_RADS)
    with gzip.open(out / f"{NAME}.moment.csv.gz", "rt") as f:
        moment = list(csv.DictReader(f))
    assert len(moment) == MASKS * len(ALL_RADS)
    for r in moment:
        if int(r["degree"]) % 2 == 0:
            assert abs(float(r["P_coeff"])) < 1e-20
        else:
            assert (
                abs(float(r["H_coeff"])) < 1e-20
                and abs(float(r["density_coeff"])) < 1e-20
            )
    for p in (out / f"{NAME}.md", out.parent / "work" / f"{NAME}.md"):
        text = p.read_text()
        assert text.count(r"\(") == text.count(r"\)") and text.count(
            r"\["
        ) == text.count(r"\]")
        for link in re.findall(r"\]\(([^)]+)\)", text):
            assert (p.parent / link).is_file(), link
    diagnostic = rows("diagnostic")
    tests = [
        (abs(float(r[k]) / float(r[k + "_se"])), r["radius"], r["observable"], k)
        for r in diagnostic
        for k in ("late_minus_early", "ordered_minus_iid")
        if float(r[k + "_se"]) > 0
    ]
    maxz = max(tests)
    lines = [
        "1296 time blocks within 162 independent thermal chains; 3401856 retained physical SW sweeps",
        "16384 signed single-layer Walsh records; 17472 complete hard-data sign forecasts",
        "All 12 sign laws normalized/positive; target centering and opposite parities agree",
        "All quadratic-complement decompositions, report links and formula delimiters agree",
        f"Strongest absolute cold/hot or time-window z={maxz[0]:.6f} R={maxz[1]} {maxz[2]} {maxz[3]}",
        "The listed diagnostic z scores share the same thermal chains.",
    ]
    (out / f"{NAME}.audit.txt").write_text("\n".join(lines) + "\n")


def main():
    a = argparse.ArgumentParser()
    a.add_argument("mode", choices=("check", "sample", "archive", "summary", "all"))
    a.add_argument("--parts", type=Path)
    a.add_argument("--output", type=Path, default=Path("output"))
    a.add_argument("--radii", nargs="+", type=int, choices=ALL_RADS, default=ALL_RADS)
    a.add_argument("--binary", type=Path)
    a.add_argument("--publish", action="store_true")
    args = a.parse_args()
    if args.mode == "check":
        table_check()
        return
    if args.mode == "sample":
        run_chains(args.parts, args.binary, args.radii)
        return
    if args.mode in ("archive", "all"):
        dump_raw(args.parts, args.output, args.radii)
    if args.mode in ("summary", "all"):
        summarize(args.output, args.radii)
    if args.publish:
        if args.parts:
            cost(args.parts, args.output)
        draw(args.output)
        report(args.output)
        audit(args.output)


if __name__ == "__main__":
    main()
