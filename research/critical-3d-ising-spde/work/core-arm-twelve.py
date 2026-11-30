"""Merge and analyze the fixed-size, four-process L=12 random-field experiment."""

import argparse
from collections import Counter
import csv
import math
from pathlib import Path
import runpy
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"
BINOMIAL = runpy.run_path(str(HERE / "annular-probe.py"))
UPPER, LOWER, CDF = (BINOMIAL[name] for name in ("upper", "lower", "binomial_cdf"))
N, SHARDS, CELLS, Q = 640, 4, 16, 1 / 129
EARLY_ID_COUNT = 478
WIDE, NOMINAL_BOUND, NOMINAL = 16, 17, 18
ALL, MESH = (1 << 19) - 1, (1 << CELLS) - 1
AGES = (72, 288, 1152)
COLS = ("sample", "diagnostic", "last_stage", "censored", "passes", "early_contact", "early_two",
        "last_contact", "last_two", "attempts_minus_1152", "attempts_plus_1152")


def endpoints(j):
    return (21642 + 1298 * j / CELLS) / 100000


def load(path):
    with path.open(newline="") as fp:
        reader = csv.DictReader(fp)
        if tuple(reader.fieldnames or ()) != COLS:
            raise ValueError(f"unexpected raw schema in {path}")
        return [{k: int(row[k]) for k in COLS} for row in reader]


