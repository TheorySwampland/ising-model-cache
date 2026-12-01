# /// script
# dependencies = ["mpmath"]
# ///
"""Enumerate original spins along reported small-box paths and audit logarithmic positive-edge arithmetic."""
import argparse,csv,gzip,hashlib,io,itertools,json,math,os,subprocess,tempfile
from pathlib import Path
from decimal import Decimal as D,getcontext
import mpmath as mp
getcontext().prec=65
ROOT=Path(__file__).resolve().parents[1]
def path(name):return ROOT/"output"/f"forest-policy-probe.{name}"
def mix(x):
    mask=2**64-1;x=(x+0x9e3779b97f4a7c15)&mask;x=((x^(x>>30))*0xbf58476d1ce4e5b9)&mask
    x=((x^(x>>27))*0x94d049bb133111eb)&mask;return (x^(x>>31))&mask
def sign(s,i):return 1-2*((s>>i)&1)
def md(a,b):return max(abs(x-y) for x,y in zip(a,b))
def logabs(a,b):
    return float(abs(a.ln()-b.ln())) if a>0 and b>0 else math.inf
def write(name,rows):
    with path(name).open('w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def path_check(binary):
    N=8;L=2;J=D(".221654626");configs=list(range(1<<N))
    edges=[(i,i^(1<<k)) for i in range(N) for k in range(3) if not ((i>>k)&1)]
    M=[sum(sign(s,i) for i in range(N)) for s in configs]
    eb=[sum(sign(s,i)*sign(s,j) for i,j in edges) for s in configs];prior=[(e*J).exp() for e in eb];Z=sum(prior)
    prior=[w/Z for w in prior];V=sum(w*m*m for w,m in zip(prior,M))/N
    xq=sum(w*m**4 for w,m in zip(prior,M))/N**2
    with tempfile.TemporaryDirectory(prefix="forest-policy-check-") as temp:
        trace=Path(temp)/"fields.csv";env={**os.environ,"FOREST_POLICY_TRACE":str(trace)}
        raw=subprocess.check_output([binary,"leaf","0","0","8","95611073","012"],text=True,env=env)
        pstats={(int(r["rep"]),r["policy"]):r for r in csv.DictReader(io.StringIO(raw))}
        text=trace.read_bytes()
    path("small-trace.csv.gz").write_bytes(gzip.compress(text,mtime=0));summ=[]
    for ln in csv.reader(io.StringIO(text.decode())):
        if ln[0]=="S":
            rep,policy=int(ln[2]),ln[3];weights=prior.copy();steps=0;branch_err=D(0);root_err=D(0);logp=D(0)
            hidden=sum((int(v)==0)<<i for i,v in enumerate(ln[4]))
            coupling={tuple(sorted(e)):J for e in edges}
        elif ln[0]=="R":
            h,u,v=map(int,ln[1:4]);c=D(ln[4]);cp=1-c;tp=D(ln[5]).exp();tm=D(ln[6]).exp();pos=bool(int(ln[7]))
            pu=tm/(tp+tm);pv=tp/(tp+tm);t=tp if pos else -tm;pr=pu if pos else pv
            dx=D(ln[8]).exp();link=D(ln[9]).exp();k,d=(u,v) if pos else (v,u)
            jk=tuple(sorted((h,k)));jd=tuple(sorted((h,d)));jdj=tuple(sorted((k,d)));drop=coupling.pop(jd)
            for X,Z in itertools.product((-1,1),repeat=2):
                S=c*X-cp*Z;branch_err=max(branch_err,abs(pu*(1+tp*S)+pv*(1-tm*S)-1))
            ss=[]
            for sp in configs:
                X=sign(sp,h)*sign(sp,u);Z=sign(sp,h)*sign(sp,v);ss.append(1+t*(c*X-cp*Z))
            mult=[(dx*sign(sp,h)*sign(sp,k)-drop*sign(sp,h)*sign(sp,d)+link*sign(sp,k)*sign(sp,d)).exp() for sp in configs]
            scale=ss[0]/mult[0];root_err=max(root_err,md(ss,[scale*y for y in mult]))
            weights=[w*pr*q for w,q in zip(weights,ss)];logp+=(pr*ss[hidden]).ln()
            coupling[jk]=coupling.get(jk,D(0))+dx;coupling[jdj]=coupling.get(jdj,D(0))+link;steps+=1
        elif ln[0]=="P":order=list(map(int,ln[1:]))
        elif ln[0]=="H":
            js=[D(v).exp() for v in ln[1:]]
            assert len(coupling)==N-1 and len(set(order))==N
            actual=[w/sum(weights) for w in weights]
            field=[sum(j*sign(s,i)*sign(s,k) for j,i,k in zip(js,order,order[1:])) for s in configs]
            allw=[x.exp() for x in field];z=sum(allw);posterior=[w/z for w in allw]
            tv=sum(abs(p-q) for p,q in zip(actual,posterior))/2
            ev=sum(p*m*m for p,m in zip(actual,M))/N;q4=sum(p*m**4 for p,m in zip(actual,M))/N**2
            row=pstats[rep,policy];cross=sum(p*sum(D('0.5')*sign(s,i) for i in range(N) if i%L==0)*sum(D('0.5')*sign(s,i) for i in range(N) if i%L==1) for s,p in enumerate(actual))/N
            diffs=[abs(ev-D(row['v'])),abs(q4-D(row['q4'])),abs(cross-D(row['cross'])),abs(-logp-D(row['report_entropy']))]
            assert tv<D("1e-12") and root_err<D("1e-12") and max(diffs)<D("1e-11")
            summ.append(dict(rep=rep,policy=policy,reports=steps,original_chi=float(V),original_binder=float(3-xq/V**2),
                leaf_chi=float(ev),leaf_variance_ratio=float(ev/V),posterior_TV=float(tv),local_probability_sum_error=float(branch_err),
                local_likelihood_error=float(root_err),moment_max_error=float(max(diffs)),true_report_probability=float(sum(weights))))
    write("small-check.csv",summ)
def kernel_check(binary):
    mp.mp.dps=90
    rows=list(csv.DictReader(io.StringIO(subprocess.check_output([binary,"kernels"],text=True))))
    for r in rows:
        logj=mp.mpf(r["logJ"]);odds=mp.mpf(r["odds"]);j=mp.exp(logj);delta=mp.asinh(odds*mp.sinh(2*j))/2
        u,v=mp.tanh(j),mp.tanh(delta)
        if j>25:
            fill=min(j,delta)+(mp.log1p(mp.exp(-2*(j+delta)))-mp.log1p(mp.exp(-2*abs(j-delta))))/2
        else:fill=mp.atanh(u*v)
        t=mp.tanh(j+delta);lom=mp.log(2)-2*(j+delta)-mp.log1p(mp.exp(-2*(j+delta)))
        values=dict(log_delta=mp.log(delta),log_fill=mp.log(fill),log_t=mp.log(t),log_one_minus_t=lom)
        for k,v in values.items():
            err=float(abs(mp.mpf(r[k])-v));r[k+"_abs_error"]=err
            assert err<3e-10
    write("kernel-check.csv",rows)
def seed_check():
    with path("plan.csv").open() as f:plan=list(csv.DictReader(f))
    seen=set();digest=hashlib.sha256();fore=ref=0
    for r in plan:
        for mode,n,seed in (("ref",int(r["independent_reference_CFTP"]),int(r["reference_seed"])),("leaf",int(r["CFTP_sites_configurations"]),int(r["foreground_seed"]))):
            for i in range(n):
                root=mix(seed^mix(i+0x318d61b2)^mix(0x159d2f17+int(r["L"])))
                for tag in (0xf206a457712b8ea1,0x81f9021ad33e575b if mode=="leaf" else 0x3172d9f0178ced69):
                    u=mix(root^tag);assert u not in seen;seen.add(u);digest.update(u.to_bytes(8,"little"))
                if mode=="leaf":fore+=1
                else:ref+=1
    path("rng.json").write_text(json.dumps(dict(independent_foregrounds=fore,independent_reference_origins=ref,
        distinct_component_seeds=len(seen),sha256=digest.hexdigest(),paired_report_policies=3),indent=2)+"\n")
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--binary",default="/tmp/forest-policy-probe-audit");a=p.parse_args()
    path_check(a.binary);kernel_check(a.binary);seed_check()
    print("validated full small-box posteriors, extreme positive-edge kernels and disjoint component seeds")
