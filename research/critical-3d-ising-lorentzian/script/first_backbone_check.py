"""Check the first-hit identity at every vertex with exact spin and Bernoulli weights."""
from collections import defaultdict
from fractions import Fraction
from functools import cache

from augmentation_ratio import subsets


def verify(edges, reverse):
    a, b, c, d = 0, 1, 2, 3
    n = max(max(edge) for edge in edges)+1
    t = Fraction(1,5)
    theta = t*t
    full = (1 << len(edges))-1
    incident = [[] for _ in range(n)]
    sector = defaultdict(dict)
    for i,(u,v) in enumerate(edges):
        incident[u].append((i,v))
        incident[v].append((i,u))
    if reverse:
        for adj in incident:
            adj.reverse()
    for mask in subsets(full):
        boundary = 0
        for k,(u,v) in enumerate(edges):
            if mask & (1 << k):
                boundary ^= (1 << u) ^ (1 << v)
        sector[boundary][mask] = t**mask.bit_count()
    z0 = sum(sector[0].values())
    def pair(u,v):
        return (1 << u) ^ (1 << v)

    @cache
    def component(occupied,root):
        reached = 1 << root
        queue = [root]
        for v in queue:
            for k,u in incident[v]:
                if occupied & (1 << k) and not reached & (1 << u):
                    reached |= 1 << u
                    queue.append(u)
        return reached

    @cache
    def completions(odd,available):
        extra = available & ~odd
        return [(odd & available | fill, theta**fill.bit_count()*(1-theta)**(extra^fill).bit_count())
                for fill in subsets(extra)]

    @cache
    def marked(first,second,root):
        mass = defaultdict(Fraction)
        for x,wx in sector[first].items():
            for y,wy in sector[second].items():
                for mask,prob in completions(x|y,full):
                    mass[component(mask,root)] += wx*wy*prob/z0**2
        return mass

    @cache
    def explore(odd,end):
        trail, inspected = [a], 0
        while trail[-1]!=end:
            for k,u in incident[trail[-1]]:
                if inspected & (1 << k):
                    continue
                inspected |= 1 << k
                if odd & (1 << k):
                    trail.append(u)
                    break
            else:
                raise AssertionError("odd path stopped early")
        return tuple(trail), inspected

    direct = [Fraction() for _ in range(n)]
    for x,wx in sector[pair(a,b)].items():
        trail,_ = explore(x,b)
        for region,mass in marked(pair(c,d),0,c).items():
            for v in trail:
                if region & (1 << v):
                    direct[v] += wx*mass/z0
                    break
    for z in range(n):
        expanded = Fraction()
        blue = marked(pair(c,z),pair(z,d),z)
        for x,wx in sector[pair(a,z)].items():
            trail, seen = explore(x,z)
            prefix = sum(1 << v for v in set(trail[:-1]))
            if prefix & (1 << b):
                continue
            avoids = sum(m for region,m in blue.items() if not region & prefix)
            for y,wy in sector[pair(z,b)].items():
                survives = sum(p for mask,p in completions(x|y,full ^ seen)
                               if component(mask,z) & (1 << b))
                expanded += wx*wy/z0**2*survives*avoids
        assert expanded==direct[z], (z,expanded,direct[z])
    factor = sum(sector[pair(a,b)].values())*sum(sector[pair(c,d)].values())/z0**2
    p = sum(m for region,m in marked(pair(a,b),pair(c,d),a).items() if region & (1 << c))/factor
    h = sum(direct)/factor
    assert p<=h<=2*p-p*p
    print(n,len(edges),reverse,"physical",float(p),"first",float(h),"positive locations",
          sum(m>0 for m in direct))


if __name__=="__main__":
    graphs = [[(0,4),(2,4),(0,1),(2,1),(0,3),(2,3),(1,5),(3,5)],
              [(0,4),(4,1),(4,5),(2,5),(3,5),(1,3),(0,2)]]
    for graph in graphs:
        for reverse in (False,True):
            verify(graph,reverse)
