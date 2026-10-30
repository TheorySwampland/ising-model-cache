#!/usr/bin/env python3
"""Exact nonlinear separator-angle certificate from saved child moments.

No old checker or spin partition sum is run.  The 16 by 16 kernel is
the exact conditional law of one joined face given the other face.
All acceptance arithmetic is integer or Fraction arithmetic.
"""

from fractions import Fraction as F
from itertools import product
from math import comb, factorial
from pathlib import Path
import hashlib
import json


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "precision-gluing-certificate.json"
OUTPUT = HERE / "block-capture-certificate.json"
LOWER, UPPER = F(2043, 10000), F(1, 4)
STATES = tuple(product((-1, 1), repeat=4))
INDEX = {s: i for i, s in enumerate(STATES)}
COORDS = ((0, 0), (0, 1), (1, 0), (1, 1))
FACE_EDGES = ((0, 1), (0, 2), (1, 3), (2, 3))
DIAGONALS = ((0, 3), (1, 2))


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def add(a, b):
    r = [0] * max(len(a), len(b))
    for i, x in enumerate(a):
        r[i] += x
    for i, x in enumerate(b):
        r[i] += x
    return trim(r)


def scale(a, c):
    return trim([c * x for x in a])


def mul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return trim(r)


def power(a, n):
    r = [1]
    for _ in range(n):
        r = mul(r, a)
    return r


def evaluate(a, t):
    r = F(0)
    for x in reversed(a):
        r = r * t + x
    return r


def from_saved_counts(counts):
    r = [0]
    for i, c in enumerate(counts):
        r = add(r, scale(mul(power([1, 1], 12 - i), power([1, -1], i)), c))
    return r


# Q^n binom(n,j) times the degree-n Bernstein coefficient, on
# [A/Q,B/Q].  The matrix is precomputed once and is entirely integral.
N, A, B, Q = 32, 2043, 2500, 10000
BERNSTEIN_MATRIX = []
for j in range(N + 1):
    row = []
    for ell in range(N + 1):
        value = 0
        for k in range(max(0, j - (N - ell)), min(ell, j) + 1):
            value += comb(ell, k) * A ** (ell - k) * B ** k * comb(N - ell, j - k)
        row.append(value * Q ** (N - ell))
    BERNSTEIN_MATRIX.append(row)


def bernstein_scaled(poly):
    assert len(poly) <= N + 1
    return [sum(x * c for x, c in zip(row, poly)) for row in BERNSTEIN_MATRIX]


def sign_certificate(poly):
    if all(x == 0 for x in poly):
        return 0, [0] * (N + 1)
    b = bernstein_scaled(poly)
    if min(b) >= 0 and max(b) > 0:
        return 1, b
    if max(b) <= 0 and min(b) < 0:
        return -1, [-x for x in b]
    raise AssertionError("A row difference has not been assigned a certified sign")


def square_group():
    result = []
    for swap, flip0, flip1, flipspin in product((0, 1), repeat=4):
        perm = []
        for x, y in COORDS:
            if swap:
                x, y = y, x
            x, y = x ^ flip0, y ^ flip1
            perm.append(COORDS.index((x, y)))
        action = []
        for s in STATES:
            transformed = tuple((-1 if flipspin else 1) * s[perm[i]] for i in range(4))
            action.append(INDEX[transformed])
        result.append(tuple(action))
    assert len(set(result)) == 16
    return result


