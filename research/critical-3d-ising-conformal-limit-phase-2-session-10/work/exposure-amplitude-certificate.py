#!/usr/bin/env python3
"""Exact new checks for exposure-amplitude-obstruction.md.

Standard library only. No previous checker or spin enumeration is imported.
Run from the unit with uv; the JSON is written beside this file.
"""

from collections import defaultdict, deque
from fractions import Fraction as F
from itertools import combinations, product
import json
from pathlib import Path


NAMES = ("z", "t", "c", "s", "q", "g", "a", "b", "w") + tuple(
    f"y{i}" for i in range(6)
)
ZERO = (0,) * len(NAMES)


class Poly:
    def __init__(self, terms=None):
        self.terms = {k: F(v) for k, v in (terms or {}).items() if v}

    @staticmethod
    def coerce(value):
        return value if isinstance(value, Poly) else Poly({ZERO: F(value)})

    @staticmethod
    def var(name):
        powers = list(ZERO)
        powers[NAMES.index(name)] = 1
        return Poly({tuple(powers): 1})

    def __add__(self, other):
        other = self.coerce(other)
        result = defaultdict(F, self.terms)
        for powers, value in other.terms.items():
            result[powers] += value
        return Poly(result)

    __radd__ = __add__

    def __neg__(self):
        return Poly({powers: -value for powers, value in self.terms.items()})

    def __sub__(self, other):
        return self + (-self.coerce(other))

    def __rsub__(self, other):
        return self.coerce(other) - self

    def __mul__(self, other):
        other = self.coerce(other)
        result = defaultdict(F)
        for left, left_value in self.terms.items():
            for right, right_value in other.terms.items():
                powers = tuple(a + b for a, b in zip(left, right))
                result[powers] += left_value * right_value
        return Poly(result)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        answer = Poly.coerce(1)
        for _ in range(exponent):
            answer *= self
        return answer


def equal_polynomials(label, left, right):
    delta = left - right
    assert not delta.terms, (label, delta.terms)
    return {
        "identity": label,
        "left_expanded_terms": len(Poly.coerce(left).terms),
        "right_expanded_terms": len(Poly.coerce(right).terms),
        "difference_nonzero_terms": 0,
    }


def algebra_checks():
    z, t, c, s, q, g, a, b, w = (Poly.var(name) for name in NAMES[:9])
    identities = []
    lhs = z * (z - 1) * (z * c**2 + q - 2 * t * c * s)
    lhs -= z * (1 - t**2) * (s**2 - q)
    rhs = (z - 1) * (z * c - t * s)**2 + (z - t**2) * (z * q - s**2)
    identities.append(equal_polynomials("EA9 after multiplying by z(z-1)", lhs, rhs))

    ys = [Poly.var(f"y{i}") for i in range(6)]
    identities.append(equal_polynomials(
        "6 sum y_i^2 - (sum y_i)^2 = sum_(i<j)(y_i-y_j)^2",
        6 * sum(y**2 for y in ys) - sum(ys)**2,
        sum((x - y)**2 for x, y in combinations(ys, 2)),
    ))
    for sign in (1, -1):
        identities.append(equal_polynomials(
            f"eigenvalue difference numerator for 2g/(1{sign:+d}g)",
            2 * g * (1 + sign * t) - 2 * t * (1 + sign * g),
            2 * (g - t),
        ))

    variance = a**2 + b**2 + 2 * t * a * b
    fourth = a**4 + b**4 + 6 * a**2 * b**2 + 4 * t * a * b * (a**2 + b**2)
    gain = 8 * t * a * b * (a**2 + b**2) + 12 * t**2 * a**2 * b**2
    identities.append(equal_polynomials(
        "EA26 binary fourth-defect gain", 3 * variance**2 - fourth - 2 * a**4 - 2 * b**4, gain
    ))
    nonnegative_form = (
        8 * (w**2 - t * a * b) * (a**2 + b**2)
        + 6 * a**2 * (w**2 - b**2)
        + 6 * b**2 * (w**2 - a**2)
        + 12 * (1 - t**2) * a**2 * b**2
    )
    identities.append(equal_polynomials(
        "EA28 nonnegative decomposition", 14 * w**2 * (a**2 + b**2) - gain, nonnegative_form
    ))
    # The limiting equality a=b=w=1, transmission=1 proves sharpness.
    assert 8 * 1 * (1 + 1) + 12 == 14 * (1 + 1)

    lower_t = F(2043, 10000)
    pattern_upper = 1 / (1 + 600 * lower_t)
    floor = 4 * lower_t**2
    assert pattern_upper < floor
    return {
        "symbolic_identities": identities,
        "EA16": {
            "lower_t": lower_t,
            "pattern_probability_upper": pattern_upper,
            "uncontracted_charge_floor": floor,
            "strict_margin": floor - pattern_upper,
        },
        "isolated_pair_coefficient_14_sharp_in_limit": True,
    }


