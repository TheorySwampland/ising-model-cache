# /// script
# dependencies = ["numpy","scipy"]
# ///
"""Check the product-mask analysis, and obtain joint binomial intervals for the two short thresholds."""
import csv
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.special import betaincinv

p=Path(__file__).with_name("chain-contact-probe.py")
s=importlib.util.spec_from_file_location("chain_contact",p)
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
FIELDS=("interval","odd","integer","with_vacuum")
widths=[len(m.window(i,"middle-internal")) for i in range(3)]
total_intervals=4*(len(FIELDS)*sum((1<<d)-1 for d in widths)+(len(FIELDS)-1)*sum(widths))
tail=.05/(2*total_intervals)

def binomial(h,n):
    lo=0. if h==0 else betaincinv(h,n-h+1,tail)
    hi=1. if h==n else betaincinv(h+1,n-h,1-tail)
    return max(0.,np.nextafter(lo,-np.inf)),min(1.,np.nextafter(hi,np.inf))

def intersect_bounds(ah,bh,n):
    # For at least one common site, independence is between arms only.
    lo=hi=0.
    masks=np.arange(len(ah))
    for r in range(1,len(ah)):
        containing=(masks&r)==r
        a,b=binomial(int(ah[containing].sum()),n),binomial(int(bh[containing].sum()),n)
        if r.bit_count()%2:
            lo+=a[0]*b[0];hi+=a[1]*b[1]
        else:
            lo-=a[1]*b[1];hi-=a[0]*b[0]
    return max(0.,lo),min(1.,hi)

def missed_candidate_upper(interval,root,n):
    """A failed candidate is missing from at least one of the two rooted masks."""
    indices=np.arange(interval.shape[1]);bound=0.
    for v in range((len(indices)).bit_length()-1):
        yes=(indices&(1<<v))!=0
        ai,bi=interval[:,yes].sum(axis=1)
        ao,bo=root[:,yes].sum(axis=1)
        bound+=(binomial(int(ai-ao),n)[1]*binomial(int(bi),n)[1]
                +binomial(int(ao),n)[1]*binomial(int(bi-bo),n)[1])
    return bound

def main():
    summary=list(csv.DictReader(m.path("summary.csv").open()));results=[]
    audit={"binomial_count":total_intervals,"individual_one_tail":tail,"geometry":[]}
    for i,name in enumerate(m.SCENARIOS):
        data=np.load(m.path(name+".npz"));n=int(data["size"]);a=data["middle-internal"]
        for k in range(2):
            hist={field:a[:,:,k,m.FIELDS.index(field)].sum(axis=1) for field in FIELDS}
            fields={field:intersect_bounds(*h,n) for field,h in hist.items()}
            C=fields["interval"]
            for field,bounds in fields.items():
                lower=1. if field=="interval" else max(bounds[0]/C[1],
                    1-missed_candidate_upper(hist["interval"],hist[field],n)/C[0])
                results.append(dict(case=name,heat_max=m.SELECT[k],stage=field,alpha_family=.05,
                    n_per_arm=n,prob_lo=bounds[0],prob_hi=bounds[1],
                    given_candidates_lo=lower,
                    given_candidates_hi=1. if field=="interval" else min(1.,bounds[1]/C[0])))
        # Independent direct pair loop on archived individual observations.
        sample=data["sample"].reshape(2,-1);table=m.mask_table(m.window(i,"middle-internal"))
        max_count_error=0
        for s in (1,1.5,2,4):
            a0,a1=(side[side["length"]<=s] for side in sample)
            ii=table[a0["mask"][:,1],None]&table[a1["mask"][:,1]][None,:]
            for name2 in m.JOINT:
                j=m.FIELDS.index(name2)+1
                aa,bb=table[a0["mask"][:,j]],table[a1["mask"][:,j]]
                count=int(((ii!=0)&((aa[:,None]&bb[None,:])!=0)).sum())
                D=1<<len(m.window(i,"middle-internal"))
                H=[np.bincount(table[t["mask"][:,1]]+D*v,minlength=D*D) for t,v in ((a0,aa),(a1,bb))]
                h=np.array([[A,np.zeros_like(A)] for A in H])
                actual=m.simultaneous(h,D)[0]
                max_count_error=max(max_count_error,abs(count-actual))
        assert max_count_error==0
        audit["geometry"].append(dict(case=name,n=n,direct_pair_error=int(max_count_error)))
    m.write("coverage.csv",results)
    baseline=list(csv.DictReader((m.OUT/"chain-contact-probe-base.strict.csv").open()))
    physical=[]
    for b in baseline:
        case={"long":"axial","short":"staggered"}[b["case"]]
        row=next(r for r in summary if r["case"]==case and r["window"]=="middle-internal" and r["heat_max"]=="physical")
        stage="with_vacuum" if b["kind"]=="integer_vacuum" else b["kind"]
        physical.append(dict(case=case,stage=stage,exact=float(b["hit"]),sample=float(row[stage]),
                     se=float(row[stage+"_se"]),z=(float(row[stage])-float(b["hit"]))/float(row[stage+"_se"])))
    m.write("baseline.csv",physical)
    audit["max_abs_z_vs_original"]=max(abs(r["z"]) for r in physical)
    m.path("audit.json").write_text(json.dumps(audit,indent=2)+"\n")
if __name__=="__main__":main()
