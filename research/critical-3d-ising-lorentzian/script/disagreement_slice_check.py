"""Enumerate the free eight-spin cube and both replicas using integer Boltzmann weights."""
from fractions import Fraction as Q
from itertools import product


def covariance(weight, x, y):
    return sum(p*a*b for p, a, b in zip(weight, x, y))-sum(p*a for p, a in zip(weight, x))*sum(p*b for p, b in zip(weight, y))


def main():
    spins = list(product((-1, 1), repeat=8))
    edges = [(x, x ^ d) for x in range(8) for d in (1, 2, 4) if not x & d]
    weights = []
    for s in spins:
        w = 1
        for x, y in edges:
            w *= 9+2*s[x]*s[y]
        weights.append(w)
    total = sum(weights)
    # The two normalized time-slice probes and one bulk overlap probe.
    g = [Q(sum(s[:4]), 4) for s in spins]
    h = [Q(sum(s[4:]), 4) for s in spins]
    source = [Q(w, total) for w in weights]
    gg = covariance(source, g, g)
    hh = covariance(source, h, h)
    gh = covariance(source, g, h)
    original = gg*hh+2*gh**2-sum(p*x*x*y*y for p, x, y in zip(source, g, h))
    # Accumulate integer moments of the unscaled difference first. In these binary labels
    # the XOR mask is 1 at disagreement, so the physical overlap at site i is 1-2*bit_i.
    rows = []
    for mask in range(256):
        z = lo = hi = cross = fourth = 0
        for i, s in enumerate(spins):
            j = i ^ mask
            w = weights[i]*weights[j]
            a = sum(s[:4])-sum(spins[j][:4])
            b = sum(s[4:])-sum(spins[j][4:])
            z += w
            lo += w*a*a
            hi += w*b*b
            cross += w*a*b
            fourth += w*(a*b)**2
        aa, bb, ab = (Q(x, 32*z) for x in (lo, hi, cross))
        gap = aa*bb+2*ab**2-Q(fourth, 1024*z)
        if gap < 0:
            raise ArithmeticError('negative conditional Ursell deficit')
        rows.append((Q(z, total**2), aa, bb, ab, Q(8-2*mask.bit_count(), 8), gap))
    p, aa, bb, ab, overlap, gap = zip(*rows)
    conditional = sum(w*d for w, d in zip(p, gap))
    crossed = covariance(p, aa, bb)
    variance = covariance(p, ab, ab)
    observed = covariance(p, ab, overlap)
    predicted = 0
    for j in range(8):
        s = [row[j] for row in spins]
        predicted -= covariance(source, g, s)*covariance(source, h, s)/8
    lower = 2*observed**2/covariance(p, overlap, overlap)
    opposite = covariance(p, ab, tuple(reversed(ab)))
    assert sum(p) == 1 and conditional == original/2+crossed+2*variance
    assert observed == predicted and crossed >= 0 and conditional >= lower > 0
    assert -2*opposite == original
    for label, value in [('original', original), ('annealed domain', conditional), ('overlap lower', lower),
                         ('same-sign variance', variance), ('opposite-domain covariance', opposite)]:
        print(f'{label:26s} {float(value):.10f}')


if __name__ == '__main__':
    main()
