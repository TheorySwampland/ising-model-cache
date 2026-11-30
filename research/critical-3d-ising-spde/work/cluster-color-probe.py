"""Physical Swendsen–Wang color variance and finite-lag spin increments."""
import argparse
from collections import defaultdict
import csv
import gzip
import io
from itertools import product
import math
import os
from pathlib import Path
import random
import resource
import runpy
from statistics import fmean, stdev, variance
import subprocess
import tempfile
import time


HERE=Path(__file__).resolve().parent
OUT=HERE.parent/"output"
VOL=runpy.run_path(str(HERE/"quenched-volume.py"))
SCALE=VOL["SCALE"]
SCREEN=SCALE["SCREEN"]
RAW=OUT/"cluster-color-probe.csv.gz"
COST=OUT/"cluster-color-probe.cost.csv"
RADII=(6,12,20)
STRENGTHS=(0.,.25,1.)
LAGS=(1,2,4,8,16,32,64)
INCREMENTS=tuple(f"d{k}" for k in LAGS)
MOMENTS=("m","q","color","uncolored")
HEAD=("R","t","field","field_seed","heat_seed","burn","draws","chain","block","variant","n","w",*MOMENTS,*INCREMENTS)
COST_HEAD=("stage","R","fields","scans","cpu_seconds","wall_seconds")
CAP=1200
BURN={6:128,12:256,20:512}
BLOCKS,DRAWS=8,48
FIELD_SEED,HEAT_SEED=763180116103000,964810116103000


def seconds():
    own=resource.getrusage(resource.RUSAGE_SELF)
    child=resource.getrusage(resource.RUSAGE_CHILDREN)
    return own.ru_utime+own.ru_stime+child.ru_utime+child.ru_stime


def cost_rows(path):
    if path.is_file():
        with path.open(newline="") as f: return list(csv.DictReader(f))
    return []


def log_cost(path,stage,R,fields,scans,start):
    rows=cost_rows(path)
    cpu,wall=seconds()-start[0],time.monotonic()-start[1]
    rows.append(dict(zip(COST_HEAD,(stage,R,fields,scans,f"{cpu:.5f}",f"{wall:.5f}"),strict=True)))
    SCREEN["BILAYER"]["write_csv"](path,COST_HEAD,rows)
    print(f"{stage} R={R}: {fields} field runs, {scans} scans, CPU {cpu:.2f}s, wall {wall:.2f}s",flush=True)


def calibration(R):
    if R==6: return SCREEN["calibration"](R,R)
    box=VOL["BOXES"][R]
    return VOL["read_cal"](box,box.archive(".cal.csv"))


def compile_binary(tmp):
    exe=Path(tmp)/"cluster-color-probe"
    subprocess.run([os.environ.get("CXX","c++"),"-O3","-std=c++20",str(HERE/"cluster-color-probe.cpp"),"-o",str(exe)],check=True)
    return exe


def realization(exe,R,t,i,burn,blocks,draws,table,sites,limit):
    j=R*100000+i
    fseed,hseed=FIELD_SEED+j,HEAT_SEED+32*j+8*STRENGTHS.index(t)
    rng=random.Random(fseed)
    field=" ".join(str(rng.gauss(0,1)) for _ in range(sites))
    args=(exe,R,t,hseed,burn,blocks,draws,max(1,math.floor(limit)))
    p=subprocess.run(list(map(str,args)),input=table+"\n"+field,text=True,capture_output=True,check=True)
    return [(R,t,i,fseed,hseed,burn,draws,*row) for row in csv.reader(p.stdout.splitlines())]


