"""Enumerate spin sums, original integer supports, and contracted two-point functions."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import prod

from augmentation_ratio import subsets


edges = [(0,4),(2,4),(0,1),(2,1),(0,3),(2,3),(1,5),(3,5)]
size = 6
all_edges = (1 << len(edges))-1
t = Fraction(1,5)
theta = t*t


@cache
def partition(mask):
    labels = list(range(size))
    for k,(x,y) in enumerate(edges):
        if mask & (1 << k):
            old, new = labels[y], labels[x]
            labels = [new if v==old else v for v in labels]
    return tuple(labels)


def pattern(labels):
    a,b,c,d = labels[:4]
    if a==b and c==d:
        return 3 if a==c else 0
    if a==c and b==d:
        return 1
    assert a==d and b==c
    return 2


@cache
def sources(mask):
    result = 0
    for k,(x,y) in enumerate(edges):
        if mask & (1 << k):
            result ^= (1 << x) | (1 << y)
    return result


def state(first,second):
    masses = defaultdict(Fraction)
    connected = defaultdict(Fraction)
    for x in subsets(all_edges):
        if sources(x)!=first:
            continue
        for y in subsets(all_edges):
            if sources(y)!=second:
                continue
            weight = t**(x.bit_count()+y.bit_count())
            rho = x ^ y
            masses[rho] += weight
            odd = x | y
            other = all_edges ^ odd
            for filled in subsets(other):
                labels = partition(odd | filled)
                if len(set(labels[:4]))==1:
                    n = filled.bit_count()
                    connected[rho] += weight*theta**n*(1-theta)**(other.bit_count()-n)
    return masses, connected


def spin_sum(labels, marked, coupling):
    groups = sorted(set(labels))
    total = Fraction()
    for spins in product((-1,1),repeat=len(groups)):
        spin = dict(zip(groups,spins))
        total += prod(spin[labels[v]] for v in marked)*prod(
            1+coupling*spin[labels[x]]*spin[labels[y]] for x,y in edges)
    return total/2**len(groups)


def short_relay(labels, s, u):
    counts = Counter(tuple(sorted((labels[x],labels[y]))) for x,y in edges)
    def transmission(x,y):
        k = counts[tuple(sorted((x,y)))]
        p, m = (1+theta)**k, (1-theta)**k
        return (p-m)/(p+m)
    edge = transmission(s,u)
    for w in set(labels)-{s,u}:
        via = transmission(s,w)*transmission(w,u)
        edge = (edge+via)/(1+edge*via)
    return edge


if __name__=="__main__":
    masses, connected = state(3,12)
    reference, reference_connected = state(15,0)
    probability = [Fraction() for _ in range(4)]
    norm = sum(masses.values())
    for rho,base in reference.items():
        labels = partition(rho)
        order = pattern(labels)
        marked = list(dict.fromkeys(labels[:4]))
        if order==3:
            g = Fraction(1)
        else:
            s,u = marked
            vertices = [labels.index(s),labels.index(u)]
            g = spin_sum(labels,vertices,theta)/spin_sum(labels,[],theta)
            assert short_relay(labels,s,u)<=g
        assert masses[rho]==base*(g if order in (1,2) else 1)
        assert connected[rho]==reference_connected[rho]==base*g
        probability[order] += masses[rho]/norm
    p = sum(connected.values())/norm
    assert min(probability)>0 and probability[1]!=probability[2]
    assert p==probability[1]+2*probability[2]+probability[3]
    native = tuple(range(size))
    z = spin_sum(native,[],t)
    def moment(*marks):
        return spin_sum(native,marks,t)/z
    defect = (moment(0,1)*moment(2,3)+moment(0,2)*moment(1,3)+moment(0,3)*moment(1,2)
              -moment(0,1,2,3))
    assert defect==2*moment(0,1)*moment(2,3)*p
    print("patterns",*(str(q) for q in probability))
    print("physical",p,float(p),"spin_defect",defect)
