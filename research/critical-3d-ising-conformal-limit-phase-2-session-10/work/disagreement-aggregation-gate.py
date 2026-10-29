#!/usr/bin/env python3
"""Exact homogeneous 32-spin joint-source transfer and interval certificates.

The transfer uses nonnegative plus-count moments packed in base 2**64.
No coefficient can reach that base: every degree-four numerator is bounded
by 2**32 * 16**4 = 2**48.  Signed magnetizations are recovered only after
decoding.  The parameter q is exp(-2 beta), not the overlap spin.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction as F
from math import comb, lcm
from pathlib import Path
from time import perf_counter


NX, NY, NZ = 4, 4, 2
PLANE = NY * NZ
STATES = 1 << PLANE
HALF = NX * PLANE // 2
EDGE_COUNT = (NX - 1) * NY * NZ + NX * (NY - 1) * NZ + NX * NY * (NZ - 1)
BITS = 64
MASK = (1 << BITS) - 1
KEYS = [(a, total - a) for total in range(5) for a in range(total + 1)]
INDEX = {key: i for i, key in enumerate(KEYS)}


def plane_edges():
    result = []
    for y in range(NY):
        for z in range(NZ):
            i = y * NZ + z
            if y + 1 < NY:
                result.append((i, (y + 1) * NZ + z))
            if z + 1 < NZ:
                result.append((i, i + 1))
    return result


def decode(packed):
    result = []
    for _ in range(EDGE_COUNT + 1):
        result.append(packed & MASK)
        packed >>= BITS
    assert packed == 0, "Unexpected polynomial degree"
    return result


def homogeneous_eval(poly, numerator, denominator):
    result, denominator_power = 0, 1
    for coefficient in reversed(poly):
        result = result * numerator + coefficient * denominator_power
        denominator_power *= denominator
    return result


def moment_values(raw, t):
    q = (1 - t) / (1 + t)
    z = homogeneous_eval(raw["0,0"], q.numerator, q.denominator)
    moments = {
        key: F(homogeneous_eval(poly, q.numerator, q.denominator), z)
        for key, poly in raw.items()
    }
    v, c, m4, m31, m22 = (
        moments[key] for key in ("2,0", "1,1", "4,0", "3,1", "2,2")
    )
    d, e, f = 3 * v * v - m4, 3 * v * c - m31, v * v + 2 * c * c - m22
    total_v, total_d = 2 * (v + c), 2 * d + 8 * e + 6 * f
    b = F(1, 5)
    child = d - b * v * v
    target = d + 14 * f - b * (3 * v * v + 8 * v * c + 4 * c * c)
    t_gate = 14 * f - b * (2 * v * v + 8 * v * c + 4 * c * c)
    j = 2 * (d - f)
    return {
        "t": t, "q": q, "v": v, "c": c, "d": d, "e": e, "f": f,
        "total_variance": total_v, "total_defect": total_d,
        "child_binder": d / (v * v), "parent_binder": total_d / (total_v * total_v),
        "child_slack_b_1_5": child, "G_b_1_5_lambda_1": target,
        "T_b_1_5": t_gate, "J": j, "e_minus_f": e - f,
    }


def encoded(value):
    value = F(value)
    return {"fraction": str(value), "decimal": float(value)}


def polynomial_sum(*terms):
    degree = max(len(poly) for _, poly in terms)
    result = [0] * degree
    for multiplier, poly in terms:
        for i, coefficient in enumerate(poly):
            result[i] += multiplier * coefficient
    return result


def polynomial_product(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return result


def bernstein_certificate(poly, lower, upper):
    """Integer homogeneous Bernstein coefficients on a rational interval.

    For q=(A+B z)/(Q(1+z)), the returned vector contains the coefficients
    of Q**degree * (1+z)**degree * poly(q).  Positivity therefore proves
    positivity throughout the closed interval, including both endpoints.
    """
    degree = len(poly) - 1
    denominator = lcm(lower.denominator, upper.denominator)
    a = lower.numerator * (denominator // lower.denominator)
    z = upper.numerator * (denominator // upper.denominator)
    ap = [a**i for i in range(degree + 1)]
    qp = [denominator**i for i in range(degree + 1)]
    gap = z - a
    power_coefficients = [
        gap**i * sum(poly[j] * comb(j, i) * ap[j - i] * qp[degree - j] for j in range(i, degree + 1))
        for i in range(degree + 1)
    ]
    homogeneous = [
        sum(power_coefficients[i] * comb(degree - i, k - i) for i in range(k + 1))
        for k in range(degree + 1)
    ]
    negative = [k for k, value in enumerate(homogeneous) if value < 0]
    zero = [k for k, value in enumerate(homogeneous) if value == 0]
    normalized = [F(value, comb(degree, k) * qp[degree]) for k, value in enumerate(homogeneous)]
    minimum = min(normalized)
    # Endpoint identities are a new certificate-transform check, not a rerun
    # of the transfer or an older result.
    assert homogeneous[0] == homogeneous_eval(poly, a, denominator)
    assert homogeneous[-1] == homogeneous_eval(poly, z, denominator)
    digest = hashlib.sha256(",".join(map(str, homogeneous)).encode()).hexdigest()
    return {
        "degree": degree, "interval_q": [str(lower), str(upper)],
        "positive_coefficients": sum(value > 0 for value in homogeneous),
        "zero_indices": zero, "negative_indices": negative,
        "minimum_normalized_coefficient": encoded(minimum),
        "coefficient_vector_sha256": digest,
        "integer_homogeneous_coefficients": [str(value) for value in homogeneous],
    }


def certify_interval(report):
    start = perf_counter()
    raw = report["raw_moment_polynomials_in_q"]
    z, v, c, m4, m31, m22 = (raw[key] for key in ("0,0", "2,0", "1,1", "4,0", "3,1", "2,2"))
    vv, vc, cc = polynomial_product(v, v), polynomial_product(v, c), polynomial_product(c, c)
    m4z, m31z, m22z = (polynomial_product(poly, z) for poly in (m4, m31, m22))
    child = polynomial_sum((14, vv), (-5, m4z))
    a_plus_p = polynomial_sum((14, vv), (14, vc), (-5, m4z), (-5, m31z))
    residual = polynomial_sum((3, vc), (-1, vv), (-2, cc), (1, m22z), (-1, m31z))
    gate = polynomial_sum((82, vv), (-8, vc), (136, cc), (-5, m4z), (-70, m22z))
    buffer = polynomial_sum((1, gate), (-1, vv), (-2, vc), (-1, cc))
    parent = polynomial_sum((56, vv), (112, vc), (56, cc), (-10, m4z), (-40, m31z), (-30, m22z))
    assert parent == polynomial_sum((1, child), (1, gate), (40, residual))
    lower, upper = F(3, 5), F(399, 601)
    goals = {
        "child_Binder_above_1_5": (child, 5, "d-v^2/5"),
        "mixed_gate_G_1_5_1_above_VS2_over_20": (buffer, 5, "G_{1/5,1}-V_S^2/20"),
        "positive_source_path_a_plus_p": (a_plus_p, 5, "d+e-(v^2+vc)/5"),
        "quantitative_e_minus_f": (residual, 1, "e-f"),
    }
    certificates = {}
    z_upper = F(homogeneous_eval(z, upper.numerator, upper.denominator), upper.denominator**EDGE_COUNT)
    all_positive = True
    for name, (poly, scale, expression) in goals.items():
        certificate = bernstein_certificate(poly, lower, upper)
        minimum = F(certificate["minimum_normalized_coefficient"]["fraction"])
        certificate["physical_expression"] = expression
        certificate["numerator_scale"] = scale
        certificate["physical_uniform_lower_bound"] = encoded(minimum / (scale * z_upper**2))
        certificate["numerator_coefficients"] = poly
        certificates[name] = certificate
        all_positive = all_positive and minimum > 0
    report["status"] = "PASS" if all_positive else "INTERVAL_CERTIFICATE_INCOMPLETE"
    report["interval_certificates"] = certificates
    buffer_minimum = F(certificates["mixed_gate_G_1_5_1_above_VS2_over_20"]["minimum_normalized_coefficient"]["fraction"])
    report["strict_normalized_gate_buffer"] = "1/20" if buffer_minimum > 0 else None
    report["exact_polynomial_slack_identity"] = "5 Z^2 A_parent = 5 Z^2 A_child + 5 Z^2 G_{1/5,1} + 40 Z^2 (e-f)"
    report["positive_source_cone_conclusion"] = "Every nonzero aX+bY with a,b>=0 has Binder ratio >1/5 on the entire certified t interval." if all_positive else None
    report["certify_seconds"] = perf_counter() - start
    return report


def compile_polynomials():
    start = perf_counter()
    edges = plane_edges()
    assert len(edges) == 10 and EDGE_COUNT == 64
    assert (1 << (NX * PLANE)) * HALF**4 < (1 << BITS)
    plus = [state.bit_count() for state in range(STATES)]
    cut = [sum(((state >> i) ^ (state >> j)) & 1 for i, j in edges) for state in range(STATES)]
    data = []
    for state in range(STATES):
        p = plus[state]
        shift = BITS * cut[state]
        data.append([(p**a if b == 0 else 0) << shift for a, b in KEYS])

    for layer in range(1, NX):
        # Tensor-product transfer: each normal bond has kernel [[1,q],[q,1]].
        for bit in range(PLANE):
            stride = 1 << bit
            for block in range(0, STATES, 2 * stride):
                for offset in range(stride):
                    low, high = block + offset, block + offset + stride
                    a, z = data[low], data[high]
                    data[low] = [x + (y << BITS) for x, y in zip(a, z)]
                    data[high] = [y + (x << BITS) for x, y in zip(a, z)]
        new_data = []
        for state in range(STATES):
            previous, p = data[state], plus[state]
            updated = []
            for a, b in KEYS:
                if layer < NX // 2:
                    value = sum(comb(a, k) * p**(a - k) * previous[INDEX[k, b]] for k in range(a + 1))
                else:
                    value = sum(comb(b, k) * p**(b - k) * previous[INDEX[a, k]] for k in range(b + 1))
                updated.append(value << (BITS * cut[state]))
            new_data.append(updated)
        data = new_data

    plus_polys = {
        key: decode(sum(row[index] for row in data))
        for index, key in enumerate(KEYS)
    }
    raw = {}
    for a, b in KEYS:
        coefficients = [0] * (EDGE_COUNT + 1)
        for i in range(a + 1):
            for j in range(b + 1):
                factor = comb(a, i) * comb(b, j) * 2**(i + j) * (-HALF)**(a + b - i - j)
                coefficients = [x + factor * y for x, y in zip(coefficients, plus_polys[i, j])]
        raw[f"{a},{b}"] = coefficients

    checks = []
    assert raw["0,0"][0] == 2 and sum(raw["0,0"]) == 1 << (NX * PLANE)
    checks.append("Connected-graph q=0 ground states and q=1 independent-spin partition")
    assert raw["0,0"] == list(reversed(raw["0,0"]))
    checks.append("Bipartite partition polynomial reversal")
    for a, b in KEYS:
        if (a + b) % 2:
            assert not any(raw[f"{a},{b}"])
        assert raw[f"{a},{b}"] == raw[f"{b},{a}"]
    checks.append("Global spin flip and source-reflection identities coefficientwise")
    independent = {"2,0": HALF, "1,1": 0, "4,0": 3 * HALF**2 - 2 * HALF, "3,1": 0, "2,2": HALF**2}
    for key, value in independent.items():
        assert sum(raw[key]) == value * (1 << (NX * PLANE))
        a, b = map(int, key.split(","))
        assert raw[key][0] == 2 * HALF**(a + b)
    checks.append("Independent and aligned raw joint moment values")

    endpoints = {}
    for label, t in (("critical_lower_t", F(101, 500)), ("critical_upper_t", F(1, 4))):
        values = moment_values(raw, t)
        endpoints[label] = {key: encoded(value) for key, value in values.items()}
    return {
        "status": "COMPILED",
        "scope": "Homogeneous free 4x4x2 graph; common-law 16+16 reflected sources. No infinite-volume gate is inferred.",
        "geometry": {
            "shape": [NX, NY, NZ], "vertices": NX * PLANE, "edges": EDGE_COUNT,
            "source_size_each": HALF, "plane_vertices": PLANE,
            "plane_edges": edges, "transfer_layers": NX,
        },
        "packing": {"bits": BITS, "coefficient_upper_bound": (1 << (NX * PLANE)) * HALF**4, "strict_base_lower_bound": 1 << BITS},
        "raw_moment_polynomials_in_q": raw,
        "new_transfer_checks": checks,
        "endpoint_values": endpoints,
        "compile_seconds": perf_counter() - start,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    parser.add_argument("--certify-from", type=Path, help="Use the saved new polynomial transfer, without rerunning it")
    parser.add_argument("--compile-only", action="store_true", help="Compile and save the transfer before interval work")
    args = parser.parse_args()
    if args.certify_from:
        report = json.loads(args.certify_from.read_text())
    else:
        report = compile_polynomials()
    if not args.compile_only:
        report = certify_interval(report)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(f"{report['status']}: transfer {report['compile_seconds']:.3f}s; new interval certification {report.get('certify_seconds', 0):.3f}s")
    for label, values in report["endpoint_values"].items():
        print(label, {key: value["decimal"] for key, value in values.items() if key not in ("q",)})
    for name, certificate in report.get("interval_certificates", {}).items():
        print(name, {
            "positive_coefficients": certificate["positive_coefficients"],
            "zero_indices": certificate["zero_indices"],
            "negative_indices": certificate["negative_indices"],
            "uniform_lower_bound_approx": certificate["physical_uniform_lower_bound"]["decimal"],
        })


if __name__ == "__main__":
    main()
