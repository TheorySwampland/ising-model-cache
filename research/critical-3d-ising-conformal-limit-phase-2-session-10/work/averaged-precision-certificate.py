#!/usr/bin/env python3
"""Exact new translation-averaged precision certificate.

Reads the saved PG eight-spin moment counts. No spin configurations,
partition sums, or prior checker are evaluated anew. All acceptance
decisions use Fraction. Floating point is diagnostic output only.
"""

from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
import json


BASELINE = "e476d31912218c7b6f626411a95fdb46ad755a39"
LOWER, UPPER = F(2043, 10000), F(1, 4)
HERE = Path(__file__).resolve().parent


def trim(p):
    p = list(p)
    while len(p) > 1 and not p[-1]:
        p.pop()
    return p


def add(*ps):
    out = [F(0)] * max(map(len, ps))
    for p in ps:
        for i, x in enumerate(p):
            out[i] += x
    return trim(out)


def scale(p, c):
    return trim([c * x for x in p])


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def power(p, n):
    out = [F(1)]
    for _ in range(n):
        out = mul(out, p)
    return out


def evaluate(p, t):
    ans = F(0)
    for c in reversed(p):
        ans = ans * t + c
    return ans


def bernstein(p, lo=LOWER, hi=UPPER):
    n = len(p) - 1
    # First substitute t=lo+(hi-lo)x, then change the power basis.
    q = [sum((p[j] * comb(j, k) * lo ** (j-k) * (hi-lo) ** k
              for j in range(k, n+1)), F(0)) for k in range(n+1)]
    return [sum((q[k] * F(comb(i, k), comb(n, k))
                 for k in range(i+1)), F(0)) for i in range(n+1)]


