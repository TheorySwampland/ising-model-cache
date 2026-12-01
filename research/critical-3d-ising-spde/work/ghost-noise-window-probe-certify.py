# /// script
# dependencies = ["python-flint","numpy"]
# ///
"""Finite-volume physical enclosures by opposite directed transfers of nonnegative marked weights."""
import csv,io,itertools,math,subprocess,tempfile
from fractions import Fraction as Q
from pathlib import Path
import importlib.util,sys
from flint import arb,ctx
ctx.prec=180
def load(name):
    p=Path(__file__).with_name("ghost-noise-window-probe-"+name+".py");s=importlib.util.spec_from_file_location("window_"+name,p)
    u=importlib.util.module_from_spec(s);sys.modules[s.name]=u;s.loader.exec_module(u);return u
design=load("run");analyse=load("analysis")
def ab(x):return design.ball(Q(x))
def exact_f(x):return ab(Q.from_float(x))
def hull(x,y):return arb(x).union(arb(y))
def square(x):
    a=x.abs_lower();b=x.abs_upper();return hull(a*a,b*b)
def outbounds(x):
    assert x.is_finite()
    return math.nextafter(float(x.lower()),-math.inf),math.nextafter(float(x.upper()),math.inf)
def widened(v):
    if v==0:return arb(0)
    a=b=v
    for _ in range(32):a=math.nextafter(a,0.);b=math.nextafter(b,math.inf)
    return hull(exact_f(a),exact_f(b))
def compute(g,kind,ratio,eps):
    X,Y,Z=g.dims();Sbox=design.profiles(g,exact=True);floatbox=design.profiles(g)
    pars=analyse.coefficients(kind,ratio,eps);a=(arb(0),arb(0),arb(1)) if kind=="uniform" else (arb(1),ab(ratio),ab(eps))
    w=[sum(v*b for v,b in zip(p,a)) for p in Sbox];nom=[sum(v*b for v,b in zip(p,pars)) for p in floatbox]
    assert all(widened(n).contains(s) for n,s in zip(nom,w))
    u=(-2*design.ball(design.BETA)).exp();U=design.checked_double(u);assert widened(U).contains(u)
    with tempfile.TemporaryDirectory(prefix="ghost-noise-window-bound-") as folder:
        p=Path(folder)/"field";p.write_text("".join(format(v,".17g")+"\n" for v in nom))
        lines=subprocess.check_output(["/tmp/ghost-noise-window-probe-certified",str(X),str(Y),str(Z),format(U,".17g"),g.bc,str(p)],text=True)
    bands={}
    for r in csv.DictReader(io.StringIO(lines)):
        idx=int(r["x"])+X*(int(r["y"])+Y*int(r["z"]));d=int(r["upper"])
        bands[idx,d]=[exact_f(float.fromhex(r[k])) for k in ("Z","plusP","minusP","plusP3","minusP3")]
    site=[];S=sum(w)
    for k in range(len(w)):
        z,plus,minus,ppp,mmm=[hull(b,c) for b,c in zip(bands[k,0],bands[k,1])]
        gi=2*(plus-minus)/z;hi=8*(ppp-mmm)/z-3*S*S*gi;site.append((gi,hi))
    V=sum(x*y[0] for x,y in zip(w,site));M4=sum(x*y[1] for x,y in zip(w,site));d=3-M4/(V*V)
    c=[(h/(V*g)-1)/2 for g,h in site];pi=[x*g/V for x,(g,h) in zip(w,site)]
    aa=[p[0]*s[0] for p,s in zip(Sbox,site)];bb=[p[1]*s[0] for p,s in zip(Sbox,site)]
    delta=sum(a*b for a,b in zip(bb,c))/sum(bb)-sum(a*b for a,b in zip(aa,c))/sum(aa)
    n=sum(v>0 for v in w);ij,_=analyse.edges(X,Y,Z,g.bc);parts=[arb(0) for _ in range(5)]
    label=[1 if s[0]>0 else 2 if s[1]>0 else 0 for s in Sbox]
    for i,j in zip(*ij):
        i=int(i);j=int(j)
        if not(w[i]>0 and w[j]>0):continue
        assert c[i]>0 and c[j]>0
        s,t=sorted((label[i],label[j]));k={(1,1):0,(2,2):1,(1,2):2,(0,0):4}.get((s,t),3)
        parts[k]+=ab(Q(str(g.R))**2)*n*pi[i]*pi[j]*square(c[i]-c[j])/(c[i]*c[j])
    tot=sum(parts)
    tag=f"{g.key}-bc-{kind}-s{analyse.slug(ratio)}-e{analyse.slug(eps)}"
    result=dict(case=tag,geo=g.key,R=g.R,K=g.K,ratio=float(ratio),epsilon=float(eps),N=n)
    for key,val in dict(variance=V,d=d,gap=delta,V_amp=tot,**dict(zip(("E_strong","E_weak","E_between","E_interface","E_bridge"),parts))).items():
        a,b=outbounds(val);result[key+"_lower"]=max(0.,a) if key.startswith("E_") or key=="V_amp" else a;result[key+"_upper"]=b
    return result
def main():
    gs={q.key:q for q in design.cases()};jobs=[]
    for name in ("similar-w2","similar-w3","similar-w4","distance-K2","distance-K3","distance-K6","distance-K8","distance-K12","distance-K16",
                 "point-K4","point-K8","point-K16","tube-planes-K4","free-planes-K4","tube-bump-w4","halo-w2-xy","halo-w2-full","halo-w2-deepz","halo-w3-transverse","halo-w3-z","check-2x2x3"):
        g=gs[name];jobs.append((g,"double",Q(1,2),Q(1,g.K**5)))
    for name in ("similar-w4","point-K4","tube-planes-K4","check-2x2x3"):
        for e in (Q(0),Q(1,2**20),Q(1,2**30)):jobs.append((gs[name],"double",Q(1,2),e))
        jobs.append((gs[name],"double",Q(1),Q(1,4**5) if name!="check-2x2x3" else Q(1,2**5)))
    ref={r["case"]:r for r in analyse.read("exact.csv")};rows=[]
    for g,mode,ratio,ep in jobs:
        r=compute(g,mode,ratio,ep);nom=ref.get(r['case'])
        if nom:
            for k in ('V_amp','d','gap'):
                assert r[k+'_lower']-2.e-11<=float(nom[k])<=r[k+'_upper']+2e-11,(r['case'],k)
        rows.append(r)
    analyse.write("certificate.csv",rows);print(len(rows),"oppositely rounded physical source certificates")
if __name__=="__main__":main()
