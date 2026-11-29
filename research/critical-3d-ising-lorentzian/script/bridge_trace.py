# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3", "scipy>=1.13,<2"]
# ///
"""Measure the charged components of each magnetic bridge before taking their union."""

import argparse

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

from magnetic_slab import MagneticCuts, bridges
from pair_threshold import shapes


def partition(rows, cols, batch, layers, sites, entry, exit_cut):
    size = batch * layers * sites
    graph = coo_matrix((np.ones(len(rows), bool), (rows, cols)), shape=(size, size))
    count, labels = connected_components(graph.tocsr(), directed=False)
    labels = labels.reshape(batch, layers, sites)
    bits = np.arange(sites)
    marked = ((entry[:, None] >> bits) & 1).astype(bool)
    charge = np.bincount(labels[:, 0][marked], minlength=count) % 2
    marked = ((exit_cut[:, None] >> bits) & 1).astype(bool)
    check = np.bincount(labels[:, -1][marked], minlength=count) % 2
    np.testing.assert_array_equal(charge, check)
    # Component ids need not be consecutive within a sample.
    owner = np.empty(count, dtype=int)
    owner[labels.reshape(-1)] = np.repeat(np.arange(batch), layers * sites)
    counts = np.bincount(owner[charge != 0], minlength=batch)
    return counts, charge[labels].astype(bool)


def support(model, cuts, edges, rng):
    layers, batch = edges.shape
    sites = model.sites
    base = np.arange(batch) * (layers * sites)
    rows, cols = [], []
    even_open = 1 - 1 / np.cosh(np.arctanh(model.t))
    mid_bond = None
    for k in range(layers):
        origin = base + k * sites
        for j, (x, y) in enumerate(model.edges):
            opened = ((edges[k] >> j) & 1).astype(bool) | (rng.random(batch) < even_open)
            rows.append(origin[opened] + x)
            cols.append(origin[opened] + y)
        if k + 1 < layers:
            opened = ((cuts[k + 1, :, None] >> np.arange(sites)) & 1).astype(bool)
            opened |= rng.random(opened.shape) < even_open
            sample, site = np.nonzero(opened)
            rows.append(origin[sample] + site)
            cols.append(origin[sample] + site + sites)
            if 2 * (k + 1) == layers:
                mid_bond = opened
    return np.concatenate(rows), np.concatenate(cols), mid_bond


def contact_counts(model, first, second, rng):
    cuts_a, edges_a = first
    cuts_b, edges_b = second
    layers, samples = edges_a.shape
    totals = np.zeros(10)
    for start in range(0, samples, 256):
        s = slice(start, min(start + 256, samples))
        batch = s.stop - s.start
        one = support(model, cuts_a[:, s], edges_a[:, s], rng)
        two = support(model, cuts_b[:, s], edges_b[:, s], rng)
        c1, a = partition(*one[:2], batch, layers, model.sites, cuts_a[0, s], cuts_a[-1, s])
        c2, b = partition(*two[:2], batch, layers, model.sites, cuts_b[0, s], cuts_b[-1, s])
        assert np.all(c1 % 2 == 1) and np.all(c2 % 2 == 1)
        joined, _ = partition(np.concatenate([one[0], two[0]]), np.concatenate([one[1], two[1]]),
                              batch, layers, model.sites, cuts_a[0, s] ^ cuts_b[0, s],
                              cuts_a[-1, s] ^ cuts_b[-1, s])
        unique = (c1 == 1) & (c2 == 1)
        full = (a & b).sum(axis=(1, 2)) * unique
        if layers % 2:
            mid = (a[:, layers // 2] & b[:, layers // 2]).sum(axis=1) * unique
        else:
            k = layers // 2 - 1
            mid = (a[:, k] & b[:, k] & one[2] & two[2]).sum(axis=1) * unique
        success = joined == 0
        assert not np.any((full > 0) & ~success)
        assert not np.any((mid > 0) & (full == 0))
        totals += [np.count_nonzero(c1 == 1), np.count_nonzero(c2 == 1), unique.sum(), success.sum(),
                   np.count_nonzero(full), np.count_nonzero(mid), full.sum(), full @ full,
                   mid.sum(), mid @ mid]
    return totals / samples


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--radius", type=int, nargs="+", choices=(4, 5, 6, 7), default=(4, 5, 6))
    parser.add_argument("--time-fraction", type=float, default=1)
    parser.add_argument("--beta", type=float, default=0.221654626)
    parser.add_argument("--samples", type=int, default=30000)
    parser.add_argument("--seed", type=int, default=69167)
    args = parser.parse_args()
    if args.beta <= 0 or args.samples < 1 or any(int(r * args.time_fraction) < 2 for r in args.radius):
        parser.error("positive coupling and sample count, at least two time steps required")
    print("R width n beta samples pairing unique_a unique_b both_unique balanced touch_all touch_mid "
          "mean_all second_all mean_mid second_mid PZ_all PZ_mid", flush=True)
    for r in args.radius:
        n = int(args.time_fraction * r)
        model = MagneticCuts(r, args.beta)
        _, a, b = shapes(r, r // 2)
        a, b = model.mark(a), model.mark(b)
        rng = [np.random.default_rng(x) for x in np.random.SeedSequence([args.seed, r, n]).spawn(4)]
        ca, ea, _ = bridges(model, (a, b), a, n - 1, args.samples, rng[0])
        cb, eb, _ = bridges(model, (b, a), b, n - 1, args.samples, rng[1])
        for idx, name in enumerate(("direct", "cross")):
            values = contact_counts(model, (ca[:, idx], ea[:, idx]), (cb[:, idx], eb[:, idx]), rng[2 + idx])
            lower = [values[k] ** 2 / values[k + 1] if values[k + 1] else 0 for k in (6, 8)]
            print(r, r // 2, n, args.beta, args.samples, name, *(f"{v:.8g}" for v in [*values, *lower]), flush=True)


if __name__ == "__main__":
    main()
