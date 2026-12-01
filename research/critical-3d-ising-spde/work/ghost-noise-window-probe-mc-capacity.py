# /// script
# dependencies = ["numpy","scipy"]
# ///
"""Optimal Dirichlet cost forced by the reported two-window averages, with independent square products."""
import argparse
import importlib.util
import sys
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import spsolve
src=Path(__file__).with_name("ghost-noise-window-probe-mc-analysis.py")
sp=importlib.util.spec_from_file_location("window_analysis",src);ana=importlib.util.module_from_spec(sp);sys.modules[sp.name]=ana;sp.loader.exec_module(ana)
base=ana.base
class Capacity:
    def __init__(self,d):
        self.d=d;m=len(d.count);ne=len(d.i);self.m=m
        ia=np.argmax(d.A);ib=np.argmax(d.Bw)
        # Ground the strong pole. On the weak island set u(k)=u_B+v(k), v(B)=0.
        # Make the cancellation of the strong internal bonds in the translation mode exact before the solve.
        location=d.first
        z=location%d.L
        distweak=np.abs(z-d.L//2);diststrong=np.minimum(z,d.L-z)
        flag=distweak<diststrong
        idx=np.arange(m)-(np.arange(m)>ia)
        rr=[];cc=[];vv=[]
        for e,(a,b) in enumerate(zip(d.i,d.j)):
            if a!=ia and a!=ib:rr.append(e);cc.append(idx[a]);vv.append(1.)
            if b!=ia and b!=ib:rr.append(e);cc.append(idx[b]);vv.append(-1.)
            add=int(flag[a])-int(flag[b])
            if add:rr.append(e);cc.append(idx[ib]);vv.append(float(add))
        self.B=coo_matrix((vv,(rr,cc)),shape=(ne,m-1)).tocsr();self.Bt=self.B.T.tocsr()
        self.free=np.arange(m)!=ia;self.flag=flag;self.ib=idx[ib]
    def solve(self,F,H,V):
        d=self.d;c=(H/(V*F)-1)/2;pi=d.w*F/V
        FW=ana.dot(F,d.A*d.count);BW=ana.dot(F,d.Bw*d.count)
        charge=d.count*(d.Bw/BW-d.A/FW)*F
        gap=ana.dot(charge,c)
        W=d.ec*pi[d.i]*pi[d.j]/(c[d.i]*c[d.j])
        load=charge[self.free].copy();load[self.ib]=charge[self.flag].sum()
        K=self.Bt@(self.B.multiply(W[:,None]));diag=K.diagonal();invdiag=1/np.sqrt(diag);pre=diags(invdiag)
        y=spsolve((pre@K@pre).tocsc(),invdiag*load);u=invdiag*y
        resistance=ana.dot(load,u);edge=self.B@u
        check=abs(ana.dot(W,edge*edge)/resistance-1)
        if not(resistance>0 and check<5e-6):raise ArithmeticError(f"resistance consistency {check}")
        return resistance,gap,FW,BW,check
    def observation(self,groups,only_plugin=False):
        d=self.d;ids=np.concatenate(groups);n=len(ids);A=d.A*d.count;B=d.Bw*d.count
        F=d.g[ids].mean(0);H=d.h[ids].mean(0);V=d.v[ids].mean();R0,gap,fw,bw,err=self.solve(F,H,V)
        cond=d.R**2*d.N/R0
        plug=cond*gap**2
        base_row=dict(resistance=R0,gap_conductance=cond,plugin=plug,gap=gap,max_solve_error=err)
        if only_plugin:return base_row
        parts=[]
        for select in groups:
            m=len(select);fs=d.g[select];hs=d.h[select]
            ga=ana.dot(fs,A);gb=ana.dot(fs,B);ha=ana.dot(hs,A);hb=ana.dot(hs,B)
            det=(hb.sum()*ga.sum()-ha.sum()*gb.sum()-ana.dot(hb,ga)+ana.dot(ha,gb))/(m*(m-1))
            parts.append((fs.sum(0),hs.sum(0),d.v[select].sum(),m,det))
        total=0.;worst=err;nterms=len(groups)*(len(groups)-1)//2
        for i,(g1,h1,v1,n1,D1) in enumerate(parts):
            for g2,h2,v2,n2,D2 in parts[:i]:
                nr=n-n1-n2;gc=(n*F-g1-g2)/nr;hc=(n*H-h1-h2)/nr;vc=(n*V-v1-v2)/nr
                res,gap,fa,fb,er=self.solve(gc,hc,vc);worst=max(worst,er)
                total+=d.R**2*d.N*D1*D2/(res*4*vc**2*fa**2*fb**2*nterms)
        return dict(**{k:v for k,v in base_row.items() if k!="max_solve_error"},contrast_energy=total,max_solve_error=worst)
def run(sides,suffix):
    res=[]
    for R in sides:
        with np.load(base.archive(R)) as z:rt=z["root"];m=z["mom"]
        for lab,eps,on in ana.STRENGTHS:
            if not eps:continue
            d=ana.Instrument(R,rt,m,eps,on);g=Capacity(d);ids=np.arange(d.rep);groups=[ids[ids%ana.FOLDS==k] for k in range(ana.FOLDS)]
            row=g.observation(groups)
            out=dict(R=R,L=d.L,bridge_label=lab,epsilon=eps,**row,contrast_over_bridge_squared=row["contrast_energy"]/eps**2)
            if lab=="2^-10":
                jacks=[g.observation(groups[:i]+groups[i+1:]) for i in range(len(groups))]
                for key in ("resistance","gap_conductance","contrast_energy"):
                    vals=np.array([r[key] for r in jacks])
                    out[key+"_se"]=np.sqrt((len(vals)-1)*np.mean((vals-vals.mean())**2))
                print("R",R,row["contrast_energy"],out["contrast_energy_se"],"capacity",row["gap_conductance"],flush=True)
            else:
                for key in ("resistance","gap_conductance","contrast_energy"):out[key+"_se"]=""
            res.append(out)
    base.save_csv(base.dest("capacity"+suffix+".csv"),res)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--sides",nargs="+",type=int);p.add_argument("--suffix",default="");a=p.parse_args()
    run(a.sides or [1,2,3,4],a.suffix)
