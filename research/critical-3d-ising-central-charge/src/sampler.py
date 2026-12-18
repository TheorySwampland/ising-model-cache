# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5"]
# ///
"""Check sensitivity to the equilibrium sampler and its autocorrelations."""

import numpy as np

from analysis import compare
from stats import corr, group, mean_se, quantity, read_set, write


def analyze():
    rows = []
    issues = []
    for mode in ("metropolis", "bath", "wolff", "sw", "hybrid"):
        files = read_set("sampler", f"{mode}-*.csv")
        names = ["direct", "neighbor"] + (["fk"] if mode == "sw" else []) + ["star"]
        for meta, x in files:
            v = x[(x["n"] == 4) & (x["method"] == "star")]
            e = v["energy"]
            m = v["m2"]
            issues.append(
                {
                    "kernel": mode,
                    "seed": meta["seed"],
                    "observations": len(v) * meta["stride"],
                    "block": meta["stride"],
                    "energy": e.mean(),
                    "energy_se": mean_se(group(e, 4))[1],
                    "energy_lag1": corr(e),
                    "m2_lag1": corr(m),
                    "binder_ratio": m.mean() ** 2 / v["m4"].mean(),
                    "cpu_s": v["cpu_s"].sum(),
                }
            )
        for n in (4, 5):
            y = []
            time = []
            for meta, x in files:
                a = [x[(x["n"] == n) & (x["method"] == m)] for m in names]
                y.append(np.stack([quantity(r) for r in a], axis=1))
                time.append(np.stack([r["update_s"] + r["measure_s"] for r in a], axis=1))
            for k in (1, 2, 4, 8):
                vals = list(compare(y, time, names, {"kernel": mode, "L": 24, "n": n}, k=k))
                rows.extend(vals)
                if k == 2:
                    print(
                        mode,
                        n,
                        *[
                            "{} {:.2g} [{:.2g},{:.2g}] ".format(
                                val["method"], val["gain_vs_star"], val["lo95"], val["hi95"]
                            )
                            for val in vals[:-1]
                        ],
                        " R {:.5f} ±{:.2g} cost {:.3g}".format(
                            vals[-1]["R"], vals[-1]["R_se"], vals[-1]["cost_se003"]
                        ),
                    )
    write("sampler.csv", rows)
    write("sampler-monitor.csv", issues)


if __name__ == "__main__":
    analyze()
