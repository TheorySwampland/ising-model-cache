# /// script
# dependencies = ["numpy>=2,<3", "scipy>=1.12,<2"]
# ///
"""Enumerate finite free Ising preparations and evolve the released single layer."""

import argparse
from itertools import permutations, product
import math
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import brentq
from scipy.sparse import coo_matrix, csr_matrix


BETA = 0.221654626
GAMMA = 1.15
CLOCKS = (0.0, 0.25, 0.5, 1.0, 2.0, 4.0)
POISSON_TAIL = 2e-15


class FreeBox:
    def __init__(self, shape, beta):
        self.shape = tuple(shape)
        self.beta = beta
        sites = list(product(*(range(length) for length in shape)))
        self.n = len(sites)
        index = {site: i for i, site in enumerate(sites)}
        count = 1 << self.n
        masks = np.arange(count)
        bits = (masks[:, None] >> np.arange(self.n)) & 1
        self.spins = (2 * bits - 1).astype(float)
        self.magnet = self.spins.sum(axis=1)
        adjacency = np.zeros((self.n, self.n))
        for i, site in enumerate(sites):
            for axis in range(len(shape)):
                neighbor = list(site)
                neighbor[axis] += 1
                j = index.get(tuple(neighbor))
                if j is not None:
                    adjacency[i, j] = adjacency[j, i] = 1
        local_field = beta * (self.spins @ adjacency)
        self.degree = adjacency.sum(axis=1).astype(int)
        weight = np.exp(0.5 * (self.spins * local_field).sum(axis=1))
        self.mu = weight / weight.sum()
        row_sum = self.spins.T @ (self.mu * self.magnet)
        self.w = 1 / row_sum
        self.chi = row_sum.mean()
        self.clock = self.chi**2 / self.n
        self.binder = 3 - (self.mu @ self.magnet**4) / (self.n * self.chi)**2
        self.flips = (1 - self.spins * np.tanh(local_field)) / 2
        directed = masks[:, None] ^ (1 << np.arange(self.n))
        cols = np.column_stack((directed, masks))
        transition = self.flips / self.n
        entries = np.column_stack((transition, 1 - transition.sum(axis=1)))
        self.update = coo_matrix(
            (entries.ravel(), (np.repeat(masks, self.n + 1), cols.ravel())),
            shape=(count, count),
        ).tocsr()

        # Spatial symmetries preserve the signed magnetization of the frozen layer.
        orbit_rep = masks.copy()
        for axes in permutations(range(len(shape))):
            if tuple(shape[k] for k in axes) != tuple(shape):
                continue
            for reflected in product((False, True), repeat=len(shape)):
                perm = []
                for site in sites:
                    transformed = tuple(
                        shape[k] - 1 - site[a] if reflected[k] else site[a]
                        for k, a in enumerate(axes)
                    )
                    perm.append(index[transformed])
                orbit_rep = np.minimum(orbit_rep, bits @ (1 << np.array(perm)))
        self.reps, orbit, sizes = np.unique(orbit_rep, return_inverse=True, return_counts=True)
        self.orbit_mu = self.mu[self.reps] * sizes
        self.average = csr_matrix((1 / sizes[orbit], (orbit, masks)), shape=(len(sizes), count))
        if not np.isclose(self.orbit_mu.sum(), 1, rtol=0, atol=3e-14):
            raise ArithmeticError("the spatial orbits do not preserve the zero-field probabilities")


def entropy(density, measure):
    """KL for one or several columns of density relative to the same measure."""
    return measure @ (density * np.log(density))


class Preparation:
    def __init__(self, box, gamma):
        self.box = box
        self.gamma = gamma
        frozen = box.spins[box.reps]
        self.field = gamma * (box.spins * box.w) @ frozen.T
        tilt = np.exp(self.field)
        normalizer = box.mu @ tilt
        self.partition = box.orbit_mu @ normalizer
        self.frozen_prob = box.orbit_mu * normalizer / self.partition
        self.initial = tilt / normalizer
        self.entropy0 = entropy(self.initial, box.mu) @ self.frozen_prob
        m_groups = ((box.magnet[box.reps] + box.n) / 2).astype(int)
        self.group_prob = np.bincount(m_groups, weights=self.frozen_prob)
        self.group = np.zeros((len(box.reps), box.n + 1))
        self.group[np.arange(len(box.reps)), m_groups] = self.frozen_prob
        self.field0 = (box.mu @ (self.field * self.initial)) @ self.frozen_prob
        self.h = 0.0
        if gamma:
            def discrepancy(h):
                return entropy(self.uniform_density(h), box.mu) - self.entropy0

            upper = 1.0
            while discrepancy(upper) < 0:
                upper *= 2
            self.h = brentq(discrepancy, 0, upper, xtol=2e-15)
        self.start = np.column_stack((self.initial, self.uniform_density(self.h)))

    def uniform_density(self, h):
        tilt = np.exp(h * (self.box.magnet - self.box.n))
        return tilt / (self.box.mu @ tilt)

    def measure(self, all_density):
        box = self.box
        density = all_density[:, :-1]
        ordinary = all_density[:, -1]
        if np.max(np.abs(box.mu @ all_density - 1)) > 8e-13:
            raise ArithmeticError("the heat bath lost mass")
        total = entropy(density, box.mu) @ self.frozen_prob
        macro_num = (box.average @ density) @ self.group
        by_magnet = entropy(macro_num / self.group_prob, box.orbit_mu) @ self.group_prob
        marginal = entropy(macro_num.sum(axis=1), box.orbit_mu)
        field = (box.mu @ (self.field * density)) @ self.frozen_prob
        return_cost = (box.mu @ (density * np.log(density / self.initial))) @ self.frozen_prob
        identity_error = abs(self.entropy0 - total - (self.field0 - field - return_cost))
        if identity_error > 4e-12:
            raise ArithmeticError(f"the Gibbs entropy identity failed by {identity_error}")
        return dict(
            H=total, transverse=total-by_magnet, scalar=by_magnet, marginal=marginal,
            ordinary=entropy(ordinary, box.mu), field_loss=self.field0-field,
            return_cost=return_cost,
        )


