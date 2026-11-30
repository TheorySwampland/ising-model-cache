# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Distribution of the unique center, in the original paired law and conditional on four-arm contact."""
import argparse
from collections import defaultdict

import numpy as np

from augmentation_gap_summary import jackknife


def report(paths):
    groups = defaultdict(dict)
    for path in paths:
        d = np.atleast_1d(np.genfromtxt(path,names=True))
        fields = ("R","half","beta","burn","seed")
        if not len(d) or any(np.any(d[k]!=d[k][0]) for k in fields):
            raise ValueError(f"invalid chain in {path}")
        key = tuple(d[k][0] for k in fields[:-1])
        seed = int(d["seed"][0])
        if seed in groups[key] or np.any(d["sample"]!=np.arange(len(d))):
            raise ValueError(f"repeated chain or missing sample in {path}")
        r = key[0]
        hit = d["vertices"]>0
        singleton = d["vertices"]==1
        if (np.any(hit!=(d["roots"]>0)) or np.any(d["roots"]>d["vertices"])
                or np.any(singleton!=(hit & (d["rank"]==0)))
                or np.any(singleton!=(hit & (d["diameter"]==0)))
                or np.any(d["inner"]>d["touches"]) or np.any(d["touches"]>hit)):
            raise ValueError(f"inconsistent center in {path}")
        groups[key][seed] = [len(d),hit.sum(),singleton.sum(),np.count_nonzero(singleton & d["inner"].astype(bool)),
            np.count_nonzero(singleton & (d["arms"]==4)),np.count_nonzero(hit & (d["diameter"]<=3)),
            np.count_nonzero(hit & (4*d["diameter"]>=r)),np.count_nonzero(hit & (2*d["diameter"]>=r)),
            d["vertices"].sum(),d["rank"].sum(),d["diameter"].sum()/r,
            np.count_nonzero(d["arms"]==4),d["inner"].sum(),d["touches"].sum()]
    print("R half beta burn chains pairs P4 singleton inner_singleton singleton_four_arms "
          "small_diameter large_quarter large_half conditional_size conditional_rank conditional_diameter_over_R "
          "four_outer_arms inside_inner touches_inner")
    for key,chains in sorted(groups.items()):
        def stats(row):
            n,hits,*_ = row
            conditional = row[8:11]/hits if hits else [np.nan]*3
            return [*(row[1:8]/n),*conditional,*(row[11:]/n)]
        rows = list(chains.values())
        print(*key,len(rows),sum(q[0] for q in rows),*jackknife(rows,stats))


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chain",nargs="+")
    report(parser.parse_args().chain)
