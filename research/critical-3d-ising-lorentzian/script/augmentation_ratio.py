"""Exact vacuum deletion ratios and pair-separating cuts on a path and a ladder."""
from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import comb


def subsets(mask):
    x = mask
    while True:
        yield x
        if not x:
            return
        x = (x-1) & mask


def verify(edges, name, t=Fraction(1, 5), fill=None):
    # Vertex marks 0,1 carry red and marks 4,5 carry blue.
    vertices = (1 << 6)-1
    all_edges = (1 << len(edges))-1
    red, blue = 3, 48
    canonical_fill = t*t
    even_open = canonical_fill if fill is None else fill
    odds = even_open/(1-even_open)
    ends = [(1 << a) | (1 << b) for a,b in edges]

    @cache
    def inside(points):
        return sum(1 << e for e,p in enumerate(ends) if p & points == p)

    @cache
    def component(mask, start):
        reached = 1 << start
        while True:
            new = reached
            for j,p in enumerate(ends):
                if mask & (1 << j) and p & reached:
                    new |= p
            if new == reached:
                return reached
            reached = new

    @cache
    def sector(allowed, marks):
        weights = {}
        for mask in subsets(allowed):
            source = 0
            for j,p in enumerate(ends):
                if mask & (1 << j):
                    source ^= p
            if source == marks:
                weights[mask] = t**mask.bit_count()
        return weights

    @cache
    def partition_square(points):
        e = inside(points)
        return sum(sector(e,0).values())**2/(1-even_open)**e.bit_count()

    def joint(first, second):
        left, right = sector(all_edges,first), sector(all_edges,second)
        norm = sum(left.values())*sum(right.values())
        for x,a in left.items():
            for y,b in right.items():
                odd = x | y
                allowed = all_edges & ~odd
                for extra in subsets(allowed):
                    k = extra.bit_count()
                    prob = a*b/norm*even_open**k*(1-even_open)**(allowed.bit_count()-k)
                    if prob:
                        score = k/even_open if even_open else 0
                        score -= (allowed.bit_count()-k)/(1-even_open)
                        yield odd | extra, odd, prob, score

    def marked_law(marks, start):
        masses = defaultdict(Fraction)
        for support, _, prob, _ in joint(marks,0):
            masses[component(support,start)] += prob
        return masses

    separated = defaultdict(Fraction)
    connected = Fraction()
    derivative = Fraction()
    cut_count = defaultdict(Fraction)
    for support, odd, prob, score in joint(red,blue):
        s, u = component(support,0), component(support,4)
        if s != u:
            separated[s,u] += prob
            continue
        connected += prob
        derivative += prob*score
        # Remove exactly the cut edges, each required even in both colors.
        for cut in subsets(support & inside(s) & ~odd):
            if not cut:
                continue
            left = component(support & ~cut,0)
            right = component(support & ~cut,4)
            if left & right or left | right != s or left & red != red or right & blue != blue:
                continue
            crossing = sum(1 << e for e,p in enumerate(ends) if left & p and right & p)
            if support & crossing == cut:
                cut_count[cut.bit_count()] += prob

    red_mass, blue_mass = marked_law(red,0), marked_law(blue,4)
    augmented = sum(a*b for s,a in red_mass.items() for u,b in blue_mass.items() if s & u)
    vacuum = sector(all_edges,0)
    normalizer = sum(vacuum.values())
    fk = {}
    edge_activity = 2*t/(1-t)
    for bonds in subsets(all_edges):
        clusters = len({component(bonds,v) for v in range(6)})
        fk[bonds] = edge_activity**bonds.bit_count()*2**clusters
    fk_norm = sum(fk.values())
    fk = {b:w/fk_norm for b,w in fk.items()}
    direct = Fraction()
    residual = Fraction()
    upper = Fraction()
    added = defaultdict(Fraction)
    for (s,u),prob in separated.items():
        free = vertices & ~(s | u)
        outside_s, outside_u = vertices & ~s, vertices & ~u
        ratio = partition_square(outside_s)*partition_square(outside_u)
        ratio /= partition_square(vertices)*partition_square(free)
        assert prob*ratio == red_mass[s]*blue_mass[u]
        k = sum(bool(p & s and p & u) for p in ends)
        baseline = (1-even_open)**k
        loop = sum(a for mask,a in vacuum.items() if any(
            s & (1 << v) and component(mask,v) & u for v in range(6)))/normalizer
        assert baseline*(1-loop)**2 <= ratio <= baseline
        interior = inside(free)
        punctured = sector(interior,0)
        punctured_norm = sum(punctured.values())
        def failure(odd, bonds):
            if any(odd & (1 << j) and p & s and p & u for j,p in enumerate(ends)):
                return 1
            charged = 0
            for j,p in enumerate(ends):
                if odd & (1 << j) and p & s:
                    charged ^= p & free
            return int(any((charged & component(bonds & interior,v)).bit_count() % 2
                           for v in range(6) if free & (1 << v)))
        exact_flux = upper_flux = lower_flux = Fraction()
        for odd,a in vacuum.items():
            for bonds in subsets(interior):
                n = bonds.bit_count()
                weight = a/normalizer*canonical_fill**n*(1-canonical_fill)**(interior.bit_count()-n)
                basic = (odd | bonds) & interior
                upper_flux += weight*failure(odd,basic)
                exact_flux += weight*sum(z*failure(odd,basic | c) for c,z in punctured.items())/punctured_norm
                lower_flux += weight*sum(z*failure(odd,basic | c) for c,z in fk.items())
        assert lower_flux <= exact_flux <= upper_flux <= loop
        assert ratio == baseline*(1-exact_flux)**2
        direct += prob*(1-baseline)
        residual += prob*(baseline-ratio)
        upper += prob*baseline*loop*(2-loop)
        for m in range(1,k+1):
            added[m] += prob*comb(k,m)*odds**m
    assert all(cut_count[m]==added[m] for m in set(cut_count)|set(added))
    assert augmented-connected == direct+residual
    if even_open:
        assert derivative*even_open == cut_count[1]
    assert direct <= (1-even_open)*cut_count[1] and residual <= upper
    print(name, *(f"{q} ({float(q):.8g})" for q in (connected,augmented,direct,residual,upper)))
    return connected, augmented, residual


if __name__ == "__main__":
    p, augmented, residual = verify([(i,i+1) for i in range(5)], "path")
    theta = Fraction(1,25)
    assert p == theta**3 and augmented == p*(1+3*(1-theta)) and residual == 0
    ladder = [(0,1),(2,3),(4,5),(0,2),(1,3),(2,4),(3,5)]
    _, _, residual = verify(ladder, "ladder")
    assert residual > 0
    verify(ladder, "ladder_half_fill", fill=theta/2)
    verify(ladder, "ladder_parity", fill=Fraction(0))
