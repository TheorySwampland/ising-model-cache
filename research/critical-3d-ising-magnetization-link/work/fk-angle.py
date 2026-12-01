"""Measure the angular deficit on actual critical FK partitions and paired recolorings."""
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

SETTINGS=[("free",2),("free",4),("free",6),("torus",6)]
SMOOTH_SETTINGS=[("free",4),("free",6),("free",8)]
CONFIRM_SETTINGS=[("free",8),("free",10)]
PANELS={"angle":SETTINGS,"smooth":SMOOTH_SETTINGS,"certificate":CONFIRM_SETTINGS,"fourth":CONFIRM_SETTINGS}
SEEDS={"angle":241700063,"smooth":287900081,"certificate":323500087,"fourth":323500087}
INFO={"boundary","s","chain","seed","cold","quarter","x","y","z","global2_sum"}


def sample(binary,setting,chain,stage):
    b,s=PANELS[stage][setting]
    seed=SEEDS[stage]+100003*setting+673*chain
    args=["nice","-n","15",str(binary),b,str(s),str(seed),str(chain%2)]
    if stage!="angle": args.append(stage)
    data=subprocess.check_output(args,text=True)
    rows=list(csv.DictReader(io.StringIO(data)))
    if len(rows)!=108: raise ValueError("incomplete FK run")
    return [dict(boundary=b,s=s,chain=chain,seed=seed,cold=chain%2,**row) for row in rows]


def angle(r):
    if not -1e-12 <= r <= 1+1e-12: raise ValueError("invalid unconditional correlation")
    return math.acos(max(-1,min(1,r)))/math.pi


def estimates(points):
    locations=[]
    for site,row in points.items():
        c={k:v/row["graphs"] for k,v in row.items()}
        A,B,S=c["var_x"],c["var_y"],c["cov"]
        norm=math.sqrt(A*B)
        rho=S/norm
        p0=angle(rho)
        all_g,one,binary=c["all_g"],c["one_g"],c["binary"]
        geometry=p0-all_g
        remaining=all_g-one
        selected=one-binary
        total=p0-binary
        if abs(total-geometry-remaining-selected)>2e-13: raise ValueError("angular decomposition")
        weighted_r=S/c["norm_product"]
        jensen=angle(c["correlation"])-all_g
        amplitude=angle(weighted_r)-angle(c["correlation"])
        imbalance=p0-angle(weighted_r)
        if min(jensen,imbalance)<-2e-10 or abs(geometry-jensen-amplitude-imbalance)>2e-10:
            raise ValueError("geometry decomposition")
        # The same positive factor standardizes all three triangle observations at a location.
        d=math.sqrt(norm)
        w0=math.sqrt(2/math.pi)*(math.sqrt(A)+math.sqrt(B)-math.sqrt(A+B+2*S))/d
        wg,wb=c["weighted_g"]/d,c["weighted_binary"]/d
        spin=c["spin_flip"]
        direct=angle(c["spin_xy"]/math.sqrt(c["spin_xx"]*c["spin_yy"]))-spin
        out=dict(rho=rho,prediction=p0,all_gaussian=all_g,one_gaussian=one,binary=binary,
                 total=total,geometry=geometry,color=all_g-binary,other_color=remaining,selected=selected,
                 after_one=p0-one,decisive=c["decisive"],decisive_gain=c["decisive_gain"],
                 selected_else=selected-c["decisive_gain"],share=c["common_share"],majority=c["majority"],
                 majority_color=c["majority_color"],minority_color=all_g-binary-c["majority_color"],
                 majority_one=c["majority_one"],minority_one=selected-c["majority_one"],
                 jensen=jensen,size_bias=amplitude,norm_imbalance=imbalance,
                 weighted_prediction=w0,weighted_binary=wb,weighted_total=w0-wb,
                 weighted_geometry=w0-wg,weighted_color=wg-wb,spin_p=spin,spin_minus_binary=spin-binary,
                 spin_total=direct,spin_total_minus_fk=direct-total,zero=c["zero"],spin_zero=c["spin_zero"])
        for key in ("one","8","32","128"):
            out["upper_"+key]=c["bound_"+key]
            out["floor_"+key]=p0-c["bound_"+key]
        for key in ("8","32","128"): out["full_"+key]=c["full_"+key]
        locations.append((site,out))
    center=dict(locations)[(0,0,0)]
    full={k:statistics.fmean(d[k] for _,d in locations) for k in center}
    for k in ("total","geometry","color","other_color","selected"):
        full["center_"+k]=center[k]
    return full


