# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3", "scipy>=1.13,<2"]
# ///
"""Finite-cylinder high-to-low spin transition, with independent spectral checks."""

import argparse

import numpy as np
from scipy.fft import dct
from scipy.sparse.linalg import LinearOperator, eigsh


FINAL = (0.8, 3.0)
MIDDLE = (3.2, 5.8)


def bump(radius_squared):
    radius_squared = np.asarray(radius_squared)
    out = np.zeros_like(radius_squared, dtype=float)
    inside = radius_squared < 1
    out[inside] = np.exp(1 - 1 / (1 - radius_squared[inside]))
    return out


def pulse(z, radius, window, time):
    energy = -radius * np.log(np.maximum(z, 1e-300))
    low, high = window
    weight = bump(((2 * energy - low - high) / (high - low)) ** 2)
    return weight * np.exp(-1j * time * energy) if time else weight


class Cylinder:
    def __init__(self, side, spatial, temporal, *, periodic=True, width=None):
        self.side = side
        self.width = side if width is None else width
        sites = side * self.width
        self.sites = sites
        self.size = 1 << sites
        ids = np.arange(self.size)
        self.spins = (1 - 2 * ((ids[:, None] >> np.arange(sites)) & 1)).astype(float)
        grid = self.spins.reshape(-1, side, self.width)
        if periodic:
            bonds = (grid * (np.roll(grid, -1, 1) + np.roll(grid, -1, 2))).sum((1, 2))
        else:
            bonds = ((grid[:, :-1, :] * grid[:, 1:, :]).sum((1, 2))
                     + (grid[:, :, :-1] * grid[:, :, 1:]).sum((1, 2)))
        self.diagonal = np.exp(spatial * (bonds - bonds.max()) / 2)
        self.flip = (1 - np.tanh(temporal)) / 2
        self.root = 1.0
        half = self.size // 2
        op = LinearOperator((half, half), matvec=lambda v: self.step(v, 1), dtype=float)
        start = np.random.default_rng(20261129).normal(size=half)
        values, vectors = eigsh(op, k=2, which="LA", v0=start, tol=3e-14)
        self.root = values[-1]
        self.vacuum = vectors[:, -1]
        self.excited = vectors[:, -2]
        self.gap = -np.log(values[-2] / self.root)
        np.testing.assert_allclose(
            np.linalg.norm(self.step(self.excited, 1) - np.exp(-self.gap) * self.excited),
            0, atol=1e-11,
        )

    def step(self, vector, parity):
        full = np.concatenate((vector, parity * vector[::-1])) * self.diagonal
        for j in range(self.sites):
            pair = full.reshape(-1, 2, 1 << j)
            diff = self.flip * (pair[:, 1, :] - pair[:, 0, :])
            pair[:, 0, :] += diff
            pair[:, 1, :] -= diff
        return full[: len(vector)] * self.diagonal[: len(vector)] / self.root

    def normalization(self, radius):
        x = np.minimum(np.arange(self.side), self.side - np.arange(self.side))
        y = np.minimum(np.arange(self.width), self.width - np.arange(self.width))
        distance_squared = x[:, None] ** 2 + y[None, :] ** 2
        weights = bump(distance_squared / radius**2).ravel()
        layer = self.spins[: self.size // 2] @ weights
        time_weights = bump((np.arange(-radius, radius + 1) / radius) ** 2)
        correlations = []
        source = layer * self.vacuum
        state = source.copy()
        for _ in range(2 * radius + 1):
            correlations.append(source @ state)
            state = self.step(state, -1)
        indices = np.arange(len(time_weights))
        gram = np.asarray(correlations)[np.abs(indices[:, None] - indices[None, :])]
        variance = time_weights @ gram @ time_weights
        return weights, radius / np.sqrt(variance)

    def layer(self, weights):
        return self.spins[: self.size // 2] @ weights.ravel()

    def spatial_probe(self, radius):
        weights, normalizer = self.normalization(radius)
        return normalizer * self.layer(weights)


def apply_window(step, source, radius, window, time, degree):
    count = degree + 1
    angles = np.pi * (np.arange(count) + 0.5) / count
    samples = pulse((1 + np.cos(angles)) / 2, radius, window, time)
    coeff = dct(samples, type=2) / count
    coeff[0] /= 2
    previous = source
    current = 2 * step(source) - source
    result = coeff[0] * previous + coeff[1] * current
    for weight in coeff[2:]:
        previous, current = current, 4 * step(current) - 2 * current - previous
        result += weight * current
    return result


def dense_blocks(cylinder):
    half = cylinder.size // 2
    # Independent exponential kernel in the parity basis.
    temporal = np.arctanh(1 - 2 * cylinder.flip)
    half_spins = cylinder.spins[:half]
    exponent = temporal * (half_spins @ half_spins.T)
    diagonal = cylinder.diagonal[:half]
    blocks = []
    for parity in (-1, 1):
        kernel = np.exp(exponent) + parity * np.exp(-exponent)
        blocks.append(np.linalg.eigh(diagonal[:, None] * kernel * diagonal[None, :]))
    return blocks


def measure(cylinder, radius, degrees, gap_clock):
    layer = cylinder.spatial_probe(radius)
    source = layer * cylinder.vacuum
    clock = 2 / cylinder.gap if gap_clock else radius
    results = []
    for degree in degrees:
        middle = apply_window(lambda v: cylinder.step(v, -1), source, clock, MIDDLE, 1, degree)
        returned = apply_window(lambda v: cylinder.step(v, 1), layer * middle, clock, FINAL, 0, degree)
        results.append((middle, returned))
    middle, returned = results[-1]
    change = np.linalg.norm(returned - results[0][1])
    if cylinder.side == 3:
        (odd, vo), (even, ve) = dense_blocks(cylinder)
        mid = vo @ (pulse(odd / even[-1], clock, MIDDLE, 1) * (vo.T @ source))
        ref = ve @ (pulse(even / even[-1], clock, FINAL, 0) * (ve.T @ (layer * mid)))
        dense_error = np.linalg.norm(returned - ref)
    else:
        dense_error = float("nan")
    first_weight = abs(np.vdot(cylinder.excited, returned)) ** 2
    return clock, cylinder.gap, np.vdot(middle, middle).real, np.vdot(returned, returned).real, first_weight, change, dense_error


def strip_source(cylinder, radius):
    _, normalizer = cylinder.normalization(radius)
    coords = np.minimum(np.arange(cylinder.side), cylinder.side - np.arange(cylinder.side))
    shape = bump((coords[:, None] / (0.4 * radius)) ** 2) * bump((coords[None, :] / radius) ** 2)
    return normalizer, shape


def separated_strips(cylinder, radius, degrees):
    normalizer, shape = strip_source(cylinder, radius)
    source = normalizer * cylinder.layer(shape) * cylinder.vacuum
    detector = pulse(np.exp(-cylinder.gap), radius, FINAL, 0)
    vectors = []
    for degree in degrees:
        middle = apply_window(lambda v: cylinder.step(v, -1), source, radius, MIDDLE, 1, degree)
        # Every shifted detector acts on the very same incident state.
        overlaps = []
        for offset in (0, radius):
            shifted = np.roll(shape, offset, axis=0)
            if offset:
                assert not np.any(shape * shifted)
            final_source = normalizer * cylinder.layer(shifted) * cylinder.excited
            overlaps.append(detector * np.vdot(final_source, middle))
        vectors.append(np.asarray(overlaps))
    weights = np.abs(vectors[-1]) ** 2
    return cylinder.gap, *weights, np.max(np.abs(vectors[-1] - vectors[0]))


def translated_indices(cylinder, dx, dy):
    sites = np.arange(cylinder.side**2).reshape(cylinder.side, cylinder.side)
    ids = np.arange(cylinder.size // 2)
    moved = np.zeros_like(ids)
    for bit, origin in enumerate(np.roll(sites, (dx, dy), axis=(0, 1)).flat):
        moved |= ((ids >> origin) & 1) << bit
    # All uses here are in the sector even under global spin flip.
    return np.minimum(moved, cylinder.size - 1 - moved)


def momentum_weights(cylinder, state):
    """Fourier transform the autocorrelation under exact torus translations."""
    side = cylinder.side
    corr = np.empty((side, side), complex)
    for dx, dy in np.ndindex(side, side):
        moved = translated_indices(cylinder, dx, dy)
        corr[dx, dy] = np.vdot(state, state[moved])
    weights = np.fft.fft2(corr) / side**2
    np.testing.assert_allclose(weights.imag, 0, atol=1e-12)
    np.testing.assert_allclose(weights.sum().real, np.vdot(state, state).real, atol=1e-12)
    assert weights.real.min() >= -1e-12
    return weights.real


def strip_momenta(cylinder, radius, degrees):
    normalizer, shape = strip_source(cylinder, radius)
    shifted = np.roll(shape, radius, axis=0)
    assert not np.any(shifted * shape)
    source = normalizer * cylinder.layer(shape) * cylinder.vacuum
    layer = normalizer * cylinder.layer(shifted)
    vectors = []
    for degree in degrees:
        middle = apply_window(lambda v: cylinder.step(v, -1), source, radius, MIDDLE, 1, degree)
        vectors.append(apply_window(lambda v: cylinder.step(v, 1), layer * middle, radius, FINAL, 0, degree))
    w = momentum_weights(cylinder, vectors[-1])
    shell = w[1, 0] + w[-1, 0] + w[0, 1] + w[0, -1]
    return w.sum(), w[0, 0], shell, w.sum() - w[0, 0] - shell, np.linalg.norm(vectors[0] - vectors[-1])


def bilocal_trial(cylinder, radius, degrees):
    normalizer, shape = strip_source(cylinder, radius)
    a = normalizer * cylinder.layer(np.roll(shape, radius, axis=0))
    b = normalizer * cylinder.layer(shape)
    trial = a * b * cylinder.vacuum
    trial -= np.vdot(cylinder.vacuum, trial) * cylinder.vacuum
    even = lambda v: cylinder.step(v, 1)
    odd = lambda v: cylinder.step(v, -1)
    changes = []
    for degree in degrees:
        incident = apply_window(odd, b * cylinder.vacuum, radius, MIDDLE, 1, degree)
        returned = apply_window(even, a * incident, radius, FINAL, 0, degree)
        witness = apply_window(even, trial, radius, FINAL, 0, degree)
        for state in (witness, returned):
            zero = np.zeros_like(state)
            for dx, dy in np.ndindex(cylinder.side, cylinder.side):
                zero += state[translated_indices(cylinder, dx, dy)]
            state -= zero / cylinder.side**2
        changes.append(np.vdot(witness, returned))
    witness_sq = np.vdot(witness, witness).real
    signal_sq = np.vdot(returned, returned).real
    overlap = abs(changes[-1])
    return witness_sq, signal_sq, overlap, abs(changes[-1] - changes[0])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", type=int, choices=[3, 4], required=True)
    parser.add_argument("--spatial", type=float, default=0.221654626)
    parser.add_argument("--temporal", type=float, default=0.221654626)
    parser.add_argument("--degrees", type=int, nargs=2, default=[1024, 2048])
    parser.add_argument("--gap-clock", action="store_true", help="Diagnostic; place the first even energy at 2.")
    parser.add_argument("--strips", action="store_true", help="Compare coincident and spatially disjoint strips on the first even state.")
    parser.add_argument("--momenta", action="store_true", help="Resolve the full disjoint-strip return by total momentum.")
    parser.add_argument("--bilocal", action="store_true", help="Test the filtered bilocal trial after removing zero momentum.")
    args = parser.parse_args()
    if not 2 <= args.degrees[0] < args.degrees[1]:
        parser.error("degrees must increase and start at 2 or higher")
    if sum((args.gap_clock, args.strips, args.momenta, args.bilocal)) > 1:
        parser.error("select at most one diagnostic")
    cylinder = Cylinder(args.side, args.spatial, args.temporal)
    if args.bilocal:
        print("L R K_space K_time trial_sq return_sq abs_overlap overlap_change", flush=True)
        for radius in (1, 2):
            values = bilocal_trial(cylinder, radius, args.degrees)
            print(args.side, radius, args.spatial, args.temporal, *(f"{v:.8g}" for v in values), flush=True)
        return
    if args.momenta:
        print("L R K_space K_time total zero_momentum first_shell remaining vector_change", flush=True)
        for radius in (1, 2):
            values = strip_momenta(cylinder, radius, args.degrees)
            print(args.side, radius, args.spatial, args.temporal, *(f"{v:.8g}" for v in values), flush=True)
        return
    if args.strips:
        print("L R K_space K_time even_gap coincident_weight separated_weight amplitude_change", flush=True)
        for radius in (1, 2):
            values = separated_strips(cylinder, radius, args.degrees)
            print(args.side, radius, args.spatial, args.temporal, *(f"{v:.8g}" for v in values), flush=True)
        return
    print("L R K_space K_time clock even_gap odd_weight return_weight first_weight vector_change dense_error", flush=True)
    for radius in (1, 2):
        values = measure(cylinder, radius, args.degrees, args.gap_clock)
        print(args.side, radius, args.spatial, args.temporal, *(f"{v:.8g}" for v in values), flush=True)


if __name__ == "__main__":
    main()
