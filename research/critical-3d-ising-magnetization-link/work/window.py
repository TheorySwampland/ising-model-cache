"""Sample common windows and summarize ratios of event counts by independent chain pair."""
import argparse
import csv
import gzip
import io
import math
import os
import statistics
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import groupby
from pathlib import Path

sys.dont_write_bytecode = True
from pilot import CHAINS, OUTPUT, T975, UNIT, write_table

SETTINGS = [("ising", 14, 2), ("ising", 14, 3), ("ising", 20, 2), ("gaussian", 14, 2)]
RECORDS = 512
PLACEMENTS = 4


def sample(binary, spec, stage):
    setting, pair = spec
    model, m, s = SETTINGS[setting]
    seed = (109100039 if stage == "tunnel" else 83200017) + 100003 * setting + 673 * pair
    warm, skip = (16000, 12) if model == "ising" else (0, 1)
    args = [model, m, s, seed, pair % 2, warm, RECORDS, skip, PLACEMENTS]
    if stage == "tunnel":
        args.append("tunnels")
    data = subprocess.check_output(["nice", "-n", "15", str(binary), *map(str,args)], text=True)
    rows = list(csv.DictReader(io.StringIO(data)))
    if stage == "tunnel":
        for law in ("raw","mix"):
            if sum(int(r["trials"]) for r in rows if r["law"]==law) != 2*RECORDS*PLACEMENTS:
                raise ValueError("incomplete histogram")
        return [dict(model=model,m=m,s=s,pair=pair,seed=seed,**r) for r in rows]
    if [int(r["quarter"]) for r in rows] != list(range(4)):
        raise ValueError("incomplete sample")
    return [dict(model=model, m=m, s=s, pair=pair, seed=seed, cold=pair%2,
                 records=RECORDS//4, placements=PLACEMENTS, **row) for row in rows]


def ratio(n, d):
    return n/d if d else math.nan


def estimates(counts):
    out = {}
    for law in ("raw","mix"):
        c = Counter({key.removeprefix(law+"_"):v for key,v in counts.items() if key.startswith(law+"_")})
        n, h, j = c["trials"], c["both"], c["link"]
        if not (0 <= j <= h <= n and sum(c[f"h{i}"] for i in range(3)) == h
                and sum(c[f"j{i}"] for i in range(3)) == j
                and 0 <= c["rank_two"] <= j and j+c["rank_two"] <= c["rank_sum"]):
            raise ValueError("inconsistent window counts")
        metrics = dict(h=h/n, j=j/n, q=ratio(j,h), rank=ratio(c["rank_sum"],h),
                       rank_two=ratio(c["rank_two"],h), tie=c["zeros"]/(n*729))
        for i in range(3):
            metrics[f"q{i}"] = ratio(c[f"j{i}"], c[f"h{i}"])
            metrics[f"w{i}"] = ratio(c[f"h{i}"],h)
        out.update({f"{law}_{k}":v for k,v in metrics.items()})
    for metric in ("h","j","q","rank","rank_two","q0","q1","q2"):
        out["delta_"+metric] = out["raw_"+metric]-out["mix_"+metric]
    out["delta_q_common"] = sum((out[f"raw_w{i}"]+out[f"mix_w{i}"])*out[f"delta_q{i}"]/2
                                for i in range(3))
    out["j_from_h"] = (out["raw_q"]+out["mix_q"])*out["delta_h"]/2
    out["j_from_q"] = (out["raw_h"]+out["mix_h"])*out["delta_q"]/2
    if not math.isclose(out["j_from_h"]+out["j_from_q"],out["delta_j"],abs_tol=1e-14):
        raise ValueError("joint probability decomposition")
    return out


def intervals(model,m,s,full,leave_one):
    results = []
    for key, value in full.items():
        sample = [entry[key] for entry in leave_one]
        se = statistics.stdev(sample)*(CHAINS-1)/math.sqrt(CHAINS) if all(map(math.isfinite,sample)) else math.nan
        def shown(x):
            return x if math.isfinite(x) else ""
        results.append(dict(model=model,m=m,s=s,observable=key,estimate=shown(value),se=shown(se),
                            low=shown(value-T975*se),high=shown(value+T975*se)))
    return results


def summarize(rows):
    results = []
    for (model,m,s), group in groupby(rows,lambda r:(r["model"],r["m"],r["s"])):
        pairs = []
        for _, records in groupby(group,lambda r:r["pair"]):
            counts = Counter()
            for r in records:
                for k,v in r.items():
                    if k.startswith(("raw_","mix_")):
                        counts[k] += int(v)
                if int(r["raw_trials"]) != int(r["mix_trials"]) or int(r["raw_trials"]) != 2*int(r["records"])*int(r["placements"]):
                    raise ValueError("incorrect number of windows")
            pairs.append(counts)
        if len(pairs) != CHAINS:
            raise ValueError("incomplete group")
        total = sum(pairs, Counter())
        full = estimates(total)
        leave_one = [estimates(total-c) for c in pairs]
        results.extend(intervals(model,m,s,full,leave_one))
    return results


def tunnel_estimates(counts):
    out = {}
    tables = {}
    for law in ("raw","mix"):
        cells = {(a,b):(n,counts[(law,a,b,"j")]) for (tag,a,b,which),n in counts.items()
                 if tag == law and which == "n" and n}
        total = sum(n for n,_ in cells.values())
        h = total-cells.get((-1,-1),(0,0))[0]
        t = sum(n for (a,b),(n,_) in cells.items() if a > 0)
        j = sum(links for n,links in cells.values())
        for (a,b),(n,links) in cells.items():
            if not 0 <= links <= n or (a <= 0 and links):
                raise ValueError("inconsistent tunnel bin")
        one,jone = cells.get((1,1),(0,0))
        small = sum(max(a,0)*n for (a,b),(n,_) in cells.items())
        large = sum(max(b,0)*n for (a,b),(n,_) in cells.items())
        stats = dict(h=h/total, q=j/h, t_given_h=t/h, q_given_t=j/t, q_11=ratio(jone,one),
                     weight_11=one/t, min_t=small/total, min_t_given_h=small/h, max_t_given_h=large/h)
        out.update({law+"_"+k:v for k,v in stats.items()})
        tables[law] = {key:(n/t,links/n) for key,(n,links) in cells.items() if key[0] > 0}
    raw, mix = tables["raw"], tables["mix"]
    weighted = {"raw":0.0,"mix":0.0}
    overlap = mass = 0
    for key in sorted(raw.keys() & mix.keys()):
        p,q = raw[key]
        pp,qq = mix[key]
        weight = 2*p*pp/(p+pp)
        weighted["raw"] += weight*q
        weighted["mix"] += weight*qq
        mass += weight
        overlap += min(p,pp)
    out["overlap"] = overlap
    for law in ("raw","mix"):
        out[law+"_matched"] = ratio(weighted[law],mass)
    for k in ("q","t_given_h","q_given_t","q_11","matched","min_t","min_t_given_h","max_t_given_h"):
        out["delta_"+k] = out["raw_"+k]-out["mix_"+k]
    return out


def summarize_tunnels(rows):
    results = []
    for (model,m,s), group in groupby(rows,lambda r:(r["model"],r["m"],r["s"])):
        pairs = []
        for _, hist in groupby(group,lambda r:r["pair"]):
            part = Counter()
            for row in hist:
                k = (row["law"],int(row["tmin"]),int(row["tmax"]))
                part[(*k,"n")] += int(row["trials"])
                part[(*k,"j")] += int(row["link"])
            pairs.append(part)
        if len(pairs) != CHAINS:
            raise ValueError("incomplete tunnel group")
        full = sum(pairs,Counter())
        results.extend(intervals(model,m,s,tunnel_estimates(full),[tunnel_estimates(full-p) for p in pairs]))
    return results


def save_histogram(path,rows):
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
        with gzip.GzipFile(filename="",fileobj=f,mode="wb",mtime=0) as compressed:
            with io.TextIOWrapper(compressed,encoding="utf-8",newline="") as stream:
                writer = csv.DictWriter(stream,fieldnames=rows[0].keys(),lineterminator="\n")
                writer.writeheader()
                writer.writerows(rows)
    os.replace(f.name,path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=2)
    parser.add_argument("--summarize-only", action="store_true")
    parser.add_argument("--stage", choices=("window","tunnel"), default="window")
    args = parser.parse_args()
    tunnels = args.stage == "tunnel"
    table = OUTPUT/("tunnel.csv.gz" if tunnels else "window.csv")
    if args.summarize_only:
        with (gzip.open(table,"rt") if tunnels else table.open()) as stream:
            rows = list(csv.DictReader(stream))
    else:
        with tempfile.TemporaryDirectory() as tmp:
            binary = Path(tmp)/"window-probe"
            subprocess.run(["c++","-std=c++17","-O3",str(UNIT/"work/window-probe.cpp"),"-o",str(binary)],check=True)
            specs = [(i,p) for i in range(len(SETTINGS)) for p in range(CHAINS)]
            rows = []
            with ThreadPoolExecutor(max_workers=args.jobs) as pool:
                for n, quarter in enumerate(pool.map(lambda spec:sample(binary,spec,args.stage),specs),1):
                    rows.extend(quarter)
                    if n%CHAINS == 0:
                        print("Finished", SETTINGS[n//CHAINS-1], flush=True)
        (save_histogram if tunnels else write_table)(table,rows)
    write_table(OUTPUT/(args.stage+"-estimate.csv"), (summarize_tunnels if tunnels else summarize)(rows))
