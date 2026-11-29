# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3", "scipy>=1.13,<2"]
# ///
"""Ordered-energy sign for disjoint spin strips on a finite Ising cylinder."""

import argparse
from dataclasses import dataclass

import numpy as np
from scipy.linalg import eigh_tridiagonal

from energy_window import Cylinder, dense_blocks, strip_source, translated_indices


ALPHA = 1 / 8
POWER = 6


def energies(nodes, radius):
    if np.min(nodes) < -2e-12 or np.max(nodes) > 1 + 2e-12:
        raise ValueError("normalized transfer spectrum outside [0, 1]")
    with np.errstate(divide="ignore"):
        return -radius * np.log(np.clip(nodes, 0, 1))


def gaussian_pulse(energy):
    return np.exp(-ALPHA * energy**2)


@dataclass
class SpectralRule:
    nodes: np.ndarray
    weights: np.ndarray
    basis: np.ndarray
    rotation: np.ndarray
    amplitudes: np.ndarray

    def apply(self, multiplier):
        return self.basis.T @ (self.rotation @ (self.amplitudes * multiplier))


def spectral_rule(step, source, order):
    """Lanczos quadrature and vector functional calculus from the same source."""
    norm = np.linalg.norm(source)
    if norm == 0:
        raise ValueError("spectral rule needs a nonzero source")
    basis = np.zeros((order, source.size))
    basis[0] = source / norm
    diagonal = []
    off_diagonal = []
    for k in range(order):
        residual = step(basis[k])
        diagonal.append(basis[k] @ residual)
        residual -= diagonal[k] * basis[k]
        if k:
            residual -= off_diagonal[-1] * basis[k - 1]
        residual -= basis[: k + 1].T @ (basis[: k + 1] @ residual)
        beta = np.linalg.norm(residual)
        if k + 1 == order or beta < 2e-14:
            break
        off_diagonal.append(beta)
        basis[k + 1] = residual / beta
    nodes, rotation = eigh_tridiagonal(diagonal, off_diagonal)
    amplitudes = norm * rotation[0]
    return SpectralRule(nodes, amplitudes**2, basis[: len(diagonal)], rotation, amplitudes)


def remove_coarse_average(cylinder, radius, state):
    side = cylinder.side
    counts = np.bincount(np.arange(-radius, radius + 1) % side, minlength=side)
    weights = np.outer(counts, counts) / (2 * radius + 1) ** 2
    indices = [(w, translated_indices(cylinder, *d)) for d, w in np.ndenumerate(weights) if w]

    def average(vector):
        return sum(w * vector[move] for w, move in indices)

    return state - average(average(state))


def wick_integral(left_energy, left_weight, right_energy, right_weight):
    incoming = gaussian_pulse(right_energy)[None, :]
    outgoing = gaussian_pulse(left_energy[:, None] + right_energy[None, :])
    integrand = outgoing * (outgoing - incoming) * (1 - incoming) ** POWER
    return left_weight @ integrand @ right_weight


def momentum_sources(cylinder, normalizer, strip):
    side = cylinder.side
    x, y = np.indices((side, side))
    transform = np.fft.fft2(strip)
    sources = []
    for k in np.ndindex(side, side):
        angle = 2 * np.pi * (k[0] * x + k[1] * y) / side
        projected_strip = (np.exp(1j * angle) * transform[k]).real / side**2
        # With real transfer, k and -k have equal spectral measures. The real
        # part of their complex source carries half of one measure for k != -k.
        if (2 * k[0]) % side or (2 * k[1]) % side:
            projected_strip *= np.sqrt(2)
        source = normalizer * cylinder.layer(projected_strip) * cylinder.vacuum
        if np.linalg.norm(source) > 1e-13:
            sources.append((np.array(k), source))
    return sources


def wick_by_momentum(side, radius, packets):
    total = 0.0
    filtered = 0.0
    shifts = np.arange(-radius, radius + 1)
    for k, x, wx in packets:
        for l, y, wy in packets:
            phase = 2 * np.pi * (k[0] - l[0]) * radius / side
            pair = (1 + np.cos(phase)) * wick_integral(x, wx, y, wy)
            total += pair
            momentum = 2 * np.pi * (k + l) / side
            mean = np.exp(1j * shifts[:, None] * momentum).mean(axis=0).prod()
            filtered += (1 - abs(mean) ** 2) * pair
    return total, filtered


