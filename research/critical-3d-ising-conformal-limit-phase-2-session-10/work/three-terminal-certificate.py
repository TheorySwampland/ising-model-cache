#!/usr/bin/env python3
"""New exact three-terminal reduction and four-terminal obstruction.

Enumerates the physical cubic tripod and four-leaf star, verifies
generic unequal-arm polynomial identities, and certifies rational
whole-interval response bounds.  Analytic GKS/CJN/determinant inputs
are documented in three-terminal-response.md, not re-audited here.
"""

from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction as F
from pathlib import Path


def trim(a):
    a = [F(x) for x in a]
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def add(a, b):
    return trim([(a[i] if i < len(a) else 0)
                 + (b[i] if i < len(b) else 0)
                 for i in range(max(len(a), len(b)))])


def scale(a, c):
    return trim([c*x for x in a])


def mul(a, b):
    out = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return trim(out)


def power(a, n):
    out = [F(1)]
    for _ in range(n):
        out = mul(out, a)
    return out


def val(a, x):
    out = F(0)
    for c in reversed(a):
        out = out*x+c
    return out


def madd(*terms):
    out = {}
    for poly in terms:
        for key, value in poly.items():
            out[key] = out.get(key, F(0))+value
    return {key: value for key, value in out.items() if value}


def mscale(poly, c):
    return {key: c*value for key, value in poly.items() if c*value}


def mmul(a, b):
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            key = tuple(x+y for x, y in zip(ea, eb))
            out[key] = out.get(key, F(0))+ca*cb
    return {key: value for key, value in out.items() if value}


