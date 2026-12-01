"""Exact rational check of cluster deletion and independent-endpoint loss on a free cube."""
from collections import Counter
from fractions import Fraction
from functools import cache

VERTICES=range(8)
ALL=(1<<8)-1
EDGES=[(x,x^(1<<k)) for x in VERTICES for k in range(3) if not x&(1<<k)]


def partitions():
    histogram=Counter()
    for opening in range(1<<len(EDGES)):
        groups=[1<<i for i in VERTICES]
        for k,(u,v) in enumerate(EDGES):
            if opening&(1<<k) and groups[u]!=groups[v]:
                connected=groups[u]|groups[v]
                for i in VERTICES:
                    if connected&(1<<i): groups[i]=connected
        components=tuple(sorted(set(groups)))
        histogram[components]+=1<<len(components)
    return histogram


def check(f,g,histogram):
    # exp(2 beta)=2 gives integer weights 2^satisfied for spins and 2^clusters for bonds.
    mass=lambda weights,mask: sum(w for i,w in enumerate(weights) if mask&(1<<i))

    @cache
    def moments(graph,source):
        edges=[(u,v) for u,v in EDGES if graph&(1<<u) and graph&(1<<v)]
        z=xx=yy=xy=xxyy=0
        for spins in range(ALL+1):
            if spins&~graph: continue
            weight=1<<sum(((spins>>u)^(spins>>v))&1==0 for u,v in edges)
            x=2*mass(f,spins&source)-mass(f,source)
            y=2*mass(g,spins&source)-mass(g,source)
            z+=weight; xx+=weight*x*x; yy+=weight*y*y
            xy+=weight*x*y; xxyy+=weight*x*x*y*y
        return tuple(Fraction(value,z) for value in (xx,yy,xy,xxyy))

    z=sum(histogram.values())
    occurrences=Counter()
    total=Counter()
    for pattern,weight in histogram.items():
        a=[mass(f,k) for k in pattern]; b=[mass(g,k) for k in pattern]
        c=[x*y for x,y in zip(a,b)]
        aa=sum(x*x for x in a); bb=sum(y*y for y in b)
        s=sum(c); q=sum(x*x for x in c); distinct=s*s-q
        assert 2*(q-max(c)**2)<=distinct
        for k in pattern: occurrences[k]+=weight
        for k,v in dict(a=aa,b=bb,s=s,ab=aa*bb,distinct=distinct,tail=q-max(c)**2).items():
            total[k]+=weight*v
    e={k:Fraction(v,z) for k,v in total.items()}
    vx,vy,h,xxyy=moments(ALL,ALL)
    assert (e["a"],e["b"],e["s"])==(vx,vy,h)
    assert e["ab"]+2*e["distinct"]==xxyy
    residual=retained=Fraction()
    for k,count in occurrences.items():
        mark=Fraction(count*mass(f,k)*mass(g,k),z*h)
        surviving=ALL^k
        residual+=mark*moments(surviving,surviving)[2]/h
        retained+=mark*moments(ALL,surviving)[2]/h
    assert residual==e["distinct"]/h**2
    hit=0
    for c,nc in occurrences.items():
        for k,nk in occurrences.items():
            a=mass(f,c&k); b=mass(g,c&k)
            hit+=nc*nk*mass(f,c)*mass(g,c)*(a*mass(g,k)+mass(f,k)*b-a*b)
    endpoint=Fraction(hit,z*z*h*h)
    assert endpoint==1-retained
    transmission=retained-residual
    assert min(endpoint,transmission,residual)>=0
    rho2=h*h/(vx*vy); gamma=(e["ab"]-vx*vy)/h**2
    full=(vx*vy+2*h*h-xxyy)/(vx*vy)
    witness=rho2*(2*transmission-gamma)
    leader=full-2*e["tail"]/(vx*vy)
    assert full==rho2*(2-gamma-2*residual)==witness+2*rho2*endpoint
    assert leader>=rho2*(2-gamma-3*residual)>=witness-rho2*residual
    print("exact cube identities passed; endpoint, transmission, residual:",
          *(round(float(v),6) for v in (endpoint,transmission,residual)))


def diamond():
    edges=[(0,1),(1,3),(0,2),(2,3)]
    def component(opened,start,hole):
        reached={start}
        for _ in range(3):
            for u,v in opened:
                if hole in (u,v): continue
                if u in reached or v in reached: reached.update((u,v))
        return reached
    z=connected=cut=meet=0
    for mask in range(1<<4):
        opened=[edge for i,edge in enumerate(edges) if mask&(1<<i)]
        components={frozenset(component(opened,x,None)) for x in range(4)}
        w=1<<len(components); z+=w
        reached=component(opened,0,None)
        if 3 not in reached: continue
        connected+=w
        if 1 in reached: meet+=w
        if 3 not in component(opened,0,1): cut+=w
    h=Fraction(connected,z)
    # On the remaining length-two path, each bond has FK probability tanh(beta)=1/3.
    t=1-Fraction(1,9)/h
    p=Fraction(cut,connected); j=Fraction(meet,connected)
    assert p<t<j
    print("exact diamond, frozen cut <= equilibrium loss <= intersection:",p,t,j)


if __name__=="__main__":
    graphs=partitions()
    check((1,0,2,0,3,0,4,0),(0,3,0,1,0,2,0,4),graphs)
    check((1,2,1,0,2,1,1,0),(1,0,3,1,1,3,0,1),graphs)
    diamond()
