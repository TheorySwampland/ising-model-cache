#!/usr/bin/env python3
"""Exact three-replica row compiler; finite algebra only, not an LP solve."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import permutations, product
import json
from pathlib import Path


class Poly:
    """Sparse rational polynomial in a fixed number of formal variables."""
    def __init__(self, n, terms=None):
        self.n = n
        self.terms = {k: Q(v) for k, v in (terms or {}).items() if v}

    @classmethod
    def const(cls, n, value):
        return cls(n, {(0,) * n: Q(value)})

    @classmethod
    def var(cls, n, index):
        key = tuple(int(i == index) for i in range(n))
        return cls(n, {key: Q(1)})

    def cast(self, other):
        if isinstance(other, Poly):
            assert other.n == self.n
            return other
        return self.const(self.n, other)

    def __add__(self, other):
        out = defaultdict(Q, self.terms)
        for k, v in self.cast(other).terms.items():
            out[k] += v
        return Poly(self.n, out)

    __radd__ = __add__

    def __neg__(self):
        return Poly(self.n, {k: -v for k, v in self.terms.items()})

    def __sub__(self, other):
        return self + -self.cast(other)

    def __rsub__(self, other):
        return self.cast(other) - self

    def __mul__(self, other):
        out = defaultdict(Q)
        for a, x in self.terms.items():
            for b, y in self.cast(other).terms.items():
                out[tuple(u + v for u, v in zip(a, b))] += x * y
        return Poly(self.n, out)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        out = self.const(self.n, 1)
        for _ in range(exponent):
            out = out * self
        return out

    def __eq__(self, other):
        return self.terms == self.cast(other).terms


LABELS = "iabc"
MASKS = {"m": 3, "u": 5, "v": 9, "x": 6, "y": 10, "z": 12, "w": 15}
K_TERMS = [(-1, ("w",)), (1, ("m", "z")),
           (1, ("u", "y")), (1, ("v", "x")), (-2, ("m", "u", "v"))]
F1_TERMS = [(1, ("m", "w")), (-1, ("m", "m", "z")),
            (1, ("m", "u", "y")), (1, ("m", "v", "x")), (-2, ("x", "y"))]
D_TERMS = K_TERMS[:-1]


def compile_row(terms):
    row = defaultdict(Q)
    for coefficient, names in terms:
        factors = tuple(MASKS[n] for n in names) + (0,) * (3 - len(names))
        for perm in permutations(range(3)):
            row[tuple(factors[j] for j in perm)] += Q(coefficient, 6)
    return {k: v for k, v in row.items() if v}


def spin_monomial(state, mask):
    value = 1
    for j in range(4):
        if mask & (1 << j):
            value *= state[j]
    return value


def row_value(row, states):
    return sum(coefficient * spin_monomial(states[0], masks[0])
               * spin_monomial(states[1], masks[1])
               * spin_monomial(states[2], masks[2])
               for masks, coefficient in row.items())


def orbit_enumeration(row):
    """Independent expectation expansion in eight unnormalized orbit masses."""
    orbits = [(1,) + tail for tail in product((-1, 1), repeat=3)]
    out = defaultdict(Q)
    for indices in product(range(8), repeat=3):
        states = tuple(orbits[j] for j in indices)
        value = row_value(row, states)
        key = tuple(indices.count(j) for j in range(8))
        out[key] += value
    return Poly(8, out)


def formal_orbit_moments():
    orbits = [(1,) + tail for tail in product((-1, 1), repeat=3)]
    p = [Poly.var(8, j) for j in range(8)]
    Z = sum(p, Poly.const(8, 0))
    moments = {name: sum((p[j] * spin_monomial(orbits[j], mask)
                        for j in range(8)), Poly.const(8, 0))
               for name, mask in MASKS.items()}
    return Z, moments


def occurrence_budget(row):
    return sum(abs(coefficient) * sum(mask.bit_count() for mask in masks)
               for masks, coefficient in row.items())


def serialize(row):
    def word(mask):
        return "".join(LABELS[j] for j in range(4) if mask & (1 << j)) or "1"
    return [{"copy_monomials": [word(mask) for mask in masks],
             "coefficient": str(coefficient)}
            for masks, coefficient in sorted(row.items())]


def main():
    # First check: universal cancellation in independent moment variables.
    m, u, v, x, y, z, w, t = [Poly.var(8, j) for j in range(8)]
    K = m*z + u*y + v*x - w - 2*m*u*v
    unreduced = (1-t*m)*K - 2*t*(x-m*u)*(y-m*v)
    reduced = K + t*(m*w - m*m*z + m*u*y + m*v*x - 2*x*y)
    assert unreduced == reduced
    assert max(sum(key[:7]) for key in reduced.terms) == 3

    # Second check: direct sums over all independent spin-flip orbit triples.
    # Z homogenizes unused replicas; no normalization substitution is hidden.
    Z, moments = formal_orbit_moments()
    m, u, v, x, y, z, w = [moments[name] for name in "muvxyzw"]
    expected_K = -w*Z**2 + (m*z + u*y + v*x)*Z - 2*m*u*v
    expected_D = -w*Z**2 + (m*z + u*y + v*x)*Z
    expected_F1 = m*w*Z - m*m*z + m*u*y + m*v*x - 2*x*y*Z
    rows = {"K": compile_row(K_TERMS), "D4": compile_row(D_TERMS),
            "field_t_coefficient": compile_row(F1_TERMS)}
    expected = {"K": expected_K, "D4": expected_D,
                "field_t_coefficient": expected_F1}
    checks = {}
    for name, row in rows.items():
        actual = orbit_enumeration(row)
        assert actual == expected[name], name
        assert all(sum(key) == 3 for key in actual.terms)
        checks[name] = {"enumerated_orbit_triples": 512,
                        "formal_mass_variables": 8,
                        "nonzero_homogeneous_polynomial_terms": len(actual.terms),
                        "difference_terms": len((actual - expected[name]).terms),
                        "sparse_replica_Walsh_rows": len(row),
                        "occurrence_budget": str(occurrence_budget(row))}
    assert occurrence_budget(rows["K"]) == 28
    assert occurrence_budget(rows["D4"]) == 16
    assert occurrence_budget(rows["field_t_coefficient"]) == 32
    report = {
        "status": "PASS",
        "arithmetic": "integer formal polynomials and fractions.Fraction",
        "scope": "degree cancellation, three-copy row identities, occurrence budgets only; no LP optimum or analytic Ising theorem checked",
        "moment_degree_after_cancellation": 3,
        "field_row": "Phi_F(t) = row_K + t * row_field_t_coefficient",
        "spin_flip_orbit_convention": "i=+1 representatives; each formal mass represents both globally opposite four-spin configurations",
        "checks": checks,
        "hierarchy_width_coefficients_times_B_N": {"K": "56", "D4": "32", "field_row_at_t_le_1_over_4": "72"},
        "rows": {name: serialize(row) for name, row in rows.items()},
    }
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({k: v for k, v in report.items() if k != "rows"}, indent=2))


if __name__ == "__main__":
    main()
