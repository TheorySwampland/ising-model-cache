#!/usr/bin/env python3
"""Exact new identities for six-neighbor-appell.md; standard library only.

This checks algebra and occurrence multiplicities, not the inherited Ising
correlation inequalities or their infinite-volume passage. No fitted coupling,
floating-point quadrature, or random graph experiment is used.
"""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import json


def subsets(items, k):
    return tuple(combinations(tuple(items), k))


def complement(items, chosen):
    return tuple(x for x in items if x not in chosen)


@lru_cache(None)
def partitions(items):
    """Unordered set partitions of occurrence labels, in canonical form."""
    if not items:
        return ((),)
    first, rest = items[0], items[1:]
    result = []
    for p in partitions(rest):
        result.append(tuple(sorted(((first,),) + p)))
        for j, block in enumerate(p):
            result.append(tuple(sorted(p[:j] + (tuple(sorted((first,) + block)),) + p[j + 1:])))
    return tuple(result)


def canonical(blocks):
    return tuple(sorted(tuple(sorted(b)) for b in blocks if b))


def clean(p):
    return Counter({k: v for k, v in p.items() if v})


def add(*polys):
    result = Counter()
    for p in polys:
        for k, v in p.items():
            result[k] += v
    return clean(result)


def scale(p, a):
    return clean(Counter({k: a * v for k, v in p.items()}))


def multiply(p, q):
    result = Counter()
    for a, x in p.items():
        for b, y in q.items():
            result[canonical(a + b)] += x * y
    return clean(result)


def symbol(block):
    return Counter({canonical((tuple(block),)): F(1)})


def moment(block):
    """A zero-field moment in the even cumulant basis."""
    if not block:
        return Counter({(): F(1)})
    return Counter({canonical(p): F(1) for p in partitions(tuple(block))
                    if all(len(b) % 2 == 0 for b in p)})


def wick(block):
    return Counter({canonical(p): F(1) for p in partitions(tuple(block))
                    if all(len(b) == 2 for b in p)})


def fourth_defect_moments(block):
    return add(wick(block), scale(symbol(block), -1))


def cumulant_moments(block):
    import math
    result = Counter()
    for p in partitions(tuple(block)):
        if all(len(b) % 2 == 0 for b in p):
            result[canonical(p)] += F((-1) ** (len(p) - 1) * math.factorial(len(p) - 1))
    return clean(result)


@lru_cache(None)
def appell(block):
    """Appell polynomial: (remaining spin occurrences, moment monomial)."""
    result = Counter({(tuple(block), ()): F(1)})
    for size in range(2, len(block) + 1, 2):
        for sub in subsets(block, size):
            for (spin, factors), coeff in appell(complement(block, sub)).items():
                result[(spin, canonical(factors + (sub,)))] -= coeff
    return clean(result)


def appell_cross_moments(a, b):
    result = Counter()
    for (spin_a, factors_a), ca in appell(a).items():
        for (spin_b, factors_b), cb in appell(b).items():
            factors = factors_a + factors_b
            if spin_a or spin_b:
                factors += (tuple(sorted(spin_a + spin_b)),)
            result[canonical(factors)] += ca * cb
    return clean(result)


def moments_to_cumulants(p):
    result = Counter()
    for factors, coeff in p.items():
        expansion = Counter({(): coeff})
        for block in factors:
            expansion = multiply(expansion, moment(block))
        result = add(result, expansion)
    return result


def poly_trim(a):
    a = list(map(F, a))
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return tuple(a)


def poly_add(a, b):
    n = max(len(a), len(b))
    return poly_trim([(a[j] if j < len(a) else 0) + (b[j] if j < len(b) else 0)
                      for j in range(n)])


def poly_scale(a, c):
    return poly_trim([c * x for x in a])


def poly_mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return poly_trim(out)


def tanh_multiple(k):
    import math
    if k == 0:
        return (F(0),), (F(1),)
    n = abs(k)
    sign = 1 if k > 0 else -1
    num = tuple(F(sign * math.comb(n, j) if j % 2 else 0) for j in range(n + 1))
    den = tuple(F(math.comb(n, j) if j % 2 == 0 else 0) for j in range(n + 1))
    return poly_trim(num), poly_trim(den)


