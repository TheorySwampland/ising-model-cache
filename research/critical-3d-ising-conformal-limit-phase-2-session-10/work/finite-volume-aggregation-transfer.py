#!/usr/bin/env python3
"""New exact acceptance arithmetic for finite-volume-aggregation-transfer.md.

Reads the new eighth-batch 32-spin report.  It does not run its transfer,
its Bernstein check, or any older checker.  The physical comparison
theorems are analytic inputs explicitly credited in the manuscript.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path


def add(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
            for i in range(n)]


def mul(a, b):
    result = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return result


def exact(x):
    x = F(x)
    return {"fraction": str(x), "decimal": float(x)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input", type=Path,
        default=Path(__file__).with_name("disagreement-aggregation-gate.json"))
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    source = json.loads(args.input.read_text())
    if source["status"] != "PASS":
        raise ValueError("The adopted new finite certificate is not marked PASS")
    endpoint = source["endpoint_values"]["critical_lower_t"]
    d_string = endpoint["total_defect"]["fraction"]
    d32 = F(d_string)
    target32 = F(123, 500)
    threshold32 = target32**3 * 32**4 / 4
    margin32 = d32 - threshold32
    target64 = F(123, 1000)
    threshold64 = target64**3 * 64**4 / 4
    margin64 = 2*d32 - threshold64
    assert margin32 > 0 and margin64 == 2*margin32

    # Polynomial coefficients below are in increasing powers of b.
    determinant_at_six = add(mul([2, 2], [28, -4]), [0, 0, -16])
    assert determinant_at_six == [56, 48, -24]
    determinant_at_zero = add(mul([20, -4], [28, -4]), [0, 0, -16])
    increment_from_six = [6*x for x in mul([3, -1], [28, -4])]
    assert add(determinant_at_six, increment_from_six) == determinant_at_zero
    # The full determinant is affine in lambda, so the endpoint identity
    # certifies det M_lambda = det M_6+(6-lambda)(3-b)(28-4b).

    b, gamma, lam = F(1, 5), F(1, 20), F(1)
    assert F(source["strict_normalized_gate_buffer"]) == gamma
    zeta_same = F(1, 10)
    same_margin = gamma - b*(2*zeta_same + zeta_same**2)
    assert same_margin == F(1, 125)
    b_lower, zeta_lower = F(1, 10), F(1, 2)
    lowered_margin = ((b-b_lower)*(1-lam/4)+gamma
                      - b_lower*(2*zeta_lower+zeta_lower**2))
    assert lowered_margin == 0
    # The adopted finite gate is strictly above gamma, so the zero
    # displayed budget still leaves its strictly positive finite excess.
    normalized_at_endpoint = (
        F(endpoint["G_b_1_5_lambda_1"]["fraction"])
        / F(endpoint["total_variance"]["fraction"])**2)
    assert normalized_at_endpoint > gamma

    report = {
        "status": "PASS",
        "scope": (
            "New rational acceptance arithmetic on the eighth-batch saved "
            "32-spin fraction and margin. No partition or Bernstein rerun; "
            "physical monotonicity, regression and the full-interval gate "
            "are adopted analytic/certificate inputs."
        ),
        "input": {
            "file": args.input.name,
            "selected_fraction_sha256": hashlib.sha256(
                d_string.encode()).hexdigest(),
            "critical_lower_transmission": endpoint["t"],
            "total_defect": exact(d32),
        },
        "original_model_bounds": {
            "32_spins": {
                "shape": [4, 4, 2],
                "strict_binder_lower": str(target32),
                "acceptance_threshold": exact(threshold32),
                "strict_margin": exact(margin32),
            },
            "64_spins": {
                "shape": [4, 4, 4],
                "strict_binder_lower": str(target64),
                "same_state_anchor": exact(2*d32),
                "acceptance_threshold": exact(threshold64),
                "strict_margin": exact(margin64),
            },
        },
        "convex_multiplier_family": {
            "ranges": {"b": "[0,2]", "lambda": "[0,6]"},
            "determinant_at_lambda_6_coefficients": [
                str(x) for x in determinant_at_six],
            "positive_certificate": (
                "det M_lambda = 56+24b(2-b)"
                "+(6-lambda)(3-b)(28-4b) >= 56"
            ),
            "scope": "Known-center global affine lower objective; no physical gate positivity is assumed.",
        },
        "conditional_original_merge_rules": {
            "adopted_free_threshold": str(b),
            "adopted_free_multiplier": str(lam),
            "adopted_strict_normalized_free_buffer": str(gamma),
            "same_threshold": {
                "required_wired_to_free_variance_ratio_max": "11/10",
                "strict_normalized_gate_lower": str(same_margin),
                "normalization": "s_free^2, the squared finite-reference parent variance",
            },
            "lowered_threshold": {
                "binder_threshold": str(b_lower),
                "required_wired_to_free_variance_ratio_max": "3/2",
                "budget_remainder": str(lowered_margin),
                "strictness": "The adopted finite gate has a strict excess above 1/20.",
            },
            "variance_ratio_certified_here": False,
            "original_mixed_gate_executed_here": False,
        },
    }
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    print("PASS: original B32>123/500 and B64>123/1000; "
          "convex multiplier identity and two conditional transfer budgets.")
    print(f"New exact 32-spin acceptance margin: {float(margin32):.15g}")


if __name__ == "__main__":
    main()
