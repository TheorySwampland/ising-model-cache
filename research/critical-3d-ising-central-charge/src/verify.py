# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5"]
# ///
"""End-to-end checks independent of C++ indexing, tables and amplitude contractions."""

import csv
import math
import os
import subprocess
from io import StringIO
from itertools import product

import numpy as np

from stats import BETA as K
from stats import ROOT, charge, gradient

MASK = (1 << 64) - 1
SEED = 384519
ERR = []


class Random:
    def __init__(self, seed):
        self.state = []
        for _ in range(4):
            seed = (seed + 0x9E3779B97F4A7C15) & MASK
            x = ((seed ^ (seed >> 30)) * 0xBF58476D1CE4E5B9) & MASK
            x = ((x ^ (x >> 27)) * 0x94D049BB133111EB) & MASK
            self.state.append(x ^ (x >> 31))

    def __call__(self):
        def rot(x, n):
            return ((x << n) & MASK) | (x >> (64 - n))

        a, b, c, d = self.state
        r = (rot((a + d) & MASK, 23) + a) & MASK
        self.state = [a ^ b ^ d, b ^ a ^ c, a ^ c ^ ((b << 17) & MASK), rot(d ^ b, 45)]
        return r

    def index(self, n):
        return (self() * n) >> 64


def roll(s, a, d):
    return np.roll(s, -d, axis=a)


def sym(s, a, d=1):
    return (roll(s, a, d) + roll(s, a, -d)) / 2


def neighbors(s):
    return sum(2 * sym(s, a) for a in range(3))


class State:
    def __init__(self, l):
        self.L = l
        self.rng = Random(SEED)
        self.s = np.array(
            [1 if self.rng() >> 63 else -1 for _ in range(l**3)], dtype=float
        ).reshape((l, l, l), order="F")
        self.parity = np.indices(self.s.shape).sum(axis=0) % 2

    def bath(self, keep=None):
        for color in [0, 1]:
            idx = self.parity == color
            if keep is not None:
                idx &= ~keep
            pos = np.flatnonzero(idx.flatten(order="F"))
            fields = neighbors(self.s).flatten(order="F")[pos]
            u = np.fromiter((self.rng() for _ in pos), dtype=np.uint64, count=len(pos))
            v = np.where(u.astype(float) / 2**64 < 0.5 * (1 + np.tanh(K * fields)), 1.0, -1.0)
            self.s[np.unravel_index(pos, self.s.shape, order="F")] = v

    def cluster(self):
        p = 1 - math.exp(-2 * K)
        x = np.unravel_index(self.rng.index(self.L**3), self.s.shape, order="F")
        queue = [x]
        c = self.s[x]
        self.s[x] = -c
        for u in queue:
            for a in range(3):
                for step in (1, -1):
                    y = list(u)
                    y[a] = (y[a] + step) % self.L
                    y = tuple(y)
                    if self.s[y] == c and self.rng() / 2**64 < p:
                        queue.append(y)
                        self.s[y] = -c

    def step(self):
        self.bath()
        self.cluster()
        self.cluster()


def run(name, args):
    cmd = [str(ROOT / os.environ.get("ISING_BIN", "build") / name), *map(str, args)]
    out = subprocess.check_output(cmd, text=True)
    return list(csv.DictReader(StringIO(out.split("\n", 1)[1])))


def compare(line, keys, vals):
    a = np.array([float(line[k]) for k in keys])
    b = np.asarray(vals)
    np.testing.assert_allclose(a, b, rtol=0, atol=4e-13)
    ERR.extend(abs(a - b))


def star(s, fix=None):
    h = neighbors(s)
    T = np.tanh(K * h)
    # Compute conditional weights directly for +/- center without pair tables.
    z = np.zeros_like(s)
    spin = np.zeros_like(s)
    E = np.zeros((3, *s.shape))
    for c in (-1, 1):
        v = np.ones_like(s)
        bond = np.zeros_like(E)
        for a in range(3):
            for d in (-1, 1):
                if fix == a:
                    v *= np.exp(K * c * roll(s, a, d))
                    continue
                f = K * (roll(h, a, d) - s + c)
                v *= np.cosh(f)
                bond[a] += 0.5 * c * np.tanh(f)
        z += v
        spin += c * v
        E += bond * v
    return E / z, spin / z, T


