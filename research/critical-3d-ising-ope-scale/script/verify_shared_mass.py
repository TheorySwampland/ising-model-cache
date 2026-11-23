"""Exact shared-mass and complete-response audit under the original FK weights.

Run from this unit: uv run python script/verify_shared_mass.py

This is the same filled eight-spin NN cube as verify_weighted_cluster.py,
at tanh(beta)=1/5, with the same four-spin far source and frozen native
exit source. It is an algebra/cancellation diagnostic, NOT a critical
thick-block test or an example disproving BT27. The exit source overlaps
the far source in this finite graph.

The complete tilt is parametrized by x=exp(u/8)-1 in [0,1/100]. Every
FK weight is an exact polynomial in x; all six remote pairs are present.
Derivative-polynomial certificates give ranges throughout this interval,
and hence also for the actual u-averages. No logarithm is made rational.

The nontrivial L=2 cutoff keeps the full law's centering v_u. Its removed
tail is explicitly measured; L=2 is NOT claimed to pay a small WT error.
No geometric exit-count inequality is used by this script.

For Z=sum_C U_C*m_C and K=sum_C (U_C*m_C)^2, concentration means
E[K]/E[Z^2], the collision fraction under the actual Z^2-biased law.
Retained expectations include the cutoff indicator without renormalizing;
reported conditional variance/covariance include its probability factor.
"""

from fractions import Fraction as Q
from functools import cache
from math import comb

from verify_weighted_cluster import (
    EDGE, FAR, FAR_MASK, G_UPPER, LAMBDA_UPPER, NEAR, NEAR_MASK,
    NEW_PAIR, SpinLaw, partition,
)


H = Q(1, 100)


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return tuple(p)


def add(p, q):
    return trim((p[i] if i < len(p) else 0)+(q[i] if i < len(q) else 0)
                for i in range(max(len(p), len(q))))


def scale(p, a):
    return trim(a*x for x in p)


def sub(p, q):
    return add(p, scale(q, -1))


def mul(p, q):
    out = [0]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i+j] += x*y
    return trim(out)


def derivative(p):
    return trim([i*p[i] for i in range(1, len(p))] or [0])


def value(p, x):
    out = Q(0)
    for coefficient in reversed(p):
        out = out*x+coefficient
    return out


def equal_ratio(p, q, r, s):
    assert sub(mul(p, s), mul(r, q)) == (0,)


@cache
def mass(block):
    """Own mass features; no call to the old exit-count feature check."""
    pair = tuple(((b & NEAR_MASK).bit_count(), (b & FAR_MASK).bit_count())
                 for b in block)
    n2 = sum(n*n for n, f in pair)
    nf = sum(n*f for n, f in pair)
    f2 = sum(f*f for n, f in pair)
    knn = sum(n*n*f*f for n, f in pair)
    knf = sum(n*f*f*f for n, f in pair)
    # Collective Hoelder K_U >= Z_U^3 / b_U, with sum U_C=4*alpha,
    # sum m_C=1 and magnetic coefficient 1/4. No cluster count enters.
    assert 16*knn >= nf**3
    assert nf*nf >= knn and nf*f2 >= knf
    return dict(n2=n2, nf=nf, f2=f2, knn=knn, knf=knf,
                ju=nf*nf-knn, jw=nf*f2-knf)


def actual_fk_polynomial():
    """Enumerate all 2^14 original edge states, including all remote pairs."""
    edges = EDGE+NEW_PAIR
    out = {}
    for bits in range(1 << len(edges)):
        block = partition(bits, edges)
        far_nn = diagonal = other_nn = 0
        for i, edge in enumerate(edges):
            if not bits & (1 << i):
                continue
            if edge in NEW_PAIR:
                diagonal += 1
            elif edge[0] in FAR and edge[1] in FAR:
                far_nn += 1
            else:
                other_nn += 1
        # Four far NN: open 1+3x, closed 2. Two added diagonals:
        # open x, closed 1. Eight other NN: open 1, closed 2.
        factor = 2**(len(block)+12-far_nn-other_nn)
        coefficients = out.setdefault(block, [0]*7)
        for k in range(far_nn+1):
            coefficients[diagonal+k] += factor*comb(far_nn, k)*3**k
    return {block: trim(p) for block, p in out.items()}


def numerator(law, observable):
    out = (0,)
    for block, polynomial in law.items():
        out = add(out, scale(polynomial, observable(mass(block))))
    return out


