"""Exact check of the negative averaged two-walk potential.

Run: uv run python script/verify_two_walk.py
Uses integer spin sums and Fraction, and reuses the local-equation verifier.
"""

from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import prod

from verify_response import state_sum


def main():
    coordinate = tuple((i, j, 0) for i in range(3) for j in range(3))
    coordinate += ((3, 1, 0), (2, 1, 1), (2, 1, -1))
    edge = tuple((i, j) for i, j in combinations(range(12), 2)
                 if sum(abs(a - b) for a, b in zip(coordinate[i], coordinate[j])) == 1)
    neighbor = tuple(tuple(j if i == x else i for i, j in edge if x in (i, j)) for x in range(12))
    sample, total = [], 0
    for bits in range(1 << 12):
        spin = tuple(1 if bits & (1 << i) else -1 for i in range(12))
        weight = prod(5 + spin[i] * spin[j] for i, j in edge)
        magnetic = spin[3] + spin[4]
        sample.append((spin, weight, magnetic))
        total += weight

    def mean(function):
        return Q(sum(weight * function(spin, magnetic) for spin, weight, magnetic in sample), total)

    response = tuple(mean(lambda s, m, i=i: s[i] * m) for i in range(12))
    h = tuple(sum(response[z] for z in neighbor[x]) for x in range(12))
    m_squared = mean(lambda s, m: m * m)

    @cache
    def kernel(i, j):
        covariance = mean(lambda s, m: s[i] * s[j] * m * m) - mean(lambda s, m: s[i] * s[j]) * m_squared
        return 1 - covariance / (2 * response[i] * response[j])

    def transition(i, j):
        return response[j] / h[i] if j in neighbor[i] else Q(0)

    def forcing(i, j):
        return kernel(i, j) - sum(transition(i, z) * kernel(z, j) for z in neighbor[i])

    reversible = tuple(response[i] * h[i] for i in range(12))
    for i in range(12):
        assert sum(transition(i, j) for j in neighbor[i]) == 1
    for i, j in edge:
        assert reversible[i] * transition(i, j) == response[i] * response[j]
        assert reversible[j] * transition(j, i) == response[i] * response[j]

    x, y = 7, 6
    j_xy, j_yx = forcing(x, y), forcing(y, x)
    # Independently compare the local conditional-spin covariance formula.
    for i, j, value in ((x, y, j_xy), (y, x, j_yx)):
        local = state_sum(coordinate, root=i, readout=(3, 4), target=j)
        assert value == -local["Cov(B_x sigma_y, M^2)"] / (2 * response[i] * response[j])

    assert response[x] == Q(183762, 614425)
    assert response[y] == Q(35802, 122885)
    assert kernel(x, y) == Q(2638651, 4685931)
    assert j_xy == -Q(202706000, 1036951232967)
    assert j_yx == 0

    # From either distinct pair, the first jump collides or exits Omega={x,y}.
    collision_pair = (transition(x, y) + transition(y, x)) / 2
    exit_pair = (sum(transition(x, z) * kernel(z, y) for z in neighbor[x] if z != y)
                 + sum(transition(y, z) * kernel(x, z) for z in neighbor[y] if z != x)) / 2
    potential_pair = (j_xy + j_yx) / 2  # mean holding time 1/2, total rate two
    assert kernel(x, y) == collision_pair + exit_pair + potential_pair

    d = (1 + kernel(x, y)) / 2
    collision = (1 + collision_pair) / 2
    exit_value = exit_pair / 2
    potential = potential_pair / 2
    eta_in = 1 - d
    eta_out = (1 - collision - exit_value) / (1 - collision)
    assert potential == -Q(50676500, 1036951232967)
    assert eta_in == Q(1023640, 4685931)
    assert collision == Q(1038613409, 1760585892)
    assert exit_value == Q(31006083901643, 161764392342852)
    assert d == collision + exit_value + potential
    assert eta_in == (1 - collision) * eta_out - potential
    assert 0 <= exit_value <= 1 - collision and 0 <= eta_out <= 1
    assert potential < 0

    for name, value in (("F_x", response[x]), ("F_y", response[y]), ("K_xy", kernel(x, y)),
                        ("J_xy", j_xy), ("J_yx", j_yx), ("N_2", potential),
                        ("eta_in", eta_in), ("H_2", collision), ("A_2", exit_value)):
        print(f"{name}: {value}")
    print("Reversibility, exact local equations, and stopped two-walk identities passed.")


if __name__ == "__main__":
    main()
