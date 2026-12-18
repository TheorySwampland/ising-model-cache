# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5"]
# ///
"""Paired measurement costs and conditional cluster forecasts for Ising IV.
No external target values. Uses only local timing and lattice observations.
"""

import csv
import hashlib
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "scale"
OUT = ROOT / "report"
DAY = 86400.0
T0 = DAY * 1000
ELL = 3.0
R0 = 14.0 / 75.0
NORM = 10240 * (np.pi / (3 * ELL)) ** 3
CORES = (1000, 10000)
DESIGN = {8: (32, 0), 10: (40, 1), 12: (48, 1), 16: (64, 2)}


def save(name, rows):
    OUT.mkdir(exist_ok=True)
    with (OUT / name).open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow(
                {
                    k: format(v, ".12g") if isinstance(v, (float, np.floating)) else v
                    for k, v in row.items()
                }
            )


def matched():
    rng = np.random.default_rng(2026121703)
    r = np.stack(
        [
            np.genfromtxt(DATA / f"compare-{seed}.csv", names=True, delimiter=",")
            for seed in [9610817, 10110826]
        ]
    )
    r = r.reshape((2, 128, 3))
    np.testing.assert_array_equal(r["mode"], np.broadcast_to([0, 1, 2], r.shape))
    z = r["Y"] - R0 * r["X"]
    out = []
    for g in [1, 2, 4, 8]:
        v = z.reshape(2, -1, g, 3).mean(2)
        t = (r["update"] + r["read"]).reshape(2, -1, g, 3).sum(2)
        draws = rng.integers(0, v.shape[1], (2000, 2, v.shape[1]))
        var = np.var(v.reshape(-1, 3), axis=0, ddof=1)
        times = t.sum((0, 1))
        se = np.sqrt(var / (v.shape[1] * 2))
        metric = times * se**2
        sample = v[np.arange(2)[None, :, None], draws]
        resample_cost = np.var(sample, axis=(1, 2)) * t[
            np.arange(2)[None, :, None], draws
        ].sum((1, 2))
        for i, key in enumerate(("raw", "neighbor", "seven")):
            qlo, qhi = np.quantile(
                resample_cost[:, i] / resample_cost[:, 2], [0.025, 0.975]
            )
            out.append(
                {
                    "mode": key,
                    "group": g,
                    "samples": 16384,
                    "seconds": times[i],
                    "Z": v[:, :, i].mean(),
                    "se": se[i],
                    "se_ratio": se[i] / se[2],
                    "cost_ratio": metric[i] / metric[2],
                    "lo95": qlo,
                    "hi95": qhi,
                }
            )
    save("comparison.csv", out)


def measure():
    grouped = {}
    inventory = []
    for file in sorted(DATA.glob("*.csv")):
        inventory.append(
            {"name": file.name, "sha256": hashlib.sha256(file.read_bytes()).hexdigest()}
        )
        if not file.stem.startswith("range-"):
            continue
        with file.open() as f:
            meta = dict(token.split("=") for token in f.readline().split()[2:])
        assert float(meta["K"]) == 0.221654626
        L, n, k0, h = [int(meta[key]) for key in ["L", "n", "inner", "radius"]]
        x = np.genfromtxt(file, names=True, skip_header=1, delimiter=",")
        assert np.all(x["n"] == n) and np.isfinite(x.view(np.float64)).all()
        assert np.max(x["k"]) == k0
        for k in np.unique(x["k"]).astype(int):
            for radius in range(h + 1):
                d = x[(x["radius"] == radius) & (x["k"] == k)]
                np.testing.assert_array_equal(d["outer"], np.arange(int(meta["count"])))
                grouped.setdefault((L, n, k0, k, radius), []).append(d)
    save("scale-inventory.csv", inventory)
    rows = []
    for (L, n, k0, k, radius), pair in sorted(grouped.items()):
        assert len(pair) == 2
        v = np.stack(pair)
        z = v["Y"] - R0 * v["X"]
        norm = NORM * n**9
        for g in (1, 2, 4):
            samples = z.reshape(2, -1, g).mean(2)
            secs = v["seconds"].mean() * g
            cost = secs * samples.var(ddof=1)
            shift = np.sqrt(cost / T0) * norm
            per_seed = np.sqrt(samples.var(1, ddof=1) * secs / T0) * norm
            rows.append(
                {
                    "L": L,
                    "n": n,
                    "run_inner": k0,
                    "inner": k,
                    "radius": radius,
                    "group": g,
                    "outer": v.size,
                    "per_outer_s": v["seconds"].mean(),
                    "X": v["X"].mean(),
                    "Y": v["Y"].mean(),
                    "Z": z.mean(),
                    "Z_se": np.sqrt(cost / v["seconds"].sum()),
                    "noise_cost": cost,
                    "sigma_1k": shift,
                    "sigma_10k": shift / np.sqrt(10),
                    "sigma_a": per_seed[0],
                    "sigma_b": per_seed[1],
                    "hours_for_001": cost * norm**2 / (0.01**2 * 3600),
                }
            )
    save("noise.csv", rows)
    return rows


