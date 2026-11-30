"""Direct thermal four-point and Gaussian-field integration by parts on held-out rectangles."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
import gzip
import io
from itertools import permutations, product
import math
import os
from pathlib import Path
import random
import runpy
from statistics import covariance, fmean, stdev, variance
import subprocess
import tempfile
import time


HERE=Path(__file__).resolve().parent
VOLUME=runpy.run_path(str(HERE/"quenched-volume.py"))
SCALE=VOLUME["SCALE"]
OUT=HERE.parent/"output"
NAMES=("y","l","r","yy","yl","yr","lr","yyl","yyr","ylr","yylr")
Y,L,R,YY,YL,YR,LR,YYL,YYR,YLR,YYLR=range(11)
HEADER=("radius","stage","rect","left","right","left_seed","right_seed","chain_seed_base","burn","draws",
        "chain","variant","block","U_left","U_right","w","w2",*NAMES)
PERM={k:list(permutations(range(4),k)) for k in range(1,5)}
FIELD_SEED=23406261130000
HEAT_SEED=43406261130000
BLOCKS=8


def binary(tmp):
    exe=Path(tmp)/"lobe-cumulant"
    subprocess.run([os.environ.get("CXX","c++"),"-O3","-std=c++20",str(HERE/"lobe-cumulant.cpp"),
                    "-o",str(exe)],check=True)
    return exe


def sample(exe,radius,seed,burn,steps,payload,field):
    args=[exe,radius,seed,burn,BLOCKS,steps//BLOCKS]
    run=subprocess.run(list(map(str,args)),input=payload+"\n"+" ".join(map(str,field)),
                       text=True,capture_output=True,check=True)
    return list(csv.reader(run.stdout.splitlines()))


def schedule(radius,stage):
    if stage=="pilot":
        return 8,256 if radius==12 else 384,512
    if stage=="production":
        return (48,256,512) if radius==12 else (96,384,512)
    raise ValueError("unknown sampling stage")


def output(radius,stage):
    return OUT/f"lobe-cumulant-{stage}-{radius}.csv.gz"


def corner(exe,radius,stage,j,i,k,half,burn,steps,payload):
    offset=radius*1000000+(0 if stage=="pilot" else 100000)+4*j
    left_seed=FIELD_SEED+offset+i
    right_seed=FIELD_SEED+offset+2+k
    left_rng,right_rng=random.Random(left_seed),random.Random(right_seed)
    g=[left_rng.gauss(0,1) for _ in range(half)]+[right_rng.gauss(0,1) for _ in range(half)]
    seed=HEAT_SEED+8*(offset+2*i+k)
    prefix=(radius,stage,j,i,k,left_seed,right_seed,seed,burn,steps)
    return [(*prefix,*row) for row in sample(exe,radius,seed,burn,steps,payload,g)]


def run(radius,stage,jobs,path):
    n,burn,steps=schedule(radius,stage)
    data=VOLUME["read_cal"](VOLUME["BOXES"][radius],VOLUME["BOXES"][radius].archive(".cal.csv"))
    half=sum(count for count,mass in data[2].values())//2
    payload=SCALE["SCREEN"]["table"](data)
    start=time.monotonic()
    with tempfile.TemporaryDirectory(prefix="ising-four-") as tmp, ThreadPoolExecutor(jobs) as pool:
        exe=binary(tmp)
        with tempfile.NamedTemporaryFile("wb",dir=path.parent,delete=False) as f:
            name=f.name
            with gzip.GzipFile(filename="",mode="wb",fileobj=f,mtime=0) as packed:
                with io.TextIOWrapper(packed,encoding="utf8",newline="") as stream:
                    write=csv.writer(stream,lineterminator="\n")
                    write.writerow(HEADER)
                    for group in range(0,n,4):
                        tasks=[pool.submit(corner,exe,radius,stage,j,i,k,half,burn,steps,payload)
                               for j in range(group,min(n,group+4)) for i,k in product(range(2),repeat=2)]
                        for task in tasks:
                            write.writerows(task.result())
                        if (group+4)%16==0 or group+4>=n:
                            print(f"R={radius}, {stage}, {min(n,group+4)}/{n} rectangles",flush=True)
    os.chmod(name,0o644)
    os.replace(name,path)
    print(f"R={radius}, {stage}, elapsed={time.monotonic()-start:.1f}s",flush=True)


def normal(rows):
    w=fmean(x[2] for x in rows)
    return [fmean(x[4+j] for x in rows)/w for j in range(len(NAMES))]


def tensor(m,*keys):
    return fmean(math.prod(m[c][k] for c,k in zip(p,keys,strict=True)) for p in PERM[len(keys)])


def cumul(m):
    return (tensor(m,YYLR)-tensor(m,YYL,R)-tensor(m,YYR,L)-2*tensor(m,YLR,Y)
            -tensor(m,YY,LR)-2*tensor(m,YL,YR)
            +2*(tensor(m,YY,L,R)+2*tensor(m,YL,Y,R)+2*tensor(m,YR,Y,L)+tensor(m,LR,Y,Y))
            -6*tensor(m,Y,Y,L,R))


def cell_stats(chains):
    m=[normal(chains[c]) for c in range(4)]
    l,r=chains[0][0][:2]
    S=tensor(m,YY)-tensor(m,Y,Y)
    return cumul(m),S-.5,l*r


def rect_stats(corners):
    obs=[cell_stats(corners[i,k]) for i,k in ((0,0),(1,1),(0,1),(1,0))]
    a,s,w=zip(*obs,strict=True)
    delta=lambda x:x[0]+x[1]-x[2]-x[3]
    direct=fmean(a)
    stein=delta(s)*delta(w)/4
    plain=fmean(x*y for x,y in zip(s,w,strict=True))
    uncentered=fmean((x+.5)*y for x,y in zip(s,w,strict=True))
    return dict(direct=direct,stein=stein,plain=plain,uncentered=uncentered,difference=direct-stein,
                difference_plain=direct-plain,combined=(direct+stein)/2)


def read(path):
    cache=defaultdict(lambda:defaultdict(lambda:defaultdict(lambda:defaultdict(list))))
    min_ess=1.
    with gzip.open(path,"rt",newline="") as f:
        for r in csv.DictReader(f):
            v,j,i,k,c=map(int,(r["variant"],r["rect"],r["left"],r["right"],r["chain"]))
            offset=int(r["radius"])*1000000+(0 if r["stage"]=="pilot" else 100000)+4*j
            old=cache[v][j][i,k][c]
            if (int(r["left_seed"])!=FIELD_SEED+offset+i or int(r["right_seed"])!=FIELD_SEED+offset+2+k or
                    int(r["chain_seed_base"])!=HEAT_SEED+8*(offset+2*i+k) or
                    int(r["block"])!=(len(old) if v==0 else -1)):
                raise ValueError("unexpected field, chain, or block identity")
            rec=tuple(float(r[key]) for key in ("U_left","U_right","w","w2",*NAMES))
            min_ess=min(min_ess,rec[2]**2/rec[3])
            old.append(rec)
    if set(cache)!=set(range(13)):
        raise ValueError("incomplete calibration archive")
    values={}
    halves=[]
    for v,rects in sorted(cache.items()):
        vals=[]
        for j,cs in sorted(rects.items()):
            if set(cs)!=set(product(range(2),repeat=2)) or any(
                    set(chans)!=set(range(4)) or any(len(x)!=(1 if v else BLOCKS) for x in chans.values())
                    for chans in cs.values()):
                raise ValueError("incomplete rectangle or chain blocks")
            if any(abs(cs[i,0][0][0][0]-cs[i,1][0][0][0])>1e-10 or
                   abs(cs[0,i][0][0][1]-cs[1,i][0][0][1])>1e-10 for i in (0,1)):
                raise ValueError("rectangle corners do not share their prescribed fields")
            vals.append(rect_stats(cs))
            if v==0:
                pair=[]
                for start,stop in ((0,BLOCKS//2),(BLOCKS//2,BLOCKS)):
                    restricted={ik:{c:x[start:stop] for c,x in chans.items()} for ik,chans in cs.items()}
                    pair.append(rect_stats(restricted))
                halves.append(pair)
        values[v]=vals
    return values,halves,min_ess


def summary(path,pilot=False):
    values,halves,ess=read(path)
    central=values[0]
    n=len(central)
    jack=VOLUME["BILAYER"]["jack"]
    print(path.name,n,"independent rectangles; minimum weight ESS",ess)
    for key in central[0]:
        x=[r[key] for r in central]
        half_dif=[b[key]-a[key] for a,b in halves]
        thermal=fmean(z*z/4 for z in half_dif)
        sc=jack([fmean(r[key] for r in v) for k,v in values.items() if k])
        if pilot:
            print(f"{key} pilot sd={stdev(x):.7f}, approximate thermal sd={math.sqrt(thermal):.7f}, calibration_se={sc:.7f}")
            continue
        prod=stdev(x)/math.sqrt(n)
        print(f"{key}: mean={fmean(x):.8f} production_se={prod:.8f} calibration_se={sc:.8f} "
              f"total_se={math.hypot(prod,sc):.8f} half_difference={fmean(half_dif):.8f} "
              f"half_difference_se={stdev(half_dif)/math.sqrt(n):.8f} approximate_thermal_se={math.sqrt(thermal/n):.8f}")
    for first,last in (("direct","stein"),("direct","plain"),("direct","uncentered"),("stein","plain")):
        a,b=[r[first] for r in central],[r[last] for r in central]
        cov=covariance(a,b)/n
        d=[fmean(x[first] for x in seq) for v,seq in values.items() if v]
        s=[fmean(x[last] for x in seq) for v,seq in values.items() if v]
        cal_cov=(len(d)-1)**2/len(d)*covariance(d,s)
        print(f"{first}/{last} covariance of the means: production={cov:.10g} calibration={cal_cov:.10g} "
              f"production_correlation={cov*n/(stdev(a)*stdev(b)):.6f}")


def check():
    states=list(product((-1,1),repeat=4))
    energy=[.221654626*sum(s[i]*s[(i+1)%4] for i in range(4)) for s in states]
    zero=list(map(math.exp,energy))
    V=sum(z*(sum(s)/4)**2 for s,z in zip(states,zero))/sum(zero)
    weights=[1/(4*V),.72/(4*V)]
    variances=[V,1.04*V]
    table=SCALE["SCREEN"]["table"](([[w] for w in weights],variances,{0:(4,.25)},{0:[0,0,0]}))
    g=[1.8,-.9,.5,-.3]
    estimates=[[] for v in weights]
    with tempfile.TemporaryDirectory(prefix="ising-four-square-") as tmp:
        exe=binary(tmp)
        for j in range(12):
            rows=sample(exe,0,HEAT_SEED+8*j,64,4096,table,g)
            split=defaultdict(lambda:defaultdict(list))
            for c,v,b,*rest in rows:
                split[int(v)][int(c)].append(tuple(map(float,rest)))
            for v,ch in split.items():
                m=[normal(ch[c]) for c in range(4)]
                estimates[v].append(([fmean(z[k] for z in m) for k in range(len(NAMES))],cumul(m)))
    for v,(w,norm) in enumerate(zip(weights,variances,strict=True)):
        p=[math.exp(e+math.sqrt(w)*sum(a*x for a,x in zip(s,g))) for s,e in zip(states,energy)]
        raw=[]
        for spin in states:
            l=sum(spin[:2])/(4*math.sqrt(norm));r=sum(spin[2:])/(4*math.sqrt(norm));y=l+r
            raw.append((y,l,r,y*y,y*l,y*r,l*r,y*y*l,y*y*r,y*l*r,y*y*l*r))
        exact=[sum(a*b for a,b in zip(p,col))/sum(p) for col in zip(*raw,strict=True)]
        centered=[(row[L]-exact[L],row[R]-exact[R]) for row in raw]
        moment=lambda k,l:sum(x*(a+b)**k*a**l[0]*b**l[1] for x,(a,b) in zip(p,centered))/sum(p)
        actual=moment(2,(1,1))-moment(2,(0,0))*moment(0,(1,1))-2*moment(1,(1,0))*moment(1,(0,1))
        if abs(cumul([exact]*4)-actual)>1e-12:
            raise ArithmeticError("cumulant partition does not match the centered four-point")
        for k,target in enumerate([*exact,actual]):
            x=[r[0][k] if k<len(NAMES) else r[1] for r in estimates[v]]
            err=stdev(x)/math.sqrt(len(x))
            if abs(fmean(x)-target)>6*err+.0001:
                raise ArithmeticError(f"four-cycle moment {k} fails: {fmean(x)}, {target}, {err}")
            if k==len(NAMES):
                print(f"square variant {v}, exact={actual:.8f}, thermal={fmean(x):.8f} se={err:.8f}")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action",choices=("check","pilot","pilotstats","run","summary"))
    parser.add_argument("--radius",type=int,choices=(12,20))
    parser.add_argument("--jobs",type=int,choices=range(1,5),default=4)
    parser.add_argument("--raw",type=Path)
    args=parser.parse_args()
    if args.action=="check":
        check()
    else:
        if args.radius is None:
            parser.error("--radius is required")
        stage="pilot" if args.action in ("pilot","pilotstats") else "production"
        path=args.raw or output(args.radius,stage)
        if args.action in ("pilot","run"):
            run(args.radius,stage,args.jobs,path)
        else:
            summary(path,stage=="pilot")
