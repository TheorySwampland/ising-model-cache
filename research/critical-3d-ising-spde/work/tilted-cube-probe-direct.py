# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""Direct soft-net spin ensembles and conditional common flat-return probabilities.

Build the same-stem C++ source using c++ -O3 -std=c++20 and pass --binary.
The check, run and report commands write exact-cube controls, bit-packed
stationary active spins and final statistics. Production parameters and seeds
are stored in each raw archive. Replaying report only needs those archives,
the original target kernels and their independent calibration groups.
"""
import argparse
import csv
import hashlib
import importlib.util
import io
import json
import math
import os
import subprocess
import sys
import tempfile
from pathlib import Path

for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[name] = "1"
sys.dont_write_bytecode = True
import numpy as np
from scipy.special import ndtr


HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"
NAME = "tilted-cube-probe-direct"


def write(name, rows):
    fields = list(dict.fromkeys(key for row in rows for key in row))
    with (OUT / f"{NAME}.{name}.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def matrices(record, law):
    pi, H = record["pi"], record["H"]
    hp = H @ pi
    cp = H - hp[:, None] - hp[None, :] + pi @ hp
    return (record["Cf"] if law == "flat" else cp) + 1


def run(record, law, cfg, binary):
    L, a = int(record["L"]), record["a"]
    m = len(a)
    K = matrices(record, law)
    if not np.allclose(K, K.T, rtol=0, atol=1e-10) or K.min() < 0:
        raise ArithmeticError("the added Ising kernel must be symmetric and ferromagnetic")
    idx = np.ravel_multi_index(record["active"].T, (L, L, L))
    with tempfile.TemporaryDirectory(prefix="tilted-cube-direct-") as tmp:
        kernel, spins = Path(tmp) / "kernel.bin", Path(tmp) / "spins.bin"
        with kernel.open("wb") as f:
            for x, t in (([L,m],"<i4"),(idx,"<i4"),(a,"<f8"),(K,"<f8")):
                np.asarray(x,dtype=t).tofile(f)
        proc = subprocess.run([binary, kernel, spins, cfg["start"],
              *[str(cfg[k]) for k in ("cap","reps","burn","draws","stride","seed")]],
              capture_output=True, text=True)
        if proc.returncode not in (0,3):
            raise RuntimeError(proc.stderr)
        meta = list(csv.DictReader(io.StringIO(proc.stdout)))
        if proc.returncode == 3:
            return None, None, meta
        nbyte = (m+7)//8
        dtype = np.dtype([("bits", "u1", (nbyte,)), ("bulk", "<i4")])
        vals = np.fromfile(spins,dtype=dtype).reshape(cfg["reps"],cfg["draws"])
        return vals["bits"].copy(), vals["bulk"].copy(), meta


def observable(x, raw, law):
    f = x @ raw["Cf"]
    y = x.sum(axis=1)
    df = np.einsum("ij,ij->i", f, x)
    if df.min() <= 0:
        raise ArithmeticError("zero flat conditional denominator")
    sf = np.sqrt(df)
    if law == "matched":
        h0, hp = x @ raw["H"], raw["H"] @ raw["pi"]
        p = h0 @ raw["pi"]
        hh = np.einsum("ij,ij->i", h0, x)
        unit = raw["pi"] @ hp
        d = .5*(hh-2*y*p+y*y*unit)
        mu, var = (hh-y*p)/sf, hh/df
        hf = h0-p[:,None]
        h = hf+y[:,None]*(1-hp+unit)
    else:
        d, mu, var = df/2, sf, np.ones(len(y))
        hf = h = None
    if d.min() < -1e-10 or var.min() <= 0:
        raise ArithmeticError("invalid conditional quadratic form")
    d = np.maximum(d,0)
    sd = np.sqrt(var)
    z = (1-mu)/sd
    prob = ndtr(z)
    logw = y*y/2+d
    density = np.exp(-.5*z*z)/np.sqrt(2*np.pi)
    # Directional mean derivative before covariance with the spin log weight.
    gradv = np.array([np.sum(density*mu/(2*sd)-prob*logw), -np.sum(logw)])
    gp = None
    if law == "matched":
        gp = np.array([(-.5*prob)@(h*h)+(density/(sf*sd))@(h*hf)
                  +(.5*density*z/(df*var))@(hf*hf), -.5*(h*h).sum(axis=0)])
    obs = np.stack((prob, ndtr(-mu/sd), mu, ndtr(1-np.sqrt(2*d)), d, y*y),axis=1)
    return obs, gradv, gp


COLS = ("return1","return0","common_mean","own_return1","D","Y2","bulk_abs")


def summaries(packed, bulk, record, law):
    cols, gradv = [], np.zeros(2)
    gp = np.zeros((2,len(record["a"])))
    for rec, mag in zip(packed,bulk):
        blocks=[]
        for start in range(0,len(rec),128):
            bits=rec[start:start+128]
            signs=np.unpackbits(bits,axis=1,count=len(record["a"]),bitorder="little").astype(float)*2-1
            obs, v, p = observable(signs*record["a"],record,law)
            blocks.append(obs);gradv+=v
            if p is not None:gp+=p
        cols.append(np.column_stack((np.concatenate(blocks),abs(mag)/int(record["L"])**3)))
    values=np.stack(cols)
    prob=values[:,:,0].mean();n=values.shape[0]*values.shape[1]
    return values, (gradv[0]-prob*gradv[1])/n, (gp[0]-prob*gp[1])/n


def se(x):
    return float(np.std(x,ddof=1)/np.sqrt(len(x))) if len(x)>1 else math.nan


def bounded_lower(observed, n, alpha):
    """One-sided Chernoff bound for independent path averages in [0,1]."""
    if observed <= 0:
        return 0.
    if observed >= 1:
        return alpha**(1/n)
    lo,hi=0.,observed
    for _ in range(80):
        mid=(lo+hi)/2
        relative=observed*math.log(observed/mid)+(1-observed)*math.log((1-observed)/(1-mid))
        if n*relative > -math.log(alpha):lo=mid
        else:hi=mid
    return lo


def calibration(raw, L, vg,pg):
    spec=importlib.util.spec_from_file_location("tilt_physical",HERE/"tilted-cube-probe.py")
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    f=OUT/f"tilted-cube-probe-spin.cal-L{L}.npz"
    if not f.exists():f=OUT/f"tilted-cube-probe-spin.L{L}.npz"
    with np.load(f) as data:
        _,_,V,pi,leaveV,leavePi,*_=module.calibrate(data,L)
    if not np.allclose(raw["pi"],pi) or not np.isclose(float(raw["V"]),V):
        raise ArithmeticError("the independent calibration has changed")
    return vg*np.log(leaveV/V)+(leavePi-pi)@pg


def report():
    rows,chains,comparisons=[],[],[]
    groups={}
    iwp=OUT/"tilted-cube-probe.summary.csv"
    weighted={}
    if iwp.exists():
        with iwp.open() as f:
            weighted={(int(x["L"]),int(x["k"]),x["law"]):x for x in csv.DictReader(f)}
    files=sorted(OUT.glob(f"{NAME}.L*-k*-*.npz"))
    for p in files:
        with np.load(p) as runfile:
            L,k,law=int(runfile["L"]),int(runfile["k"]),str(runfile["law"])
            h=str(runfile["kernel_hash"]); cfg=json.loads(str(runfile["cfg"]))
            meta=json.loads(str(runfile["meta"]))
            pk,bulk=runfile["packed"],runfile["bulk"]
        kernel=OUT/f"tilted-cube-probe.kernel-L{L}-k{k}.npz"
        if hashlib.sha256(kernel.read_bytes()).hexdigest()!=h:
            raise ArithmeticError("a stored chain used a different kernel")
        with np.load(kernel) as q:raw=dict(q)
        values,vg,pg=summaries(pk,bulk,raw,law)
        means=values.mean(axis=1);estimate=means.mean(axis=0)
        leave=calibration(raw,L,vg,pg)
        cal_se=float(np.sqrt((len(leave)-1)*np.mean((leave-leave.mean())**2)))
        error=np.array([se(t) for t in means.T])
        ret=values[:,:,0]; d=ret.shape[1]
        split=ret[:,:d//2].mean(1)-ret[:,-(d//2):].mean(1)
        half=np.concatenate((ret[:,:d//2],ret[:,-(d//2):]),axis=0)
        W=half.var(axis=1,ddof=1).mean()
        rhat=math.sqrt(((half.shape[1]-1)/half.shape[1])+half.mean(1).var(ddof=1)/W) if W else 1.
        row=dict(L=L,k=k,law=law,start=cfg["start"],chains=cfg["reps"],draws=cfg["draws"],stride=cfg["stride"],
            burn=cfg["burn"],K=k/L,seed=cfg["seed"],max_CFTP_depth=max(int(r["depth"]) for r in meta),
            cpu=sum(float(r["prepare_cpu"])+float(r["run_cpu"]) for r in meta),**dict(zip(COLS,estimate)),
            **dict(zip((x+"_chain_se" for x in COLS),error)),return1_cal_se=cal_se,return1_se=np.hypot(error[0],cal_se),
            return_ess=ret.var(ddof=1)/error[0]**2 if error[0] else math.nan,
            split_Rhat=rhat,early_minus_late=split.mean(),early_minus_late_se=se(split),kernel_sha256=h)
        if cfg["start"]=="mixed":
            hot=means[::2,0];cold=means[1::2,0]
            row.update(fair_minus_aligned=hot.mean()-cold.mean(),fair_minus_aligned_se=np.hypot(se(hot),se(cold)))
        else:
            row["fixed_kernel_lower95"]=bounded_lower(estimate[0],cfg["reps"],.05)
            if (L,k) in ((17,4),(25,1),(25,4)):
                row["fixed_kernel_lower95_six"]=bounded_lower(estimate[0],cfg["reps"],.05/6)
            row["fixed_kernel_lower95_family"]=bounded_lower(estimate[0],cfg["reps"],.05/len(files))
            row["family_targets"]=len(files)
        if (L,k,law) in weighted:
            other=weighted[L,k,law]
            diff=estimate[0]-float(other["return1"])
            otherspin=float(other["return1_eval_se"])
            row.update(importance_return1=float(other["return1"]),importance_kish=float(other["kish"]),
                       direct_minus_importance=diff,spin_only_difference_se=np.hypot(error[0],otherspin),
                       spin_only_difference_z=diff/np.hypot(error[0],otherspin))
        rows.append(row)
        groups[L,k,law]=(row,leave)
        for i,mm in enumerate(means):
            chains.append(dict(L=L,k=k,law=law,**meta[i],**dict(zip(COLS,mm)),
                          first_half=ret[i,:d//2].mean(),last_half=ret[i,-(d//2):].mean()))
    for L,k in sorted({(x,y) for x,y,_ in groups}):
        if (L,k,"flat") not in groups or (L,k,"matched") not in groups:continue
        f,lf=groups[L,k,"flat"];m,lm=groups[L,k,"matched"];l=lm-lf
        cs=np.sqrt((len(l)-1)*np.mean((l-l.mean())**2));ev=np.hypot(f["return1_chain_se"],m["return1_chain_se"])
        comparisons.append(dict(L=L,k=k,matched_minus_flat=m["return1"]-f["return1"],chain_se=ev,
                           calibration_se=cs,combined_se=np.hypot(ev,cs)))
    if rows:
        rows.sort(key=lambda r:(r["L"],r["k"],r["law"]))
        chains.sort(key=lambda r:(r["L"],r["k"],r["law"],int(r["chain"])))
        write("summary",rows)
        write("chains",chains)
    if comparisons:write("paired",comparisons)
    for row in rows:
        print(row["L"],row["k"],row["law"],row["start"],row["return1"],row["return1_se"],
              "Rhat",row["split_Rhat"],"CPU",row["cpu"])


def check(binary):
    from itertools import product
    L=2
    sites=np.array(list(product(range(L),repeat=3)))
    adj=(abs(sites[:,None]-sites[None,:]).sum(axis=-1)==1).astype(float)
    lap=np.diag(adj.sum(axis=1))-adj
    signs=np.array(list(product((-1,1),repeat=8)),float)
    weight=np.exp(.221654626/2*np.einsum("bi,bi->b",signs,signs@adj))
    rows=[]
    for m in (2,4):
        keep=np.array([0,1,3,4])[:m];w=np.array([1,.9,.7,.5])[:m];ss=signs[:,keep]
        spin0=weight/weight.sum();Y=ss@w;V=spin0@(Y*Y);a=w/np.sqrt(V)
        pi=a*((spin0*(ss@a))@ss);pi/=pi.sum()
        full=np.zeros(8);full[keep]=pi
        gc=np.linalg.inv(2*lap+np.eye(8)/8)-1
        H=np.linalg.pinv(2*lap+np.diag(full)-np.outer(full,full),hermitian=True)
        raw=dict(L=2,k=4,active=sites[keep],a=a,pi=pi,Cf=gc[np.ix_(keep,keep)],H=H[np.ix_(keep,keep)])
        for li,law in enumerate(("flat","matched")):
            B=2*lap+np.diag(np.full(8,1/8) if law=="flat" else full)
            cinv=np.linalg.inv(B);P=np.eye(8)-np.ones((8,8))/8
            X=np.zeros_like(signs);X[:,keep]=ss*a
            q=weight*np.exp(.5*np.einsum("bi,bi->b",X,X@cinv));q/=q.sum()
            df=np.einsum("bi,bi->b",X,X@gc)
            mn=np.einsum("bi,bi->b",X@P,X@cinv)
            vr=np.einsum("bi,bi->b",X@P,(X@P)@cinv)
            exact=q@ndtr((np.sqrt(df)-mn)/np.sqrt(vr))
            if not np.allclose(matrices(raw,law),cinv[np.ix_(keep,keep)],atol=1e-12):
                raise ArithmeticError("compressed added edge kernel disagrees with dense inverse")
            cfg=dict(start="exact",cap=2048,reps=12,burn=0,draws=512,stride=2,seed=198201+m*10+li)
            pk,bulk,meta=run(raw,law,cfg,binary)
            if pk is None:raise ArithmeticError("tiny CFTP did not complete")
            v,_,_=summaries(pk,bulk,raw,law);samples=v[:, :,0].mean(1)
            err=se(samples)
            if abs(samples.mean()-exact)>max(6*err,1e-8):raise ArithmeticError("tiny direct sampler mismatch")
            masks=pk[:,:,0].astype(int)
            true_masks=((ss>0)*(1<<np.arange(m))).sum(1)
            expected=np.bincount(true_masks,weights=q,minlength=1<<m)
            empirical=np.bincount(masks.ravel(),minlength=1<<m)/masks.size
            pair=np.where(((masks&1)==((masks>>1)&1)),1.,-1.).mean(1)
            target_pair=q@(ss[:,0]*ss[:,1])
            if abs(pair.mean()-target_pair)>6*se(pair):
                raise ArithmeticError("tiny sampled pair disagrees with the exact spin marginal")
            rows.append(dict(L=L,active=m,law=law,target_return1=exact,direct_return1=samples.mean(),
                        direct_se=err,pair_exact=target_pair,pair_direct=pair.mean(),pair_se=se(pair),
                        active_law_TV=.5*abs(empirical-expected).sum(),n=masks.size,
                        CFTP_depth=max(int(x["depth"]) for x in meta)))
    write("check",rows)
    print(rows)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("action",choices=("run","pilot","check","report"))
    p.add_argument("--binary",default="/tmp/tilted-cube-probe-direct")
    p.add_argument("--L",type=int);p.add_argument("--k",type=int,default=4)
    p.add_argument("--law",choices=("flat","matched"),default="flat")
    p.add_argument("--start",choices=("exact","mixed"),default="mixed")
    p.add_argument("--cap",type=int,default=1024);p.add_argument("--reps",type=int,default=12)
    p.add_argument("--burn",type=int,default=160);p.add_argument("--draws",type=int,default=256)
    p.add_argument("--stride",type=int,default=2);p.add_argument("--seed",type=int,default=1260568)
    args=p.parse_args()
    if args.action=="report":report();return
    if args.action=="check":check(args.binary);return
    L,k,law=args.L,args.k,args.law
    kernel=OUT/f"tilted-cube-probe.kernel-L{L}-k{k}.npz"
    snapshot=kernel.read_bytes()
    with np.load(io.BytesIO(snapshot)) as q:raw=dict(q)
    cfg={x:getattr(args,x) for x in ("start","cap","reps","burn","draws","stride","seed")}
    pk,bulk,meta=run(raw,law,cfg,args.binary)
    print("status",pk is not None,"L",L,"k",k,law,
          "CPU",sum(float(r["prepare_cpu"])+float(r["run_cpu"]) for r in meta),meta[:2],flush=True)
    if pk is None:raise SystemExit(3)
    if args.action=="run":
        output=OUT/f"{NAME}.L{L}-k{k}-{law}.npz"
        np.savez_compressed(output,L=L,k=k,law=law,packed=pk,bulk=bulk,
           cfg=json.dumps(cfg),meta=json.dumps(meta),kernel_hash=hashlib.sha256(snapshot).hexdigest())


if __name__=="__main__":
    main()
