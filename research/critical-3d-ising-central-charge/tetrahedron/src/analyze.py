# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5"]
# ///
"""Magnetic four-point ratio, scalar triangles and finite-distance slopes."""

import csv
import hashlib
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "report"
DATA = ROOT / "data"
NAMES = ["e", "ss", "ssss", "ee", "sse", "eee"]


def write(name, rows):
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


def series(data, n):
    # Center after combining independent blocks. The arbitrary energy offset
    # used by C++ cancels out of every correlation below.
    e, s, g4, a, m, b = data.T
    c = a - e**2
    h = m - s * e
    u = b - 3 * e * a + 2 * e**3
    Q = g4 / (3 * s**2)
    with np.errstate(invalid="ignore", divide="ignore"):
        return {
            "energy": e + 0.33,
            "g": s,
            "g4": g4,
            "Q": Q,
            "J_over_P": 1.5 * (1 - Q),
            "E2": c,
            "SSE": h,
            "E3": u,
            "f_sse": h / (s * np.sqrt(c)),
            "f_eee": u / c**1.5,
        }


def jack(z):
    N = len(z)
    return np.vstack([z.mean(0), (z.sum(0) - z) / (N - 1)])


def pair(values, valid=True):
    if not valid or not np.isfinite(values).all():
        return np.nan, np.nan
    return values[0], np.sqrt(len(values) - 2) * np.std(values[1:])


def summarize(x, L, k):
    # Take each distance in the same order so the paired original blocks
    # remain paired when evaluating the log slopes across two separations.
    per = {}
    rows = []
    for n, arr in sorted(x.items()):
        data = np.concatenate([p.reshape(-1, k, len(NAMES)).mean(1) for p in arr])
        per[n] = series(jack(data), n)
    for n, d in per.items():
        row = {"L": L, "n": n, "group": k, "blocks": len(d["Q"]) - 1}
        mu, se = pair(d["E2"])
        valid = mu > 5 * se
        for name, v in d.items():
            row[name], row[name + "_se"] = pair(v, valid or not name.startswith("f_"))
        for field, key in [("g", "d_sigma"), ("E2", "d_epsilon")]:
            z = np.nan
            ze = np.nan
            if 2 * n in per:
                y = per[2 * n][field]
                lo, ls = pair(y)
                hi, hs = pair(d[field])
                if lo > 5 * ls and hi > 5 * hs:
                    with np.errstate(invalid="ignore"):
                        z, ze = pair(0.5 * np.log2(d[field] / y))
            row[key], row[key + "_se"] = z, ze
        rows.append(row)
    return rows


def main():
    rows = []
    manifest = []
    seeds = set()
    for L in (24, 32, 48, 64, 96, 128):
        x = {}
        for rep in (0, 1):
            p = DATA / f"l{L}-{rep}.csv"
            with p.open() as f:
                meta = dict(t.split("=") for t in f.readline().split()[2:])
            assert (
                int(meta["L"]) == L
                and meta["seed"] not in seeds
                and float(meta["K"]) == 0.221654626
            )
            assert float(meta["shift"]) == 0.33
            seeds.add(meta["seed"])
            r = np.genfromtxt(p, names=True, skip_header=1, delimiter=",")
            assert np.isfinite(r.view(np.float64)).all()
            for n in np.unique(r["n"]).astype(int):
                a = r[r["n"] == n]
                np.testing.assert_array_equal(
                    a["block"], np.arange(int(meta["blocks"]))
                )
                x.setdefault(n, []).append(np.stack([a[k] for k in NAMES], axis=1))
            first = r[r["n"] == 2]
            manifest.append(
                {
                    "name": p.name,
                    "seed": meta["seed"],
                    "L": L,
                    "blocks": meta["blocks"],
                    "stride": meta["stride"],
                    "burn": meta["burn"],
                    "seconds": first["cpu_s"].sum(),
                    "bond": first["bond"].mean(),
                    "m2": first["m2"].mean(),
                    "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                }
            )
        assert all(len(arr) == 2 for arr in x.values())
        for k in [1, 2, 4, 8]:
            rows.extend(summarize(x, L, k))
    write("inventory.csv", manifest)
    write("estimate.csv", [r for r in rows if r["group"] == 2])
    write("stability.csv", rows)
    for r in rows:
        if r["group"] == 2 and (r["n"] == 4 or r["L"] == 128):
            print(
                f"{r['L']:3d} {r['n']:2d}",
                " ".join(
                    f"{key} {r[key]:.5f} ±{r[key + '_se']:.4f}"
                    for key in ["Q", "f_sse", "f_eee", "d_sigma", "d_epsilon"]
                ),
            )


if __name__ == "__main__":
    main()
