# /// script
# dependencies = ["python-flint"]
# ///
"""Exact-tree replay, native finite probes, original-gate cost, and paired batch summaries."""
import argparse
import base64
import csv
import gzip
import itertools
import math
import statistics
import subprocess
import tempfile
from collections import defaultdict
from functools import cache
from pathlib import Path

from flint import arb, ctx

ctx.prec=256
OUT=Path(__file__).resolve().parents[1]/"output"
BETA=arb(221654626)/10**9
EPS=arb(1)/64
RULES=["lex","heat-high","heat-low","raw-high"]
ALL=RULES+["roll-high","roll-low","window-high","window-low","switch-high","switch-low",
           "clock-high","clock-low","capture-high","capture-low"]
SCHEDULE=[(2,2,3,8192), (2,2,4,4096), (2,3,3,3072), (2,2,5,2048), (2,3,4,768),(3,3,3,1024)]
TAIL5=[(2,2,3,2048),(2,2,4,2048),(2,3,3,1536),(2,2,5,1024),(2,3,4,512),(3,3,3,256)]
TAIL6=[(2,2,3,256),(2,3,3,128),(3,3,3,64)]
TAIL_METRICS=("base high low high_gain low_gain fraction_changed reports_base reports_high reports_low "
              "window_on_high window_on_low window_base window_high window_low window_high_gain window_low_gain").split()
AUDITS=[(2,3,3,"lobes","lex",8),(2,2,5,"flat","heat-high",16)]
INTERFACE=[(2,2,3,2048),(2,2,4,1024),(2,3,3,1024),(2,2,5,512),(2,3,4,256),(3,3,3,256)]
FIELDS=("var_ratio binder thermal_sq thermal_four max_window sliding_four cross_cov switches heated_switches "
        "alt_four two_two_four raw_alt reports new_edges long_edges max_edge thermal_length record_bits chain_entropy "
        "gate_fresh gate_cache sites_read first_cross_heat D_window nonlocal_reports max_report_span "
        "window_ge_04 window_ge_06 window_ge_08 compact_revisit").split()
DIAG="leaves total_weight max_var_error min_log_root min_root_odds min_sign_sector max_J original_v original_d original_cross original_entropy".split()


def ends(a):
    if a.is_zero():return 0.,0.
    return math.nextafter(float(a.lower()),-math.inf),math.nextafter(float(a.upper()),math.inf)


def put(name,rows):
    target=OUT/f"forest-chain-probe.{name}"
    opener=gzip.open if name.endswith(".gz") else open
    with opener(target,"wt",newline="") as stream:
        keys=list(dict.fromkeys(k for row in rows for k in row))
        writer=csv.DictWriter(stream,keys,lineterminator="\n");writer.writeheader();writer.writerows(rows)


def geometry(x,y,z):
    coords=[(k,j,i) for k in range(z) for j in range(y) for i in range(x)]
    nb=[[j for j,p in enumerate(coords) if sum(abs(a-b) for a,b in zip(s,p))==1] for s in coords]
    return coords,nb


def source(n,probe):
    return [4 if probe=="lobes" and i in (0,n-1) else 1 for i in range(n)]


def cube_model(probe):
    coords,nb=geometry(2,2,2);n=8
    edges=[(i,j) for i,neighbors in enumerate(nb) for j in neighbors if i<j]
    spin=[tuple(1-2*((code<<1)>>i&1) for i in range(n)) for code in range(1<<(n-1))]
    a=source(n,probe)
    y=[sum(w*s for w,s in zip(a,c)) for c in spin]
    energy=[sum(c[i]*c[j] for i,j in edges) for c in spin]
    raw=[(BETA*e).exp() for e in energy];z=sum(raw);mu=[w/z for w in raw]
    V=sum(w*x*x for w,x in zip(mu,y));d=3-sum(w*x**4 for w,x in zip(mu,y))/V**2
    gates=[[(BETA*c[i]*sum(c[j] for j in nb[i])).exp()/EPS for c in spin] for i in range(n)]
    return coords,edges,spin,a,y,mu,V,d,gates


