# /// script
# dependencies = ["numpy", "scipy", "python-flint"]
# ///
"""Distributed-root resistance and regionwise flow certificates from Ising root moments."""

import argparse
import csv
import gzip
import math
import os
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from pathlib import Path

for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[name] = "1"

import numpy as np
from flint import arb, ctx
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve


OUT = Path(__file__).resolve().parents[1] / "output"
REGIONS = ("A", "B", "direct", "interface", "bridge")
ctx.prec = 192


def ball(q):
    return arb(q.numerator) / q.denominator


def square(x):
    return x * x


def scalar(x):
    if not x.is_finite():
        raise ArithmeticError("non-finite interval midpoint")
    return format(float(x), ".16g")


def lower(x):
    if not x.is_finite():
        raise ArithmeticError("non-finite lower endpoint")
    return max(0.0, math.nextafter(float(x.lower()), -math.inf))


def upper(x):
    if not x.is_finite():
        raise ArithmeticError("non-finite upper endpoint")
    return max(0.0, math.nextafter(float(x.upper()), math.inf))


def interval(row, name, x):
    row[name + "_lo"] = lower(x)
    row[name + "_hi"] = upper(x)


class Union:
    def __init__(self, n):
        self.p = list(range(n))

    def root(self, u):
        while self.p[u] != u:
            self.p[u] = self.p[self.p[u]]
            u = self.p[u]
        return u

    def join(self, u, v):
        u, v = self.root(u), self.root(v)
        if u == v:
            return False
        self.p[v] = u
        return True

    def labels(self):
        codes = {}
        return [codes.setdefault(self.root(i), len(codes)) for i in range(len(self.p))]


@dataclass
class Edge:
    i: int
    j: int
    weight: arb
    region: str = ""
    power: int = 0


def tree_coordinates(n, edges):
    groups = Union(n)
    tree = [[] for _ in range(n)]
    for ei in sorted(range(len(edges)), key=lambda k: float(edges[k].weight), reverse=True):
        e = edges[ei]
        if groups.join(e.i, e.j):
            tree[e.i].append((e.j, ei))
            tree[e.j].append((e.i, ei))
    order, parent, incoming, depth = [], [-1] * n, [-1] * n, [0] * n
    for root in range(n):
        if parent[root] >= 0:
            continue
        parent[root] = root
        stack = [root]
        while stack:
            i = stack.pop()
            order.append(i)
            for j, ei in tree[i]:
                if parent[j] < 0:
                    parent[j], incoming[j], depth[j] = i, ei, depth[i] + 1
                    stack.append(j)
    return groups.labels(), order, parent, incoming, depth


def solve(n, edges, nominal, demand, varying=False):
    """Enclose the minimum unit-flow energy. The floating solve only supplies a trial potential."""
    labels, order, parent, incoming, depth = tree_coordinates(n, edges)
    totals = defaultdict(Fraction)
    active_groups = set()
    for i, q in enumerate(nominal):
        totals[labels[i]] += q
        if q:
            active_groups.add(labels[i])
    if any(totals.values()) or (varying and len(active_groups) > 1):
        return "disconnected", None, None, None
    if not any(nominal):
        return "zero_demand", arb(0), arb(0), None
    children = [i for i in order if incoming[i] >= 0]
    index = {i: k for k, i in enumerate(children)}
    scales = {i: math.sqrt(float(edges[incoming[i]].weight)) for i in children}
    rows, cols, values = [], [], []
    for k, e in enumerate(edges):
        i, j = e.i, e.j
        scale = math.sqrt(float(e.weight))
        while i != j:
            if depth[i] >= depth[j]:
                rows.append(k)
                cols.append(index[i])
                values.append(scale / scales[i])
                i = parent[i]
            else:
                rows.append(k)
                cols.append(index[j])
                values.append(-scale / scales[j])
                j = parent[j]
    incidence = coo_matrix((values, (rows, cols)), shape=(len(edges), len(children))).tocsr()
    sub = list(nominal)
    for i in reversed(children):
        sub[parent[i]] += sub[i]
    rhs = np.array([float(sub[i]) / scales[i] for i in children])
    y = spsolve((incidence.T @ incidence).tocsc(), rhs)
    phi = [arb(0) for _ in range(n)]
    for i in children:
        phi[i] = phi[parent[i]] + arb(repr(float(y[index[i]] / scales[i])))
    residual = list(demand)
    dual = 2 * sum((d * u for d, u in zip(demand, phi)), arb(0))
    currents = []
    for e in edges:
        drop = phi[e.i] - phi[e.j]
        f = e.weight * drop
        dual -= f * drop
        currents.append(f)
        residual[e.i] -= f
        residual[e.j] += f
    tree_cost = arb(0)
    for i in reversed(children):
        k = incoming[i]
        correction = residual[i]
        residual[parent[i]] += correction
        tree_cost += square(correction) / edges[k].weight
        currents[k] += correction if edges[k].i == i else -correction
    # Both expressions enclose the same upper certificate. The direct feasible
    # energy can be tighter than combining the interval-valued dual and gap.
    feasible = sum((square(f) / e.weight for f, e in zip(currents, edges)), arb(0))
    hi = min((dual + tree_cost).upper(), feasible.upper())
    return "connected", dual.lower(), hi, currents