def certify_range(name, p, q, low, high):
    """Prove a whole-interval range using an exact derivative sign."""
    assert q[0] > 0 and all(x >= 0 for x in q), name
    d = sub(mul(derivative(p), q), mul(p, derivative(q)))
    # For 0 <= x <= H, dropping positive nonconstant terms bounds below;
    # dropping negative nonconstant terms bounds above.
    lower_d = d[0]+sum(c*H**i for i, c in enumerate(d[1:], 1) if c < 0)
    upper_d = d[0]+sum(c*H**i for i, c in enumerate(d[1:], 1) if c > 0)
    left, right = value(p, Q(0))/value(q, Q(0)), value(p, H)/value(q, H)
    if lower_d >= 0:
        minimum, maximum = left, right
    else:
        assert upper_d <= 0, (name, "derivative sign not certified")
        minimum, maximum = right, left
    assert Q(low) <= minimum <= maximum <= Q(high), name
    return (low, high), (left, right)


def main():
    base, tilted = SpinLaw(False), SpinLaw(True)
    fn, ff = base.gain(NEAR[0]), base.gain(FAR[0])
    alpha, gamma, magnetic, v = 1/(4*fn), 1/(4*ff), Q(1, 4), ff
    assert alpha*magnetic*base.moment(1, 1) == 1
    assert gamma*magnetic*base.moment(0, 2) == 1
    k0 = max(Q(1), v*alpha**2*base.moment(2, 0),
             v*alpha*gamma*base.moment(1, 1))
    kbar = k0+LAMBDA_UPPER*G_UPPER

    law = actual_fk_polynomial()
    z = numerator(law, lambda f: 1)
    z2 = mul(z, z)
    assert value(z, Q(0)) == base.z
    assert value(z, H)*100**6 == 101**2*tilted.z

    def observable(f):
        return dict(probability=Q(1), Z=alpha*magnetic*f['nf'],
                    ZW=gamma*magnetic*f['f2'],
                    Z2=alpha**2*magnetic**2*f['nf']**2,
                    K=alpha**2*magnetic**2*f['knn'],
                    A=alpha**2*f['n2'], S=magnetic**2*f['f2'],
                    AS=alpha**2*magnetic**2*f['n2']*f['f2'],
                    AW=alpha*gamma*f['nf'],
                    AWS=alpha*gamma*magnetic**2*f['nf']*f['f2'],
                    JU=alpha**2*magnetic**2*f['ju'],
                    JW=alpha*gamma*magnetic**2*f['jw'])

    key = tuple(observable(mass(next(iter(law)))))

    def gather(cut):
        def keep(f):
            return (not cut or (v*alpha**2*f['n2'] <= 2*kbar
                                and magnetic**2*f['f2'] <= 2*G_UPPER*v))
        return {k: numerator(law, lambda f: observable(f)[k] if keep(f) else 0)
                for k in key}

    full, kept = gather(False), gather(True)
    ns = full['S']

    def response(n):
        da, das = sub(n['AW'], n['A']), sub(n['AWS'], n['AS'])
        joined = sub(n['JW'], n['JU'])
        return add(mul(joined, z),
                   scale(sub(mul(das, z), mul(da, ns)), Q(1, 2)))

    r = response(full)
    rg = response(kept)
    variance = sub(mul(full['Z2'], z), mul(full['Z'], full['Z']))
    covariance = scale(sub(mul(full['AS'], z), mul(full['A'], ns)), Q(1, 2))
    qu = sub(sub(mul(full['K'], z), variance), covariance)
    rw = add(mul(full['JW'], z), scale(
        sub(mul(full['AWS'], z), mul(full['AW'], ns)), Q(1, 2)))
    qw = sub(mul(full['Z'], full['ZW']), rw)
    drift = sub(mul(full['Z'], full['ZW']), mul(full['Z'], full['Z']))
    assert sub(r, sub(add(drift, qu), qw)) == (0,)

    # Every full-law response endpoint also matches the independent spin sum.
    total = []
    for x, spin in ((Q(0), base), (H, tilted)):
        vu = magnetic**2*spin.moment(0, 2)
        mean = alpha*gamma*spin.moment(1, 1)-alpha**2*spin.moment(2, 0)
        mixed = magnetic**2*(alpha*gamma*spin.moment(1, 3)
                              -alpha**2*spin.moment(2, 2))
        assert value(r, x)/value(z2, x) == (mixed-vu*mean)/2
        assert value(qu, x) >= 0 and value(qw, x) >= 0
        assert 0 <= value(variance, x)+value(covariance, x) <= value(mul(full['K'], z), x)
        total.append(mean)

    # Conditional identities below are identities of integrals, without any
    # assumption that FK association survives restriction to G_2.
    np = kept['probability']
    zg = mul(z, np)
    zg2 = mul(z2, np)
    varg = sub(mul(kept['Z2'], np), mul(kept['Z'], kept['Z']))
    covg = scale(sub(mul(kept['AS'], np), mul(kept['A'], kept['S'])), Q(1, 2))
    shift = scale(mul(kept['A'], sub(mul(kept['S'], z), mul(np, ns))), Q(1, 2))
    centered = scale(sub(mul(kept['AS'], z), mul(kept['A'], ns)), Q(1, 2))
    equal_ratio(centered, z2, add(mul(covg, z), shift), zg2)
    # R_UU^G = conditional unnormalized variance + squared retained mean/p
    #          - E_G K + conditional covariance/2 + full-centering shift.
    ru = add(mul(kept['JU'], z), centered)
    variance_plus_mean = add(varg, mul(kept['Z'], kept['Z']))
    reconstructed = add(mul(sub(variance_plus_mean, mul(kept['K'], np)), z),
                        add(mul(covg, z), shift))
    equal_ratio(ru, z2, reconstructed, zg2)

    entries = [
        ('full concentration', full['K'], full['Z2'], '0.907', '0.911'),
        ('full E K', full['K'], z, '2.489', '2.582'),
        ('full Var Z', variance, z2, '1.744', '1.805'),
        ('full covariance/2', covariance, z2, '0.120', '0.125'),
        ('full q_UU', qu, z2, '0.625', '0.653'),
        ('full q_WU', qw, z2, '0.484', '0.511'),
        ('full gain drift', drift, z2, '0', '0.000054'),
        ('full response', r, z2, '0.140', '0.143'),
        ('retained probability', np, z, '0.932', '0.937'),
        ('retained concentration', kept['K'], kept['Z2'], '0.855', '0.859'),
        ('retained E K', kept['K'], z, '1.510', '1.539'),
        ('retained conditional Var Z', varg, zg, '1.048', '1.066'),
        ('retained conditional covariance/2', covg, zg, '0.0365', '0.0368'),
        ('retained centering shift', shift, zg2, '-0.331', '-0.301'),
        ('retained centered covariance/2', centered, z2, '-0.294', '-0.265'),
        ('retained response', rg, z2, '0.406', '0.434'),
        ('discarded response', sub(r, rg), z2, '-0.291', '-0.265'),
    ]
    certified = {}
    for name, p, q, low, high in entries:
        certified[name] = certify_range(name, p, q, low, high)
    assert certified['full concentration'][1][0] == Q(18394, 20277)

    # The total finite response is delta/u. Four and five alternating log
    # terms rigorously bound u=8 log(1+H), rather than replacing it by a rational.
    log_lower = sum((-1)**(k+1)*H**k/k for k in range(1, 5))
    log_upper = log_lower+H**5/5
    delta = total[1]-total[0]
    assert Q('0.141')*8*log_upper < delta < Q('0.142')*8*log_lower

    print('Original FK weights: 16384 edge states,', len(law), 'partitions; all six far pairs.')
    print('Collective Hoelder verified on every partition; no geometric exit count used.')
    print('All ranges certified for every x=exp(u/8)-1 in [0,1/100], hence for u-averages.')
    for name in ('full concentration', 'full E K', 'full Var Z',
                 'full covariance/2', 'full q_UU', 'full q_WU',
                 'full gain drift', 'full response'):
        low, high = certified[name][0]
        print(f'{name}: [{low}, {high}]')
    print('Full ledger: q_UU = E K - Var Z - covariance/2; response = drift + q_UU - q_WU.')
    print('Finite-tilt average response is in (0.141,0.142), using exact logarithm bounds.')
    for name in ('retained probability', 'retained concentration',
                 'retained conditional covariance/2', 'retained centering shift',
                 'retained centered covariance/2', 'retained response', 'discarded response'):
        low, high = certified[name][0]
        print(f'L=2 {name}: [{low}, {high}]')
    print('L=2 is a nontrivial identity audit; its tail is NOT a paid-small WT truncation.')
    print('All exact checks passed. No critical thick-block claim or BT27 failure example is inferred.')


if __name__ == '__main__':
    main()
