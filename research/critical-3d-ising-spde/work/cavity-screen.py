"""Outward Gaussian cavity-factor enclosures; independent g ~ N(0, 1).

The physical external field h = epsilon*g is in the Gibbs exponent and beta
is the coupling of an edge. For x >= 0 the integrand

    sqrt(2/pi) exp(-x*x/2) sinh(2*beta) / (cosh(2*beta) + cosh(2*epsilon*x))

is positive and decreasing. Its right and left rectangles on [0,8] bound
that integral. The remaining integral is at most integrand(8)/8 by Mills'
inequality and monotonicity of the hyperbolic factor. The resulting upper
bound applies to all smaller nonnegative beta and all larger epsilon.

Only the Python standard library is used. Decimal exp/sqrt are correctly
rounded, so taking their two adjacent representable neighbours is outward.
All subsequent interval arithmetic uses directed 50-digit Decimal contexts.
Run using

    uv run --no-project python work/cavity-screen.py > output/cavity-screen.csv

from the unit directory.
"""

import argparse
import csv
from decimal import Context, Decimal, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_EVEN
from fractions import Fraction
import sys


D = Decimal
LOW = Context(prec=50, rounding=ROUND_FLOOR)
HIGH = Context(prec=50, rounding=ROUND_CEILING)
NEAR = Context(prec=50, rounding=ROUND_HALF_EVEN)
ONE = D(1)
TWO = D(2)
CUTOFF = D(8)
ROWS = {
    "0.22940": ("0.273", "0.2735", "0.274", "0.277", "0.28", "sqrt(1/10)",
                "sqrt(1/8)", "sqrt(2/9)", "sqrt(1/2)"),
    "0.253": ("0.460", "0.4621", "0.466", "sqrt(2/9)", "sqrt(1/2)"),
}


def point(x):
    return D(x), D(x)


def multiply(x, y):
    """Multiply nonnegative intervals."""
    return LOW.multiply(x[0], y[0]), HIGH.multiply(x[1], y[1])


def divide(x, y):
    """Divide a nonnegative interval by a strictly positive one."""
    return LOW.divide(x[0], y[1]), HIGH.divide(x[1], y[0])


def add(x, y):
    return LOW.add(x[0], y[0]), HIGH.add(x[1], y[1])


def negate(x):
    return x[1].copy_negate(), x[0].copy_negate()


def exp_interval(x):
    return NEAR.next_minus(NEAR.exp(x[0])), NEAR.next_plus(NEAR.exp(x[1]))


def sqrt_interval(x):
    return NEAR.next_minus(NEAR.sqrt(x[0])), NEAR.next_plus(NEAR.sqrt(x[1]))


def rational(value):
    return divide(point(value.numerator), point(value.denominator))


def arctan_reciprocal(q):
    """Two consecutive exact partial sums bracket arctan(1/q)."""
    n = 64
    lo = sum((Fraction((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(n)), Fraction())
    hi = lo + Fraction(1, (2*n+1)*q**(2*n+1))
    return lo, hi


def half_normal_prefactor():
    # Machin's identity pi = 16 atan(1/5) - 4 atan(1/239).
    a, b = arctan_reciprocal(5)
    c, d = arctan_reciprocal(239)
    pi = rational(16*a - 4*d)[0], rational(16*b - 4*c)[1]
    return sqrt_interval(divide(point(TWO), pi))


def epsilon_value(spec):
    if spec.startswith("sqrt("):
        return sqrt_interval(rational(Fraction(spec[5:-1])))
    return point(spec)


def gaussian_grid(n):
    """Enclose exp(-(j*dx)^2/2) using its positive, geometric ratio updates."""
    dx = divide(point(CUTOFF), point(n))
    dx_squared = multiply(dx, dx)
    step_change = exp_interval(negate(dx_squared))
    ratio = exp_interval(negate(divide(dx_squared, point(TWO))))
    weight = point(ONE)
    values = [weight]
    for _ in range(n):
        weight = multiply(weight, ratio)
        ratio = multiply(ratio, step_change)
        values.append(weight)
    check = exp_interval(point(-32))
    if weight[0] > check[0] or weight[1] < check[1]:
        raise ArithmeticError("Gaussian recurrence did not enclose its endpoint")
    return dx, values


def bounds(beta, eps, prefactor, dx, gaussian):
    pos = exp_interval(multiply(point(TWO), beta))
    neg = exp_interval(negate(multiply(point(TWO), beta)))
    sinh = divide((LOW.subtract(pos[0], neg[1]), HIGH.subtract(pos[1], neg[0])), point(TWO))
    cosh_beta = divide(add(pos, neg), point(TWO))
    numerator = multiply(prefactor, sinh)
    x_step = multiply(multiply(point(TWO), eps), dx)
    pos_step, neg_step = exp_interval(x_step), exp_interval(negate(x_step))
    pos, neg = point(ONE), point(ONE)
    total_low = total_high = D(0)
    last = len(gaussian) - 1
    for j, weight in enumerate(gaussian):
        cosh_x = divide(add(pos, neg), point(TWO))
        value = divide(multiply(numerator, weight), add(cosh_beta, cosh_x))
        if j:
            total_low = LOW.add(total_low, value[0])
        if j < last:
            total_high = HIGH.add(total_high, value[1])
            pos, neg = multiply(pos, pos_step), multiply(neg, neg_step)
    tail = HIGH.divide(value[1], CUTOFF)
    low = LOW.multiply(dx[0], total_low)
    high = HIGH.add(HIGH.multiply(dx[1], total_high), tail)
    if not 0 < low < high < 1:
        raise ArithmeticError("invalid cavity-factor enclosure")
    return (low, high), tail


def show(interval, digits=12):
    quantum = D((0, (1,), -digits))
    return format(LOW.quantize(interval[0], quantum), "f"), format(HIGH.quantize(interval[1], quantum), "f")


def main(n):
    dx, gaussian = gaussian_grid(n)
    prefactor = half_normal_prefactor()
    # At epsilon=0 the expectation is exactly tanh(beta).
    beta = point("0.22940")
    eb = exp_interval(multiply(point(TWO), beta))
    exact = divide((LOW.subtract(eb[0], ONE), HIGH.subtract(eb[1], ONE)), add(eb, point(ONE)))
    zero_field, _ = bounds(beta, point(0), prefactor, dx, gaussian)
    if zero_field[0] > exact[0] or zero_field[1] < exact[1]:
        raise ArithmeticError("zero-field rectangles did not contain tanh(beta)")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("beta", "epsilon_expression", "epsilon_lower", "epsilon_upper", "input_convention",
                     "cutoff", "rectangles", "tail_upper", "k_lower", "k_upper",
                     "4.7387_k_lower", "4.7387_k_upper", "4.73195_k_lower", "4.73195_k_upper"))
    for beta_spec, eps_specs in ROWS.items():
        for spec in eps_specs:
            eps = epsilon_value(spec)
            k, tail = bounds(point(beta_spec), eps, prefactor, dx, gaussian)
            upper_tail = HIGH.quantize(tail, D("1e-27"))
            writer.writerow((beta_spec, spec, *show(eps, 16), "h=epsilon*g in Gibbs exponent with g~N(0,1)",
                             CUTOFF, n, upper_tail, *show(k),
                             *show(multiply(point("4.7387"), k)), *show(multiply(point("4.73195"), k))))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rectangles", type=int, default=131072)
    opts = parser.parse_args()
    if opts.rectangles < 8192:
        parser.error("at least 8192 rectangles are needed for this certificate")
    main(opts.rectangles)
