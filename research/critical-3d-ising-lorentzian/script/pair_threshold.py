# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3", "scipy>=1.13,<2"]
# ///
"""Lowest magnetic pair and the first even level at fixed free-cylinder aspect."""

import argparse

import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh

from energy_window import Cylinder, bump, dense_blocks


def normalize(cylinder, radius, plane):
    layer = cylinder.layer(plane) * cylinder.vacuum
    time = np.arange(-radius, radius + 1)
    weights = bump((time / (0.5 * radius)) ** 2)
    time = time[weights > 0]
    weights = weights[weights > 0]
    moment = []
    state = layer.copy()
    for _ in range(time[-1] - time[0] + 1):
        moment.append(layer @ state)
        state = cylinder.step(state, -1)
    lag = np.abs(time[:, None] - time)
    variance = weights @ np.array(moment)[lag] @ weights
    return radius / np.sqrt(variance)


def shapes(radius, width):
    x, y = np.indices((radius, width), dtype=float)
    x = (x - (radius - 1) / 2) / radius
    y = (y - (width - 1) / 2) / radius
    plane = bump((x / 0.5) ** 2) * bump((y / 0.25) ** 2)
    shape = bump(((x + 0.25) / 0.21) ** 2) * bump((y / 0.24) ** 2)
    assert shape.sum() > 0 and not np.any(shape * shape[::-1])
    return plane, shape, shape[::-1]


def measure(radius, beta):
    width = radius // 2
    cylinder = Cylinder(radius, beta, beta, width=width, periodic=False)
    plane, shape_a, shape_b = shapes(radius, width)
    factor = normalize(cylinder, radius, plane)
    a, b = (factor * cylinder.layer(probe) for probe in (shape_a, shape_b))
    incident = a * cylinder.vacuum
    odd = LinearOperator((incident.size, incident.size), matvec=lambda v: cylinder.step(v, -1), dtype=float)
    values, vectors = eigsh(odd, k=1, which="LA", v0=incident, tol=1e-13)
    first = vectors[:, 0]
    residual = np.linalg.norm(odd @ first - values[0] * first)
    assert residual < 2e-11
    mag_a = (first @ incident) ** 2
    mag_b = (first @ (b * cylinder.vacuum)) ** 2
    np.testing.assert_allclose(mag_a, mag_b, rtol=1e-10, atol=1e-12)
    odd_gap = -radius * np.log(values[0])
    even_gap = radius * cylinder.gap
    pair_weight = 2 * mag_a * mag_b
    even_trial = a * b * cylinder.vacuum
    even_trial -= (cylinder.vacuum @ even_trial) * cylinder.vacuum
    even_weight = (cylinder.excited @ even_trial) ** 2
    dense_error = np.nan
    if cylinder.sites <= 10:
        (od, vo), (ev, _) = dense_blocks(cylinder)
        pair = 2 * (vo[:, -1] @ incident * (vo[:, -1] @ (b * cylinder.vacuum))) ** 2
        expected = [-radius * np.log(od[-1] / ev[-1]), -radius * np.log(ev[-2] / ev[-1]), pair]
        dense_error = np.max(abs(np.array(expected) - [odd_gap, even_gap, pair_weight]))
        assert dense_error < 1e-10
    return (width, odd_gap, 2 * odd_gap, even_gap, even_gap - 2 * odd_gap, mag_a,
            mag_a / (incident @ incident), pair_weight, even_weight, residual, dense_error)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--radius", type=int, nargs="+", choices=(4, 5, 6, 7), default=(4, 5, 6))
    parser.add_argument("--beta", type=float, default=0.221654626)
    args = parser.parse_args()
    print("R width beta odd two_odd even scaled_excess magnetic_weight magnetic_fraction wick_pair_weight first_even_weight residual dense_error", flush=True)
    for radius in args.radius:
        width, *values = measure(radius, args.beta)
        print(radius, width, args.beta, *(f"{v:.10g}" for v in values), flush=True)


if __name__ == "__main__":
    main()
