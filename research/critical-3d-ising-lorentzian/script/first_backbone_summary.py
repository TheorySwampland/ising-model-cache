# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Direct first encounters and the independently normalized expansion by region."""
import argparse
from collections import defaultdict

import numpy as np

from augmentation_gap_summary import jackknife


def read(paths):
    chains = defaultdict(dict)
    for path in paths:
        d = np.atleast_1d(np.genfromtxt(path, names=True))
        fields = ("R","half","beta","burn","seed")
        if not len(d) or len(d)%2 or any(np.any(d[k]!=d[k][0]) for k in fields):
            raise ValueError(f"invalid chain settings in {path}")
        key = tuple(d[k][0] for k in fields[:-1])
        seed = int(d["seed"][0])
        if seed in chains[key]:
            raise ValueError(f"duplicate chain {seed} for {key}")
        outside, inside = d[::2], d[1::2]
        if (np.any(outside["inner"]!=0) or np.any(inside["inner"]!=1)
                or np.any(outside["sample"]!=np.arange(len(outside)))
                or np.any(inside["sample"]!=outside["sample"])
                or any(np.any(outside[k]!=inside[k]) for k in ("physical","backbone","native"))
                or np.any(outside["first"]+inside["first"]!=outside["backbone"])
                or np.any(d["backbone"]>d["native"]) or np.any(d["draws"]>d["common"])
                or np.any((d["common"]>0)!=(d["draws"]>0))
                or np.any(d["odd_joint"]>d["joint"]+1e-9)
                or np.any(d["joint"]>np.minimum(d["avoids"],d["resumes"])+1e-9)
                or np.any(np.maximum(d["avoids"],d["resumes"])>d["common"]+1e-9)):
            raise ValueError(f"inconsistent first-hit records in {path}")
        chains[key][seed] = (outside,inside)
    return chains


def statistics(row):
    n, p, h, native, first, common, avoids, resumes, joint, odd = row
    conditional = np.array([avoids,resumes,joint])/common if common else [np.nan]*3
    return [p/n,h/n,native/n,first/n,common/n,*conditional,joint/n,odd/n,(joint-first)/n]


def report(paths):
    print("R half beta burn chains pairs region physical backbone native first common "
          "avoid_per_root resume_per_root joint_per_root expanded odd_expanded difference")
    for key, group in sorted(read(paths).items()):
        for region in ("all","inner","outer"):
            rows = []
            for out, mid in group.values():
                area = {"all":(out,mid), "inner":(mid,), "outer":(out,)}[region]
                columns = ("first","common","avoids","resumes","joint","odd_joint")
                rows.append([len(out), *(out[k].sum() for k in ("physical","backbone","native")),
                             *(sum(d[k].sum() for d in area) for k in columns)])
            print(*key,len(rows),int(sum(r[0] for r in rows)),region,*jackknife(rows,statistics))


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chain",nargs="+")
    report(parser.parse_args().chain)
