# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3", "scipy>=1.13,<2"]
# ///
"""Measure the centered Lorentzian commutator between four disjoint magnetic sources."""

import argparse

import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh

from energy_window import Cylinder, bump, dense_blocks
from pair_threshold import normalize, shapes


def step_up(x):
    x = np.asarray(x, dtype=float)
    out = np.zeros_like(x)
    out[x >= 1] = 1
    inside = (x > 0) & (x < 1)
    u = x[inside]
    a, b = np.exp(-1 / u), np.exp(-1 / (1 - u))
    out[inside] = a / (a + b)
    return out


def window(energy):
    return step_up((energy - 4.025) / .075) * step_up((4.715 - energy) / .035)


def dense_readout(cylinder, radius, layers):
    (od, vo), (ev, ve) = dense_blocks(cylinder)
    odd_energy = -radius * np.log(np.maximum(od / ev[-1], 1e-300))
    even_energy = -radius * np.log(np.maximum(ev / ev[-1], 1e-300))
    # Each layer matrix has an odd row and an even column.
    raw = [vo.T @ (layer[:, None] * ve) for layer in layers]
    diff = odd_energy[:, None] - even_energy[None, :]
    raise_oe = [block * window(diff) for block in raw]
    raise_eo = [block.T * window(-diff.T) for block in raw]
    one = [v[:, -1] for v in raise_oe]
    a, b, c, d = one
    up = (raise_eo[1] @ a) @ (raise_eo[2] @ d)
    down = (raise_oe[2].T @ a) @ (raise_oe[1].T @ d)
    centered = up - down - (b @ c) * (a @ d)
    phase = [1, 1j, 1, 1]
    def pair(i, j):
        return phase[j] * (phase[i] * (raise_eo[i] @ one[j])
                           + np.conj(phase[i]) * (raise_oe[i].T @ one[j]))

    words = [((0, 1), 1), ((1, 0), -1)]
    for index in (2, 3):
        words = [(word + (index,), sign) for word, sign in words] + [
            ((index,) + word, -sign) for word, sign in words]
    nested = -1j * sum(sign * np.vdot(pair(j, i), pair(k, l)) for (i, j, k, l), sign in words)
    np.testing.assert_allclose(nested.imag, 0, atol=1e-12)
    return centered, nested.real


def measure(radius, beta):
    width = radius // 2
    cylinder = Cylinder(radius, beta, beta, width=width, periodic=False)
    plane, _, _ = shapes(radius, width)
    factor = normalize(cylinder, radius, plane)
    x, y = np.indices((radius, width), dtype=float)
    x = (x - (radius - 1) / 2) / radius
    y = (y - (width - 1) / 2) / radius
    probes = [bump(((x - i * .25) / .21) ** 2) * bump(((y - j * .14) / .12) ** 2)
              for i, j in ((-1, -1), (1, -1), (-1, 1), (1, 1))]
    assert all(p.sum() > 0 for p in probes) and np.all(np.count_nonzero(probes, axis=0) <= 1)
    layers = [factor * cylinder.layer(p) for p in probes]
    start = layers[0] * cylinder.vacuum
    op = LinearOperator((start.size, start.size), matvec=lambda v: cylinder.step(v, -1), dtype=float)
    eig, vec = eigsh(op, k=1, which="LA", v0=start, tol=1e-13)
    state = vec[:, 0]
    residual = np.linalg.norm(op @ state - eig[0] * state)
    assert residual < 2e-11
    m, e = -radius * np.log(eig[0]), radius * cylinder.gap
    if e <= 2 * 4.715:
        raise ValueError("the even spectrum reaches the two-creation band for this sample")
    legs = [window(m) * (state @ (layer * cylinder.vacuum)) for layer in layers]
    np.testing.assert_allclose(legs, np.full(4, legs[0]), rtol=1e-9, atol=1e-12)
    answer = -2 * np.prod(legs)
    nested = -4 * answer
    if cylinder.sites <= 10:
        direct, direct_nested = dense_readout(cylinder, radius, layers)
        np.testing.assert_allclose(answer, direct, rtol=2e-10, atol=2e-12)
        np.testing.assert_allclose(nested, direct_nested, rtol=2e-10, atol=2e-12)
    else:
        direct, direct_nested = np.nan, np.nan
    return m, e, legs[0] ** 2, answer, direct, residual, nested, direct_nested


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--radius", type=int, nargs="+", choices=(5, 6, 7), default=(5, 6, 7))
    parser.add_argument("--beta", type=float, default=.221654626)
    args = parser.parse_args()
    print("R beta odd even vacuum_leg_weight centered_commutator dense_readout odd_residual "
          "nested dense_nested", flush=True)
    for r in args.radius:
        print(r, args.beta, *(f"{v:.10g}" for v in measure(r, args.beta)), flush=True)


if __name__ == "__main__":
    main()
