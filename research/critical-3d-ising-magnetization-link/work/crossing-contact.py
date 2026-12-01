"""Measure endpoint loss and transmission loss using two independent ordinary FK graphs."""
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
from crossing import CHAINS, OUTPUT, SETTINGS, T975, UNIT, collect, jackknife, save_histogram, write_table

MEASURES=("n","product","distinct","left","right","both","sxy","marked_a","marked_b")


def sample(binary, i, j, cut, panel):
    m,s=SETTINGS[i]
    first=518940071+200003*i+1409*j
    second=first+613
    args=[str(binary),str(m),str(s),str(first),str(second),str(j%2)]
    if panel: args.append("panel")
    result=subprocess.check_output(["nice","-n","15",*args],text=True)
    rows=list(csv.DictReader(io.StringIO(result)))
    if len(rows)!=(4 if cut and not panel else 36): raise ValueError("incomplete pair")
    if cut and not panel:
        for r in rows: r.update(u=0,v=0)
    return [dict(m=m,spacing=s,chain=j,seed1=first,seed2=second,cold1=j%2,**r) for r in rows]


def estimates(sites):
    readings=[]
    for x in sites.values():
        denom=x["product"]
        left,right,both=(x[k]/denom for k in ("left","right","both"))
        hit=left+right-both
        residual=x["distinct"]/denom
        readings.append(dict(left=left,right=right,both=both,endpoint=hit,retained=1-hit,
                             residual=residual,transmission=1-hit-residual,
                             marked_left=x["marked_a"]/x["sxy"],marked_right=x["marked_b"]/x["sxy"],
                             product_ratio=denom*x["n"]/x["sxy"]**2))
    return {k:statistics.fmean(r[k] for r in readings) for k in readings[0]}


def collect_contacts(rows):
    chains=defaultdict(lambda:defaultdict(lambda:defaultdict(float)))
    seen=set()
    for r in rows:
        group=(int(r["m"]),int(r["spacing"]),int(r["chain"]))
        site=(int(r["u"]),int(r["v"]))
        key=(group,site,int(r["quarter"]))
        if key in seen or int(r["n"])!=192 or key[-1] not in range(4): raise ValueError("invalid pair quarter")
        seen.add(key)
        for k in MEASURES: chains[group][site][k]+=float(r[k])
    return chains


def total(parts, skip=None):
    return {site:{k:sum(p[site][k] for j,p in enumerate(parts) if j!=skip) for k in x}
            for site,x in parts[0].items()}


def geometric_bounds(native, contacts):
    result=[]
    for site,n in native.items():
        c=contacts[site]
        mu=(n["a"]+n["b"])/(2*n["n"])
        rho2=(n["sxy"]/n["n"]/mu)**2
        compensated=n["ab"]/n["n"]/mu**2-1
        e=(c["left"]+c["right"]-c["both"])/c["product"]
        remaining=c["distinct"]/c["product"]
        t=1-e-remaining
        witness=2*rho2*t-compensated
        result.append(dict(transmission_gain=2*rho2*t,even_cost=compensated,endpoint_gain=2*rho2*e,
                           witness=witness,one_witness=witness-rho2*remaining))
    return {k:statistics.fmean(r[k] for r in result) for k in result[0]}


def combined(native,contacts,label,method=geometric_bounds):
    full_a=total(native); full_b=total(contacts)
    values=method(full_a,full_b)
    loo_a=[method(total(native,j),full_b) for j in range(CHAINS)]
    loo_b=[method(full_a,total(contacts,j)) for j in range(CHAINS)]
    for key,value in values.items():
        var=sum(statistics.variance(r[key] for r in loo) for loo in (loo_a,loo_b))
        se=math.sqrt(var)*(CHAINS-1)/math.sqrt(CHAINS)
        yield dict(**label,observable=key,estimate=value,se=se,low=value-T975*se,high=value+T975*se)


def summarize(rows):
    chains=collect_contacts(rows)
    with gzip.open(OUTPUT/"crossing.csv.gz","rt") as f:
        native=collect(r for r in csv.DictReader(f) if r["twice_distance"]=="6")
    out=[]
    for m,s in SETTINGS:
        parts=[chains[(m,s,j)] for j in range(CHAINS)]
        label=dict(m=m,s=s,L=m*s,d=3)
        out.extend(jackknife(parts,estimates,label))
        out.extend(combined([native[(m,s,j,6)] for j in range(CHAINS)],parts,label))
    return out


def cut_bounds(native,replay):
    n=native[(0,0)]; c=replay[(0,0)]
    mu=(n["a"]+n["b"])/(2*n["n"])
    rho2=(n["sxy"]/n["n"]/mu)**2
    even=n["ab"]/n["n"]/mu**2-1
    gain=c["cut"]/c["product"]; far=c["cut_far"]/c["product"]
    t=1-(c["left"]+c["right"]-c["both"]+c["distinct"])/c["product"]
    return dict(frozen=gain,frozen_far=far,transmission=t,extra=t-gain,
                surviving_endpoint=c["keep"]/c["product"],surviving_far=c["keep_far"]/c["product"],
                cut_given_surviving=c["cut"]/c["keep"],cut_given_far=c["cut_far"]/c["keep_far"],
                frozen_witness=2*rho2*gain-even,far_witness=2*rho2*far-even,
                equilibrium_witness=2*rho2*t-even,even_cost=even,rho2=rho2)


