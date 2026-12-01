"""Run the fixed pilot and summarize by independent pairs of Markov chains."""
import argparse
import csv
import io
import math
import os
import statistics
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from itertools import groupby
from pathlib import Path

UNIT = Path(__file__).resolve().parents[1]
OUTPUT = UNIT / "output"
FIELDS = (
    "raw_link", "mix_link", "raw_parallel", "mix_parallel", "raw_marginal",
    "mix_marginal", "raw_tie", "mix_tie", "raw_m2", "raw_m4", "mix_m2", "mix_m4",
)
CENTER = ("center_raw_link", "center_mix_link", "center_raw_parallel", "center_mix_parallel")
SETTINGS = [
    ("ising", 14, 2), ("ising", 14, 3), ("ising", 20, 2),
    ("gaussian", 14, 2), ("iid", 14, 2),
]
CHAINS = 12
T975 = 2.200985  # t quantile with 11 degrees of freedom


def simulate(binary, spec):
    setting, pair, stage = spec
    model, m, s = SETTINGS[setting]
    seed_base = {"warmup": 7200019, "pilot": 29040031, "projection": 51100027}[stage]
    seed = seed_base + 100003 * setting + 673 * pair
    cold = pair % 2
    warm, records, skip, placements = (1800, 384, 12, 8) if model == "ising" else (0, 160, 1, 8)
    if stage in ("pilot","projection"):
        warm, records = (16000, 512) if model == "ising" else (0, 512)
    args = [model, m, s, seed, cold, warm, records, skip, placements]
    fields = FIELDS
    if stage == "projection":
        args.append("center")
        fields += CENTER
    data = subprocess.check_output(["nice", "-n", "15", str(binary), *map(str, args)], text=True)
    rows = list(csv.DictReader(io.StringIO(data)))
    if len(rows) != records:
        raise ValueError("incomplete chain")
    outputs = []
    for quarter in range(4):
        part = rows[quarter * records // 4:(quarter + 1) * records // 4]
        outputs.append(dict(
            model=model, m=m, s=s, pair=pair, seed=seed, cold=cold, quarter=quarter,
            records=len(part), placements=placements,
            **{key: statistics.fmean(float(row[key]) for row in part) for key in fields},
        ))
    return outputs


def write_table(path, rows):
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False, newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    os.replace(f.name, path)


def average(group):
    return {key: statistics.fmean(row[key] for row in group) for key in (*FIELDS,*CENTER) if key in group[0]}


def statistics_of(values):
    out = {key: values[key] for key in FIELDS[:8]}
    out["delta_link"] = out["raw_link"] - out["mix_link"]
    out["delta_parallel"] = out["raw_parallel"] - out["mix_parallel"]
    out["delta_geometry"] = out["delta_link"] - out["delta_parallel"]
    for law in ("raw", "mix"):
        out[law+"_binder"] = 3-values[law+"_m4"]/values[law+"_m2"]**2
    out["binder_half_error"] = out["mix_binder"] - out["raw_binder"]/2
    if CENTER[0] in values:
        for key in CENTER:
            out[key] = values[key]
        for event in ("link","parallel"):
            delta = values["center_raw_"+event] - values["center_mix_"+event]
            out["center_delta_"+event] = delta
            out["center_change_"+event] = delta - out["delta_"+event]
        out["center_delta_geometry"] = out["center_delta_link"] - out["center_delta_parallel"]
    return out


def summarize(rows):
    estimates = []
    for (model, m, s), group in groupby(rows, lambda r: (r["model"], r["m"], r["s"])):
        quarters = list(group)
        pairs = [average(list(parts)) for _, parts in groupby(quarters, lambda r:r["pair"])]
        if len(pairs) != CHAINS:
            raise ValueError("expected twelve independent pairs")
        full = statistics_of(average(pairs))
        loo = [statistics_of(average(pairs[:i]+pairs[i+1:])) for i in range(CHAINS)]
        for key, value in full.items():
            vals = [r[key] for r in loo]
            se = statistics.stdev(vals) * (CHAINS-1) / math.sqrt(CHAINS)
            estimates.append(dict(model=model, m=m, s=s, observable=key, estimate=value,
                                  se=se, low=value-T975*se, high=value+T975*se))
    return estimates


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", default=2, type=int)
    parser.add_argument("--summarize-only", action="store_true")
    parser.add_argument("--stage", choices=["warmup", "pilot", "projection"], default="pilot")
    args = parser.parse_args()
    table = OUTPUT / {"pilot":"pilot.csv", "warmup":"warmup-check.csv", "projection":"projection.csv"}[args.stage]
    if args.summarize_only:
        with table.open() as f:
            rows = [{**row, **{key:float(row[key]) for key in (*FIELDS,*CENTER) if key in row}} for row in csv.DictReader(f)]
    else:
        rows = []
        with tempfile.TemporaryDirectory() as tmp:
            binary = Path(tmp)/"link-probe"
            subprocess.run(["c++", "-std=c++17", "-O3", str(UNIT/"work/link-probe.cpp"),
                            "-o", str(binary)], check=True)
            setting_ids = [0,2,3] if args.stage=="projection" else list(range(len(SETTINGS)))
            specs = [(i,p,args.stage) for i in setting_ids for p in range(CHAINS)]
            with ThreadPoolExecutor(max_workers=args.jobs) as pool:
                for n, group in enumerate(pool.map(lambda spec: simulate(binary,spec), specs), 1):
                    rows.extend(group)
                    if n % CHAINS == 0:
                        print("Finished", SETTINGS[setting_ids[n//CHAINS-1]], flush=True)
        write_table(table, rows)
    summary = {"pilot":"estimate.csv", "warmup":"warmup-estimate.csv", "projection":"projection-estimate.csv"}[args.stage]
    write_table(OUTPUT/summary, summarize(rows))
