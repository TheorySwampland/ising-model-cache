"""Rationally verify the FK lift, the resampling law at fixed F and a balanced channel."""
from collections import defaultdict
from fractions import Fraction
from functools import cache

from augmentation_ratio import subsets


def verify(edges):
    full = (1 << len(edges))-1
    n = max(max(e) for e in edges)+1
    t = Fraction(1,5)
    theta, add = t*t, 2*t/(1+t)
    @cache
    def source(mask):
        value = 0
        for i,(v,u) in enumerate(edges):
            if mask & (1 << i):
                value ^= (1 << v) ^ (1 << u)
        return value

    @cache
    def partition(mask):
        label = list(range(n))
        for i,(v,u) in enumerate(edges):
            if mask & (1 << i):
                old, new = label[v], label[u]
                label = [new if k==old else k for k in label]
        return tuple(label)

    def bern(mask,prob):
        for addmask in subsets(mask):
            yield addmask,prob**addmask.bit_count()*(1-prob)**(mask^addmask).bit_count()

    def actual(first,second):
        mass = defaultdict(Fraction)
        for x in subsets(full):
            if source(x)!=first:
                continue
            for y in subsets(full):
                if source(y)!=second:
                    continue
                parity = x|y
                for s,p in bern(full^parity,theta):
                    mass[parity|s] += t**(x.bit_count()+y.bit_count())*p
        return mass

    @cache
    def lift(mask):
        label = partition(mask)
        names = sorted(set(label))
        mass = defaultdict(Fraction)
        for color in range(1 << len(names)):
            sign = dict(zip(names,[(color>>j)&1 for j in range(len(names))]))
            same = sum(1 << e for e,(v,u) in enumerate(edges) if sign[label[v]]==sign[label[u]])
            for s,p in bern(same^mask,add):
                mass[mask|s] += p/2**len(names)
        assert sum(mass.values())==1
        return mass

    reference, paired = actual(15,0),actual(3,12)
    numerator = defaultdict(lambda: defaultdict(Fraction))
    for mask,p in reference.items():
        for f,weight in lift(mask).items():
            numerator[f][mask] += p*weight
    resampled = Fraction()
    exact = Fraction()
    for f,record in numerator.items():
        odds = [x for x in subsets(f) if source(x)==15]
        conditional = defaultdict(Fraction)
        for x in odds:
            for rest,prob in bern(f^x,t):
                conditional[x|rest] += prob/len(odds)
        norm = sum(record.values())
        assert {x:p/norm for x,p in record.items()}==conditional
        u = ell = Fraction()
        for mask,weight in conditional.items():
            a,b,c,d = partition(mask)[:4]
            if a==b and c==d:
                ell += weight
                if b==c:
                    u += weight
            assert paired.get(mask,0)*lift(mask)[f]==(record[mask] if a==b and c==d else 0)
        resampled += norm*ell*u
        exact += norm*u
    m = sum(paired.values())/sum(reference.values())
    p = exact/sum(paired.values())
    e = resampled/sum(paired.values())
    assert m*p*p<=e<=p
    print("edge count",len(edges),"FK graphs",len(numerator),"physical",float(p),"resampled",float(e))
    return p,e


def channel():
    t = Fraction(1,5)
    lengths = (2,3,4)
    # Two odd branches meeting at either end of three parallel paths. The central
    # path parities have even sum. A local two-terminal piece is fully enumerated.
    even_patterns = [bits for bits in range(8) if bits.bit_count()%2==0]
    value = Fraction()
    for state in even_patterns:
        fail = 1
        for j,length in enumerate(lengths):
            fail *= 0 if state & (1 << j) else (1-t**length)
        value += (1-fail)/len(even_patterns)
    assert value==1-(1-t**2)*(1-t**3)*(1-t**4)/4
    print("parallel paths of lengths 2,3,4",value)


if __name__=="__main__":
    p,e = verify([(0,4),(2,4),(0,1),(2,1),(0,3),(2,3),(1,5),(3,5)])
    assert 0<e<p
    p,e = verify([(0,4),(1,4),(4,5),(5,2),(5,3)])
    assert e==p==Fraction(1,25)
    channel()