def region(a_i, b_i, a_j, b_j):
    if a_i and a_j:
        return "A"
    if b_i and b_j:
        return "B"
    if (a_i or b_i) and (a_j or b_j):
        return "direct"
    if a_i or b_i or a_j or b_j:
        return "interface"
    return "bridge"


class Physical:
    def __init__(self, rows, error, source=None):
        rows = sorted(rows, key=lambda t: tuple(int(t[k]) for k in ("z", "y", "x")))
        self.header = rows[0]
        self.xyz = [tuple(int(t[k]) for k in ("x", "y", "z")) for t in rows]
        self.n = len(rows)
        self.shape = tuple(int(self.header[k]) for k in ("Lx", "Ly", "Lz"))
        if len(set(self.xyz)) != self.n or math.prod(self.shape) != self.n:
            raise ValueError(f"incomplete physical lattice in {self.header['case']}")
        def coefficient(k):
            return [arb(t[k]) for t in rows]
        def moment(k):
            return [arb(a, abs(a) * error) for a in coefficient(k)]
        self.w, self.H = coefficient("w"), coefficient("H")
        if source is not None:
            self.w = source
        self.independent = arb(self.header.get("beta", "1")) == 0
        self.g = list(self.w) if self.independent else moment("g")
        self.V = sum((w * g for w, g in zip(self.w, self.g)), arb(0))
        if self.independent:
            self.c = [1 - square(w) / self.V for w in self.w]
        else:
            self.c = [hi / (2 * self.V * gi) - arb(1) / 2 if gi > 0 else arb(0)
                      for hi, gi in zip(moment("h"), self.g)]
        self.a = [Fraction(t["A"]) for t in rows]
        self.b = [Fraction(t["B"]) for t in rows]
        self.nominal, self.demand = [], []
        if not any(self.a) or not any(self.b):
            return
        column = "w" if self.independent else "g"
        ga = [a * Fraction(t[column]) for a, t in zip(self.a, rows)]
        gb = [b * Fraction(t[column]) for b, t in zip(self.b, rows)]
        za, zb = sum(ga), sum(gb)
        if not za or not zb:
            return
        self.nominal = [a / za - b / zb for a, b in zip(ga, gb)]
        if error == 0 or self.independent:
            self.demand = [ball(d) for d in self.nominal]
        else:
            wa = [ball(a) * gi for a, gi in zip(self.a, self.g)]
            wb = [ball(b) * gi for b, gi in zip(self.b, self.g)]
            za, zb = sum(wa), sum(wb)
            self.demand = [a / za - b / zb for a, b in zip(wa, wb)]
        self.delta = sum((d * c for d, c in zip(self.demand, self.c)), arb(0))
        self.varying = error != 0 and not self.independent
        lookup = {c: i for i, c in enumerate(self.xyz)}
        reflection = [lookup[x, y, self.shape[2] - 1 - z] for x, y, z in self.xyz]
        self.symmetric = all(self.a[i] == self.b[j] and rows[i]["w"] == rows[j]["w"]
                             for i, j in enumerate(reflection))

    def edges(self, limit=False):
        active = [w > 0 or (limit and h > 0) for w, h in zip(self.w, self.H)]
        count = sum(active)
        scale = square(arb(self.header["R"])) * count
        coeff, degrees = [], []
        for i, on in enumerate(active):
            base = self.w[i] if self.w[i] > 0 else self.H[i]
            gi = base if self.independent else self.g[i]
            if on and (not self.c[i] > 0 or not gi > 0):
                raise ValueError(f"positive source needs positive lower bounds on c and g in {self.header['case']}")
            coeff.append(base * gi / (self.V * self.c[i]) if on else arb(0))
            degrees.append(int(self.w[i] == 0) * (2 if self.independent else 1))
        indices = {site: i for i, site in enumerate(self.xyz)}
        edges = []
        for i, xyz in enumerate(self.xyz):
            if not active[i]:
                continue
            for k in range(3):
                p = list(xyz)
                p[k] += 1
                if p[k] == self.shape[k] and self.header["bc"] == "tube" and k < 2:
                    if self.shape[k] < 3:
                        raise ValueError("transverse tube periods must be at least three")
                    p[k] = 0
                j = indices.get(tuple(p))
                if j is not None and active[j]:
                    tag = region(self.a[i], self.b[i], self.a[j], self.b[j])
                    edges.append(Edge(i, j, scale * coeff[i] * coeff[j], tag, degrees[i] + degrees[j]))
        return count, edges

    def cut_lower(self, edges):
        weight = [arb(0) for _ in range(self.shape[2] - 1)]
        demand = [arb(0) for _ in range(self.shape[2])]
        for i, xyz in enumerate(self.xyz):
            demand[xyz[2]] += self.demand[i]
        for e in edges:
            a, b = self.xyz[e.i][2], self.xyz[e.j][2]
            if a != b:
                weight[min(a, b)] += e.weight
        result, through = arb(0), arb(0)
        for w, b in zip(weight, demand):
            through += b
            if w > 0:
                result += square(through) / w
        return result.lower()


