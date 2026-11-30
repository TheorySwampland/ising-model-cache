"""Compare the fixed R=6 shell with the independently archived R=4 shell."""

import argparse
from pathlib import Path
import runpy
from statistics import mean


HERE = Path(__file__).resolve().parent
INTERVAL = runpy.run_path(str(HERE/"annular-interval.py"))
BINOMIAL = INTERVAL["BINOMIAL"]


def compare(groups, name, fields, alpha):
    intervals = []
    for r, rows in groups.items():
        low, high = (sum(row[key] for row in rows) for key in fields)
        n = len(rows)
        left = BINOMIAL["lower"](low,n,alpha)
        right = BINOMIAL["upper"](high,n,alpha)
        intervals.append((left,right))
        print(f"{name},R={r},n={n},counts={low}/{high},rate={low/n:.9f}/{high/n:.9f},"
              f"unresolved={high-low},CP={left:.9f}/{right:.9f},alpha_per_end={alpha}")
    if alpha>0.0125:
        return
    (a,b),(c,d)=intervals
    print(f"{name},difference(q6-q4)={c-b:.9f}/{d-a:.9f},"
          f"two_scale_lower={min(a,c):.9f},alpha_per_end={alpha}")


def report(four, six):
    load=INTERVAL["read_trials"]
    groups={4:load(four,3072,11438),6:load(six,1536,40678)}
    both=("interval_lower","interval_upper")
    fixed=("fixed_lower","fixed_upper")
    for pair, fields in (("physical",both),("nominal",fixed)):
        for alpha in (0.025,0.0125,0.00625):
            compare(groups,pair,fields,alpha)
    for r, rows in groups.items():
        lo,fl,fu,hi=(sum(row[k] for row in rows) for k in INTERVAL["EVENTS"])
        print(f"width,R={r},lower_extra={fl-lo},upper_extra={hi-fu},nominal_gap={fu-fl}")
        for word in ("interval","fixed"):
            left, right = word+"_width_plus", word+"_width_minus"
            print(f"spin,R={r},{word},mean_plus={mean(x[left] for x in rows):.4f},"
                  f"mean_minus={mean(x[right] for x in rows):.4f},"
                  f"both_closed={sum(x[left]+x[right]==0 for x in rows)}/{len(rows)}")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--four",type=Path,default=HERE.parent/"output"/"annular-interval.csv")
    parser.add_argument("--six",type=Path,default=HERE.parent/"output"/"annular-six.csv")
    args=parser.parse_args()
    report(args.four,args.six)
