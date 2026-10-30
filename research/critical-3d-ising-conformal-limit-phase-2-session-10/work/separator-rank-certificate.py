#!/usr/bin/env python3
"""New exact two-channel lower certificate on an original 2 by 4 ladder.

Enumerate high-temperature edge subsets, not an earlier saved spin sum.
The all-scale rank theorem is analytic; this checks a new finite matrix gate.
"""

from fractions import Fraction as F
from math import comb
from pathlib import Path
import json


LOWER, UPPER = F(2043, 10000), F(1, 4)
BASELINE = "be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1"
EDGES = ([(i, i + 1) for i in range(3)]
         + [(i + 4, i + 5) for i in range(3)]
         + [(i, i + 4) for i in range(4)])
DEGREE = len(EDGES)


def add(left, right, scale=1):
    return [x + scale * y for x, y in zip(left, right)]


def evaluate(poly, value):
    result = F(0)
    for coefficient in reversed(poly):
        result = result * value + coefficient
    return result


def bernstein(poly):
    """Exact Bernstein coefficients after t=LOWER+(UPPER-LOWER)s."""
    power = [F(0) for _ in range(DEGREE + 1)]
    for k, coefficient in enumerate(poly):
        for j in range(k + 1):
            power[j] += coefficient * comb(k, j) * LOWER**(k-j) * (UPPER-LOWER)**j
    coefficients = [
        sum(power[j] * F(comb(i, j), comb(DEGREE, j)) for j in range(i + 1))
        for i in range(DEGREE + 1)
    ]
    assert all(value > 0 for value in coefficients)
    return coefficients


def exact_counts():
    counts = [[0] * (DEGREE + 1) for _ in range(1 << 8)]
    for edge_set in range(1 << DEGREE):
        boundary = 0
        for j, (u, v) in enumerate(EDGES):
            if edge_set & (1 << j):
                boundary ^= (1 << u) | (1 << v)
        counts[boundary][edge_set.bit_count()] += 1
    assert sum(map(sum, counts)) == 1 << DEGREE
    assert counts[0] == [1, 0, 0, 0, 3, 0, 2, 0, 2, 0, 0]
    return counts


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {key: encode(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [encode(item) for item in value]
    return value


def main():
    counts = exact_counts()
    partition = counts[0]

    def moment(i, j):
        return counts[(1 << i) ^ (1 << j)]

    def bilinear(left, right):
        total = [0] * (DEGREE + 1)
        for i in left:
            for j in right:
                total = add(total, moment(i, j))
        return total

    a_groups, b_groups = ([0, 1], [2, 3]), ([4, 5], [6, 7])
    gram = [[bilinear(x, y) for y in a_groups] for x in a_groups]
    cross = [[bilinear(x, y) for y in b_groups] for x in a_groups]
    other_gram = [[bilinear(x, y) for y in b_groups] for x in b_groups]
    assert gram == other_gram
    assert gram[0][0] == gram[1][1] and gram[0][1] == gram[1][0]
    assert cross[0][0] == cross[1][1] and cross[0][1] == cross[1][0]

    channel_certificates = {}
    for name, sign in (("symmetric_patch_sum", 1), ("antisymmetric_patch_sum", -1)):
        variance = add(gram[0][0], gram[0][1], sign)
        covariance = add(cross[0][0], cross[0][1], sign)
        # Strict positivity of the two eigenvalues of 5C-A pays C>A/5
        # in the same joined physical law, throughout the entire enclosure.
        margin = add([5 * coefficient for coefficient in covariance], variance, -1)
        variance_bernstein = bernstein(variance)
        margin_bernstein = bernstein(margin)
        channel_certificates[name] = {
            "variance_numerator": variance,
            "covariance_numerator": covariance,
            "five_covariance_minus_variance": margin,
            "variance_Bernstein": variance_bernstein,
            "strict_margin_Bernstein": margin_bernstein,
            "minimum_margin_Bernstein": min(margin_bernstein),
            "endpoint_linear_correlations": [
                evaluate(covariance, t) / evaluate(variance, t) for t in (LOWER, UPPER)
            ],
        }

    # Rational bookkeeping for the analytic choice in RK14. These constants
    # do not supply an unproved numerical value for C_IR or m_plus.
    assert 1 - F(1, 4) - F(5, 64) == F(43, 64) > F(1, 2)
    assert F(1, 4) + F(1, 4) == F(1, 2)

    report = {
        "status": "PASS",
        "date": "2026-10-29 (America/Los_Angeles)",
        "read_baseline": BASELINE,
        "scope": "New original finite ladder matrix gate; the growing critical rank statements have analytic proofs in the companion note.",
        "original_graph": {
            "vertices": 8,
            "edges": EDGES,
            "realization": "{0,1} x {0,1,2,3} x {0} in Z3, free boundary",
            "edge_subsets_enumerated": 1 << DEGREE,
            "normalizer_polynomial": partition,
        },
        "enclosure": [LOWER, UPPER],
        "source_groups_A": a_groups,
        "source_groups_B": b_groups,
        "joined_Gram_numerators": gram,
        "joined_cross_numerators": cross,
        "channel_certificates": channel_certificates,
        "consequences_on_entire_enclosure": {
            "second_full_canonical_correlation": "c_2>1/5",
            "best_rank_one_error_after_k_sweeps": "> (1/5)^(2k-1)",
            "distinct_from_top_angle_only": True,
        },
        "critical_analytic_consequences": {
            "fixed_rank_limit": "For every fixed N, lim_R inf_tau c_N(R,tau)=1 at the exact original critical coupling.",
            "finite_rank_correction": "For fixed r and k, best rank-r correction of k full-child sweeps has error tending to one uniformly over all actual exterior records.",
            "infinite_half_space_operator": "Every finite approximation number equals one; essential norm is one.",
            "missing_rate": "The parent-size rate remains unquantified without critical boundary magnetization decay.",
        },
        "limitations": [
            "This is a rank restriction on a linear span of functions, not a restriction on the number of arbitrary coarse variables.",
            "It does not bound the slow spectral mass of a specified critical source.",
            "It does not give an exterior-variance upper bound, Binder floor or conformal limit.",
            "The ladder computation does not substitute for the analytic growing critical proof.",
        ],
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(encode(report), indent=2) + "\n", encoding="utf-8")
    print("PASS: 1,024 new ladder edge subsets; two joined covariance channels;")
    print("four exact degree-10 Bernstein certificates; c_2>1/5 on the full enclosure.")


if __name__ == "__main__":
    main()
