#!/usr/bin/env python3
"""New separator geometry and source-channel certificate.

The critical all-scale statements use the stated primary theorems and
the analytic proof in separator-scale-analysis.md. This script checks
their finite combinatorial ingredients and a new exact three-channel
conditional experiment on an original square. No previous checker or
large critical partition sum is run.
"""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
BASELINE = "6a41cfee1244e2ca767db896370cc0484056e14f"
LOWER, UPPER = F(2043, 10000), F(1, 4)


def encode(x):
    if isinstance(x, F):
        return {"exact": str(x), "decimal": float(x)}
    if isinstance(x, dict):
        return {k: encode(v) for k, v in x.items()}
    if isinstance(x, (tuple, list)):
        return [encode(v) for v in x]
    return x


def laurent_mul(a, b):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            out[i+j] = out.get(i+j, 0) + x*y
    return {i: x for i, x in out.items() if x}


def geometry():
    shell_rows = []
    for k in range(1, 17):
        plane = sum(abs(x)+abs(y) == k for x, y in product(range(-k, k+1), repeat=2))
        assert plane == 4*k
        cube = (2*k+1)**3-(2*k-1)**3
        assert cube == 24*k*k+2 <= 26*k*k
        shell_rows.append({"radius": k, "plane_l1_shell": plane,
                           "cube_linf_shell": cube})
    overlap_checks = 0
    for length in range(2, 65, 2):
        m = length//2
        for x, y in product(range(-m, m+1), repeat=2):
            if abs(x)+abs(y) <= m:
                actual = (length-abs(x))*(length-abs(y))
                assert 4*actual >= length*length
                overlap_checks += 1
    comparison_rows = []
    for n in range(1, 65):
        # A decreasing nonnegative sequence is a positive mixture of
        # initial-segment indicators. Check every such extreme ray.
        partial = 0
        maximum = -10**18
        for k in range(1, 4*n+1):
            partial += k*(1-16*(k <= n))
            assert partial <= 0
            maximum = max(maximum, partial)
            # Coefficientwise bound on the DCP denominator before the
            # monotone-sequence comparison: <=105 n B_(4n).
            lhs = 24*k*k+2+(n*k if k <= 2*n else 0)
            assert lhs <= 105*n*k
        assert 1 <= 105*n
        comparison_rows.append({"n": n, "largest_extreme_ray_slack": -maximum,
                                "constant_sequence_ratio": F(4*n*(4*n+1), n*(n+1))})
    fej = []
    for h in range(1, 65):
        polynomial = {k: h-abs(k) for k in range(-h+1, h)}
        got = laurent_mul({0: 2, 1: -1, -1: -1}, polynomial)
        want = {0: 2, h: -1, -h: -1}
        assert got == want
        assert polynomial[0] == h
        fej.append({"plane_gap": h, "normal_integral_multiplier": 2*h})
    return {"shell_counts": shell_rows, "pair_overlap_checks": overlap_checks,
            "monotone_sequence_checks": comparison_rows,
            "denominator_constant": 1680, "fejer_identities": fej}


