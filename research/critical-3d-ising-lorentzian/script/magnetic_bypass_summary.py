# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Mass of physical contact certified by lost bypass paths and forced edge parities."""
import argparse
from collections import defaultdict

import numpy as np

from augmentation_gap_summary import jackknife


def report(paths):
    groups=defaultdict(dict)
    for path in paths:
        data=np.atleast_1d(np.genfromtxt(path,names=True))
        fields=("R","half","beta","burn","seed")
        if not len(data) or len(data)%2 or any(np.any(data[k]!=data[k][0]) for k in fields):
            raise ValueError(f"invalid bypass chain in {path}")
        key=tuple(data[k][0] for k in fields[:-1])
        seed=int(data["seed"][0]); plain,full=data[::2],data[1::2]
        if (seed in groups[key] or np.any(plain["coins"]!=0) or np.any(full["coins"]!=1)
                or np.any(plain["sample"]!=np.arange(len(plain))) or np.any(full["sample"]!=plain["sample"])
                or np.any(full["physical"]!=plain["physical"]) or np.any(plain["forced"]>full["forced"])
                or np.any(plain["forbidden"]>full["forbidden"]) or np.any(plain["actual_cut"]>full["actual_cut"])
                or np.any(data["forced"]>data["realized"]) or np.any(data["realized"]>data["actual_cut"])
                or np.any(data["actual_cut"]>data["physical"]) or np.any(data["rank"]>data["gates"])
                or not np.allclose(data["bound"],np.where(data["forced"],1,1-.5**data["rank"]),rtol=1e-10)):
            raise ValueError(f"inconsistent bypass rank in {path}")
        groups[key][seed]=(plain,full)
    print("R half beta burn chains pairs coins physical base_meets forced new_bridge rank_at_least_two "
          "rank_credit bound realized_minus_bound actual_cut physical_minus_bound")
    for key,group in sorted(groups.items()):
        for coin in (0,1):
            rows=[]
            for pair in group.values():
                d=pair[coin]
                rows.append([len(d),d["physical"].sum(),d["meets"].sum(),d["forced"].sum(),
                    (d["rank"]>0).sum(),(d["rank"]>1).sum(),(d["bound"]-d["forced"]).sum(),
                    d["bound"].sum(),(d["realized"]-d["bound"]).sum(),d["actual_cut"].sum(),
                    (d["physical"]-d["bound"]).sum()])
            print(*key,len(rows),sum(r[0] for r in rows),coin,*jackknife(rows,lambda row:row[1:]/row[0]))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chain",nargs="+")
    report(parser.parse_args().chain)
