"""Exact finite-Ising checks for the innovation and fixed-composite identities.

Run from this unit with: uv run python script/verify_innovation.py
Only the Python standard library is used. Each graph/temperature law is
enumerated once; all assertions use rational arithmetic, not Monte Carlo.
"""

from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import prod


class SpinModel:
    def __init__(self, coordinate, temperature, readout):
        self.coordinate = tuple(coordinate)
        self.t = Q(temperature)
        self.readout = tuple(readout)
        n = len(self.coordinate)
        self.edge = tuple(
            (i, j) for i, j in combinations(range(n), 2)
            if sum(abs(a - b) for a, b in zip(self.coordinate[i], self.coordinate[j])) == 1
        )
        self.neighbor = tuple(
            tuple(j if i == x else i for i, j in self.edge if x in (i, j))
            for x in range(n)
        )
        self.sample = []
        self.total = 0
        for bits in range(1 << n):
            s = tuple(1 if bits & (1 << i) else -1 for i in range(n))
            weight = prod(self.t.denominator + self.t.numerator * s[i] * s[j]
                          for i, j in self.edge)
            magnetic = sum(s[i] for i in self.readout)
            self.sample.append((s, weight, magnetic))
            self.total += weight
        self.m2 = self.mean(lambda s, m: m * m)
        self.f = tuple(self.mean(lambda s, m, x=x: s[x] * m) for x in range(n))
        self.theta = tuple(self.f[x] / sum(self.f[z] for z in self.neighbor[x])
                           for x in range(n))

    def mean(self, function):
        return sum((weight * function(s, m) for s, weight, m in self.sample), Q(0)) / self.total

    def covariance_m2(self, function):
        return (self.mean(lambda s, m: function(s) * m * m)
                - self.mean(lambda s, m: function(s)) * self.m2)

    @cache
    def conditional(self, normal):
        sign = 1 if normal >= 0 else -1
        k = abs(normal)
        a = (self.t.denominator + self.t.numerator) ** k
        b = (self.t.denominator - self.t.numerator) ** k
        return sign * Q(a - b, a + b)

    def neighbor_sum(self, x, s):
        return sum(s[z] for z in self.neighbor[x])

    def conditional_spin(self, x, s):
        return self.conditional(self.neighbor_sum(x, s))

    def innovation(self, x, s):
        return s[x] - self.conditional_spin(x, s)

    def variance(self, x, s):
        return 1 - self.conditional_spin(x, s) ** 2

    def residual(self, x, s):
        return (self.conditional_spin(x, s)
                - self.theta[x] * self.neighbor_sum(x, s))

    def linear_residual(self, x, s):
        return s[x] - self.theta[x] * self.neighbor_sum(x, s)

    @cache
    def thermal(self, x):
        return self.covariance_m2(lambda s: self.variance(x, s))

    @cache
    def edge_thermal(self, x, y):
        assert y in self.neighbor[x]

        def integrand(s):
            remaining = self.neighbor_sum(y, s) - s[x]
            derivative = (self.conditional(remaining + 1) - self.conditional(remaining - 1)) / 2
            return self.variance(x, s) * derivative

        return self.covariance_m2(integrand)


