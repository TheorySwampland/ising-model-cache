# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""Common unweighted return statistic under two local Gaussian nets on the same free spin cube."""
import argparse
import csv
from itertools import product
from pathlib import Path
import numpy as np
from scipy.linalg import solve
from scipy.special import ndtr

OUT=Path(__file__).resolve().parents[1]/"output"
def path(name):
    return OUT/f"tilted-cube-probe.{name}"

def write(name,rows):
    with path(name).open("w",newline="") as f:
        fields=list(dict.fromkeys(k for r in rows for k in r))
        obj=csv.DictWriter(f,fieldnames=fields,lineterminator="\n");obj.writeheader();obj.writerows(rows)

def green(L,active,k,mass):
    """Sum eight reflected Green functions of the doubled periodic lattice, origin mode removed."""
    n=2*L
    moment=np.arange(n)
    eig=4*np.sin(np.pi*moment/n)**2
    lam=eig[:,None,None]+eig[None,:,None]+eig[None,None,:L+1]
    uniform=(k/L)*lam+mass;uniform[0,0,0]=1.
    inverse=1/uniform;inverse[0,0,0]=0.
    torus=np.fft.irfftn(inverse,s=(n,n,n),axes=(0,1,2))
    S=active.shape[0];mat=np.zeros((S,S))
    for signs in product((False,True),repeat=3):
        indices=[]
        for axis,reflection in enumerate(signs):
            source=active[:,axis]
            indices.append((source[:,None]-(-source-1 if reflection else source)[None,:])%n)
        mat+=torus[tuple(indices)]
    return (mat+mat.T)/2

