#!/usr/bin/env python3
"""Exact finite algebra for field-removal-pin-certificate.md.

The cleared one-spin-tilt identity is checked as a formal polynomial in
eight independent variables, not by floating-point samples.  Rational
constant and neighbor-geometry checks are separate.  The checker does
not prove GHS, FKG, the path covariance argument, or the continuum claim.
"""

import argparse
from fractions import Fraction as F
from itertools import combinations
import json
from pathlib import Path


class Poly:
    dimension = 8

    def __init__(self, value=0):
        if isinstance(value, dict):
            self.terms = {k: v for k, v in value.items() if v}
        elif isinstance(value, Poly):
            self.terms = dict(value.terms)
        else:
            self.terms = {(0,) * self.dimension: value} if value else {}

    @classmethod
    def variable(cls, index):
        exponent = [0] * cls.dimension
        exponent[index] = 1
        return cls({tuple(exponent): 1})

    def __add__(self, other):
        out = dict(self.terms)
        for key, value in Poly(other).terms.items():
            out[key] = out.get(key, 0) + value
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({key: -value for key, value in self.terms.items()})

    def __sub__(self, other):
        return self + -Poly(other)

    def __rsub__(self, other):
        return Poly(other) + -self

    def __mul__(self, other):
        out = {}
        for left, lv in self.terms.items():
            for right, rv in Poly(other).terms.items():
                key = tuple(a + b for a, b in zip(left, right))
                out[key] = out.get(key, 0) + lv * rv
        return Poly(out)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        out = Poly(1)
        for _ in range(exponent):
            out = out * self
        return out


def check_tilt_identity():
    ma, mb, mc, ab, ac, bc, abc, r = [Poly.variable(i) for i in range(8)]
    denominator = 1 - r * ma

    # Direct cumulant of the tilted moments, multiplied by denominator^3.
    direct = (
        (abc - r * bc) * denominator**2
        - ((ma - r) * (bc - r * abc)
           + (mb - r * ab) * (ac - r * mc)
           + (mc - r * ac) * (ab - r * mb)) * denominator
        + 2 * (ma - r) * (mb - r * ab) * (mc - r * ac)
    )
    cumulant = abc - ma * bc - mb * ac - mc * ab + 2 * ma * mb * mc
    transformed = (1 - r**2) * (
        cumulant * denominator + 2 * r * (ab - ma * mb) * (ac - ma * mc)
    )
    difference = direct - transformed
    assert not difference.terms
    return {
        "formal_variables": ["m_a", "m_b", "m_c", "m_ab", "m_ac", "m_bc", "m_abc", "r"],
        "cleared_denominator": "(1-r*m_a)^3",
        "normal_form_terms_each_side": len(direct.terms),
        "difference_terms": 0,
        "universal_polynomial_identity": True,
    }


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def l1(x, y):
    return sum(abs(a - b) for a, b in zip(x, y))


def check_neighbor_geometry():
    neighbors = [(1, 0, 0), (-1, 0, 0), (0, 1, 0),
                 (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    checked = 0
    paths = 0
    for triple in combinations(neighbors, 3):
        selected = next(a for a in triple if all(dot(a, b) == 0 for b in triple if b != a))
        for target in triple:
            if target == selected:
                continue
            middle = tuple(a + b for a, b in zip(selected, target))
            path = (selected, middle, target)
            assert len(set(path)) == 3 and (0, 0, 0) not in path
            assert l1(path[0], path[1]) == l1(path[1], path[2]) == 1
            assert l1(path[0], path[2]) != 1
            paths += 1
        checked += 1
    assert checked == 20 and paths == 40
    return {"neighbor_triples": checked, "induced_two_edge_paths_avoiding_pin": paths}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    t_lower, t_upper = F(1, 5), F(1, 4)
    exponential_ratio = (1 + t_upper) / (1 - t_upper)
    q_endpoint = 4 * exponential_ratio**6 / (1 + exponential_ratio**6)**2
    assert q_endpoint == F(11390625, 66863329) > F(1, 6)
    q_floor = F(1, 6)
    slope_floor = t_lower * q_floor
    covariance_floor = q_floor * slope_floor**2
    cumulant_floor = 2 * t_lower * covariance_floor**2
    assert slope_floor == F(1, 30)
    assert covariance_floor == F(1, 5400)
    assert cumulant_floor == F(1, 72900000)

    report = {
        "status": "PASS",
        "arithmetic": "integer multivariate polynomials and fractions.Fraction",
        "scope": "Universal tilt algebra, rational constants, and listed cubic neighbor geometries; model inequalities are proved in the note.",
        "tilt_identity": check_tilt_identity(),
        "parameter_interval_t": [str(t_lower), str(t_upper)],
        "sech_squared_at_upper_endpoint": str(q_endpoint),
        "sech_squared_floor": str(q_floor),
        "strict_sech_margin": str(q_endpoint - q_floor),
        "chain_regression_slope_floor": str(slope_floor),
        "perpendicular_neighbor_covariance_floor": str(covariance_floor),
        "distinct_neighbor_pinned_cumulant_floor": str(cumulant_floor),
        "geometry": check_neighbor_geometry(),
    }
    rendered = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
