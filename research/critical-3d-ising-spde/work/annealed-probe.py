# /// script
# dependencies = ["numpy>=2,<3", "scipy>=1.12,<2"]
# ///
"""Integrate the whole annealed Ising spin law and compare its quadratic approximation."""

import argparse
from functools import lru_cache
from itertools import combinations, product
import math
import os
from pathlib import Path
import runpy

for setting in ("VECLIB_MAXIMUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[setting] = "1"

import numpy as np
from scipy.special import ndtri, roots_hermitenorm
from scipy.stats import qmc


OLD = runpy.run_path(str(Path(__file__).with_name("quenched-probe.py")))
STRENGTHS = (0.125, 0.5, 1., 2.)
SHAPES = ((2, 2, 2), (2, 2, 3))


class Graph:
    def __init__(self, shape, beta):
        p = OLD["Probe"](shape, beta)
        self.shape, self.n = shape, p.n
        self.mu, self.X, self.K, self.w = np.exp(p.log_mu), p.X, p.K, p.w
        self.spins = (self.X/np.sqrt(self.w)).round().astype(int)
        self.masks = np.arange(1 << p.n)
        spatial = OLD["RELEASE"]["FreeBox"](shape, beta).average.tocsc().indices
        self.spatial = spatial
        _, self.orbits, self.sizes = np.unique(np.minimum(spatial, spatial[::-1]),
                                               return_inverse=True, return_counts=True)
        eig, basis = np.linalg.eigh(self.K)
        self.eig, self.modes = eig, self.X @ basis
        neighbors = []
        coords = list(product(*(range(m) for m in shape)))
        for i, x in enumerate(coords):
            for j, y in enumerate(coords[:i]):
                if sum(abs(a-b) for a, b in zip(x, y, strict=True)) == 1:
                    neighbors.append((i, j))
        self.walls = sum((self.spins[:, i] != self.spins[:, j]).astype(int) for i, j in neighbors)
        self.magnet = np.abs(self.spins.sum(axis=1))
        edge = (coords.index((0, 0, 0)), coords.index((0, 0, 1)))
        face = [coords.index(v) for v in ((0,0,0), (1,0,0), (1,1,0), (0,1,0))]
        self.events = {
            "parallel": self.magnet == self.n, "zero_M": self.magnet == 0,
            "edge_agreement": self.spins[:, edge[0]] == self.spins[:, edge[1]],
            "face_checker": np.all(self.spins[:, face] != self.spins[:, np.roll(face, -1)], axis=1),
            "bipartite": self.walls == len(neighbors),
            "variance_one_magnet_square": (self.X @ p.u)**2,
        }

    def quadratic(self, t):
        log_a = np.sum(np.log1p(t*self.eig) - np.log1p(2*t*self.eig)/2)
        exponent = log_a - t*t/2*(self.modes**2 @ (self.eig/(1+2*t*self.eig)))
        mass_delta = self.mu @ np.expm1(exponent)
        return mass_delta, np.exp(exponent-np.log1p(mass_delta))

    def strong_ratio(self):
        exponent = (self.modes**2 @ (1/self.eig))/8
        law = np.exp(exponent)
        return law/(self.mu @ law)

    def leading(self):
        pairs = np.einsum("si,sj->sij", self.X, self.X).reshape(len(self.X), -1)
        K = self.K
        wick = (np.einsum("ij,kl->ijkl", K, K) + np.einsum("ik,jl->ijkl", K, K)
                + np.einsum("il,jk->ijkl", K, K))
        tensor = wick.reshape(self.n**2, self.n**2) - pairs.T @ (self.mu[:, None]*pairs)
        contracted = tensor @ K.ravel()
        mass_coefficient = -(K.ravel() @ contracted)/8
        polynomial = (np.sum((pairs @ tensor)*pairs, axis=1) - 12*(pairs @ contracted))/24
        return mass_coefficient, polynomial-self.mu @ polynomial


def noise_operator(values, magnet):
    """Apply independent binary noise on each coordinate for all rows in parallel."""
    g = np.broadcast_to(values, (len(magnet), values.shape[-1])).copy()
    for i in range(magnet.shape[1]):
        view = g.reshape(len(g), -1, 2, 1 << i)
        half_sum = (view[:, :, 1, :] + view[:, :, 0, :])/2
        half_diff = magnet[:, i, None, None]*(view[:, :, 1, :]-view[:, :, 0, :])/2
        view[:, :, 0, :] = half_sum-half_diff
        view[:, :, 1, :] = half_sum+half_diff
    return g


def conditional_ratio(prior, magnet):
    denominator = noise_operator(prior, magnet)
    return noise_operator(1/denominator, magnet)


@lru_cache(maxsize=None)
def sparse_rule(n, r, level):
    # Combine nonnested odd Gauss-Hermite products. All one-dimensional rules
    # share their origin; each nonzero radius identifies its generating order.
    radii, weights, central = [[]], [[]], [1.]
    for j in range(1, level+1):
        x, w = roots_hermitenorm(2*j+1)
        w /= math.sqrt(2*math.pi)
        radii.append(x[j+1:])
        weights.append(2*w[j+1:])
        central.append(w[j])
    coefficient = np.array([1.])
    for _ in range(n-r):
        coefficient = np.convolve(coefficient, central)[:level+1]
    signs = [(-1)**j*math.comb(n-1, j) for j in range(min(level,n-1)+1)]
    combined = np.convolve(coefficient, signs)[:level+1]
    nodes, masses = [], []

    def visit(depth, budget, point, weight):
        if depth == r:
            nodes.append(tuple(point))
            masses.append(weight*combined[budget])
            return
        for order in range(1, budget-(r-depth-1)+1):
            for radius, w in zip(radii[order], weights[order], strict=True):
                point.append(radius)
                visit(depth+1, budget-order, point, weight*w)
                point.pop()

    visit(0, level, [], 1.)
    return np.array(nodes), np.array(masses)


def sparse_density(graph, t, level):
    result = np.ones(len(graph.mu))
    # On a singleton the zero-field marginal is exactly fair and its sign
    # averaged conditional density is one. All terms therefore start at r=2.
    for r in range(2, min(graph.n, level)+1):
        nodes, weights = sparse_rule(graph.n, r, level)
        sites_list = list(combinations(range(graph.n), r))
        masks = np.array([sum(1 << i for i in sites) for sites in sites_list])
        _, first, multiplicity = np.unique(graph.spatial[masks], return_index=True, return_counts=True)
        for index, count in zip(first, multiplicity, strict=True):
            sites = sites_list[index]
            indices = np.array(sites)
            labels = ((graph.spins[:, indices]+1)//2) @ (1 << np.arange(r))
            prior = (1 << r)*np.bincount(labels, weights=graph.mu, minlength=1 << r)
            correction = np.zeros(1 << r)
            for start in range(0, len(nodes), 1024):
                magnet = np.tanh(nodes[start:start+1024]*np.sqrt(t*graph.w[indices]))
                correction += weights[start:start+1024] @ (conditional_ratio(prior, magnet)-1)
            # All subsets in this orbit add up to its size times a spatial
            # average of the representative. Global spin reversal is exact.
            sym = np.bincount(graph.orbits, weights=correction[labels])/graph.sizes
            result += count*sym[graph.orbits]
    mass = graph.mu @ result
    if abs(mass-1) > 4e-8:
        raise ArithmeticError(f"sparse rule mass drift {mass-1}")
    return result/mass


def rms_blocks(graph, t, repeats, power):
    measured = []
    prior = len(graph.mu)*graph.mu
    for j in range(repeats):
        seed = np.random.SeedSequence([29633, *graph.shape, j]).generate_state(1)[0]
        net = qmc.Sobol(graph.n, scramble=True, bits=52, seed=int(seed)).random_base2(power)
        mag = np.tanh(np.sqrt(t*graph.w)*ndtri((1+net)/2))
        ratio = np.zeros(len(prior))
        for first in range(0, len(mag), 16):
            ratio += conditional_ratio(prior, mag[first:first+16]).sum(axis=0)
        pooled = np.bincount(graph.orbits, weights=ratio, minlength=len(graph.sizes))
        measured.append((pooled/(len(mag)*graph.sizes))[graph.orbits])
    return np.array(measured)


def readings(graph, true_ratio, approx):
    signed = graph.mu*(true_ratio-approx)
    return np.array([np.abs(signed).sum()/2, *[signed @ event for event in graph.events.values()]])


def groups(graph, difference):
    for m in range(0,graph.n+1,2):
        group = graph.magnet == m
        print("absM",m,"signed",difference[group].sum(),
              "positive",np.maximum(difference[group],0).sum(),
              "negative",np.maximum(-difference[group],0).sum())
    for k in np.unique(graph.walls):
        print("walls",k,"signed",difference[graph.walls == k].sum())


def check():
    for shape in SHAPES:
        graph = Graph(shape, OLD["BETA"])
        leading_mass, H = graph.leading()
        d0, approximate = graph.quadratic(0.)
        np.testing.assert_allclose([d0, np.max(np.abs(approximate-1)), graph.mu @ H],
                                   0., atol=3e-14, rtol=0)
        field = np.linspace(0.1,1.1,graph.n)
        if graph.n == 8:
            logits = (graph.spins*field) @ graph.spins.T + np.log(graph.mu)
            prob = np.exp(logits-logits.max(axis=1,keepdims=True))
            direct = (prob/prob.sum(axis=1,keepdims=True)).mean(axis=0)/graph.mu
            via_signs = conditional_ratio(len(graph.mu)*graph.mu,np.tanh(field[None,:]))[0]
            np.testing.assert_allclose(direct,via_signs,atol=2e-13,rtol=0)
        coeff = []
        for t in (0.008, 0.004):
            mass, approximate = graph.quadratic(t)
            actual = sparse_density(graph, t, 4)
            coeff.append((actual-approximate)/t**4)
        measured = readings(graph, actual, approximate)
        reference = readings(graph, 1+H, np.ones(len(H)))
        signed_error = (graph.mu @ np.abs(2*coeff[-1]-coeff[0]-H))/(graph.mu @ np.abs(H))
        print(f"{shape}: mass/t⁴={mass/t**4:.9g}, coefficient={leading_mass:.9g}, "
              f"TV/t⁴={measured[0]/t**4:.9g}, coefficient={reference[0]:.9g}, "
              f"two-step signed L1 relative error={signed_error:.5g}")
        assert abs(mass/t**4/leading_mass-1) < 0.04
        assert abs(measured[0]/t**4/reference[0]-1) < 0.07
        assert signed_error < 0.01
    graph = Graph((2, 2, 2), 0.)
    for t in (0.125, 1., 2.):
        delta, normalized = graph.quadratic(t)
        truth = math.exp(graph.n*(math.log1p(t)-math.log1p(2*t)/2-t*t/(2+4*t)))
        np.testing.assert_allclose([delta+1, np.max(abs(normalized-1))], [truth,0.],
                                   rtol=0, atol=4e-14)
        np.testing.assert_allclose(sparse_density(graph,t,3), 1., atol=2e-13, rtol=0)
    J, t = 0.7, 0.002
    rho = math.tanh(J)
    w = 1/(1+rho)
    z, weights = roots_hermitenorm(40)
    weights /= math.sqrt(2*math.pi)
    m2 = np.tanh(z*math.sqrt(t*w))**2
    x2 = np.outer(m2,m2)
    true = rho*(weights @ ((1-x2)/(1-rho**2*x2)) @ weights)
    delta_j = t*t*rho*w*w/((1+2*t*w)**2-(2*t*w*rho)**2)
    effective = math.tanh(J-delta_j)
    derivative = -rho*(1-rho**2)*w**4*(10/3+4*rho**2)
    assert abs((true-effective)/(t**4*derivative)-1) < 0.03
    print("Zero field, independent spins, explicit sign sum, dimer and signed leading terms passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("sparse", "scramble", "coefficient", "limit", "check"))
    parser.add_argument("--level", type=int, default=12)
    parser.add_argument("--repeats", type=int, default=16)
    parser.add_argument("--power", type=int, default=10)
    parser.add_argument("--strength", type=float, nargs="+", default=STRENGTHS)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    if args.level < 1 or args.repeats < 2 or args.power < 1 or min(args.strength) < 0:
        parser.error("require nonnegative strengths, positive level and power, and at least two scrambles")
    if args.action == "check":
        check()
    else:
        for shape in SHAPES:
            graph = Graph(shape, OLD["BETA"])
            print("shape", shape, "readings", ["TV", *graph.events], flush=True)
            if args.action == "coefficient":
                mass, H = graph.leading()
                print("mass", mass, "readings", readings(graph, 1+H, np.ones(len(H))))
                print("unnormalized half-L1 coefficient", graph.mu @ np.abs(H-mass)/2)
                groups(graph, graph.mu*H)
                continue
            if args.action == "limit":
                print(readings(graph,1/(len(graph.mu)*graph.mu),graph.strong_ratio()))
                continue
            for t in args.strength:
                mass, approx = graph.quadratic(t)
                if args.action == "sparse":
                    true = sparse_density(graph, t, args.level)
                    print("t",t,"mass_delta",mass,"raw_half_L1",
                          graph.mu @ np.abs(true-(1+mass)*approx)/2,
                          "readings",readings(graph,true,approx),flush=True)
                    if args.details:
                        groups(graph, graph.mu*(true-approx))
                else:
                    data = rms_blocks(graph,t,args.repeats,args.power)
                    mean = data.mean(axis=0)
                    result = readings(graph,mean,approx)
                    leave = np.array([readings(graph,(len(data)*mean-row)/(len(data)-1),approx)
                                      for row in data])
                    error = np.sqrt((len(data)-1)/len(data)*np.sum((leave-leave.mean(axis=0))**2,axis=0))
                    print("t",t,"mass_delta",mass,"readings",result,"se",error,flush=True)
