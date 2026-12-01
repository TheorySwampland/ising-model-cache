# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""Analyze the fixed thermal ladder. Run choose first, then evaluate after production."""
import argparse
from contextlib import ExitStack
import csv
import gzip
import importlib.util
import io
import json
import math
import sys
import zipfile
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.optimize import brentq
from scipy.special import expit, logsumexp
from scipy.stats import t as student

def sibling(name):
    file=Path(__file__).with_name(f"bridge-pressure-probe-{name}.py")
    spec=importlib.util.spec_from_file_location(f"bridge_{name}",file)
    module=importlib.util.module_from_spec(spec)
    sys.modules[spec.name]=module
    spec.loader.exec_module(module)
    return module

design=sibling("run")
stat=sibling("stat")
out=design.destination
X=np.array(design.X)
ZERO=list(X).index(0.)
K=len(X)
R=design.REPS
WIDE=False
def configure_wide():
    global X,K,ZERO,WIDE
    X=np.r_[sibling("extend").X,design.X]
    ZERO=int(np.where(X==0)[0][0]);K=len(X);WIDE=True

def choice_name():
    return "choice-wide.json" if WIDE else "choice.json"
DTYPE=np.dtype([("E","<i4"),("M","<i4"),("K","<i4"),("Cmax","<i4"),("S2","<f8"),("S4","<f8")])
FIELDS=("chi","q4","E","varE","FKE","spin_chi","spin_q4","first_E","last_E","first_chi","last_chi")
F={name:j for j,name in enumerate(FIELDS)}

def write(suffix,rows):
    if not rows:return
    with out(suffix).open("w") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)

def rows_of(path):
    with path.open() as f:return list(csv.DictReader(f))

class Histogram:
    def __init__(self,x,observable=None,fourth=None):
        lo=int(np.min(x));hi=int(np.max(x))
        counts=np.stack([np.bincount(y-lo,minlength=hi-lo+1) for y in x])
        active=counts.sum(axis=0)>0
        self.support=np.arange(lo,hi+1,dtype=float)[active]
        self.count=counts[:,active]
        self.summed=None;self.fourth=None
        if fourth is not None:
            self.fourth=np.stack([np.bincount(y-lo,weights=z,minlength=hi-lo+1)[active] for y,z in zip(x,fourth)])
        if observable is not None:
            self.summed=np.stack([np.bincount(y-lo,weights=z,minlength=hi-lo+1)[active] for y,z in zip(x,observable)])
    def select(self,which):
        count=self.count[which].sum(axis=0)
        return self.support,count/count.sum()

def read(L,which=None):
    path=out(f"L{L}.zip")
    if which is None:which=range(R)
    steps=[];spinh=[];fkh=[];row=[]
    N=L**3;m=3*(L-1)*L*L;h=next(v[1] for v in design.CASES if v[0]==L)
    beta=design.BETA+h*X
    with ExitStack() as context:
        core=context.enter_context(zipfile.ZipFile(path))
        n_extra=len(X)-len(design.X)
        extra=context.enter_context(zipfile.ZipFile(out(f"hot-L{L}.zip"))) if WIDE else None
        archives=([extra]*n_extra+[core]*len(design.X))
        cost=[v for raw in ([extra,core] if extra else [core]) for v in csv.DictReader(io.StringIO(raw.read("cost.csv").decode()))]
        for j,raw in enumerate(archives):
            index=j if j<n_extra else j-n_extra
            a=np.stack([np.frombuffer(raw.read(f"j{index:02d}-r{r:02d}.bin"),dtype=DTYPE) for r in which])
            e=a["E"].astype(float);mom=a["M"].astype(float)**2/N
            mag=a["S2"]/N;q4=(3*mag**2-2*a["S4"]/float(N)**2)
            cut=e.shape[1]//2
            vals=[mag.mean(1),q4.mean(1),e.mean(1),e.var(1),2*a["K"].mean(1)/(-math.expm1(-2*beta[j]))-m,
                  mom.mean(1),(mom*mom).mean(1),e[:,:cut].mean(1),e[:,cut:].mean(1),
                  mag[:,:cut].mean(1),mag[:,cut:].mean(1)]
            row.append(np.column_stack(vals));spinh.append(Histogram(a["E"],mom,mom*mom));fkh.append(Histogram(a["K"],mag,q4))
            steps.append(e.shape[1])
    return SimpleNamespace(L=L,N=N,m=m,h=h,beta=beta,row=np.stack(row),spinh=spinh,fkh=fkh,cost=cost,steps=steps)

