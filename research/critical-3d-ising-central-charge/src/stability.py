# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5"]
# ///
"""Check blocking, held-out configurations, and extrapolation sensitivity."""

import csv

import numpy as np

from extrapolate import NS, P, combine, distance_fit, gather, intercept
from stats import REPORT, charge, group, jack, quantity, read_set, write


def analyze():
    grouped = []
    audit = []
    for k in [1, 2, 4, 8]:
        data, _ = gather(k, 3000, record=False)
        L, vals = combine(data, record=False)
        for family in ("normalization", "repeat"):
            files = read_set(family, "l80-*.csv")
            held = np.concatenate(
                [
                    group(np.stack([quantity(x[x["n"] == n]) for n in NS], axis=1), k)
                    for _, x in files
                ]
            )
            primary = vals[:, np.nonzero(L == 80)[0][0], :, :4]
            for col, key in enumerate(["q", "t", "A", "M", "R"]):

                def take(a, c=col):
                    return charge(a) if c == 4 else a[..., c]

                val = take(held.mean(0))
                m = len(held)
                leave = take((held.sum(0) - held) / (m - 1))
                cov = np.cov(leave, rowvar=False) * (m - 1) ** 2 / m
                other = take(primary)
                C = np.cov(other[1:], rowvar=False)
                diff = val - other[0]
                Z = diff / np.sqrt(np.diag(C + cov))
                score = diff @ np.linalg.solve(C + cov, diff)
                for j, n in enumerate(NS):
                    audit.append(
                        {
                            "group": k,
                            "sample": family,
                            "observable": key,
                            "n": n,
                            "primary": other[0, j],
                            "primary_se": C[j, j] ** 0.5,
                            "check": val[j],
                            "check_se": cov[j, j] ** 0.5,
                            "z": Z[j],
                            "chi2_5d": score,
                        }
                    )
        sel = L >= 48
        limit, _ = intercept(vals[:, sel], L[sel], [P])
        raw = charge(limit[..., :4])
        for minimum in (4, 5):
            for power in (2.0, 1.0, 0.83, P - 1):
                row = distance_fit(raw, "all-large", minimum, [power], "R")
                grouped.append({"group": k, **row})
        print("group", k, "R(n)", raw[0].round(4), "se", raw[1:].std(axis=0).round(4))
    write("stability.csv", grouped)
    write("replication.csv", audit)

    check = []
    with (REPORT / "finite.csv").open() as f:
        main = {(int(r["L"]), int(r["n"])): r for r in csv.DictReader(f)}
    for L in (48, 64, 80):
        files = read_set("normalization", f"l{L}-*.csv")
        for n in NS:
            x = np.concatenate([group(quantity(a[a["n"] == n]), 2) for _, a in files])
            r, se = jack(x)
            old = main[L, n]
            mu = float(old["R"])
            e = float(old["R_se"])
            check.append(
                {
                    "L": L,
                    "n": n,
                    "fit_data": mu,
                    "fit_data_se": e,
                    "holdout": r,
                    "holdout_se": se,
                    "z": (r - mu) / np.hypot(e, se),
                }
            )
    print("Max held-out discrepancy", max(abs(r["z"]) for r in check))
    write("holdout.csv", check)


if __name__ == "__main__":
    analyze()