def quotient(network, edges):
    stronger = Union(network.n)
    for power in sorted(set(e.power for e in edges)):
        labels = stronger.labels()
        n = max(labels) + 1
        nominal, demand = [Fraction(0)] * n, [arb(0) for _ in range(n)]
        for i, group in enumerate(labels):
            nominal[group] += network.nominal[i]
            demand[group] += network.demand[i]
        active = [Edge(labels[e.i], labels[e.j], e.weight)
                  for e in edges if e.power == power and labels[e.i] != labels[e.j]]
        status, lo, hi, _ = solve(n, active, nominal, demand, network.varying)
        if status == "connected":
            return power, status, lo, hi
        for e in edges:
            if e.power == power:
                stronger.join(e.i, e.j)
    return None, "disconnected", None, None


def report(network, limit=False):
    row = {k: network.header[k] for k in ("case", "beta", "bc", "R", "K", "epsilon", "ratio", "Lx", "Ly", "Lz")}
    row["kind"] = "epsilon_limit" if limit else "observed"
    count, edges = network.edges(limit)
    row.update(N=count, edges=len(edges), delta_c=scalar(network.delta),
               mirror_forces_zero=int(network.symmetric))
    interval(row, "abs_delta", abs(network.delta))
    actual = {s: arb(0) for s in REGIONS}
    for e in edges:
        actual[e.region] += e.weight * square(network.c[e.i] - network.c[e.j])
    for s in REGIONS:
        row["energy_" + s] = scalar(actual[s])
    if not limit:
        interval(row, "energy", sum(actual.values(), arb(0)))
        status, lo, hi, currents = solve(network.n, edges, network.nominal, network.demand, network.varying)
    else:
        power, status, lo, hi = quotient(network, edges)
        row["exponent"] = power
        currents = None
    row["status"] = status
    if status == "disconnected":
        row.update(resistance_lo="inf", resistance_hi="inf", forced_lo=0, forced_hi=0)
        return row
    if status == "zero_demand":
        row.update(resistance_lo=0, resistance_hi=0, forced_lo=0, forced_hi=0)
        return row
    if not limit:
        cut = network.cut_lower(edges)
        lo = max(lo, cut)
        row["axial_resistance_lo"] = lower(cut)
    row["resistance_lo"], row["resistance_hi"] = lower(lo), upper(hi)
    if lo > hi or not hi > 0:
        raise ArithmeticError("inconsistent resistance certificate")
    row["forced_lo"] = lower(square(network.delta) / hi)
    row["forced_hi"] = upper(square(network.delta) / lo) if lo > 0 else "inf"
    if currents is None:
        return row
    drops, costs = ({s: arb(0) for s in REGIONS} for _ in range(2))
    for e, f in zip(edges, currents):
        drops[e.region] += f * (network.c[e.i] - network.c[e.j])
        costs[e.region] += square(f) / e.weight
    if not (sum(drops.values(), arb(0)) - network.delta).contains(0):
        raise ArithmeticError("the certified current failed the window drop identity")
    for s in REGIONS:
        row["drop_" + s], row["flow_cost_" + s] = scalar(drops[s]), scalar(costs[s])
    for tag, ss in (("bridge", ("bridge",)), ("bridge_interface", ("bridge", "interface")),
                    ("windows", ("A", "B", "direct"))):
        cost = sum((costs[s] for s in ss), arb(0))
        drop = sum((drops[s] for s in ss), arb(0))
        row["local_" + tag + "_lo"] = lower(square(drop) / cost) if cost > 0 else 0
    return row