def adjacent_bar(left,right,dt):
    x,px=left;y,py=right
    ref=(np.dot(px,x)+np.dot(py,y))/2
    dx=dt*(x-ref);dy=dt*(y-ref)
    def equation(z):
        return np.dot(px,expit(dx-z))-np.dot(py,expit(z-dy))
    z=brentq(equation,min(dx[0],dy[0])-2,max(dx[-1],dy[-1])+2,xtol=2e-12)
    return z+dt*ref,np.dot(px,expit(dx-z)),logsumexp(dx,b=px)-z,-logsumexp(-dy,b=py)-z

def pressure(hist,theta,take):
    """Each pair is balanced to assign one half of the reference mixture to each rung."""
    empirical=[h.select(take) for h in hist]
    increments=np.array([adjacent_bar(empirical[j],empirical[j+1],theta[j+1]-theta[j]) for j in range(K-1)])
    f=np.r_[0.,np.cumsum(increments[:,0])]
    return f-f[ZERO],increments[:,1],increments[:,2],increments[:,3]

def state(data,take):
    row=data.row[:,take,:].mean(1)
    # Remove the same linear energy term from both pressure representations.
    slope=row[ZERO,F["E"]]
    fk,of,ff,fb=pressure(data.fkh,np.log(np.expm1(2*data.beta)),take)
    spin,os,ef,eb=pressure(data.spinh,data.beta,take)
    dx=data.beta-design.BETA
    return SimpleNamespace(row=row,spin=spin-slope*dx,fk=fk-(slope+data.m)*dx,os=os,of=of,ef=ef,eb=eb,ff=ff,fb=fb)

def stratified(data,take):
    """Delete one trajectory within its own temperature stratum; different temperatures have independent seeds."""
    full=state(data,take)
    ensembles=[("spin",data.spinh,data.beta,0.,("os","ef","eb")),("fk",data.fkh,np.log(np.expm1(2*data.beta)),float(data.m),("of","ff","fb"))]
    counts={name:[h.select(take) for h in hist] for name,hist,_,_,_ in ensembles}
    result=[full]
    slope=full.row[ZERO,F["E"]]
    for j in range(K):
        one=[]
        for r in take:
            sub=take[take!=r]
            keep=SimpleNamespace(**{k:v.copy() for k,v in vars(full).items()})
            keep.row[j]=data.row[j,sub,:].mean(0)
            slope_shift=keep.row[ZERO,F["E"]]-slope
            for name,hist,theta,extra,diagnostics in ensembles:
                old=getattr(full,name);pairs=counts[name];empirical=hist[j].select(sub)
                differences=np.zeros(K-1)
                for edge in range(max(0,j-1),min(K-1,j+1)):
                    left=empirical if edge==j else pairs[edge]
                    right=empirical if edge+1==j else pairs[edge+1]
                    increment,*metrics=adjacent_bar(left,right,theta[edge+1]-theta[edge])
                    differences[edge]=increment-(old[edge+1]-old[edge])-(slope+extra)*(data.beta[edge+1]-data.beta[edge])
                    for lab,val in zip(diagnostics,metrics):getattr(keep,lab)[edge]=val
                delta=np.r_[0.,np.cumsum(differences)]
                setattr(keep,name,old+delta-delta[ZERO]-slope_shift*(data.beta-design.BETA))
            one.append(keep)
        result.append(one)
    return result

def gaussian_cost(v):
    if v>=1:return 0.
    return 3*((v-1)-math.log1p(v-1))

def get_pair(x,y):
    return int(np.flatnonzero(np.isclose(X,-x))[0]),int(np.flatnonzero(np.isclose(X,y))[0])

