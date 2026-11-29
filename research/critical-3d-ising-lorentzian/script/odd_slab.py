# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3", "scipy>=1.13,<2"]
# ///
"""Sample independent stationary odd-current slabs on an embedded free rectangle."""

import argparse

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import LinearOperator, eigsh
from scipy.stats import binomtest


class CutTransfer:
    def __init__(self, radius, beta):
        width = radius // 2
        self.sites = radius * width
        self.edges = []
        for x, y in np.ndindex(radius, width):
            i = x * width + y
            if x + 1 < radius:
                self.edges.append((i, i + width))
            if y + 1 < width:
                self.edges.append((i, i + 1))
        # Store the lower N-1 bits; odd total parity fixes the final bit.
        size = 1 << (self.sites - 1)
        self.ids = np.arange(size, dtype=np.int32)
        count = np.zeros(size, dtype=np.uint8)
        for i in range(self.sites - 1):
            count[1 << i : 1 << (i + 1)] = 1 + count[: 1 << i]
        self.t = np.tanh(beta)
        self.shifts = [((1 << i) ^ (1 << j)) & (size - 1) for i, j in self.edges]
        self.full = self.ids | ((1 - count % 2).astype(np.int32) << (self.sites - 1))
        self.time = tuple(self.t ** ((count.astype(int) + ((count % 2) ^ parity)) / 2)
                          for parity in (0, 1))

    def spatial(self, vector):
        result = vector
        for shift in self.shifts:
            result = result + self.t * result[self.ids ^ shift]
        return result

    def apply(self, vector, parity):
        half_time = self.time[parity]
        return half_time * self.spatial(half_time * vector)

    def top(self, parity, number):
        size = len(self.ids)
        apply = lambda vector: self.apply(vector, parity)
        if size == 2:
            values, vecs = np.linalg.eigh(np.column_stack([apply(v) for v in np.eye(size)]))
        else:
            op = LinearOperator((size, size), matvec=apply, dtype=float)
            start = self.time[parity] * np.random.default_rng(4097).uniform(0.8, 1.2, size)
            values, vecs = eigsh(op, k=number, which="LA", v0=start, tol=2e-13)
        return values[-number:], vecs[:, -number:]

    def edge_law(self, terminal):
        probability = np.empty((len(self.edges), len(self.ids)))
        suffix = self.time[1] * terminal
        for j in reversed(range(len(self.shifts))):
            occupied = self.t * suffix[self.ids ^ self.shifts[j]]
            suffix = suffix + occupied
            probability[j] = occupied / suffix
        return probability, self.time[1] * suffix


class OddTransfer(CutTransfer):
    def __init__(self, radius, beta):
        super().__init__(radius, beta)
        values, vecs = self.top(1, 2)
        self.gap = -np.log(values[-2] / values[-1])
        residual = np.linalg.norm(self.apply(vecs[:, -2], 1) - values[-2] * vecs[:, -2])
        assert residual < 2e-10 * values[-1]
        phi = self.apply(abs(vecs[:, -1]), 1)
        phi /= np.linalg.norm(phi)
        assert np.all(phi > 0)
        self.cdf = np.cumsum(phi**2)
        self.cdf /= self.cdf[-1]
        self.probability, row = self.edge_law(phi)
        # The same recursion sums the complete conditional row.
        np.testing.assert_allclose(np.linalg.norm(row - values[-1] * phi), 0, atol=2e-11 * values[-1])


def balanced(edges, batch, layers, sites, incoming, outgoing):
    rows, cols = (np.concatenate(parts) for parts in edges)
    size = batch * sites * layers
    graph = coo_matrix((np.ones(len(rows), dtype=bool), (rows, cols)), shape=(size, size))
    count, labels = connected_components(graph.tocsr(), directed=False)
    labels = labels.reshape(batch, layers, sites)

    def endpoint(plane, masks):
        marked = ((masks[:, None] >> np.arange(sites)) & 1).astype(bool)
        bad = np.bincount(plane[marked], minlength=count) % 2
        return bad, ~np.any(bad[plane], axis=1)

    left, success = endpoint(labels[:, 0], incoming)
    right, _ = endpoint(labels[:, -1], outgoing)
    np.testing.assert_array_equal(left, right)
    return success