def square_channels(t):
    states = list(product((-1, 1), repeat=4))
    edges = [(0, 1), (2, 3), (0, 2), (1, 3)]
    weights = []
    for s in states:
        w = F(1)
        for i, j in edges:
            w *= 1+t*s[i]*s[j]
        weights.append(w)
    z = sum(weights)
    probabilities = [w/z for w in weights]
    pairs = list(product((-1, 1), repeat=2))
    pi = [sum((p for s, p in zip(states, probabilities) if s[:2] == x), F(0)) for x in pairs]
    kernel = [[sum((p for s, p in zip(states, probabilities)
                    if s[:2] == x and s[2:] == y), F(0))/pi[i]
               for y in pairs] for i, x in enumerate(pairs)]
    for i in range(4):
        assert sum(kernel[i]) == 1
        for j in range(4):
            assert pi[i]*kernel[i][j] == pi[j]*kernel[j][i]
    r = t*(1+t*t)/(1+t**4)
    assert sum(p*s[0]*s[1] for s, p in zip(states, probabilities)) == r
    vectors = {
        "symmetric_odd": [F(x+y) for x, y in pairs],
        "antisymmetric_odd": [F(x-y) for x, y in pairs],
        "centered_even": [F(x*y)-r for x, y in pairs],
    }
    lambdas = {
        "symmetric_odd": t/(1-t+t*t),
        "antisymmetric_odd": t/(1+t+t*t),
        "centered_even": t*t/(1+t*t+t**4),
    }
    for name, vector in vectors.items():
        assert sum(p*x for p, x in zip(pi, vector)) == 0
        for i in range(4):
            assert sum(kernel[i][j]*vector[j] for j in range(4)) == lambdas[name]*vector[i]
    names = list(vectors)
    for i, first in enumerate(names):
        for second in names[i+1:]:
            assert sum(p*x*y for p, x, y in zip(pi, vectors[first], vectors[second])) == 0

    def conditional(values, resampled):
        retained = [i for i in range(4) if i not in resampled]
        out = []
        for s in states:
            indices = [i for i, u in enumerate(states) if all(s[j] == u[j] for j in retained)]
            norm = sum(probabilities[i] for i in indices)
            out.append(sum(probabilities[i]*values[i] for i in indices)/norm)
        return out

    scans = []
    for name, vector in vectors.items():
        values = [vector[pairs.index(s[2:])] for s in states]
        norm = sum(p*x*x for p, x in zip(probabilities, values))
        for k in range(1, 5):
            values = conditional(conditional(values, [0, 1]), [2, 3])
            ratio = sum(p*x*x for p, x in zip(probabilities, values))/norm
            assert ratio == lambdas[name]**(4*k-2)
            scans.append({"channel": name, "sweeps": k, "residual_variance_ratio": ratio})
    assert lambdas["symmetric_odd"] > lambdas["antisymmetric_odd"] > lambdas["centered_even"] > 0
    return {"t": t, "spins": 4, "states": 16, "block_states": 4,
            "joined_internal_pair_moment": r, "kernel": kernel,
            "reversible_marginal": pi, "canonical_correlations": lambdas,
            "exact_scan_checks": scans}


data = {
    "status": "PASS",
    "date": "2026-10-30 (UTC)",
    "read_baseline": BASELINE,
    "scope": "New finite combinatorial checks and three-channel square experiment; all-scale critical claims are analytic consequences of cited primary inputs.",
    "geometry": geometry(),
    "new_square_channel_checks": [square_channels(t) for t in (LOWER, F(9, 40), UPPER)],
    "whole_interval_square_bounds": {
        "interval": [LOWER, UPPER],
        "full_maximal_correlation_upper": F(4, 13),
        "after_symmetric_odd_channel_removed_upper": F(4, 21),
        "two_sweep_full_residual_variance_upper": F(4, 13)**6,
        "two_sweep_fast_channel_residual_variance_upper": F(4, 21)**6,
        "ordering_identity": "lambda_minus-lambda_even=t(1-t)^2/[(1-t+t^2)(1+t+t^2)]>0",
        "monotonicity": "d/dt [t/(1±t+t^2)] = (1-t^2)/(1±t+t^2)^2 > 0",
    },
    "critical_analytic_consequences": {
        "weighted_axis_sum": "B_n^2 >= 1+(c1/1680)(n-N1+1), n>=N1",
        "plane_variance": "V_L >= L^2 B_floor(L/2), so V_L >= c L^(5/2) eventually",
        "plane_contrast": "Var(S_0-S_h) <= 2 C_IR h L^2",
        "infinite_law_angle": "c_layer(L,h) >= 1-C_IR h/B_floor(L/2)",
        "all_exterior_angle": "c_R(tau) >= 1-[C_IR h+9L^2 m_plus(d)]/B_floor(L/2), when every patch site has a radius-d cube inside the parent",
        "qualitative_uniform_consequence": "lim_R inf_tau c_R(tau)=1 for the two central half-cubes at exact criticality",
        "no_numerical_critical_constant": True,
    },
    "primary_sources": [
        {"url": "https://www.unige.ch/~duminil/publi/2024_lower_bound_Ising.pdf", "used": "Theorem 1.3 (1.12), footnote 1 MMS inequalities; constants remain unspecified."},
        {"url": "https://www.unige.ch/~duminil/publi/Ising3d.pdf", "used": "Proposition 1.3 Gaussian domination; Corollary 1.5 and Proposition B.1 critical uniqueness."},
    ],
    "limitations": [
        "The L^(-1/2) angle rate refers to finite planar records in the original infinite critical law.",
        "The growing-parent all-exterior limit has no claimed rate in parent side R without a rate for m_plus(d).",
        "The free square channel calculation does not give a large-scale conditional fast-sector gap.",
        "No exterior-variance plateau, Binder floor, critical mixing exponent, or conformal limit is proved.",
    ],
}
(HERE / "separator-scale-certificate.json").write_text(json.dumps(encode(data), indent=2)+"\n")
print("PASS: exact shell/overlap and Fejer identities, monotone-sequence constants,")
print("and 36 new physical square source-channel scan identities.")
