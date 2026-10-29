#!/usr/bin/env python3
"""Exact finite certificate for the seven-site field-removal bootstrap cuts.

Only Python's standard library is used.  This checks the algebra, the finite
geometries, and the rational interval certificate in bootstrap-field-cuts.md.
GHS, Gibbs identities, and model reflection positivity are stated theorem
inputs; this script does not purport to prove those theorems.
"""

from fractions import Fraction as F
from itertools import combinations
import argparse
import json


class P:
    """Tiny exact commutative polynomial algebra; monomials are name tuples."""

    def __init__(self, value=0):
        if isinstance(value, P):
            self.c = dict(value.c)
        elif isinstance(value, dict):
            self.c = {k: F(v) for k, v in value.items() if v}
        else:
            self.c = {(): F(value)} if value else {}

    @classmethod
    def var(cls, name):
        return cls({(name,): 1})

    def __add__(self, other):
        out = dict(self.c)
        for k, v in P(other).c.items():
            out[k] = out.get(k, 0) + v
        return P(out)

    __radd__ = __add__

    def __neg__(self):
        return P({k: -v for k, v in self.c.items()})

    def __sub__(self, other):
        return self + -P(other)

    def __rsub__(self, other):
        return P(other) + -self

    def __mul__(self, other):
        out = {}
        for k, v in self.c.items():
            for l, w in P(other).c.items():
                key = tuple(sorted(k + l))
                out[key] = out.get(key, 0) + v * w
        return P(out)

    __rmul__ = __mul__

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        out = P(1)
        for _ in range(n):
            out = out * self
        return out

    def diff(self, name):
        out = {}
        for k, v in self.c.items():
            multiplicity = k.count(name)
            if multiplicity:
                l = list(k)
                l.remove(name)
                out[tuple(l)] = v * multiplicity
        return P(out)


def identity(left, right):
    assert not (P(left) - right).c, (P(left) - right).c


def f1(t, r):
    return (r * (1 + t * t) / t - 1) / 5


def f2(t):
    return 2 * t * t / (1 + t**4)


def alpha(t, r):
    return 2 * t / (1 - t * r)


def edge_floor(t):
    return (t + t**3) / (1 + t**4)


def h6(t):
    return 2 * t * (3 + 10 * t * t + 3 * t**4) / (
        1 + 15 * t * t + 15 * t**4 + t**6
    )


def box_bound(tlo, thi, rlo, rhi):
    """Outward bound, using the monotonicities proved in the note."""
    assert 0 < tlo <= thi < 1 and 0 <= rlo <= rhi < 1
    floors = {
        "central_DLR_plus_RP": f1(thi, rlo) - rhi**2,
        "plaquette_deletion": f2(tlo) - rhi**2,
    }
    selected = max(floors, key=floors.get)
    delta = max(F(0), floors[selected])
    return {
        "t_interval": [tlo, thi],
        "r_interval": [rlo, rhi],
        "covariance_floors": floors,
        "selected_row": selected,
        "delta": delta,
        "alpha_lower": alpha(tlo, rlo),
        "response_lower": alpha(tlo, rlo) * delta**2,
    }


def algebra_checks():
    t, r = P.var("t"), P.var("r")
    d2, d4 = 1 + t**2, 1 + 6 * t**2 + t**4
    d6 = 1 + 15 * t**2 + 15 * t**4 + t**6
    # (2 H_2 - H_4) d2 d4 = 16 t^3.
    identity(4 * t * d4 - 4 * t * d2**2, 16 * t**3)
    # (3 H_2 - H_6) d6 = 64 t^3, after cancelling d2.
    identity(6 * t * d6 - 2 * t * (3 + 10 * t**2 + 3 * t**4) * d2,
             64 * t**3 * d2)
    # Rational derivative numerators establish all endpoint envelopes.
    n, d = r * (1 + t**2) - t, 5 * t
    identity(n.diff("t") * d - n * d.diff("t"), 5 * r * (t**2 - 1))
    n, d = 2 * t**2, 1 + t**4
    identity(n.diff("t") * d - n * d.diff("t"), 4 * t * (1 - t**4))
    n, d = 2 * t, 1 - t * r
    identity(n.diff("t") * d - n * d.diff("t"), 2)
    identity(n.diff("r") * d - n * d.diff("r"), 2 * t**2)
    n, d = t + t**3, 1 + t**4
    identity(n.diff("t") * d - n * d.diff("t"),
             (1 - t**2) * (1 + 4 * t**2 + t**4))

    # Generic affine dual identities; no numerical parameter sampling.
    T, q, o, a, delta, z, b1, b2 = map(
        P.var, ("T", "q", "o", "a", "delta", "r_squared", "f1", "f2")
    )
    D = o + 4 * q - 5 * b1
    R = q - o
    plaquette = q - b2
    shifted = T - a * (2 * delta * (q - z) - delta**2)
    target = T - a * delta**2
    identity(target, shifted + F(2, 5) * a * delta * (D + R)
             + 2 * a * delta * (b1 - z - delta))
    identity(target, shifted + 2 * a * delta * plaquette
             + 2 * a * delta * (b2 - z - delta))
    x, c = P.var("x"), P.var("c")
    identity(x**2 - (2 * c * x - c**2), (x - c)**2)


