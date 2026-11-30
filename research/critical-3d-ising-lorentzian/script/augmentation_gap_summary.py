# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Measure the augmentation correction and the paired lower-bound criterion by chain."""
import argparse
from collections import defaultdict

import numpy as np


def jackknife(values, transform):
    data = np.asarray(values)
    pooled = data.sum(axis=0)
    estimate = np.asarray(transform(pooled))
    error = np.full_like(estimate, np.nan, dtype=float)
    if len(data)>1:
        loo = np.asarray([transform(pooled-row) for row in data])
        error = np.sqrt((len(loo)-1)/len(loo)*np.sum((loo-loo.mean(axis=0))**2,axis=0))
    return [f"{x:.6g}({e:.2g})" for x,e in zip(estimate,error)]


def statistics(totals):
    n, p, aug, direct, lower, upper, unweighted, cuts, paid = totals
    return [p/n, aug/n, direct/n, (aug-p-direct)/n, lower/n, upper/n, unweighted/n,
            cuts/p if p else np.nan, (cuts-paid)/n]


def read(paths):
    groups = defaultdict(dict)
    for path in paths:
        data = np.atleast_1d(np.genfromtxt(path,names=True))
        names = data.dtype.names
        fraction = data["fill_fraction"][0] if "fill_fraction" in names else 1
        fields = ["R","half","beta","burn","seed"]
        if "fill_fraction" in names:
            fields.append("fill_fraction")
        if not len(data) or any(np.any(data[k]!=data[k][0]) for k in fields):
            raise ValueError(f"inconsistent chain settings in {path}")
        key = tuple(data[k][0] for k in fields[:4])
        seed = data["seed"][0]
        group = groups[key,fraction]
        if seed in group or not np.array_equal(data["sample"],np.arange(len(data))):
            raise ValueError(f"duplicate or incomplete chain in {path}")
        if (np.any(data["loop_lower"]>data["loop_upper"]+1e-10)
                or np.any(data["direct"]+data["loop_upper"]>1+1e-10)
                or np.any((data["shared"]>0)!=data["augmented"])
                or np.any((data["cuts"]>0) & (data["physical"]==0))
                or np.any((data["adjacent"]>0) & (data["physical"]!=0))):
            raise ValueError(f"inconsistent source components in {path}")
        fill = fraction*np.tanh(key[2])**2
        log_miss = data["adjacent"]*np.log1p(-fill)
        if np.min(log_miss)<-700 or not np.allclose(data["direct"],-np.expm1(log_miss),rtol=1e-10):
            raise ValueError(f"invalid direct-edge probabilities in {path}")
        group[seed] = data
    return groups


def report(paths):
    groups = read(paths)
    print("R half beta burn fill chains pairs p augmented direct residual loop_lower loop_upper "
          "unweighted_upper cut_given_connected cut_balance")
    for (key,fraction),chains in sorted(groups.items()):
        fill = fraction*np.tanh(key[2])**2
        rows = []
        for data in chains.values():
            rows.append([len(data), *(data[k].sum() for k in ("physical","augmented","direct","loop_lower",
                          "loop_upper")), np.count_nonzero(data["loop_upper"]), data["cuts"].sum(),
                         fill/(1-fill)*data["adjacent"].sum()])
        print(*key,fraction,len(rows),int(sum(row[0] for row in rows)),*jackknife(rows,statistics))
    print("R half beta burn fill pairs augmented_minus_full_loop integrated_bound same_fill_bound")
    for (key,fraction),chains in sorted(groups.items()):
        if fraction>=1 or (key,1) not in groups:
            continue
        full = groups[key,1]
        if chains.keys()!=full.keys():
            raise ValueError("paired filling fractions require matching chain seeds")
        theta = np.tanh(key[2])**2
        if fraction>0:
            s = np.log((1-fraction*theta)/(fraction*(1-theta)))
            coefficient = s/(1+s)
        else:
            coefficient = 1
        rows = []
        for seed,d in chains.items():
            f = full[seed]
            if (len(f)!=len(d) or np.any(d["physical"]>f["physical"])
                    or np.any(d["shared"]>f["shared"])):
                raise ValueError("paired fill no longer nested on the same parity currents")
            gap = d["augmented"].sum()-np.count_nonzero(f["loop_upper"])
            same = (d["augmented"]-d["direct"]-d["loop_upper"]).sum()
            rows.append([len(d),gap,same])
        def compare(row):
            n, gap, same = row
            return [gap/n,coefficient*max(0,gap/n),max(0,same/n)]
        print(*key,fraction,int(sum(row[0] for row in rows)),*jackknife(rows,compare))
    relay_groups = [(key,fraction,chains) for (key,fraction),chains in sorted(groups.items())
                    if all("closed_steps" in d.dtype.names for d in chains.values())]
    if relay_groups:
        print("R half beta burn fill pairs within_one within_two within_four two_step gain_two "
              "loop_beyond_two loop_beyond_four")
    for key,fraction,chains in relay_groups:
        rows = []
        for d in chains.values():
            k = d["closed_steps"]
            q = d["two_step_completion"]
            if (np.any((k==0)!=d["physical"]) or np.any((k==1)!=(d["adjacent"]>0))
                    or np.any(q+1e-11<d["physical"]) or np.any(q>1+1e-11)
                    or np.any(q[k>2]!=0)):
                raise ValueError("contracted distance inconsistent with two-step completion")
            rows.append([len(d), *(np.count_nonzero(k<=steps) for steps in (1,2,4)), q.sum(),
                         (q-d["physical"]).sum(), *(d["loop_upper"][k>steps].sum() for steps in (2,4))])
        print(*key,fraction,int(sum(row[0] for row in rows)),*jackknife(rows,lambda row:row[1:]/row[0]))


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chain",nargs="+")
    report(parser.parse_args().chain)
