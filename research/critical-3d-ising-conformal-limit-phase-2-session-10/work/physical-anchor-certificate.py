"""Exact new finite physical anchors and short-walk counts.

No numerical critical temperature is substituted. The analytic critical
inclusion tanh(beta_c) in [101/500,1/4] and the correlation comparison theorems
are hypotheses recorded in the companion manuscript, not tested here.
Run with uv run --no-project python physical-anchor-certificate.py.
"""

from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction as F
from pathlib import Path


def nearest(x, y):
    return sum(abs(a - b) for a, b in zip(x, y)) == 1


CORE = tuple(itertools.product((0, 1), repeat=3))
CORE_INDEX = {x: i for i, x in enumerate(CORE)}
FACES = []
for axis in range(3):
    for outside in (-1, 2):
        points = []
        for pair in itertools.product((0, 1), repeat=2):
            x = list(pair)
            x.insert(axis, outside)
            points.append(tuple(x))
        FACES.append(tuple(points))
SUPPORT = CORE + tuple(x for face in FACES for x in face)
CORE_EDGES = tuple((i, j) for i in range(8) for j in range(i) if nearest(CORE[i], CORE[j]))
ALL_EDGES = tuple((x, y) for i, x in enumerate(SUPPORT) for y in SUPPORT[:i] if nearest(x, y))
DEGREES = {x: sum(x in e for e in ALL_EDGES) for x in SUPPORT}


def face_table(t: F, wired: bool):
    """Square face with four attachments; all faces have the same ordering."""
    a, b = t.numerator, t.denominator
    square = tuple(itertools.product((0, 1), repeat=2))
    edges = [(i, j) for i in range(4) for j in range(i) if sum(abs(x-y) for x,y in zip(square[i], square[j])) == 1]
    table = {}
    for core_signs in itertools.product((-1, 1), repeat=4):
        z = 0
        for eta in itertools.product((-1, 1), repeat=4):
            weight = 1
            for i, j in edges:
                weight *= b + a * eta[i] * eta[j]
            for i in range(4):
                weight *= b + a * eta[i] * core_signs[i]
                if wired:
                    weight *= (b + a * eta[i]) ** 3
            z += weight
        table[core_signs] = z
    return table


def moments(t: F, collar: bool, wired: bool = False):
    if wired and not collar:
        raise ValueError("This checker uses the wired 32-site graph only")
    a, b = t.numerator, t.denominator
    table = face_table(t, wired) if collar else None
    attachments = []
    for face in FACES:
        attachment = []
        for x in face:
            neighbors = [CORE_INDEX[y] for y in CORE if nearest(x, y)]
            assert len(neighbors) == 1
            attachment.append(neighbors[0])
        attachments.append(attachment)
    z = m1 = m2 = m4 = 0
    for sigma in itertools.product((-1, 1), repeat=8):
        weight = 1
        for i, j in CORE_EDGES:
            weight *= b + a * sigma[i] * sigma[j]
        if collar:
            for attachment in attachments:
                weight *= table[tuple(sigma[i] for i in attachment)]
        x = sum(sigma)
        z += weight
        m1 += weight * x
        m2 += weight * x**2
        m4 += weight * x**4
    mean, variance_raw, fourth = F(m1, z), F(m2, z), F(m4, z)
    deficit = 3 * variance_raw**2 - fourth
    return {"mean_plus_if_wired": mean, "second": variance_raw,
            "fourth": fourth, "symmetric_fourth_deficit": deficit,
            "binder_symmetric": deficit / variance_raw**2}