def exact(x):
    x = F(x)
    return {"fraction": str(x), "decimal_display": float(x)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()

    # Three distinct physical neighbors of a cubic vertex.
    vertices = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]
    edges = [(0, i) for i in range(1, 4)]
    assert all(sum(abs(a-b) for a, b in zip(vertices[u], vertices[v])) == 1
               for u, v in edges)
    moments = {"z": [F(0)], "m2": [F(0)], "m4": [F(0)], "pair": [F(0)]}
    for spins in itertools.product((-1, 1), repeat=4):
        weight = [F(1)]
        for u, v in edges:
            weight = mul(weight, [1, spins[u]*spins[v]])
        source = sum(spins[1:])
        for key, obs in [("z", 1), ("m2", source**2),
                         ("m4", source**4), ("pair", spins[1]*spins[2])]:
            moments[key] = add(moments[key], scale(weight, F(obs, 16)))
    assert moments["z"] == [1]
    assert moments["pair"] == [0, 0, 1]
    assert moments["m2"] == [3, 0, 6]
    assert moments["m4"] == [21, 0, 60]
    defect = add(scale(mul(moments["m2"], moments["m2"]), 3),
                 scale(moments["m4"], -1))
    gain = add(defect, [-6])
    assert gain == [0, 0, 48, 0, 108]
    one_path_gain = [0, 0, 16, 0, 12]
    excess_over_three = add(gain, scale(one_path_gain, -3))
    assert excess_over_three == [0, 0, 0, 0, 72]
    # Clear the positive denominator 1+t^2 in the new rational lower bound.
    lower_gap = add(mul(gain, [1, 0, 1]), [0, 0, -3])
    assert lower_gap == [0, 0, 45, 0, 156, 0, 108]
    assert all(c >= 0 for c in lower_gap)

    # Response at each pair of the independent three-leaf reference.
    ex2 = ex4 = ex2y = ex4y = ey = F(0)
    for spins in itertools.product((-1, 1), repeat=3):
        x, y = sum(spins), spins[0]*spins[1]
        ex2 += F(x*x, 8)
        ex4 += F(x**4, 8)
        ex2y += F(x*x*y, 8)
        ex4y += F(x**4*y, 8)
        ey += F(y, 8)
    response = 6*ex2*(ex2y-ex2*ey)-(ex4y-ex4*ey)
    assert response == 16

    # Generic unequal-arm star reduction, in variables r1,r2,r3.
    one = {(0, 0, 0): F(1)}
    r1, r2, r3 = ({(1, 0, 0): F(1)}, {(0, 1, 0): F(1)}, {(0, 0, 1): F(1)})
    a, b, c = mmul(r1, r2), mmul(r1, r3), mmul(r2, r3)
    aa = madd(one, a, b, c)
    bb = madd(one, a, mscale(b, -1), mscale(c, -1))
    cc = madd(one, mscale(a, -1), b, mscale(c, -1))
    dd = madd(one, mscale(a, -1), mscale(b, -1), c)
    determinant = madd(mmul(aa, bb), mscale(mmul(cc, dd), -1))
    expected = madd(mscale(a, 4), mscale(mmul(b, c), -4))
    assert determinant == expected == {(1, 1, 0): 4, (1, 1, 2): -4}
    for boundary in itertools.product((-1, 1), repeat=3):
        summed = {}
        for center in (-1, 1):
            weight = one
            for arm, spin in zip((r1, r2, r3), boundary):
                weight = mmul(weight, madd(one, mscale(arm, center*spin)))
            summed = madd(summed, mscale(weight, F(1, 2)))
        target = madd(one, mscale(a, boundary[0]*boundary[1]),
                      mscale(b, boundary[0]*boundary[2]),
                      mscale(c, boundary[1]*boundary[2]))
        assert summed == target

    # Four-terminal obstruction on four distinct nearest neighbors.
    four_vertices = [(0, 0, 0), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0)]
    four_edges = [(0, i) for i in range(1, 5)]
    assert all(sum(abs(a-b) for a, b in zip(four_vertices[u], four_vertices[v])) == 1
               for u, v in four_edges)
    classes = {4: [1, 0, 6, 0, 1], 2: [1, 0, 0, 0, -1], 0: [1, 0, -2, 0, 1]}
    counts = {4: 0, 2: 0, 0: 0}
    for boundary in itertools.product((-1, 1), repeat=4):
        weight = [F(0)]
        for center in (-1, 1):
            summand = [F(1)]
            for spin in boundary:
                summand = mul(summand, [1, center*spin])
            weight = add(weight, scale(summand, F(1, 2)))
        size = abs(sum(boundary))
        assert weight == classes[size]
        counts[size] += 1
    assert counts == {4: 2, 2: 8, 0: 6}
    numerator = mul(classes[4], [1, 0, -2, 0, 1])
    denominator = power([1, 0, 1], 4)
    difference = add(denominator, scale(numerator, -1))
    assert difference == [0, 0, 0, 0, 16]
    # Cancellation deriving e^(8 J1234) from the three spin classes.
    assert mul(power(classes[0], 3), denominator) == mul([1, 0, -2, 0, 1], power(classes[2], 4))

    lower, upper = F(101, 500), F(1, 4)
    zmax = upper**2
    triangle_j_upper = zmax/(1-zmax)
    path_j_upper = zmax/(1-zmax**2)
    assert triangle_j_upper == F(1, 15)
    assert 6*triangle_j_upper**2 == F(2, 75) < 1
    assert 2*path_j_upper**2 < 1
    improvement = 3*(1-zmax)
    assert improvement == F(45, 16)
    # These rational inequalities hold throughout the interval by the
    # displayed monotone factors; no sampled coupling grid is used.
    uniform_gain_lower = 3*lower**2/(1+lower**2)
    quartic_upper = -2*lower**4/(1+upper**2)**4
    assert uniform_gain_lower > 0 and quartic_upper < 0
    endpoint = {}
    for name, t in [("critical_lower", lower), ("critical_upper", upper)]:
        z = t*t
        endpoint[name] = {
            "t": str(t), "triangle_exp_4J": exact((1+3*z)/(1-z)),
            "new_simple_response_lower": exact(3*z/(1+z)),
            "exact_tripod_gain": exact(val(gain, t)),
            "exact_one_path_gain": exact(val(one_path_gain, t)),
            "four_terminal_exp_8J1234": exact(val(numerator, t)/val(denominator, t)),
        }

    report = {
        "status": "PASS",
        "scope": "New exact cubic tripod and four-terminal star calculations; no old checker rerun and no all-scale capture or current-component occurrence probability certified.",
        "continuous_transmission_interval": [str(lower), str(upper)],
        "tripod_geometry": {"vertices": vertices, "edges": edges, "source_vertices": [1, 2, 3]},
        "tripod_partition_polynomials": {key: [str(x) for x in p] for key, p in moments.items()},
        "tripod_response": {
            "free_pair_derivative": str(response),
            "exact_gain_coefficients": [str(x) for x in gain],
            "one_path_gain_coefficients": [str(x) for x in one_path_gain],
            "excess_over_three_paths_coefficients": [str(x) for x in excess_over_three],
            "cleared_lower_gap_coefficients": [str(x) for x in lower_gap],
            "uniform_rational_gain_lower": exact(uniform_gain_lower),
            "simple_certificate_improvement_at_least": str(improvement),
            "triangle_J_upper": str(triangle_j_upper),
            "triangle_HS_squared_upper": str(6*triangle_j_upper**2),
            "path_HS_squared_upper": str(2*path_j_upper**2),
        },
        "generic_arm_identity": {
            "formula": "AB-CD=4*r1*r2*(1-r3^2)",
            "exact_nonzero_coefficients": [{"powers": list(k), "coefficient": str(v)} for k, v in sorted(determinant.items())],
            "terminal_tables_checked": 8,
            "scope": "Polynomial identity for unequal arm transmissions; analytic positive-log and hyperbolic inequalities are in TT8--TT11.",
        },
        "four_terminal_obstruction": {
            "vertices": four_vertices, "edges": four_edges,
            "terminal_class_counts": counts,
            "terminal_class_polynomials": {str(k): [str(x) for x in p] for k, p in classes.items()},
            "exp_8J1234_numerator": [str(x) for x in numerator],
            "exp_8J1234_denominator": [str(x) for x in denominator],
            "denominator_minus_numerator": [str(x) for x in difference],
            "J1234_strict_negative_upper_on_interval": exact(quartic_upper),
            "pair_only_representation": False,
        },
        "endpoint_values": endpoint,
        "analytic_inputs_not_independently_reviewed": [
            "GKS and finite zero-field CJN pair-coupling monotonicity",
            "CP determinant response theorem and its initial-coefficient scope",
            "RC all-site row bound and ell_uv<=16*V*c_u*c_v",
            "Inherited rigorous enclosure of tanh(beta_c)",
        ],
    }
    args.output.write_text(json.dumps(report, indent=2)+"\n")
    print("PASS: 16 tripod states; eight generic terminal tables; 16 four-terminal weights.")
    print("Whole-interval simple-certificate improvement >= 45/16; negative four-spin log coefficient certified.")
    print("Uniform tripod response lower: "
          f"{uniform_gain_lower} (decimal display {float(uniform_gain_lower):.12g}).")


if __name__ == "__main__":
    main()