def benchmark_radius(records):
    """Certify all printed roots of the 12-site rational plate by integer enumeration."""
    rows = sorted(records, key=lambda t: tuple(int(t[k]) for k in ("z", "y", "x")))
    sites = [tuple(int(t[k]) for k in ("x", "y", "z")) for t in rows]
    if len(sites) != 12 or rows[0]["bc"] != "free" or rows[0]["shape"] != "planes":
        raise ValueError("expected a 2x2x3 free plate")
    weights = [Fraction(t["w"]) for t in rows]
    for t, w in zip(rows, weights):
        source = (Fraction(t["H"]) if "-uniform-" in t["case"] else
                  Fraction(t["A"]) + Fraction(t["ratio"]) * Fraction(t["B"]) + Fraction(t["epsilon"]) * Fraction(t["H"]))
        if w != source:
            raise ArithmeticError("benchmark source has a rounding discrepancy")
    scale = math.lcm(*(w.denominator for w in weights))
    weights = [int(w * scale) for w in weights]
    edges = [(i, j) for i, a in enumerate(sites) for j, b in enumerate(sites[:i])
             if sum(abs(u - v) for u, v in zip(a, b)) == 1]
    n = len(sites)
    hist = defaultdict(lambda: [0] * (1 + 2 * n))
    for signs in product((-1, 1), repeat=n):
        energy = sum(signs[i] * signs[j] for i, j in edges)
        m = sum(s * w for s, w in zip(signs, weights))
        h = hist[energy]
        h[0] += 1
        for i, s in enumerate(signs):
            h[1+i] += s * m
            h[1+n+i] += s * m**3
    beta = arb(rows[0]["beta"])
    totals = [arb(0) for _ in range(1 + 2 * n)]
    for energy, coefficients in hist.items():
        mass = (beta * energy).exp()
        totals = [v + mass * c for v, c in zip(totals, coefficients)]
    rho = arb(0)
    for i, t in enumerate(rows):
        for start, power, key in ((1, 1, "g"), (1 + n, 3, "h")):
            exact = totals[start+i] / (totals[0] * scale**power)
            printed = arb(t[key])
            rho = max(rho, (abs(exact - printed) / abs(printed)).upper())
    return rho


def exact_bridge(case):
    return Fraction(case.rsplit("-e", 1)[1].replace("d", "/"))