def cube_proof(trace,probe,rule):
    n=8;coords,edges,spin,a,y,mu,V,d,gates=cube_model(probe)
    yy=[v*v for v in y];y4=[v**4 for v in y];at=0
    out=defaultdict(lambda:arb(0));leaves=0;smallest=arb(1)
    def key(i,j):return (min(i,j),max(i,j))
    @cache
    def groups(h,u,v):
        groups=[[] for _ in range(4)]
        for i,s in enumerate(spin):
            groups[int(s[h]!=s[u])+2*int(s[h]!=s[v])].append(i)
        read=[sum(gates[k][s] for k in (h,u,v)) for s in range(len(spin))]
        return groups,read
    @cache
    def path_map(path):
        return [sum((c[i]!=c[j])<<k for k,(i,j) in enumerate(zip(path,path[1:]))) for c in spin]
    @cache
    def quads(path):
        label=[2*coords[i][0]-1 for i in path]
        return [(i,j,k,l,48*a[path[i]]*a[path[j]]*a[path[k]]*a[path[l]]) for i,j,k,l in
            itertools.combinations(range(n),4) if label[i]==label[k] and label[j]==label[l]==-label[i]]
    def walk(head,active,jmap,path,heats,reads,weight):
        nonlocal at,leaves,smallest
        nb=[i for i in sorted(active) if i!=head and key(i,head) in jmap]
        if len(nb)==1:
            other=nb[0]
            walk(other,active-{head},jmap,path+(head,),heats+(jmap[key(head,other)].tanh(),),reads,weight)
            return
        if not nb:
            assert len(active)==1
            path=path+(head,);mass=sum(weight);leaves+=1
            var=sum(w*t for w,t in zip(weight,yy))/mass
            assert (var-V).contains(0)
            dl=(3*var**2-sum(w*t for w,t in zip(weight,y4))/mass)/V**2
            law=[arb(1)];tm=[arb(0)]
            for h in heats:
                law=[p*(1+h)/2 for p in law]+[p*(1-h)/2 for p in law]
                tm.append(tm[-1]-h.log())
            assert all((mass*law[k]-w).contains(0) for k,w in zip(path_map(path),weight))
            corr={(i,j):math.prod(heats[i:j]) for i in range(n) for j in range(i+1,n)}
            bins=defaultdict(int)
            for v,t in zip(path,tm):
                b=t.floor().unique_fmpz();assert b is not None
                bins[int(b)]+=a[v]
            cross=sum(a[path[i]]*a[path[j]]*corr[i,j] for i,j in corr if coords[path[i]][0]!=coords[path[j]][0])
            alt=sum(coeff*corr[i,k]*corr[j,l] for i,j,k,l,coeff in quads(path))/V**2
            cuts=[];last=None;heat_count=arb(0);prior=None
            for i,v in enumerate(path):
                lab=coords[v][0]
                if lab!=last:
                    if last is not None:heat_count+=corr[prior,i]
                    cuts.append(arb(0));last=lab
                cuts[-1]+=sum((a[v]*a[path[j]]*corr[i,j]/V for j in range(i+1,n) if coords[path[j]][0]!=lab),arb(0))
                prior=i
            assert (sum(cuts)-cross/V).contains(0)
            run_lower=12*sum(t*t for t in cuts)
            assert run_lower<dl
            out['run_square_lower']+=mass*run_lower
            out['switches']+=mass*(len(cuts)-1);out['heated_switches']+=mass*heat_count
            assert heat_count<1 or heat_count>1
            if heat_count<1:out['capture_at_one']+=mass
            out["mass"]+=mass;out["binder"]+=mass*dl;out["alt_four"]+=mass*alt
            out["cross_cov"]+=mass*cross/V;out["thermal_four"]+=mass*sum(w**4 for w in bins.values())/V**2
            out["max_window"]+=mass*max(bins.values())/V.sqrt()
            assert len(reads)==8
            return
        code=trace[at];at+=1;u,v=code>>4,code&15
        assert u in nb and v in nb and u!=v
        group,read=groups(head,u,v)
        p=[sum(weight[i] for i in part) for part in group]
        py=[sum(weight[i]*yy[i] for i in part) for part in group]
        mass=sum(p)
        def sensitivity(g):
            same=[x for x in range(4) if not (x>>g)&1];diff=[x for x in range(4) if (x>>g)&1]
            wp=sum(p[x] for x in same);wm=sum(p[x] for x in diff)
            gap=sum(py[x] for x in same)/wp-sum(py[x] for x in diff)/wm
            assert gap.upper()>=4*a[head]*a[u if g==0 else v]
            return 2*(wp/mass)*(wm/mass)*gap
        te,tf=sensitivity(0),sensitivity(1);c=tf/(te+tf);cp=te/(te+tf)
        def root(direction,drop):
            u=(2*jmap[key(head,drop)]).tanh();eta=direction*(c-cp)
            return 2*u/((1-eta)+((1-eta)**2*(1-u**2)+(1+eta)**2*u**2).sqrt())
        tp,tm=root(1,v),root(-1,u)
        assert tp>0 and tp<1 and tm>0 and tm<1
        if min(float(tp),float(tm))<float(smallest):smallest=tp if tp<tm else tm
        out["reports"]+=mass
        out["gate_fresh"]+=sum(w*x for w,x in zip(weight,read))
        for positive,t,prior,keep,drop in [(True,tp,tm/(tm+tp),u,v),(False,-tm,tp/(tm+tp),v,u)]:
            new_j=jmap.copy();eta=c-cp
            delta_keep=(t.atanh()+(eta*t).atanh())/2 if positive else ((eta*t).atanh()-t.atanh())/2
            delta_drop=((eta*t).atanh()-t.atanh())/2 if positive else (t.atanh()+(eta*t).atanh())/2
            et=eta*t
            link=((1-et*et)/(1-t*t)).log()/4
            assert delta_keep>0 and link>0 and (new_j[key(head,drop)]+delta_drop).contains(0), (
                at,head,keep,drop,float(t),float(delta_keep),float(link),new_j[key(head,drop)]+delta_drop)
            del new_j[key(head,drop)]
            new_j[key(head,keep)]+=delta_keep;new_j[key(keep,drop)]=new_j.get(key(keep,drop),arb(0))+link
            ws=[arb(0)]*len(weight)
            for k,part in enumerate(group):
                likelihood=prior*(1+t*(c*(1-2*(k&1))-cp*(1-2*((k>>1)&1))))
                assert likelihood>0
                for i in part:ws[i]=weight[i]*likelihood
            walk(head,active,new_j,path,heats,reads|{head,u,v},ws)
    walk(0,set(range(8)),dict.fromkeys(edges,BETA),(),(),set(),mu)
    assert at==len(trace) and leaves==at+1 and out["mass"].contains(1) and (out["binder"]-d).contains(0)
    out['gate_cache']=sum(w*sum(g[k] for g in gates) for k,w in enumerate(mu))
    out['crossing_count_lower']=12*out['cross_cov']**2/out['switches']
    out["min_root"]=smallest
    row=dict(box="2x2x2",probe=probe,policy=rule,leaves=leaves,precision=ctx.prec)
    for k,v in out.items():row[k+'_lo'],row[k+'_hi']=ends(v)
    return row


