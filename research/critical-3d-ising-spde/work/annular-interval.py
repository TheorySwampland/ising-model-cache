"""Summarize the fixed-size interval heat-bath experiment."""

import argparse
import csv
from pathlib import Path
import runpy
from statistics import mean


HERE = Path(__file__).resolve().parent
BINOMIAL = runpy.run_path(str(HERE/"annular-probe.py"))
RAW = HERE.parent/"output"/"annular-interval.csv"
N = 3072
EVENTS = ("interval_lower", "fixed_lower", "fixed_upper", "interval_upper")
WIDTHS = ("interval_width_plus", "interval_width_minus", "fixed_width_plus", "fixed_width_minus")


def read_trials(path, n, mobile):
    with path.open(newline="") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames != ["trial", *EVENTS, *WIDTHS]:
            raise ValueError("unexpected raw schema")
        rows = [{k: int(v) for k, v in row.items()} for row in reader]
    if [row["trial"] for row in rows] != list(range(n)):
        raise ValueError(f"the {n:,} preassigned trials are incomplete or not consecutive")
    for row in rows:
        values = [row[k] for k in EVENTS]
        if values != sorted(values) or any(v not in (0,1) for v in values):
            raise ValueError(f"envelope ordering failed at trial {row['trial']}")
        p, m, p0, m0 = (row[k] for k in WIDTHS)
        if not (0<=p0<=p<=mobile and 0<=m0<=m<=mobile):
            raise ValueError("spin widths violate nesting")
        if p0+m0==0 and row["fixed_lower"]!=row["fixed_upper"]:
            raise ValueError("coalesced fixed-parameter envelopes disagree on the event")
    return rows


def summarize(path):
    rows = read_trials(path, N, 11438)
    counts = [sum(row[k] for row in rows) for k in EVENTS]
    lower, upper = BINOMIAL["lower"], BINOMIAL["upper"]
    interval_low,fixed_low,fixed_high,interval_high=counts
    for label, lo, hi in (("temperature_interval",interval_low,interval_high),
                          ("fixed_numerical_temperature",fixed_low,fixed_high)):
        print(f"{label},counts={lo}/{hi},n={N},empirical_bracket={lo/N:.9f}/{hi/N:.9f},"
              f"unresolved={hi-lo}")
        for name, alpha in (("one-sided-95",0.05),("primary-joint-95",0.025),
                            ("both-brackets-joint-95",0.0125)):
            print(f"  {name},alpha_per_end={alpha},lower={lower(lo,N,alpha):.9f},"
                  f"upper={upper(hi,N,alpha):.9f}")
    print(f"paired widening in counts,lower={fixed_low-interval_low},upper={interval_high-fixed_high}")
    print("mean unresolved spins for each copy,"+",".join(f"{name}={mean(r[name] for r in rows):.4f}"
          for name in WIDTHS))
    for name, a,b in (("interval",WIDTHS[0],WIDTHS[1]),("fixed",WIDTHS[2],WIDTHS[3])):
        print(f"{name},both_spin_envelopes_coalesced={sum(r[a]+r[b]==0 for r in rows)}/{N}")


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw",nargs="?",type=Path,default=RAW)
    summarize(parser.parse_args().raw)