def star_check():
    """Actual induced nearest-neighbor seven-site star, 128 states."""
    t = F(2043, 10000)
    weights = (F(2, 7), F(1, 3), F(2, 5), F(3, 7), F(4, 9), F(5, 11), F(6, 13))
    partition = F(0)
    variance_sum = F(0)
    row_sums = [F(0)] * 7
    pair_sums = [F(0)] * 6
    mixed_sums = [F(0)] * 6
    for spins in product((-1, 1), repeat=7):
        weight = F(1)
        for i in range(1, 7):
            weight *= 1 + t * spins[0] * spins[i]
        source = sum(w * spin for w, spin in zip(weights, spins))
        partition += weight
        variance_sum += weight * source**2
        for i in range(7):
            row_sums[i] += weight * source * spins[i]
        for j in range(6):
            product_spin = spins[0] * spins[j + 1]
            pair_sums[j] += weight * product_spin
            mixed_sums[j] += weight * source**2 * product_spin

    assert partition == 128
    variance = variance_sum / partition
    rows = [value / partition for value in row_sums]
    correlations = [value / partition for value in pair_sums]
    assert correlations == [t] * 6
    defects = [
        variance * correlations[j] + 2 * rows[0] * rows[j + 1] - mixed_sums[j] / partition
        for j in range(6)
    ]
    lower = [
        2 * t / (1 - t**2) * (rows[0]**2 + rows[j + 1]**2 - 2 * t * rows[0] * rows[j + 1])
        for j in range(6)
    ]
    assert all(actual >= bound for actual, bound in zip(defects, lower))
    total = sum(rows[1:])
    square_total = sum(row**2 for row in rows[1:])
    ordered_reference = total**2 - square_total
    reference = rows[0]**2 * ordered_reference / variance
    local_budget = rows[0]**2 * sum(defects) / variance
    uncontracted = 2 * rows[0] / variance * sum(
        defects[j] * (total - rows[j + 1]) for j in range(6)
    )
    assert reference > 0
    assert local_budget >= 2 * t / 5 * reference
    assert 10 / t * local_budget >= 4 * reference
    assert uncontracted >= 4 * t**2 * reference
    return {
        "graph": "original induced seven-site star in Z3",
        "states": 128,
        "t": t,
        "source_weights": weights,
        "variance": variance,
        "source_rows": rows,
        "mixed_defects": defects,
        "EA7_lower_bounds": lower,
        "reference": reference,
        "local_budget": local_budget,
        "contracted_charge_over_reference": 10 / t * local_budget / reference,
        "uncontracted_charge_over_reference": uncontracted / reference,
        "scope": "Finite new check of the local algebra, not a source-scale theorem or current enumeration.",
    }


def neighbors(vertex):
    for axis in range(3):
        for direction in (-1, 1):
            new = list(vertex)
            new[axis] += direction
            yield tuple(new)


def exposure_geometry():
    origin = (0, 0, 0)
    cube = set(product(range(-2, 3), repeat=3))
    full_edges = {tuple(sorted((u, v))) for u in cube for v in neighbors(u) if v in cube}
    assert len(cube) == 125 and len(full_edges) == 300
    records = []
    for y, z in combinations(sorted(neighbors(origin)), 2):
        retained_current_tree_vertices = cube - {y, z}
        k = retained_current_tree_vertices
        assert z not in set(neighbors(y))
        assert set(neighbors(y)) <= k and set(neighbors(z)) <= k
        seen = {origin}
        queue = deque([origin])
        tree = []
        while queue:
            u = queue.popleft()
            for v in sorted(neighbors(u)):
                if v in k and v not in seen:
                    seen.add(v)
                    queue.append(v)
                    tree.append((u, v))
        assert seen == k and len(tree) == 122
        k_edges = [edge for edge in full_edges if all(vertex in k for vertex in edge)]
        assert len(k_edges) == 288
        # Every physical neighbor is already removed when K is in marked C,
        # even if the original finite ambient graph extends beyond this cube.
        assert not (set(neighbors(y)) - k)
        assert not (set(neighbors(z)) - k)
        records.append({
            "terminals": (y, z),
            "K_vertices": len(k),
            "K_edges": len(k_edges),
            "spanning_tree_edges": len(tree),
            "terminal_degrees_in_actual_complement": (0, 0),
        })
    assert len(records) == 15
    return {
        "original_cube_vertices": 125,
        "original_cube_edges": 300,
        "all_unordered_neighbor_pairs": records,
        "scope": "The CE all-K-connected preserving pattern, not every broad exposed-neighbor event.",
    }


def encode(value):
    if isinstance(value, F):
        return f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {key: encode(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(item) for item in value]
    return value


def main():
    record = {
        "status": "PASS",
        "note": "exposure-amplitude-obstruction.md",
        "baseline": "6a41cfee1244e2ca767db896370cc0484056e14f",
        "arithmetic": "Exact fractions, integer polynomial coefficients and finite graph traversal.",
        "algebra": algebra_checks(),
        "original_star": star_check(),
        "exposure_geometry": exposure_geometry(),
        "analytic_scope": {
            "EA2_EA24": "Analytic component-variance bounds; require final connected components and valid physical reduction.",
            "critical_consequence": "Uses inherited all-site M_R^2=o(B_R) with unchanged source weights and ordered exhaustion.",
            "not_proved": [
                "large actual row loss",
                "failure of original neighbor exposure",
                "small response for returns inside a large actual complement component",
                "original-Q response amplitude",
                "all-scale Binder floor or conformal limit",
            ],
        },
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(encode(record), indent=2) + "\n", encoding="utf-8")
    print("PASS: 6 symbolic identities; exact 128-state star; all 15 exposure geometries; exact pattern threshold.")
    print(f"Record: {destination.name}")


if __name__ == "__main__":
    main()
