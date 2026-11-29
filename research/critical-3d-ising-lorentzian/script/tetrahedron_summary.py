# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Pool independent common-cube chains and compare the smallest cube with exact spins."""

import argparse
from collections import defaultdict

import numpy as np


def exact_cube(beta):
    sites = np.arange(9)
    spin = 1 - 2 * ((np.arange(512)[:, None] >> sites) & 1)
    grid = spin.reshape(-1, 3, 3)
    intra = (grid[:, 1:, :] * grid[:, :-1, :]).sum(axis=(1, 2))
    intra += (grid[:, :, 1:] * grid[:, :, :-1]).sum(axis=(1, 2))
    layer = np.exp(beta * intra)
    transfer = np.exp(beta * (spin @ spin.T))

    def moment(lo, hi):
        left = layer * spin[:, lo].prod(axis=1)
        right = layer * spin[:, hi].prod(axis=1)
        return (left @ transfer) @ (layer * (transfer @ right))

    norm = moment([], [])
    # A=(1,1,1), B=(1,-1,-1), C=(-1,1,-1), D=(-1,-1,1).
    pair = moment([6], [8]) / norm
    four = moment([6, 2], [8, 0]) / norm
    full = (3 * pair**2 - four) / (2 * pair**2)
    return pair, full


def estimates(total, bias):
    n, qr, qb, qcc, qss, odd, full, common, second = total
    def ratio(x, y):
        return x / y if y > 0 else np.nan
    return np.array([ratio(qr + qb, bias * (2*n - qr - qb)), ratio(odd, qcc),
                     ratio(full, qcc), ratio(odd, full), ratio(odd, bias**2 * qss),
                     ratio(full, bias**2 * qss), ratio(common**2, qcc * second)])

def energy_estimates(total):
    qcc, riesz, aligned, aligned_second, *shells = total
    if qcc == 0:
        return np.full(5+len(shells),np.nan)
    return np.array([sum(shells)/qcc, riesz/qcc, aligned/qcc, aligned_second/qcc,
                     aligned*aligned/(aligned_second*qcc) if aligned_second else np.nan,
                     *(v/qcc for v in shells)])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("chain", nargs="*")
    p.add_argument("--exact", type=float, metavar="BETA")
    p.add_argument("--energy", action="store_true", help="summarize the displacement bands")
    args = p.parse_args()
    if args.exact is not None:
        print("exact_self_normalized_leg exact_full_contact", *exact_cube(args.exact))
    groups = defaultdict(dict)
    keys = ("qr", "qb", "qcc", "qss", "odd", "full", "common", "second")
    for path in args.chain:
        data = np.atleast_1d(np.genfromtxt(path, names=True))
        key = tuple(data[k][0] for k in ("R", "half", "beta", "bias", "mark_sites"))
        key += ("cross" if np.all(data["qss"]==0) and np.all(data["qcc"]==1) else "mixed",)
        seed = data["seed"][0]
        if seed in groups[key] or not np.array_equal(data["sample"], np.arange(len(data))):
            raise ValueError(f"duplicate seed or incomplete sample indices in {path}")
        if args.energy:
            bands = [k for k in data.dtype.names if k.startswith("shell_")]
            if not bands:
                raise ValueError(f"no displacement data in {path}")
            fields = ["qcc", "riesz", "aligned", "aligned_second", *bands]
            groups[key][seed] = np.array([data[k].sum() for k in fields])
        else:
            groups[key][seed] = np.array([len(data), *(data[k].sum() for k in keys)])
    if groups:
        if args.energy:
            print("R half beta bias mark_sites mode chains energy riesz aligned aligned_second "
                  "aligned_PZ shell_0 shell_1 shell_2 ...")
        else:
            print("R half beta bias mark_sites mode chains samples leg odd full fraction odd_weight full_weight PZ")
    for key, seeded in sorted(groups.items()):
        rows = np.array(list(seeded.values()))
        total = rows.sum(axis=0)
        evaluate = energy_estimates if args.energy else lambda row: estimates(row,key[3])
        value = evaluate(total)
        k = len(rows)
        error = np.full(len(value), np.nan)
        if k > 1:
            loo = np.array([evaluate(total - row) for row in rows])
            error = np.sqrt((k-1)/k * ((loo - loo.mean(axis=0))**2).sum(axis=0))
        count = [] if args.energy else [int(total[0])]
        print(*key, k, *count, *(f"{x:.6g}({e:.2g})" for x, e in zip(value, error)))


if __name__ == "__main__":
    main()
