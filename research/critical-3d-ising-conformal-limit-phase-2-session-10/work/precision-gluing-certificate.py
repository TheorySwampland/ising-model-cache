#!/usr/bin/env python3
"""Exact new block-precision gluing certificate; standard library only.

Enumerate one free 2^3 cube, then use its rational two-point matrix in
the loop-corrected precision inequality derived in the companion note.
No 4^3 spin partition sum and no inherited checker are evaluated.
Floating point only chooses positive rational Perron test vectors.
Every acceptance decision below uses integers or fractions.Fraction.
"""

from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import json


BASELINE = "1b06ccbc400418ef9e568767ae95ea48c3e18d9f"
LOWER = F(101, 500)
UPPER = F(1, 4)
CONTRACTION = F(31, 32)
BINS = 16
VECTOR_DENOMINATOR = 10**6


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


def matmul(a, b):
    return [[dot(row, col) for col in zip(*b)] for row in a]


def inverse(a):
    n = len(a)
    m = [list(row) + [F(i == j) for j in range(n)] for i, row in enumerate(a)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if m[i][j])
        m[j], m[pivot] = m[pivot], m[j]
        scale = m[j][j]
        m[j] = [x / scale for x in m[j]]
        for i in range(n):
            if i != j:
                scale = m[i][j]
                m[i] = [x - scale * y for x, y in zip(m[i], m[j])]
    out = [row[n:] for row in m]
    assert matmul(a, out) == [[F(i == j) for j in range(n)] for i in range(n)]
    return out


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {key: encode(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(item) for item in value]
    return value


def enumerate_child():
    vertices = list(product(range(2), repeat=3))
    edges = [
        (i, j)
        for i, x in enumerate(vertices)
        for j, y in enumerate(vertices)
        if i < j and sum(a != b for a, b in zip(x, y)) == 1
    ]
    counts = {"partition": [0] * 13, "distance_sums": [[0] * 13 for _ in range(4)]}
    counts["face_four"] = [0] * 13
    face = [i for i, x in enumerate(vertices) if x[0] == 0]
    for spins in product((-1, 1), repeat=8):
        disagreements = sum(spins[i] != spins[j] for i, j in edges)
        counts["partition"][disagreements] += 1
        for j, x in enumerate(vertices):
            counts["distance_sums"][sum(x)][disagreements] += spins[0] * spins[j]
        monomial = 1
        for i in face:
            monomial *= spins[i]
        counts["face_four"][disagreements] += monomial
    assert len(edges) == 12 and sum(counts["partition"]) == 256
    assert counts["distance_sums"][0] == counts["partition"]
    return counts


COUNTS = enumerate_child()


def child_moments(t):
    weights = [(1 + t) ** (12 - m) * (1 - t) ** m for m in range(13)]
    z = dot(COUNTS["partition"], weights)
    g = [dot(row, weights) / (z * comb(3, d)) for d, row in enumerate(COUNTS["distance_sums"])]
    face_four = dot(COUNTS["face_four"], weights) / z
    assert z > 0 and g[0] == 1 and all(0 < x <= 1 for x in g)
    return g, face_four


def orbit_matrix(distance_values):
    """Row sums on S3 orbits k=0,1,2,3 of the child outer coordinates."""
    return [
        [
            sum(
                (
                    comb(k, r) * comb(3 - k, s) * distance_values[r + s]
                    for r in range(k + 1)
                    for s in range(4 - k)
                    if k - r + s == ell
                ),
                F(0),
            )
            for ell in range(4)
        ]
        for k in range(4)
    ]


def child_perron(g):
    # Each physical 2-cube vertex occurs on three of the full six faces.
    return 3 * sum((comb(3, d) * g[d] for d in range(4)), F(0))


def logarithm_lower(b):
    # The eighth (even) partial sum is a lower bound for log(1+b).
    return sum((F((-1) ** (j + 1), j) * b**j for j in range(1, 9)), F(0))


def loop_loss_upper(a, b):
    """Rigorous uniform kappa upper for all actual t in [a,b]."""
    g, _ = child_moments(a)
    alpha = 2 * g[1] ** 2 + g[2] ** 2
    integral_lower = logarithm_lower(b) - b / (1 + b)
    assert integral_lower > 0
    c = alpha / (1 + alpha * b * b)
    assert 0 < c * b < 1
    loss = b / (1 + b) - 2 * alpha * integral_lower / (1 + alpha * b * b + alpha * b)
    assert 0 < loss < b / (1 + b)
    return loss, alpha, integral_lower


def rational_positive_vector(matrix):
    # Numerical discovery only; the exact row calculations below certify it.
    vector = [1.0] * len(matrix)
    for _ in range(120):
        updated = [sum(float(x) * y for x, y in zip(row, vector)) for row in matrix]
        vector = [x / updated[-1] for x in updated]
    rational = [max(1, round(x * VECTOR_DENOMINATOR)) for x in vector]
    assert all(x > 0 for x in rational)
    return rational


def corrected_outer_bound(g, loss):
    """Return exact positive resolvent and its three-outer-face quotient."""
    go = orbit_matrix(g)
    m = [[F(i == j) - loss * go[i][j] * (3 - j) for j in range(4)] for i in range(4)]
    mi = inverse(m)
    # This positive vector proves rho(loss * G * D_inner) < 1.  Its
    # lift to the eight physical spins has exact row slack equal to one.
    feedback_vector = [sum(row, F(0)) for row in mi]
    assert min(feedback_vector) > 0
    assert [dot(row, feedback_vector) for row in m] == [F(1)] * 4
    co = matmul(mi, go)
    assert min(x for row in co for x in row) > 0
    quotient = [[ell * co[k][ell] for ell in range(1, 4)] for k in range(1, 4)]
    v = rational_positive_vector(quotient)
    row_ratios = [dot(row, v) / v[i] for i, row in enumerate(quotient)]
    return {
        "feedback_vector": feedback_vector,
        "feedback_slacks": [F(1)] * 4,
        "outer_quotient": quotient,
        "perron_vector": v,
        "row_ratios": row_ratios,
        "lambda_upper": max(row_ratios),
    }


def atanh_upper(t, terms=12):
    partial = sum((t ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), F(0))
    return partial + t ** (2 * terms + 1) / ((2 * terms + 1) * (1 - t * t))


def run():
    cells = []
    for i in range(BINS):
        a = LOWER + (UPPER - LOWER) * F(i, BINS)
        b = LOWER + (UPPER - LOWER) * F(i + 1, BINS)
        ga, _ = child_moments(a)
        gb, _ = child_moments(b)
        assert all(x <= y for x, y in zip(ga, gb))
        loss, alpha, log_payment = loop_loss_upper(a, b)
        bound = corrected_outer_bound(gb, loss)
        child_lower = child_perron(ga)
        target = 2 * CONTRACTION * child_lower
        v = bound["perron_vector"]
        slacks = [target * v[j] - dot(row, v) for j, row in enumerate(bound["outer_quotient"])]
        assert min(slacks) > 0
        ratio_upper = bound["lambda_upper"] / (2 * child_lower)
        assert ratio_upper < CONTRACTION
        cells.append({
            "interval": [a, b],
            "child_g_at_lower": ga,
            "child_g_at_upper": gb,
            "alpha_lower": alpha,
            "integral_lower": log_payment,
            "loop_loss_upper": loss,
            "child_full_face_lambda_lower": child_lower,
            "parent_lambda_target": target,
            "parent_target_row_slacks": slacks,
            "ratio_upper": ratio_upper,
            "ratio_upper_decimal_for_orientation": float(ratio_upper),
            **bound,
        })

    endpoint_g, endpoint_four = child_moments(UPPER)
    # Show the genuinely stronger gate: the original Gaussian feedback
    # fails, the repeated-mark precision gate works, and loop payment
    # improves it to a strict two-to-four contraction.
    gi = orbit_matrix(endpoint_g)
    inner = [[ell * gi[k][ell] for ell in range(1, 4)] for k in range(1, 4)]
    inner_v = rational_positive_vector(inner)
    inner_rows = [dot(row, inner_v) / inner_v[j] for j, row in enumerate(inner)]
    assert min(inner_rows) > 4
    assert max(inner_rows) < 5
    repeated = corrected_outer_bound(endpoint_g, F(1, 5))
    endpoint_loss, _, _ = loop_loss_upper(UPPER, UPPER)
    corrected = corrected_outer_bound(endpoint_g, endpoint_loss)
    assert repeated["lambda_upper"] < F(16629, 1000)
    assert corrected["lambda_upper"] < F(3419, 250)
    endpoint_beta_upper = atanh_upper(UPPER)
    conditional_norm_bound = F(2231, 10000)
    assert endpoint_beta_upper**2 * corrected["lambda_upper"] / 4 < conditional_norm_bound

    # This point has a strict arbitrary-tiling susceptibility certificate.
    # Its interpretation as t0 < tanh(beta_c) is analytic, in the note.
    critical_lower = F(2043, 10000)
    gc, _ = child_moments(critical_lower)
    critical_loss, _, _ = loop_loss_upper(critical_lower, critical_lower)
    full_face = child_perron(gc)
    feedback = critical_loss * full_face
    assert feedback < F(1999, 2000)
    susceptibility_bound = (full_face / 3) / (1 - feedback)
    assert susceptibility_bound < 4000

    report = {
        "status": "PASS",
        "baseline": BASELINE,
        "scope": "Author derivation using the inherited fixed-pair PSD theorem; a new finite calculation, not a 3D conformal-limit proof.",
        "enumeration": {"spins": 8, "bonds": 12, "configurations": 256, "counts_by_disagreements": COUNTS},
        "whole_interval": {
            "interval": [LOWER, UPPER],
            "number_of_cells": BINS,
            "contraction_factor": CONTRACTION,
            "statement": "c_4(t) <= (31/32)c_2(t) for every t in the interval, c_n=atanh(t)^2 lambda_max(Gamma_n)/n",
            "largest_certified_ratio": max(cell["ratio_upper"] for cell in cells),
            "largest_certified_ratio_decimal_for_orientation": max(float(cell["ratio_upper"]) for cell in cells),
            "cells": cells,
        },
        "upper_endpoint": {
            "t": UPPER,
            "child_two_point_by_distance": endpoint_g,
            "child_face_four_point": endpoint_four,
            "inner_perron_vector": inner_v,
            "inner_lambda_row_bounds": [min(inner_rows), max(inner_rows)],
            "gaussian_feedback_lower_using_beta_gt_t": UPPER * min(inner_rows),
            "repeated_mark_feedback_upper": max(inner_rows) / 5,
            "repeated_mark_parent_lambda_upper": repeated["lambda_upper"],
            "loop_loss_upper": endpoint_loss,
            "loop_corrected_parent_lambda_upper": corrected["lambda_upper"],
            "loop_corrected_parent_lambda_simple_upper": F(3419, 250),
            "beta_upper": endpoint_beta_upper,
            "uniform_original_conditional_c4_upper": conditional_norm_bound,
            "comparison": "The saved direct 64-spin bound 1697/10000 remains stronger numerically. This certificate propagates only the eight-spin child data.",
        },
        "new_critical_lower_enclosure": {
            "strict_transmission_lower": critical_lower,
            "child_two_point_by_distance": gc,
            "loop_loss_upper": critical_loss,
            "full_face_lambda": full_face,
            "tiling_feedback": feedback,
            "tiling_feedback_simple_upper": F(1999, 2000),
            "tiling_feedback_decimal_for_orientation": float(feedback),
            "susceptibility_upper_at_test_point": susceptibility_bound,
            "susceptibility_simple_upper": 4000,
            "qualification": "Uses the fixed-pair PSD input and the original critical definition; not a numerical estimate of the exact critical value.",
        },
        "limitations": [
            "Only the 2-to-4 finite surface step is propagated; no growing-scale recursion is certified.",
            "No all-scale Binder floor, pure-power normalization, unique continuum law, or conformal covariance is proved.",
            "The outer norm uses reflection symmetry of the homogeneous eight-cube assembly, not an arbitrary-boundary Loewner comparison.",
        ],
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(encode(report), indent=2) + "\n")
    print(json.dumps({
        "status": report["status"],
        "states": 256,
        "interval_cells": BINS,
        "contraction_factor": str(CONTRACTION),
        "largest_ratio": report["whole_interval"]["largest_certified_ratio_decimal_for_orientation"],
        "new_critical_transmission_lower": str(critical_lower),
        "tiling_feedback": float(feedback),
        "report": str(destination),
    }, indent=2))


if __name__ == "__main__":
    run()
