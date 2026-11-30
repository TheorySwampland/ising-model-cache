"""Run the finite bilayer experiment, propagate calibration error, or check a square."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
from itertools import product
import math
import os
from pathlib import Path
from statistics import mean
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "bilayer-probe.csv"
GEOMETRIES = ((6, 6), (8, 8))
GAMMAS = (0., .85, 1., 1.15)
GROUPS, BURN, BLOCKS = 12, 512, 8
CAL_DRAWS, SAMPLE_DRAWS = 768, 384
CAL_COLUMNS = "R,H,chain,seed,sweeps,block,orbit,x,y,z,count,b,g".split(",")
COLUMNS = "R,H,gamma,chain,seed,sweeps,block,variant,r,r2,layer,cross,difference,overlap,tangent,fourth".split(",")


def compile_probe(tmp):
    exe = Path(tmp) / "probe"
    subprocess.run([os.environ.get("CXX","c++"), "-O3", "-std=c++20", str(HERE/"bilayer-probe.cpp"), "-o", str(exe)],
                   check=True)
    return exe


def simulate(exe, mode, R, H, gamma, chain, stage, weights=None, burn=BURN, blocks=BLOCKS, draws=SAMPLE_DRAWS):
    seed = 925261130000 + 1000000*R + 1000*stage + chain
    args = [exe, mode, R, H, seed, burn, blocks, draws, gamma]
    table = None if weights is None else (f"{len(weights)} {len(weights[0])}\n"
                                         + "\n".join(" ".join(map(str, variant)) for variant in weights))
    run = subprocess.run(list(map(str,args)), input=table, text=True, capture_output=True, check=True)
    output = list(csv.reader(run.stdout.splitlines()))
    if mode == "cal":
        return [dict(zip(CAL_COLUMNS,[R,H,chain,seed,draws,*row],strict=True)) for row in output]
    by_variant = defaultdict(list)
    base = []
    for row in output:
        variant = int(row[1])
        if variant == 0:
            base.append(dict(zip(COLUMNS,[R,H,gamma,chain,seed,draws,*row],strict=True)))
        else:
            by_variant[variant].append(list(map(float,row[2:])))
    for v, records in by_variant.items():
        if len(records) != blocks:
            raise ValueError("missing reweighting block")
        means = [mean(column) for column in zip(*records, strict=True)]
        base.append(dict(zip(COLUMNS,[R,H,gamma,chain,seed,blocks*draws,-1,v,*means],strict=True)))
    return base


def calibration(rows):
    grouped = defaultdict(list)
    metadata = {}
    for r in rows:
        j = int(r["orbit"])
        grouped[int(r["chain"]),j].append(float(r["g"]))
        metadata[j] = (int(r["count"]),float(r["b"]))
    n_chains = len({c for c,j in grouped})
    ids = range(len(metadata))
    chain_means = [[mean(grouped[c,j]) for j in ids] for c in range(n_chains)]
    weights, variances = [], []
    for removed in [None,*range(n_chains)]:
        g = [mean(v[j] for i,v in enumerate(chain_means) if i != removed) for j in ids]
        weights.append([metadata[j][1]/g[j] for j in ids])
        variances.append(sum(metadata[j][0]*metadata[j][1]*g[j] for j in ids))
    return weights, variances, metadata


def write_csv(path, columns, rows):
    with tempfile.NamedTemporaryFile("w", dir=path.parent, newline="", delete=False) as f:
        writer = csv.DictWriter(f,fieldnames=columns,lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
        name = f.name
    os.chmod(name,0o644)
    os.replace(name,path)


def run(raw, jobs):
    calibration_rows, production_rows = [], []
    with tempfile.TemporaryDirectory(prefix="ising-bilayer-") as tmp, ThreadPoolExecutor(jobs) as pool:
        exe = compile_probe(tmp)
        batches = {(R,H): [pool.submit(simulate,exe,"cal",R,H,0,c,0,None,BURN,BLOCKS,CAL_DRAWS)
                            for c in range(GROUPS)] for R,H in GEOMETRIES}
        pending = {}
        for R,H in GEOMETRIES:
            cal = [r for fut in batches[R,H] for r in fut.result()]
            weights, variances, metadata = calibration(cal)
            print(f"R={R}, H={H}, V={variances[0]:.8f}, orbit count={len(metadata)}",flush=True)
            calibration_rows.extend(cal)
            pending[R,H] = [pool.submit(simulate,exe,"sample",R,H,g,c,stage,weights)
                            for stage,g in enumerate(GAMMAS,1) for c in range(GROUPS)]
        for R,H in GEOMETRIES:
            production_rows.extend(r for fut in pending[R,H] for r in fut.result())
            print(f"R={R}, H={H}, {len(GAMMAS)} strengths complete",flush=True)
    write_csv(raw.with_suffix(".cal.csv"),CAL_COLUMNS,calibration_rows)
    write_csv(raw,COLUMNS,production_rows)


def groups_for(rows, split=False):
    parts = defaultdict(list)
    for r in rows:
        half = int(r["block"]) >= BLOCKS//2 if split else False
        parts[int(r["chain"]),half].append(r)
    return [{key: mean(float(r[key]) for r in group) for key in COLUMNS[8:]}
            for _, group in sorted(parts.items())]


def combined(groups, omitted=None):
    kept = [group for i,group in enumerate(groups) if i != omitted]
    return {key: mean(g[key] for g in kept) for key in COLUMNS[8:]}


def observables(raw, zero, V, gamma):
    layer = raw["layer"]/raw["r"]/V
    cross = raw["cross"]/raw["r"]/V
    overlap = raw["overlap"]/raw["r"]
    out = dict(layer=layer,cross=cross,corr=cross/layer,difference=raw["difference"]/raw["r"]/V,
               overlap=overlap,common=layer+cross,gain=layer-zero["layer"]/zero["r"]/V)
    if gamma:
        out["principal_share"] = cross/overlap
    else:
        out["tangent"] = raw["tangent"]/raw["r"]/V
        out["binder_gap"] = 3 - raw["fourth"]*raw["r"]/raw["layer"]**2
    return out


def jack(values):
    m = mean(values)
    return math.sqrt((len(values)-1)/len(values)*sum((v-m)**2 for v in values))


def read_csv(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def report_weights(raw):
    rows = read_csv(raw.with_suffix(".cal.csv"))
    print("R,H,x,y,z,count,b,F,F_se,w,w_se")
    for R,H in GEOMETRIES:
        part = [r for r in rows if (int(r["R"]),int(r["H"])) == (R,H)]
        w,V,meta = calibration(part)
        reps = {int(r["orbit"]): (r["x"],r["y"],r["z"]) for r in part}
        for j,(count,b) in meta.items():
            F = [b/weights[j]/math.sqrt(variance) for weights,variance in zip(w,V,strict=True)]
            wse = jack([v[j] for v in w[1:]])
            print(",".join(map(str,[R,H,*reps[j],count,b,F[0],jack(F[1:]),w[0][j],wse])))


def report(raw):
    all_cal = read_csv(raw.with_suffix(".cal.csv"))
    all_prod = read_csv(raw)
    print("R,H,gamma,observable,estimate,total_se,calibration_se,production_se,calibration_jackknife_bias")
    for R,H in GEOMETRIES:
        cal = [r for r in all_cal if (int(r["R"]),int(r["H"])) == (R,H)]
        prod = [r for r in all_prod if (int(r["R"]),int(r["H"])) == (R,H)]
        w,V,meta = calibration(cal)
        if len(cal) != GROUPS*BLOCKS*len(meta) or len(prod) != len(GAMMAS)*GROUPS*(BLOCKS+GROUPS):
            raise ValueError("missing calibration or production chain")
        def cal_values(i):
            return dict(V=V[i], w_max=max(w[i]), sum_w=sum(meta[j][0]*v for j,v in enumerate(w[i])),
                        F_min=min(meta[j][1]/v/math.sqrt(V[i]) for j,v in enumerate(w[i])))
        c0 = cal_values(0)
        for key,value in c0.items():
            se = jack([cal_values(v)[key] for v in range(1,GROUPS+1)])
            print(f"{R},{H},cal,{key},{value:.8g},{se:.5g},{se:.5g},0,0")
        rel = max(jack([w[v][j] for v in range(1,GROUPS+1)])/w[0][j] for j in meta)
        print(f"{R},{H},cal,max_weight_relative_se,{rel:.8g},0,0,0,0")
        by_variant = defaultdict(list)
        for r in prod:
            by_variant[float(r["gamma"]),int(r["variant"])].append(r)
        grouped = {key:groups_for(part) for key,part in by_variant.items()}
        halves = {g:groups_for(by_variant[g,0],True) for g in GAMMAS}
        for g in GAMMAS:
            def estimate(variant=0, omitted=None, half=False):
                a = halves[g] if half else grouped[g,variant]
                z = halves[0] if half else grouped[0,variant]
                return observables(combined(a,omitted),combined(z,omitted),V[variant],g)
            point = estimate()
            leave_cal = [estimate(v) for v in range(1,GROUPS+1)]
            leave_prod = [estimate(omitted=c) for c in range(GROUPS)]
            leave_halves = [estimate(omitted=c,half=True) for c in range(GROUPS*2)]
            eff = []
            for v in range(1,GROUPS+1):
                mean_row = combined(grouped[g,v])
                eff.append(mean_row["r"]**2/mean_row["r2"])
            print(f"{R},{H},{g},min_reweight_efficiency,{min(eff):.8g},0,0,0,0")
            for key,value in point.items():
                cvals = [d[key] for d in leave_cal]
                se_cal = jack(cvals)
                se_prod = max(jack([d[key] for d in leave_prod]),jack([d[key] for d in leave_halves]))
                bias = (GROUPS-1)*(mean(cvals)-value)
                print(f"{R},{H},{g},{key},{value:.8g},{math.hypot(se_cal,se_prod):.5g},"
                      f"{se_cal:.5g},{se_prod:.5g},{bias:.6g}")


def exact_square(gamma, vertical=None):
    states = list(product((-1,1),repeat=4))
    spin_weights = [math.exp(.221654626*sum(s[i]*s[(i+1)%4] for i in range(4))) for s in states]
    norm = sum(spin_weights)
    one = [(s,weight/norm,sum(s)/4) for s,weight in zip(states,spin_weights,strict=True)]
    V = sum(p*m*m for _,p,m in one)
    row = [sum(p*s[0]*s[j] for s,p,m in one) for j in range(4)]
    w = .25/V if vertical is None else vertical
    obs = defaultdict(float)
    Z = rank_one = 0
    for a,p,m in one:
        for b,q,n in one:
            O = w*sum(x*y for x,y in zip(a,b,strict=True))
            weight = p*q*math.exp(gamma*O)
            Z += weight
            rank_one += p*q*math.exp(gamma*m*n/V)
            obs["layer"] += weight*((m*m+n*n)/2)/V
            obs["cross"] += weight*m*n/V
            obs["difference"] += weight*(m-n)**2/V
            obs["overlap"] += weight*O
    obs = {k:v/Z for k,v in obs.items()}
    obs["corr"] = obs["cross"]/obs["layer"]
    obs["tangent"] = 4*w*V
    lambdas = [w*sum(row),w*(1-row[2]),w*(1-row[2]),w*(1-2*row[1]+row[2])]
    upper = math.prod(1-gamma**2*v*v for v in lambdas)**(-.5) if gamma*max(lambdas)<1 else math.inf
    return V,w,obs,(rank_one,Z,upper)


def check(jobs):
    V,w,exact,partition = exact_square(.7)
    reference = (1.2896486049,1.5438043168,1.7554070025)
    assert max(abs(x-y) for x,y in zip(partition,reference,strict=True)) < 1e-10
    assert abs(exact["overlap"]-1.1897086275)<1e-10
    print(f"Square exact V=(Gb)_i={V:.10f}, w={w:.10f}, pressure bounds and Z={partition}")
    with tempfile.TemporaryDirectory(prefix="ising-bilayer-check-") as tmp, ThreadPoolExecutor(jobs) as pool:
        exe = compile_probe(tmp)
        fs = [pool.submit(simulate,exe,"cal",0,0,0,c,0,None,64,BLOCKS,768) for c in range(GROUPS)]
        cal = [r for f in fs for r in f.result()]
        _,cal_v,_ = calibration(cal)
        cal_se = jack(cal_v[1:])
        print(f"Square FK calibrated V={cal_v[0]:.8g} ({cal_se:.3g})")
        assert abs(cal_v[0]-V) < 6*cal_se
        for gamma in (0., .7):
            fs = [pool.submit(simulate,exe,"sample",0,0,gamma,c,1+int(10*gamma),[[w],[.94*w]],64,BLOCKS,768)
                  for c in range(GROUPS)]
            rows = [r for f in fs for r in f.result()]
            for variant,vweight in enumerate((w,.94*w)):
                part = groups_for([r for r in rows if int(r["variant"])==variant])
                target = exact_square(gamma,vweight)[2]
                raw = combined(part)
                vals = observables(raw,raw,V,gamma)
                leave = [observables(combined(part,c),raw,V,gamma) for c in range(GROUPS)]
                for key in ("layer","cross","difference","overlap",("corr" if gamma else "tangent")):
                    se = jack([d[key] for d in leave])
                    print(f"{gamma:g},variant={variant},{key},exact={target[key]:.9g},MC={vals[key]:.9g},SE={se:.4g}")
                    if abs(target[key]-vals[key]) > 6*se+1e-12:
                        raise ValueError("square sampler disagrees with enumeration")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action",choices=["run","summary","weights","check"])
    parser.add_argument("--raw",type=Path,default=RAW)
    parser.add_argument("--jobs",type=int,default=4)
    args = parser.parse_args()
    if args.action == "check":
        check(args.jobs)
    elif args.action == "weights":
        report_weights(args.raw)
    else:
        if args.action == "run":
            run(args.raw,args.jobs)
        report(args.raw)
