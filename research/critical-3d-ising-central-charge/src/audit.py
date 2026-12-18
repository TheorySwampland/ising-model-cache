# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5"]
# ///
"""Cross-check saved estimates, reproducibility metadata and internal links."""

import csv
import hashlib
import re

import numpy as np

from stats import DATA, REPORT, ROOT


def read(filename):
    with (REPORT / filename).open() as f:
        return list(csv.DictReader(f))


def main():
    records = read("inventory.csv")
    assert len(records) == len(list(DATA.glob("*/*.csv"))) == 69
    assert not list(DATA.glob("*/*.tmp"))
    for row in records:
        raw = ROOT / row["file"]
        assert hashlib.sha256(raw.read_bytes()).hexdigest() == row["sha256"]
    checked = 0
    for file in REPORT.glob("*.csv"):
        for d in read(file.name):
            assert None not in d
            for v in d.values():
                assert v and v.lower() not in ("inf", "-inf", "nan")
            if not {"A", "q", "t", "M", "R"} <= set(d):
                continue
            q, t, a, m, r = [float(d[k]) for k in ["q", "t", "A", "M", "R"]]
            val = 12 * (np.log(q / t) / np.log(2)) ** 2 * a * (t / m) ** 2
            np.testing.assert_allclose(val, r, rtol=5e-8, atol=1.0e-10)
            checked += 1
    for f in [ROOT / "ENTRY.md", *REPORT.glob("*.md")]:
        doc = f.read_text()
        assert doc.count("$$") % 2 == 0
        for link in re.findall(r"\]\(([^)]+)\)", doc):
            if link.startswith("https://"):
                continue
            target = f.parent / link.split("#")[0]
            assert target.exists(), (f, link)
    print(
        f"Verified {len(records)} distinct input files and {checked} tabulated ratios, including local document links."
    )


if __name__ == "__main__":
    main()
