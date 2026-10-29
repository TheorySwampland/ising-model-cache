#!/usr/bin/env python3
"""Finite rational checks for entropy-controlled-boundary-stencils.md.

This is a certificate checker for the listed finite stencils only.  The
all-size prefix-sum argument, the FSS Gaussian-domination input, DLR,
entropy transfer, and the critical scaling problem remain mathematical
arguments outside this checker.  No floating point or external package
is used.  Run with `uv run --offline python boundary-stencil-certificate.py`.
"""

from fractions import Fraction as F
from itertools import product
import json


def add_edge(flow, tail, head, value):
    if not value:
        return
    if tail > head:
        tail, head, value = head, tail, -value
    edge = (tail, head)
    flow[edge] = flow.get(edge, F(0)) + value
    if not flow[edge]:
        del flow[edge]


def tile_flow(width, height, depth, q):
    """ES6--ES8; q is a rational, zero-sum source on the base tile."""
    assert 1 <= width <= depth and 1 <= height <= depth
    assert sum(q.values(), F(0)) == 0
    means = {
        j: sum((q[i, j] for i in range(width)), F(0)) / width
        for j in range(height)
    }
    horizontal = {}
    for j in range(height):
        prefix = F(0)
        for i in range(width - 1):
            prefix += q[i, j] - means[j]
            horizontal[i, j] = prefix
    vertical = {}
    prefix = F(0)
    for j in range(height - 1):
        prefix += means[j]
        vertical[j] = prefix

    flow = {}
    for z in range(depth):
        for (i, j), value in horizontal.items():
            add_edge(flow, (i, j, z), (i + 1, j, z), value / depth)
        for j, value in vertical.items():
            for i in range(width):
                add_edge(flow, (i, j, z), (i, j + 1, z), value / depth)
    for (i, j), value in q.items():
        for z in range(depth - 1):
            add_edge(
                flow, (i, j, z), (i, j, z + 1),
                F(depth - 1 - z, depth) * value,
            )
    return flow


def divergence(flow):
    result = {}
    for (tail, head), value in flow.items():
        result[tail] = result.get(tail, F(0)) + value
        result[head] = result.get(head, F(0)) - value
    return {x: v for x, v in result.items() if v}


def dot_maps(left, right):
    return sum((value * right.get(key, F(0)) for key, value in left.items()), F(0))


def psd_by_exact_schur(matrix):
    """Exact LDL/Schur test, including the necessary zero-pivot condition."""
    a = [row[:] for row in matrix]
    n = len(a)
    assert all(a[i][j] == a[j][i] for i in range(n) for j in range(n))
    positive_pivots = 0
    zero_pivots = 0
    for i in range(n):
        pivot = a[i][i]
        assert pivot >= 0, ("negative pivot", i, str(pivot))
        if not pivot:
            assert all(a[i][j] == 0 for j in range(i + 1, n)), (
                "zero pivot with a nonzero row", i
            )
            zero_pivots += 1
            continue
        positive_pivots += 1
        for j in range(i + 1, n):
            for k in range(j, n):
                a[j][k] -= a[j][i] * a[i][k] / pivot
                a[k][j] = a[j][k]
        for j in range(i + 1, n):
            a[j][i] = a[i][j] = F(0)
    return {"positive_pivots": positive_pivots, "zero_pivots": zero_pivots}


def check_stencil(width, height, depth):
    vertices = list(product(range(width), range(height)))
    last = vertices[-1]
    basis = []
    flows = []
    largest_energy = F(0)
    for x in vertices[:-1]:
        q = {v: F(0) for v in vertices}
        q[x], q[last] = F(1), F(-1)
        flow = tile_flow(width, height, depth, q)
        expected = {(i, j, 0): value for (i, j), value in q.items() if value}
        assert divergence(flow) == expected
        largest_energy = max(largest_energy, dot_maps(flow, flow))
        basis.append(q)
        flows.append(flow)

    factor = F(depth - 1, 2)
    slack = [
        [factor * dot_maps(qi, qj) - dot_maps(fi, fj)
         for qj, fj in zip(basis, flows)]
        for qi, fi in zip(basis, flows)
    ]
    pivots = psd_by_exact_schur(slack)
    return {
        "tile": [width, height],
        "depth": depth,
        "zero_sum_dimension": len(basis),
        "divergence_verified_on_basis": True,
        "energy_factor": str(factor),
        "largest_basis_energy": str(largest_energy),
        "gram_slack_psd": True,
        **pivots,
    }


def main():
    for n in range(1, 13):
        assert sum((F(a * (n - a), n) for a in range(1, n)), F(0)) == F(n*n - 1, 6)
        vertical = sum((F(a*a, n*n) for a in range(1, n)), F(0))
        assert vertical == F((n - 1) * (2*n - 1), 6*n)
        assert vertical + F(n*n - 1, 6*n) == F(n - 1, 2)

    layouts = [(1, 1, 1), (1, 2, 2), (2, 2, 2), (2, 3, 3), (3, 3, 3), (2, 2, 4), (3, 4, 4)]
    results = [check_stencil(*layout) for layout in layouts]

    beta_upper = F(1531, 6000)
    assert 3 * beta_upper == F(1531, 2000)

    # ES31: a rational instance of the exact two-spin obstruction.
    t, u = F(1, 5), F(1, 2)
    covariance = t * (1 - u*u) / (1 - t*t*u*u)
    magnetization = u * (1 - t*t) / (1 - t*t*u*u)
    off_diagonal = t - covariance
    determinant = -off_diagonal * off_diagonal
    assert off_diagonal > 0 and determinant < 0

    print(json.dumps({
        "status": "PASS",
        "arithmetic": "fractions.Fraction; no floating point",
        "scope": "Listed finite divergence and Gram certificates only; all-size proof and Ising inputs are in the note.",
        "scalar_identity_sizes": [1, 12],
        "stencils": results,
        "six_face_energy_factor": "3*(ell-1)",
        "critical_parameter_upper_input": str(beta_upper),
        "subgaussian_factor_upper": "1531/2000*(ell-1)",
        "two_spin_loewner_obstruction": {
            "tanh_J": str(t), "tanh_h2": str(u),
            "tanh_h1": str(-t*u),
            "covariance_12": str(covariance),
            "mean_spin_2": str(magnetization),
            "difference_off_diagonal": str(off_diagonal),
            "difference_determinant": str(determinant),
        },
    }, indent=2))


if __name__ == "__main__":
    main()
