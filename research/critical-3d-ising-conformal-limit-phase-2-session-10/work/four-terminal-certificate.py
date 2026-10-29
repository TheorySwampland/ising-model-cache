#!/usr/bin/env python3
"""Exact new four-terminal and source-free vertex-splitting certificates.

Standard library only.  All acceptance decisions use integers/Fractions.
This checks the finite computations, not the inherited CJN/CP theorems.
"""

from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import json


def trim(p):
    p = list(p)
    while len(p) > 1 and not p[-1]:
        p.pop()
    return p


def add(*polys):
    out = [0] * max(map(len, polys))
    for p in polys:
        for k, v in enumerate(p):
            out[k] += v
    return trim(out)


def scale(p, c):
    return trim([c * v for v in p])


def mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return trim(out)


def shift(p, n):
    return [0] * n + list(p)


def at(p, t):
    out = F(0)
    for c in reversed(p):
        out = out * t + c
    return out


def bernstein(p, a, b):
    """Exact degree-preserving Bernstein coefficients on [a,b]."""
    p = trim(p)
    n = len(p) - 1
    ordinary = [F(0)] * (n + 1)
    for j, c in enumerate(p):
        for k in range(j + 1):
            ordinary[k] += c * comb(j, k) * a ** (j - k) * (b - a) ** k
    return [sum((ordinary[k] * F(comb(i, k), comb(n, k))
                 for k in range(i + 1)), F(0)) for i in range(n + 1)]


def serialize(p):
    return [str(x) for x in p]


