#!/usr/bin/env python3
"""New exact constants and geometry for the local-residual capture theorem.

This checks finite rational arithmetic and the local cubic geometry only.
The Gibbs, conditional-variance, and susceptibility arguments are derived
in local-residual-capture.md. No earlier checker or partition sum is run.
"""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction as F
from pathlib import Path


def tanh_multiple(t, n):
    x, y = (1+t)**n, (1-t)**n
    return (x-y)/(x+y)


def exact(x):
    return {"fraction": str(x), "decimal_display": float(x)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    lo, hi = F(1, 5), F(1, 4)
    p = 1/(1+((1+hi)/(1-hi))**6)
    assert p == F(729, 16354)
    conditional_variance = 4*p*(1-p)
    assert conditional_variance == 1-tanh_multiple(hi, 6)**2
    delta = 1-3*(tanh_multiple(hi, 6)-tanh_multiple(lo, 4))
    assert tanh_multiple(hi, 6) == F(7448, 8177)
    assert tanh_multiple(lo, 4) == F(65, 97)
    assert delta == F(220316, 793169) > F(1, 4)

    neighbors = [tuple(sign if axis == j else 0 for j in range(3))
                 for axis in range(3) for sign in (-1, 1)]
    second = {tuple(a+b for a, b in zip(x, y))
              for x in neighbors for y in neighbors}
    second.remove((0, 0, 0))
    assert len(second) == 18
    assert all(sum(abs(v) for v in x) == 2 for x in second)
    # Distinct 3Z^3 centers cannot occur in the same nearest-neighbor
    # star, and their conditional spins have no physical mutual edge.
    offsets = [tuple(3*x for x in z)
               for z in itertools.product((-1, 0, 1), repeat=3)
               if z != (0, 0, 0)]
    assert min(sum(abs(v) for v in z) for z in offsets) == 3
    assert not any(z in second for z in offsets)

    mass = conditional_variance*F(1, 4)**2*p**18/F(27)
    assert mass == p**19*(1-p)/108 > 0
    report = {
        "status": "PASS",
        "scope": "New rational finite-energy constants and cubic local geometry; no all-scale capture or independent proof review.",
        "transmission_interval_checked_analytically": [str(lo), str(hi)],
        "actual_critical_enclosure_is_subset": "[101/500,1/4]",
        "single_spin_probability_floor": exact(p),
        "single_spin_conditional_variance_floor": exact(conditional_variance),
        "sum_residual_flip_coefficient_lower": exact(delta),
        "flip_coefficient_margin_above_one_quarter": exact(delta-F(1, 4)),
        "distance_two_sites": sorted(second),
        "number_of_prescribed_plus_sites": 18,
        "selected_sublattice_density": "1/27",
        "residual_gram_mass_lower": exact(mass),
        "formula": "a-6b >= p^19(1-p)/108; p=729/16354",
        "whole_interval_reason": "tanh(6 beta)<=tanh(6 atanh(1/4)); tanh(4 beta)>=tanh(4 atanh(1/5)); finite-energy p uses the upper endpoint.",
    }
    args.output.write_text(json.dumps(report, indent=2)+"\n")
    print("PASS: 18-site local pattern, density 1/27, flip coefficient >1/4.")
    print(f"Exact residual mass lower: {mass} (decimal {float(mass):.12g})")


if __name__ == "__main__":
    main()
