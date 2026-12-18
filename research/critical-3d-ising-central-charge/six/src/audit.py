"""Check frozen runs with the standard library, independently of array and JK code."""

import csv
import hashlib
from math import isclose, log2, sqrt
from pathlib import Path
from statistics import fmean, pstdev

ROOT = Path(__file__).resolve().parents[1]


def rows(path, raw=False):
    with path.open() as f:
        if raw:
            next(f)
        return list(csv.DictReader(f))


def near(x, y):
    assert isclose(float(x), float(y), rel_tol=5.0e-8, abs_tol=3.0e-16), (x, y)


def inputs(root, size):
    meta = rows(root / "report/inventory.csv")
    assert len(meta) == size and not list((root / "data").glob("*.tmp"))
    seen = set()
    for info in meta:
        p = root / "data" / info.get("sample", info.get("name"))
        assert hashlib.sha256(p.read_bytes()).hexdigest() == info["sha256"]
        assert p not in seen
        seen.add(p)
    assert seen == set((root / "data").glob("*.csv"))


def six():
    inputs(ROOT, 28)
    estimates = rows(ROOT / "report/estimate.csv")
    assert len(estimates) == 65
    for r in estimates:
        L, n = int(r["L"]), int(r["n"])
        z = []
        paths = sorted((ROOT / "data").glob(r["sample"] + "-*.csv"))
        assert len(paths) == 2
        for p in paths:
            z.extend(a for a in rows(p, True) if int(a["n"]) == n)
        assert len(z) == int(r["group"]) * int(r["blocks"])
        assert L >= 4 * n
        q, t, a, m, x, y, h = [fmean(float(d[k]) for d in z) for k in "qtAMXYH"]
        for k, v in zip("qtAMXYH", (q, t, a, m, x, y, h)):
            near(r[k], v)
        u = 2 * x + 15 * y
        near(r["U"], u)
        near(r["V"], 75 * y - 14 * x)
        near(r["W"], 16 * x - 60 * y)
        if r["ratio"]:
            near(r["ratio"], y / x)
        if r["share"]:
            near(r["share"], (75 * y - 14 * x) / u)
        if r["angular"]:
            near(r["angular"], 4 * h / (3 * a))
        if r["N6"]:
            N = float(r["N6"])
            d = log2(q / t) / 2
            c = 48 * a * (d * t / m) ** 2
            near(r["CT4"], c)
            near(r["B6"], (2048 / 15) * (d * t / m) ** 3 * (16 * x - 60 * y))
            near(r["F6"], (2048 / 15) * (d * t / m) ** 3 * (75 * y - 14 * x))
            near(N, (2048 / 15) * (d * t / m) ** 3 * u)
            if r["shearN"]:
                near(N * N * float(r["shearN"]), c**3)
            if r["delta6"]:
                near(N * float(r["delta6"]), d * c)
            if r["lam"]:
                near(c * float(r["lam"]) ** 2, 1.5 * d * d)
    # Recreate the n=4 result by deleting whole seeds.
    z = []
    for p in sorted((ROOT / "data").glob("*-96-4-64-*.csv")):
        a = [r for r in rows(p, True) if int(r["n"]) == 4]
        z.append(tuple(fmean(float(d[k]) for d in a) for k in ("X", "Y")))

    def ratio(v):
        x, y = map(fmean, zip(*v))
        return y / x

    (report,) = rows(ROOT / "report/replicate.csv")
    assert len(z) == 4
    near(report["ratio"], ratio(z))
    near(
        report["ratio_se"],
        sqrt(3) * pstdev(ratio(z[:i] + z[i + 1 :]) for i in range(4)),
    )
    print(
        f"Checked 28 six-spin runs, {len(estimates)} finite measurements and four-seed replication."
    )


def tetra():
    root = ROOT.parent / "tetrahedron"
    inputs(root, 12)
    estimates = rows(root / "report/estimate.csv")
    for r in estimates:
        z = []
        for i in (0, 1):
            z.extend(
                a
                for a in rows(root / "data" / f"l{r['L']}-{i}.csv", True)
                if a["n"] == r["n"]
            )
        e, g, g4, ee, m, b = [
            fmean(float(d[k]) for d in z)
            for k in ("e", "ss", "ssss", "ee", "sse", "eee")
        ]
        near(r["Q"], g4 / (3 * g * g))
        near(r["J_over_P"], (3 * g * g - g4) / (2 * g * g))
        v = ee - e**2
        if r["f_sse"]:
            near(r["f_sse"], (m - e * g) / (g * sqrt(v)))
        if r["f_eee"]:
            near(r["f_eee"], (b - 3 * e * ee + 2 * e**3) / v**1.5)
    print(f"Checked 12 tetrahedral runs and {len(estimates)} finite measurements.")


if __name__ == "__main__":
    six()
    tetra()
