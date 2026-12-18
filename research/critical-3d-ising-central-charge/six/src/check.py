# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5"]
# ///
"""Rebuild the measurements by summing over spin states and shifting 3D arrays."""

import subprocess
import tempfile
from fractions import Fraction as F
from io import StringIO
from itertools import product
from pathlib import Path

import numpy as np

BINARY = Path(__file__).resolve().parents[2] / "build/six"
K = 0.221654626
worst, count = 0.0, 0


def check(a, b):
    global count, worst
    np.testing.assert_allclose(a, b, atol=1.0e-12, rtol=1.0e-12)
    count += np.size(a)
    worst = max(worst, np.abs(a - b).max())


def field(s, axis, full):
    # Rotate axes so that the separation is along the final two arms.
    axes = [(axis - i) % 3 for i in (1, 2, 3)]
    neighbors = [(a, k) for a in axes for k in (-1, 1)]
    h = sum(np.roll(s, k, a) for a, k in neighbors)
    move = neighbors[: 6 if full else 4]
    # Outer field at each arm, and the unintegrated axial bonds at the center.
    exposed = np.stack([np.roll(h, k, a) - s for a, k in move], axis=-1)
    frozen = np.zeros_like(s) if full else np.roll(s, 1, axis) + np.roll(s, -1, axis)
    u = np.array(list(product([-1.0, 1.0], repeat=1 + len(move))))
    x = u[:, 0]
    b = 0.5 * (u[:, 1] + u[:, 2]) * x
    c = 0.5 * (u[:, 3] + u[:, 4]) * x
    a = 0.5 * (u[:, 5] + u[:, 6]) * x if full else np.zeros_like(x)

    def avg(z):
        return (w @ z) / norm

    vals = []
    for p, f in zip(exposed, frozen):
        w = np.exp(K * (p @ u[:, 1:].T + 2 * (a + b + c) + f[..., None] * x))
        norm = w.sum(-1)
        vals.append(
            np.stack(
                [avg(x), avg(b - c), avg(a - 0.5 * (b + c)) + 0.5 * f * avg(x)], -1
            )
        )
    return np.array(vals)


def read(center, end, axis, n, mask=slice(None)):
    minus, plus = [np.roll(end, j, axis) for j in (n, -n)]
    l, j, d = np.moveaxis(minus[mask], -1, 0)
    m, b, e = np.moveaxis(center[mask], -1, 0)
    r, k, f = np.moveaxis(plus[mask], -1, 0)
    # The three tensors are independent given the exterior for these choices.
    return np.array(
        [
            v.mean()
            for v in (m * r, l * r, b * k, l * e * r, d * e * f, j * e * k, e * f)
        ]
    )


def run(program, args, dump):
    raw = subprocess.check_output(
        [str(BINARY / program), *map(str, args), str(dump)], text=True
    )
    return np.loadtxt(StringIO(raw), skiprows=2, delimiter=",", ndmin=2)


def direct(dump):
    for L, seed, burn in [
        (16, 98321, 0),
        (20, 98234, 9),
        (24, 91137, 64),
        (32, 93028, 64),
    ]:
        rows = run("measure", (L, seed, burn, 3, 1, 1, L // 4), dump)
        s = np.loadtxt(dump).reshape((L,) * 3)
        sums = np.zeros((len(rows), 7))
        for a in range(3):
            full, plane = field(s, a, True), field(s, a, False)
            for i, r in enumerate(rows):
                n = int(r[1])
                sums[i] += (
                    read(full if n >= 4 else plane, full if n >= 3 else plane, a, n) / 3
                )
        check(rows[:, 2:9], sums)


def layered(dump):
    for L, b, k, seed in [
        (16, 4, 1, 1234),
        (20, 5, 1, 7743),
        (24, 6, 1, 8987),
        (32, 8, 1, 2912),
        (36, 6, 13, 5391),
        (48, 8, 5, 2174),
    ]:
        rows = run("layer", (L, seed, 7, 4, 1, 1, b, k, 2), dump)
        with dump.open() as f:
            offset = int(f.readline())
        arr = np.loadtxt(dump, skiprows=1).reshape((L, L, L, 4))
        v, s = arr[..., :3], arr[..., 3]
        z = (np.arange(L) - offset) % L
        if k == 1:
            star = field(s, 0, True)
            central = np.minimum(z % b, b - z % b) >= 2
            check(v[central, ..., 1:], star[central, ..., 1:])
            h = sum(np.roll(s, j, a) for a in range(3) for j in (1, -1))
            check(v[..., 0], np.where((z % b == 0)[:, None, None], s, np.tanh(K * h)))
        for row in rows:
            n = int(row[1])
            coords = np.stack([(z + j) % L for j in (-n, 0, n)])
            slab = coords // b
            apart = np.all(slab != np.roll(slab, 1, 0), axis=0)
            clearance = np.minimum(coords % b, b - coords % b).min(0)
            depth = min(4, max(clearance[apart]))
            mask = apart & (clearance >= depth)
            assert (row[12], row[13]) == (mask.sum(), depth)
            check(row[2:9], read(v, v, 0, n, mask))


def algebra():
    # Exact matrix inversion and the Ward relation, independent of all MC data.
    for a, b in [(F(1), F(0)), (F(0), F(1)), (F(41, 45), F(1, 60))]:
        x = 675 * a + 540 * b
        y = 126 * a + 144 * b
        assert (16 * x - 60 * y) / 3240 == a and (75 * y - 14 * x) / 3240 == b
        assert (75 * y - 14 * x) / (2 * x + 15 * y) == b / (a + b)
        assert F(256 * 4**3 * 3**3, 3240) == F(2048, 15)


if __name__ == "__main__":
    algebra()
    with tempfile.TemporaryDirectory() as d:
        direct(Path(d) / "single")
        layered(Path(d) / "layer")
    print(
        f"Exact inversion, 32/128-state sums and layer products: {count} comparisons, max difference {worst:.3g}"
    )
