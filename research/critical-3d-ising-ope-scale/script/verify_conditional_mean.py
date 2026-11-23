"""Exact certificate for the connected-comb conditional-mean obstruction.

Run from this unit: uv run python script/verify_conditional_mean.py
All assertions use integers or fractions. The all-N asymptotic bounds are
proved in work/conditional-mean-obstruction.md, not inferred from samples.
"""

from collections import deque
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def star_certificate():
    """Sum all 128 configurations of a center and its six neighbors."""
    sample = []
    for spin in product((-1, 1), repeat=7):
        weight = prod(5 + spin[0] * spin[z] for z in range(1, 7))
        normal = sum(spin[1:])
        power = abs(normal)
        conditional = Q(3**power - 2**power, 3**power + 2**power)
        if normal < 0:
            conditional = -conditional
        predictor = Q(normal, 6)
        sample.append((spin, weight, conditional, predictor,
                       conditional - predictor))
    partition = sum(row[1] for row in sample)

    def mean(function):
        return sum((weight * function(spin, conditional, predictor, residual)
                    for spin, weight, conditional, predictor, residual in sample),
                   Q(0)) / partition

    t2 = mean(lambda spin, conditional, predictor, residual: conditional**2)
    w2 = mean(lambda spin, conditional, predictor, residual: predictor**2)
    d2 = mean(lambda spin, conditional, predictor, residual: residual**2)
    assert partition == 2 * 10**6
    assert t2 == Q(15577, 76921)
    assert w2 == Q(1, 5)
    assert d2 == Q(964, 384605) == t2 - w2
    for z in range(1, 7):
        assert mean(lambda spin, conditional, predictor, residual:
                    residual * spin[z]) == 0
        assert mean(lambda spin, conditional, predictor, residual:
                    (spin[0] - predictor) * spin[z]) == 0
    # Neighbor 1 is the attachment spin. Both exact conditional means vanish.
    for attachment in (-1, 1):
        conditioned_partition = sum(weight
                                    for spin, weight, conditional, predictor, residual in sample
                                    if spin[1] == attachment)
        assert sum((weight * residual
                    for spin, weight, conditional, predictor, residual in sample
                    if spin[1] == attachment), Q(0)) == 0
        # R = sigma_center - W is the full frozen native linear residual.
        assert sum((weight * (spin[0] - predictor)
                    for spin, weight, conditional, predictor, residual in sample
                    if spin[1] == attachment), Q(0)) == 0
        assert sum((weight * (spin[0] - predictor) * spin[0]
                    for spin, weight, conditional, predictor, residual in sample
                    if spin[1] == attachment), Q(0)) == Q(4, 5) * conditioned_partition
    print("128-state star: E[T^2] =", t2, "; E[W^2] =", w2,
          "; E[D^2] =", d2)
    print("All six linear orthogonalities and both attachment conditional means passed.")
    print("Both attachment values: E[R | attachment] = 0 and "
          "E[R sigma_center | attachment] = 4/5; exact zero-response certificate passed.")


def comb_geometry(n):
    spine = {(p, 0, 0) for p in range(4 * (n - 1) + 1)}
    center = tuple((4 * i, 2, 0) for i in range(n))
    vertex = set(spine)
    for i, c in enumerate(center):
        vertex.update({(4 * i, 1, 0), c,
                       (4 * i - 1, 2, 0), (4 * i + 1, 2, 0),
                       (4 * i, 3, 0), (4 * i, 2, -1), (4 * i, 2, 1)})
    vertex = tuple(sorted(vertex))
    edge = tuple((x, y) for x, y in combinations(vertex, 2)
                 if sum(abs(u - v) for u, v in zip(x, y)) == 1)
    neighbor = {x: [] for x in vertex}
    for e, (x, y) in enumerate(edge):
        neighbor[x].append((y, e))
        neighbor[y].append((x, e))
    assert len(vertex) == 11 * n - 3
    assert len(edge) == len(vertex) - 1
    assert all(len(neighbor[c]) == 6 for c in center)
    root = vertex[0]
    path = {root: 0}
    queue = deque([root])
    while queue:
        x = queue.popleft()
        for y, e in neighbor[x]:
            if y not in path:
                path[y] = path[x] ^ (1 << e)
                queue.append(y)
    assert len(path) == len(vertex)
    return vertex, center, neighbor, path


def comb_certificate(n):
    vertex, center, neighbor, path = comb_geometry(n)
    t = Q(1, 5)
    a = t**4
    b = t / (1 + 5 * t**2)

    def g(x, y):
        return t ** (path[x] ^ path[y]).bit_count()

    def moment4(x, y, z, w):
        return t ** (path[x] ^ path[y] ^ path[z] ^ path[w]).bit_count()

    # Sparse multiplication K C = I independently verifies full precision (CM6).
    for x in vertex:
        diagonal = 1 + len(neighbor[x]) * t**2 / (1 - t**2)
        for y in vertex:
            value = diagonal * g(x, y) - t / (1 - t**2) * sum(
                g(z, y) for z, _ in neighbor[x])
            assert value == int(x == y)
    for x in center:
        for y in vertex:
            if y != x:
                assert g(x, y) == b * sum(g(z, y) for z, _ in neighbor[x])
    # A strictly positive spine readout gives exactly constant center gain.
    spine = tuple((p, 0, 0) for p in range(4 * n - 3))
    coefficient = tuple(Q(1) if n == 1 else
                        (1 / (1 + t) if p in (0, len(spine) - 1)
                         else (1 - t) / (1 + t))
                        for p in range(len(spine)))
    response = {x: sum(coefficient[p] * g(x, y)
                       for p, y in enumerate(spine)) / n for x in vertex}
    assert all(response[x] == Q(1, n) for x in spine)
    assert all(response[x] == t**2 / n for x in center)
    assert all(x not in spine and all(z not in spine for z, _ in neighbor[x])
               for x in center)
    variance_far = sum(coefficient[p] * response[y]
                       for p, y in enumerate(spine)) / n
    assert variance_far == sum(coefficient) / n**2
    assert (1 - t) / ((1 + t) * n) <= variance_far <= Q(4, n)
    # This tests every repeated-label pattern as well as four distinct centers.
    cumulant_sum = Q(0)
    for index in product(range(n), repeat=4):
        x, y, z, w = (center[i] for i in index)
        q = (g(x, y) * g(z, w) + g(x, z) * g(y, w)
             + g(x, w) * g(y, z) - moment4(x, y, z, w))
        i, j, k, l = sorted(index)
        assert q == 2 * g(center[i], center[k]) * g(center[j], center[l])
        assert 0 <= q <= 2 * a ** (l - i)
        cumulant_sum += q
    variance = sum(g(x, y) for x in center for y in center) / n**2
    direct_variance = (n + 2 * t**4 * sum((n - m) * a**m
                                         for m in range(1, n))) / n**2
    assert variance == direct_variance
    assert Q(1, n) <= variance <= (1 + 2 * t**8 / (1 - t**4)) / n
    assert cumulant_sum <= 48 * n / (1 - a)**3
    binder = cumulant_sum / (n**4 * variance**2)
    assert binder <= 48 / ((1 - a)**3 * n)
    print(f"N={n}: induced tree has {len(vertex)} vertices; precision, uniform native gain, "
          f"and all {n**4} repeated-label cumulants passed.")


if __name__ == "__main__":
    star_certificate()
    for n in (1, 2, 4):
        comb_certificate(n)
    assert 1 + 2 * Q(1, 5)**8 / (1 - Q(1, 5)**4) == Q(195001, 195000)
    print("Exact conditional-mean certificate passed; no floating-point assertion used.")
