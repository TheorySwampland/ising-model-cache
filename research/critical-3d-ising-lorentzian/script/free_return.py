# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3", "scipy>=1.13,<2"]
# ///
"""Disjoint spin return on a free cylinder embedded in the cubic lattice."""

import argparse

import numpy as np
from scipy.special import expit

from energy_sign import POWER, energies, gaussian_pulse, spectral_rule, wick_integral
from energy_window import Cylinder, FINAL, MIDDLE, bump, dense_blocks, pulse


def sources(cylinder, radius):
    axis = np.arange(-radius, radius + 1)
    square = axis[:, None] ** 2 + axis[None, :] ** 2
    # The full-lattice positive bump has this l1 mass, an upper bound on its
    # standard deviation in the original infinite-volume state.
    mass = bump(square / radius**2).sum() * bump((axis / radius) ** 2).sum()
    x, y = np.indices((cylinder.side,) * 2)
    x -= (cylinder.side - 1 - radius) // 2
    y -= (cylinder.side - 1) // 2
    transverse = bump((y / radius) ** 2)
    shape_b = bump((x / (0.4 * radius)) ** 2) * transverse
    shape_a = bump(((x - radius) / (0.4 * radius)) ** 2) * transverse
    assert not np.any(shape_a * shape_b)
    return radius * cylinder.layer(shape_a) / mass, radius * cylinder.layer(shape_b) / mass


def ordered_parts(matrix, final_nodes, odd_nodes, radius):
    final = gaussian_pulse(energies(final_nodes, radius))[:, None]
    middle = gaussian_pulse(energies(odd_nodes, radius))[None, :]
    values = matrix * final * (final - middle) * (1 - middle) ** POWER
    outgoing = final_nodes[:, None]
    incoming = odd_nodes[None, :]
    down = outgoing > incoming
    # A fixed smooth step in y-u, from 1/4 to 1/2 in scaled energy.
    gap = radius * (np.log(np.maximum(outgoing, 1e-300)) - np.log(np.maximum(incoming, 1e-300)))
    t = np.clip(4 * gap - 1, 0, 1)
    with np.errstate(divide="ignore"):
        step = expit(1 / (1 - t) - 1 / t)
    return np.array([values.sum(), values[down].sum(), values[~down].sum(), np.sum(values * step)])


def order_measure(cylinder, radius, orders):
    a, b = sources(cylinder, radius)
    vac = cylinder.vacuum
    trial = a * b * vac
    trial -= (trial @ vac) * vac
    results = []
    for order in orders:
        final = spectral_rule(lambda v: cylinder.step(v, 1), trial, order)
        scores = np.zeros(4)
        for detector, source in ((a, b), (b, a)):
            odd = spectral_rule(lambda v: cylinder.step(v, -1), source * vac, order)
            coupling = (final.basis * detector) @ odd.basis.T
            mixed = (final.amplitudes[:, None] * (final.rotation.T @ coupling @ odd.rotation)
                     * odd.amplitudes[None, :])
            scores += ordered_parts(mixed, final.nodes, odd.nodes, radius) / 2
        results.append(scores)
    dense_error = np.nan
    if cylinder.side == 3:
        (odd_nodes, vo), (even_nodes, ve) = dense_blocks(cylinder)
        joint = np.zeros((len(even_nodes), len(odd_nodes)))
        for detector, source in ((a, b), (b, a)):
            joint += ((trial @ ve)[:, None] * (ve.T @ (detector[:, None] * vo))
                      * (vo.T @ (source * vac))[None, :]) / 2
        ref = ordered_parts(joint, even_nodes / even_nodes[-1], odd_nodes / even_nodes[-1], radius)
        dense_error = np.max(abs(ref - results[-1]))
        np.testing.assert_allclose(ref, results[-1], rtol=0, atol=1e-9)
    return *results[-1], np.max(abs(results[-1] - results[0])), dense_error


