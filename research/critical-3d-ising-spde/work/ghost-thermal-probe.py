# /// script
# dependencies = ["numpy", "python-flint"]
# ///
"""Weak-star response from exact Ising orbit histograms and periodic FK blocks."""
import os
for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","VECLIB_MAXIMUM_THREADS","MKL_NUM_THREADS"):
    os.environ[name]="1"
import argparse
import csv
import gzip
import itertools
import math
import statistics
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from flint import arb,ctx
ctx.prec=256
BETA=arb(221654626)/10**9
OUT=Path(__file__).resolve().parents[1]/"output"
EXACT=[(2,2,2,0),(2,2,3,0),(2,2,4,0),(2,3,3,0),(3,3,3,0),(3,3,3,1)]
MC=[(3,192,48,64,1),(4,384,48,64,1),(6,512,48,64,1),(8,768,48,64,1),
    (12,1024,32,48,1),(16,1536,48,64,0),(24,2048,48,64,0),(32,3072,48,64,0),
    (48,3072,48,96,0),(64,4096,48,96,0)]
def put(s,rows):
    p=OUT/('ghost-thermal-probe.'+s);op=gzip.open if s.endswith('.gz') else open
    with op(p,'wt',newline='') as f:
        keys=list(dict.fromkeys(k for row in rows for k in row))
        w=csv.DictWriter(f,keys,lineterminator='\n');w.writeheader();w.writerows(rows)
def coords(d):
    return [(x,y,z) for z in range(d[2]) for y in range(d[1]) for x in range(d[0])]
def idx(c,d):return c[0]+d[0]*(c[1]+d[1]*c[2])
def distmatrix(p,d,per):
    c=np.array(p);deltas=np.abs(c[:,None,:]-c[None,:,:])
    if per:deltas=np.minimum(deltas,np.asarray(d)-deltas)
    return deltas.sum(axis=-1)
def name(d,per):return 'x'.join(map(str,d))+('-periodic' if per else '-free')
def encl(a):
    return (math.nextafter(float(a.lower()),-math.inf),math.nextafter(float(a.upper()),math.inf)) if not a.is_zero() else (0.,0.)
def package(k,a,row):
    row[k+'_lo'],row[k+'_hi']=encl(a)
def exact(raw,beta=BETA):
    lines=[list(map(int,l.split(',')[1:])) for l in raw.splitlines()];g=lines[0]
    d=tuple(g[:3]);n=math.prod(d);nr=sum(q.startswith('R,') for q in raw.splitlines())
    ids=lines[1+nr:1+nr+n];ids=[q[1:] for q in ids];reps=lines[1:1+nr];e=lines[1+nr+n:]
    assert sum(row[1] for row in e)==1<<(n-1)
    w=[(-2*beta*row[0]).exp() for row in e]
    mean=[sum(v*q[k] for v,q in zip(w,e)) for k in range(1,len(e[0]))];z=mean[0]
    V=mean[1]/z;d4=3-mean[2]/(z*V**2);g0=[1-2*mean[3+2*k]/z for k in range(nr)]
    C=[2*(mean[3+2*k]/z-mean[4+2*k]/(z*V)) for k in range(nr)]
    G=[[arb(1) if i==j else g0[ids[i][j]] for j in range(n)] for i in range(n)]
    F=[sum(row)/V.sqrt() for row in G];pi=[f/V.sqrt() for f in F]
    R=[[arb(0) if i==j else C[ids[i][j]]/(F[i]*F[j]) for j in range(n)] for i in range(n)]
    assert (sum(pi)-1).contains(0) and (sum(pi[i]*pi[j]*R[i][j] for i in range(n) for j in range(n))+d4-2).contains(0)
    rr=[];box=name(d,g[3]);ds=distmatrix(coords(d),d,bool(g[3]));near=[]
    for k,i,j in reps:
        q=dict(box=box,u=i,v=j,distance=int(ds[i,j]));package('G',g0[k],q);package('C',C[k],q);package('ratio',R[i][j],q);rr.append(q)
        if ds[i,j]==1:near.append(R[i][j])
        assert C[k]>0 and R[i][j]>0 and R[i][j].lower()<=2
    meta=dict(box=box,spin_configurations=1<<n,pair_orbits=nr,precision=ctx.prec)
    for k,v in dict(variance=V,chi=V/n,binder=d4,nn_ratio_min=min(near,key=float),nn_ratio_max=max(near,key=float),
                    all_nn_cost_lower=(2-d4)/(2*max(near,key=float)),all_nn_cost_upper=(2-d4)/(2*min(near,key=float)),
                    expected_cost=(1-sum(x*x for x in pi))/2,
                    true_nn_heat_share=sum(2*pi[i]*pi[j]*R[i][j] for i in range(n) for j in range(i) if ds[i,j]==1)/(2-d4)).items():package(k,v,meta)
    return d,bool(g[3]),R,pi,F,d4,meta,rr
def parent_label(r,x):
    # At row r-1 (r bins), longest-bin bisection left to right splits bin 2(r-2^floor(log2 r)).
    if r<=0:raise ValueError('empty preceding row')
    a=2*(r-(1<<(r.bit_length()-1)))
    return x-(x>a)
