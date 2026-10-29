"""Exact finite constants for replica-collar-width.md, CW13--CW19.

This script checks rational arithmetic only. It does not prove DSS,
mixed-DLR disintegration, or a critical three-dimensional collar bound.
Run with: uv run --offline --no-project python work/replica-collar-certificate.py
"""

from fractions import Fraction
import json
from pathlib import Path


def record(value):
    return {"numerator": value.numerator, "denominator": value.denominator}


def main():
    u = Fraction(1, 2**20)
    q = Fraction(8)
    threshold = u + q
    # e > 2 implies exp(-32) < 2**(-32); q*q/2 = 32.
    assert q * q / 2 == 32
    exponential_upper = Fraction(1, 2**32)
    coupling = 8 * u * threshold**3
    tail = (
        8
        * (threshold**4 + 4 * (1 + u / q) ** 3 * (q * q + 2))
        * exponential_upper
    )
    epsilon = coupling + tail
    expected = Fraction(
        2540573026199774289772214239233,
        649037107316853453566312041152512,
    )
    assert epsilon == expected
    assert epsilon < Fraction(1, 250)
    ratio_error = 4 * epsilon / (1 - epsilon)
    ratio_diameter = 4 * epsilon / (1 - epsilon) ** 2
    assert ratio_error < Fraction(4, 249)
    assert ratio_diameter < Fraction(1000, 62001)
    assert Fraction(1000, 62001) < Fraction(1, 60)
    lower = Fraction(1, 8) - Fraction(4, 249)
    assert lower == Fraction(217, 1992)
    assert lower > Fraction(1, 10)
    report = {
        "status": "PASS",
        "scope": "Exact rational acceptance constants CW13--CW19 only",
        "assumptions_not_checked": [
            "Full mixed-DLR equations and conditional-product representation",
            "Ding--Song--Sun covariance inequality and monotone coupling",
            "m_plus(X)^2 <= 2^(-40) Var_free(X) for the chosen finite graph",
            "Finite-free Binder >= 1/8 on a certified parameter interval",
            "Any uniform critical-scale estimate or conformal-limit assertion",
        ],
        "u_upper": record(u),
        "q": record(q),
        "exponential_upper": record(exponential_upper),
        "coupling_contribution": record(coupling),
        "tail_contribution": record(tail),
        "epsilon_upper": record(epsilon),
        "epsilon_target": record(Fraction(1, 250)),
        "epsilon_margin": record(Fraction(1, 250) - epsilon),
        "binder_error_upper": record(ratio_error),
        "binder_diameter_upper": record(ratio_diameter),
        "binder_floor_from_free_1_8": record(lower),
        "binder_floor_margin_over_1_10": record(lower - Fraction(1, 10)),
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"status": "PASS", "report": destination.name}))


if __name__ == "__main__":
    main()
