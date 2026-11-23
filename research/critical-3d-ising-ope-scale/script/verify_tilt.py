"""Exact finite-law checks for work/quadratic-tilt-response.md.

Run with: uv run python script/verify_tilt.py
Base tanh(beta)=1/5; M=sigma_3+sigma_4; tanh(s)=1/10. The tilted
integer weight is the base weight times (10+sigma_3 sigma_4).
The parameter s is NOT rational: 1/10 < atanh(1/10) < 10/99 follows
by integrating 1/(1-t^2). Gaussian-envelope checks below explicitly
use the weaker rational upper envelope s_upper=10/99.
Only integer arithmetic and Fraction are used; no numerical sampling.
"""

from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import prod


def bilinear(a, matrix, b):
    return sum((a[i] * matrix[i][j] * b[j] for i in range(len(a))
                for j in range(len(b))), Q(0))


def psd(matrix):
    """Exact symmetric Schur elimination, including zero pivots."""
    a = [row[:] for row in matrix]
    assert all(a[i][j] == a[j][i] for i in range(len(a)) for j in range(len(a)))
    rank = 0
    for k in range(len(a)):
        pivot = a[k][k]
        assert pivot >= 0
        if not pivot:
            assert all(a[k][j] == 0 for j in range(k + 1, len(a)))
            continue
        rank += 1
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                a[i][j] -= a[i][k] * a[k][j] / pivot
    return rank


