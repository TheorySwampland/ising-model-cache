# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5"]
# ///
"""Independent tests for the aligned slab measurement and the paired MC comparison."""

import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import check
import numpy as np


def aligned():
    for L, b, half, steps, seed in [
        (24, 6, 1, 1, 98431),
        (32, 8, 2, 1, 1254),
        (40, 10, 1, 1, 1284),
        (48, 12, 1, 7, 96324),
        (64, 16, 2, 7, 68155),
        (48, 8, 0, 5, 17825),
    ]:
        with TemporaryDirectory() as folder:
            dump = Path(folder) / "sample"
            a = check.run("range", (L, b, half, steps, 1, seed, 2, 6), dump)
            with dump.open() as f:
                offset = int(next(f))
                s = np.fromstring(next(f), sep=" ").reshape((L, L, L))
                saved = np.loadtxt(f).reshape((2 * half + 1, L // b, L, L, 3))
            field = np.zeros((L, L, L, 3))
            for j in range(-half, half + 1):
                field[(np.arange(0, L, b) + offset + b // 2 + j) % L] = saved[half + j]
            if steps == 1:
                expected = check.field(s, 0, True)
                inside = abs((np.arange(L) - offset) % b - b // 2) <= half
                check.check(field[inside], expected[inside])
            for row in a:
                assert row[12] == offset
                mask = abs((np.arange(L) - offset) % b - b // 2) <= row[3]
                check.check(row[4:11], check.read(field, field, 0, b, mask))


def matched():
    root = Path(__file__).resolve().parents[1]
    for i, seed in enumerate((9610817, 10110826)):
        x = np.loadtxt(root / f"scale/compare-{seed}.csv", skiprows=1, delimiter=",")
        y = np.loadtxt(root / f"data/local-32-{i}.csv", skiprows=2, delimiter=",")
        y = y[y[:, 1] == 4]
        assert len(x) == 384
        for m in range(3):
            z = x[x[:, 1] == m]
            check.check(z[:, 0], y[:, 0])
            check.check(z[:, 4:6], y[:, 9:11])
            assert np.all(z[:, 6:] > 0)
            if m == 2:
                check.check(z[:, 2:4], y[:, 6:8])
        with TemporaryDirectory() as folder:
            dump = Path(folder) / "state"
            example = check.run("measure", (32, seed, 768, 4, 1, 1, 4), dump)
            assert len(example) == 3
            s = np.loadtxt(dump).reshape((32, 32, 32))
            u = np.tanh(
                check.K * sum(np.roll(s, k, a) for a in range(3) for k in (-1, 1))
            )
            for m, w in enumerate((s, u)):
                expected = np.zeros(2)
                pairs = [
                    s * (np.roll(w, 1, a) + np.roll(w, -1, a)) / 2 for a in range(3)
                ]
                for a in range(3):
                    b, c = pairs[(a - 1) % 3], pairs[(a - 2) % 3]
                    d = pairs[a] - (b + c) * 0.5
                    j = b - c
                    for z, p in enumerate((d, j)):
                        expected[z] += (
                            np.roll(p, 4, a) * d * np.roll(p, -4, a)
                        ).mean() / 3
                actual = subprocess.check_output(
                    [str(check.BINARY / "compare"), str(seed), "test"], text=True
                )
                row = np.fromstring(actual.splitlines()[m + 1], sep=",")
                check.check(expected, row[2:4])


if __name__ == "__main__":
    aligned()
    matched()
    print(
        f"{check.count} comparisons of saved spins, conditional means, first readings, seed histories, and slab products; max error {check.worst:.4g}"
    )
