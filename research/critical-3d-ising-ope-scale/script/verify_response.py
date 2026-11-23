"""Exact finite Ising check for the conditional-spin residual sign.

Run from this unit with: uv run python script/verify_response.py
Only the Python standard library is used. No Monte Carlo or floating-point
arithmetic enters an assertion.
"""

from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import prod


def polynomial_certificate():
    """Verify both residual signs as integer polynomial identities."""
    def trim(a):
        a = list(a)
        while len(a) > 1 and a[-1] == 0:
            a.pop()
        return tuple(a)

    def add(a, b, sign=1):
        return trim((a[i] if i < len(a) else 0) + sign * (b[i] if i < len(b) else 0)
                    for i in range(max(len(a), len(b))))

    def mul(*factor):
        out = (1,)
        for a in factor:
            new = [0] * (len(out) + len(a) - 1)
            for i, x in enumerate(out):
                for j, y in enumerate(a):
                    new[i + j] += x * y
            out = trim(new)
        return out

    edge = ((0, 1), (0, 3), (1, 2), (1, 4), (2, 5), (3, 4),
            (3, 6), (4, 5), (4, 7), (5, 8), (6, 7), (7, 8))
    count = {}
    for selected in range(1 << len(edge)):
        boundary = 0
        for k, (i, j) in enumerate(edge):
            if selected & (1 << k):
                boundary ^= (1 << i) | (1 << j)
        count.setdefault(boundary, [0] * 13)[selected.bit_count()] += 1

    def z(*source):
        boundary = 0
        for i in source:
            boundary ^= 1 << i
        return trim(count.get(boundary, [0]))

    zero = z()
    f = add(z(7, 0), z(7, 1))
    sf, sc = (0,), (0,)
    c = add(mul(z(7, 3, 0, 1), zero), mul(z(7, 3), z(0, 1)), -1)
    for n in (4, 6, 8):
        sf = add(sf, add(z(n, 0), z(n, 1)))
        sc = add(sc, add(mul(z(n, 3, 0, 1), zero), mul(z(n, 3), z(0, 1)), -1))
    a = (1, 1, 3, -2, 3, 1, 1)
    b = (1, 1, 5, 0, 9, -1, 9)
    q = (1, 0, 0, 2, 1, 4, -2, 2)
    assert zero == (1, 0, 0, 0, 4, 0, 4, 0, 7)
    assert f == mul((0, 0, 1), (1, 1), (1, 1), a)
    assert sf == mul((0, 1), (1, 1), (1, 1), b)
    expected = mul((0,) * 9 + (2,), (1, -1), (1, -1), (1, -1),
                   (1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 0, 2, 0, 5), q)
    assert add(mul(c, sf), mul(f, sc), -1) == expected

    # Target y=4: the all-temperature negative residual certificate.
    c4 = add(mul(z(7, 4, 0, 1), zero), mul(z(7, 4), z(0, 1)), -1)
    sc4 = (0,)
    for n in (4, 6, 8):
        sc4 = add(sc4, add(mul(z(n, 4, 0, 1), zero), mul(z(n, 4), z(0, 1)), -1))
    sc_factor = (1, 0, 4, 0, 8, 0, 0, 0, 3)
    p = (2, 1, 6, -4, 12, 6, 20, -4, 18, 1, 6)
    assert c4 == mul((0, 0, 0, 0, 1), (1, 0, -1), (1, 0, -1),
                     (1, 0, -1), (1, 0, -1), (1, 0, 1), (1, 0, 1), (1, 0, 1))
    assert sc4 == mul((0, 0, 0, 1), (1, 0, -1), (1, 0, -1), (1, 0, -1), sc_factor)
    assert add(mul((1, 0, -1), (1, 0, 1), (1, 0, 1), (1, 0, 1), b),
               mul(a, sc_factor), -1) == mul((0, 0, 0, 0, -2), p)


