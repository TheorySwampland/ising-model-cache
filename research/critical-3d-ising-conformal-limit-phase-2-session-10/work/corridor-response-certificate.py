#!/usr/bin/env python3
"""Exact new square-corridor certificate; no prior checker is rerun.

The four vertices and four edges are an actual unit square in Z^3.
The two source endpoints retain their direct bond.  Integrating the
other two, source-free vertices adds transmission t^3 to that bond.
The report certifies the contraction identity, the new corridor gain
bound on the entire rigorous critical transmission enclosure, and the
elementary constant used in the determinant response bound.
Physical Ursell comparison and Gaussian pairing are analytic inputs,
not assertions independently verified by this finite calculation.
"""

from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path


def trim(a):
    a = [F(x) for x in a]
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def add(a, b):
    return trim([(a[i] if i < len(a) else 0)
                 + (b[i] if i < len(b) else 0)
                 for i in range(max(len(a), len(b)))])


def scale(a, c):
    return trim([c*x for x in a])


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return trim(out)


def val(a, t):
    result = F(0)
    for c in reversed(a):
        result = result*t+c
    return result


def bernstein_on(a, left, right):
    """Coefficients of p(left+(right-left)z) in degree-n Bernstein basis."""
    n = len(a)-1
    power = [sum(a[j]*comb(j, k)*left**(j-k)*(right-left)**k
                 for j in range(k, n+1)) for k in range(n+1)]
    return [sum(power[k]*F(comb(i, k), comb(n, k))
                for k in range(i+1)) for i in range(n+1)]