def run():
    # The three rational heat-bath coefficients share this denominator.
    d4 = (1, 0, 6, 0, 1)
    d6 = (1, 0, 15, 0, 15, 0, 1)
    den = poly_mul(d4, d6)
    n1 = (0, 1, 0, 16, 0, 46, 0, 16, 0, 1)
    n3 = poly_mul((0, 0, 0, -2), d4)
    n5 = (0, 0, 0, 0, 0, 16)
    for spins in product((-1, 1), repeat=6):
        sums = {k: sum(__import__('math').prod(spins[j] for j in sub)
                       for sub in subsets(range(6), k)) for k in (1, 3, 5)}
        got = poly_add(poly_add(poly_scale(n1, sums[1]), poly_scale(n3, sums[3])),
                       poly_scale(n5, sums[5]))
        wanted_n, wanted_d = tanh_multiple(sum(spins))
        assert poly_mul(got, wanted_d) == poly_mul(wanted_n, den)

    t = F(1, 4)
    u = t * t
    d4_at = 1 + 6 * u + u * u
    t6_n, t6_d = tanh_multiple(6)
    value = lambda p: sum(a * t ** j for j, a in enumerate(p))
    t6 = value(t6_n) / value(t6_d)
    cubic_ratio = 24 * u * t6 / d4_at
    linear_lower = 1 - 4 * u - 74 * u ** 2 - 4 * u ** 3
    assert t6 == F(7448, 8177)
    assert cubic_ratio == F(2860032, 2886481) < 1
    assert linear_lower == F(471, 1024) > 0

    # Independently generated Appell polynomials give the stated inverse.
    local5 = tuple(range(5))
    inverse = Counter(appell(local5))
    for pair in subsets(local5, 2):
        for (spin, factors), coeff in appell(complement(local5, pair)).items():
            inverse[(spin, canonical(factors + (pair,)))] += coeff
    for r in local5:
        inverse[((r,), (complement(local5, (r,)),))] += 1
    assert clean(inverse) == Counter({(local5, ()): F(1)})

    # Mixed covariance pairing: each of the 12 cross pairings has coefficient 1.
    local4 = tuple(range(4))
    b, c = 4, 5
    duplicated = Counter()
    for size in (1, 3):
        for sub in subsets(local4, size):
            rest = complement(local4, sub)
            for x, y in ((b, c), (c, b)):
                for left in wick(tuple(sorted(sub + (x,)))):
                    for right in wick(tuple(sorted(rest + (y,)))):
                        duplicated[canonical(left + right)] += F(1, 4)
    cross_pairings = Counter()
    for r in local4:
        for s in local4:
            if r != s:
                key = canonical(((r, b), (s, c), complement(local4, (r, s))))
                cross_pairings[key] += 1
    assert duplicated == cross_pairings and len(duplicated) == 12

    # Six-cumulant identity, before merging the two external occurrences into X.
    full6 = tuple(range(6))
    rhs = add(symbol(full6), scale(multiply(symbol(local4), symbol((b, c))), -1),
              scale(cross_pairings, -1))
    for pair in subsets(local4, 2):
        rhs = add(rhs, multiply(symbol(pair),
                  fourth_defect_moments(tuple(sorted(complement(local4, pair) + (b, c))))))
    for r in local4:
        for x, y in ((b, c), (c, b)):
            rhs = add(rhs, multiply(symbol((r, x)),
                      fourth_defect_moments(tuple(sorted(complement(local4, (r,)) + (y,))))))
    assert rhs == cumulant_moments(full6)

    # The 5-by-3 cross expectation has precisely the even crossing partitions.
    external3 = (5, 6, 7)
    cross = Counter()
    block_types = Counter()
    for p in partitions(tuple(range(8))):
        if all(len(block) % 2 == 0 and any(x < 5 for x in block)
               and any(x >= 5 for x in block) for block in p):
            cross[canonical(p)] += 1
            block_types[tuple(sorted(map(len, p), reverse=True))] += 1
    actual = moments_to_cumulants(appell_cross_moments(local5, external3))
    assert actual == cross
    assert block_types == {(8,): 1, (6, 2): 15, (4, 4): 30, (4, 2, 2): 60}

    # Coalescing external occurrence labels corresponds to source contraction.
    contracted = Counter()
    for monomial, coeff in cross.items():
        key = canonical(tuple(tuple(5 if x >= 5 else x for x in block) for block in monomial))
        contracted[key] += coeff
    expected = symbol(local5 + (5, 5, 5))
    for r in local5:
        expected = add(expected, scale(multiply(symbol((r, 5)),
                       symbol(complement(local5, (r,)) + (5, 5))), 3))
    for triple in subsets(local5, 3):
        r, s = complement(local5, triple)
        expected = add(expected,
                       scale(multiply(symbol(triple + (5,)), symbol((r, s, 5, 5))), 3),
                       scale(multiply(multiply(symbol(triple + (5,)), symbol((r, 5))),
                                      symbol((s, 5))), 6))
    assert contracted == expected

    result = {
        "scope": "Exact new algebra/occurrence checks only; no audit of inherited Ising inequalities",
        "walsh_configurations_checked_symbolically": 64,
        "coefficient_endpoint_t": str(t),
        "tanh_6beta_at_endpoint": str(t6),
        "b1_numerator_lower": str(linear_lower),
        "b3_adverse_ratio_upper": str(cubic_ratio),
        "b3_relative_gap_lower": str(1 - cubic_ratio),
        "appell_five_inverse": "exact",
        "mixed_pairing_terms": len(duplicated),
        "mixed_pairing_occurrence_multiplicity": "four copies times 1/4",
        "mixed_sixth_cumulant_identity": "exact",
        "appell_5_by_3_cross_partitions": {"+".join(map(str, k)): v for k, v in sorted(block_types.items())},
        "appell_5_by_3_moment_and_cumulant_forms": "exact equality",
        "contracted_cross_partition_coefficients": [1, 3, 3, 6],
        "analytic_mixed_sixth_cumulant_bound_constant": 28,
        "analytic_quintic_paid_bound_constant": 420,
        "all_assertions_passed": True,
    }
    path = Path(__file__).with_suffix('.json')
    path.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    run()
