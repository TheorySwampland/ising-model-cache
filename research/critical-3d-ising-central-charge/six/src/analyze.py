# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5"]
# ///
"""Finite-distance estimates for Ising IV. No continuum fit and no input of bootstrap data."""

import csv
import hashlib
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "report"
DATA = ROOT / "data"
COLUMNS = ["q", "t", "A", "M", "X", "Y", "H"]


def save(name, rows):
    OUT.mkdir(exist_ok=True)
    with (OUT / name).open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow(
                {
                    k: (format(v, ".11g") if np.isfinite(v) else "")
                    if isinstance(v, (float, np.floating))
                    else v
                    for k, v in row.items()
                }
            )


def props(x):
    q, t, a, m, X, Y, h = x.T
    U = 2 * X + 15 * Y
    V = 75 * Y - 14 * X
    W = 16 * X - 60 * Y
    np.testing.assert_allclose(W + V, U, atol=2.0e-18)
    with np.errstate(divide="ignore", invalid="ignore"):
        d = np.log2(q / t) / 2
        C4 = 48 * d * d * t * t * a / (m * m)
        scale = (2048.0 / 15.0) * (d * t / m) ** 3
        return {
            "q": q,
            "t": t,
            "A": a,
            "M": m,
            "X": X,
            "Y": Y,
            "H": h,
            "U": U,
            "V": V,
            "W": W,
            "delta": d,
            "ratio": Y / X,
            "share": V / U,
            "angular": (4.0 / 3.0) * h / a,
            "ell_scale": np.pi * m / (3 * d * t),
            "lam": -m / (4 * np.sqrt(2 * a) * t),
            "CT4": C4,
            "N6": scale * U,
            "B6": scale * W,
            "F6": scale * V,
            "shearN": (6075.0 / 1024.0) * a**3 / U**2,
            "delta6": 45.0 / 128.0 * a * m / (U * t),
        }


def summarize(data, n):
    # Data are contiguous blocks of all seven readings, preserving pairing.
    N = len(data)
    x = np.vstack([data.mean(0), (data.sum(0) - data) / (N - 1)])
    s = props(x)
    err = {k: np.std(z[1:]) * np.sqrt(N - 1) for k, z in s.items()}
    deps = {
        "ratio": "X",
        "share": "U",
        "angular": "A",
        "ell_scale": "tq",
        "lam": "At",
        "CT4": "Mtq",
        "N6": "Mtq",
        "B6": "Mtq",
        "F6": "Mtq",
        "shearN": "U",
        "delta6": "Ut",
        "delta": "tq",
    }
    out = {}
    for k, values in s.items():
        valid = all(s[d][0] > 5 * err[d] for d in deps.get(k, ""))
        factor = n**3 if k == "ell_scale" else 1.0
        out[k] = values[0] * factor if valid else np.nan
        out[k + "_se"] = err[k] * factor if valid else np.nan
    # The usual paired normal Fieller interval, bounded only if U excludes 0.
    u, v = 2 * data[:, 4] + 15 * data[:, 5], 75 * data[:, 5] - 14 * data[:, 4]
    cov = np.cov([u, v]) / N
    a = u.mean() ** 2 - 1.96**2 * cov[0, 0]
    b = u.mean() * v.mean() - 1.96**2 * cov[0, 1]
    c = v.mean() ** 2 - 1.96**2 * cov[1, 1]
    ok = a > 0 and b * b >= a * c and np.isfinite(out["share"])
    out["share_lo"] = (b - np.sqrt(b * b - a * c)) / a if ok else np.nan
    out["share_hi"] = (b + np.sqrt(b * b - a * c)) / a if ok else np.nan
    return out


