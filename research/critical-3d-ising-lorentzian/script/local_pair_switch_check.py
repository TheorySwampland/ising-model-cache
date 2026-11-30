"""Finite conditional-variance tests for the pairing dynamics in uniform and Ising parity sectors."""
from fractions import Fraction
from functools import cache
from itertools import combinations

from augmentation_ratio import subsets


def span(generators):
    data = {0}
    for g in generators:
        data |= {s^g for s in data}
    return sorted(data)


def verify(edges,marks,families,name):
    full = (1 << len(edges))-1
    n = max(max(e) for e in edges)+1
    target = sum(1 << v for v in marks)
    t = Fraction(1,4)
    @cache
    def source(s):
        value = 0
        for j,(u,v) in enumerate(edges):
            if s & (1 << j):
                value ^= (1 << u) ^ (1 << v)
        return value
    @cache
    def label(s):
        clusters = list(range(n))
        for j,(u,v) in enumerate(edges):
            if s & (1 << j):
                old,new = clusters[u],clusters[v]
                clusters = [new if a==old else a for a in clusters]
        same = [j for j in range(1,4) if clusters[marks[j]]==clusters[marks[0]]]
        assert len(same) in (1,3)
        return 0 if len(same)==3 else same[0]
    all_states = [x for x in subsets(full) if source(x)==target]
    squares = [x for row in families for x in row]
    assert all(source(g)==0 and g.bit_count()==4 for g in squares)
    assert all(all(a&b==0 for a,b in combinations(row,2)) for row in families)
    local = span(squares)
    for native in (False,True):
        coin = t*t if native else t
        weights = {x:t**x.bit_count() if native else Fraction(1) for x in all_states}
        total = sum(weights.values())
        def stats(w):
            s = sum(w.values())
            mass = [sum(v for y,v in w.items() if label(y)==j)/s for j in range(4)]
            return mass[0],sum(p*(1-p) for p in mass[1:])
        def conditional_variance(group):
            unvisited = set(weights)
            result = Fraction()
            while unvisited:
                base = next(iter(unvisited))
                w = {base^g:weights[base^g] for g in group}
                unvisited.difference_update(w)
                result += sum(w.values())/total*stats(w)[1]
            return result
        native_all = stats(weights)[0]
        wired = Fraction()
        for x,p in weights.items():
            others = full^x
            for fill in subsets(others):
                if not label(x|fill):
                    wired += p/total*coin**fill.bit_count()*(1-coin)**(others^fill).bit_count()
        a = 1-(1-coin)**2
        average = Fraction()
        for row in families:
            v = conditional_variance(span(row))
            assert v <= 7*native_all+(wired-native_all)/a
            average += v/len(families)
        coarse = conditional_variance(local)
        if not native:
            assert coarse<=average*len(families)
            assert wired>=native_all+coin**4*coarse/len(families)
        print(name,"weighted" if native else "uniform","native",native_all,
              "with coins",wired,"one family",average,"local variance",coarse)


if __name__=="__main__":
    verify([(0,1),(1,2),(2,3),(3,0)],(0,1,2,3),[[15]],"square")
    edges = [(v,v^(1<<k)) for v in range(8) for k in range(3) if not v & (1<<k)]
    families = []
    for axis in range(3):
        faces = []
        for side in (0,1):
            faces.append(sum(1 << j for j,(a,b) in enumerate(edges)
                             if ((a>>axis)&1)==side and ((b>>axis)&1)==side))
        families.append(faces)
    verify(edges,(0,3,5,6),families,"cube")
