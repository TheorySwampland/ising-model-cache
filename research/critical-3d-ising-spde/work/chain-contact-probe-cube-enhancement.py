# /// script
# dependencies = ["numpy","python-flint"]
# ///
"""Exact same-report same-candidate lift to one integer source and to that source plus an independent vacuum."""
import importlib.util,itertools,time
from collections import Counter,defaultdict
from functools import cache
from pathlib import Path
from flint import arb
import numpy as np
p=Path(__file__).with_name("chain-contact-probe-cube-interval.py");sp=importlib.util.spec_from_file_location("cube_gold",p);gold=importlib.util.module_from_spec(sp);sp.loader.exec_module(gold)
cube=gold.cube;zero=arb(0);one=arb(1);vertices=range(8);pairs=cube.PAIRS;edges=[(u,v) for u,v in pairs if (u^v).bit_count()==1]
FULL=(1<<12)-1
def run():
    start=time.process_time();law,G,V,*_=gold.proof(original_parity=True);u=gold.forest.BETA.tanh()
    # Archive the sufficient original-parity spectrum for any further same-record current observable.
    keys=sorted(law);labels=np.asarray([(*pairs[j],b,i,m) for j,b,i,m in keys],dtype=np.uint16)
    mass_bounds=np.asarray([gold.bounds(law[k]) for k in keys])
    np.savez_compressed(cube.target("parity.npz"),x=labels[:,0].astype(np.uint8),y=labels[:,1].astype(np.uint8),
            heat_bin=labels[:,2].astype(np.uint8),interval_interior=labels[:,3].astype(np.uint8),original_odd_edges=labels[:,4],
            mass_lo=mass_bounds[:,0],mass_hi=mass_bounds[:,1],edges=np.asarray(edges,dtype=np.uint8))
    sech=1/gold.forest.BETA.cosh();missing=(sech,sech*sech)
    poly={(ip,r,d):(one-b)**d*b**(r-d) for ip,b in enumerate(missing) for r in range(13) for d in range(r+1)}
    vacuum={};roots=[[0]*4096 for _ in vertices]
    for mask in range(4096):
        adj=[0]*8;bd=0
        for j,(a,b) in enumerate(edges):
            if mask>>j&1:bd^=(1<<a)|(1<<b);adj[a]|=1<<b;adj[b]|=1<<a
        if bd==0:vacuum[mask]=u**mask.bit_count()
        seen=0
        for i in vertices:
            if seen>>i&1:continue
            r=1<<i
            while True:
                nxt=r
                for v in vertices:
                    if r>>v&1:nxt|=adj[v]
                if nxt==r:break
                r=nxt
            for v in vertices:
                if r>>v&1:roots[v][mask]=r
            seen|=r
    norm=sum(vacuum.values());vacuum={m:q/norm for m,q in vacuum.items()};assert len(vacuum)==32
    @cache
    def supplement(anchor,mask,mode):
        rem=FULL^mask;size=rem.bit_count();cnt=Counter();s=rem
        while True:
            cnt[roots[anchor][s|mask],s.bit_count()]+=1
            if not s:break
            s=(s-1)&rem
        out=defaultdict(lambda:zero)
        for (r,d),n in cnt.items():out[r]+=n*poly[mode,size,d]
        assert sum(out.values()).contains(1)
        return dict(out)
    @cache
    def current(anchor,mask):
        own=supplement(anchor,mask,0);aug=defaultdict(lambda:zero)
        for v,q in vacuum.items():
            for root,p in supplement(anchor,mask|v,1).items():aug[root]+=q*p
        assert sum(aug.values()).contains(1)
        return (own,dict(aug))
    @cache
    def conditional(anchor,mask,I):
        result=[]
        for components in current(anchor,mask):
            m=defaultdict(lambda:zero)
            for root,p in components.items():m[root&I]+=p
            result.append(dict(m))
        return result
    hist=[[[[zero]*256 for _ in range(4)] for t in gold.times] for p in pairs]
    for (j,b,I,eta),mass in law.items():
        anchor=pairs[j][0];hh=hist[j][b];o=roots[anchor][eta]
        hh[0][I]+=mass;hh[1][o&I]+=mass
        for it,prob in enumerate(conditional(anchor,eta,I)):
            for s,p in prob.items():hh[2+it][s]+=p*mass
    for j in range(28):
        for t in gold.times:
            for a in range(4):
                hh=hist[j][t][a]
                if t:
                    # Previous row below is still untransformed.
                    for k in range(256):hh[k]+=hist[j][t-1][a][k]
        for t in gold.times:
            for hh in hist[j][t]:gold.supersets(hh)
        assert all(h[0].contains(1) for h in hist[j][-1])
    geo=defaultdict(list);special={"01|46","01|67","03|47","07|16"};out=[]
    for e,f in itertools.combinations(pairs,2):
        if set(e)&set(f):continue
        p=cube.textpair((e,f));cl=cube.textpair(cube.group_key((e,f)));j=gold.pid[e];k=gold.pid[f]
        allow=sum(1<<v for v in vertices if v not in e+f);wt=8*G[j]*G[k]/V**2;vals=[]
        for t in gold.times:
            z=[zero]*4;s=allow
            while s:
                sign=1 if s.bit_count()%2 else -1
                for a in range(4):z[a]+=sign*hist[j][t][a][s]*hist[k][t][a][s]
                s=(s-1)&allow
            if z[0].is_zero():assert all(v.is_zero() for v in z)
            else:assert z[0]>0 and z[1]<=z[2] and z[2]<=z[3] and z[3]<=z[0]
            vals.append(z)
        if p in special:geo["fixed",p].append((wt,vals))
        geo["orbit",cl].append((wt,vals));geo["flat_distinct","all_four_distinct"].append((wt,vals))
    for (scope,pp),values in sorted(geo.items()):
        mass=sum(w for w,_ in values)
        for t,cut in enumerate(cube.LEVEL):
            z=[sum(w*d[t][a] for w,d in values)/mass for a in range(4)]
            row=dict(scope=scope,pairing=pp,heat_cut=cut,precision_bits=gold.ctx.prec)
            row["flat_endpoint_mass_lo"],row["flat_endpoint_mass_hi"]=gold.bounds(mass)
            row["binder_from_integer_hit_lo"],row["binder_from_integer_hit_hi"]=gold.bounds(2*mass*z[2])
            for a,s in enumerate(("candidate","odd","integer","integer_plus_vacuum")):
                row[s+"_lo"],row[s+"_hi"]=gold.bounds(z[a])
                if a:
                    row[s+"_given_candidate_lo"],row[s+"_given_candidate_hi"]=gold.bounds(z[a]/z[0]) if z[0]>0 else ("","")
            out.append(row)
    cube.write(cube.target("enhancement.csv"),out)
    print("CPU",time.process_time()-start,"full interval/eta cells",len(law),"conditional integer masks",supplement.cache_info(),flush=True)
    for r in out:
        if r["scope"]=="flat_distinct":print(r["heat_cut"],r["candidate_lo"],r["odd_given_candidate_lo"],r["integer_given_candidate_lo"],r["integer_plus_vacuum_given_candidate_lo"],flush=True)
if __name__=="__main__":run()
