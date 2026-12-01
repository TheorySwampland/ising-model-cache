"""Fold global spin reversal for the complete 27-site box; called by the common probe."""
import csv
import functools
import itertools
import math
import subprocess

import numpy as np
from flint import arb


class Cube:
    def __init__(self,p):
        self.p=p
        self.xyz=list(itertools.product(range(3),repeat=3))
        self.n=27; self.name="3x3x3"; self.delta=6; self.e=54
        self.edges=[(i,j) for i,x in enumerate(self.xyz) for j,y in enumerate(self.xyz[:i])
                    if sum(abs(a-b) for a,b in zip(x,y))==1]
        self.nb=[[] for _ in self.xyz]
        for i,j in self.edges:self.nb[i].append(j);self.nb[j].append(i)
        self.centre=13;self.neighbor=4;self.star=[13,4,10,12]
        self.gate=(-6*p.K).exp(); self.eps=arb(p.floor_int((1<<24)*self.gate))/(1<<24)
        self.h_edges=[(i,j) for i,j in self.edges if i<9]
        with (p.OUT/"bridge-pressure-probe.dos3.csv").open() as s:
            self.dos=[(int(r["energy"]),int(r["magnetization"]),int(r["count"])) for r in csv.DictReader(s)]
        assert sum(c for e,m,c in self.dos)==2**27
        weighted=[(c*p.T**(54-e),m) for e,m,c in self.dos]
        self.z=sum(c for c,m in weighted)
        self.m2=sum(c*m*m for c,m in weighted)/self.z
        self.binder=3-sum(c*m**4 for c,m in weighted)/(self.z*self.m2**2)
        self.amplitudes={bits:[p.floor_int(arb(2)**bits*p.T**q) for q in range(55)]
                         for bits in (40,52)}
        # Direct transfer gives the Gibbs law of the three original nine-spin slices.
        s=np.arange(512,dtype=np.int32)
        h=sum(((s>>i)^(s>>j))&1 for i,j in self.h_edges)
        u=float(p.T**2)
        init=u**h
        vertical=u**np.bitwise_count((s[:,None]^s[None,:]).astype(np.uint32))
        transition=vertical*init[None,:]
        last_weight=transition.sum(axis=1)
        middle_weight=transition@last_weight
        def cdf(x):
            v=np.cumsum(x,axis=-1)
            return v/v[...,-1,None]
        self.first_cdf=cdf(init*middle_weight)
        self.middle_cdf=cdf(transition*last_weight)
        self.last_cdf=cdf(transition)
        assert abs((init@middle_weight)/float(self.z)-1)<5e-13

    def sample(self,rng,batch):
        first=np.searchsorted(self.first_cdf,rng.random(batch))
        middle=(self.middle_cdf[first]<rng.random((batch,1))).sum(axis=1)
        last=(self.last_cdf[middle]<rng.random((batch,1))).sum(axis=1)
        return (first | (middle<<9) | (last<<18)).astype(np.uint32)

    @functools.cache
    def cut_z(self,mask,source=0):
        weight=self.p.T**2
        values=None
        for layer in range(3):
            b=(mask>>(9*layer))&511
            mark=source>>(9*layer)&511
            edges=[(i,j) for i,j in self.h_edges if ((b>>i)^(b>>j))&1==0]
            intr=[(-1 if (s&mark).bit_count()%2 else 1)*weight**sum(((s>>i)^(s>>j))&1 for i,j in edges)
                  for s in range(512)]
            if values is None:
                values=intr;continue
            previous=mask>>(9*(layer-1))&511
            for i in range(9):
                bit=1<<i; off=arb(1) if (previous^b)&bit else weight
                for s in range(512):
                    if not s&bit:
                        t=s|bit
                        values[s],values[t]=values[s]+off*values[t],off*values[s]+values[t]
            values=[a*b for a,b in zip(values,intr)]
        return sum(values)

    def cut_ratio(self,mask):
        cut=sum(((mask>>i)^(mask>>j))&1 for i,j in self.edges)
        return self.p.T**cut*self.cut_z(mask)/self.z

    def cut_statistics(self,mask):
        # Keep M on the complement only. The internal coupling of the deleted set cancels.
        v=None;w=self.p.T**2
        for layer in range(3):
            b=mask>>(9*layer)&511
            edges=[(i,j) for i,j in self.h_edges if ((b>>i)^(b>>j))&1==0]
            intr=[w**sum(((s>>i)^(s>>j))&1 for i,j in edges) for s in range(512)]
            m=[(511^b).bit_count()-2*(s&(511^b)).bit_count() for s in range(512)]
            if v is None:
                v=[[x*(y**k) for x,y in zip(intr,m)] for k in range(3)]
                continue
            previous=mask>>(9*(layer-1))&511
            for moment in v:
                for i in range(9):
                    bit=1<<i;off=arb(1) if (previous^b)&bit else w
                    for s in range(512):
                        if not s&bit:
                            t=s|bit
                            moment[s],moment[t]=moment[s]+off*moment[t],off*moment[s]+moment[t]
            v=[[intr[s]*sum(math.comb(k,j)*m[s]**(k-j)*v[j][s] for j in range(k+1))
                for s in range(512)] for k in range(3)]
        cut=sum(((mask>>i)^(mask>>j))&1 for i,j in self.edges)
        factor=self.p.T**cut/self.z
        return factor*sum(v[0]),factor*sum(v[2])

    def corr(self,i,j,mask=0):
        return self.cut_z(mask,1<<i|1<<j)/self.cut_z(mask)


