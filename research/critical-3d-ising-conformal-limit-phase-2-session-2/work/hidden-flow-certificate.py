"""Exact finite-memory certificate for a second critical-Ising elimination.

The retained residues are the four parity-tetrahedron sites in {1,2}^3.
The hidden graph is their complement in Z^3.  Every self-avoiding walk
is majorized by the memory-five automaton built here.  All decisions use
integers or fractions; no numerical critical temperature or eigensolver
is an input.  See balaban-hidden-flow.md for the mathematical argument.
"""

from fractions import Fraction
from itertools import product
import json


DIRECTION = (
    (1, 0, 0),
    (-1, 0, 0),
    (0, 1, 0),
    (0, -1, 0),
    (0, 0, 1),
    (0, 0, -1),
)
RETAINED = frozenset(((1, 1, 1), (1, 2, 2), (2, 1, 2), (2, 2, 1)))
PERIOD = 3
MEMORY = 5
DEGREE = 40


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def residue(x):
    return tuple(a % PERIOD for a in x)


def hidden(x):
    return residue(x) not in RETAINED


def state_set():
    """List all allowed five-step histories modulo period-three shifts.

    Actual integer positions, not their residues, are used to exclude a
    repeated vertex.  Thus a winding path around the period cell is not
    mistaken for a closed lattice path.
    """
    states = set()
    for root in product(range(PERIOD), repeat=3):
        if not hidden(root):
            continue
        stack = [(root, (), (root,))]
        for _ in range(MEMORY):
            next_stack = []
            for tip, history, visited in stack:
                for code, step in enumerate(DIRECTION):
                    target = add(tip, step)
                    if hidden(target) and target not in visited:
                        next_stack.append(
                            (target, history + (code,), visited + (target,))
                        )
            stack = next_stack
        for tip, history, _ in stack:
            states.add((residue(tip), history))
    return tuple(sorted(states))


def transition(state):
    """Append a step avoiding the six currently remembered vertices."""
    tip, history = state
    back = (0, 0, 0)
    remembered = {back}
    for code in reversed(history):
        back = add(back, tuple(-a for a in DIRECTION[code]))
        remembered.add(back)
    assert len(remembered) == MEMORY + 1
    for code, step in enumerate(DIRECTION):
        target = residue(add(tip, step))
        if hidden(target) and step not in remembered:
            yield target, history[1:] + (code,)


def apply(rows, vector):
    return [sum(vector[j] for j in row) for row in rows]


def certificate():
    states = state_set()
    index = {state: i for i, state in enumerate(states)}
    rows = []
    for state in states:
        children = tuple(transition(state))
        assert all(child in index for child in children)
        rows.append(tuple(index[child] for child in children))

    assert len(states) == 32010
    assert sum(map(len, rows)) == 125946

    # v_N = sum_{k=0}^N 4^(N-k) B^k 1, computed with positive integers.
    # A numerical exploration selected N=40, but its result is not used:
    # the inequalities below are checked directly for all states.
    vector = [1] * len(states)
    power = 1
    for _ in range(DEGREE):
        power *= 4
        vector = [power + entry for entry in apply(rows, vector)]
    image = apply(rows, vector)
    margin = min(399 * value - 100 * out for value, out in zip(vector, image))
    assert margin > 0
    assert max(vector) <= 47 * min(vector)

    # For n>=5, N_n <= (6*5^4)*47*(399/100)^(n-5).
    # Weight every step by tanh(beta_c)<=1/4, an accepted prior bound.
    rho = Fraction(399, 400)
    prefix = Fraction(1) + sum(
        (Fraction(6 * 5 ** (n - 1), 4**n) for n in range(1, MEMORY)),
        Fraction(0),
    )
    long_tail = Fraction(6 * 5 ** (MEMORY - 1), 4**MEMORY) * 47 / (1 - rho)
    row_bound = prefix + long_tail
    chi = 70000
    assert row_bound < chi
    assert long_tail * rho ** (-MEMORY) < chi
    for r in range(1, MEMORY):
        assert row_bound < chi * rho**r

    return {
        "period": PERIOD,
        "retained_residue": sorted(RETAINED),
        "hidden_residue_count": PERIOD**3 - len(RETAINED),
        "memory": MEMORY,
        "state_count": len(states),
        "transition_count": sum(map(len, rows)),
        "weight_polynomial_degree": DEGREE,
        "strict_integer_margin": margin,
        "weight_ratio_bound": 47,
        "transition_growth_bound": "399/100",
        "rho": str(rho),
        "chi": chi,
        "row_sum_upper_bound": str(row_bound),
        "large_radius_tail_prefactor": str(long_tail * rho ** (-MEMORY)),
        "exact_integer_and_rational_check": "passed",
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
