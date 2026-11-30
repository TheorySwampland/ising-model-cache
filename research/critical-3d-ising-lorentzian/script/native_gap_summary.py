# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Pool spatial near encounters, conditional attachments and sharp-time translations by chain."""
import argparse
from collections import defaultdict

import numpy as np


def estimates(data, plane):
    mean = np.mean
    if plane:
        shifts = data["shifts"]
        values = []
        for prefix in ("", "middle_"):
            distance = data[prefix+"planar"]
            mass = mean(data[prefix+"mass"]/shifts)
            second = mean(data[prefix+"square"]/shifts)
            values.extend([mean(distance == 0), mean(distance <= 2), mean(8*distance <= data["R"]),
                           mean(data[prefix+"hit"]/shifts), mass, mass**2/second if second else np.nan])
        return np.array(values)
    gap = data["distance"]
    interior = data["interior"]
    p = data["completion"]
    directly_attached = -np.expm1(data["direct"]*np.log1p(-np.tanh(data["beta"])**2))
    far = gap >= 2
    via = (data["exterior"] == 1) & far
    return np.array([mean(gap == 0), mean(gap <= 1), mean(gap <= 2), mean(gap <= 4),
                     mean(8*gap <= data["R"]), mean((interior >= 0) & (interior <= 2)),
                     mean(p), mean(data["physical"]), mean(data["physical"]-p),
                     mean(p*(gap == 1)), mean(p*far), mean(directly_attached), mean(via),
                     mean(data["even_only"]), mean(p*far)/mean(via) if np.any(via) else np.nan])


def report(paths):
    groups = defaultdict(dict)
    for path in paths:
        data = np.atleast_1d(np.genfromtxt(path, names=True))
        plane = "planar" in data.dtype.names
        if not plane and "completion" not in data.dtype.names:
            raise ValueError(f"missing conditional boundary completion in {path}")
        key = (plane, *(data[k][0] for k in ("R", "half", "beta", "lag")))
        seed = data["seed"][0]
        if seed in groups[key] or not np.array_equal(data["sample"], np.arange(len(data))):
            raise ValueError(f"duplicate seed or incomplete indices in {path}")
        groups[key][seed] = data
    if any(not k[0] for k in groups):
        print("gap R half beta lag chains trials native near1 near2 near4 near_R8 interior2 "
              "completion physical paired_difference via_gap1 via_gap2plus direct_attachment "
              "exterior_and_gap2plus even_boundary_only completion_given_exterior_gap2plus")
    if any(k[0] for k in groups):
        print("plane R half beta lag chains trials zero near2 near_R8 fraction incidence bound "
              "middle_zero middle_near2 middle_near_R8 middle_fraction middle_incidence middle_bound")
    for (plane, *key), chains in sorted(groups.items()):
        rows = list(chains.values())
        all_data = np.concatenate(rows)
        v = estimates(all_data, plane)
        e = np.full_like(v, np.nan)
        if len(rows)>1:
            loo = np.array([estimates(np.concatenate(rows[:j]+rows[j+1:]), plane) for j in range(len(rows))])
            e = np.sqrt((len(rows)-1)/len(rows)*((loo-loo.mean(axis=0))**2).sum(axis=0))
        print("plane" if plane else "gap", *key, len(rows), len(all_data),
              *(f"{x:.6g}({s:.2g})" for x,s in zip(v,e)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chain", nargs="+")
    report(parser.parse_args().chain)
