"""Exact comparison of odd-graph centers, independent arm records, and the sign-domain sum."""
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import permutations, product
from math import prod

from augmentation_ratio import subsets


def verify(edges, marks, name):
    n = max(max(e) for e in edges)+1
    vertices, full = (1 << n)-1, (1 << len(edges))-1
    t = Fraction(1,5)
    q = 2*t/(1+t*t)
    sites = tuple((1 << u) | (1 << v) for u,v in edges)
    markbits = tuple(1 << m for m in marks)
    all_marks = sum(markbits)
    def first(mask):
        return mask & -mask

    @cache
    def inside(domain):
        return sum(1 << k for k,p in enumerate(sites) if p & domain==p)

    @cache
    def boundary(mask):
        ans = 0
        for k,p in enumerate(sites):
            if mask & (1 << k):
                ans ^= p
        return ans

    @cache
    def reach(mask,start):
        reached = start
        while True:
            new = reached
            for k,p in enumerate(sites):
                if mask & (1 << k) and reached & p:
                    new |= p
            if new==reached:
                return reached
            reached = new

    def center(mask):
        whole = reach(mask,markbits[0])
        if whole & all_marks!=all_marks:
            return None
        support = mask & inside(whole)
        uncut = support
        for k,(u,v) in enumerate(edges):
            e = 1 << k
            if support & e and not reach(support^e,1 << u) & (1 << v):
                uncut ^= e
        blocks = {reach(uncut,1 << u) for u in range(n) if whole & (1 << u)}
        candidates = []
        for block in blocks:
            rest = inside(whole^block) & support
            if all((reach(rest,m) & all_marks).bit_count()==1 for m in markbits if not m & block):
                candidates.append(block)
        assert len(candidates)==1
        return candidates[0]

    @cache
    def records(domain,source,start):
        """All possible complete native components, with their unused vacuum summed later."""
        ans = set()
        for odd in subsets(inside(domain)):
            if boundary(odd)==source:
                region = reach(odd,start)
                ans.add((region,odd & inside(region)))
        return tuple(ans)

    @cache
    def vac(domain):
        return sum(q**odd.bit_count() for odd in subsets(inside(domain)) if not boundary(odd))

    def direct(domain,activity):
        mass = defaultdict(Fraction)
        for mask in subsets(inside(domain)):
            if boundary(mask)==all_marks:
                block = center(mask)
                if block is not None:
                    mass[block] += activity**mask.bit_count()
        return mass

    def reconstruction(domain):
        # Choose a connected bridgeless piece first, then its marked exit bonds.
        mass = defaultdict(Fraction)
        for block in subsets(domain):
            if not block:
                continue
            outer = [i for i,m in enumerate(markbits) if not m & block]
            internal_marks = all_marks & block
            crossing = []
            for k,(u,v) in enumerate(edges):
                p = sites[k]
                if p & domain==p and p & block and p & block!=p:
                    crossing.append((k,p & block,p & ~block))
            for core in subsets(inside(block)):
                if reach(core,first(block))!=block:
                    continue
                if any(reach(core^(1 << k),first(block))!=block for k in range(len(edges)) if core & (1 << k)):
                    continue
                for ports in permutations(crossing,len(outer)):
                    source = internal_marks
                    for _,x,_ in ports:
                        source ^= x
                    if boundary(core)!=source:
                        continue
                    arms = [records(domain,markbits[i]^y,y) for i,(_,_,y) in zip(outer,ports)]
                    for choices in product(*arms):
                        taken = block
                        for region,_ in choices:
                            if taken & region:
                                break
                            taken |= region
                        else:
                            residual = [vac(domain^b) for b in (block,*(reg for reg,_ in choices))]
                            mult = vac(domain)**len(outer)*vac(domain^taken)/prod(residual)
                            assert mult>=1
                            # Product of unnormalized component probabilities, then undo the
                            # independent vacuum normalizations using the proposed gluing ratio.
                            ecount = core.bit_count()+sum(odd.bit_count() for _,odd in choices)
                            independent = q**ecount*prod(residual)/vac(domain)**(1+len(outer))
                            mass[block] += vac(domain)*q**len(outer)*independent*mult
        return mass

    exact = direct(vertices,q)
    assert reconstruction(vertices)==exact and exact
    z0 = sum(t**odd.bit_count() for odd in subsets(full) if not boundary(odd))
    red = [x for x in subsets(full) if boundary(x)==markbits[0]^markbits[1]]
    blue = [y for y in subsets(full) if boundary(y)==markbits[2]^markbits[3]]
    paired = defaultdict(Fraction)
    for x,y in product(red,blue):
        block = center(x ^ y)
        if block is not None:
            paired[block] += t**(x.bit_count()+y.bit_count())/z0**2

    plus = defaultdict(Fraction)
    total = Fraction()
    for domain in subsets(vertices):
        complement = vertices^domain
        same = (inside(domain) | inside(complement)).bit_count()
        weight = (1+t*t)**same*(1-t*t)**(len(edges)-same)*vac(domain)*vac(complement)
        total += weight
        if domain & all_marks==all_marks:
            for block,m in direct(domain,q).items():
                plus[block] += 2*weight*m/vac(domain)
    assert total==2**n*z0**2
    assert paired=={b:m/total for b,m in plus.items()}
    print(name,"centers",len(exact),"sizes",sorted({b.bit_count() for b in exact}),
          "outer arm counts",sorted({4-(all_marks & b).bit_count() for b in exact}),
          "Cpi P4",sum(paired.values()))


if __name__=="__main__":
    tails = [(j,j+4) for j in range(4)]
    k4 = [(u,v) for u in range(4,8) for v in range(u+1,8)]
    verify(tails+k4,(0,1,2,3),"tetrahedron with tails")
    verify(tails+k4,(0,1,6,7),"two internal marks")
    verify([(4,5),(5,6),(6,7),(7,4),(0,4),(1,4),(2,6),(3,6)],(0,1,2,3),"shared ports")
