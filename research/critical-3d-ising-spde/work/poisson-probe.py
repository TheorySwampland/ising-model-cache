"""Run or summarize the independent-component Poisson probe (Python standard library)."""

import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
from itertools import combinations, product
import math
import os
from pathlib import Path
from statistics import mean
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "output" / "poisson-probe.csv"
CALIBRATION = HERE.parent / "output" / "parity-diagnostic.csv"
BURN, BLOCKS, DRAWS, GROUPS = 384, 8, 256, 12
GEOMETRIES = ((6, 6), (8, 8))
COLUMNS = "R,H,group,seed,h,block,soups,k,variance,intensity,pressure_factor,second,fourth,number,pair_count,collision".split(",")


def calibrated_fields(R, H):
    with CALIBRATION.open() as source:
        saved = {(float(row["h"]), float(row["k"])) for row in csv.DictReader(source)
                 if row["phase"] == "zero" and int(row["R"]) == R and int(row["H"]) == H
                 and float(row["h"]) in (1, 2)}
    if len(saved) != 2 or {h for h, _ in saved} != {1., 2.}:
        raise ValueError(f"missing recorded fields for {(R,H)}")
    return [k for _, k in sorted(saved)]


def simulate(binary, R, H, k, group, burn=BURN, blocks=BLOCKS, draws=DRAWS):
    seed = 720261130000 + R*1000000 + group*1000
    args = [binary, R, H, seed, burn, blocks, draws, *k]
    run = subprocess.run(list(map(str, args)), capture_output=True, text=True, check=True)
    rows = []
    for i, row in enumerate(csv.reader(run.stdout.splitlines())):
        rows.append(dict(zip(COLUMNS, [R, H, group, seed, (1, 2)[i % 2], *row], strict=True)))
    if len(rows) != 2*blocks:
        raise ValueError("missing simulation block")
    return rows


def compile_probe(directory):
    exe = Path(directory) / "probe"
    subprocess.run([os.environ.get("CXX", "c++"), "-std=c++20", "-O3", str(HERE / "poisson-probe.cpp"),
                    "-o", str(exe)], check=True)
    return exe


def run_data(raw, jobs):
    with tempfile.TemporaryDirectory(prefix="ising-poisson-") as tmp, ThreadPoolExecutor(jobs) as pool:
        exe = compile_probe(tmp)
        batches = []
        for R, H in GEOMETRIES:
            k = calibrated_fields(R, H)
            print(f"R={R}, H={H}, saved bare fields {k}", flush=True)
            batches.append([pool.submit(simulate, exe, R, H, k, group) for group in range(GROUPS)])
        rows = []
        for (R, H), batch in zip(GEOMETRIES, batches, strict=True):
            for fut in batch:
                rows.extend(fut.result())
            print(f"R={R}, H={H} finished {GROUPS*BLOCKS*DRAWS} independent-replica soups", flush=True)
    with tempfile.NamedTemporaryFile("w", dir=raw.parent, newline="", delete=False) as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
        tmpname = f.name
    os.chmod(tmpname, 0o644)
    os.replace(tmpname, raw)


def estimates(groups):
    def avg(key):
        return mean(row[key] for row in groups)
    n = len(groups)
    sec = [v["second"] for v in groups]
    # Independent-group product avoids the positive bias from squaring a sample mean.
    sq = (sum(sec)**2 - sum(v*v for v in sec)) / (n*(n-1))
    I, L, p = avg("intensity"), avg("pressure_factor"), avg("collision")
    lower = -math.expm1(math.log(L)-I)
    return dict(h_eff=avg("k")*math.sqrt(avg("variance")), I=I, L=L, pressure=lower, collision=p,
                gap=p-lower, share=lower/p, multi_event_upper=(p-lower)/(1-lower),
                pairs=avg("pair_count"), fixed_pair=2*avg("pair_count")/I**2,
                fourth_upper=(3*sq-avg("fourth"))/16, number_minus_I=avg("number")-I)


def summarize(rows, split=False):
    by_group = defaultdict(list)
    for row in rows:
        half = int(row["block"]) >= BLOCKS // 2 if split else 0
        by_group[int(row["group"]), half].append(row)
    groups = [{key: mean(float(r[key]) for r in part) for key in COLUMNS[7:]} for part in by_group.values()]
    point = estimates(groups)
    jack = [estimates(groups[:i]+groups[i+1:]) for i in range(len(groups))]
    def error(key):
        vals = [v[key] for v in jack]
        return math.sqrt((len(vals)-1)/len(vals) * sum((v-mean(vals))**2 for v in vals))
    return {key: (value, error(key)) for key, value in point.items()}


def report(raw):
    with raw.open() as source:
        all_rows = list(csv.DictReader(source))
    print("R,H,h,observable,estimate,group_se,half_group_se")
    for R, H in GEOMETRIES:
        for h in (1, 2):
            rows = [r for r in all_rows if (int(r["R"]), int(r["H"]), int(r["h"])) == (R, H, h)]
            if len({(r["group"], r["block"]) for r in rows}) != GROUPS*BLOCKS or len(rows) != GROUPS*BLOCKS:
                raise ValueError("incomplete or repeated groups")
            whole, halves = summarize(rows), summarize(rows, split=True)
            for key, (point, se) in whole.items():
                print(f"{R},{H},{h},{key},{point:.9g},{se:.6g},{halves[key][1]:.6g}")


