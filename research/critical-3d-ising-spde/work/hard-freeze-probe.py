"""Enumerate the covariance-constrained hard-end quartic response on finite free boxes."""

import argparse
import csv
import gzip
import itertools
import math
import os
import time
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

for var in (
    "OPENBLAS_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS",
    "MKL_NUM_THREADS",
    "OMP_NUM_THREADS",
):
    os.environ[var] = "1"
import numpy as np

BETA = F(221654626, 10**9)
B = 1 << 112
SC = 1 << 96
SHAPES = ((2, 2, 2), (2, 2, 3), (2, 2, 4), (3, 3, 2))
PREFIX = "hard-freeze-probe"


def tag(s):
    return "x".join(map(str, s))


def pw2(i):
    return 1 << int(i)


def walsh_int(a):
    n = a.size
    step = 1
    while step < n:
        v = a.reshape(-1, 2, step)
        left = v[:, 0, :].copy()
        v[:, 0, :] = left + v[:, 1, :]
        v[:, 1, :] = left - v[:, 1, :]
        step *= 2
    return a


def exp_bounds(x, terms=128):
    """Taylor remainder has the next sign for x>=0. An even partial sum bounds above."""
    x = F(x)
    s = t = F(1)
    for k in range(1, terms + 1):
        t *= -x / k
        s += t
    return s + t * (-x) / (terms + 1), s


def floor(q):
    return q.numerator // q.denominator


def ceil(q):
    return -floor(-q)


def grid(shape):
    pts = list(itertools.product(*[range(k) for k in shape]))
    edges = [
        (i, j)
        for i, p in enumerate(pts)
        for j, q in enumerate(pts[:i])
        if sum(abs(a - b) for a, b in zip(p, q)) == 1
    ]
    return pts, edges


class Hard:
    def __init__(self, shape):
        self.shape = shape
        self.pts, self.edges = grid(shape)
        n = self.n = len(self.pts)
        self.pairs = list(itertools.combinations(range(n), 2))
        self.pm = [pw2(i) ^ pw2(j) for i, j in self.pairs]
        self.adj = [[] for _ in range(n)]
        cut = np.zeros(1 << n, dtype=np.uint8)
        states = np.arange(1 << n, dtype=np.uint32)
        for i, j in self.edges:
            e = pw2(i) ^ pw2(j)
            self.adj[i].append(e)
            self.adj[j].append(e)
            cut += (((states >> i) ^ (states >> j)) & 1).astype(np.uint8)
        lo, hi = exp_bounds(2 * BETA, 64)
        self.weight = [floor(B * lo**k) for k in range(len(self.edges) + 1)]
        width = max(ceil(B * hi**k) - a for k, a in enumerate(self.weight))
        assert 0 <= width <= 2
        self.max_weight_gap = width
        self.limbs = []
        for shift in range(0, B.bit_length(), 24):
            tab = np.array(
                [(a >> shift) & ((1 << 24) - 1) for a in self.weight], dtype=np.int64
            )
            self.limbs.append(walsh_int(tab[cut]))
        self.m = lru_cache(maxsize=None)(
            lambda d: sum(int(row[d]) << (24 * k) for k, row in enumerate(self.limbs))
        )
        self.Z = self.m(0)
        self.eta = F(2 * width * (1 << n), self.Z)
        self.floor = F((1 << n) * self.weight[-1], self.Z + width * (1 << n))
        self.G = np.array(
            [
                [float(F(self.m(pw2(i) ^ pw2(j)), self.Z)) for j in range(n)]
                for i in range(n)
            ]
        )
        self.Z2 = self.Z * self.Z

        def covnum(d, e):
            return self.m(d ^ e) * self.Z - self.m(d) * self.m(e)

        self.covnum = covnum
        self.Cn = [[covnum(p, q) for q in self.pm] for p in self.pm]
        C = np.array([[v / self.Z2 for v in row] for row in self.Cn])
        den = BETA.denominator
        num = BETA.numerator
        self.wn = [
            num * sum(covnum(p, e) for i in ij for e in self.adj[i])
            - den * self.m(p) * self.Z
            for ij, p in zip(self.pairs, self.pm)
        ]
        self.w = np.array([v / (4 * den * self.Z2) for v in self.wn])
        self.C = C
        self.eig = np.linalg.eigvalsh(C)
        ci = [round(float(v) * SC) for v in np.linalg.solve(C, -self.w)]
        rd = 4 * den * self.Z2 * SC

        def residual():
            return [
                4 * den * sum(v * y for v, y in zip(row, ci)) + SC * w
                for row, w in zip(self.Cn, self.wn)
            ]

        for _ in range(2):
            rr = np.array([v / rd for v in residual()])
            dr = np.linalg.solve(C, -rr)
            for i, v in enumerate(dr):
                ci[i] += round(float(v) * SC)
        self.ci = ci
        self.denom = 8 * den * self.Z2 * SC
        self.residual = F(max(map(abs, residual())), rd)
        c1 = F(sum(map(abs, ci)), SC)
        deg = max(map(len, self.adj))
        self.cerr = (
            len(ci)
            * (self.residual + self.eta * (3 * c1 + (6 * deg * BETA + 1) / 4))
            / self.floor
        )
        self.serr = self.eta * (1 + 3 * BETA * deg + 3 * c1) + 2 * self.cerr
        self.drive = lru_cache(maxsize=None)(
            lambda d, i: sum(covnum(d, e) for e in self.adj[i])
        )
        self.sign_score = lru_cache(maxsize=None)(
            lambda d: sum(covnum(d, p) * v for p, v in zip(self.pm, ci))
        )
        self.cn = {}
        for ijkl in itertools.combinations_with_replacement(range(n), 4):
            powers = Counter(ijkl)
            D = 0
            for i in ijkl:
                D ^= pw2(i)
            q = sum(k * (k - 2) for k in powers.values())
            val = (
                den * SC * q * self.m(D) * self.Z
                + 2 * num * SC * sum(k * self.drive(D, i) for i, k in powers.items())
                + 8 * den * self.sign_score(D)
            )
            self.cn[ijkl] = (val, D, tuple(sorted(powers.values(), reverse=True)))

    @property
    def label(self):
        return tag(self.shape)

    def certificate(self):
        return dict(
            shape=self.label,
            n=self.n,
            edges=len(self.edges),
            hard_spin_states=1 << self.n,
            pair_dimension=len(self.pm),
            dyadic_weight_integer_sum=self.Z,
            max_weight_integer_gap=self.max_weight_gap,
            weight_scale_bits=B.bit_length() - 1,
            score_scale_bits=SC.bit_length() - 1,
            moment_error=float(self.eta),
            Gram_min_numerical=self.eig[0],
            Gram_max_numerical=self.eig[-1],
            Gram_min_proven=float(self.floor),
            refined_score_residual=float(self.residual),
            score_L1_error=float(self.cerr),
            tensor_entry_absolute_error=float(self.serr),
        )