def measure(cylinder, radius, orders):
    normalizer, strip = strip_source(cylinder, radius)
    shifted = np.roll(strip, radius, axis=0)
    assert not np.any(strip * shifted)
    a = normalizer * cylinder.layer(shifted)
    b = normalizer * cylinder.layer(strip)
    incident = b * cylinder.vacuum
    trial = a * incident
    trial -= (trial @ cylinder.vacuum) * cylinder.vacuum
    trials = (trial, remove_coarse_average(cylinder, radius, trial))
    sources = momentum_sources(cylinder, normalizer, strip)
    odd = lambda v: cylinder.step(v, -1)
    even = lambda v: cylinder.step(v, 1)
    results = []
    for order in orders:
        middle = spectral_rule(odd, incident, order)
        g = gaussian_pulse(energies(middle.nodes, radius))
        right = a * middle.apply((1 - g) ** POWER)
        right_g = a * middle.apply(g * (1 - g) ** POWER)
        scores = []
        for source in trials:
            final = spectral_rule(even, source, order)
            f = gaussian_pulse(energies(final.nodes, radius))
            scores.append(final.apply(f**2) @ right - final.apply(f) @ right_g)
        packets = []
        for k, source in sources:
            rule = spectral_rule(odd, source, order)
            packets.append((k, energies(rule.nodes, radius), rule.weights))
        wick = wick_by_momentum(cylinder.side, radius, packets)
        assert max(wick) <= 1e-14
        results.append(np.array([*scores, *wick]))

    dense_error = np.nan
    if cylinder.side == 3:
        (odd_nodes, vo), (even_nodes, ve) = dense_blocks(cylinder)
        eo = energies(odd_nodes / even_nodes[-1], radius)
        ee = energies(even_nodes / even_nodes[-1], radius)
        z = gaussian_pulse(eo)[None, :]
        w = gaussian_pulse(ee)[:, None]
        kernel = (ve.T @ (a[:, None] * vo)) * w * (w - z) * (1 - z) ** POWER
        ref = [(source @ ve) @ kernel @ (vo.T @ incident) for source in trials]
        wick = 0.0
        for signed_sum in (a + b, a - b):
            weights = (vo.T @ (signed_sum * cylinder.vacuum)) ** 2 / 2
            wick += wick_integral(eo, weights, eo, weights) / 2
        ref.append(wick)
        dense_packets = [(k, eo, (vo.T @ source) ** 2) for k, source in sources]
        wick_full, wick_filtered = wick_by_momentum(cylinder.side, radius, dense_packets)
        np.testing.assert_allclose(wick, wick_full, rtol=0, atol=1e-12)
        ref.append(wick_filtered)
        dense_error = np.max(np.abs(np.asarray(ref) - results[-1]))
        np.testing.assert_allclose(ref, results[-1], rtol=0, atol=1e-9)
    if np.all(cylinder.diagonal == 1):
        np.testing.assert_allclose(results[-1][:2], results[-1][2:], rtol=0, atol=1e-12)
    return *results[-1], np.max(np.abs(results[0] - results[-1])), dense_error


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", type=int, required=True, choices=(3, 4))
    parser.add_argument("--spatial", type=float, default=0.221654626)
    parser.add_argument("--temporal", type=float, default=0.221654626)
    parser.add_argument("--orders", type=int, nargs=2, default=(24, 48))
    args = parser.parse_args()
    if not 2 <= args.orders[0] < args.orders[1]:
        parser.error("Lanczos orders must increase and start at 2 or higher")
    cylinder = Cylinder(args.side, args.spatial, args.temporal)
    print("L R beta_s beta_t native native_Q matched_gaussian gaussian_Q order_change dense_error")
    for radius in (1, 2):
        result = measure(cylinder, radius, args.orders)
        print(args.side, radius, args.spatial, args.temporal, *(f"{v:.10g}" for v in result), flush=True)


if __name__ == "__main__":
    main()
