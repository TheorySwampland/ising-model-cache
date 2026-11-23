"""Exact finite-law audit of TC4--TC7 and the abstract TB15a bound.

Run: uv run python script/verify_thick_block.py

The only Ising graph is the filled 2x2x2 nearest-neighbor cube. At
tanh(beta)=1/5, independently enumerate its 256 spin states with weights
prod(5+sigma_i sigma_j) and 4096 FK states with weights 2^(closed+k).
U is positive on the x=0 face; W and the unit-mass M are positive on x=1.
Their coefficients are frozen, but they are NOT native gain-one sources.
W deliberately overlaps M: this tests algebra, not the target geometry.

One remote diagonal coupling has tanh(j)=1/7. All reweighted laws are
rational; the actual j=atanh(1/7) is never treated as a rational number.
The final Gram example is abstract and is not an Ising counterexample.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


COORDINATE = tuple(product(range(2), repeat=3))
EDGE = tuple((i, j) for i, j in combinations(range(8), 2)
             if sum(abs(a-b) for a, b in zip(COORDINATE[i], COORDINATE[j])) == 1)
assert len(EDGE) == 12
NEAR = tuple(i for i, x in enumerate(COORDINATE) if x[0] == 0)
FAR = tuple(i for i, x in enumerate(COORDINATE) if x[0] == 1)


def face_source(face, numerator):
    coefficient = [Q(0)]*8
    for vertex, value in zip(face, numerator):
        coefficient[vertex] = Q(value, 10)
    return tuple(coefficient)


SOURCE = {
    "U": face_source(NEAR, (1, 2, 3, 4)),
    "W": face_source(FAR, (4, 3, 1, 2)),
    "M": face_source(FAR, (1, 3, 2, 4)),
}
SOURCE["D"] = tuple(w-u for u, w in zip(SOURCE["U"], SOURCE["W"]))
assert sum(SOURCE["M"]) == 1
SOURCE_PAIR = (("U", "U"), ("W", "U"), ("D", "U"))
REMOTE_PAIR = tuple(combinations(FAR, 2))
assert len(REMOTE_PAIR) == 6


def partition(bits, edge):
    parent = list(range(8))

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for position, (x, y) in enumerate(edge):
        if bits & (1 << position):
            rx, ry = root(x), root(y)
            parent[rx] = ry
    return tuple(root(x) for x in range(8))


def cluster_observable(label):
    mass = {}
    for name, coefficient in SOURCE.items():
        value = [Q(0)]*8
        for x in range(8):
            value[label[x]] += coefficient[x]
        mass[name] = value
    axy = {(x, y): sum((mass[x][i]*mass[y][i] for i in range(8)), Q(0))
           for x, y in SOURCE_PAIR}
    return mass, axy


def determinant(matrix):
    if not matrix:
        return Q(1)
    return sum(((-1)**j*matrix[0][j]*determinant(
        [row[:j]+row[j+1:] for row in matrix[1:]])
        for j in range(len(matrix))), Q(0))


def verify_abstract_gram():
    # Four mutually orthogonal groups with metric c times the identity.
    # Three displayed vectors are their average, their half-sum, and group 1.
    c = Q(4, 3)
    vector = ((Q(1, 4),)*4, (Q(1, 2),)*4, (Q(1), Q(0), Q(0), Q(0)))
    gram = [[c*sum(a*b for a, b in zip(x, y)) for y in vector] for x in vector]
    assert all(0 <= entry <= c for row in gram for entry in row)
    for size in (1, 2, 3):
        for index in combinations(range(3), size):
            assert determinant([[gram[i][j] for j in index] for i in index]) >= 0
    d, e, f = gram[0][0], gram[0][1], gram[1][1]
    assert (d, e, f) == (c/4, c/2, c)
    assert e*e == d*f and d-e == -c/4
    print("Abstract 3x3 Gram: PSD, nonnegative entries, T=-c/4; not an Ising example.")


def main():
    spin_sample = []
    for bits in range(256):
        spin = tuple(1 if bits & (1 << i) else -1 for i in range(8))
        weight = prod(5+spin[i]*spin[j] for i, j in EDGE)
        linear = {name: sum((a*b for a, b in zip(coefficient, spin)), Q(0))
                  for name, coefficient in SOURCE.items()}
        spin_sample.append((spin, weight, linear))
    spin_z = sum(weight for _, weight, _ in spin_sample)

    def spin_mean(observable, added_pair=None):
        numerator, denominator = Q(0), 0
        for spin, weight, linear in spin_sample:
            if added_pair is not None:
                a, b = added_pair
                weight *= 7+spin[a]*spin[b]
            numerator += weight*observable(spin, linear)
            denominator += weight
        return numerator/denominator

    fk_sample = []
    for bits in range(4096):
        label = partition(bits, EDGE)
        weight = 2**(12-bits.bit_count()+len(set(label)))
        mass, axy = cluster_observable(label)
        fk_sample.append((label, weight, mass, axy))
    fk_z = sum(row[1] for row in fk_sample)
    # 5+sigma_i sigma_j = 4+2*1_{sigma_i=sigma_j} on each old edge.
    assert spin_z == 2**12*fk_z

    def fk_mean(observable):
        return sum((row[1]*observable(row) for row in fk_sample), Q(0))/fk_z

    mean_xy = {}
    for x, y in SOURCE_PAIR:
        mean_xy[x, y] = spin_mean(lambda spin, value: value[x]*value[y])
        assert mean_xy[x, y] == fk_mean(lambda row: row[3][x, y])

    response = {}
    for a, b in REMOTE_PAIR:
        pair_mean = spin_mean(lambda spin, value: spin[a]*spin[b])
        assert pair_mean == fk_mean(lambda row: int(row[0][a] == row[0][b]))
        for x, y in SOURCE_PAIR:
            spin_cov = (spin_mean(lambda spin, value: value[x]*value[y]*spin[a]*spin[b])
                        - mean_xy[x, y]*pair_mean)
            reweight = (fk_mean(lambda row: row[3][x, y]*int(row[0][a] == row[0][b]))
                        - mean_xy[x, y]*pair_mean)

            def joining(row):
                label, _, mass, _ = row
                ca, cb = label[a], label[b]
                if ca == cb:
                    return Q(0)
                return mass[x][ca]*mass[y][cb]+mass[x][cb]*mass[y][ca]

            direct = fk_mean(joining)
            assert spin_cov == reweight+direct
            if x != "D":
                assert reweight >= 0 and direct >= 0
            response[x, y, a, b] = (reweight, direct)

    weighted = [sum((SOURCE["M"][a]*SOURCE["M"][b]*response["D", "U", a, b][k]
                     for a, b in REMOTE_PAIR), Q(0)) for k in (0, 1)]
    full_spin_cov = (spin_mean(lambda spin, value: value["D"]*value["U"]*value["M"]**2)
                     - mean_xy["D", "U"]*spin_mean(lambda spin, value: value["M"]**2))/2
    assert sum(weighted) == full_spin_cov != 0
    # Signed DU parts also agree separately with their WU-UU decomposition.
    for a, b in REMOTE_PAIR:
        for k in (0, 1):
            assert response["D", "U", a, b][k] == (
                response["W", "U", a, b][k]-response["U", "U", a, b][k])

    # Add the non-nearest-neighbor diagonal of the x=1 face, tanh(j)=1/7.
    a, b = FAR[0], FAR[-1]
    assert (a, b) not in EDGE
    t = Q(1, 7)
    pair_mean = spin_mean(lambda spin, value: spin[a]*spin[b])
    spin_z_added = sum(weight*(7+spin[a]*spin[b]) for spin, weight, _ in spin_sample)
    assert Q(spin_z_added, spin_z) == 7*(1+t*pair_mean)

    # Independent enlarged FK enumeration: new bond has p=1/4.
    # Its closed/open coefficients are 6 and 2, from 7+sigma_a sigma_b.
    projected = [0]*4096
    fk_z_added = 0
    fk_numerator = {pair: Q(0) for pair in SOURCE_PAIR}
    for bits in range(8192):
        old_bits = bits & 4095
        opened = bool(bits & 4096)
        label = partition(bits, EDGE+((a, b),))
        weight = (2 if opened else 6)*2**(12-old_bits.bit_count()+len(set(label)))
        projected[old_bits] += weight
        fk_z_added += weight
        _, axy = cluster_observable(label)
        for pair in SOURCE_PAIR:
            fk_numerator[pair] += weight*axy[pair]
    assert spin_z_added == 2**12*fk_z_added
    assert Q(fk_z_added, fk_z) == 7*(1+t*pair_mean)
    for bits, (label, weight, _, _) in enumerate(fk_sample):
        indicator = int(label[a] == label[b])
        density = Q(projected[bits], fk_z_added)/Q(weight, fk_z)
        assert density == (1+t*indicator)/(1+t*pair_mean)
    for x, y in SOURCE_PAIR:
        tilted = spin_mean(lambda spin, value: value[x]*value[y], (a, b))
        assert tilted == fk_numerator[x, y]/fk_z_added
        reweight, direct = response[x, y, a, b]
        assert tilted-mean_xy[x, y] == t*(reweight+direct)/(1+t*pair_mean)
        if x != "D":
            assert reweight > 0 and direct > 0  # neither term is vacuous here

    print("Filled cubic NN graph: 8 spins, 12 edges; 256 spin and 4096 old FK states.")
    print("TC4: all 6 remote pairs, UU/WU/DU; both positive-source parts nonnegative.")
    print("TC7: sum w_a w_b response = Cov(DU,M^2)/2 exactly, with no extra factor 2.")
    print("Exact signed full-source derivative:", full_spin_cov)
    print("TC5/TC6: direct spin reweight and 8192 enlarged FK states agree;")
    print("all 4096 old-bond densities equal (1+t I)/(1+t G), t=1/7.")
    print("The actual added coupling j=atanh(1/7) was not evaluated as a rational.")
    verify_abstract_gram()
    print("All exact identities passed. This verifies neither beta_c geometry nor BT27.")


if __name__ == "__main__":
    main()