def smooth_estimates(points):
    locations=[]
    for site,row in points.items():
        c={k:v/row["graphs"] for k,v in row.items()}
        a,b,s=c["var_x"],c["var_y"],c["cov"]
        tau=c["tau"]
        p0=angle(s/math.sqrt((a+tau*tau)*(b+tau*tau)))
        out=dict(prediction=p0,raw=c["soft_binary"],raw_spin=c["soft_spin"],total=p0-c["soft_binary"],
                 hard_total=angle(s/math.sqrt(a*b))-c["hard_binary"],tau=tau,
                 noise_to_rms=tau/(a*b)**.25,spin_minus_binary=c["soft_spin"]-c["soft_binary"])
        for j in (1,8,32,128):
            p=c[f"hybrid_{j}"]; err=c[f"error_{j}"]; coarse=c[f"coarse_{j}"]
            if err>coarse+1e-10: raise ValueError("smoothing bound larger than crude fourth bound")
            out.update({f"hybrid_{j}":p, f"hybrid_defect_{j}":p0-p, f"error_{j}":err,
                        f"coarse_{j}":coarse, f"lower_{j}":p0-p-err, f"upper_{j}":p0-p+err,
                        f"coarse_lower_{j}":p0-p-coarse, f"model_minus_raw_{j}":p-c["soft_binary"],
                        f"tail_{j}":c[f"tail_{j}"],f"full_{j}":c[f"full_{j}"]})
            if f"finite_{j}" in c:
                budget=c[f"finite_{j}"]
                if budget+1e-10<err: raise ValueError("invalid finite-summary budget")
                out.update({f"finite_error_{j}":budget,f"finite_lower_{j}":p0-p-budget,f"finite_upper_{j}":p0-p+budget})
        locations.append((site,out))
    center=dict(locations)[(0,0,0)]
    full={k:statistics.fmean(d[k] for _,d in locations) for k in center}
    for k in ("total","lower_32","upper_32","lower_128"): full["center_"+k]=center[k]
    if "finite_lower_32" in center: full["center_finite_lower_32"]=center["finite_lower_32"]
    return full


def fourth_estimates(points,noise_variance):
    readings=[]
    for data in points.values():
        c={k:v/data["graphs"] for k,v in data.items()}
        a,b,s=c["var_x"],c["var_y"],c["cov"]
        variance_cost=3*(c["a_sq"]-a*a)
        mixed_cost=c["ab"]-a*b+2*(c["s_sq"]-s*s)
        out={}
        for suffix in ("sum","1","8","32"):
            pure=2*c["x4_"+suffix]-variance_cost
            mixed=2*c["xxyy_"+suffix]-mixed_cost
            out["binder_"+suffix]=pure/(a*a)
            out["mixed_"+suffix]=mixed/(a*b)
            out["smooth_mixed_"+suffix]=mixed/((a+noise_variance)*(b+noise_variance))
        x,y,xy=c["spin_x2"],c["spin_y2"],c["spin_xy"]
        out["spin_binder"]=3-c["spin_x4"]/(x*x)
        out["spin_mixed"]=(x*y+2*xy*xy-c["spin_xxyy"])/(x*y)
        out["spin_minus_fk_binder"]=out["spin_binder"]-out["binder_sum"]
        out["spin_minus_fk_mixed"]=out["spin_mixed"]-out["mixed_sum"]
        for metric in ("binder","mixed","smooth_mixed"):
            vals=[out[metric+"_"+s] for s in ("1","8","32","sum")]
            if any(v>w+1e-11 for v,w in zip(vals,vals[1:])):
                raise ValueError("fourth moment head exceeds the full deficit")
        readings.append(out)
    return {k:statistics.fmean(c[k] for c in readings) for k in readings[0]}