def source_profiles(h):
    shape = h.shape
    axis = next(i for i in (2, 0, 1) if shape[i] == max(shape))
    u = (axis + 1) % 3
    v = (axis + 2) % 3
    profiles = {
        s: []
        for s in (
            "uniform",
            "single",
            "double",
            "left_face",
            "right_face",
            "point_left",
            "point_right",
        )
    }
    error = {s: [] for s in profiles}

    def lower_exp(x):
        lo, hi = exp_bounds(x)
        a = floor(B * lo)
        assert ceil(B * hi) - a <= 2
        return a

    for i, point in enumerate(h.pts):
        cs = [F(2 * k, n - 1) - 1 for k, n in zip(point, shape)]
        s = cs[axis]
        t = (cs[u] - F(1, 5)) ** 2 + (cs[v] + F(1, 4)) ** 2
        l = lower_exp(t + 3 * (s + F(3, 4)) ** 2)
        r = lower_exp(t + 3 * (s - F(3, 4)) ** 2)
        f = lower_exp(t)
        f1 = s == -1
        f2 = s == 1
        vals = [B, l, l + r, f * f1, f * f2, B * (i == 0), B * (i == h.n - 1)]
        errs = [0, 2, 4, 2 * f1, 2 * f2, 0, 0]
        for k, a, e in zip(profiles, vals, errs):
            profiles[k].append(a)
            error[k].append(e)
    return axis, profiles, error


def signed_interval(x, r, lo, hi):
    return min((x - r) / lo, (x - r) / hi), max((x + r) / lo, (x + r) / hi)


def magnet(h, sa, sb, profiles, errors):
    a, b = profiles[sa], profiles[sb]
    Z = h.Z
    N = h.n
    la = F(sum(a), B)
    lb = F(sum(b), B)
    au = la + F(sum(errors[sa]), B)
    bu = lb + F(sum(errors[sb]), B)

    def second(x, y):
        return F(
            sum(x[i] * y[j] * h.m(pw2(i) ^ pw2(j)) for i in range(N) for j in range(N)),
            B * B * Z,
        )

    av, bv, ab = second(a, a), second(b, b), second(a, b)
    av_err = h.eta * au**2 + au**2 - la**2
    bv_err = h.eta * bu**2 + bu**2 - lb**2
    denom_lo = (av - av_err) * (bv - bv_err)
    denom_hi = (av + av_err) * (bv + bv_err)
    assert denom_lo > 0
    gauge = 6 * B**4
    sl = 0
    hard4 = 0
    groups = Counter()
    for inds, (num, D, pat) in h.cn.items():
        p, q, r, s = inds
        aa = (a[p], a[q], a[r], a[s])
        bb = (b[p], b[q], b[r], b[s])
        if sa == sb:
            co = 6 * math.prod(aa)
        else:
            co = (
                aa[0] * aa[1] * bb[2] * bb[3]
                + aa[0] * aa[2] * bb[1] * bb[3]
                + aa[0] * aa[3] * bb[1] * bb[2]
                + aa[1] * aa[2] * bb[0] * bb[3]
                + aa[1] * aa[3] * bb[0] * bb[2]
                + aa[2] * aa[3] * bb[0] * bb[1]
            )
        mult = 24 // math.prod(math.factorial(i) for i in pat)
        co *= mult
        sl += co * num
        hard4 += co * h.m(D)
        groups[pat] += co * num
    val = F(sl, gauge * h.denom)
    mom = F(hard4, gauge * Z)
    mmax = F(max(abs(v[0]) for v in h.cn.values()), h.denom) + h.serr
    slope_rad = h.serr * au**2 * bu**2 + mmax * (au**2 * bu**2 - la**2 * lb**2)
    low, high = signed_interval(val, slope_rad, denom_lo, denom_hi)
    if sa == "point_left" and sb == "point_right":
        low = high = val = F(0)
    ce = h.eta * au * bu + au * bu - la * lb
    me = h.eta * au**2 * bu**2 + au**2 * bu**2 - la**2 * lb**2
    hardnum = mom - 2 * ab**2
    hardrad = me + 2 * (2 * abs(ab) * ce + ce**2)
    hlo, hhi = signed_interval(hardnum, hardrad, denom_lo, denom_hi)
    ans = dict(
        shape=h.label,
        source_a=sa,
        source_b=sb,
        hard_var_a=float(av),
        hard_var_b=float(bv),
        normalized_covariance=float(ab) / math.sqrt(float(av * bv)),
        fourth_moment=float(mom / (av * bv)),
        hard_cumulant=float(hardnum / (av * bv) - 1),
        hard_cumulant_radius=math.nextafter(
            float(
                max(
                    abs(hlo - 1 - F.from_float(float(hardnum / (av * bv) - 1))),
                    abs(hhi - 1 - F.from_float(float(hardnum / (av * bv) - 1))),
                )
            ),
            math.inf,
        ),
        hard_cumulant_lower=bound_dec(hlo - 1, 35, True),
        hard_cumulant_upper=bound_dec(hhi - 1, 35, False),
        hard_epsilon_slope=float(val / (av * bv)),
        absolute_slope_error_bound=math.nextafter(
            float(
                max(
                    abs(low - F.from_float(float(val / (av * bv)))),
                    abs(high - F.from_float(float(val / (av * bv)))),
                )
            ),
            math.inf,
        ),
        slope_interval_lower=bound_dec(low, 35, True),
        slope_interval_upper=bound_dec(high, 35, False),
        slope_sign="positive"
        if low > 0
        else "negative"
        if high < 0
        else "exact_zero"
        if sa == "point_left" and sb == "point_right"
        else "unresolved",
    )
    for pat in ((4,), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1)):
        ans["slope_" + "_".join(map(str, pat))] = float(
            F(groups[pat], gauge * h.denom) / (av * bv)
        )
    return ans