# Primary statistics use only endpoint variances and pressures. A supplementary comparison below uses endpoint fourth moments.
def cell(data,s,hot,cold,archive=None):
    x,y=-X[hot],X[cold];w=y/(x+y);b=1-w;row=s.row
    chi=row[:,F["chi"]].copy();four=row[:,F["q4"]].copy()
    if archive:
        for j,(u,v) in archive.items():chi[j],four[j]=u,v
    v0=chi[ZERO];vm,vp=chi[hot]/v0,chi[cold]/v0
    qm,qp=four[hot]/v0**2,four[cold]/v0**2
    am=w*s.spin[hot]+b*s.spin[cold];af=w*s.fk[hot]+b*s.fk[cold]
    # Integral of E from beta_0 to beta_+ minus that from beta_- to beta_0.
    e=row[:,F["E"]];g=data.beta
    neg=np.diff(g[hot:ZERO+1]);pos=np.diff(g[ZERO:cold+1])
    lower=b*np.dot(pos,e[ZERO:cold])-w*np.dot(neg,e[hot+1:ZERO+1])
    upper=b*np.dot(pos,e[ZERO+1:cold+1])-w*np.dot(neg,e[hot:ZERO])
    endcap=x*y*data.h/(x+y)*(e[cold]-e[hot])
    values={"v_minus":vm,"v_plus":vp,"v_one":vm/w,"v_eff":1/(w/vm+b/vp),"A":am,"A_FK":af,
            "A_minus_A_FK":am-af,"A_rectangle_lo":lower,"A_rectangle_hi":upper,"A_endpoint_hi":endcap,
            "d_one_quadratic":1.5*max(0.,1-vm/w)**2/am,
            "d_one":gaussian_cost(vm/w)/am,"d_both":gaussian_cost(1/(w/vm+b/vp))/am,
            "d_one_rectangle":gaussian_cost(vm/w)/upper,"d_both_rectangle":gaussian_cost(1/(w/vm+b/vp))/upper,
            "binder":3-four[ZERO]/v0**2,"chi":v0,"energy_gap":e[cold]-e[hot],
            "min_overlap":min(s.os[hot:cold]),"min_FK_overlap":min(s.of[hot:cold])}
    return values,qm,qp

def supplementary(data,s,hot,cold,archive=None):
    v,qm,qp=cell(data,s,hot,cold,archive)
    w=X[cold]/(X[cold]-X[hot]);vm,vp=v["v_minus"],v["v_plus"]
    try:matrix=stat.matrix_bound(v["A"],w,vm,vp,qm,qp)
    except (ValueError,OverflowError):matrix=float("nan")
    gram=float("nan")
    if abs(w-.5)<1e-12:
        try:gram=stat.symmetric_bound(v["A"],vm,vp,qm,qp)
        except (ValueError,OverflowError):pass
    return {"d_matrix":matrix,"d_gram":gram}

def choose():
    sides=(9,17,25,33)
    # The choice is isolated in index space: read() cannot load any evaluation trajectory here.
    tables={l:{} for l in sides}
    for L in sides:
        data=read(L,which=range(4));s=state(data,np.arange(4))
        for i in range(ZERO):
            for j in range(ZERO+1,K):tables[L][i,j]=cell(data,s,i,j)[0]
    all_rows=[];selected={}
    for key,field,symmetric in (("symmetric","d_one",True),("asymmetric","d_one",False),("harmonic","d_both",False),("symmetric_quadratic","d_one_quadratic",True),("asymmetric_quadratic","d_one_quadratic",False)):
        best=(-1.,None)
        for i in range(ZERO):
            for j in range(ZERO+1,K):
                if symmetric and X[i]!=-X[j]:continue
                vals=[tables[L][i,j][field] for L in sides]
                merit=math.exp(sum(math.log(max(1.e-30,v)) for v in vals)/len(sides))
                all_rows.append(dict(family=key,x_hot=-X[i],x_cold=X[j],geomean=merit,**{f"L{l}":c for l,c in zip(sides,vals)}))
                if merit>best[0]:best=(merit,(i,j))
        selected[key]=[-X[best[1][0]],X[best[1][1]]]
    write("choose-wide.csv" if WIDE else "choose.csv",all_rows)
    choice=dict(training_sides=sides,training_reps=list(range(4)),candidates=tuple(X),selection=selected)
    out(choice_name()).write_text(json.dumps(choice,indent=2)+"\n")
    print(json.dumps(selected))

