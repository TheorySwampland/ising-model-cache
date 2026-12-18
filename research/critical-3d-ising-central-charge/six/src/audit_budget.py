"""Reconstruct the projections using recorded coefficients and independent scalar sums."""

import csv
from collections import defaultdict
from hashlib import sha256
from math import isclose, pi, sqrt
from pathlib import Path
from statistics import fmean, variance

ROOT = Path(__file__).resolve().parents[1]


def rows(name):
    with (ROOT / "report" / name).open() as f:
        return list(csv.DictReader(f))


def close(x, y):
    assert isclose(float(x), float(y), rel_tol=2e-6, abs_tol=1.0e-18), (x, y)


def audit():
    inv = rows("scale-inventory.csv")
    assert len(inv) == 18
    assert not list((ROOT / "scale").glob("*.tmp"))
    raw = defaultdict(list)
    seeds = set()
    for line in inv:
        f = ROOT / "scale" / line["name"]
        assert line["sha256"] == sha256(f.read_bytes()).hexdigest()
        if not line["name"].startswith("range"):
            continue
        with f.open() as h:
            meta = dict(item.split("=") for item in next(h).split()[2:])
            assert meta["seed"] not in seeds
            seeds.add(meta["seed"])
            for u in csv.DictReader(h):
                key = (
                    int(meta["L"]),
                    int(u["n"]),
                    int(meta["inner"]),
                    int(u["k"]),
                    int(u["radius"]),
                )
                raw[key].append(
                    (75 * float(u["Y"]) - 14 * float(u["X"]), float(u["seconds"]))
                )
    norm = 2048.0 / 15 * (pi / 9) ** 3
    ref = {}
    for r in rows("noise.csv"):
        L, n, k0, k, h, g = [
            int(r[j]) for j in ["L", "n", "run_inner", "inner", "radius", "group"]
        ]
        a = raw[L, n, k0, k, h]
        y, t = zip(*a)
        assert len(y) % (2 * g) == 0
        blocks = [fmean(y[i : i + g]) for i in range(0, len(y), g)]
        s = norm * n**9 * sqrt(variance(blocks) * g * fmean(t) / (1000 * 24 * 3600))
        close(s, r["sigma_1k"])
        close(s / sqrt(10), r["sigma_10k"])
        close(24000 * (s / 0.01) ** 2, r["hours_for_001"])
        ref[L, n, k0, k, h, g] = s
    results = rows("projection.csv")
    assert len(results) == 288
    for r in results:
        g = int(r["group"])
        ns = [j for j in (8, 10, 12, 16) if j >= int(r["nmin"])]
        power = [float(k) for k in r["powers"].split("+")]
        w = list(map(float, r["distance_weights"].split()))
        v = list(map(float, r["volume_weights"].split()))
        assert abs(sum(w) - 1) < 1e-5 and abs(sum(v) - 1) < 1e-5
        for p in power:
            assert abs(sum(a * (n / 8) ** (-p) for a, n in zip(w, ns))) < 1e-5
        assert (
            abs(sum(a * (b / 4) ** (-float(r["pL"])) for a, b in zip(v, [4, 6, 8])))
            < 1e-5
        )
        terms = []
        for a, n in zip(w, ns):
            k = 16384 if r["run"] == "deep" and n >= 12 else 4096
            h = {8: 0, 10: 1, 12: 1, 16: 2}[n]
            for b, L in zip(v, [32, 48, 64]):
                t = (
                    ref[L, 8, 4096, 4096, 0, g] / ref[32, 8, 4096, 4096, 0, g]
                    if r["volume_cost"] == "measured"
                    else 1
                )
                terms.append((a * b * ref[4 * n, n, k, k, h, g] * t) ** 2)
        s = sqrt(len(terms) * sum(terms))
        close(s, r["sigma_1k"])
        close(s / sqrt(10), r["sigma_10k"])
    print(
        f"Verified {len(inv)} input hashes, {len(ref)} noise estimates and {len(results)} projections."
    )


if __name__ == "__main__":
    audit()
