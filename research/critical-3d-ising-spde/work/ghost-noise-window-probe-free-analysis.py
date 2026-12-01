# /// script
# dependencies = ["numpy","scipy"]
# ///
"""Independent-group interval and four-distinct-foreground U-statistic on all real free-box edges."""
import argparse,csv,gzip,itertools,math,os,struct
from pathlib import Path
import numpy as np
from scipy.stats import t
ROOT=Path(__file__).resolve().parents[1]
def file(name):return Path(os.environ.get("GHOST_FREE_OUTPUT",ROOT/"output"))/f"ghost-noise-window-probe-free.{name}"
def save(name,rows):
    target=file(name);tmp=target.with_name(target.name+".tmp")
    if name.endswith(".gz"):
        import io
        s=io.StringIO();wr=csv.DictWriter(s,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
        tmp.write_bytes(gzip.compress(s.getvalue().encode(),compresslevel=5,mtime=0))
    else:
        with tmp.open("w") as f:
            wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
    tmp.replace(target)
def load(R,prefix=""):
    with gzip.open(file(f"{prefix}R{R}.bin.gz"),"rb") as f:s=f.read()
    r,n,origins,steps,O,k=struct.unpack_from("<6i",s);assert r==R and k==11
    v=np.frombuffer(s,dtype="<f8",offset=24).reshape(n,22+4*O)
    return v[:,:22].reshape(n,2,11),v[:,22:].reshape(n,O,4),origins,steps
def geometry(R):
    # Each axial source has the eight exact transverse square symmetries.
    L=8*R+1;m=4*R
    sites=np.array(list(itertools.product(range(L),repeat=3)),int)
    x,y,z=sites.T;hi=np.maximum(abs(x-m),abs(y-m));lo=np.minimum(abs(x-m),abs(y-m));orb=(hi*(hi+1)//2+lo)*L+z
    rep=np.unique(orb,return_index=True)[1];ms=np.bincount(orb)
    def b(d):
        ans=np.zeros(d.shape);s=abs(d)<R;ans[s]=np.exp(1-1/(1-(d[s]/R)**2));return ans
    A=(b(x-m)*b(y-m)*b(z-2*R))[rep];B=(b(x-m)*b(y-m)*b(z-6*R))[rep]
    ids=np.arange(len(sites)).reshape((L,)*3);edges=[]
    for axis in range(3):
        a=np.swapaxes(ids,0,axis)
        edges.append(np.stack((orb[a[:-1].ravel()],orb[a[1:].ravel()]),axis=1))
    ps,mults=np.unique(np.sort(np.concatenate(edges),axis=1),axis=0,return_counts=True)
    i,j=ps.T
    labels=(A>0).astype(int)+2*(B>0).astype(int)
    category=np.zeros(len(i),int)
    category[(labels[i]==1)&(labels[j]==1)]=1
    category[(labels[i]==2)&(labels[j]==2)]=2
    category[(labels[i]==0)^(labels[j]==0)]=3
    assert not np.any(labels[i]*labels[j]==2)
    return L,A,B,ms,i,j,mults,category
def scalar(m,amp):
    V,M4,va,a4,ab,fa,fb,ha,hb,a3b,a2b2=np.moveaxis(m,-1,0)
    ca=.5*(ha/(V*fa)-1);cb=.5*(hb/(V*fb)-1);da=3-a4/(va*va)
    return dict(var=V,d=3-M4/(V*V),Dphi=da,cstrong=ca,cweak=cb,delta=cb-ca,independent_gap=(1-amp*amp)/(2*(1+amp*amp))*da,
                gap_minus_ind=cb-ca-(1-amp*amp)/(2*(1+amp*amp))*da,corrAB=ab/va,
                mixed31=(3*va*ab-a3b)/(va*va),mixed22=(va*va+2*ab*ab-a2b2)/(va*va),variance_ratio=V/va)
def u4(g,h,i,j):
    # Return the exact unbiased fourth-order energy numerator and its delete-one replicates.
    n=len(g);den=n*(n-1)*(n-2)*(n-3);dl=(n-1)*(n-2)*(n-3)*(n-4)
    vv=[];loo=[]
    for start in range(0,len(i),48):
        ii,jj=i[start:start+48],j[start:start+48]
        ai=h[:,ii].T;aj=h[:,jj].T;bi=g[:,ii].T;bj=g[:,jj].T
        d=ai[:,:,None]*bj[:,None,:]-aj[:,:,None]*bi[:,None,:];d=(d+d.swapaxes(1,2))*.5
        d[:,np.arange(n),np.arange(n)]=0
        rr=d.sum(axis=2);total=rr.sum(axis=1);er=(d*d).sum(axis=2);ex=er.sum(axis=1);ss=(rr*rr).sum(axis=1)
        vv.append((total**2-4*ss+2*ex)/den)
        ss1=ss[:,None]-2*np.einsum("ei,eik->ek",rr,d)+er-rr*rr
        loo.append((((total[:,None]-2*rr)**2-4*ss1+2*(ex[:,None]-2*er))/dl).T)
    if not vv:return np.empty(0),np.zeros((n,0))
    return np.concatenate(vv),np.concatenate(loo,axis=1)
def jack(x):return np.sqrt((len(x)-1)*np.mean((x-x.mean(axis=0))**2,axis=0))
def inv_mean(m,g,h,i,j):
    V=m[...,0];ri=h[...,i]-V[...,None]*g[...,i];rj=h[...,j]-V[...,None]*g[...,j]
    if np.any(ri<=0) or np.any(rj<=0):raise ArithmeticError("unresolved denominator")
    return 1/(V[...,None]**2*ri*rj)
def byclass(a,coef,kind):
    return np.stack([a@(coef*(kind==k)) for k in range(4)],axis=-1)
def ucross(m,g,h,ii,jj,mult,cat,nfold=4):
    n=len(m);parts=np.array_split(np.arange(n),nfold);e=np.zeros(4);dels=np.zeros((n,4));unc=np.zeros(4)
    for j,hold in enumerate(parts):
        ref=np.setdiff1d(np.arange(n),hold);nr=len(ref)
        numer,nd=u4(g[hold],h[hold],ii,jj)
        z=m[ref].mean(0);x=g[ref].mean(0);y=h[ref].mean(0)
        inv=inv_mean(z,x,y,ii,jj)
        zdel=(nr*z-m[ref])/(nr-1);xdel=(nr*x-g[ref])/(nr-1);ydel=(nr*y-h[ref])/(nr-1)
        vd=inv_mean(zdel,xdel,ydel,ii,jj)
        corr=(nr-1)*(inv-vd.mean(0));iv=inv+corr
        # Numerator and denominator data are disjoint; remove leading inverse-denominator bias.
        val=byclass(numer*iv,mult,cat);e+=val/nfold
        uc=byclass(numer*inv,mult,cat);unc+=uc/nfold
        dels[hold]+= (byclass(nd*iv,mult,cat)-val)/nfold
        # Linearized deletion of the O(1/n) inverse-denominator bias affects second order only.
        dels[ref]+= (byclass((vd+corr)*numer,mult,cat)-val)/nfold
    return e,dels+e,unc
def energy(R,eps,m,g,h,i,j,counts,cat,w):
    n=len(m);N=int(np.count_nonzero(w)) # replaced by physical site count outside
    active=(w[i]>0)&(w[j]>0);i,j,wt,ct=i[active],j[active],counts[active]*w[i[active]]*w[j[active]],cat[active]
    U,dU=u4(g,h,i,j)
    sums=byclass(U,wt,ct);dels=byclass(dU,wt,ct)
    mean=m.mean(0);gg=g.mean(0);hh=h.mean(0)
    direct=byclass((hh[i]*gg[j]-hh[j]*gg[i])**2*inv_mean(mean,gg,hh,i,j),wt,ct)
    z,loo,unc=ucross(m,g,h,i,j,wt,ct)
    # Independent two-fold regression is a less accurate but differently biased denominator sensitivity.
    two,_,_=ucross(m,g,h,i,j,wt,ct,nfold=2)
    return sums,dels,z,loo,unc,direct,two,(i,j,wt,ct)
def null_control(g,h,i,j,weight):
    # Conditional on the recorded data, signed group residuals have zero population contrast.
    # Use a fixed scale denom approximation, deliberately independent of the auxiliary signs.
    n=len(g);rng=np.random.default_rng(0x37129);signs=rng.choice([-1.,1.],size=(256,n))
    hres=h-g*(h.mean(0)/g.mean(0));parts=np.array_split(np.arange(n),4);vals=[]
    for w in parts:
        a=signs[:,w]@hres[w]/len(w);b=g[w].mean(0);vals.append((a,b))
    def dim(k,l):
        a,b=vals[k];c,d=vals[l]
        return ((a[:,i]*d[j]-a[:,j]*d[i])+(c[:,i]*b[j]-c[:,j]*b[i]))*.5
    x=dim(0,1);y=dim(2,3)
    signed=(x*y)@weight;plug=(.5*(x+y))**2@weight
    return dict(random_sign_cross_mean=signed.mean(),random_sign_cross_sd=signed.std(ddof=1),
                random_sign_plug_mean=plug.mean(),randomizations=len(signs))
def analyze(R,symmetric=False):
    amp=1 if symmetric else .5
    m0,root,nf,ns=load(R,"equal-" if symmetric else "");n=len(m0);L,A,B,mults,i,j,counts,cat=geometry(R);out=[];contr=[]
    for e,eps in enumerate([0.,1./1024]):
        m=m0[:,e,:];g,h=root[:,:,2*e],root[:,:,2*e+1];w=A+amp*B+eps
        V=m[:,0];M4=m[:,1];N=int(mults[w>0].sum());scale=R*R*N
        assert np.max(abs(g@(w*mults)-V))<1.e-9*np.max(V)
        assert np.max(abs(h@(w*mults)-M4))<1.e-9*np.max(M4)
        assert np.max(abs(g@(A*mults)-m[:,5]))<1.e-9*np.max(V)
        mean=m.mean(0);md=(n*mean-m)/(n-1)
        s=scalar(mean,amp);sd=scalar(md,amp);rec=dict(R=R,L=L,ratio=amp,epsilon=eps,N=N,groups=n,origins=n*nf,sweeps=n*nf*ns)
        for k,x in s.items():rec[k]=x;rec[k+"_se"]=jack(sd[k])
        gg=g.mean(0);hh=h.mean(0);c0=.5*(hh/(mean[0]*gg)-1)
        rec.update(min_active_c=c0[w>0].min(),max_active_c=c0[w>0].max(),min_active_g=gg[w>0].min(),
                   max_rel_active_g_se=(g.std(0,ddof=1)/math.sqrt(n)/gg)[w>0].max(),
                   integrated_bridge_to_lobes=eps*L**3/(np.sum(A*mults)*(1+amp)))
        sm,dl,z,jk,unc,direct,two,edges=energy(R,eps,m,g,h,i,j,counts,cat,w)
        for q,k in enumerate(("bridge","strong","weak","interface")):
            rec["E_"+k]=scale*z[q];rec["E_"+k+"_se"]=scale*jack(jk[:,q])
        rec["E"]=scale*z.sum();rec["E_se"]=scale*jack(jk.sum(1));rec["uncorrected_inverse"]=scale*unc.sum()
        rec["plugin_E"]=scale*direct.sum();rec["two_fold_E"]=scale*two.sum()
        T=sm.sum();se=jack(dl.sum(1));vv=V.mean();qq=M4.mean()
        v_se=V.std(ddof=1)/math.sqrt(n);q_se=M4.std(ddof=1)/math.sqrt(n)
        critical=t.ppf(1-.05/(3*4),n-1)
        upv=vv+critical*v_se;lowv=max(0.,vv-critical*v_se);upq=qq+critical*q_se
        rec.update(numerator=T,numerator_se=se,conservative=scale*T/(vv**3*(qq-vv**2)),
                   conservative_95=max(0.,scale*(T-critical*se)/(upv**3*(upq-lowv**2))))
        rec.update(E_positive_floor_limit=float("nan"),E_positive_floor_limit_se=float("nan"),
                   interface_linear=float("nan"),interface_linear_se=float("nan"),bridge_quadratic=float("nan"),bridge_quadratic_se=float("nan"))
        if not eps:
            nplus=L**3
            rec["E_positive_floor_limit"]=rec["E"]*nplus/N;rec["E_positive_floor_limit_se"]=rec["E_se"]*nplus/N
            # At fixed finite beta>0 all rooted legs remain positive as the bridge weight tends to zero.
            # Only the weights on the interface and pure-background edges lose one and two powers of epsilon.
            limit_w=np.where(w>0,w,1.);mask=cat==3
            val,leaves,_=ucross(m,g,h,i[mask],j[mask],counts[mask]*limit_w[i[mask]]*limit_w[j[mask]],cat[mask])
            rec["interface_linear"]=R*R*nplus*val[3];rec["interface_linear_se"]=R*R*nplus*jack(leaves[:,3])
            mask=cat==0
            try:
                val,leaves,_=ucross(m,g,h,i[mask],j[mask],counts[mask].astype(float),cat[mask])
                rec["bridge_quadratic"]=R*R*nplus*val[0];rec["bridge_quadratic_se"]=R*R*nplus*jack(leaves[:,0])
            except ArithmeticError:pass  # Very weakly coupled roots can have an unresolved zero-floor denominator.
        else:
            ei,ej,wt,_=edges;f=inv_mean(mean,g.mean(0),h.mean(0),ei,ej)
            contr.append(dict(R=R,**null_control(g,h,ei,ej,scale*wt*f)))
        out.append(rec)
    return out,contr
def orbits(R):
    layers,roots,nf,ns=load(R);L,A,B,mults,*_=geometry(R);ans=[]
    for k,eps in enumerate((0.,1./1024)):
        bank=layers[:,k,:];n=len(bank);g,h=roots[:,:,2*k],roots[:,:,2*k+1]
        m=bank.mean(0);gg=g.mean(0);hh=h.mean(0);q=(.5*(hh/(m[0]*gg)-1))
        gr=(n*gg-g)/(n-1);hr=(n*hh-h)/(n-1);vd=(n*m[0]-bank[:,0])/(n-1)
        err=jack(.5*(hr/(vd[:,None]*gr)-1));w=A+.5*B+eps
        for high in range(4*R+1):
            for low in range(high+1):
                for z in range(L):
                    o=(high*(high+1)//2+low)*L+z
                    ans.append(dict(R=R,L=L,epsilon=eps,high=high,low=low,z=z,multiplicity=mults[o],
                        strong=A[o],weak=B[o],weight=w[o],g=gg[o],h=hh[o],c=q[o],c_se=err[o],pi=w[o]*gg[o]/m[0]))
    return ans
def paired(R):
    """The equal-window histories use the first quarter of the asymmetrical-window histories."""
    L,A,B,mults,i,j,counts,cat=geometry(R);values=[];deletions=[]
    for amp,prefix in ((.5,""),(1.,"equal-")):
        bank,roots,*_=load(R,prefix);w=A+amp*B+1/1024
        score,loo,_=ucross(bank[:,1],roots[:,:,2],roots[:,:,3],i,j,counts*w[i]*w[j],cat)
        values.append(score.sum()*R**2*L**3);deletions.append(loo.sum(1)*R**2*L**3)
    a,b=values;ja,jb=deletions
    return dict(R=R,asymmetric=a,equal=b,difference=a-b,difference_se=jack(ja-jb),
                ratio=a/b,ratio_se=jack(ja/jb),delete_one_correlation=np.corrcoef(ja,jb)[0,1])
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("R",nargs="*",type=int);p.add_argument("--symmetric",action="store_true");p.add_argument("--paired",action="store_true");a=p.parse_args();out=[];control=[]
    if a.paired:
        save("paired.csv",[paired(R) for R in (a.R or [1,2,3])]);raise SystemExit
    for R in (a.R or [1,2,3]):
        s,n=analyze(R,a.symmetric);out+=s;control+=n
        print(R,[(r["E"],r["E_se"],r["delta"],r["delta_se"],r["conservative_95"]) for r in s],flush=True)
    prefix="equal-" if a.symmetric else "";save(prefix+"summary.csv",out);save(prefix+"null.csv",control)
    if not a.symmetric:save("orbit.csv.gz",[r for R in (a.R or [1,2,3]) for r in orbits(R)])
