"""Exact finite-graph checks of the marked-current four-point bound.

Take exp(J)=2 on each listed edge. At zero source, one edge's integer
weights for zero, positive even and odd are proportional to 4, 1 and 3.
All distributions below are calculated before applying any switching.
"""

from collections import Counter
from fractions import Fraction
from itertools import product


def component(start, mask, edges):
    reached = 1 << start
    while True:
        previous = reached
        for i, (x, y) in enumerate(edges):
            both = (1 << x) | (1 << y)
            if (mask >> i) & 1 and reached & both:
                reached |= both
        if reached == previous:
            return reached


def current_weights(f, edges):
    source = Counter()
    vacuum = Counter()
    for statuses in product(range(3), repeat=len(edges)):
        mask = 0
        boundary = 0
        weight = 1
        for i, ((x, y), state) in enumerate(zip(edges, statuses)):
            if state:
                mask |= 1 << i
            if state == 2:
                boundary ^= (1 << x) | (1 << y)
            weight *= (4, 1, 3)[state]
        odd = [v for v in range(len(f)) if (boundary >> v) & 1]
        if len(odd) == 2:
            x, y = odd
            source[(mask, x, component(x, mask, edges))] += 2 * f[x] * f[y] * weight
        elif not odd:
            vacuum[mask] += weight
            for x, amplitude in enumerate(f):
                source[(mask, x, component(x, mask, edges))] += amplitude ** 2 * weight
    return source, vacuum


def conditional_hit(f, edges):
    source, vacuum = current_weights(f, edges)
    joint = Counter()
    for (mask, x, native_root), source_weight in source.items():
        for empty_mask, vacuum_weight in vacuum.items():
            full_root = component(x, mask | empty_mask, edges)
            joint[(native_root, full_root)] += source_weight * vacuum_weight
    full = Counter()
    for (_, full_root), w in joint.items():
        full[full_root] += w
    hit_mass = [0] * len(f)
    marked_mass = [0] * len(f)
    for (native_root, left), w in joint.items():
        for right, v in full.items():
            for x in range(len(f)):
                if ((left & right) >> x) & 1:
                    marked_mass[x] += w * v
                    if native_root & right:
                        hit_mass[x] += w * v
    return [Fraction(h, m) for h, m in zip(hit_mass, marked_mass) if m]


def spin_bound(f, a, edges):
    n = len(f)
    partition = 0
    second = 0
    fourth = 0
    correlations = [[0] * n for _ in range(n)]
    for spins in product((-1, 1), repeat=n):
        w = 4 ** sum(spins[i] == spins[j] for i, j in edges)
        magnetic = sum(v * s for v, s in zip(f, spins))
        partition += w
        second += w * magnetic ** 2
        fourth += w * magnetic ** 4
        for i in range(n):
            for j in range(n):
                correlations[i][j] += w * spins[i] * spins[j]
    g = [[Fraction(v, partition) for v in row] for row in correlations]
    response = [sum(c * y for c, y in zip(row, f)) for row in g]
    numerator = sum(t * m ** 2 for t, m in zip(a, response)) ** 2
    denominator = sum(a[i] * a[j] * g[i][j] ** 2 for i in range(n) for j in range(n))
    deficit = 3 * Fraction(second, partition) ** 2 - Fraction(fourth, partition)
    assert 9 * denominator * deficit >= numerator
    return deficit


def main():
    cases = [
        ([(0, 1), (1, 2), (2, 3)], (1, 2, 1, 0), (2, 0, 1, 3)),
        ([(0, 1), (1, 2), (2, 3), (3, 0)], (1, 1, 1, 1), (1, 1, 1, 1)),
        ([(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)], (1, 3, 1, 2), (2, 1, 5, 1)),
        ([(0, 1), (2, 3)], (0, 1, 1, 0), (1, 0, 1, 0)),
    ]
    for edges, f, a in cases:
        hit = conditional_hit(f, edges)
        assert min(hit) >= Fraction(2, 3)
        deficit = spin_bound(f, a, edges)
        print(f"{len(edges)} edges, min conditional hit {min(hit)}, fourth deficit {deficit}")


if __name__ == "__main__":
    main()