def exact_four(t, s):
    edges = list(combinations(range(4), 2))
    physical = defaultdict(float)
    native = defaultdict(float)
    vertices = {}
    even = 0.
    multi = 0.
    for mask in range(1 << len(edges)):
        components = []
        has_multi = False
        odd = 0
        weight = 1.
        for i, (a, b) in enumerate(edges):
            if mask & (1 << i):
                odd ^= (1 << a) | (1 << b)
                weight *= t[i]
        remaining = mask
        while remaining:
            component = remaining & -remaining
            vertex_mask = sum(1 << v for v in edges[component.bit_length()-1])
            previous = -1
            while previous != component:
                previous = component
                for i, (a, b) in enumerate(edges):
                    ends = (1 << a) | (1 << b)
                    if mask & (1 << i) and ends & vertex_mask:
                        vertex_mask |= ends
                        component |= 1 << i
            remaining &= ~component
            endpoints = (odd & vertex_mask).bit_count()
            has_multi |= endpoints >= 4
            if endpoints == 2:
                vertices[component] = vertex_mask
                components.append(component)
        field_weight = weight*math.prod(s[v] for v in range(4) if odd & (1 << v))
        physical[tuple(sorted(components))] += field_weight
        if has_multi:
            multi += field_weight
        if not odd:
            even += weight
        if odd.bit_count() == 2:
            native[components[0]] += field_weight

    partition = sum(physical.values())
    physical = {records: mass/partition for records, mass in physical.items()}
    native = {record: mass/even for record, mass in native.items()}
    intensity = sum(native.values())
    poisson = {}
    labels = sorted(native)

    def add_disjoint(start, occupied, particles, prob):
        poisson[particles] = prob
        for i in range(start, len(labels)):
            label = labels[i]
            if not occupied & vertices[label]:
                add_disjoint(i+1, occupied | vertices[label], (*particles, label), prob*native[label])

    add_disjoint(0, 0, (), math.exp(-intensity))
    collision = 1-sum(poisson.values())
    tv = (sum(abs(physical.get(key, 0)-poisson.get(key, 0)) for key in physical.keys() | poisson.keys())
          + collision)/2
    pairs = sum(a*b for i, a in native.items() for j, b in native.items() if vertices[i] & vertices[j])/2

    spins = list(product((1, -1), repeat=4))
    spin_w = [math.prod(1 + t[i]*sig[a]*sig[b] for i, (a, b) in enumerate(edges)) for sig in spins]

    def expectation(f):
        return sum(w*f(sig) for sig, w in zip(spins, spin_w, strict=True)) / sum(spin_w)

    def field(sig):
        return sum(x*y for x,y in zip(sig, s, strict=True))

    spin_L = expectation(lambda sig: math.prod(1+x*y for x,y in zip(sig, s, strict=True)))
    spin_I = (expectation(lambda sig: field(sig)**2) - sum(v*v for v in s))/2
    lower = -math.expm1(math.log(spin_L)-spin_I)
    upper = (3*expectation(lambda sig: field(sig)**2)**2 - expectation(lambda sig: field(sig)**4))/16
    assert max(abs(collision-tv), abs(spin_L-partition/even), abs(spin_I-intensity)) < 1e-12
    assert lower <= collision + 1e-12 and collision <= pairs + 1e-12 and pairs <= upper + 1e-12
    assert multi/partition <= (collision-lower)/(1-lower) + 1e-12
    return dict(I=intensity, L=spin_L, pressure=lower, collision=collision, tv=tv, pairs=pairs,
                fourth_upper=upper, multi=multi/partition)


def check(jobs):
    original = exact_four((.22,.13,.31,.19,.27,.16), (.55,.62,.38,.47))
    assert abs(original["collision"]-.081065212809) < 1e-12
    assert abs(original["pressure"]-.079519693419) < 1e-12
    assert abs(original["multi"]-.001466968315) < 1e-12
    print(f"Original four-vertex example: TV={original['tv']:.12f}, pressure={original['pressure']:.12f}")
    fields = (.85, 1.7)
    with tempfile.TemporaryDirectory(prefix="ising-poisson-check-") as tmp, ThreadPoolExecutor(jobs) as pool:
        binary = compile_probe(tmp)
        pending = [pool.submit(simulate, binary, 0, 0, fields, group, 64, BLOCKS, 512) for group in range(GROUPS)]
        rows = [r for fut in pending for r in fut.result()]
    print("k,observable,exact,MC,group_se")
    for h, k in enumerate(fields, 1):
        exact = exact_four([math.tanh(.221654626)]*6, [math.tanh(k*w) for w in (.65,.35,.4,.6)])
        mc = summarize([r for r in rows if r["h"] == h])
        for key in ("I", "L", "pressure", "collision", "pairs", "fourth_upper"):
            value, error = mc[key]
            print(f"{k},{key},{exact[key]:.10f},{value:.10f},{error:.6g}")
            if abs(value-exact[key]) > 6*error:
                raise ValueError("sampler disagrees with enumeration")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["run", "summary", "check"])
    parser.add_argument("--raw", type=Path, default=DATA)
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    if args.action == "check":
        check(args.jobs)
    else:
        if args.action == "run":
            run_data(args.raw, args.jobs)
        report(args.raw)