def poisson_coefficients(mean):
    if mean == 0:
        return [1.0]
    term = math.exp(-mean)
    terms = [term]
    while True:
        next_k = len(terms)
        term *= mean / next_k
        # The omitted tail is bounded by a geometric series starting at term.
        if next_k + 1 > mean and term / (1 - mean / (next_k + 1)) < POISSON_TAIL:
            break
        terms.append(term)
    mass = math.fsum(terms)
    return [v / mass for v in terms]


def evolve_columns(box, start, times):
    weights = [poisson_coefficients(box.n * t) for t in times]
    degree = max(map(len, weights))
    power = start
    results = [values[0] * power for values in weights]
    for k in range(1, degree):
        power = box.update @ power
        for values, result in zip(weights, results, strict=True):
            if k < len(values):
                result += values[k] * power
    return results


def evolve(preparation, times):
    return evolve_columns(preparation.box, preparation.start, times)


def initial_rate(prep):
    box = prep.box
    n = box.n
    from_generator = (box.mu @ (n * (prep.initial - box.update @ prep.initial)
                                 * np.log(prep.initial))) @ prep.frozen_prob
    # At every state, removing its actual preparation field replaces the
    # update mean by tanh(beta * neighbor sum). This formula uses flip rates.
    local_removed = box.spins * (1 - 2 * box.flips)
    drift = (box.spins - local_removed) @ ((prep.gamma * box.w) * box.spins[box.reps]).T
    from_spins = (box.mu @ (prep.initial * drift)) @ prep.frozen_prob
    if abs(from_generator - from_spins) > 9e-13:
        raise ArithmeticError("the two initial dissipation formulas disagree")
    return from_spins


def isolated_loss(prep, t):
    box = prep.box
    neighbor_mean = box.spins * (1 - 2 * box.flips)
    h = np.arctanh(neighbor_mean)
    total = np.zeros(len(box.reps))
    for i in range(box.n):
        v = prep.gamma * box.w[i] * box.spins[box.reps, i]
        before = h[:, i, None]
        after = before + v
        bernoulli_kl = v * np.tanh(after) - np.log(np.cosh(after) / np.cosh(before))
        survival = -math.expm1(-(1 + box.degree[i]) * t) / (1 + box.degree[i])
        total += survival * (box.mu @ (prep.initial * bernoulli_kl))
    return total @ prep.frozen_prob


def show():
    for shape in ((2, 2, 2), (2, 2, 3)):
        box = FreeBox(shape, BETA)
        prep = Preparation(box, GAMMA)
        times = [k * box.clock for k in CLOCKS]
        results = [prep.measure(f) for f in evolve(prep, times)]
        base = results[0]
        print(f"box={shape}, beta={BETA}, gamma={GAMMA}, orbits={len(box.reps)}, "
              f"chi={box.chi:.10f}, J={box.clock:.10f}, Jw={1 / (box.w @ box.w):.10f}, "
              f"binder={box.binder:.10f}, h={prep.h:.10f}, I0={initial_rate(prep):.10f}, "
              f"isolated_loss_J={isolated_loss(prep, box.clock):.10f}")
        print("K,H,loss/H0,Htrans,Hscalar,Hmarg,ordinary_loss/H0,mean_field_loss,return_KL")
        for k, m in zip(CLOCKS, results, strict=True):
            entries = (k, m["H"], (base["H"] - m["H"]) / base["H"], m["transverse"],
                       m["scalar"], m["marginal"], (base["H"] - m["ordinary"]) / base["H"],
                       m["field_loss"], m["return_cost"])
            print(",".join(f"{entry:.10f}" for entry in entries))


