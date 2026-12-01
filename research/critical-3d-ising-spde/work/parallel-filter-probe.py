# /// script
# dependencies = ["numpy>=2", "python-flint"]
# ///
"""Finite free-lattice filter, one-step gate, and connected two-current capture."""
import csv
import argparse
import itertools
import math
import os
import runpy
import sys
from pathlib import Path

for name in ("OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"
from flint import arb, ctx
import numpy as np

ctx.prec = 224
OUT = Path(__file__).resolve().parents[1] / "output"
J = arb(221654626) / 10**9
T = (-J).exp()
K = J.exp().acosh()
SCALE = 1 << 48
DEN = 1 << 30
SHAPES = [(2,2,2), (2,2,3), (2,2,4), (2,3,3), "core19"]


def val(x):
    return float(x.mid()) if isinstance(x,arb) else x


def bounds(x):
    if x.is_zero():return (0.,0.)
    return (math.nextafter(float(x.lower()),-math.inf), math.nextafter(float(x.upper()),math.inf))


def ball(center, radius):
    return center + arb(0,radius.abs_upper())


def floor_int(x):
    a=x.floor().unique_fmpz()
    assert a is not None, x
    return int(a)


def write(name,rows):
    keys=list(dict.fromkeys(k for row in rows for k in row))
    with (OUT/f"parallel-filter-probe.{name}.csv").open("w", newline="") as stream:
        out=csv.DictWriter(stream,fieldnames=keys,lineterminator="\n")
        out.writeheader(); out.writerows(rows)


def fw(a):
    a=a.copy()
    step=1
    while step<len(a):
        b=a.reshape(-1,2,step)
        left=b[:,0].copy()
        b[:,0]+=b[:,1]
        b[:,1]=left-b[:,1]
        step*=2
    return a


class Graph:
    def __init__(self,shape):
        self.name="core19" if shape=="core19" else "x".join(map(str,shape))
        if shape=="core19":
            self.xyz=[x for x in itertools.product(range(-1,2),repeat=3) if sum(map(abs,x))<=2]
        else:
            self.xyz=list(itertools.product(*(range(v) for v in shape)))
        self.n=len(self.xyz); self.full=(1<<self.n)-1
        self.edges=[(i,j) for i,x in enumerate(self.xyz) for j,y in enumerate(self.xyz[:i])
                    if sum(abs(a-b) for a,b in zip(x,y))==1]
        self.nb=[[] for _ in self.xyz]
        self.adj=[0]*self.n
        for i,j in self.edges:
            self.nb[i].append(j); self.nb[j].append(i)
            self.adj[i]|=1<<j; self.adj[j]|=1<<i
        self.e=len(self.edges); self.delta=max(map(len,self.nb))
        self.states=np.arange(1<<self.n,dtype=np.uint32)
        self.pop=np.bitwise_count(self.states).astype(np.int32)
        self.m=self.n-2*self.pop
        self.q=np.zeros(len(self.states),dtype=np.uint8)
        for i,j in self.edges: self.q+=(((self.states>>i)^(self.states>>j))&1).astype(np.uint8)
        self.checker=sum(1<<i for i,x in enumerate(self.xyz) if sum(x)%2)
        self.weights=[T**k for k in range(2*self.e+1)]
        self.amp=np.array([floor_int(SCALE*self.weights[k]) for k in range(self.e+1)],np.int64)[self.q]
        self.z=sum(int(c)*self.weights[2*k] for k,c in enumerate(np.bincount(self.q)))
        self.gate=(-self.delta*K).exp()
        self.eps=arb(floor_int((1<<24)*self.gate))/(1<<24)
        self.centre=max(range(self.n),key=lambda v:(len(self.nb[v]),-v))
        self.neighbor=max(self.nb[self.centre],key=lambda v:(len(self.nb[v]),-v))
        self.star=[self.centre]+[self.neighbor]+sorted(set(self.nb[self.centre])-{self.neighbor})[:2]
        if shape=="core19":
            orbit_key=lambda v:tuple(sorted(map(abs,v)))
        else:
            orbit_key=lambda v:tuple(sorted((width,min(x,width-1-x)) for width,x in zip(shape,v)))
        classes={}
        for i,x in enumerate(self.xyz):classes.setdefault(orbit_key(x),[]).append(i)
        self.orbits=list(classes.values())
        self.orbit_m=np.array([len(c)-2*np.bitwise_count(self.states&sum(1<<i for i in c)).astype(np.int16)
                               for c in self.orbits],dtype=np.int16)
        self.m2=self.spins_moment(self.m**2)
        self.binder=3-self.spins_moment(self.m.astype(np.int64)**4)/self.m2**2

    def spins_moment(self,payload):
        # payloads used here are integers; signed sums have absolute sum below 2^53.
        counts=np.bincount(self.q,weights=payload)
        return sum(int(c)*self.weights[2*k] for k,c in enumerate(counts))/self.z

    def cut_ratio(self,mask):
        energies=self.q.astype(np.int16)+self.q[self.states^mask]
        return sum(int(c)*self.weights[k] for k,c in enumerate(np.bincount(energies)))/self.z

    def cut_statistics(self,mask):
        energies=self.q.astype(np.int16)+self.q[self.states^mask]
        rest=(self.m-mask.bit_count()+2*np.bitwise_count(self.states&mask).astype(np.int32))**2
        z=sum(int(c)*self.weights[k] for k,c in enumerate(np.bincount(energies)))/self.z
        w=sum(int(c)*self.weights[k] for k,c in enumerate(np.bincount(energies,weights=rest)))/self.z
        return z,w

    def corr(self,i,j,deleted=0):
        if not deleted:
            prod=1-2*(((self.states>>i)^(self.states>>j))&1).astype(np.int32)
            return self.spins_moment(prod)
        edges=[(a,b) for a,b in self.edges if not deleted&(1<<a|1<<b)]
        q=np.zeros(len(self.states),np.uint8)
        for a,b in edges:q+=(((self.states>>a)^(self.states>>b))&1).astype(np.uint8)
        prod=1-2*(((self.states>>i)^(self.states>>j))&1).astype(np.int32)
        z=sum(int(c)*self.weights[2*k] for k,c in enumerate(np.bincount(q)))
        return sum(int(c)*self.weights[2*k] for k,c in enumerate(np.bincount(q,weights=prod)))/z


def spectral(g):
    # Integer Walsh transform of every energy level. All dot products are exact in binary64:
    # by Parseval the sum of absolute products is at most 2^(2n), here n <= 19.
    coeff=np.array([fw((g.q==j).astype(np.int32)) for j in range(g.e+1)],dtype=np.int32).T
    nu=[]
    for k in range(g.n+1):
        a=coeff[g.pop==k].astype(np.float64)
        gram=np.rint(a.T@a).astype(np.int64)
        poly=np.zeros(2*g.e+1,dtype=np.int64)
        for i,v in enumerate(gram): poly[i:i+len(v)]+=v
        x=sum(int(c)*g.weights[j] for j,c in enumerate(poly) if c)/((1<<g.n)*g.z)
        if k%2: assert x.is_zero()
        assert x.is_zero() or x>0
        nu.append(x)
    assert sum(nu).contains(1)
    return nu


def flip_histogram(g,nu):
    n=g.n;eps=g.eps
    probs=[arb(0) for _ in range(n+1)]
    for k in range(n+1):
        for i in range(n-k+1):
            first=math.comb(n-k,i)*eps**i*(1-eps)**(n-k-i)
            for j in range(k+1):
                probs[i+j]+=nu[k]*first*math.comb(k,j)*(-eps)**j*(1+eps)**(k-j)
    assert all(p>0 for p in probs)
    assert sum(probs).contains(1) and (probs[-1]-eps**n).contains(0)
    mean=sum(j*p for j,p in enumerate(probs))
    assert (mean-eps*sum(g.cut_ratio(1<<i) for i in range(n))).contains(0)
    var=sum(j*j*p for j,p in enumerate(probs))-mean**2
    return probs,mean,var


def transform(g,p,sgn):
    # floor(p*x/2^30) without overflow, including negative x.
    a=float(p)/DEN
    assert (1+a)**g.n*SCALE+1e5<2**62
    arr=g.amp.copy()
    bit=1
    while bit<len(arr):
        v=arr.reshape(-1,2,bit); left=v[:,0].copy(); right=v[:,1].copy()
        def product(x):
            return (x>>30)*p+(((x&(DEN-1))*p)>>30)
        v[:,0]=left+sgn*product(right); v[:,1]=right+sgn*product(left)
        bit*=2
    return arr


def rounding(g,p):
    a=arb(p)/DEN
    # absolute errors in units of 2^-48, initial floor and one new floor per butterfly
    return (1+a)**g.n+sum((1+a)**k for k in range(g.n))


def sign_boundary(g):
    weights=np.exp(-float(J)*g.q.astype(float))
    hat=fw(weights)/len(weights)
    def positive(a):
        return fw(hat*((1+a)/(1-a))**g.pop).min()>0
    lo,hi=0.,.3
    assert not positive(hi)
    for _ in range(30):
        mid=(lo+hi)/2
        if positive(mid):lo=mid
        else:hi=mid
    center=round((lo+hi)/2*DEN);gap=24
    while True:
        short,long=center-gap,center+gap
        v=transform(g,short,-1);w=transform(g,long,-1)
        dv,dw=rounding(g,short),rounding(g,long)
        if int(v.min())>dv and int(w.min()) < -dw:
            break
        gap*=2
        if gap>1<<18:raise ArithmeticError(g.name)
    witness=int(w.argmin())
    assert witness in (g.checker,g.full^g.checker)
    other=np.ones(len(v),dtype=bool); other[[g.checker,g.full^g.checker]]=False
    return short,long,witness,int(w[other].min())-dw>2*(dw-int(w.min()))


def checker_zero(coeff,low,high):
    def value(a):
        out=arb(0)
        for term in reversed(coeff):out=term-a*out
        return out
    low,high=arb(low)/DEN,arb(high)/DEN
    assert value(low)>0 and value(high)<0
    for _ in range(72):
        mid=(low+high)/2
        if value(mid)>0:low=mid
        else:
            assert value(mid)<0
            high=mid
    return bounds(low.atanh())[0],bounds(high.atanh())[1]


def grouped_product(g,arr,other,labels,err,err_other):
    # The two arrays include their signs. Absolute partial sums of 15-bit limb products
    # fit in 2^49, so even the positive/negative binary64 histogram sums are exact.
    mag1=np.abs(arr);mag2=np.abs(other)
    limbs1=[];limbs2=[]
    for power in range(0,64,15):
        l=(mag1>>power)&32767; r=(mag2>>power)&32767
        if np.any(l):limbs1.append((power,l))
        if np.any(r):limbs2.append((power,r))
    neg=(arr<0)^(other<0)
    hist=[0]*(int(labels.max())+1)
    for i,l in limbs1:
        for j,r in limbs2:
            if arr is other and i>j:continue
            products=l*r
            if neg.any():products=np.where(neg,-products,products)
            bucket=np.bincount(labels,weights=products,minlength=len(hist))
            shift=i+j+int(arr is other and i!=j)
            for n,x in enumerate(bucket):hist[n]+=int(x)<<shift
    cells=np.bincount(labels,minlength=len(hist))
    if arr is other:
        return [ball(arb(w),2*err*(int(c)*arb(w)).sqrt()+int(c)*err**2)/SCALE**2
                if c else arb(0) for w,c in zip(hist,cells)]
    error=err*int(mag2.max())+err_other*int(mag1.max())+err*err_other
    return [ball(arb(w),int(c)*error)/SCALE**2 if c else arb(0)
            for w,c in zip(hist,cells)]


def raw_moments(hist,kmax):
    z=sum(hist)
    return [sum(w*int(j)**(2*k) for j,w in enumerate(hist) if not w.is_zero())/z for k in range(1,kmax+1)]


def proxy(hist):
    # A finite moment test dominates the MGF on every real field.
    second=raw_moments(hist,1)[0];limit=len(hist)-1
    kmax=int(math.ceil(limit**2/(2*float(second.lower()))))+1
    ms=raw_moments(hist,kmax)
    assert (2*kmax+1)*second>limit**2
    max_ratio=arb(0)
    for k,m in enumerate(ms[1:],2):
        ratio=m/(math.prod(range(1,2*k,2))*second**k)
        if float(ratio.upper())>float(max_ratio.upper()):max_ratio=ratio
    assert max_ratio<1, (max_ratio,kmax)
    return second,kmax,max_ratio


def orbit_split(g,plus,minus):
    # Used only to pick feasible weights; subsequent energy and moment tests certify them.
    stats=[]
    for amp in (plus,minus):
        w=amp.astype(np.float64)**2; w/=w.sum()
        stats.append((g.orbit_m*w)@g.orbit_m.T)
    v,w=stats
    delta=np.linalg.solve(v+w,(w-v)@np.ones(len(v)))
    return np.clip(np.rint(256*delta),-255,255).astype(np.int32)


def binder_bound(v,A):
    if v<1:
        u=1-v
        polynomial=sum(u**k/k for k in range(2,20))
        tail=u**20/(20*(1-u))
        return 3*ball(polynomial,tail)/A
    return arb(0)


def gate_curvature(g):
    mins=[min(x[i] for x in g.xyz) for i in range(3)]
    maxs=[max(x[i] for x in g.xyz) for i in range(3)]
    size=[b-a for a,b in zip(mins,maxs)]
    index={x:i for i,x in enumerate(g.xyz)}; permutations=[]
    for axes in itertools.permutations(range(3)):
        if [size[i] for i in axes]!=size:continue
        for rev in itertools.product((False,True),repeat=3):
            permutations.append([index[tuple(mins[j]+(maxs[a]-x[a] if rev[j] else x[a]-mins[a])
                            for j,a in enumerate(axes))] for x in g.xyz])
    f=[];u=[]
    for k in (1,2):
        grouped={}
        for sites in itertools.combinations(range(g.n),k):
            code=min(sum(1<<perm[i] for i in sites) for perm in permutations)
            grouped[code]=grouped.get(code,0)+math.factorial(k)
        z=m=arb(0)
        for code,count in grouped.items():
            ratio,rest=g.cut_statistics(code)
            z+=count*ratio;m+=count*(rest+k*ratio)/g.m2
        f.append(z);u.append(m)
    c1=u[0]-f[0];c2=(u[1]-f[1])/2-f[0]*c1+g.n/g.m2-1
    gain=c1**2-c2; cost=(g.n+f[1]-f[0]**2)/2
    coef=3*gain**2/(2*cost) if gain>0 else arb(0)
    return dict(graph=g.name,flip_1_over_eps=val(f[0]),flip_2_over_eps2=val(f[1]),
        mixed_1_over_eps=val(u[0]),mixed_2_over_eps2=val(u[1]),C1=val(c1),C2=val(c2),
        quadratic_variance_gain=val(gain),gain_lo=bounds(gain)[0],gain_hi=bounds(gain)[1],
        quadratic_affinity_cost=val(cost),binder_lower_over_gamma2=val(coef))


def magnetic_pressures(g,hp,hm,A,stage):
    # Every displayed split is feasible. The mass histograms then certify the bound.
    vals=np.arange(len(hp))/math.sqrt(float(g.m2))
    prob=[]
    for h in (hp,hm):
        c=np.array([float(w) for w in h]);prob.append(c/c.sum())
    def slope(w,x):
        return np.dot(w,vals*np.sinh(x*vals))/np.dot(w,np.cosh(x*vals))
    def pressure(h,x):
        return (sum(w*(x*j/g.m2.sqrt()).cosh() for j,w in enumerate(h))/sum(h)).log()
    rows=[]
    for x in (1,2,3,4,6,8):
        lo,hi=0.,2.
        for _ in range(28):
            mid=(lo+hi)/2
            if slope(prob[0],x*mid)<slope(prob[1],x*(2-mid)):lo=mid
            else:hi=mid
        split=round(4096*(lo+hi)/2);t=arb(split)/4096
        plus=pressure(hp,x*t);minus=pressure(hm,x*(2-t))
        U=A+(plus+minus)/2
        left,right=arb(0),arb(2)
        if 2*U<x*x:
            for _ in range(41):
                d=(left+right)/2
                if 3*(1+d*x*x/6).log()/d > U:left=d
                else:right=d
        else:right=arb(0)
        assert left<g.binder
        rows.append(dict(graph=g.name,stage=stage,x=x,positive_source_numerator=split,
            source_denominator=4096,Pplus_unscaled=val(pressure(hp,arb(x))),
            Pminus_unscaled=val(pressure(hm,arb(x))),Pplus_split=val(plus),Pminus_split=val(minus),
            original_pressure_upper=bounds(U)[1],d_finite_lower=max(0,bounds(left)[0])))
    return rows


def endpoints(g,p,probs,stage):
    a=arb(p)/DEN;s=a.atanh();gamma=2*a/(1+a**2);eps=g.eps
    plus=transform(g,p,1);minus=transform(g,p,-1)
    err=rounding(g,p)
    labels=np.abs(g.m)
    hp=grouped_product(g,plus,plus,labels,err,err)
    hm=grouped_product(g,minus,minus,labels,err,err)
    eta=grouped_product(g,plus,minus,labels,err,err)
    A=(sum(hp).log()+sum(hm).log())/2-g.z.log()-g.n*(1-a**2).log()
    mom=lambda q:sum(w*q**m for m,w in enumerate(probs))
    zp,zm=mom(1+gamma/eps),mom(1-gamma/eps)
    Aflip=-g.n*(1-gamma**2).log()/2+(zp.log()+zm.log())/2
    assert (A-Aflip).contains(0)
    ep,kk,rp=proxy(hp);em,kl,rm=proxy(hm)
    vp,vm=ep/g.m2,em/g.m2
    harmonic=2*vp*vm/(vp+vm)
    uniform=binder_bound(harmonic,Aflip)
    delta=orbit_split(g,plus,minus)
    if len(delta)==1:
        split=harmonic; split_bound=uniform
    else:
        m_orb=[]
        for amp,weights in ((plus,256+delta),(minus,256-delta)):
            wm=np.abs(weights@g.orbit_m.astype(np.int32))
            unique,inds=np.unique(wm,return_inverse=True)
            hist=grouped_product(g,amp,amp,inds,err,err)
            # Actual support is sparse; avoid allocating by the quantized weights.
            z=sum(hist)
            ms=lambda k:sum(w*int(j)**(2*k) for j,w in zip(unique,hist))/z
            m2=ms(1);bound=int(unique[-1])**2
            end=math.ceil(bound/(2*float(m2.lower())))+1
            assert (2*end+1)*m2 > bound
            assert all(ms(k)<math.prod(range(1,2*k,2))*m2**k for k in range(2,end+1))
            m_orb.append(m2/(256**2*g.m2))
        split=sum(m_orb)/2;split_bound=binder_bound(split,Aflip)
    pos=bool(int(minus.min())>err)
    bridge_var=bridge_binder=''
    if pos:
        et2,et4=raw_moments(eta,2)
        bridge_var=val(et2/g.m2);bridge_binder=val(3-et4/et2**2)
    sign=zm/mom(abs(1-gamma/eps))
    weights_p=zp**2/mom((1+gamma/eps)**2)
    weights_m=zm**2/mom((1-gamma/eps)**2)
    if pos and split<1: assert split_bound<g.binder
    row=dict(graph=g.name,stage=stage,p=p,a=val(a),s=val(s),gamma=val(gamma),
        positive_amplitude=int(pos),positive_step_readout=int(gamma<eps),A=val(Aflip),
        Vplus=val(vp),Vminus=val(vm),v_one=val(2*vp),v_scalar=val(harmonic),
        d_scalar=val(uniform),v_spatial=val(split),d_spatial=val(split_bound),
        split_delta_over_256=" ".join(map(str,delta)),order_minus=kl,
        max_minus_moment_ratio=val(rm),ess_plus=val(weights_p),ess_minus=val(weights_m),
        avg_sign_minus=val(sign),bridge_V=bridge_var,bridge_binder=bridge_binder,
        binder=val(g.binder))
    for key,x in [('A',Aflip),('Vplus',vp),('Vminus',vm),('v_scalar',harmonic),
                  ('d_scalar',uniform),('v_spatial',split),('d_spatial',split_bound)]:
        row[key+'_lo'],row[key+'_hi']=bounds(x)
    return row,plus,minus,err,magnetic_pressures(g,hp,hm,Aflip,stage)


def local_contact(g,p,plus,minus,err):
    i,j,k,l=g.star
    gamma=2*(arb(p)/DEN)/(1+(arb(p)/DEN)**2)
    labels=((g.states>>i)^(g.states>>j)^(g.states>>k)^(g.states>>l))&1
    def eta(spins):
        mark=np.zeros(len(g.states),np.uint32)
        for v in spins:mark^=g.states>>v
        hist=grouped_product(g,plus,minus,mark&1,err,err)
        return (hist[0]-hist[1])/sum(hist)
    c=(1-gamma**2)**(-arb(1)/2)
    four0=g.spins_moment(1-2*labels.astype(np.int32))
    fourv=eta(g.star)/c**4
    k0=-four0; kbridge=-fourv
    for a,b in [(j,(k,l)),(k,(j,l)),(l,(j,k))]:
        x,y=b
        k0+=g.corr(i,a)*g.corr(x,y)
        kbridge+=eta([i,a])*eta([x,y])/c**4
    theta=J.tanh()
    A=sum(g.cut_ratio(1<<i|1<<a)*theta*(g.corr(b,d)-g.corr(b,d,1<<i|1<<a))
          for a,b,d in [(j,k,l),(k,j,l),(l,j,k)])
    sm=sum(1<<a for a in g.star)
    B=-g.cut_ratio(sm)*theta**3
    assert (kbridge-k0-gamma**2*A-gamma**4*B).contains(0)
    e=1<<i|1<<j
    return dict(graph=g.name,s=val((arb(p)/DEN).atanh()),centre=i,neighbor=j,
        star=" ".join(map(str,g.star)),p_pair=val(g.cut_ratio(e)),p_star=val(g.cut_ratio(sm)),
        pair_flip=val(g.eps**2*g.cut_ratio(e)),star_flip=val(g.eps**4*g.cut_ratio(sm)),
        excess_joint=val(g.eps**2*(g.cut_ratio(e)-g.cut_ratio(1<<i)*g.cut_ratio(1<<j))),
        contact_A=val(A),contact_B=val(B),original_connected_gap=val(k0),
        calibrated_bridge_increment=val(gamma**2*A+gamma**4*B))


def physical_gate(g,probs,p,draws=262144):
    # Independent equilibrium inputs and actual conditional edge and site coins.
    rng=np.random.Generator(np.random.PCG64(0x5c109bef+g.n))
    cumulative=None if hasattr(g,"sample") else np.cumsum(np.exp(-2*float(J)*g.q))
    eps,k=float(g.eps),float(K)
    i,j=g.centre,g.neighbor
    count=np.zeros(g.n+1,np.int64); pair_hit=star_hit=pair_sign=0
    joint=np.zeros((g.n+1,g.n+1),np.int64)
    for _ in range(draws//4096):
        if cumulative is None:
            states=g.sample(rng,4096)
        else:
            states=np.searchsorted(cumulative,rng.random(4096)*cumulative[-1]).astype(np.uint32)
        ising=(1-2*((states[:,None]>>np.arange(g.n,dtype=np.uint32))&1).astype(np.int8))
        halves=[]
        for _ in range(2):
            field=np.zeros_like(ising)
            for a,b in g.edges:
                prob=.5+.25*math.tanh(k)*(ising[:,a]+ising[:,b])
                bond=2*(rng.random(len(states))<prob).astype(np.int8)-1
                field[:,a]+=bond;field[:,b]+=bond
            halves.append(np.exp(-k*field*ising))
        flip=rng.random(ising.shape)<eps*(halves[0]+halves[1])/2
        number=flip.sum(axis=1)
        count+=np.bincount(number,minlength=g.n+1)
        cell=number*(g.n+1)+np.abs(ising.sum(axis=1))
        joint+=np.bincount(cell,minlength=(g.n+1)**2).reshape(joint.shape)
        pair=flip[:,i]&flip[:,j]
        pair_hit+=pair.sum();pair_sign+=(ising[pair,i]*ising[pair,j]).sum()
        star_hit+=np.all(flip[:,g.star],axis=1).sum()
    a=arb(p)/DEN;gamma=2*a/(1+a**2)
    t1,t2=1+gamma/g.eps,1-gamma/g.eps
    z=lambda t:sum(w*t**m for m,w in enumerate(probs))
    zp,zm=z(t1),z(t2)
    A=-g.n*(1-gamma**2).log()/2+(zp.log()+zm.log())/2
    se=((z(t1**2)/zp**2+z(t2**2)/zm**2+2*z(t1*t2)/(zp*zm)-4)/(4*draws)).sqrt()
    moments=[sum(int(c)*float(t)**m for m,c in enumerate(count))/draws for t in (t1,t2)]
    Ahat=-g.n*math.log1p(-float(gamma)**2)/2+math.log(math.prod(moments))/2
    calibration=dict(graph=g.name,n=draws,epsilon=eps,seed=hex(0x5c109bef+g.n),
        empirical_mean=float(np.dot(np.arange(g.n+1),count))/draws,
        empirical_P0=count[0]/draws,exp_plus_measured=moments[0],exp_plus_exact=val(zp),
        exp_minus_measured=moments[1],exp_minus_exact=val(zm),A_estimate=Ahat,
        A_exact=val(A),A_delta_se=val(se),pair_count=int(pair_hit),pair_equal_minus_unequal=int(pair_sign),
        star_count=int(star_hit))
    # Integrate the independent noisy readout given the old magnetization and flip count.
    m=np.arange(g.n+1);rho=math.sqrt(1-float(gamma)**2);freq=joint/draws
    for x in (1,2):
        field=x/math.sqrt(float(g.m2)); c0=math.cosh(field); d0=rho*math.sinh(field)
        H=((c0+d0)**((g.n+m)/2)*(c0-d0)**((g.n-m)/2)
           +(c0-d0)**((g.n+m)/2)*(c0+d0)**((g.n-m)/2))/2
        for side,t in (("plus",float(t1)),("minus",float(t2))):
            w=(t**m)[:,None]
            z0=np.sum(freq*w);z1=np.sum(freq*w*H)
            calibration[f"P_{side}_{x}"]=math.log(z1/z0)
            calibration[f"P_{side}_{x}_se"]=math.sqrt(np.sum(freq*(w*H/z1-w/z0)**2)/draws)
    return count,calibration


def conditional_contact(g):
    i,j=g.centre,g.neighbor
    incident=[(u,v) for u,v in g.edges if i in (u,v) or j in (u,v)]
    rows=[]
    for state in (0,1<<j):
        spins=[1-2*(state>>a&1) for a in range(g.n)]
        probs=[(1+(K*((spins[a]+spins[b])//2)).tanh())/2 for a,b in incident]
        norm=yi=yj=yij=arb(0)
        for b in range(1<<len(incident)):
            w=arb(1);si=sj=0
            for a,e in enumerate(incident):
                plus=bool(b>>a&1);bit=1 if plus else -1
                w*=probs[a] if plus else 1-probs[a]
                si+=bit*(i in e);sj+=bit*(j in e)
            d=(-K*si*spins[i]).exp();f=(-K*sj*spins[j]).exp()
            norm+=w;yi+=w*d;yj+=w*f;yij+=w*d*f
        cov=g.eps**2*(yij-yi*yj)/2
        ri=(-J*spins[i]*sum(spins[a] for a in g.nb[i])).exp()
        rj=(-J*spins[j]*sum(spins[a] for a in g.nb[j])).exp()
        formula=g.eps**2*ri*rj*((2*J*spins[i]*spins[j]).exp()-1)/2
        assert (yi-ri).contains(0) and (yj-rj).contains(0) and (cov-formula).contains(0) and norm.contains(1)
        rows.append(dict(graph=g.name,state=hex(state),i=i,j=j,edge_sign=spins[i]*spins[j],
                         hidden_edge_assignments=1<<len(incident),pi=val(g.eps*yi),pj=val(g.eps*yj),
                         cov_two_coins=val(cov),joint=val(g.eps**2*(yij+yi*yj)/2)))
    return rows


def current_capture(g):
    # Current weights use normalized spin partition per vertex, not an edge-polynomial gauge.
    n=g.n;full=g.full
    z=[arb(1) for _ in range(full+1)]
    v=[arb(0) for _ in z];f=[arb(0) for _ in z];conn=[arb(0) for _ in z]
    def connected(b):
        seen=b&-b;front=seen
        while front:
            avail=0
            while front:
                root=front&-front;front-=root
                avail|=g.adj[root.bit_length()-1]
            front=avail&b&~seen;seen|=front
        return seen==b
    for b in range(1,full+1):
        size=b.bit_count()
        ed=[(i,j) for i,j in g.edges if b>>i&1 and b>>j&1]
        # E = sum_{q} e^{-2J q}; count once per physical sign configuration on B.
        freq=[[0,0,0] for _ in range(len(ed)+1)]
        s=0
        while True:
            q=sum(((s>>i)^(s>>j))&1 for i,j in ed)
            m=size-2*s.bit_count()
            freq[q][0]+=1;freq[q][1]+=m*m;freq[q][2]+=m**4
            s=(s-b)&b
            if not s:break
        moments=[sum(c[k]*g.weights[2*q] for q,c in enumerate(freq)) for k in range(3)]
        z[b]=moments[0]/(T**len(ed)*(1<<size));v[b]=moments[1]/moments[0]/g.m2
        f[b]=moments[2]/moments[0]/g.m2**2
    assert (v[full]-1).contains(0)
    for b in range(1,full+1):
        if not connected(b):continue
        x=z[b]**2*v[b]
        sub=(b-1)&b
        while sub:
            x-=conn[sub]*z[b^sub]**2;sub=(sub-1)&b
        assert x>0
        conn[b]=x
    rows=[]
    by_size=[[arb(0) for _ in range(7)] for _ in range(n+1)]
    for b,kc in enumerate(conn):
        if not kc>0:continue
        c=b.bit_count();out=full^b
        pi=kc*z[out]**2/z[full]**2
        hit=g.eps**c*z[b]*z[out]/z[full]
        loss=1-v[out]
        fields=(pi,pi*loss,pi*hit,pi*hit*loss,pi/hit,4*pi*loss**2/hit,
                4*pi*(1-2*v[out]+f[out])/hit)
        by_size[c]=[v+w for v,w in zip(by_size[c],fields)]
    total=[sum(r[k] for r in by_size) for k in range(7)]
    assert total[0].contains(1) and (2*total[1]-g.binder).contains(0)
    for k,fields in [(0,total)]+list(enumerate(by_size[1:],1)):
        pi,loss,hit,caught_loss,waiting,rb2,raw2=fields
        rows.append(dict(graph=g.name,root_size=k,root_prob=val(pi),half_Binder_contribution=val(loss),
            capture_prob=val(hit),caught_half_deficit=val(caught_loss),mean_wait_contribution=val(waiting),
            HT_RB_second_moment=val(rb2),HT_raw_second_moment=val(raw2)))
    return rows


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--cube-helper",type=Path,help="rebuild archived 3x3x3 integer transform with this executable")
    args=cli.parse_args()
    graphs=[];pressure=[];flip=[];contacts=[];cal=[];conditional=[];roots=[];field=[];curvature=[]
    for shape in SHAPES:
        g=Graph(shape);nu=spectral(g);pr,mean,var=flip_histogram(g,nu)
        low,high,witness,others=sign_boundary(g)
        sign_lo=(arb(low)/DEN).atanh();sign_hi=(arb(high)/DEN).atanh()
        s_read=g.eps.atanh()/2;s_loc=g.gate.atanh()
        aim=[("common005",arb(1)/200),("gate95",(g.eps*arb(95)/100).atanh()/2),
             ("local95",s_loc*arb(95)/100),("amplitude_half",sign_lo/2),
             ("amplitude90",sign_lo*arb(9)/10),("amplitude99",sign_lo*arb(99)/100)]
        for stage,s in aim:
            p=floor_int(s.tanh()*DEN)
            row,plus,minus,err,field_rows=endpoints(g,p,pr,stage)
            field.extend(field_rows)
            assert row['positive_amplitude']
            pressure.append(row)
            if stage=="gate95":
                contacts.append(local_contact(g,p,plus,minus,err))
                count,calibration=physical_gate(g,pr,p);cal.append(calibration)
        highplus=transform(g,high,1);error=rounding(g,high)
        highhist=grouped_product(g,highplus,highplus,np.abs(g.m),error,error)
        vlim=raw_moments(highhist,1)[0]/g.m2
        assert 2*vlim>1
        bins=np.bincount((g.e+1)*np.bitwise_count(g.states^g.checker).astype(np.int32)+g.q,
                         minlength=(g.n+1)*(g.e+1)).reshape(g.n+1,g.e+1)
        coeff=[sum(int(c)*g.weights[e] for e,c in enumerate(part)) for part in bins]
        assert others
        selo,sehi=checker_zero(coeff,low,high)
        graphs.append(dict(graph=g.name,n=g.n,edges=g.e,delta=g.delta,epsilon=val(g.eps),
            strict_gate_s=val(s_read),local_bridge_s=val(s_loc),a_positive_num=low,a_negative_num=high,
            a_den=DEN,first_sign_lo=bounds(sign_lo)[0],first_sign_hi=bounds(sign_hi)[1],
            first_zero_lo=selo,first_zero_hi=sehi,
            checker_witness=hex(witness),other_amplitudes_positive_upper=int(others),
            positive_variance_at_sign_upper_lo=bounds(vlim)[0],V_original=val(g.m2),binder=val(g.binder),
            M_mean=val(mean),M_variance=val(var),M0=val(pr[0]),M_all=val(pr[-1]),
            site_orbits=" | ".join(" ".join(map(str,c)) for c in g.orbits)))
        for k,p in enumerate(pr):
            blo,bhi=bounds(p)
            flip.append(dict(graph=g.name,M=k,prob=val(p),prob_lo=blo,prob_hi=bhi,empirical=int(count[k])))
        conditional+=conditional_contact(g)
        curvature.append(gate_curvature(g))
        if g.n<=12:roots+=current_capture(g)
        print(g.name,'s*',val(sign_lo),val(sign_hi),'M0',val(pr[0]),flush=True)
    cube=runpy.run_path(str(Path(__file__).with_name("parallel-filter-probe-cube.py")))
    c=cube["measure_cube"](sys.modules[__name__],args.cube_helper)
    graphs.append(c["graph"]);pressure.extend(c["pressure"]);flip.extend(c["flip"])
    contacts.append(c["contact"]);cal.append(c["gate"]);conditional.extend(c["conditional"])
    field.extend(c["field"])
    curvature.append(c["curvature"])
    for name,rows in [('graph',graphs),('pressure',pressure),('flip',flip),('contact',contacts),
                      ('gate',cal),('conditional',conditional),('root',roots),('field',field),('curvature',curvature)]:
        write(name,rows)


if __name__=="__main__":
    main()
