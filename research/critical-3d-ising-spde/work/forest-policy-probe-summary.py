# /// script
# dependencies = ["numpy","scipy"]
# ///
"""Paired, foreground-level inference for the complete reported chains and stationary reference."""
import argparse,csv,gzip,math
from pathlib import Path
import numpy as np
from scipy.stats import t as student
ROOT=Path(__file__).resolve().parents[1]
def file(s):return ROOT/"output"/f"forest-policy-probe.{s}"
def save(name,rows):
    if not rows:return
    with file(name).open("w") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def reference(L):
    with gzip.open(file(f"ref-L{L}.csv.gz"),"rt") as f:
        rows=list(csv.DictReader(f))
    return np.array([[float(r[k]) for k in ("chi","q4","cross","depth")] for r in rows])
def read_leaf(L,deep=False):
    name=f"{'deep' if deep else 'leaf'}-L{L}.csv.gz";pols=("equal","cavity1","cavity2","cavity4") if deep else ("equal","cavity1","cavity2")
    with gzip.open(file(name),"rt") as f:
        header=next(f).strip().split(",");ids=[i for i,k in enumerate(header) if k not in ("L","policy")]
        a=np.loadtxt(f,delimiter=",",usecols=ids)
    a=a.reshape((-1,len(pols),len(ids)));keys={header[k]:i for i,k in enumerate(ids)}
    assert np.all(a[:,:,keys["rep"]]==np.arange(len(a))[:,None])
    assert np.all(a[:,:,keys["q_m2"]]==a[:,0:1,keys["q_m2"]])
    return {p:{key:a[:,i,j] for key,j in keys.items()} for i,p in enumerate(pols)}
def independent_jack(values):
    variances=[];degrees=[]
    for v in values:
        if v.shape[0]<2:continue
        variances.append((v.shape[0]-1)*np.mean((v-v.mean(0))**2,axis=0));degrees.append(v.shape[0]-1)
    var=np.sum(variances,axis=0)
    denom=sum(z*z/k for z,k in zip(variances,degrees))
    df=np.divide(var*var,denom,out=np.full_like(var,1.e9),where=denom>1.e-40)
    return np.sqrt(var),df
def moments(raw,L):
    keys=["v","q4","d","cross","shortcross","sliding","ktr","switches","near_switch","q_m2","q_m4",
          "comparisons","fills","max_degree","fill_underflow","chain_zero_repr","maxJ","long_edges","length","clamped","depth","report_entropy"]
    items={key:raw[key] for key in keys}
    items["sliding"]=raw["sliding"]/math.sqrt(L**3)
    items.update(v2=raw['v']**2,cross2=raw["cross"]**2,window4=raw['sliding']**4/float(L)**6,leaf_norm=raw["d"]/raw["v"]**2,
                 crossing_bound=2*raw["cross"]**2/raw["switches"],p_short=raw["near_switch"]>0,
                 p_ktr=raw["ktr"]>=1.,p_zero=raw["chain_zero_repr"]>0,
                 p_any_under=raw["fill_underflow"]>0)
    return np.column_stack(tuple(items.values())),{k:i for i,k in enumerate(items)}
def conditional(x,fields,n,r,source=None):
    m=lambda k:x[...,fields[k]]
    chi,base4,basecross=r[...,0],r[...,1],r[...,2]
    norm=chi if source is None else source
    mean=m("v");v2=m("v2");d=m("d")/norm**2
    spread=(v2-mean**2)*n/(n-1)/norm**2
    penalty=3*(v2-2*mean*norm+norm**2)/norm**2
    net=d-penalty;actual=3-base4/chi**2
    return dict(chi_ref=chi,binder_ref=actual,chi_leaf=mean,mean_v=mean/norm,var_v=spread,v_sd=np.sqrt(np.maximum(0.,spread)),
                expected_leaf_deficit=d,leaf_self_binder=m("leaf_norm"),mean_leaf_fourth=m("q4")/norm**2,
                correction_centered=3*spread,correction_about_v0=penalty,net=net,net_centered=d-3*spread,
                correction_share=penalty/d,net_minus_reference=net-actual,
                v_minus_ref_ratio=mean/chi-1,source_v_minus_hidden=(mean-m("q_m2"))/norm,
                source_four_minus_hidden=(m("q4")-m("q_m4"))/norm**2,
                cross=m("cross")/norm,cross_ref=basecross/chi,cross_minus_ref=(m("cross")-basecross)/chi,
                cross_short=m("shortcross")/norm,cross_short_fraction=m("shortcross")/m("cross"),
                var_cross=(m("cross2")-m("cross")**2)*n/(n-1)/norm**2,
                unit_max_leaf_lower=2*math.exp(-2)*m("window4")/norm**2,
                unit_max_original_lower=2*math.exp(-2)*m("window4")/norm**2-3*spread,
                sliding_over_sqrt_V0=m("sliding")/np.sqrt(norm),
                raw_crossings=m("switches"),transmitted_crossings=m("ktr"),thermal_unit_crossings=m("near_switch"),
                P_thermal_unit_crossing=m("p_short"),P_transmission_sum_at_least_one=m("p_ktr"),
                raw_geometry_leaf_lower=m("crossing_bound")/norm**2,
                raw_geometry_original_lower=m("crossing_bound")/norm**2-3*spread,
                reports=m("comparisons"),rms_variance_increment_per_report=np.sqrt(np.maximum(0.,spread)/m("comparisons")),new_fill=m("fills"),mean_peak_degree=m("max_degree"),
                mean_underflow_fills=m("fill_underflow"),P_any_underflow_fill=m("p_any_under"),
                mean_chain_zero_repr=m("chain_zero_repr"),P_chain_zero_repr=m("p_zero"),
                mean_maxJ=m("maxJ"),long_chain_edges=m("long_edges"),total_geometric_length=m("length"),
                clipped_fraction=m("clamped")/m("comparisons"),mean_CFTP_depth=m("depth"),conditional_report_entropy=m("report_entropy"))