def exact(x):
    x = F(x)
    return {"fraction": str(x), "decimal_display": float(x)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()

    # Vertices 0,1 are the source endpoints; 2,3 are the corridor interior.
    vertices = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0)]
    edges = [(0, 1), (0, 2), (2, 3), (3, 1)]
    assert all(sum(abs(a-b) for a, b in zip(vertices[u], vertices[v])) == 1
               for u, v in edges)
    sums = {"z": [F(0)], "m2": [F(0)], "m4": [F(0)], "pair": [F(0)]}
    conditional = {eta: {"z": [F(0)], "m1": [F(0)]}
                   for eta in itertools.product((-1, 1), repeat=2)}
    for spins in itertools.product((-1, 1), repeat=4):
        weight = [F(1)]
        for u, v in edges:
            weight = mul(weight, [1, spins[u]*spins[v]])
        source = spins[0]+spins[1]
        table = conditional[(spins[2], spins[3])]
        table["z"] = add(table["z"], weight)
        table["m1"] = add(table["m1"], scale(weight, source))
        for key, observable in [("z", 1), ("m2", source**2),
                                ("m4", source**4), ("pair", spins[0]*spins[1])]:
            sums[key] = add(sums[key], scale(weight, F(observable, 16)))

    q = [1, 0, 0, 0, 1]
    g_numerator = [0, 1, 0, 1]
    assert sums["z"] == q
    assert sums["pair"] == g_numerator
    assert sums["m2"] == scale(add(q, g_numerator), 2)
    assert sums["m4"] == scale(add(q, g_numerator), 8)

    # Reveal the two non-source spins and resample the two endpoints
    # independently twice conditional on that SAME exterior record.
    # q_pred=E[(E[X|eta])^2]=E[X^(1)X^(2)], not an independent full-state
    # product.  The anti-aligned records have zero conditional mean.
    assert conditional[(1, -1)]["m1"] == [0]
    assert conditional[(-1, 1)]["m1"] == [0]
    assert conditional[(-1, -1)]["z"] == conditional[(1, 1)]["z"]
    assert conditional[(-1, -1)]["m1"] == scale(conditional[(1, 1)]["m1"], -1)
    z_plus = conditional[(1, 1)]["z"]
    n_plus = conditional[(1, 1)]["m1"]
    pred_ratio_num = scale(mul(n_plus, n_plus), 2)
    pred_ratio_den = mul(z_plus, scale(sums["m2"], 16))
    pred_simplified_den = mul([1, -1, 1], [1, -1, 1])
    assert mul(pred_ratio_num, pred_simplified_den) == mul(pred_ratio_den, [0, 0, 1])

    q2 = mul(q, q)
    d_cycle = add(scale(mul(sums["m2"], sums["m2"]), 3),
                  scale(mul(sums["m4"], q), -1))
    reduced = add(add(scale(q2, 4), scale(mul(g_numerator, q), 16)),
                  scale(mul(g_numerator, g_numerator), 12))
    assert d_cycle == reduced
    d_base = [4, 16, 12]
    gain_numerator = add(d_cycle, scale(mul(d_base, q2), -1))

    # New general corridor theorem gives a/(16M); here M=1 and
    # a=atanh(t^3)(16+24t)(1-t^2).  Replace atanh(t^3) by t^3.
    lower = mul([0, 0, 0, 1], mul([1, F(3, 2)], [1, 0, -1]))
    gap_numerator = add(gain_numerator, scale(mul(lower, q2), -1))
    left, right = F(101, 500), F(1, 4)
    coefficients = bernstein_on(gap_numerator, left, right)
    assert all(x > 0 for x in coefficients)

    # P=lambda*t, H=lambda*sqrt(2+2t^2).  This exact bound proves M=1.
    r_max = right**3
    lambda_upper = r_max/(1-r_max**2)
    assert 2*(1+right**2) < F(3, 2)**2
    budget_upper = lambda_upper*(right+F(3, 2))
    assert lambda_upper == F(64, 4095) and budget_upper == F(112, 4095) < 1

    # A fully rational exponential remainder pays the constant 1/16.
    x, order = F(15, 8), 16
    exp_upper = (sum(x**k/factorial(k) for k in range(order+1))
                 + (x**(order+1)/factorial(order+1))/(1-x/(order+2)))
    assert exp_upper < 8

    # Simultaneous lower bounds on the three positive factors give a
    # parameter-independent corridor gain; no monotonicity of the gain
    # or Binder ratio is presumed.
    uniform_lower = left**3*(1+F(3, 2)*left)*(1-right**2)
    # t/(1-t+t^2) increases on [0,1), since its derivative numerator
    # is 1-t^2.  The bound below consequently covers the full interval.
    predictability_upper = (right/(1-right+right**2))**2
    assert predictability_upper == F(16, 169) < F(1, 10)
    capture_margin = F(1, 20)-F(1, 5)*(F(10, 9)**2-1)
    assert capture_margin == F(1, 324)
    # Keeping the two child conditional-mean covariances pays the
    # improved (1-lambda/16)=15/16 penalty in the companion BP note.
    common_record_margin = F(1, 20)-F(1, 5)*F(15, 16)*(F(10, 9)**2-1)
    common_record_one_ninth = F(1, 20)-F(1, 5)*F(15, 16)*(F(9, 8)**2-1)
    lowered_threshold_margin = (F(1, 10)*F(3, 4)+F(1, 20)
                                - F(1, 10)*F(15, 16)*(F(3, 2)**2-1))
    assert common_record_margin == F(13, 2160)
    assert common_record_one_ninth == F(1, 5120)
    assert lowered_threshold_margin == F(1, 128)
    endpoint_values = {}
    for label, t in [("critical_lower", left), ("critical_upper", right)]:
        endpoint_values[label] = {
            "t": str(t),
            "effective_transmission": exact((t+t**3)/(1+t**4)),
            "original_square_gain": exact(val(gain_numerator, t)/val(q2, t)),
            "corridor_lower": exact(val(lower, t)),
            "common_record_predictability_ratio": exact((t/(1-t+t**2))**2),
            "same_record_cross_moment": exact(
                val(pred_ratio_num, t)/(val(z_plus, t)*16*val(q, t))),
        }

    report = {
        "status": "PASS",
        "scope": (
            "New four-spin cubic-square contraction and whole-interval "
            "corridor-response certificate. This does not verify occurrence "
            "probabilities of corridors in the original sampled component "
            "or an all-scale Binder floor. No prior certificate was rerun."
        ),
        "geometry": {"vertices": vertices, "edges": edges,
                     "source_vertices": [0, 1], "corridor_interior": [2, 3]},
        "continuous_interval": {"left": str(left), "right": str(right)},
        "partition_polynomials": {key: [str(x) for x in p] for key, p in sums.items()},
        "identities": {
            "endpoint_correlation": "(t+t^3)/(1+t^4)",
            "two_spin_defect": "4+16g+12g^2",
            "corridor_lower": "t^3*(1+3*t/2)*(1-t^2)",
            "gain_numerator": [str(x) for x in gain_numerator],
        },
        "strict_interval_certificate": {
            "denominator": "(1+t^4)^2 > 0",
            "cleared_gap_power_coefficients": [str(x) for x in gap_numerator],
            "bernstein_coefficients": [str(x) for x in coefficients],
            "minimum_bernstein": exact(min(coefficients)),
        },
        "determinant_budget": {
            "lambda_upper": str(lambda_upper),
            "P_plus_H_upper": str(budget_upper),
            "M": 1,
            "exp_15_over_8_upper": exact(exp_upper),
            "exp_upper_below_8_margin": exact(8-exp_upper),
        },
        "parameter_independent_gain_lower": exact(uniform_lower),
        "common_record_predictability": {
            "law": "mu(eta) gamma_eta(sigma1) gamma_eta(sigma2)",
            "conditioning_set": [2, 3],
            "target": "q_pred=E[X1*X2]; s=E[X1^2]",
            "ratio_identity": "q_pred/s=(t/(1-t+t^2))^2",
            "ratio_upper_on_interval": str(predictability_upper),
            "strict_margin_below_one_tenth": str(F(1, 10)-predictability_upper),
            "conditional_partitions": {
                str(eta): {key: [str(x) for x in poly] for key, poly in values.items()}
                for eta, values in conditional.items()
            },
            "DG_gate_transfer_if_original_capture_holds": {
                "required_q_over_s_max": "1/10",
                "variance_ratio_max": "10/9",
                "strict_gate_margin_in_free_variance_squared_units": str(capture_margin),
                "sharper_child_covariance_margin": str(common_record_margin),
                "sharper_one_ninth_capture_margin": str(common_record_one_ninth),
                "one_third_capture_lowered_threshold_margin": str(lowered_threshold_margin),
                "sharper_penalty_factor_for_lambda_one": "15/16",
                "original_growing_source_capture_proved": False,
            },
            "scope": "Actual finite square example; not a cubic-block capture certificate.",
        },
        "endpoint_values": endpoint_values,
        "analytic_inputs_not_reproved": [
            "CJN Ursell monotonicity and RC12--RC14 positive response transport",
            "Ising even-moment Gaussian pairing comparison",
            "The corridor determinant theorem in corridor-response-reduction.md",
            "The common-record transfer inequalities in boundary-predictability-transfer.md",
            "The inherited rigorous enclosure of tanh(beta_c)",
        ],
    }
    args.output.write_text(json.dumps(report, indent=2)+"\n")
    print("PASS: exact four-spin corridor contraction and strict degree-"
          f"{len(coefficients)-1} interval certificate.")
    print("Certified gain lower on the entire critical enclosure: "
          f"{uniform_lower} (decimal display {float(uniform_lower):.12g})")
    print("Same-record q/s <= 16/169 < 1/10; conditional DG margins "
          "13/2160 (q/s<=1/10), 1/5120 (q/s<=1/9), and 1/128 "
          "(threshold 1/10, q/s<=1/3).")


if __name__ == "__main__":
    main()
