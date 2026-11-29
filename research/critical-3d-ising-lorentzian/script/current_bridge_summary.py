# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Pool distinct pivotal hits and the temperature slope they imply."""
import argparse
from collections import defaultdict

import numpy as np


def estimates(row,beta):
    n,total,median,marked,hit,native=row
    factor=beta/(np.sinh(beta)*np.cosh(beta))
    return np.array([total/n,median/n,marked/n,factor*marked/n,hit/n,native/n,
                     marked/hit if hit else np.nan,hit/native if native else np.nan])


def shell_totals(data, bands):
    marked = data["marked"]
    columns = np.array([[data[f"{name}_{b}"] for name in ("pairs", "joint", "independent")]
                        for b in bands])
    second = marked + columns[:, 1].sum(axis=0)
    conditional = np.divide(marked**2, second, out=np.zeros_like(marked), where=second > 0)
    if not np.allclose(columns[:, 0].sum(axis=0), data["median"] * (data["median"] - 1)):
        raise ValueError("distance bands do not exhaust the ordered distinct bridge pairs")
    if np.any(conditional > data["hit"] + 1e-9):
        raise ValueError("conditional moment bound exceeds direct tree hit")
    return np.r_[len(data), data["median"].sum(), marked.sum(), data["hit"].sum(),
                 (marked**2).sum(), second.sum(), conditional.sum(), columns.sum(axis=2).ravel()]


def shell_estimates(row):
    n, median, marked, hit, square, second, conditional = row[:7]
    bands = row[7:].reshape(-1, 3)
    def ratio(x, y):
        return x/y if y else np.full_like(x, np.nan)
    palm = np.column_stack((ratio(bands[:, 0], median), ratio(bands[:, 1], marked),
                            ratio(bands[:, 2], marked)))
    return np.r_[median/n, marked/n, hit/n, ratio(marked**2, n*second), conditional/n,
                 ratio(n*square, marked**2), palm.ravel()]


def formatted(values, errors):
    return [f"{v:.6g}({e:.2g})" for v, e in zip(values, errors)]


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("chain",nargs="+")
    mode=p.add_mutually_exclusive_group()
    mode.add_argument("--retained",action="store_true",help="summarize the mixed-domain switching experiment")
    mode.add_argument("--shell",action="store_true",help="resolve ordered bridge pairs by spatial distance")
    args=p.parse_args()
    groups=defaultdict(dict)
    shell_bands={}
    for filename in args.chain:
        all_data=np.atleast_1d(np.genfromtxt(filename,names=True))
        for power in np.unique(all_data["power"]):
            data=all_data[all_data["power"]==power]
            key=tuple(data[k][0] for k in ("R","half","beta","lag","power"))
            seed=data["seed"][0]
            index="mask" if args.retained else "sample"
            if seed in groups[key] or not np.array_equal(data[index],np.arange(len(data))):
                raise ValueError(f"duplicate seed or incomplete sample indices in {filename}")
            if args.shell:
                bands=tuple(int(k[6:]) for k in data.dtype.names if k.startswith("joint_"))
                if not bands or shell_bands.setdefault(key,bands)!=bands:
                    raise ValueError(f"missing or inconsistent shell columns in {filename}")
                groups[key][seed]=shell_totals(data,bands)
                continue
            fields=(("vertices","odd_cut","source_cut","original_vacuum_cut","magnetic_loss") if args.retained
                    else ("total","median","marked","hit","native"))
            groups[key][seed]=np.array([len(data),*(data[k].sum() for k in fields)])
    if args.shell:
        print("summary R half beta lag power seeds trials median marked hit pooled_bound conditional_bound source_ratio")
        print("shell R half beta lag power start neighbors_given_bridge joint_given_mark independent_given_mark")
    elif args.retained:
        print("R half beta lag power seeds masks vertices odd_cut source_cut original_vacuum_cut magnetic_loss difference")
    else:
        print("R half beta lag power seeds trials bridges median marked initial_rate distinct native "
              "marked_per_hit distinct_over_native")
    for key,by_seed in sorted(groups.items()):
        rows=np.array(list(by_seed.values()))
        def evaluate(row):
            if args.shell:
                return shell_estimates(row)
            if args.retained:
                return np.r_[row[1:],row[-1]-row[-2]]/row[0]
            return estimates(row,key[2])
        total=rows.sum(axis=0); values=evaluate(total)
        errors=np.full(len(values),np.nan)
        if len(rows)>1:
            loo=np.array([evaluate(total-r) for r in rows])
            errors=np.sqrt((len(rows)-1)/len(rows)*((loo-loo.mean(axis=0))**2).sum(axis=0))
        fields=formatted(values,errors)
        if args.shell:
            print("summary",*key,len(rows),int(total[0]),*fields[:6])
            for j,band in enumerate(shell_bands[key]):
                print("shell",*key,band,*fields[6+3*j:9+3*j])
        else:
            print(*key,len(rows),int(total[0]),*fields)
