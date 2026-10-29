#!/usr/bin/env python3
"""Exact finite arithmetic for collar-moment-stability.md, CM13 and CM23--26.

Run with uv run --offline --no-project python work/collar-moment-certificate.py.
The Ising inequalities and the physical collar/Binder premises are not tested.
"""

from fractions import Fraction
from math import comb
from pathlib import Path
import json


def rational(value):
    value = Fraction(value)
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def envelope_identity(degree):
    """Clear 2a in CM13; monomial keys are (power of a, power of |y|)."""
    lhs = {
        (2, degree - 2): degree,
        (1, degree - 1): -2 * degree,
        (0, degree): degree,
    }
    rhs = {}
    for a_power, y_power, coefficient in [(2, 0, 1), (1, 1, -2), (0, 2, 1)]:
        key = (a_power, y_power + degree - 2)
        rhs[key] = rhs.get(key, 0) + degree * coefficient
    assert lhs == rhs
    return {"degree": degree, "cleared_square_identity": True}


def signed_interpolation(degree):
    coefficients = [(-1) ** j * comb(degree + 1, j + 1) for j in range(degree + 1)]
    for ell in range(degree + 1):
        assert sum(c * j**ell for j, c in enumerate(coefficients)) == (-1) ** ell
    assert sum(abs(c) for c in coefficients) == 2 ** (degree + 1) - 1
    return {"degree": degree, "coefficients": coefficients, "coefficient_identity": True}


def certify():
    u = Fraction(1, 1600)
    z = u * (1 + u * u) ** 2
    epsilon_a, epsilon_b = 8 * z, 14 * z
    denominator_floor = 1 - epsilon_a
    assert Fraction(7, 4) ** 2 > 3
    assert denominator_floor > 0
    acceptance_margin = 1 - 1528 * z
    assert acceptance_margin > 0
    error = (3 * epsilon_a + epsilon_b) / denominator_floor
    floor = Fraction(1, 8) - error
    assert error < Fraction(1, 40)
    assert floor > Fraction(1, 10)
    assert z == Fraction(6553605120001, 10485760000000000)
    assert acceptance_margin == Fraction(58981422079809, 1310720000000000)
    assert floor == Fraction(1055129400319961, 10433331159039992)
    return {
        "status": "PASS",
        "scope": "Exact acceptance constants and polynomial identities only",
        "u_upper": rational(u),
        "standardized_mean_squared_upper": rational(u * u),
        "z_upper": rational(z),
        "epsilon_A_upper": rational(epsilon_a),
        "epsilon_B_upper": rational(epsilon_b),
        "denominator_floor": rational(denominator_floor),
        "acceptance_margin": rational(acceptance_margin),
        "binder_error_upper": rational(error),
        "binder_floor_from_free_one_eighth": rational(floor),
        "binder_floor_margin_over_one_tenth": rational(floor - Fraction(1, 10)),
        "binder_diameter_upper": rational(
            (3 * epsilon_a + epsilon_b) / denominator_floor**2
        ),
        "envelope_identities": [envelope_identity(p) for p in range(2, 9, 2)],
        "signed_interpolation": [signed_interpolation(p) for p in range(1, 9)],
        "assumptions_not_checked": [
            "Complete mixed-DLR equations and conditional-product representation",
            "DSS arbitrary-field covariance comparison",
            "Random-current Gaussian pairing and monotone coupling",
            "m_plus(X)^2 <= Var_free(X)/1600^2 for the chosen graph and source",
            "Finite-free Binder >= 1/8 on a certified parameter interval",
            "Any growing critical-source bound or conformal-limit assertion",
        ],
    }


if __name__ == "__main__":
    report = certify()
    destination = Path(__file__).with_name("collar-moment-certificate.json")
    destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": report["status"], "report": str(destination)}, indent=2))
