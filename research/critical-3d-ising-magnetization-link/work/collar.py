"""Measure persistence under a fixed magnetic collar in a crossed scale/box design."""
import argparse
import csv
import io
import math
import statistics
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.dont_write_bytecode = True
from pilot import CHAINS, T975, OUTPUT, UNIT, write_table

SETTINGS = [("ising",14,2), ("ising",14,4), ("ising",20,2), ("ising",20,4), ("gaussian",14,2)]
RECORDS, PLACES = 384, 4
COUNTS = ("base","inner","outer","half","whole","hit_half","hit_whole",
          "sum_half","sum_whole","rough_half","rough_whole")


def simulate(binary,setting,pair,detail):
    model,m,s=SETTINGS[setting]
    seed=(168900041 if detail else 136700033)+100003*setting+673*pair
    sw,warm,skip=(0,0,1) if model=="gaussian" else ((96,12000,16) if m*s>42 else (0,16000,16))
    args=[model,m,s,seed,pair%2,sw,warm,RECORDS,skip,PLACES]
    if detail: args.append("detail")
    data=subprocess.check_output(["nice","-n","15",str(binary),*map(str,args)],text=True)
    part=list(csv.DictReader(io.StringIO(data)))
    if len(part)!=8:
        raise ValueError("incomplete chain")
    return [dict(model=model,m=m,s=s,pair=pair,seed=seed,cold=pair%2,records=RECORDS//4,
                 placements=PLACES,sw=sw,warm=warm,skip=skip,**r) for r in part]


def local_estimates(c):
    out={}
    for law in ("raw","mix"):
        out[law+"_zero"]=c[(law,"local_zero")]/c[(law,"local_n")]
    for axis in "xyz":
        # Equal weighting of both copies and the normalized sum and difference
        # makes the two measured covariance matrices identical by polarization.
        rho=c[("raw","cov_"+axis)]/c[("raw","local_var")]
        gaussian=math.acos(max(-1,min(1,rho)))/math.pi
        out["rho_"+axis]=rho; out["prediction_"+axis]=gaussian
        for law in ("raw","mix"):
            p=c[(law,"flip_"+axis)]/c[(law,"local_n")]
            out[law+"_flip_"+axis]=p; out[law+"_defect_"+axis]=p-gaussian
        out["delta_flip_"+axis]=out["mix_flip_"+axis]-out["raw_flip_"+axis]
    return out


def summarize(rows,detail):
    metrics=COUNTS+(("relaxed_half","relaxed_inner","core_link") if detail else ())
    local_fields=("local_n","local_zero","local_var","cov_x","cov_y","cov_z","flip_x","flip_y","flip_z")
    grouped=defaultdict(list)
    for r in rows:
        grouped[(r["model"],int(r["m"]),int(r["s"]),int(r["pair"]))].append(r)
    means={}; local_counts={}
    for (*setting,pair),part in grouped.items():
        laws={}
        attrs=Counter()
        for law in ("raw","mix"):
            quarters=[r for r in part if r["law"]==law]
            if sorted(int(r["quarter"]) for r in quarters)!=list(range(4)):
                raise ValueError("incomplete quarters")
            counts=Counter()
            for r in quarters:
                if int(r["trials"])!=2*int(r["records"])*int(r["placements"]):
                    raise ValueError("incomplete windows")
                counts.update({k:int(r[k]) for k in (*metrics,"trials")})
                if detail:
                    attrs.update({(law,k):float(r[k]) for k in local_fields})
            values={k:counts[k]/counts["trials"] for k in metrics}
            for k in ("sum_half","sum_whole"):
                values[k]/=2  # Average over the two colors.
            for k in ("rough_half","rough_whole"):
                values[k]/=729
            laws[law]=values
        v={law+"_"+k:value for law,d in laws.items() for k,value in d.items()}
        v.update({"delta_"+k:laws["mix"][k]-laws["raw"][k] for k in metrics})
        means[(*setting,pair)]=v
        local_counts[(*setting,pair)]=attrs
    result=[]
    primary={}
    for setting in ([SETTINGS[i] for i in (0,3,4)] if detail else SETTINGS):
        pairs=[means[(*setting,p)] for p in range(CHAINS)]
        for k in pairs[0]:
            vals=[v[k] for v in pairs]
            value=statistics.fmean(vals)
            se=statistics.stdev(vals)/math.sqrt(CHAINS)
            if k=="delta_half":
                primary[setting]=value,se
            result.append(interval(*setting,"",k,value,se))
        if detail:
            cells=[local_counts[(*setting,p)] for p in range(CHAINS)]
            total={k:sum(c[k] for c in cells) for k in cells[0]}
            full=local_estimates(total)
            loo=[local_estimates({k:total[k]-c[k] for k in total}) for c in cells]
            for k,value in full.items():
                se=statistics.stdev(r[k] for r in loo)*(CHAINS-1)/math.sqrt(CHAINS)
                result.append(interval(*setting,"",k,value,se))
    if detail:
        return result
    comparisons=[
        ("s4_minus_s2_m14",[(1,1),(0,-1)]), ("s4_minus_s2_m20",[(3,1),(2,-1)]),
        ("m20_minus_m14_s2",[(2,1),(0,-1)]), ("m20_minus_m14_s4",[(3,1),(1,-1)]),
        ("interaction",[(3,1),(2,-1),(1,-1),(0,1)]),
    ]
    for label,terms in comparisons:
        value=sum(weight*primary[SETTINGS[i]][0] for i,weight in terms)
        se=math.sqrt(sum((weight*primary[SETTINGS[i]][1])**2 for i,weight in terms))
        result.append(interval("ising","","",label,"delta_half",value,se))
    return result


def interval(model,m,s,contrast,metric,value,se):
    return dict(model=model,m=m,s=s,contrast=contrast,observable=metric,estimate=value,se=se,
                low=value-T975*se if se else "",high=value+T975*se if se else "")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs",type=int,default=3)
    parser.add_argument("--summarize-only",action="store_true")
    parser.add_argument("--stage",choices=("collar","detail"),default="collar")
    args=parser.parse_args()
    detail=args.stage=="detail"
    name="collar-detail" if detail else "collar"
    path=OUTPUT/(name+".csv")
    if args.summarize_only:
        with path.open() as stream:
            rows=list(csv.DictReader(stream))
    else:
        rows=[]
        with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(max_workers=args.jobs) as pool:
            binary=Path(tmp)/"collar-probe"
            subprocess.run(["c++","-std=c++17","-O3",str(UNIT/"work/collar-probe.cpp"),"-o",str(binary)],check=True)
            setting_ids=(0,3,4) if detail else range(len(SETTINGS))
            futures=[pool.submit(simulate,binary,i,p,detail) for p in range(CHAINS) for i in setting_ids]
            for n,job in enumerate(as_completed(futures),1):
                rows.extend(job.result())
                if n%10==0:
                    print("Completed",n,"of",len(futures),"independent pairs",flush=True)
        rows.sort(key=lambda r:(SETTINGS.index((r["model"],r["m"],r["s"])),r["pair"],int(r["quarter"]),r["law"]))
        write_table(path,rows)
    write_table(OUTPUT/(name+"-estimate.csv"),summarize(rows,detail))
