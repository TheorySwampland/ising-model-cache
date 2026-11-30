# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Conditional four-terminal transmission and its contributing block types per independent chain."""
import argparse
from collections import defaultdict

import numpy as np

from augmentation_gap_summary import jackknife


def report(paths):
    groups = defaultdict(dict)
    for path in paths:
        d = np.atleast_1d(np.genfromtxt(path,names=True))
        data = ("R","half","beta","burn","draws","seed")
        if not len(d) or any(np.any(d[k]!=d[k][0]) for k in data):
            raise ValueError(f"inconsistent chain settings in {path}")
        key = tuple(d[k][0] for k in data[:-1])
        seed = int(d["seed"][0])
        if seed in groups[key] or np.any(d["sample"]!=np.arange(len(d))):
            raise ValueError(f"duplicate chain or incomplete records in {path}")
        q = d["transmission"]
        if (np.any(d["physical"]>d["all"]) or np.any(d["forced"]>d["physical"])
                or np.any(q<d["forced"]) or np.any(q>d["all"]+1e-10)
                or np.any(q>np.tanh(key[2])**d["bridges"]+1e-10)
                or np.any(d["fork"]+2*d["four"]>2) or np.any(d["bridges"]>d["balanced"])):
            raise ValueError(f"invalid block transmission in {path}")
        four = d["four"]==1
        has_bridge = d["bridges"]>0
        groups[key][seed] = [len(d),d["physical"].sum(),d["all"].sum(),q.sum(),d["forced"].sum(),
            has_bridge.sum(),np.count_nonzero(d["balanced"]),four.sum(),q[four].sum(),q[has_bridge].sum(),
            d["rank"][four].sum(),d["sites"][four].sum()]
    print("R half beta burn draws chains pairs physical FK_all transmission forced has_balanced_bridge "
          "has_balanced_block has_four_port four_port_contribution bridge_contribution "
          "four_port_conditional_rank four_port_conditional_sites")
    for key,group in sorted(groups.items()):
        rows = list(group.values())
        def stats(row):
            n = row[0]
            local = row[10:12]/row[7] if row[7] else [np.nan]*2
            return [*(row[1:10]/n),*local]
        print(*key,len(rows),sum(r[0] for r in rows),*jackknife(rows,stats))


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chain",nargs="+")
    report(parser.parse_args().chain)
