#!/usr/bin/env python3
"""Constructive finite pair-Ising exploration for cubic terminal observables.

The exploratory floating-point mode only locates candidates. Exact mode uses
rational tanh-couplings and Fraction arithmetic for a final sign witness.
No previous inherited theorem checker is run by this script.
"""

from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

try:
    import numpy as np
except ImportError:
    np = None  # Exact certification below uses only the standard library.


def spin_table(n):
    bits = np.arange(1 << n, dtype=np.uint64)
    return 1 - 2 * ((bits[:, None] >> np.arange(n, dtype=np.uint64)) & 1).astype(np.int8)


def fwht(values):
    result = np.array(values, dtype=float, copy=True)
    h = 1
    while h < len(result):
        blocks = result.reshape(-1, 2 * h)
        left, right = blocks[:, :h].copy(), blocks[:, h:].copy()
        blocks[:, :h] = left + right
        blocks[:, h:] = left - right
        h *= 2
    return result / result[0]


def moments(n, edges):
    spins = spin_table(n)
    weight = np.ones(1 << n)
    for i, j, t in edges:
        weight *= 1 + float(t) * spins[:, i] * spins[:, j]
    return fwht(weight)


def cubic_gram(m, n):
    triples = np.array(list(itertools.combinations(range(n), 3)), dtype=int)
    singles = 1 << triples
    masks = np.bitwise_xor.reduce(singles, axis=1)
    pair = np.stack([singles[:, 1] ^ singles[:, 2],
                     singles[:, 0] ^ singles[:, 2],
                     singles[:, 0] ^ singles[:, 1]], axis=1)
    r = m[pair]
    gram = m[masks[:, None] ^ masks[None, :]].copy()
    c = sum(r[:, p, None] * m[singles[:, p, None] ^ masks[None, :]] for p in range(3))
    gram -= c + c.T
    for p in range(3):
        for q in range(3):
            gram += r[:, p, None] * r[None, :, q] * m[singles[:, p, None] ^ singles[None, :, q]]
    return triples, gram


def exact_gram_entry(n, edges, first, second):
    spins = [[1 if not (state >> i) & 1 else -1 for i in range(n)] for state in range(1 << n)]
    weights = []
    for s in spins:
        w = Fraction(1)
        for i, j, t in edges:
            w *= 1 + Fraction(t) * s[i] * s[j]
        weights.append(w)
    z = sum(weights)
    @lru_cache(None)
    def expect(indices):
        total = Fraction(0)
        for s, w in zip(spins, weights):
            sign = 1
            for i in indices:
                sign *= s[i]
            total += w * sign
        return total / z
    def wick(s, triple):
        a, b, c = triple
        return s[a] * s[b] * s[c] - expect((b, c)) * s[a] - expect((a, c)) * s[b] - expect((a, b)) * s[c]
    value = sum(w * wick(s, first) * wick(s, second) for s, w in zip(spins, weights)) / z
    return value, expect


def pairings(items):
    """Pair partitions of occurrence positions, even when sites coincide."""
    if not items:
        yield ()
        return
    first = items[0]
    for second in items[1:]:
        for rest in pairings(tuple(x for x in items if x not in (first, second))):
            yield tuple(sorted(((first, second),) + rest))


def moment_basis():
    pairs = list(itertools.combinations(range(6), 2))
    matches = list(pairings(tuple(range(6))))
    terms = [(tuple(range(6)),)]
    terms += [(p, tuple(i for i in range(6) if i not in p)) for p in pairs]
    terms += matches
    return pairs, matches, terms


