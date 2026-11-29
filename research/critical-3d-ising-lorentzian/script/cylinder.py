# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Reproduce the one-time-step commutator on a 3 by 3 Ising cylinder."""

from itertools import product

import numpy as np


SIDE = 3
TIME = 1
SITES = (0, 4)  # (0, 0) and (1, 1) on the transverse torus


def layer_geometry():
    spins = np.array(list(product((-1.0, 1.0), repeat=SIDE**2)))
    grid = spins.reshape(-1, SIDE, SIDE)
    right = np.roll(grid, -1, axis=1)
    up = np.roll(grid, -1, axis=2)
    # Count each of the 18 horizontal bonds once.
    horizontal = np.sum(grid * (right + up), axis=(1, 2))
    return spins, horizontal, spins @ spins.T


def full_gram(transfer, spins):
    eigenvalues, vectors = np.linalg.eigh(transfer)
    energies = -np.log(eigenvalues / eigenvalues[-1])
    vacuum = vectors[:, -1]
    evolution = (vectors * np.exp(-1j * TIME * energies)) @ vectors.T

    excited = []
    for site in SITES:
        spin = spins[:, site]
        timed_spin = evolution.conj().T @ (spin[:, None] * evolution)
        commutator = 1j * (timed_spin * spin[None, :] - spin[:, None] * timed_spin)
        state = commutator @ vacuum
        excited.append(state - np.vdot(vacuum, state) * vacuum)
    first, second = excited
    return np.array([np.vdot(first, second), np.vdot(first, first)])


def parity_gram(transfer, spins, temporal):
    # Lexicographic spin flip sends configuration j to N - 1 - j.
    half = len(spins) // 2
    same = transfer[:half, :half]
    flipped = transfer[:half, half:][:, ::-1]
    even_values, even_vectors = np.linalg.eigh(same + flipped)
    odd_values, odd_vectors = np.linalg.eigh(same - flipped)
    even_energies = -np.log(even_values / even_values[-1])
    odd_energies = -np.log(odd_values / even_values[-1])
    odd_forward = np.exp(-1j * TIME * odd_energies)
    even_backward = np.exp(1j * TIME * even_energies)

    excited = []
    for site in SITES:
        odd_even_spin = odd_vectors.T @ (spins[:half, site, None] * even_vectors)
        source = odd_even_spin[:, -1]
        # At t=i the two orders anticommute to a scalar on the vacuum.
        bond = odd_even_spin.T @ (np.exp(-odd_energies) * source)
        reverse_heat = np.exp(-even_energies) * (odd_even_spin.T @ (np.exp(odd_energies) * source))
        scalar_vacuum = np.zeros_like(bond)
        scalar_vacuum[-1] = np.tanh(temporal) + 1 / np.tanh(temporal)
        np.testing.assert_allclose(reverse_heat + bond, scalar_vacuum, atol=1e-9)
        first_order = even_backward * (odd_even_spin.T @ (odd_forward * source))
        reverse_order = odd_even_spin.T @ (odd_forward.conj() * source)
        state = 1j * (first_order - reverse_order)
        state[-1] = 0  # Subtract the vacuum in the energy basis.
        excited.append(state)
    first, second = excited
    gram = np.array([np.vdot(first, second), np.vdot(first, first)])
    lowest_energy = even_energies[-2]
    lowest_band = np.isclose(even_energies, lowest_energy, atol=1e-10, rtol=1e-10)
    lowest_weight = np.vdot(first[lowest_band], first[lowest_band]).real
    return gram, lowest_energy, lowest_weight


def main():
    spins, horizontal, vertical = layer_geometry()
    coupling = 0.221654626
    print("K_space      K_time       D_xy        Var(K_x)    E_even      weight_even")
    for spatial, temporal in [(coupling, coupling), (0.15, 0.15), (0.0, coupling)]:
        transfer = np.exp(
            spatial * (horizontal[:, None] + horizontal[None, :]) / 2
            + temporal * vertical
        )
        gram, energy, weight = parity_gram(transfer, spins, temporal)
        np.testing.assert_allclose(gram, full_gram(transfer, spins), atol=2e-11)
        np.testing.assert_allclose(gram.imag, 0.0, atol=2e-11)
        if spatial == 0:
            np.testing.assert_allclose(gram, 0.0, atol=2e-11)
        print(
            f"{spatial:.9f}  {temporal:.9f}  {gram[0].real:10.6f}  "
            f"{gram[1].real:10.6f}  {energy:10.6f}  {weight:10.6f}"
        )


if __name__ == "__main__":
    main()
