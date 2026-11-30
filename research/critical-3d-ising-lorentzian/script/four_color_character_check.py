"""Exhaust the positive character expansion on a four-vertex path with e^beta=2."""
from fractions import Fraction
from itertools import product


def reduce_row(row, basis):
    for pivot in basis:
        row = min(row, row ^ pivot)
    return row


def insert_row(row, basis):
    row = reduce_row(row, basis)
    return tuple(sorted((*basis, row), reverse=True)) if row else basis


def measure():
    # A full vertex has three independent signs and the fourth is their product.
    types = [((1, 1, 1, 1), (1, 2, 4, 7), 3)]
    for i in range(4):
        types.append((tuple(2*int(i == j) for j in range(4)),
                      tuple(int(i == j) for j in range(4)), 1))
    totals = [0]*6
    leaves = 0
    for shape in product(types, repeat=4):
        radii, local, digits = zip(*shape)
        characters = [tuple(x << (3*v) for x in row) for v, row in enumerate(local)]
        edges = []
        base = 1
        for v in range(3):
            strength = [a*b for a, b in zip(radii[v], radii[v+1])]
            base *= 2**(4-sum(strength))
            for i, k in enumerate(strength):
                if k:
                    edges.append((characters[v][i] ^ characters[v+1][i], 2**(2*k)-1))
        checks = [(), ((0, 0), (3, 0)), ((0, 0), (1, 1), (2, 2), (3, 3)),
                  ((0, 0), (3, 1), (1, 2), (1, 3)),
                  ((0, 0), (0, 1), (3, 2), (3, 3)),
                  ((1, 0), (1, 1), (1, 2), (1, 3))]
        queries = []
        for slots in checks:
            coefficient, word = 1, 0
            for v, i in slots:
                coefficient *= radii[v][i]
                word ^= characters[v][i]
            queries.append((word, coefficient))

        def visit(j, basis, weight):
            nonlocal leaves
            if j == len(edges):
                leaves += 1
                mass = weight << (sum(digits)-len(basis))
                for k, (word, coefficient) in enumerate(queries):
                    if coefficient and not reduce_row(word, basis):
                        totals[k] += mass*coefficient
                return
            word, factor = edges[j]
            visit(j+1, basis, weight)
            visit(j+1, insert_row(word, basis), weight*factor)

        visit(0, (), base)
    return [Fraction(x, totals[0]) for x in totals], leaves


if __name__ == '__main__':
    actual, leaves = measure()
    t = Fraction(3, 5)
    # The ordinary Ising chain has independent edge signs with mean t.
    expected = [1, t**3, t**4/2, t**3/2, t**6/2, Fraction(1, 2)]
    assert actual == expected, (actual, expected)
    print(f'{leaves} amplitude and bond configurations; separated four-color readout {actual[2]}')
