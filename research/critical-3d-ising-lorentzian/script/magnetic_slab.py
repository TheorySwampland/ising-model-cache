# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3", "scipy>=1.13,<2"]
# ///
"""Magnetic endpoint bridges and their contribution to a physical four-spin deficit."""

import argparse

import numpy as np
from scipy.stats import binomtest

from energy_window import Cylinder, bump
from odd_slab import CutTransfer, balanced
from pair_threshold import normalize, shapes


class MagneticCuts(CutTransfer):
    def __init__(self, radius, beta):
        super().__init__(radius, beta)
        values, vectors = self.top(0, 1)
        self.root = values[-1]
        self.vacuum = self.apply(abs(vectors[:, -1]), 0)
        self.vacuum /= np.linalg.norm(self.vacuum)
        assert np.all(self.vacuum > 0)

    def mark(self, *profiles):
        vector = self.time[0] * self.vacuum
        for profile in profiles:
            result = np.zeros_like(vector)
            for i in np.flatnonzero(profile):
                shift = (1 << int(i)) & (len(vector) - 1)
                result += profile.flat[i] * vector[self.ids ^ shift]
            vector = result
        return self.time[len(profiles) % 2] * self.spatial(vector) / self.root

    def powers(self, vector, degree, parity):
        collection = [vector]
        for _ in range(degree):
            collection.append(self.apply(collection[-1], parity) / self.root)
        return collection

    def normalization(self, radius, plane):
        weights = bump((np.arange(-radius, radius + 1) / (0.5 * radius)) ** 2)
        weights = weights[weights > 0]
        one = self.mark(plane)
        moments = [self.vacuum @ self.mark(plane, plane)]
        moments.extend(one @ v for v in self.powers(one, len(weights) - 2, 1))
        indices = np.arange(len(weights))
        variance = weights @ np.array(moments)[np.abs(indices[:, None] - indices)] @ weights
        return radius / np.sqrt(variance)


def bridges(model, starts, end, layers, samples, rng):
    """Draw paths with each initial mark and one shared final profile."""
    suffix = model.powers(end, layers, 1)
    state = np.empty((len(starts), samples), dtype=np.int32)
    normalizers = []
    for j, start in enumerate(starts):
        weights = start * suffix[-1]
        normalizers.append(weights.sum())
        cdf = np.cumsum(weights)
        state[j] = np.searchsorted(cdf / cdf[-1], rng.random(samples))
    cuts = np.empty((layers + 1, *state.shape), dtype=np.int32)
    edges = np.zeros((layers, *state.shape), dtype=np.uint64)
    cuts[0] = model.full[state]
    for k in range(layers):
        probability, summed = model.edge_law(suffix[layers - k - 1])
        expected = model.root * suffix[layers - k]
        assert np.linalg.norm(summed - expected) < 2e-11 * np.linalg.norm(expected)
        for j, shift in enumerate(model.shifts):
            flip = rng.random(state.shape) < probability[j, state]
            state ^= flip.astype(np.int32) * shift
            edges[k] |= flip.astype(np.uint64) << j
        cuts[k + 1] = model.full[state]
        del probability
    return cuts, edges, normalizers


def count_success(model, first, second, rng):
    cuts_a, edges_a = first
    cuts_b, edges_b = second
    layers, samples = edges_a.shape
    n = model.sites
    successes = 0
    for start in range(0, samples, 256):
        stop = min(start + 256, samples)
        batch = stop - start
        base = np.arange(batch) * n * layers
        graph = ([], [])
        for k in range(layers):
            origin = base + k * n
            odd = edges_a[k, start:stop] | edges_b[k, start:stop]
            for j, (x, y) in enumerate(model.edges):
                active = (((odd >> j) & 1) != 0) | (rng.random(batch) < model.t**2)
                graph[0].append(origin[active] + x)
                graph[1].append(origin[active] + y)
            if k + 1 < layers:
                vertical = cuts_a[k + 1, start:stop] | cuts_b[k + 1, start:stop]
                bits = ((vertical[:, None] >> np.arange(n)) & 1).astype(bool)
                bits |= rng.random(bits.shape) < model.t**2
                sample, site = np.nonzero(bits)
                graph[0].append(origin[sample] + site)
                graph[1].append(origin[sample] + site + n)
        entrance = cuts_a[0, start:stop] ^ cuts_b[0, start:stop]
        exit_cut = cuts_a[-1, start:stop] ^ cuts_b[-1, start:stop]
        successes += int(balanced(graph, batch, layers, n, entrance, exit_cut).sum())
    return successes


