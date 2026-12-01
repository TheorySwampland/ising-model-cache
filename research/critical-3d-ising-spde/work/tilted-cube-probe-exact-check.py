# /// script
# dependencies = ["numpy","scipy"]
# ///
"""Alternate transverse-pinned spin transfer and independent dense Gaussian projection checks."""
import csv,gzip,json,math
from pathlib import Path
import numpy as np
from scipy.special import ndtr
from scipy.linalg import solve
ROOT=Path(__file__).resolve().parents[1]/"output"
NAME="tilted-cube-probe-exact"
def read(suffix):
    with (ROOT/(NAME+"-"+suffix+".csv")).open() as f:return list(csv.DictReader(f))
def transverse(L):
    # New planes are z=constant, so the face-centred 4-site source is spread over two planes.
    beta=.221654626;edge=math.exp(-2*beta);n=L*L;s=np.arange(1<<n,dtype=np.uint64)
    pos=[(x,y,z) for x in range(L) for z in range(L) for y in range(L)
         if 0<8*(2*x+1)<4*L and abs(5*(2*y+1-L))<2*L and abs(5*(2*z+1-L))<2*L]
    h=np.zeros(len(s),dtype=int)
    for y in range(L):
        for x in range(L):
            i=y*L+x
            if x:h+=((s>>i^s>>(i-1))&1).astype(int)
            if y:h+=((s>>i^s>>(i-L))&1).astype(int)
    intra=edge**h;weight=[]
    for mask in range(1<<len(pos)):
        vec=intra.copy()
        for z in range(L):
            if z:
                for j in range(n):
                    a=vec.reshape(-1,2,1<<j);lo=a[:,0,:].copy()
                    a[:,0,:]+=edge*a[:,1,:];a[:,1,:]+=edge*lo
                vec*=intra
            for k,(x,y,z0) in enumerate(pos):
                if z0==z:vec[((s>>(y*L+x))&1)!=((mask>>k)&1)]=0
        weight.append(vec.sum())
    return np.array(weight)/sum(weight)
def check():
    moments=read("summary");states=read("states");sites=read("sites");max_spin=0.;max_score=0.;max_flip=0.;min_w=1
    for L in (3,4,5):
        st=[r for r in states if int(r["L"])==L];tab=[r for r in sites if int(r["L"])==L]
        n=L**3;u=np.full(n,1/n);pi=np.array([float(r["pi_lo"]) for r in tab]);a=np.array([float(r["a_lo"]) for r in tab])
        active=np.flatnonzero(a);spins=np.array([list(map(int,r["spins"].split())) for r in st])
        mu=np.array([float(r["physical_mass_lo"]) for r in st]);mu/=mu.sum()
        if L<5:max_spin=max(max_spin,float(max(abs(transverse(L)-mu))))
        assert len(active)==(4 if L==4 else 1)
        XX=np.zeros((len(st),n));XX[:,active]=spins*a[active];Y=XX.sum(1)
        nu=mu*np.exp(Y**2/2);nu/=nu.sum();M=np.array([float(r["M_lo"]) for r in st])
        originalV=mu@(M*M);d=3-mu@(Y**4);max_flip=max(max_flip,float(max(abs(mu-mu[::-1]))))
        def idx(x,y,z):return x*L**2+z*L+y
        Lap=np.zeros((n,n))
        for j,r in enumerate(tab):
            x,y,z=(int(r[k]) for k in ("x","y","z"))
            for k,p in enumerate((x,y,z)):
                if not p:continue
                co=[x,y,z];co[k]-=1;i=idx(*co);Lap[i,i]+=1;Lap[j,j]+=1;Lap[j,i]-=1;Lap[i,j]-=1
        for k in (1,4,16):
            qflat=None
            for name,p in (("flat",u),("pi",pi)):
                B=(k/L)*Lap+np.diag(p);C=solve(B,np.eye(n),assume_a="pos")
                wx=XX@C
                q=np.einsum("bi,bi->b",wx,XX)-Y**2
                if name=="flat":qflat=q.copy()
                else:q[np.max(spins,1)==np.min(spins,1)]=0
                assert np.min(q)>=0
                R=XX-Y[:,None]*u;mean=np.einsum("bi,bi->b",R,wx)/np.sqrt(qflat);var=np.einsum("bi,bi->b",R,R@C)/qflat
                ref=np.exp(q/2)@nu;rho=nu*np.exp(q/2)/ref
                vals=dict(V_raw=originalV,d=d,common_le0=rho@ndtr(-mean/np.sqrt(var)),
                    common_le1=rho@ndtr((1-mean)/np.sqrt(var)),common_mean=rho@mean,
                    native_le0=rho@ndtr(-np.sqrt(q)),native_le1=rho@ndtr(1-np.sqrt(q)),native_mean=rho@np.sqrt(q),
                    log_Zratio=np.log(ref))
                row=next(r for r in moments if int(r["L"])==L and int(r["k"])==k and r["mass"]==name)
                max_score=max(max_score,max(abs(float(row[f+"_lo"])-v) for f,v in vals.items()))
                min_w=min(min_w,float(var.min()))
    assert max_score<2e-12 and max_spin<5e-15
    res=dict(precision_bits=256,transverse_vs_integer_spin_max_difference=max_spin,dense_vs_interval_max_absolute_difference=max_score,
             minimum_common_conditional_variance=min_w,spin_flip_max_difference=max_flip)
    (ROOT/(NAME+"-check.json")).write_text(json.dumps(res,indent=2)+"\n");print(res,flush=True)
if __name__=="__main__":check()
