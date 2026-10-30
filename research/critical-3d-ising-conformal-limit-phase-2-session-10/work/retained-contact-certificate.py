#!/usr/bin/env python3
"""Exact original-current contact transport on a new ten-vertex graph.

Run with uv.  Only the standard library is used.  The integer-current
tails are summed exactly through spin/current partition identities and
connected-component convolution, never truncated.  All comparisons use
Fraction; decimal values in the report are diagnostic only.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


NAMES = ("x", "y", "z", "a", "b", "c", "u", "v", "r", "s")
XYZ = ((0, 0, 0), (1, 0, 0), (-1, 0, 0), (0, 1, 0),
       (1, 1, 0), (-1, 1, 0), (2, 0, 0), (-2, 0, 0),
       (3, 0, 0), (-3, 0, 0))
WEIGHTS = (1, 0, 0, 1, 1, 1, 1, 1, 2, 2)
N = len(NAMES)
FULL = (1 << N) - 1
X, Y, Z, A, B, C, U, V, R, S = range(N)
PORTS = (1 << Y) | (1 << Z)
BLOCK = FULL ^ (1 << R) ^ (1 << S)
EDGES = tuple((i, j) for i in range(N) for j in range(i + 1, N)
              if sum(abs(XYZ[i][k] - XYZ[j][k]) for k in range(3)) == 1)
TRANSMISSION = F(9, 41)  # beta=log(5/4), exp(-2 beta)=16/25.
CLOSED_FLOOR = F(16, 25)
POSITIVE_PARITY_FLOOR = F(1, 40)  # cosh(beta)-1; sinh(beta)=9/40.


def packed(value: F | int) -> dict[str, str | float]:
    value = F(value)
    return {"exact": str(value), "decimal": float(value)}


def vertices(mask: int) -> list[int]:
    return [i for i in range(N) if mask >> i & 1]


def named(mask: int) -> list[str]:
    return [NAMES[i] for i in vertices(mask)]


def edges(mask: int) -> list[tuple[int, int]]:
    return [(i, j) for i, j in EDGES if mask >> i & 1 and mask >> j & 1]


def connected(mask: int) -> bool:
    if not mask:
        return False
    reached = mask & -mask
    while True:
        old = reached
        for i, j in edges(mask):
            if reached >> i & 1 or reached >> j & 1:
                reached |= (1 << i) | (1 << j)
        if old == reached:
            return reached == mask


def spin_data(mask: int) -> dict:
    """Compute Z_0(mask)^2, v Z_0^2, and all source rows exactly.

    exp(beta sigma_i sigma_j) is 25/20 or 16/20.  Fixing one
    spin to +1 saves its global-flip partner; all used observables
    are even under that flip.
    """
    vs = vertices(mask)
    es = edges(mask)
    if not vs:
        return {"z2": F(1), "total": F(0), "variance": F(0),
                "rows": [F(0)] * N}
    partition = second = 0
    row_num = [0] * N
    for signs in product((-1, 1), repeat=len(vs) - 1):
        spins = dict(zip(vs, (1,) + signs))
        weight = 1
        for i, j in es:
            weight *= 25 if spins[i] == spins[j] else 16
        source = sum(WEIGHTS[i] * spins[i] for i in vs)
        partition += weight
        second += weight * source * source
        for i in vs:
            row_num[i] += weight * source * spins[i]
    # Restore the omitted flip; Z_0=2^(-|V|) Z_spin.
    denominator = (2 ** (len(vs) - 1) * 20 ** len(es)) ** 2
    return {"z2": F(partition * partition, denominator),
            "total": F(partition * second, denominator),
            "variance": F(second, partition),
            "rows": [F(a, partition) for a in row_num]}


SPIN = [spin_data(mask) for mask in range(1 << N)]

# K[mask] sums the original two-current weights whose marked union
# component is all of mask, including all ordered and repeated marks.
# The complement carries two unrestricted vacuum currents.
K = [F(0)] * (1 << N)
for size in range(1, N + 1):
    for mask in range(1, 1 << N):
        if mask.bit_count() != size:
            continue
        value = SPIN[mask]["total"]
        sub = (mask - 1) & mask
        while sub:
            value -= K[sub] * SPIN[mask ^ sub]["z2"]
            sub = (sub - 1) & mask
        assert value >= 0
        assert connected(mask) or value == 0
        K[mask] = value
NORMALIZER = SPIN[FULL]["total"]
Q = [K[mask] * SPIN[FULL ^ mask]["z2"] / NORMALIZER
     for mask in range(1 << N)]
assert sum(Q) == 1
for i in range(N):
    observed = sum(Q[mask] for mask in range(1 << N) if mask >> i & 1)
    assert observed == SPIN[FULL]["rows"][i] ** 2 / SPIN[FULL]["variance"]


FK_CACHE: dict[tuple[int, int, int], F] = {}


def contact(mask: int, first: int, second: int) -> F:
    """A_D(first,second), under the actual normalized free FK law."""
    key = (mask, min(first, second), max(first, second))
    if key in FK_CACHE:
        return FK_CACHE[key]
    if not mask >> first & 1 or not mask >> second & 1:
        return F(0)
    vs, es = vertices(mask), edges(mask)
    partition = numerator = 0
    first_row = second_row = 0
    for open_mask in range(1 << len(es)):
        parent = list(range(N))

        def find(i: int) -> int:
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        for k, (i, j) in enumerate(es):
            if open_mask >> k & 1:
                parent[find(i)] = find(j)
        masses: dict[int, int] = {}
        for i in vs:
            root = find(i)
            masses[root] = masses.get(root, 0) + WEIGHTS[i]
        opened = open_mask.bit_count()
        weight = 2 ** len(masses) * 9 ** opened * 16 ** (len(es) - opened)
        root_first, root_second = find(first), find(second)
        first_row += weight * masses[root_first]
        second_row += weight * masses[root_second]
        if root_first != root_second:
            numerator += weight * masses[root_first] * masses[root_second]
        partition += weight
    assert F(first_row, partition) == SPIN[mask]["rows"][first]
    assert F(second_row, partition) == SPIN[mask]["rows"][second]
    answer = F(numerator, partition)
    FK_CACHE[key] = answer
    return answer


def good(mask: int) -> bool:
    return (mask >> X & 1 and mask & PORTS == PORTS
            and not mask >> U & 1 and not mask >> V & 1
            and connected((mask & BLOCK) & ~PORTS))


def current_price(mask: int) -> F:
    local = mask & BLOCK
    kept = local & ~PORTS
    return (CLOSED_FLOOR ** len(edges(local))
            * POSITIVE_PARITY_FLOOR ** (2 * (kept.bit_count() - 1)))


assert len(EDGES) == 11 and len(edges(BLOCK)) == 9
assert all((BLOCK >> j & 1) for i, j in EDGES if i in (Y, Z))
assert all((BLOCK >> i & 1) for i, j in EDGES if j in (Y, Z))
assert not any({i, j} == {Y, Z} for i, j in EDGES)

lhs_contact = lhs_rows = F(0)
for marked in range(1, 1 << N):
    if marked >> X & 1 and not marked & PORTS:
        retained = FULL ^ marked
        lhs_contact += Q[marked] * contact(retained, Y, Z)
        lhs_rows += Q[marked] * SPIN[retained]["rows"][Y] * SPIN[retained]["rows"][Z]

good_mass = input_contact = input_rows = target_contact = F(0)
transport_rhs = contact_rhs = row_rhs = F(0)
records = []
for marked in range(1, 1 << N):
    if not good(marked):
        continue
    retained = FULL ^ marked
    after_marked = marked & ~PORTS
    after_retained = retained | PORTS
    price = current_price(marked)
    new_edge_count = len(edges(after_retained)) - len(edges(retained))
    fk_price = TRANSMISSION ** 2 * CLOSED_FLOOR ** (new_edge_count - 2)
    old_contact = contact(retained, U, V)
    new_contact = contact(after_retained, Y, Z)
    old_rows = SPIN[retained]["rows"][U] * SPIN[retained]["rows"][V]
    new_rows = SPIN[after_retained]["rows"][Y] * SPIN[after_retained]["rows"][Z]
    assert Q[after_marked] >= price * Q[marked]
    assert new_contact >= fk_price * old_contact
    assert new_rows >= TRANSMISSION ** 2 * old_rows
    good_mass += Q[marked]
    input_contact += Q[marked] * old_contact
    input_rows += Q[marked] * old_rows
    target_contact += Q[marked] * new_contact
    transport_rhs += Q[marked] * price * new_contact
    contact_rhs += Q[marked] * price * fk_price * old_contact
    row_rhs += Q[marked] * price * TRANSMISSION ** 2 * old_rows
    records.append({"C": named(marked), "D": named(retained),
                    "Q_C": packed(Q[marked]), "Q_after_C": packed(Q[after_marked]),
                    "current_price": packed(price), "FK_price": packed(fk_price),
                    "old_contact": packed(old_contact), "after_contact": packed(new_contact),
                    "old_row_product": packed(old_rows), "after_row_product": packed(new_rows)})

assert lhs_contact >= transport_rhs >= contact_rhs > 0
assert lhs_rows >= row_rhs > 0
assert WEIGHTS[Y] * WEIGHTS[Z] == 0

# A positive original-Q countergeometry: n1 has sources {x,b}; on
# the tree C={x,y,z,b}, the two path edges have weight sinh*cosh,
# and the remaining branch has both-even positive union weight sinh^2.
bad = (1 << X) | (1 << Y) | (1 << Z) | (1 << B)
bad_kept = bad & ~PORTS
assert not connected(bad_kept)
bad_pair_internal = (F(9, 40) * F(41, 40)) ** 2 * F(9, 40) ** 2
bad_pair_mass = (WEIGHTS[X] * WEIGHTS[B] * bad_pair_internal
                 * SPIN[FULL ^ bad]["z2"] / NORMALIZER)
assert 0 < bad_pair_mass <= Q[bad]

report = {
    "status": "PASS",
    "scope": "New exact finite induced-lattice experiment under the unchanged original Q; not a critical-scale probability theorem.",
    "graph": {"vertices": dict(zip(NAMES, XYZ)),
              "edges": [[NAMES[i], NAMES[j]] for i, j in EDGES],
              "source": dict(zip(NAMES, WEIGHTS)), "block": named(BLOCK),
              "ports": ["y", "z"], "carriers": ["u", "v"]},
    "coupling": {"exp_beta": "5/4", "tanh_beta": str(TRANSMISSION),
                 "current_edge_categories": {"zero": "1", "positive_even": "1/40", "odd": "9/40"},
                 "FK_open_parameter": "9/25"},
    "exact_method": {"subsets": 1 << N,
                     "current_component_identity": "v_S Z0(S)^2=sum_nonempty_C_subset_S k_C Z0(S\\C)^2",
                     "all_integer_current_tails_summed": True,
                     "all_ordered_and_repeated_marks_included": True,
                     "Q_normalization": "PASS", "all_site_visit_identity": "PASS",
                     "FK_rows_match_spin_rows": "PASS",
                     "positive_good_component_records": sum(r["Q_C"]["decimal"] > 0 for r in records)},
    "source_variance": packed(SPIN[FULL]["variance"]),
    "bounds": {"Q_good": packed(good_mass),
               "exposed_contact_LHS": packed(lhs_contact),
               "exposed_rows_LHS": packed(lhs_rows),
               "old_contact_on_good": packed(input_contact),
               "old_rows_on_good": packed(input_rows),
               "augmented_contact_on_good": packed(target_contact),
               "paid_exact_contact_transport_RHS": packed(transport_rhs),
               "paid_FK_contact_RHS": packed(contact_rhs),
               "paid_row_RHS": packed(row_rhs),
               "isolated_port_contact": "0"},
    "countergeometry": {"C": named(bad), "C_minus_ports": named(bad_kept),
                        "ordered_marks": ["x", "b"],
                        "original_Q_pair_mass": packed(bad_pair_mass),
                        "original_Q_component_mass": packed(Q[bad]),
                        "retaining_all_old_D_and_exposing_ports_is_feasible": False,
                        "reason": "x and b lie in distinct physical components of H[C minus {y,z}]; the fixed two-source parity cannot be realized there."},
    "records": records,
    "not_proved": ["A lower bound for bypass-safe retained contact at the original critical reference scale.",
                   "A replacement of retained free-FK contact by the original-graph row product.",
                   "A quadratic repeated-contact bound or any all-scale Binder floor."]
}
output = Path(__file__).with_suffix(".json")
output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"status": report["status"], "good_records": len(records),
                  "Q_good": float(good_mass), "exposed_contact": float(lhs_contact),
                  "old_contact_on_good": float(input_contact),
                  "paid_contact_RHS": float(contact_rhs),
                  "positive_impossible_pair_mass": float(bad_pair_mass)}))
