"""Exact finite-graph audit of the parity and switching formulas used by current.cpp."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

# A 2x3 ladder, including two independent cycles.
EDGES = ((0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5))
N = 6
M = len(EDGES)
MASK = (1 << M) - 1
PARITY = []
for b in range(1 << M):
    boundary = 0
    for j, (u, v) in enumerate(EDGES):
        if b >> j & 1:
            boundary ^= (1 << u) | (1 << v)
    PARITY.append(boundary)
T = F(1, 5)
P = 2 * T / (1 + T)
COMPLETION = T**2


def components(b):
    root = list(range(N))
    for j, (u, v) in enumerate(EDGES):
        if b >> j & 1:
            x, y = root[u], root[v]
            root = [x if r == y else r for r in root]
    return root


def boundary(a, b):
    return (1 << a) ^ (1 << b)


def kw(f):
    return P ** f.bit_count() * (1 - P) ** (M - f.bit_count()) * 2 ** len(set(components(f)))


def bw(b):
    return T ** b.bit_count()


def bm(source):
    dist = {b: bw(b) for b in range(1 << M) if PARITY[b] == source}
    normalizer = sum(dist.values())
    return ((b, w / normalizer) for b, w in dist.items())


def test_weighted_fk():
    # Unequal profile weights and two distinct possibilities per endpoint.
    source_a = ((0, F(1, 4)), (1, F(3, 4)))
    source_b = ((4, F(2, 5)), (5, F(3, 5)))
    expected = {}
    for (a, wa), (b, wb) in product(source_a, source_b):
        for v in range(1 << M):
            if PARITY[v] == boundary(a, b):
                expected[a, b, v] = wa * wb * bw(v)
    got = defaultdict(F)
    for f in range(1 << M):
        roots = components(f)
        for (a, wa), (b, wb) in product(source_a, source_b):
            if roots[a] != roots[b]:
                continue
            candidates = [v for v in range(1 << M) if v & ~f == 0 and PARITY[v] == boundary(a, b)]
            assert len(candidates) == 2 ** (f.bit_count() - N + len(set(roots)))
            for v in candidates:
                got[a, b, v] += kw(f) * wa * wb / len(candidates)
    scale = sum(got.values()) / sum(expected.values())
    assert got == {state: scale * mass for state, mass in expected.items()}
    print(f"FK selection + uniform parity class: all {len(got)} weighted states agree exactly")


def test_switching():
    a, b, c, d = 0, 3, 2, 5
    def correlation(mark):
        return sum(bw(v) for v in range(1 << M) if PARITY[v] == mark) / sum(
            bw(v) for v in range(1 << M) if PARITY[v] == 0)
    expected = (
        correlation(boundary(a, b))*correlation(boundary(c, d))
        + correlation(boundary(a, c))*correlation(boundary(b, d))
        + correlation(boundary(a, d))*correlation(boundary(b, c))
        - correlation(boundary(a, b)^boundary(c, d))
    )
    collision = F(0)
    for (b1, w1), (b2, w2) in product(bm(boundary(a, c)), bm(boundary(b, d))):
        odd_union = b1 | b2
        free = MASK ^ odd_union
        add = free
        while True:
            root = components(odd_union | add)
            if root[a] == root[b]:
                collision += w1 * w2 * COMPLETION**add.bit_count() * (
                    1 - COMPLETION)**(free.bit_count()-add.bit_count())
            if add == 0:
                break
            add = (add-1) & free
    assert 0 < collision < 1
    assert expected == 2 * correlation(boundary(a, c))*correlation(boundary(b, d))*collision
    print(f"Union completion + switching confirms exact collision probability {collision}")


def test_sign_integration():
    mass = (F(3, 2), F(7, 4), F(1, 5), F(1, 7))
    v = sum(x*x for x in mass)
    s4 = sum(x**4 for x in mass)
    samples = [sum(c*x for c,x in zip(e,mass)) for e in product((-1,1),repeat=len(mass))]
    assert sum(x*x for x in samples)/len(samples) == v
    assert sum(x**4 for x in samples)/len(samples) == 3*v*v-2*s4
    print("FK sign integration agrees with exact second and fourth spin moments")


def test_rooted_worm():
    # Root relocation or one of six direction slots, each branch chosen with probability 1/2.
    # Unused slots are explicit holding probability.
    physical = boundary(0,5)
    states = { (v,a,b): bw(v) for v,a,b in product(range(1<<M), range(N), range(N))
               if PARITY[v] == physical ^ boundary(a,b) }
    rows = {}
    for x in states:
        v,a,b = x
        out = defaultdict(F)
        if a==b:
            for c in range(N):
                out[v,c,c]+=F(1,2*N)
        else:
            out[x]+=F(1,2)
        for j,(s,d) in enumerate(EDGES):
            if b not in (s,d):
                continue
            c=s^d^b
            w=v^(1<<j)
            out[w,a,c]+=F(1,12)*min(F(1),bw(w)/bw(v))
        out[x]+=1-sum(out.values())
        assert out[x]>=0
        assert sum(out.values())==1 and all(y in states for y in out)
        rows[x]=out
    for x in states:
        for y,p in rows[x].items():
            assert states[x]*p == states[y]*rows[y].get(x,0)
    closed = defaultdict(F)
    for (v,a,b),w in states.items():
        if a==b:
            closed[v]+=w
    scale=sum(closed.values())
    assert {v:w/scale for v,w in closed.items()}==dict(bm(physical))
    print(f"Rooted worm: detailed balance on all {len(states)} states; closed trace has exact target parity law")


if __name__ == "__main__":
    test_weighted_fk()
    test_switching()
    test_sign_integration()
    test_rooted_worm()
