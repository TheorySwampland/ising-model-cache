"""Exact obstruction to a local, conductance-increasing precision argument.

Run: uv run python script/verify_precision.py
All assertions use integers or fractions.  The two underlying laws are the
homogeneous free nearest-neighbor Ising laws on 3x3 and 3x3x2 blocks, with
tanh(beta)=1/5.  A far quadratic tilt strengthens one existing NN edge.
"""

from fractions import Fraction as Q
from itertools import combinations
from math import prod


def model(shape):
    coordinate = tuple((i, j, k) for i in range(shape[0])
                       for j in range(shape[1]) for k in range(shape[2]))
    n = len(coordinate)
    edge = tuple((i, j) for i, j in combinations(range(n), 2)
                 if sum(abs(a-b) for a, b in zip(coordinate[i], coordinate[j])) == 1)
    # Omit the common cosh(beta)/5 factor on each edge.
    coefficient = [prod(5+(1 if ((bits >> i) & 1) == ((bits >> j) & 1) else -1)
                        for i, j in edge) for bits in range(1 << n)]
    # Integer Walsh transform: every entry is a spin-product numerator.
    for k in range(n):
        for bits in range(1 << n):
            if not bits & (1 << k):
                other = bits | (1 << k)
                left, right = coefficient[bits], coefficient[other]
                coefficient[bits], coefficient[other] = left+right, left-right
    normalizer = coefficient[0]

    def moment(mask):
        return Q(coefficient[mask], normalizer)

    mask = tuple(tuple((1 << i) ^ (1 << j) for j in range(n)) for i in range(n))
    covariance = tuple(tuple(moment(mask[i][j]) for j in range(n)) for i in range(n))
    return coordinate, edge, moment, mask, covariance


def inverse_column(covariance, indices):
    n = len(covariance)
    augmented = [list(covariance[i])+[Q(i == j) for j in indices] for i in range(n)]
    for k in range(n):
        pivot = augmented[k][k]
        assert pivot > 0
        augmented[k] = [x/pivot for x in augmented[k]]
        for i in range(n):
            if i != k:
                factor = augmented[i][k]
                augmented[i] = [x-factor*y for x, y in zip(augmented[i], augmented[k])]
    result = tuple(tuple(augmented[i][n+k] for i in range(n)) for k in range(len(indices)))
    for index, column in zip(indices, result):
        assert all(sum(covariance[i][j]*column[j] for j in range(n)) == Q(i == index)
                   for i in range(n))
    return result


def derivative(moment, mask, covariance, far):
    pair = (1 << far[0]) ^ (1 << far[1])
    correlation = moment(pair)
    return tuple(tuple(moment(mask[i][j] ^ pair)-covariance[i][j]*correlation
                       for j in range(len(mask))) for i in range(len(mask)))


def precision_derivative(column_x, column_y, response):
    n = len(column_x)
    return -sum(column_x[i]*response[i][j]*column_y[j] for i in range(n) for j in range(n))


def main():
    coordinate, edge, moment, mask, covariance = model((3, 3, 1))
    precision = inverse_column(covariance, tuple(range(9)))
    assert all(precision[i][j] <= 0 for i, j in combinations(range(9), 2))
    assert precision[1][7] == -Q(614425, 1626784503552)
    assert (1, 7) not in edge

    far = (1, 4)
    response = derivative(moment, mask, covariance, far)
    increment = precision_derivative(precision[3], precision[5], response)
    assert increment == Q(1023569866825, 6796586900571496704) > 0
    # M=sigma_1+sigma_4 gives M^2/2=1+sigma_1 sigma_4.
    # z=tanh(s)=1/10 represents the finite raw tilt exactly.
    z = Q(1, 10)
    pair = (1 << far[0]) ^ (1 << far[1])
    tilted = tuple(tuple((covariance[i][j]+z*moment(mask[i][j] ^ pair)) /
                         (1+z*moment(pair)) for j in range(9)) for i in range(9))
    tilted_precision = inverse_column(tilted, tuple(range(9)))
    assert all(tilted_precision[i][j] <= 0 for i, j in combinations(range(9), 2))
    finite_change = tilted_precision[3][5]-precision[3][5]
    assert finite_change == Q(55485864123925, 3039964419250557407232) > 0
    print("3x3: 512 exact states; precision locality fails at (1,7).")
    print("3x3: both precision matrices are M-matrices; their near off-diagonal increment is positive.")
    print("Infinitesimal increment at (3,5):", increment)
    print("Finite increment at tanh(s)=1/10:", finite_change)

    coordinate, edge, moment, mask, covariance = model((3, 3, 2))
    far, near = (8, 9), (1, 17)
    assert far in edge
    assert all(sum(abs(a-b) for a, b in zip(coordinate[i], coordinate[j])) >= 2
               for i in near for j in far)
    column_x, column_y = inverse_column(covariance, near)
    response = derivative(moment, mask, covariance, far)
    increment = precision_derivative(column_x, column_y, response)
    diagonal_x = precision_derivative(column_x, column_x, response)
    diagonal_y = precision_derivative(column_y, column_y, response)
    assert Q(1, 10**9) < increment < Q(11, 10**10)
    assert diagonal_x == diagonal_y > increment
    assert -Q(12, 10**9) < column_x[near[1]] < -Q(11, 10**9)
    print("3x3x2: 262144 exact states; far edge (8,9) is outside both near nearest-neighbor stars.")
    print("Its precision derivative at near pair (1,17) is strictly between 1/10^9 and 11/10^10.")
    print("The near 2x2 derivative is positive definite but is not an M-matrix.")
    print("All exact covariance-column equations and sign assertions passed.")


if __name__ == "__main__":
    main()
