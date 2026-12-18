# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5"]
# ///
"""Formula-specific variance benefit, with an oracle constant as the comparison."""

import numpy as np

from stats import SEED, group, jack, quantity, read_set, signals, write

D0 = 0.518148806


def fixed(x):
    return 48 * D0**2 * x[..., 1] ** 2 * x[..., 2] / x[..., 3] ** 2


def compare(y, time):
    # y is (..., block, variable). Work with the linearized relative error
    # multiplied through by mean(A), so an unresolved A causes no singularity.
    q, t, a, m = np.moveaxis(y, -1, 0)
    Q, T, A, M = [x.mean(axis=-1, keepdims=True) for x in (q, t, a, m)]
    g = a - A + 2 * A * (t / T - m / M)
    d = 2 * A * (q / Q - t / T) / np.log(Q / T)
    dot = lambda u, v: (u * v).mean(axis=-1)
    vg, vd, cov, vs = dot(g, g), dot(d, d), dot(g, d), dot(g + d, g + d)
    tc = time.sum(axis=-2)
    tr = tc[..., 0] / tc[..., 1]
    return {
        "variance_gain": vg / vs,
        "work_gain": tr * vg / vs,
        "split_gain": (vg + vd) / vs,
        "corr": cov / np.sqrt(vg * vd),
        "best_weight": -cov / vd,
        "time_ratio": 1 / tr,
    }


def analyze():
    rng = np.random.default_rng(SEED + 72)
    rows = []
    individual = []
    secondary = []
    for family in ("normalization", "probe", "distance", "survey", "slab", "project"):
        files = read_set(family)
        for L in sorted({m["L"] for m, x in files}):
            selected = [(m, x) for m, x in files if m["L"] == L]
            if family == "slab" and L == 32:
                selected = [(m, x) for m, x in selected if m["inner"] == 128]
            # Use only common distances across the streams.
            for n in range(2, min(m["nmax"] for m, x in selected) + 1):
                run = []
                time = []
                for m, x in selected:
                    a = x[x["n"] == n]
                    if not len(a):
                        continue
                    r = quantity(a, "star" if family == "survey" else "")
                    if family == "normalization":
                        s = np.stack(
                            [a["shared_s"] + a["known_s"], a["shared_s"] + a["self_s"]], axis=1
                        )
                        individual.append(dict(L=L, n=n, seed=m["seed"], **compare(r, s)))
                    else:
                        s = np.ones((len(a), 2))
                    run.append(r)
                    time.append(s)
                if not run:
                    continue
                if family != "normalization":
                    y = np.concatenate([group(r, 2) for r in run])
                    z = compare(y, np.ones((len(y), 2)))
                    secondary.append(
                        dict(
                            family=family,
                            L=L,
                            n=n,
                            blocks=len(y),
                            **signals(y),
                            **{
                                k: z[k]
                                for k in ["variance_gain", "corr", "best_weight", "split_gain"]
                            },
                        )
                    )
                    continue
                for k in (1, 2, 4, 8):
                    y = np.concatenate([group(r, k) for r in run])
                    t = np.concatenate([k * group(r, k) for r in time])
                    observed = compare(y, t)
                    mu = signals(y)
                    val, err = jack(y, fixed)
                    boot = []
                    for _ in range(30):
                        draws = []
                        off = 0
                        for a in run:
                            nb = len(a) // k
                            draws.append(rng.integers(off, off + nb, size=(100, nb)))
                            off += nb
                        idx = np.concatenate(draws, axis=1)
                        boot.append(compare(y[idx], t[idx])["work_gain"])
                    lower, upper = np.quantile(np.concatenate(boot), (0.025, 0.975))
                    row = dict(
                        L=L,
                        n=n,
                        group=k,
                        blocks=len(y),
                        **mu,
                        R_fixed=val,
                        R_fixed_se=err,
                        fixed_rel=err / abs(val),
                        self_rel=mu["R_se"] / abs(mu["R"]),
                        fixed_s=t[:, 0].sum(),
                        self_s=t[:, 1].sum(),
                        **observed,
                        lo95=lower,
                        hi95=upper,
                    )
                    rows.append(row)
                    if k == 2:
                        print(
                            f"{L} n{n} {row['work_gain']:.2f} [{lower:.2f},{upper:.2f}] "
                            f"corr {row['corr']:.4f} optimal {row['best_weight']:.3g} time {row['time_ratio']:.4g}, "
                            f"relative {row['fixed_rel']:.3g}/{row['self_rel']:.3g}"
                        )
    if rows:
        write("normalization.csv", rows)
        write("normalization-seed.csv", individual)
    write("normalization-check.csv", secondary)


if __name__ == "__main__":
    analyze()