def short_walk_check():
    directions = tuple(tuple(sign if j == axis else 0 for j in range(3))
                       for axis in range(3) for sign in (-1, 1))
    counts = []
    for incoming in directions:
        allowed = excluded = 0
        for steps in itertools.product(directions, repeat=3):
            previous = incoming
            position = incoming
            valid = True
            for step in steps:
                if step == tuple(-x for x in previous):
                    valid = False
                    break
                position = tuple(x+y for x,y in zip(position, step))
                previous = step
            if not valid:
                continue
            if position == (0, 0, 0):
                excluded += 1
            else:
                allowed += 1
        assert (allowed, excluded) == (121, 4)
        counts.append({"incoming": incoming, "allowed": allowed, "excluded_square_returns": excluded})
    t_lower = F(101, 500)
    ratio = 121 * t_lower**3
    assert ratio < 1
    return {"three_step_successor_counts": counts, "t_lower": t_lower,
            "geometric_ratio": ratio, "strict_margin": 1-ratio}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="physical-anchor-certificate.json")
    args = parser.parse_args()
    assert len(CORE) == 8 and len(SUPPORT) == len(set(SUPPORT)) == 32
    assert len(CORE_EDGES) == 12 and len(ALL_EDGES) == 60
    assert all(DEGREES[x] == 6 for x in CORE)
    assert all(DEGREES[x] == 3 for x in SUPPORT if x not in CORE_INDEX)
    assert all(not nearest(x, y) for i, face in enumerate(FACES) for other in FACES[:i] for x in face for y in other)

    walk = short_walk_check()
    lo, hi = F(101, 500), F(1, 4)
    cube_free = moments(lo, False)
    collar_free = moments(lo, True)
    collar_wired = moments(hi, True, True)
    lower = collar_free["symmetric_fourth_deficit"]
    upper_variance = collar_wired["second"]
    assert 0 < cube_free["symmetric_fourth_deficit"] < lower
    assert 0 < cube_free["second"] < collar_free["second"] < upper_variance
    assert lower < collar_wired["symmetric_fourth_deficit"]
    binder_lower = lower / upper_variance**2
    floor_thousandths = F((binder_lower.numerator * 1000)//binder_lower.denominator, 1000)
    assert floor_thousandths > 0 and binder_lower > floor_thousandths
    assert binder_lower > F(1, 10)

    report = {
        "status": "PASS",
        "scope": "Exact finite cubic geometry, partition ratios, acceptance arithmetic, and short-walk counts only",
        "geometry": {"source_sites": 8, "collar_sites": 32, "internal_edges": 60,
                     "external_boundary_edges": 72, "each_source_site_has_all_six_neighbors": True,
                     "independent_conditional_faces": 6, "face_sites": 4},
        "critical_t_interval_used": [lo, hi],
        "critical_lower_walk_arithmetic": walk,
        "source": "X=sum_{x in {0,1}^3} sigma_x",
        "free_cube_at_lower_endpoint": cube_free,
        "free_collar_at_lower_endpoint": collar_free,
        "symmetric_wired_collar_at_upper_endpoint": collar_wired,
        "physical_variance_interval": [collar_free["second"], upper_variance],
        "physical_deficit_interval": [lower, collar_wired["symmetric_fourth_deficit"]],
        "physical_binder_lower": binder_lower,
        "rational_binder_floor": floor_thousandths,
        "rational_binder_margin": binder_lower - floor_thousandths,
        "binder_margin_above_one_tenth": binder_lower - F(1, 10),
        "decimal_display": {"variance_lower": float(collar_free["second"]),
                            "variance_upper": float(upper_variance),
                            "deficit_lower": float(lower), "binder_lower": float(binder_lower)},
        "analytic_inputs_not_checked": [
            "The high-temperature path argument converting the checked counts to the lower critical endpoint",
            "The inherited Watson-integral upper critical bound tanh(beta_c)<1/4",
            "Camia-Jiang-Newman alternating Ursell monotonicity",
            "GKS and free-to-wired comparison with the prescribed infinite state",
            "Any all-scale Binder propagation or conformal-limit assertion"],
    }
    Path(args.output).write_text(json.dumps(report, indent=2, default=str) + "\n")
    print(json.dumps({"status": report["status"], "geometry": report["geometry"],
                      "decimal_display": report["decimal_display"],
                      "rational_binder_floor": str(floor_thousandths),
                      "output": args.output}, indent=2))


if __name__ == "__main__":
    main()
