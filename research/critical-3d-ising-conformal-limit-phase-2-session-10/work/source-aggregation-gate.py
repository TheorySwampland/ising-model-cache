"""Exact anchors for the first genuine aggregation of two eight-spin cubes.

The source is the 4 x 2 x 2 rectangle.  Its full one-neighbor collar has
56 sites.  Integrating six independent exterior faces leaves 2^16 core
records.  This is a new calculation; it does not run the earlier eight-
spin anchor checker.  Standard-library integer/Fraction arithmetic only.

Run with:
  UV_CACHE_DIR=/tmp/session10-uv-cache uv run --no-project python \
      source-aggregation-gate.py --output source-aggregation-gate.json
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import itertools
import json
from pathlib import Path


BASELINE = "d544628bd040d602f735c20fbd9ace3ccf9d4d3a"
DIMS = (4, 2, 2)
CORE = tuple(itertools.product(*(range(n) for n in DIMS)))
INDEX = {x: i for i, x in enumerate(CORE)}


def nearest(x, y):
    return sum(abs(a-b) for a, b in zip(x, y)) == 1


FACES = []
for axis in range(3):
    others = [j for j in range(3) if j != axis]
    for outside in (-1, DIMS[axis]):
        face = []
        for values in itertools.product(*(range(DIMS[j]) for j in others)):
            point = [0, 0, 0]
            point[axis] = outside
            for j, value in zip(others, values):
                point[j] = value
            face.append(tuple(point))
        FACES.append(tuple(face))
SUPPORT = CORE + tuple(x for face in FACES for x in face)
CORE_EDGES = tuple((i, j) for i in range(len(CORE)) for j in range(i)
                   if nearest(CORE[i], CORE[j]))
ALL_EDGES = tuple((x, y) for i, x in enumerate(SUPPORT) for y in SUPPORT[:i]
                  if nearest(x, y))
DEGREES = {x: sum(x in e for e in ALL_EDGES) for x in SUPPORT}


def cuts(mask, edges):
    return sum(((mask >> i) ^ (mask >> j)) & 1 for i, j in edges)


def face_data(face):
    edges = tuple((i, j) for i in range(len(face)) for j in range(i)
                  if nearest(face[i], face[j]))
    missing = tuple(6-DEGREES[x] for x in face)
    attached = []
    for x in face:
        adjacent = [INDEX[y] for y in CORE if nearest(x, y)]
        assert len(adjacent) == 1
        attached.append(adjacent[0])
    return edges, missing, tuple(attached)


def face_table(t, wired, n, edges, missing):
    plus, minus = t.denominator+t.numerator, t.denominator-t.numerator
    edge_count = len(edges)
    boundary_count = sum(missing) if wired else 0
    maximum = edge_count+boundary_count+n
    pp = [plus**k for k in range(maximum+1)]
    mm = [minus**k for k in range(maximum+1)]
    raw = []
    for eta in range(1 << n):
        negative = cuts(eta, edges)
        if wired:
            negative += sum(missing[i] for i in range(n) if (eta >> i) & 1)
        raw.append(pp[edge_count+boundary_count-negative] * mm[negative])
    table = []
    attachment_weight = [pp[n-k]*mm[k] for k in range(n+1)]
    for record in range(1 << n):
        table.append(sum(raw[eta] * attachment_weight[(record ^ eta).bit_count()]
                         for eta in range(1 << n)))
    return table


def mixed_anchors(t, wired):
    tables = {}
    faces = []
    for face in FACES:
        edges, missing, attached = face_data(face)
        key = (len(face), edges, missing)
        if key not in tables:
            tables[key] = face_table(t, wired, len(face), edges, missing)
        faces.append((attached, tables[key]))
    plus, minus = t.denominator+t.numerator, t.denominator-t.numerator
    edge_count = len(CORE_EDGES)
    core_weights = [plus**(edge_count-k)*minus**k for k in range(edge_count+1)]
    sums = dict.fromkeys(("z", "x2", "y2", "xy", "x4", "y4", "x3y", "xy3", "x2y2", "s2", "s4"), 0)
    for record in range(1 << len(CORE)):
        weight = core_weights[cuts(record, CORE_EDGES)]
        for attached, table in faces:
            face_record = sum(((record >> i) & 1) << j for j, i in enumerate(attached))
            weight *= table[face_record]
        x = 8-2*(record & 255).bit_count()
        y = 8-2*(record >> 8).bit_count()
        values = {"z": 1, "x2": x*x, "y2": y*y, "xy": x*y,
                  "x4": x**4, "y4": y**4, "x3y": x**3*y, "xy3": x*y**3,
                  "x2y2": x*x*y*y, "s2": (x+y)**2, "s4": (x+y)**4}
        for key, value in values.items():
            sums[key] += weight*value
    assert sums["x2"] == sums["y2"] and sums["x4"] == sums["y4"]
    assert sums["x3y"] == sums["xy3"]
    z = sums["z"]
    v, c, m4, m31, m22 = (F(sums[k], z) for k in ("x2", "xy", "x4", "x3y", "x2y2"))
    d, e, f = 3*v*v-m4, 3*v*c-m31, v*v+2*c*c-m22
    total_v, total_m4 = F(sums["s2"], z), F(sums["s4"], z)
    total_d = 3*total_v*total_v-total_m4
    assert total_v == 2*(v+c)
    assert total_m4 == 2*m4+8*m31+6*m22
    assert total_d == 2*d+8*e+6*f
    return {"v": v, "c": c, "m4": m4, "m31": m31, "m22": m22,
            "d": d, "e": e, "f": f, "parent_variance": total_v,
            "parent_deficit": total_d, "parent_binder_of_reference": total_d/total_v**2,
            "conditional_face_table_sizes": sorted(len(x) for x in tables.values())}


def gate_report(lo, hi, threshold):
    b = threshold
    v, c = hi["v"], hi["c"]
    d, e, f = lo["d"], lo["e"], lo["f"]
    connected = 8*e+6*f
    required = b*(2*v*v+8*v*c+4*c*c)
    h_lower = connected-required
    child_slack_lower = d-b*v*v
    direct_lower = 2*child_slack_lower+h_lower
    # PA-only interval evaluation of A_parent-lambda*A_child is affine in
    # lambda on [0,2], so an endpoint is an exact optimizer for these inputs.
    optimized_lower = max(direct_lower, h_lower)
    selected_lambda = 0 if direct_lower >= h_lower else 2
    # Existing pin regression D>=2*V^3/N^2 and the new D_lower imply
    # B>=b for every V>0 iff D_lower >= b^3*N^4/4 in this scalar envelope.
    n = len(CORE)
    crossover_margin = lo["parent_deficit"]-b**3*F(n**4, 4)
    return {"threshold": b, "connected_gain_lower": connected,
            "required_gain_at_covariance_upper": required,
            "H_b_lower": h_lower, "child_slack_lower": child_slack_lower,
            "direct_parent_slack_lower": direct_lower,
            "best_PA_interval_slack_multiplier_in_0_2": selected_lambda,
            "best_PA_interval_lower": optimized_lower,
            "PA_interval_gate_accepted": optimized_lower >= 0,
            "defect_plus_pin_regression_variance_split": b*F(n*n, 2),
            "defect_plus_pin_regression_required_deficit": b**3*F(n**4, 4),
            "defect_plus_pin_regression_margin": crossover_margin,
            "defect_plus_pin_regression_gate_accepted": crossover_margin >= 0,
            "decimal_display": {"connected_gain_lower": float(connected),
                                "required_gain_at_covariance_upper": float(required),
                                "H_b_lower": float(h_lower),
                                "direct_parent_slack_lower": float(direct_lower),
                                "defect_plus_pin_regression_margin": float(crossover_margin)}}


def variance_elimination_dual(n, deficit_anchor, threshold, tiles=1):
    """Check the new weighted-square polynomial dual, not old partition sums."""
    b, d, w = threshold, tiles*deficit_anchor, F(n)
    star = b*w*w/2
    delta = d-b**3*w**4/4
    square = [star**3/2, F(0), -3*star/2, F(1)]
    # The D coefficient is 1/3+2/3=1.  Compare the remaining powers of V
    # in (D-d)/3 + 2(D-2V^3/W^2)/3 + delta/3
    #      + 4(V-star)^2(V+star/2)/(3W^2) with D-bV^2.
    right = [(-d+delta)/3, F(0), F(0), -F(4, 3)/(w*w)]
    for degree, coefficient in enumerate(square):
        right[degree] += F(4, 3)*coefficient/(w*w)
    assert right == [F(0), F(0), -b, F(0)]
    assert delta > 0
    return {"source_sites": n, "translated_anchor_tiles": tiles,
            "physical_deficit_anchor": d, "binder_threshold": b,
            "variance_split": star, "required_deficit": b**3*w**4/4,
            "strict_margin": delta, "lifted_threshold_slack_lower": delta/3,
            "weighted_square_coefficients_in_increasing_V_degree": square,
            "dual_weights_anchor_regression_square": [F(1, 3), F(2, 3), F(4, 3)/(w*w)],
            "polynomial_identity": "PASS", "decimal_margin": float(delta)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    parser.add_argument("--base-anchor", type=Path,
                        default=Path(__file__).with_name("physical-anchor-certificate.json"),
                        help="Read inherited exact anchor data; never rerun its checker.")
    args = parser.parse_args()
    assert len(CORE) == 16 and len(SUPPORT) == len(set(SUPPORT)) == 56
    assert len(CORE_EDGES) == 28 and len(ALL_EDGES) == 116
    assert all(DEGREES[x] == 6 for x in CORE)
    assert sum(6-DEGREES[x] for x in SUPPORT) == 104
    assert all(not nearest(x, y) for i, face in enumerate(FACES)
               for other in FACES[:i] for x in face for y in other)
    assert all(CORE[i][0] < 2 for i in range(8))
    assert all(CORE[i][0] >= 2 for i in range(8, 16))
    lower, upper = F(101, 500), F(1, 4)
    lo, hi = mixed_anchors(lower, False), mixed_anchors(upper, True)
    assert all(0 < lo[k] <= hi[k] for k in ("v", "c", "d", "e", "f"))
    assert lo["c"] <= lo["v"] and hi["c"] <= hi["v"]
    physical_binder_lower = lo["parent_deficit"]/hi["parent_variance"]**2
    gates = [gate_report(lo, hi, b) for b in (F(1, 10), F(2, 5), F(1, 2))]
    inherited = json.loads(args.base_anchor.read_text())
    d8 = F(inherited["physical_deficit_interval"][0])
    eliminations = [variance_elimination_dual(8, d8, F(307, 500)),
                    variance_elimination_dual(16, lo["parent_deficit"], F(2, 5)),
                    variance_elimination_dual(32, lo["parent_deficit"], F(1, 5), 2),
                    variance_elimination_dual(64, lo["parent_deficit"], F(1, 10), 4)]
    report = {"status": "PASS", "baseline": BASELINE,
              "meaning_of_PASS": "New geometry, exact partition sums, source identities, and stated acceptance arithmetic; a negative gate bound is inconclusive for the physical gate.",
              "geometry": {"source_dimensions": DIMS, "source_sites": len(CORE),
                           "full_collar_sites": len(SUPPORT), "internal_edges": len(ALL_EDGES),
                           "external_ghost_edges": 104, "all_source_neighbors_present": True,
                           "conditional_face_sizes": sorted(map(len, FACES)),
                           "core_records_per_endpoint": 1 << len(CORE)},
              "critical_t_interval": [lower, upper],
              "free_lower_endpoint": lo, "symmetric_wired_upper_endpoint": hi,
              "direct_physical_binder_lower": physical_binder_lower,
              "gates": gates,
              "variance_elimination_and_tiling_duals": eliminations,
              "analytic_inputs": ["GKS and mixed alternating-Ursell monotonicity in PA",
                                  "PA free-to-symmetrized-wired physical comparison",
                                  "Previously established critical parameter interval",
                                  "Adopted pinned-GHS regression D>=2*V^3/N^2"],
              "not_computed": ["Exact infinite-volume moments", "Additional partition sums beyond the 16-spin source",
                               "Uniform growing-source induction", "An all-scale variance-capture rate"],
              "decimal_display": {"free": {k: float(lo[k]) for k in ("v", "c", "d", "e", "f", "parent_variance", "parent_deficit")},
                                  "wired": {k: float(hi[k]) for k in ("v", "c", "parent_variance")},
                                  "direct_physical_binder_lower": float(physical_binder_lower)}}
    args.output.write_text(json.dumps(report, indent=2, default=str)+"\n")
    print(json.dumps({"status": report["status"], "geometry": report["geometry"],
                      "decimal_display": report["decimal_display"],
                      "gate_acceptance": [{"threshold": str(g["threshold"]),
                                           "PA_interval_gate_accepted": g["PA_interval_gate_accepted"],
                                           "defect_plus_pin_regression_gate_accepted": g["defect_plus_pin_regression_gate_accepted"],
                                           "decimal_display": g["decimal_display"]} for g in gates],
                      "output": str(args.output)}, indent=2))


if __name__ == "__main__":
    main()