def snapshot_archive():
    source=design.ROOT/"output"/"activity-bilayer-probe.csv.gz";groups={}
    sides={v[0] for v in design.CASES[1:]}
    with gzip.open(source,"rt") as f:
        for row in csv.DictReader(f):
            if row["model"] not in ("base","cool"):continue
            L=2*int(row["R"])+1
            if L not in sides:continue
            key=(L,float(row["x"]),int(row["rep"]));acc=groups.setdefault(key,[0,0.,0.])
            n=int(row["steps"]);acc[0]+=n;acc[1]+=n*float(row["cross"]);acc[2]+=n*float(row["chi4"])
    if {L for L,a,r in groups}!=sides or any(len({a for l,a,r in groups if l==L})!=6 for L in sides):
        raise ValueError("the stationary activity archive is incomplete")
    buf=io.StringIO();writer=csv.writer(buf,lineterminator="\n")
    writer.writerow(("L","delta","rep","steps","chi","fourth_per_N_squared"))
    for (L,a,r),(n,s2,s4) in sorted(groups.items()):writer.writerow((L,a,r,n,s2/n,s4/n))
    out("activity.csv.gz").write_bytes(gzip.compress(buf.getvalue().encode(),mtime=0))
    print("retained",len(groups),"stationary histories")

def archived_moments():
    groups={}
    with gzip.open(out("activity.csv.gz"),"rt") as f:
        for row in csv.DictReader(f):
            key=(int(row["L"]),float(row["delta"]))
            groups.setdefault(key,[]).append((float(row["chi"]),float(row["fourth_per_N_squared"])))
    return {key:np.array(vals) for key,vals in groups.items()}

def archive_chains():
    ans={}
    for (L,delta),vals in archived_moments().items():
        h=next(c[1] for c in design.CASES if c[0]==L)
        hits=np.where(np.isclose(X,-delta/h,atol=1e-9))[0]
        if len(hits)==1:ans.setdefault(L,{})[int(hits[0])]=vals
    return ans

def average_archive(groups):
    return {j:v.mean(0) for j,v in groups.items()}

def jack_variance(z):
    z=np.asarray(z,dtype=float)
    if len(z)<=1 or not np.isfinite(z).all():return float("nan")
    return (len(z)-1)*np.mean((z-z.mean())**2)

def se_from(parts):
    terms=[(jack_variance(z),len(z)-1) for z in parts]
    if any(not math.isfinite(v) for v,_ in terms):return float("nan"),float("nan")
    var=sum(a for a,b in terms)
    if var<=1e-30:return math.sqrt(var),1e6
    df=var**2/sum(v*v/n for v,n in terms)
    return math.sqrt(var),df

def stat_row(data,states,groups,hot,cold,fourths=False):
    fn=supplementary if fourths else lambda d,s,i,j,a:cell(d,s,i,j,a)[0]
    fixed=average_archive(groups)
    full=fn(data,states[0],hot,cold,fixed)
    strata=[[fn(data,s,hot,cold,fixed) for s in group] for group in states[1:]]
    auxiliaries=[]
    for j in sorted(set([ZERO,hot,cold])&groups.keys()):
        arr=groups[j];N=len(arr);total=arr.sum(0)
        rows=[]
        for a in arr:
            test=dict(fixed);test[j]=(total-a)/(N-1)
            rows.append(fn(data,states[0],hot,cold,test))
        auxiliaries.append(rows)
    answer=dict(full)
    for k in full:
        parts=[[t[k] for t in rows] for rows in [*strata,*auxiliaries]]
        se,df=se_from(parts);answer[f"{k}_se"]=se
        if k in ("d_one_quadratic","d_one","d_both","d_one_rectangle","d_both_rectangle"):
            answer[f"{k}_lower95"]=max(0.,full[k]-student.ppf(.95,df)*se)
            # Familywise (six physical boxes) for each preselected rule.
            answer[f"{k}_lower95_six"]=max(0.,full[k]-student.ppf(1-.05/6,df)*se)
    return answer