def state_sum(coordinate, root=7, readout=(0, 1), target=3, validate_local=False):
    edge = tuple(
        (i, j)
        for i, j in combinations(range(len(coordinate)), 2)
        if sum(abs(a - b) for a, b in zip(coordinate[i], coordinate[j])) == 1
    )
    neighbor = tuple(j if i == root else i for i, j in edge if root in (i, j))
    # tanh(beta)=1/5. The common cosh(beta)/5 edge factor cancels.
    sample = []
    total = 0
    for bits in range(1 << len(coordinate)):
        spin = tuple(1 if bits & (1 << i) else -1 for i in range(len(coordinate)))
        weight = prod(5 + spin[i] * spin[j] for i, j in edge)
        magnetic = sum(spin[i] for i in readout)
        sample.append((spin, weight, magnetic))
        total += weight

    def mean(function):
        return sum((weight * function(spin, magnetic) for spin, weight, magnetic in sample), Q(0)) / total

    response = tuple(mean(lambda s, m, i=i: s[i] * m) for i in range(len(coordinate)))
    squared = mean(lambda s, m: m * m)

    @cache
    def even_covariance(i, j):
        return mean(lambda s, m: s[i] * s[j] * m * m) - mean(lambda s, m: s[i] * s[j]) * squared

    f_root = response[root]
    h_root = sum(response[j] for j in neighbor)
    coefficient = f_root / h_root
    c_root = even_covariance(root, target)
    c_neighbor = sum(even_covariance(j, target) for j in neighbor)
    residual = c_root - coefficient * c_neighbor

    # Integrating three pendant neighbors reduces their odd product to t^3 sigma_root.
    pendant = tuple(z for z in neighbor if sum(z in e for e in edge) == 1)
    pendant_validation = {}
    if len(pendant) == 3 and target not in pendant and not set(readout) & set(pendant):
        def triple(spin):
            return prod(spin[z] for z in pendant)

        f_triple = mean(lambda s, m: triple(s) * m)
        c_triple = mean(lambda s, m: triple(s) * s[target] * m * m) - mean(
            lambda s, m: triple(s) * s[target]) * squared
        assert f_triple == Q(1, 5)**3 * f_root
        assert c_triple == Q(1, 5)**3 * c_root

        def compensated_triple(spin):
            return triple(spin) - f_triple * sum(spin[z] for z in neighbor) / h_root

        assert mean(lambda s, m: compensated_triple(s) * m) == 0
        c_compensated = mean(lambda s, m: compensated_triple(s) * s[target] * m * m) - mean(
            lambda s, m: compensated_triple(s) * s[target]) * squared
        assert c_compensated == Q(1, 5)**3 * residual
        pendant_validation = {
            "compensated pendant triple covariance": c_compensated,
            "pendant triple conditional reduction": "exact identities passed",
        }

    @cache
    def conditional_mean(normal):
        sign = 1 if normal >= 0 else -1
        normal = abs(normal)
        # exp(2 beta)=3/2, including the value zero at normal=0.
        return sign * Q(3**normal - 2**normal, 3**normal + 2**normal)

    def conditional_spin(spin):
        return conditional_mean(sum(spin[j] for j in neighbor))

    def b(spin):
        return conditional_spin(spin) - coefficient * sum(spin[j] for j in neighbor)

    assert mean(lambda s, m: b(s) * m) == 0
    direct = mean(lambda s, m: b(s) * s[target] * m * m) - mean(lambda s, m: b(s) * s[target]) * squared
    assert direct == residual
    assert target != root and target not in readout and root not in readout
    validation = {}
    if validate_local:
        assert len(neighbor) == 6

        def covariance_squared_source(observable):
            return mean(lambda s, m: observable(s) * m * m) - mean(lambda s, m: observable(s)) * squared

        def k(i, j):
            return 1 - even_covariance(i, j) / (2 * response[i] * response[j])

        probability = {j: response[j] / h_root for j in neighbor}
        assert sum(probability.values()) == 1
        contact_covariance = covariance_squared_source(lambda s: 1 - conditional_spin(s)**2)
        for y in range(len(coordinate)):
            left = k(root, y) - sum(probability[z] * k(z, y) for z in neighbor)
            right = -covariance_squared_source(lambda s: b(s) * s[y]) / (2 * f_root * response[y])
            if y == root:
                right -= contact_covariance / (2 * f_root**2)
            assert left == right

        norm = (k(root, root) - 2 * sum(probability[z] * k(root, z) for z in neighbor)
                + sum(probability[z] * probability[w] * k(z, w) for z in neighbor for w in neighbor))
        square_covariance = covariance_squared_source(lambda s: 1 - conditional_spin(s)**2 + b(s)**2)
        assert norm == -square_covariance / (2 * f_root**2)
        assert norm >= 0
        assert mean(lambda s, m: (s[root] - coefficient * sum(s[z] for z in neighbor)) * m) == 0

        # The complete six-neighbor Walsh identity, at tanh(beta)=1/5.
        a1 = (conditional_mean(6) + 4 * conditional_mean(4) + 5 * conditional_mean(2)) / 32
        a3 = (conditional_mean(6) - 3 * conditional_mean(2)) / 32
        a5 = (conditional_mean(6) - 4 * conditional_mean(4) + 5 * conditional_mean(2)) / 32
        local = tuple(tuple(1 if bits & (1 << i) else -1 for i in range(6)) for bits in range(64))

        def symmetric(spin, order):
            return sum(prod(spin[i] for i in subset) for subset in combinations(range(6), order))

        for order, value in ((1, a1), (3, a3), (5, a5)):
            assert sum(conditional_mean(sum(s)) * prod(s[:order]) for s in local) / 64 == value
        for s in local:
            normal = sum(s)
            conditional = conditional_mean(normal)
            assert conditional == a1 * normal + a3 * symmetric(s, 3) + a5 * symmetric(s, 5)
            conditional_square = ((1 + conditional) * (1 - coefficient * normal)**2
                                  + (1 - conditional) * (-1 - coefficient * normal)**2) / 2
            assert conditional_square == 1 - conditional**2 + (conditional - coefficient * normal)**2

        f3 = mean(lambda s, m: symmetric(tuple(s[z] for z in neighbor), 3) * m)
        f5 = mean(lambda s, m: symmetric(tuple(s[z] for z in neighbor), 5) * m)
        assert coefficient == a1 + a3 * f3 / h_root + a5 * f5 / h_root
        for s in local:
            compensated = (a3 * (symmetric(s, 3) - f3 * sum(s) / h_root)
                           + a5 * (symmetric(s, 5) - f5 * sum(s) / h_root))
            assert compensated == conditional_mean(sum(s)) - coefficient * sum(s)
        validation = {
            "local equation incl. repeated-site contact": "12 exact identities passed",
            "zero-gain DSS norm": norm,
            "Walsh coefficient (a1,a3,a5)": (a1, a3, a5),
            "Walsh and compensated residual": "all 64 neighbor configurations passed",
        }

    return {
        "coordinate": coordinate,
        "edge": edge,
        "neighbor": neighbor,
        "F_x": f_root,
        "H_x": h_root,
        "F_y": response[target],
        "a_x": coefficient,
        "Cov(sigma_x sigma_y, M^2)": c_root,
        "sum_neighbor Cov(sigma_z sigma_y, M^2)": c_neighbor,
        "Cov(B_x sigma_y, M^2)": residual,
        **pendant_validation,
        **validation,
    }


