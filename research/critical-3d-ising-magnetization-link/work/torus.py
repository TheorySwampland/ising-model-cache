"""Measure the fourth-order vertex-cut bound and the uniform magnetic mode on periodic cubes."""
import argparse
import csv
import gzip
import io
import subprocess
import sys
import tempfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from fractions import Fraction
from pathlib import Path

sys.dont_write_bytecode=True
from crossing import CHAINS, OUTPUT, UNIT, jackknife, save_histogram, write_table

SETTINGS=((14,4),(14,8),(20,4),(20,8),(28,4))
METRICS=("n","product","keep","keep_far","cut","cut_far","variance","even_cov","mean_ab","sxy","distinct",
         "center_var","center_prod","center_even","center_distinct","center_cross","uniform")


def sample(binary,i,j):
    m,s=SETTINGS[i]
    seed=691432019+210019*i+1613*j
    other=seed+727
    data=subprocess.check_output(["nice","-n","15",str(binary),str(m),str(s),str(seed),str(other),str(j%2),"torus"],text=True)
    rows=list(csv.DictReader(io.StringIO(data)))
    if len(rows)!=4: raise ValueError("incomplete periodic chain pair")
    return [dict(m=m,spacing=s,chain=j,seed1=seed,seed2=other,cold1=j%2,**r) for r in rows]


def estimates(sites):
    c=sites[0]
    den=c["variance"]**2/c["n"]
    even=c["even_cov"]/den; even_moments=c["mean_ab"]/den-1
    rho2=c["product"]/den; theta=c["distinct"]/c["product"]
    endpoint=1-c["keep"]/c["product"]
    t=1-endpoint-theta
    p=c["cut"]/c["product"]; far=c["cut_far"]/c["product"]
    centered=2*c["center_prod"]-c["center_even"]-2*c["center_distinct"]
    alpha=c["uniform"]/c["variance"]; rho=c["sxy"]/c["variance"]
    raw=2*rho2*(1-theta)-even
    return dict(rho=rho,rho2=rho2,full=raw,
                endpoint=endpoint,residual=theta,transmission=t,frozen=p,frozen_far=far,
                cut_given_surviving=c["cut"]/c["keep"],cut_given_far=c["cut_far"]/c["keep_far"],
                frozen_gain=2*c["cut"]/den,even_cost=even,frozen_witness=2*c["cut"]/den-even,
                far_witness=2*c["cut_far"]/den-even,transmission_witness=2*rho2*t-even,
                even_from_means=even_moments,witness_from_means=2*c["cut"]/den-even_moments,
                uniform_to_cross=c["uniform"]/c["sxy"],uniform_to_variance=c["uniform"]/c["variance"],
                connected_cross=c["sxy"]/c["n"],uniform_variance=c["uniform"]/c["n"],
                cross_without_uniform=(c["sxy"]-c["uniform"])/c["variance"],
                centered_full=centered*c["n"]/c["center_var"]**2,centered_full_original_den=centered/den,
                centered_minus_raw=centered/den-raw,
                raw_lower_from_centered=centered/den-12*alpha**2,
                centered_lower_from_raw=raw-8*alpha*rho-6*alpha**2,
                centered_cross_check=(c["center_cross"]-c["sxy"]+c["uniform"])/c["variance"],
                centered_variance_check=(c["center_var"]-c["variance"]+c["uniform"])/c["variance"],
                independent_product_ratio=c["product"]*c["n"]/c["sxy"]**2)


def collect(rows):
    chains=defaultdict(lambda:{0:defaultdict(float)})
    seen=set()
    for r in rows:
        group=(int(r["m"]),int(r["spacing"]),int(r["chain"]))
        key=(*group,int(r["quarter"]))
        if key in seen or key[-1] not in range(4) or int(r["n"])!=384:
            raise ValueError("invalid periodic record")
        seen.add(key)
        for k in METRICS: chains[group][0][k]+=float(r[k])
    return chains


def summarize(rows):
    chains=collect(rows); result=[]
    for m,s in SETTINGS:
        parts=[chains[m,s,j] for j in range(CHAINS)]
        result.extend(jackknife(parts,estimates,dict(m=m,s=s,L=m*s,d=3),{0:1536}))
    return result


def exact_mode_check():
    # An L=2 cubic torus has two periodic bonds in each coordinate direction between adjacent vertices.
    edges=[(i,i^(1<<k)) for i in range(8) for k in range(3)]
    totals=defaultdict(Fraction); zpart=0
    for bits in range(256):
        spin=[1 if bits&(1<<i) else -1 for i in range(8)]
        w=1<<sum(spin[i]==spin[j] for i,j in edges)
        x=Fraction(sum((j+1)*spin[2*j] for j in range(4)),10)
        y=Fraction(sum((j+1)*spin[2*j+1] for j in range(4)),10)
        u=Fraction(sum(spin),8); zpart+=w
        for k,v in dict(v=x*x,xy=x*y,uu=u*u,xu=x*u,yu=y*u,xxyy=x*x*y*y,
                        cv=(x-u)**2,cxy=(x-u)*(y-u),cxxyy=(x-u)**2*(y-u)**2).items():
            totals[k]+=w*v
    q={k:v/zpart for k,v in totals.items()}
    v,h,z=q["v"],q["xy"],q["uu"]
    raw=v*v+2*h*h-q["xxyy"]; centered=q["cv"]**2+2*q["cxy"]**2-q["cxxyy"]
    assert q["xu"]==q["yu"]==z and q["cv"]==v-z and q["cxy"]==h-z
    assert -8*z*h-6*z*z<=centered-raw<=12*z*z
    print("exact periodic spin enumeration and uniform-mode cumulant bounds passed")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs",type=int,default=5)
    parser.add_argument("--summarize-only",action="store_true")
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    if args.check:
        exact_mode_check()
        sys.exit(0)
    path=OUTPUT/"torus.csv.gz"
    if args.summarize_only:
        with gzip.open(path,"rt") as stream: rows=list(csv.DictReader(stream))
    else:
        rows=[]
        with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(max_workers=args.jobs) as pool:
            binary=Path(tmp)/"torus"
            subprocess.run(["c++","-std=c++17","-O3",str(UNIT/"work/crossing-cut.cpp"),"-o",str(binary)],check=True)
            subprocess.run([str(binary),"--check-torus"],check=True)
            tasks=[pool.submit(sample,binary,i,j) for j in range(CHAINS) for i in range(len(SETTINGS))]
            for n,task in enumerate(as_completed(tasks),1):
                rows.extend(task.result())
                if n%10==0: print("Completed",n,"of",len(tasks),"periodic pairs",flush=True)
        rows.sort(key=lambda r:(SETTINGS.index((r["m"],r["spacing"])),r["chain"],int(r["quarter"])))
        save_histogram(path,rows)
    write_table(OUTPUT/"torus-estimate.csv",summarize(rows))