def table(path, rows):
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(
                {
                    k: format(float(v), ".17g")
                    if isinstance(v, (float, np.floating))
                    else v
                    for k, v in r.items()
                }
            )


def run_hard(out):
    cert = []
    probes = []
    summary = []
    geom = []
    scores = []
    allrows = []
    second = []
    for shape in SHAPES:
        h = Hard(shape)
        cert.append(h.certificate())
        second.extend(second_amplitude(h))
        axis, pp, err = source_profiles(h)
        for i, point in enumerate(h.pts):
            geom.append(
                dict(
                    shape=h.label,
                    axial_dimension=axis,
                    site=i,
                    x=point[0],
                    y=point[1],
                    z=point[2],
                    **{k: float(F(v[i], B)) for k, v in pp.items()},
                )
            )
        for sa, sb in [
            ("uniform", "uniform"),
            ("single", "single"),
            ("double", "double"),
            ("left_face", "left_face"),
            ("right_face", "right_face"),
            ("left_face", "right_face"),
            ("point_left", "point_right"),
        ]:
            probes.append(magnet(h, sa, sb, pp, err))
        for (i, j), v, w in zip(h.pairs, h.ci, h.w):
            ni = {e ^ pw2(i) for e in h.adj[i]}
            nj = {e ^ pw2(j) for e in h.adj[j]}
            edge = pw2(i) ^ pw2(j) in h.adj[i]
            Hsum = BETA * F(sum(h.m(e) for e in h.adj[i] + h.adj[j]), h.Z)
            bare = BETA**2 * len(ni & nj) / 4 - edge * BETA * (1 + Hsum) / 4
            physical = F(v, SC) - bare
            rad = h.cerr + edge * BETA**2 * (len(ni) + len(nj)) * h.eta / 4
            scores.append(
                dict(
                    shape=h.label,
                    i=i,
                    j=j,
                    distance=sum(abs(a - b) for a, b in zip(h.pts[i], h.pts[j])),
                    G=h.G[i, j],
                    radial_drive=w,
                    effective_sign_score=float(F(v, SC)),
                    effective_score_integer=v,
                    integrated_radius_pair_score=float(bare),
                    soft_coupling_epsilon_slope=float(physical),
                    soft_coupling_lower=bound_dec(physical - rad, 35, True),
                    soft_coupling_upper=bound_dec(physical + rad, 35, False),
                    soft_slope_sign="positive"
                    if physical > rad
                    else "negative"
                    if physical < -rad
                    else "unresolved",
                )
            )
        grouped = {}
        for inds, (num, D, pattern) in h.cn.items():
            val = F(num, h.denom)
            if pattern == (2, 2):
                status = "exact_zero"
                assert abs(val) <= h.serr
            elif val > h.serr:
                status = "positive"
            elif val < -h.serr:
                status = "negative"
            else:
                status = "unresolved"
            row = dict(
                shape=h.label,
                i=inds[0],
                j=inds[1],
                k=inds[2],
                l=inds[3],
                multiplicity="".join(map(str, pattern)),
                slope=float(val),
                sign=status,
            )
            lo, hi = (
                (F(0), F(0))
                if pattern == (2, 2)
                else (F(1), F(1))
                if pattern == (4,)
                else (val - h.serr, val + h.serr)
            )
            row.update(
                certified_lower=bound_dec(lo, 35, True),
                certified_upper=bound_dec(hi, 35, False),
            )
            allrows.append(row)
            grouped.setdefault(pattern, []).append(row)
        for pat, rs in sorted(grouped.items(), reverse=True):
            lo = min(rs, key=lambda x: x["slope"])
            hi = max(rs, key=lambda x: x["slope"])
            summary.append(
                dict(
                    shape=h.label,
                    multiplicity="".join(map(str, pat)),
                    entries=len(rs),
                    positive=sum(r["sign"] == "positive" for r in rs),
                    negative=sum(r["sign"] == "negative" for r in rs),
                    exact_zero=sum(r["sign"] == "exact_zero" for r in rs),
                    unresolved=sum(r["sign"] == "unresolved" for r in rs),
                    min_slope=lo["slope"],
                    max_slope=hi["slope"],
                    min_tuple=" ".join(str(lo[k]) for k in "ijkl"),
                    max_tuple=" ".join(str(hi[k]) for k in "ijkl"),
                )
            )
    for n, rows in [
        ("certificate", cert),
        ("source", probes),
        ("sign", summary),
        ("geometry", geom),
        ("score", scores),
        ("amplitude", second),
    ]:
        table(out / f"{PREFIX}.{n}.csv", rows)
    with gzip.open(out / f"{PREFIX}.tensor.csv.gz", "wt", newline="") as f:
        w = csv.DictWriter(f, fieldnames=allrows[0])
        w.writeheader()
        w.writerows(allrows)
    return cert, probes, summary


def bound_dec(x, digits, lower):
    q = floor(x * 10**digits) if lower else ceil(x * 10**digits)
    sign = "-" if q < 0 else ""
    a = str(abs(q)).rjust(digits + 1, "0")
    return sign + a[:-digits] + "." + a[-digits:]


