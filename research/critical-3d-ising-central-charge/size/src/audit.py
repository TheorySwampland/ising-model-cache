# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5"]
# ///
"""Independent algebraic cross-check of the projections and output records."""

import csv
import hashlib
import math

import numpy as np

from estimate import AMP, BUDGET, DATA, NS, OUT, R0, ROOT


def read(name):
    with (OUT / name).open() as f:
        return list(csv.DictReader(f))


def main():
    manifest = read("manifest.csv")
    assert len(manifest) == 9 and not list(DATA.glob("*.tmp"))
    for item in manifest:
        assert hashlib.sha256((ROOT / item["file"]).read_bytes()).hexdigest() == item["sha256"]
    budget = read("budget.csv")
    assert len(budget) == 36
    for mode in ("quick", "full"):
        x = np.vstack(
            [
                np.loadtxt(DATA / f"{mode}-{tag}.csv", delimiter=",", skiprows=2)
                for tag in ("a", "b")
            ]
        )
        for n in NS:
            y = x[x[:, 1] == n]
            cols = y[:, 18:]
            assert len(y) == (16 if mode == "quick" else 8)
            assert len(np.unique(y[:, 10:13], axis=0)) == 1
            target = next(row for row in budget if row["mode"] == mode and int(row["n"]) == n)
            v = ((cols - y[:, 5, None]) ** 2).sum() / (35 * 36 * len(y))
            sig = R0 * math.sqrt(v * y[:, 16].mean() / BUDGET) / (AMP / n**6)
            assert math.isclose(sig, float(target["R_se_600k"]), rel_tol=1.0e-9)
            assert math.isclose(
                (sig / 0.03) ** 2 * (BUDGET / 3600), float(target["hours_to_003"]), rel_tol=1.0e-9
            )
    pilot = read("pilot.csv")
    assert len(pilot) == 64
    for r in pilot:
        if not r["R"]:
            continue
        q, t, a, m, obs = [float(r[k]) for k in ("q", "t", "A", "M", "R")]
        d = math.log(q / t) / (2 * math.log(2))
        assert math.isclose(48 * d * d * t * t * a / (m * m), obs, rel_tol=1.0e-8)
    assert len(read("intercept.csv")) == 24
    assert len(read("window.csv")) == 35
    for row in read("window.csv"):
        weights = np.fromstring(row["weights"], sep=" ")
        np.testing.assert_allclose(weights.sum(), 1.0, atol=3.0e-6 * np.sum(abs(weights)))
    assert (OUT / "budget.png").is_file()
    print(
        "All nine input hashes, 64 pilot rows, 36 budget forecasts and the 24 extrapolation scenarios are present. Ratio and variance checks passed."
    )


if __name__ == "__main__":
    main()
