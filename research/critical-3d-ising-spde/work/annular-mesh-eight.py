"""Uniform temperature bounds for the one-cell R4 and independent 16-cell R6/R8."""

import argparse
import csv
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"
ARCHIVED = runpy.run_path(str(HERE / "annular-interval.py"))
MESH = runpy.run_path(str(HERE / "annular-mesh.py"))
CELLS = 16
TRIALS = 256


def read_eight(path):
    rows = []
    with path.open(newline="") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames != ["trial", "lower_mask", "upper_mask"]:
            raise ValueError("unexpected radius-eight sample schema")
        for j, row in enumerate(reader):
            low, high = int(row["lower_mask"]), int(row["upper_mask"])
            if int(row["trial"]) != j or not 0 <= low <= high < 1 << CELLS or low & ~high:
                raise ValueError(f"invalid R8 cellwise events at trial {j}")
            rows.append((low, high))
    if len(rows) != TRIALS:
        raise ValueError(f"expected all frozen {TRIALS} R8 trials")
    return rows


def count_cells(rows):
    return [(sum((lo >> j) & 1 for lo, hi in rows), sum((hi >> j) & 1 for lo, hi in rows))
            for j in range(CELLS)]


def extremes(cells):
    return min(left for left, right in cells), max(right for left, right in cells)


def summarize(four_path, six_path, eight_path):
    four = ARCHIVED["read_trials"](four_path, 3072, 11438)
    six = MESH["read_masks"](six_path)
    eight = read_eight(eight_path)
    cells = count_cells(eight)
    six_cells = count_cells(six)
    print("R8_cell,beta_low,beta_high,lower_count,upper_count,unresolved")
    for j, (left, right) in enumerate(cells):
        a = (21642 + 1298 * j / CELLS) / 100000
        b = (21642 + 1298 * (j + 1) / CELLS) / 100000
        print(f"{j+1},{a:.8f},{b:.8f},{left},{right},{right-left}")
    bounds = [
        (4, len(four), sum(row["interval_lower"] for row in four), sum(row["interval_upper"] for row in four)),
        (6, len(six), *extremes(six_cells)),
        (8, len(eight), *extremes(cells)),
    ]
    lower, upper = ARCHIVED["BINOMIAL"]["lower"], ARCHIVED["BINOMIAL"]["upper"]
    common_lower, both_lower = [], []
    print("radius,n,lower_count,upper_count,one_radius_95_lower,one_radius_95_upper,"
          "three_lowers_95,six_ends_95_lower,six_ends_95_upper")
    for radius, n, left, right in bounds:
        individual = lower(left, n, 0.025), upper(right, n, 0.025)
        all_lowers = lower(left, n, 0.05/3)
        both = lower(left, n, 0.05/6), upper(right, n, 0.05/6)
        print(f"{radius},{n},{left},{right},{individual[0]:.9f},{individual[1]:.9f},"
              f"{all_lowers:.9f},{both[0]:.9f},{both[1]:.9f}")
        common_lower.append(all_lowers)
        both_lower.append(both[0])
    print(f"three_lowers_joint_95_min,{min(common_lower):.9f}")
    print(f"six_ends_joint_95_min,{min(both_lower):.9f}")
    intersection = sum(lo == 2**CELLS-1 for lo, hi in eight)
    union = sum(hi != 0 for lo, hi in eight)
    print(f"samplewise_all_lower_or_any_upper,{intersection},{union},"
          f"{lower(intersection, len(eight), 0.025):.9f},{upper(union, len(eight), 0.025):.9f}")
    alpha = 0.05 / 4
    difference_low = min(lower(lo8, len(eight), alpha) - upper(hi6, len(six), alpha)
                         for (lo8, _), (_, hi6) in zip(cells, six_cells))
    difference_high = max(upper(hi8, len(eight), alpha) - lower(lo6, len(six), alpha)
                          for (_, hi8), (lo6, _) in zip(cells, six_cells))
    print(f"matched_temperature_difference_joint_95,{difference_low:.9f},{difference_high:.9f}")
    alpha = 0.05 / (2 * CELLS)
    early = lower(cells[0][0], len(eight), alpha)
    late = upper(cells[-1][1], len(eight), alpha)
    print(f"all_R8_cell_ends_joint_95,first_lower,{early:.9f},last_upper,{late:.9f},"
          f"separation,{early-late:.9f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--four", type=Path, default=OUT / "annular-interval.csv")
    parser.add_argument("--six", type=Path, default=OUT / "annular-mesh.csv")
    parser.add_argument("--eight", type=Path, default=OUT / "annular-mesh-eight.csv")
    args = parser.parse_args()
    summarize(args.four, args.six, args.eight)
