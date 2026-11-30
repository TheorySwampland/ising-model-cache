# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Pool the quenched exterior test before taking magnetic quotients."""
import argparse
from collections import defaultdict

import numpy as np


def estimate(rows):
    n, m, xy, product, corrected, q, qt, difference = rows
    return np.array([m/n, q/n, qt/n, xy**2/(n*product) if product else np.nan,
                     xy**2/(n*corrected) if corrected else np.nan,
                     difference/m if m else np.nan])


def report(paths):
    groups = defaultdict(dict)
    for path in paths:
        d = np.atleast_1d(np.genfromtxt(path, names=True))
        key = tuple(d[k][0] for k in ("R", "half", "beta", "lag", "burn", "samples"))
        seed = d["seed"][0]
        if seed in groups[key] or not np.array_equal(d["domain"], np.arange(len(d))):
            raise ValueError(f"duplicate seed or incomplete domain indices in {path}")
        if np.any(d["thinned_crossing"]>d["crossing"]+1e-11) or np.any(d["crossing"][d["state"]==2]!=1):
            raise ValueError(f"inconsistent perforated vacuum crossing in {path}")
        groups[key][seed]=d
    print("R half beta lag burn samples min_gap chains domains frequency vacuum thinned "
          "angle_ratio thinned_ratio mean_FK_start_difference")
    for key, chains in sorted(groups.items()):
        for gap in (2, 3):
            rows=[]
            for d in chains.values():
                keep=d["state"]>=gap
                rows.append([len(d), np.count_nonzero(keep), *(d[k][keep].sum() for k in
                             ("xy", "var_product", "thinned_product", "crossing",
                              "thinned_crossing", "xy_start_difference"))])
            rows=np.array(rows)
            total=rows.sum(axis=0)
            v=estimate(total)
            err=np.full_like(v, np.nan)
            if len(rows)>1:
                loo=np.array([estimate(total-row) for row in rows])
                err=np.sqrt((len(rows)-1)/len(rows)*((loo-loo.mean(axis=0))**2).sum(axis=0))
            print(*key, gap, len(rows), int(total[0]), *(f"{a:.7g}({b:.2g})" for a,b in zip(v,err)))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("chain",nargs="+")
    report(p.parse_args().chain)
