"""Exact audit of the complete weighted FK response and its moment bounds.

Run from this unit: uv run python script/verify_weighted_cluster.py

The graph is the filled 2x2x2 NN cube at tanh(beta)=1/5. M is the
uniform mean of its four x=1 spins. U is the gain-normalized mean on
x=0; W is the gain-normalized mean on x=1. Cube symmetry makes W the
actual uniform-start native exit for Omega={x=0}. W overlaps M, so this
is an algebra audit, not the separated critical thick-block geometry.

The complete tilt has u=8*log(101/100), hence exp(u*M^2/2)=(101/100)^e
with e=(sum_far sigma)^2/4 in {0,1,4}. All spin and FK weights are
integers after an explicit common scaling. No assertion uses floats
or treats the logarithm u as a rational number.

Both 256-spin-state laws and the 4096/16384-state FK laws are enumerated
independently. Conditional checks are cached by cluster partition and
therefore cover every FK edge state, not a selected sample.
"""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import prod


COORDINATE = tuple(product(range(2), repeat=3))
EDGE = tuple((i, j) for i, j in combinations(range(8), 2)
             if sum(abs(a-b) for a, b in zip(COORDINATE[i], COORDINATE[j])) == 1)
NEAR = tuple(i for i, x in enumerate(COORDINATE) if x[0] == 0)
FAR = tuple(i for i, x in enumerate(COORDINATE) if x[0] == 1)
REMOTE_PAIR = tuple(combinations(FAR, 2))
NEW_PAIR = tuple(pair for pair in REMOTE_PAIR if pair not in EDGE)
NEAR_MASK = sum(1 << i for i in NEAR)
FAR_MASK = sum(1 << i for i in FAR)
assert (len(EDGE), len(REMOTE_PAIR), len(NEW_PAIR)) == (12, 6, 2)

TILT_RATIO = Q(101, 100)
LAMBDA_UPPER = Q(2, 25)
G_UPPER = Q(25, 23)
# log(1+x)<x implies 0<u<8/100=2/25. Since |M|<=1, lambda=u*v<2/25.
assert 8*(TILT_RATIO-1) == LAMBDA_UPPER < Q(1, 4)
assert G_UPPER == 1/(1-LAMBDA_UPPER)


class SpinLaw:
    def __init__(self, tilted):
        self.sample = []
        for bits in range(256):
            spin = tuple(1 if bits & (1 << i) else -1 for i in range(8))
            weight = prod(3 if spin[i] == spin[j] else 2 for i, j in EDGE)
            near, far = sum(spin[i] for i in NEAR), sum(spin[i] for i in FAR)
            if tilted:
                exponent = far*far//4
                assert exponent in (0, 1, 4)
                weight *= 101**exponent * 100**(4-exponent)
            self.sample.append((spin, near, far, weight))
        self.z = sum(row[3] for row in self.sample)

    @cache
    def moment(self, near_power, far_power):
        return Q(sum(weight*near**near_power*far**far_power
                     for _, near, far, weight in self.sample), self.z)

    def gain(self, site):
        return Q(sum(weight*spin[site]*far for spin, _, far, weight in self.sample),
                 4*self.z)


def partition(bits, edge):
    parent = list(range(8))

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for position, (x, y) in enumerate(edge):
        if bits & (1 << position):
            parent[root(x)] = root(y)
    block = {}
    for x in range(8):
        r = root(x)
        block[r] = block.get(r, 0) | (1 << x)
    return tuple(sorted(block.values()))