def geometry_checks():
    leaves = [tuple(s if j == k else 0 for j in range(3))
              for k in range(3) for s in (1, -1)]
    dot = lambda u, v: sum(x * y for x, y in zip(u, v))
    counts = {"A": 0, "B": 0}
    for triple in combinations(leaves, 3):
        opposite = any(dot(a, b) == -1 for a, b in combinations(triple, 2))
        counts["A" if opposite else "B"] += 1
        assert any(all(dot(a, b) == 0 for b in triple if b != a) for a in triple)
    assert counts == {"A": 12, "B": 8}
    pair_counts = {"opposite": 0, "perpendicular": 0}
    for a, b in combinations(leaves, 2):
        pair_counts["opposite" if dot(a, b) == -1 else "perpendicular"] += 1
    assert pair_counts == {"opposite": 3, "perpendicular": 12}

    # theta(x1,x2,x3)=(x2,x1,x3), O=sigma_e1-sigma_-e2.
    theta = lambda v: (v[1], v[0], v[2])
    terms = [((1, 0, 0), 1), ((0, -1, 0), -1)]
    rp = {"q_perpendicular": 0, "q_opposite": 0}
    assert all(v[0] - v[1] > 0 for v, _ in terms)
    for a, ca in terms:
        for b, cb in terms:
            product = dot(a, theta(b))
            assert product in (-1, 0)
            key = "q_opposite" if product == -1 else "q_perpendicular"
            rp[key] += ca * cb
    assert rp == {"q_perpendicular": 2, "q_opposite": -2}

    star = set(leaves) | {(0, 0, 0)}
    translations = {tuple(x - y for x, y in zip(a, b)) for a in star for b in star}
    overlaps = []
    for v in translations - {(0, 0, 0)}:
        overlaps.append(sum(tuple(x + y for x, y in zip(a, v)) in star for a in star))
    assert max(overlaps) == 2
    return {"triple_counts": counts, "pair_counts": pair_counts,
            "RP_expansion": rp, "maximum_nonzero_translation_overlap": max(overlaps)}


def certificate(rlo, rhi, delta, expected_response):
    lo, split, hi = F(1, 5), F(43, 200), F(1, 4)
    a = alpha(lo, rlo)
    low_slack = f1(split, rlo) - rhi**2 - delta
    high_slack = f2(split) - rhi**2 - delta
    assert low_slack > 0 and high_slack > 0
    assert a * delta**2 == expected_response
    cells = [box_bound(lo, split, rlo, rhi), box_bound(split, hi, rlo, rhi)]
    assert all(c["delta"] >= delta for c in cells)
    return {
        "t_interval": [lo, hi], "split": split, "r_interval": [rlo, rhi],
        "delta": delta, "alpha_lower": a, "response_lower": a * delta**2,
        "outward_scalar_slack_low_cell": low_slack,
        "outward_scalar_slack_high_cell": high_slack,
        "dual_weight_shifted_tangent": F(1),
        "dual_weight_DLR_and_RP_each": 2 * a * delta / 5,
        "dual_weight_plaquette": 2 * a * delta,
        "cells": cells,
    }


def main():
    algebra_checks()
    geometry = geometry_checks()
    fixed = certificate(F(3, 10), F(3, 10), F(1, 600), F(1, 846000))
    window = certificate(F(299, 1000), F(301, 1000), F(1, 3000), F(1, 21154500))
    tlo, thi, rlo, rhi = F(1, 5), F(21, 100), F(299, 1000), F(301, 1000)
    nonempty_slacks = {
        "target_r_above_free_star": rlo - thi,
        "locked_leaf_r_above_target": h6(tlo) - rhi,
        "edge_deletion_floor": rlo - edge_floor(thi),
        "perpendicular_deletion_floor": f1(thi, rlo) - f2(thi),
    }
    assert all(v > 0 for v in nonempty_slacks.values())
    result = {
        "status": "exact identities and interval certificates passed",
        "scope": "conditional lower bounds on stated finite feasible slices; not exact minima",
        "geometry": geometry,
        "fixed_r_certificate": fixed,
        "r_window_certificate": window,
        "auxiliary_ferromagnet_nonempty_subrectangle": {
            "t_interval": [tlo, thi], "r_interval": [rlo, rhi], "slacks": nonempty_slacks,
        },
    }
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", help="Optional exact JSON certificate path")
    args = parser.parse_args()
    data = json.dumps(result, indent=2, default=str) + "\n"
    if args.output:
        with open(args.output, "w", encoding="utf-8") as out:
            out.write(data)
    print(data, end="")


if __name__ == "__main__":
    main()