def budget(cost):
    measured={int(r["R"]):float(r["cpu_seconds"])/int(r["scans"]) for r in cost_rows(cost) if r["stage"]=="benchmark"}
    if measured.keys()!=set(RADII): raise ValueError("need a blind timing in each box")
    # Each normal field is reused across t; thermal seeds are independent at every t.
    preferred={6:64,12:48,20:32}
    planned={r:(8,preferred[r],preferred[r]) for r in RADII}
    def projected():
        return sum(sum(planned[r])*4*(BURN[r]+64+BLOCKS*DRAWS)*measured[r] for r in RADII)
    prior=sum(float(r["cpu_seconds"]) for r in cost_rows(cost) if r["stage"] in ("compile","benchmark"))
    while 1.16*projected()+prior+15>CAP:
        choices=[r for r in RADII if planned[r][1]>12]
        if not choices: raise RuntimeError("timing cannot support three strengths in every box")
        r=max(choices,key=lambda k:planned[k][1]/preferred[k])
        x=planned[r][1]-4
        planned[r]=(8,x,x)
    return planned,projected(),prior


def run(stage,path,cost):
    existing=cost_rows(cost)
    if any(r["stage"]==stage for r in existing): raise ValueError("stage already archived; use a fresh cost file to repeat")
    if stage=="production" and path.exists(): raise ValueError("production archive already exists")
    start=(seconds(),time.monotonic())
    prior=sum(float(r["cpu_seconds"]) for r in existing)
    plan,_,_=(budget(cost) if stage=="production" else ({},0,0))
    with tempfile.TemporaryDirectory(prefix="ising-color-") as tmp:
        exe=compile_binary(tmp)
        if stage=="benchmark": log_cost(cost,"compile",0,0,0,start)
        out=[]
        for R in RADII:
            tic=(seconds(),time.monotonic())
            d=calibration(R); table=SCREEN["table"](d); sites=sum(n for n,b in d[2].values())
            if stage=="benchmark":
                # The clock is the only information retained. These spins enter no estimate.
                realization(exe,R,1.,90001,128,4,64,table,sites,90)
                log_cost(cost,stage,R,1,4*(128+64+4*64),tic)
                continue
            count=0
            for i in range(max(plan[R])):
                for t,n in zip(STRENGTHS,plan[R],strict=True):
                    if i>=n: continue
                    remaining=CAP-prior-(seconds()-start[0])-5
                    if remaining<2: raise RuntimeError("CPU cap reached")
                    out.extend(realization(exe,R,t,i,BURN[R],BLOCKS,DRAWS,table,sites,remaining))
                    count+=1
            log_cost(cost,stage,R,count,count*4*(BURN[R]+64+BLOCKS*DRAWS),tic)
        if stage=="production":
            with tempfile.NamedTemporaryFile("wb",dir=path.parent,delete=False) as temp:
                with gzip.GzipFile(filename="",mode="wb",fileobj=temp,mtime=0) as packed:
                    with io.TextIOWrapper(packed,encoding="utf8",newline="") as stream:
                        w=csv.writer(stream,lineterminator="\n");w.writerow(HEAD);w.writerows(out)
                name=temp.name
            os.chmod(name,0o644);os.replace(name,path)
            gap=seconds()-start[0]-sum(float(r["cpu_seconds"]) for r in cost_rows(cost) if r["stage"]==stage)
            rows=cost_rows(cost)
            rows.append(dict(zip(COST_HEAD,("production_setup",0,0,0,f"{gap:.5f}",f"{time.monotonic()-start[1]-sum(float(r['wall_seconds']) for r in rows if r['stage']==stage):.5f}"),strict=True)))
            SCREEN["BILAYER"]["write_csv"](cost,COST_HEAD,rows)


