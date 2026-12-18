"""Check both basis columns directly by free-field Wick contractions.

Use the improved scalar stress and the symmetrized fermion stress of
Osborn and Petkou (hep-th/9307010, eqs. 5.1-5.3) in three dimensions.
One factor 1/(4*pi) is omitted from each propagator. All coordinates are
axial, all polarizations diagonal and traceless. Arithmetic is rational.
"""

from fractions import Fraction as F
from functools import cache
from itertools import permutations, product
from math import comb, factorial, prod

D = (-F(1, 2), -F(1, 2), F(1))
J = (F(1), -F(1), F(0))


@cache
def derivative(z, axes):
    # Transverse Taylor coefficients of (z*z+x*x+y*y)^(-1/2), then z derivatives.
    i, j, k = (axes.count(a) for a in range(3))
    if i % 2 or j % 2:
        return F(0)
    m = (i + j) // 2
    binomial = F((-1) ** m * comb(2 * m, m), 4**m)
    c = factorial(i) * factorial(j) * binomial * comb(m, i // 2)
    return c * F(
        (-1 if z > 0 else 1) ** k * prod(range(2 * m + 1, 2 * m + 1 + k)),
        abs(z) ** (2 * m + 1 + k),
    )


def scalar_vertex(p):
    # Incoming and outgoing legs of the same quadratic vertex.
    for i, w in enumerate(p):
        if w:
            yield 3 * w / 4, (i,), (i,)
            yield -w / 8, (), (i, i)
            yield -w / 8, (i, i), ()


def boson(pols, points):
    result = F(0)
    for terms in product(*(scalar_vertex(p) for p in pols)):
        weight = prod(t[0] for t in terms)
        for i, (j, prev) in enumerate(zip(points, terms)):
            end = (i + 1) % len(pols)
            to = terms[end][1]
            weight *= (-1) ** len(to) * derivative(j - points[end], prev[2] + to)
        result += weight
    return result * {2: 2, 3: 8}[len(pols)]


@cache
def trace(word):
    # tr(1)=2 and tr(gamma_i gamma_j+gamma_j gamma_i)=4 delta_ij.
    if not word:
        return 2
    return sum(
        (-1) ** (j + 1) * trace(word[1:j] + word[j + 1 :])
        for j in range(1, len(word))
        if word[j] == word[0]
    )


def fermion_vertex(p):
    for i, w in enumerate(p):
        if w:
            yield w / 2, i, (), (i,)
            yield -w / 2, i, (i,), ()


def majorana(pols, points):
    result = F(0)
    for order in permutations(range(1, len(pols))):
        path = (0, *order)
        for terms in product(*(fermion_vertex(pols[i]) for i in path)):
            weight = prod(t[0] for t in terms)
            factors = []
            for i, a in enumerate(path):
                end = (i + 1) % len(path)
                b = path[end]
                to = terms[end][2]
                # S(x)=-gamma.grad(1/|x|), with the same sphere factor stripped.
                terms_i = []
                for u in range(3):
                    coef = (-1) ** (1 + len(to)) * derivative(
                        points[a] - points[b], terms[i][3] + to + (u,)
                    )
                    if coef:
                        terms_i.append((coef, (terms[i][1], u)))
                factors.append(terms_i)
            for term in product(*factors):
                word = sum((t[1] for t in term), ())
                result += weight * prod(t[0] for t in term) * trace(word)
    return -result / 2  # closed fermion loop and half of a Dirac field


def main():
    for engine, target in [(boson, (675, 126)), (majorana, (540, 144))]:
        for p in (J, D):
            assert engine((p, p), (0, 1)) == F(3, 2) * sum(w * w for w in p)
        x, y = (-256 * engine(pols, (-1, 0, 1)) for pols in ((D, D, D), (J, D, J)))
        print(engine.__name__, x, y)
        assert (x, y) == target
        assert (75 * y - 14 * x) / (2 * x + 15 * y) == int(engine is majorana)


if __name__ == "__main__":
    main()