@cache
def feature(block):
    mass = tuple(((b & NEAR_MASK).bit_count(), (b & FAR_MASK).bit_count())
                 for b in block)
    label = tuple(next(i for i, b in enumerate(block) if b & (1 << x))
                  for x in range(8))
    n2 = sum(n*n for n, f in mass)
    nf = sum(n*f for n, f in mass)
    f2 = sum(f*f for n, f in mass)
    knn = sum(n*n*f*f for n, f in mass)
    knf = sum(n*f**3 for n, f in mass)
    jnn, jnf = nf*nf-knn, nf*f2-knf
    out = dict(n2=n2, nf=nf, f2=f2, knn=knn, knf=knf,
               jnn=jnn, jnf=jnf, hnn=n2*f2+2*jnn, hnf=nf*f2+2*jnf,
               mass=mass, label=label, signature=tuple(sorted(mass)))
    assert jnn >= 0 and jnf >= 0

    # Sum ALL six remote pairs before comparing with WT3/WT4.
    pairs_jnn = pairs_jnf = connected = 0
    for a, b in REMOTE_PAIR:
        ca, cb = label[a], label[b]
        if ca == cb:
            connected += 1
        else:
            na, fa = mass[ca]
            nb, fb = mass[cb]
            pairs_jnn += 2*na*nb
            pairs_jnf += fa*nb+fb*na
    assert pairs_jnn == jnn and pairs_jnf == jnf
    assert 2*connected == f2-4  # diagonal coefficient sum is retained separately

    # WC8: every near-to-far cluster crosses one of the four actual exit sites.
    assert sum(n > 0 and f > 0 for n, f in mass) <= 4
    assert 4*knn >= nf*nf
    return out


@cache
def conditional_distribution(signature):
    distribution = Counter()
    for sign in product((-1, 1), repeat=len(signature)):
        near = sum(e*n for e, (n, f) in zip(sign, signature))
        far = sum(e*f for e, (n, f) in zip(sign, signature))
        distribution[near, far] += 1
    return distribution, 2**len(signature)


@cache
def conditional_moment(signature, near_power, far_power):
    distribution, denominator = conditional_distribution(signature)
    numerator = sum(count*near**near_power*far**far_power
                    for (near, far), count in distribution.items())
    # Expansion into independent sign monomials also shows integrality.
    assert numerator % denominator == 0
    return numerator//denominator


def verify_conditional(block):
    f = feature(block)
    moment = lambda i, j: conditional_moment(f["signature"], i, j)
    assert f["hnn"] == moment(2, 2)
    assert f["hnf"] == moment(1, 3)
    for k in range(4):
        # All four WT13 inequalities, for UU and WU, with positive scalars removed.
        assert f["hnn"]*f["n2"]**k <= moment(2*k+2, 2)
        assert f["hnf"]*f["n2"]**k <= moment(2*k+1, 3)
        assert f["n2"]**(k+1) <= moment(2*k+2, 0)
        assert f["nf"]*f["n2"]**k <= moment(2*k+1, 1)
        assert f["hnn"]*f["f2"]**k <= moment(2, 2*k+2)
        assert f["hnf"]*f["f2"]**k <= moment(1, 2*k+3)
        assert f["n2"]*f["f2"]**k <= moment(2, 2*k)
        assert f["nf"]*f["f2"]**k <= moment(1, 2*k+1)


class FKLaw:
    def __init__(self, tilted):
        self.edge = EDGE+NEW_PAIR if tilted else EDGE
        coefficient = []
        for i, j in self.edge:
            if tilted and i in FAR and j in FAR:
                coefficient.append((103, 200) if (i, j) in EDGE else (1, 100))
            else:
                coefficient.append((1, 2))
        if tilted:
            assert Counter(coefficient) == Counter({(1, 2): 8, (103, 200): 4,
                                                    (1, 100): 2})
        self.weight = Counter()
        for bits in range(1 << len(self.edge)):
            block = partition(bits, self.edge)
            weight = (1 << len(block))*prod(
                opened if bits & (1 << i) else closed
                for i, (opened, closed) in enumerate(coefficient))
            self.weight[block] += weight
        self.z = sum(self.weight.values())

    def mean(self, observable):
        return Q(sum(weight*observable(feature(block))
                     for block, weight in self.weight.items()), self.z)


