# /// script
# dependencies = ["numpy","scipy"]
# ///
"""Check the data reduction in spin space, the independent-spin special case and sealed streams."""
import csv,hashlib,importlib.util,json,sys,tempfile
from pathlib import Path
import numpy as np
p=Path(__file__).with_name("ghost-noise-window-probe-mc-analysis.py")
sp=importlib.util.spec_from_file_location("ghost_analysis",p);ana=importlib.util.module_from_spec(sp);sys.modules[sp.name]=ana;sp.loader.exec_module(ana)
base=ana.base
def direct_shape(R):
    L,n,B,oid,count,_,w,_=base.geom(R)
    rng=np.random.default_rng(8013412+R);draws=6
    spin=2*rng.integers(0,2,(draws,L,L,L),dtype=np.int8)-1
    with tempfile.TemporaryDirectory() as temp:
        path=Path(temp)/"bits";np.packbits((spin.reshape(draws,n)==1),axis=1,bitorder="little").tofile(path)
        roots,moms=base.reduce_draws(path,R,draws)
    vx,vy,vz=np.where(w>0);A=np.zeros_like(spin,dtype=float)
    for x,y,z in zip(vx,vy,vz):A+=w[x,y,z]*np.roll(spin,(-int(x),-int(y),-int(z)),axis=(1,2,3))
    err=0.
    # Direct positions with at least one nontrivial member of their reflection orbit.
    check=np.unique([oid[a%L,b%L,c%L] for a,b,c in ((0,0,0),(1,0,0),(2,1,2),(0,0,2),(0,0,L//2),(L//2,L//2,4),(L//2,1,3),(3,2,1))])
    for j,(qs,win) in enumerate(zip(np.split(spin,2),np.split(A,2))):
        G=qs.mean((1,2,3));gm=G[:,None,None,None]
        output=np.zeros((4,len(check)));mom=np.zeros(7)
        for ax in range(3):
            weak=np.roll(win,L//2,axis=ax+1);W=win+weak/2
            mom+=np.array([(win**2).mean(),(win**4).mean(),(win*weak).mean(),(win**3*weak).mean(),(win**2*weak**2).mean(),(G**2).mean(),(G**4).mean()])/3
            for col,o in enumerate(check):
                for vec in zip(*np.where(oid==o)):
                    shift=list(vec);shift[ax],shift[2]=shift[2],shift[ax]
                    s=np.roll(qs,tuple(-int(x) for x in shift),axis=(1,2,3))
                    output[:,col]+=np.array([(s*W).mean(),(s*W**3).mean(),(s*gm*W**2).mean(),(s*gm**2*W).mean()])/(3*count[o])
        err=max(err,np.max(np.abs(output-roots[j][:,check])),np.max(np.abs(mom-moms[j])))
    return float(err)
def exact_beta_zero(R):
    L,n,B,oid,count,reps,A,Bw=base.geom(R);W=A+.5*Bw;v=np.sum(W**2);s=W.sum();a2=np.sum(A**2)
    fields=np.stack((W,3*v*W-2*W**3,(v+2*s*W-2*W**2)/n,W/n+2*(s-W)/n**2))
    r=np.tile(fields.reshape(4,-1)[:,reps],(64,2,1,1))
    m=np.tile([a2,3*a2**2-2*np.sum(A**4),0.,0.,a2**2,1/n,3/n**2-2/n**3],(64,2,1))
    eps=2.**-10;d=ana.Instrument(R,r,m,eps,True)
    out,c,pi,_,_=d.aggregate(np.ones(64,dtype=bool),extra="profile");wt=W+eps/B;V=(wt**2).sum()
    cc=1-wt**2/V;pp=wt**2/V;en=0.
    for a in range(3):
        pv=np.roll(pp,-1,axis=a);cv=np.roll(cc,-1,axis=a)
        en+=np.sum(pp*pv*(cc-cv)**2/(cc*cv))
    # beta zero is especially ill-conditioned in the bridge, so use absolute + relative tolerance.
    ref=en*R**2*n
    return [float(np.max(abs(c[oid]-cc))),float(abs(ref-out["amp"])/(1+ref)),float(abs(V-out["variance_raw_source"]))]
MOD=(1<<64)-1
def mix(x):
    x=(x+0x9e3779b97f4a7c15)&MOD;x=((x^(x>>30))*0xbf58476d1ce4e5b9)&MOD
    x=((x^(x>>27))*0x94d049bb133111eb)&MOD;return x^(x>>31)
def rot(x,n):return ((x<<n)&MOD)|(x>>(64-n))
def step(t):
    x,y=t;y^=x;return rot(x,49)^y^((y<<21)&MOD),rot(y,28)
def streams():
    with base.dest("cost.csv").open() as f:ledger=list(csv.DictReader(f))
    start=set();count=0
    def add(seed):
        a=mix(seed);s=(a,mix(a))
        if s in start:raise ArithmeticError("reused stream state")
        start.add(s)
    for row in ledger:
        R=int(row["R"]);H=8*R;path=base.archive(R)
        if hashlib.sha256(path.read_bytes()).hexdigest()!=row["sha256"]:raise ArithmeticError("archive checksum")
        with np.load(path) as z:
            c=z["cost"];r=z["root"];m=z["mom"]
            if not(len(c)==len(r)==len(m)==64 and np.isfinite(r).all() and np.isfinite(m).all()):raise ArithmeticError("records")
        span=max(8,H**2//16)
        for rep,line in enumerate(c):
            depth=int(line[0]);work=int(line[1]);assert work==2*depth-span
            key=lambda domain:mix(base.CAMPAIGN^domain^mix(H+0x92b70b910)^mix(rep+0xc4a099a70))
            add(key(0xb1e2dd9b78cdf612));seed=key(0x70219ed5cb8a634f)
            for b in range(-depth//span,0):add(mix(seed^mix(b&MOD)))
            count+=1
    for s in start:
        for _ in range(16):
            s=step(s)
            if s in start:raise ArithmeticError("nearby PRNG stream origin")
    return dict(sealed_size_count=len(ledger),complete_chains=count,different_stream_origins=len(start),checked_leading_offsets=16)
if __name__=="__main__":
    direct={str(r):direct_shape(r) for r in (2,3)};bzero={str(r):exact_beta_zero(r) for r in (1,2,3,4)}
    result=dict(direct_root_and_scalar_max_error=direct,beta_zero_error_c_relenergy_V=bzero,**streams())
    if max(direct.values())>1e-12 or np.max(list(bzero.values()))>2e-11:raise ArithmeticError(result)
    base.dest("validation.json").write_text(json.dumps(result,indent=2)+"\n");print(result,flush=True)
