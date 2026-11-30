"""Separate a fixed-input wall change from the changes of disorder and normalization."""
import argparse
from collections import defaultdict
import csv
import gzip
import math
from pathlib import Path
import random
import runpy
from statistics import covariance, fmean, median, stdev, variance


HERE=Path(__file__).resolve().parent
VOLUME=runpy.run_path(str(HERE/"lobe-volume.py"))
BASE=VOLUME["BASE"]
ORDER=("fixed_input_wall","field_retuning","magnetization_normalization")


def thermal_tables(path):
    cache=defaultdict(lambda:defaultdict(lambda:defaultdict(lambda:defaultdict(list))))
    with gzip.open(path,"rt",newline="") as f:
        for row in csv.DictReader(f):
            v,j,i,k,c=map(int,(row["variant"],row["rect"],row["left"],row["right"],row["chain"]))
            offset=20100000+4*j
            old=cache[v][j][i,k][c]
            if (int(row["H"])!=28 or int(row["radius"])!=20 or row["stage"]!="production" or
                int(row["thin"])!=VOLUME["THIN"] or int(row["left_seed"])!=BASE["FIELD_SEED"]+offset+i or
                int(row["right_seed"])!=BASE["FIELD_SEED"]+offset+2+k or
                int(row["chain_seed_base"])!=BASE["HEAT_SEED"]+8*(offset+2*i+k) or
                int(row["block"])!=(len(old) if v<=0 else -1)):
                raise ValueError("invalid paired field or block identity")
            old.append(tuple(float(row[key]) for key in ("U_left","U_right","w","w2",*BASE["NAMES"])))
    if set(cache)!=set(range(-1,13)):
        raise ValueError("paired archive is missing a calibration")
    return cache


def one(chains):
    return BASE["cumul"]([BASE["normal"](chains[c]) for c in range(4)])


def corrected(chains):
    moments=[]
    for c in range(4):
        blocks=chains[c]
        point=BASE["normal"](blocks)
        leave=[BASE["normal"](blocks[:i]+blocks[i+1:]) for i in range(len(blocks))]
        moments.append([len(blocks)*value-(len(blocks)-1)*fmean(q[j] for q in leave) for j,value in enumerate(point)])
    return BASE["cumul"](moments)


def sparse_stats(cache):
    result={}; diagnostics={}
    for v,rects in sorted(cache.items()):
        vals=[]; quality=[]; chain_quality=[]; half_changes=[]; jack_changes=[]
        for j,cs in sorted(rects.items()):
            if len(cs)!=4 or any(set(ch)!=set(range(4)) or
                  any(len(x)!=(8 if v<=0 else 1) for x in ch.values()) for ch in cs.values()):
                raise ValueError("incomplete sparse rectangle")
            cells={ik:one(ch) for ik,ch in cs.items()}
            vals.append(fmean(cells.values()))
            if v<=0:
                shifts=[]; corrections=[]
                for ik,ch in cs.items():
                    raw=[q for c in range(4) for q in ch[c]]
                    quality.append(fmean(q[2] for q in raw)**2/fmean(q[3] for q in raw))
                    chain_quality.extend(fmean(q[2] for q in blocks)**2/fmean(q[3] for q in blocks)
                                         for blocks in ch.values())
                    halves=[one({c:ch[c][a:b] for c in range(4)}) for a,b in ((0,4),(4,8))]
                    shifts.append(halves[1]-halves[0])
                    corrections.append(corrected(ch)-cells[ik])
                half_changes.append(fmean(shifts));jack_changes.append(fmean(corrections))
        result[v]=vals
        if v<=0: diagnostics[v]=(quality,half_changes,jack_changes,chain_quality)
    return result,diagnostics


def external_check(cache,old_data,new_data,lam):
    old_index={tuple(x):i for i,x in old_data[3].items()}
    q={tuple(x):new_data[0][0][j]/old_data[0][0][old_index[tuple(x)]] for j,x in new_data[3].items()}
    ratios=[]
    for x in range(-28,29):
        for y in range(-28,29):
            for z in range(-28,29):
                k=(abs(x),max(abs(y),abs(z)),min(abs(y),abs(z)))
                if k in q: ratios.append(q[k])
    half=len(ratios)//2
    log_prefactor=sum(map(math.log,ratios))/2
    weights=[];clusters=[];controlled=[]
    for j,cs in sorted(cache[-1].items()):
        offset=20100000+4*j
        left=[];right=[]
        for k in range(2):
            gl=random.Random(BASE["FIELD_SEED"]+offset+k)
            gr=random.Random(BASE["FIELD_SEED"]+offset+2+k)
            left.append(sum((1-q)*gl.gauss(0,1)**2 for q in ratios[:half])/2)
            right.append(sum((1-q)*gr.gauss(0,1)**2 for q in ratios[half:])/2)
        quad=[];contribution=[]
        for (i,k),chains in cs.items():
            r=math.exp(log_prefactor+left[i]+right[k])
            quad.append(r);contribution.append(-.0045+r*(lam*one(chains)+.0045))
        weights.extend(quad);clusters.append(fmean(quad));controlled.append(fmean(contribution))
    ess=lambda x:fmean(x)**2/fmean(y*y for y in x)
    print(f"outer Gaussian likelihood: mean={fmean(weights):.7f}, max={max(weights):.7f}, "
          f"empirical field/rectangle ESS fractions={ess(weights):.7f}/{ess(clusters):.7f}, "
          f"fixed-control estimate={fmean(controlled):.8f} ({stdev(controlled)/math.sqrt(len(controlled)):.8f})")