def second_amplitude(h):
    rows = []
    for (i, j), p in zip(h.pairs, h.pm):
        linked = int(p in h.adj[i])
        x = BETA * BETA * F(
            sum(h.covnum(a, b) for a in h.adj[i] for b in h.adj[j]), h.Z2
        ) / 4 + linked * BETA * F(h.m(p), 4 * h.Z)
        rad = (
            h.eta
            * (3 * BETA * BETA * len(h.adj[i]) * len(h.adj[j]) + linked * BETA)
            / 4
        )
        rows.append(
            dict(
                shape=h.label,
                i=i,
                j=j,
                distance=sum(abs(x - y) for x, y in zip(h.pts[i], h.pts[j])),
                nearest_neighbor=linked,
                epsilon_squared_coefficient=float(x),
                lower=bound_dec(x - rad, 35, True),
                upper=bound_dec(x + rad, 35, False),
                sign="positive" if x > rad else "unresolved",
            )
        )
    return rows


def cube_group():
    pts = list(itertools.product((0, 1), repeat=3))
    return np.array(
        [
            [pts.index(tuple(p[d] ^ f for d, f in zip(order, flip))) for p in pts]
            for order in itertools.permutations(range(3))
            for flip in itertools.product((0, 1), repeat=3)
        ]
    )


