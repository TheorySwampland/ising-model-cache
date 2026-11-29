# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Sum all median-slab masks and spin layers on the 3x3x3 free cube, R=4."""

import argparse
from collections import defaultdict
from itertools import product

import numpy as np


def correlation(beta, removed, stage=1., layer_sources=False):
    sites = list(product(range(-1, 2), repeat=2))
    spin = 1 - 2 * ((np.arange(512)[:, None] >> np.arange(9)) & 1)
    pairs = [(i, j) for i, (y, z) in enumerate(sites) for j, (u, v) in enumerate(sites)
             if j < i and abs(y-u) + abs(z-v) == 1]
    rows = 2 if layer_sources else 1
    weights = np.ones((rows,512))
    for x in range(-1, 2):
        if x != -1:
            for i, (y, z) in enumerate(sites):
                marked = (x-1, y, z) in removed or (x, y, z) in removed
                coupling = beta * (1-stage) if marked else beta
                same, opposite = np.exp(coupling * np.array([1, -1]))
                blocks = weights.reshape(rows, -1, 2, 1 << i)
                weights = (same * blocks + opposite * blocks[:, :, ::-1, :]).reshape(rows,512)
        energy = np.zeros(512)
        for i, j in pairs:
            marked = (x, *sites[i]) in removed or (x, *sites[j]) in removed
            energy += (1-stage if marked else 1) * spin[:, i] * spin[:, j]
        weights *= np.exp(beta * energy)
        if layer_sources and x==-1:
            weights[1] *= (spin[:,2]+spin[:,6])/2
    norm = weights[0].sum()
    if layer_sources:
        return weights[1] @ ((spin[:,0]+spin[:,8])/2) / norm
    return weights[0] @ (spin[:, 0] * spin[:, 8]) / norm


def enumerate_loss(beta, powers, stage=1., layer_sources=False):
    slab = [(0,x,y) if layer_sources else (x,y,-y) for x,y in product(range(-1,2), repeat=2)]
    groups = {}
    for i, xyz in enumerate(slab):
        groups.setdefault(tuple(t >= 0 for t in xyz), []).append(i)
    weights = np.zeros(len(powers))
    loss = np.zeros(len(powers))
    intact = correlation(beta, set(), layer_sources=layer_sources)
    parent, leaf = (2/5)**(powers/2), 2**(-powers/2)
    for bits in product((0, 1), repeat=len(slab)):
        removed = {xyz for xyz, selected in zip(slab, bits) if selected}
        probability = np.ones(len(powers))
        for indices in groups.values():
            count = sum(bits[i] for i in indices)
            probability *= (parent * leaf**count * (1-leaf)**(len(indices)-count)
                            + (1-parent) * (count == 0))
        relative_loss = 1 - correlation(beta, removed, stage, layer_sources) / intact
        if not -1e-12 <= relative_loss <= 1+1e-12:
            raise ValueError("finite spin deletion outside the GKS bounds")
        weights += probability
        loss += probability * relative_loss
    if not np.allclose(weights, 1, atol=1e-12, rtol=0):
        raise ValueError("slab mask probabilities do not sum to one")
    return intact, loss


def summarize(paths):
    groups = defaultdict(dict)
    for path in paths:
        data = np.atleast_1d(np.genfromtxt(path,names=True))
        key = tuple(data[k][0] for k in ("R", "half", "beta", "power", "burn", "sweeps"))
        key += (int(data["layer"][0]) if "layer" in data.dtype.names else 0,)
        seed = data["seed"][0]
        if seed in groups[key] or not np.array_equal(data["mask"], np.arange(len(data))):
            raise ValueError(f"duplicate seed or incomplete mask indices in {path}")
        groups[key][seed] = np.array([len(data), data["vertices"].sum(),
                                      data["intact"].sum(), data["deleted"].sum()])
    def estimates(row):
        masks, vertices, intact, deleted = row
        return np.array([vertices/masks, intact/masks, deleted/masks, 1-deleted/intact])
    print("R half beta power burn sweeps layer seeds masks mean_vertices intact deleted fractional_loss")
    for key, by_seed in sorted(groups.items()):
        rows = np.array(list(by_seed.values()))
        total = rows.sum(axis=0)
        values = estimates(total)
        error = np.full(len(values),np.nan)
        if len(rows) > 1:
            loo = np.array([estimates(total-row) for row in rows])
            error = np.sqrt((len(rows)-1)/len(rows) * ((loo-loo.mean(axis=0))**2).sum(axis=0))
        print(*key, len(rows), int(total[0]), *(f"{v:.7g}({e:.2g})" for v,e in zip(values,error)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--beta", type=float, default=.221654626)
    parser.add_argument("--stage", type=float, default=1., help="fraction of the incident coupling removed")
    parser.add_argument("--layer", action="store_true", help="use the two source layers and the median time slice")
    parser.add_argument("--chain", nargs="+", help="summarize independent quenched spin simulations")
    args = parser.parse_args()
    if args.chain:
        summarize(args.chain)
    else:
        if not 0 <= args.stage <= 1:
            parser.error("stage must be between zero and one")
        intact, loss = enumerate_loss(args.beta, np.array([1., 1.5]), args.stage, args.layer)
        print("intact_red_leg p1_fractional_loss p15_fractional_loss")
        print(intact, *loss)
