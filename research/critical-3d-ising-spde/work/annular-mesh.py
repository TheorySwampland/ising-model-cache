"""Recover cellwise counts and a uniform probability bracket from the frozen experiment."""

import argparse
import csv
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "annular-mesh.csv"
BINOMIAL = runpy.run_path(str(HERE / "annular-probe.py"))
CELLS = 16
TRIALS = 1216


def read_masks(path):
    with path.open(newline="") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames != ["trial", "lower_mask", "upper_mask"]:
            raise ValueError("unexpected CSV columns")
        rows = []
        for j, row in enumerate(reader):
            lo, hi = int(row["lower_mask"]), int(row["upper_mask"])
            if int(row["trial"]) != j or not (0 <= lo <= hi < 1 << CELLS) or lo & ~hi:
                raise ValueError(f"invalid trial {j}")
            rows.append((lo, hi))
    if len(rows) != TRIALS:
        raise ValueError(f"expected the frozen {TRIALS} complete trials, found {len(rows)}")
    return rows


def summarize(path):
    rows = read_masks(path)
    counts = [
        (sum((lo >> j) & 1 for lo, hi in rows), sum((hi >> j) & 1 for lo, hi in rows))
        for j in range(CELLS)
    ]
    low = min(pair[0] for pair in counts)
    high = max(pair[1] for pair in counts)
    print("cell,beta_low,beta_high,lower_count,upper_count,unresolved")
    endpoints = [(21642 + 1298 * j / CELLS) / 100000 for j in range(CELLS + 1)]
    for j, (lo, hi) in enumerate(counts):
        print(f"{j + 1},{endpoints[j]:.8f},{endpoints[j + 1]:.8f},{lo},{hi},{hi-lo}")
    print(f"extrema,{low},{high},sample_size,{len(rows)}")
    print("one_sided_alpha,uniform_lower,uniform_upper")
    for alpha in (0.025, 0.0125, 0.05 / 6, 0.00625):
        left = BINOMIAL["lower"](low, len(rows), alpha)
        right = BINOMIAL["upper"](high, len(rows), alpha)
        print(f"{alpha:.10f},{left:.9f},{right:.9f}")
    all_low = sum(lo == (1 << CELLS) - 1 for lo, hi in rows)
    any_high = sum(hi != 0 for lo, hi in rows)
    left = BINOMIAL["lower"](all_low, len(rows), 0.025)
    right = BINOMIAL["upper"](any_high, len(rows), 0.025)
    print(f"samplewise_all_lower_or_any_upper,{all_low},{any_high},{left:.9f},{right:.9f}")
    alpha = 0.05 / (2 * CELLS)
    first_low = BINOMIAL["lower"](counts[0][0], len(rows), alpha)
    last_high = BINOMIAL["upper"](counts[-1][1], len(rows), alpha)
    print(f"all_cell_ends_joint_95,first_lower,{first_low:.9f},"
          f"last_upper,{last_high:.9f},separation,{first_low-last_high:.9f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", nargs="?", type=Path, default=RAW)
    summarize(parser.parse_args().raw)