def four(s, n, kind):
    tau = np.tanh(K * neighbors(s))
    left = right = s
    if kind == "center":
        left = tau
    if kind == "neighbor":
        right = tau
    E = np.array([left * sym(right, a) for a in range(3)])
    Q = s if kind == "direct" else tau
    pair = s if kind == "direct" else tau
    if kind in ("star", "pilot"):
        E, S, Q = star(s)
        if kind == "pilot" and n == 2:
            pair = s
        if kind == "star":
            pair = Q = S
    q = t = A = M = 0
    for a in range(3):
        b, c = (a + 1) % 3, (a + 2) % 3
        j = E[b] - E[c]
        q += np.mean(Q * roll(Q, a, n))
        t += np.mean(Q * roll(Q, a, 2 * n))
        if kind == "pilot" and n in (2, 3):
            F = star(s, a)[0]
            p = F[b] - F[c]
            A += np.mean(p * roll(p, a, n)) if n == 2 else np.mean(p * sym(j, a, n))
        else:
            A += np.mean(j * roll(j, a, n))
        for k in (b, c):
            M += np.mean((E[a] - E[k]) * roll(pair, a, n) * roll(pair, a, -n)) / 2
    return np.array([q, t, A, M]) / 3


def fk(s, n, labels=False):
    V = s.size
    f = s.flatten(order="F")
    lab = np.arange(V).reshape(s.shape, order="F")
    nxt = np.stack([roll(lab, a, 1).flatten(order="F") for a in range(3)], axis=1)
    rng = Random(SEED ^ 0x37F74E6BA51CE837)
    parent = np.arange(V)
    size = np.ones(V, dtype=int)

    def root(i):
        while i != parent[i]:
            i = parent[i]
        return i

    for i, r in enumerate(nxt):
        for j in r:
            if f[i] == f[j] and rng() / 2**64 < 1 - math.exp(-2 * K):
                a, b = root(i), root(j)
                if a != b:
                    if size[a] < size[b]:
                        a, b = b, a
                    parent[b] = a
                    size[a] += size[b]
    C = np.array([root(i) for i in range(V)]).reshape(s.shape, order="F")
    if labels:
        return C

    # Each FK sign appears with even multiplicity.
    def even(i, j, k, l):
        return ((i == j) & (k == l)) | ((i == k) & (j == l)) | ((i == l) & (j == k))

    q = t = A = M = 0.0
    for a in range(3):
        B = roll(C, a, n)
        b, c = (a + 1) % 3, (a + 2) % 3
        q += np.mean(C == B)
        t += np.mean(C == roll(C, a, 2 * n))
        for i, u in ((b, 1), (c, -1)):
            for di in (-1, 1):
                for j, v in ((b, 1), (c, -1)):
                    for dj in (-1, 1):
                        A += u * v * np.mean(even(C, roll(C, i, di), B, roll(B, j, dj))) / 4
        for i, u in ((a, 1), (b, -0.5), (c, -0.5)):
            for di in (-1, 1):
                M += u * np.mean(even(C, roll(C, i, di), B, roll(C, a, -n))) / 2
    return np.array([q, t, A, M]) / 3


