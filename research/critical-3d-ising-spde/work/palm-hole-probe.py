"""Independent-chain reductions for physical Palm-vacancy and cavity heat measurements."""

import argparse
import csv
import gzip
import math
import os
import re
from pathlib import Path

for var in (
    "VECLIB_MAXIMUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "OMP_NUM_THREADS",
):
    os.environ[var] = "1"
import numpy as np

PREFIX = "palm-hole-probe"
BETA = 0.221654626
RADS = (8, 16, 24, 32)
BASELINE = 0.3763272
SRC = ("near", "far")
KIND = ("opposite", "perpendicular", "tangent_bond", "opposite_patch")
BASE_FIELDS = (
    "V",
    "spin_V",
    "chi",
    "positive",
    "direct",
    "leg_u",
    "leg_v",
    "cross_leg_product",
    "G_uv",
    "hit",
    "sector_split",
    "positive_squared",
    "joint",
    "op_leg_u",
    "op_leg_v",
    "op_sqrt",
    "bin_u",
    "bin_v",
    "palm_weight",
    "reinsertion_2",
    "reinsertion_4",
    "reinsertion_6",
    "reinsertion_direct",
)
BASE = {q: i for i, q in enumerate(BASE_FIELDS)}
MAIN = [(r, d) for r in RADS for d in (1, r // 4)]
AUX = [(r, r // 8) for r in RADS[1:]]


def schedule(R, d):
    mid = (R, d) in AUX
    n = 12 if mid else 24
    burn, draws = {8: (192, 1536), 16: (320, 576), 24: (448, 224), 32: (576, 128)}[R]
    return n, burn, 8, draws // 2 if mid else draws


def read(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def write(path, rows):
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(
                {
                    k: format(float(x), ".17g")
                    if isinstance(x, (float, np.floating))
                    else x
                    for k, x in r.items()
                }
            )


def load(parts, R, d):
    rows = []
    for w in (0, 1):
        rows += read(parts / f"r{R}-d{d}-w{w}.csv")
    n, burn, nb, dr = schedule(R, d)
    data = np.full((n, nb, 2, 4, len(BASE_FIELDS)), np.nan)
    for r in rows:
        assert (
            int(r["R"]) == R
            and int(r["d"]) == d
            and int(r["draws"]) == dr
            and int(r["deleted"]) == (2 * d - 1) ** 3
        )
        c, k, s, v = map(int, (r["chain"], r["block"], r["source"], r["kind"]))
        if np.isfinite(data[c, k, s, v, 0]):
            raise ValueError("duplicate chain/block/measurement")
        data[c, k, s, v] = [float(r[q]) for q in BASE_FIELDS]
    assert len(rows) == n * nb * 2 * 4 and np.all(np.isfinite(data))
    return rows, data


def calc(x, d, kind):
    n = len(x)
    m = x.mean(axis=0)
    v = m[BASE["V"]]

    def f(k):
        return m[BASE[k]]

    def cross(a, b):
        z = x[:, BASE[a]]
        y = x[:, BASE[b]]
        return (z.sum() * y.sum() - z @ y) / (n * (n - 1))

    den = cross("leg_u", "leg_v")
    D = den / v
    p = f("positive")
    g = f("G_uv")
    lu, lv = f("op_leg_u"), f("op_leg_v")
    if min(v, den, p, lu, lv) <= 0:
        raise ValueError("unresolved positive measurement")
    norm = math.sqrt(lu * lv)
    sa = f("sector_split")
    # Independent product-of-replica prediction is a separate unbiased estimate of den.
    alpha = f("bin_u") / lu
    beta = f("bin_v") / lv
    affinity_lower = f("op_sqrt") / norm
    affinity_cs = math.sqrt(sa * p / 4) / norm
    affinity_bin = math.sqrt(max(0.0, alpha * beta)) + math.sqrt(
        max(0.0, (1 - alpha) * (1 - beta))
    )
    ratio = p / den
    ans = dict(
        V=v,
        raw_colored_V=f("spin_V"),
        chi=f("chi"),
        G_uv=g,
        F_u=f("leg_u") / math.sqrt(v),
        F_v=f("leg_v") / math.sqrt(v),
        F_product=D,
        normalized_cov=p / v,
        ratio=ratio,
        half_fourth_deficit=1 - ratio / 2,
        log_ratio=math.log(ratio),
        log_cov=math.log(p / v),
        log_legs=math.log(D),
        direct_ratio=f("direct") / den,
        joint_ratio=(f("joint") - cross("V", "G_uv")) / den,
        direct_minus_positive=(f("direct") - p) / den,
        cross_den_minus_product=(f("cross_leg_product") - den) / den,
        physical_color_V_gap=(f("spin_V") - v) / v,
        sector_split=sa,
        simultaneous_FK_hit=f("hit"),
        simultaneous_hit_given_split=f("hit") / sa,
        opposite_leg_u_share=lu / f("leg_u"),
        opposite_leg_v_share=lv / f("leg_v"),
        affinity_FK_lower=affinity_lower,
        affinity_Cauchy_upper=affinity_cs,
        affinity_classifier_upper=affinity_bin,
        coarse_classifier_TV=abs(alpha - beta),
        weighted_classifier_u=alpha,
        weighted_classifier_v=beta,
        positive_second_moment_ratio=f("positive_squared") / (p * p),
    )
    # Out-of-sample blend of two unbiased covariance estimators. The correction on
    # a held-out whole chain has expectation zero for every training coefficient.
    direct = x[:, BASE["direct"]]
    pr = x[:, BASE["positive"]]
    control = direct - pr
    uu = x[:, BASE["leg_u"]]
    vv = x[:, BASE["leg_v"]]
    corrected = []
    fraction = []
    for j in range(n):
        take = np.arange(n) != j
        influence = pr[take] - pr[take].mean() * (
            uu[take] / uu[take].mean() + vv[take] / vv[take].mean()
        )
        t = control[take] - control[take].mean()
        b = (
            float(np.clip(-(t @ influence) / (t @ t), 0.0, 1.0))
            if t @ t > 1e-25
            else 0.0
        )
        corrected.append(pr[j] + b * control[j])
        fraction.append(b)
    ans["crossfit_ratio"] = np.mean(corrected) / den
    ans["training_direct_fraction"] = np.mean(fraction)
    if kind != 3 or (d - 1) // 2 == 0:
        au = (f("leg_u") - cross("G_uv", "leg_v")) / 2
        av = (f("leg_v") - cross("G_uv", "leg_u")) / 2
        ps = (1 - cross("G_uv", "G_uv")) / 2
        den2 = math.sqrt(au * av)
        ans.update(
            opposite_leg_u_exact_share=au / f("leg_u"),
            opposite_leg_v_exact_share=av / f("leg_v"),
            identity_leg_u_gap=(lu - au) / f("leg_u"),
            identity_leg_v_gap=(lv - av) / f("leg_v"),
            affinity_FK_known_leg=f("op_sqrt") / den2,
            affinity_Cauchy_known_leg=math.sqrt(ps * p / 4) / den2,
        )
    ans["joint_minus_positive"] = (f("joint") - cross("V", "G_uv") - p) / den
    ans["preferred_affinity_lower"] = ans.get("affinity_FK_known_leg", affinity_lower)
    ans["preferred_affinity_cauchy_upper"] = ans.get(
        "affinity_Cauchy_known_leg", affinity_cs
    )
    ans["preferred_u_share"] = ans.get("opposite_leg_u_exact_share", lu / f("leg_u"))
    ans["preferred_v_share"] = ans.get("opposite_leg_v_exact_share", lv / f("leg_v"))
    if d == 1:
        w = f("palm_weight")
        r2, r4, r6 = (f("reinsertion_" + str(k)) for k in (2, 4, 6))
        total = r2 + r4 + r6
        ans.update(
            relative_reinsertion_gain=total / (w * v),
            relative_reinsertion_direct=f("reinsertion_direct") / (w * v),
            reinsertion_gap=(f("reinsertion_direct") - total) / (w * v),
            pair_fraction=r2 / total,
            fourth_fraction=r4 / total,
            sixth_fraction=r6 / total,
            palm_intensity=math.sqrt(2 / math.pi) / w,
            reinsertion_vs_two_legs=total / (w * den),
            reconstructed_full_variance=v + total / w,
            reinsertion_numerator=total,
        )
    return ans


def reduce_energy(x, d, kind):
    ids = np.arange(len(x))
    point = calc(x, d, kind)
    dels = [calc(np.delete(x, j, axis=0), d, kind) for j in ids]
    n = len(ids)
    result = {}
    for key, val in point.items():
        ys = np.array([z[key] for z in dels])
        corrected = n * val - (n - 1) * ys.mean()
        result[key] = (corrected, ys.std(ddof=1) * (n - 1) / math.sqrt(n), val, ys)
    return result


def estimates(parts, cases, out):
    rows = []
    summary = []
    aff = []
    rein = []
    cal = []
    cost = []
    raw = []
    all_est = {}
    diag = []
    for R, d in cases:
        archive, data = load(parts, R, d)
        raw.extend(archive)
        n, burn, nb, draws = schedule(R, d)
        means = data.mean(axis=1)
        for w in (0, 1):
            note = (parts / f"r{R}-d{d}-w{w}.cpu").read_text()
            seconds = float(re.search(r"CPU=([0-9.]+)", note).group(1))
            cost.append(
                dict(
                    R=R,
                    d=d,
                    first_chain=n // 2 * w,
                    chains=n // 2,
                    burn=burn,
                    draws_per_block=draws,
                    single_core_seconds=seconds,
                )
            )
        if d == 1:
            pair_formula = math.tanh(BETA) ** 2 * (
                3 * data[:, :, :, 0, BASE["positive"]]
                + 12 * data[:, :, :, 1, BASE["positive"]]
            )
            assert (
                np.max(abs(pair_formula - data[:, :, :, 0, BASE["reinsertion_2"]]))
                < 2e-12
            )
            total_rein = sum(
                data[:, :, :, 0, BASE["reinsertion_" + str(k)]] for k in (2, 4, 6)
            )
            t = math.tanh(BETA)
            assert np.all(total_rein + 1e-12 >= pair_formula) and np.all(
                total_rein <= (1 + 6 * t * t + t**4) * pair_formula + 1e-12
            )
        for s, v in np.ndindex(2, 4):
            X = means[:, s, v, :]
            res = reduce_energy(X, d, v)
            all_est[R, d, s, v] = res
            ident = dict(
                R=R,
                outer_side=2 * R + 1,
                d=d,
                cavity_side=2 * d - 1,
                removed=(2 * d - 1) ** 3,
                source=SRC[s],
                pair=KIND[v],
                chain_pairs=n,
                production_sweeps=n * nb * draws,
            )
            for key, (val, se, plugin, ds) in res.items():
                rows.append(
                    dict(
                        **ident,
                        observable=key,
                        estimate=val,
                        chain_se=se,
                        plug_in=plugin,
                        estimated_bias=plugin - val,
                    )
                )
            subsets = [
                (
                    summary,
                    (
                        "V",
                        "F_u",
                        "F_v",
                        "F_product",
                        "normalized_cov",
                        "ratio",
                        "direct_ratio",
                        "crossfit_ratio",
                        "half_fourth_deficit",
                        "simultaneous_FK_hit",
                    ),
                ),
                (
                    aff,
                    (
                        "sector_split",
                        "opposite_leg_u_share",
                        "opposite_leg_v_share",
                        "affinity_FK_lower",
                        "preferred_affinity_lower",
                        "preferred_affinity_cauchy_upper",
                        "preferred_u_share",
                        "preferred_v_share",
                        "affinity_Cauchy_upper",
                        "affinity_classifier_upper",
                        "coarse_classifier_TV",
                        "simultaneous_hit_given_split",
                    ),
                ),
            ]
            if d == 1 and v == 0:
                subsets.append(
                    (
                        rein,
                        (
                            "V",
                            "palm_intensity",
                            "relative_reinsertion_gain",
                            "relative_reinsertion_direct",
                            "pair_fraction",
                            "fourth_fraction",
                            "sixth_fraction",
                            "reinsertion_vs_two_legs",
                            "reconstructed_full_variance",
                        ),
                    )
                )
            for target, keys in subsets:
                record = ident.copy()
                for k in keys:
                    record[k] = res[k][0]
                    record[k + "_se"] = res[k][1]
                target.append(record)
            checks = {
                "positive_vs_direct": res["direct_minus_positive"][:2],
                "two_denominators": res["cross_den_minus_product"][:2],
                "direct_color_variance": res["physical_color_V_gap"][:2],
            }
            if d == 1 and v == 0:
                checks["reinsertion_positive_vs_direct"] = res["reinsertion_gap"][:2]
            if v != 3 or (d - 1) // 2 == 0:
                # The individual endpoint two-spin law is identical in each such orientation.
                single = X[:, BASE["G_uv"]]
                w = X[:, BASE["sector_split"]]

                def split(ix):
                    G = single[ix]
                    n0 = len(G)
                    return w[ix].mean() - 0.5 * (
                        1 - (G.sum() ** 2 - G @ G) / (n0 * (n0 - 1))
                    )

                z = split(np.arange(n))
                ds = np.array([split(np.delete(np.arange(n), i)) for i in range(n)])
                checks["overlap_split_vs_G_squared"] = (
                    z,
                    ds.std(ddof=1) * (n - 1) / math.sqrt(n),
                )
            checks["joint_vs_positive"] = res["joint_minus_positive"][:2]
            if "identity_leg_u_gap" in res:
                checks["single_leg_opposite_identity_u"] = res["identity_leg_u_gap"][:2]
                checks["single_leg_opposite_identity_v"] = res["identity_leg_v_gap"][:2]
            for key, (val, se) in checks.items():
                cal.append(
                    dict(
                        **ident,
                        test=key,
                        difference=val,
                        chain_se=se,
                        z=val / se if se > 1e-16 else 0,
                    )
                )
            if v == 0:
                xx = data[:, :, s, v, :]
                for key in ("V", "positive", "leg_u", "chi"):
                    t = xx[:, :, BASE[key]]
                    cs = t.mean(axis=1)
                    hot = cs[np.arange(n) % 4 == 1]
                    ordered = cs[np.arange(n) % 4 == 0]
                    temporal = t[:, nb // 2 :].mean(axis=1) - t[:, : nb // 2].mean(
                        axis=1
                    )
                    for label, val, se in [
                        (
                            "ordered_minus_iid",
                            ordered.mean() - hot.mean(),
                            math.sqrt(
                                ordered.var(ddof=1) / len(ordered)
                                + hot.var(ddof=1) / len(hot)
                            ),
                        ),
                        (
                            "late_minus_early",
                            temporal.mean(),
                            temporal.std(ddof=1) / math.sqrt(n),
                        ),
                    ]:
                        diag.append(
                            dict(
                                **ident,
                                observable=key,
                                contrast=label,
                                difference=val,
                                chain_se=se,
                                z=val / se if se > 1e-18 else 0,
                            )
                        )
        print("complete case", R, d, flush=True)
    for name, tab in [
        ("moment", rows),
        ("summary", summary),
        ("affinity", aff),
        ("calibration", cal),
        ("diagnostic", diag),
        ("cost", cost),
        ("reinsertion", rein),
    ]:
        if tab:
            write(out / f"{PREFIX}.{name}.csv", tab)
    with gzip.open(out / f"{PREFIX}.block.csv.gz", "wt", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(raw[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(raw)
    return all_est


def scaling(est, out):
    rows = []
    fit = []
    geometry = []
    shell = []
    for family, f in [
        ("single", lambda r: 1),
        ("quarter", lambda r: r // 4),
        ("eighth", lambda r: max(1, r // 8)),
    ]:
        for s, v in np.ndindex(2, 4):
            points = [(R, est[R, f(R), s, v]) for R in RADS if (R, f(R), s, v) in est]
            for i, (r1, a) in enumerate(points):
                for r2, b in points[i + 1 :]:
                    delta = math.log(r2 / r1)
                    record = dict(
                        family=family, source=SRC[s], pair=KIND[v], R_low=r1, R_high=r2
                    )
                    for what, var in [
                        ("excess", "log_ratio"),
                        ("thermal", "log_cov"),
                        ("two_magnetic_legs", "log_legs"),
                    ]:
                        record[what] = (a[var][0] - b[var][0]) / delta
                        record[what + "_se"] = math.hypot(a[var][1], b[var][1]) / delta
                    record["difference_from_bulk_reference"] = (
                        record["excess"] - BASELINE
                    )
                    rows.append(record)
            if len(points) < 3:
                continue
            x = np.array([math.log(r) for r, _ in points])
            A = np.column_stack((np.ones(len(x)), -x))
            for what, var in [
                ("excess", "log_ratio"),
                ("thermal", "log_cov"),
                ("two_magnetic_legs", "log_legs"),
            ]:
                y = np.array([p[var][0] for _, p in points])
                se = np.array([p[var][1] for _, p in points])
                H = A / se[:, None]
                cov = np.linalg.inv(H.T @ H)
                coef = cov @ (H.T @ (y / se))
                residual = (A @ coef - y) / se
                fit.append(
                    dict(
                        family=family,
                        source=SRC[s],
                        pair=KIND[v],
                        quantity=what,
                        points=len(x),
                        slope=coef[1],
                        chain_se=math.sqrt(cov[1, 1]),
                        chi_squared=residual @ residual,
                        dof=len(x) - 2,
                    )
                )
    for R in RADS:
        ds = sorted({d for r, d, s, v in est if r == R})
        for s, v in np.ndindex(2, 4):
            for d in ds:
                if d == 1 or (R, 1, s, v) not in est:
                    continue
                a, b = est[R, 1, s, v], est[R, d, s, v]
                log = b["log_ratio"][0] - a["log_ratio"][0]
                se = math.hypot(a["log_ratio"][1], b["log_ratio"][1])
                geometry.append(
                    dict(
                        R=R,
                        d=d,
                        source=SRC[s],
                        pair=KIND[v],
                        cavity_ratio_over_single=math.exp(log),
                        chain_se=math.exp(log) * se,
                        log_fold=log,
                        log_fold_se=se,
                    )
                )
        for d in ds:
            for v in range(4):
                a, b = est[R, d, 0, v], est[R, d, 1, v]
                n = len(a["ratio"][3])
                for field in ("log_ratio", "log_cov", "log_legs"):
                    diff = b[field][0] - a[field][0]
                    z = b[field][3] - a[field][3]
                    se = z.std(ddof=1) * (n - 1) / math.sqrt(n)
                    shell.append(
                        dict(
                            R=R,
                            d=d,
                            pair=KIND[v],
                            quantity=field,
                            outer_over_inner=math.exp(diff),
                            chain_se=math.exp(diff) * se,
                            log_fold=diff,
                            paired_se=se,
                        )
                    )
    for n, r in [("scale", rows), ("fit", fit), ("cavity", geometry), ("shell", shell)]:
        if r:
            write(out / f"{PREFIX}.{n}.csv", r)


def small_law(vertices):
    n = len(vertices)
    e = [
        (i, j)
        for i, x in enumerate(vertices)
        for j, y in enumerate(vertices[:i])
        if sum(abs(a - b) for a, b in zip(x, y)) == 1
    ]
    spin = 1 - 2 * ((np.arange(1 << n)[:, None] >> np.arange(n)) & 1)
    w = np.exp(BETA * sum(spin[:, i] * spin[:, j] for i, j in e))
    w /= w.sum()
    return e, spin, w


def domain_fk(inside, edges, weight):
    sites = np.where(inside)[0].tolist()
    e = [(i, j) for i, j in edges if inside[i] and inside[j]]
    n = len(inside)
    p = 1 - math.exp(-4 * BETA)
    mom = np.zeros((n, 2))
    Z = 0.0
    for mask in range(1 << len(e)):
        root = list(range(n))

        def rep(i):
            while i != root[i]:
                i = root[i]
            return i

        for t, (i, j) in enumerate(e):
            if mask & (1 << t):
                root[rep(i)] = rep(j)
        comps = {rep(i) for i in sites}
        opened = mask.bit_count()
        wt = 2 ** len(comps) * p**opened * (1 - p) ** (len(e) - opened)
        Z += wt
        sizes = {r: sum(weight[i] for i in sites if rep(i) == r) for r in comps}
        for i in sites:
            mass = sizes[rep(i)]
            mom[i] += wt * np.array((mass, math.sqrt(mass)))
    return mom / Z


def checks(out):
    grid = [(i, j, k) for i in range(2) for j in range(2) for k in range(2)][1:]
    edges, spin, pi = small_law(grid)
    n = len(grid)
    x = grid.index((1, 0, 0))
    y = grid.index((0, 1, 0))
    w = np.array([int(sum(z) > 1) * (1.0 + i / 8) for i, z in enumerate(grid)])
    w /= w.sum()
    M = spin @ w
    V = pi @ (M * M)
    G = pi @ (spin[:, x] * spin[:, y])
    T = pi @ (M * M * spin[:, x] * spin[:, y]) - V * G
    Fu = pi @ (M * spin[:, x])
    Fv = pi @ (M * spin[:, y])
    pos = 0.0
    total = 0.0
    real = 0.0
    fk = 0.0
    L = 0.0
    R = 0.0
    B = 0.0
    ids = np.arange(1 << n)
    for q in range(1 << n):
        prob = pi * pi[ids ^ q]
        omega = prob.sum()
        total += omega
        over = spin[q]
        if over[x] == over[y]:
            continue
        side = over == over[x]
        X = domain_fk(side, edges, w)[x]
        Y = domain_fk(~side, edges, w)[y]
        ux = prob @ (spin[:, x] * (spin[:, side] @ w[side])) / omega
        uy = prob @ (spin[:, y] * (spin[:, ~side] @ w[~side])) / omega
        assert max(abs(ux - X[0]), abs(uy - Y[0])) < 2e-14
        pos += 4 * omega * X[0] * Y[0]
        L += omega * ux
        R += omega * uy
        B += omega
        real += omega * math.sqrt(ux * uy)
        fk += omega * X[1] * Y[1]
    assert abs(L - (Fu - G * Fv) / 2) < 2e-14 and abs(R - (Fv - G * Fu) / 2) < 2e-14
    norm = math.sqrt(L * R)
    lower = fk / norm
    aff = real / norm
    upper = math.sqrt(B * pos / 4) / norm
    assert (
        abs(total - 1) < 3e-14
        and abs(pos - T) < 3e-14
        and lower <= aff + 1e-14
        and aff <= upper + 1e-14
    )
    directions = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    outside = directions + [(1, 1, 0), (-1, 1, 0), (0, 1, 1), (0, 1, -1), (1, -1, 0)]
    _, s, p = small_law(outside)
    _, ss, pp = small_law(outside + [(0, 0, 0)])
    mass = np.array([0.0] * 6 + [0.07, 0.13, 0.19, 0.23, 0.38])
    M = s @ mass
    V0 = p @ M**2
    full = pp @ (ss[:, :-1] @ mass) ** 2
    wall = np.cosh(BETA * s[:, :6].sum(axis=1)) / math.cosh(BETA) ** 6
    weight = p @ wall
    star = np.zeros(3)
    for mask in range(1, 64):
        k = mask.bit_count()
        if k % 2:
            continue
        sig = np.prod(s[:, [i for i in range(6) if mask & (1 << i)]], axis=1)
        star[k // 2 - 1] += math.tanh(BETA) ** k * (p @ (M**2 * sig) - V0 * (p @ sig))
    assert min(star) >= 0 and abs(star.sum() / weight - (full - V0)) < 1e-13
    t = math.tanh(BETA)
    aa2 = sum(p @ (s[:, i] * s[:, j]) for i in range(6) for j in range(i))
    a6 = p @ np.prod(s[:, :6], axis=1)
    ds = 2 * star[0] + 4 * star[1] + 6 * star[2]
    deriv = (
        (1 - t * t)
        / (6 * t * weight)
        * (
            ds
            - star.sum() / weight * (4 * (weight - 1) - 2 * aa2 * t * t + 2 * a6 * t**6)
        )
    )
    central = ss[:, -1] * ss[:, :6].mean(axis=1)
    mfull = ss[:, :-1] @ mass
    genuine = pp @ (central * mfull * mfull) - full * (pp @ central)
    assert abs(genuine - deriv) < 1e-13
    odd = np.zeros(3)
    for mask in range(1, 64):
        k = mask.bit_count()
        if k % 2:
            odd[(k - 1) // 2] += p @ (
                M * np.prod(s[:, [i for i in range(6) if mask & (1 << i)]], axis=1)
            )
    ks = np.array([1, 3, 5])
    full_center = (t**ks) @ odd / weight
    full_neighbor = (ks * t ** (ks - 1) + (6 - ks) * t ** (ks + 1)) @ odd / (6 * weight)
    assert (
        abs(full_center - pp @ (mfull * ss[:, -1])) < 2e-14
        and abs(full_neighbor - pp @ (mfull * ss[:, :6].mean(axis=1))) < 2e-14
    )
    cube = [(a, b, c) for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1)]
    for vacancy in (False, True):
        sites = set(cube) - ({(0, 0, 0)} if vacancy else set())
        for deleted in sites:
            remaining = sites - {deleted}
            stack = [next(iter(remaining))]
            seen = set(stack)
            while stack:
                v = stack.pop()
                for axis in range(3):
                    for step in (-1, 1):
                        z = list(v)
                        z[axis] += step
                        z = tuple(z)
                        if z in remaining and z not in seen:
                            stack.append(z)
                            seen.add(z)
            assert seen == remaining
    # Conditional exchange-color algebra for all 64 local neighbor subsets.
    key = [0, 0, 1, 2, 3, 4]
    sector = np.array([1, -1, 1, -1, -1])
    mass = np.array([0.1, 0.2, 0.15, 0.25, 0.3])
    brute = 0
    enumerated = 0
    for q in range(32):
        col = 1 - 2 * ((q >> np.arange(5)) & 1)
        u = col @ mass
        v = (col * sector) @ mass
        W1 = math.cosh(BETA * sum(col[k] for k in key))
        W2 = math.cosh(BETA * sum(col[k] * sector[k] for k in key))
        brute += (u * u - v * v) * (W1 - W2) / (64 * math.cosh(BETA) ** 6)
    for mask in range(1, 64):
        if mask.bit_count() % 2:
            continue
        odd = set()
        for i, k in enumerate(key):
            if mask & (1 << i):
                odd.symmetric_difference_update({k})
        if len(odd) == 2:
            i, j = odd
            if sector[i] != sector[j]:
                enumerated += (
                    4 * math.tanh(BETA) ** mask.bit_count() * mass[i] * mass[j]
                )
    assert abs(brute - enumerated) < 1e-14
    msg = [
        f"Physical corner-deleted 2x2x2 cube, 128 spin states, 16,384 physical replica pairs and exact sector FK graphs: connected covariance {T:.13g}, positive exchange result {pos:.13g}, ratio {T / (Fu * Fv):.13g}.",
        f"Complete overlap-environment Hellinger affinity {aff:.13g} bracketed by finite FK lower {lower:.13g} and Cauchy upper {upper:.13g}.",
        f"Physical 12-site induced star and local loops with six neighbors: variance insertion {full - V0:.13g}, degree-two/four/six terms {star / weight}.",
        f"All 64 neighbor subsets in a five-cluster conditional test: exact direct color result {brute:.13g}, parity sum {enumerated:.13g}.",
    ]
    msg.append(
        f"12-site exact all-six-star endpoint derivative / 6 = {deriv:.13g}, independent intact physical central-bond average = {genuine:.13g}."
    )
    msg.append(
        "The 3x3x3 routing cube, both intact and center-deleted, remains connected after every further single vertex deletion."
    )
    msg.append(
        f"Intact direct spins and odd-neighbor summation agree on center and mean neighbor legs {full_center:.13g} and {full_neighbor:.13g}."
    )
    (out / f"{PREFIX}.check.txt").write_text("\n".join(msg) + "\n")
    return msg


def multiplicative_contrasts(est, out):
    amplitude = []
    combined = []
    interval = []
    for family, dof in [("single", lambda r: 1), ("quarter", lambda r: r // 4)]:
        observations = []
        for R in RADS:
            d = dof(R)
            if (R, d, 0, 0) not in est:
                continue
            li = []
            for s in range(2):
                for v in range(3):
                    li.append(est[R, d, s, v]["log_ratio"])
                for v, name in (
                    (0, "opposite_over_tangent"),
                    (1, "perpendicular_over_tangent"),
                    (3, "patch_over_opposite"),
                ):
                    k = 0 if v == 3 else 2
                    a = est[R, d, s, v]["log_ratio"]
                    b = est[R, d, s, k]["log_ratio"]
                    n = len(a[3])
                    x = a[0] - b[0]
                    ds = a[3] - b[3]
                    err = ds.std(ddof=1) * (n - 1) / math.sqrt(n)
                    amplitude.append(
                        dict(
                            family=family,
                            R=R,
                            d=d,
                            source=SRC[s],
                            contrast=name,
                            ratio=math.exp(x),
                            paired_se=math.exp(x) * err,
                            log_ratio=x,
                            log_se=err,
                        )
                    )
            # Equal geometric weighting keeps the six correlated observations in one chain unit.
            y = np.mean([a[0] for a in li])
            dels = np.mean([a[3] for a in li], axis=0)
            n = len(dels)
            se = dels.std(ddof=1) * (n - 1) / math.sqrt(n)
            combined.append(
                dict(
                    family=family,
                    R=R,
                    d=d,
                    geometric_mean=math.exp(y),
                    paired_se=math.exp(y) * se,
                    log_mean=y,
                    log_se=se,
                )
            )
            observations.append((R, y, se))
        for i, (r, y, s) in enumerate(observations):
            for rr, yy, ss in observations[i + 1 :]:
                l = math.log(rr / r)
                interval.append(
                    dict(
                        family=family,
                        R_low=r,
                        R_high=rr,
                        effective_excess=(y - yy) / l,
                        paired_chain_se=math.hypot(s, ss) / l,
                    )
                )
    for name, rows in [
        ("amplitude", amplitude),
        ("combined", combined),
        ("combined-scale", interval),
    ]:
        if rows:
            write(out / f"{PREFIX}.{name}.csv", rows)


def sample(parts, binary, cases):
    import subprocess
    from concurrent.futures import ThreadPoolExecutor

    parts.mkdir(parents=True, exist_ok=True)
    used = 0.0
    with ThreadPoolExecutor(max_workers=2) as pool:
        for R, d in cases:
            n, burn, nb, draws = schedule(R, d)
            cap = int((4860 - 50 - used) // 2)
            if cap < 1:
                raise RuntimeError("thermal CPU budget exhausted")

            def worker(w):
                target = parts / f"r{R}-d{d}-w{w}.csv"
                cost = parts / f"r{R}-d{d}-w{w}.cpu"
                if target.exists():
                    raise FileExistsError(f"choose an empty parts directory: {target}")
                args = [
                    "sh",
                    "-c",
                    'ulimit -t "$1"; shift; exec "$@"',
                    "palm-cpu-cap",
                    str(cap),
                    str(binary),
                    "sample",
                    str(R),
                    str(d),
                    str(w * (n // 2)),
                    str(n // 2),
                    str(burn),
                    str(nb),
                    str(draws),
                ]
                with target.open("w") as fo, cost.open("w") as fe:
                    subprocess.run(args, stdout=fo, stderr=fe, check=True)
                return float(re.search(r"CPU=([0-9.]+)", cost.read_text()).group(1))

            used += sum(pool.map(worker, (0, 1)))


def audit(out):
    def q(name):
        return read(out / f"{PREFIX}.{name}.csv")

    ref = q("summary")
    allcases = MAIN + AUX
    assert len(ref) == len(allcases) * 8
    assert all(
        float(r["F_product"]) > 0
        and float(r["ratio"]) > 0
        and float(r["simultaneous_FK_hit"]) > 0
        for r in ref
    )
    blocks = 0
    with gzip.open(out / f"{PREFIX}.block.csv.gz", "rt", newline="") as f:
        for r in csv.DictReader(f):
            blocks += 1
    assert (
        blocks == 14592
        and sum(schedule(*p)[0] * schedule(*p)[2] * schedule(*p)[3] for p in allcases)
        == 990720
    )
    for row in ref:
        d = dict(R=row["R"], d=row["d"], source=row["source"])
        if row["pair"] == "opposite" and (int(row["d"]) - 1) // 2 == 0:
            other = next(
                x
                for x in ref
                if all(x[k] == v for k, v in d.items())
                and x["pair"] == "opposite_patch"
            )
            assert abs(float(row["ratio"]) - float(other["ratio"])) < 1e-12
    scale = q("scale")
    assert (
        max(
            abs(
                float(r["thermal"]) - float(r["two_magnetic_legs"]) - float(r["excess"])
            )
            for r in scale
        )
        < 1e-12
    )
    for p in (out / f"{PREFIX}.md", out.parent / "work" / f"{PREFIX}.md"):
        if p.exists():
            st = p.read_text()
            assert st.count(r"\(") == st.count(r"\)") and st.count(r"\[") == st.count(
                r"\]"
            )
            for l in re.findall(r"\]\(([^)]+)\)", st):
                if not l.startswith("https:"):
                    assert (p.parent / l).is_file(), l
    legs = q("leg-cost")
    used = sum(float(r["single_core_seconds"]) for r in q("cost")) + sum(
        float(r["CPU"]) for r in legs
    )
    assert used < 4860
    with gzip.open(out / f"{PREFIX}.leg-block.csv.gz", "rt") as f:
        legrows = sum(1 for _ in csv.DictReader(f))
    assert legrows == len(legs) * 6 * 8 * 2
    sec = sum(int(r["chains"]) * int(r["draws_per_block"]) * 8 for r in legs)
    checks = q("calibration")
    xt = max(
        (abs(float(r["z"])), r["R"], r["d"], r["pair"], r["source"])
        for r in checks
        if r["test"] == "positive_vs_direct"
    )
    lines = [
        f"{len(allcases)} physical punctured graphs, 228 independent two-copy chains, {blocks // 8} time blocks, {blocks} raw observer rows",
        f"990720 recorded double-replica scans and {sec} separate single-replica calibration scans",
        "All single-vacancy time blocks satisfy the 15-pair sum and the deterministic star upper bound",
        "All scale differences equal the thermal exponent minus the corresponding two-leg exponent",
        "Exact finite graph, routing and parity checks are recorded in the separate check file",
        f"Largest positive-direct absolute paired z={xt[0]:.6g} R={xt[1]} d={xt[2]} {xt[3]} {xt[4]}",
        f"Total recorded thermal CPU={used:.6f} seconds within 4860 seconds",
    ]
    (out / f"{PREFIX}.audit.txt").write_text(chr(10).join(lines) + chr(10))
    return True


def publish(out):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    def q(n):
        return read(out / f"{PREFIX}.{n}.csv")

    (
        summary,
        aff,
        rein,
        scale,
        cost,
        cal,
        diag,
        fit,
        shell,
        amplitude,
        combined,
        combscale,
    ) = map(
        q,
        (
            "summary",
            "affinity",
            "reinsertion",
            "scale",
            "cost",
            "calibration",
            "diagnostic",
            "fit",
            "shell",
            "amplitude",
            "combined",
            "combined-scale",
        ),
    )

    def pick(tab, **fields):
        return next(
            r for r in tab if all(str(r[k]) == str(v) for k, v in fields.items())
        )

    def cell(R, d, p="opposite", s="near", tab=summary):
        return pick(tab, R=R, d=d, pair=p, source=s)

    def pm(r, k, d=3, se=None):
        return f"{float(r[k]):.{d}f} ± {float(r[se or k + '_se']):.{d}f}"

    def exponent(what, a, b, kind="opposite", s="near", fam="single"):
        return pick(scale, family=fam, source=s, pair=kind, R_low=a, R_high=b)

    fig, axes = plt.subplots(1, 2, figsize=(9.4, 3.65), constrained_layout=True)
    ax, bx = axes
    sides = np.array([2 * r + 1 for r in RADS])
    for ds, kind, label, c, fmt in [
        (lambda r: 1, "opposite", "One vacancy, opposite", "#254e83", "o-"),
        (lambda r: 1, "tangent_bond", "One vacancy, tangent bond", "#8d487b", "v--"),
        (
            lambda r: r // 4,
            "opposite_patch",
            "Growing cavity, face patches",
            "#ac681c",
            "s-",
        ),
        (lambda r: r // 4, "opposite", "Growing cavity, face centers", "#1c7763", "^-"),
    ]:
        x = [cell(r, ds(r), kind) for r in RADS]
        ax.errorbar(
            sides,
            [float(q["ratio"]) for q in x],
            yerr=[2 * float(q["ratio_se"]) for q in x],
            fmt=fmt,
            color=c,
            ms=4,
            lw=1.4,
            capsize=2,
            label=label,
        )
    ax.set_title("Near shell, physical response")
    ax.set_ylabel(r"$\mathrm{Cov}(Y^2,\sigma_u\sigma_v)/(F_u F_v)$")
    ax.axhline(2, color="#7a7f86", lw=0.65, ls=":")
    ax.set_ylim(0, 2.22)
    ax.legend(loc="best", frameon=False, fontsize=7.5)
    a = [cell(r, 1, tab=aff) for r in RADS]
    for key, label, c, fmt in [
        ("preferred_affinity_lower", "FK lower bound", "#254e83", "o-"),
        ("preferred_affinity_cauchy_upper", "Cauchy upper bound", "#1c7763", "^-"),
        ("affinity_classifier_upper", "Classifier upper bound", "#ac681c", "s--"),
    ]:
        bx.errorbar(
            sides,
            [float(x[key]) for x in a],
            yerr=[2 * float(x[key + "_se"]) for x in a],
            fmt=fmt,
            color=c,
            ms=4,
            lw=1.4,
            capsize=2,
            label=label,
        )
    bx.set(
        title="Single vacancy, opposite neighbors",
        ylabel="Hellinger affinity bound",
        ylim=(0, 1.02),
    )
    bx.legend(loc="best", frameon=False, fontsize=7.5)
    for panel in axes:
        panel.set_xlabel("Outer free-box side length")
        panel.set_xticks(sides)
        panel.grid(axis="y", color="#d9dce1", lw=0.6)
        panel.spines[["top", "right"]].set_visible(False)
    fig.savefig(out / f"{PREFIX}.png", dpi=180)
    plt.close(fig)
    lines = []
    put = lines.append
    a, b = cell(8, 1), cell(32, 1)
    k = exponent("excess", 8, 32)
    macro = cell(32, 8)
    put("# 真实零面 Palm 空位和增长空腔的两腿磁响应")
    put("")
    put(
        f"在删除中心一站的自由立方盒，近壳磁源对空位两侧邻点的响应比从 17³ 的 **{pm(a, 'ratio')}** 降至 65³ 的 **{pm(b, 'ratio')}**。源半径增长四倍所对应的有效额外衰减指数为 **{pm(k, 'excess')}**。同一 65³ 外盒删除 15³ 中心空腔时，两侧面心为 **{pm(macro, 'ratio')}**，两侧各用 49 点面片为 **{pm(cell(32, 8, 'opposite_patch'), 'ratio')}**。[各几何的磁腿、连通协方差与比值](palm-hole-probe.summary.csv)"
    )
    put("")
    actual = pick(q("intact-measured-scale"), R_low=8, R_high=32, source="near")
    put(
        f"在完整自由盒的一条真实中心最近邻键上，独立补测磁腿后的额外衰减为 **{pm(actual, 'excess')}**。有限尺度数据支持近键偶观测比两条磁腿乘积衰减得更快。"
    )
    put("")
    put(
        "![零面单空位与不同方空腔的物理响应及相反重叠域的环境亲和度界](palm-hole-probe.png)"
    )
    put("")
    put(
        "误差棒为两个独立双链标准误，表中 ± 为一个标准误。亲和度的两类上界共用物理样本。"
    )
    put("")
    put("## 相似自由盒中的两种空间分离")
    put("")
    put(
        r"在 \([-R,R]^3\) 删除 \(\|x\|_\infty<d\) 的全部顶点及入射键，外壁与空腔内壁均自由。取 \(\beta_*=0.221654626\)。\(M\) 是球壳内的非负平滑加权磁化，\(Y=M/\sqrt{V}\)、\(V=EM^2\)、\(F_u=E(Y\sigma_u)\)。近壳和远壳的支集分别为 \(0.40<|x|/R<0.75\) 与 \(0.60<|x|/R<0.95\)。每个壳内取归一化权 \(\exp(1-1/(1-z^2))\)，其中 \(z\) 将该径向区间线性映到 \((-1,1)\)。目标为 \(Q=\operatorname{Cov}(Y^2,\sigma_u\sigma_v)/(F_uF_v)\)，原四次截断的负值除以 \(2F_uF_v\) 等于 \(1-Q/2\)。"
    )
    put("")
    put(
        r"单空位用 \(d=1\)，两侧点取 \(u=-d e_i,\ v=d e_i\)。垂直面心用不同坐标轴，切向键取 \(u=\pm d e_i,\ v=u\pm e_j,\ j\ne i\)，始终是一条原最近邻键。增长空腔用 \(d=R/4\)，另测 \(d=\max(1,R/8)\)。面片比较把正、负面上切向坐标均在 \([-\lfloor(d-1)/2\rfloor,\lfloor(d-1)/2\rfloor]\) 的点各自平均。端点和远磁源的支集在缩放坐标下分离。单空位是平滑扩散的归一化单站零面 Palm，多站空腔对应同时处于正宽平坦端口的条件律。[连续扩散到物理删域的等式](../work/excursion-marked-flow.md)"
    )
    put("")
    put(
        "| 外盒边 | 单空位相对邻点 Q | 单空位垂直邻点 Q | 单空位切向键 Q | 增长空腔边 | 增长腔两面心 Q | 增长腔两面片 Q |"
    )
    put("|---:|---:|---:|---:|---:|---:|---:|")
    for r in RADS:
        d = r // 4
        put(
            f"| {2 * r + 1} | {pm(cell(r, 1), 'ratio')} | {pm(cell(r, 1, 'perpendicular'), 'ratio')} | {pm(cell(r, 1, 'tangent_bond'), 'ratio')} | {2 * d - 1} | {pm(cell(r, d), 'ratio')} | {pm(cell(r, d, 'opposite_patch'), 'ratio')} |"
        )
    put("")
    same = pick(
        amplitude,
        family="single",
        R=32,
        source="near",
        contrast="opposite_over_tangent",
    )
    mf = cell(32, 1, "opposite", "far")
    put(
        f"在 65³ 的固定单空位，远壳得到两侧邻点 Q 为 {pm(mf, 'ratio')}，近壳的相对邻点与切向键 Q 之比为 {pm(same, 'ratio', 3, 'paired_se')}。另两种洞宽之间的比较保持外盒与源不变；其比值、热误差及同链两个壳的相关一同归档。[固定外盒的洞宽比较](palm-hole-probe.cavity.csv) · [同图壳源比较](palm-hole-probe.shell.csv) · [同图几何幅度比](palm-hole-probe.amplitude.csv)"
    )
    put("")
    mid = cell(32, 4, "opposite")
    midpatch = cell(32, 4, "opposite_patch")
    put(
        f"65³ 外盒中间宽度的 7³ 空腔只配 12 条独立双链。相对面心的主估计为 {pm(mid, 'ratio')}，两个标准误覆盖总体上限 2。独立留出链训练的合并估计为 {pm(mid, 'crossfit_ratio')}，对应的面片估计为 {pm(midpatch, 'ratio')}。这一短档保留原读数，精确的空腔宽度曲线仍未分辨。"
    )
    put("")
    put("## 固定空位旁的能量与磁腿")
    put("")
    put(
        r"下表用 \(-\Delta\log(\cdot)/\Delta\log R\) 定义两尺度有效指数。分子为 \(\operatorname{Cov}(Y^2,\sigma_u\sigma_v)\)，磁腿为 \(F_uF_v\)，两者的差等于 Q 的指数。近壳源的径向尺度是 \(R\)。"
    )
    put("")
    put(
        "| 外盒边变化 | 相对邻点的分子 | 两条磁腿乘积 | 相对邻点的 Q | 真实切向键的 Q | 增长空腔面心的 Q |"
    )
    put("|---|---:|---:|---:|---:|---:|")
    for aa, bb in ((8, 16), (16, 24), (24, 32), (16, 32), (8, 32)):
        x = exponent("excess", aa, bb)
        put(
            f"| {2 * aa + 1} → {2 * bb + 1} | {pm(x, 'thermal')} | {pm(x, 'two_magnetic_legs')} | {pm(x, 'excess')} | {pm(exponent('excess', aa, bb, 'tangent_bond'), 'excess')} | {pm(exponent('excess', aa, bb, fam='quarter'), 'excess')} |"
        )
    put("")
    f = pick(fit, family="single", source="near", pair="opposite", quantity="excess")
    j = pick(combscale, family="single", R_low=8, R_high=32)
    put(
        f"四个独立体盒的加权对数直线拟合给相对邻点指数 {pm(f, 'slope', 3, 'chain_se')}，拟合残差 χ²={float(f['chi_squared']):.2f}、自由度 {f['dof']}。将两只壳和三种近距离点对的对数等权平均，并按整链保留六项相关，17³→65³ 的额外衰减为 {pm(j, 'effective_excess', 3, 'paired_chain_se')}。[全部两尺度估计](palm-hole-probe.scale.csv) · [四尺度拟合](palm-hole-probe.fit.csv) · [相关观测的合并对照](palm-hole-probe.combined-scale.csv)"
    )
    put("")
    put(
        r"若有限单空位只改局部幅度、近键偶观测的主项为体能量算子，则归一分子的尺度预期为 \(R^{-\Delta_\epsilon}\)，两磁腿乘积为 \(R^{-2\Delta_\sigma}\)。混合关联的数值共形自举给 \(\Delta_\epsilon=1.412625(10),\,\Delta_\sigma=0.5181489(10)\)，相减为 0.3763272。这是用于读数比较的物理假设。有限自由壁、微观截距、数值耦合与尺度修正仍可能改变四盒的有效指数。按固定比例增长的空腔面心之间相距 \(2d\)，其算子几何随尺度改变。[Kos、Poland、Simmons-Duffin 与 Vichi 的原始自举结果](https://arxiv.org/abs/1603.04436)"
    )
    put("")
    put("## 完整自由盒的一条真实中心热键")
    put("")
    put(
        r"在同一批空位样本上，把通向中心的全部六条原键从零连续调至原耦合。由立方对称性，整星方差对耦合的末端导数除以六，正是完整原图的一条中心最近邻键与远源磁平方的连通协方差。其唯一未存下的局部六旋矩只乘 \(\tanh^6\beta\)，由 GKS 与 Wick 匹配夹住。表中源在完整图内归一到方差一。比值两端是对真实完整图磁腿另作奇矩匹配后得到的总体界，± 是各端点的整链抽样误差。"
    )
    put("")
    it = q("intact")
    isc = q("intact-scale")

    def ir(R, k, source="near"):
        return next(
            x
            for x in it
            if int(x["R"]) == R
            and x["source"] == source
            and float(x["star_beta_fraction"]) == 1
            and x["quantity"] == k
        )

    put("| 外盒边 | 完整格中心键热协方差 | 完整格 Q 下界 | 完整格 Q 上界 |")
    put("|---:|---:|---:|---:|")
    for r in RADS:
        put(
            f"| {2 * r + 1} | {pm(ir(r, 'central_edge_cov_mid'), 'estimate', 6, 'chain_se')} | {pm(ir(r, 'ratio_lower'), 'estimate', 3, 'chain_se')} | {pm(ir(r, 'ratio_upper'), 'estimate', 3, 'chain_se')} |"
        )
    iz = pick(isc, R_low=8, R_high=32, source="near")
    put("")
    put(
        f"原图中心键从 17³ 到 65³ 的热指数是 {pm(iz, 'intact_thermal_exponent', 3, 'chain_se')}。局部六旋矩留下的总体参数区间为 [{float(iz['thermal_lower']):.6f}, {float(iz['thermal_upper']):.6f}]。完整格 Q 的额外指数区间两端为 {pm(iz, 'intact_ratio_exponent_lower', 3, 'ratio_lower_se')} 和 {pm(iz, 'intact_ratio_exponent_upper', 3, 'ratio_upper_se')}。变动耦合只涉及真实六邻边。[连续星耦合的完整格响应](palm-hole-probe.intact.csv) · [真实中心键的有效指数](palm-hole-probe.intact-scale.csv)"
    )
    put("")
    put(
        r"在理论上，把正交换簇连接的两个外部源点作对称配对，三维固定小方盒中可用两条顶点不交路，把相反重叠域的两个外端重接到任意局部根对。有限热能给尺度一致的概率代价。由此固定单空位响应与完整格的真实最近邻键响应两向可比，磁腿亦可比。若完整格根本身存在幂指数，有限删点保持该指数；比较常数仍可很小。[固定空位的有限改动证明](../work/palm-hole-probe.md)"
    )
    put("")
    mz = q("intact-measured")
    mscale = q("intact-measured-scale")
    mlegcost = q("leg-cost")
    legsec = sum(float(k["CPU"]) for k in mlegcost)
    measured_sizes = sorted({int(r["R"]) for r in mz})
    put(
        r"在原物理空位 FK 图上，将每个遇到六邻点的簇色解析地施加 \(\beta n_C\) 后再积分，可另行直接测出完整格的两根磁腿及原六邻矩。这个独立校准在见到空位主结果后预定，以同图真实空位磁腿作对照。"
    )
    put("")
    put("| 外盒边 | 完整格中心磁腿 | 完整格邻点磁腿 | 完整格中心键实测 Q |")
    put("|---:|---:|---:|---:|")
    for R in measured_sizes:
        t = lambda k: pick(mz, R=R, source="near", quantity=k)
        put(
            f"| {2 * R + 1} | {pm(t('central_F'), 'estimate', 4, 'chain_se')} | {pm(t('neighbor_F'), 'estimate', 4, 'chain_se')} | {pm(t('ratio'), 'estimate', 3, 'chain_se')} |"
        )
    xx = pick(mscale, R_low=8, R_high=32, source="near")
    put("")
    put(
        f"完整近邻键 17³→65³ 的实测热指数为 {pm(xx, 'thermal')}，磁腿乘积为 {pm(xx, 'two_magnetic_legs')}，实际额外衰减为 **{pm(xx, 'excess')}**。原图星形积分的误差和独立单层校准误差分别传播。这里仍是四倍源尺度的有限差。[实际完整格单腿与 Q](palm-hole-probe.intact-measured.csv) · [完整格实测指数](palm-hole-probe.intact-measured-scale.csv) · [独立单层校准的原始块](palm-hole-probe.leg-block.csv.gz)"
    )
    put("")
    put("## 同一相反重叠域环境与原站点的再插入")
    put("")
    put(
        r"将两份独立归一化 Palm 环境的重叠记为 \(q=\sigma\tau\)。在 \(q_u\ne q_v\) 时，按从 \(u\) 或从 \(v\) 到远源的单腿响应分别给同一环境加权，得到两个真实概率律。表中两界夹住其 Hellinger 亲和度。FK 下界来自额外解析两域中的物理开键，Cauchy 上界来自正协方差与单腿质量。对指定的对称端点，两条腿的保留比例恰为 \((1-G_{uv})/2\)，可直接以同一热样本的原二点归一。末列是按原六条最近邻键把中心完整加回后，远源方差相对空位方差的实际增加。"
    )
    put("")
    put(
        "| 外盒边 | 相反域上 u 腿保留比例 | v 腿保留比例 | FK 亲和度下界 | Cauchy 上界 | 加回中心的相对方差增量 |"
    )
    put("|---:|---:|---:|---:|---:|---:|")
    for r in RADS:
        x = cell(r, 1, tab=aff)
        z = pick(rein, R=r, source="near")
        put(
            f"| {2 * r + 1} | {pm(x, 'preferred_u_share')} | {pm(x, 'preferred_v_share')} | {pm(x, 'preferred_affinity_lower')} | {pm(x, 'preferred_affinity_cauchy_upper')} | {pm(z, 'relative_reinsertion_gain', 5)} |"
        )
    put("")
    z = pick(rein, R=32, source="near")
    put(
        f"65³ 的单位物理时间局部时间强度为 {pm(z, 'palm_intensity', 5)}。中心六邻星的方差增量中，二邻、四邻、六邻分别占 {100 * float(z['pair_fraction']):.3f}%、{100 * float(z['fourth_fraction']):.3f}%、{100 * float(z['sixth_fraction']):.4f}%。在任意这样的自由域，逐图计数还给二邻份额的统一下界 0.776606。在远源上用额外平滑磁端口施场，方差的相对增量也恰是归一场下中心局部时间对数强度的负二阶磁响应。这三项都用相反重叠域中的非负簇质量计算，并同原温度的单图重权对照。亲和度上下界的抽样误差按同一批物理链传播。[再插入各项与局部时间强度](palm-hole-probe.reinsertion.csv) · [亲和度、分类器与同时命中率](palm-hole-probe.affinity.csv)"
    )
    put("")
    put("## 抽样精度与适用范围")
    put("")
    put(
        r"两份独立原温度 FK 图的开键并集限制在重叠相同的端点上，正好给出两个重叠域内耦合 \(2\beta\) 的条件 FK 图。计入 \(q_u\ne q_v\) 时两端簇里的源质量乘积，再乘四，直接估计连通响应。用两张原温度图还可独立进行簇颜色积分，得到同一期望的第二种估计。每个主条件有 24 条独立双链，中间洞宽有 12 条，每条八个连续时间块。整链删一传播相关、归一和比值偏差，同时保留独立两链热腿乘积、原图颜色与物理重着色方差、冷热起点与前后时间窗校准。[估计公式和真实扩散关系](../work/palm-hole-probe.md) · [预定几何、样本量及预算](palm-hole-probe.plan.txt)"
    )
    put("")
    sec = sum(float(r["single_core_seconds"]) for r in cost)
    pcheck = [x for x in cal if x["test"] == "positive_vs_direct"]
    worst = max(pcheck, key=lambda r: abs(float(r["z"])))
    worststart = max(diag, key=lambda r: abs(float(r["z"])))
    put(
        f"正式生产共 990,720 次双副本扫描，主热采样合计 {sec:.1f} 单核 CPU 秒，独立完整格单腿校准另用 {legsec:.1f} 秒。正估计与原图连通估计差异的最大绝对值为 {abs(float(worst['z'])):.2f} 个标准误。冷热起点及前后热窗的最大标准化差为 {abs(float(worststart['z'])):.2f}。这些诊断共用热轨迹，有限预热仍可能留有系统误差。小图另逐项枚举了真实双副本、重叠域 FK、六邻重插及其所有偶集贡献。[校准](palm-hole-probe.calibration.csv) · [热窗诊断](palm-hole-probe.diagnostic.csv) · [小图枚举](palm-hole-probe.check.txt) · [原始整链时间块](palm-hole-probe.block.csv.gz) · [费用](palm-hole-probe.cost.csv)"
    )
    put("")
    put(
        r"单空位判据要求在无限体积严格记录的典型空间位置有不衰减的归一响应。这四个盒测的是中心位置和固定比例外壁。局部比值随尺度减弱，同两条腿仍保留固定比例可以并存。宏观方空腔的较大反应可以比较几何，但从它传回逐点真实删除和的尺度支付仍待解决。有限盒数据本身不足以判定无限体积 Binder 亏损的极限。[真实零面删除的尺度判据 (7)](../work/excursion-marked-flow.md)"
    )
    put("")
    failure = cell(32, 8, "tangent_bond")
    put(
        f"近壳切向键在最大空腔的一个有符号对照中，原 FK 图相减给 {pm(failure, 'direct_ratio')}，相反域的非负估计给 {pm(failure, 'ratio')}。前者在该几何的相消噪声明显，完整表保留了这个负估计。"
    )
    put("")
    put("## 复算")
    put("")
    put("从本研究单元运行，抽样写入新的空目录。")
    put("")
    put("~~~sh")
    put(
        "clang++ -O3 -std=c++17 -DNDEBUG work/palm-hole-probe.cpp -o /tmp/palm-hole-probe"
    )
    put(
        "uv run --no-project --with numpy python work/palm-hole-probe.py check --output output"
    )
    put('parts="$(mktemp -d)"')
    put(
        'uv run --no-project --with numpy python work/palm-hole-probe.py sample --parts "$parts" --binary /tmp/palm-hole-probe'
    )
    put(
        'uv run --no-project --with numpy python work/palm-hole-probe.py legs --parts "$parts" --binary /tmp/palm-hole-probe'
    )
    put(
        'uv run --no-project --with numpy --with matplotlib python work/palm-hole-probe.py summary --parts "$parts" --output output --publish'
    )
    put("~~~")
    (out / f"{PREFIX}.md").write_text("\n".join(lines) + "\n")
    audit(out)


def local_matchings(labels, go, gp):
    if not labels:
        return [1.0]
    i, *rest = labels
    return [
        (go if i // 2 == j // 2 else gp) * v
        for k, j in enumerate(rest)
        for v in local_matchings(rest[:k] + rest[k + 1 :], go, gp)
    ]


def odd_brackets(k, go, gp):
    import itertools

    lo = 0.0
    hi = 0.0
    for odd in itertools.combinations(range(6), k):
        terms = []
        for i in odd:
            terms.extend(local_matchings([j for j in odd if j != i], go, gp))
        lo += max(terms)
        hi += sum(terms)
    return lo, hi


def intact_calc(X):
    # X[chain,pair,observable] from the same single-vacancy thermal run.
    m = X.mean(axis=0)
    p = m[0]
    g0 = p[BASE["G_uv"]]
    g1 = m[1, BASE["G_uv"]]
    t = math.tanh(BETA)
    V = p[BASE["V"]]
    W = p[BASE["palm_weight"]]
    vk = np.array([p[BASE["reinsertion_" + str(j)]] for j in (2, 4, 6)])
    powers = np.array([2, 4, 6])
    a2 = 3 * g0 + 12 * g1
    matches = local_matchings(list(range(6)), g0, g1)
    a6lo = max(matches)
    a6hi = min(1.0, sum(matches))
    # All six physical legs are in one cubic orbit, here averaged before bounding.
    f = (p[BASE["leg_u"]] + p[BASE["leg_v"]]) / 2
    k = np.array([1, 3, 5])
    odd = np.array([odd_brackets(v, g0, g1) for v in k])
    hlow = f * odd[:, 0]
    hhigh = f * odd[:, 1]
    data = {}
    for fraction in (0.0, 0.25, 0.5, 0.75, 1.0):
        s = math.tanh(fraction * BETA)
        if s == 0:
            var = varlo = varhi = V
            Tlo = Thi = 0.0
        else:
            cs = (vk * (s / t) ** powers).sum()
            dc = (powers * vk * (s / t) ** powers).sum() / s
            ws = []
            dw = []
            for a6 in (a6lo, a6hi):
                a4 = (W - 1 - a2 * t * t - a6 * t**6) / t**4
                ws.append(1 + a2 * s * s + a4 * s**4 + a6 * s**6)
                dw.append(2 * a2 * s + 4 * a4 * s**3 + 6 * a6 * s**5)
            if fraction == 1:
                ws = [W, W]
            Wlo, Whi = min(ws), max(ws)
            L, H = min(dw), max(dw)
            varlo = V + cs / Whi
            varhi = V + cs / Wlo
            var = (varhi + varlo) / 2
            nlo = dc * Wlo - cs * H
            nhi = dc * Whi - cs * L
            Tlo = (1 - s * s) * min(nlo / Wlo**2, nlo / Whi**2) / 6
            Thi = (1 - s * s) * max(nhi / Wlo**2, nhi / Whi**2) / 6
        r = dict(
            V_lower=varlo,
            V_upper=varhi,
            relative_gain_lower=(varlo - V) / V,
            relative_gain_upper=(varhi - V) / V,
            central_edge_cov_lower=Tlo / varhi,
            central_edge_cov_upper=Thi / varlo,
            central_edge_cov_mid=(Tlo / varhi + Thi / varlo) / 2,
        )
        if fraction == 1:
            fc0 = (t**k) @ hlow / W
            fc1 = (t**k) @ hhigh / W
            ne = (k * t ** (k - 1) + (6 - k) * t ** (k + 1)) / 6
            fn0 = ne @ hlow / W
            fn1 = ne @ hhigh / W
            r.update(
                F_center_lower=fc0 / math.sqrt(var),
                F_center_upper=fc1 / math.sqrt(var),
                F_neighbor_lower=fn0 / math.sqrt(var),
                F_neighbor_upper=fn1 / math.sqrt(var),
                ratio_lower=Tlo / (fc1 * fn1),
                ratio_upper=Thi / (fc0 * fn0),
                six_spin_lower=a6lo,
                six_spin_upper=a6hi,
                log_cov_mid=math.log((Tlo + Thi) / (2 * var)),
                log_cov_lower=math.log(Tlo / var),
                log_cov_upper=math.log(Thi / var),
                log_ratio_lower=math.log(Tlo / (fc1 * fn1)),
                log_ratio_upper=math.log(Thi / (fc0 * fn0)),
            )
        for name, z in r.items():
            data[fraction, name] = z
    return data


def intact_reduction(R, X):
    row = intact_calc(X)
    n = len(X)
    dels = [intact_calc(np.delete(X, j, axis=0)) for j in range(n)]
    ans = {}
    for k, val in row.items():
        z = np.array([v[k] for v in dels])
        ans[k] = (n * val - (n - 1) * z.mean(), z.std(ddof=1) * (n - 1) / math.sqrt(n))
    return ans


def intact_tables(parts, out, cases):
    thermal = []
    sc = []
    stat = {}
    for R, d in cases:
        if d != 1:
            continue
        _, raw = load(parts, R, 1)
        for s in range(2):
            z = intact_reduction(R, raw.mean(axis=1)[:, s])
            stat[R, s] = z
            for (f, k), (v, se) in z.items():
                thermal.append(
                    dict(
                        R=R,
                        side=2 * R + 1,
                        source=SRC[s],
                        star_beta_fraction=f,
                        quantity=k,
                        estimate=v,
                        chain_se=se,
                    )
                )
    for s in range(2):
        Rs = sorted(R for R, S in stat if S == s)
        for i, R in enumerate(Rs):
            for T in Rs[i + 1 :]:
                a, b = stat[R, s], stat[T, s]
                L = math.log(T / R)

                def slope(x, y):
                    return (a[1.0, x][0] - b[1.0, y][0]) / L, math.hypot(
                        a[1.0, x][1], b[1.0, y][1]
                    ) / L

                tc, tse = slope("log_cov_mid", "log_cov_mid")
                tlo, tlose = slope("log_cov_lower", "log_cov_upper")
                thi, thise = slope("log_cov_upper", "log_cov_lower")
                qlo, qlose = slope("log_ratio_lower", "log_ratio_upper")
                qhi, qhise = slope("log_ratio_upper", "log_ratio_lower")
                sc.append(
                    dict(
                        R_low=R,
                        R_high=T,
                        source=SRC[s],
                        intact_thermal_exponent=tc,
                        chain_se=tse,
                        thermal_lower=tlo,
                        thermal_lower_se=tlose,
                        thermal_upper=thi,
                        thermal_upper_se=thise,
                        intact_ratio_exponent_lower=qlo,
                        ratio_lower_se=qlose,
                        intact_ratio_exponent_upper=qhi,
                        ratio_upper_se=qhise,
                    )
                )
    if thermal:
        write(out / f"{PREFIX}.intact.csv", thermal)
    if sc:
        write(out / f"{PREFIX}.intact-scale.csv", sc)


LEG_CONFIG = {8: (128, 256), 16: (192, 96), 24: (256, 48), 32: (320, 80)}
LEG_FIELDS = (
    "leg_D",
    "weighted_center",
    "weighted_neighbor",
    "star_weight",
    "even2",
    "even4",
    "even6",
    "odd1",
    "odd3",
    "odd5",
)


def primary_cost(parts):
    return sum(
        float(
            re.search(
                r"CPU=([0-9.]+)", (parts / f"r{R}-d{d}-w{k}.cpu").read_text()
            ).group(1)
        )
        for R, d in MAIN + AUX
        for k in (0, 1)
    )


def leg_sample(parts, binary):
    import subprocess
    from concurrent.futures import ThreadPoolExecutor

    remaining = 4860 - primary_cost(parts) - 65
    forecast = {
        R: 0.837391 / 64 * ((2 * R + 1) / 65) ** 3 * 12 * (burn + 8 * dr)
        for R, (burn, dr) in LEG_CONFIG.items()
    }
    order = [8, 32, 16, 24]
    if remaining < 1.13 * sum(forecast.values()):
        order = [8, 32]
    if remaining < 1.13 * sum(forecast[R] for R in order):
        raise RuntimeError("remaining CPU below independent calibration requirement")
    with ThreadPoolExecutor(max_workers=2) as pool:
        for k, R in enumerate(order):
            burn, dr = LEG_CONFIG[R]
            later = sum(forecast[x] for x in order[k + 1 :])
            cap = max(1, int((remaining - 1.05 * later) // 2))

            def worker(w):
                out = parts / f"leg-r{R}-w{w}.csv"
                cost = parts / f"leg-r{R}-w{w}.cpu"
                if out.exists():
                    raise FileExistsError(out)
                args = [
                    "sh",
                    "-c",
                    'ulimit -t "$1"; shift; exec "$@"',
                    "palm-legs",
                    str(cap),
                    str(binary),
                    "leg",
                    str(R),
                    "1",
                    str(w * 6),
                    "6",
                    str(burn),
                    "8",
                    str(dr),
                ]
                with out.open("w") as f, cost.open("w") as g:
                    subprocess.run(args, stdout=f, stderr=g, check=True)
                return float(re.search(r"CPU=([0-9.]+)", cost.read_text()).group(1))

            spent = sum(pool.map(worker, (0, 1)))
            remaining -= spent
            print("single-replica intact-leg calibration", R, "CPU", spent, flush=True)


def combined_intact(X, Z):
    m = X.mean(axis=0)
    p = m[0]
    t = math.tanh(BETA)
    A = {k: v for k, v in zip(LEG_FIELDS, Z.mean(axis=0))}
    V = p[BASE["V"]]
    W = p[BASE["palm_weight"]]
    go = p[BASE["G_uv"]]
    gp = m[1, BASE["G_uv"]]
    cs = [p[BASE["reinsertion_" + str(j)]] for j in (2, 4, 6)]
    C = sum(cs)
    Vg = V + C / W
    magnetic = (p[BASE["leg_u"]] + p[BASE["leg_v"]]) / 2
    x0 = A["weighted_center"] / A["leg_D"]
    xn = A["weighted_neighbor"] / A["leg_D"]
    fc = magnetic * x0 / W
    fn = magnetic * xn / W
    dw = 4 * (W - 1) - 2 * (3 * go + 12 * gp) * t * t + 2 * A["even6"] * t**6
    thermal = (
        (1 - t * t)
        / (6 * t * W)
        * (sum(k * c for k, c in zip((2, 4, 6), cs)) - C / W * dw)
    )
    d = fc * fn
    Q = thermal / d
    return dict(
        V_full=Vg,
        central_F=fc / math.sqrt(Vg),
        neighbor_F=fn / math.sqrt(Vg),
        central_edge_cov=thermal / Vg,
        F_product=d / Vg,
        ratio=Q,
        log_cov=math.log(thermal / Vg),
        log_legs=math.log(d / Vg),
        log_ratio=math.log(Q),
        center_to_punctured=x0 / W,
        neighbor_to_punctured=xn / W,
        six_spin=A["even6"],
        independent_native_leg_gap=A["leg_D"] - magnetic,
        independent_star_weight_gap=A["star_weight"] - W,
        calibration_F_weighted_center=x0,
        calibration_F_weighted_neighbor=xn,
        calibration_odd_three_over_leg=A["odd3"] / A["leg_D"],
        calibration_odd_five_over_leg=A["odd5"] / A["leg_D"],
    )


def leg_tables(parts, out):
    exact = []
    scale = []
    archive = []
    cost = []
    full = {}
    for R in RADS:
        if not all(
            (parts / f"leg-r{R}-w{w}.cpu").exists()
            and "CPU=" in (parts / f"leg-r{R}-w{w}.cpu").read_text()
            for w in (0, 1)
        ):
            continue
        raw = read(parts / f"leg-r{R}-w0.csv") + read(parts / f"leg-r{R}-w1.csv")
        archive.extend(raw)
        data = np.full((12, 8, 2, len(LEG_FIELDS)), np.nan)
        for row in raw:
            i, b, s = map(int, (row["chain"], row["block"], row["source"]))
            assert int(row["draws"]) == LEG_CONFIG[R][1] and not np.isfinite(
                data[i, b, s, 0]
            )
            data[i, b, s] = [float(row[k]) for k in LEG_FIELDS]
        assert len(raw) == 192 and np.all(np.isfinite(data))
        for w in (0, 1):
            sec = float(
                re.search(
                    r"CPU=([0-9.]+)", (parts / f"leg-r{R}-w{w}.cpu").read_text()
                ).group(1)
            )
            cost.append(
                dict(
                    R=R,
                    first_chain=6 * w,
                    chains=6,
                    burn=LEG_CONFIG[R][0],
                    draws_per_block=LEG_CONFIG[R][1],
                    CPU=sec,
                )
            )
        _, block = load(parts, R, 1)
        X = block.mean(axis=1)
        Z = data.mean(axis=1)
        for s in (0, 1):
            a = X[:, s]
            b = Z[:, s]
            point = combined_intact(a, b)
            ax = [combined_intact(np.delete(a, j, axis=0), b) for j in range(len(a))]
            bz = [combined_intact(a, np.delete(b, j, axis=0)) for j in range(len(b))]
            rows = {}
            for key, plug in point.items():
                aa = np.array([r[key] for r in ax])
                bb = np.array([r[key] for r in bz])
                n, k = len(aa), len(bb)
                est = plug - (n - 1) * (aa.mean() - plug) - (k - 1) * (bb.mean() - plug)
                s1 = aa.std(ddof=1) * (n - 1) / math.sqrt(n)
                s2 = bb.std(ddof=1) * (k - 1) / math.sqrt(k)
                rows[key] = (est, math.hypot(s1, s2))
                exact.append(
                    dict(
                        R=R,
                        side=2 * R + 1,
                        source=SRC[s],
                        quantity=key,
                        estimate=est,
                        chain_se=math.hypot(s1, s2),
                        primary_se=s1,
                        independent_leg_se=s2,
                        plug_in=plug,
                    )
                )
            full[R, s] = rows
    for s in (0, 1):
        ix = [r for r in RADS if (r, s) in full]
        for j, R in enumerate(ix):
            for T in ix[j + 1 :]:
                outrow = dict(R_low=R, R_high=T, source=SRC[s])
                l = math.log(T / R)
                for key, obs in [
                    ("thermal", "log_cov"),
                    ("two_magnetic_legs", "log_legs"),
                    ("excess", "log_ratio"),
                ]:
                    a, b = full[R, s][obs], full[T, s][obs]
                    outrow[key] = (a[0] - b[0]) / l
                    outrow[key + "_se"] = math.hypot(a[1], b[1]) / l
                scale.append(outrow)
    if archive:
        write(out / f"{PREFIX}.intact-measured.csv", exact)
        write(out / f"{PREFIX}.intact-measured-scale.csv", scale)
        write(out / f"{PREFIX}.leg-cost.csv", cost)
        with gzip.open(out / f"{PREFIX}.leg-block.csv.gz", "wt", newline="") as f:
            wr = csv.DictWriter(f, fieldnames=list(archive[0]), lineterminator="\n")
            wr.writeheader()
            wr.writerows(archive)
    return full


def main():
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=("summary", "check", "sample", "legs"))
    p.add_argument("--parts", type=Path)
    p.add_argument("--output", type=Path, default=Path("output"))
    p.add_argument("--cases", nargs="*")
    p.add_argument("--binary", type=Path)
    p.add_argument("--publish", action="store_true")
    a = p.parse_args()
    cases = [tuple(map(int, c.split(":"))) for c in a.cases] if a.cases else MAIN + AUX
    if a.mode == "summary":
        s = estimates(a.parts, cases, a.output)
        scaling(s, a.output)
        multiplicative_contrasts(s, a.output)
        intact_tables(a.parts, a.output, cases)
        leg_tables(a.parts, a.output)
    elif a.mode == "legs":
        leg_sample(a.parts, a.binary)
    elif a.mode == "sample":
        sample(a.parts, a.binary, cases)
    else:
        checks(a.output)
    if a.publish:
        publish(a.output)


if __name__ == "__main__":
    main()
