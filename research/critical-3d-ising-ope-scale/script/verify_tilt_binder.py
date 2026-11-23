"""Exact finite-law checks of the scalar-deficit finite-tilt transfer.

Run: uv run python script/verify_tilt_binder.py
The graph is the existing twelve-spin induced graph, tanh(beta)=1/5.
M=sigma_3+sigma_4, X=the frozen native source U on Omega={6,7},
and S=X/2+M. Check scalar moments through order 12, all mixed
coefficient deficits at those orders, and the finite tilt tanh(s)=1/10.
The actual s=atanh(1/10) is NOT evaluated as a rational. The final
irrational envelope is certified by rational endpoint bounds and
squaring positive quantities; no floating-point arithmetic is used.
"""

from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import comb, prod


def main():
    coordinate = tuple((i, j, 0) for i in range(3) for j in range(3))
    coordinate += ((3, 1, 0), (2, 1, 1), (2, 1, -1))
    n = len(coordinate)
    edge = tuple((i, j) for i, j in combinations(range(n), 2)
                 if sum(abs(a-b) for a, b in zip(coordinate[i], coordinate[j])) == 1)
    sample = []
    for bits in range(1 << n):
        spin = tuple(1 if bits & (1 << i) else -1 for i in range(n))
        weight = prod(5+spin[i]*spin[j] for i, j in edge)
        sample.append((spin, weight, weight*(10+spin[3]*spin[4])))
    normalizer = [sum(row[law+1] for row in sample) for law in (0, 1)]

    @cache
    def spin_pair(i, j):
        return Q(sum(weight*spin[i]*spin[j] for spin, weight, _ in sample), normalizer[0])

    f = [spin_pair(i, 3)+spin_pair(i, 4) for i in range(n)]
    domain = (6, 7)
    neighbor = {x: tuple(j if i == x else i for i, j in edge if x in (i, j)) for x in domain}
    transition = {x: {z: f[z]/sum(f[w] for w in neighbor[x]) for z in neighbor[x]} for x in domain}
    p67, p76 = transition[6][7], transition[7][6]
    occupation = {6: (1+p76)/(2*(1-p67*p76)), 7: (1+p67)/(2*(1-p67*p76))}
    omega = [Q(0)]*n
    for x in domain:
        for z, probability in transition[x].items():
            if z not in domain:
                omega[z] += occupation[x]*probability
    assert sum(omega) == 1
    u = [Q(1, 2)/f[i] if i in domain else Q(0) for i in range(n)]
    out = [omega[i]/f[i] for i in range(n)]
    assert sum(u[i]*f[i] for i in range(n)) == sum(out[i]*f[i] for i in range(n)) == 1

    # Aggregate an independently enumerated law of (U,M); high powers stay exact.
    joint = {}
    out_cross = [Q(0), Q(0)]
    for spin, weight0, weight1 in sample:
        x = sum(u[i]*spin[i] for i in range(n))
        y = sum(out[i]*spin[i] for i in range(n))
        m = spin[3]+spin[4]
        weights = joint.setdefault((x, m), [0, 0])
        for law, weight in enumerate((weight0, weight1)):
            weights[law] += weight
            out_cross[law] += weight*x*y
    out_cross = [out_cross[law]/normalizer[law] for law in (0, 1)]

    @cache
    def mixed(j, k, law=0):
        return sum((weights[law]*x**j*m**k for (x, m), weights in joint.items()), Q(0))/normalizer[law]

    vx, v, gain = mixed(2, 0), mixed(0, 2), mixed(1, 1)
    assert gain == 1
    a = Q(1, 2)
    variance = a*a*vx+2*a*gain+v

    def scalar_moment(order):
        return sum((weights[0]*(a*x+m)**order for (x, m), weights in joint.items()), Q(0))/normalizer[0]

    assert scalar_moment(2) == variance
    d4 = 3*variance**2-scalar_moment(4)
    assert d4 > 0

    @cache
    def wick(j, k):
        if j == k == 0:
            return Q(1)
        if j < 0 or k < 0 or (j+k) % 2:
            return Q(0)
        if j:
            return (j-1)*vx*wick(j-2, k)+k*gain*wick(j-1, k-1)
        return (k-1)*v*wick(0, k-2)

    def odd_factorial(k):
        return prod(range(1, 2*k, 2))

    scalar_deficit = {}
    for k in range(2, 7):
        deficit = odd_factorial(k)*variance**k-scalar_moment(2*k)
        assert 0 <= deficit <= Q(odd_factorial(k)*k*(k-1), 6)*d4*variance**(k-2)
        scalar_deficit[2*k] = deficit
        # Check every mixed coefficient, not only the chosen X^2 M^(2n) entry.
        coefficient_sum = Q(0)
        for j in range(2*k+1):
            mixed_deficit = wick(j, 2*k-j)-mixed(j, 2*k-j)
            assert mixed_deficit >= 0
            coefficient_sum += comb(2*k, j)*a**j*mixed_deficit
        assert coefficient_sum == deficit
    assert scalar_deficit[4] == d4
    for order in range(1, 6):
        delta = wick(2, 2*order)-mixed(2, 2*order)
        assert comb(2*order+2, 2)*a*a*delta <= scalar_deficit[2*order+2]
        assert delta <= Q(order*odd_factorial(order), 6)*d4*variance**(order-1)/(a*a)

    # The actual parameter lies strictly between these rational bounds.
    # B(s)=F_X^2/(1-sv)-(Var_s X-Var_0 X)/s is increasing if the fixed
    # enumerated variance increment is nonnegative. Thus B(lo)<E_s/s<B(hi).
    lo, hi = Q(1, 10), Q(10, 99)
    assert v <= variance and hi*variance < 1
    increment = mixed(2, 0, 1)-vx
    assert increment >= 0
    e_lower = gain*gain/(1-lo*v)-increment/lo
    e_upper = gain*gain/(1-hi*v)-increment/hi
    assert 0 < e_lower < e_upper
    # The claimed RHS increases with s when V>=v. Its square at lo is
    # rational. This checks a stronger endpoint comparison than necessary.
    rhs_lower_squared = d4*d4*(1-lo*v)/(144*a**4*(1-lo*variance)**3)
    assert e_upper**2 <= rhs_lower_squared

    # Native one-sided transfer: E_s(U_out,U)>=0 with coefficients frozen.
    cross_increment = out_cross[1]-out_cross[0]
    assert cross_increment >= 0
    e_out_lower = 1/(1-lo*v)-cross_increment/lo
    assert e_out_lower > 0
    mixed_shift = increment-cross_increment  # H(s)-H(0), exactly rational.
    assert mixed_shift < 0
    assert e_lower-e_out_lower == -mixed_shift/lo

    print("4096-state finite law; all native source/exit coefficients frozen.")
    print("Scalar moment deficit bound: exact checks at orders 4, 6, 8, 10, 12 passed.")
    print("Every mixed Gaussian coefficient deficit at those orders is nonnegative.")
    print("X^2 M^(2n) coefficient-extraction bounds: n=1,...,5 passed.")
    print("Finite E_s(X,X)/s bound certified between rational endpoints, without evaluating s or sqrt.")
    print("Native E_s(U_out,U)>0 and one-sided finite-response transfer certified.")
    print("All exact assertions passed; this is finite-law verification, not a critical lower bound.")


if __name__ == "__main__":
    main()
