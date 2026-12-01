# /// script
# dependencies = ["numpy","scipy"]
# ///
"""Bound a conditional FK field exactly from the stored largest cluster and size powers, then propagate its statistical error."""
import argparse,importlib.util,math,sys,zipfile
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.special import logsumexp
from scipy.stats import t as student
file=Path(__file__).with_name("bridge-pressure-probe-analysis.py")
spec=importlib.util.spec_from_file_location("bridge_analysis",file);base=importlib.util.module_from_spec(spec);sys.modules[spec.name]=base;spec.loader.exec_module(base)

def lc(x):return np.log1p(2*np.sinh(x/2)**2)
class FK:
    def __init__(self,raw,N):
        a=raw["Cmax"].astype(float);c2=a*a
        self.top=a/math.sqrt(N);self.raw_chi=raw["S2"].mean(1)/N
        s2=np.maximum(0.,raw["S2"]-c2)/N
        s4=np.maximum(0.,raw["S4"]-c2*c2)/float(N)**2
        self.shape=s2.shape
        shape=np.where(s2>0,s2,1.)
        b=np.sqrt(s4/shape);w=np.divide(s2*s2,s4,out=np.zeros_like(s4),where=s4>0)
        maxsq=np.minimum(self.top**2,np.sqrt(s4))
        frac=np.divide(s4,maxsq,out=np.zeros_like(s4),where=maxsq>0)
        self.lower=(np.zeros_like(s2),w,b)
        self.upper=(np.maximum(0.,s2-frac),np.divide(frac,maxsq,out=np.zeros_like(s4),where=maxsq>0),np.sqrt(maxsq))
    def rate(self,target,upper_pressure):
        gaussian,multiplicity,other=self.upper if upper_pressure else self.lower
        def derivative(t,final=False):
            top=t*self.top;smaller=t*other
            ell=lc(top)+multiplicity*lc(smaller)+gaussian*(t*t/2)
            constant=logsumexp(ell)-math.log(ell.size)
            w=np.exp(ell-constant)
            if final:return t,t*target-constant,1-w.mean(1)
            deriv=self.top*np.tanh(top)+multiplicity*other*np.tanh(smaller)+gaussian*t
            return np.mean(deriv*w)-target
        upper=1/max(1.,math.sqrt(self.raw_chi.mean()))
        while derivative(upper)<0:upper*=2
        return derivative(brentq(derivative,0.,upper,xtol=1.e-13),True)

def measure(m,ref,chi,lower,upper):
    v=np.asarray(chi)/ref;w=2/3
    gap=m*m/2*(w/v[0]+(1-w)/v[2]-1/v[1])
    low=gap+lower[1]-w*upper[0]-(1-w)*upper[2]
    high=gap+upper[1]-w*lower[0]-(1-w)*lower[2]
    return dict(v_minus=v[0],v_zero=v[1],v_plus=v[2],gaussian_difference=gap,
        L_low=low,L_high=high,L_width=high-low,
        gap_lower_hot=upper[0]-lower[0],gap_lower_zero=upper[1]-lower[1],gap_lower_cold=upper[2]-lower[2])
def run(L,ref_group):
    hot,cold=base.get_pair(1.,2.);temps=[]
    with zipfile.ZipFile(base.out(f"L{L}.zip")) as z:
        for j in (hot,base.ZERO,cold):
            raw=np.stack([np.frombuffer(z.read(f"j{j:02d}-r{r:02d}.bin"),dtype=base.DTYPE) for r in range(4,12)])
            temps.append(FK(raw,L**3))
    chi=np.array([v.raw_chi.mean() for v in temps]);ref=ref_group.mean();rows=[]
    for m in (.5,1.):
        target=m*math.sqrt(ref)
        lows=[g.rate(target,True) for g in temps];highs=[g.rate(target,False) for g in temps]
        lower=np.array([a[1] for a in lows]);upper=np.array([a[1] for a in highs])
        if np.min(upper-lower)<-2e-11:raise ValueError("inverted FK Legendre bracket")
        full=measure(m,ref,chi,lower,upper);parts=[]
        for j,g in enumerate(temps):
            group=[]
            for r in range(8):
                c=chi.copy();c[j]-=(g.raw_chi[r]-chi[j])/7
                a=lower.copy();b=upper.copy()
                a[j]-=lows[j][2][r]/7;b[j]-=highs[j][2][r]/7
                group.append(measure(m,ref,c,a,b))
            parts.append(group)
        group=[]
        for v in ref_group:
            rr=(ref_group.sum()-v)/(len(ref_group)-1);ds=m*(math.sqrt(rr)-math.sqrt(ref))
            a=lower+ds*np.array([u[0] for u in lows]);b=upper+ds*np.array([u[0] for u in highs])
            group.append(measure(m,rr,chi,a,b))
        parts.append(group);row=dict(L=L,m=m,**full)
        for k in full:
            se,df=base.se_from([[z[k] for z in group] for group in parts]);row[k+"_se"]=se
            if k=="L_low":row["L_coverage_lo95"]=full[k]-student.ppf(.975,df)*se
            if k=="L_high":row["L_coverage_hi95"]=full[k]+student.ppf(.975,df)*se
        rows.append(row)
    return rows
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--sides",nargs="+",type=int);p.add_argument("--suffix",default="")
    args=p.parse_args();groups=base.archive_chains();rows=[]
    for L in (args.sides or [i[0] for i in base.design.CASES[1:]]):rows.extend(run(L,groups[L][base.ZERO][:,0]))
    base.write("legendre-fk"+args.suffix+".csv",rows)
    for r in rows:print(r["L"],r["m"],r["L_low"],r["L_high"],r["L_coverage_lo95"],r["L_coverage_hi95"])