def serial(value):
    if isinstance(value, F):
        return {"numerator": value.numerator, "denominator": value.denominator, "decimal": float(value)}
    if isinstance(value, dict):
        return {str(k): serial(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [serial(x) for x in value]
    return value


def main():
    raw = SOURCE.read_bytes()
    previous = json.loads(raw)
    assert previous["status"] == "PASS"
    counts = previous["enumeration"]["counts_by_disagreements"]
    z = from_saved_counts(counts["partition"])
    g1z3 = from_saved_counts(counts["distance_sums"][1])
    g2z3 = from_saved_counts(counts["distance_sums"][2])
    hz = from_saved_counts(counts["face_four"])
    # p_face(s)=F_s(t)/(48 Z_child(t)); the positive common factor cancels.
    face = []
    for s in STATES:
        f = scale(z, 3)
        f = add(f, scale(g1z3, sum(s[i] * s[j] for i, j in FACE_EDGES)))
        f = add(f, scale(g2z3, sum(s[i] * s[j] for i, j in DIAGONALS)))
        f = add(f, scale(hz, 3 * s[0] * s[1] * s[2] * s[3]))
        assert min(bernstein_scaled(f)) > 0
        face.append(f)
    assert add(sum_polys(face), scale(z, -48)) == [0]

    raw_rows = []
    row_sums = []
    for s in STATES:
        row = []
        for j, ss in enumerate(STATES):
            weight = [1]
            for x, y in zip(s, ss):
                weight = mul(weight, [1, x * y])
            row.append(mul(face[j], weight))
        raw_rows.append(row)
        row_sums.append(sum_polys(row))
    for row in raw_rows:
        assert all(min(bernstein_scaled(x)) > 0 for x in row)
    assert all(min(bernstein_scaled(x)) > 0 for x in row_sums)

    group = square_group()
    for action in group:
        for i in range(16):
            assert face[i] == face[action[i]]
            for j in range(16):
                assert raw_rows[i][j] == raw_rows[action[i]][action[j]]
    pairs = {(i, j) for i in range(16) for j in range(i + 1, 16)}
    orbit_records = []
    zero_signs, positive_signs = 0, 0
    while pairs:
        i, j = min(pairs)
        orbit = {tuple(sorted((a[i], a[j]))) for a in group}
        assert orbit <= pairs
        pairs -= orbit
        abs_numerator = [0]
        signs = []
        sign_minimums = []
        for k in range(16):
            diff = add(mul(raw_rows[i][k], row_sums[j]), scale(mul(raw_rows[j][k], row_sums[i]), -1))
            sign, bern = sign_certificate(diff)
            signs.append(sign)
            sign_minimums.append(min(bern))
            abs_numerator = add(abs_numerator, scale(diff, sign))
            if sign:
                positive_signs += 1
            else:
                zero_signs += 1
        # TV(i,j)=sum |difference_numerator|/(2 Z_i Z_j) < 1/2.
        gap = add(mul(row_sums[i], row_sums[j]), scale(abs_numerator, -1))
        gap_bern = bernstein_scaled(gap)
        assert min(gap_bern) > 0
        orbit_records.append({
            "representative": [i, j], "orbit": sorted(orbit),
            "row_difference_signs": signs,
            "sign_certificate_minima_scaled": sign_minimums,
            "gap_polynomial": gap,
            "gap_bernstein_scaled": gap_bern,
        })

    endpoints = []
    for t in (LOWER, UPPER):
        kernel = [[evaluate(p, t) / evaluate(row_sums[i], t) for p in row] for i, row in enumerate(raw_rows)]
        assert all(sum(row) == 1 and min(row) > 0 for row in kernel)
        tv = max((sum(abs(a - b) for a, b in zip(kernel[i], kernel[j])) / 2, i, j)
                 for i in range(16) for j in range(i + 1, 16))
        endpoints.append({"t": t, "dobrushin_coefficient": tv[0], "maximizing_pair": tv[1:], "two_sweep_residual_upper": tv[0] ** 6})

    # Independent exact scalar checks of the projection budget and sweep law.
    rho = F(1, 36)
    assert F(5, 7) == (1 - F(1, 6)) / (1 + F(1, 6))
    assert F(1, 2) ** 6 == F(1, 64) < rho
    assert F(63, 64) > F(35, 36)
    # A two-spin bridge realizes the exponent exactly on S=sigma_right.
    # After k scans, ||(P_right P_left)^k S||^2=t^(4k-2).
    bridge_records = []
    for t in (LOWER, UPPER):
        for k in range(1, 5):
            v = (F(0), F(1))  # coefficients of (sigma_left,sigma_right)
            for _ in range(k):
                v = (F(0), v[1] + t * v[0])  # P_left
                v = (v[0] + t * v[1], F(0))  # P_right
            norm = v[0] ** 2 + v[1] ** 2 + 2 * t * v[0] * v[1]
            assert norm == t ** (4 * k - 2)
            bridge_records.append({"t": t, "sweeps": k, "residual_fraction": norm})

    # General constructive hierarchy: b original cut bonds, uniformly in
    # exterior records.  All parameters use t<=1/4, not a guessed beta_c.
    assert sum(F(14, 5) ** j / factorial(j) for j in range(5)) > 12
    costs = []
    for n in range(5):
        side = 2 ** n
        face_sizes = [side * side // (4 ** j * 2 ** r) for j in range(n) for r in range(3)]
        assert sum(face_sizes) == 7 * (side * side - 1) // 3
        updates = 1
        stages = []
        for b in face_sizes:
            x = F(5, 3) ** b
            k = (x.numerator + x.denominator - 1) // x.denominator
            a = 0
            while 6 ** a < 24 * k:
                a += 1
            assert k - 1 < x <= k <= 2 * x
            assert 6 ** (a - 1) < 24 * k <= 6 ** a
            assert a <= b + 2
            assert 2 * k * a <= 4 * 5 ** b
            if b <= 8:
                c = (x - 1) / (x + 1)
                assert c ** (2 * k - 1) < F(1, 12)
            updates *= 2 * k * a
            stages.append({"cut_bonds": b, "block_sweeps": k, "child_repetitions": a})
        simple_bound = side ** 6 * 5 ** (7 * (side * side - 1) // 3)
        assert updates <= simple_bound
        costs.append({"side": side, "single_site_updates": updates,
                      "cut_bond_sum": sum(face_sizes), "stages": stages,
                      "simple_surface_cost_bound": simple_bound})

    sharpness = [{"two_spin_source": "sigma_left+sigma_right", "sweeps": k,
                  "limit_of_capture_over_original_cost_as_t_goes_to_one": F(8 * k - 3, 2 * k)}
                 for k in (1, 2, 4, 8, 16)]

    report = {
        "status": "PASS",
        "baseline": "e476d31912218c7b6f626411a95fdb46ad755a39",
        "scope": "Author derivation; exact free-prism nonlinear block-sweep certificate and general work budget, not original critical-state capture.",
        "saved_input": {"path": SOURCE.name, "sha256": hashlib.sha256(raw).hexdigest(), "spins_not_enumerated_again": 8},
        "interval": [LOWER, UPPER],
        "joined_geometry": {"shape": [2, 2, 4], "spins": 16, "child_spins": 8, "cross_bonds": 4, "face_records": 16},
        "bernstein_scaling": {"degree": N, "A": A, "B": B, "Q": Q, "meaning": "entry j equals Q^N binom(N,j) times degree-N Bernstein coefficient on [A/Q,B/Q]"},
        "coverage": {"group_order": len(group), "unordered_row_pairs": sum(len(r["orbit"]) for r in orbit_records), "pair_orbits": len(orbit_records), "signed_nonzero_differences": positive_signs, "zero_differences": zero_signs},
        "certified_maximal_correlation_upper": F(1, 2),
        "two_sweep_residual_fraction_upper": F(1, 64),
        "two_sweep_captured_fraction_lower": F(63, 64),
        "NF_35_over_36_capture_necessary_original_projection_cost_fraction": F(5, 7),
        "BP_8_over_9_capture_necessary_original_projection_cost_fraction": F(1, 2),
        "face_probability_numerators": face,
        "row_sum_polynomials": row_sums,
        "row_pair_orbit_certificates": orbit_records,
        "endpoint_diagnostics": endpoints,
        "two_spin_bridge_sharp_exponent": bridge_records,
        "uniform_exterior_hierarchy": {
            "operator_error_upper": F(1, 6),
            "elementary_log_bound_exponential_series_lower": sum(F(14, 5) ** j / factorial(j) for j in range(5)),
            "exact_costs": costs,
            "cost_formula": "L^6 * 5^((7/3)*(L^2-1)) for dyadic L",
            "scope": "Approximates the actual conditional-expectation projector; does not bound the exterior-predictable plateau."
        },
        "projection_budget_constant_four_sharpness": sharpness,
        "limitations": ["No original infinite-state collar marginal is substituted by a free law.", "The strict 1/2 separator-angle certificate is only for the free prism; the general uniform-exterior bound tanh(beta times cut area) approaches one as the cut grows.", "The explicit recursive implementation pays all child errors with a surface-order exponential cost; no polynomial-cost hierarchy is established.", "The original conformal-limit problem and all-scale Binder floor remain open."]
    }
    assert report["coverage"]["unordered_row_pairs"] == 120
    OUTPUT.write_text(json.dumps(serial(report), indent=2) + "\n")
    print(json.dumps({"status": "PASS", "pair_orbits": len(orbit_records), "row_pairs": 120, "degree": N, "delta_upper": "1/2", "two_sweep_residual_upper": "1/64", "output": str(OUTPUT)}))


def sum_polys(items):
    result = [0]
    for item in items:
        result = add(result, item)
    return result


if __name__ == "__main__":
    main()
