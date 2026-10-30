#!/usr/bin/env python3
"""New exact pinned-covariance gap on an open cubic edge.

Uses high-temperature edge-subset polynomials and exact Bernstein
positivity.  No previous checker is run.  Standard library only.
"""

from fractions import Fraction as F
from itertools import product
from math import comb, sqrt
from pathlib import Path
import json


LOWER = F(2043, 10000)
UPPER = F(1, 4)
GAP = F(1, 500)
BASELINE = "72fac8dfd3ce22046613bbb7708529c565556f4f"


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(*polys):
    out = [0] * max(map(len, polys))
    for p in polys:
        for i, x in enumerate(p):
            out[i] += x
    return trim(out)


def scale(p, c):
    return trim([c * x for x in p])


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def evaluate(p, t):
    result = F(0)
    for x in reversed(p):
        result = result * t + x
    return result


def bernstein(p):
    n = len(p) - 1
    c = [
        sum((F(p[j]) * comb(j, k) * LOWER ** (j - k) * (UPPER - LOWER) ** k for j in range(k, n + 1)), F(0))
        for k in range(n + 1)
    ]
    return [sum((c[k] * F(comb(i, k), comb(n, k)) for k in range(i + 1)), F(0)) for i in range(n + 1)]


def certify(name, p):
    coefficients = bernstein(p)
    assert min(coefficients) > 0, (name, min(coefficients))
    return {"name": name, "degree": len(p) - 1, "power_coefficients": p, "bernstein_coefficients": coefficients, "minimum_bernstein_coefficient": min(coefficients)}


def edge_expansion(vertices, edges):
    polynomials = {}
    for subset in range(1 << len(edges)):
        parity = 0
        for j, (a, b) in enumerate(edges):
            if (subset >> j) & 1:
                parity ^= (1 << a) | (1 << b)
        polynomials.setdefault(parity, [0] * (len(edges) + 1))[subset.bit_count()] += 1
    assert sum(sum(p) for p in polynomials.values()) == 1 << len(edges)
    return {mask: trim(p) for mask, p in polynomials.items()}


def remainder_data(vertex_count, moments):
    z = moments[0]
    n = moments[3]
    z2, n2 = mul(z, z), mul(n, n)
    denominator = mul(z2, add(z2, scale(n2, -1)))
    def moment(mask):
        return moments.get(mask, [0])
    def pair(i, j):
        return moment((1 << i) ^ (1 << j))
    def remainder(i, j):
        ai, bi, aj, bj = pair(i, 0), pair(i, 1), pair(j, 0), pair(j, 1)
        mixed = add(mul(ai, bj), mul(bi, aj))
        unmixed = add(mul(ai, aj), mul(bi, bj))
        return add(
            mul(add(z2, scale(n2, -1)), add(mul(pair(i, j), n), scale(mul(moment((1 << i) ^ (1 << j) ^ 3), z), -1))),
            mul(add(z2, n2), mixed),
            scale(mul(mul(n, z), unmixed), -2),
        )
    r = [[remainder(i, j) for j in range(vertex_count)] for i in range(vertex_count)]
    assert all(r[i][j] == [0] for i in (0, 1) for j in range(vertex_count))
    return z, n, denominator, r


