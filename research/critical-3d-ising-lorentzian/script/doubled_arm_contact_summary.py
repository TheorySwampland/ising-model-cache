# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Common-site mass visible in at least one true red/blue pair versus four-current relay."""
import argparse
from collections import defaultdict

import numpy as np

from augmentation_gap_summary import jackknife


def report(paths):
    groups=defaultdict(dict)
    for path in paths:
        d=np.atleast_1d(np.genfromtxt(path,names=True))
        keys=("R","half","beta","burn","seed")
        if not len(d) or any(np.any(d[k]!=d[k][0]) for k in keys):
            raise ValueError(f"inconsistent doubled chain in {path}")
        key=tuple(d[k][0] for k in keys[:-1]); seed=int(d["seed"][0])
        n=d["common"];v=d["direct"];e=d["cross"]
        if (seed in groups[key] or np.any(d["sample"]!=np.arange(len(d)))
                or np.any(v>np.minimum(d["red_seen"],d["blue_seen"]))
                or np.any(np.maximum(d["red_seen"],d["blue_seen"])>n)
                or np.any(n>np.minimum(d["red"],d["blue"])) or np.any((n>0)>d["anywhere"])
                or np.any((v>0)&(e==0)) or np.any(e>4)):
            raise ValueError(f"inconsistent common-site counts in {path}")
        groups[key][seed]=[len(d),n.sum(),(n*n).sum(),v.sum(),(v*v).sum(),(n>0).sum(),(v>0).sum(),
            ((n>0)&(e==0)).sum(),np.count_nonzero(8*d["diameter"]>=key[0]),(e>0).sum(),e.sum()/4,
            d["red_seen"].sum()+d["blue_seen"].sum(),len(set(zip(d["a"],d["b"]))),
            len(set(zip(d["c"],d["d"])))]
    print("R half beta burn chains pairs common visible visible_fraction one_side_fraction overlap visible_overlap "
          "overlap_no_cross spread cross_union one_cross PZ_common PZ_visible mean_distinct_red_pairs mean_distinct_blue_pairs")
    for key,group in sorted(groups.items()):
        rows=list(group.values())
        def stats(row):
            n,x,x2,v,v2,hits,vis,miss,wide,cross,phys,one,*_ = row
            return [x/n,v/n,v/x if x else np.nan,one/(2*x) if x else np.nan,hits/n,vis/n,miss/n,
                    wide/n,cross/n,phys/n,x*x/(n*x2) if x2 else 0,v*v/(n*v2) if v2 else 0]
        print(*key,len(rows),sum(row[0] for row in rows),*jackknife(rows,stats),
              *(f"{np.mean([r[k] for r in rows]):.1f}" for k in (-2,-1)))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chain",nargs="+")
    report(parser.parse_args().chain)
