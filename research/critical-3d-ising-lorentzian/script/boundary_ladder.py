"""Sum parity sectors and even fillings on a five-rung ladder with two fixed native end rungs."""
from fractions import Fraction
from itertools import combinations_with_replacement


t = Fraction(1, 5)
open_even = t*t
edges = [(2*i, 2*i+1) for i in range(5)] + [(i, i+2) for i in range(8)]
all_edges = (1 << len(edges))-1
red, blue = {0, 1}, {8, 9}
u, v = {2, 3}, {6, 7}


def without(vertices):
    return sum(1 << e for e, (a, b) in enumerate(edges) if a not in vertices and b not in vertices)


def subsets(mask):
    s = mask
    while True:
        yield s
        if not s:
            break
        s = (s-1) & mask


def root_set(mask, roots):
    reached = set(roots)
    todo = list(roots)
    while todo:
        a = todo.pop()
        for j, (i, k) in enumerate(edges):
            if not mask & (1 << j) or a not in (i, k):
                continue
            b = i ^ k ^ a
            if b not in reached:
                todo.append(b)
                reached.add(b)
    return reached


def vacuum(allowed):
    weights = {}
    for mask in subsets(allowed):
        parity = 0
        for j, (i, k) in enumerate(edges):
            if mask & (1 << j):
                parity ^= (1 << i) | (1 << k)
        if not parity:
            weights[mask] = t**mask.bit_count()
    total = sum(weights.values())
    return {m: w/total for m, w in weights.items()}


def check_magnetic_angle(interior, law, q_d):
    vertices = sorted(set(range(10))-red-blue)
    sectors = {}
    for mask in subsets(interior):
        source = 0
        for j, (i,k) in enumerate(edges):
            if mask & (1 << j):
                source ^= (1 << i) | (1 << k)
        sectors[source] = sectors.get(source, 0)+t**mask.bit_count()
    def g(i,j):
        return sectors[(1 << i) ^ (1 << j)]/sectors[0]
    def mag(first, second):
        return sum(g(i,j) for i in first for j in second)
    rho2 = mag(u,v)**2/(mag(u,u)*mag(v,v))
    assert q_d >= rho2/35
    support = {}
    for x,a in law.items():
        for y,b in law.items():
            odd=x | y
            available=interior & ~odd
            for extra in subsets(available):
                k=extra.bit_count()
                weight=a*b*open_even**k*(1-open_even)**(available.bit_count()-k)
                support[odd | extra]=support.get(odd | extra,0)+weight
    for i,j,k,l in combinations_with_replacement(vertices,4):
        connected=sum(prob for mask,prob in support.items() if {j,k,l}<=root_set(mask,{i}))
        cycles=sum(g(i,a)*g(a,b)*g(b,c)*g(c,i) for a,b,c in [(j,k,l),(j,l,k),(k,j,l)])
        assert 3*connected<=34*cycles
    return rho2


def integrate_fill(event):
    values = [Fraction(bool(event(mask))) for mask in range(all_edges+1)]
    for j in range(len(edges)):
        bit = 1 << j
        for mask in range(all_edges+1):
            if not mask & bit:
                values[mask] += open_even*(values[mask | bit]-values[mask])
    return values


def product_mean(first, second, values, forced=0):
    return sum(a*b*values[x | y | forced] for x, a in first.items() for y, b in second.items())


def completed(odd, inside, interior):
    miss = Fraction(1)
    vertices = set(range(10))-red-blue
    while vertices:
        cluster = root_set(inside & interior, {min(vertices)})
        vertices -= cluster
        attach = []
        for terminal in (red, blue):
            boundary = [j for j, (a,b) in enumerate(edges)
                        if (a in cluster and b in terminal) or (b in cluster and a in terminal)]
            attach.append(1 if any(odd & (1 << j) for j in boundary)
                          else 1-(1-open_even)**len(boundary))
        miss *= 1-attach[0]*attach[1]
    return 1-miss


if __name__=="__main__":
    interior = without(red | blue)
    left, right = vacuum(without(red)), vacuum(without(blue))
    free, punctured = vacuum(all_edges), vacuum(interior)
    query = integrate_fill(lambda mask: root_set(mask & interior, u) & v)
    physical = integrate_fill(lambda mask: root_set(mask, red) & blue)
    # Each source has exactly its end rung as native odd component.
    forced = (1 << 0) | (1 << 4)
    p = product_mean(left, right, physical, forced)
    q_mix = product_mean(left, right, query)
    q_d = product_mean(punctured, punctured, query)
    q_h = product_mean(free, free, query)
    exact = 0
    for x, a in left.items():
        for y, b in right.items():
            odd = x | y | forced
            available = interior & ~odd
            for extra in subsets(available):
                k = extra.bit_count()
                weight = open_even**k * (1-open_even)**(available.bit_count()-k)
                exact += a*b*weight*completed(odd, odd | extra, interior)
    assert p==exact and t**4*q_mix<=p<=q_mix and q_d<=q_mix<=q_h
    rho2 = check_magnetic_angle(interior, punctured, q_d)
    for label, value in [("physical",p),("conditional_average",exact),("punctured",q_d),
                         ("mixed",q_mix),("intact",q_h),("magnetic_correlation_squared",rho2)]:
        print(label,value,f"{float(value):.9g}")