def em_coefficients(colors):
    """Integer vector for 16 E[product Y^{color_i}_{x_i}], exactly expanded."""
    _, _, terms = moment_basis()
    canonical = {tuple(sorted(t)): i for i, t in enumerate(terms)}
    hadamard = ((1, 1, 1, 1), (1, 1, -1, -1),
                (1, -1, 1, -1), (1, -1, -1, 1))
    coefficients = [0] * len(terms)
    for replicas in itertools.product(range(4), repeat=6):
        blocks = tuple(sorted(tuple(i for i, r in enumerate(replicas) if r == a)
                              for a in set(replicas)))
        if any(len(block) % 2 for block in blocks):
            continue
        sign = 1
        for color, replica in zip(colors, replicas):
            sign *= hadamard[color][replica]
        coefficients[canonical[blocks]] += sign
    assert all(c % 4 == 0 for c in coefficients)
    return [c // 4 for c in coefficients]


def evaluate_row(row, terms, locations, expect):
    result = Fraction(0)
    for coefficient, blocks in zip(row, terms):
        value = Fraction(coefficient)
        for block in blocks:
            value *= expect(tuple(locations[i] for i in block))
        result += value
    return result


def certify(output):
    """Generate the new exact rows and two exact finite-graph illustrations."""
    pairs, matches, terms = moment_basis()
    left, right = set(range(3)), set(range(3, 6))
    internal = lambda p: set(p) <= left or set(p) <= right
    all_cross = lambda matching: all(not internal(p) for p in matching)
    averaged = [3] + [-3 if internal(p) else 1 for p in pairs] + [2] * 15
    ursell = [1] + [-1] * 15 + [2] * 15
    paid = [1] + [-1 if internal(p) else 0 for p in pairs] + [1] * 15
    permanent = [0] * 16 + [int(all_cross(p)) for p in matches]
    wick_cross = [a - b for a, b in zip(paid, permanent)]
    rows = []
    for permutation in itertools.permutations(range(3)):
        colors = [0, 1, 2, 0, 0, 0]
        for color, target in enumerate(permutation):
            colors[3 + target] = color
        coefficients = em_coefficients(colors)
        matching = {tuple(sorted((r, 3 + permutation[r]))) for r in range(3)}
        expected = [1] + [3 if p in matching else -1 for p in pairs]
        for p in matches:
            count = sum(pair in matching for pair in p)
            expected.append({0: 2, 1: -2, 3: 6}[count])
        assert coefficients == expected
        rows.append({'permutation': list(permutation), 'colors': colors,
                     'coefficients': coefficients})
    assert [sum(r['coefficients'][j] for r in rows) for j in range(31)] == [2 * c for c in averaged]
    assert [e + u for e, u in zip(averaged, ursell)] == [4 * p for p in paid]

    examples = []
    # Two three-leaf stars joined by one ferromagnetic bridge.
    edges = [(i, 6, Fraction(1, 2)) for i in range(3)]
    edges += [(i, 7, Fraction(1, 2)) for i in range(3, 6)]
    edges += [(6, 7, Fraction(1, 3))]
    h, expect = exact_gram_entry(8, edges, (0, 1, 2), (3, 4, 5))
    p = evaluate_row(permanent, terms, tuple(range(6)), expect)
    u = evaluate_row(ursell, terms, tuple(range(6)), expect)
    e = evaluate_row(averaged, terms, tuple(range(6)), expect)
    assert h == Fraction(1, 48) and p == Fraction(1, 288)
    assert u == Fraction(1, 36) and (u + e) / 4 == h + p
    examples.append({'name': 'two_three_leaf_stars_with_bridge', 'n': 8,
                     'edges_tanh_J': [[i, j, str(t)] for i, j, t in edges],
                     'first': [0, 1, 2], 'second': [3, 4, 5],
                     'H': str(h), 'P': str(p), 'U6': str(u),
                     'averaged_EM': str(e), 'H_plus_P': str(h + p),
                     'individual_EM': [str(evaluate_row(r['coefficients'], terms,
                                                        tuple(range(6)), expect)) for r in rows]})

    # K_{2,6}: cycles on both sides of a two-terminal separator.
    edges = [(terminal, leaf, Fraction(1, 2)) for terminal in (0, 1) for leaf in range(2, 8)]
    first, second = (2, 3, 4), (5, 6, 7)
    h, expect = exact_gram_entry(8, edges, first, second)
    def defect(root, triple):
        a, b, c = triple
        return (expect((root, a)) * expect((b, c))
                + expect((root, b)) * expect((a, c))
                + expect((root, c)) * expect((a, b))
                - expect((root,) + tuple(triple)))
    g = expect((0, 1))
    da = [defect(i, first) for i in (0, 1)]
    db = [defect(i, second) for i in (0, 1)]
    la = [(da[0] - g * da[1]) / (1 - g * g),
          (da[1] - g * da[0]) / (1 - g * g)]
    lb = [(db[0] - g * db[1]) / (1 - g * g),
          (db[1] - g * db[0]) / (1 - g * g)]
    predicted = la[0] * lb[0] + la[1] * lb[1] + g * (la[0] * lb[1] + la[1] * lb[0])
    assert min(la + lb) >= 0 and h == predicted
    examples.append({'name': 'K_2_6_two_terminal_separator', 'n': 8,
                     'edges_tanh_J': [[i, j, str(t)] for i, j, t in edges],
                     'first': list(first), 'second': list(second),
                     'separator': [0, 1], 'g': str(g),
                     'D_first': [str(x) for x in da], 'D_second': [str(x) for x in db],
                     'lambda_first': [str(x) for x in la], 'lambda_second': [str(x) for x in lb],
                     'H': str(h), 'separator_formula': str(predicted),
                     'difference': str(h - predicted)})
    report = {'scope': 'Exact algebra for the new six-occurrence rows; exact finite pair-Ising illustrations. No universal cubic-sign test is certified.',
              'occurrence_convention': 'Positions 0,1,2 and 3,4,5; physical sites may repeat. Reduce parity only inside each moment block after substitution.',
              'basis_blocks': [[list(block) for block in term] for term in terms],
              'individual_EM_rows': rows, 'averaged_EM_row': averaged,
              'sixth_Ursell_row': ursell, 'wick_cross_row': wick_cross,
              'cross_permanent_row': permanent, 'paid_sign_row': paid,
              'identity': 'sum(individual_EM_rows)=2*averaged_EM_row; averaged_EM_row+sixth_Ursell_row=4*paid_sign_row',
              'identity_exact': True, 'finite_graph_examples': examples}
    output.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({'output': str(output), 'exact_identity': True,
                      'bridge_H': examples[0]['H'], 'bridge_P': examples[0]['P'],
                      'cyclic_separator_difference': examples[1]['difference']}, indent=2))