def radial_orbits(q):
    group = cube_group()
    powers = q ** np.arange(8, dtype=np.int64)
    seen = np.zeros(q**8, dtype=bool)
    # Representatives are only used with fully symmetrized output observables.
    re = []
    counts = []
    for k in range(q**8):
        if seen[k]:
            continue
        r = (k // powers) % q
        orbit = np.unique(r[group] @ powers)
        seen[orbit] = True
        re.append(r)
        counts.append(len(orbit))
    assert sum(counts) == q**8
    return np.array(re), np.array(counts), group


class SoftCube:
    def __init__(self, h, q):
        self.h = h
        self.q = q
        re, counts, self.group = radial_orbits(q)
        z, w = np.polynomial.hermite_e.hermegauss(q)
        self.zz = z[re]
        self.logw = np.log(counts) + np.log(w[re] / np.sqrt(2 * np.pi)).sum(axis=1)
        self.spin = 1.0 - 2.0 * ((np.arange(256)[:, None] >> np.arange(8)) & 1)
        self.pg = []
        for dist in (1, 2, 3):
            ij = [
                (i, j)
                for i, j in h.pairs
                if sum(abs(x - y) for x, y in zip(h.pts[i], h.pts[j])) == dist
            ]
            a, b = np.array(ij).T
            self.pg.append((a, b, (self.spin[:, a] * self.spin[:, b]).T))
        self.target = np.array([0.0] + [sum(h.G[a, b]) for a, b, k in self.pg])
        self.inds = np.array(list(h.cn))
        self.parity = np.bitwise_xor.reduce(1 << self.inds, axis=1)
        index = {t: i for i, t in enumerate(h.cn)}
        self.orbit_index = np.array(
            [[index[tuple(sorted(pi[list(t)]))] for t in h.cn] for pi in self.group]
        )
        axis, profiles, errs = source_profiles(h)
        self.profiles = {k: np.array(v, dtype=float) / B for k, v in profiles.items()}
        self.weights = {}
        for a, b in (
            ("uniform", "uniform"),
            ("single", "single"),
            ("double", "double"),
            ("left_face", "right_face"),
        ):
            va = self.profiles[a]
            vb = self.profiles[b]
            fac = 1 / ((va @ h.G @ va) * (vb @ h.G @ vb))
            coeff = np.array(
                [
                    sum(
                        va[i] * va[j] * vb[k] * vb[l]
                        for i, j, k, l in set(itertools.permutations(t))
                    )
                    * fac
                    for t in h.cn
                ]
            )
            self.weights[a + "_" + b] = coeff
        for inds in (
            (0, 0, 0, 0),
            (0, 0, 1, 1),
            (0, 0, 3, 3),
            (0, 0, 7, 7),
            (0, 3, 5, 6),
            (0, 1, 2, 4),
        ):
            unit = np.zeros(len(h.cn))
            unit[index[inds]] = 1
            self.weights["site_" + "_".join(map(str, inds))] = unit
        hard4 = np.array([float(F(h.m(p), h.Z)) for p in self.parity])
        slope = np.array([float(F(c[0], h.denom)) for c in h.cn.values()])
        self.hard = {k: (v @ hard4, v @ slope) for k, v in self.weights.items()}
        self.next22 = {
            (r["i"], r["j"]): r["epsilon_squared_coefficient"]
            for r in second_amplitude(h)
        }

    def solve(self, epsilon):
        t = math.sqrt(epsilon)
        y = 1 + t * self.zz
        assert y.min() > 0
        rad = np.sqrt(y)
        shape = (len(rad), 256)
        T = np.empty((np.prod(shape), 4))
        T[:, 0] = np.broadcast_to(self.zz.sum(axis=1)[:, None], shape).ravel()
        for k, (a, b, sp) in enumerate(self.pg, 1):
            T[:, k] = ((rad[:, a] * rad[:, b]) @ sp).ravel()
        base = (self.logw - 0.5 * np.log(y).sum(axis=1))[:, None]

        def state(theta):
            logits = base + (T @ theta).reshape(shape)
            mass = np.exp(logits - logits.max()).ravel()
            mass /= mass.sum()
            mean = mass @ T
            return mass, mean, mean - self.target

        Hmean = float(BETA) * sum(self.h.G[0, j] for j in (1, 2, 4))
        theta = np.array([t * (1 - Hmean) / 2, float(BETA), 0.0, 0.0])
        for iterations in range(12):
            mass, mean, res = state(theta)
            if np.max(abs(res)) < 3e-13:
                break
            C = T.T @ (mass[:, None] * T) - np.outer(mean, mean)
            theta -= np.linalg.solve(C, res)
        else:
            raise ValueError("continuous cube moment constraints did not converge")
        wp = mass.reshape(shape).copy()
        k = 1
        while k < 256:
            a = wp.reshape(len(rad), 256 // (2 * k), 2, k)
            left = a[:, :, 0, :].copy()
            a[:, :, 0, :] = left + a[:, :, 1, :]
            a[:, :, 1, :] = left - a[:, :, 1, :]
            k *= 2
        raw = np.array(
            [
                (rad[:, i] * rad[:, j] * rad[:, k] * rad[:, l]) @ wp[:, d]
                for (i, j, k, l), d in zip(self.inds, self.parity)
            ]
        )
        moment = raw[self.orbit_index].mean(axis=0)
        self.last_tensor = moment
        rows = []
        for name, w in self.weights.items():
            value = w @ moment
            hard, sl = self.hard[name]
            sec = (value - hard) / epsilon
            sq = target = ""
            if name.startswith("site_0_0_") and name not in ("site_0_0_0_0",):
                j = int(name.split("_")[-1])
                sq = sec / epsilon
                target = self.next22[0, j]
            rows.append(
                dict(
                    order=self.q,
                    epsilon=epsilon,
                    lambda_value=1 / (2 * epsilon),
                    radial_orbits=len(rad),
                    observable=name,
                    soft_quartic=value,
                    hard_quartic=hard,
                    measured_difference_per_epsilon=sec,
                    predicted_hard_slope=sl,
                    difference_from_hard_slope=sec - sl,
                    measured_zero_slope_per_epsilon_squared=sq,
                    predicted_epsilon_squared=target,
                )
            )
        pars = dict(
            order=self.q,
            epsilon=epsilon,
            gauss_nodes=self.q**8,
            radial_orbits=len(rad),
            newton_steps=iterations,
            max_constraint_residual=float(max(abs(res))),
            scaled_diagonal_multiplier=theta[0],
            edge_coupling=theta[1],
            face_diagonal_coupling=theta[2],
            body_diagonal_coupling=theta[3],
        )
        return rows, pars


def run_soft(out):
    rows = []
    pars = []
    all_tensor = {}
    h = Hard(SHAPES[0])
    for q in (3, 4, 5):
        model = SoftCube(h, q)
        for den in (64, 128, 256, 512, 1024, 2048, 4096):
            rr, pa = model.solve(1 / den)
            rows.extend(rr)
            pars.append(pa)
            if den in (2048, 4096) and q in (4, 5):
                all_tensor[q, den] = model.last_tensor
    table(out / f"{PREFIX}.soft.csv", rows)
    table(out / f"{PREFIX}.parameter.csv", pars)
    high = [r for r in rows if r["order"] == 5 and r["epsilon"] == 1 / 4096]
    results = []
    for row in high:
        k = row["observable"]
        lr = next(
            r
            for r in rows
            if r["order"] == 5 and r["epsilon"] == 1 / 2048 and r["observable"] == k
        )
        qr = next(
            r
            for r in rows
            if r["order"] == 4 and r["epsilon"] == 1 / 4096 and r["observable"] == k
        )
        first = (
            2 * row["measured_difference_per_epsilon"]
            - lr["measured_difference_per_epsilon"]
        )
        sec = target = err = ""
        if row["predicted_epsilon_squared"] != "":
            sec = (
                2 * row["measured_zero_slope_per_epsilon_squared"]
                - lr["measured_zero_slope_per_epsilon_squared"]
            )
            target = row["predicted_epsilon_squared"]
            err = sec - target
        results.append(
            dict(
                observable=k,
                first_two_scale_extrapolation=first,
                predicted_hard_slope=row["predicted_hard_slope"],
                first_discrepancy=first - row["predicted_hard_slope"],
                order_5_minus_4_secant=row["measured_difference_per_epsilon"]
                - qr["measured_difference_per_epsilon"],
                second_two_scale_extrapolation=sec,
                predicted_epsilon_squared=target,
                second_discrepancy=err,
            )
        )
    table(out / f"{PREFIX}.crosscheck.csv", results)
    cube = []
    amp = {
        (r["i"], r["j"]): r["epsilon_squared_coefficient"] for r in second_amplitude(h)
    }
    for idx, (inds, (num, D, pat)) in enumerate(h.cn.items()):
        hard = float(F(h.m(D), h.Z))
        slope = float(F(num, h.denom))

        def sec(q, n):
            return n * (all_tensor[q, n][idx] - hard)

        ff = 2 * sec(5, 4096) - sec(5, 2048)
        square = 2 * 4096 * sec(5, 4096) - 2048 * sec(5, 2048) if pat == (2, 2) else ""
        cube.append(
            dict(
                i=inds[0],
                j=inds[1],
                k=inds[2],
                l=inds[3],
                multiplicity="".join(map(str, pat)),
                predicted_derivative=slope,
                soft_two_scale_derivative=ff,
                absolute_first_error=abs(ff - slope),
                finest_quadrature_order_difference=sec(5, 4096) - sec(4, 4096),
                predicted_second=amp[inds[0], inds[2]] if pat == (2, 2) else "",
                soft_two_scale_second=square,
            )
        )
    table(out / f"{PREFIX}.cube.csv", cube)
    return rows, pars, results


def direct_cube(h):
    """Compare to explicit weighted least squares and local differential on all 256 configurations."""
    z = 1.0 - 2.0 * ((np.arange(1 << h.n)[:, None] >> np.arange(h.n)) & 1)
    energy = sum(z[:, i] * z[:, j] for i, j in h.edges)
    pi = np.exp(float(BETA) * energy)
    pi /= pi.sum()
    H = np.zeros_like(z)
    for i, j in h.edges:
        edge = float(BETA) * z[:, i] * z[:, j]
        H[:, i] += edge
        H[:, j] += edge
    H -= pi @ H
    T = np.column_stack([z[:, i] * z[:, j] for i, j in h.pairs])
    U = T - pi @ T
    wd = np.column_stack(
        [z[:, i] * z[:, j] * (H[:, i] + H[:, j] - 1) / 4 for i, j in h.pairs]
    )
    Q = np.column_stack([np.prod(z[:, indices], axis=1) for indices in h.cn])
    direct = []
    for ids in h.cn:
        alpha = np.bincount(ids, minlength=h.n)
        D = np.prod(z[:, ids], axis=1) * (H @ alpha / 4 + sum(alpha * (alpha - 2)) / 8)
        direct.append(pi @ D)
    design = np.sqrt(pi[:, None]) * U
    rhs = np.sqrt(pi[:, None]) * (Q - pi @ Q)
    proj = np.linalg.lstsq(design, rhs, rcond=None)[0]
    ans = np.array(direct) - (pi @ wd) @ proj
    target = np.array([float(F(item[0], h.denom)) for item in h.cn.values()])
    return float(np.max(abs(ans - target)))


def unreduced_cube(out, h):
    """A whole tensor-product quadrature with all site constraints, without radial or sign orbits."""
    q, eps = 3, 1 / 128
    t = math.sqrt(eps)
    with (out / f"{PREFIX}.parameter.csv").open() as f:
        r = next(
            x
            for x in csv.DictReader(f)
            if int(x["order"]) == q and float(x["epsilon"]) == eps
        )
    pars = [
        float(r[x])
        for x in (
            "scaled_diagonal_multiplier",
            "edge_coupling",
            "face_diagonal_coupling",
            "body_diagonal_coupling",
        )
    ]
    with (out / f"{PREFIX}.soft.csv").open() as f:
        target = {
            r["observable"]: float(r["soft_quartic"])
            for r in csv.DictReader(f)
            if int(r["order"]) == q and float(r["epsilon"]) == eps
        }
    axis, pp, _ = source_profiles(h)
    sources = {k: np.array(v, dtype=float) / B for k, v in pp.items()}
    for k, v in sources.items():
        sources[k] = v / math.sqrt(v @ h.G @ v)
    z, w = np.polynomial.hermite_e.hermegauss(q)
    w /= np.sqrt(2 * np.pi)
    spin = 1.0 - 2.0 * ((np.arange(256)[:, None] >> np.arange(8)) & 1)
    mult = np.zeros((8, 8))
    for i, j in h.pairs:
        d = sum(abs(a - b) for a, b in zip(h.pts[i], h.pts[j]))
        mult[i, j] = mult[j, i] = pars[d]
    Z = 0
    G = np.zeros((8, 8))
    mom = {
        k: 0.0
        for k in (
            "uniform_uniform",
            "single_single",
            "double_double",
            "left_face_right_face",
        )
    }
    for first in range(0, q**8, 128):
        ids = (
            np.arange(first, min(first + 128, q**8))[:, None] // (q ** np.arange(8))
        ) % q
        zs = z[ids]
        y = 1 + t * zs
        rad = np.sqrt(y)
        x = (rad[:, None, :] * spin[None, :, :]).reshape(-1, 8)
        base = np.log(w[ids] / rad).sum(axis=1) + pars[0] * zs.sum(axis=1)
        prob = np.exp(np.repeat(base, 256) + 0.5 * np.sum((x @ mult) * x, axis=1))
        Z += prob.sum()
        G += x.T @ (prob[:, None] * x)
        for label in ("uniform", "single", "double"):
            mom[label + "_" + label] += prob @ ((x @ sources[label]) ** 4)
        mom["left_face_right_face"] += (
            prob @ ((x @ sources["left_face"]) * (x @ sources["right_face"])) ** 2
        )
    return float(np.max(abs(G / Z - h.G))), max(
        abs(v / Z - target[k]) for k, v in mom.items()
    )


def coupling_check(out):
    def rows(name):
        with (out / f"{PREFIX}.{name}.csv").open() as f:
            return list(csv.DictReader(f))

    tab = rows("parameter")
    score = rows("score")
    h = Hard(SHAPES[0])
    vals = {}
    for d in (2048, 4096):
        v = next(
            r for r in tab if int(r["order"]) == 5 and float(r["epsilon"]) == 1 / d
        )
        vals[d] = [
            float(v["scaled_diagonal_multiplier"]) * math.sqrt(d),
            (float(v["edge_coupling"]) - float(BETA)) * d,
            float(v["face_diagonal_coupling"]) * d,
            float(v["body_diagonal_coupling"]) * d,
        ]
    hard = [(1 - float(BETA) * sum(h.G[0, j] for j in (1, 2, 4))) / 2] + [
        float(
            next(r for r in score if r["shape"] == h.label and int(r["distance"]) == i)[
                "soft_coupling_epsilon_slope"
            ]
        )
        for i in (1, 2, 3)
    ]
    result = []
    for k, name in enumerate(
        (
            "diagonal_multiplier_over_sqrt_epsilon",
            "edge",
            "face_diagonal",
            "body_diagonal",
        )
    ):
        val = 2 * vals[4096][k] - vals[2048][k]
        result.append(
            dict(
                parameter=name,
                hard_prediction=hard[k],
                two_scale_soft=val,
                discrepancy=val - hard[k],
            )
        )
    table(out / f"{PREFIX}.coupling-check.csv", result)


def audit(out):
    def read(name):
        with (out / f"{PREFIX}.{name}.csv").open() as f:
            return list(csv.DictReader(f))

    h = Hard(SHAPES[0])
    direct = direct_cube(h)
    softG, raw = unreduced_cube(out, h)
    assert direct < 3e-13 and softG < 1e-12 and raw < 2e-12
    with gzip.open(out / f"{PREFIX}.tensor.csv.gz", "rt") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 11556
    for r in rows:
        lo, hi = F(r["certified_lower"]), F(r["certified_upper"])
        assert lo <= hi and (lo > 0 if r["sign"] == "positive" else lo == hi == 0)
    amp = read("amplitude")
    assert len(amp) == 367 and all(F(r["lower"]) > 0 for r in amp)
    coupling = read("score")
    assert all(
        F(r["soft_coupling_lower"]) > 0
        if int(r["distance"]) == 1
        else F(r["soft_coupling_upper"]) < 0
        for r in coupling
    )
    src = read("source")
    assert all(
        F(r["slope_interval_lower"]) > 0
        if r["slope_sign"] == "positive"
        else F(r["slope_interval_lower"]) == F(r["slope_interval_upper"]) == 0
        for r in src
    )
    soft = read("cube")
    assert len(soft) == 330
    err = max(float(r["absolute_first_error"]) for r in soft)
    qerr = max(abs(float(r["finest_quadrature_order_difference"])) for r in soft)
    serr = max(
        abs(float(r["predicted_second"]) - float(r["soft_two_scale_second"]))
        for r in soft
        if r["predicted_second"]
    )
    pars = read("parameter")
    cres = max(float(r["max_constraint_residual"]) for r in pars)
    assert err < 3e-7 and serr < 1e-7 and cres < 3e-13
    coupling_check(out)
    lines = [
        f"Hard 256-state direct weighted least squares vs exact-dyadic calculation, maximum over 330 fourth tensor entries = {direct:.6g}",
        f"Independent full 3^8 radial x 256 signs quadrature at epsilon=1/128: maximum of all 36 individual covariance errors = {softG:.6g}",
        f"Unsymmetrized versus symmetry-reduced quartic expectations on the same grid, maximum = {raw:.6g}",
        f"Continuous cube: 21 positive quadratures with true moment constraints fitted, max aggregate residual = {cres:.6g}",
        f"All 330 cube tensor entries, max absolute first derivative discrepancy after Richardson extrapolation = {err:.6g}",
        f"All 330 cube tensor entries, max finest order-5/order-4 secant difference = {qerr:.6g}",
        f"All 28 cube two-site amplitude pairs, max absolute second-coefficient discrepancy = {serr:.6g}",
        "All 11556 rational tensor intervals, 367 amplitude-pair intervals, 367 soft-coupling intervals and 28 source intervals checked.",
    ]
    (out / f"{PREFIX}.check.txt").write_text("\n".join(lines) + "\n")
    return lines


def publish(out):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    def rd(n):
        with (out / f"{PREFIX}.{n}.csv").open() as f:
            return list(csv.DictReader(f))

    src, sg, amp, soft, check, score = map(
        rd, ("source", "sign", "amplitude", "soft", "crosscheck", "score")
    )
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.7), constrained_layout=True)
    for ax, obs, title in zip(
        axes,
        (
            (
                ("uniform_uniform", "Uniform"),
                ("single_single", "Single lobe"),
                ("double_double", "Double lobe"),
                ("left_face_right_face", "Separated faces"),
            ),
            (
                ("site_0_0_1_1", "Edge pair"),
                ("site_0_0_3_3", "Face diagonal"),
                ("site_0_0_7_7", "Body diagonal"),
            ),
        ),
        ("First-order magnetic response", "Second-order amplitude response"),
    ):
        for j, (name, label) in enumerate(obs):
            ss = [r for r in soft if r["order"] == "5" and r["observable"] == name]
            abs2 = bool(ss[0]["predicted_epsilon_squared"])
            a, b = (
                ("measured_zero_slope_per_epsilon_squared", "predicted_epsilon_squared")
                if abs2
                else ("measured_difference_per_epsilon", "predicted_hard_slope")
            )
            ax.plot(
                [float(r["lambda_value"]) for r in ss],
                [100 * abs(float(r[a]) / float(r[b]) - 1) for r in ss],
                marker=("o", "s", "^", "D")[j],
                ms=3.5,
                lw=1.3,
                color=("#315985", "#147363", "#a76018", "#8f4782")[j],
                label=label,
            )
        ax.set(
            xscale="log",
            yscale="log",
            xlabel=r"Freezing strength $\lambda$",
            title=title,
        )
        ax.set_xticks([32, 128, 512, 2048], ["32", "128", "512", "2048"])
        ax.grid(axis="y", which="major", color="#d9dce1", lw=0.6)
        ax.spines[["top", "right"]].set_visible(False)
        ax.legend(fontsize=8, frameon=False)
    axes[0].set_ylabel("Secant deviation from hard coefficient (%)")
    fig.savefig(out / f"{PREFIX}.png", dpi=180)
    plt.close(fig)
    lines = []
    put = lines.append
    put("# 真实最近邻方盒的硬端四阶冻结导数")
    put("")
    put(
        r"在自由 \(2^3,\,2\times2\times3,\,2\times2\times4,\,3\times3\times2\) 盒，固定全部二点、取 \(\beta_*=0.221654626\)，按对称指标各计一次的 **11,556 个四阶张量条目中，11,189 个硬端一阶导数严格为正**。其余 367 个恰是 \(x_i^2x_j^2\)、\(i\ne j\)，一阶严格为零，二阶首项全部严格正。这里的正方向是 \(\epsilon=(2\lambda)^{-1}\) 从零增大，即从硬自旋开始放松模长。[张量逐项有理区间](hard-freeze-probe.tensor.csv.gz) · [二阶振幅系数](hard-freeze-probe.amplitude.csv)"
    )
    put("")
    put("## 磁化与分离的四阶累积量")
    put("")
    put(
        r"令 \(Y_a=a\cdot x\)，每个源按原自由 Ising 协方差单独归一到方差一。下表中的 \(S\) 是原点右导数 \(\partial_\epsilon\)。因所有二点沿软化路径固定，四阶矩和四阶累积量的这一导数相同，Binder 缺口 \(3-EY_a^4\) 的导数取相反号。"
    )
    put("")
    put(
        "| 自由盒 | 均匀源硬 Binder | 均匀 S | 正单瓣 S | 正双瓣 S | 分离两面硬 κ | 分离两面 S |"
    )
    put("|---|---:|---:|---:|---:|---:|---:|")

    def sel(sh, a, b):
        return next(
            r
            for r in src
            if r["shape"] == sh and r["source_a"] == a and r["source_b"] == b
        )

    for shape in SHAPES:
        sh = tag(shape)
        un, si, db, sep = [
            sel(sh, a, b)
            for a, b in (
                ("uniform", "uniform"),
                ("single", "single"),
                ("double", "double"),
                ("left_face", "right_face"),
            )
        ]
        put(
            f"| {sh.replace('x', ' × ')} | {-float(un['hard_cumulant']):.6f} | {float(un['hard_epsilon_slope']):.6f} | {float(si['hard_epsilon_slope']):.6f} | {float(db['hard_epsilon_slope']):.6f} | {float(sep['hard_cumulant']):.8f} | {float(sep['hard_epsilon_slope']):.8f} |"
        )
    put("")
    put(
        r"预先指定的最长轴坐标记为 \(s\)，其余为 \(u,v\)，三者格点范围均为 \([-1,1]\)。横向权为 \(w=\exp[-(u-1/5)^2-(v+1/4)^2]\)，单瓣取 \(w e^{-3(s+3/4)^2}\)，双瓣再加上反射瓣。分离探针 \(A,B\) 分别只在 \(s=-1,+1\) 的端面使用同一横向权。两端最短距离依次为 1、2、3、2 条键。表中的混合量为 \(\kappa(A,A,B,B)=EA^2B^2-1-2(EAB)^2\)。分离两面的导数中，四站皆异的贡献依次占 18.3%、25.8%、32.0%、36.2%，余下来自一站重复的项。[硬矩、导数、认证区间和按重数拆分](hard-freeze-probe.source.csv) · [逐站源权和编号](hard-freeze-probe.geometry.csv)"
    )
    put("")
    put("## 对所有非负源的有限盒结论")
    put("")
    put(
        "| 自由盒 | 四站皆异的条数 | 最小一阶导数 | 最大一阶导数 | 不同两站振幅对的最小二阶系数 |"
    )
    put("|---|---:|---:|---:|---:|")
    for shape in SHAPES:
        sh = tag(shape)
        r = next(x for x in sg if x["shape"] == sh and x["multiplicity"] == "1111")
        v = min(
            float(x["epsilon_squared_coefficient"]) for x in amp if x["shape"] == sh
        )
        put(
            f"| {sh.replace('x', ' × ')} | {r['entries']} | {float(r['min_slope']):.8f} | {float(r['max_slope']):.8f} | {v:.8f} |"
        )
    put("")
    put(
        r"对这四个固定自由盒，任选四个非负线性磁源，它们的混合四阶累积量向软侧的一阶导数非负。每个非零单源的四阶矩一阶严格增大。对于不交支撑的 \(A,A,B,B\)，若至少一瓣含两个有正权的站，亦为一阶严格增大。两瓣各为不同单点时，首项是 \(\epsilon^2[\operatorname{Cov}(H_i,H_j)+J_{ij}G_{ij}]/4\)。固定盒只有有限多个张量分量，全部导数的首个非零项均正，故存在靠近硬端的一段共同正号区间。区间的定量宽度、向大体积的传递及中段的符号仍待确定。[硬端展开及局部论证](../work/hard-freeze-probe.md) · [各重数的计数与极值](hard-freeze-probe.sign.csv)"
    )
    put("")
    put("## 二点调节产生的负非邻耦合")
    put("")
    put(
        r"在连续密度的指数中写 \(+\theta_{ij}x_i x_j\)。四个盒共 93 条原边，其 \(\partial_\epsilon\theta_{ij}(0)\) 全正。274 个原非边的导数全负。八点立方体的最近邻、面对角和体对角三类依次为 \(+0.00975863160,-0.000312958139,-0.0000168916732\)。因此充分靠近硬端时，每个原非邻对给定其余连续坐标后的条件协方差为负，而所固定的未条件化二点仍为原正值。此处是规定物理最近邻硬模型的全二点调节。[软耦合、符号边际补偿及有理区间](hard-freeze-probe.score.csv) · [连续立方体的独立调节参数](hard-freeze-probe.coupling-check.csv)"
    )
    put("")
    put("## 连续立方体的独立复算")
    put("")
    put(
        r"直接积分真实连续势。取 \(x_i=\sigma_i(1+\sqrt\epsilon\,z_i)^{1/2}\)，保留雅可比，对每个 \(z_i\) 分别用 3、4、5 阶正 Gauss–Hermite 求积。每阶、每个 \(\lambda=32,64,\ldots,2048\) 均重新解四个独立约束参数，它们由立方对称性代表全部 36 个二点条件。在另一次未做对称压缩的 \(3^8\times256\) 求和中，36 项二点的最大残差为 \(8.5\times10^{-15}\) 以内。温度、源和所有二点都与硬计算一致。"
    )
    put("")
    put("![硬端一阶磁化响应与二阶振幅响应的连续积分割线收敛](hard-freeze-probe.png)")
    put("")
    put(
        r"图中每条割线以相应的硬端系数归一。取 \(\epsilon=1/2048,1/4096\) 两个最细步长作线性外推，均匀与分离双面的结果分别为 0.284585058、0.021534909。全部 330 个立方体张量的一阶结果最大绝对差为 \(2.10\times10^{-7}\)。28 个不同两站振幅对的二阶系数最大绝对差为 \(3.93\times10^{-8}\)。这些差值衡量独立的软求积与外推精度。上面的硬端符号由整数证书单独保证。[各强度的软矩](hard-freeze-probe.soft.csv) · [末两档外推](hard-freeze-probe.crosscheck.csv) · [全部 330 个立方体条目](hard-freeze-probe.cube.csv)"
    )
    put("")
    put("## 复算")
    put("")
    put(
        r"硬态计算把每个自旋构形的 Boltzmann 权夹进 \(2^{-112}\) 网格，在整数上作完整 Walsh 变换。投影的候选解在 \(2^{-96}\) 网格上保留，使用精确整数残差、Gram 矩阵的正下界和有理区间认证符号。四盒最差的张量有理中心半径小于 \(1.42\times10^{-23}\)。程序固定使用单线程，无热抽样误差。输入是指定的数值耦合 \(\beta_*\)，各盒均为有限自由体积。[逐盒误差预算](hard-freeze-probe.certificate.csv) · [独立核验记录](hard-freeze-probe.check.txt) · [源码](../work/hard-freeze-probe.py)"
    )
    put("")
    put("从研究单元目录运行。")
    put("")
    put("~~~sh")
    put(
        "uv run --no-project --with numpy --with matplotlib python work/hard-freeze-probe.py all --output output --publish"
    )
    put("~~~")
    (out / f"{PREFIX}.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=("hard", "soft", "check", "all"))
    ap.add_argument("--output", type=Path, default=Path("output"))
    ap.add_argument("--publish", action="store_true")
    x = ap.parse_args()
    t0 = time.process_time()
    if x.mode in ("hard", "all"):
        run_hard(x.output)
    if x.mode in ("soft", "all"):
        run_soft(x.output)
    if x.mode in ("check", "all"):
        audit(x.output)
    if x.publish:
        publish(x.output)
    print(f"{x.mode} CPU_seconds={time.process_time() - t0:.6f}")