def independent_scale_results(data,states,groups):
    rows=[];aux=[];pairs=[]
    train=json.loads(out(choice_name()).read_text())["selection"]
    choices={**train,"fixed_symmetric":[2.5,2.5],"halfmark_p15":[1.,2.],"near":[1.,1.]}
    labels={}
    for name,(x,y) in choices.items():labels.setdefault(get_pair(x,y),[]).append(name)
    # Keep all tabulated opposite-temperature pairs. Predeclared choice labels are written separately.
    fixed=average_archive(groups)
    for i in range(ZERO):
        for j in range(ZERO+1,K):
            v=cell(data,states[0],i,j,fixed)[0]
            pairs.append({"L":data.L,"x_hot":-X[i],"x_cold":X[j],"alpha":X[j]/(X[j]-X[i]),**v})
    for (i,j),names in labels.items():
        for use,ref in (("activity+bridge",groups),("bridge",{})):
            if not groups and use=="activity+bridge":continue
            vals=stat_row(data,states,ref,i,j)
            meta=dict(L=data.L,rule="+".join(names),normalization=use,
                      x_hot=-X[i],x_cold=X[j],delta_hot=-X[i]*data.h,delta_cold=X[j]*data.h,
                      p=(X[j]-X[i])/X[j])
            rows.append({**meta,**vals})
            if "near" in names or "halfmark_p15" in names:
                aux.append({**meta,**stat_row(data,states,ref,i,j,True)})
    return rows,aux,pairs

def rms_se(x):
    x=np.asarray(x,dtype=float)
    return x.std(ddof=1)/math.sqrt(len(x))

def rung_summary(data,s,groups):
    ans=[]
    for j in range(K):
        means=data.row[j];n=len(means);a=groups.get(j)
        entry=dict(L=data.L,rung=X[j],beta=data.beta[j],chains=n,draws=data.steps[j],
                   chi=means[:,F["chi"]].mean(),chi_se=rms_se(means[:,F["chi"]]),
                   energy=means[:,F["E"]].mean(),energy_se=rms_se(means[:,F["E"]]),
                   heat_per_site=(means[:,F["varE"]].mean()+means[:,F["E"]].var(ddof=1))/data.N,
                   heat_per_site_se=math.sqrt(jack_variance([(np.delete(means[:,F["varE"]],i).mean()+np.delete(means[:,F["E"]],i).var(ddof=1))/data.N for i in range(n)])))
        mag=means[:,F["chi"]];four=means[:,F["q4"]];binder=3-four.mean()/mag.mean()**2
        leave=[3-np.delete(four,i).mean()/np.delete(mag,i).mean()**2 for i in range(n)]
        entry.update(binder=binder,binder_se=math.sqrt(jack_variance(leave)))
        for name,field1,field2 in (("E_spin_minus_FK","E","FKE"),("chi_spin_minus_FK","spin_chi","chi"),
                                  ("E_last_minus_first","last_E","first_E"),("chi_last_minus_first","last_chi","first_chi")):
            value=means[:,F[field1]]-means[:,F[field2]]
            entry[name]=value.mean();entry[name+"_se"]=rms_se(value)
        for f in ("E","chi"):
            # Primary evaluation indices start at 4 so local parity agrees with initial-condition parity.
            hot=means[::2,F[f]];ordered=means[1::2,F[f]]
            entry[f+"_ordered_minus_random"]=ordered.mean()-hot.mean()
            entry[f+"_ordered_minus_random_se"]=math.hypot(rms_se(hot),rms_se(ordered))
        entry.update(archive_chains=len(a) if a is not None else 0,archive_chi="",archive_chi_se="",archive_binder="",archive_binder_se="",chi_archive_z="")
        if a is not None:
            q,m4=a.mean(0);sb=rms_se(a[:,0]);n0=len(a)
            delet=(a.sum(0)-a)/(n0-1);delete_b=3-delet[:,1]/delet[:,0]**2
            entry.update(archive_chi=q,archive_chi_se=sb,archive_binder=3-m4/q**2,
                         archive_binder_se=math.sqrt(jack_variance(delete_b)),
                         chi_archive_z=(mag.mean()-q)/math.hypot(rms_se(mag),sb))
        ans.append(entry)
    return ans

def adjacent_summary(data,s):
    rows=[]
    for j in range(K-1):
        rows.append(dict(L=data.L,rung_0=X[j],rung_1=X[j+1],beta_0=data.beta[j],beta_1=data.beta[j+1],
            overlap=s.os[j],FK_overlap=s.of[j],spin_EXP_forward_minus_BAR=s.ef[j],
            spin_EXP_backward_minus_BAR=s.eb[j],FK_EXP_forward_minus_BAR=s.ff[j],
            FK_EXP_backward_minus_BAR=s.fb[j],pressure_FK_minus_spin=(s.fk[j+1]-s.spin[j+1])-(s.fk[j]-s.spin[j])))
    return rows