def report(cal,primary,fixed):
    old_design=BASE["VOLUME"]["BOXES"][20]
    old_data=BASE["VOLUME"]["read_cal"](old_design,old_design.archive(".cal.csv"))
    new_data=VOLUME["table"](cal,20)
    old=BASE["read"](BASE["output"](20,"production"))[0]
    new=VOLUME["controlled_values"](primary)[0]
    cache=thermal_tables(fixed)
    sparse,diagnostic=sparse_stats(cache)
    lam=(new_data[1][0]/old_data[1][0])**2
    full=[x["controlled_direct"] for x in new[0]]
    a=[x["direct"] for x in old[0]]
    matched,old_target=sparse[-1],sparse[0]
    if not len(full)==len(matched)==len(old_target): raise ValueError("different production fields")
    fixed_vec=[lam*(b-s)+o for b,s,o in zip(full,matched,old_target,strict=True)]
    w_vec=[lam*s-o for s,o in zip(matched,old_target,strict=True)]
    n_vec=[(1-lam)*b for b in full]
    vecs=(fixed_vec,w_vec,n_vec)
    point=[fmean(fixed_vec)-fmean(a),fmean(w_vec),fmean(n_vec)]
    old_cal=[[] for _ in ORDER]; new_cal=[[] for _ in ORDER]
    for v in range(1,13):
        lv=(new_data[1][0]/old_data[1][v])**2
        ov=fmean(sparse[v]);av=fmean(x["direct"] for x in old[v])
        bv=fmean(full);sv=fmean(matched)
        for dest,y in zip(old_cal,(lv*(bv-sv)+ov-av,lv*sv-ov,(1-lv)*bv),strict=True): dest.append(y)
        lv=(new_data[1][v]/old_data[1][0])**2
        bv=fmean(x["controlled_direct"] for x in new[v]);fv=fmean(fixed_vec)
        for dest,y in zip(new_cal,(point[0],lv*bv-fv,(1-lv)*bv),strict=True): dest.append(y)
    def cov_parts(i,j):
        p=covariance(vecs[i],vecs[j])/len(full)+(variance(a)/len(a) if i==j==0 else 0.)
        c=VOLUME["jack_cov"](old_cal[i],old_cal[j])+VOLUME["jack_cov"](new_cal[i],new_cal[j])
        return p,c
    for i,key in enumerate(ORDER):
        p,c=cov_parts(i,i)
        print(f"{key}: difference={point[i]:.8f}, production_se={math.sqrt(p):.8f}, "
              f"calibration_se={math.sqrt(c):.8f}, total_se={math.sqrt(p+c):.8f}")
    print(f"fixed-input theta={fmean(fixed_vec):.8f}; components sum={sum(point):.8f}; "
          f"self-calibrated difference={fmean(full)-fmean(a):.8f}")
    p1,c1=cov_parts(1,1);p2,c2=cov_parts(2,2);p12,c12=cov_parts(1,2)
    print(f"combined retuning: difference={point[1]+point[2]:.8f}, "
          f"total_se={math.sqrt(p1+c1+p2+c2+2*(p12+c12)):.8f}")
    def strength(data,v):
        return sum(n*data[0][v][j] for j,(n,b) in data[2].items())
    wa,wb=strength(old_data,0),strength(new_data,0)
    sixth=-2*point[1]/(wa-wb)
    sixth_cal=math.hypot(VOLUME["BILAYER"]["jack"](
        [-2*x/(strength(old_data,v)-wb) for v,x in enumerate(old_cal[1],1)]),
        VOLUME["BILAYER"]["jack"]([-2*x/(wa-strength(new_data,v)) for v,x in enumerate(new_cal[1],1)]))
    sixth_prod=2*math.sqrt(p1)/(wa-wb)
    print(f"positive-weight repeated-site sixth cumulant: {sixth:.8f}, production_se={sixth_prod:.8f}, "
          f"calibration_se={sixth_cal:.8f}, total_se={math.hypot(sixth_prod,sixth_cal):.8f}")
    for i,j in ((0,1),(0,2),(1,2)):
        p,c=cov_parts(i,j)
        print(f"component covariance {ORDER[i]}/{ORDER[j]}: production={p:.10g} calibration={c:.10g}")
    quality,half,jack,chain_quality=diagnostic[0]
    half=[x-lam*y for x,y in zip(half,diagnostic[-1][1],strict=True)]
    jack=[x-lam*y for x,y in zip(jack,diagnostic[-1][2],strict=True)]
    log_groups=[fmean(-math.log(y) for y in quality[j:j+4]) for j in range(0,len(quality),4)]
    print(f"physical FK weight: mean log R2={fmean(log_groups):.7f} ({stdev(log_groups)/math.sqrt(len(log_groups)):.7f}), "
          f"field ESS min/median/mean={min(quality):.6f}/{median(quality):.6f}/{fmean(quality):.6f}, "
          f"individual-chain ESS min/median={min(chain_quality):.6f}/{median(chain_quality):.6f}")
    print(f"old-minus-new matched correction late/early shift={fmean(half):.8f} "
          f"({stdev(half)/math.sqrt(len(half)):.8f}); ratio block jackknife shift={fmean(jack):.8f} "
          f"({stdev(jack)/math.sqrt(len(jack)):.8f})")
    external_check(cache,old_data,new_data,lam)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cal",type=Path,default=VOLUME["CAL"])
    p.add_argument("--raw",type=Path,default=VOLUME["output"](20,"production"))
    p.add_argument("--fixed",type=Path,default=VOLUME["FIXED"])
    args=p.parse_args()
    report(args.cal,args.raw,args.fixed)
