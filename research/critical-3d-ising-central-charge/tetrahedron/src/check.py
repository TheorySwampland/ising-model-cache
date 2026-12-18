# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5"]
# ///
"""Independent check of the conditional estimator and all tetrahedral averages."""

import subprocess
import tempfile
from io import StringIO
from itertools import combinations, product
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
BINARY = ROOT / "build/tetrahedron/measure"
K = 0.221654626
offset = 0.33


def exact_stars(s):
    # Enumerate all 128 states rather than computing conditional means of the
    # neighbours first. In the exterior, each arm has five exposed bonds.
    shifts = [(k, j) for k in range(3) for j in (-1, 1)]
    h = sum(np.roll(s, j, axis=k) for k, j in shifts)
    fields = np.stack([np.roll(h, j, axis=k) - s for k, j in shifts], axis=-1)
    states = np.array(list(product((-1, 1), repeat=7)), dtype=float)
    energy = states[:, 0] * states[:, 1:].sum(axis=1)
    spin = np.zeros_like(s)
    e = np.zeros_like(s)
    for i, plane in enumerate(fields):
        w = np.exp(K * (plane @ states[:, 1:].T + energy))
        spin[i] = (w @ states[:, 0]) / w.sum(-1)
        e[i] = (w @ energy) / (6 * w.sum(-1)) - offset
    m = s.mean()
    return spin, e, (m**2, m**4, (s * h).mean() / 6)


def reference(spin, energy, n):
    # Sum over the eight signed choices of equal primitive axes. Translation
    # reduces them to the two orientations implemented by the C++ loop.
    values = []
    for d in product((-n, n), repeat=3):
        points = [np.zeros(3, dtype=int)] + [
            np.where(np.arange(3) == j, 0, d) for j in range(3)
        ]
        for x, y in combinations(points, 2):
            assert np.sum((x - y) ** 2) == 2 * n**2
            assert np.sum(np.abs(x - y)) >= 4
        a, b = [
            [np.roll(field, tuple(p), axis=(0, 1, 2)) for p in points]
            for field in (spin, energy)
        ]
        two = list(combinations(range(4), 2))
        three = list(combinations(range(4), 3))
        values.append(
            [
                energy.mean(),
                np.mean([a[i] * a[j] for i, j in two]),
                np.prod(a, axis=0).mean(),
                np.mean([b[i] * b[j] for i, j in two]),
                np.mean(
                    [
                        a[i] * a[j] * b[k]
                        for i, j in two
                        for k in range(4)
                        if k not in (i, j)
                    ]
                ),
                np.mean([b[i] * b[j] * b[k] for i, j, k in three]),
            ]
        )
    return np.mean(values, axis=0)


def main():
    worst = 0.0
    count = 0
    with tempfile.TemporaryDirectory() as folder:
        for L, seed, burn in (
            (12, 1223, 0),
            (16, 1234, 0),
            (20, 1893, 45),
            (24, 1743, 70),
        ):
            dump = Path(folder) / "spins.txt"
            text = subprocess.check_output(
                [
                    str(BINARY),
                    str(L),
                    str(seed),
                    str(burn),
                    "2",
                    "1",
                    "1",
                    str(L // 4),
                    str(dump),
                ],
                text=True,
            )
            x = np.loadtxt(StringIO(text), skiprows=2, delimiter=",", ndmin=2)
            spins = np.loadtxt(dump).reshape((L, L, L))
            u, e, m = exact_stars(spins)
            for row in x:
                expected = np.r_[reference(u, e, int(row[1])), m]
                np.testing.assert_allclose(
                    row[2:11], expected, atol=1.0e-12, rtol=1.0e-12
                )
                worst = max(worst, abs(row[2:11] - expected).max())
                count += len(expected)
    print(
        f"128-state enumeration and signed-axis tetrahedra: {count} checks, max error {worst:.3g}"
    )


if __name__ == "__main__":
    main()