def odd_double_factorial(n):
    return prod(range(1, n+1, 2))


def main():
    base_spin, tilted_spin = SpinLaw(False), SpinLaw(True)
    base_fk, tilted_fk = FKLaw(False), FKLaw(True)
    assert base_spin.z == base_fk.z
    # The six far-edge factors add a state-independent 101^2 to our spin scaling.
    assert tilted_fk.z == 101**2*tilted_spin.z

    gains = tuple(base_spin.gain(i) for i in range(8))
    fn, ff = gains[NEAR[0]], gains[FAR[0]]
    assert all(gains[x] == fn for x in NEAR)
    assert all(gains[x] == ff for x in FAR)
    alpha, gamma, magnetic = 1/(4*fn), 1/(4*ff), Q(1, 4)
    v = magnetic**2*base_spin.moment(0, 2)
    assert v == ff and 0 < v <= 1
    assert alpha*magnetic*base_spin.moment(1, 1) == 1
    assert gamma*magnetic*base_spin.moment(0, 2) == 1

    # Frozen native occupation/exit equations, independently of the response audit.
    neighbor = {x: tuple(y if x == z else z for z, y in EDGE if x in (z, y))
                for x in range(8)}
    transition = {(x, y): gains[y]/sum(gains[z] for z in neighbor[x])
                  for x in NEAR for y in neighbor[x]}
    occupation = {x: (2*fn+ff)/(4*ff) for x in NEAR}
    for y in NEAR:
        assert occupation[y] == Q(1, 4)+sum(
            occupation[x]*transition.get((x, y), 0) for x in NEAR)
    for z in FAR:
        assert sum(occupation[x]*transition.get((x, z), 0) for x in NEAR) == Q(1, 4)

    blocks = set(base_fk.weight) | set(tilted_fk.weight)
    for block in blocks:
        verify_conditional(block)

    a0 = alpha**2*base_spin.moment(2, 0)
    b0 = alpha*gamma*base_spin.moment(1, 1)
    k0 = max(Q(1), v*a0, v*b0)
    kbar = k0+LAMBDA_UPPER*G_UPPER
    total_response = []
    audit_count = 0

    for spin, fk in ((base_spin, base_fk), (tilted_spin, tilted_fk)):
        vu = magnetic**2*spin.moment(0, 2)
        au = alpha**2*spin.moment(2, 0)
        bu = alpha*gamma*spin.moment(1, 1)
        fu = alpha*magnetic*spin.moment(1, 1)
        fw = gamma*magnetic*spin.moment(0, 2)
        assert vu <= G_UPPER*v and fu <= G_UPPER and fw <= G_UPPER
        assert au <= kbar/v and bu <= kbar/v
        assert magnetic**2*fk.mean(lambda f: f["f2"]) == vu

        result = {}
        for pair, scalar, akey, hkey, jkey, kkey, power in (
            ("UU", alpha**2, "n2", "hnn", "jnn", "knn", (2, 0)),
            ("WU", alpha*gamma, "nf", "hnf", "jnf", "knf", (1, 1)),
        ):
            mean_a = scalar*fk.mean(lambda f: f[akey])
            mean_h = scalar*magnetic**2*fk.mean(lambda f: f[hkey])
            mean_j = scalar*magnetic**2*fk.mean(lambda f: f[jkey])
            mean_k = scalar*magnetic**2*fk.mean(lambda f: f[kkey])
            cov_as = scalar*magnetic**2*(
                fk.mean(lambda f: f[akey]*f["f2"])
                -fk.mean(lambda f: f[akey])*fk.mean(lambda f: f["f2"]))
            mean_spin = scalar*spin.moment(*power)
            mixed_spin = scalar*magnetic**2*spin.moment(power[0], power[1]+2)
            score = (mixed_spin-mean_spin*vu)/2
            assert mean_a == mean_spin and mean_h == mixed_spin
            assert score == cov_as/2+mean_j == (mean_h-vu*mean_a)/2
            assert cov_as >= 0 and mean_j >= 0
            result[pair] = dict(mean=mean_a, score=score, k=mean_k, cov=cov_as)

            for k in range(4):
                # Global WT13 is also checked against the independent spin sum.
                ha = scalar*magnetic**2*alpha**(2*k)*fk.mean(
                    lambda f: f[hkey]*f["n2"]**k)
                hs = scalar*magnetic**(2*k+2)*fk.mean(
                    lambda f: f[hkey]*f["f2"]**k)
                assert ha <= scalar*alpha**(2*k)*magnetic**2*spin.moment(
                    power[0]+2*k, power[1]+2)
                assert hs <= scalar*magnetic**(2*k+2)*spin.moment(
                    power[0], power[1]+2*k+2)

                lhs_p = (v/kbar)**k*(ha+vu*scalar*alpha**(2*k)*fk.mean(
                    lambda f: f[akey]*f["n2"]**k))
                lhs_q = (G_UPPER*v)**(-k)*(hs+vu*scalar*magnetic**(2*k)*fk.mean(
                    lambda f: f[akey]*f["f2"]**k))
                rhs = 2*odd_double_factorial(2*k+1)*(
                    G_UPPER*kbar+(2*k+2)*G_UPPER**2)
                assert lhs_p <= rhs and lhs_q <= rhs
                audit_count += 2

        # The single-W Wick formula in WT16, with actual tilted covariances.
        for k in range(4):
            actual = gamma*alpha**(2*k+1)*magnetic**2*spin.moment(2*k+1, 3)
            second = 2*k*bu*fu**2*au**(k-1) if k else Q(0)
            wick = odd_double_factorial(2*k+1)*(
                bu*vu*au**k+second+2*fw*fu*au**k)
            assert actual <= wick

        # WC4 and WC9, including their variance and reweight subtractions.
        var_z = alpha**2*magnetic**2*fk.mean(lambda f: f["nf"]**2)-fu**2
        quu = fu**2-result["UU"]["score"]
        qwu = fw*fu-result["WU"]["score"]
        assert quu == result["UU"]["k"]-var_z-result["UU"]["cov"]/2
        delta_cut = result["UU"]["k"]-(var_z+fu**2)/4
        assert delta_cut >= 0 and var_z >= 0 and quu >= 0 and qwu >= 0
        score_du = result["WU"]["score"]-result["UU"]["score"]
        assert score_du == fu*(fw-fu)+quu-qwu
        assert score_du == (fu*(fw-fu)+fu**2/4+delta_cut
                            -Q(3, 4)*var_z-result["UU"]["cov"]/2-qwu)
        total_response.append(result["WU"]["mean"]-result["UU"]["mean"])

    # This is u*T, an exactly rational covariance change; u itself is logarithmic.
    u_times_t = total_response[1]-total_response[0]
    print("Filled cube: 8 spins, 12 NN edges; 256 spin states in each independent law.")
    print("FK: 4096 base and 16384 full-tilt edge states;", len(blocks), "cluster partitions.")
    print("Frozen gains F_near =", fn, "; F_far = v =", ff)
    print("Native uniform exit verified; its support overlaps M, so this is algebra only.")
    print("All six far pairs: weighted J, identity H, and full centered UU/WU/DU scores passed.")
    print("WT13: k=0..3 on every represented FK partition;", audit_count,
          "global rational WT15 moment bounds passed.")
    print("One-W Wick coefficients and WC4/WC9 fourth-defect/cutset balances passed.")
    print("u*T =", u_times_t)
    print("u=8 log(101/100), 0<lambda<2/25<1/4; no logarithm was made rational.")
    print("All exact checks passed. No critical geometry, exponential-series theorem, or BT27 floor is inferred.")


if __name__ == "__main__":
    main()
