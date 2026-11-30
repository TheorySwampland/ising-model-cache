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
    totals = [0]*10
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
                  ((1, 0), (1, 1), (1, 2), (1, 3)),
                  (), ((1, 0), (1, 1), (2, 2), (2, 3)),
                  ((0, 0), (1, 1), (1, 0), (2, 2), (2, 0), (3, 3)),
                  ((0, 0), (1, 1), (1, 0), (2, 2), (2, 1), (3, 2))]
        queries = []
        for k, slots in enumerate(checks):
            coefficient, word = 1, 0
            for v, i in slots:
                coefficient *= radii[v][i]
                word ^= characters[v][i]
            if k in (6, 7):
                coefficient *= max(radii[0][:2]) == 2 and max(radii[3][2:]) == 2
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
    s = t*t
    pin_mass = (1-s**3)**2/16
    mean = (s-s*s)/(1-s**3)
    expected = [1, t**3, t**4/2, t**3/2, t**6/2, Fraction(1, 2),
                pin_mass, pin_mass*(mean+mean**2)/2]
    assert actual[:8] == expected, (actual, expected)
    # Obtain the last six-spin observables by an independent four-copy tree expansion.
    rows = ((1, 1, 1, 1), (1, 1, -1, -1), (1, -1, 1, -1), (-1, 1, 1, -1))
    points = (0, 1, 1, 2, 2, 3)
    for recorded, colors in zip(actual[8:], ((0, 1, 0, 2, 0, 3), (0, 1, 0, 2, 1, 2))):
        numerator = [0]*13
        for copies in product(range(4), repeat=6):
            if any(copies.count(i) % 2 for i in range(4)):
                continue
            sign = 1
            for color, copy in zip(colors, copies):
                sign *= rows[color][copy]
            power = sum(sum(v > edge and c == copy for v, c in zip(points, copies)) % 2
                        for copy in range(4) for edge in range(3))
            numerator[power] += sign
        assert recorded == sum(a*t**i for i, a in enumerate(numerator))/64
    print(f'{leaves} amplitude and bond configurations; separated four-color readout {actual[2]}')