def stability(data):
    x,y=json.loads(out(choice_name()).read_text())["selection"]["asymmetric"]
    hot,cold=get_pair(x,y);w=y/(x+y)
    coef=np.zeros(K)
    for j in range(hot,cold):
        c=(-w if j<ZERO else 1-w)*(data.beta[j+1]-data.beta[j])/2
        coef[j]+=c;coef[j+1]+=c
    rows=[]
    for label,name1,name2 in (("initial_ordered_minus_random","E","E"),("last_minus_first","last_E","first_E")):
        delta=0.;var=0.
        for j,c in enumerate(coef):
            if c==0:continue
            a=data.row[j,:,F[name1]];b=data.row[j,:,F[name2]]
            if label.startswith("initial"):
                g,h=a[1::2],b[::2];delta+=c*(g.mean()-h.mean());var+=c*c*(rms_se(g)**2+rms_se(h)**2)
            else:
                d=a-b;delta+=c*d.mean();var+=c*c*rms_se(d)**2
        rows.append(dict(L=data.L,rule="asymmetric",x_hot=x,x_cold=y,reading=label,
                         trapezoid_difference=delta,se=math.sqrt(var),z=delta/math.sqrt(var)))
    return rows

def compare_exact(summary):
    path=out("exact.csv")
    if not path.exists():return []
    exact={(float(c["x_hot"]),float(c["x_cold"])):c for c in rows_of(path)}
    rows=[]
    for r in summary:
        if r["L"]!=3 or r["normalization"]!="bridge":continue
        exact_row=exact[r["x_hot"],r["x_cold"]]
        for field in ["A","A_FK","v_minus","v_plus","binder","d_one_quadratic","d_one","d_both","A_rectangle_hi"]:
            truth=float(exact_row[field if field!="A_FK" else "A"])
            val=r[field];se=r[f"{field}_se"]
            rows.append(dict(rule=r["rule"],x_hot=r["x_hot"],x_cold=r["x_cold"],field=field,exact=truth,estimate=val,se=se,
                             z=(val-truth)/se if se>0 else ""))
    return rows

def evaluate(sides=None,suffix=None):
    if sides is None:sides=[v[0] for v in (design.CASES[1:] if WIDE else design.CASES)]
    archive=archive_chains();summary=[];auxiliary=[];grid=[];rungs=[];edges=[];cost=[];stabil=[]
    for L in sides:
        data=read(L,which=range(4,R))
        take=np.arange(R-4)
        states=stratified(data,take)
        groups=archive.get(L,{})
        rows,aux,pairs=independent_scale_results(data,states,groups)
        summary.extend(rows);auxiliary.extend(aux);grid.extend(pairs)
        rungs.extend(rung_summary(data,states[0],groups));edges.extend(adjacent_summary(data,states[0]))
        stabil.extend(stability(data))
        total=sum(float(v["cpu"]) for v in data.cost)
        cost.append(dict(L=L,chains=len(data.cost),burn=int(data.cost[0]["burn"]),draws=data.steps[0],
                         sweeps=sum(int(c["burn"])+int(c["draws"]) for c in data.cost),cpu_seconds=total))
    for name,rows in [("summary",summary),("fourth",auxiliary),("grid",grid),("rung",rungs),("adjacent",edges),("cost",cost),
                      ("check",compare_exact(summary)),("stability",stabil)]:
        if WIDE and name not in ("summary","grid","cost"):continue
        write(f"{name}{suffix or ('-wide' if WIDE else '')}.csv",rows)
    print("evaluated",sides)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("mode",choices=["choose","evaluate","snapshot"]);p.add_argument("--sides",type=int,nargs="+")
    p.add_argument("--suffix");p.add_argument("--wide",action="store_true")
    args=p.parse_args()
    if args.wide:configure_wide()
    if args.mode=="choose":choose()
    elif args.mode=="snapshot":snapshot_archive()
    else:evaluate(args.sides,args.suffix)