def process():
    files = defaultdict(list)
    inventory = []
    seeds = set()
    for p in sorted(DATA.glob("*.csv")):
        tag = p.stem.rsplit("-", 1)[0]
        with p.open() as f:
            meta = dict(tok.split("=") for tok in f.readline().split()[2:])
        x = np.genfromtxt(p, delimiter=",", names=True, skip_header=1)
        assert meta["seed"] not in seeds
        seeds.add(meta["seed"])
        assert float(meta["K"]) == 0.221654626
        assert np.isfinite(x.view(np.float64)).all()
        for n in np.unique(x["n"]):
            z = x[x["n"] == n]
            np.testing.assert_array_equal(z["block"], np.arange(int(meta["blocks"])))
            files[tag, int(meta["L"]), int(n)].append(
                np.stack([z[k] for k in COLUMNS], axis=-1)
            )
        first = x[x["n"] == x["n"][0]]
        inventory.append(
            {
                "sample": p.name,
                "seed": meta["seed"],
                "L": int(meta["L"]),
                "blocks": meta["blocks"],
                "stride": meta["stride"],
                "burn": meta["burn"],
                "moves": meta["wolff"],
                "inner": meta.get("inner", 0),
                "width": meta.get("width", 0),
                "gap": meta.get("gap", 1),
                "seconds": first["cpu_s"].sum(),
                "bond": first["bond"].mean(),
                "m2": first["m2"].mean(),
                "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
            }
        )
    rows = []
    audit = []
    for (tag, L, n), chains in sorted(files.items()):
        assert len(chains) == 2, (tag, n, "two chains required")
        assert chains[0].shape == chains[1].shape
        for k in (1, 2, 4, 8):
            parts = [arr.reshape(-1, k, 7).mean(1) for arr in chains]
            data = np.concatenate(parts)
            info = {"sample": tag, "L": L, "n": n, "group": k, "blocks": len(data)}
            res = summarize(data, n)
            if k == 2:
                rows.append(dict(**info, **res))
            v = dict(info)
            per = [summarize(a, n) for a in parts]
            for key in ("X", "Y", "U", "V", "ratio", "share", "angular"):
                v[key] = res[key]
                v[key + "_se"] = res[key + "_se"]
                v[key + "_a"] = per[0][key]
                v[key + "_b"] = per[1][key]
                v[key + "_split_z"] = (per[0][key] - per[1][key]) / np.hypot(
                    per[0][key + "_se"], per[1][key + "_se"]
                )
            audit.append(v)
    # Combine the two original L=96 streams and their held-out replicates at
    # n=4. Leave whole chains out to expose the extra variation between seeds.
    pair = [files[(tag, 96, 4)] for tag in ("large-96-4-64", "holdout-96-4-64")]
    joint = np.stack([r.mean(0) for group in pair for r in group])
    assert len(joint) == 4
    by_seed = summarize(joint, 4)
    save("replicate.csv", [dict(L=96, n=4, seeds=4, **by_seed)])
    print("four chains, n=4, ratio", by_seed["ratio"], "SE", by_seed["ratio_se"])
    save("estimate.csv", rows)
    save("stability.csv", audit)
    save("inventory.csv", inventory)
    print("six", len(inventory), "chains;", len(rows), "finite measurements")
    for r in rows:
        if r["n"] > 8 or not (
            r["sample"].startswith(("repeat-", "large-", "holdout-", "deep-"))
            or (r["sample"] == "local-48" and r["n"] <= 4)
        ):
            continue
        print(
            f"{r['sample']:18s} {r['n']:2d} X {r['X']:.4g} ±{r['X_se']:.2g} Y {r['Y']:.4g} ±{r['Y_se']:.2g}  Y/X {r['ratio']:.4f} ±{r['ratio_se']:.4f}  F/N {r['share']:.3f} ±{r['share_se']:.3f}   4H/3A {r['angular']:.3f} ±{r['angular_se']:.3f}"
        )


def old():
    data = []
    for seed in ("a", "b"):
        a = np.genfromtxt(
            ROOT.parent / f"size/data/full-{seed}.csv",
            names=True,
            skip_header=1,
            delimiter=",",
        )
        data.append(a)
    y = np.concatenate(data)
    rows = []
    for n in range(4, 11):
        z = y[y["n"] == n]
        assert len(z) == 8
        a = np.stack(
            [z[k] for k in ["q", "t", "A", "M"]] + [z["parallel"] - 0.25 * z["A"]],
            axis=-1,
        )
        N = len(a)
        q, t, A, M, H = np.vstack([a.mean(0), (a.sum(0) - a) / (N - 1)]).T
        delta = np.log2(q / t) / 2
        row = {"L": 348, "n": n, "outer": N}
        for k, v in {
            "delta": delta,
            "ell": np.pi * n**3 * M / (3 * delta * t),
            "lam": -M / (4 * np.sqrt(2 * A) * t),
            "angular": 4 * H / (3 * A),
            "CT4": 48 * delta**2 * t**2 * A / M**2,
        }.items():
            row[k] = v[0]
            row[k + "_se"] = np.std(v[1:]) * np.sqrt(N - 1)
        rows.append(row)
    save("calibration.csv", rows)


if __name__ == "__main__":
    process()
    old()
