# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5"]
# ///
"""Check the completeness of the experiment, record resources once per run."""

import hashlib
from collections import Counter

import numpy as np

from stats import DATA, ROOT, load, write


def inspect():
    want = {
        "survey": 10,
        "benchmark": 2,
        "distance": 8,
        "local": 2,
        "normalization": 6,
        "probe": 8,
        "project": 4,
        "sampler": 20,
        "repeat": 2,
        "slab": 7,
    }
    rows = []
    seeds = set()
    for path in sorted(DATA.glob("*/*.csv")):
        m, x = load(path)
        family = path.parent.name
        assert m["seed"] not in seeds
        seeds.add(m["seed"])
        assert x["n"].min() == (2 if family == "survey" else 4)
        assert x["n"].max() == m["nmax"]
        assert m["L"] >= 4 * m["nmax"]
        assert all(np.isfinite(x[col]).all() for col in x.dtype.names if col != "method")
        count = m["blocks"] * m["stride"]
        _, first = np.unique(x["block"], return_index=True)
        cpu = x["cpu_s"][first].sum()
        assert cpu > 0
        rows.append(
            {
                "family": family,
                "file": str(path.relative_to(ROOT)),
                "seed": m["seed"],
                "generator": "mt19937_64" if family == "repeat" else "xoshiro256++",
                "wolff": m.get(
                    "wolff",
                    m["L"]
                    if m.get("mode") == "wolff"
                    else m["L"] // 8
                    if m.get("mode") == "hybrid"
                    else 0,
                ),
                "L": m["L"],
                "mode": m.get("mode", "hybrid"),
                "cold": m["cold"],
                "beta": m["beta"],
                "nmax": m["nmax"],
                "blocks": m["blocks"],
                "stride": m["stride"],
                "warmup": m["warmup"],
                "gap": m.get("gap", 1),
                "inner": m.get("inner", 0),
                "b": m.get("b", 0),
                "margin": m.get("margin", 0),
                "outer_measurements": count,
                "cpu_seconds": cpu,
                "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            }
        )
    found = Counter(r["family"] for r in rows)
    write("inventory.csv", rows)
    print("Finished run count", found)
    print("Measured CPU hours, excluding warm-up", sum(r["cpu_seconds"] for r in rows) / 3600)
    print("Outer measurements", sum(r["outer_measurements"] for r in rows))
    assert found == Counter(want), (want, found)


if __name__ == "__main__":
    inspect()
