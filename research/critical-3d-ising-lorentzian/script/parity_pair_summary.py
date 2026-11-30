# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Compare the parity-only four-point formula and physical measurements on the same chain."""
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
            raise ValueError(f"inconsistent metadata in {path}")
        *key, seed = [d[k][0] for k in fields]
        group = groups[tuple(key)]
        a, b, c = [d["pattern"]==k for k in (3,1,2)]
        forced = a | b | c
        odd, physical, relay = d["odd"], d["physical"], d["matched_relay"]
        if (seed in group or not np.array_equal(d["sample"],np.arange(len(d)))
                or not np.isin(d["pattern"],[0,1,2,3]).all() or np.any(forced>odd)
                or np.any(odd>physical) or np.any(relay<0) or np.any(relay>1) or np.any(relay[forced])):
            raise ValueError(f"inconsistent parity pairing in {path}")
        parity = forced.astype(int)+c
        group[seed] = np.r_[len(d), [v.sum() for v in (a,b,c,forced,parity,odd,physical,relay,
                            parity-physical,forced+relay)]]
    print("R half beta burn chains pairs all_four time alternate forced parity_estimate odd physical "
          "matched_relay parity_minus_physical forced_plus_relay")
    for key,chains in sorted(groups.items()):
        rows = list(chains.values())
        print(*key,len(rows),int(sum(row[0] for row in rows)),*jackknife(rows,lambda row:row[1:]/row[0]))


if __name__=="__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("chain",nargs="+")
    report(p.parse_args().chain)