def check(rows):
    if [r["sample"] for r in rows] != list(range(N)):
        raise ValueError("the frozen sample indices must appear once each in order")
    for r in rows:
        index, last, censored = r["sample"], r["last_stage"], r["censored"]
        if r["diagnostic"] != int((index//SHARDS) % 8 == 0) or censored not in (0, 1):
            raise ValueError("incorrect flags")
        if last not in (-1, 0, 1, 2):
            raise ValueError("invalid terminal prefix")
        e, d, h, t = (r[k] for k in ("early_contact", "early_two", "last_contact", "last_two"))
        if not all(0 <= mask <= ALL for mask in (e, d, h, t)) or (d & ~e) or (t & ~h):
            raise ValueError("invalid contact or double-arm mask")
        if last < 0:
            if not censored or (e, d, h, t) != (0, 0, ALL, ALL) or r["passes"]:
                raise ValueError("uncomputed trial was not conservatively charged")
            continue
        if (h & ~e) or (t & ~d) or (last == 0 and (e, d) != (h, t)):
            raise ValueError("backward age inclusion failed")
        if min(r["attempts_minus_1152"], r["attempts_plus_1152"]) <= 0:
            raise ValueError("invalid physical clock total")
        for mask in (e, d, h, t):
            if (mask & MESH) and not ((mask >> WIDE) & 1):
                raise ValueError("unrefined interval did not contain every child graph")
            if (mask >> NOMINAL) & 1 and not ((mask >> NOMINAL_BOUND) & 1):
                raise ValueError("nominal graph exceeded its guarded envelope")
            if (mask >> NOMINAL_BOUND) & 1 and not ((mask >> 6) & 1):
                raise ValueError("nominal graph exceeded its fixed covering temperature cell")
        if not censored and last < 2 and ((t & MESH) != 0 or r["diagnostic"]):
            raise ValueError("early decision did not settle all terminal mesh doubles")
        if r["passes"] != (2 if last == 2 and r["diagnostic"] else last + 1):
            raise ValueError("inconsistent history count")


def merge(shard_paths, out):
    if len(shard_paths) != SHARDS or out.exists():
        raise ValueError("use four ordered process files and a new merged destination")
    rows = []
    for j, p in enumerate(shard_paths):
        shard = load(p)
        if [r["sample"] for r in shard] != list(range(j, N, SHARDS)):
            raise ValueError(f"incomplete or incorrect index set for shard {j}")
        rows.extend(shard)
    rows.sort(key=lambda r: r["sample"])
    check(rows)
    with out.open("x", newline="") as dest:
        writer = csv.DictWriter(dest, COLS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def three(rows, prefix, lane):
    counts = [0, 0, 0]
    for row in rows:
        contact, double = row[f"{prefix}_contact"], row[f"{prefix}_two"]
        counts[((contact >> lane) & 1) + ((double >> lane) & 1)] += 1
    return counts


def fmt(x):
    return f"{x:.12g}" if isinstance(x, float) else x


def save(path, header, rows):
    with path.open("w", newline="") as dest:
        writer = csv.writer(dest, lineterminator="\n")
        writer.writerow(header)
        writer.writerows([[fmt(x) for x in r] for r in rows])


def schedule(rows):
    return [(r["sample"], half) for r in rows for half in (1, 0)
            if (r["last_two"] >> (8*half)) & 255]


def refined(rows, log):
    todo = schedule(rows)
    fine_masks = [
        sum(3 << (2*j) for j in range(CELLS) if (r["last_two"] >> j) & 1)
        for r in rows
    ]
    completed = 0
    with log.open(newline="") as fp:
        reader = csv.DictReader(fp)
        if reader.fieldnames != ["sample", "half", "completed", "last_stage", "fine_double"]:
            raise ValueError("unexpected 32-cell replay schema")
        for j, r in enumerate(reader):
            i, half, ok, stage, child = (int(r[key]) for key in reader.fieldnames)
            if j >= len(todo) or (i, half) != todo[j] or ok not in (0, 1):
                raise ValueError("replays must follow the assigned order")
            if not ok:
                if j != completed:
                    raise ValueError("more than one partial replay")
                continue
            if j != completed or not (0 <= child < 1 << CELLS) or stage not in (0, 1, 2):
                raise ValueError("invalid complete replay")
            shift = half*CELLS
            allowed = (fine_masks[i] >> shift) & MESH
            if child & ~allowed or (stage != 2 and child):
                raise ValueError("refinement exceeded a parent or ended early with an unresolved positive")
            fine_masks[i] = (fine_masks[i] & ~(MESH << shift)) | (child << shift)
            completed += 1
    return fine_masks, completed, len(todo)


def threshold_belt(masks, cells):
    """A fixed two-look rejection region, evaluated only after completing the archive."""
    early = [sum((mask >> j) & 1 for mask in masks[:EARLY_ID_COUNT]) for j in range(cells)]
    final = [sum((mask >> j) & 1 for mask in masks) for j in range(cells)]
    passed = [a == 0 or b <= 1 for a, b in zip(early, final)]
    prefix = next((j for j, result in enumerate(passed) if not result), cells)
    def probability(p):
        return CDF(1,N,p)+(1-p)**EARLY_ID_COUNT*(1-CDF(1,N-EARLY_ID_COUNT,p))
    lo,hi = 0.005,0.010
    for _ in range(55):
        mid = (lo+hi)/2
        if probability(mid)>.05:
            lo=mid
        else:
            hi=mid
    print("prefix478_or_full640", "cells",cells,"early_counts",early,
          "full_interval_pass",int(all(passed)),"passed_low_prefix_cells",prefix,
          "null_probability",probability(Q),"upper_if_passed",hi,
          "fixed_478_pointwise_upper",UPPER(max(early),EARLY_ID_COUNT,.05))


def analyze(raw, folder, replay=None):
    rows = load(raw)
    check(rows)
    first = [r for r in rows if r["last_stage"] >= 0]
    diagnostics = [r for r in rows if r["diagnostic"] and r["last_stage"] == 2]
    labels = [f"cell_{j+1:02d}" for j in range(CELLS)] + ["coarse", "nominal_guarded", "nominal"]
    class_rows = []
    for i, label in enumerate(labels):
        lo, hi = (endpoints(i), endpoints(i+1)) if i < CELLS else (
            (endpoints(0), endpoints(CELLS)) if i == WIDE else (0.221654626, 0.221654626))
        early = three(first, "early", i)
        terminal = three(diagnostics, "last", i)
        upper_hits = sum((r["last_two"] >> i) & 1 for r in rows)
        cpu_charges = sum((r["last_two"] >> i) & 1 for r in rows if r["censored"])
        # For the coarse lane early stopping can also retain a positive bound.
        upper_contact = sum((r["last_contact"] >> i) & 1 for r in rows)
        class_rows.append([label, lo, hi, len(first), *early, len(diagnostics), *terminal,
                           N, upper_contact, upper_hits, cpu_charges, UPPER(upper_hits, N, .05)])
    save(folder/"core-arm-twelve.classification.csv",
         ["temperature", "beta_low", "beta_high", "early_n", "age72_none", "age72_one", "age72_two",
          "terminal_audit_n", "audit_age1152_none", "audit_age1152_one", "audit_age1152_two",
          "planned_n", "all_terminal_contact_upper_hits", "all_terminal_double_upper_hits", "double_charges_on_cpu_censored",
          "double_upper95_pointwise"], class_rows)

    cell_hits = [sum((r["last_two"] >> j) & 1 for r in rows) for j in range(CELLS)]
    k = max(cell_hits)
    kk = sum((r["last_two"] >> NOMINAL_BOUND) & 1 for r in rows)
    union = sum(bool(r["last_two"] & MESH) for r in rows)
    coarse = sum((r["last_two"] >> WIDE) & 1 for r in rows)
    summary = []
    for which, count in (("uniform_critical_bracket", k), ("guarded_nominal", kk),
                         ("union_all_mesh_cells", union), ("coarse_last_age_bound", coarse)):
        upper = UPPER(count, N, .05)
        rate = -math.log(129*upper)/(3*25) if upper < Q else ""
        summary.append([which, N, count, upper, UPPER(count, N, .025),
                        129*upper, CDF(count, N, Q), int(upper < Q), rate])
    save(folder/"core-arm-twelve.summary.csv",
         ["test", "planned_n", "upper_double_hits", "upper95_pointwise", "upper975_pointwise",
          "129_times_upper95", "threshold_binomial_p", "passes_single_95", "fixed_field_distance_rate"], summary)
    certified_prefix = 0
    for j in range(1, CELLS+1):
        if UPPER(max(cell_hits[:j]), N, .05) >= Q:
            break
        certified_prefix = j
    print("terminal_mesh_upper_counts", cell_hits, "worst", [j+1 for j in range(CELLS) if cell_hits[j]==k])
    threshold_belt([r["last_two"] & MESH for r in rows],CELLS)
    threshold_belt([(r["last_two"] >> NOMINAL_BOUND)&1 for r in rows],1)
    print("preassigned_low_temperature_prefix_cells", certified_prefix,
          "upper_beta", endpoints(certified_prefix) if certified_prefix else "none")
    for r in summary:
        print(*map(fmt, r), sep=",")
    print("last_stage_counts", dict(sorted(Counter(r["last_stage"] for r in rows).items())),
          "independent_full_diagnostics", len(diagnostics), "cpu_censored", sum(r["censored"] for r in rows))
    print("age72_nominal_and_coarse", three(first, "early", NOMINAL), three(first, "early", WIDE))
    print("age1152_diagnostic_nominal_and_coarse",
          three(diagnostics, "last", NOMINAL), three(diagnostics, "last", WIDE))
    clocks = [r for r in rows if r["attempts_minus_1152"] and r["attempts_plus_1152"]]
    if clocks:
        print("presampled_full_clock_mean_minus_plus",len(clocks),
              *(sum(r[f"attempts_{arm}_1152"] for r in clocks)/len(clocks) for arm in ("minus","plus")))
    if replay is not None:
        masks, completed, total = refined(rows, replay)
        child = [sum((mask >> j) & 1 for mask in masks) for j in range(2*CELLS)]
        half_step = (endpoints(1)-endpoints(0))/2
        fine_rows = []
        prefix = 0
        for j, hits in enumerate(child):
            kmax = max(child[:j+1])
            cp = UPPER(kmax, N, .05)
            if cp < Q:
                prefix = j+1
            fine_rows.append([j+1, endpoints(0)+j*half_step, endpoints(0)+(j+1)*half_step,
                              N, hits, UPPER(hits,N,.05), kmax, cp, int(cp<Q)])
        save(folder/"core-arm-twelve.refined.csv",
             ["cell","beta_low","beta_high","n","charged_double_hits","upper95_pointwise",
              "prefix_max_hits","upper95_prefix","prefix_threshold_pass"],fine_rows)
        k=max(child);u=UPPER(k,N,.05)
        print("32_cells",child,"replayed_halves",completed,"potential_halves",total)
        print("32_uniform",k,u,UPPER(k,N,.025),129*u,CDF(k,N,Q),"32_prefix_cells",prefix,
              "upper_beta",endpoints(0)+prefix*half_step if prefix else "none")
        threshold_belt(masks,2*CELLS)


def cavity_reference():
    integrator = runpy.run_path(str(HERE/"cavity-screen.py"))
    dx, grid = integrator["gaussian_grid"](131072)
    eps = integrator["epsilon_value"]("sqrt(1/18)")
    normal = integrator["half_normal_prefactor"]()
    for beta in ("0.221654626", "0.22574", "0.22940"):
        k, _ = integrator["bounds"](integrator["point"](beta), eps, normal, dx, grid)
        for mu in ("4.7387","4.73195"):
            result = integrator["multiply"](integrator["point"](mu), k)
            print("cavity_reference",beta,mu,*integrator["show"](result),sep=",")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    command = parser.add_subparsers(dest="action", required=True)
    combine = command.add_parser("merge")
    combine.add_argument("raw", type=Path)
    combine.add_argument("shards", type=Path, nargs=SHARDS)
    simulate = command.add_parser("simulate")
    simulate.add_argument("exe", type=Path)
    simulate.add_argument("raw", type=Path)
    retry = command.add_parser("refine")
    retry.add_argument("exe", type=Path)
    retry.add_argument("raw", type=Path)
    retry.add_argument("log", type=Path)
    retry.add_argument("cpu_seconds", type=float)
    report = command.add_parser("analyze")
    report.add_argument("--raw", type=Path, default=OUT/"core-arm-twelve.csv")
    report.add_argument("--out", type=Path, default=OUT)
    report.add_argument("--replay", type=Path)
    command.add_parser("cavity")
    args = parser.parse_args()
    if args.action == "merge":
        merge(args.shards, args.raw)
    elif args.action == "simulate":
        if args.raw.exists():
            parser.error("choose a new raw output path")
        with tempfile.TemporaryDirectory() as tmp:
            shards = [Path(tmp)/f"shard{j}.csv" for j in range(SHARDS)]
            procs = [subprocess.Popen([str(args.exe.resolve()), "run", str(N), str(j), str(p)])
                     for j,p in enumerate(shards)]
            codes = [proc.wait() for proc in procs]
            if any(codes):
                raise RuntimeError(f"process failures {codes}")
            merge(shards, args.raw)
    elif args.action == "refine":
        rows=load(args.raw)
        check(rows)
        with tempfile.TemporaryDirectory() as tmp:
            order = Path(tmp)/"order.txt"
            order.write_text("".join(f"{i} {h} {(rows[i]['last_two'] >> (8*h)) & 255}\n"
                                     for i,h in schedule(rows)))
            subprocess.run([str(args.exe.resolve()), "refine", str(order), str(args.log),
                            str(args.cpu_seconds)], check=True)
    elif args.action == "cavity":
        cavity_reference()
    else:
        analyze(args.raw, args.out, args.replay)
