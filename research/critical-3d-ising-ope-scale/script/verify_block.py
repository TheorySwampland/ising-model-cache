"""Exact finite-Ising checks for the common block projection certificate.

Run from this unit with: uv run python script/verify_block.py
The induced nearest-neighbor rectangle laws are enumerated once per case.
Assertions use rational arithmetic. No Monte Carlo or numerical beta_c is
used. The all-size bounds are proved in work/block-projection-response.md.
"""

from fractions import Fraction as Q

from verify_innovation import SpinModel


def rectangle(height, remote_distance):
    """List the upper path first, then the exterior arc back toward a."""
    h, r = height, remote_distance
    assert h >= 2 and r >= 1
    coordinate = [(0, 0, 0)]
    coordinate += [(0, k, 0) for k in range(1, h + 1)]
    coordinate += [(1, h, 0), (2, h, 0)]
    coordinate += [(2, k, 0) for k in range(h - 1, -1, -1)]
    length = 2 * h + 2
    assert len(coordinate) == length + 1
    coordinate += [(2, k, 0) for k in range(-1, -r - 1, -1)]
    coordinate += [(1, -r, 0), (0, -r, 0)]
    coordinate += [(0, k, 0) for k in range(-r + 1, 0)]
    assert len(set(coordinate)) == len(coordinate) == length + 2 * r + 2
    return coordinate, length


