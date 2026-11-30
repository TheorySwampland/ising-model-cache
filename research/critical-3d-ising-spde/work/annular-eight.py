"""Summarize three simultaneous physical lower bounds and the paired temperature widths."""

import argparse
from pathlib import Path
import runpy
from statistics import mean


HERE = Path(__file__).resolve().parent
REFERENCE = runpy.run_path(str(HERE / "annular-interval.py"))
BINOMIAL = REFERENCE["BINOMIAL"]
OUTPUT = HERE.parent / "output"
SHELLS = ((4, 3072, 11438), (6, 1536, 40678), (8, 288, 98910))


def summary(paths):
    lower, upper = BINOMIAL["lower"], BINOMIAL["upper"]
    lower_bounds = []
    for (radius, n, mobile), path in zip(SHELLS, paths, strict=True):
        rows = REFERENCE["read_trials"](path, n, mobile)
        low, fixed_low, fixed_high, high = (
            sum(row[name] for row in rows) for name in REFERENCE["EVENTS"]
        )
        primary = lower(low, n, 0.05 / 3)
        lower_bounds.append(primary)
        print(f"R={radius},N={n},outer_counts={low}/{high},fixed_counts={fixed_low}/{fixed_high},"
              f"three_radius_simultaneous_one_sided_lower={primary:.9f}")
        for label, lo, hi, alpha in (
            ("one_radius_physical", low, high, 0.025),
            ("three_radius_physical", low, high, 0.05 / 6),
            ("all_brackets_physical", low, high, 0.05 / 12),
            ("all_brackets_fixed", fixed_low, fixed_high, 0.05 / 12),
        ):
            print(f"  {label},lower={lower(lo, n, alpha):.9f},"
                  f"upper={upper(hi, n, alpha):.9f},alpha={alpha:.9f}")
        print(f"  paired_undecided={high-low},widening_lower={fixed_low-low},"
              f"untight_at_fixed={fixed_high-fixed_low},widening_upper={high-fixed_high},"
              f"certain_crossing={n-high}")
        for prefix in ("interval", "fixed"):
            plus, minus = prefix + "_width_plus", prefix + "_width_minus"
            coalesced = sum(row[plus] + row[minus] == 0 for row in rows)
            print(f"  {prefix}_spin_width={mean(row[plus] for row in rows):.4f}/"
                  f"{mean(row[minus] for row in rows):.4f},both_coalesced={coalesced}/{n}")
    print(f"three_radius_physical_common_lower={min(lower_bounds):.9f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--four", type=Path, default=OUTPUT / "annular-interval.csv")
    parser.add_argument("--six", type=Path, default=OUTPUT / "annular-six.csv")
    parser.add_argument("--eight", type=Path, default=OUTPUT / "annular-eight.csv")
    args = parser.parse_args()
    summary((args.four, args.six, args.eight))