def step(c,policy):
    x,y,z=c;r=x+y+z
    if policy=='angular':
        if parent_label(r,x)<x:return 0
        return 1 if parent_label(y+z,y)<y else 2
    if policy=='axis':return next(i for i in range(3) if c[i])
    return max(range(3),key=lambda k:c[k])
def snake(d):
    # Reversing the path on alternate planes connects consecutive planes along a vertical edge.
    whole=[];plane=[(x,y) for y in range(d[1]) for x in (range(d[0]) if not y%2 else reversed(range(d[0])))]
    for z in range(d[2]):
        for x,y in (plane if not z%2 else reversed(plane)):whole.append(idx((x,y,z),d))
    return whole
def policy(d,which,R=None,pi=None):
    p=coords(d);n=len(p);center=tuple((v-1)//2 for v in d)
    if which=='snake':
        path=snake(d);return [(b,a) for a,b in zip(path,path[1:])]
    if which=='balanced':
        def recurse(rect,root):
            cand=[]
            for k,(l,h) in enumerate(rect):
                for sign in (-1,1):
                    split=root[k]+(sign==1)
                    if l<split<h:
                        left=list(rect);right=list(rect);left[k]=(l,split);right[k]=(split,h)
                        vol=lambda rr:math.prod(v-u for u,v in rr)
                        new=list(root);new[k]+=sign
                        a,b=(left,right) if sign==1 else (right,left)
                        cand.append((abs(vol(a)-vol(b)),-(h-l),k,sign,a,b,tuple(new)))
            if not cand:return []
            *_,a,b,other=min(cand)
            return recurse(a,root)+recurse(b,other)+[(idx(root,d),idx(other,d))]
        return recurse([(0,v) for v in d],center)
    tag,rootname=which.split('-');root=center if rootname=='center' else (0,0,0)
    delta=[tuple(abs(v-u) for v,u in zip(c,root)) for c in p]
    order=sorted(range(n),key=lambda i:(-sum(delta[i]),i))
    out=[];load=np.zeros(n) if pi is None else np.array(pi,dtype=float)
    for j in order[:-1]:
        c=p[j];s=delta[j];options=[]
        for k in range(3):
            if s[k]:
                a=list(c);a[k]-=1 if a[k]>root[k] else -1;options.append((idx(a,d),k))
        if tag=='load':u=min(options,key=lambda q:(load[q[0]],q[1]))[0]
        elif tag in ('strong','weak'):
            u=(max if tag=='strong' else min)(options,key=lambda q:(float(R[j,q[0]]),-load[q[0]],-q[1]))[0]
        else:
            k=step(s,tag);u=next(i for i,h in options if h==k)
        out.append((u,j));load[u]+=load[j]
    return out
def fair_schedule(d):
    p=coords(d)
    def split(nodes):
        if len(nodes)==1:return [],nodes[0]
        axis=max(range(3),key=lambda k:(max(p[i][k] for i in nodes)-min(p[i][k] for i in nodes),-k))
        s=sorted(nodes,key=lambda i:(p[i][axis],i));h=len(s)//2
        a,i=split(s[:h]);b,j=split(s[h:])
        return a+b+[(i,j)],i
    return split(list(range(len(p))))[0]
FORCED=['snake','axis-corner','radial-corner','radial-center','angular-corner','angular-center',
        'load-corner','load-center','balanced','strong-center','weak-center']
RANDOM=['balanced-halves','angular-center','snake']
BASE_METRICS=['cost','geometry_energy','cost_geometry_ratio','final_mass','final_b','peak_total_mass',
    'peak_mass_amplification','peak_transfer_amplification','final_transfer_amplification','last_heat','last_heat_fraction',
    'first_half_heat_fraction','last_decile_heat_fraction','nn_heat_fraction','nn_cost_fraction','mean_heat_distance',
    'last_distance','effective_heat_edges','history_bits','all_nn','last_pair_prob','mass_rms_amplification']
def trace(R,pi,F,d4,dist,schedule,mode='forced',rng=None,code=0):
    n=len(pi);x=np.array(pi);m=np.array(pi);rep=list(range(n));total=peak=1.;cost=geom=heat=nearheat=nearcost=wm=0.
    pmax=tmax=1.;sq=bits=early=late=weighted_sq=0.;nn=True
    probs=1.;lastprob=-1
    for it,(a,b) in enumerate(schedule):
        i,j=rep[a],rep[b];xi,xj=x[i],x[j]
        if it==n-2:li,lj=R[i,j]*xj,R[i,j]*xi
        else:li,lj=np.dot(R[i],x),np.dot(R[j],x)
        assert li>0 and lj>0
        prob=xi*li/(xi*li+xj*lj)
        if mode=='sample':left=rng.random()<prob
        elif mode=='code':left=not ((code>>it)&1)
        else:left=True
        if not left:i,j=j,i;xi,xj=xj,xi;li,lj=lj,li;prob=1-prob
        delta=xj*lj/li;charge=xj*delta;h=2*charge*R[i,j];length=dist[i,j]
        D=xj/m[j];T=delta/m[j];pmax=max(pmax,D);tmax=max(tmax,T)
        if it==n-2:lastprob=prob;last=h;lastd=length;lastamp=T
        total+=delta-xj;peak=max(peak,total);weighted_sq+=xj*xj
        cost+=charge;geom+=m[j]*m[j];heat+=h;sq+=h*h;wm+=length*h
        if length==1:nearheat+=h;nearcost+=charge
        else:nn=False
        if it<(n-1)//2:early+=h
        if it>=(9*(n-1))//10:late+=h
        bits-=math.log2(prob);probs*=prob
        x[i]+=delta;x[j]=0;m[i]+=m[j];m[j]=0;pmax=max(pmax,x[i]/m[i])
        rep[a]=i;rep[b]=-1
    if abs(heat-(2-d4))>1e-7 or abs(lastprob-.5)>3e-13 or abs(total-x[i])>1e-7:
        raise ArithmeticError((heat,2-d4,lastprob,total,x[i]))
    return dict(zip(BASE_METRICS,[cost,geom,cost/geom,x[i],x[i]/F[i],peak,pmax,tmax,lastamp,last,last/heat,
        early/heat,late/heat,nearheat/heat,nearcost/cost,wm/heat,lastd,heat**2/sq,bits,float(nn),lastprob,
        math.sqrt(weighted_sq/geom)],strict=True)),probs
def certified(R,pi,F,d4,dist,sched):
    n=len(pi);x=pi[:];m=pi[:];cost=arb(0);heat=arb(0);geo=arb(0);logprob=arb(0)
    for i,j in sched:
        li=sum(w*v for w,v in zip(R[i],x));lj=sum(w*v for w,v in zip(R[j],x))
        ratio=lj/li;prob=x[i]*li/(x[i]*li+x[j]*lj);change=x[j]*ratio
        k=x[j]*change;last=2*k*R[i][j];heat+=last;cost+=k;logprob+=prob.log();geo+=m[j]**2
        x[i]+=change;x[j]=arb(0);m[i]+=m[j];m[j]=arb(0)
    assert (heat+d4-2).contains(0) and (prob-arb(1)/2).contains(0)
    result={}
    for name,v in dict(cost=cost,geometric_energy=geo,final_mass=x[i],final_b=x[i]/F[i],
                       last_heat=last,history_bits=-logprob/arb(2).log()).items():package(name,v,result)
    return result
def fkdata(directory,l,prefix="fk"):
    allb=[];keys=None
    for ch in range(4):
        lines=(directory/f'{prefix}-{l}-{ch}.txt').read_text().splitlines();meta=list(map(int,lines[0].split(',')[1:]));assert meta[:2]==[l,ch]
        ds=[tuple(map(int,s.split(',')[1:])) for s in lines if s.startswith('D,')]
        if keys is None:keys=ds
        assert ds==keys
        bs=[list(map(float,q.split(',')[2:])) for q in lines if q.startswith('B,')]
        assert len(bs)==meta[3] and len(bs[0])==3+3*len(ds)
        allb.append(bs)
    return np.asarray(allb),keys,meta
def estimate(raw,l):
    s2,s4,en=raw[:3];a=raw[3:].reshape(-1,3);n=l**3
    r=(a[:,1]-s2*a[:,0]+a[:,2])/s2**2;d=3-s4/s2**2
    out=dict(s2=s2,chi=n*s2,binder=d,nn_G=en,nn_C=r[0]*s2,nn_ratio=r[0],spatial_cost=(2-d)/(2*r[0]),
             true_mean_cost=(1-1/n)/2,true_nn_heat_share=6*r[0]/(n*(2-d)),log_susceptibility_derivative=3*n*r[0]*s2)
    return out,r
def block_stats(blocks,func):
    z=len(blocks);s=blocks.sum(0);out=np.array([func((s-b)/(z-1)) for b in blocks])
    return np.sqrt((z-1)/z*((out-out.mean(0))**2).sum(0))
def fkmatrix(l,keys,r):
    d=(l,)*3;pos=np.array(coords(d));x=np.abs(pos[:,None,:]-pos[None,:,:]);x=np.minimum(x,l-x);x.sort(axis=-1)
    lookup=np.zeros((l//2+1,)*3);lookup[tuple(np.asarray(keys).T)]=r
    return lookup[x[:,:,0],x[:,:,1],x[:,:,2]]
def collect_fk(directory):
    summaries=[];orbits=[];blocks=[];matrices={}
    for l,burn,nb,ns,full in MC:
        axes,ds,meta=fkdata(directory,l);flat=axes.reshape(-1,axes.shape[-1])
        totals,r=estimate(flat.mean(0),l);keys=list(totals)
        def numeric(b):return list(estimate(b,l)[0].values())
        ens=block_stats(flat,numeric);batch256=axes.reshape(4,-1,4,axes.shape[-1]).mean(2).reshape(-1,axes.shape[-1])
        ens4=block_stats(batch256,numeric);chain=axes.mean(1);ech=block_stats(chain,numeric);rse=block_stats(batch256,lambda b:estimate(b,l)[1])
        row=dict(L=l,burn_per_chain=burn,chains=4,measurements=4*nb*ns,sweeps_per_batch=ns,full_orbits=full)
        for i,k in enumerate(keys):row[k]=totals[k];row[k+'_se']=ens4[i];row[k+'_short_block_se']=ens[i];row[k+'_chain_se']=ech[i]
        row['first_last_cost_difference']=estimate(axes[:,:nb//2].mean((0,1)),l)[0]['spatial_cost']-estimate(axes[:,nb//2:].mean((0,1)),l)[0]['spatial_cost']
        for c,arr in enumerate(axes):
            for b,raw in enumerate(arr):
                blocks.append(dict(L=l,chain=c,batch=b,raw=' '.join(map(str,raw))))
        for pos,val,se in zip(ds,r,rse,strict=True):
            orbits.append(dict(L=l,dx=pos[0],dy=pos[1],dz=pos[2],ratio=val,ratio_se=se))
        if full:
            rr=fkmatrix(l,ds,r);n=l**3
            row['row_sum_residual']=abs(rr[0].mean()-(2-totals['binder']))
            row['min_gram_eigenvalue']=np.fft.fftn((1-rr[0]/2).reshape((l,l,l))).real.min()
            row['min_ratio_margin_se']=min(r/rse);row['upper_ratio_margin_se']=min((2-r)/rse)
            assert row['row_sum_residual']<1e-9
            accepted=min(r)>0 and max(r)<2 and row['min_gram_eigenvalue']>0 and row['min_ratio_margin_se']>5
            row['accepted_ghost_matrix']=accepted
            if accepted:
                matrices[l]=(rr,np.ones(n)/n,np.full(n,math.sqrt(totals['s2'])),totals['binder'],ds,axes)
        summaries.append(row)
    return summaries,orbits,blocks,matrices
def forced(d,per,R,pi,F,d4,source,arbdata=None):
    results=[];cert=[];ds=distmatrix(coords(d),d,per);box=name(d,per)
    for tag in FORCED:
        sched=policy(d,tag,R,pi);obs,_=trace(R,pi,F,d4,ds,sched)
        key=dict(box=box,source=source,policy=tag)
        results.append({**key,**obs})
        if arbdata:
            cr=certified(*arbdata,ds,sched);cert.append({**key,**cr})
            for k in ['cost','final_mass','final_b','last_heat','history_bits']:
                assert abs(obs[k]-cr[k+'_lo'])<1e-8*max(abs(obs[k]),1)
    return results,cert
def averaged(d,per,R,pi,F,d4,source,seed,mc_n=None):
    ds=distmatrix(coords(d),d,per);n=len(pi);allrows=[]
    canon=(1-sum(pi*pi))/2;true_heat=np.sum((ds==1)*(pi[:,None]*pi[None,:])*R)/(2-d4)
    for k,tag in enumerate(RANDOM):
        sched=fair_schedule(d) if tag=='balanced-halves' else policy(d,tag,R,pi)
        exhaustive=n<=12
        ns=1<<(n-1) if exhaustive else (mc_n or (1024 if n<100 else 256 if n<=216 else 128 if n<=512 else 48))
        vals=[];ws=[]
        for rep in range(ns):
            rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence([0x39a174,seed,rep])))
            v,w=trace(R,pi,F,d4,ds,sched,'code' if exhaustive else 'sample',rng,rep)
            vals.append([v[h] for h in BASE_METRICS]);ws.append(w if exhaustive else 1/ns)
        vals=np.array(vals);ws=np.array(ws);assert abs(ws.sum()-1)<1e-10
        avg=ws@vals;sd=np.sqrt(np.maximum(0,ws@((vals-avg)**2)))
        if exhaustive:
            assert abs(avg[0]-canon)<1e-10 and abs(avg[3]-1)<1e-10
            assert abs(avg[BASE_METRICS.index('nn_heat_fraction')]-true_heat)<1e-10
        out=dict(box=name(d,per),source=source,policy=tag,exhaustive=exhaustive,records=ns,analytic_cost=canon,
                 analytic_nn_heat_fraction=true_heat)
        for key,v,s in zip(BASE_METRICS,avg,sd):out[key]=v;out[key+'_sd']=s;out[key+'_se']=0 if exhaustive else s/math.sqrt(ns-1)
        for key in ('cost','final_mass','last_heat_fraction','history_bits'):
            col=vals[:,BASE_METRICS.index(key)];order=np.argsort(col);cum=np.cumsum(ws[order])
            for percentile in (50,90,99):
                out[key+'_p'+str(percentile)]=col[order[np.searchsorted(cum,percentile/100)]]
        allrows.append(out)
    return allrows
def flow_geometry(l,mode):
    d=(l,)*3;n=l**3;pi=np.ones(n)/n;parents=policy(d,mode,None,pi)
    m=pi.copy();energy=0;max_load=0;byradius={}
    origin=(0,0,0) if mode.endswith('corner') else ((l-1)//2,)*3
    p=coords(d)
    for i,j in parents:
        g=m[j]*m[j];energy+=g;r=sum(abs(c-u) for c,u in zip(p[j],origin))
        byradius[r]=byradius.get(r,0)+g;max_load=max(max_load,(r+1)**2*m[j]);m[i]+=m[j]
    return dict(L=l,policy=mode,geometry_energy=energy,peak_shell_scaled_subtree=max_load,
                radius_one_energy=byradius.get(1,0),outer_half_energy=sum(v for r,v in byradius.items() if r>=l/2))
def reserve(d,per,R,pi,d4,bheight,root_tag,cert=False,active=None,policy_tag='angular'):
    p=coords(d);n=len(p);sub=(d[0],d[1],bheight);inside=coords(sub)
    active=list(range(n)) if active is None else active
    B=[idx(v,d) for v in inside];A=sorted(set(active)-set(B))
    r=(0,0,0 if root_tag=='back' else bheight-1 if root_tag=='interface' else (bheight-1)//2)
    pa={v:[] for v in inside}
    for v in inside:
        if v==r:continue
        dif=tuple(abs(a-b) for a,b in zip(v,r));k=step(dif,policy_tag);u=list(v);u[k]-=1 if v[k]>r[k] else -1
        pa[tuple(u)].append(v)
    schedule=[]
    def dfs(v):
        for child in pa[v]:
            dfs(child);schedule.append((idx(v,d),idx(child,d)))
    dfs(r);root=idx(r,d);far=[s for s in A if p[s][2]>=d[2]-max(1,(d[2]-bheight)//2)]
    if cert:
        x=pi[:];m=pi[:];v0=arb(0)
        def dot(i,v):return sum((R[i][k]*v[k] for k in active),arb(0))/2
    else:
        x=pi.copy();m=pi.copy();v0=0.
        def dot(i,v):return np.dot(R[i],v)/2
    aset=set(A);farset=set(far)
    held=[(pi[i] if i in aset else v0) for i in range(n)]
    farheld=[(pi[i] if i in farset else v0) for i in range(n)]
    if not cert:held=np.array(held);farheld=np.array(farheld)
    mass=sum(pi[k] for k in A)
    if hasattr(R,"apply"):
        pot=R.apply(held);reserved=np.dot(held,pot);U=pot[root];Ufar=R.apply(farheld)[root];ua=pot[B]
    else:
        reserved=sum(held[k]*dot(k,held) for k in A)
        U=dot(root,held);Ufar=dot(root,farheld);ua=[dot(k,held) for k in B]
    cost=geo=loss=bits=v0;lo=math.inf;hi=0;maxq=0
    for i,j in schedule:
        ui,uj=dot(i,x),dot(j,x);ratio=uj/ui
        prob=x[i]*ui/(x[i]*ui+x[j]*uj);dx=x[j]*ratio;q2=x[j]*dx
        g=float(ratio);lo=min(lo,g);hi=max(hi,g);maxq=max(maxq,math.sqrt(float(q2))/float(m[j]))
        bits-=prob.log()/arb(2).log() if cert else math.log2(prob)
        cost+=q2;geo+=m[j]*m[j];loss+=q2*R[i][j]
        x[i]+=dx;x[j]=v0;m[i]+=m[j];m[j]=v0
    residual=1-d4/2-loss-reserved-2*x[root]*U
    if cert:assert residual.contains(0)
    else:assert abs(residual)<2e-8
    bound=(1-mass**2)/(2*mass)
    directed=2*(1-mass**2-2*x[root]*U-loss)
    original_readout=d4+2*(reserved-mass**2)
    conservative=2*(1-mass**2-2*mass*x[root]-loss)
    mixed=2*(mass*(1-mass)-sum(pi[k]*v for k,v in zip(B,ua)))
    reflected={idx((p[k][0],p[k][1],d[2]-1-p[k][2]),d) for k in B}
    exchange=(reflected==aset)
    assert (directed-original_readout).contains(0) if cert else abs(directed-original_readout)<3e-8
    assert float(directed)>=-2e-8 and float(directed)<=float(d4)+2e-8
    if exchange:
        assert (original_readout-d4/2-mixed).contains(0) if cert else abs(original_readout-d4/2-mixed)<3e-8
    data=dict(reserve_mass=mass,gaussian_prediction=bound,root_mass=x[root],root_shortfall=bound-x[root],
              root_mass_fraction=x[root]/(1-mass),root_U=U,far_U=Ufar,far_mass=sum(farheld),reserve_Q=reserved,
              remaining_cross_energy=2*x[root]*U,spent_heat=loss,spent_share=loss/(1-d4/2),cost=cost,
              geometry_energy=geo,max_q_over_original=maxq,min_gain=lo,max_gain=hi,history_bits=bits,
              reserve_U_min=min(ua,key=float),reserve_U_max=max(ua,key=float),
              lhs_one_sided=1-mass**2-2*mass*x[root],identity_residual=residual,
              directed_binder=directed,unmoved_original_binder=original_readout,cross_four_deficit=mixed,
              conservative_binder=conservative if float(conservative)>0 else v0)
    key=dict(box=name(d,per),B_depth=bheight,root=root_tag,tree=policy_tag,exchange_symmetric=exchange)
    if cert:
        row=key.copy()
        for k,v in data.items():
            if isinstance(v,arb):package(k,v,row)
        return row
    return {**key,**data}

TRANSFER=[(3,3,3,0),(4,4,4,0),(4,4,6,0),(4,4,8,0),(4,4,4,1),(4,4,6,2),(4,4,8,2)]
def transfer_read(raw,width):
    lines=[l.split(',') for l in raw.splitlines()]
    d=tuple(map(int,lines[0][1:4]));n=math.prod(d);w=d[0]*d[1]
    u=arb(float(lines[0][-1]));assert abs(u/(-2*BETA).exp()-1)<arb(2)**-51
    ids=[list(map(int,q[2:])) for q in lines if q[0]=='P']
    data=[list(map(float,q[3:])) for q in lines if q[0]=='M'];z=arb(data[0][0])
    # In these slices every expanded path has <2048 rounding/weight-error units.
    # Signs cannot increase its absolute magnet moment above (active site count)^k.
    a=[int(not width or h//w<width or h//w>=d[2]-width) for h in range(n)]
    na=sum(a);eps=arb(2)**-41
    def raw_bound(value,k):return arb(float(value),float((eps*na**k*z).upper())*1.001)
    z=raw_bound(data[0][0],0);V=raw_bound(data[0][2],2)/z;d4=3-raw_bound(data[0][4],4)/(z*V**2)
    g0=[raw_bound(t[0],0)/z for t in data[1:]]
    C=[raw_bound(t[2],2)/(z*V)-gg for gg,t in zip(g0,data[1:])]
    G=[[arb(1) if i==j else g0[ids[i][j]] for j in range(n)] for i in range(n)]
    F=[sum(t for t,b in zip(row,a) if b)/V.sqrt() for row in G];pi=[aa*f/V.sqrt() for aa,f in zip(a,F)]
    R=[[arb(0) if i==j else C[ids[i][j]]/(F[i]*F[j]) for j in range(n)] for i in range(n)]
    active=[i for i,q in enumerate(a) if q];assert all(R[i][j]>0 for i in active for j in active if i!=j)
    assert (sum(pi)-1).contains(0) and (sum(pi[i]*pi[j]*R[i][j] for i in active for j in active)+d4-2).contains(0)
    source='flat' if width==0 else 'separated-'+str(width)
    meta=dict(box=name(d,False),probe=source,active=len(active),slice_states=1<<w,pair_orbits=len(C))
    for key,v in dict(variance=V,binder=d4).items():package(key,v,meta)
    return d,R,pi,F,d4,meta,active
def pack_reserve(directory,matrices):
    out=[];cert=[];metadata=[];rawrows=[];fr=[];slice_trees=[]
    def handles(d,per,R,pi,d4,src,width=0,active=None,fl=None,input_se=False):
        n=math.prod(d);heights=[width] if width else sorted(set([max(1,d[2]//2),max(1,d[2]-max(1,d[2]//4))]))
        for z in heights:
            for root in ('back','interface','middle'):
                v=reserve(d,per,R,pi,d4,z,root,active=active);v['source']=src
                v['zero_spent_root_mass']=(1-d4/2-v['reserve_Q'])/(2*v['root_U'])
                v['heat_root_decrement']=v['spent_heat']/(2*v['root_U'])
                out.append(v)
                if fl:
                    rr,pp,dd=fl;c=reserve(d,per,rr,pp,dd,z,root,True,active);c['source']=src;cert.append(c)
                    assert abs(v['root_mass']-c['root_mass_lo'])<1e-4
    for x,y,z,p in EXACT:
        e=exact((directory/f'exact-{x}-{y}-{z}-{p}.txt').read_text());d,per,ar,ap,af,ad=e[:6]
        handles(d,per,np.array(ar,dtype=float),np.array(ap,dtype=float),float(ad),'exact',fl=(ar,ap,ad))
    for x,y,z,width in TRANSFER:
        path=directory/(('dual' if width else 'transfer')+f'-{x}-{y}-{z}.txt');raw=path.read_text()
        d,ar,ap,af,ad,meta,active=transfer_read(raw,width)
        src='slice-flat' if not width else 'slice-separated-'+str(width)
        metadata.append(meta);rawrows.append(dict(box=meta['box'],source=src,raw=raw))
        rr=np.array(ar,dtype=float);pp=np.array(ap,dtype=float);ff=np.array(af,dtype=float)
        handles(d,False,rr,pp,float(ad),src,width,active,fl=(ar,ap,ad))
        if not width and d==(3,3,3):
            _,_,er,ep,ef,ed,*_=exact((directory/'exact-3-3-3-0.txt').read_text())
            assert (ad-ed).contains(0) and all((x-y).contains(0) for x,y in zip(ap+af,ep+ef))
            assert all((a-b).contains(0) for ar0,er0 in zip(ar,er) for a,b in zip(ar0,er0))
        if not width and d!=(3,3,3):
            r,_=forced(d,False,rr,pp,ff,float(ad),src);fr+=r
            for obs in r:
                tag=obs['policy'];sched=policy(d,tag,rr,pp)
                c=certified(ar,ap,af,ad,None,sched);slice_trees.append(dict(box=name(d,False),policy=tag,**c))
                for k in ('cost','final_mass','last_heat','history_bits'):
                    assert c[k+'_lo']-1e-11<obs[k]<c[k+'_hi']+1e-11
    for l,(r,pi,F,db,keys,ch) in matrices.items():
        if l==3:continue
        handles((l,)*3,True,r,pi,db,'FK')
        local=[v for v in out if v['source']=='FK' and v['box']==name((l,)*3,True)]
        jks=[[] for v in local]
        bychain=ch.mean(1)
        for omit in range(4):
            props,rat=estimate(np.delete(bychain,omit,axis=0).mean(0),l);rr=fkmatrix(l,keys,rat)
            for v,cases in zip(local,jks):
                cases.append(reserve((l,)*3,True,rr,pi,props['binder'],v['B_depth'],v['root']))
        for v,cases in zip(local,jks):
            for k in ['root_mass','spent_heat','cost','root_U','far_U','reserve_Q','remaining_cross_energy','min_gain','max_gain',
                      'directed_binder','conservative_binder','cross_four_deficit']:
                vals=np.array([c[k] for c in cases]);v[k+'_input_se']=math.sqrt(.75*sum((vals-vals.mean())**2))
    out+=spectral_reserve(directory)
    put('reserve.csv',out);put('reserve-certificate.csv',cert);put('slice.csv',metadata);put('slice-input.csv.gz',rawrows)
    put('slice-tree-certificate.csv',slice_trees)
    return fr

class PeriodicRow:
    def __init__(self,l,keys,rat):
        self.l=l;pos=np.array(coords((l,)*3));p=np.minimum(pos,l-pos);p.sort(axis=1)
        lookup={t:v for t,v in zip(keys,rat)};lookup[(0,0,0)]=0.
        self.origin=np.array([lookup[tuple(x)] for x in p]).reshape(l,l,l)
    def __getitem__(self,k):
        l=self.l
        if isinstance(k,tuple):
            i,j=k
            return self.origin[(j//(l*l)-i//(l*l))%l,(j//l%l-i//l%l)%l,(j%l-i%l)%l]
        return np.roll(self.origin,(k//(l*l),k//l%l,k%l),axis=(0,1,2)).ravel()
    def apply(self,vector):
        v=np.asarray(vector).reshape(self.origin.shape)
        return np.fft.irfftn(np.fft.rfftn(self.origin)*np.fft.rfftn(v),s=self.origin.shape,axes=(0,1,2)).ravel()/2
def spectral_reserve(directory):
    allrows=[];allblocks=[];diagnostics=[];orbits=[]
    for l in [16,24,32]:
        axes,keys,meta=fkdata(directory,l,'spectrum');n=l**3;pi=np.ones(n)/n
        inp=axes.mean((0,1));s,r=estimate(inp,l)
        ij=block_stats(axes.reshape(-1,axes.shape[-1]),lambda b:estimate(b,l)[1])
        sets=[s];rs=[r]
        for omit in range(4):
            t,rr=estimate(np.delete(axes.mean(1),omit,axis=0).mean(0),l);sets.append(t);rs.append(rr)
        kernels=[PeriodicRow(l,keys,rr) for rr in rs]
        gram=[np.fft.fftn(1-k.origin/2).real.min() for k in kernels]
        accepted=min(np.min(v) for v in rs)>0 and max(np.max(v) for v in rs)<2 and min(gram)>0 and min(r/ij)>5
        check=abs(kernels[0].origin.mean()-(2-s['binder']));assert check<1e-9
        diag=dict(L=l,chains=4,burn=meta[2],snapshots=axes.shape[0]*axes.shape[1]*meta[4],
                  stride=meta[5],min_gram_eigenvalue=min(gram),min_ratio_margin_se=min(r/ij),row_sum_residual=check,
                  accepted=accepted)
        for k in s:
            av=np.array([t[k] for t in sets[1:]]);diag[k]=s[k];diag[k+'_input_se']=np.sqrt(.75*((av-av.mean())**2).sum())
        diagnostics.append(diag)
        for k,rr,err in zip(keys,r,ij):orbits.append(dict(L=l,dx=k[0],dy=k[1],dz=k[2],ratio=rr,ratio_se=err))
        for c,blocks in enumerate(axes):
            for b,raw in enumerate(blocks):allblocks.append(dict(L=l,chain=c,batch=b,raw=' '.join(map(str,raw))))
        if not accepted:continue
        for root in ('back','middle'):
            rr=[reserve((l,)*3,True,mat,pi,ss['binder'],l//2,root) for mat,ss in zip(kernels,sets)]
            q=rr[0];q['source']='FK-spectrum';q['zero_spent_root_mass']=(1-s['binder']/2-q['reserve_Q'])/(2*q['root_U'])
            q['heat_root_decrement']=q['spent_heat']/(2*q['root_U'])
            for k in ['root_mass','spent_heat','cost','root_U','far_U','reserve_Q','remaining_cross_energy','directed_binder','conservative_binder','cross_four_deficit']:
                av=np.array([v[k] for v in rr[1:]]);q[k+'_input_se']=np.sqrt(.75*((av-av.mean())**2).sum())
            allrows.append(q)
    put('spectrum.csv',diagnostics);put('spectrum-orbit.csv',orbits);put('spectrum-block.csv.gz',allblocks)
    return allrows

def generate(native,directory):
    for x,y,z,p in EXACT:
        f=directory/f'exact-{x}-{y}-{z}-{p}.txt'
        with f.open('w') as out:subprocess.run([str(native),'exact',str(x),str(y),str(z),str(p)],stdout=out,check=True)
    for x,y,z,width in TRANSFER:
        name=("dual" if width else "transfer")+f"-{x}-{y}-{z}.txt"
        with (directory/name).open("w") as out:subprocess.run([str(native),"transfer",*map(str,(x,y,z,width))],stdout=out,check=True)
    for l,burn,nb,ns,full in MC:
        for ch in range(4):
            with (directory/f'fk-{l}-{ch}.txt').open('w') as out:
                subprocess.run([str(native),'fk',str(l),str(ch),str(burn),str(nb),str(ns),'1',str(full)],stdout=out,check=True)
    import runpy
    spec=runpy.run_path(str(Path(__file__).with_name('ghost-thermal-probe-spectrum.py')))
    for plan in spec['PLAN']:spec['run'](native,directory,*plan)

def pack(directory):
    exacts=[];orbits=[];cert=[];force=[];mean=[];archives=[]
    for x,y,z,p in EXACT:
        raw=(directory/f'exact-{x}-{y}-{z}-{p}.txt').read_text();archives.append(dict(box=name((x,y,z),p),raw=raw))
        d,per,ar,ap,af,ad,s,rows=exact(raw);exacts.append(s);orbits+=rows
        R=np.array(ar,dtype=float);pi=np.array(ap,dtype=float);F=np.array(af,dtype=float);d4=float(ad)
        fr,cr=forced(d,per,R,pi,F,d4,'exact', (ar,ap,af,ad));force+=fr;cert+=cr
        mean+=averaged(d,per,R,pi,F,d4,'exact',100*x+10*y+z+500*p)
        if x==y==z==3 and not p:
            a=exact(raw,arb(0));assert abs(a[6]['all_nn_cost_upper_lo']-(1-1/27)/2)<1e-14
            q=a[6].copy();q['box']+='-beta-zero';exacts.append(q)
    put('integer.csv.gz',archives);put('exact.csv',exacts);put('exact-orbit.csv',orbits);put('certificate.csv',cert)
    scal,co,blocks,matrices=collect_fk(directory)
    put('periodic.csv',scal);put('periodic-orbit.csv',co);put('fk-block.csv.gz',blocks)
    for l,(R,pi,F,d4,ds,axes) in matrices.items():
        d=(l,)*3;fr,_=forced(d,True,R,pi,F,d4,'FK');force+=fr;mean+=averaged(d,True,R,pi,F,d4,'FK',l+1500)
    force+=pack_reserve(directory,matrices)
    put('forced.csv',force);put('average.csv',mean)
    geom=[flow_geometry(l,tag) for l in (3,4,6,8,12,16,24,32,48) for tag in ('angular-corner','angular-center','load-corner','radial-corner')]
    put('geometry.csv',geom)
def restore(directory):
    def read(s):
        p=OUT/('ghost-thermal-probe.'+s);op=gzip.open if s.endswith('.gz') else open
        with op(p,'rt') as f:return list(csv.DictReader(f))
    for v in read('integer.csv.gz'):
        dims,bc=v['box'].split('-');(directory/('exact-'+dims.replace('x','-')+'-'+str(int(bc=='periodic'))+'.txt')).write_text(v['raw'])
    for v in read('slice-input.csv.gz'):
        tag='dual' if 'separated' in v['source'] else 'transfer'
        (directory/(tag+'-'+v['box'].split('-')[0].replace('x','-')+'.txt')).write_text(v['raw'])
    for prefix,raw,orb,plans in [('fk','fk-block.csv.gz','periodic-orbit.csv',[(l,b,nb,ns,1) for l,b,nb,ns,_ in MC]),
                                 ('spectrum','spectrum-block.csv.gz','spectrum-orbit.csv',[(16,1536,24,16,12),(24,2048,24,16,16),(32,3072,24,16,16)])]:
        allb=read(raw);allk=read(orb)
        for l,burn,nb,ns,stride in plans:
            keys=[(v['dx'],v['dy'],v['dz']) for v in allk if int(v['L'])==l]
            for ch in range(4):
                lines=[f'F,{l},{ch},{burn},{nb},{ns},{stride}']+['D,'+','.join(k) for k in keys]
                blocks=[v for v in allb if int(v['L'])==l and int(v['chain'])==ch]
                assert len(blocks)==nb
                lines+=['B,'+v['batch']+','+v['raw'].replace(' ',',') for v in blocks]
                (directory/f'{prefix}-{l}-{ch}.txt').write_text('\n'.join(lines)+'\n')

def main():
    p=argparse.ArgumentParser();p.add_argument('--pack',type=Path);p.add_argument('--native',type=Path)
    p.add_argument('--replay',action='store_true',help='repack from the archived integer, transfer and FK input tables')
    args=p.parse_args()
    if args.pack:pack(args.pack)
    elif args.native:
        with tempfile.TemporaryDirectory() as tmp:
            directory=Path(tmp);generate(args.native.resolve(),directory);pack(directory)
    elif args.replay:
        with tempfile.TemporaryDirectory() as tmp:
            directory=Path(tmp);restore(directory);pack(directory)
    else:p.error('specify --native, --pack, or --replay')
if __name__=='__main__':main()