def main():
    coordinate = tuple((i, j, 0) for i in range(3) for j in range(3))
    coordinate += ((3, 1, 0), (2, 1, 1), (2, 1, -1))
    n = len(coordinate)
    edge = tuple((i, j) for i, j in combinations(range(n), 2)
                 if sum(abs(a - b) for a, b in zip(coordinate[i], coordinate[j])) == 1)
    assert (3, 4) in edge and len(edge) == 15
    far_mask = (1 << 3) | (1 << 4)
    tau = Q(1, 10)
    sample = []
    for bits in range(1 << n):
        spin = tuple(1 if bits & (1 << i) else -1 for i in range(n))
        weight = prod(5 + spin[i] * spin[j] for i, j in edge)
        sample.append((spin, weight, weight * (10 + spin[3] * spin[4])))
    normalizer = [sum(row[law + 1] for row in sample) for law in (0, 1)]

    @cache
    def moment(mask, law):
        sites = tuple(i for i in range(n) if mask & (1 << i))
        return Q(sum(row[law + 1] * prod(row[0][i] for i in sites)
                     for row in sample), normalizer[law])

    def mask(i, j):
        return (1 << i) ^ (1 << j)  # Repeated sites cancel exactly.

    c_far = moment(far_mask, 0)
    covariance, gain, q_matrix, first, second = [], [], [], [], []
    for law, t in enumerate((Q(0), tau)):
        c = [[moment(mask(i, j), law) for j in range(n)] for i in range(n)]
        f = [c[i][3] + c[i][4] for i in range(n)]
        v = 2 + 2 * moment(far_mask, law)
        m4 = 8 + 8 * moment(far_mask, law)
        q, d1, d2 = [], [], []
        for i in range(n):
            q.append([])
            d1.append([])
            d2.append([])
            for j in range(n):
                a = moment(mask(i, j), 0)
                b = moment(mask(i, j) ^ far_mask, 0)
                denominator = 1 + t * c_far
                assert c[i][j] == (a + t * b) / denominator
                # Differentiate the rational tilt law using dt/ds=1-t^2.
                derivative = (1 - t*t) * (b - a*c_far) / denominator**2
                derivative2 = -2 * (1 - t*t) * (t + c_far) * (b - a*c_far) / denominator**3
                pair_m2 = 2*c[i][j] + 2*moment(mask(i, j) ^ far_mask, law)
                pair_m4 = 8*c[i][j] + 8*moment(mask(i, j) ^ far_mask, law)
                cov_m2 = pair_m2 - c[i][j]*v
                cov_m4 = pair_m4 - c[i][j]*m4
                assert derivative == cov_m2 / 2
                assert derivative2 == (cov_m4 - 2*v*cov_m2) / 4
                qij = c[i][j]*v + 2*f[i]*f[j] - pair_m2
                assert derivative == f[i]*f[j] - qij/2  # Q6.
                assert 0 <= derivative <= f[i]*f[j]
                assert -f[i]*f[j]*v <= derivative2 <= 3*f[i]*f[j]*v
                q[-1].append(qij)
                d1[-1].append(derivative)
                d2[-1].append(derivative2)
        # M^3=4M and M^5=16M give separate source-gain derivative checks.
        for i in range(n):
            assert d1[i][3] + d1[i][4] == f[i]*(4-v)/2
            assert d2[i][3] + d2[i][4] == f[i]*(16-m4-2*v*(4-v))/4
        assert psd(q) >= 1
        covariance.append(c)
        gain.append(f)
        q_matrix.append(q)
        first.append(d1)
        second.append(d2)

    # Native killed walk, with all coefficients frozen at the BASE law.
    f = gain[0]
    omega_domain = (6, 7)
    neighbor = {x: tuple(j if i == x else i for i, j in edge if x in (i, j))
                for x in omega_domain}
    transition = {x: {z: f[z] / sum(f[w] for w in neighbor[x]) for z in neighbor[x]}
                  for x in omega_domain}
    p67, p76 = transition[6][7], transition[7][6]
    determinant = 1 - p67*p76
    occupation = {6: (1+p76)/(2*determinant), 7: (1+p67)/(2*determinant)}
    assert occupation[6] - p76*occupation[7] == Q(1, 2)
    assert occupation[7] - p67*occupation[6] == Q(1, 2)
    exit_weight = [Q(0)]*n
    for x in omega_domain:
        for z, probability in transition[x].items():
            if z not in omega_domain:
                exit_weight[z] += occupation[x]*probability
    assert sum(exit_weight) == 1 and all(w >= 0 for w in exit_weight)
    u = [Q(1, 2)/f[i] if i in omega_domain else Q(0) for i in range(n)]
    out = [exit_weight[i]/f[i] for i in range(n)]
    residual = [u[i]-out[i] for i in range(n)]
    assert sum(u[i]*f[i] for i in range(n)) == 1
    assert sum(out[i]*f[i] for i in range(n)) == 1
    assert sum(residual[i]*f[i] for i in range(n)) == 0
    h = [bilinear(residual, c, u) for c in covariance]
    n0 = bilinear(residual, q_matrix[0], u)/2
    assert n0 == -bilinear(residual, first[0], u)  # Q14, no sign assumption.
    variance = [bilinear(residual, c, residual) for c in covariance]
    assert 0 < variance[1] < variance[0]  # A genuine finite variance decrease.

    # Check the whole 11-dimensional zero-BASE-gain subspace by exact PSD.
    reference = 3
    basis = []
    for i in range(n):
        if i != reference:
            a = [Q(0)]*n
            a[i], a[reference] = Q(1), -f[i]/f[reference]
            basis.append(a)
    loss = [[covariance[0][i][j]-covariance[1][i][j] for j in range(n)] for i in range(n)]
    projected_rank = psd([[bilinear(a, loss, b) for b in basis] for a in basis])

    # This is a WEAKER rational upper envelope, not the exact Q3 envelope at s.
    s_upper = Q(10, 99)
    v0 = 2 + 2*c_far
    assert 0 < tau < s_upper and s_upper*v0 < 1
    upper = s_upper/(1-s_upper*v0)
    envelope = [[loss[i][j]+upper*f[i]*f[j] for j in range(n)] for i in range(n)]
    assert psd(envelope) >= 1
    for i in range(n):
        assert f[i] <= gain[1][i] <= f[i]/(1-s_upper*v0)
        for j in range(n):
            assert 0 <= covariance[1][i][j]-covariance[0][i][j] <= upper*f[i]*f[j]

    print("4096-state integer sums: rational tilt, Q6, Q10, source derivatives and Q11 passed.")
    print("Base gains (U, U_out, R_U): (1, 1, 0); native exit weights frozen.")
    print(f"Finite variance loss Var_0(R_U)-Var_s(R_U): {variance[0]-variance[1]}")
    print(f"Mixed derivative potential N_0: {n0}")
    print(f"Finite mixed change H(s)-H(0): {h[1]-h[0]}")
    print(f"Zero-base-gain projected variance loss: exact PSD, rank {projected_rank}.")
    print("Weaker rational Gaussian envelope s_upper=10/99: matrix and entrywise checks passed.")
    print("All exact assertions passed; no critical bulk or macroscopic-weight claim.")


if __name__ == "__main__":
    main()
