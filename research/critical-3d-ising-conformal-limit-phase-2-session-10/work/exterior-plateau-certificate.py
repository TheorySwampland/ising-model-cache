#!/usr/bin/env python3
"""Exact radial exterior-witness bounds for a Riesz covariance.

This is a conditional geometry certificate, not an Ising partition sum
or an unconditional critical exponent assertion. All acceptance uses
Fraction, integer roots, and positive-series logarithm enclosures.
"""

from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json
import math


BASELINE = "6a41cfee1244e2ca767db896370cc0484056e14f"
PRECISION = 10**24
CELLS = 128
LOG_TERMS = 160
HERE = Path(__file__).resolve().parent


def ivadd(a, b):
    return (a[0]+b[0], a[1]+b[1])


def ivsub(a, b):
    return (a[0]-b[1], a[1]-b[0])


def ivscale(a, c):
    if c >= 0:
        return (a[0]*c, a[1]*c)
    return (a[1]*c, a[0]*c)


def integer_root(n, k):
    assert n >= 0 and k >= 1
    if n < 2 or k == 1:
        return n
    x = 1 << ((n.bit_length()+k-1)//k)
    while True:
        y = ((k-1)*x + n//x**(k-1))//k
        if y >= x:
            break
        x = y
    while (x+1)**k <= n:
        x += 1
    while x**k > n:
        x -= 1
    assert x**k <= n < (x+1)**k
    return x


@lru_cache(None)
def rational_power(x, exponent):
    x, exponent = F(x), F(exponent)
    assert x >= 0 and exponent >= 0
    if exponent == 0:
        assert x > 0
        return (F(1), F(1))
    if x == 0:
        return (F(0), F(0))
    m, n = exponent.numerator, exponent.denominator
    if n == 1:
        return (x**m, x**m)
    numerator = x.numerator**m * PRECISION**n
    denominator = x.denominator**m
    root = integer_root(numerator//denominator, n)
    assert root**n * denominator <= numerator < (root+1)**n * denominator
    return (F(root, PRECISION), F(root+1, PRECISION))


@lru_cache(None)
def rational_log(x):
    x = F(x)
    assert x > 0
    if x < 1:
        return ivscale(rational_log(1/x), -1)
    z = (x-1)/(x+1)
    lower = 2*sum((z**(2*j+1)/F(2*j+1) for j in range(LOG_TERMS)), F(0))
    remainder = 2*z**(2*LOG_TERMS+1)/(F(2*LOG_TERMS+1)*(1-z*z))
    return (lower, lower+remainder)


@lru_cache(None)
def power_integral(k, p, lo, hi):
    """Enclose integral_lo^hi r^(k-1-p) dr."""
    if lo == hi:
        return (F(0), F(0))
    exponent = F(k)-p
    assert exponent >= 0
    if exponent == 0:
        assert lo > 0
        return rational_log(hi/lo)
    return ivscale(ivsub(rational_power(hi, exponent), rational_power(lo, exponent)), 1/exponent)


@lru_cache(None)
def ball_pair_piece(a, b, p, lo, hi):
    """Riesz pair integral divided by |B_1|^2, restricted by separation.

    Integrates the positive overlap volume of two radius-a,b balls.
    The expanded polynomial may have signed coefficients, all paid by
    interval arithmetic; no pointwise sign shortcut is used here.
    """
    if a > b:
        a, b = b, a
    S, D = a+b, b-a
    hi = min(hi, S)
    if lo >= hi:
        return (F(0), F(0))
    ans = (F(0), F(0))
    stop = min(hi, D)
    if lo < stop:
        ans = ivadd(ans, ivscale(power_integral(3, p, lo, stop), 3*a**3))
    start = max(lo, D)
    if start < hi:
        terms = [(6, F(1)), (4, -3*(S*S+D*D)),
                 (3, 2*S**3+6*S*D*D), (2, -3*S*S*D*D)]
        for k, coeff in terms:
            if coeff:
                ans = ivadd(ans, ivscale(power_integral(k, p, start, hi), F(3, 16)*coeff))
    return ans


def pair(a, b, p, lo=F(0), hi=F(100)):
    return ball_pair_piece(F(a), F(b), F(p), F(lo), F(hi))


def source(p, lo, hi):
    return pair(1, 1, p, lo, hi)


def cross(inner, outer, p, lo, hi):
    return ivsub(pair(1, outer, p, lo, hi), pair(1, inner, p, lo, hi))


def shell(inner, outer, p, lo, hi):
    return ivsub(ivadd(pair(outer, outer, p, lo, hi), pair(inner, inner, p, lo, hi)),
                 ivscale(pair(inner, outer, p, lo, hi), 2))


def monotone_piece_bound(fun, p_lo, p_hi, upper):
    # r^-p grows with p below 1 and decreases above 1. The underlying
    # source/cross/shell overlap functions are nonnegative.
    left_p = p_hi if upper else p_lo
    right_p = p_lo if upper else p_hi
    value = ivadd(fun(left_p, F(0), F(1)), fun(right_p, F(1), F(100)))
    return value[1 if upper else 0]


def certificate(inner, outer, target):
    rows = []
    for i in range(CELLS):
        p_lo, p_hi = F(CELLS+i, CELLS), F(CELLS+i+1, CELLS)
        c_lower = monotone_piece_bound(lambda p, lo, hi: cross(inner, outer, p, lo, hi),
                                       p_lo, p_hi, False)
        s_upper = monotone_piece_bound(source, p_lo, p_hi, True)
        t_upper = monotone_piece_bound(lambda p, lo, hi: shell(inner, outer, p, lo, hi),
                                       p_lo, p_hi, True)
        assert c_lower > 0 and s_upper > 0 and t_upper > 0
        lower = c_lower*c_lower/(s_upper*t_upper)
        assert lower > target, (inner, outer, i, float(lower), float(target))
        rows.append({"p_cell": [p_lo, p_hi], "cross_lower": c_lower,
                     "source_variance_upper": s_upper, "shell_variance_upper": t_upper,
                     "squared_correlation_lower": lower})
    minimum = min(row["squared_correlation_lower"] for row in rows)
    endpoint = []
    for p in (F(1), F(3, 2), F(2)):
        c = cross(inner, outer, p, F(0), F(100))
        s = source(p, F(0), F(100))
        t = shell(inner, outer, p, F(0), F(100))
        ratio = (c[0]*c[0]/(s[1]*t[1]), c[1]*c[1]/(s[0]*t[0]))
        endpoint.append({"p": p, "squared_correlation_interval": ratio,
                         "decimal_for_orientation": float(sum(ratio)/2)})
    return {"source_ball_radius": F(1), "update_radius_and_shell_inner": inner,
            "shell_outer": outer, "strict_plateau_lower_target": target,
            "certified_minimum": minimum, "minimum_decimal_for_orientation": float(minimum),
            "cells": rows, "endpoint_diagnostics": endpoint}


def enc(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {k: enc(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [enc(v) for v in value]
    return value


def main():
    # Independent identities for the geometric overlap integration.
    identities = []
    for p in (F(1), F(3, 2), F(2)):
        actual = pair(1, 1, p)
        pwr = rational_power(F(2), F(3)-p)
        expected = ivscale(pwr, 9/((3-p)*(4-p)*(6-p)))
        assert max(actual[0], expected[0]) <= min(actual[1], expected[1])
        identities.append({"p": p, "ball_self_integral": actual,
                           "closed_formula_interval": expected})
    # Exact elementary constants used in the optional analytic ball result.
    pi_upper = F(22, 7)
    predicted_lower = 1-pi_upper*pi_upper/16
    assert predicted_lower == F(75, 196) and predicted_lower > F(1, 3)
    records = [certificate(F(7, 5), F(7, 4), F(1, 9)),
               certificate(F(5, 2), F(25, 8), F(1, 36))]
    report = {
        "status": "PASS", "baseline": BASELINE,
        "scope": "Conditional necessary geometry under integrated Riesz two-point scaling; no unconditional original critical plateau upper or lower constant is claimed.",
        "power_interval": [F(1), F(2)], "cells_per_geometry": CELLS,
        "rational_power_mesh": PRECISION, "positive_log_series_terms": LOG_TERMS,
        "acceptance": "Exact rational arithmetic, certified integer roots and positive-series logarithm remainders; no floating point acceptance.",
        "ball_self_integral_checks": identities,
        "shell_certificates": records,
        "analytic_no_collar_result": {
            "fractional_order_s": "(3-p)/2",
            "residual_fraction_formula": "pi^(3/2)*Gamma(s+1)/(4*2^(2s)*(s+1/2)*Gamma(3/2-s)*Gamma(s+1/2)^2)",
            "maximum_residual_fraction_on_closed_interval": "pi^2/16",
            "strict_exterior_linear_fraction_lower": F(75, 196),
            "source_formulas": ["https://arxiv.org/pdf/1103.3387", "https://arxiv.org/pdf/1509.08529"],
            "scope": "Analytic covariance-Hilbert-space derivation; the general gamma inequality is proved in the note, not by sampled numerical gamma values."},
        "limitations": ["The original critical power-law two-point scaling remains unproved.",
                        "The geometries are Euclidean balls and explicit annuli, not the earlier 32-spin rectangular merge.",
                        "These are lower bounds on unavoidable exterior predictability, not sufficient capture bounds.",
                        "No Gaussian law or Gaussian conditional expectation is assumed for the Ising limit."]}
    (HERE/"exterior-plateau-certificate.json").write_text(json.dumps(enc(report), indent=2)+"\n")
    print(json.dumps({"status": "PASS", "geometries": 2, "p_cells": 2*CELLS,
                      "minima": [float(r["certified_minimum"]) for r in records],
                      "no_collar_rational_floor": str(predicted_lower)}))


if __name__ == "__main__":
    main()
