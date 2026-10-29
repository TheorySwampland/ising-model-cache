#!/usr/bin/env python3
"""Exact NEW source-cut arithmetic; adopts, but does not rerun, PA's report.

Run with uv run --no-project python lee-yang-source-certificate.py.
No partition enumeration, numerical root fitting, or scale-gate LP is run.
"""

from fractions import Fraction as F
from hashlib import sha1
from math import factorial
from pathlib import Path
import json


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    z = [F(0)] * max(len(p), len(q))
    for i, c in enumerate(p):
        z[i] += c
    for i, c in enumerate(q):
        z[i] += c
    return trim(z)


def scale(p, c):
    return trim([c * x for x in p])


def mul(p, q):
    z = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            z[i + j] += a * b
    return trim(z)


def evaluate(p, x):
    v = F(0)
    for c in reversed(p):
        v = v * x + c
    return v


def q_polynomial(k):
    # Polynomial in y=x^2, independently compared to a Chebyshev recurrence.
    p = [F(1)]
    for j in range(k):
        p = mul(p, [F(-4 * j * j), F(1)])
    return scale(p, F(1, factorial(2 * k)))


def source_polynomials(n):
    assert n % 2 == 0
    r = n // 2
    q = [q_polynomial(k) for k in range(r + 1)]
    cheb = [[F(1)], [F(1), F(2)]]
    for m in range(1, r):
        cheb.append(add(mul([F(2), F(4)], cheb[m]), scale(cheb[m - 1], -1)))
    rows = []
    for x in range(0, n + 1, 2):
        coefficients = [evaluate(p, x * x) for p in q]
        assert all(c >= 0 for c in coefficients)
        assert trim(coefficients) == cheb[x // 2]
        rows.append({"absolute_source_value": x,
                     "coefficients_in_sinh_squared": [str(c) for c in coefficients]})
    return q, rows


def newton_sos(r):
    # Compare the two quadratic forms coefficient by coefficient.
    left = {}
    right = {}

    def inc(table, i, j, value):
        key = tuple(sorted((i, j)))
        table[key] = table.get(key, F(0)) + value

    for i in range(r):
        inc(left, i, i, r)
        for j in range(r):
            inc(left, i, j, -1)
    for i in range(r):
        for j in range(i + 1, r):
            inc(right, i, i, 1)
            inc(right, j, j, 1)
            inc(right, i, j, -2)
    assert left == right
    return [{"monomial": [i, j], "coefficient": str(c)}
            for (i, j), c in sorted(left.items())]


def main():
    here = Path(__file__).resolve().parent
    old_path = here / "physical-anchor-certificate.json"
    old_bytes = old_path.read_bytes()
    old_sha = sha1(b"blob " + str(len(old_bytes)).encode() + b"\0" + old_bytes).hexdigest()
    expected = "649ebb3a7f4bf01d2a8a6c45b237f79b89a4f73d"
    assert old_sha == expected, "This arithmetic uses the frozen PA report, not a changed input"
    adopted = json.loads(old_bytes)
    assert adopted["status"] == "PASS"
    lower_v = F(adopted["physical_variance_interval"][0])
    threshold_v = F(2148, 125)
    binder_floor = F(537, 1000)
    assert lower_v > threshold_v
    assert threshold_v / 32 == binder_floor
    q, rows = source_polynomials(8)
    sos = newton_sos(4)
    truncation = F(3 ** 13, factorial(13))
    assert truncation < F(1, 3000)
    gate = [F((-1) ** j * 6 ** j, factorial(2 * j)) for j in range(13)]
    # A sharp physical-family algebra check, with four independent equal dimers.
    n = 8
    t = F(1, 3)
    r = n // 2
    a = 1 + t
    variance = 2 * r * a
    deficit = 12 * r * a * a - 8 * r * a
    newton = F(6, n) - 4 / variance
    regression = 2 * variance / (n * n)
    assert deficit / variance ** 2 == newton > regression
    report = {
        "status": "PASS",
        "scope": "New finite polynomial identities and exact deductions from a frozen variance anchor only",
        "adopted_report": {
            "path": old_path.name,
            "git_blob_sha": old_sha,
            "partition_checker_rerun": False,
        },
        "eight_spin_regression_deduction": {
            "physical_variance_lower": str(lower_v),
            "required_variance_lower": str(threshold_v),
            "strict_variance_margin": str(lower_v - threshold_v),
            "physical_binder_lower": str(lower_v / 32),
            "chosen_rational_binder_floor": str(binder_floor),
            "strict_binder_margin": str(lower_v / 32 - binder_floor),
            "decimal_display_only": float(lower_v / 32),
            "stronger_anchor_elimination": "See source-aggregation-gate.md; not claimed to be the best base bound here",
        },
        "source_N": 8,
        "Q_k_coefficients_in_x_squared": [[str(c) for c in p] for p in q],
        "pointwise_source_polynomial_identities": rows,
        "four_root_newton_SOS": {
            "identity": "4 sum a_i^2 - (sum a_i)^2 = sum_(i<j) (a_i-a_j)^2",
            "quadratic_coefficients": sos,
        },
        "independent_dimer_sharpness": {
            "dimers": r, "transmission": str(t), "variance": str(variance),
            "deficit": str(deficit), "binder": str(newton),
            "regression_floor": str(regression),
        },
        "one_copy_gate": {
            "moment_coordinates": "E X^(2j) / U^j, 0<=j<=12; U is a certified physical variance upper bound",
            "coefficients": [str(c) for c in gate],
            "sign_to_be_certified": "sum_j coefficients[j] * moment_coordinates[j] <= 0",
            "source_moment_degree": 24,
            "replicas_needed_for_objective": 1,
            "normalized_frequency_squared_upper": "6",
            "consequent_binder_floor": "1/3",
            "uniform_truncation_error_upper": str(truncation),
            "error_margin_below_one_over_3000": str(F(1, 3000) - truncation),
            "original_model_sign_gate_executed": False,
        },
        "analytic_inputs_not_checked": [
            "Physical pinned-GHS regression inequality",
            "PA critical interval and free-to-original variance comparison",
            "Classical multivariate Lee-Yang theorem and finite-source Hurwitz specialization",
            "Hadamard factorization and zero-cumulant formulas",
            "Ising pairing bound and global cosine Taylor remainder",
            "Any growing-source characteristic sign, scale induction, or conformal-limit claim",
        ],
    }
    out = here / "lee-yang-source-certificate.json"
    out.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "new_pointwise_identities": len(rows),
                      "regression_binder_floor": str(binder_floor),
                      "gate_truncation_bound": str(truncation),
                      "old_checker_rerun": False,
                      "original_model_sign_gate_executed": False,
                      "report": str(out)}))


if __name__ == "__main__":
    main()
