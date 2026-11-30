"""Check four-source pairing budgets and vacuum triple/four-point bounds by exact enumeration."""
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations

from augmentation_ratio import subsets


def verify(edges,name):
    t=Fraction(1,4)
    theta=t*t
    n=max(max(e) for e in edges)+1
    full=(1 << len(edges))-1
    @cache
    def source(x):
        ans=0
        for k,(i,j) in enumerate(edges):
            if x & (1<<k): ans^=(1<<i)^(1<<j)
        return ans
    @cache
    def part(s):
        v=list(range(n))
        for k,(i,j) in enumerate(edges):
            if s & (1<<k):
                old,new=v[i],v[j]
                v=[new if a==old else a for a in v]
        return tuple(v)
    odd=defaultdict(dict)
    for s in subsets(full): odd[source(s)][s]=t**s.bit_count()
    z0=sum(odd[0].values())
    def g(src): return sum(odd[src].values())/z0
    def pair(i,j): return g((1<<i)^(1<<j))
    @cache
    def supports(a,b):
        merged=defaultdict(Fraction)
        for x,p in odd[a].items():
            for y,q in odd[b].items():
                merged[x|y]+=p*q
        norm=sum(merged.values()); result=defaultdict(Fraction)
        for x,wt in merged.items():
            unoccupied=full^x
            for fill in subsets(unoccupied):
                result[x|fill]+=wt/norm*theta**fill.bit_count()*(1-theta)**(unoccupied^fill).bit_count()
        return result
    def together(s,sites):
        labels=part(s)
        return len({labels[j] for j in sites})==1
    vacuum=supports(0,0)
    for a,b,c in combinations(range(n),3):
        p=sum(w for s,w in vacuum.items() if together(s,(a,b,c)))
        assert p>=pair(a,b)*pair(b,c)*pair(a,c)
    A=15; marks=(0,1,2,3)
    m=[pair(0,j)*g(A^(1 | 1<<j))/g(A) for j in (1,2,3)]
    def label(s):
        v=part(s)[:4]
        if v.count(v[0])==4: return 0
        return next(j for j in (1,2,3) if v[0]==v[j])
    q=[sum(w for s,w in odd[A].items() if label(s)==j)/sum(odd[A].values()) for j in (0,1,2,3)]
    w=sum(v for s,v in supports(A,0).items() if together(s,marks))
    v=sum(p for s,p in vacuum.items() if together(s,marks))
    aa=sum(p for s,p in supports(A,A).items() if together(s,marks))
    assert v==g(A)**2*aa and q[0]<=w
    assert all(m[i]-w<=q[i+1]<=m[i] for i in range(3))
    assert aa>=1-sum(x*x for x in q[1:])
    # Verify the posterior construction against every source parity, using the full
    # support for an original paired record and drawing an affine parity inside it.
    posterior=defaultdict(Fraction)
    for s,p in supports(3,12).items():
        possible=[x for x in odd[A] if x & ~s==0]
        for x in possible: posterior[x]+=p/len(possible)
    new=Fraction()
    for x,px in odd[A].items():
        native=px/sum(odd[A].values()); prob=Fraction(); eligible=Fraction()
        for y,py in odd[0].items():
            both=x|y; other=full^both
            for extra in subsets(other):
                mass=py/z0*theta**extra.bit_count()*(1-theta)**(other^extra).bit_count()
                s=both|extra
                prob+=mass*together(s,marks)
                eligible+=mass*(part(s)[0]==part(s)[1] and part(s)[2]==part(s)[3])
        assert posterior[x]*m[0]==native*eligible
        new+=posterior[x]*prob
    phys=w/m[0]
    assert m[0]*phys**2<=new<=phys
    print(name,"q",*(f"{float(x):.5f}" for x in q),"w",float(w),"vacuum_four",v,
          "posterior renewal",float(new))


if __name__=="__main__":
    verify([(0,4),(1,4),(4,5),(5,2),(5,3)],"two forks")
    verify([(0,4),(2,4),(0,1),(2,1),(0,3),(2,3),(1,5),(3,5)],"two asymmetric joins")
    verify(list(combinations(range(4),2)),"tetrahedron")
