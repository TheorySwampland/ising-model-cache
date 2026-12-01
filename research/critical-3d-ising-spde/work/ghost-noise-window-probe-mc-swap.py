# /// script
# dependencies = ["numpy","scipy"]
# ///
"""Part of the NN energy forced solely by the half-period swap-odd root profile; eight independent replicas in each square."""
import argparse,importlib.util,itertools,sys
from pathlib import Path
import numpy as np
from scipy.stats import t as student
p=Path(__file__).with_name("ghost-noise-window-probe-mc-analysis.py")
sp=importlib.util.spec_from_file_location("gh_analysis",p);ana=importlib.util.module_from_spec(sp);sys.modules[sp.name]=ana;sp.loader.exec_module(ana)
base=ana.base
class Swap:
    def __init__(self,d):
        self.d=d;o=d.oid;shift=np.roll(o,d.L//2,axis=2);edges=[]
        for ax in range(3):
            arr=np.stack([o.ravel(),np.roll(o,-1,axis=ax).ravel(),shift.ravel(),np.roll(shift,-1,axis=ax).ravel()],axis=-1)
            edges.append(arr)
        keys,mult=np.unique(np.concatenate(edges),axis=0,return_counts=True)
        self.z,self.mult=keys.T,mult
        i,j,a,b=self.z
        ids=np.arange(d.rep);self.groups=[]
        for fold in range(ana.FOLDS):
            q=ids[ids%ana.FOLDS==fold];parts=[q[(q//ana.FOLDS)%4==v] for v in range(4)]
            F=np.array([d.g[s].mean(0) for s in parts]);H=np.array([d.h[s].mean(0) for s in parts])
            S=np.zeros(len(i))
            for p0,p1,p2,p3 in itertools.permutations(range(4)):
                fi,fj,fa,fb=F[p0,i],F[p1,j],F[p2,a],F[p3,b]
                S+=(H[p0,i]*fj-fi*H[p1,j])*(fa*fb)-(H[p2,a]*fb-fa*H[p3,b])*(fi*fj)
            self.groups.append((len(q),d.g[q].sum(0),d.h[q].sum(0),d.v[q].sum(),S/24))
    def energy(self,chosen):
        d=self.d;i,j,a,b=self.z
        n,F,H,V,_=zip(*[self.groups[q] for q in chosen]);rep_count=sum(n);fs=sum(F);hs=sum(H);vs=sum(V)
        f=fs/rep_count;h=hs/rep_count;v=vs/rep_count;c=(h/(v*f)-1)/2;pi=d.w*f/v
        w1=pi[i]*pi[j]/(c[i]*c[j]);w2=pi[a]*pi[b]/(c[a]*c[b])
        e=c[i]-c[j];ep=c[a]-c[b]
        harmon=np.divide(w1*w2,w1+w2,out=np.zeros(len(w1)),where=w1+w2>0)
        plugin=d.R**2*d.N/2*np.sum(self.mult*harmon*(e-ep)**2)
        total=0.;terms=len(chosen)*(len(chosen)-1)/2
        for iy,g in enumerate(chosen):
            ng,Fg,Hg,Vg,Sg=self.groups[g]
            for k in chosen[:iy]:
                nk,Fk,Hk,Vk,Sk=self.groups[k];ns=rep_count-ng-nk
                f=(fs-Fg-Fk)/ns;h=(hs-Hg-Hk)/ns;v=(vs-Vg-Vk)/ns;c=(h/(v*f)-1)/2;pi=d.w*f/v
                w1=pi[i]*pi[j]/(c[i]*c[j]);w2=pi[a]*pi[b]/(c[a]*c[b])
                harm=np.divide(w1*w2,w1+w2,out=np.zeros(len(w1)),where=w1+w2>0)
                weight=d.R**2*d.N*self.mult*harm/(8*v*v*(f[i]*f[j]*f[a]*f[b])**2)
                total+=np.sum(weight*Sg*Sk)/terms
        return dict(swap_odd_energy=total,plugin=plugin)
def main(sides,suffix):
    out=[]
    for R in sides:
        with np.load(base.archive(R)) as z:raw=z["root"];mom=z["mom"]
        for label,eps in (("zero_plus",0.),("2^-10",2**-10)):
            d=ana.Instrument(R,raw,mom,eps,True);obj=Swap(d);groups=list(range(ana.FOLDS));full=obj.energy(groups)
            loo=[obj.energy(groups[:k]+groups[k+1:]) for k in groups]
            se=np.sqrt((len(groups)-1)*np.var([r["swap_odd_energy"] for r in loo]))
            out.append(dict(R=R,L=d.L,bridge_label=label,epsilon=eps,**full,swap_odd_energy_se=se,
                  swap_odd_lower95_four=full["swap_odd_energy"]-student.ppf(1-.05/4,len(groups)-1)*se))
            if eps:print("R",R,"swap",full["swap_odd_energy"],se,flush=True)
    base.save_csv(base.dest("swap"+suffix+".csv"),out)
if __name__=="__main__":
    pp=argparse.ArgumentParser();pp.add_argument("--sides",nargs="+",type=int);pp.add_argument("--suffix",default="");v=pp.parse_args()
    main(v.sides or [1,2,3,4],v.suffix)
