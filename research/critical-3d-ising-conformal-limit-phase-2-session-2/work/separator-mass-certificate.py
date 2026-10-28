"""Exact arithmetic certificate for balaban-separator-mass.md.

Run with UV_CACHE_DIR=/tmp/ising-phase2-uv uv run --offline python <this file>.
The proof of the geometric reduction and the Ising inequalities is in the note.
No estimated critical temperature or floating-point eigenvalue is used here.
"""

from fractions import Fraction
import json


def main():
    edge_type = ((1, 1), (1, 2), (2, 1), (2, 2), (2, 3), (3, 2))
    weight = (461, 661, 411, 611, 739, 579)
    value = dict(zip(edge_type, weight))
    transition = (
        (1, 2, 0, 0, 0, 0),
        (0, 0, 3, 1, 1, 0),
        (2, 1, 0, 0, 0, 0),
        (0, 0, 4, 0, 1, 0),
        (0, 0, 0, 0, 0, 5),
        (0, 0, 4, 1, 0, 0),
    )
    product = tuple(sum(a * b for a, b in zip(row, weight)) for row in transition)
    assert product == tuple(4 * v - 61 for v in weight)
    growth = max(Fraction(t, v) for t, v in zip(product, weight))
    assert growth == Fraction(2895, 739) < 4
    assert value[1, 2] >= value[1, 1]
    assert value[2, 3] >= value[2, 2]

    # At a vertex with b plane coordinates, j remaining coordinates can
    # have a nearest neighbour on a plane. Spacing >= 3 gives j <= 3-b.
    # The previous edge removes exactly one reverse continuation.
    local_case_count = 0
    initial_weight = 0
    for b in (1, 2, 3):
        for j in range(4 - b):
            counts = {}
            if b >= 2:
                counts[b - 1] = 2 * b
            if b <= 2:
                counts[b] = 2 * (3 - b) - j
                counts[b + 1] = j
            initial = sum(n * value[b, c] for c, n in counts.items())
            initial_weight = max(initial_weight, initial)
            for a, count in counts.items():
                if count == 0:
                    continue
                continuation = initial - value[b, a]
                assert Fraction(continuation, value[a, b]) <= growth
                local_case_count += 1
    assert initial_weight == 3474
    minimum_weight = min(weight)
    rho = growth / 4
    prefactor = Fraction(initial_weight, minimum_weight)
    tail = prefactor / growth / (1 - rho)
    susceptibility = 1 + prefactor / 4 / (1 - rho)
    assert rho == Fraction(2895, 2956) < 1
    assert tail == Fraction(4368968, 41785) < 105
    assert susceptibility == Fraction(864119, 8357) < 104
    print(json.dumps({
        "edge_type": edge_type,
        "weight": weight,
        "transition_times_weight": product,
        "local_case_count": local_case_count,
        "maximum_initial_weight": initial_weight,
        "minimum_weight": minimum_weight,
        "growth": str(growth),
        "rho": str(rho),
        "covariance_tail_prefactor_upper": str(tail),
        "susceptibility_upper": str(susceptibility),
        "status": "all exact rational inequalities passed",
    }, indent=2))


if __name__ == "__main__":
    main()
