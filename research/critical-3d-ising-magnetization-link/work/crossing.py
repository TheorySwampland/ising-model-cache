"""Estimate distinct FK crossings and the fourth deficit for disjoint, reflected probes."""
import argparse
import csv
import gzip
import io
import math
import statistics
import subprocess
import sys
import tempfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.dont_write_bytecode=True
from pilot import CHAINS, OUTPUT, T975, UNIT, write_table
from window import save_histogram

SETTINGS=[(14,4),(14,8),(20,4),(20,8)]
DISTANCES=(1,4,6,8)
METADATA={"m","spacing","chain","seed","cold","quarter","twice_distance","u","v","global2_sum"}


def sample(binary,i,j):
    m,s=SETTINGS[i]; seed=389300081+100003*i+673*j
    result=subprocess.check_output(["nice","-n","15",str(binary),str(m),str(s),str(seed),str(j%2)],text=True)
    rows=list(csv.DictReader(io.StringIO(result)))
    if len(rows)!=144: raise ValueError("incomplete crossing panel")
    return [dict(m=m,spacing=s,chain=j,seed=seed,cold=j%2,**r) for r in rows]


def ratio(x,y):
    return x/y if y>0 else math.nan


def estimates(sites):
    readings=[]
    for data in sites.values():
        c={k:v/data["n"] for k,v in data.items()}
        mu=(c["a"]+c["b"])/2
        total=c["sxy"]; den=mu*mu
        squared=total*total
        cov=c["ab"]-den; distinct=c["distinct"]; tail=c["quad"]-c["max_sq"]
        rho=total/mu; theta=ratio(distinct,squared); gamma=ratio(cov,squared)
        full=(2*squared-cov-2*distinct)/den
        leader=full-2*tail/den
        blind=(2*squared-cov-3*distinct)/den
        old=full-2*(c["quad"]-c["old_sq"])/den
        if blind>leader+1e-11 or leader>full+1e-11 or old>leader+1e-11 or abs(c["s_sq"]-c["quad"]-distinct)>1e-12:
            raise ValueError("inconsistent positive tail bounds")
        out=dict(rho=rho,rho2=rho*rho,theta=theta,deleted=1-theta,gamma=gamma,
                 relative_tail=ratio(tail,squared),relative_even=gamma+2*theta,
                 relative_lower=2-gamma-3*theta,full=full,leader=leader,old=old,lower=blind,
                 baseline=2*rho*rho,cov_cost=cov/den,distinct_cost=2*distinct/den,extra_cost=distinct/den,
                 tail_cost=2*tail/den,any=c["any"],multi=c["multi"],marked_multi=ratio(c["s_multi"],total),
                 spin_rho=c["spin_xy"]/mu,spin_cov_gap=(c["spin_x2y2"]-c["ab"]-2*distinct)/den,
                 reflected_variance_difference=(c["a"]-c["b"])/mu)
        readings.append(out)
    return {k:statistics.fmean(r[k] for r in readings) for k in readings[0]}


def collect(rows):
    chains=defaultdict(lambda:defaultdict(lambda:defaultdict(float)))
    seen=set()
    for r in rows:
        group=(int(r["m"]),int(r["spacing"]),int(r["chain"]),int(r["twice_distance"]))
        site=(int(r["u"]),int(r["v"])); quarter=int(r["quarter"])
        if (group,site,quarter) in seen or int(r["n"])!=192 or quarter not in range(4): raise ValueError("invalid observation")
        seen.add((group,site,quarter))
        c=chains[group][site]
        for k,v in r.items():
            if k not in METADATA: c[k]+=float(v)
    return chains


def jackknife(parts, statistic, label, expected=None):
    if expected is None: expected={(u,v):768 for u in (-2,0,2) for v in (-2,0,2)}
    if any(set(p)!=set(expected) or any(v["n"]!=expected[site] for site,v in p.items()) for p in parts):
        raise ValueError("incomplete chain")
    sums={site:{k:sum(p[site][k] for p in parts) for k in c} for site,c in parts[0].items()}
    full=statistic(sums)
    loo=[statistic({site:{k:v-c[site][k] for k,v in row.items()} for site,row in sums.items()}) for c in parts]
    for key,val in full.items():
        sample=[r[key] for r in loo]
        se=statistics.stdev(sample)*(CHAINS-1)/math.sqrt(CHAINS) if all(map(math.isfinite,sample)) else math.nan
        have=math.isfinite(val) and math.isfinite(se) and se>0
        yield dict(**label,observable=key,estimate=val if math.isfinite(val) else "",
                   se=se if math.isfinite(se) else "",low=val-T975*se if have else "",high=val+T975*se if have else "")


def summarize(rows):
    chains=collect(rows); out=[]
    for m,s in SETTINGS:
        for d in DISTANCES:
            parts=[chains[(m,s,j,d)] for j in range(CHAINS)]
            out.extend(jackknife(parts,estimates,dict(m=m,s=s,L=m*s,d=d/2)))
    return out


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs",type=int,default=3)
    parser.add_argument("--summarize-only",action="store_true")
    args=parser.parse_args()
    path=OUTPUT/"crossing.csv.gz"
    if args.summarize_only:
        with gzip.open(path,"rt") as f: rows=list(csv.DictReader(f))
    else:
        rows=[]
        with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(max_workers=args.jobs) as pool:
            binary=Path(tmp)/"crossing"
            subprocess.run(["c++","-std=c++17","-O3",str(UNIT/"work/crossing.cpp"),"-o",str(binary)],check=True)
            subprocess.run([str(binary),"--check"],check=True)
            futures=[pool.submit(sample,binary,i,j) for j in range(CHAINS) for i in range(len(SETTINGS))]
            for n,task in enumerate(as_completed(futures),1):
                rows.extend(task.result())
                if n%8==0: print("Completed",n,"of",len(futures),"independent chains",flush=True)
        rows.sort(key=lambda r:(SETTINGS.index((r["m"],r["spacing"])),r["chain"],int(r["quarter"]),
                                int(r["twice_distance"]),int(r["u"]),int(r["v"])))
        save_histogram(path,rows)
    write_table(OUTPUT/"crossing-estimate.csv",summarize(rows))