def summarize_cut(rows):
    with gzip.open(OUTPUT/"crossing-contact.csv.gz","rt") as f:
        ref={(int(r["m"]),int(r["spacing"]),int(r["chain"]),int(r["quarter"])):r
             for r in csv.DictReader(f) if r["u"]==r["v"]=="0"}
    with gzip.open(OUTPUT/"crossing.csv.gz","rt") as f:
        native=collect(r for r in csv.DictReader(f) if r["twice_distance"]=="6" and r["u"]==r["v"]=="0")
    parts=defaultdict(lambda:defaultdict(lambda:defaultdict(float)))
    seen=set()
    for r in rows:
        group=(int(r["m"]),int(r["spacing"]),int(r["chain"]))
        key=(*group,int(r["quarter"]))
        match=ref[key]
        if key in seen or int(r["n"])!=192 or not math.isclose(float(r["product"]),float(match["product"]),rel_tol=1e-12):
            raise ValueError("graph replay mismatch")
        seen.add(key)
        dest=parts[group][(0,0)]
        for k in ("product","keep","keep_far","cut","cut_far"): dest[k]+=float(r[k])
        for k in ("distinct","left","right","both"): dest[k]+=float(match[k])
    if seen!=set(ref): raise ValueError("incomplete central replay")
    out=[]
    for m,s in SETTINGS:
        out.extend(combined([native[(m,s,j,6)] for j in range(CHAINS)],
                            [parts[(m,s,j)] for j in range(CHAINS)],
                            dict(m=m,s=s,L=m*s,d=3),cut_bounds))
    return out


def panel_estimates(sites):
    estimates=[]
    for c in sites.values():
        denominator=c["variance"]**2/c["n"]
        even=c["even_cov"]/denominator
        gain=2*c["cut"]/denominator; far_gain=2*c["cut_far"]/denominator
        check=c["mean_ab"]/denominator-1
        estimates.append(dict(frozen=c["cut"]/c["product"],frozen_far=c["cut_far"]/c["product"],
                              cut_given_surviving=c["cut"]/c["keep"],cut_given_far=c["cut_far"]/c["keep_far"],
                              frozen_gain=gain,even_cost=even,frozen_witness=gain-even,far_witness=far_gain-even,
                              even_from_means=check,witness_from_means=gain-check))
    return {k:statistics.fmean(r[k] for r in estimates) for k in estimates[0]}


def summarize_panel(rows):
    with gzip.open(OUTPUT/"crossing-cut.csv.gz","rt") as f:
        ref={(int(r["m"]),int(r["spacing"]),int(r["chain"]),int(r["quarter"])):r for r in csv.DictReader(f)}
    parts=defaultdict(lambda:defaultdict(lambda:defaultdict(float)))
    seen=set()
    for r in rows:
        group=(int(r["m"]),int(r["spacing"]),int(r["chain"]))
        site=(int(r["u"]),int(r["v"])); quarter=int(r["quarter"])
        key=(group,site,quarter)
        if quarter not in range(4) or key in seen or int(r["n"])!=(192 if site==(0,0) else 24):
            raise ValueError("invalid panel quarter")
        seen.add(key)
        if site==(0,0):
            old=ref[(*group,quarter)]
            if any(not math.isclose(float(r[k]),float(old[k]),rel_tol=1e-12) for k in ("product","keep","keep_far","cut","cut_far")):
                raise ValueError("central cut did not replay")
        for k in ("n","product","keep","keep_far","cut","cut_far","variance","even_cov","mean_ab","sxy"):
            parts[group][site][k]+=float(r[k])
    expected={(u,v):(768 if (u,v)==(0,0) else 96) for u in (-2,0,2) for v in (-2,0,2)}
    out=[]
    for m,s in SETTINGS:
        all_sites=[parts[(m,s,j)] for j in range(CHAINS)]
        label=dict(m=m,s=s,L=m*s,d=3)
        out.extend(jackknife(all_sites,panel_estimates,dict(**label,position="nine"),expected))
        center=[{(0,0):row[(0,0)]} for row in all_sites]
        out.extend(jackknife(center,panel_estimates,dict(**label,position="center"),{(0,0):768}))
    return out


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs",type=int,default=4)
    parser.add_argument("--summarize-only",action="store_true")
    parser.add_argument("--cut",action="store_true",help="replay actual open bonds and test vertex cuts at the center")
    parser.add_argument("--panel",action="store_true",help="replay vertex cuts across nine positions with paired even covariance")
    args=parser.parse_args()
    cut=args.cut or args.panel
    stem="crossing-panel" if args.panel else ("crossing-cut" if cut else "crossing-contact")
    path=OUTPUT/(stem+".csv.gz")
    if args.summarize_only:
        with gzip.open(path,"rt") as f: rows=list(csv.DictReader(f))
    else:
        rows=[]
        with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(max_workers=args.jobs) as pool:
            binary=Path(tmp)/"contact"
            source="crossing-cut.cpp" if cut else "crossing-contact.cpp"
            subprocess.run(["c++","-std=c++17","-O3",str(UNIT/"work"/source),"-o",str(binary)],check=True)
            subprocess.run([str(binary),"--check"],check=True)
            futures=[pool.submit(sample,binary,i,j,cut,args.panel) for j in range(CHAINS) for i in range(len(SETTINGS))]
            for n,task in enumerate(as_completed(futures),1):
                rows.extend(task.result())
                if n%8==0: print("Completed",n,"of",len(futures),"independent pairs",flush=True)
        rows.sort(key=lambda r:(SETTINGS.index((r["m"],r["spacing"])),r["chain"],int(r["quarter"]),
                                int(r["u"]),int(r["v"])))
        save_histogram(path,rows)
    summarize_result=summarize_panel if args.panel else (summarize_cut if cut else summarize)
    write_table(OUTPUT/(stem+"-estimate.csv"),summarize_result(rows))
