#!/usr/bin/env python3
"""New exact packet/rank certificate from saved PG child moments.

No Ising spin sum or earlier checker is rerun.  The physical matrix
implication and the safe-deflation lemma are proved in the companion
note; this script checks their new rational constants and packet data.
"""

from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import json


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {k: encode(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [encode(v) for v in value]
    return value


def determinant2(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def main():
    work = Path(__file__).parent
    source = work / "precision-gluing-certificate.json"
    raw = source.read_bytes()
    prior = json.loads(raw)
    assert prior["status"] == "PASS"
    inherited = prior["new_critical_lower_enclosure"]
    t0 = F(inherited["strict_transmission_lower"])
    full_face = F(inherited["full_face_lambda"])
    child_norm = full_face / 3
    negative_mass = 3 * t0 / (1 + t0) - 1 / child_norm
    assert t0 == F(2043, 10000)
    assert negative_mass > F(1, 100)

    # A rational product packet supported on twenty coarse blocks in
    # each coordinate, with one empty coarse block between packets.
    side = 20
    period = side + 1
    profile = [i * (period - i) for i in range(1, period)]
    extended = [0] + profile + [0]
    norm1 = sum(x * x for x in profile)
    energy1 = sum((extended[i + 1] - extended[i]) ** 2 for i in range(period))
    assert norm1 == 136136
    assert energy1 == 3080
    assert F(energy1, norm1) == F(10, period * period + 1)
    b_upper = F(1, 4) / (1 - F(1, 4) ** 2)
    dispersion_upper = F(3, 2) * b_upper * F(energy1, norm1)
    gamma = F(1, 100) - dispersion_upper
    assert b_upper == F(4, 15)
    assert dispersion_upper == F(2, 221)
    assert gamma == F(21, 22100) > 0

    p = F(729, 16354)
    covariance_floor = 2 * p * (1 - p)
    precision_upper = 1 / covariance_floor
    correction_upper = precision_upper + F(3, 5)

    # Abstract matrices: show why a soft-block lower correction alone
    # does not suffice, then illustrate the cross-block payment lemma.
    h = [[F(-1), F(0)], [F(0), F(1)]]
    bad_w = [[F(2), F(2)], [F(2), F(2)]]
    bad_p = [[h[i][j] + bad_w[i][j] for j in range(2)] for i in range(2)]
    assert determinant2(bad_w) == 0 and bad_w[0][0] > 0
    assert h[0][0] + bad_w[0][0] > 0
    assert determinant2(bad_p) == -1
    good_w = [[F(6), F(1)], [F(1), F(1)]]
    eta, theta, hard_upper, delta = F(1), F(1, 2), F(1), F(6)
    soft_lower = -1 + theta * eta * delta / (hard_upper + theta * eta)
    hard_lower = (1 - theta) * eta
    good_p = [[h[i][j] + good_w[i][j] for j in range(2)] for i in range(2)]
    difference = [[good_p[0][0] - soft_lower, good_p[0][1]],
                  [good_p[1][0], good_p[1][1] - hard_lower]]
    assert soft_lower == 1 and hard_lower == F(1, 2)
    assert determinant2(good_w) == 5
    assert difference[0][0] > 0 and determinant2(difference) == 5

    report = {
        "status": "PASS",
        "baseline": "72fac8dfd3ce22046613bbb7708529c565556f4f",
        "input": {
            "path": source.name,
            "sha256": sha256(raw).hexdigest(),
            "note": "Saved eight-spin data only; no earlier checker or spin sum rerun.",
            "t0": t0,
            "full_face_lambda": full_face,
            "physical_child_norm": child_norm,
        },
        "uniform_basic_precision_mass": {
            "negative_mass_at_t0": negative_mass,
            "negative_mass_decimal": float(negative_mass),
            "uniform_negative_mass_lower": F(1, 100),
            "interval": [t0, F(1, 4)],
            "scope": "Basic repeated-mark NG16 precision built from two-cube children, not the loop-improved PG matrix.",
        },
        "packet": {
            "coarse_support_side": side,
            "coarse_packing_period": period,
            "one_dimensional_integer_profile": profile,
            "one_dimensional_squared_norm": norm1,
            "one_dimensional_dirichlet_energy": energy1,
            "physical_packet_squared_norm": 8 * norm1**3,
            "cut_offdiagonal_coefficient_upper": b_upper,
            "dispersion_upper": dispersion_upper,
            "strict_negative_rayleigh_margin": gamma,
            "rank_lower_for_physical_side_2N": "floor(N/21)^3",
            "asymptotic_rank_density_per_physical_site": F(1, 8 * period**3),
            "asymptotic_trace_lower_per_physical_site": gamma / (8 * period**3),
            "example_N": 42,
            "example_physical_side": 84,
            "example_disjoint_negative_packets": 8,
            "example_trace_correction_lower": 8 * gamma,
        },
        "finite_energy_upper_budget": {
            "one_spin_conditional_probability_floor": p,
            "full_covariance_loewner_floor": covariance_floor,
            "full_precision_loewner_upper": precision_upper,
            "positive_correction_loewner_upper": correction_upper,
            "positive_correction_upper_decimal": float(correction_upper),
        },
        "abstract_cross_block_examples": {
            "qualification": "Linear-algebra examples, not Ising covariance data.",
            "H": h,
            "unsafe_W": bad_w,
            "unsafe_soft_block_after_correction": h[0][0] + bad_w[0][0],
            "unsafe_full_determinant": determinant2(bad_p),
            "safe_W": good_w,
            "eta": eta,
            "theta": theta,
            "hard_correction_upper": hard_upper,
            "soft_correction_lower": delta,
            "certified_precision_diagonal_lower": [soft_lower, hard_lower],
            "remainder_determinant": determinant2(difference),
        },
        "limitations": [
            "The missing correction W includes both better edge correlations and the pinned covariance remainder; the rank lower bound is not a separate lower bound on Omega.",
            "No upper bound on the number of unstable modes for larger exact child blocks is proved.",
            "The safe-deflation interface requires a same-law correction lower bound on its whole retained subspace; no growing-scale such bound is supplied.",
        ],
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(encode(report), indent=2) + "\n")
    print(json.dumps({
        "status": "PASS",
        "negative_mass_at_t0": float(negative_mass),
        "packet_margin": str(gamma),
        "rank_lower": "floor(N/21)^3",
        "correction_upper": float(correction_upper),
        "report": str(destination),
    }, indent=2))


if __name__ == "__main__":
    main()
