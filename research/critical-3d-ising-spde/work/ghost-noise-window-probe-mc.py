# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""Full translation and cubic-orientation averages for the genuine periodic spin measure."""
import argparse
import csv
import gzip
import hashlib
import io
import json
import math
import os
import resource
import subprocess
import tempfile
import time
from pathlib import Path
import numpy as np
from scipy import fft

UNIT=Path(__file__).resolve().parents[1]
PREFIX="ghost-noise-window-probe-mc"
PILOT=609387143209
CAMPAIGN=18529674422837951
def dest(name):return UNIT/"output"/f"{PREFIX}-{name}"
def archive(R):return dest(f"R{R}.npz")
def timing():return time.process_time()
def child_time():
    r=resource.getrusage(resource.RUSAGE_CHILDREN)
    return r.ru_utime+r.ru_stime
def geom(R):
    L=8*R;n=L**3
    q=np.minimum(np.arange(L),L-np.arange(L))
    x=q/R;b=np.zeros(L);b[x<1]=np.exp(1-1/(1-x[x<1]**2))
    phi=np.einsum("i,j,k->ijk",b,b,b);mass=phi.sum()
    ix,iy,iz=np.indices((L,L,L));xx,yy,zz=q[ix],q[iy],q[iz]
    small=np.minimum(xx,yy);big=np.maximum(xx,yy)
    orbit=(big*(big+1)//2+small)*(L//2+1)+zz
    counts=np.bincount(orbit.ravel())
    first=np.full(len(counts),0);first[orbit.ravel()]=np.arange(n)
    strong=phi/mass;weak=np.roll(strong,L//2,axis=2)
    return L,n,mass,orbit,counts,first,strong,weak
def shell_means(a,orbit,count):return np.bincount(orbit.ravel(),weights=a.ravel())/count

# moments=(EA^2,EA^4,EAB,EA^3B,EA^2B^2,EG^2,EG^4), A=sum(phi*q)/sum(phi), G=M/N.
def reduce_draws(bitfile,R,draws,precision="double"):
    L,n,mass,orbit,count,first,u,v=geom(R)
    size=len(count);real=np.float64 if precision=="double" else np.float32
    data=np.memmap(bitfile,dtype=np.uint8,mode="r",shape=(draws,n//8))
    spectra=fft.rfftn(u,workers=1).real.astype(real)
    factors=[]
    for axis in range(3):
        shape=[1]*3;length=(L//2+1 if axis==2 else L);shape[axis]=length
        factors.append(spectra*(1+.5*(-1.)**np.arange(length).reshape(shape)).astype(real))
    fs=spectra.shape
    # Half records are stationary under an independent CFTP origin. Their differences provide the zero-mean null instrument.
    fields=np.zeros((2,4,size));moments=np.zeros((2,7));batch=max(2,min(40,220000//n))
    for half in range(2):
        accum=np.zeros((3,4,*fs),dtype=np.complex128);sums=np.zeros(7)
        for first_ix in range(half*draws//2,(half+1)*draws//2,batch):
            last=min(first_ix+batch,(half+1)*draws//2);total=last-first_ix
            q=np.unpackbits(np.asarray(data[first_ix:last]),axis=-1,bitorder="little").astype(real)
            q*=2;q-=1;q=q.reshape(total,L,L,L)
            G=q.mean((1,2,3)).reshape(total,1,1,1)
            Q=fft.rfftn(q,axes=(1,2,3),workers=1)
            A=fft.irfftn(Q*spectra,s=(L,L,L),axes=(1,2,3),workers=1)
            A2=A*A
            sums[0]+=A2.sum(dtype=float)/n;sums[1]+=(A2*A2).sum(dtype=float)/n
            sums[5]+=np.sum(G*G,dtype=float);sums[6]+=np.sum(G**4,dtype=float)
            QQ=(Q.real*Q.real+Q.imag*Q.imag)/n
            QQsum=QQ.sum(0,dtype=float);QQM2=(QQ*(G*G)).sum(0,dtype=float)
            for axis in range(3):
                B=np.roll(A,L//2,axis=axis+1);W=A+.5*B;W2=W*W
                sums[2]+=(A*B).sum(dtype=float)/(3*n);sums[3]+=(A2*A*B).sum(dtype=float)/(3*n)
                sums[4]+=(A2*B*B).sum(dtype=float)/(3*n)
                accum[axis,0]+=factors[axis]*QQsum
                cube=fft.rfftn(W2*W,axes=(1,2,3),workers=1)
                accum[axis,1]+=(Q*cube.conj()).sum(0,dtype=np.complex128)/n
                square=fft.rfftn(W2,axes=(1,2,3),workers=1)
                accum[axis,2]+=(G*Q*square.conj()).sum(0,dtype=np.complex128)/n
                accum[axis,3]+=factors[axis]*QQM2
        for axis in range(3):
            for k in range(4):
                t=fft.irfftn(accum[axis,k],s=(L,L,L),workers=1)
                t=np.swapaxes(t,axis,2)
                fields[half,k]+=shell_means(t,orbit,count)/(3*(draws//2))
        moments[half]=sums/(draws//2)
    return fields,moments

def read_spin(native,R,rep,seed,draws,stride,path):
    output=subprocess.check_output([native,str(8*R),str(rep),str(seed),str(draws),str(stride),str(path)],text=True)
    depth,work,prep,cpu=output.strip().split(",")
    return int(depth),int(work),float(prep),float(cpu)

def geometry_checks(native,tmp):
    R=1;draws=8;path=tmp/"test.bin";read_spin(native,R,7,PILOT,draws,1,path)
    L,n,mass,oid,counts,first,u,v=geom(R)
    arr=np.unpackbits(np.fromfile(path,dtype=np.uint8).reshape(draws,-1),axis=-1,bitorder="little").astype(float)*2-1
    arr=arr.reshape(draws,L,L,L)
    f,m=reduce_draws(path,R,draws);sf,sm=reduce_draws(path,R,draws,"single")
    error=0.
    for h,qq in enumerate(np.split(arr,2)):
        raw=np.zeros((4,*u.shape))
        mom=np.zeros(7)
        for axis in range(3):
            A=qq;B=np.roll(A,L//2,axis=axis+1);W=A+B/2;G=qq.mean((1,2,3))
            mom+=np.array([(A*A).mean(),(A**4).mean(),(A*B).mean(),(A**3*B).mean(),(A**2*B**2).mean(),(G*G).mean(),(G**4).mean()])/3
            vectors=(W,W**3,G[:,None,None,None]*W**2,G[:,None,None,None]**2*W)
            direct=np.zeros_like(raw)
            for i in np.ndindex(u.shape):
                shifted=np.roll(qq,tuple(-v for v in i),axis=(1,2,3))
                for k,z in enumerate(vectors):direct[(k,*i)]=(shifted*z).mean()
            raw+=np.swapaxes(direct,axis+1,3)/3
        error=max(error,np.max(np.abs(np.stack([shell_means(z,oid,counts) for z in raw])-f[h])),np.max(np.abs(mom-m[h])))
    return dict(direct_spin_orbit_max=float(error),float32_vs_float64_root=float(np.max(np.abs(sf-f))),float32_vs_float64_moment=float(np.max(np.abs(sm-m))))

def save_csv(path,rows):
    with path.open("w") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def pilot(native):
    with tempfile.TemporaryDirectory(prefix=PREFIX) as temp:
        tmp=Path(temp);stats=[]
        validation=geometry_checks(native,tmp)
        for R in (1,2,3,4):
            draws=160 if R<=2 else 64;path=tmp/"spins.bin"
            pre=timing();ct=child_time();ref=read_spin(native,R,0,PILOT,draws,2,path)
            sw=child_time()-ct;begin=timing();reduce_draws(path,R,draws);meas=timing()-begin
            stats.append(dict(R=R,L=8*R,draws=draws,CFTP_depth=ref[0],prep_cpu=ref[2],sweep_cpu=(ref[3]-ref[2])/(draws*2),measurement_cpu=meas/draws,
                              sampler_cpu=sw,reducer_cpu=timing()-pre))
    save_csv(dest("timing.csv"),stats);dest("check.json").write_text(json.dumps(validation,indent=2)+"\n")
    assert validation["direct_spin_orbit_max"]<3e-12
    print(stats,validation,flush=True)
def production(native):
    with dest("plan.csv").open() as f:plan=list(csv.DictReader(f))
    ledger=[]
    if dest("cost.csv").exists():
        with dest("cost.csv").open() as f:ledger=list(csv.DictReader(f))
    spent=sum(float(r["sampler_cpu"])+float(r["reducer_cpu"]) for r in ledger)
    with tempfile.TemporaryDirectory(prefix=PREFIX) as temp:
        tmp=Path(temp);spin=tmp/"spins.bin"
        for par in plan:
            R,reps,draws,stride=map(int,[par[k] for k in ("R","replicates","draws","stride")])
            if archive(R).exists():continue
            partial=dest(f"R{R}-partial.npz");roots=[];mom=[];cost=[]
            if partial.exists():
                with np.load(partial) as last:roots=list(last['root']);mom=list(last['mom']);cost=list(last['cost'])
                spent+=sum(c[3]+c[4] for c in cost)
            for rep in range(len(roots),reps):
                if spent>1578:raise RuntimeError(f"CPU cap at R={R} replicate={rep}")
                begin=timing();ct=child_time();depth,work,prepare,sc=read_spin(native,R,rep,CAMPAIGN,draws,stride,spin);sw=child_time()-ct
                r,m=reduce_draws(spin,R,draws);red=timing()-begin
                roots.append(r);mom.append(m);cost.append((depth,work,prepare,sw,red));spent+=sw+red
                if (rep+1)%8==0 or rep+1==reps:
                    pp=dest(f"R{R}-checkpoint.npz")
                    np.savez_compressed(pp,root=np.array(roots),mom=np.array(mom),cost=np.array(cost));pp.replace(partial)
                    print(f"R={R} {rep+1}/{reps} cumulative={spent:.1f}",flush=True)
            partial.replace(archive(R));cost=np.asarray(cost)
            ledger.append(dict(R=R,replicates=reps,draws=draws,stride=stride,sampler_cpu=cost[:,3].sum(),reducer_cpu=cost[:,4].sum(),
                        max_cftp_depth=int(cost[:,0].max()),sha256=hashlib.sha256(archive(R).read_bytes()).hexdigest()))
            save_csv(dest("cost.csv"),ledger)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("mode",choices=["pilot","sample"]);p.add_argument("--native",default="/tmp/ghost-noise-window-periodic");a=p.parse_args()
    (pilot if a.mode=="pilot" else production)(a.native)
