# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Magnetic mass of distinct split pairings after a local cycle-space redraw."""
import argparse
from collections import defaultdict

import numpy as np

from augmentation_gap_summary import jackknife


def report(paths):
    groups = defaultdict(dict)
    widths = [-1,0,2,4,8,16,32]
    for path in paths:
        data = np.atleast_1d(np.genfromtxt(path,names=True))
        fields = ("R","half","beta","burn","draws","seed")
        if not len(data) or any(np.any(data[k]!=data[k][0]) for k in fields):
            raise ValueError(f"inconsistent chain settings in {path}")
        key = tuple(data[k][0] for k in fields[:-1])
        seed = int(data["seed"][0])
        rows = {}
        for width in widths:
            d = data[data["width"]==width]
            if (not len(d) or np.any(d["sample"]!=np.arange(len(d)))
                    or np.any(d["native"]>d["draws"]*d["four"])
                    or np.any(d["alternate"]>d["draws"]*d["four"])
                    or np.any(d["escape"]+d["native"]>d["draws"]*d["four"])
                    or np.any(d["swap"]>d["escape"]) or np.any(d["near_two"]>d["swap"])
                    or np.any(d["near_one"]>d["near_two"])):
                raise ValueError(f"invalid redraw records in {path} at width {width}")
            if rows and any(np.any(d[k]!=ref[k]) for k in ("sample","four","native","physical")):
                raise ValueError(f"redraws on different input samples in {path}")
            if not rows:
                ref = d
            rows[width]=[len(d),d["physical"].sum(),d["four"].sum(),
                         *(d[k].sum()/key[4] for k in ("native","alternate","escape","swap","near_one","near_two"))]
        if seed in groups[key] or len(data)!=len(ref)*len(widths):
            raise ValueError(f"duplicate or incomplete chain in {path}")
        groups[key][seed] = rows
    print("R half beta burn draws chains pairs width physical four native alt_minus_native escape swap "
          "one two short_path_contribution swap_given_four escape_fraction_of_global")
    for key,group in sorted(groups.items()):
        t=np.tanh(key[2])
        for width in widths:
            rows=[[*chain[width],chain[-1][5]] for chain in group.values()]
            def stats(row):
                n,physical,four,native,alt,escape,swap,one,two,full_escape=row
                return [physical/n,four/n,native/n,(alt-native)/n,escape/n,swap/n,one/n,two/n,
                        (t*one+t*t*(two-one))/n,swap/four if four else np.nan,
                        escape/full_escape if full_escape else np.nan]
            print(*key,len(rows),sum(r[0] for r in rows),width,*jackknife(rows,stats))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chain",nargs="+")
    report(parser.parse_args().chain)