def noise(rows, L, n, k, radius, g=2):
    (r,) = [
        r
        for r in rows
        if (r["L"], r["n"], r["run_inner"], r["inner"], r["radius"], r["group"])
        == (L, n, k, k, radius, g)
    ]
    return r["sigma_1k"]


def intercept(x, exponents, standard_errors):
    # Independent inputs. Return the GLS weights and noise of the intercept.
    x = np.asarray(x, dtype=float)
    m = np.stack([(x / x.min()) ** (-p) for p in (0.0, *exponents)], axis=1)
    w = np.linalg.pinv(m / standard_errors[:, None])[0] / standard_errors
    np.testing.assert_allclose(w @ m, [1] + [0] * len(exponents), atol=1.0e-8)
    return w, np.linalg.norm(w * standard_errors)


def extrapolate(rows, designs):
    out = []
    for tag, depths in designs.items():
        for group in (1, 2, 4):
            base = np.array(
                [
                    noise(rows, L, n, depths[n], radius, group)
                    for n, (L, radius) in DESIGN.items()
                ]
            )
            cost_factor = np.array(
                [noise(rows, L, 8, 4096, 0, group) for L in (32, 48, 64)]
            )
            cost_factor /= cost_factor[0]
            for kin in ["measured", "flat"]:
                # Budget split equally across each size and distance. The noise
                # transfer between L/n=4,6,8 is calibrated at n=8, or set flat.
                c = cost_factor if kin == "measured" else np.ones(3)
                for pv in (1.0, 1.4, 2.0):
                    vw, vol = intercept([4, 6, 8], [pv], np.sqrt(3.0) * c)
                    for lo in (8, 10):
                        ns = np.array([n for n in DESIGN if n >= lo])
                        errs = np.sqrt(len(ns)) * vol * base[-len(ns) :]
                        for ps in ((2.0,), (1.0,), (0.4,), (0.4, 2.0)):
                            w, unc = intercept(ns, ps, errs)
                            out.append(
                                {
                                    "run": tag,
                                    "group": group,
                                    "volume_cost": kin,
                                    "pL": pv,
                                    "nmin": lo,
                                    "powers": "+".join(f"{x:g}" for x in ps),
                                    "dof": len(ns) - 1 - len(ps),
                                    "volume_factor": vol,
                                    "sigma_1k": unc,
                                    "sigma_10k": unc / np.sqrt(10.0),
                                    "hours_for_001": 24000 * (unc / 0.01) ** 2,
                                    "volume_weights": " ".join(f"{x:.8g}" for x in vw),
                                    "distance_weights": " ".join(f"{x:.8g}" for x in w),
                                }
                            )
    save("projection.csv", out)


def actual():
    # Previous fixed-box ratio readings. These are distinct from the projected
    # noise of the six-spin contrast expressed in n_F units.
    def read(name):
        with (OUT / name).open() as f:
            return list(csv.DictReader(f))

    inventory = read("inventory.csv")
    records = read("estimate.csv")
    out = []
    for n, tags in [
        (4, ("large-96-4-64", "holdout-96-4-64")),
        (6, ("large-96-6-160",)),
        (8, ("repeat-48-8-768",)),
    ]:
        if n == 4:
            (row,) = read("replicate.csv")
        else:
            (row,) = [r for r in records if r["sample"] == tags[0] and int(r["n"]) == n]
        secs = sum(
            float(r["seconds"])
            for r in inventory
            if r["sample"].rsplit("-", 1)[0] in tags
        )
        proj = float(row["ratio_se"]) * np.sqrt(secs / T0)
        out.append(
            {
                "n": n,
                "L": row["L"],
                "seconds": secs,
                "observed": row["ratio"],
                "observed_se": row["ratio_se"],
                "ratio_se_1k": proj,
                "ratio_se_10k": proj / np.sqrt(10),
            }
        )
    save("fixed.csv", out)


if __name__ == "__main__":
    matched()
    actual()
    rows = measure()
    schedules = {
        "4096": {n: 4096 for n in DESIGN},
        "deep": {8: 4096, 10: 4096, 12: 16384, 16: 16384},
    }
    for tag, depth in schedules.items():
        print(tag)
        for n, (L, h) in DESIGN.items():
            error = noise(rows, L, n, depth[n], h)
            print(f"L={L} n={n}: 1k {error:.5g} 10k {error / np.sqrt(10.0):.5g}")
    extrapolate(rows, schedules)
