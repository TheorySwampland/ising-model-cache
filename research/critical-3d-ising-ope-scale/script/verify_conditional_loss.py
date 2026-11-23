"""Exact checks for work/conditional-variance-loss.md.

Run: uv run python script/verify_conditional_loss.py
All assertions use integer/rational spin sums. The finite quadratic tilt
has tanh(s)=1/10; s itself is never replaced by the rational number 1/10.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def law(n, edges, fields=None):
    fields = fields or [Q(0)]*n
    result = []
    for spin in product((-1, 1), repeat=n):
        weight = prod(1+t*spin[i]*spin[j] for i, j, t in edges)
        weight *= prod(1+fields[i]*spin[i] for i in range(n))
        result.append((spin, weight))
    return result


def mean(sample, observable):
    return sum((w*observable(s) for s, w in sample), Q(0))/sum(w for s, w in sample)


def covariance(sample, sites):
    m = [mean(sample, lambda s, i=i: s[i]) for i in sites]
    return [[mean(sample, lambda s, i=i, j=j: s[i]*s[j])-m[k]*m[l]
             for l, j in enumerate(sites)] for k, i in enumerate(sites)]


def conditional(sample, observed, observable):
    grouped = {}
    for spin, weight in sample:
        key = tuple(spin[i] for i in observed)
        z, m, m2 = grouped.get(key, (Q(0), Q(0), Q(0)))
        value = observable(spin)
        grouped[key] = z+weight, m+weight*value, m2+weight*value*value
    return {key: (z, m/z, m2/z-(m/z)**2) for key, (z, m, m2) in grouped.items()}


def solve(matrix, vector):
    a = [list(row)+[value] for row, value in zip(matrix, vector)]
    for k in range(len(a)):
        pivot = next(i for i in range(k, len(a)) if a[i][k])
        a[k], a[pivot] = a[pivot], a[k]
        scale = a[k][k]
        a[k] = [x/scale for x in a[k]]
        for i in range(len(a)):
            if i != k:
                scale = a[i][k]
                a[i] = [x-scale*y for x, y in zip(a[i], a[k])]
    return [row[-1] for row in a]


def colored_comparison():
    n = 4
    edges = ((0, 1, Q(1, 3)), (1, 2, Q(1, 4)), (2, 3, Q(1, 2)),
             (0, 3, Q(1, 5)), (0, 2, Q(1, 6)))
    # exp(h) and exp(H) are rational, with H>=|h| componentwise.
    eh = (Q(2), Q(1, 2), Q(1), Q(1, 3))
    eH = (Q(3), Q(3), Q(2), Q(4))
    assert all(eH[i] >= max(eh[i], 1/eh[i]) for i in range(n))
    th = [(x*x-1)/(x*x+1) for x in eh]
    tH = [(x*x-1)/(x*x+1) for x in eH]
    ch, cH = covariance(law(n, edges, th), range(n)), covariance(law(n, edges, tH), range(n))
    color_field = ([eH[i]*eh[i] for i in range(n)], [eH[i]/eh[i] for i in range(n)])

    def color(active, field):
        sites = [i for i in range(n) if active >> i & 1]
        z, moment = Q(0), [Q(0)]*n
        for values in product((-1, 1), repeat=len(sites)):
            spin = dict(zip(sites, values))
            weight = prod(((1+t)/(1-t))**(spin[i]*spin[j])
                          for i, j, t in edges if i in spin and j in spin)
            weight *= prod(field[i]**spin[i] for i in sites)
            z += weight
            for i in sites:
                moment[i] += weight*spin[i]
        return z, [x/z for x in moment]

    full = (1 << n)-1
    zu = [color(a, color_field[0]) for a in range(1 << n)]
    zv = [color(a, color_field[1]) for a in range(1 << n)]
    mass = [zu[a][0]*zv[full ^ a][0] for a in range(1 << n)]
    for a in range(1 << n):
        for b in range(1 << n):
            for z in (zu, zv):
                assert z[a | b][0]*z[a & b][0] >= z[a][0]*z[b][0]
            assert mass[a | b]*mass[a & b] >= mass[a]*mass[b]
            if a & b == a:
                assert all(zu[a][1][i] <= zu[b][1][i] for i in range(n))
                assert all(zv[full ^ a][1][i] >= zv[full ^ b][1][i] for i in range(n))
    total = sum(mass)
    mu = [sum(mass[a]*zu[a][1][i] for a in range(1 << n))/total for i in range(n)]
    mv = [sum(mass[a]*zv[full ^ a][1][i] for a in range(1 << n))/total for i in range(n)]
    cross = [[sum(mass[a]*zu[a][1][i]*zv[full ^ a][1][j]
                  for a in range(1 << n))/total-mu[i]*mv[j]
              for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            assert cross[i][j] <= 0
            assert ch[i][j]-cH[i][j] == -2*(cross[i][j]+cross[j][i]) >= 0
    print("Colored proof: exact covariance identity, all set lattice inequalities and monotone means passed.")


def two_port_native():
    coordinate = ((0, 0), (1, 0), (1, 1), (0, 1), (-1, 0), (2, 1), (-2, 0), (3, 1))
    edge_pair = [(i, j) for i, j in combinations(range(8), 2)
                 if sum(abs(a-b) for a, b in zip(coordinate[i], coordinate[j])) == 1]
    edges = tuple((i, j, Q(1, 5)) for i, j in edge_pair)
    sample = law(8, edges)
    tilted = [(spin, weight*(10+spin[6]*spin[7])) for spin, weight in sample]
    magnetic = lambda s: s[6]+s[7]
    f = [mean(sample, lambda s, i=i: s[i]*magnetic(s)) for i in range(8)]
    assert f[4] == f[5]
    mu = Q(1, 4)
    u = lambda s: sum(mu*s[i]/f[i] for i in range(4))
    out = lambda s: (s[4]+s[5])/(2*f[4])
    assert mean(sample, lambda s: u(s)*magnetic(s)) == mean(sample, lambda s: out(s)*magnetic(s)) == 1
    neighbor = {i: [j if x == i else x for x, j in edge_pair if i in (x, j)] for i in range(4)}
    transition = {i: {j: f[j]/sum(f[z] for z in neighbor[i]) for j in neighbor[i]} for i in range(4)}
    matrix = [[Q(i == j)-transition[i].get(j, Q(0)) for j in range(4)] for i in range(4)]
    hit_a = solve(matrix, [transition[i].get(4, Q(0)) for i in range(4)])
    assert sum(mu*x for x in hit_a) == Q(1, 2)

    grouped = conditional(sample, (4, 5, 6, 7), u)
    v_by_product = {}
    for signs, (weight, conditional_mean, variance) in grouped.items():
        assert conditional_mean == (signs[0]+signs[1])/(2*f[4])
        key = signs[0]*signs[1]
        assert key not in v_by_product or v_by_product[key] == variance
        v_by_product[key] = variance
    gp = covariance([(s, w) for s, w in sample if s[4] == s[5] == 1], range(4))
    gm = covariance([(s, w) for s, w in sample if s[4] == 1 and s[5] == -1], range(4))
    assert all(gm[i][j] >= gp[i][j] for i in range(4) for j in range(4))
    assert v_by_product[-1] >= v_by_product[1]
    loss = mean(sample, lambda s: v_by_product[s[4]*s[5]])-mean(tilted, lambda s: v_by_product[s[4]*s[5]])
    port_increment = mean(tilted, lambda s: s[4]*s[5])-mean(sample, lambda s: s[4]*s[5])
    assert loss == (v_by_product[-1]-v_by_product[1])*port_increment/2 > 0
    native_numerator = mean(sample, lambda s: (u(s)-out(s))*u(s))-mean(tilted, lambda s: (u(s)-out(s))*u(s))
    assert native_numerator == loss
    assert Q(10, 99)*mean(sample, lambda s: magnetic(s)**2) < Q(1, 4)
    print("Symmetric two-port loop: actual native exit, nonlinear mean equality and finite response sign passed.")


def counter_summary(sample, observed, source):
    grouped = conditional(sample, observed, source)
    result = {}
    for sign in (1, -1):
        rows = [(weight, m, variance) for (a, b, c, d), (weight, m, variance) in grouped.items()
                if c == -1 and d == 1 and a*b == sign]
        result[sign] = sum(w*variance for w, m, variance in rows)/sum(w for w, m, variance in rows)
    return grouped, result[1]-result[-1], result


def four_port_counter():
    j, a, b = Q(1, 3), Q(1, 2), Q(2, 3)
    edges = ((0, 1, j), (0, 2, a), (0, 4, a), (1, 3, b), (1, 5, b))
    sample = law(6, edges)
    grouped, increase, fixed = counter_summary(sample, (2, 3, 4, 5), lambda s: s[0])
    assert fixed == {1: Q(9, 13), -1: Q(33, 49)}
    assert increase == Q(12, 637)
    symbolic = 4*a**4*b*b*(1-a*a)*(1-b*b)/((1+a*a)*(1+b*b)*(1+a*a+b*b-3*a*a*b*b))
    assert increase == symbolic
    result = {}
    for sign in (1, -1):
        rows = [(w, m, variance) for (aa, bb, cc, dd), (w, m, variance) in grouped.items()
                if aa == 1 and bb == sign]
        z = sum(w for w, m, variance in rows)
        average_mean = sum(w*m for w, m, variance in rows)/z
        risk = sum(w*variance for w, m, variance in rows)/z
        explained = sum(w*m*m for w, m, variance in rows)/z-average_mean**2
        total = 1-average_mean**2
        assert risk+explained == total
        result[sign] = (risk, total, explained)
    assert result[1] == (Q(31, 65), Q(231, 400), Q(523, 5200))
    assert result[-1] == (Q(435, 637), Q(231, 256), Q(35787, 163072))
    assert result[1][0]-result[-1][0] == -Q(656, 3185)
    assert result[1][2]-result[-1][2] == -Q(484643, 4076800)

    # Homogeneous induced nearest-neighbor realization: all intermediate sites hidden.
    coordinate = ((0, 0), (3, 0), (1, 0), (2, 0), (0, 1), (0, -1),
                  (0, 2), (3, 1), (0, -2), (3, -1))
    pair = tuple((i, k) for i, k in combinations(range(10), 2)
                 if sum(abs(x-y) for x, y in zip(coordinate[i], coordinate[k])) == 1)
    assert len(pair) == 9
    t = Q(1, 2)
    homogeneous = law(10, tuple((i, k, t) for i, k in pair))
    _, increase, _ = counter_summary(homogeneous, (6, 7, 8, 9), lambda s: s[0])
    assert increase == 4*t**10*(1-t*t)/((1+t**4)*(1+2*t*t+3*t**4)) == Q(1, 612)
    print("Four-port test: conditioned increase 12/637; full mean decrease -656/3185; mean correction checked.")
    print("Homogeneous induced 10-spin tree: conditioned increase 1/612, all intermediate sites integrated.")


if __name__ == "__main__":
    colored_comparison()
    two_port_native()
    four_port_counter()
    print("All exact assertions passed; no many-port critical strictness is inferred.")