def probes(s, n):
    E, Q, _ = star(s)
    out = np.zeros(5)
    for a, b in product(range(3), repeat=2):
        if a == b:
            continue
        c = 3 - a - b
        j = E[a] - E[b]
        out[0] += np.mean(j * roll(j, a, n)) / 6
        for k, r in enumerate(((2 * n + 1) // 3, n)):
            for d in (-r, r):
                pair = roll(roll(Q, a, n) * roll(Q, a, -n), b, d)
                out[1 + k * 2] += np.mean((E[a] - E[c]) * pair) / 12
                out[2 + k * 2] += np.mean((E[b] - E[c]) * pair) / 12
    return np.r_[four(s, n, "star"), out]


def radius2(s, cut=None):
    h = neighbors(s)
    Z = np.zeros_like(s)
    mag = np.zeros_like(s)
    E = np.zeros((3, *s.shape))
    p = [(a, i) for a in range(3) for i in (1, -1)]
    old = np.stack([roll(s, a, i) for a, i in p])
    leaf = [roll(h, a, 2 * i) - old[k] for k, (a, i) in enumerate(p)]
    edge = {
        (i, j): roll(roll(h, a, u), b, v) - old[i] - old[j]
        for i, (a, u) in enumerate(p)
        for j, (b, v) in enumerate(p)
        if i < j and a != b
    }
    for conf in product((-1, 1), repeat=6):
        wt = np.ones_like(s)
        for k, (a, d) in enumerate(p):
            if cut == a:
                wt *= np.exp(K * conf[k] * roll(s, a, 2 * d))
            else:
                wt *= np.cosh(K * (leaf[k] + conf[k]))
        for (i, j), v in edge.items():
            wt *= np.cosh(K * (v + conf[i] + conf[j]))
        Z += wt * np.cosh(K * sum(conf))
        w = wt * np.sinh(K * sum(conf))
        mag += w
        for a in range(3):
            E[a] += w * (conf[2 * a] + conf[2 * a + 1]) / 2
    return E / Z, mag / Z


def test_ball():
    L = 24
    g = State(L)
    g.step()
    s = g.s
    E, V = radius2(s)
    F = [radius2(s, a)[0] for a in range(3)]
    _, S, T = star(s)
    for row in run("distance", [L, 6, 1, 1, 0, 2, SEED, 0, 1]):
        n = int(row["n"])
        q = t = A = M = 0
        for a in range(3):
            b, c = (a + 1) % 3, (a + 2) % 3
            p = F[a][b] - F[a][c]
            j = E[b] - E[c]
            left = p if n <= 5 else j
            right = p if n == 4 else j
            A += np.mean(left * sym(right, a, n))
            spin = S if n <= 5 else V
            pair = {4: T, 5: S, 6: V}[n]
            q += np.mean(spin * roll(spin, a, n))
            t += np.mean(V * roll(V, a, 2 * n))
            M += np.mean((E[a] - (E[b] + E[c]) / 2) * roll(pair, a, n) * roll(pair, a, -n))
        compare(row, ["q", "t", "A", "M"], np.array([q, t, A, M]) / 3)


def test_slab():
    L = 32
    g = State(L)
    g.step()
    b = 8
    offset = g.rng.index(b)
    inner = 3
    z = (np.indices(g.s.shape)[2] - offset) % L
    pos = z % b
    fixed = pos == 0
    E = np.zeros((3, *g.s.shape))
    S = np.zeros_like(g.s)
    for _ in range(inner):
        g.bath(fixed)
        e, _, t = star(g.s)
        E += e / inner
        S += np.where(fixed, g.s, t) / inner
    J = E[0] - E[1]
    B = E[2] - (E[0] + E[1]) / 2
    args = [L, 8, 1, 1, 0, 2, SEED, inner, b, 1, 3]
    for row, base in zip(run("project", args), run("slab", args), strict=True):
        n = int(row["n"])

        def apart(a, c):
            i = roll(z, 2, a)
            j = roll(z, 2, c)
            return (i // b != j // b) | (i % b == 0) | (j % b == 0)

        def far(n, d):
            v = roll(pos, 2, n)
            return (v >= d) & (b - v >= d)

        d = min(3, n // 2)
        ok = apart(0, n)
        aa = ok & far(0, d) & far(n, d)
        mm = ok & apart(0, -n) & apart(-n, n) & far(0, 2)
        P = roll(S, 2, n) * roll(S, 2, -n)
        q = np.mean((S * roll(S, 2, n))[ok])
        t = np.mean(P[mm])
        A = np.mean((J * roll(J, 2, n))[aa])
        M = np.mean((B * P)[mm])
        H = sum(np.mean(((E[2] - E[a]) * roll(E[2] - E[a], 2, n))[aa]) / 2 for a in (0, 1))
        vals = [q, t, A, M, H]
        for r in ((2 * n + 1) // 3, n):
            x = y = 0
            for a in (0, 1):
                W = sym(P, a, r)
                x += np.mean(((E[2] - E[1 - a]) * W)[mm]) / 2
                y += np.mean(((E[a] - E[1 - a]) * W)[mm]) / 2
            vals.extend((x, y))
        compare(row, ["q", "t", "A", "M", "parallel", "T1", "N1", "T2", "N2"], vals)
        compare(base, ["q", "t", "A", "M"], vals[:4])


def test_kernel():
    for kernel in ("metropolis", "bath", "hybrid", "wolff", "sw"):
        L = 24
        g = State(L)
        orig = g.s.copy()
        if kernel == "metropolis":
            for _ in range(L**3):
                i = np.unravel_index(g.rng.index(L**3), g.s.shape, order="F")
                h = 0
                for a in range(3):
                    for d in (-1, 1):
                        j = list(i)
                        j[a] = (j[a] + d) % L
                        h += g.s[tuple(j)]
                h *= g.s[i]
                if h <= 0 or g.rng() / 2**64 < math.exp(-2 * K * h):
                    g.s[i] *= -1
        if kernel in ("bath", "hybrid"):
            g.bath()
        if kernel in ("wolff", "hybrid"):
            for _ in range(L if kernel == "wolff" else L // 8):
                g.cluster()
        if kernel == "sw":
            ids = fk(orig, 4, labels=True)
            signs = np.zeros(L**3)
            for j in np.unique(ids):
                signs[j] = 1 if g.rng() >> 63 else -1
            g.s = signs[ids]
        for r in run("sampler", [kernel, L, 1, 1, 0, SEED]):
            n = int(r["n"])
            m = r["method"]
            val = fk(orig, n) if m == "fk" else four(g.s, n, "pilot" if m == "star" else m)
            compare(r, ["q", "t", "A", "M"], val)
            compare(
                r,
                ["energy", "m2", "m4"],
                [np.mean(g.s * neighbors(g.s)) / 6, g.s.mean() ** 2, g.s.mean() ** 4],
            )


def test_main():
    g = State(16)
    g.step()
    s = g.s
    args = [16, 4, 1, 1, 0, 2, SEED]
    for row in run("pilot", args):
        n = int(row["n"])
        compare(row, ["q", "t", "A", "M"], four(s, n, "direct"))
        compare(row, ["qstar", "tstar", "Astar", "Mstar"], four(s, n, "pilot"))
    for row in run("benchmark", args):
        m = row["method"]
        kind = "pilot" if m == "star" else m
        compare(row, ["q", "t", "A", "M"], fk(s, 4) if m == "fk" else four(s, 4, kind))
    g = State(24)
    g.step()
    for row in run("probe", [24, 6, 1, 1, 0, 2, SEED]):
        compare(
            row,
            ["q", "t", "A", "M", "parallel", "T1", "N1", "T2", "N2"],
            probes(g.s, int(row["n"])),
        )
    g = State(32)
    g.step()
    for r in run("normalization", [32, 1, 1, 0, 2, SEED]):
        compare(r, ["q", "t", "A", "M"], four(g.s, int(r["n"]), "star"))
    test_kernel()
    test_ball()
    test_slab()
    x = np.array([0.08, 0.04, 0.00005, 0.001])
    jac = np.array(
        [(charge(x + u) - charge(x - u)) / (2 * h) for u, h in zip(np.diag(x * 1e-5), x * 1e-5)]
    )
    np.testing.assert_allclose(jac, gradient(x), rtol=2e-8)
    print(
        f"{len(ERR)} independent checks passed for direct, center, neighbor, FK, star, ball, slab and displaced observables. Max absolute error {max(ERR):.3g}."
    )
    print("Common-gradient ratio derivative agrees with numerical differentiation.")


if __name__ == "__main__":
    test_main()
