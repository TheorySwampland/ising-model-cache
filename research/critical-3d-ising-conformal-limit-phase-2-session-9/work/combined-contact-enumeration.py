"""Exact integer enumeration for the seven-site Ising contact quotient.

No coupling is substituted and no numerical matrix rank is used. Run with:
  uv --cache-dir /tmp/session9-uv-cache run python research/critical-3d-ising-conformal-limit-phase-2-session-9/work/combined-contact-enumeration.py

The JSON is the integer combinatorial certificate used by the companion research note.
Only the Python standard library is required.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations, product
from pathlib import Path
import json


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "combined-contact-counts.json"

K = sorted(v for v in product(range(-2, 3), repeat=3) if sum(map(abs, v)) <= 2)
S = {v for v in K if sum(map(abs, v)) <= 1}
B = [v for v in K if v not in S]
K_INDEX = {v: i for i, v in enumerate(K)}
B_INDEX = {v: i for i, v in enumerate(B)}


def add(x, y):
    return tuple(x[i] + y[i] for i in range(3))


K_GROUP = []
B_GROUP = []
for perm in permutations(range(3)):
    for signs in product((-1, 1), repeat=3):
        def transform(v):
            return tuple(signs[i] * v[perm[i]] for i in range(3))
        K_GROUP.append(tuple(K_INDEX[transform(v)] for v in K))
        B_GROUP.append(tuple(B_INDEX[transform(v)] for v in B))
assert len(set(K_GROUP)) == 48


def apply_permutation(mask, permutation):
    result = 0
    while mask:
        bit = mask & -mask
        result |= 1 << permutation[bit.bit_length() - 1]
        mask ^= bit
    return result


CANON_CACHE = {}


def canonical_monomial(mask):
    if mask not in CANON_CACHE:
        orbit = {apply_permutation(mask, p) for p in K_GROUP}
        representative = min(orbit)
        for member in orbit:
            CANON_CACHE[member] = representative
    return CANON_CACHE[mask]


SHIFTS = sorted({tuple(x[i] - y[i] for i in range(3)) for x in K for y in K}
                - {(0, 0, 0)})
SHIFT_DATA = []
SHIFT_TYPES = defaultdict(list)
for shift in SHIFTS:
    overlap = [x for x in K if add(x, shift) in K_INDEX]
    common_interior = {x for x in S if add(x, shift) in S}
    # This exact containment is what permits the common-interior heat-bath step.
    for x in common_interior:
        for axis in range(3):
            for sign in (-1, 1):
                y = tuple(x[i] + (sign if i == axis else 0) for i in range(3))
                assert y in overlap
    SHIFT_DATA.append((shift, overlap, common_interior))
    SHIFT_TYPES[tuple(sorted(map(abs, shift), reverse=True))].append(
        (len(overlap), len(common_interior)))


def difference_dimension(reduced):
    parents = {}

    def find(x):
        if x not in parents:
            parents[x] = x
        if parents[x] != x:
            parents[x] = find(parents[x])
        return parents[x]

    def union(x, y):
        x, y = find(x), find(y)
        if x != y:
            parents[max(x, y)] = min(x, y)

    oriented_generators = 0
    for shift, overlap, common_interior in SHIFT_DATA:
        source = [x for x in overlap if not reduced or x not in common_interior]
        oriented_generators += 1 << (len(source) - 1)
        # Opposite shifts produce negatives of the same difference generators.
        if shift < (0, 0, 0):
            continue
        positions = [(K_INDEX[x], K_INDEX[add(x, shift)]) for x in source]
        for submask in range(1, 1 << len(source)):
            if submask.bit_count() % 2 == 0:
                continue
            left = sum(1 << positions[j][0] for j in range(len(source))
                       if submask >> j & 1)
            right = sum(1 << positions[j][1] for j in range(len(source))
                        if submask >> j & 1)
            union(canonical_monomial(left), canonical_monomial(right))

    components = defaultdict(list)
    for node in list(parents):
        components[find(node)].append(node)
    # Cubic orbit averages of different Walsh monomials are linearly independent.
    # In each graph component the edge differences have rank |vertices| - 1.
    return {
        "oriented_odd_monomial_generators": oriented_generators,
        "cubic_monomial_nodes": len(parents),
        "graph_components": len(components),
        "cubic_difference_dimension": len(parents) - len(components),
        "component_size_histogram": dict(sorted(Counter(map(len, components.values())).items())),
    }


def boundary_orbits():
    size = 1 << len(B)
    full_mask = size - 1
    seen = bytearray(size)
    orbit_count = 0
    self_flip_count = 0
    self_flip_configurations = 0
    pair_sizes = []
    odd_walsh_orbit_counts = Counter()
    for mask in range(size):
        if seen[mask]:
            continue
        orbit = {apply_permutation(mask, p) for p in B_GROUP}
        for member in orbit:
            seen[member] = 1
        orbit_count += 1
        assert 48 % len(orbit) == 0
        if mask.bit_count() % 2:
            odd_walsh_orbit_counts[mask.bit_count()] += 1
        if (full_mask ^ mask) in orbit:
            self_flip_count += 1
            self_flip_configurations += len(orbit)
        else:
            opposite_min = min(full_mask ^ member for member in orbit)
            if mask < opposite_min:
                pair_sizes.append(2 * len(orbit))
    assert sum(seen) == size
    assert 2 * len(pair_sizes) + self_flip_count == orbit_count
    assert sum(pair_sizes) + self_flip_configurations == size
    assert sum(odd_walsh_orbit_counts.values()) == len(pair_sizes)
    return {
        "individual_configurations": size,
        "cubic_configuration_orbits": orbit_count,
        "spin_flip_fixed_cubic_orbits": self_flip_count,
        "spin_flip_fixed_individual_configurations": self_flip_configurations,
        "odd_cubic_dimension": len(pair_sizes),
        "maximum_orbit_pair_size": max(pair_sizes),
        "orbit_pair_size_histogram": dict(sorted(Counter(pair_sizes).items())),
        "odd_walsh_cubic_orbits_by_degree": dict(sorted(odd_walsh_orbit_counts.items())),
    }


full = difference_dimension(False)
reduced = difference_dimension(True)
boundary = boundary_orbits()
dimension = boundary["odd_cubic_dimension"]
column_bound = reduced["cubic_difference_dimension"]
spin_and_difference_bound = column_bound + 1
hadamard_size = 1 << (dimension - 1).bit_length()
residual_squared = Fraction(
    boundary["individual_configurations"]
    - boundary["spin_flip_fixed_individual_configurations"]
    - spin_and_difference_bound * boundary["maximum_orbit_pair_size"],
    boundary["individual_configurations"],
)
assert residual_squared > 0
low_degree_count = sum(n for degree, n in boundary["odd_walsh_cubic_orbits_by_degree"].items()
                       if degree <= 5)
low_degree_residual_squared = Fraction(low_degree_count - spin_and_difference_bound,
                                      len(K_GROUP) * low_degree_count)
assert low_degree_residual_squared > 0

result = {
    "geometry": {
        "S": "integer l1 ball of radius 1 in Z^3",
        "K": "integer l1 ball of radius 2 in Z^3 = S plus nearest external boundary",
        "S_size": len(S), "K_size": len(K), "boundary_size": len(B),
        "cubic_group_size": len(K_GROUP), "nonzero_shifts": len(SHIFTS),
    },
    "shift_types": [
        {"absolute_sorted_shift": list(kind), "multiplicity": len(records),
         "overlap_size": records[0][0], "common_interior_size": records[0][1],
         "reduced_source_size": records[0][0] - records[0][1]}
        for kind, records in sorted(SHIFT_TYPES.items(), key=lambda p: (sum(p[0]), p[0]))
    ],
    "full_differences": full,
    "common_interior_reduced_differences": reduced,
    "boundary": boundary,
    "consequences": {
        "odd_cubic_combined_quotient_dimension_lower_bound": dimension - column_bound,
        "dimension_lower_bound_after_removing_spin_line": dimension - spin_and_difference_bound,
        "hadamard_bounded_record_family_size": hadamard_size,
        "squared_uniform_boundary_distance_lower_bound": {
            "numerator": residual_squared.numerator, "denominator": residual_squared.denominator,
        },
        "degree_at_most_5_orbit_average_family_size": low_degree_count,
        "degree_at_most_5_squared_distance_lower_bound": {
            "numerator": low_degree_residual_squared.numerator,
            "denominator": low_degree_residual_squared.denominator,
        },
        "metric": "uniform over all individual 18-spin boundary configurations",
        "beta_dependency": "none; integer enumeration only, valid for every finite beta via the overlap theorem",
    },
}

OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
print(json.dumps({"output": str(OUTPUT), "consequences": result["consequences"],
                  "odd_walsh_degrees": boundary["odd_walsh_cubic_orbits_by_degree"]}, indent=2))
