# /// script
# dependencies = ["numpy","scipy"]
# ///
"""Actual short-span four-point contributions and policy comparisons on matched, smaller foreground samples."""
import argparse,importlib.util,math,sys
from pathlib import Path
import numpy as np
from scipy.stats import t
p=Path(__file__).with_name("forest-policy-probe-summary.py");sp=importlib.util.spec_from_file_location("forest_summary",p);base=importlib.util.module_from_spec(sp);sys.modules[sp.name]=base;sp.loader.exec_module(base)
def describe(mat,n,chi):
    mean,v2,d,span,switches,ktr=np.moveaxis(mat,-1,0)
    var=(v2-mean**2)*n/(n-1)
    return dict(conditional_portion=span/chi**2,fraction_of_leaf=span/d,
                fluctuation_penalty=3*var/chi**2,local_lower=(span-3*var)/chi**2,
                smooth_switches=switches,smooth_transmitted=ktr)
def mixed_values(y,n,chi):
    a,b,c,d,alt,ab,csq,fa,fb,fc,f4,fab,fcc=np.moveaxis(y,-1,0)
    correction=n/(n-1)*(ab-a*b+2*(csq-c*c))
    pure=fa*fb+2*fc*fc-f4-((fab-fa*fb)+2*(fcc-fc*fc))/(n-1)
    return dict(leaf_cross_deficit=d/chi**2,alternating_cross_deficit=alt/chi**2,
                alternating_share=alt/d,mixed_correction=correction/chi**2,
                mixed_net=(d-correction)/chi**2,alternating_original_lower=(alt-correction)/chi**2,direct_FK_mixed=pure/chi**2,
                net_minus_direct=(d-correction-pure)/chi**2,
                cross_correlation=c/chi,direct_cross=fc/chi)
def main(sides):
    rows=[];mixed=[]
    for L in sides:
        main=base.read_leaf(L);extra=base.read_leaf(L,True);ref=base.reference(L)[:,0];nr=len(ref);chi=ref.mean()
        for policy,data in extra.items():
            n=len(data["v"]);rdel=(nr*chi-ref)/(nr-1)
            assert np.max(data["kernel_check"])<2e-9
            if policy in main:
                for k in ("q_m2","q_m4","v","q4","d","cross","ktr","comparisons"):
                    assert np.array_equal(data[k],main[policy][k][:n]),(L,policy,k)
            keys=("va","vb","cross","d22","alt22")
            qa,qb,qc=(data[k] for k in ("fk_va","fk_vb","fk_c"))
            ym=np.column_stack([*[data[k] for k in keys],data["va"]*data["vb"],data["cross"]**2,
                                qa,qb,qc,data["fk_m22"],qa*qb,qc**2])
            mm=ym.mean(0);vall=mixed_values(mm,n,chi)
            mrow,mdf=base.pack(dict(L=L,policy=policy,foregrounds=n),vall,[(n,mixed_values((n*mm-ym)/(n-1),n-1,chi)),
                        (nr,mixed_values(mm,n,rdel))])
            k="alternating_original_lower";mrow["alternating_lower95"]=vall[k]-t.ppf(.95,mdf[k])*mrow[k+"_se"]
            mrow["alternating_lower95_grid"]=vall[k]-t.ppf(1-.05/(4*len(sides)),mdf[k])*mrow[k+"_se"]
            assert np.max(data["alt22"]-data["d22"])<1e-9
            mixed.append(mrow)
            for span,key in ((.5,"dspan05"),(1.,"dspan1"),(2.,"dspan2"),(4.,"dspan4")):
                y=np.column_stack([data["v"],data["v"]**2,data["d"],data[key],data["smooth_switch"],data["smooth_ktr"]]);mu=y.mean(0)
                assert np.min(data["d"]-data[key])>-1.e-8 and np.min(data[key])>=0
                whole=describe(mu,n,chi);fg=describe((n*mu-y)/(n-1),n-1,chi);rf=describe(mu,n,rdel)
                row,df=base.pack(dict(L=L,policy=policy,foregrounds=n,thermal_span=span),whole,[(n,fg),(nr,rf)])
                row["local_lower95"]=whole["local_lower"]-t.ppf(.95,df["local_lower"])*row["local_lower_se"]
                row["local_lower95_grid"]=whole["local_lower"]-t.ppf(1-.05/(16*len(sides)),df["local_lower"])*row["local_lower_se"]
                row["max_whole_kernel_error"]=np.max(data["kernel_check"])
                rows.append(row)
    base.save("detail.csv",rows);base.save("mixed.csv",mixed)
if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("--sides",nargs="+",type=int);args=a.parse_args()
    main(args.sides or sorted(int(p.name.split("-L")[-1].split(".")[0]) for p in base.ROOT.glob("output/forest-policy-probe.deep-L*.csv.gz") if "partial" not in p.name))