def recovered_old():
    for name in ("quenched-scale","quenched-twelve","quenched-twelve-late","quenched-twenty","quenched-twenty-late"):
        arrays=defaultdict(list)
        with (OUT/(name+".csv")).open(newline="") as f:
            for r in csv.DictReader(f):
                if r["variant"]!="0" or r["R"]!=r["H"]: continue
                n=int(r["blocks"])*int(r["draws"])
                arrays[int(r["R"])].append(float(r["var"])-(1-1/n)*float(r["m_single"]))
        for R,x in sorted(arrays.items()):
            print(f"{name}, R={R} empirical upper D={fmean(x):.8f}, group_se={stdev(x)/math.sqrt(len(x)):.8f}")
    with (OUT/"quenched-twenty-late.csv").open(newline="") as f:
        groups={int(r["group"]):r for r in csv.DictReader(f) if r["variant"]=="0"}
    fields=defaultdict(dict)
    with gzip.open(OUT/"quenched-twenty-lobe.csv.gz","rt",newline="") as f:
        for row in csv.DictReader(f):
            if row["variant"]!="0": continue
            i,c=int(row["field"]),int(row["chain"])
            assert int(row["normal_seed"])==SCALE["NORMAL_SEED"]+20000000+i
            assert int(row["chain_seed_base"])==SCALE["SPIN_SEED"]+8*(20000000+i)
            fields[i][c]=float(row["m"]),float(row["q"])
    result=[]
    for i,r in sorted(groups.items()):
        size=int(r["fields"]); n=int(r["blocks"])*int(r["draws"])
        chains=[fields[j] for j in range(i*size,(i+1)*size)]
        if any(set(h)!=set(range(4)) for h in chains): raise ValueError("incomplete matched chains")
        D=fmean(q-m*m for h in chains for m,q in h.values())-(1-1/n)*float(r["m_single"])
        S=fmean((h[i][1]+h[i+1][1])/2-h[i][0]*h[i+1][0] for h in chains for i in (0,2))
        if abs(S-float(r["var"]))>1e-10: raise ValueError("matched archive mismatch")
        result.append((D,S,S-D))
    jack=SCREEN["BILAYER"]["jack"]
    D,S,C=map(fmean,zip(*result,strict=True))
    print("41^3 late archive: D,S,C,rho=",D,S,C,C/S)
    print("production SE:",*[stdev(x)/math.sqrt(len(result)) for x in zip(*result,strict=True)],
          jack([sum(z[2] for j,z in enumerate(result) if j!=i)/sum(z[1] for j,z in enumerate(result) if j!=i) for i in range(len(result))]))
    certify_block_kernel()
    for R in (20,28): archived_blocks(R)


