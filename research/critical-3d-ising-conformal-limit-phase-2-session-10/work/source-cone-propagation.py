#!/usr/bin/env python3
"""Exact new algebra and connected-prism bounds for source-cone-propagation.md.

Standard-library rational arithmetic only.  This does not enumerate a partition
function, invoke an older checker, or certify the inherited Ising theorems.
The 40-site witness is certified by a uniform exponential-tilt remainder bound.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from pathlib import Path


class Poly:
    """Small exact multivariate polynomial, solely for the displayed identities."""

    def __init__(self, terms=None):
        self.terms = {m: F(a) for m, a in (terms or {}).items() if a}

    @staticmethod
    def coerce(value):
        return value if isinstance(value, Poly) else Poly({(): F(value)})

    @staticmethod
    def variable(name):
        return Poly({((name, 1),): F(1)})

    def __add__(self, other):
        out = dict(self.terms)
        for monomial, coefficient in self.coerce(other).terms.items():
            out[monomial] = out.get(monomial, F(0)) + coefficient
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({m: -a for m, a in self.terms.items()})

    def __sub__(self, other):
        return self + (-self.coerce(other))

    def __rsub__(self, other):
        return self.coerce(other) - self

    def __mul__(self, other):
        out = {}
        for m, a in self.terms.items():
            for n, z in self.coerce(other).terms.items():
                powers = dict(m)
                for name, power in n:
                    powers[name] = powers.get(name, 0) + power
                monomial = tuple(sorted(powers.items()))
                out[monomial] = out.get(monomial, F(0)) + a * z
        return Poly(out)

    __rmul__ = __mul__

    def __pow__(self, power):
        if not isinstance(power, int) or power < 0:
            raise ValueError("Only nonnegative integer powers are used")
        result = Poly.coerce(1)
        for _ in range(power):
            result = result * self
        return result


IDENTITIES = []
INEQUALITIES = []


def identity(name, lhs, rhs):
    difference = Poly.coerce(lhs) - rhs
    if difference.terms:
        raise AssertionError(f"{name}: nonzero polynomial {difference.terms}")
    IDENTITIES.append(name)


def positive(name, value):
    value = F(value)
    if value <= 0:
        raise AssertionError(f"{name}: {value} is not positive")
    INEQUALITIES.append({"name": name, "positive_fraction": str(value)})
    return value


def exact(value):
    value = F(value)
    return {"fraction": str(value), "decimal": float(value)}


def certify():
    v, c, m4, m31, m22, b, t, v0, c0, dv, dc, lam = (
        Poly.variable(name)
        for name in ("v", "c", "m4", "m31", "m22", "b", "t", "v0", "c0", "dv", "dc", "lambda")
    )
    d = 3 * v**2 - m4
    e = 3 * v * c - m31
    f = v**2 + 2 * c**2 - m22
    u = 2 * (v - c)
    s = 2 * (v + c)
    m_us = 2 * m4 - 2 * m22
    d_sum = 3 * s**2 - (2 * m4 + 8 * m31 + 6 * m22)
    kappa_u = 2 * m4 - 8 * m31 + 6 * m22 - 3 * u**2
    j = u * s - m_us
    q = d - 2 * e + f
    r = 2 * (e - f)
    loss = 16 * d - d_sum
    a = d - b * v**2

    identity("SC2: reflection-symmetric sum defect", d_sum, 2 * d + 8 * e + 6 * f)
    identity("SC9: square-anticorrelation curvature", j, 2 * (d - f))
    identity("SC10: curvature decomposition", j, 2 * (q + r))
    identity("SC10: signed contrast cumulant", kappa_u, 2 * (r - q))
    identity("SC11: exact physical averaging loss", loss, 6 * j - kappa_u)
    identity("SC11: positive loss decomposition", loss, 14 * q + 10 * r)
    identity("SC13: child slack and contrast budget", d_sum - b * s**2, 16 * a + b * u * (u + 2 * s) - loss)

    t_gate = 14 * f - b * (2 * v**2 + 8 * v * c + 4 * c**2)
    h_gate = 8 * e + 6 * f - b * (2 * v**2 + 8 * v * c + 4 * c**2)
    r_gate = 2 * a + t_gate
    identity("SC16: mixed 2+2 sufficient gate residual", h_gate - t_gate, 8 * (e - f))
    identity("SC16: mixed 2+2 raw-moment gate", t_gate, (14 - 2 * b) * v**2 - 8 * b * v * c + (28 - 4 * b) * c**2 - 14 * m22)
    identity("SC17: direct gate equals upper curvature-loss test", r_gate, 16 * a + b * u * (u + 2 * s) - 7 * j)
    identity("SC17: direct gate raw moments", r_gate, (20 - 4 * b) * v**2 - 8 * b * v * c + (28 - 4 * b) * c**2 - 2 * m4 - 14 * m22)

    aa = 20 - 4 * b - lam * (3 - b)
    cc = 28 - 4 * b
    gate_lambda = (2 - lam) * d + 14 * f - b * ((4 - lam) * v**2 + 8 * v * c + 4 * c**2)
    raw_lambda = aa * v**2 - 8 * b * v * c + cc * c**2 + (lam - 2) * m4 - 14 * m22
    identity("SC18: general nonnegative-slack multiplier gate", gate_lambda, raw_lambda)
    identity("SC19: tangent matrix is base matrix plus PSD diagonal", aa - (14 - 2 * b), (2 - lam) * (3 - b))
    identity("SC19: determinant certificate on 0<=b<=2", (14 - 2 * b) * (28 - 4 * b) - 16 * b**2, 136 + 8 * (2 - b) * (b + 16))
    quadratic_at_cell = aa * (v0 + dv)**2 - 8 * b * (v0 + dv) * (c0 + dc) + cc * (c0 + dc)**2
    tangent_at_cell = (2 * aa * v0 - 8 * b * c0) * (v0 + dv) + (2 * cc * c0 - 8 * b * v0) * (c0 + dc) - (aa * v0**2 - 8 * b * v0 * c0 + cc * c0**2)
    identity("SC20: exact affine-tangent remainder", quadratic_at_cell - tangent_at_cell, aa * dv**2 - 8 * b * dv * dc + cc * dc**2)
    identity("SC21: equal-halfwidth cell loss coefficient", aa + 8 * b + cc, 48 - lam * (3 - b))

    n = 20
    edges = (4 - 1) * 5 + 4 * (5 - 1)
    h_bound = 2 * edges
    budget = 10**12
    pair_v = Poly.coerce(n)
    pair_c = n * t
    pair_d = Poly.coerce(2 * n)
    pair_e = 2 * n * t
    pair_f = 2 * n * t**2
    pair_b = F(2, n)
    pair_sum_d = 2 * pair_d + 8 * pair_e + 6 * pair_f
    pair_sum_v = 2 * (pair_v + pair_c)
    pair_j = 2 * (pair_d - pair_f)
    pair_loss = 16 * pair_d - pair_sum_d
    identity("SC24: pair law lies on determinant-zero cone boundary", pair_e**2, pair_d * pair_f)
    identity("SC24: pair child at fixed threshold", pair_d - pair_b * pair_v**2, 0)
    identity("SC24: exact negative matched-pair parent slack", pair_sum_d - pair_b * pair_sum_v**2, -4 * n * (1 - t**2))
    identity("SC12/SC24: sharp loss ratio limits 7 and 5", pair_loss * (1 + t), pair_j * (7 + 3 * t))
    identity("SC7: squared-covariance retention misses invariant threshold", 4 * (1 + t)**2 - (2 + 8 * t + 6 * t**2), 2 * (1 - t**2))

    child_v_derivative = 2 * edges * (1 + t**2)
    child_m4_derivative = edges * (12 * n - 16) * (1 + t**2)
    child_d_derivative = 6 * n * child_v_derivative - child_m4_derivative
    child_a_derivative = child_d_derivative - 2 * pair_b * n * child_v_derivative
    identity("SC27: independent-pair variance/fourth derivative", child_d_derivative, 16 * edges * (1 + t**2))
    identity("SC27: strictly improving child threshold derivative", child_a_derivative, 8 * edges * (1 + t**2))

    child_second_bound = 66 * n**4 * h_bound**2
    parent_first_bound = 224 * n**4 * h_bound
    child_bracket = positive("SC29: uniform positive child bracket", 8 * edges - F(child_second_bound, 2 * budget))
    parent_bracket = positive("SC29: uniform negative-parent coefficient", 4 * n - F(parent_first_bound, budget))
    positive("SC26: rational in-plane transmission is below 1/2", F(1, 2) - F(1, 2 * budget))

    sample_t = F(1, 5)
    delta = 1 - sample_t**2
    sample_q = sample_t**2 * delta**2 / (2 * budget)
    sample_child_lower = positive("SC30: connected sample child slack lower bound", sample_q * child_bracket)
    sample_parent_upper = -delta * parent_bracket
    positive("SC30: connected sample parent slack is strictly negative", -sample_parent_upper)

    return {
        "status": "PASS",
        "scope": "New exact polynomial identities and uniform analytic tilt-remainder bounds. No partition enumeration, old checker invocation, or verification of the inherited fixed-pair cumulant theorem.",
        "identities": IDENTITIES,
        "strict_rational_checks": INEQUALITIES,
        "tangent_gate": {
            "parameter_ranges": {"b": "[0,2]", "lambda": "[0,2]"},
            "base_determinant_lower_bound": 136,
            "cell_loss": "[20-4b-lambda(3-b)] eps_v^2 + 8b eps_v eps_c + (28-4b) eps_c^2",
            "common_halfwidth_h_times_known_variance_unit_L": "loss <= 48 h^2 L^2",
            "scope": "A known-center affine lower objective; positivity must be proved, not added as an assumed physical cut.",
        },
        "connected_prism_family": {
            "shape": [2, 4, 5],
            "vertices": 2 * n,
            "source_size_each": n,
            "in_plane_edges_each": edges,
            "tilt_hamiltonian_absolute_bound": h_bound,
            "normal_edge_transmission": "t in (0,1)",
            "in_plane_edge_transmission": "q=t^2(1-t^2)^2/(2*10^12)",
            "in_plane_coupling": "epsilon=atanh(q), with 0<epsilon<=t^2(1-t^2)^2/10^12",
            "fixed_binder_threshold": str(pair_b),
            "child_second_derivative_bound": child_second_bound,
            "parent_first_derivative_bound": parent_first_bound,
            "uniform_child_bracket": exact(child_bracket),
            "uniform_parent_negative_coefficient": exact(parent_bracket),
            "conclusion": "A_child>0 and A_parent<0 for every t in (0,1); all K_{b,lambda} with lambda>=0 are negative. The covariance ratio tends to 1 as t tends to 1.",
            "critical_model_scope": "Connected finite nearest-neighbor ferromagnet with inhomogeneous couplings. It is not the uniform critical infinite Z^3 law and is not feasible for all of that law's DLR equations.",
        },
        "concrete_rational_transmission_member": {
            "t": exact(sample_t),
            "q": exact(sample_q),
            "child_binder_at_q_zero": exact(pair_b),
            "parent_binder_at_q_zero": exact((1 + 3 * sample_t) / (n * (1 + sample_t))),
            "connected_child_slack_lower_bound": exact(sample_child_lower),
            "connected_parent_slack_upper_bound": exact(sample_parent_upper),
            "scope": "The connected-model moment values are not asserted to equal these bounds; the inequalities follow from the analytic tilt estimate.",
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    report = certify()
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(f"PASS: {len(IDENTITIES)} exact identities and {len(INEQUALITIES)} strict rational bounds; wrote {args.output}")


if __name__ == "__main__":
    main()
