# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Pool fixed four-disk bridge incidences. Both orientations belong to the same chain."""
import argparse
from collections import defaultdict
from itertools import product

import numpy as np

from thermal_pair_summary import cube_moment


def exact(beta):
    moment = cube_moment(beta)
    a, b = (1, -1, -1), (1, 1, 1)
    c, d = (-1, 1, -1), (-1, -1, 1)
    red, blue = moment(a, b), moment(c, d)
    factor = np.sinh(beta) * np.cosh(beta)
    bridges = incidence = common = 0.
    for u in product(range(-1, 2), repeat=3):
        for axis in range(3):
            if u[axis] == 1:
                continue
            neighbor = list(u)
            neighbor[axis] += 1
            v = tuple(neighbor)
            nu = factor * (moment(a, b, u, v)/red - moment(u, v))
            other = factor * (moment(c, d, u, v)/blue - moment(u, v))
            bridges += nu
            common += nu*other
            incidence += nu*sum(moment(c, w)*moment(d, w)/blue for w in (u, v))
    gap = (red*blue + moment(a, c)*moment(b, d) + moment(a, d)*moment(b, c)
           - moment(a, b, c, d))
    print("exact beta bridges incidence common_edges physical")
    print("exact", beta, bridges, incidence, common, gap/(2*red*blue))


def totals(data):
    z = data["incidence"]
    x = data["common_edges"]
    return np.array([len(z), data["bridges"].sum(), z.sum(), (z*z).sum(), np.count_nonzero(z),
                     np.count_nonzero(data["native_incidence"]), x.sum(), (x*x).sum(),
                     np.count_nonzero(x), np.count_nonzero(data["native_sites"]),
                     data["physical"].sum(), data["surface"].sum(), data["middle"].sum()])


def estimates(row):
    n, bridges, z, square, hits, native_hits, common, common_sq, common_hits, native, physical, surface, mid = row
    def ratio(x, y):
        return x/y if y else np.nan
    return np.array([bridges/n, z/n, hits/n, ratio(z, hits), ratio(z*z, n*square),
                     native_hits/n, common/n, common_hits/n, ratio(common, common_hits),
                     ratio(common*common, n*common_sq), native/n, physical/n,
                     ratio(surface, z), ratio(mid, z)])


def summarize(paths):
    groups = defaultdict(dict)
    for path in paths:
        data = np.atleast_1d(np.genfromtxt(path, names=True))
        key = tuple(data[k][0] for k in ("R", "half", "beta", "lag"))
        seed = data["seed"][0]
        n = len(data)//2
        if (seed in groups[key] or not np.array_equal(data["sample"], np.repeat(np.arange(n), 2))
                or not np.array_equal(data["side"], np.tile([0, 1], n))):
            raise ValueError(f"duplicate seed or incomplete two-sided records in {path}")
        groups[key][seed] = totals(data)
    print("R half beta lag chains pairs bridges incidence hit incidence_per_hit second_moment_bound "
          "native_bridge_hit common_edges common_hit common_per_hit common_bound native_contact physical "
          "surface_fraction middle_fraction")
    for key, chains in sorted(groups.items()):
        rows = np.array(list(chains.values()))
        total = rows.sum(axis=0)
        values = estimates(total)
        errors = np.full_like(values, np.nan)
        if len(rows) > 1:
            loo = np.array([estimates(total-one) for one in rows])
            errors = np.sqrt((len(rows)-1)/len(rows) * ((loo-loo.mean(axis=0))**2).sum(axis=0))
        print(*key, len(rows), int(total[0])//2, *(f"{x:.6g}({e:.2g})" for x, e in zip(values, errors)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chain", nargs="*")
    parser.add_argument("--exact", type=float)
    args = parser.parse_args()
    if args.exact is not None:
        exact(args.exact)
    if args.chain:
        summarize(args.chain)
