# /// script
# dependencies = ["python-flint"]
# ///
"""Integer 3^3 DOS and 160-bit Arb enclosures for every prechosen temperature pair."""
import csv
from fractions import Fraction
from pathlib import Path
from flint import arb,ctx
ctx.prec=160
ROOT=Path(__file__).resolve().parents[1]/"output"
def path(name):return ROOT/f"bridge-pressure-probe.{name}"
def ar(x):
    q=Fraction(str(x));return arb(q.numerator)/q.denominator

def positive(y):return y if y>0 else arb(0)
def mid(x):return float(x.mid())
def radius_upper(x):return float(x.rad().upper())*1.000000000001+1e-300
def log_cost(v):return 3*((v-1)-v.log()) if v<1 else arb(0)
def main():
    with path("dos3.csv").open() as f:
        dos=[(int(k["energy"]),int(k["magnetization"]),int(k["count"])) for k in csv.DictReader(f)]
    assert sum(c for e,m,c in dos)==1<<27
    states={(e,m):c for e,m,c in dos}
    assert all(states[-0+e,-m]==c for e,m,c in dos)
    edges=54
    assert sum(c for e,m,c in dos if e==edges)==2 and sum(c*e*e for e,m,c in dos)==(1<<27)*edges
    assert sum(c*m*m for e,m,c in dos)==(1<<27)*27
    with path("plan.csv").open() as f:
        plan=[r for r in csv.DictReader(f) if r["L"]=="3" and r["rep"]=="0"]
    x=[ar(k["rung"]) for k in plan];g=[ar(k["beta"]) for k in plan]
    m2=[];m4=[];P=[];E=[]
    for beta in g:
        weights={e:(beta*e).exp() for e,m,c in dos}
        Z=sum(c*weights[e] for e,m,c in dos);P.append(Z.log())
        E.append(sum(c*e*weights[e] for e,m,c in dos)/Z)
        m2.append(sum(c*m*m*weights[e] for e,m,c in dos)/Z)
        m4.append(sum(c*m**4*weights[e] for e,m,c in dos)/Z)
    J=8;binder=3-m4[J]/m2[J]**2
    rows=[]
    for i in range(J):
        for j in range(J+1,len(x)):
            w=x[j]/(x[j]-x[i]);b=1-w;vm=m2[i]/m2[J];vp=m2[j]/m2[J]
            pressure=w*P[i]+b*P[j]-P[J];vone=vm/w;ve=1/(w/vm+b/vp)
            lower=b*sum((g[k+1]-g[k])*E[k] for k in range(J,j))-w*sum((g[k+1]-g[k])*E[k+1] for k in range(i,J))
            upper=b*sum((g[k+1]-g[k])*E[k+1] for k in range(J,j))-w*sum((g[k+1]-g[k])*E[k] for k in range(i,J))
            assert lower<pressure and pressure<upper
            info=dict(A=pressure,A_rectangle_lo=lower,A_rectangle_hi=upper,chi=m2[J]/27,binder=binder,
                      v_minus=vm,v_plus=vp,v_one=vone,v_eff=ve,d_one_quadratic=ar("1.5")*positive(1-vone)**2/pressure,
                      d_one=log_cost(vone)/pressure,d_both=log_cost(ve)/pressure)
            assert info["d_one"]<=binder and info["d_both"]<=binder
            # Hexadecimal outward endpoints reproduce the interval after reading the float.
            import math
            enclose={f"{k}_lower":math.nextafter(float(value.lower()),-math.inf).hex() for k,value in info.items()}
            enclose.update({f"{k}_upper":math.nextafter(float(value.upper()),math.inf).hex() for k,value in info.items()})
            row=dict(x_hot=mid(-x[i]),x_cold=mid(x[j]),**{k:mid(v) for k,v in info.items()},**enclose)
            rows.append(row)
    with path("exact.csv").open("w") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    print("3^3 DOS",sum(c for e,m,c in dos),"configurations,",len(rows),"rigorous temperature pairs; direct Binder",binder)

if __name__=="__main__":main()