def measure(cylinder, radius, orders):
    a, b = sources(cylinder, radius)
    vac = cylinder.vacuum
    trial = a * b * vac
    trial -= (vac @ trial) * vac
    even = lambda v: cylinder.step(v, 1)
    odd = lambda v: cylinder.step(v, -1)
    records = []
    for order in orders:
        final = spectral_rule(even, trial, order)
        g = gaussian_pulse(energies(final.nodes, radius))
        left, left_g = final.apply(g), final.apply(g**2)
        ra, rb = [spectral_rule(odd, layer * vac, order) for layer in (a, b)]
        xa, xb = [energies(rule.nodes, radius) for rule in (ra, rb)]
        native_sign = 0.0
        for rule, energy, detector in ((rb, xb, a), (ra, xa, b)):
            f = gaussian_pulse(energy)
            native_sign += ((left_g * detector) @ rule.apply((1 - f) ** POWER)
                            - (left * detector) @ rule.apply(f * (1 - f) ** POWER)) / 2

        wick = (wick_integral(xa, ra.weights, xb, rb.weights)
                + wick_integral(xb, rb.weights, xa, ra.weights)) / 2
        cross_energy = []
        cross_weight = []
        for sign in (1, -1):
            rule = spectral_rule(odd, (a + sign * b) * vac, order)
            cross_energy.extend(energies(rule.nodes, radius))
            cross_weight.extend(sign * rule.weights / 4)
        xcross, wcross = np.array(cross_energy), np.array(cross_weight)
        wick += wick_integral(xcross, wcross, xcross, wcross)

        high = rb.apply(pulse(rb.nodes, radius, MIDDLE, 1))
        down = 0.0
        for part in (high.real, high.imag):
            source = a * part
            if np.linalg.norm(source) > 1e-15:
                rule = spectral_rule(even, source, order)
                down += rule.weights @ pulse(rule.nodes, radius, FINAL, 0)**2
        records.append(np.array([down, native_sign, wick]))
    dense_error = np.nan
    if cylinder.side == 3:
        (odd_nodes, vo), (even_nodes, ve) = dense_blocks(cylinder)
        root = even_nodes[-1]
        odd_z, even_z = odd_nodes / root, even_nodes / root
        ao, bo = vo.T @ (a * vac), vo.T @ (b * vac)
        high = vo @ (pulse(odd_z, radius, MIDDLE, 1) * bo)
        low = pulse(even_z, radius, FINAL, 0) * (ve.T @ (a * high))
        x, y = energies(even_z, radius), energies(odd_z, radius)
        w, z = gaussian_pulse(x)[:, None], gaussian_pulse(y)[None, :]
        kernel = w * (w - z) * (1 - z) ** POWER
        native = 0.0
        for detector, incident in ((a, bo), (b, ao)):
            native += ((trial @ ve) @ (kernel * (ve.T @ (detector[:, None] * vo))) @ incident) / 2
        gaussian = ((wick_integral(y, ao**2, y, bo**2) + wick_integral(y, bo**2, y, ao**2)) / 2
                    + wick_integral(y, ao * bo, y, ao * bo))
        ref = np.array([np.vdot(low, low).real, native, gaussian])
        dense_error = np.max(abs(ref - records[-1]))
        np.testing.assert_allclose(ref, records[-1], rtol=0, atol=1e-9)
    return *records[-1], np.max(abs(records[0] - records[-1])), dense_error


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", type=int, choices=(3, 4), required=True)
    parser.add_argument("--beta", type=float, default=0.2)
    parser.add_argument("--orders", type=int, nargs=2, default=(48, 96))
    parser.add_argument("--energy-order", action="store_true", help="Resolve the mixed sign by the actual direction of the transition.")
    args = parser.parse_args()
    if not 2 <= args.orders[0] < args.orders[1]:
        parser.error("orders must increase and start at 2 or higher")
    cylinder = Cylinder(args.side, args.beta, args.beta, periodic=False)
    if args.energy_order:
        print("L R beta scaled_even_gap total down allowed separated_down order_change dense_error")
    else:
        print("L R beta scaled_even_gap down_return sym_native_sign sym_matched_gaussian order_change dense_error")
    for radius in (1, 2):
        values = (order_measure if args.energy_order else measure)(cylinder, radius, args.orders)
        print(args.side, radius, args.beta, *(f"{v:.10g}" for v in (radius * cylinder.gap, *values)), flush=True)


if __name__ == "__main__":
    main()
