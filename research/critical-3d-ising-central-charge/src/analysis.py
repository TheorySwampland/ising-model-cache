# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5"]
# ///
"""Matched-cost analysis. Run with uv run src/analysis.py."""

import numpy as np

from stats import (
    SEED,
    corr,
    delta,
    gradient,
    group,
    jack,
    mean_se,
    quantity,
    read_set,
    signals,
    write,
)

RNG = np.random.default_rng(SEED)
REPS = 3000


def compare(arr, tim, names, facts, refname="star", k=1):
    # Each array has shape (blocks,method,4), each time array (blocks,method).
    y = np.concatenate([group(z, k) for z in arr])
    sec = np.concatenate([group(z, k) * k for z in tim])
    j = names.index(refname)
    mu = y[:, j].mean(0)
    grad = gradient(mu)
    inf = y @ grad
    N = len(y)
    var = inf.var(axis=0, ddof=1)
    cost = sec.sum(axis=0)
    gain = var * cost / (var[j] * cost[j])
    boot = []
    for _ in range(REPS // 100):
        idx = []
        off = 0
        for z in arr:
            nz = len(z) // k
            idx.append(RNG.integers(off, off + nz, (100, nz)))
            off += nz
        draw = np.concatenate(idx, axis=1)
        ry = y[draw]
        rhs = gradient(ry[:, :, j].mean(1))
        val = (ry * rhs[:, None, None, :]).sum(axis=-1)
        w = val.var(axis=1) * sec[draw].sum(axis=1)
        boot.append(w / w[:, [j]])
    lo, hi = np.quantile(np.concatenate(boot), [0.025, 0.975], axis=0)
    for m, name in enumerate(names):
        diff = inf[:, m] - inf[:, j]
        z = 0 if m == j else diff.mean() * np.sqrt(N) / diff.std(ddof=1)
        loc = signals(y[:, m])
        # A jackknife ratio error requires a resolved denominator.
        yield dict(
            **facts,
            method=name,
            group=k,
            blocks=N,
            seconds=cost[m],
            **loc,
            R_linear_se=np.sqrt(var[m] / N),
            gain_vs_star=gain[m],
            lo95=lo[m],
            hi95=hi[m],
            se_factor=np.sqrt(gain[m]),
            paired_z=z,
            A_gain=cost[m] / cost[j] * y[:, m, 2].var() / y[:, j, 2].var(),
            M_gain=cost[m] / cost[j] * y[:, m, 3].var() / y[:, j, 3].var(),
            cost_se003=cost[m] * var[m] / N / 0.03**2,
        )


def survey():
    rows = []
    check = []
    eff = []
    for L in (16, 24, 32, 48, 64):
        sets = read_set("survey", f"l{L}-*.csv")
        for meta, x in sets:
            a = x[x["n"] == 2]
            v = quantity(a, "star")
            check.append(
                {
                    "L": L,
                    "seed": meta["seed"],
                    "sweeps": meta["blocks"] * meta["stride"],
                    "energy": a["energy"].mean(),
                    "energy_se": mean_se(a["energy"])[1],
                    "binder_ratio": a["m2"].mean() ** 2 / a["m4"].mean(),
                    "m2_lag1": corr(a["m2"]),
                    "star2_lag1": corr(v @ gradient(v.mean(0))),
                    "cpu_s": a["cpu_s"].sum(),
                }
            )
        for n in range(2, sets[0][0]["nmax"] + 1):
            y = []
            s = []
            for meta, x in sets:
                a = x[x["n"] == n]
                y.append(np.stack([quantity(a), quantity(a, "star")], axis=1))
                s.append(
                    np.stack([a["update_s"] + a[key] for key in ("direct_s", "star_s")], axis=1)
                )
            rows.extend(compare(y, s, ["direct", "star"], {"L": L, "n": n}))
        qs = [
            {
                **{n: x[x["n"] == n]["qstar"] for n in (2, 3, 4)},
                **{2 * n: x[x["n"] == n]["tstar"] for n in (3, 4)},
            }
            for _, x in sets
        ]
        for n, m in [(2, 4), (3, 6), (4, 6), (4, 8), (6, 8)]:
            y = np.concatenate([np.stack((q[n], q[m]), axis=1) for q in qs])
            v, e = jack(y, lambda d, b=m / n: delta(d[..., 0], d[..., 1], b))
            eff.append({"L": L, "n": n, "m": m, "b": m / n, "delta": v, "se": e})
    write("survey.csv", rows)
    write("monitor.csv", check)
    write("delta.csv", eff)
    u = 2 ** (-1.41262528)
    out = []
    for p in eff:
        other = [f for f in eff if f["L"] == 2 * p["L"] and (p["n"], p["m"]) == (f["n"], f["m"])]
        if other:
            t = other[0]
            out.append(
                {
                    "L": p["L"],
                    "L2": t["L"],
                    "n": p["n"],
                    "m": p["m"],
                    "b": p["b"],
                    "delta_ex": (t["delta"] - u * p["delta"]) / (1 - u),
                    "se": np.hypot(t["se"], u * p["se"]) / (1 - u),
                }
            )
    write("delta-pair.csv", out)


def benchmark():
    sets = read_set("benchmark", "l32-*.csv")
    names = ["direct", "center", "neighbor", "fk", "star"]
    rows = []
    checks = []
    seeds = []
    for n in range(4, 7):
        arr = []
        tim = []
        for meta, x in sets:
            a = [x[(x["n"] == n) & (x["method"] == m)] for m in names]
            arr.append(np.stack([quantity(r) for r in a], axis=1))
            tim.append(np.stack([r["update_s"] + r["measure_s"] for r in a], axis=1))
        for k in (1, 2, 4, 8):
            sub = list(compare(arr, tim, names, {"L": 32, "n": n}, k=k))
            rows.extend(sub)
            if k == 1:
                print(f"32^3 n={n}")
                for d in sub:
                    print(
                        f"{d['method']:>9} R={d['R']:.4f} ±{d['R_se']:.4f} time={d['seconds']:.2f} "
                        f"gain={d['gain_vs_star']:.1f} [{d['lo95']:.1f},{d['hi95']:.1f}] z={d['paired_z']:.2f}"
                    )
                for i, (meta, x) in enumerate(sets):
                    seeds.extend(compare([arr[i]], [tim[i]], names, {"seed": meta["seed"], "n": n}))
        y = np.concatenate(arr)
        for m, name in enumerate(names[:-1]):
            for ii, key in enumerate(("q", "t", "A", "M")):
                v, se = mean_se(y[:, m, ii] - y[:, -1, ii])
                checks.append(
                    {
                        "n": n,
                        "method": name,
                        "observable": key,
                        "diff": v,
                        "se": se,
                        "z": v / se if se > 0 else 0.0,
                    }
                )
    write("benchmark.csv", rows)
    write("seed.csv", seeds)
    write("paired.csv", checks)


def extended():
    rows = []
    for family in ["distance", "slab"]:
        for meta, x in read_set(family):
            for n in sorted(set(x["n"])):
                r = x[x["n"] == n]
                y = quantity(r)
                timing = (
                    r["update_s"].sum()
                    + r["read_s"].sum()
                    + r["sample_s" if family == "slab" else "compute_s"].sum()
                )
                loc = signals(y)
                rows.append(
                    dict(
                        method=family,
                        L=meta["L"],
                        n=n,
                        seed=meta["seed"],
                        inner=meta.get("inner", 0),
                        blocks=len(r),
                        seconds=timing,
                        cpu_s=r["cpu_s"].sum(),
                        **loc,
                        lag1_R=corr(y @ gradient(y.mean(0))),
                        A_cost=timing * loc["A_se"] ** 2,
                        R_cost=timing * loc["R_se"] ** 2,
                    )
                )
    if rows:
        write("distance.csv", rows)


if __name__ == "__main__":
    benchmark()
    survey()
    extended()
