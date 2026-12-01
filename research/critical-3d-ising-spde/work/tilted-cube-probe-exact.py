# /// script
# dependencies = ["python-flint"]
# ///
"""Certified small free cubic side-window spin marginals and analytic Gaussian scores."""
import argparse,csv,gzip,itertools,math,subprocess,tempfile,time
from pathlib import Path
from flint import arb,arb_mat,ctx
ctx.prec=256
ROOT=Path(__file__).resolve().parents[1]
STEM="tilted-cube-probe-exact"
BETA=arb(221654626)/10**9
ZERO=arb(0);ONE=arb(1);TWO=arb(2)
def out(s):return ROOT/"output"/f"{STEM}-{s}"
def bounds(x):
    if not x.is_finite():raise ArithmeticError("non-finite interval")
    if x.is_zero():return 0.,0.
    if x.is_exact() and x==1:return 1.,1.
    return math.nextafter(float(x.lower()),-math.inf),math.nextafter(float(x.upper()),math.inf)
def dump(path,rows):
    with path.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n");w.writeheader();w.writerows(rows)
def span(row,**vals):
    for k,q in vals.items():row[k+"_lo"],row[k+"_hi"]=bounds(q)
    return row
def encode(index,L):
    x,y,z=index;return x*L*L+z*L+y
def vertices(L):return sorted(itertools.product(range(L),repeat=3),key=lambda x:encode(x,L))
def bump(n,d):
    if abs(n)>=d:return ZERO
    return (ONE-arb(d*d)/(d*d-n*n)).exp()
def source(L):
    return [bump(4*(2*x+1)-L,L)*bump(5*(2*y+1-L),2*L)*bump(5*(2*z+1-L),2*L) for x,y,z in vertices(L)]
def integrate_spin():
    with tempfile.TemporaryDirectory(prefix="ising-cubic-law-") as t:
        tmp=Path(t);exe=tmp/"marginal"
        subprocess.run(["c++","-std=c++20","-O3",str(ROOT/"work"/f"{STEM}.cpp"),"-o",str(exe)],check=True)
        with out("energy.csv.gz").open("wb") as dst,gzip.GzipFile(filename="",fileobj=dst,mode="wb",mtime=0) as compressed:
            for L in (3,4):
                p=tmp/f"{L}.csv";subprocess.run([exe,str(L),str(p)],check=True)
                with p.open("rb") as src:
                    header=src.readline()
                    if L==3:compressed.write(header)
                    compressed.write(src.read())
def states(L,x):
    S=[i for i,w in enumerate(x) if w>0];assert all(x[i].contains(x[S[0]]) for i in S)
    assert len(S)=={3:1,4:4,5:1}[L];m=len(S)
    if L in (3,4):
        E=3*L*L*(L-1);q=(-2*BETA).exp();powers=[q**j for j in range(E+1)]
        hist=[[0]*(E+1) for k in range(1<<m)]
        with gzip.open(out("energy.csv.gz"),"rt") as f:
            for r in csv.DictReader(f):
                if int(r["L"])==L:hist[int(r["source_mask"])][int(r["disagreements"])]=int(r["count"])
        assert all(sum(a)==(1<<(L**3-m)) for a in hist)
        assert all(h==hist[(1<<m)-1-j] for j,h in enumerate(hist))
        raw=[sum((c*v for c,v in zip(h,powers) if c),ZERO) for h in hist]
        how="integer free-layer polynomial"
    else:
        # A zero-field spin has the exact fair marginal on the entire finite cube.
        raw=[ONE,ONE];how="one-site spin-flip symmetry"
    pr=[z/sum(raw) for z in raw]
    if m==1:
        assert all(z.contains(ONE/2) for z in pr);pr=[ONE/2,ONE/2]
    spins=[tuple(1-2*((k>>i)&1) for i in range(m)) for k in range(1<<m)]
    M=[x[S[0]]*sum(s) for s in spins]
    V=sum(p*v*v for p,v in zip(pr,M));a=[x[i]/V.sqrt() for i in S]
    X=[tuple(q*s for q,s in zip(a,ss)) for ss in spins];Y=[a[0]*sum(s) for s in spins]
    d=3-sum(p*(y*y)*(y*y) for p,y in zip(pr,Y))
    pi=[sum(p*xx[j]*y for p,xx,y in zip(pr,X,Y)) for j in range(m)]
    assert all((v-ONE/m).contains(0) for v in pi) and sum(pi).contains(1)
    # The active atoms are a single geometric orbit. All these pi masses equal 1/m exactly.
    return S,spins,M,V,a,X,Y,d,pr,how