def explore(seed=1003, count=1000, n=8):
    rng = np.random.default_rng(seed)
    pairs = list(itertools.combinations(range(n), 2))
    best = None
    for step in range(count):
        # Rational candidate couplings span weak, medium, and saturated edges.
        den = 100
        ts = rng.choice([0, 1, 5, 10, 20, 40, 60, 80, 95, 99], size=len(pairs))
        edges = [(i, j, int(t) / den) for (i, j), t in zip(pairs, ts) if t]
        m = moments(n, edges)
        triples, gram = cubic_gram(m, n)
        np.fill_diagonal(gram, np.inf)
        index = np.unravel_index(np.argmin(gram), gram.shape)
        value = float(gram[index])
        if best is None or value < best['value']:
            best = {'n': n, 'step': step, 'value': value,
                    'first': triples[index[0]].tolist(), 'second': triples[index[1]].tolist(),
                    'edges': [[i, j, str(Fraction(int(t), den))] for (i, j), t in zip(pairs, ts) if t]}
        if value < -1e-9:
            print(json.dumps(best, indent=2), flush=True)
            return best
    print(json.dumps(best, indent=2), flush=True)
    return best


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--n', type=int, default=8)
    parser.add_argument('--count', type=int, default=1000)
    parser.add_argument('--seed', type=int, default=1003)
    parser.add_argument('--exact', type=Path)
    parser.add_argument('--certify', type=Path)
    parser.add_argument('--explore', action='store_true')
    args = parser.parse_args()
    if args.certify:
        certify(args.certify)
    elif args.exact:
        data = json.loads(args.exact.read_text())
        edges = [(i, j, Fraction(t)) for i, j, t in data['edges']]
        value, _ = exact_gram_entry(data['n'], edges, data['first'], data['second'])
        print(json.dumps({'value': str(value), 'decimal': float(value)}, indent=2))
    elif args.explore:
        explore(args.seed, args.count, args.n)
    else:
        parser.error('Choose --certify OUTPUT.json, --exact INPUT.json, or --explore.')
