# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Original-plaquette and independent-vacuum changes of a latent four-source native parity."""
import argparse
from collections import defaultdict

import numpy as np

from augmentation_gap_summary import jackknife


def report(paths):
    groups=defaultdict(dict)
    for path in paths:
        d=np.atleast_1d(np.genfromtxt(path,names=True))
        keys=("R","half","beta","burn","repeats","seed")
        if not len(d) or any(np.any(d[k]!=d[k][0]) for k in keys):
            raise ValueError(f"inconsistent chain settings in {path}")
        key=tuple(d[k][0] for k in keys[:-1])
        seed=int(d["seed"][0])
        a,b=d["native_label"],d["vacuum_label"]
        diff=(a!=0)&(b!=0)&(a!=b)
        sep=d["physical"]==0
        if (seed in groups[key] or np.any(d["sample"]!=np.arange(len(d)))
                or np.any((a<0)|(a>3)|(b<0)|(b>3)) or np.any(a[sep]!=1)
                or np.any((diff|(a==0)|(b==0))>(d["odd_contact"]>0))
                or np.any(d["odd_contact"]>d["filled_contact"])
                or np.any(d["full_swap"]>d["full_escape"]+1e-10)
                or np.any(d["balanced_swap"]>d["balanced_escape"]+1e-10)
                or np.any(d["full_escape"]>(a!=0)+1e-10)
                or np.any(d["balanced_escape"]>(a!=0)+1e-10)):
            raise ValueError(f"inconsistent native transitions in {path}")
        groups[key][seed]=[len(d),d["physical"].sum(),(a==0).sum(),(a>1).sum(),diff.sum(),
            (diff&sep).sum(),d["odd_contact"].sum(),d["filled_contact"].sum(),d["filled_contact"][sep].sum(),
            *(d[k].sum() for k in ("full_escape","full_swap","balanced_escape","balanced_swap")),
            d["full_swap"][sep].sum(),d["balanced_swap"][sep].sum()]
    print("R half beta burn repeats chains pairs physical base_all base_nonoriginal vacuum_swap sep_vacuum_swap "
          "odd_union filled_union sep_filled face_escape face_swap balanced_escape balanced_swap "
          "sep_face_swap sep_balanced_swap")
    for key,group in sorted(groups.items()):
        rows=list(group.values())
        print(*key,len(rows),sum(row[0] for row in rows),*jackknife(rows,lambda row:row[1:]/row[0]))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chain",nargs="+")
    report(parser.parse_args().chain)
