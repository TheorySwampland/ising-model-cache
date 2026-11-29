# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Pool distinct pivotal hits and the temperature slope they imply."""
import argparse
from collections import defaultdict

import numpy as np


def estimates(row,beta):
    n,total,median,marked,hit,native=row
    factor=beta/(np.sinh(beta)*np.cosh(beta))
    return np.array([total/n,median/n,marked/n,factor*marked/n,hit/n,native/n,
                     marked/hit if hit else np.nan,hit/native if native else np.nan])

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("chain",nargs="+")
    p.add_argument("--retained",action="store_true",help="summarize the mixed-domain switching experiment")
    args=p.parse_args()
    groups=defaultdict(dict)
    for filename in args.chain:
        all_data=np.atleast_1d(np.genfromtxt(filename,names=True))
        for power in np.unique(all_data["power"]):
            data=all_data[all_data["power"]==power]
            key=tuple(data[k][0] for k in ("R","half","beta","lag","power"))
            seed=data["seed"][0]
            index="mask" if args.retained else "sample"
            if seed in groups[key] or not np.array_equal(data[index],np.arange(len(data))):
                raise ValueError(f"duplicate seed or incomplete sample indices in {filename}")
            fields=(("vertices","odd_cut","source_cut","original_vacuum_cut","magnetic_loss") if args.retained
                    else ("total","median","marked","hit","native"))
            groups[key][seed]=np.array([len(data),*(data[k].sum() for k in fields)])
    if args.retained:
        print("R half beta lag power seeds masks vertices odd_cut source_cut original_vacuum_cut magnetic_loss difference")
    else:
        print("R half beta lag power seeds trials bridges median marked initial_rate distinct native "
              "marked_per_hit distinct_over_native")
    for key,by_seed in sorted(groups.items()):
        rows=np.array(list(by_seed.values()))
        def evaluate(row):
            if args.retained:
                return np.r_[row[1:],row[-1]-row[-2]]/row[0]
            return estimates(row,key[2])
        total=rows.sum(axis=0); values=evaluate(total)
        errors=np.full(len(values),np.nan)
        if len(rows)>1:
            loo=np.array([evaluate(total-r) for r in rows])
            errors=np.sqrt((len(rows)-1)/len(rows)*((loo-loo.mean(axis=0))**2).sum(axis=0))
        print(*key,len(rows),int(total[0]),*(f"{v:.6g}({e:.2g})" for v,e in zip(values,errors)))
