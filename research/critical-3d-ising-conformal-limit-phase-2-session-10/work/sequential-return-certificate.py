#!/usr/bin/env python3
"""New sequential-return geometry and rational response certificate.

Uses the exact pair response already derived in CP20--CP21 and CR6.
No previous spin enumeration, transfer matrix, or checker is rerun.
All acceptance is integer/rational; decimal displays are diagnostics.
"""

from collections import Counter, deque
from fractions import Fraction as F
from pathlib import Path
import json


BASELINE = "72fac8dfd3ce22046613bbb7708529c565556f4f"
LOWER = F(2043, 10000)
UPPER = F(1, 4)
COPIES = 256


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {key: encode(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(item) for item in value]
    return value


def edge(a, b):
    return tuple(sorted((a, b)))


def geometry(m):
    ny = 3 * m - 2
    vertices = {(x, y, z) for x in range(2) for y in range(ny) for z in range(2)}
    edges = set()
    for point in vertices:
        for axis in range(3):
            neighbor = tuple(v + (k == axis) for k, v in enumerate(point))
            if neighbor in vertices:
                edges.add(edge(point, neighbor))
    retained = {(x, 3 * j, 0) for x in range(2) for j in range(m)}
    component = vertices - retained
    d_edges = {e for e in edges if set(e) <= retained}
    c_edges = {e for e in edges if set(e) <= component}
    cut = edges - d_edges - c_edges
    adjacency = {v: [] for v in component}
    for a, b in c_edges:
        adjacency[a].append(b)
        adjacency[b].append(a)
    seen = {next(iter(component))}
    queue = deque(seen)
    while queue:
        for neighbor in adjacency[queue.popleft()]:
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)
    assert seen == component
    paths = [((0, 3*j, 0), (0, 3*j, 1), (1, 3*j, 1), (1, 3*j, 0)) for j in range(m)]
    used = Counter()
    interiors = set()
    for path in paths:
        assert path[0] in retained and path[-1] in retained
        assert set(path[1:-1]) <= component
        assert not interiors.intersection(path[1:-1])
        interiors.update(path[1:-1])
        assert edge(path[0], path[-1]) in d_edges
        for a, b in zip(path, path[1:]):
            e = edge(a, b)
            assert e in edges and e not in d_edges
            used[e] += 1
    assert max(used.values()) == 1
    degrees = Counter()
    for a, b in d_edges:
        degrees[a] += 1
        degrees[b] += 1
    assert len(d_edges) == m and set(degrees.values()) == {1}
    assert len(vertices) == 12*m - 8
    assert len(edges) == 24*m - 20
    assert len(retained) == 2*m and len(component) == 10*m - 8
    assert len(used) == 3*m
    return {
        "shape": [2, ny, 2],
        "original_vertices": len(vertices),
        "original_edges": len(edges),
        "retained_vertices": len(retained),
        "retained_dimer_edges": len(d_edges),
        "component_vertices": len(component),
        "component_edges": len(c_edges),
        "cut_edges": len(cut),
        "component_connected": True,
        "selected_corridors": len(paths),
        "corridor_length": 3,
        "selected_physical_edges": len(used),
        "maximum_edge_budget_use": max(used.values()),
        "lower_graph_nontrivial_components": m,
        "lower_graph_type": "m independent original four-spin squares, plus isolated source-free spins",
    }


def pair_defect(g):
    return 4 + 16*g + 12*g*g


def pair_response(g):
    return (16 + 24*g)*(1-g*g)


def sequence(t, intervals):
    """Exact current-law binary updates, one dimer; interpolate total tanh increment."""
    total_transmission = t**3
    cumulative = [total_transmission * F(j, intervals) for j in range(intervals+1)]
    correlations = [(t+r)/(1+t*r) for r in cumulative]
    response_sum = F(0)
    curvature_sum = F(0)
    increments = []
    for j in range(intervals):
        r0, r1 = cumulative[j:j+2]
        g0, g1 = correlations[j:j+2]
        tau = (r1-r0)/(1-r0*r1)
        alpha = tau/(1+tau*g0)
        delta_v = 2*alpha*(1-g0*g0)
        response = alpha*pair_response(g0)
        curvature = 3*delta_v*delta_v
        assert delta_v == 2*(g1-g0)
        assert response >= 0 and curvature >= 0
        assert response+curvature == pair_defect(g1)-pair_defect(g0)
        response_sum += response
        curvature_sum += curvature
        increments.append({"tau":tau,"initial_g":g0,"alpha":alpha,"linear_response":response,"variance_increment":delta_v})
    gain = pair_defect(correlations[-1])-pair_defect(t)
    assert response_sum+curvature_sum == gain
    return {"substeps_per_corridor":intervals,"initial_g":t,"final_g":correlations[-1],
            "per_corridor_gain":gain,"per_corridor_linear_certificate":response_sum,
            "per_corridor_curvature_gap":curvature_sum,
            "captured_gain_fraction":response_sum/gain,"updates":increments}