def cube_cover():
    coords,edges,spin,a,y,mu,V,d,gates=cube_model("flat")
    n=8;full=(1<<n)-1
    perms=[]
    for perm in itertools.permutations(range(3)):
        for sign in itertools.product((0,1),repeat=3):
            perms.append([coords.index(tuple(x[a]^r for a,r in zip(perm,sign))) for x in coords])
    groups=defaultdict(lambda:arb(0))
    for code,p in enumerate(mu):
        state=code<<1
        images=[sum(1<<i for i,j in enumerate(perm) if state>>j&1) for perm in perms]
        groups[min(min(s,s^full) for s in images)]+=p
    total=arb(0)
    for state,w in groups.items():
        corr=[1-2*((state>>i^state>>j)&1) for i,j in edges]
        rate=[(-BETA*sum(c for c,(i,j) in zip(corr,edges) if (u>>i^u>>j)&1)).exp() for u in range(1<<n)]
        hit=[arb(0)]*(1<<n)
        for u in range(1,1<<n):
            v=u;s=arb(0)
            while True:
                s+=rate[v]*rate[u^v]
                if v==0:break
                v=(v-1)&u
            h=u.bit_count();hit[u]=-((-EPS/2)**h)*s
        for i in range(n):
            for u in range(1<<n):
                if u>>i&1:hit[u]+=hit[u^(1<<i)]
        assert all(p>0 and p<=1 for p in hit[1:])
        total+=w*sum((1 if u.bit_count()%2 else -1)/hit[u] for u in range(1,1<<n))
    single=sum(w*sum(g[k] for g in gates) for k,w in enumerate(mu))
    lo,hi=ends(total);sl,sh=ends(single)
    return dict(box="2x2x2",Gibbs_orbits=len(groups),epsilon=float(EPS),parallel_all_sites_lo=lo,
                parallel_all_sites_hi=hi,independent_site_gates_lo=sl,independent_site_gates_hi=sh)


