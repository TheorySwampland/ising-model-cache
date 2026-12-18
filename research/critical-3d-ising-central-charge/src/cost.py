# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5"]
# ///
"""Equal CPU cost of complete n=4..8 panels at L=32, independent streams."""

import numpy as np

from stats import SEED, gradient, group, mean_se, quantity, read_set, signals, write


def analyze():
    rng = np.random.default_rng(SEED + 4)
    series = {"star": read_set("local"), "ball": read_set("distance", "l32-*.csv")}
    for z in read_set("slab", "l32-*.csv"):
        series.setdefault("slab" + str(z[0]["inner"]), []).append(z)
    rows = []
    splits = []
    draws = 3000
    for n in range(4, 9):
        samples = {}
        for method, files in series.items():
            r = [x[x["n"] == n] for _, x in files]
            y = [quantity(a) for a in r]
            samples[method] = (y, sum(a["cpu_s"].sum() for a in r))
        # Reference estimated from an independent common pool, without using CFT inputs.
        # Rescale A by the low-noise slab and use ball data for spin inputs.
        mu = np.concatenate(samples["ball"][0]).mean(0)
        mu[2] = np.concatenate(samples["slab512"][0]).mean(0)[2]
        grad = gradient(mu)
        cost = {}
        ci = {}
        details = {}
        for method, (ys, time) in samples.items():
            y = np.concatenate(ys)
            u = y @ grad
            a = y[:, 2] * grad[2]
            f = u - a
            arr = np.stack((u, a, f), axis=-1)
            cost[method] = arr.var(0, ddof=1) * time / len(y)
            boot = []
            for _ in range(draws // 100):
                indices = []
                off = 0
                for r in ys:
                    indices.append(rng.integers(off, off + len(r), (100, len(r))))
                    off += len(r)
                boot.append(
                    arr[np.concatenate(indices, axis=1)].var(axis=1, ddof=1) * time / len(y)
                )
            ci[method] = np.concatenate(boot)
            adj = np.concatenate([group(z, 4) for z in ys])
            details[method] = (signals(y), len(y), time, mean_se(adj @ grad)[1] ** 2 * time)
        for method, (loc, count, time, k4) in details.items():
            c, ca, cf = cost[method]
            low, high = np.quantile(ci["star"][:, 0] / ci[method][:, 0], [0.025, 0.975])
            rows.append(
                dict(
                    n=n,
                    method=method,
                    seconds=time,
                    blocks=count,
                    **loc,
                    cost=c,
                    cost_A=ca,
                    cost_spin=cf,
                    cost_group4=k4,
                    gain_vs_ball=cost["ball"][0] / c,
                    gain_vs_star=cost["star"][0] / c,
                    lo95=low,
                    hi95=high,
                    seconds_to_se003=c / 0.03**2,
                )
            )
            if method in ["slab32", "slab128", "slab512"]:
                # Separate independent streams with optimal CPU shares for A and q,t,M.
                fcost = cost["star"][2]
                mix = (np.sqrt(ca) + np.sqrt(fcost)) ** 2
                splits.append(
                    {
                        "n": n,
                        "A_method": method,
                        "fraction_A": np.sqrt(ca / mix),
                        "cost": mix,
                        "gain_vs_star": cost["star"][0] / mix,
                        "seconds_to_se003": mix / 0.03**2,
                    }
                )
        print(
            "n",
            n,
            " ".join(f"{m}={c[0]:.4g}" for m, c in cost.items()),
            "star+slab512={:.4g}".format(splits[-1]["cost"]),
        )
    write("cost.csv", rows)
    write("split.csv", splits)


if __name__ == "__main__":
    analyze()
