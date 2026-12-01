# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""Independent-trajectory numerator products for the torus Dirichlet variance."""
import argparse
import csv
import importlib.util
import math
import sys
from pathlib import Path
import numpy as np
from scipy.stats import t as student

source=Path(__file__).with_name("ghost-noise-window-probe-mc.py")
sp=importlib.util.spec_from_file_location("ghost_mc",source)
base=importlib.util.module_from_spec(sp);sys.modules[sp.name]=base;sp.loader.exec_module(base)
FOLDS=8
STRENGTHS=(("zero",0.,False),("zero_plus",0.,True),("2^-20",2.**-20,True),("2^-14",2.**-14,True),
           ("2^-10",2.**-10,True),("2^-6",2.**-6,True))
def dot(a,b):return np.einsum("...i,i->...",a,b)
class Instrument:
    def __init__(self,R,roots,mom,eps,fullN):
        self.R=R;L,n,B,oid,mult,first,A,Bw=base.geom(R);self.L=L;self.n=n;self.B=B
        self.count=mult;self.first=first;self.oid=oid
        self.A=A.ravel()[first];self.Bw=Bw.ravel()[first]
        eta=eps*n/B;self.eta=eta
        w=self.A+.5*self.Bw+eta/n
        self.w=w;self.W=w*mult;self.N=n if fullN else int(np.sum(mult[w>0]))
        spectra=roots.mean(1);self.mom=mom.mean(1)
        def inputs(r,mm):
            g=r[:,0,:]+eta*mm[:,5,None]
            h=r[:,1,:]+3*eta*r[:,2,:]+3*eta**2*r[:,3,:]+eta**3*mm[:,6,None]
            return g,h
        self.g,self.h=inputs(spectra,self.mom)
        _,self.nh=inputs((roots[:,0]-roots[:,1])/2,(mom[:,0]-mom[:,1])/2)
        self.rep=len(self.g)
        self.v=dot(self.g,self.W);self.m4=dot(self.h,self.W)
        # Each physical undirected nearest-neighbor edge appears once, including the wrap.
        dic={}
        for axis in range(3):
            u=oid.ravel();v=np.roll(oid,-1,axis=axis).ravel()
            lo=np.minimum(u,v);hi=np.maximum(u,v);classes,cnt=np.unique(lo*len(mult)+hi,return_counts=True)
            for key,ct in zip(classes,cnt):dic[int(key)]=dic.get(int(key),0)+int(ct)
        self.i=np.array([k//len(mult) for k in dic]);self.j=np.array([k%len(mult) for k in dic])
        self.ec=np.array(list(dic.values()));i,j=self.i,self.j
        self.pref=R*R*self.N*self.ec*w[i]*w[j]
        self.denom_bound=(1.5+eta)**10
        self.active=self.pref>0
        typ=np.where(self.A>0,0,np.where(self.Bw>0,1,2))
        self.cat=np.where((typ[i]==0)&(typ[j]==0),0,np.where((typ[i]==1)&(typ[j]==1),1,np.where((typ[i]==2)&(typ[j]==2),3,2)))
        self.diag=self.h[:,i]*self.g[:,j]-self.h[:,j]*self.g[:,i]
        self.ndiag=self.nh[:,i]*self.g[:,j]-self.nh[:,j]*self.g[:,i]
        if np.sum(self.ec[self.active])!=sum(np.sum((w[oid]>0)&(w[np.roll(oid,-1,axis=a)]>0)) for a in range(3)):
            raise RuntimeError("active edge count disagrees")
    def aggregate(self,keep,null=False,extra=False):
        ids=np.flatnonzero(keep);g=self.g;h=self.nh if null else self.h;dg=self.ndiag if null else self.diag
        # The reference h and v in the denominators always use the usual, time-even root instrument.
        fullF=g[ids].mean(0);fullH=self.h[ids].mean(0);V=self.v[ids].mean();Q=self.m4[ids].mean()
        c=(fullH/(V*fullF)-1)/2;pi=self.W*fullF/V;A=self.A*self.count;B=self.Bw*self.count
        ca=dot(c*fullF,A)/dot(fullF,A);cb=dot(c*fullF,B)/dot(fullF,B)
        a2,a4,ab,a3b,a2b2,_,_=self.mom[ids].mean(0)
        dA=3-a4/a2**2;dY=3-Q/V**2
        if abs(dot(c,pi)-(1-dY/2))>2e-12 or abs(pi.sum()-1)>2e-12:raise ArithmeticError("root normalization")
        i,j=self.i,self.j
        fold=[];null_terms=[]
        for k in range(FOLDS):
            sel=ids[ids%FOLDS==k];m=len(sel)
            if m<=2:raise RuntimeError("not enough independent records in fold")
            gf=g[sel].sum(0);hs=h[sel].sum(0)
            J=(hs[i]*gf[j]-hs[j]*gf[i]-dg[sel].sum(0))/(m*(m-1))
            fold.append((m,gf,self.h[sel].sum(0),self.v[sel].sum(),J))
            if null and extra:
                coeff=(h[sel][:,i]*(gf[j]-g[sel][:,j])-h[sel][:,j]*(gf[i]-g[sel][:,i]))/(m*(m-1))
                null_terms.append((sel,coeff))
        joint=np.zeros(len(i));fixed=np.zeros(len(i));N=len(ids);denmin=1.e100
        terms=FOLDS*(FOLDS-1)//2
        if null and extra:matrix=np.zeros((self.rep,self.rep))
        for a in range(FOLDS):
            na,ga,ha,va,Ja=fold[a]
            for b in range(a+1,FOLDS):
                nb,gb,hb,vb,Jb=fold[b];nw=N-na-nb
                wr=(N*V-va-vb)/nw;G=(N*fullF-ga-gb)/nw;H=(N*fullH-ha-hb)/nw
                H-=wr*G;denmin=min(denmin,H.min())
                if np.any(H<=0):raise ArithmeticError("nonpositive held-out denominator")
                weight=self.pref/(wr**2*H[i]*H[j]*terms);joint+=weight*Ja*Jb
                fixed+=self.pref*Ja*Jb/(self.denom_bound*terms)
                if null and extra:
                    s,u=null_terms[a];t,v=null_terms[b]
                    matrix[np.ix_(s,t)]=(u*weight)@v.T
        naive=(h[ids].mean(0)[i]*fullF[j]-h[ids].mean(0)[j]*fullF[i])**2
        den=fullH-V*fullF
        simple=self.pref*naive/(V**2*den[i]*den[j])
        energies=np.bincount(self.cat,weights=joint,minlength=4)
        if null:
            ans=dict(null_cross=joint.sum(),null_naive=simple.sum())
            if extra:
                sd=np.sqrt(np.sum(matrix**2));ans["null_randomization_sd"]=sd
                rng=np.random.default_rng(309961+37*self.R)
                signs=2*rng.integers(0,2,(4096,self.rep))-1
                draws=np.einsum("bi,ij,bj->b",signs,matrix,signs,optimize=True)
                ans["null_sign_p"]=(1+np.count_nonzero(np.abs(draws)>=abs(joint.sum())-1.e-19))/(len(draws)+1)
            return ans
        lam=.5;corr=ab/a2;k31=3*corr-a3b/a2**2;k22=1+2*corr**2-a2b2/a2**2
        scale=2*(1+lam**2+2*lam*corr)
        self_term=dA*(1/(1+lam*corr)-lam**3/(corr+lam))/scale
        mix31=k31*((3*lam+lam**3)/(1+lam*corr)-(1+3*lam**2)/(corr+lam))/scale
        mix22=k22*(3*lam**2/(1+lam*corr)-3*lam/(corr+lam))/scale
        unbridged=self_term+mix31+mix22
        if self.eta==0 and abs(unbridged-(cb-ca))>1e-11:raise ArithmeticError("exact window-polarization identity")
        ans=dict(amp=joint.sum(),naive=simple.sum(),within_A=energies[0],within_B=energies[1],interface=energies[2],bridge=energies[3],
            deterministic_lower=fixed.sum(),variance_raw_source=V,d_Y=dY,d_phi=dA,c_A=ca,c_B=cb,window_gap=cb-ca,
            gap_minus_point3d=cb-ca-.3*dA,window_correlation=ab/a2,rooted_31=3*ab/a2-a3b/a2**2,
            rooted_22=1+2*(ab/a2)**2-a2b2/a2**2,bridge_mass_pi=pi[(self.A+self.Bw)==0].sum(),
            amplitude_unscaled=joint.sum()/self.R**2,min_c=c.min(),max_c=c.max(),denominator_min=denmin,
            unbridged_self_term=self_term,unbridged_31_term=mix31,unbridged_22_term=mix22,unbridged_gap=unbridged,
            bridge_gap_shift=cb-ca-unbridged,even_moment_lower=fixed.sum()*self.denom_bound/(V**3*(Q-V**2)))
        if extra:
            # Independent lower estimates from eight disjoint sets of eight complete trajectories.
            groups=[]
            for k in range(FOLDS):
                sel=ids[ids%FOLDS==k];m=len(sel)//2
                vals=[]
                for s in (sel[:m],sel[m:]):
                    v=len(s);gs=g[s].sum(0);hs=h[s].sum(0)
                    vals.append((hs[i]*gs[j]-hs[j]*gs[i]-dg[s].sum(0))/(v*(v-1)))
                groups.append(np.sum(self.pref*vals[0]*vals[1])/self.denom_bound)
            ans.update(independent_lower=np.mean(groups),independent_lower_se=np.std(groups,ddof=1)/np.sqrt(FOLDS))
            if extra=="profile":return ans,c,pi,fullF,fullH
        return ans

def inspect(R,subset,suffix):
    with np.load(base.archive(R)) as z:root=z["root"];mom=z["mom"]
    res=[];profiles=[];others=[]
    for label,epsilon,active in STRENGTHS:
        d=Instrument(R,root,mom,epsilon,active);n=d.rep
        mask=np.ones(n,dtype=bool)
        full,c,pi,g,h=d.aggregate(mask,extra="profile");null=d.aggregate(mask,null=True,extra=True)
        jack=[]
        for k in range(n):
            keep=mask.copy();keep[k]=False
            row=d.aggregate(keep)
            jack.append(row)
        result=dict(R=R,L=d.L,bridge_label=label,epsilon=epsilon,comparison_sites=d.N,physical_sites=d.n,
                    window_mass_raw=d.B,relative_bridge_amplitude=d.eta,active_edges=int(d.ec[d.active].sum()),**full,**null)
        for key in jack[0]:
            vals=np.asarray([r[key] for r in jack]);se=np.sqrt((n-1)*np.mean((vals-vals.mean())**2))
            result[key+"_se"]=se
            if key=="amp":
                result["amp_biascorrection"]=(n-1)*(full[key]-vals.mean())
                result["amp_lower95"]=full[key]-student.ppf(.95,n-1)*se
        result["independent_lower95_family"]=full["independent_lower"]-student.ppf(1-.05/4,FOLDS-1)*full["independent_lower_se"]
        # D_i = Cov(q_i X, X^2). Cauchy bounds D_i D_j by V(Q-V^2).
        # Allocate one-sided error among four sizes and S lower, V lower, V upper, Q upper.
        p_one=.05/(4*4);v=d.v.mean();four=d.m4.mean()
        t0=student.ppf(1-p_one,n-1);t1=student.ppf(1-p_one,FOLDS-1)
        dv=t0*d.v.std(ddof=1)/np.sqrt(n);dq=t0*d.m4.std(ddof=1)/np.sqrt(n)
        num=d.denom_bound*(full["independent_lower"]-t1*full["independent_lower_se"])
        result["even_lower95_family"]=max(0.,num)/((v+dv)**3*(four+dq-max(0.,v-dv)**2))
        res.append(result)
        if label=="2^-10":
            for j in range(d.L//2+1):
                o=d.oid[0,0,j];others.append(dict(R=R,L=d.L,location_z=j,c=float(c[o]),g=float(g[o]),h=float(h[o]),pi_orbit=float(pi[o]),multiplicity=int(d.count[o])))
            print("R",R,"amp",full["amp"],"+-",result["amp_se"],"gap",full["window_gap"],"detLower",full["independent_lower"],"null",null["null_cross"],flush=True)
    return res,others

def run(sides,suffix):
    res=[];profiles=[]
    for R in sides:
        a,c=inspect(R,None,suffix);res+=a;profiles+=c
    base.save_csv(base.dest("summary"+suffix+".csv"),res);base.save_csv(base.dest("axis"+suffix+".csv"),profiles)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--sides",nargs="+",type=int);p.add_argument("--suffix",default="")
    a=p.parse_args();run(a.sides or [1,2,3,4],a.suffix)
