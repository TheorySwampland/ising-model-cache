# /// script
# dependencies = ["numpy","scipy"]
# ///
"""Common-magnetization Legendre costs for native temperature endpoints with the full spin record."""
import argparse,importlib.util,math,sys,zipfile
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.special import logsumexp
from scipy.stats import t as student
file=Path(__file__).with_name("bridge-pressure-probe-analysis.py")
spec=importlib.util.spec_from_file_location("bridge_analysis",file);base=importlib.util.module_from_spec(spec);sys.modules[spec.name]=base;spec.loader.exec_module(base)
def legendre(sample,m,chi):
    x,p=sample
    y=x/math.sqrt(chi)
    def solve(h,all_values=False):
        t=h*y;lc=np.logaddexp(t,-t)-math.log(2);logK=logsumexp(lc,b=p)
        tilted=p*np.exp(lc-logK);achieved=np.dot(tilted,y*np.tanh(t))
        if not all_values:return achieved-m
        ess=math.exp(2*logK-logsumexp(2*lc,b=p))
        return h,h*m-logK,ess,np.dot(p,y*y),np.dot(p,y**4)
    upper=1.
    while solve(upper)<=0:upper*=2.
    return solve(brentq(solve,0.,upper,xtol=1e-12),True)
def combine(P,fields,m,w):
    a,b,c=fields
    difference=w*a[1]+(1-w)*c[1]-b[1]
    gauss=m*m/2*(w/a[3]+(1-w)/c[3]-1/b[3])
    excess=[q[1]-m*m/(2*q[3]) for q in fields]
    slope=[(3-q[4]/q[3]**2)/(24*q[3]**2) for q in fields]
    Lm=excess[1]-w*excess[0]-(1-w)*excess[2]
    if abs(Lm-(gauss-difference))>1.e-13:raise ValueError("Legendre subtraction mismatch")
    return dict(h_hot=a[0],h_zero=b[0],h_cold=c[0],I_hot=a[1],I_zero=b[1],I_cold=c[1],
                ESS_hot=a[2],ESS_zero=b[2],ESS_cold=c[2],A=P,A_zero_minus_A_m=difference,A_m=P-difference,
                fraction=difference/P,subtracted_per_m2=difference/(m*m),
                v_hot=a[3],v_zero=b[3],v_cold=c[3],gaussian_difference=gauss,
                excess_hot=excess[0],excess_zero=excess[1],excess_cold=excess[2],
                L_m=Lm,L_m_per_m4=Lm/m**4,quartic_limit=slope[1]-w*slope[0]-(1-w)*slope[2])
def run(L,g):
    data=base.read(L,range(4,12));take=np.arange(8);states=base.stratified(data,take)
    hot,cold=base.get_pair(1.,2.);indices=[hot,base.ZERO,cold];w=2/3
    hist=[]
    with zipfile.ZipFile(base.out(f"L{L}.zip")) as z:
        for j in indices:
            raw=np.stack([np.abs(np.frombuffer(z.read(f"j{j:02d}-r{r:02d}.bin"),dtype=base.DTYPE)["M"]) for r in range(4,12)])
            h=base.Histogram(raw);h.support=h.support/math.sqrt(L**3);hist.append(h)
    samples=[h.select(take) for h in hist];chi=g[:,0].mean()
    def pressure(st):return w*st.spin[hot]+(1-w)*st.spin[cold]
    rows=[]
    for m in (.5,1.):
        full=[legendre(sym,m,chi) for sym in samples];P=pressure(states[0]);result=combine(P,full,m,w);parts=[]
        for j,stratum in enumerate(states[1:]):
            group=[]
            for r,st in enumerate(stratum):
                vals=full.copy()
                if j in indices:
                    pos=indices.index(j);vals[pos]=legendre(hist[pos].select(np.delete(take,r)),m,chi)
                group.append(combine(pressure(st),vals,m,w))
            parts.append(group)
        ref=[]
        for val in g[:,0]:
            chi0=(g[:,0].sum()-val)/(len(g)-1)
            ref.append(combine(P,[legendre(sym,m,chi0) for sym in samples],m,w))
        parts.append(ref);rec=dict(L=L,m=m,x_hot=1.,x_cold=2.,w_hot=w,**result)
        for k in result:
            se,df=base.se_from([[v[k] for v in group] for group in parts]);rec[k+"_se"]=se
            if k=="L_m":
                rec["L_m_lo95"]=result[k]-student.ppf(.975,df)*se
                rec["L_m_hi95"]=result[k]+student.ppf(.975,df)*se
        rows.append(rec)
    return rows
if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("--sides",nargs="+",type=int);a.add_argument("--suffix",default="")
    args=a.parse_args();archive=base.archive_chains();rows=[]
    for L in (args.sides or [v[0] for v in base.design.CASES[1:]]):rows.extend(run(L,archive[L][base.ZERO]))
    base.write("legendre"+args.suffix+".csv",rows)
    for r in rows:
        print(r["L"],r["m"],r["A_zero_minus_A_m"],r["L_m"],r["L_m_se"],r["L_m_lo95"],r["L_m_hi95"])