def large_replay(x,y,z,probe,rule,rep,record):
    with ctx.workprec(1536):
        return replay_path(x,y,z,probe,rule,rep,record)


def replay_path(x,y,z,probe,rule,rep,record):
    """Independent physical posterior on active spins, retaining arbitrary-exponent tiny edges."""
    beta=arb(221654626)/10**9
    coords,nb=geometry(x,y,z);n=x*y*z
    initial_edges=[(i,j) for i in range(n) for j in nb[i] if i<j]
    full=(1<<n)-1;scales=[(-2*beta*k).exp() for k in range(len(initial_edges)+1)]
    lower=[sum(1<<i for i in range(n) if i+h in nb[i]) for h in (1,x,x*y)]
    weights=[scales[sum(((s^(s>>h))&v).bit_count() for v,h in zip(lower,(1,x,x*y)))]
             for s in range(0,full+1,2)]
    z0=sum(weights);weights=[w/z0 for w in weights]
    a=list(map(arb,source(n,probe)));active=list(range(n));jmap=dict.fromkeys(initial_edges,beta)
    edge=lambda i,j:(min(i,j),max(i,j))
    original_V=None;offset=arb(0);path=[];heats=[];logp=arb(0);step=0
    min_log=math.inf;min_fill=math.inf;err_t=0.;err_p=0.;err_J=0.;var_error=0.;min_gap=math.inf
    lines=[line.split(',') for line in record.splitlines()]
    hidden=int(lines[0][1]);pivs=iter(lines[1:-1]);terminal=lines[-1]
    def spectrum():
        mag=[sum(a[i] for i in active)]
        for site in active[1:]:mag+= [u-2*a[site] for u in mag]
        return [v*v for v in mag]
    yy=spectrum()
    while len(active)>1:
        h=active[0];neighbors=[j for j in active[1:] if edge(h,j) in jmap]
        if len(neighbors)==1:
            j=neighbors[0];b=a[h];heat=jmap[edge(h,j)].tanh()
            a[j]+=b*heat;offset+=b*b*(1-heat*heat)
            path.append(h);heats.append(heat)
            cut=active.index(j)-1;low=(1<<cut)-1
            new=[arb(0)]*(len(weights)//2);mask=len(new)-1
            for s,p in enumerate(weights):
                key=(s&low)|((s>>(cut+1))<<cut)
                new[key^(mask if (s>>cut)&1 else 0)]+=p
            weights=new;active=[j]+[v for v in active[1:] if v!=j]
            yy=spectrum()
            continue
        tag,ih,iu,iv,choose,*reported=next(pivs);assert tag=='P' and int(ih)==h
        u,v=int(iu),int(iv);assert u in neighbors and v in neighbors
        I,J=active.index(u)-1,active.index(v)-1
        sectors=[[],[],[],[]]
        for s in range(len(weights)):sectors[((s>>I)&1)+2*((s>>J)&1)].append(s)
        wp=[sum(weights[s] for s in sector) for sector in sectors]
        yp=[sum(weights[s]*yy[s] for s in sector) for sector in sectors];total=sum(wp)
        current=offset+sum(yp)/total
        if original_V is None:original_V=current
        assert (current-original_V).contains(0)
        var_error=max(var_error,math.nextafter(float(abs(current-original_V).upper()/original_V),math.inf))
        def sens(k,site):
            nonlocal min_gap
            left=[i for i in range(4) if not i>>k&1];right=[i for i in range(4) if i>>k&1]
            p=sum(wp[i] for i in left);m=sum(wp[i] for i in right)
            gap=sum(yp[i] for i in left)/p-sum(yp[i] for i in right)/m
            min_gap=min(min_gap,float((gap/(4*a[h]*a[site])).lower()))
            assert gap>0
            return 2*(p/total)*(m/total)*gap
        te,tf=sens(0,u),sens(1,v);c,cp=tf/(te+tf),te/(te+tf)
        def orientation(keep,drop):
            l,r=(c,cp) if keep==u else (cp,c)
            old=jmap[edge(h,drop)];one=-(-4*old).expm1();q=(-4*old).exp()
            ratio=2*q*r/(l*one+((l*one)**2+4*q*r*r).sqrt())
            dv=one*(r+l*ratio)/(r*(1+ratio));t=dv/(1+ratio)
            inc=(l*one/(r*ratio)).log1p()/4;fill=(l*r*dv*dv/ratio).log1p()/4
            assert t>0 and inc>0 and fill>0,(step,keep,drop,old,l,r,ratio,t,inc,fill)
            fac=[2*ratio/(1+ratio)+2*t*(l*(not (i>>(0 if keep==u else 1)&1))+
                 r*(i>>(1 if keep==u else 0)&1)) for i in range(4)]
            return t,inc,fill,fac,sum(w*e for w,e in zip(wp,fac))/total
        plus=orientation(u,v);minus=orientation(v,u)
        pr=minus[0]/(plus[0]+minus[0]);prm=plus[0]/(plus[0]+minus[0])
        pos=bool(int(choose));keep,drop=(u,v) if pos else (v,u)
        t,inc,fill,fac,zbranch=plus if pos else minus
        compared=[plus[0].log(),minus[0].log(),(pr*plus[4]).log(),(prm*minus[4]).log(),inc.log(),fill.log()]
        errors=[float(abs(true-arb(numeric)).upper()) for true,numeric in zip(compared,reported)]
        err_t=max(err_t,*errors[:2]);err_p=max(err_p,*errors[2:4]);err_J=max(err_J,*errors[4:])
        min_log=min(min_log,float(compared[0]),float(compared[1]));min_fill=min(min_fill,float(compared[5]))
        del jmap[edge(h,drop)]
        jmap[edge(h,keep)]+=inc;jmap[edge(keep,drop)]=jmap.get(edge(keep,drop),arb(0))+fill
        for i,sector in enumerate(sectors):
            mult=fac[i]/zbranch
            for s in sector:weights[s]=weights[s]*mult
        logp+=compared[2 if pos else 3];step+=1
    path.extend(active);assert len(path)==n and next(pivs,None) is None
    m=[arb(1),arb(0),arb(0),arb(0),arb(0)];a0=source(n,probe)
    for i,s in enumerate(path):
        h=heats[i-1] if i else arb(1)
        m=[sum(math.comb(k,l)*a0[s]**(k-l)*(h if l%2 else 1)*m[l] for l in range(k+1)) for k in range(5)]
    D=3-m[4]/original_V**2
    assert (m[2]-original_V).contains(0)
    assert min_gap>0.999 and max(err_t,err_p,err_J)<1e-6
    assert abs(m[2]-arb(terminal[1])).upper()<1e-8
    assert abs(D-arb(terminal[2])).upper()<1e-8
    return dict(box=f'{x}x{y}x{z}',probe=probe,policy=rule,replicate=rep,physical_spin=hex(hidden),
        reports=step,min_log_root=min_log,min_log_generated_fill=min_fill,max_abs_logroot_error=err_t,
        max_abs_log_probability_error=err_p,max_abs_logcoupling_error=err_J,min_conditional_gap_ratio=min_gap,
        high_precision_relative_variance_radius=var_error,
        leaf_variance_absolute_difference=float(abs(m[2]-arb(terminal[1])).upper()),
        leaf_binder_absolute_difference=float(abs(D-arb(terminal[2])).upper()),
        record_log_probability_absolute_difference=float(abs(logp-arb(terminal[3])).upper()),precision=ctx.prec)


def read_native(directory):
    summary=[];batches=[];traces=[]
    plans=[(2,2,2,p,r,0) for p in ('flat','lobes') for r in ALL]
    for x,y,z,n in SCHEDULE:
        plans.extend((x,y,z,p,r,n) for p in (('flat',) if x*y*z>=24 else ('flat','lobes')) for r in RULES)
    for x,y,z,probe,rule,n in plans:
        prefix=f'{x}-{y}-{z}-{probe}-{rule}';key=dict(box=f'{x}x{y}x{z}',probe=probe,policy=rule)
        local=[];o=None
        for line in (directory/(prefix+'.csv')).read_text().splitlines():
            tag,*data=line.split(',')
            if tag=='S':
                assert o is None and len(data)==len(DIAG)+len(FIELDS)
                o={**key,**dict(zip(DIAG+FIELDS,map(float,data),strict=True))}
            else:
                assert tag=='B' and len(data)==len(FIELDS)+3
                local.append({**key,'batch':int(data[0]),**dict(zip(FIELDS+['realized_fresh','realized_cache'],
                                                                      map(float,data[1:]),strict=True))})
        if o is None or len(local)*32!=n:raise ValueError(f'incomplete fixed run {prefix}')
        batches.extend(local)
        o['samples']=n;o['batches']=len(local)
        for label in FIELDS:
            o[label+'_se']=statistics.stdev(q[label] for q in local)/math.sqrt(len(local)) if n else 0
        if n:
            for label in ('realized_fresh','realized_cache'):
                o[label]=statistics.mean(q[label] for q in local)
                o[label+'_se']=statistics.stdev(q[label] for q in local)/math.sqrt(len(local))
        else:
            tr=(directory/(prefix+'.bin')).read_bytes()
            assert len(tr)==int(o['leaves'])-1
            traces.append({**key,'actions_base64':base64.b64encode(tr).decode()})
        summary.append(o)
    return summary,batches,traces


def run_new(executable,directory):
    plans=[(2,2,2,p,r,0) for p in ('flat','lobes') for r in ALL]
    plans += [(x,y,z,p,r,n) for x,y,z,n in SCHEDULE for p in (('flat',) if x*y*z>=24 else ('flat','lobes')) for r in RULES]
    for x,y,z,probe,rule,n in plans:
        stem=f'{x}-{y}-{z}-{probe}-{rule}'
        args=[str(executable.resolve()),str(x),str(y),str(z),probe,rule,str(n),'32']
        if not n:args.append(str(directory/(stem+'.bin')))
        with (directory/(stem+'.csv')).open('w') as out:subprocess.run(args,stdout=out,check=True)
    for depth,plan in [(5,TAIL5),(6,TAIL6)]:
        name='tail' if depth==5 else 'tail6'
        for x,y,z,n in plan:
            for probe in (('flat',) if x*y*z>=24 or depth==6 else ('flat','lobes')):
                stem=f'{name}-{x}-{y}-{z}-{probe}'
                with (directory/(stem+'.csv')).open('w') as out:
                    subprocess.run([str(executable.resolve()),str(x),str(y),str(z),probe,name,str(n),'32'],stdout=out,check=True)
    for x,y,z,probe,rule,rep in AUDITS:
        stem=f'audit-{x}-{y}-{z}-{probe}-{rule}'
        subprocess.run([str(executable.resolve()),str(x),str(y),str(z),probe,rule,str(rep+1),'1',
                        str(directory/(stem+'.csv')),str(rep)],stdout=subprocess.DEVNULL,check=True)
    for x,y,z in [(2,2,2)]+[(x,y,z) for x,y,z,_ in SCHEDULE]:
        with (directory/f'cover-{x}-{y}-{z}.csv').open('w') as out:
            subprocess.run([str(executable.resolve()),str(x),str(y),str(z),'flat','cover','2048','32'],
                           stdout=out,check=True)
    for x,y,z,n in INTERFACE:
        with (directory/f'interface-{x}-{y}-{z}.csv').open('w') as out:
            subprocess.run([str(executable.resolve()),str(x),str(y),str(z),'flat','interface',str(n),'32'],
                           stdout=out,check=True)


def suffixes(directory):
    rows=[];batches=[]
    for depth,plan in [(5,TAIL5),(6,TAIL6)]:
        name='tail' if depth==5 else 'tail6'
        for x,y,z,n in plan:
            for probe in (('flat',) if x*y*z>=24 or depth==6 else ('flat','lobes')):
                f=directory/f'{name}-{x}-{y}-{z}-{probe}.csv';local=[]
                key=dict(box=f'{x}x{y}x{z}',probe=probe,depth=depth)
                for s in f.read_text().splitlines():
                    tag,block,*v=s.split(',')
                    assert tag=='T' and len(v)==len(TAIL_METRICS)
                    q={**key,'batch':int(block),**dict(zip(TAIL_METRICS,map(float,v),strict=True))}
                    local.append(q)
                assert 32*len(local)==n,f
                row={**key,'samples':n}
                for k in TAIL_METRICS:
                    row[k]=statistics.mean(q[k] for q in local)
                    row[k+'_se']=statistics.stdev(q[k] for q in local)/math.sqrt(len(local))
                rows.append(row);batches+=local
    return rows,batches


def gate_results(directory):
    result=[]
    for x,y,z in [(2,2,2)]+[(x,y,z) for x,y,z,_ in SCHEDULE]:
        blocks=[]
        for line in (directory/f'cover-{x}-{y}-{z}.csv').read_text().splitlines():
            tag,k,cover,sites=line.split(',');assert tag=='C'
            blocks.append((float(cover),float(sites)))
        assert len(blocks)==64
        _,nb=geometry(x,y,z)
        pmin=float(EPS)*math.exp(-float(BETA)*max(map(len,nb)))
        row=dict(box=f'{x}x{y}x{z}',trials=len(blocks)*32,epsilon=float(EPS),
                 simultaneous_upper=1+(math.log(x*y*z)+1)/(-math.log1p(-pmin)))
        for i,k in enumerate(('simultaneous','summed_site_times')):
            a=[v[i] for v in blocks]
            row[k]=statistics.mean(a);row[k+'_se']=statistics.stdev(a)/math.sqrt(len(a))
        result.append(row)
    return result


def interface_results(directory):
    names=['cross','run_square_lower','binder','switches','heated_switches','effective_runs','thermal_four','max_window',
           'capture_at_one','near_threshold_1e_8']
    rows=[];batches=[]
    for x,y,z,n in INTERFACE:
        raw=(directory/f'interface-{x}-{y}-{z}.csv').read_text().splitlines()
        local=[]
        for line in raw:
            tag,k,*v=line.split(',');assert tag=='I' and len(v)==len(names)
            local.append(dict(box=f'{x}x{y}x{z}',probe='flat',policy='lex',batch=int(k),
                              **dict(zip(names,map(float,v),strict=True))))
        assert len(local)*32==n
        row={k:local[0][k] for k in ('box','probe','policy')};row['samples']=n
        for k in names:
            row[k]=statistics.mean(v[k] for v in local)
            row[k+'_se']=statistics.stdev(v[k] for v in local)/math.sqrt(len(local))
        rows.append(row);batches.extend(local)
    return rows,batches


def exact_inputs():
    """Finite-volume moments from a positive slice transfer, independent of the chain tree."""
    result=[]
    u=(-2*BETA).exp()
    for x,y,z in [(2,2,2)]+[ent[:3] for ent in SCHEDULE]:
        n=x*y*z;width=x*y;ns=1<<width;coords,nb=geometry(x,y,z)
        horizontal=[(i,j) for i in range(width) for j in nb[i] if j<i]
        h=[sum(((s>>i^s>>j)&1) for i,j in horizontal) for s in range(ns)]
        def raw(aa,site):
            v=None
            for l in range(z):
                m=[sum(aa[l*width+i]*(1-2*((s>>i)&1)) for i in range(width)) for s in range(ns)]
                intra=[u**(h[s]+sum(((s>>i^s>>j)&1) for i,j in horizontal if site in (l*width+i,l*width+j))) for s in range(ns)]
                if v is None:v=[[arb(1)]*ns]+[[arb(0)]*ns for _ in range(7 if site<0 else 0)]
                else:
                    for vector in v:
                        for i in range(width):
                            bit=1<<i;off=u*u if site in (l*width+i,(l-1)*width+i) else u
                            for s in range(ns):
                                if not s&bit:
                                    t=s|bit
                                    vector[s],vector[t]=vector[s]+off*vector[t],off*vector[s]+vector[t]
                if site>=0:
                    v=[[t*w for t,w in zip(v[0],intra)]];continue
                left= l<max(1,z//3);right=l>=z-max(1,z//3)
                old=v[:]
                v=[[intra[s]*sum(math.comb(k,j)*m[s]**(k-j)*old[j][s] for j in range(k+1))
                    for s in range(ns)] for k in range(5)]
                v+=[[intra[s]*(old[5][s]+left*m[s]*old[0][s]) for s in range(ns)],
                    [intra[s]*(old[6][s]+right*m[s]*old[0][s]) for s in range(ns)],
                    [intra[s]*(old[7][s]+(left*old[6][s]+right*old[5][s])*m[s]) for s in range(ns)]]
            return [sum(vv) for vv in v]
        base=raw(source(n,'flat'),-1)[0]
        groups=defaultdict(list)
        for i,c in enumerate(coords):
            groups[tuple(sorted((w,min(v,w-1-v)) for w,v in zip((z,y,x),c)))].append(i)
        waits=sum(len(c)*(BETA*len(nb[c[0]])).exp()*raw(source(n,'flat'),c[0])[0]/base/EPS for c in groups.values())
        for pr in (('flat',) if n>=24 else ('flat','lobes')):
            w=raw(source(n,pr),-1);V=w[2]/w[0];d=3-w[4]/(w[0]*V**2);corr=w[7]/w[2]
            max_switch=2*(x*y*max(1,z//3))-1
            row=dict(box=f'{x}x{y}x{z}',probe=pr,max_switches=max_switch)
            for k,v in dict(original_variance=V,binder=d,cross=corr,allsite_summed_wait=waits,
                            universal_cross_lower=12*corr**2/max_switch).items():
                row[k+'_lo'],row[k+'_hi']=ends(v)
            result.append(row)
    return result


def paired(batches):
    groups=defaultdict(dict)
    for row in batches:groups[row['box'],row['probe'],row['batch']][row['policy']]=row
    data=defaultdict(list)
    for (box,probe,b),rows in groups.items():
        for hi,lo in [('heat-high','heat-low'),('raw-high','heat-low'),('heat-high','lex'),('raw-high','lex')]:
            data[box,probe,hi,lo].append({k:rows[hi][k]-rows[lo][k] for k in FIELDS})
    result=[]
    for (box,probe,hi,lo),blocks in data.items():
        row=dict(box=box,probe=probe,first=hi,second=lo,batches=len(blocks))
        for k in ("binder","thermal_four","max_window","switches","heated_switches","alt_four","reports","gate_fresh"):
            row[k]=statistics.mean(b[k] for b in blocks)
            row[k+'_se']=statistics.stdev(b[k] for b in blocks)/math.sqrt(len(blocks))
        result.append(row)
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--native',type=Path,help='run native cases and repack all data')
    parser.add_argument('--pack',type=Path,help='directory containing completed native files')
    args=parser.parse_args()
    if args.native or args.pack:
        with tempfile.TemporaryDirectory() as name:
            source=args.pack or Path(name)
            if args.native:run_new(args.native,source)
            small,batches,traces=read_native(source)
            put('summary.csv',small);put('batches.csv.gz',batches);put('tree.csv.gz',traces);put('paired.csv',paired(batches))
            tail,tail_batches=suffixes(source);put('suffix.csv',tail);put('suffix-batches.csv.gz',tail_batches)
            put('gate.csv',gate_results(source))
            run,run_batches=interface_results(source);put('interface.csv',run);put('interface-batches.csv.gz',run_batches)
            audits=[dict(x=x,y=y,z=z,probe=pr,policy=ru,replicate=rep,reports=(source/f'audit-{x}-{y}-{z}-{pr}-{ru}.csv').read_text())
                    for x,y,z,pr,ru,rep in AUDITS]
            put('audit.csv.gz',audits)
    else:
        with gzip.open(OUT/'forest-chain-probe.tree.csv.gz','rt') as f:traces=list(csv.DictReader(f))
        with gzip.open(OUT/'forest-chain-probe.audit.csv.gz','rt') as f:audits=list(csv.DictReader(f))
    cert=[]
    for row in traces:
        raw=base64.b64decode(row['actions_base64'])
        cert.append(cube_proof(raw,row['probe'],row['policy']))
        print('certified',row['probe'],row['policy'],cert[-1]['leaves'],flush=True)
    put('certificate.csv',cert);put('cover.csv',[cube_cover()])
    precision=[large_replay(int(a['x']),int(a['y']),int(a['z']),a['probe'],a['policy'],int(a['replicate']),a['reports']) for a in audits]
    put('precision.csv',precision)
    put('input.csv',exact_inputs())


if __name__=='__main__':main()
