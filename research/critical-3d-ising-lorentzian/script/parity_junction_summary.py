# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Pool four-arm roots and exterior-box access using complete independent chains."""
import argparse
from collections import defaultdict

import numpy as np

from augmentation_gap_summary import jackknife


def report(paths):
    groups=defaultdict(dict)
    for path in paths:
        data=np.atleast_1d(np.genfromtxt(path,names=True))
        fields=("R","half","beta","burn","seed")
        if not len(data) or any(np.any(data[k]!=data[k][0]) for k in fields):
            raise ValueError(f"inconsistent settings in {path}")
        *settings,seed=[data[k][0] for k in fields]
        unique=np.unique(data["width"])
        first=data[data["width"]==unique[0]]
        for width in unique:
            d=data[data["width"]==width]
            group=groups[(*settings,width)]
            if (seed in group or not np.array_equal(d["sample"],np.arange(len(first)))
                    or np.any(d["roots"]!=first["roots"]) or np.any(d["middle_roots"]>d["roots"])
                    or np.any(d["root_boxes"]>d["access"]) or np.any(d["middle_boxes"]>d["middle_access"])
                    or np.any(d["root_boxes"]>d["roots"]) or np.any(d["draws"]>d["access"])
                    or np.any(d["inverse"]>d["access"]+1e-10)):
                raise ValueError(f"inconsistent four-arm record in {path}")
            group[seed]=d
    print("R half beta burn width middle chains pairs P_root root_mean root_given_hit root_PZ "
          "P_access access_into_split access_mean access_PZ inverse")
    def estimates(row):
        n,hit,root,root2,near,split,count,count2,inv=row
        return [hit/n,root/n,root/hit if hit else np.nan,
                root**2/(n*root2) if root2 else 0,near/n,split/n,count/n,
                count**2/(n*count2) if count2 else 0,inv/n]
    for key,chains in sorted(groups.items()):
        for middle in (False,True):
            rows=[]
            for d in chains.values():
                root=d["middle_roots" if middle else "roots"]
                count=d["middle_access" if middle else "access"]
                inverse=d["middle_inverse" if middle else "inverse"]
                rows.append([len(d),np.count_nonzero(root),root.sum(),(root*root).sum(),np.count_nonzero(count),
                             np.count_nonzero((d["roots"]==0)&(count>0)),count.sum(),(count*count).sum(),inverse.sum()])
            print(*key,int(middle),len(rows),int(sum(x[0] for x in rows)),*jackknife(rows,estimates))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("chain",nargs="+")
    report(p.parse_args().chain)
