# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Summarize the complete product of independent red and blue bridge-trace chains."""
import argparse
from collections import defaultdict

import numpy as np


def ratio(a, b):
    return a/b if b else np.full_like(a, np.nan, dtype=float)


def evaluate(total):
    values = []
    for row in total:
        n, x, x2, hit, y, y2, multi, mid, mid2, midhit = row[:10]
        bands = row[10:].reshape(-1, 2)
        values.extend([x/n, hit/n, ratio(x*x, n*x2), y/n, ratio(y*y, n*y2),
                       ratio(multi, hit), mid/n, midhit/n, ratio(mid*mid, n*mid2)])
        values.extend(ratio(bands, x).ravel())
    values.extend([ratio(total[0, 1], total[1, 1]), ratio(total[0, 7], total[1, 7])])
    return np.array(values)


def report(paths):
    groups = defaultdict(dict)
    shell = {}
    for path in paths:
        d = np.atleast_1d(np.genfromtxt(path, names=True))
        if not np.array_equal(d["same"], [0, 1]):
            raise ValueError(f"expected both source orientations in {path}")
        key = tuple(d[k][0] for k in ("R", "half", "beta", "lag"))
        pair = (int(d["red_seed"][0]), int(d["blue_seed"][0]))
        starts = tuple(int(k[6:]) for k in d.dtype.names if k.startswith("pairs_"))
        if pair in groups[key] or not starts or starts != shell.setdefault(key, starts):
            raise ValueError(f"duplicate block or inconsistent distance bins in {path}")
        fields = ["sum", "square", "hit", "runs", "run_square", "multiple_runs", "middle",
                  "middle_square", "middle_hit"]
        for t in starts:
            fields.extend([f"pairs_{t}", f"within_{t}"])
        groups[key][pair] = np.column_stack([d["nr"]*d["nb"], *(d[k] for k in fields)])
    print("summary R half beta lag same seeds crossed_pairs mean hit edge_bound runs run_bound "
          "multiple_runs_given_hit middle_mean middle_hit middle_bound")
    print("shell R half beta lag same lower all_given_edge within_run_given_edge")
    print("angle R half beta lag all middle")
    for key, blocks in sorted(groups.items()):
        seeds = sorted({s for pair in blocks for s in pair})
        if set(blocks) != {(a, b) for a in seeds for b in seeds}:
            raise ValueError(f"incomplete product of seed chains for {key}")
        total = sum(blocks.values())
        values = evaluate(total)
        err = np.full_like(values, np.nan)
        if len(seeds) > 1:
            # Remove both color chains for a seed, including the mixed off-diagonal blocks.
            loo = np.array([evaluate(sum(row for pair, row in blocks.items() if s not in pair))
                            for s in seeds])
            err = np.sqrt((len(seeds)-1)/len(seeds)*((loo-loo.mean(axis=0))**2).sum(axis=0))
        fields = [f"{v:.6g}({e:.2g})" for v, e in zip(values, err)]
        k = 0
        for same in [0, 1]:
            print("summary", *key, same, len(seeds), int(total[same, 0]), *fields[k:k+9])
            k += 9
            for t in shell[key]:
                print("shell", *key, same, t, *fields[k:k+2])
                k += 2
        print("angle", *key, *fields[k:])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("block", nargs="+")
    report(parser.parse_args().block)