def encode(x):
    if isinstance(x, F):
        return str(x)
    if isinstance(x, dict):
        return {k: encode(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [encode(v) for v in x]
    return x


raw = (HERE / "precision-gluing-certificate.json").read_bytes()
saved = json.loads(raw)
assert saved["status"] == "PASS"
counts = saved["enumeration"]["counts_by_disagreements"]
weights = [mul(power([1, 1], 12-m), power([1, -1], m)) for m in range(13)]


def transform(row):
    return scale(add(*(scale(p, F(c)) for c, p in zip(row, weights))), F(1, 256))


z = transform(counts["partition"])
distance_n = [scale(transform(row), F(1, comb(3, d)))
              for d, row in enumerate(counts["distance_sums"])]


def krawtchouk(s, d):
    return sum((-1)**j * comb(s, j) * comb(3-s, d-j)
               for j in range(max(0, d-(3-s)), min(s, d)+1))


numerators = [add(*(scale(distance_n[d], krawtchouk(s, d)) for d in range(4)))
              for s in range(4)]
assert distance_n[0] == z
positivity = []
for s, n in enumerate(numerators):
    bs = bernstein(n)
    assert min(bs) > 0
    positivity.append({"sector": s, "degree": len(n)-1,
                       "minimum_bernstein": min(bs)})

dispersion = []
for s in range(1, 4):
    n0, ns = numerators[0], numerators[s]
    nn = mul(ns, n0)
    polynomial = add(
        mul([1, 0, -1], mul(z, add(n0, scale(ns, -1)))),
        scale(mul([0, 1], nn), 2*s),
        scale(mul([1, 0, -1], nn), -F(4*s, 5)),
    )
    bs = bernstein(polynomial)
    assert min(bs) > 0
    dispersion.append({"sector": s, "degree": len(polynomial)-1,
                       "polynomial": polynomial,
                       "minimum_bernstein": min(bs),
                       "all_bernstein": bs})


def child_data(t):
    zz = evaluate(z, t)
    g = [evaluate(n, t) / zz for n in distance_n]
    lam = [evaluate(n, t) / zz for n in numerators]
    # Boolean Fourier inverse of G^{-1}; q_d depends on Hamming distance.
    q = [sum((F(krawtchouk(d, s), 8) / lam[s]
              for s in range(4)), F(0)) for d in range(4)]
    assert sum(F(comb(3, d)) * q[d] for d in range(4)) == 1/lam[0]
    a, b = t*t/(1-t*t), t/(1-t*t)
    mass = 1/lam[0] - 3*t/(1+t)
    ds = [b+(1/lam[s]-1/lam[0])/(2*s) for s in range(1, 4)]
    return g, lam, q, a, b, mass, ds


upper = child_data(UPPER)
assert upper[5] > -F(3, 16)
assert min(child_data(LOWER)[6]) > F(2, 5)


def translation_check(t, side=4):
    """Compare all entries of the 8-shift average to its local kernel.

    This constructs only the certified approximation matrices. It does
    not enumerate the physical 64-spin torus or obtain its covariance.
    """
    verts = list(product(range(side), repeat=3))
    g, lam, q, a, b, mass, ds = child_data(t)
    # Check the 8 by 8 exact child inverse from saved moment data.
    child = list(product(range(2), repeat=3))
    for x in child:
        for y in child:
            value = sum((g[sum(xi != zi for xi, zi in zip(x, zc))]
                         * q[sum(zi != yi for zi, yi in zip(zc, y))]
                         for zc in child), F(0))
            assert value == int(x == y)
    checked = 0
    for x in verts:
        for y in verts:
            actual = F(0)
            for shift in product(range(2), repeat=3):
                bx = tuple(((xj-sj) % side)//2 for xj, sj in zip(x, shift))
                by = tuple(((yj-sj) % side)//2 for yj, sj in zip(y, shift))
                if bx == by:
                    actual += q[sum(xj != yj for xj, yj in zip(x, y))]
                if x == y:
                    actual += 3*a
                elif bx != by:
                    distances = [(xj-yj) % side for xj, yj in zip(x, y)]
                    if sum(d != 0 for d in distances) == 1 and any(d in (1, side-1) for d in distances):
                        actual -= b
            actual /= 8
            diffs = [(xj-yj) % side for xj, yj in zip(x, y)]
            d = sum(v != 0 for v in diffs)
            expected = F(0)
            if all(v in (0, 1, side-1) for v in diffs):
                expected = q[d] / 2**d
            if x == y:
                expected += 3*a
            elif d == 1 and all(v in (0, 1, side-1) for v in diffs):
                expected -= b/2
            assert actual == expected
            checked += 1
    # Check the multiaffine symbol at every corner c_j in {-1,1}.
    corner_checks = []
    for cs in product((-1, 1), repeat=3):
        symbol = q[0]+3*a+(q[1]-b)*sum(cs)
        symbol += q[2]*(cs[0]*cs[1]+cs[0]*cs[2]+cs[1]*cs[2])
        symbol += q[3]*cs[0]*cs[1]*cs[2]
        s = sum(c == -1 for c in cs)
        assert symbol == 1/lam[s]+3*a-b*(3-2*s)
        target = mass+F(2, 5)*sum(1-c for c in cs)
        assert symbol >= target
        corner_checks.append({"cosines": cs, "slack": symbol-target})
    return {"t": t, "torus_sites": side**3, "translated_partitions": 8,
            "entries_compared": checked, "corners": corner_checks}


record = {
    "status": "PASS",
    "baseline": BASELINE,
    "scope": "New approximation-matrix and polynomial certificate; no physical torus spin sum and no critical soft-mode bound.",
    "saved_input": {"path": "precision-gluing-certificate.json", "sha256": sha256(raw).hexdigest(),
                    "new_spin_enumerations": 0},
    "interval": [LOWER, UPPER],
    "sector_numerator_positivity": positivity,
    "dispersion_lower": F(2, 5),
    "dispersion_certificates": dispersion,
    "uniform_mass_lower": -F(3, 16),
    "upper_endpoint_mass": upper[5],
    "mass_slack": upper[5]+F(3, 16),
    "hard_region": "sum_j(1-cos(q_j)) >= 1",
    "hard_precision_lower": F(17, 80),
    "translation_checks": [translation_check(t) for t in (LOWER, UPPER)],
    "diagnostics": [{"t": str(t), "mass": float(child_data(t)[5]),
                     "corner_dispersion": [float(v) for v in child_data(t)[6]]}
                    for t in (LOWER, UPPER)],
}
(HERE / "averaged-precision-certificate.json").write_text(json.dumps(encode(record), indent=2)+"\n")
print("PASS: 3 positive full-interval dispersion polynomials, 4 positive sector numerators,")
print("8192 exact translated-matrix entries, and hard-mode precision >17/80.")
