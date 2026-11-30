"""Measure the third-order screening coefficient using independent zero-field FK replicas."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import csv
from itertools import product
import math
import os
from pathlib import Path
import runpy
from statistics import mean
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent
BILAYER = runpy.run_path(str(HERE/"bilayer-probe.py"))
RAW = HERE.parent/"output"/"screen-moment.csv"
GROUPS, REPLICAS, BURN, STEPS, QUADRATURE = 16, 3, 512, 2048, 512
GEOMETRIES = BILAYER["GEOMETRIES"]
COLUMNS = "R,H,group,seed,replicas,burn,sweeps,variant,bin,quadrature_draws,contribution".split(",")


def calibration(R,H):
    rows = [r for r in BILAYER["read_csv"](BILAYER["RAW"].with_suffix(".cal.csv"))
            if (int(r["R"]),int(r["H"])) == (R,H)]
    w,V,meta = BILAYER["calibration"](rows)
    xyz = {int(r["orbit"]): [int(r[k]) for k in ("x","y","z")] for r in rows}
    return w,V,meta,xyz


def table(data):
    w,V,meta,xyz = data
    lines = [f"{len(meta)} {len(V)}"," ".join(map(str,V))]
    for j in range(len(meta)):
        count,b = meta[j]
        lines.append(" ".join(map(str,[*xyz[j],count,b,*[v[j] for v in w]])))
    return "\n".join(lines)


def compile_probe(tmp):
    exe = Path(tmp)/"probe"
    subprocess.run([os.environ.get("CXX","c++"),"-O3","-std=c++20",str(HERE/"screen-moment.cpp"),"-o",str(exe)],
                   check=True)
    return exe


def simulate(binary,R,H,group,payload,burn=BURN,steps=STEPS,replicas=REPLICAS,budget=QUADRATURE):
    seed = 1360261130000 + 1000000*R + 1000*group
    args = ["nice","-n","10",binary,R,H,seed,burn,steps,replicas,budget]
    run = subprocess.run(list(map(str,args)),input=payload,text=True,capture_output=True,check=True)
    return [dict(zip(COLUMNS,[R,H,group,seed,replicas,burn,steps,*row],strict=True))
            for row in csv.reader(run.stdout.splitlines())]


def run(raw,jobs):
    rows = []
    with tempfile.TemporaryDirectory(prefix="ising-screen-") as tmp, ThreadPoolExecutor(jobs) as pool:
        binary = compile_probe(tmp)
        pending = {}
        for R,H in GEOMETRIES:
            payload = table(calibration(R,H))
            pending[R,H] = [pool.submit(simulate,binary,R,H,c,payload) for c in range(GROUPS)]
        for R,H in GEOMETRIES:
            rows.extend(r for f in pending[R,H] for r in f.result())
            print(f"R={R}, H={H}, {GROUPS} independent production groups finished",flush=True)
    BILAYER["write_csv"](raw,COLUMNS,rows)


def quantify(raw_bins,w,V,meta,R):
    S = sum(n*b*b for n,b in meta.values())/V
    J = sum(n*b*b*w[j] for j,(n,b) in meta.items())/V
    repeated = S-2*J/3
    r1 = raw_bins[0]+raw_bins[1]
    r2 = raw_bins[2]+raw_bins[3]
    r3 = raw_bins[4]+raw_bins[5]
    total = repeated+r1+r2+r3
    mixed = raw_bins[6]+raw_bins[1]+raw_bins[3]+raw_bins[5]
    far = r3 + (r2 if R//4 < 2 else 0)
    out = dict(total=total,all_equal=J/3,exactly_two=S-J,repeated=repeated,repeated_mixed=raw_bins[6],
               distinct=r1+r2+r3,min1=r1,min2=r2,min_ge3=r3,far_quarter=far,
               all_one_lobe=total-mixed,mixed=mixed,repeated_share=repeated/total,
               far_quarter_share=far/total,min_ge2_share=(r2+r3)/total,min_ge3_share=r3/total,
               mixed_share=mixed/total)
    for bin_index in range(6):
        out[("min1","min2","min_ge3")[bin_index//2]+("_mixed" if bin_index%2 else "_one")] = raw_bins[bin_index]
    return out


def geometric_shares(w,meta,xyz,H):
    orbit = {tuple(c):j for j,c in xyz.items()}
    coords,indices = [],[]
    for x,y,z in product(range(-H,H+1),repeat=3):
        key = (abs(x),max(abs(y),abs(z)),min(abs(y),abs(z)))
        if key in orbit:
            coords.append((x,y,z))
            indices.append(orbit[key])
    d = [[max(abs(x-y) for x,y in zip(p,q,strict=True)) for q in coords] for p in coords]
    counts = [Counter() for _ in range(4)]
    for i in range(len(indices)):
        for j in range(i):
            for k in range(j):
                r = min(d[i][j],d[i][k],d[j][k],3)
                counts[r][indices[i],indices[j],indices[k]] += 1
    out = []
    for row in w:
        W = sum(meta[j][0]*v for j,v in enumerate(row))
        repeat = sum(n*(3*(row[j]/W)**2-2*(row[j]/W)**3) for j,(n,_) in meta.items())
        shares = [6*sum(n*row[i]*row[j]*row[k] for (i,j,k),n in cell.items())/W**3 for cell in counts[1:]]
        assert abs(repeat+sum(shares)-1)<1e-10
        out.append(dict(zip(("bare_repeat","bare_min1","bare_min2","bare_min_ge3"),[repeat,*shares],strict=True)))
    return out


def report(raw):
    rows = BILAYER["read_csv"](raw)
    print("R,H,observable,estimate,se,calibration_se,production_se")
    for R,H in GEOMETRIES:
        w,V,meta,xyz = calibration(R,H)
        bare = geometric_shares(w,meta,xyz,H)
        for key,y in bare[0].items():
            sc = BILAYER["jack"]([row[key] for row in bare[1:]])
            print(f"{R},{H},{key},{y:.9g},{sc:.6g},{sc:.6g},0")
        part = [r for r in rows if (int(r["R"]),int(r["H"])) == (R,H)]
        lookup = {(int(r["variant"]),int(r["group"]),int(r["bin"])):float(r["contribution"]) for r in part}
        if len(lookup) != len(part) or len(lookup) != len(V)*GROUPS*7:
            raise ValueError("incomplete sampling groups")
        def estimate(v=0,skip=None):
            bins = [mean(lookup[v,c,b] for c in range(GROUPS) if c != skip) for b in range(7)]
            return quantify(bins,w[v],V[v],meta,R)
        point = estimate()
        production = [estimate(skip=c) for c in range(GROUPS)]
        cal = [estimate(v) for v in range(1,len(V))]
        for key,y in point.items():
            sp = BILAYER["jack"]([v[key] for v in production])
            sc = BILAYER["jack"]([v[key] for v in cal])
            print(f"{R},{H},{key},{y:.9g},{math.hypot(sp,sc):.6g},{sc:.6g},{sp:.6g}")


def square_exact():
    states = list(product((-1,1),repeat=4))
    weights = [math.exp(.221654626*sum(s[i]*s[(i+1)%4] for i in range(4))) for s in states]
    weighted = list(zip(states,[p/sum(weights) for p in weights],strict=True))
    V = sum(p*(sum(s)/4)**2 for s,p in weighted)
    w = .25/V
    g = [[sum(p*s[i]*s[j] for s,p in weighted) for j in range(4)] for i in range(4)]
    source = [(s,p,sum(s)/(4*math.sqrt(V))) for s,p in weighted]
    F = [sum(p*y*s[i] for s,p,y in source) for i in range(4)]
    repeated = distinct = 0
    for i,j,k in product(range(4),repeat=3):
        M = sum(p*y*s[i]*s[j]*s[k] for s,p,y in source)
        K = F[i]*g[j][k]+F[j]*g[i][k]+F[k]*g[i][j]-M
        y = w**3*K*M/6
        if len({i,j,k}) == 3:
            distinct += y
        else:
            repeated += y
    slope = curvature = cubic = 0
    for s,p,y in source:
        for t,q,z in source:
            O = w*sum(a*b for a,b in zip(s,t,strict=True))
            slope += p*q*y*z*O
            curvature += p*q*z*z*O**2/2
            cubic += p*q*y*z*O**3/6
    quotient = slope*curvature-cubic
    assert abs(slope-1)<1e-12 and abs(quotient-repeated-distinct)<1e-12
    assert abs(repeated-(1-2*w/3)/(4*V))<1e-12
    return V,w,quotient,repeated,distinct


def check(jobs):
    V,w,total,rep,dist = square_exact()
    print(f"Square exact ratio-series and ordered-tensor coefficient={total:.12g}, contact={rep:.12g}, distinct={dist:.12g}")
    payload = table(([[w]],[V],{0:(4,.25)},{0:(0,0,0)}))
    with tempfile.TemporaryDirectory(prefix="ising-screen-check-") as tmp, ThreadPoolExecutor(jobs) as pool:
        binary = compile_probe(tmp)
        pending = [pool.submit(simulate,binary,0,0,c,payload,64,8192,REPLICAS,QUADRATURE) for c in range(GROUPS)]
        rows = [r for f in pending for r in f.result()]
    estimates = [float(r["contribution"]) for r in rows if int(r["bin"])==0]
    assert len(estimates)==GROUPS
    for r in rows:
        if int(r["bin"]) != 0:
            assert abs(float(r["contribution"]))<1e-12
    central = mean(estimates)
    se = BILAYER["jack"]([mean(estimates[:i]+estimates[i+1:]) for i in range(GROUPS)])
    print(f"Square FK distinct={central:.9g}, total={central+rep:.9g}, group SE={se:.5g}")
    if abs(central-dist)>6*se:
        raise ValueError("FK estimate disagrees with exact square")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action",choices=["run","summary","check"])
    parser.add_argument("--raw",type=Path,default=RAW)
    parser.add_argument("--jobs",type=int,default=2)
    args = parser.parse_args()
    if args.action == "check":
        check(args.jobs)
    else:
        if args.action == "run":
            run(args.raw,args.jobs)
        report(args.raw)
