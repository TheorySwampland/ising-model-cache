# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Integrate the positive thermal rate and compare with the endpoint spin correlations."""

import argparse
from collections import defaultdict

import numpy as np


def estimates(row):
    counts, leg, overlap_leg, rate, hit = row.T
    leg, overlap_leg, hit = leg/counts, overlap_leg/counts, hit/counts
    rate = rate/(counts*leg[0])
    gain = rate[1:5]/4
    direct = 1 - leg[5]/leg[0]
    return np.array([leg[0], direct, gain.sum(), gain.sum()-direct, *gain, rate[0],
                     np.mean(hit[1:5]), (overlap_leg-leg).mean()/leg[0]])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("chain", nargs="+")
    args = p.parse_args()
    groups = defaultdict(dict)
    for path in args.chain:
        data = np.atleast_1d(np.genfromtxt(path, names=True))
        key = tuple(data[k][0] for k in ("R", "half", "beta", "power", "layer", "burn", "sweeps"))
        seed = data["seed"][0]
        index = 6*data["block"]+data["bin"]
        if seed in groups[key] or len(data)%6 or not np.array_equal(index, np.arange(len(data))):
            raise ValueError(f"duplicate seed or incomplete strata in {path}")
        values = []
        for j in range(6):
            sample = data[data["bin"]==j]
            values.append([len(sample), *(sample[k].sum() for k in ("leg","overlap_leg","rate","hit"))])
        groups[key][seed] = np.array(values)
    print("R half beta power layer burn sweeps seeds masks_per_bin C0 endpoint integrated "
          "difference gain_Q1 gain_Q2 gain_Q3 gain_Q4 initial_rate hit overlap_residual")
    for key, by_seed in sorted(groups.items()):
        rows = np.array(list(by_seed.values()))
        total = rows.sum(axis=0)
        values = estimates(total)
        error = np.full(len(values), np.nan)
        if len(rows)>1:
            loo = np.array([estimates(total-row) for row in rows])
            error = np.sqrt((len(rows)-1)/len(rows)*((loo-loo.mean(axis=0))**2).sum(axis=0))
        print(*key,len(rows),int(total[0,0]),*(f"{v:.6g}({e:.2g})" for v,e in zip(values,error)))


if __name__=="__main__":
    main()