def symmetrize(x,coords,L):
    xx=coords[:,0];yy,zz=np.abs(coords[:,1]-L//2),np.abs(coords[:,2]-L//2)
    _,group=np.unique(np.stack((xx,np.maximum(yy,zz),np.minimum(yy,zz)),axis=1),axis=0,return_inverse=True)
    return np.stack([np.bincount(group,weights=row)[group]/np.bincount(group)[group] for row in x])

def calibrate(data,L):
    active=data["coords"].astype(int);w=data["w"].astype(float)
    gv=symmetrize(np.array(data["cal_g"],float),active,L)
    v=np.array(data["cal_v"],float);m4=data["cal_m4"]
    err=np.max(abs(gv@w-v)/v)
    if err>1.e-9:raise ArithmeticError(("uncontracted FK calibration",err))
    V=v.mean();pi=w*gv.mean(0)/V
    if pi.min()<=0 or abs(pi.sum()-1)>1.e-9:raise ArithmeticError("physical mass")
    pi/=pi.sum()
    G=len(v);vl=(v.sum()-v)/(G-1);gvl=(gv.sum(0)-gv)/(G-1)
    pil=gvl*w/vl[:,None]
    pil/=pil.sum(1)[:,None]
    d0=3-m4.mean()/V**2
    dl=3-(m4.sum()-m4)/(G-1)/vl**2
    return active,w,V,pi,vl,pil,d0,jk(dl),jk(vl),gv

def jk(leaves):
    leaves=np.asarray(leaves)
    return np.sqrt((len(leaves)-1)*np.mean((leaves-leaves.mean(axis=0))**2,axis=0))

def kernel(L,k,active,w,V,pi):
    G=green(L,active,k,0.)
    Cf=green(L,active,k,1/L**3)
    E=np.diag(pi)-np.outer(pi,pi)
    H=solve(np.eye(len(pi))+G@E,G)
    asym=np.max(abs(H-H.T))
    H=(H+H.T)/2
    if asym>2.e-10:raise ArithmeticError("restricted Green symmetry")
    f=path(f"kernel-L{L}-k{k}.npz");tmp=f.with_name(f.stem+".tmp.npz")
    np.savez_compressed(tmp,L=L,k=k,active=active,w=w,a=w/np.sqrt(V),pi=pi,Cf=Cf,H=H,V=V);tmp.replace(f)
    return Cf,H

def folds(data,nsite):
    samples=data["packed"]
    for group in samples:
        yield np.unpackbits(group.reshape(-1,group.shape[-1]),axis=1,count=nsite,bitorder="little").astype(float)*2-1

def grad_jk(logv_grad,mass_grad,vl,pil,V,pi):
    return logv_grad*np.log(vl/V)+(pil-pi)@mass_grad

def calculate(data,L,k,cal,Cf,H,diagnostic=False):
    active,w,V,pi,vl,pil,d0,dse,vse,_=cal
    gnum=data["packed"].shape[0];S=len(w);hp=H@pi;php=pi@hp
    calnum=len(vl)
    types=("reference","matched_reference","flat","matched")
    outputs=("return1","return0","common_mean","own_return1","D")
    # Each array stores sums of the actual target's weights or conditional observables.
    store={t:[] for t in types};latest={t:-np.inf for t in types}
    deriv={t:np.zeros((5,S+1)) for t in types}
    evalrow=[]
    a=w/np.sqrt(V)
    for group,spins in enumerate(folds(data,S)):
        X=spins*a;Y=X.sum(axis=1);f=X@Cf;df=np.einsum("ij,ij->i",X,f);sf=np.sqrt(df)
        h0=X@H;xp=h0@pi
        common=np.einsum("ij,ij->i",X,h0)
        dp=common-2*Y*xp+Y*Y*php
        hf=h0-xp[:,None];h=hf+Y[:,None]*(1-hp+php)
        if df.min()<=0 or dp.min() < -1e-10:raise ArithmeticError("negative conditional energy")
        dp=dp.clip(0)
        for typ in types:
            if typ=="matched":
                D=dp/2;mu=(common-Y*xp)/sf;var=common/df
            elif typ=="flat":
                D=df/2;mu=sf;var=np.ones_like(Y)
            elif typ=="matched_reference":
                D=np.zeros_like(Y);mu=np.zeros_like(Y);var=common/df
            else:
                D=np.zeros_like(Y);mu=np.zeros_like(Y);var=np.ones_like(Y)
            l=Y**2/2+D
            # A fixed, deterministic upper bound is unnecessary; rescale all previous sums together.
            scale=max(latest[typ],l.max())
            if scale>latest[typ] and np.isfinite(latest[typ]):
                c=np.exp(latest[typ]-scale)
                for row in store[typ]:
                    row[:9]*=c;row[9]*=c*c;row[10]*=c
                deriv[typ]*=c
            latest[typ]=scale;t=np.exp(l-scale);sd=np.sqrt(var)
            z=(1-mu)/sd;z0=-mu/sd
            f1=ndtr(z);f0=ndtr(z0);Smean=mu;own=ndtr(1-np.sqrt(2*D))
            vals=(f1,f0,Smean,own,D)
            sums=np.array([t.sum(),*[t@x for x in vals],t@(f1*f1),t@(Y*Y),t@l,t@t,t.max()])
            store[typ].append(sums)
            # Derivatives for E[1{S_flat<=1}] and its paired difference.
            density=np.exp(-z*z/2)/np.sqrt(2*np.pi)
            deriv[typ][0,0]+=t@(-f1*l+density*mu/(2*sd))
            deriv[typ][1,0]+=t@(-l)
            if typ=="matched":
                # d B^{-1} = -B^{-1} diag(d pi) B^{-1}; h,hf are its two active solutions.
                deriv[typ][0,1:]+=((-.5*t*f1)@(h*h)
                    +(t*density/(sf*sd))@(h*hf)
                    +(.5*t*density*z/(df*var))@(hf*hf))
                deriv[typ][1,1:]+=(-.5*t)@(h*h)
            elif typ=="matched_reference":
                deriv[typ][0,1:]+=(.5*t*density*z/(df*var))@(hf*hf)
            evalrow.append(dict(L=L,k=k,group=group,law=typ,draws=len(Y),max_logweight=l.max(),
                local_shift=scale,weight=sums[0],weight2=sums[9],return1=sums[1],return0=sums[2],
                common_mean=sums[3],own_return1=sums[4],D=sums[5],return_squared=sums[6],Y2=sums[7]))
    rows=[];influence={};total_logZ={}
    for typ in types:
        mat=np.stack(store[typ]);c=mat.sum(0);mean=c[1:6]/c[0]
        deleted=(c[None,:]-mat)
        leave=deleted[:,1:6]/deleted[:,0,None]
        n=data["packed"].shape[0]*np.prod(data["packed"].shape[1:-1])
        total_logZ[typ]=latest[typ]+np.log(c[0]/n)
        Q=mean[0]
        grad=(deriv[typ][0]-Q*deriv[typ][1])/c[0]
        caleaves=grad_jk(grad[0],grad[1:],vl,pil,V,pi)
        influence[typ]=(leave[:,0],caleaves)
        s_eval=jk(leave)[0];s_cal=jk(caleaves)
        rows.append(dict(L=L,R=L,k=k,K=k/L,law=typ,support=S,V=V,V_se=vse,binder=d0,binder_se=dse,
            **dict(zip(outputs,mean)),**dict(zip((x+"_eval_se" for x in outputs),jk(leave))),
            return1_cal_se=s_cal,return1_se=np.hypot(s_eval,s_cal),
            logZ=total_logZ[typ],conditional_variance=c[6]/c[0]-Q**2,
            kish=c[0]**2/c[9],kish_fraction=c[0]**2/(c[9]*n),faces=int(n),
            group_weight_ess=c[0]**2/(mat[:,0]@mat[:,0]),groups=gnum,
            max_group_weight=mat[:,0].max()/c[0],max_oneface_weight=mat[:,10].max()/c[0],
            return_eff=(c[6]/c[0]-Q**2)/s_eval**2 if s_eval>1e-12 else np.nan))
    for row in rows:row["logZ_over_nu"]=row["logZ"]-total_logZ["reference"]
    lead={t:v for t,v in zip(types,rows)}
    f,p=influence["flat"],influence["matched"];diff=lead["matched"]["return1"]-lead["flat"]["return1"]
    diff_eval=jk(p[0]-f[0]);diff_cal=jk(p[1]-f[1])
    pairs=dict(L=L,k=k,matched_minus_flat=diff,eval_se=diff_eval,cal_se=diff_cal,total_se=np.hypot(diff_eval,diff_cal))
    return rows,pairs,evalrow

def main():
    p=argparse.ArgumentParser();p.add_argument("--sizes",nargs="+",type=int,default=[9,17,25])
    p.add_argument("--k",nargs="+",type=int,default=[4,1,16]);p.add_argument("--kernels-only",action="store_true")
    arg=p.parse_args();allrows=[];paired=[];group=[]
    for L in arg.sizes:
        src=OUT/f"tilted-cube-probe-spin.L{L}.npz"
        if not src.exists() and arg.kernels_only:src=OUT/f"tilted-cube-probe-spin.cal-L{L}.npz"
        with np.load(src) as raw:
            data={key:raw[key] for key in ("coords","w","cal_g","cal_v","cal_m4")}
            if not arg.kernels_only:data["packed"]=raw["packed"]
        cal=calibrate(data,L);active,w,V,pi,*_=cal
        for k in arg.k:
            Cf,H=kernel(L,k,active,w,V,pi)
            print("kernel",L,k,flush=True)
            if not arg.kernels_only:
                result,pairs,records=calculate(data,L,k,cal,Cf,H)
                allrows.extend(result);paired.append(pairs);group.extend(records)
                print("return",L,k,pairs,flush=True)
                write("summary.csv",allrows);write("paired.csv",paired);write("groups.csv",group)

if __name__=="__main__":main()