def weak_preparation(box, t):
    predicted = evolve_columns(box, box.spins, [t])[0]
    G = box.spins.T @ (box.mu[:, None] * box.spins)
    C = predicted.T @ (box.mu[:, None] * predicted)
    overlap_kernel = box.w[:, None] * G * box.w
    initial = np.sum(overlap_kernel * G)
    final = np.sum(overlap_kernel * C)
    labels = ((box.magnet + box.n) / 2).astype(int)
    probability = np.bincount(labels, weights=box.mu)
    conditional_mean = np.stack(
        [np.bincount(labels, weights=box.mu * spin) / probability for spin in box.spins.T],
        axis=1,
    )
    projected_G = conditional_mean.T @ (probability[:, None] * conditional_mean)
    transverse_kernel = box.w[:, None] * (G - projected_G) * box.w
    transverse_loss = np.sum(transverse_kernel * (G - C)) / (initial - final)
    return initial/2, 1-final/initial, 1-C.sum()/G.sum(), transverse_loss


def show_weak():
    print("shape,chi,J,lim_H0/gamma^2,lim_loss/H0,lim_ordinary_loss/H0,lim_transverse_share_in_loss")
    for shape in ((2, 2, 2), (2, 2, 3), (2, 2, 4), (2, 3, 3)):
        box = FreeBox(shape, BETA)
        row = (box.chi, box.clock, *weak_preparation(box, box.clock))
        print("x".join(map(str, shape)), *(f"{val:.10f}" for val in row), sep=",")


def check():
    square = FreeBox((2, 2), BETA)
    prep = Preparation(square, 0.7)
    old = runpy.run_path(str(Path(__file__).with_name("bilayer-probe.py")))
    _, w, obs, partition = old["exact_square"](0.7)
    np.testing.assert_allclose([square.w[0], prep.partition, prep.field0 / 0.7],
                               [w, partition[1], obs["overlap"]], atol=2e-13, rtol=0)
    cube = FreeBox((2, 2, 2), BETA)
    prep = Preparation(cube, GAMMA)
    root_mu = np.sqrt(cube.mu)
    sym = cube.update.toarray() * root_mu[:, None] / root_mu
    np.testing.assert_allclose(sym, sym.T, atol=3e-15, rtol=0)
    ev, vectors = np.linalg.eigh(sym)
    t = cube.clock
    exact = (vectors @ (np.exp(cube.n*t*(ev-1))[:, None] *
                        (vectors.T @ (root_mu[:, None] * prep.start)))) / root_mu[:, None]
    calculated = evolve(prep, [t])[0]
    error = np.max(np.abs(exact - calculated))
    np.testing.assert_allclose(calculated, exact, atol=2e-12, rtol=3e-13)
    dense_entropy = prep.measure(exact)
    assert 0 < isolated_loss(prep, cube.clock) < prep.entropy0 - dense_entropy["H"]
    print(f"cube spectral check: max density error={error:.3g}, "
          f"H_J={dense_entropy['H']:.12f}, initial dissipation={initial_rate(prep):.12f}")

    # Verify the orbit projection with every frozen and evolving state present.
    unaggregated = np.exp(GAMMA * (cube.spins * cube.w) @ cube.spins.T)
    norm = cube.mu @ unaggregated
    joint_weight = cube.mu * norm / (cube.mu @ norm)
    at_t = (vectors @ (np.exp(cube.n*t*(ev-1))[:, None] *
                       (vectors.T @ (root_mu[:, None] * unaggregated / norm)))) / root_mu[:, None]
    scalar = 0.0
    for value in np.unique(cube.magnet):
        subset = cube.magnet == value
        mass = joint_weight[subset].sum()
        scalar += mass * entropy(at_t[:, subset] @ joint_weight[subset] / mass, cube.mu)
    total = entropy(at_t, cube.mu) @ joint_weight
    np.testing.assert_allclose((total, scalar), (dense_entropy["H"], dense_entropy["scalar"]),
                               atol=2e-13, rtol=0)

    free = FreeBox((2, 2, 2), 0.0)
    independent = Preparation(free, GAMMA)
    times = (0.0, 0.125, 1.0, 5.0)
    for t, evolved in zip(times, evolve(independent, times), strict=True):
        m = math.tanh(GAMMA) * math.exp(-t)
        analytic = free.n * ((1 + m) * math.log1p(m) + (1 - m) * math.log1p(-m)) / 2
        result = independent.measure(evolved)
        np.testing.assert_allclose([result["H"], result["ordinary"]], analytic,
                                   atol=1.5e-13, rtol=0)
    uncoupled = Preparation(cube, 0.0)
    result = uncoupled.measure(evolve(uncoupled, [2 * cube.clock])[0])
    assert max(abs(value) for value in result.values()) < 3e-14
    small = Preparation(cube, 0.002)
    at_small = small.measure(evolve(small, [cube.clock])[0])
    weak_h0, weak_loss, _, _ = weak_preparation(cube, cube.clock)
    # Use a visible small coupling to avoid cancellation in direct KL.
    np.testing.assert_allclose(
        (small.entropy0 / small.gamma**2, 1 - at_small["H"] / small.entropy0),
        (weak_h0, weak_loss), atol=3e-6, rtol=0,
    )
    print("Four-site calibration, full frozen-layer sum, independent spins, zero and weak preparation passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("run", "weak", "check"))
    args = parser.parse_args()
    if args.action == "run":
        show()
    elif args.action == "weak":
        show_weak()
    else:
        check()
