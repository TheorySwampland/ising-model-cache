# /// script
# dependencies = ["numpy","scipy"]
# ///
"""Run the production BAR equation on the complete spin and FK probability laws of 3^3."""
import csv
import importlib.util
import math
import sys
from pathlib import Path
import numpy as np
from scipy.special import softmax,logsumexp
file=Path(__file__).with_name("bridge-pressure-probe-analysis.py")
spec=importlib.util.spec_from_file_location("bridge_analysis",file);b=importlib.util.module_from_spec(spec);sys.modules[spec.name]=b;spec.loader.exec_module(b)

def field_check():
    f=Path(__file__).with_name("bridge-pressure-probe-legendre-fk.py")
    sp=importlib.util.spec_from_file_location("bridge_fk_envelope",f);mod=importlib.util.module_from_spec(sp);sys.modules[sp.name]=mod;sp.loader.exec_module(mod)
    edges=[(i,i^(1<<k)) for i in range(8) for k in range(3) if not (i>>k)&1]
    raw=np.zeros(1<<12,dtype=b.DTYPE);bonds=[];components=[]
    for mask in range(1<<12):
        root=list(range(8))
        def parent(i):
            while root[i]!=i:i=root[i]
            return i
        for k,(i,j) in enumerate(edges):
            if (mask>>k)&1:root[parent(i)]=parent(j)
        sizes=np.array([sum(parent(i)==r for i in range(8)) for r in range(8) if parent(r)==r]);components.append(len(sizes))
        bonds.append(mask.bit_count());raw["Cmax"][mask]=max(sizes);raw["S2"][mask]=sum(sizes**2);raw["S4"][mask]=sum(sizes**4)
    graph=mod.FK(raw[None,:],8)
    configs=np.array([[2*((m>>i)&1)-1 for i in range(8)] for m in range(256)])
    E=np.sum([configs[:,i]*configs[:,j] for i,j in edges],axis=0);X=configs.sum(1)/math.sqrt(8)
    rows=[]
    for beta in (b.design.BETA-.02,b.design.BETA,b.design.BETA+.04):
        tp=math.log(math.expm1(2*beta));lp=np.array(components)*math.log(2)+tp*np.array(bonds);lp-=logsumexp(lp)
        for field in (.25,.5,1.,2.,3.):
            exact=logsumexp(beta*E+field*X)-logsumexp(beta*E)
            bounds=[]
            for gauss,mult,c in (graph.lower,graph.upper):
                ell=mod.lc(field*graph.top)+gauss*field**2/2+mult*mod.lc(field*c)
                bounds.append(logsumexp(lp+ell.ravel()))
            if not bounds[0]-1.e-12<=exact<=bounds[1]+1.e-12:raise ValueError("finite FK field bracket failed")
            rows.append(dict(beta=beta,field_per_M_over_sqrtN=field,exact=exact,lower=bounds[0],upper=bounds[1]))
    b.write("field-validation.csv",rows)

def main():
    with b.out("dos3.csv").open() as f:
        dos=[(int(r["energy"]),int(r["magnetization"]),int(r["count"])) for r in csv.DictReader(f)]
    m=54;N=27
    by_e={};by_k={k:[0,0,0] for k in range(m+1)}
    for e,s,n in dos:
        z=by_e.setdefault(e,[0,0,0]);sat=(e+m)//2
        for i,a in enumerate((1,s*s,s**4)):z[i]+=n*a
        for k in range(sat+1):
            c=n*math.comb(sat,k)
            for i,a in enumerate((1,s*s,s**4)):by_k[k][i]+=c*a
    results=[];truth={};emp={}
    beta=np.array([b.design.BETA+.044*x for x in b.X]);theta=np.log(np.expm1(2*beta))
    for name,d,grid in (("spin",by_e,beta),("FK",by_k,theta)):
        support=np.array(sorted(d),dtype=float)
        co=np.array([d[int(s)][0] for s in support],dtype=float)
        second=np.array([d[int(s)][1]/d[int(s)][0] for s in support])
        fourth=np.array([d[int(s)][2]/d[int(s)][0] for s in support])
        empirical=[];ph=[];chi=[];binder=[]
        for j,t in enumerate(grid):
            logw=np.log(co)+t*support;w=softmax(logw);mag=np.dot(w,second)
            empirical.append((support,w));ph.append(logsumexp(logw)-(m*beta[j] if name=="FK" else 0.))
            chi.append(mag/N);binder.append(3-np.dot(w,fourth)/mag**2)
        truth[name]=[np.array(ph),np.array(chi),np.array(binder)];emp[name]=empirical
        for j in range(len(grid)-1):
            d0,*rest=b.adjacent_bar(empirical[j],empirical[j+1],grid[j+1]-grid[j])
            if name=="FK":d0-=m*(beta[j+1]-beta[j])
            results.append(dict(representation=name,x0=b.X[j],x1=b.X[j+1],exact_increment=ph[j+1]-ph[j],
                                recovered_increment=d0,difference=d0-(ph[j+1]-ph[j]),overlap=rest[0]))
    for x,y in zip(truth["spin"],truth["FK"]):assert np.max(np.abs(x-y))<5e-13
    assert max(abs(r["difference"]) for r in results)<1e-11
    b.write("validation.csv",results);field_check()
    print("max BAR roundoff",max(abs(r["difference"]) for r in results),
          "max natural-law comparison",max(np.max(np.abs(x-y)) for x,y in zip(truth["spin"],truth["FK"])))
if __name__=="__main__":main()
