#!/usr/bin/env python3
"""New exact ambient-damping constants and covariance-determinant certificate.

Reads the saved PG cube moments and disagreement counts.  It does not
enumerate spin states, rerun an earlier checker, or assume a growing-scale
spectral estimate.  General ambient transfer is proved in the companion
note under the inherited fixed-pair PSD input.
"""

from fractions import Fraction as F
from hashlib import sha256
from math import log
from pathlib import Path
import json


def encode(x):
    if isinstance(x, F):
        return str(x)
    if isinstance(x, dict):
        return {k: encode(v) for k, v in x.items()}
    if isinstance(x, (tuple, list)):
        return [encode(v) for v in x]
    return x


def determinant(a):
    a = [list(map(F, row)) for row in a]
    answer = F(1)
    for k in range(len(a)):
        pivot = next((i for i in range(k, len(a)) if a[i][k]), None)
        if pivot is None:
            return F(0)
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            answer = -answer
        p = a[k][k]
        answer *= p
        for i in range(k + 1, len(a)):
            f = a[i][k] / p
            for j in range(k + 1, len(a)):
                a[i][j] -= f * a[k][j]
    return answer


def main():
    work = Path(__file__).parent
    saved = work / "precision-gluing-certificate.json"
    raw = saved.read_bytes()
    inherited = json.loads(raw)
    assert inherited["status"] == "PASS"
    t0 = F(inherited["new_critical_lower_enclosure"]["strict_transmission_lower"])
    t1 = F(1, 4)
    assert t0 == F(2043, 10000)

    # The single-site variance and the minimum regression coefficient
    # of one physical path edge, after arbitrary bounded external signs.
    p = F(729, 16354)
    variance = 4 * p * (1 - p)
    cosh_10_beta_upper = (F(5, 3) ** 5 + F(3, 5) ** 5) / 2
    rho = 2 * t0 / ((1 - t0**2) * cosh_10_beta_upper + 1 + t0**2)
    plaquette_floor = 2 * variance**2 * rho**3
    assert 0 < rho < 1
    assert plaquette_floor > F(1, 100000)
    assert t0 / (1 + t0) > F(1, 6)

    # A new invariant formed from already-saved eight-spin data.
    # All eigenvalues are the four Hamming-character sectors of the cube.
    g = [F(x) for x in inherited["new_critical_lower_enclosure"]
         ["child_two_point_by_distance"]]
    assert g[0] == 1
    eigenvalues = [
        1 + 3*g[1] + 3*g[2] + g[3],
        1 + g[1] - g[2] - g[3],
        1 - g[1] - g[2] + g[3],
        1 - 3*g[1] + 3*g[2] - g[3],
    ]
    assert all(x > 0 for x in eigenvalues)
    determinant_cube = (eigenvalues[0] * eigenvalues[1]**3
                        * eigenvalues[2]**3 * eigenvalues[3])
    q = (1 - t0) / (1 + t0)
    counts = inherited["enumeration"]["counts_by_disagreements"]["partition"]
    assert inherited["enumeration"]["spins"] == 8
    assert inherited["enumeration"]["bonds"] == 12
    partition_normalized = sum(F(c) * q**k for k, c in enumerate(counts)) / (256*q**6)
    determinant_partition_ratio = determinant_cube * partition_normalized**2
    logarithm_lower = 2 * (1 - determinant_partition_ratio) / (1 + determinant_partition_ratio)
    assert 0 < determinant_partition_ratio < F(39, 41)
    assert logarithm_lower > F(1, 20)

    # Exact determinant checks on the analytic cycle covariance formula.
    # These are new matrix calculations, not Ising state enumerations.
    cycle_records = []
    for m in (4, 6, 8):
        for t in (t0, F(9, 40), t1):
            covariance = [
                [(t**((i-j) % m) + t**(m-((i-j) % m))) / (1+t**m)
                 for j in range(m)]
                for i in range(m)
            ]
            det = determinant(covariance)
            formula = (1-t*t)**m * (1-t**m)**(m-2) / (1+t**m)**m
            ratio = det * (1+t**m)**2 / (1-t*t)**m
            assert det == formula > 0
            assert ratio == ((1-t**m)/(1+t**m))**(m-2)
            assert 0 < ratio < 1
            cycle_records.append({
                "length": m, "t": t, "determinant": det,
                "determinant_times_normalized_partition_squared": ratio,
                "identity": "Psi = 2*(m-2)*atanh(t^m)",
            })

    report = {
        "status": "PASS",
        "baseline": "e476d31912218c7b6f626411a95fdb46ad755a39",
        "scope": "New ambient normalized-damping invariant; no spin enumeration or prior checker rerun.",
        "input": {"path": saved.name, "sha256": sha256(raw).hexdigest()},
        "plaquette_derivative": {
            "coupling_transmission_interval": [t0, t1],
            "single_site_probability_floor": p,
            "path_initial_variance_floor": variance,
            "cosh_10_beta_upper": cosh_10_beta_upper,
            "path_edge_regression_floor": rho,
            "path_edge_regression_floor_decimal_for_orientation": float(rho),
            "actual_R_xx_floor": plaquette_floor,
            "actual_R_xx_floor_decimal_for_orientation": float(plaquette_floor),
            "simple_R_xx_and_trace_PR_floor": F(1, 100000),
            "full_original_edge_increment_simple_Psi_gain": F(1, 600000),
            "requirements": "Three alternate plaquette edges >= beta_lower; every actual edge <= beta_upper; degree <= 6.",
        },
        "cube_primitive": {
            "t": t0,
            "two_point_by_distance": g,
            "covariance_eigenvalues": eigenvalues,
            "multiplicities": [1, 3, 3, 1],
            "covariance_determinant": determinant_cube,
            "q_equals_exp_minus_2_beta": q,
            "normalized_partition": partition_normalized,
            "determinant_times_normalized_partition_squared": determinant_partition_ratio,
            "strict_ratio_upper": F(39, 41),
            "rational_lower_for_minus_log_ratio": logarithm_lower,
            "strict_Psi_lower": F(1, 20),
            "Psi_decimal_for_orientation": -log(float(determinant_partition_ratio)),
            "ambient_box_statement": "Psi_H > floor(L/2)^3/20 for every side-L cube, L>=2, with all cube bonds at least beta_lower, and arbitrary finite ferromagnetic ambient additions.",
        },
        "cycle_determinant_checks": cycle_records,
        "limitations": [
            "General monotonicity and ambient transfer use the explicitly inherited fixed-pair PSD theorem.",
            "The theorem controls integrated covariance-normalized trace damping, not an embedded Loewner floor for R or a fixed physical-coordinate trace floor for PRP.",
            "The scalar volume-order payment does not identify soft modes or control boundary overlap.",
            "No all-scale Binder bound or conformal-limit assertion follows.",
        ],
    }
    destination = work / "ambient-pinned-certificate.json"
    destination.write_text(json.dumps(encode(report), indent=2) + "\n")
    print(json.dumps({
        "status": "PASS", "report": str(destination),
        "plaquette_R_xx_floor": float(plaquette_floor),
        "cube_Psi": -log(float(determinant_partition_ratio)),
        "exact_cycle_determinants": len(cycle_records),
    }))


if __name__ == "__main__":
    main()
