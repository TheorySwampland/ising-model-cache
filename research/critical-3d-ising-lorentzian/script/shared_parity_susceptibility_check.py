"""Check the common-parity mixture, its FK completion and two arbitrary signed reports on two squares."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def main():
    edges = ((0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5))
    spins = list(product((-1, 1), repeat=6))
    marks = (1, 2, 1, 1, 2, 1)
    pi = [Q(a, sum(marks)) for a in marks]
    target = [sum(p*x for p, x in zip(pi, s)) for s in spins]
    # t=1/3 for each original edge; use the unnormalized weights 3+s_x s_y.
    magnetic = [prod(3+s[x]*s[y] for x, y in edges) for s in spins]
    total = sum(magnetic)
    truth = {s: Q(0) for s in spins}
    for s, a in zip(spins, magnetic):
        for r, b in zip(spins, magnetic):
            q = tuple(x*y for x, y in zip(s, r))
            truth[q] += Q(a*b, total**2)

    def parts(mask):
        components = [{i} for i in range(6)]
        for j, (a, b) in enumerate(edges):
            if mask >> j & 1:
                merged = components[a] | components[b]
                for v in merged:
                    components[v] = merged
        return components

    even = {}
    for mask in range(1 << len(edges)):
        boundary = 0
        for j, (a, b) in enumerate(edges):
            if mask >> j & 1:
                boundary ^= (1 << a) ^ (1 << b)
        if not boundary:
            even[mask] = Q(1, 3)**mask.bit_count()
    loop = {mask: sum(w*even[other ^ mask] for other, w in even.items())/sum(even.values())**2 for mask in even}
    mixture = dict.fromkeys(spins, Q(0))
    gain_bound = Q(0)
    for mask, mass in loop.items():
        weak = [prod(9+s[x]*s[y] for x, y in edges)
                if all(s[x] == s[y] for j, (x, y) in enumerate(edges) if mask >> j & 1) else 0 for s in spins]
        z = sum(weak)
        for s, w in zip(spins, weak):
            mixture[s] += mass*Q(w, z)
        chi = [sum(w*y*s[x] for s, w, y in zip(spins, weak, target))/z for x in range(6)]
        # The FK odds on a closed-parity edge are cosh(2 beta)-1=1/4.
        fk_sum, fk_chi = Q(0), [Q(0)]*6
        for occupied in range(1 << len(edges)):
            if occupied & mask != mask:
                continue
            clusters = parts(occupied)
            k = sum(i == min(c) for i, c in enumerate(clusters))
            w = Q(2**k, 4**(occupied ^ mask).bit_count())
            fk_sum += w
            for i, c in enumerate(clusters):
                fk_chi[i] += w*sum(pi[v] for v in c)
        assert chi == [c/fk_sum for c in fk_chi]
        gain_bound += mass*sum(p*c*c for p, c in zip(pi, chi))
    assert mixture == truth
    learned = Q(0)
    for x in range(6):
        for y in range(6):
            groups = {}
            for s, value in zip(spins, target):
                key = (s[x], s[y])
                weight, first = groups.get(key, (0, 0))
                groups[key] = weight+truth[s], first+truth[s]*value
            learned += pi[x]*pi[y]*sum(first**2/weight for weight, first in groups.values())
    assert 0 < learned <= 2*gain_bound
    print(f'{len(loop)} shared parities, {len(truth)} overlap patterns; '
          f'two-report explained variance {float(learned):.7f}, bound {float(2*gain_bound):.7f}')


if __name__ == '__main__':
    main()
