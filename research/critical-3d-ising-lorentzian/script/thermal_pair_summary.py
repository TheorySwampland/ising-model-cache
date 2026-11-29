# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Check the joint two-current mark ensemble and pool independent stationary chains."""

import argparse
from collections import defaultdict
from functools import lru_cache
from itertools import product

import numpy as np

def cube_moment(beta):
    sites = list(product(range(-1,2),repeat=2))
    bits = 1-2*((np.arange(512)[:,None]>>np.arange(9))&1)
    layer_energy = sum(bits[:,i]*bits[:,j] for i,(x,y) in enumerate(sites)
                       for j,(u,v) in enumerate(sites) if i<j and abs(u-x)+abs(v-y)==1)
    weights = np.exp(beta*layer_energy)
    transfer = np.exp(beta*(bits@bits.T))
    @lru_cache(None)
    def raw(marks):
        vec = weights.copy()
        for t in (-1,0,1):
            if t!=-1:
                vec=(vec@transfer)*weights
            for x,y,z in marks:
                if t==z:
                    vec*=bits[:,sites.index((x,y))]
        return vec.sum()
    def moment(*marks):
        return raw(tuple(sorted(marks)))/raw(())
    return moment

def exact(beta):
    sites = list(product(range(-1,2),repeat=2))
    moment=cube_moment(beta)
    a,b=(1,-1,-1),(1,1,1)
    def components(u,v):
        wick=moment(a,u)*moment(b,v)+moment(a,v)*moment(b,u)
        response=moment(a,b,u,v)-moment(a,b)*moment(u,v)
        return response,wick
    total=np.zeros(2)
    for x,y in sites:
        center=(x,y,0)
        for axis in range(3):
            for sign in [-1,1]:
                end=list(center)
                end[axis]+=sign
                if max(map(abs,end))<=1:
                    total+=components(center,tuple(end))
    packet=components((-1,1,-1),(-1,-1,1))
    print("cube_nearest_separation cube_packet_separation cube_packet_connection")
    print(total[0]/total[1],packet[0]/packet[1],1-packet[0]/packet[1])
    left=[a,(-1,1,-1)]
    right=[b,(-1,-1,1)]
    leg=sum(moment(x,y) for x in left for y in right)/4
    probability=5**(-.75)
    slope=0.
    for u in product(range(-1,2),repeat=3):
        for axis in range(3):
            v=list(u); v[axis]+=1; v=tuple(v)
            if v[axis]>1 or (u[2] and v[2]):
                continue
            weight=probability
            if u[2]==v[2]==0:
                same=all((i>=0)==(j>=0) for i,j in zip(u,v))
                weight*=2-(2**(-.75) if same else probability)
            cov=sum(moment(x,y,u,v) for x in left for y in right)/4-leg*moment(u,v)
            slope+=beta*weight*cov/leg
    print("cube_two_layer_initial_slope cube_two_layer_expected_marked_bridges")
    print(slope,slope*np.sinh(beta)*np.cosh(beta)/beta)

def estimates(row,nearest):
    n,sep,first,load,inv=row
    values=[sep/n,1-sep/n,first/(n-sep)-.5 if n>sep else np.nan]
    if nearest:
        values += [load/sep if sep else np.nan,inv/sep if sep else np.nan,inv/n]
    return np.array(values)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("chain",nargs="*")
    p.add_argument("--exact",type=float)
    args=p.parse_args()
    if args.exact is not None:
        exact(args.exact)
    groups=defaultdict(dict)
    for filename in args.chain:
        data=np.atleast_1d(np.genfromtxt(filename,names=True))
        key=tuple(data[k][0] for k in ("R","half","beta","lag","spacing"))
        key+=(int(data["exchange"][0]) if "exchange" in data.dtype.names else 0,)
        seed=data["seed"][0]
        if seed in groups[key] or not np.array_equal(data["sample"],np.arange(len(data))):
            raise ValueError(f"duplicate seed or incomplete sample indices in {filename}")
        sep=data["separate"]
        groups[key][seed]=np.array([len(data),sep.sum(),((1-sep)*data["orientation"]).sum(),
                                    data["load"].sum(),(sep/(1+data["load"])).sum()])
    if groups:
        print("R half beta lag spacing exchange seeds trials separation connection joined_orientation_residual "
              "[conditional_load conditional_inverse weighted_inverse]")
    for key,by_seed in sorted(groups.items()):
        rows=np.array(list(by_seed.values()))
        total=rows.sum(axis=0)
        nearest=key[4]==1
        values=estimates(total,nearest)
        errors=np.full(len(values),np.nan)
        if len(rows)>1:
            loo=np.array([estimates(total-r,nearest) for r in rows])
            errors=np.sqrt((len(rows)-1)/len(rows)*((loo-loo.mean(axis=0))**2).sum(axis=0))
        print(*key,len(rows),int(total[0]),*(f"{v:.6g}({e:.2g})" for v,e in zip(values,errors)))