def draw(transfer, layers, batch, rng):
    n = transfer.sites
    # Separate odd edges from the independent double-even completions.
    parity = ([], [])
    extra = ([], [])
    base = np.arange(batch) * (layers * n)
    state = np.searchsorted(transfer.cdf, rng.random((2, batch)))
    incoming = transfer.full[state[0]] ^ transfer.full[state[1]]
    for layer in range(layers):
        origin = base + layer * n
        for j, (i, k) in enumerate(transfer.edges):
            flip = rng.random((2, batch)) < transfer.probability[j, state]
            state ^= flip * transfer.shifts[j]
            occupied = flip[0] | flip[1]
            completed = ~occupied & (rng.random(batch) < transfer.t**2)
            for edges, mask in ((parity, occupied), (extra, completed)):
                edges[0].append(origin[mask] + i)
                edges[1].append(origin[mask] + k)
        if layer + 1 < layers:
            active = transfer.full[state[0]] | transfer.full[state[1]]
            occupied = ((active[:, None] >> np.arange(n)) & 1).astype(bool)
            completed = ~occupied & (rng.random(occupied.shape) < transfer.t**2)
            for edges, mask in ((parity, occupied), (extra, completed)):
                sample, site = np.nonzero(mask)
                edges[0].append(origin[sample] + site)
                edges[1].append(origin[sample] + site + n)
    outgoing = transfer.full[state[0]] ^ transfer.full[state[1]]
    odd = balanced(parity, batch, layers, n, incoming, outgoing)
    full = balanced((parity[0] + extra[0], parity[1] + extra[1]), batch, layers, n,
                    incoming, outgoing)
    assert not np.any(odd & ~full)
    return odd.sum(), full.sum()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--radius", type=int, nargs="+", choices=(2, 4, 5, 6, 7), default=(4, 5, 6))
    parser.add_argument("--layers", type=int, help="Number of time layers; defaults to the radius.")
    parser.add_argument("--beta", type=float, default=0.221654626)
    parser.add_argument("--samples", type=int, default=20000)
    parser.add_argument("--seed", type=int, default=17391)
    args = parser.parse_args()
    if args.samples < 1 or (args.layers is not None and args.layers < 1) or args.beta <= 0:
        parser.error("samples, layers and beta must be positive")
    print("R width layers beta samples R_odd_spacing parity_p full_p CI_low CI_high scaled_bound_est ladder_exact", flush=True)
    for radius in args.radius:
        layers = radius if args.layers is None else args.layers
        model = OddTransfer(radius, args.beta)
        rng = np.random.default_rng(np.random.SeedSequence([args.seed, radius, layers]))
        n_odd = n_full = 0
        for offset in range(0, args.samples, 256):
            odd, full = draw(model, layers, min(256, args.samples - offset), rng)
            n_odd += int(odd)
            n_full += int(full)
        prob = n_full / args.samples
        interval = binomtest(n_full, args.samples).proportion_ci()
        gamma = -np.expm1(-layers * model.gap)
        loss = gamma * prob / (1 + gamma + 2 * np.sqrt(gamma * (1 - prob)))
        bound = -(radius / layers) * np.log1p(-loss)
        exact = np.nan
        if radius == 2 and layers == 1:
            exact = 1 - (1 - model.t) / (2 * (1 + model.t))
            np.testing.assert_allclose(np.exp(-model.gap), (1 - model.t) / (1 + model.t), atol=1e-13)
        values = radius * model.gap, n_odd / args.samples, prob, interval.low, interval.high, bound, exact
        print(radius, radius // 2, layers, args.beta, args.samples, *(f"{v:.9g}" for v in values), flush=True)


if __name__ == "__main__":
    main()
