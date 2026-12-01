"""Compare central, positionwise magnetic sign probabilities in free and periodic cubes."""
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
from pilot import CHAINS, T975, OUTPUT, UNIT, write_table
from window import save_histogram

BOUNDARIES=("torus","free")
FIELDS=("n","xx","yy","xy","raw","mix","raw_zero","mix_zero")


def sample(binary,b,pair):
    seed=201300067+100003*b+673*pair
    boundary=BOUNDARIES[b]
    data=subprocess.check_output(["nice","-n","15",str(binary),boundary,str(seed),str(pair%2)],text=True)
    rows=list(csv.DictReader(io.StringIO(data)))
    if len(rows)!=500: raise ValueError("incomplete central panel")
    return [dict(boundary=boundary,pair=pair,seed=seed,cold=pair%2,**r) for r in rows]


def estimates(points):
    readings=[]
    for pos,c in points.items():
        rho=c["xy"]/math.sqrt(c["xx"]*c["yy"])
        if abs(rho)>1+1e-12: raise ValueError("invalid correlation")
        prediction=math.acos(max(-1,min(1,rho)))/math.pi
        raw,mix=c["raw"]/c["n"],c["mix"]/c["n"]
        readings.append((pos,dict(rho=rho,prediction=prediction,raw=raw,mix=mix,raw_defect=raw-prediction,
                                  mix_defect=mix-prediction,delta=mix-raw,
                                  raw_zero=c["raw_zero"]/c["n"],mix_zero=c["mix_zero"]/c["n"])))
    center=dict(readings)[(0,0,0)]
    out={key:statistics.fmean(r[key] for pos,r in readings) for key in center}
    out.update({"center_"+k:v for k,v in center.items()})
    return out


def summarize(rows):
    by=defaultdict(lambda:defaultdict(lambda:dict.fromkeys(FIELDS,0.0)))
    seen=set()
    for r in rows:
        boundary,pair=r["boundary"],int(r["pair"])
        site=tuple(int(r[k]) for k in ("x","y","z"))
        quarter=int(r["quarter"])
        if (boundary,pair,site,quarter) in seen or int(r["n"])!=256 or quarter not in range(4):
            raise ValueError("duplicate or incomplete observation")
        seen.add((boundary,pair,site,quarter))
        c=by[(boundary,pair)][site]
        for key in FIELDS: c[key]+=float(r[key])
    output=[]; summary={}
    def append(label,k,v,se):
        output.append(dict(boundary=label,observable=k,estimate=v,se=se,
                           low=v-T975*se if se else "",high=v+T975*se if se else ""))
    for b in BOUNDARIES:
        parts=[by[(b,p)] for p in range(CHAINS)]
        if any(len(c)!=125 or any(v["n"]!=1024 for v in c.values()) for c in parts):
            raise ValueError("missing sites or samples")
        total={site:{k:sum(c[site][k] for c in parts) for k in FIELDS} for site in parts[0]}
        full=estimates(total)
        loo=[estimates({site:{k:v[k]-p[site][k] for k in FIELDS} for site,v in total.items()}) for p in parts]
        for k,value in full.items():
            se=statistics.stdev(r[k] for r in loo)*(CHAINS-1)/math.sqrt(CHAINS)
            append(b,k,value,se); summary[(b,k)]=(value,se)
    for k in ("raw_defect","mix_defect","delta","center_raw_defect"):
        a,sa=summary[("free",k)]; b,sb=summary[("torus",k)]
        append("free_minus_torus",k,a-b,math.hypot(sa,sb))
    return output


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs",type=int,default=3)
    parser.add_argument("--summarize-only",action="store_true")
    args=parser.parse_args()
    table=OUTPUT/"central.csv.gz"
    if args.summarize_only:
        with gzip.open(table,"rt") as stream: rows=list(csv.DictReader(stream))
    else:
        rows=[]
        with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(max_workers=args.jobs) as pool:
            binary=Path(tmp)/"central-probe"
            subprocess.run(["c++","-std=c++17","-O3",str(UNIT/"work/central-probe.cpp"),"-o",str(binary)],check=True)
            jobs=[pool.submit(sample,binary,b,p) for p in range(CHAINS) for b in range(2)]
            for i,job in enumerate(as_completed(jobs),1):
                rows.extend(job.result())
                if i%8==0: print("Completed",i,"of",len(jobs),"central pairs",flush=True)
        rows.sort(key=lambda r:(BOUNDARIES.index(r["boundary"]),r["pair"],int(r["quarter"]),
                                int(r["z"]),int(r["y"]),int(r["x"])))
        save_histogram(table,rows)
    write_table(OUTPUT/"central-estimate.csv",summarize(rows))
