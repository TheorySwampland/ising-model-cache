# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Exact free-box partition functions for two parallel staircases of bond flips."""

from fractions import Fraction

import numpy as np


def check(distance, separation, u=2, v=1):
    # Integer pair weights (u,v) for equal and unequal neighbours.
    nx, nt = distance + 1, distance + 2
    sites = nx * nt
    ids = np.arange(2**sites)
    bits = (ids[:, None] >> np.arange(sites)) & 1
    ordinary = np.ones(len(ids), dtype=object)
    twisted = ordinary.copy()
    for x, t in np.ndindex(nx, nt):
        i = x * nt + t
        for j, flipped in (
            (i + nt if x + 1 < nx else None, t == x + 1),
            (i + 1 if t + 1 < nt else None, t == x),
        ):
            if j is None:
                continue
            equal = bits[:, i] == bits[:, j]
            ordinary *= np.where(equal, u, v)
            twisted *= np.where(equal ^ flipped, u, v)

    def propagate(left):
        state = left.copy()
        for y in range(separation):
            for bit in range(sites):
                pair = state.reshape(-1, 2, 1 << bit)
                first = pair[:, 0, :].copy()
                second = pair[:, 1, :].copy()
                pair[:, 0, :] = u * first + v * second
                pair[:, 1, :] = v * first + u * second
            if y + 1 < separation:
                state *= ordinary
        return state

    clean = propagate(ordinary)
    changed = propagate(twisted)
    z0 = int(ordinary @ clean)
    z1 = int(twisted @ clean)
    assert z1 == int(ordinary @ changed)
    z12 = int(twisted @ changed)
    single = Fraction(z1, z0)
    both = Fraction(z12, z0)
    connected = both - single**2
    tstar = Fraction(u - v, u + v)
    theta = (1 - tstar**4) / (1 + tstar**4)
    assert 0 < connected <= both <= theta ** (2 * (distance + 1))
    assert single <= theta ** (distance + 1)
    print(distance, separation, float(single), float(both), float(connected))


if __name__ == "__main__":
    for d in (1, 2):
        check(d, 6 * (d + 1))