def star_certificate():
    coordinate = ((0, 0, 0), (1, 0, 0), (-1, 0, 0),
                  (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
    model = SpinModel(coordinate, Q(1, 5), (1, 2))
    root, leaf = 0, 3
    assert len(model.neighbor[root]) == 6
    for x in (root, leaf):
        assert model.mean(lambda s, m: model.innovation(x, s) * m) == 0
    a = -model.thermal(root)
    assert a > 0 and model.thermal(leaf) == 0
    qxx = -model.covariance_m2(lambda s: model.innovation(root, s) ** 2)
    qll = -model.covariance_m2(lambda s: model.innovation(leaf, s) ** 2)
    qxl = -model.covariance_m2(lambda s: model.innovation(root, s) * model.innovation(leaf, s))
    assert (qxx, qll, qxl) == (a, Q(0), -model.t * a)
    assert qxx * qll - qxl ** 2 == -model.t ** 2 * a ** 2 < 0
    # The negative direction can have strictly positive coefficients.
    c = Q(3)
    assert qxx + 2 * c * qxl + c * c * qll < 0
    # Check the actual uniform-law occupation vector on {root, leaf}.
    p = model.f[leaf] / sum(model.f[z] for z in model.neighbor[root])
    assert p == model.t ** 2 / (1 + 5 * model.t ** 2)
    nu_root, nu_leaf = 1 / (1 - p), (1 + p) / (2 * (1 - p))
    alpha = a / (8 * model.t ** 2)
    energy = (nu_root ** 2 * qxx / (2 * model.f[root] ** 2)
              + nu_root * nu_leaf * qxl / (model.f[root] * model.f[leaf]))
    assert energy == -alpha * p / (1 - p) ** 2 < 0
    print("Six-neighbor star: exact indefinite innovation form and negative occupation energy passed.")


def grid_coordinate():
    return (tuple((i, j, 0) for i in range(3) for j in range(3))
            + ((3, 1, 0), (2, 1, 1), (2, 1, -1)))


def sparse_correction_certificate():
    model = SpinModel(grid_coordinate(), Q(4, 5), (0, 1))
    index = (3, 4, 5, 6, 7, 8)
    coefficient = (1, 2, 1, 1, 5, 1)
    expected_theta = (Q(1137332, 3398785), Q(5572, 22181), Q(141244, 419595),
                      Q(20, 41), Q(1410820, 7572693), Q(20, 41))
    assert tuple(model.theta[x] for x in index) == expected_theta
    for x in index:
        assert model.mean(lambda s, m: model.residual(x, s) * m) == 0
        assert model.mean(lambda s, m: model.linear_residual(x, s) * m) == 0

    def difference(s):
        b = sum(c * model.residual(x, s) for x, c in zip(index, coefficient))
        r = sum(c * model.linear_residual(x, s) for x, c in zip(index, coefficient))
        return b * b - r * r

    direct = model.covariance_m2(difference)
    sparse = sum(-c * c * model.thermal(x) for x, c in zip(index, coefficient))
    for (x, cx), (y, cy) in combinations(zip(index, coefficient), 2):
        if y in model.neighbor[x]:
            u = model.edge_thermal(x, y)
            assert u == model.edge_thermal(y, x)
            cxy = model.theta[y] * model.thermal(x) + model.theta[x] * model.thermal(y) - u
            sparse += 2 * cx * cy * cxy
    expected = -Q(13718621407069095205466757693171493398832683264,
                  2444160473201260617461608788476081938931176973375)
    assert direct == sparse == expected < 0
    # One separated pair directly checks the finite-range cancellation.
    x, y = 3, 8
    assert y not in model.neighbor[x] and x != y
    assert model.covariance_m2(lambda s: model.innovation(x, s) * model.innovation(y, s)) == 0
    assert model.covariance_m2(lambda s: model.innovation(x, s) * model.residual(y, s)) == 0
    print("Twelve-spin graph: exact sparse-correction formula and positive-vector failure passed.")


def fixed_composite_certificate():
    model = SpinModel(grid_coordinate(), Q(1, 5), (3, 4))
    root, target = 7, 6
    assert len(model.neighbor[root]) == 6
    root_covariance = model.covariance_m2(lambda s: s[root] * s[target])
    neighbor_covariance = model.covariance_m2(lambda s: model.neighbor_sum(root, s) * s[target])
    assert root_covariance == Q(1149752448, 15100723225)
    assert neighbor_covariance == Q(34491999744, 75503616125)
    direct = model.covariance_m2(
        lambda s: (model.conditional_spin(root, s) - Q(model.neighbor_sum(root, s), 6)) * s[target])
    assert direct == root_covariance - neighbor_covariance / 6 == Q(95616, 75503616125) > 0
    print("Fixed local composite: exact positive covariance 95616/75503616125 passed.")


if __name__ == "__main__":
    star_certificate()
    sparse_correction_certificate()
    fixed_composite_certificate()
    print("All innovation assertions passed.")
