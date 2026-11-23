"""Exact U-shaped path certificate for relative-tilt-obstruction.md.

Run: uv run python script/verify_relative_tilt.py
tanh(beta)=1/5 and tanh(s)=1/10. The actual s=atanh(1/10) is
irrational; 1/10<s<10/99. Only rational lower/upper envelopes use
these bounds. No Monte Carlo, floating-point arithmetic, or CFT input.
"""

from fractions import Fraction as Q
from itertools import combinations
from math import prod


def verify(length, distance):
    coordinate = tuple((0, k, 0) for k in range(distance + 1))
    coordinate += tuple((j, distance, 0) for j in range(1, length + 1))
    coordinate += tuple((length, k, 0) for k in range(distance - 1, -1, -1))
    n = len(coordinate)
    edge = tuple((i, j) for i, j in combinations(range(n), 2)
                 if sum(abs(a-b) for a, b in zip(coordinate[i], coordinate[j])) == 1)
    assert edge == tuple((i, i+1) for i in range(n-1))
    x, a, b, y = 0, distance, distance + length, n-1
    moment = [{key: 0 for key in ("1", "xy", "xm", "ym", "m2", "m4", "xym2", "outer2")}
              for _ in range(2)]
    for bits in range(1 << n):
        spin = tuple(1 if bits & (1 << i) else -1 for i in range(n))
        weight = prod(5 + spin[i]*spin[j] for i, j in edge)
        m = spin[a] + spin[b]
        observable = {"1": 1, "xy": spin[x]*spin[y], "xm": spin[x]*m,
                      "ym": spin[y]*m, "m2": m*m, "m4": m**4,
                      "xym2": spin[x]*spin[y]*m*m, "outer2": sum(spin)**2}
        for law, w in enumerate((weight, weight*(10 + spin[a]*spin[b]))):
            for key, value in observable.items():
                moment[law][key] += w*value
    for values in moment:
        normalizer = values["1"]
        for key in values:
            values[key] = Q(values[key], normalizer)

    t, u = Q(1, 5), Q(1, 10)
    p, c = t**distance, t**length
    base, tilted = moment
    c_s = (c+u)/(1+c*u)
    assert base["xy"] == p*p*c
    assert base["xm"] == base["ym"] == p*(1+c)
    assert base["m2"] == 2*(1+c)
    assert base["m4"] - 3*base["m2"]**2 == -4*(1+c)*(1+3*c)
    cov = base["xym2"] - base["xy"]*base["m2"]
    q_half = base["xm"]*base["ym"] - cov/2
    assert cov == 2*p*p*(1-c*c)
    assert q_half == 2*p*p*c*(1+c)
    assert tilted["xy"] == p*p*c_s
    assert tilted["xm"] == tilted["ym"] == p*(1+c_s)
    assert tilted["m2"] == 2*(1+c_s)
    assert base["outer2"] == n + 2*sum((n-d)*t**d for d in range(1, n))
    assert n <= base["outer2"] <= n*(1+t)/(1-t)
    physical_weight = 2*base["xm"]*base["ym"]/base["outer2"]**2
    assert physical_weight <= 8*t**(2*distance)/n**2

    # s is not substituted by u. Monotonicity of s/(1-sv) gives a valid
    # rational LOWER envelope on E_s at the actual irrational parameter.
    s_lower, s_upper = u, u/(1-u*u)
    v = base["m2"]
    assert s_upper*v < 1
    gain_product = base["xm"]*base["ym"]
    e_lower = s_lower*gain_product/(1-s_lower*v) - (tilted["xy"]-base["xy"])
    assert e_lower > q_half*s_lower > 0
    k0 = q_half/gain_product
    k_lower = 1 - (1-s_lower*v)*(1-c)/(1+c)*u/(s_lower*(1+c*u))
    assert k_lower > s_lower*v + (1-s_lower*v)*k0
    print(f"L={length}, R={distance}, {1 << n} states: all exact law identities passed.")
    print(f"  Certified E_s/(Q0/2) lower bound: {e_lower/q_half}")
    print(f"  Physical crossed Wick weight / outer variance squared: {physical_weight}")


if __name__ == "__main__":
    for pair in ((2, 2), (3, 2), (4, 3)):
        verify(*pair)
    print("All exact assertions passed; s=atanh(1/10) was never treated as rational.")
