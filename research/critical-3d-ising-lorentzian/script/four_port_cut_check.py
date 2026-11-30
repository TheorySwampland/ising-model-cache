"""Check the cut, witness, series and contraction formulas on finite parity graphs."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations

from augmentation_ratio import subsets


@cache
def law(edges,marks):
    n = max((*marks,*(v for edge in edges for v in edge)))+1
    full = (1 << len(edges))-1
    @cache
    def labels(mask):
        state = list(range(n))
        for i,(x,y) in enumerate(edges):
            if mask & (1 << i):
                old,new = state[x],state[y]
                state = [new if a==old else a for a in state]
        return tuple(state)
    target = 0
    for v in marks:
        target ^= 1 << v
    sector = []
    for mask in subsets(full):
        source = 0
        for i,(x,y) in enumerate(edges):
            if mask & (1 << i):
                source ^= (1 << x) ^ (1 << y)
        if source==target:
            sector.append(mask)
    def connect(mask):
        return len({labels(mask)[v] for v in marks})==1
    return full,sector,labels,connect


def transmission(edges,marks,coins):
    full,sector,_,connect = law(edges,marks)
    result = Fraction()
    for odd in sector:
        allowed = full^odd
        for fill in subsets(allowed):
            if not connect(odd|fill):
                continue
            weight = Fraction(1,len(sector))
            for j,p in enumerate(coins):
                if allowed & (1 << j):
                    weight *= p if fill & (1 << j) else 1-p
            result += weight
    return result


def check_cuts(edges,marks):
    t = Fraction(1,5)
    full,sector,labels,connect = law(edges,marks)
    def rank(mask):
        return mask.bit_count()+1-len(set(labels(full^mask)))
    true = transmission(edges,marks,(t,)*len(edges))
    for q in subsets(full):
        patterns = Counter(x&q for x in sector)
        assert len(patterns)==2**rank(q) and len(set(patterns.values()))==1
        groups = labels(full^q)
        if len(set(groups))!=2 or any(groups[x]==groups[y] for j,(x,y) in enumerate(edges) if q & (1 << j)):
            continue
        if sum(groups[v]==groups[marks[0]] for v in marks)==2:
            assert Fraction(patterns[0],len(sector))*(1-t)**q.bit_count()==2*((1-t)/2)**q.bit_count()
    witnesses = [x for x in sector if connect(x) and not any(connect(x^y) and (x^y) in sector
                 for y in subsets(x) if y)]
    exact = coarse = Fraction()
    for x in witnesses:
        for y in witnesses:
            r = rank(x)+rank(y)-rank(x|y)
            cost = Fraction(2**r,len(witnesses)**2)
            coarse += cost
            if any((x|y) & ~z==0 for z in sector):
                exact += cost
    assert 1/coarse<=1/exact<=Fraction(sum(map(connect,sector)),len(sector))<=true
    print("edges",len(edges),"witnesses",len(witnesses),"second-moment lower",1/exact,"filled",true)


def check_reduction():
    t = Fraction(1,5)
    marks = (0,1,2,3)
    # A subdivided edge of K4 with an additional parallel direct route.
    base = tuple(combinations(range(4),2))
    graph = base+((0,4),(4,1))
    direct = transmission(graph,marks,(t,)*len(graph))
    parallel = 1-(1-t)*(1-t*t)/2
    assert direct==transmission(base,marks,(parallel,)+(t,)*5)
    # Make the first supplemental coin decision without conditioning its hidden
    # parity. On heads contract it, on tails leave its even transmission at zero.
    x,y = base[0]
    fused = tuple((x if a==y else a,x if b==y else b) for a,b in base[1:])
    fused_marks = tuple(x if a==y else a for a in marks)
    yes = transmission(fused,fused_marks,(t,)*5)
    no = transmission(base,marks,(0,)+(t,)*5)
    assert direct==parallel*yes+(1-parallel)*no
    print("two-route reduction",direct,"contracted",yes,"failed coin",no)
    counts = []
    for marked in ((),(0,1),marks):
        _,sector,labels,_ = law(base,marked)
        counts.append(sum(len(set(labels(s)))==1 for s in sector))
    assert counts==[3,5,5]
    print("K4 all-ports connected out of eight",counts)


if __name__=="__main__":
    check_cuts(tuple(combinations(range(4),2)),(0,1,2,3))
    check_cuts(((0,4),(2,4),(0,1),(2,1),(0,3),(2,3),(1,5),(3,5)),(0,1,2,3))
    check_reduction()
