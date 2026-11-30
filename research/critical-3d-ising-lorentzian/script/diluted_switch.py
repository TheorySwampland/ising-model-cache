"""Check thinned parity switching and its quotient graph on a finite two-cycle example."""
from collections import defaultdict
from fractions import Fraction

from augmentation_ratio import subsets


edges = [(0,1),(1,2),(2,3),(3,0),(0,2),(1,4),(3,4)]
full = (1 << len(edges))-1
t = Fraction(1,5)
theta = t*t
i, z, j = 0, 2, 4


def boundary(mask):
    marks = 0
    for e,(v,w) in enumerate(edges):
        if mask & (1 << e):
            marks ^= (1 << v) ^ (1 << w)
    return marks


def cluster(mask, v):
    sites = 1 << v
    while True:
        snapshot = sites
        for e,(x,y) in enumerate(edges):
            ends = (1 << x) | (1 << y)
            if mask & (1 << e) and ends & sites:
                sites |= ends
        if sites == snapshot:
            return sites


def sector(first_source, second_source, v):
    weights = defaultdict(Fraction)
    active = augmented = total = Fraction()
    for x in subsets(full):
        if boundary(x)!=first_source:
            continue
        for y in subsets(full):
            if boundary(y)!=second_source:
                continue
            rho, common = x ^ y, x & y
            weight = t**(x.bit_count()+y.bit_count())
            total += weight
            weights[rho,common] += weight
            for kept in subsets(full ^ rho):
                sample = weight
                for e in range(len(edges)):
                    if rho & (1 << e):
                        continue
                    retention = v/theta if common & (1 << e) else v
                    sample *= retention if kept & (1 << e) else 1-retention
                active += sample*bool(cluster(rho | kept,z) & (1 << i))
                augmented += sample*bool(cluster(rho | kept | common,z) & (1 << i))
    assert active<=augmented
    return active, augmented, total, weights


if __name__ == "__main__":
    ab = (1 << i) ^ (1 << j)
    az = (1 << i) ^ (1 << z)
    zb = (1 << z) ^ (1 << j)
    for v in (0,theta/2,theta):
        left, augmented, den, base_weights = sector(ab,0,v)
        right, _, split_den, split_weights = sector(az,zb,v)
        assert left==right
        if v==theta:
            assert left==augmented==split_den
        for rho in subsets(full):
            if boundary(rho)!=ab:
                continue
            parts = {cluster(rho,k) for k in range(5)}
            count = 2**(rho.bit_count()-5+len(parts))
            for m in subsets(full ^ rho):
                for source,weights in ((ab,base_weights),(az,split_weights)):
                    ok = all(((source ^ boundary(m)) & s).bit_count()%2==0 for s in parts)
                    expected = ok*count*t**rho.bit_count()*theta**m.bit_count()
                    assert weights[rho,m]==expected
        print(v, "active", left/den, "visit", augmented/den, "split_survival", right/split_den)
