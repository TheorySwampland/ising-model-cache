"""Exact finite coefficient certificate for the star record U.

Run with:
  uv --cache-dir /tmp/session9-uv-cache run python research/critical-3d-ising-conformal-limit-phase-2-session-9/work/specific-contact-certificate.py

The variable is t = exp(-2 beta). All calculations use integers/Fractions.
No critical coupling, floating point, matrix rank, or convergence radius is used.
The accompanying note proves why this finite computation gives stabilized formal
plus-boundary coefficients on Z^3 and Z^2 x (Z/5Z).
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import json


ORDER = 18
RADIUS = 3
ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "specific-contact-certificate.json"
ZERO = (0, 0, 0)
DIRECTIONS = [tuple(sign if i == axis else 0 for i in range(3))
              for axis in range(3) for sign in (-1, 1)]
NN = frozenset(DIRECTIONS)
AXIAL = frozenset(tuple(2 * x for x in v) for v in DIRECTIONS)
DIAGONAL = frozenset(
    v for v in product(range(-1, 2), repeat=3) if sum(map(abs, v)) == 2)
SOURCE = NN | AXIAL | DIAGONAL


def q_series(h):
    """sech^2(beta*h); h is a nonnegative even integer."""
    out = [0] * (ORDER + 1)
    if h == 0:
        out[0] = 1
    else:
        for j in range(1, ORDER // h + 1):
            out[j * h] = 4 * (-1) ** (j - 1) * j
    return out


Q = {h: q_series(h) for h in (0, 2, 4, 6)}


def shift(series, degree, factor=1):
    return [0] * degree + [factor * x for x in series[:ORDER + 1 - degree]]


def add_series(*series):
    return [sum(terms) for terms in zip(*series)]


def record_delta_three_u(A):
    """3[U(A)-U(empty)] as an integer power series."""
    k = len(A & NN)
    a = len(A & AXIAL)
    d = len(A & DIAGONAL)
    factor = -6 + 2 * (d - a)
    q = Q[abs(6 - 2 * k)]
    return [factor * q[j] + 6 * Q[6][j] for j in range(ORDER + 1)]


def graph(periodic):
    third = range(-2, 3) if periodic else range(-RADIUS, RADIUS + 1)
    vertices = frozenset(product(range(-RADIUS, RADIUS + 1),
                                 range(-RADIUS, RADIUS + 1), third))

    def neighbors(v):
        result = []
        for direction in DIRECTIONS:
            w = tuple(v[i] + direction[i] for i in range(3))
            if periodic:
                w = (w[0], w[1], (w[2] + 2) % 5 - 2)
            result.append(w)
        return frozenset(result)

    adjacency = {v: neighbors(v) for v in vertices}
    return vertices, adjacency


def expansion(periodic):
    vertices, adjacency = graph(periodic)
    count_vertices = len(vertices)
    numerator_delta = [0] * (ORDER + 1)
    contributing_counts = Counter()
    contributions = {}

    def insert(A, category):
        internal_edges = sum(len(adjacency[x] & A) for x in A) // 2
        energy = 6 * len(A) - 2 * internal_edges
        if energy > ORDER:
            return
        delta = record_delta_three_u(A)
        contribution = shift(delta, energy)
        if any(contribution):
            contributing_counts[(category, energy)] += 1
            for j in range(ORDER + 1):
                numerator_delta[j] += contribution[j]
            contributions[tuple(sorted(A))] = contribution

    # Every connected minus component relevant through t^18 has <= 4 vertices.
    # Enumerate those meeting the support of U by connected growth.
    connected = {frozenset((v,)) for v in SOURCE}
    for size in range(1, 5):
        for A in connected:
            insert(A, "connected")
        if size != 4:
            enlarged = set()
            for A in connected:
                frontier = set().union(*(adjacency[x] for x in A)) & vertices
                for y in frontier - A:
                    enlarged.add(A | {y})
            connected = enlarged

    # Two singleton components. A component disjoint from the source is retained
    # here because its volume term is canceled by the normalization below.
    two_singletons = set()
    for x in SOURCE:
        for y in vertices - {x} - adjacency[x]:
            two_singletons.add(frozenset((x, y)))
    for A in two_singletons:
        insert(A, "two_singletons")

    # A pair and a compatible singleton can contribute only if two of the six
    # nearest neighbors of zero are minus. The pair contains exactly one of them.
    pair_and_singleton = set()
    for x in NN:
        for y in adjacency[x] & vertices:
            pair = frozenset((x, y))
            for z in NN - pair:
                if not (adjacency[z] & pair):
                    pair_and_singleton.add(pair | {z})
    for A in pair_and_singleton:
        insert(A, "pair_and_singleton")

    # Three singleton components contribute only when all three are nearest
    # neighbors of zero. These sites are pairwise nonadjacent in both graphs.
    for triple in combinations(sorted(NN), 3):
        A = frozenset(triple)
        assert all(not (adjacency[x] & (A - {x})) for x in A)
        insert(A, "three_singletons")

    # The delta numerator starts at order ten. Therefore only the t^6 term of
    # Z^{-1}=1-|Lambda|t^6+O(t^10) can affect its coefficients through order 18.
    assert all(x == 0 for x in numerator_delta[:10])
    three_u_empty = [-6 * x for x in Q[6]]
    three_u = add_series(three_u_empty, numerator_delta,
                         shift(numerator_delta, 6, -count_vertices))

    # Both graphs are six-regular and triangle-free locally. The universal
    # magnetization coefficients required here are
    # m=1-2t^6-12t^10+14t^12+O(t^14).
    # Since U begins at t^6, higher coefficients of 1/m cannot enter before t^20.
    three_u_over_m = add_series(three_u, shift(three_u, 6, 2),
                               shift(three_u, 10, 12), shift(three_u, 12, -10))

    return {
        "vertices": count_vertices,
        "three_u": three_u,
        "three_u_over_m": three_u_over_m,
        "numerator_delta": numerator_delta,
        "contributing_configurations": {
            f"{category}:boundary={energy}": n
            for (category, energy), n in sorted(contributing_counts.items())
        },
    }


def sparse_fraction_coefficients(series, denominator=3):
    return {str(k): str(Fraction(value, denominator))
            for k, value in enumerate(series) if value}


cubic = expansion(False)
cylinder = expansion(True)
difference = [b - a for a, b in zip(cubic["three_u_over_m"],
                                   cylinder["three_u_over_m"])]
expectation_difference = [b - a for a, b in zip(cubic["three_u"],
                                               cylinder["three_u"])]
expected_difference_in_three_u_convention = [0] * 18 + [-16]
assert difference == expected_difference_in_three_u_convention
assert expectation_difference == expected_difference_in_three_u_convention

# The two short paths creating the first geometric discrepancy. Their middle
# edge joins +2 e3 and -2 e3 in the cylinder and is absent in Z^3.
periodic_paths = [
    ((0, 0, -1), (0, 0, -2), (0, 0, 2)),
    ((0, 0, 1), (0, 0, 2), (0, 0, -2)),
]
_, cyl_adj = graph(True)
path_data = []
for path in periodic_paths:
    A = frozenset(path)
    energy = 6 * len(A) - sum(len(cyl_adj[x] & A) for x in A)
    assert energy == 14
    # Relative to the corresponding ordinary three-spin path, exactly one
    # additional axial source spin is minus. Its 3U change is -2*q_4.
    leading_three_u_change = -2 * Q[4][4]
    path_data.append({
        "minus_sites": path,
        "boundary_size": energy,
        "first_q_power": 4,
        "coefficient_of_t18_in_U_difference": str(Fraction(leading_three_u_change, 3)),
    })

result = {
    "variable": "t=exp(-2 beta)",
    "series_order": ORDER,
    "finite_box_radius": RADIUS,
    "cubic": {
        "finite_box_vertices": cubic["vertices"],
        "U_coefficients": sparse_fraction_coefficients(cubic["three_u"]),
        "U_over_m_coefficients": sparse_fraction_coefficients(cubic["three_u_over_m"]),
        "contributing_configurations": cubic["contributing_configurations"],
    },
    "period_five_cylinder": {
        "finite_box_vertices": cylinder["vertices"],
        "U_coefficients": sparse_fraction_coefficients(cylinder["three_u"]),
        "U_over_m_coefficients": sparse_fraction_coefficients(cylinder["three_u_over_m"]),
        "contributing_configurations": cylinder["contributing_configurations"],
    },
    "cylinder_minus_cubic_U": sparse_fraction_coefficients(expectation_difference),
    "cylinder_minus_cubic_U_over_m": sparse_fraction_coefficients(difference),
    "cylinder_minus_cubic_U_over_m_in_z": {
        str(k // 2): str(Fraction(value, 3))
        for k, value in enumerate(difference) if value
    },
    "polynomial_matrix_bounds": {
        "variable": "z=t^2=exp(-4 beta)",
        "reduced_difference_columns": 133,
        "spin_columns": 1,
        "target_columns": 1,
        "difference_and_spin_degree_upper_bound": 18,
        "target_degree_upper_bound": 30,
        "maximal_minor_degree_upper_bound": 18 * 135 + 12,
        "exceptional_parameter_count_upper_bound": 18 * 135 + 12,
        "exceptional_algebraic_degree_upper_bound": 18 * 135 + 12,
        "note": "Structural bounds from the manuscript; no matrix rank or exceptional roots computed.",
    },
    "two_geometric_paths": path_data,
    "proof_scope": "stabilized formal plus-boundary coefficients; no analytic convergence claim",
}
OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
print(json.dumps({
    "output": str(OUTPUT),
    "cubic_U": result["cubic"]["U_coefficients"],
    "cylinder_U": result["period_five_cylinder"]["U_coefficients"],
    "difference_U_over_m": result["cylinder_minus_cubic_U_over_m"],
}, indent=2))