def measure(radius, beta, time, samples, seed):
    model = MagneticCuts(radius, beta)
    plane, a_shape, b_shape = shapes(radius, radius // 2)
    scale = model.normalization(radius, plane)
    a, b = [scale * model.mark(shape) for shape in (a_shape, b_shape)]
    pair = scale**2 * model.mark(a_shape, b_shape)
    pair -= (pair @ model.vacuum) * model.vacuum
    layers = time - 1
    even_moment = pair @ model.powers(pair, layers, 0)[-1]
    rngs = [np.random.default_rng(seed_seq) for seed_seq in
            np.random.SeedSequence([seed, radius, time]).spawn(4)]
    cuts_a, edges_a, (aa, ba) = bridges(model, (a, b), a, layers, samples, rngs[0])
    cuts_b, edges_b, (bb, ab) = bridges(model, (b, a), b, layers, samples, rngs[1])
    np.testing.assert_allclose([aa, ab], [bb, ba], rtol=1e-11, atol=1e-15)
    direct = count_success(model, (cuts_a[:, 0], edges_a[:, 0]),
                           (cuts_b[:, 0], edges_b[:, 0]), rngs[2])
    crossed = count_success(model, (cuts_a[:, 1], edges_a[:, 1]),
                            (cuts_b[:, 1], edges_b[:, 1]), rngs[3])
    wick = aa * bb + ab * ba
    deficit = wick - even_moment
    direct_gain = 2 * aa * bb * direct / samples
    crossed_gain = 2 * ab * ba * crossed / samples
    lo, hi = binomtest(crossed, samples).proportion_ci()

    if model.sites <= 10:
        cyl = Cylinder(radius, beta, beta, width=radius // 2, periodic=False)
        normalizer = normalize(cyl, radius, plane)
        a_native, b_native = [normalizer * cyl.layer(shape) for shape in (a_shape, b_shape)]
        one_a, one_b = a_native * cyl.vacuum, b_native * cyl.vacuum
        two = a_native * one_b
        two -= (two @ cyl.vacuum) * cyl.vacuum
        single, double = one_a.copy(), two.copy()
        for _ in range(time):
            single = cyl.step(single, -1)
            double = cyl.step(double, 1)
        np.testing.assert_allclose([scale, aa, ab, even_moment],
                                   [normalizer, one_a @ single, one_b @ single, two @ double],
                                   rtol=1e-10, atol=1e-14)
    return (aa, ab, wick, deficit, direct / samples, crossed / samples, direct_gain,
            crossed_gain, 2 * ab * ba * lo, 2 * ab * ba * hi, crossed_gain / deficit)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--radius", type=int, nargs="+", choices=(4, 5, 6, 7), default=(4, 5, 6))
    parser.add_argument("--time-fraction", type=float, default=1)
    parser.add_argument("--beta", type=float, default=0.221654626)
    parser.add_argument("--samples", type=int, default=20000)
    parser.add_argument("--seed", type=int, default=70291)
    args = parser.parse_args()
    if args.samples < 1 or args.beta <= 0 or any(int(r * args.time_fraction) < 2 for r in args.radius):
        parser.error("positive beta, positive sample count and at least two time steps required")
    print("R width n beta samples C_AA C_AB wick minus_U4 p_direct p_cross direct_gain crossed_gain "
          "cross_gain_low cross_gain_high fraction", flush=True)
    for radius in args.radius:
        time = int(radius * args.time_fraction)
        values = measure(radius, args.beta, time, args.samples, args.seed)
        print(radius, radius // 2, time, args.beta, args.samples, *(f"{v:.9g}" for v in values), flush=True)


if __name__ == "__main__":
    main()