def run():
    graph = geometry(COPIES)
    # 3*m*t^4/(1+t^4) is increasing for positive t.  This proves
    # dominance over the complete one-initial-law determinant ceiling,
    # including arbitrary simultaneous weakening on the selected pairs.
    factor = 3*COPIES*LOWER**4/(1+LOWER**4)
    assert factor > F(4,3)
    numerator_slack = (9*COPIES-4)*LOWER**4 - 4
    assert numerator_slack > 0
    # Curvature/linear <= 12*t_+^3/(16+24*t_-); hence linear > .99*gain.
    curvature_to_linear = 12*UPPER**3/(16+24*LOWER)
    assert 99*curvature_to_linear < 1
    endpoint_records = []
    for t in (LOWER, UPPER):
        records = [sequence(t,k) for k in (1,2,4,8,16)]
        for previous, current in zip(records,records[1:]):
            assert current["per_corridor_linear_certificate"] > previous["per_corridor_linear_certificate"]
            assert current["per_corridor_curvature_gap"] < previous["per_corridor_curvature_gap"]
        first = records[0]
        ceiling = pair_response(t)/(3*t)
        staged = COPIES*first["per_corridor_linear_certificate"]
        reduced_gain = COPIES*first["per_corridor_gain"]
        assert staged > F(4,3)*ceiling
        assert staged > F(99,100)*reduced_gain
        endpoint_records.append({
            "t":t,"one_initial_law_determinant_ceiling":ceiling,
            "staged_linear_lower":staged,"reduced_graph_exact_gain":reduced_gain,
            "stage_to_ceiling_ratio":staged/ceiling,
            "display":{"staged_lower":float(staged),"ceiling":float(ceiling),
                       "reduced_gain":float(reduced_gain),"captured_fraction":float(staged/reduced_gain)},
            "refinement":records,
        })
    report = {
        "status":"PASS",
        "baseline":BASELINE,
        "coupling_interval":[LOWER,UPPER],
        "geometry":graph,
        "uniform_interval_certificates":{
            "staged_over_best_one_initial_law_determinant_factor_lower":factor,
            "simple_factor_lower":F(4,3),
            "positive_cleared_numerator_at_lower":numerator_slack,
            "curvature_over_linear_upper":curvature_to_linear,
            "staged_fraction_of_reduced_gain_lower":F(99,100),
            "argument":"Monotonicity of t^4/(1+t^4) and the displayed termwise rational curvature bound; no endpoint-only assumption for a signed ratio.",
        },
        "endpoint_diagnostics_and_exact_refinement":endpoint_records,
        "determinant_mesh_error_constants":{
            "source_bound_symbol":"W=sum_i w_i",
            "interaction_bound_symbol":"A=sum_(u<v) L_uv",
            "first_derivative_bound_multiplier":14,
            "second_derivative_bound_multiplier":66,
            "mesh_error_multiplier":61,
            "requirement":"max_j(delta_s_j)*A <= 1/4",
            "statement":"0 <= actual reduced gain - sum restarted determinant certificates <= 61 W^4 A^2 max_j(delta_s_j)",
            "scope":"Analytic bound derived in the note; the checker records constants, not an independent proof.",
        },
        "original_source_scope":{
            "exact_identity":"reduced gain = sum alpha_j ell_j + 3 sum (delta_v_j)^2",
            "uniform_gap_bound":"3 sum (delta_v_j)^2 <= 6 tau_max M_original^2 v_original <= 6 M_original^2 v_original",
            "critical_consequence":"The gap is o(B_R) uniformly in selection, ordering, number of pairs, and their finite induced strengths, under the inherited all-site row estimate.",
        },
        "limitations":[
            "The current-law first responses must be evaluated in their own updated reduced graphs.",
            "No lower frequency or mean amplitude for this component is proved under the original critical current law.",
            "The determinant ceiling comparison is for the same selected short-return pairs, not all other possible return choices in the prism.",
            "The lower m-square graph is used for its exact response; the full prism partition function is not evaluated.",
            "No all-scale Binder floor or conformal-limit theorem is established.",
        ],
    }
    output = Path(__file__).with_suffix('.json')
    output.write_text(json.dumps(encode(report),indent=2)+'\n')
    print(json.dumps({"status":"PASS","original_spins":graph["original_vertices"],
                      "selected_short_returns":COPIES,
                      "uniform_dominance_factor":float(factor),
                      "captured_reduced_gain_fraction":">99/100",
                      "report":str(output)},indent=2))


if __name__ == '__main__':
    run()