def pack(key,point,parts):
    keys=list(point)
    arrays=[np.column_stack([np.broadcast_to(v[k],(n,)) for k in keys]) for n,v in parts]
    se,df=independent_jack(arrays);row=dict(key);row.update(point)
    for i,k in enumerate(keys):row[k+"_se"]=float(se[i])
    return row,dict(zip(keys,df))
def summarize(L,raw,r,policy,rest):
    y,fields=moments(raw,L);n=len(y);nr=len(r);x=y.mean(0);mu=r.mean(0)
    xdel=(n*x-y)/(n-1);rdel=(nr*mu-r)/(nr-1)
    full=conditional(x,fields,n,mu)
    row,df=pack(dict(L=L,policy=policy,n=n,n_reference=nr),full,
          [(n,conditional(xdel,fields,n-1,mu)),(nr,conditional(x,fields,n,rdel))])
    row["net_lower95"]=full["net"]-student.ppf(.95,df["net"])*row["net_se"]
    row["net_minus_ref_z"]=row["net_minus_reference"]/row["net_minus_reference_se"]
    # All policies share the same per-foreground generation, allowing a second common, more precise fitted normalization.
    cv=rest['cavity2']['v'][:n];common=cv.mean();c_del=(n*common-cv)/(n-1)
    value=conditional(x,fields,n,mu,common)
    fg=conditional(xdel,fields,n-1,mu,c_del)
    shared={k:value[k] for k in ("net","expected_leaf_deficit","var_v","mean_v")}
    sj,_=pack(dict(L=L,policy=policy,n=n,common_chi=common),shared,[(n,{k:fg[k] for k in shared})])
    sj["common_chi_se"]=cv.std(ddof=1)/math.sqrt(n)
    e=rest['equal'];eqv=e['v'][:n]
    def paired(ya,ea,n):
        v=(ya[...,1]-ya[...,0]**2)*n/(n-1);b=(ea[...,1]-ea[...,0]**2)*n/(n-1)
        return dict(variance_ratio_to_equal=v/b,variance_savings=1-v/b,delta_mean_v=ya[...,0]-ea[...,0],
                    delta_d=ya[...,2]-ea[...,2],delta_ktr=ya[...,3]-ea[...,3],
                    delta_cross=ya[...,4]-ea[...,4],delta_sliding=ya[...,5]-ea[...,5])
    def pmat(src):
        v=src['v'][:n];return np.column_stack([v,v*v,src['d'][:n],src['ktr'][:n],src['cross'][:n],src['sliding'][:n]])
    ma=pmat(raw);mb=pmat(e);aa=ma.mean(0);bb=mb.mean(0)
    pj,_=pack(dict(L=L,policy=policy,n=n),paired(aa,bb,n),[(n,paired((n*aa-ma)/(n-1),(n*bb-mb)/(n-1),n-1))])
    normalized=raw['v']/mu[0];loss=(normalized-1)**2
    tails=dict(L=L,policy=policy,n=n,**{f"v_q{q}":np.quantile(normalized,q/100) for q in (1,5,25,50,75,95,99)},
               v_max=normalized.max(),top1pct_variance_fraction=np.sort(loss)[-max(1,n//100):].sum()/loss.sum(),
               d_min=raw["d"].min()/mu[0]**2,min_logJ=float(np.min(raw["min_logJ"])),
               max_J=float(np.max(raw["maxJ"])),max_report_normalization_error=float(np.max(raw["normalization_error"])))
    return row,pj,sj,tails
def single_sizes(sides,deep=False,suffix=""):
    out=[];pair=[];shared=[];tails=[]
    for L in sides:
        r=reference(L);fg=read_leaf(L);extra={"cavity4":read_leaf(L,True)["cavity4"]} if deep and file(f"deep-L{L}.csv.gz").exists() else {}
        for policy,raw in {**fg,**extra}.items():
            row,dif,sh,tl=summarize(L,raw,r,policy,fg);out.append(row);pair.append(dif);shared.append(sh);tails.append(tl)
        print("L",L,"n",len(fg['equal']['v']),"net",out[-1]['net'],"mean",out[-1]['mean_v'],"var",out[-1]['var_v'],flush=True)
    for name,rows in [('summary',out),('paired',pair),('common',shared),('tail',tails)]:save(name+suffix+".csv",rows)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--sides",type=int,nargs="+");p.add_argument("--deep",action="store_true");p.add_argument("--suffix",default="")
    a=p.parse_args();sides=a.sides or sorted(int(p.name.split('-L')[-1].split('.')[0]) for p in ROOT.glob("output/forest-policy-probe.leaf-L*.csv.gz") if "partial" not in p.name)
    single_sizes(sides,a.deep,a.suffix)
