"""New exact certificates for a connected-source Lee--Yang sign obstruction.

Uses a four-mark marginal of a ferromagnetic path, not the critical Z^3 law.
No previous Ising partition enumeration or unchanged checker is executed.
Run with: uv run --no-project python work/lee-yang-sign-obstruction.py
"""

from fractions import Fraction as F
from functools import reduce
from hashlib import sha256
from math import comb, factorial, gcd, lcm
from pathlib import Path
import json


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    out = [F(0)] * max(len(p), len(q))
    for i, x in enumerate(p):
        out[i] += x
    for i, x in enumerate(q):
        out[i] += x
    return trim(out)


def scale(p, a):
    return trim([a * x for x in p])


def mul(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return trim(out)


def power(p, k):
    out = [F(1)]
    for _ in range(k):
        out = mul(out, p)
    return out


def evaluate(p, x):
    out = F(0)
    for a in reversed(p):
        out = out * x + a
    return out


def primitive(p):
    """Multiply by a positive rational only: preserve every Sturm sign."""
    p = trim(p)
    denominator = lcm(*(x.denominator for x in p))
    integers = [int(x * denominator) for x in p]
    divisor = reduce(gcd, (abs(x) for x in integers)) or 1
    return [F(x // divisor) for x in integers]


def remainder(p, q):
    out = list(p)
    while len(out) >= len(q) and any(out):
        shift = len(out) - len(q)
        coefficient = out[-1] / q[-1]
        for j, x in enumerate(q):
            out[j + shift] -= coefficient * x
        out = trim(out)
    return out


def sign(x):
    return (x > 0) - (x < 0)


def variations(signs):
    signs = [s for s in signs if s]
    return sum(a != b for a, b in zip(signs, signs[1:]))


def sturm_positive(p):
    chain = [primitive(p), primitive([i * p[i] for i in range(1, len(p))])]
    while len(chain[-1]) > 1:
        next_p = primitive(scale(remainder(chain[-2], chain[-1]), F(-1)))
        if not any(next_p):
            break
        chain.append(next_p)
    at_zero = [sign(next(x for x in q if x)) for q in chain]
    at_infinity = [sign(q[-1]) for q in chain]
    root_count = variations(at_zero) - variations(at_infinity)
    assert p[0] > 0 and root_count == 0
    serialized = [[str(x.numerator) for x in q] for q in chain]
    return {
        "degrees": [len(q) - 1 for q in chain],
        "signs_at_zero_plus": at_zero,
        "signs_at_positive_infinity": at_infinity,
        "variations_at_zero_plus": variations(at_zero),
        "variations_at_positive_infinity": variations(at_infinity),
        "positive_real_roots": root_count,
        "primitive_sturm_chain_sha256": sha256(json.dumps(serialized).encode()).hexdigest(),
    }


def bernstein_on_interval(p, upper):
    degree = len(p) - 1
    scaled = [a * upper**i for i, a in enumerate(p)]
    return [sum((scaled[j] * F(comb(k, j), comb(degree, j))
                 for j in range(k + 1)), F(0)) for k in range(degree + 1)]


def rational(x):
    return {"numerator": str(x.numerator), "denominator": str(x.denominator)}


r = F(1, 5)
tau_max = F(1, 5**20)
A = 1 + r
p2 = (1 - r*r) / 2
p4 = [A*A / 8, A*A / 8]


def moment_polynomial(j):
    if j == 0:
        return [F(1)]
    return add([p2 * 2**(2*j)], scale(p4, F(4**(2*j))))


V = moment_polynomial(1)
M4 = moment_polynomial(2)
D = add(scale(mul(V, V), F(3)), scale(M4, F(-1)))
expected_D = [8*A*(1+3*r), 16*A*A*(1+3*r), 12*A**4]
assert D == expected_D
B0 = (1 + 3*r) / (2*A)
assert B0 == F(2, 3)
surplus = add(D, scale(mul(V, V), -B0))
assert surplus[0] == 0 and all(x > 0 for x in surplus[1:])

sturm = []
for tau in [F(0), tau_max]:
    polynomial = [(-1)**j * evaluate(moment_polynomial(j), tau) / factorial(2*j)
                  for j in range(13)]
    sturm.append({"tau": rational(tau), "certificate": sturm_positive(polynomial),
                  "coefficients_ascending": [rational(x) for x in polynomial]})

# A_12 is affine in tau. Endpoint positivity therefore proves positivity
# on the whole interval, at every nonnegative squared frequency s.

# Clear the positive V(tau)^4 in 59/100 - A_4(1/V(tau)).
gap_numerator = scale(power(V, 4), F(59, 100))
for j in range(5):
    term = mul(moment_polynomial(j), power(V, 4-j))
    gap_numerator = add(gap_numerator, scale(term, -F((-1)**j, factorial(2*j))))
bernstein = bernstein_on_interval(gap_numerator, tau_max)
assert min(bernstein) > 0

# exp(-10/19) exceeds its odd Taylor truncation, which exceeds 59/100.
x = F(10, 19)
exp_lower = sum(((-x)**j / factorial(j) for j in range(8)), F(0))
assert exp_lower > F(59, 100)
assert F(1, 24) < F(5, 24)**2

minimum_phi = -(4*r*tau_max + A*A*tau_max*tau_max) / (4*(1+tau_max))
actual_V = evaluate(V, tau_max)
actual_B = evaluate(D, tau_max) / (actual_V * actual_V)
A4_value = sum((F((-1)**j, factorial(2*j)) * evaluate(moment_polynomial(j), tau_max)
                / actual_V**j for j in range(5)), F(0))

report = {
    "status": "PASS",
    "scope": "Four marked spins on a homogeneous finite free path; not the original critical cubic state",
    "edge_transmission": rational(r),
    "middle_path_length": 20,
    "middle_transmission_interval": [rational(F(0)), rational(tau_max)],
    "total_path_vertices_at_tau_max": 23,
    "binder_strictly_above": rational(B0),
    "binder_at_tau_max": rational(actual_B),
    "binder_at_tau_max_decimal": float(actual_B),
    "minimum_characteristic_value_at_tau_max": rational(minimum_phi),
    "minimum_characteristic_value_decimal": float(minimum_phi),
    "degree_24_cosine_upper_polynomial": {
        "strictly_positive_for_all_s_nonnegative_and_tau_in_interval": True,
        "method": "Exact Sturm root count at the two tau endpoints, then affine interpolation",
        "endpoint_certificates": sturm,
    },
    "degree_8_positive_gap_gate": {
        "variance_upper_bound": "U=V(tau), exact for this comparison family",
        "certifies_binder_strictly_above": rational(F(1, 2)),
        "objective_threshold": rational(F(59, 100)),
        "A4_at_tau_max": rational(A4_value),
        "A4_at_tau_max_decimal": float(A4_value),
        "cleared_gap_polynomial_ascending": [rational(x) for x in gap_numerator],
        "bernstein_coefficients_on_tau_interval": [rational(x) for x in bernstein],
        "minimum_bernstein_coefficient": rational(min(bernstein)),
        "exp_minus_10_over_19_rational_lower": rational(exp_lower),
        "exponential_threshold_margin": rational(exp_lower - F(59, 100)),
        "uniform_taylor_error_bound_when_sU_equals_one": rational(F(1, 3840)),
    },
    "not_computed": ["No critical-model sign LP", "No original-cube propagation step", "No previous partition sum"],
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({"status": report["status"], "binder": float(actual_B),
                  "minimum_phi": float(minimum_phi), "A4": float(A4_value),
                  "sturm_variations": [(s["certificate"]["variations_at_zero_plus"],
                                        s["certificate"]["variations_at_positive_infinity"])
                                       for s in sturm]}, indent=2))