def phi(z):return (-z/TWO.sqrt()).erfc()/2
def energy_matrix(L,K,S,p):
    vs=vertices(L);n=L**3;m=len(S);B=arb_mat(n,n);rhs=arb_mat(n,m+1)
    for (x,y,z) in vs:
        coord=(x,y,z);i=encode(coord,L);B[i,i]=p[i];rhs[i,m]=ONE/n
        for k in range(3):
            if coord[k]==0:continue
            adj=list(coord);adj[k]-=1;j=encode(adj,L)
            B[i,i]+=K;B[j,j]+=K;B[i,j]-=K;B[j,i]-=K
    for j,i in enumerate(S):rhs[i,j]=ONE
    z=B.solve(rhs);proj=B*z-rhs
    assert all(proj[i,j].contains(0) for i in range(n) for j in range(m+1))
    block=[[z[i,j] for j in range(m)] for i in S];cross=[z[i,m] for i in S]
    assert all((cross[j]-sum(z[i,j] for i in range(n))/n).contains(0) for j in range(m))
    return block,cross,sum(z[i,m] for i in range(n))/n
def quadratic(xx,b):
    return sum(v*sum(w*entry for w,entry in zip(xx,row)) for v,row in zip(xx,b))
def compute(L):
    x=source(L);S,spins,M,V,a,X,Y,d,pr,how=states(L,x);N=L**3;m=len(S)
    nu0=[p*(y*y/2).exp() for p,y in zip(pr,Y)];Znu=sum(nu0);nu=[q/Znu for q in nu0]
    site=[];state=[];rows=[];diffrows=[];conditional=[];p0=ONE/N
    for c,wi in zip(vertices(L),x):
        i=encode(c,L);at=(S.index(i) if i in S else -1)
        site.append(span(dict(L=L,site=i,x=c[0],y=c[1],z=c[2]),raw_weight=wi,a=a[at] if at>=0 else ZERO,pi=ONE/m if at>=0 else ZERO))
    for k,(s,p,y,v,nuq) in enumerate(zip(spins,pr,Y,M,nu)):
        state.append(span(dict(L=L,support_bits=m,source_mask=k,spins=" ".join(map(str,s)),method=how),physical_mass=p,M=v,Y=y,hubbard_mass=nuq))
    for k in (1,4,16):
        ku=arb(k)/L;qu=[];plans={}
        for kind in ("flat","pi"):
            pst=[p0]*N if kind=="flat" else [ONE/m if j in S else ZERO for j in range(N)]
            block,cross,uu=energy_matrix(L,ku,S,pst)
            if kind=="flat":
                assert (uu-1).contains(0) and all((v-1).contains(0) for v in cross)
            else:
                for h in range(m):assert (sum(block[h])/m-1).contains(0)
            qs=[];base=[];mcommon=[];vcommon=[];deg=[]
            for idx,(sig,xx,y) in enumerate(zip(spins,X,Y)):
                xbx=quadratic(xx,block);xu=sum(v*w for v,w in zip(xx,cross));y2=y*y
                q=xbx-y2;m0=xbx-y*xu;v0=xbx-2*y*xu+y2*uu
                aligned=kind=="pi" and all(s==sig[0] for s in sig)
                if aligned:
                    assert q.contains(0) and m0.contains(0);q=ZERO;m0=ZERO
                else:assert q>0
                assert v0>0
                if kind=="flat":
                    assert (v0-q).contains(0) and (m0-q).contains(0)
                    qu.append(q);m0=q;v0=q
                qs.append(q);base.append(nu[idx]*(q/2).exp());mcommon.append(m0/qu[idx].sqrt());vcommon.append(v0/qu[idx]);deg.append(int(aligned))
            den=sum(base)
            if all(deg):
                assert den.contains(1);den=ONE
            pw=[v/den for v in base]
            avg=lambda z:sum(w*q for w,q in zip(pw,z))
            cf0=[phi(-v/g.sqrt()) for v,g in zip(mcommon,vcommon)]
            cf1=[phi((1-v)/g.sqrt()) for v,g in zip(mcommon,vcommon)]
            nr=[q.sqrt() if not z else ZERO for q,z in zip(qs,deg)]
            native0=[phi(-v) for v in nr];native1=[phi(1-v) for v in nr]
            D=sum(q*h/2 for q,h in zip(pw,qs))
            vals=dict(common_le1=avg(cf1),common_le0=avg(cf0),common_mean=avg(mcommon),
                  native_le1=avg(native1),native_le0=avg(native0),native_mean=avg(nr),
                  log_Zratio=den.log(),Zratio=den,actual_native_zero_probability=avg(deg),actual_D=D,
                  ref_common_le1=sum(p*phi(1/g.sqrt()) for p,g in zip(nu,vcommon)),ref_common_le0=ONE/2,ref_common_mean=ZERO)
            if kind=="flat":
                assert all((vals["common_"+name]-vals["native_"+name]).contains(0) for name in ("mean","le0","le1"))
            plans[kind]=vals
            rows.append(span(dict(L=L,R=L,N=N,support=m,k=k,K=str(k)+"/"+str(L),mass=kind,spin_method=how),
                        V_raw=V,d=d,Znu=Znu,**vals))
            for i in range(len(spins)):
                conditional.append(span(dict(L=L,k=k,mass=kind,source_mask=i,native_zero=deg[i]),actual_spin_weight=pw[i],
                    native_squared_shift=qs[i],common_cond_mean=mcommon[i],common_cond_variance=vcommon[i],
                    common_cond_le1=cf1[i],common_cond_le0=cf0[i]))
        flat,pi=plans["flat"],plans["pi"]
        diffrows.append(span(dict(L=L,k=k),pi_minus_flat_common_le1=pi["common_le1"]-flat["common_le1"],
             pi_minus_flat_common_le0=pi["common_le0"]-flat["common_le0"],flat_minus_pi_common_mean=flat["common_mean"]-pi["common_mean"],
             flat_minus_pi_log_Zratio=flat["log_Zratio"]-pi["log_Zratio"]))
    return rows,state,site,conditional,diffrows
def main(rebuild):
    start=time.process_time()
    if rebuild or not out("energy.csv.gz").exists():integrate_spin()
    tables=[[] for _ in range(5)]
    for L in (3,4,5):
        for arr,part in zip(tables,compute(L)):arr.extend(part)
    for name,table in zip(("summary","states","sites","conditional","difference"),tables):dump(out(name+".csv"),table)
    for z in tables[0]:
        if z["k"]==4:print(z["L"],z["mass"],"le1",z["common_le1_lo"],"le0",z["common_le0_lo"],"ES",z["common_mean_lo"],"native1",z["native_le1_lo"],"logZ",z["log_Zratio_lo"],flush=True)
    print("Gaussian interval postprocessing CPU",time.process_time()-start,flush=True)
if __name__=="__main__":
    q=argparse.ArgumentParser();q.add_argument("--rebuild",action="store_true");args=q.parse_args();main(args.rebuild)