def smooth_benchmark(records):
    """Four-spin-slice ball transfer for the physical smooth 2x2x8 principal source."""
    rows = sorted(records, key=lambda t: tuple(int(t[k]) for k in ("z", "y", "x")))
    if len(rows) != 32 or (rows[0]["Lx"], rows[0]["Ly"], rows[0]["Lz"]) != ("2", "2", "8"):
        raise ValueError("expected the 2x2x8 smooth principal geometry")
    # The three coordinates of every nonzero bump have |t|=1/2. Its exact
    # weight is exp(-1), common to every site in each window, hence cancels
    # from p_A and p_B. The retained temperature and bridge powers are exact.
    p = (-arb(1)).exp()
    ratio, eps = arb(rows[0]["ratio"]), ball(exact_bridge(rows[0]["case"]))
    w = [p * (int(Fraction(t["A"]) > 0) + ratio * int(Fraction(t["B"]) > 0)) + eps for t in rows]
    states = list(product((-1, 1), repeat=4))
    beta = arb(rows[0]["beta"])
    weights = {e: (beta * e).exp() for e in range(-4, 5)}
    local = [weights[a*b + c*d + a*c + b*d] for a, b, c, d in states]
    link = [[weights[sum(i*j for i, j in zip(s, t))] for t in states] for s in states]
    moments = [[arb(1), arb(0), arb(0), arb(0)] for _ in states]
    def cross(f):
        return [[sum((coeff*v[h] for coeff, v in zip(row, f)), arb(0))
                 for h in range(4)] for row in link]
    def insert(f, z):
        result = []
        for t, (s, (v0, v1, v2, v3)) in enumerate(zip(states, f)):
            m = sum(a*b for a, b in zip(s, w[4*z:4*z+4]))
            m2 = square(m)
            row = (v0, v1+m*v0, v2+2*m*v1+m2*v0, v3+3*m*v2+3*m2*v1+m2*m*v0)
            result.append([a * local[t] for a in row])
        return result
    forward = []
    for z in range(8):
        forward.append(insert(moments if z == 0 else cross(forward[-1]), z))
    back = moments
    rho = arb(0)
    for z in reversed(range(8)):
        front = forward[z]
        Z, m1, m3 = arb(0), [], []
        for a, b in zip(front, back):
            Z += a[0]*b[0]
            m1.append(a[0]*b[1] + a[1]*b[0])
            m3.append(a[0]*b[3] + 3*a[1]*b[2] + 3*a[2]*b[1] + a[3]*b[0])
        for k in range(4):
            for key, value in (("g", m1), ("h", m3)):
                true = sum((s[k]*v for s, v in zip(states, value)), arb(0)) / Z
                saved = arb(rows[4*z+k][key])
                rho = max(rho, (abs(true - saved) / abs(saved)).upper())
        if z:
            back = cross(insert(back, z))
    return rho, w


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=OUT / "ghost-noise-window-probe.roots.csv.gz")
    parser.add_argument("--output", type=Path, default=OUT / "ghost-noise-window-probe-flow.csv")
    parser.add_argument("--root-rel-error", default="0",
                        help="assumed deterministic relative error of each printed g and h; support and raw source are fixed")
    args = parser.parse_args()
    error = arb(args.root_rel_error)
    if error < 0:
        raise ValueError("negative moment radius")
    grouped = defaultdict(list)
    with gzip.open(args.input, "rt", newline="") as f:
        for record in csv.DictReader(f):
            grouped[record["case"]].append(record)
    result = []
    for records in grouped.values():
        if "-single-" in records[0]["case"]:
            continue
        net = Physical(records, error)
        if not net.nominal or not any(net.nominal):
            continue
        limits = [False]
        if arb(net.header["epsilon"]) == 0 and any(h > 0 and w == 0 for h, w in zip(net.H, net.w)):
            limits.append(True)
        certified = None
        method = ""
        if records[0].get("geo") == "check-2x2x3" and not net.independent:
            rho = benchmark_radius(records)
            certified = Physical(records, rho)
            method = "integer_enumeration"
        if (records[0].get("geo") == "similar-w2" and not net.independent
                and records[0]["ratio"] == "0.5" and exact_bridge(records[0]["case"]) in
                {0, Fraction(1, 1024), Fraction(1, 2**30)}):
            rho, weights = smooth_benchmark(records)
            certified = Physical(records, rho, weights)
            method = "smooth_ball_transfer"
        for limit in limits:
            row = report(net, limit)
            if certified is not None:
                true_row = report(certified, limit)
                row["physical_method"] = method
                row["verified_root_rel_bound"] = upper(rho)
                for key in ("resistance_lo", "resistance_hi", "forced_lo", "forced_hi"):
                    row["physical_" + key] = true_row[key]
                if net.symmetric:
                    row["physical_forced_lo"] = row["physical_forced_hi"] = 0
            result.append(row)
    if not result:
        raise ValueError("no sources with two distinct weighted windows in input")
    fields = list(dict.fromkeys(key for row in result for key in row))
    with args.output.open("w", newline="") as f:
        writer = csv.DictWriter(f, fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(result)
    print(f"{len(result)} cases/limits from {len(grouped)} source profiles -> {args.output}")


if __name__ == "__main__":
    main()
