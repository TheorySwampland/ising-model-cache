"""Aggregate FK and direct moments and compare batch and replicate uncertainty."""
import csv
import itertools
import math
import sys
from collections import defaultdict

KEY = ("samples", "sum_s2", "sum_s2sq", "sum_s4", "sum_m2", "sum_m4")


def cumulant(total):
    n, s2, s2sq, s4, raw2, raw4 = total
    v = s2/n
    fourth = (3*s2sq - 2*s4)/n
    positive = 2*(s4/n)/(v*v)
    negative = 3*((s2sq/n)/(v*v)-1)
    b = positive-negative
    direct = 3-(raw4/n)/(raw2/n)**2
    return {"b": b, "direct": direct, "difference": b-direct, "variance": v,
            "fourth": fourth, "positive": positive, "negative": negative}


def combine(vectors):
    return tuple(map(math.fsum, zip(*vectors)))


def jk_se(total, groups, observable):
    leave = [cumulant(tuple(a-b for a,b in zip(total,g)))[observable] for g in groups]
    mean = math.fsum(leave)/len(leave)
    return math.sqrt((len(leave)-1)/len(leave)*sum((q-mean)**2 for q in leave))


def main(path):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    print("| R | H | sweeps | B (FK) | chain SE | 384-sweep block SE | B (direct spin) | SE of difference | independent-spin B |")
    print("|--:|--:|--:|--:|--:|--:|--:|--:|--:|")
    for key, g in itertools.groupby(rows, key=lambda r: (r["R"],r["box_half"],r["beta"])):
        rows = list(g)
        chains = defaultdict(list)
        for r in rows:
            chains[int(r["chain"])].append((int(r["block"]),tuple(float(r[k]) for k in KEY)))
        available = [sorted(b) for b in chains.values()]
        if len(available) < 2 or any(len(x)!=len(available[0]) for x in available):
            print(f"{key[:2]} incomplete; not pooling", file=sys.stderr)
            continue
        total = combine(v for chain in available for _,v in chain)
        z = cumulant(total)
        c = [combine(v for _,v in chain) for chain in available]
        width = 4
        blocks = [combine(v for _,v in chain[i:i+width]) for chain in available
                  for i in range(0,len(chain),width)]
        print(f"| {key[0]} | {key[1]} | {total[0]:.0f} | {z['b']:.4f} | {jk_se(total,c,'b'):.4f} | "
              f"{jk_se(total,blocks,'b'):.4f} | {z['direct']:.4f} | {jk_se(total,c,'difference'):.4f} | "
              f"{float(rows[0]['independent_b']):.5f} |")
        print(f"R={key[0]}, H={key[1]}: variance {z['variance']:.6g}, fourth {z['fourth']:.6g}; "
              f"pieces {z['positive']:.6g} - {z['negative']:.6g}; "
              f"chain Binder {[round(cumulant(x)['b'],4) for x in c]}",file=sys.stderr)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: binder-summary.py blocks.csv")
    main(sys.argv[1])