def measure_cube(p,helper):
    g=Cube(p)
    assert (g.cut_z(0)-g.z).contains(0)
    poly=[sum(c*p.T**((54+e)//2) for e,m,c in g.dos if (27-m)//2==k) for k in range(28)]
    def checker(a):
        value=arb(0)
        for coeff in reversed(poly):value=coeff-a*value
        return value
    lo=arb(0);hi=arb(14)/100
    for _ in range(48):
        mid=(lo+hi)/2
        if checker(mid)>0:lo=mid
        else:hi=mid
    center=p.floor_int(lo*p.DEN)
    points=dict(localgate=p.floor_int(((g.eps*95/100).atanh()/2).tanh()*p.DEN),
        local95=p.floor_int((g.gate.atanh()*95/100).tanh()*p.DEN),
        near99=p.floor_int((lo.atanh()*99/100).tanh()*p.DEN),
        threshold_low=center-512,threshold_high=center+512)
    plan=[("spectrum",0,0)]+[(name,direction,k) for name,k in points.items()
                             for direction in ([-1] if name=="threshold_low" else [-1,1])]
    archive=p.OUT/"parallel-filter-probe.cube-certificate.csv"
    if helper is not None:
        text=[]
        for label,sgn,k in plan:
            levels=g.amplitudes[40 if sgn==0 else 52]
            if sgn==0:
                # All butterfly partial sums are signed sums over subsets of half the cube.
                exact_sum=sum(c*levels[(54-e)//2] for e,m,c in g.dos)//2
                assert exact_sum<1<<62
            else:assert (1+k/p.DEN)**27*2**52+10000<2**62
            text.append(" ".join(map(str,[label,sgn,k]+levels)))
        result=subprocess.run([str(helper.resolve())],input="\n".join(text)+"\n",
                              capture_output=True,check=True,text=True)
        archive.write_text(result.stdout)
    records={}
    for line in archive.read_text().splitlines():
        label,sgn,k,small,wit,other,mx,*grams=line.split(',')
        ss=[]
        for entry in grams:
            a,b,c=map(int,entry.split(':')); ss.append(a+(b<<32)+(c<<64))
        assert len(ss)==28
        records[label,int(sgn)]=(int(k),int(small),int(wit),int(other),int(mx),ss)
    assert {(label,sgn,v[0]) for (label,sgn),v in records.items()}==set(plan)
    def hist(label,sgn):
        k,_,_,_,_,ss=records[label,sgn]
        err=p.rounding(g,k)
        out=[]
        for j,v in enumerate(ss):
            if j%2:
                c=math.comb(27,(27-j)//2)
                out.append(p.ball(arb(v),2*err*(c*arb(v)).sqrt()+c*err**2)/2**104)
            else:out.append(arb(0))
        return out
    def cert_sign(label):
        k,minval,wit,other,_,_=records[label,-1]
        err=p.rounding(g,k)
        return (arb(minval)-err,arb(minval)+err,arb(other)-err,wit)
    l,_,__,wit=cert_sign("threshold_low")
    _,neg,other,wit2=cert_sign("threshold_high")
    checker_mask=sum(1<<i for i,x in enumerate(g.xyz) if sum(x)%2)
    assert l>0 and neg<0 and wit==wit2==checker_mask and other>2*(-cert_sign("threshold_high")[0])
    selo,sehi=p.checker_zero(poly,points["threshold_low"],points["threshold_high"])
    sp=records["spectrum",0][-1];total=sum(sp)
    nu=[arb(v)/total for v in sp]
    # Both signed full-cube configurations in each global-spin pair have the same magnitude.
    # ℓ¹ error in normalized squared Walsh coefficients is <=4 times relative input ℓ² error.
    dnu=4*arb(2)**(-40)*((1<<27)/g.z).sqrt()
    eps=g.eps;n=27
    pr=[arb(0) for _ in range(28)]
    for k in range(0,28,2):
        for i in range(n-k+1):
            a=math.comb(n-k,i)*eps**i*(1-eps)**(n-k-i)
            for j in range(k+1):
                pr[i+j]+=nu[k]*a*math.comb(k,j)*(-eps)**j*(1+eps)**(k-j)
    pr=[p.ball(prob,dnu*math.comb(n,m)*eps**m*(1+eps)**(n-m)) for m,prob in enumerate(pr)]
    pr[-1]=eps**n
    assert all(z>0 for z in pr) and sum(pr).contains(1)
    mean=sum(j*a for j,a in enumerate(pr));var=sum(j*j*a for j,a in enumerate(pr))-mean**2
    # Under cubic symmetry a site is specified by its number of noncentral coordinates.
    types={}
    for i,xyz in enumerate(g.xyz):types.setdefault(sum(a!=1 for a in xyz),[]).append(i)
    assert (mean-eps*sum(len(c)*g.cut_ratio(1<<c[0]) for c in types.values())).contains(0)
    pressure=[];field=[]
    mom=lambda x:sum(w*x**m for m,w in enumerate(pr))
    for name,stage in (("localgate","gate95"),("local95","local95"),("near99","amplitude99")):
        k=points[name];a=arb(k)/p.DEN;s=a.atanh();gamma=2*a/(1+a**2)
        hp,hm=hist(name,1),hist(name,-1);assert cert_sign(name)[0]>0
        # z/2 is the unfiltered squared norm on the representative half-cube.
        A=(sum(hp).log()+sum(hm).log())/2-(g.z/2).log()-n*(1-a**2).log()
        zp,zm=mom(1+gamma/eps),mom(1-gamma/eps)
        Ar=-n*(1-gamma**2).log()/2+(zp.log()+zm.log())/2
        assert (A-Ar).contains(0)
        ep,_,_=p.proxy(hp);em,order,ratio=p.proxy(hm)
        vp,vm=ep/g.m2,em/g.m2;v=2*vp*vm/(vp+vm)
        d=p.binder_bound(v,A)
        assert d<g.binder
        row=dict(graph=g.name,stage=stage,p=k,a=p.val(a),s=p.val(s),gamma=p.val(gamma),
            positive_amplitude=1,positive_step_readout=int(gamma<eps),A=p.val(A),Vplus=p.val(vp),Vminus=p.val(vm),
            v_one=p.val(2*vp),v_scalar=p.val(v),d_scalar=p.val(d),order_minus=order,
            max_minus_moment_ratio=p.val(ratio),ess_plus=p.val(zp**2/mom((1+gamma/eps)**2)),
            ess_minus=p.val(zm**2/mom((1-gamma/eps)**2)),avg_sign_minus=p.val(zm/mom(abs(1-gamma/eps))),
            binder=p.val(g.binder))
        for key,x in [('A',A),('Vplus',vp),('Vminus',vm),('v_scalar',v),('d_scalar',d)]:
            row[key+'_lo'],row[key+'_hi']=p.bounds(x)
        row['A_M_lo'],row['A_M_hi']=p.bounds(Ar)
        pressure.append(row)
        field.extend(p.magnetic_pressures(g,hp,hm,A,stage))
    vlim=p.raw_moments(hist("threshold_high",1),1)[0]/g.m2
    assert 2*vlim>1
    graph=dict(graph=g.name,n=27,edges=54,delta=6,epsilon=p.val(eps),
        strict_gate_s=p.val(eps.atanh()/2),local_bridge_s=p.val(g.gate.atanh()),
        a_positive_num=points['threshold_low'],a_negative_num=points['threshold_high'],a_den=p.DEN,
        first_sign_lo=p.bounds((arb(points['threshold_low'])/p.DEN).atanh())[0],
        first_sign_hi=p.bounds((arb(points['threshold_high'])/p.DEN).atanh())[1],
        first_zero_lo=selo,first_zero_hi=sehi,
        checker_witness=hex(wit),other_amplitudes_positive_upper=1,positive_variance_at_sign_upper_lo=p.bounds(vlim)[0],
        V_original=p.val(g.m2),binder=p.val(g.binder),M_mean=p.val(mean),M_variance=p.val(var),M0=p.val(pr[0]),
        M_all=p.val(pr[-1]),site_orbits=" | ".join(" ".join(map(str,c)) for c in types.values()))
    counts,cal=p.physical_gate(g,pr,points["localgate"])
    flip=[dict(graph=g.name,M=j,prob=p.val(a),prob_lo=p.bounds(a)[0],prob_hi=p.bounds(a)[1],empirical=int(counts[j]))
          for j,a in enumerate(pr)]
    i,j,k,l=g.star
    theta=p.J.tanh();star=sum(1<<v for v in g.star)
    a=arb(points["localgate"])/p.DEN;gamma=2*a/(1+a**2)
    contact_a=sum(g.cut_ratio(1<<i|1<<a)*theta*(g.corr(b,d)-g.corr(b,d,1<<i|1<<a))
                  for a,b,d in ((j,k,l),(k,j,l),(l,j,k)))
    h=g.cut_ratio(star);contact_b=-h*theta**3;e=g.cut_ratio(1<<i|1<<j)
    k0=-g.cut_z(0,star)/g.z+sum(g.corr(i,a)*g.corr(b,d) for a,b,d in ((j,k,l),(k,j,l),(l,j,k)))
    contact=dict(graph=g.name,s=p.val(a.atanh()),centre=i,neighbor=j,star=" ".join(map(str,g.star)),
                 p_pair=p.val(e),p_star=p.val(h),pair_flip=p.val(eps**2*e),star_flip=p.val(eps**4*h),
                 excess_joint=p.val(eps**2*(e-g.cut_ratio(1<<i)*g.cut_ratio(1<<j))),
                 contact_A=p.val(contact_a),contact_B=p.val(contact_b),original_connected_gap=p.val(k0),
                 calibrated_bridge_increment=p.val(gamma**2*contact_a+gamma**4*contact_b))
    print("3x3x3",graph['first_sign_lo'],graph['first_sign_hi'],"physical one-step lower",pressure[0]['d_scalar'],flush=True)
    return dict(graph=graph,pressure=pressure,field=field,contact=contact,flip=flip,curvature=p.gate_curvature(g),
                gate=cal,conditional=p.conditional_contact(g))