def main():
    polynomial_certificate()
    grid = tuple((i, j, 0) for i in range(3) for j in range(3))
    base = state_sum(grid)
    assert base["Cov(B_x sigma_y, M^2)"] == Q(32473536, 4635922030075)

    # Three pendant sites make the root's degree exactly six. Integrating
    # these free leaves preserves every old-spin correlation.
    coordinate = grid + ((3, 1, 0), (2, 1, 1), (2, 1, -1))
    positive = state_sum(coordinate, validate_local=True)
    negative = state_sum(coordinate, target=4)
    factor = 1 + Q(3, 5) * base["a_x"]
    assert len(positive["neighbor"]) == 6
    assert positive["Cov(B_x sigma_y, M^2)"] == base["Cov(B_x sigma_y, M^2)"] / factor
    assert positive["Cov(B_x sigma_y, M^2)"] > 0
    assert negative["Cov(B_x sigma_y, M^2)"] < 0
    assert negative["compensated pendant triple covariance"] == Q(1, 125) * negative["Cov(B_x sigma_y, M^2)"]
    assert negative["compensated pendant triple covariance"] < 0
    assert Q(6, 5) > 1  # singleton finite-set flux, not criticality of this graph

    print("Positive residual on a nearest-neighbor subgraph of Z^3:")
    for key, value in positive.items():
        print(f"{key}: {value}")
    print("Negative residual, same graph, root and readout; y=(1,1,0):")
    print(negative["Cov(B_x sigma_y, M^2)"])
    print("All exact assertions passed.")


if __name__ == "__main__":
    main()