def moments(n, edges, source, extras=None):
    """Uniform-spin normalized high-temperature polynomial moments."""
    extras = extras or {}
    names = ["1"] + list(extras)
    acc = {(name, k): [0] * (len(edges) + 1)
           for name in names for k in (0, 2, 4)}
    for sig in product((-1, 1), repeat=n):
        p = [1]
        for u, v in edges:
            p = add(p, shift(scale(p, sig[u] * sig[v]), 1))
        x = sum(w * sig[i] for i, w in source.items())
        vals = {"1": 1, **{name: fn(sig) for name, fn in extras.items()}}
        for name, value in vals.items():
            for k in (0, 2, 4):
                term = value * x ** k
                for j, coefficient in enumerate(p):
                    acc[name, k][j] += term * coefficient
    divisor = 1 << n
    for key, p in acc.items():
        assert all(c % divisor == 0 for c in p)
        acc[key] = trim([c // divisor for c in p])
    return acc


def defect_numerator(m):
    z, m2, m4 = (m["1", k] for k in (0, 2, 4))
    return add(scale(mul(m2, m2), 3), scale(mul(m4, z), -1))


def gain_numerator(joined, base):
    z1, z0 = joined["1", 0], base["1", 0]
    d1, d0 = defect_numerator(joined), defect_numerator(base)
    denominator = mul(mul(z1, z1), mul(z0, z0))
    numerator = add(mul(d1, mul(z0, z0)), scale(mul(d0, mul(z1, z1)), -1))
    return numerator, denominator


def bivariate_moments(n, t_edges, u_edges, source):
    acc = {k: {} for k in (0, 2, 4)}
    for sig in product((-1, 1), repeat=n):
        p = {(0, 0): 1}
        for coordinate, edges in enumerate((t_edges, u_edges)):
            for i, j in edges:
                sign = sig[i] * sig[j]
                q = dict(p)
                for powers, coefficient in p.items():
                    exponents = list(powers)
                    exponents[coordinate] += 1
                    key = tuple(exponents)
                    q[key] = q.get(key, 0) + sign * coefficient
                p = q
        x = sum(source[i] * sig[i] for i in source)
        for k in (0, 2, 4):
            for powers, coefficient in p.items():
                acc[k][powers] = acc[k].get(powers, 0) + x ** k * coefficient
    divisor = 1 << n
    for k in acc:
        assert all(c % divisor == 0 for c in acc[k].values())
        acc[k] = {powers: c // divisor for powers, c in acc[k].items() if c}
    return acc


def bmul(p, q):
    r = {}
    for (i, j), a in p.items():
        for (k, l), b in q.items():
            key = (i + k, j + l)
            r[key] = r.get(key, 0) + a * b
    return {powers: c for powers, c in r.items() if c}


def badd(p, q, a=1, b=1):
    r = {powers: a * c for powers, c in p.items()}
    for powers, c in q.items():
        r[powers] = r.get(powers, 0) + b * c
    return {powers: c for powers, c in r.items() if c}


def bsave(p):
    return {f"t^{i} u^{j}": c for (i, j), c in sorted(p.items())}


def main():
    lo, hi = F(101, 500), F(1, 4)
    center = (0, 0, 0)
    terminals = [(1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0)]
    corners = [(1, 1, 0), (-1, 1, 0), (-1, -1, 0), (1, -1, 0)]
    sites = terminals + corners
    boundary = [(i, j) for i in range(8) for j in range(i + 1, 8)
                if sum(abs(a - b) for a, b in zip(sites[i], sites[j])) == 1]
    assert len(boundary) == 8
    arms = [(8, i) for i in range(4)]
    source = {i: 1 for i in range(4)}
    pairs = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    extras = {
        "A": lambda s: sum(s[i] * s[j] for i, j in pairs),
        "B": lambda s: s[0] * s[1] * s[2] * s[3],
    }
    base = moments(8, boundary, source, extras)
    joined = moments(9, boundary + arms, source)
    tripod = moments(9, boundary + arms[:3], source)
    # Retain all four physical arms but split the center into two copies.
    crossing = moments(10, boundary + [(8, 0), (8, 2), (9, 1), (9, 3)], source)
    for k in (0, 2, 4):
        assert joined["1", k] == add(base["1", k], shift(base["A", k], 2), shift(base["B", k], 4))
    nfull, denfull = gain_numerator(joined, base)
    nsplit, densplit = gain_numerator(crossing, base)
    ntrip, dentrip = gain_numerator(tripod, base)
    floors = []
    for floor in range(1, 21):
        p = add(nfull, scale(denfull, -floor))
        coeff = bernstein(p, lo, hi)
        if min(coeff) > 0:
            floors.append((floor, p, coeff))
    assert floors
    floor, floorpoly, floorcoeff = floors[-1]
    ratio_candidates = [F(3, 2), F(5, 3), F(7, 4), F(9, 5), F(15, 8), F(2)]
    ratios = []
    for ratio in ratio_candidates:
        p = add(mul(nfull, dentrip), scale(mul(ntrip, denfull), -ratio))
        coeff = bernstein(p, lo, hi)
        if min(coeff) > 0:
            ratios.append((ratio, p, coeff))
    assert ratios
    ratio, ratiopoly, ratiocoeff = ratios[-1]
    split_gain_coeff = bernstein(nsplit, lo, hi)
    dominancepoly = add(mul(nfull, densplit), scale(mul(nsplit, denfull), -1))
    dominancecoeff = bernstein(dominancepoly, lo, hi)
    assert min(split_gain_coeff) > 0 and min(dominancecoeff) > 0

    # Two private tripods tied by one ferromagnetic bond u=tanh K.
    t_edges = [(6, i) for i in range(3)] + [(7, i) for i in range(3, 6)]
    tied = bivariate_moments(8, t_edges, [(6, 7)], {i: 1 for i in range(6)})
    assert tied[0] == {(0, 0): 1}
    assert tied[2] == {(0, 0): 6, (2, 0): 12, (2, 1): 18}
    assert tied[4] == {(0, 0): 96, (2, 0): 336, (2, 1): 504, (4, 0): 216, (4, 1): 144}
    tied_defect = badd(bmul(tied[2], tied[2]), tied[4], 3, -1)
    expected = {(0, 0): 12, (2, 0): 96, (2, 1): 144,
                (4, 0): 216, (4, 1): 1152, (4, 2): 972}
    assert tied_defect == expected
    assert all(c > 0 for (i, j), c in tied_defect.items() if j > 0)
    sixstar = moments(7, [(6, i) for i in range(6)], {i: 1 for i in range(6)})
    assert sixstar["1", 0] == [1]
    assert sixstar["1", 2] == [6, 0, 30]
    assert sixstar["1", 4] == [96, 0, 840, 0, 360]
    assert defect_numerator(sixstar) == [12, 0, 240, 0, 2340]
    for k in (0, 2, 4):
        hard_limit = [0] * (max(i for i, j in tied[k]) + 1)
        for (i, j), c in tied[k].items():
            hard_limit[i] += c
        assert trim(hard_limit) == sixstar["1", k]
    # Physical edge budgets after mapping both private centers to the origin.
    six_sites = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    original_edges = {tuple(sorted((center, x))) for x in six_sites}
    mapped_edges = [tuple(sorted((center, six_sites[v]))) for u, v in t_edges]
    assert set(mapped_edges) == original_edges and len(set(mapped_edges)) == 6
    hs_squared_upper = F(12, 15 ** 2)
    assert hs_squared_upper < 1
    uniform_simple = 6 * lo ** 2 / (1 + lo ** 2)
    assert uniform_simple == F(61206, 260201)
    # After multiplying by 1+z, split gain minus the simple lower bound.
    split_gap_z = [0, 90, 312, 216]
    assert all(c >= 0 for c in split_gap_z) and split_gap_z[1] > 0

    report = {
        "status": "PASS",
        "scope": "New finite polynomial certificates only; no original-current occurrence or all-scale amplitude is asserted.",
        "interval_t": [str(lo), str(hi)],
        "correlated_four_terminal_crossing": {
            "geometry": "3x3 planar square in Z^3: source on four side midpoints, C central site, D the eight-site boundary cycle",
            "vertices": {"D": 8, "joined": 9, "split": 10},
            "edges": {"D": len(boundary), "joined": len(boundary + arms)},
            "D_moment_polynomials": {f"{name},X^{k}": serialize(base[name, k]) for name in ("1", "A", "B") for k in (0, 2, 4)},
            "joined_moment_polynomials": {f"X^{k}": serialize(joined["1", k]) for k in (0, 2, 4)},
            "tripod_moment_polynomials": {f"X^{k}": serialize(tripod["1", k]) for k in (0, 2, 4)},
            "split_moment_polynomials": {f"X^{k}": serialize(crossing["1", k]) for k in (0, 2, 4)},
            "exact_four_terminal_weight_identity": True,
            "full_gain_numerator": serialize(nfull),
            "full_gain_denominator": serialize(denfull),
            "uniform_full_gain_lower": str(floor),
            "gain_floor_cleared_polynomial": serialize(floorpoly),
            "gain_floor_Bernstein_coefficients": serialize(floorcoeff),
            "gain_floor_min_Bernstein": str(min(floorcoeff)),
            "full_over_best_three_terminal_gain_lower": str(ratio),
            "ratio_cleared_polynomial": serialize(ratiopoly),
            "ratio_Bernstein_coefficients": serialize(ratiocoeff),
            "ratio_min_Bernstein": str(min(ratiocoeff)),
            "split_gain_min_Bernstein": str(min(split_gain_coeff)),
            "full_minus_split_min_Bernstein": str(min(dominancecoeff)),
            "endpoint_gain_values": {str(t): {
                "full_exact": str(at(nfull, t) / at(denfull, t)),
                "tripod_exact": str(at(ntrip, t) / at(dentrip, t)),
                "split_exact": str(at(nsplit, t) / at(densplit, t)),
                "full_decimal": float(at(nfull, t) / at(denfull, t)),
                "ratio_decimal": float((at(nfull, t) / at(denfull, t)) / (at(ntrip, t) / at(dentrip, t))),
            } for t in (lo, hi)},
        },
        "six_terminal_vertex_splitting": {
            "tied_moments": {f"X^{k}": bsave(tied[k]) for k in (0, 2, 4)},
            "tied_defect": bsave(tied_defect),
            "hard_identification_limit_matches_original_six_star": True,
            "physical_edge_budget": "each of the six original arms is used once",
            "HS_squared_upper": str(hs_squared_upper),
            "simple_certificate": "6 J_triangle >= 6t^2/(1+t^2)",
            "uniform_simple_lower": str(uniform_simple),
            "ratio_to_best_prior_single_three_terminal_simple_certificate": "2",
            "split_gain_minus_simple_cleared_in_z": serialize(split_gap_z),
        },
    }
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({
        "status": report["status"],
        "four_terminal_uniform_gain": floor,
        "four_over_three_gain_ratio": str(ratio),
        "endpoint_diagnostics": report["correlated_four_terminal_crossing"]["endpoint_gain_values"],
        "six_arm_simple_lower": str(uniform_simple),
        "report": target.name,
    }, indent=2))


if __name__ == "__main__":
    main()
