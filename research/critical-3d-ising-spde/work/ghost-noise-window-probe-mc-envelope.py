# /// script
# dependencies = ["numpy","scipy"]
# ///
"""Finite torus bound (6b) with a uniform dominating window and honest edge selection."""
import csv,importlib.util,sys
from pathlib import Path
import numpy as np
sp=importlib.util.spec_from_file_location("ghost_mc_ana",Path(__file__).with_name("ghost-noise-window-probe-mc-analysis.py"))
a=importlib.util.module_from_spec(sp);sys.modules[sp.name]=a;sp.loader.exec_module(a)
b=a.base

class Measure:
    def __init__(self,R):
        with np.load(b.archive(R)) as z:d=a.Instrument(R,z["root"],z["mom"],2.**-10,True)
        self.d=d
        self.C=max(d.w.max(),R*np.max(abs(d.w[d.i]-d.w[d.j])))
        self.X=d.n*d.mom[:,5]
        self.src=np.r_[d.i,d.j];self.dst=np.r_[d.j,d.i]
        self.diag=d.h[:,d.i]*d.g[:,d.j]-d.h[:,d.j]*d.g[:,d.i]
    def fit(self,ids,selected=None,sign=1):
        d=self.d;g=d.g[ids].mean(0);h=d.h[ids].mean(0);v=d.v[ids].mean();q=d.m4[ids].mean()
        chi=self.X[ids].mean();dy=3-q/v**2
        i,j=self.src,self.dst
        denom=2*self.C*v*g[j]*chi*np.sqrt(dy)/d.R
        direct=(h[i]*g[j]-h[j]*g[i])/denom
        k=int(np.argmax(np.abs(direct))) if selected is None else selected
        if selected is None:sign=np.sign(direct[k])
        joint_num=(len(ids)*(h[i[k]]*g[j[k]]-h[j[k]]*g[i[k]])-np.mean(d.h[ids,i[k]]*d.g[ids,j[k]]-d.h[ids,j[k]]*d.g[ids,i[k]]))/(len(ids)-1)
        return int(k),float(sign),float(sign*direct[k]),float(sign*joint_num/denom[k]),chi,dy
    def rms(self,ids):
        d=self.d;G=d.g[ids].sum(0);H=d.h[ids].sum(0)
        vv=d.v[ids].sum();qq=d.m4[ids].sum();xx=self.X[ids].sum()
        groups=[];i,j=d.i,d.j
        for k in range(a.FOLDS):
            sel=ids[ids%a.FOLDS==k];n=len(sel);f=d.g[sel].sum(0);h=d.h[sel].sum(0)
            det=(h[i]*f[j]-h[j]*f[i]-self.diag[sel].sum(0))/(n*(n-1))
            groups.append((n,f,h,d.v[sel].sum(),d.m4[sel].sum(),self.X[sel].sum(),det))
        value=0.;terms=a.FOLDS*(a.FOLDS-1)//2
        for k,(n1,f1,h1,v1,q1,x1,j1) in enumerate(groups):
            for n2,f2,h2,v2,q2,x2,j2 in groups[:k]:
                nr=len(ids)-n1-n2;f=(G-f1-f2)/nr;v=(vv-v1-v2)/nr;q=(qq-q1-q2)/nr;chi=(xx-x1-x2)/nr
                pi=d.w*f/v;dy=3-q/v**2
                weight=d.R**2*d.ec*(pi[i]/f[j]**2+pi[j]/f[i]**2)/(24*self.C**2*chi**2*dy*v**2)
                value+=np.sum(weight*j1*j2)/terms
        return np.sqrt(value)
    def label(self,k):
        d=self.d
        def orb(x):
            rep=np.unravel_index(d.first[x],(d.L,)*3);t=np.minimum(rep,d.L-np.asarray(rep));xy=sorted(t[:2])
            return ",".join(str(x) for x in (*xy,t[2]))
        return orb(self.src[k]),orb(self.dst[k])
def errors(results):
    n=len(results);return np.sqrt((n-1)*np.var(results,axis=0))
def run():
    rows=[]
    for R in [1,2,3,4]:
        ob=Measure(R);d=ob.d;ids=np.arange(d.rep);train=ids[::2];test=ids[1::2]
        k,_,peak,_,chi,dY=ob.fit(ids);kt,sg,train_peak,_,_,_=ob.fit(train)
        _,_,_,honest,_,_=ob.fit(test,kt,sg)
        selected=np.array([ob.fit(np.delete(test,j),kt,sg)[3] for j in range(len(test))])
        rms=ob.rms(ids)
        loo=[];best=[]
        for j in range(len(ids)):
            keep=np.delete(ids,j);p,_,m,_,cs,_=ob.fit(keep)
            best.append(p)
            loo.append([m,ob.rms(keep),cs])
        se_p,se_r,se_c=errors(loo);tail,head=ob.label(k);ta,he=ob.label(kt)
        x=dict(R=R,H=d.L,C_window_normalized=ob.C,C_original_phi=ob.C*d.B,chi=chi,chi_se=se_c,dY=dY,
             ratio_max_plugin=peak,ratio_max_jack_se=se_p,max_tail_orbit=tail,max_head_orbit=head,
             jack_same_chosen_edge=sum(np.array(best)==k),selection_chains=len(train),selection_peak=train_peak,selected_tail=ta,selected_head=he,
             holdout_chains=len(test),holdout_same_edge_signed=honest,holdout_signed_se=errors(selected),pi_rms=rms,pi_rms_se=se_r)
        rows.append(x);print(x,flush=True)
    b.save_csv(b.dest("envelope.csv"),rows)
if __name__=="__main__":run()
