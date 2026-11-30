"""Run the finite-box experiment or summarize its saved block means (stdlib only)."""

import argparse
import csv
import math
import os
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from statistics import mean


HERE = Path(__file__).resolve().parent
DEFAULT_OUTPUT = HERE.parent / "output" / "parity-diagnostic.csv"
FIELDS = (1.0, 2.0, 4.0)
CASES = ((6,6,FIELDS), (8,8,FIELDS), (10,10,FIELDS), (12,12,(2.,)), (8,12,(2.,)))
CHAINS = 8
BURN = 384
BLOCKS = 12
BLOCK_SIZE = 192
COLUMNS = "phase,R,H,chain,seed,h,block,sweeps,k,second_sum,mean1,mean2,second12,endpoint12,two,multi,raw,extra_capacity".split(",")


def simulate(binary, phase, scale, half, chain, labels, amplitudes, stage):
    seed = 2026113000 + 1000000 * (half-scale) + 1000 * scale + 100 * stage + chain
    args = [
        binary, "field" if phase == "field" else "zero", scale, half, seed, BURN,
        8 if phase == "cal" else BLOCKS, BLOCK_SIZE, *amplitudes,
    ]
    output = subprocess.run(list(map(str, args)), check=True, capture_output=True, text=True)
    rows = []
    for index, values in enumerate(csv.reader(output.stdout.splitlines())):
        rows.append(dict(zip(COLUMNS, [phase, scale, half, chain, seed, labels[index % len(labels)], *values], strict=True)))
    return rows


def run_experiment(raw, jobs):
    if jobs < 1:
        raise ValueError("jobs must be positive")
    with tempfile.TemporaryDirectory(prefix="ising-parity-") as tmp:
        binary = Path(tmp) / "sample"
        subprocess.run([os.environ.get("CXX", "c++"), "-std=c++20", "-O3",
                        str(HERE / "parity-diagnostic.cpp"), "-o", str(binary)], check=True)
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            pending = [pool.submit(simulate, binary, "cal", R, H, c, [0], [0], 0)
                       for R,H,_ in CASES for c in range(CHAINS)]
            calibration = [row for future in pending for row in future.result()]
            pending = []
            for R,H,fields in CASES:
                variance = mean(float(row["second_sum"]) for row in calibration if row["R"] == R and row["H"] == H)
                amplitudes = [h / math.sqrt(variance) for h in fields]
                print(f"R={R}, H={H} independent calibration variance={variance:.8f}", flush=True)
                group = []
                for c in range(CHAINS):
                    group.append(pool.submit(simulate, binary, "zero", R, H, c, fields, amplitudes, 1))
                    for h, k in zip(fields, amplitudes, strict=True):
                        group.append(pool.submit(simulate, binary, "field", R, H, c, [h], [k], 2 + FIELDS.index(h)))
                pending.append((R, H, group))
            rows = calibration.copy()
            for R, H, group in pending:
                rows.extend(row for future in group for row in future.result())
                print(f"production completed for R={R}, H={H}", flush=True)
            raw.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile("w", dir=raw.parent, newline="", delete=False) as target:
                writer = csv.DictWriter(target, fieldnames=COLUMNS, lineterminator="\n")
                writer.writeheader()
                writer.writerows(rows)
                temporary_name = target.name
            os.chmod(temporary_name, 0o644)
            os.replace(temporary_name, raw)


def estimates(pairs):
    zero = [z for z, _ in pairs]
    physical = [a for _, a in pairs]
    n = len(pairs)
    k = physical[0]["k"]
    cross0 = mean(row["second12"] for row in zero)
    product = (sum(row["mean1"] for row in physical) * sum(row["mean2"] for row in physical)
               - sum(row["mean1"] * row["mean2"] for row in physical)) / (n * (n - 1))
    cov = (mean(row["second12"] for row in physical) - product) / cross0
    p12 = mean(row["two"] + row["multi"] for row in physical) / (k**2 * cross0)
    fk_capacity = mean(row["two"] + row["extra_capacity"] for row in physical) / (k**2 * cross0)
    ceiling = mean(row["endpoint12"] for row in zero) / cross0
    return {
        "h_eff": k * math.sqrt(mean(row["second_sum"] for row in zero)),
        "c12": cross0,
        "ceiling": ceiling,
        "p12": p12,
        "fk_capacity": fk_capacity,
        "fk_capacity-p12": fk_capacity - p12,
        "cov": cov,
        "ceiling-p12": ceiling - p12,
        "p12-cov": p12 - cov,
        "native_share": (1 - p12) / (1 - cov),
        "raw-p12": mean(row["raw"] for row in physical) / (k**2 * cross0) - p12,
    }


def summarize(raw):
    with raw.open(newline="") as source:
        rows = [dict(phase=row["phase"], **{key: float(value) for key, value in row.items() if key != "phase"})
                for row in csv.DictReader(source)]
    print("R,H,h,observable,estimate,chain_jackknife_se,half_chain_se")
    for R,H,fields in CASES:
        for h in fields:
            def groups(split):
                grouped = {}
                for row in rows:
                    if row["R"] != R or row["H"] != H or row["h"] != h or row["phase"] == "cal":
                        continue
                    half = int(row["block"] >= BLOCKS // 2) if split else 0
                    grouped.setdefault((row["phase"], int(row["chain"]), half), []).append(row)
                def avg(phase, chain, half):
                    part = grouped[phase, chain, half]
                    if len(part) != BLOCKS // (1 + split):
                        raise ValueError("incomplete chain blocks")
                    return {key: mean(row[key] for row in part) for key in COLUMNS[8:]}
                return [(avg("zero", c, b), avg("field", c, b)) for c in range(CHAINS) for b in range(1 + split)]
            whole = groups(False)
            point = estimates(whole)
            def uncertainty(group):
                deleted = [estimates(group[:i] + group[i + 1:]) for i in range(len(group))]
                def error(key):
                    values = [entry[key] for entry in deleted]
                    center = mean(values)
                    return math.sqrt((len(values)-1) / len(values) * sum((v-center)**2 for v in values))
                return {key: error(key) for key in point}
            se, half_se = uncertainty(whole), uncertainty(groups(True))
            for key, value in point.items():
                print(f"{R},{H},{h:g},{key},{value:.9g},{se[key]:.6g},{half_se[key]:.6g}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["run", "summary"])
    parser.add_argument("--raw", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--jobs", type=int, default=4)
    options = parser.parse_args()
    if options.action == "run":
        run_experiment(options.raw, options.jobs)
    summarize(options.raw)
