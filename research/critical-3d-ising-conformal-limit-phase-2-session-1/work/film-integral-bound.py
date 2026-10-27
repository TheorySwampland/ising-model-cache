#!/usr/bin/env python3
"""Exact upper certificate for the cubic Watson integral used by the film note.

Run from the repository root with

    UV_CACHE_DIR=/tmp/ising-phase2-uv uv run --offline python \
      research/critical-3d-ising-conformal-limit-phase-2-session-1/work/film-integral-bound.py

This is a finite proof certificate, not numerical quadrature with an estimated
error. All decisions use integers or fractions; the one float is display only.
The analytic inequalities are proved in interface-boundary-02.md, Section 3.

Integrating the third coordinate gives

  W3 = (3/pi**2) integral_[0,pi]^2 [(3-cos(x)-cos(y))**2-1]**(-1/2) dx dy.

The integrand decreases in both coordinates. A lower-left grid sum bounds every
cell except the origin cell. Its singular integral is at most
3*log(1+sqrt(2))/N < 27/(10*N). On all other cells we use rational upper bounds on
the lower-left integrand. Machin's formula bounds pi from below. Cosine at that
smaller argument is bounded above by its degree-28 Taylor polynomial, then
rounded upward. Integer square roots round each inverse denominator upward.

The classical FSS infrared bound, in the convention exp(beta sum_<xy> sx sy),
is beta_c <= W3/6. This program certifies W3 < 1531/1000, followed by a rational
gap below arctanh(1/4). It proves 4*tanh(beta_c) < 1199/1200 without empirical
critical-temperature values or an unchecked decimal evaluation of W3.
"""

from fractions import Fraction as F
from math import factorial, isqrt


def atan_interval(denominator: int, terms: int = 60) -> tuple[F, F]:
    """Alternating-series lower/upper bounds for atan(1/denominator)."""
    assert denominator > 1 and terms > 0 and terms % 2 == 0
    lower = sum(
        (1 if k % 2 == 0 else -1)
        * F(1, (2 * k + 1) * denominator ** (2 * k + 1))
        for k in range(terms)
    )
    return lower, lower + F(
        1, (2 * terms + 1) * denominator ** (2 * terms + 1)
    )


def ceil_fraction(value: F) -> int:
    return -((-value.numerator) // value.denominator)


def main() -> None:
    # The analytic origin-cell bound uses log(1+sqrt(2)) < 9/10.
    # sqrt(2) < 10/7, and these positive terms alone give exp(9/10)>17/7.
    assert F(2) < F(10, 7) ** 2
    assert sum(F(9, 10) ** k / factorial(k) for k in range(5)) > F(17, 7)

    a5, b5 = atan_interval(5)
    a239, b239 = atan_interval(239)
    pi_lower = 16 * a5 - 4 * b239
    pi_upper = 16 * b5 - 4 * a239
    assert F(3) < pi_lower < pi_upper < F(22, 7)

    # An additional downward rounding only weakens the bound.
    pi_scale = 10**30
    pi_lower = F(
        (pi_lower.numerator * pi_scale) // pi_lower.denominator, pi_scale
    )
    grid = 512
    cosine_scale = 10**24
    value_scale = 10**12
    cosine_upper: list[int] = []
    for i in range(grid):
        x = pi_lower * i / grid
        term = F(1)
        polynomial = F(1)
        for k in range(1, 15):
            term *= x * x / F((2 * k - 1) * (2 * k))
            polynomial += term if k % 2 == 0 else -term
        cosine_upper.append(ceil_fraction(polynomial * cosine_scale))
    assert cosine_upper[0] == cosine_scale

    # Symmetry saves half the work; it does not alter the directed upper sum.
    upper_sum_integer = 0
    for i in range(grid):
        for j in range(i, grid):
            if i == j == 0:
                continue
            a = 3 * cosine_scale - cosine_upper[i] - cosine_upper[j]
            squared_denominator = a * a - cosine_scale * cosine_scale
            assert a > cosine_scale and squared_denominator > 0
            denominator_lower = isqrt(squared_denominator)
            assert denominator_lower > 0
            upper = (
                cosine_scale * value_scale + denominator_lower - 1
            ) // denominator_lower
            upper_sum_integer += (1 if i == j else 2) * upper

    watson_upper = (
        F(3 * upper_sum_integer, grid * grid * value_scale)
        + F(27, 10 * grid)
    )
    assert upper_sum_integer == 133301078206489299
    assert watson_upper == F(
        401285634619467897, 262144000000000000
    )
    assert watson_upper < F(1531, 1000)

    atanh_lower = F(1, 4) + F(1, 3 * 4**3) + F(1, 5 * 4**5)
    beta_upper = F(1531, 6000)
    gap_lower = F(15, 4) * (atanh_lower - beta_upper)
    assert gap_lower == F(91, 102400)
    assert gap_lower > F(1, 1200)

    print("Riemann term integer sum:", upper_sum_integer)
    print("Exact upper W3:", watson_upper)
    print("Decimal display only:", float(watson_upper))
    print("Rational nonbacktracking gap lower:", gap_lower)
    print("CERTIFIED: beta_c < 1531/6000 and 4*tanh(beta_c) < 1199/1200")


if __name__ == "__main__":
    main()
