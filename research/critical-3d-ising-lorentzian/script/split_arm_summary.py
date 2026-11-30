# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Estimate diluted split-arm visits and the shared-edge cost on each original chain."""
import argparse
from collections import defaultdict

import numpy as np


def report(paths):
    groups = defaultdict(dict)
    for path in paths:
        d = np.atleast_1d(np.genfromtxt(path,names=True))
        names = ("R","half","beta","anchor","burn","seed")
        if not len(d) or any(np.any(d[k]!=d[k][0]) for k in names):
            raise ValueError(f"inconsistent metadata in {path}")
        settings = tuple(d[k][0] for k in names)
        key, seed = settings[:-1], settings[-1]
        hit = np.stack([d[k] for k in ("zero","quarter","half_fill","three_quarters","full")],axis=1)
        steps = d["shared_steps"]
        if (seed in groups[key] or not np.array_equal(d["sample"],np.arange(len(d)))
                or np.any(hit[:,:-1]>hit[:,1:]) or np.any(hit[:,-1]!=1)
                or np.any((steps==0)!=hit[:,0]) or np.any(steps<0)):
            raise ValueError(f"inconsistent split-arm observations in {path}")
        groups[key][seed] = np.r_[len(d), hit[:,:4].sum(axis=0), steps.sum(),
                                   np.count_nonzero(steps>=4), np.exp2(-steps).sum()]
    print("R half beta anchor burn chains pairs zero quarter half_fill three_quarters mean_steps "
          "steps_at_least_four half_path")
    for key,chains in sorted(groups.items()):
        records = np.asarray(list(chains.values()))
        total = records.sum(axis=0)
        estimate = total[1:]/total[0]
        err = np.full_like(estimate,np.nan)
        if len(records)>1:
            leave = total-records
            values = leave[:,1:]/leave[:,0,None]
            err = np.sqrt((len(records)-1)/len(records)*((values-values.mean(axis=0))**2).sum(axis=0))
        print(*key,len(records),int(total[0]),*(f"{v:.6g}({e:.2g})" for v,e in zip(estimate,err)))


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chain",nargs="+")
    report(parser.parse_args().chain)
