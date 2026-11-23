"""Exact certificates for work/field-mixture-response.md.

Run with: uv run python script/verify_field_mixture.py
Base tanh(beta)=1/5. The ordinary field has tanh(h)=1/5; h is not 1/5.
The quadratic tilt has exp(4s)=11/10; s=log(11/10)/4 is not rational.
All finite-law weights and assertions are nevertheless rational.
There is no numerical Hubbard--Stratonovich quadrature.
"""

from fractions import Fraction as Q
from functools import cache
from math import prod

from verify_innovation import SpinModel


def bilinear(a, matrix, b):
    return sum((a[i] * matrix[i][j] * b[j] for i in range(len(a))
                for j in range(len(b))), Q(0))


def case(readout, expected_h, expected_m, expected_n, expected_change):
    coordinate = tuple((i, j, 0) for i in range(3) for j in range(3))
    coordinate += ((3, 1, 0), (2, 1, 1), (2, 1, -1))
    model = SpinModel(coordinate, Q(1, 5), readout)
    n = len(coordinate)
    assert n == 12 and len(model.edge) == 15
    domain = (6, 7)
    assert not set(domain).intersection(readout)
    f = model.f

    # All native coefficients are fixed from the unperturbed law.
    transition = {
        x: {z: f[z] / sum(f[w] for w in model.neighbor[x]) for z in model.neighbor[x]}
        for x in domain
    }
    determinant = 1 - transition[6][7] * transition[7][6]
    occupation = {
        6: (1 + transition[7][6]) / (2 * determinant),
        7: (1 + transition[6][7]) / (2 * determinant),
    }
    assert occupation[6] - transition[7][6] * occupation[7] == Q(1, 2)
    assert occupation[7] - transition[6][7] * occupation[6] == Q(1, 2)
    omega = [Q(0)] * n
    for x in domain:
        for z, probability in transition[x].items():
            if z not in domain:
                omega[z] += occupation[x] * probability
    assert sum(omega) == 1 and all(w >= 0 for w in omega)
    u = [Q(1, 2) / f[i] if i in domain else Q(0) for i in range(n)]
    out = [omega[i] / f[i] for i in range(n)]
    residual = [u[i] - out[i] for i in range(n)]
    assert sum(u[i] * f[i] for i in range(n)) == 1
    assert sum(out[i] * f[i] for i in range(n)) == 1
    assert sum(residual[i] * f[i] for i in range(n)) == 0

    # law=1: ordinary field e^{hM}, tanh(h)=1/5.
    # law=2: quadratic field e^{sM²/2}, exp(4s)=11/10.
    sample = []
    for spin, base, magnetic in model.sample:
        field = base * prod(5 + spin[i] for i in readout)
        quadratic = base * (11 if abs(magnetic) == 3 else 10)
        sample.append((spin, base, field, quadratic))
    normalizer = [sum(row[law + 1] for row in sample) for law in range(3)]

    @cache
    def moment(mask, law):
        sites = tuple(i for i in range(n) if mask & (1 << i))
        return Q(sum(row[law + 1] * prod(row[0][i] for i in sites) for row in sample),
                 normalizer[law])

    def pair_mask(i, j):
        return (1 << i) ^ (1 << j)

    c = [[[moment(pair_mask(i, j), law) for j in range(n)] for i in range(n)]
         for law in range(3)]
    mean_field = [moment(1 << i, 1) for i in range(n)]
    suppression = [[c[0][i][j] - c[1][i][j] + mean_field[i] * mean_field[j]
                    for j in range(n)] for i in range(n)]
    for i in range(n):
        assert mean_field[i] >= 0
        for j in range(n):
            # Positive-ray GHS/DSS and GKS bounds, including repeated labels.
            assert 0 <= suppression[i][j] <= mean_field[i] * mean_field[j]
            assert c[1][i][j] >= c[0][i][j]

    triple = sum(1 << i for i in readout)
    h = [moment((1 << i) ^ triple, 0) for i in range(n)]
    h_residual = sum(residual[i] * h[i] for i in range(n))
    c2 = (model.m2 - 3) / 2
    ray = Q(1, 5)
    # This polynomial identity determines the sign for every h>0.
    for i in range(n):
        assert mean_field[i] == ray * (f[i] + ray * ray * h[i]) / (1 + ray * ray * c2)
    m_residual = sum(residual[i] * mean_field[i] for i in range(n))
    m_u = sum(u[i] * mean_field[i] for i in range(n))
    assert h_residual == expected_h
    assert m_residual == expected_m == ray ** 3 * h_residual / (1 + ray * ray * c2)
    assert m_u > 0 and m_residual * h_residual > 0

    covariance_part = bilinear(residual, suppression, u)
    mean_part = m_residual * m_u
    ordinary_change = bilinear(residual, c[0], u) - bilinear(residual, c[1], u)
    assert ordinary_change == covariance_part - mean_part
    assert covariance_part > 0

    def observable(spin, coefficient):
        return sum(a * b for a, b in zip(coefficient, spin))

    def ru(spin):
        return observable(spin, residual) * observable(spin, u)

    n0 = -model.covariance_m2(ru) / 2
    assert n0 == expected_n > 0
    quadratic_change = bilinear(residual, c[0], u) - bilinear(residual, c[2], u)
    aligned_probability = (model.m2 - 1) / 8
    delta = Q(1, 10)
    assert quadratic_change == delta * n0 / (4 * (1 + delta * aligned_probability))
    assert quadratic_change == expected_change > 0

    # Exact Gaussian-mixture reconstruction for the even observable R_U U.
    # Its ordinary-field numerator is A_1 cosh(h)+A_3 cosh(3h).
    # Gaussian averaging multiplies these by e^{s/2} and e^{9s/2};
    # their ratio is exp(4s)=11/10, so the common irrational factor cancels.
    base_ru = model.mean(lambda spin, magnetic: ru(spin))
    aligned_ru = model.mean(lambda spin, magnetic: ru(spin) * (magnetic * magnetic - 1) / 8)
    reconstructed = (base_ru + delta * aligned_ru) / (1 + delta * aligned_probability)
    assert reconstructed == bilinear(residual, c[2], u)
    assert 0 < model.m2 <= 9 and Q(9, 40) < Q(1, 4)

    print(f"Readout {readout}: H_R={h_residual}; m_R(atanh(1/5))={m_residual}.")
    print(f"Native N0={n0}; positive finite s*T={quadratic_change}.")
    print("Frozen exit, ordinary covariance split, and Gaussian-mixture reconstruction passed.")


if __name__ == "__main__":
    case(
        (0, 1, 2),
        Q(-194367729600, 4050982850274787),
        Q(-56868758218800, 150891587918871019717),
        Q(4049357242854003840, 39954843852260224181),
        Q(17771616599575509352800, 7270360330237187544396133),
    )
    case(
        (2, 4, 5),
        Q(9930077712000, 436896434862655741),
        Q(581075047447200, 3260558093379999795083),
        Q(681700725780659968320, 6353784852207602441363),
        Q(598362812053974287192880, 231487443520479579746178179),
    )
    print("Both integrated magnetization-correction signs are certified; neither T is negative.")