def certify_block_kernel():
    # Power coefficients of 32768 [1/64-f_64(x)+(7/4)f_128(x)].
    p=[448]+[9*k-128 if k<64 else 7*(128-k) for k in range(1,128)]
    den=[math.comb(127,k) for k in range(128)]
    common=math.lcm(*den)
    nums=[sum(p[k]*math.comb(j,k)*(common//den[k]) for k in range(j+1)) for j in range(128)]
    if min(nums)<=0: raise ArithmeticError("a Bernstein coefficient fails the spectral comparison")
    print(f"degree-127 kernel certificate: smallest Bernstein coefficient {min(nums)/common:.8f} (scaled by 32768)")


def archived_blocks(R):
    rect=defaultdict(lambda:defaultdict(lambda:defaultdict(list)))
    with gzip.open(OUT/f"lobe-volume-production-{R}.csv.gz","rt",newline="") as f:
        for r in csv.DictReader(f):
            if r["variant"]!="0": continue
            j=int(r["rect"]); corner=(int(r["left"]),int(r["right"])); c=int(r["chain"])
            seq=rect[j][corner][c]
            if int(r["block"])!=len(seq) or r["H"]!="28" or r["radius"]!=str(R): raise ValueError("invalid 57^3 block")
            seq.append((float(r["y"]),float(r["yy"])))
    widths=(1,2,4,8); values=[]
    for cells in rect.values():
        block=[]
        for cs in cells.values():
            if cs.keys()!=set(range(4)) or any(len(s)!=8 for s in cs.values()): raise ValueError("incomplete 57^3 cell")
            m=[fmean(y for y,q in cs[c]) for c in range(4)]
            square=sum(m[i]*m[j] for i in range(4) for j in range(i))/6
            q=fmean(q for c in cs.values() for y,q in c)
            between=[]
            for w in widths:
                b=fmean(fmean(z[0] for z in seq[j:j+w])**2 for seq in cs.values() for j in range(0,8,w))
                between.append(b-square)
            block.append((q-square,*between))
        values.append(tuple(map(fmean,zip(*block,strict=True))))
    jack=SCREEN["BILAYER"]["jack"]
    def measures(sub):
        S,*b=map(fmean,zip(*sub,strict=True))
        sharp=64*(b[0]-1.75*b[1])
        return (S,S-b[0],b[0]/S,sharp/S,S-sharp,*[1+(64*w*v+b[0])/S for w,v in zip(widths,b,strict=True)])
    full=measures(values)
    err=list(map(jack,zip(*(measures(values[:j]+values[j+1:]) for j in range(len(values))),strict=True)))
    names=("S","color_upper","rho1_floor","two_block_rho1_floor","two_block_color_upper",*(f"integrated_floor_{64*w}" for w in widths))
    print(f"R={R}, H=28, {len(values)} archived rectangles:"," ".join(f"{k}={a:.7f}({e:.7f})" for k,a,e in zip(names,full,err,strict=True)))


def square_exact(t):
    base=(1.8,-.9,.5,-.3)
    states=list(product((-1,1),repeat=4));edges=[(i,(i+1)%4) for i in range(4)]
    beta=.221654626
    mag=[sum(s)/4 for s in states]
    weights=[math.exp(beta*sum(s[i]*s[j] for i,j in edges)) for s in states]
    V=sum(w*m*m for w,m in zip(weights,mag,strict=True))/sum(weights)
    w=1/(4*V);Y=[m/math.sqrt(V) for m in mag]
    h=[math.sqrt(t*w)*z for z in base]
    target=[a*math.exp(sum(x*y for x,y in zip(h,s,strict=True))) for a,s in zip(weights,states,strict=True)]
    pi=[a/sum(target) for a in target]
    mean=sum(a*b for a,b in zip(pi,Y,strict=True)); y=[z-mean for z in Y]
    S=sum(a*z*z for a,z in zip(pi,y,strict=True));P=[[0.]*16 for _ in states]
    prob=-math.expm1(-2*beta);D=0.
    for mask in range(16):
        bonds=[(i,j) for k,(i,j) in enumerate(edges) if mask&(1<<k)]
        allowed=[all(s[i]==s[j] for i,j in bonds) for s in states]
        cw=[math.exp(sum(x*y for x,y in zip(s,h,strict=True))) if ok else 0. for s,ok in zip(states,allowed,strict=True)]
        z=sum(cw);cw=[a/z for a in cw]
        cm=sum(a*v for a,v in zip(cw,Y,strict=True));cd=sum(a*(v-cm)**2 for a,v in zip(cw,Y,strict=True))
        for i,s in enumerate(states):
            if not allowed[i]: continue
            b=prob**len(bonds)*(1-prob)**(sum(s[u]==s[v] for u,v in edges)-len(bonds))
            D+=pi[i]*b*cd
            for j,p in enumerate(cw): P[i][j]+=b*p
    if any(abs(sum(row)-1)>1e-13 for row in P): raise ArithmeticError("transition probability mismatch")
    exact={"color":D,"variance":S};prop=y
    for k in range(1,max(LAGS)+1):
        prop=[sum(a*v for a,v in zip(row,prop,strict=True)) for row in P]
        if k in LAGS:
            C=sum(a*b*c for a,b,c in zip(pi,y,prop,strict=True))
            exact[f"lag{k}"]=C/S
    if abs(D-S*(1-exact["lag1"]))>2e-14: raise ArithmeticError("exact Dirichlet identity failed")
    return V,w,base,exact


def square_check(cost):
    existing=cost_rows(cost)
    if any(r["stage"]=="square" for r in existing): raise ValueError("square already archived; use a fresh cost file to repeat")
    start=(seconds(),time.monotonic());prior=sum(float(r["cpu_seconds"]) for r in existing)
    with tempfile.TemporaryDirectory(prefix="ising-color-square-") as tmp:
        exe=compile_binary(tmp)
        for t in (0.,1.):
            V,w,g,exact=square_exact(t)
            d=([[w]],[V],{0:(4,.25)},{0:[0,0,0]})
            payload=SCREEN["table"](d)+"\n"+" ".join(map(str,g))
            copies=[]
            for j in range(16):
                limit=math.floor(CAP-prior-(seconds()-start[0])-2)
                if limit<1: raise RuntimeError("no checker CPU time remains")
                args=[exe,0,t,HEAT_SEED+100*j+int(t),64,BLOCKS,64,limit]
                ran=subprocess.run(list(map(str,args)),input=payload,text=True,capture_output=True,check=True)
                chains=defaultdict(list)
                for row in csv.reader(ran.stdout.splitlines()):
                    c,b,v,n=map(int,row[:4]);assert v==0 and b==len(chains[c]) and n==64
                    chains[c].append(dict(zip(("w",*MOMENTS,*INCREMENTS),map(float,row[4:]),strict=True)))
                copies.append(pair(chains,0))
            for k,x in exact.items():
                val,prod,_,_=sample_metric(copies,k)
                print(f"square t={t:g} {k}: exact {x:.8f}, measured {val:.8f}, cluster SE {prod:.8f}")
                if abs(x-val)>5.5*prod+.0001: raise ArithmeticError("physical square estimator failed")
    log_cost(cost,"square",0,32,32*4*(64+64+BLOCKS*64),start)


def read_fields(path,plan):
    data=defaultdict(lambda:defaultdict(lambda:defaultdict(lambda:defaultdict(lambda:defaultdict(list)))))
    with gzip.open(path,"rt",newline="") as f:
        for r in csv.DictReader(f):
            R,t,i,c,v,b=int(r["R"]),float(r["t"]),int(r["field"]),int(r["chain"]),int(r["variant"]),int(r["block"])
            seed=100000*R+i
            if (int(r["field_seed"])!=FIELD_SEED+seed or int(r["heat_seed"])!=HEAT_SEED+32*seed+8*STRENGTHS.index(t)
                    or int(r["burn"])!=BURN[R] or int(r["draws"])!=DRAWS):
                raise ValueError("field or thermal seed disagrees with the design")
            seq=data[R][t][i][v][c]
            if b!=(-1 if v else len(seq)) or int(r["n"])!=(BLOCKS*DRAWS//8 if v else DRAWS):
                raise ValueError("unexpected thermal window")
            z={k:float(r[k]) for k in ("w",*MOMENTS,*(() if v else INCREMENTS))}
            if not all(map(math.isfinite,z.values())) or z["w"]<=0: raise ValueError("invalid observable")
            if t==0 and (abs(z["m"])>1e-12 or abs(z["color"]-z["q"])>1e-12 or abs(z["uncolored"]-z["q"])>1e-12):
                raise ValueError("zero-field conditional identities failed")
            seq.append(z)
    if set(data)!=set(RADII): raise ValueError("missing geometry")
    for R in RADII:
        if set(data[R])!=set(STRENGTHS): raise ValueError("missing field strength")
        for t,n in zip(STRENGTHS,plan[R],strict=True):
            if set(data[R][t])!=set(range(n)): raise ValueError("incomplete field array")
            for variants in data[R][t].values():
                if set(variants)!=set(range(13)): raise ValueError("missing calibration variant")
                for v,chains in variants.items():
                    if set(chains)!=set(range(4)) or any(len(z)!=(1 if v else BLOCKS) for z in chains.values()):
                        raise ValueError("incomplete chain blocks")
    return data


def chain_mean(seq):
    w=sum(r["w"] for r in seq)
    return {k:sum(r[k] for r in seq)/w for k in seq[0] if k!="w"}


def pair(chains,v):
    rows=[]
    for first in (0,2):
        x,y=[chain_mean(chains[j]) for j in (first,first+1)]
        avg={k:(x[k]+y[k])/2 for k in x}
        S=avg["q"]-x["m"]*y["m"]
        D=avg["color"]
        out={"color":(D,1),"variance":(S,1),"between":(S-D,1),"rho":(S-D,S),
             "environment":(x["m"]*y["m"],1),"annealed":(avg["q"],1),
             "uncolored":(avg["uncolored"],1),"free_fraction":(D,avg["uncolored"])}
        if not v:
            for k in LAGS:
                e=avg[f"d{k}"]
                out[f"lag{k}"]=(S-e,S)
            out["step_gap"]=avg["d1"]-D,1
            out["spin_step"]=avg["d1"],1
            out["start_m"]=x["m"]-y["m"],1
            half=fmean(chain_mean(chains[c][BLOCKS//2:])["color"]-chain_mean(chains[c][:BLOCKS//2])["color"] for c in (first,first+1))
            out["half_color"]=half,1
            # The positive SW spectrum makes rho(k) nonincreasing. Each right endpoint
            # lower bounds all correlations in its dyadic interval.
            lower=sum((k-(LAGS[j-1] if j else 0))*(S-avg[f"d{k}"]) for j,k in enumerate(LAGS))
            out["dyadic_time_floor"]=(S+2*lower,S)
        rows.append(out)
    return rows


def sample_metric(pairs,key):
    obs=[(x[key],y[key]) for x,y in pairs]
    denom=fmean(d for pair in obs for _,d in pair)
    mean=fmean(a for pair in obs for a,_ in pair)/denom
    influence=[tuple((a-mean*d)/denom for a,d in p) for p in obs]
    n=len(pairs)
    prod=stdev((x+y)/2 for x,y in influence)/math.sqrt(n)
    thermal=math.sqrt(fmean((x-y)**2/4 for x,y in influence)/n)
    return mean,prod,thermal,math.sqrt(max(0.,prod**2-thermal**2))


def summary(path,cost,output=None):
    plan,_,_=budget(cost)
    archive=read_fields(path,plan)
    jack=SCREEN["BILAYER"]["jack"]
    results=[]
    for R in RADII:
        paired_strength={}
        for t in STRENGTHS:
            variants=archive[R][t]
            samples={v:[pair(group[v],v) for i,group in sorted(variants.items())] for v in range(13)}
            paired_strength[t]=samples
            cols={}
            for key in samples[0][0][0]:
                val,prod,thermal,disorder=sample_metric(samples[0],key)
                static=key in samples[1][0][0]
                cal=jack([sample_metric(samples[v],key)[0] for v in range(1,13)]) if static else None
                if t==0: disorder=0.;thermal=prod
                total=math.hypot(prod,cal or 0.)
                results.append((R,t,key,len(samples[0]),val,prod,thermal,disorder,cal,total))
                cols[key]=f"{val:.6f}({total:.6f})"
            print(f"R={R} t={t:g}, n={len(samples[0])}"," ".join(key+"="+cols[key] for key in ("color","variance","rho","uncolored","free_fraction","lag1","lag4","lag16","lag64","step_gap","half_color")))
        diffs=[]
        for v in range(13):
            a,b=paired_strength[.25][v],paired_strength[1.][v]
            d=[tuple({"color":(y["color"][0]-x["color"][0],1)} for x,y in zip(p,q,strict=True)) for p,q in zip(a,b,strict=True)]
            diffs.append(sample_metric(d,"color"))
        val,prod,thermal,disorder=diffs[0];cal=jack([row[0] for row in diffs[1:]])
        results.append((R,"1-0.25","color_difference",plan[R][1],val,prod,thermal,disorder,cal,math.hypot(prod,cal)))
        print(f"R={R} paired D(1)-D(1/4)={val:.6f} ({math.hypot(prod,cal):.6f})")
    if output:
        cols=("R","t","statistic","fields","estimate","production_se","thermal_se","disorder_se","static_calibration_se","se")
        SCREEN["BILAYER"]["write_csv"](output,cols,[dict(zip(cols,r,strict=True)) for r in results])


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action",choices=("benchmark","budget","production","archived","summary","square"))
    parser.add_argument("--raw",type=Path,default=RAW)
    parser.add_argument("--cost",type=Path,default=COST)
    parser.add_argument("--stats",type=Path)
    args=parser.parse_args()
    if args.action in ("benchmark","production"): run(args.action,args.raw,args.cost)
    elif args.action=="archived": recovered_old()
    elif args.action=="budget": print(budget(args.cost))
    elif args.action=="square": square_check(args.cost)
    else: summary(args.raw,args.cost,args.stats)