def check_replay(rows):
    # Color and bond streams are independent. Compare every spatial and temporal
    # cohort with the original production panel before accepting this replay.
    keys=("boundary","s","chain","seed","cold","quarter","x","y","z","graphs",
          "global2_sum","var_x","var_y","cov")
    with gzip.open(OUTPUT/"fk-certificate.csv.gz","rt") as stream:
        original=list(csv.DictReader(stream))
    if len(original)!=len(rows) or any(a[k]!=str(b[k]) for a,b in zip(original,rows) for k in keys):
        raise ValueError("fourth-moment replay differs from the angular sampling panel")


def collect(rows,per_quarter):
    by=defaultdict(lambda:defaultdict(lambda:defaultdict(float)))
    seen=set()
    for r in rows:
        group=(r["boundary"],int(r["s"]),int(r["chain"]))
        site=tuple(int(r[k]) for k in ("x","y","z"))
        quarter=int(r["quarter"])
        if (group,site,quarter) in seen or int(r["graphs"])!=per_quarter or quarter not in range(4):
            raise ValueError("repeated or incomplete FK panel")
        seen.add((group,site,quarter))
        c=by[group][site]
        for k,v in r.items():
            if k not in INFO: c[k]+=float(v)
    return by


def combine(parts):
    return {site:{k:sum(p[site][k] for p in parts) for k in c} for site,c in parts[0].items()}


def summarize(rows,stage="angle"):
    smooth=stage!="angle"
    records=192 if smooth else 256
    parts=collect(rows,records//4)
    out=[]
    for b,s in PANELS[stage]:
        if stage=="fourth":
            def measure(pts): return fourth_estimates(pts,.16**2/s)
        else:
            measure=smooth_estimates if smooth else estimates
        chains=[parts[(b,s,j)] for j in range(CHAINS)]
        if any(len(c)!=27 or any(r["graphs"]!=records for r in c.values()) for c in chains):
            raise ValueError("missing FK chain or position")
        sums=combine(chains)
        full=measure(sums)
        loo=[measure({site:{k:v-c[site][k] for k,v in row.items()} for site,row in sums.items()}) for c in chains]
        for k,value in full.items():
            se=statistics.stdev(part[k] for part in loo)*(CHAINS-1)/math.sqrt(CHAINS)
            out.append(dict(boundary=b,L=14*s,s=s,observable=k,estimate=value,se=se,
                            low=value-T975*se if se else "",high=value+T975*se if se else ""))
    return out


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs",type=int,default=3)
    parser.add_argument("--summarize-only",action="store_true")
    parser.add_argument("--stage",choices=tuple(PANELS),default="angle")
    args=parser.parse_args()
    name="fk-"+args.stage
    settings=PANELS[args.stage]
    table=OUTPUT/(name+".csv.gz")
    if args.summarize_only:
        with gzip.open(table,"rt") as stream: rows=list(csv.DictReader(stream))
        if args.stage=="fourth": check_replay(rows)
    else:
        rows=[]
        with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(max_workers=args.jobs) as pool:
            binary=Path(tmp)/"fk-angle"
            subprocess.run(["c++","-std=c++17","-O3",str(UNIT/"work/fk-angle.cpp"),"-o",str(binary)],check=True)
            subprocess.run([str(binary),"--check"],check=True)
            tasks=[pool.submit(sample,binary,i,j,args.stage) for j in range(CHAINS) for i in range(len(settings))]
            for n,task in enumerate(as_completed(tasks),1):
                rows.extend(task.result())
                if n%8==0: print("Completed",n,"of",len(tasks),"independent FK chains",flush=True)
        rows.sort(key=lambda r:(settings.index((r["boundary"],r["s"])),r["chain"],int(r["quarter"]),
                                int(r["z"]),int(r["y"]),int(r["x"])))
        if args.stage=="fourth": check_replay(rows)
        save_histogram(table,rows)
    write_table(OUTPUT/(name+"-estimate.csv"),summarize(rows,args.stage))
