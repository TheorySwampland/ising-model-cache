"""Analyze independent chain-pair cross-products using a paired-pool jackknife."""
import csv
import itertools
import math
import sys


def means(rows, mode):
    def total(key):
        return sum(int(r[f"{mode}_{key}"]) for r in rows)
    pairs = total("pairs")
    hit = total("nonzero")/pairs
    mu, nu = total("sum")/pairs, total("sum_sq")/pairs
    return hit, mu, nu/(mu*mu) if mu else math.nan


def summarize(rows, mode):
    mu = means(rows, mode)
    N = len(rows)
    loo = [means(rows[:i]+rows[i+1:], mode) for i in range(N)]
    err = []
    for x in zip(*loo):
        avg = sum(x)/N
        err.append(math.sqrt((N-1)/N*sum((v-avg)**2 for v in x)))
    return list(zip(mu, err))


def main(path):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    print("| 几何/采样 | R | H | 独立链对×每路样本 | P(N>0)，面 | E N，面 | E N²/(E N)²，面 | P(N>0)，层 | E N，层 | E N²/(E N)²，层 |")
    print("|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|")
    for key, group in itertools.groupby(rows, key=lambda r: (r["geometry"],r["method"],r["R"],r["H"])):
        case = list(group)
        if len(case)<2:
            continue
        mode, method, r,h = key
        print(f"| {mode}/{method} | {r} | {h} | {len(case)}×{case[0]['pool']} | "
              + " | ".join(f"{a:.3f} ± {b:.3f}" for section in ("plane","slab") for a,b in summarize(case,section))
              + " |")
        print(f"{key}: plane chain hit/rho {[(round(means([c],'plane')[0],3),round(means([c],'plane')[2],3)) for c in case]}",
              file=sys.stderr)


if __name__=="__main__":
    if len(sys.argv)!=2:
        sys.exit("usage: contact-summary.py blocks.csv")
    main(sys.argv[1])