def encode(x):
    if isinstance(x, F):
        return str(x)
    if isinstance(x, dict):
        return {str(k): encode(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [encode(v) for v in x]
    return x


def run():
    vertices = list(product((0, 1), repeat=3))
    edges = [(i, j) for i in range(8) for j in range(i + 1, 8) if sum(a != b for a, b in zip(vertices[i], vertices[j])) == 1 and (i, j) != (0, 1)]
    assert len(edges) == 11
    moments = edge_expansion(vertices, edges)
    z, n, denominator, r = remainder_data(8, moments)
    assert all(coefficient >= 0 for coefficient in z) and z[0] == 1
    checks = [certify("Z_minus_endpoint_numerator", add(z, scale(n, -1)))]

    # Reflection in the third coordinate exchanges the pinned endpoints.
    # Exchanging the first two coordinates swaps pairs (2,3) and (4,5).
    reflection = [i ^ 1 for i in range(8)]
    exchange = [vertices.index((v[1], v[0], v[2])) for v in vertices]
    for permutation in (reflection, exchange):
        assert all(r[i][j] == r[permutation[i]][permutation[j]] for i in range(8) for j in range(8))

    # 500 R - I on the unpinned coordinates, with common denominator D.
    scaled = [[add(scale(r[i][j], 500), scale(denominator, -int(i == j))) for j in range(8)] for i in range(8)]
    for parity in (1, -1):
        a = add(scaled[2][2], scale(scaled[2][3], parity))
        b = add(scaled[2][4], scale(scaled[2][5], parity))
        c = add(scaled[2][6], scale(scaled[2][7], parity))
        d = add(scaled[6][6], scale(scaled[6][7], parity))
        checks.extend([
            certify(f"parity_{parity}_tangential_difference", add(a, scale(b, -1))),
            certify(f"parity_{parity}_symmetric_first_diagonal", add(a, b)),
            certify(f"parity_{parity}_symmetric_second_diagonal", d),
            certify(f"parity_{parity}_symmetric_determinant", add(mul(add(a, b), d), scale(mul(c, c), -2))),
        ])

    endpoints = []
    for t in (LOWER, UPPER):
        den = evaluate(denominator, t)
        rm = [[evaluate(p, t) / den for p in row] for row in r]
        diagnostics = []
        for parity in (1, -1):
            a = rm[2][2] + parity * rm[2][3]
            b = rm[2][4] + parity * rm[2][5]
            c = rm[2][6] + parity * rm[2][7]
            d = rm[6][6] + parity * rm[6][7]
            small = (float(a + b + d) - sqrt(float(a + b - d) ** 2 + 8 * float(c) ** 2)) / 2
            diagnostics.append({"parity": parity, "antisymmetric_eigenvalue": a - b, "two_by_two_small_eigenvalue_decimal_only": small})
        endpoints.append({"t": t, "endpoint_correlation": evaluate(n, t) / evaluate(z, t), "R_off_endpoints": [row[2:] for row in rm[2:]], "spectral_orientation": diagnostics})

    # A new pendant-spin example verifies the exact null direction which
    # prevents transplantation of the core diagonal floor to arbitrary graphs.
    pendant_vertices = vertices + [(-1, 1, 0)]
    assert vertices[2] == (0, 1, 0)
    pendant_edges = edges + [(2, 8)]
    pendant_moments = edge_expansion(pendant_vertices, pendant_edges)
    pz, pn, pd, pr = remainder_data(9, pendant_moments)
    assert pz == z and pn == n and pd == denominator
    assert all(pr[i][j] == r[i][j] for i in range(8) for j in range(8))
    assert all(pr[8][j] == mul([0, 1], r[2][j]) for j in range(8))
    assert pr[8][8] == mul([0, 0, 1], r[2][2])
    null_polynomial = add(pr[8][8], scale(mul([0, 1], pr[2][8]), -2), mul([0, 0, 1], pr[2][2]))
    assert null_polynomial == [0]

    # Exact elementary constants in the analytic transfer statements.
    assert LOWER > F(1, 5)
    assert LOWER / (1 + LOWER) > F(1, 6)
    assert GAP / 6 == F(1, 3000)
    pstar = F(729, 16354)
    separator_floor = 4 * pstar * (1 - pstar) * GAP
    report = {
        "status": "PASS",
        "baseline": BASELINE,
        "interval": [LOWER, UPPER],
        "core_graph": {"vertices": vertices, "edges": edges, "pins": [0, 1], "edge_subsets": 1 << len(edges)},
        "partition_polynomial": z,
        "endpoint_numerator": n,
        "R_common_denominator": denominator,
        "R_numerators_off_endpoints": [[r[i][j] for j in range(2, 8)] for i in range(2, 8)],
        "gap": GAP,
        "pinned_covariance_difference_gap": 2 * GAP,
        "closed_edge_covariance_payment": GAP / 6,
        "acceptance": checks,
        "endpoint_diagnostics": endpoints,
        "pendant_extension": {"vertices": pendant_vertices, "edges": pendant_edges, "edge_subsets": 1 << len(pendant_edges), "attachment_vertex": 2, "new_vertex": 8, "exact_null_source": "sigma_8 - t sigma_2", "null_polynomial": null_polynomial, "lift_identity": "R_full=T R_core T^T; T adds row t e_2^T", "naive_core_diagonal_floor_quadratic": "-t^2/500"},
        "two_terminal_separator_uniform_floor": {"finite_energy_probability": pstar, "R_floor": separator_floor, "decimal_only": float(separator_floor), "scope": "A core meeting all other pieces only at the two pinned sites; maximum physical degree six and beta<=atanh(1/4)."},
        "limitations": ["The finite gap does not transfer by deleting arbitrary ambient bonds.", "Single-articulation pieces require the lifted matrix, not an unchanged core diagonal floor.", "The unrestricted cubic critical gluing problem has no supplied separator decomposition or scale-uniform remainder amplitude."]
    }
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(encode(report), indent=2) + "\n")
    print(json.dumps({"status": "PASS", "interval": list(map(str, (LOWER, UPPER))), "R_gap": str(GAP), "covariance_payment": str(GAP / 6), "positive_Bernstein_polynomials": len(checks), "highest_degree": max(check["degree"] for check in checks), "pendant_null_identity": True, "report": str(path)}, indent=2))


if __name__ == "__main__":
    run()
