"""One exact, new finite witness for the cyclic-interface exploration.

Compare two disjoint length-32 Ising chains with the two-row ladder
obtained by adding all 32 rungs. Every retained edge has tanh(J)=1/5.
The source is the sum of all 64 spins. A four-state transfer recursion
computes the first four raw moments with integer arithmetic; all
reported comparisons use Fraction. No old checkers are imported.

Run with UV_CACHE_DIR=/tmp/session10-uv-cache uv run --offline python
cyclic-interface-response.py. The JSON is written next to this file.
"""

from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
import json


def ladder_moments(length: int, rung: bool):
    states = tuple(product((-1, 1), repeat=2))
    # Common powers of 5 in each graph's Boltzmann weights cancel.
    def vertical(s):
        return 5 + s[0] * s[1] if rung else 1

    data = {
        s: [vertical(s) * sum(s) ** k for k in range(5)]
        for s in states
    }
    for _ in range(1, length):
        new = {s: [0] * 5 for s in states}
        for old in states:
            for s in states:
                weight = (5 + old[0] * s[0]) * (5 + old[1] * s[1]) * vertical(s)
                added = sum(s)
                for k in range(5):
                    new[s][k] += weight * sum(
                        comb(k, j) * data[old][j] * added ** (k-j)
                        for j in range(k + 1)
                    )
        data = new
    totals = [sum(data[s][k] for s in states) for k in range(5)]
    return [Fraction(value, totals[0]) for value in totals]


def exact(value):
    return {
        "numerator": value.numerator,
        "denominator": value.denominator,
        "decimal_display_only": float(value),
    }


def main():
    length = 32
    base = ladder_moments(length, False)
    joined = ladder_moments(length, True)
    assert base[1] == base[3] == joined[1] == joined[3] == 0
    v0, v1 = base[2], joined[2]
    d0, d1 = 3 * v0**2 - base[4], 3 * v1**2 - joined[4]
    gain_v, gain_d = v1 - v0, d1 - d0
    count_free_gap = gain_d - 3 * gain_v**2
    assert gain_v > 0 and gain_d > 0 and count_free_gap < 0
    # The source is then divided by sqrt(v1), without changing either law.
    report = {
        "purpose": "A connected cyclic ferromagnetic counterexample to a count-independent many-bond inequality D_join-D_cut >= 3*(V_join-V_cut)^2.",
        "graph": {
            "description": "2 by 32 nearest-neighbor ladder, free boundaries",
            "vertices": 2 * length,
            "internal_edges_before_join": 2 * (length-1),
            "added_interface_edges": length,
            "independent_cycles_after_join": length-1,
            "tanh_J_every_edge": "1/5",
        },
        "source": "All raw weights equal 1; normalized weights all equal 1/sqrt(V_join).",
        "method": "Exact integer four-state transfer recursion, followed by rational arithmetic.",
        "raw": {
            "V_cut": exact(v0), "V_join": exact(v1),
            "D_cut": exact(d0), "D_join": exact(d1),
            "variance_gain": exact(gain_v), "deficit_gain": exact(gain_d),
            "deficit_gain_minus_3_variance_gain_squared": exact(count_free_gap),
        },
        "normalized_to_join_variance_one": {
            "V_cut": exact(v0 / v1),
            "D_cut": exact(d0 / v1**2), "D_join": exact(d1 / v1**2),
            "variance_gain": exact(gain_v / v1),
            "deficit_gain": exact(gain_d / v1**2),
            "3_variance_gain_squared": exact(3 * gain_v**2 / v1**2),
            "gap": exact(count_free_gap / v1**2),
        },
        "scope": "Finite homogeneous pair-ferromagnetic Ising witness. It is not the infinite critical cubic lattice, and tanh(J)=1/5 is not asserted to equal tanh(beta_c).",
        "result": "exact strict violation certified",
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({
        "result": report["result"],
        "normalized": {k: item["decimal_display_only"] for k, item in report["normalized_to_join_variance_one"].items()},
        "report": str(destination),
    }, indent=2))


if __name__ == "__main__":
    main()
