# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Exact integer checks of the first imaginary-time commutator on open strips."""

from fractions import Fraction
from itertools import product

import numpy as np


def check(rows, cols, space_pair, time_pair):
    # Each pair (u,v) specifies e^(-2 beta) = v/u.
    us, vs = space_pair
    ut, vt = time_pair
    vertices = rows * cols
    config = np.array(list(product((1, -1), repeat=vertices)), dtype=int)
    bonds = []
    for i, j in np.ndindex(rows, cols):
        site = i * cols + j
        if i + 1 < rows:
            bonds.append((site, site + cols))
        if j + 1 < cols:
            bonds.append((site, site + 1))
    defects = sum((config[:, i] != config[:, j]).astype(int) for i, j in bonds)
    pos = np.array([us ** (len(bonds) - int(n)) * vs ** int(n) for n in defects], dtype=object)
    neg = np.array([vs ** (len(bonds) - int(n)) * us ** int(n) for n in defects], dtype=object)
    kpos = kneg = np.array([[1]], dtype=object)
    for _ in range(vertices):
        kpos = np.kron(kpos, [[ut, vt], [vt, ut]])
        kneg = np.kron(kneg, [[ut, -vt], [-vt, ut]])
    cost_k = (ut**2 - vt**2) ** vertices
    cost_s = (us * vs) ** len(bonds)
    z0 = config[:, 0].astype(object)
    zy = config[:, cols - 1].astype(object)
    numerator = (kpos * z0[None, :]) @ kneg
    denominator = cost_k
    for n in range(1, cols + 1):
        comm = numerator * (zy[None, :] - zy[:, None])
        if n == cols:
            break
        assert not np.any(comm)
        numerator = kpos @ (pos[:, None] * numerator * neg[None, :]) @ kneg
        denominator *= cost_s * cost_k
    a = Fraction(us**2 - vs**2, 2 * us * vs)
    b = Fraction(2 * ut * vt, ut**2 - vt**2)
    coefficient = 2 * b * (a * b) ** (cols - 1)
    expected = (coefficient * denominator) ** 2
    assert expected.denominator == 1
    assert np.array_equal(comm @ comm, expected.numerator * np.eye(len(zy), dtype=object))
    # In the unsymmetrised B S basis the half-layer D cancels everywhere.
    ordinary = kpos * pos[None, :]
    ids = np.arange(len(zy))
    twisted = kpos[:, ids ^ (1 << (vertices - 1))] * pos[None, :]
    for site in range(1, cols):
        time_flip = kpos[:, ids ^ (1 << (vertices - 1 - site))] * pos[None, :]
        same_spin = config[:, site - 1] == config[:, site]
        space_flip = np.where(same_spin, vs**2, us**2).astype(object)
        twisted = (time_flip * space_flip[None, :]) @ twisted
    lhs = comm @ np.linalg.matrix_power(ordinary, cols)
    distance = cols - 1
    lhs *= (-1) ** distance * coefficient.denominator * (us * vs) ** distance
    rhs = twisted * denominator * coefficient.numerator
    assert np.array_equal(lhs, rhs)
    print(f"{rows}x{cols}  n={cols}  C^2={coefficient**2} I  bond flips={2 * cols - 1}")


if __name__ == "__main__":
    check(2, 2, (2, 1), (2, 1))
    check(2, 3, (2, 1), (2, 1))
    check(1, 5, (2, 1), (2, 1))
    check(2, 3, (3, 1), (2, 1))