def check_block(height, remote_distance, temperature):
    coordinate, length = rectangle(height, remote_distance)
    t = Q(temperature)
    p = coordinate.index((0, -remote_distance, 0))
    q = coordinate.index((2, -remote_distance, 0))
    model = SpinModel(coordinate, t, (p, q))
    total_site = len(coordinate)
    assert len(model.edge) == total_site
    assert all(len(neighbor) == 2 for neighbor in model.neighbor)
    interior = tuple(range(1, length))
    exterior = tuple(i for i in range(total_site) if i not in interior)
    assert all(set(model.neighbor[i]) == {i - 1, i + 1} for i in interior)
    assert min(sum(abs(a - b) for a, b in zip(coordinate[i], coordinate[j]))
               for i in interior for j in (p, q)) >= remote_distance

    z, s, e = t ** length, t ** remote_distance, t ** 2
    partition = 1 + z * s ** 2 * e
    fa = s * (1 + e) * (1 + z) / partition
    assert model.f[0] == model.f[length] == fa
    fhat = {i: (t ** i + t ** (length - i)) / (1 + z) for i in interior}
    assert all(model.f[i] == fa * fhat[i] for i in interior)
    endpoint_covariance = model.covariance_m2(lambda spin: spin[0] * spin[length])
    assert endpoint_covariance == 2 * s ** 2 * (1 - z ** 2) * (1 - e ** 2) / partition ** 2

    def conditional_mean(i, a, b):
        if i == 0:
            return Q(a)
        if i == length:
            return Q(b)
        return (t ** i * a + t ** (length - i) * b) / (1 + z * a * b)

    def conditional_pair(i, j, a, b):
        distance = abs(i - j)
        return (t ** distance + a * b * t ** (length - distance)) / (1 + z * a * b)

    def conditional_covariance(i, j, a, b):
        return (conditional_pair(i, j, a, b)
                - conditional_mean(i, a, b) * conditional_mean(j, a, b))

    n = length - 1

    def source(spin):
        return sum((Q(spin[i], n) / model.f[i] for i in interior), Q(0))

    def projected(spin):
        return Q(spin[0] + spin[length], 2) / fa

    assert model.mean(lambda spin, magnetic: source(spin) * magnetic) == 1
    assert model.mean(lambda spin, magnetic: projected(spin) * magnetic) == 1

    # Condition on the full exterior, not just on an assumed endpoint law.
    group = {}
    for spin, weight, magnetic in model.sample:
        key = tuple(spin[i] for i in exterior)
        record = group.setdefault(key, {
            "weight": 0, "mean": [0] * n,
            "pair": [[0] * n for _ in interior],
            "u": Q(0), "u2": Q(0), "endpoint": (spin[0], spin[length]),
        })
        u = source(spin)
        record["weight"] += weight
        record["u"] += weight * u
        record["u2"] += weight * u * u
        for row, i in enumerate(interior):
            record["mean"][row] += weight * spin[i]
            for column, j in enumerate(interior):
                record["pair"][row][column] += weight * spin[i] * spin[j]

    conditional_variance = {}
    for key, record in group.items():
        weight = record["weight"]
        a, b = record["endpoint"]
        mean_u = record["u"] / weight
        assert mean_u == Q(a + b, 2) / fa
        variance_u = record["u2"] / weight - mean_u ** 2
        conditional_variance[key] = variance_u
        for row, i in enumerate(interior):
            assert Q(record["mean"][row], weight) == conditional_mean(i, a, b)
            for column, j in enumerate(interior):
                assert Q(record["pair"][row][column], weight) == conditional_pair(i, j, a, b)
        expected_variance = sum(
            (conditional_covariance(i, j, a, b) / (n * n * model.f[i] * model.f[j])
             for i in interior for j in interior), Q(0))
        assert variance_u == expected_variance

    # Check the full kernel, including repeated-site contact entries.
    deficit = Q(0)
    for i in interior:
        for j in interior:
            left, right = min(i, j), max(i, j)
            difference = (conditional_covariance(i, j, 1, 1)
                          - conditional_covariance(i, j, 1, -1))
            kernel = (-4 * t ** (length + right - left)
                      * (1 - t ** (2 * left)) * (1 - t ** (2 * (length - right)))
                      / (1 - t ** (2 * length)) ** 2)
            assert difference == kernel < 0
            deficit -= difference / (n * n * fhat[i] * fhat[j])
    middle = length // 2
    middle_difference = (conditional_covariance(middle, middle, 1, 1)
                         - conditional_covariance(middle, middle, 1, -1))
    assert -middle_difference / fhat[middle] ** 2 == 1
    constant = 4 * ((1 + t) / (1 - t)) ** 2 / (1 - t ** 6) ** 2
    assert Q(1, n * n) <= deficit <= constant / (n * n)
    assert 0 < deficit < 1

    # Native P-harmonicity, with exactly the same far gains F.
    for i in interior:
        assert model.theta[i] == t / (1 + t * t)
        for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            left_side = conditional_mean(i, a, b) / model.f[i]
            denominator = sum(model.f[j] for j in model.neighbor[i])
            right_side = sum(
                (model.f[j] / denominator * conditional_mean(j, a, b) / model.f[j]
                 for j in model.neighbor[i]), Q(0))
            assert left_side == right_side

    def variance_observable(spin):
        return conditional_variance[tuple(spin[i] for i in exterior)]

    eta_in = model.covariance_m2(lambda spin: source(spin) ** 2) / 2
    eta_out = model.covariance_m2(lambda spin: projected(spin) ** 2) / 2
    loss = -model.covariance_m2(variance_observable) / 2
    directional = -model.covariance_m2(
        lambda spin: (source(spin) - projected(spin)) * source(spin)) / 2
    assert eta_out == (1 - z) / (1 + z) * (1 - e) / (2 * (1 + e))
    assert eta_in == eta_out * (1 - deficit)
    assert loss == directional == eta_out * deficit > 0
    assert loss / eta_in == deficit / (1 - deficit)
    assert model.covariance_m2(
        lambda spin: (source(spin) - projected(spin)) * projected(spin)) == 0

    # An actual fixed plateau outer envelope, rather than product variances.
    assert all(max(abs(x) for x in point) <= length + remote_distance for point in coordinate)
    outer_variance = model.mean(lambda spin, magnetic: sum(spin) ** 2)
    assert outer_variance == (total_site * (1 + t) / (1 - t)
                              * (1 - t ** total_site) / (1 + t ** total_site))
    coefficient_mass = sum((1 / model.f[i] for i in interior), Q(0)) / n
    assert coefficient_mass >= 1 / (n * model.f[middle])
    assert all(0 < 1 / (n * model.f[i] * coefficient_mass) <= 1 for i in interior)
    wick = 1 / (2 * coefficient_mass ** 2)
    assert wick / outer_variance ** 2 <= 2 * (1 + e) ** 2 * t ** (2 * remote_distance + length)
    print(f"Induced cycle H={height}, R={remote_distance}, t={t}: all exact assertions passed.")


if __name__ == "__main__":
    check_block(2, 1, Q(1, 5))
    check_block(2, 2, Q(2, 3))
    check_block(3, 1, Q(1, 5))
    print("Block projection, remote response, harmonic exit, and physical normalization verified.")
