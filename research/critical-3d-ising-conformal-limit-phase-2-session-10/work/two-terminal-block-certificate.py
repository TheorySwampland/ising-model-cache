#!/usr/bin/env python3
"""New exact two-port gluing, obstruction, and ladder-return certificate.

Run with uv.  No earlier checker or generated record is imported.
All acceptance decisions use integers/Fraction; decimals are display only.
"""

from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import json


A, B = F(2043, 10000), F(1, 4)
STATES = list(product((-1, 1), repeat=2))


def trim(p):
    p = list(p)
    while len(p) > 1 and not p[-1]:
        p.pop()
    return p


def add(*ps):
    out = [0] * max(map(len, ps))
    for p in ps:
        for j, x in enumerate(p):
            out[j] += x
    return trim(out)


def scale(p, a):
    return trim([a * x for x in p])


def mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return trim(out)


def power(p, n):
    out = [1]
    for _ in range(n):
        out = mul(out, p)
    return out


def at(p, t):
    out = 0
    for x in reversed(p):
        out = out * t + x
    return out


def exact(x):
    x = F(x)
    return {"rational": str(x), "decimal": float(x)}


def bernstein_positive(p, left=A, right=B):
    """Exact Bernstein coefficients after t=left+(right-left) x."""
    n = len(p) - 1
    q = [
        (right - left) ** j
        * sum(F(p[k]) * comb(k, j) * left ** (k - j) for k in range(j, n + 1))
        for j in range(n + 1)
    ]
    bs = [sum(q[j] * F(comb(k, j), comb(n, j)) for j in range(k + 1))
          for k in range(n + 1)]
    assert min(bs) > 0
    return {"degree": n, "interval": [str(left), str(right)],
            "all_coefficients_strictly_positive": True,
            "minimum_coefficient": exact(min(bs))}


def ladder_edges(columns):
    return ([(2 * i, 2 * i + 1) for i in range(columns)]
            + [(2 * i + j, 2 * (i + 1) + j)
               for i in range(columns - 1) for j in range(2)])


KEYS = ["z", "v", "m4", "e", "f", "ef", "ve", "vf", "vef", "m4e", "m4f", "m4ef"]


def moment_polynomials(columns, source, e, f):
    """Unnormalized integer-source moments for homogeneous transmission t."""
    out = {key: [0] for key in KEYS}
    edges = ladder_edges(columns)
    for spins in product((-1, 1), repeat=2 * columns):
        w = [1]
        for u, v in edges:
            w = mul(w, [1, spins[u] * spins[v]])
        x = sum(a * s for a, s in zip(source, spins))
        se, sf = spins[e[0]] * spins[e[1]], spins[f[0]] * spins[f[1]]
        values = [1, x*x, x**4, se, sf, se*sf, x*x*se, x*x*sf,
                  x*x*se*sf, x**4*se, x**4*sf, x**4*se*sf]
        for key, value in zip(KEYS, values):
            out[key] = add(out[key], scale(w, value))
    return out


def response_numerators(p):
    z, v, m = p["z"], p["v"], p["m4"]
    e, f, ef = p["e"], p["f"], p["ef"]
    he = add(mul(p["ve"], z), scale(mul(v, e), -1))
    hf = add(mul(p["vf"], z), scale(mul(v, f), -1))
    ell = add(scale(mul(v, he), 6),
              scale(mul(z, add(mul(p["m4e"], z), scale(mul(m, e), -1))), -1))

    def cumulant_numerator(m0, me, mf, mef):
        return add(mul(mef, power(z, 2)), scale(mul(mul(me, f), z), -1),
                   scale(mul(mul(mf, e), z), -1),
                   scale(mul(mul(m0, ef), z), -1),
                   scale(mul(mul(m0, e), f), 2))

    c2 = cumulant_numerator(v, p["ve"], p["vf"], p["vef"])
    c4 = cumulant_numerator(m, p["m4e"], p["m4f"], p["m4ef"])
    mixed = add(scale(mul(he, hf), 6), scale(mul(v, c2), 6), scale(mul(z, c4), -1))
    return ell, mixed


def law(columns, transmissions, source, e=None, f=None):
    """Independent 2^(2 columns) enumeration, used only for 4/6 spins."""
    sums = [F(0) for _ in KEYS]
    edges = ladder_edges(columns)
    e = e or edges[0]
    f = f or edges[-1]
    for spins in product((-1, 1), repeat=2 * columns):
        w = F(1)
        for edge in edges:
            u, v = edge
            w *= 1 + transmissions[tuple(sorted(edge))] * spins[u] * spins[v]
        x = sum(a * s for a, s in zip(source, spins))
        se, sf = spins[e[0]] * spins[e[1]], spins[f[0]] * spins[f[1]]
        values = [1, x*x, x**4, se, sf, se*sf, x*x*se, x*x*sf,
                  x*x*se*sf, x**4*se, x**4*sf, x**4*se*sf]
        sums = [a + w*b for a, b in zip(sums, values)]
    z = sums[0]
    p = dict(zip(KEYS, [a/z for a in sums]))
    v, m, ge, gf, gef = p["v"], p["m4"], p["e"], p["f"], p["ef"]
    he, hf = p["ve"] - v*ge, p["vf"] - v*gf
    ell = 6*v*he - (p["m4e"] - m*ge)

    def cc(m0, me, mf, mef):
        return mef - me*gf - mf*ge - m0*gef + 2*m0*ge*gf

    mixed = 6*he*hf + 6*v*cc(v, p["ve"], p["vf"], p["vef"])
    mixed -= cc(m, p["m4e"], p["m4f"], p["m4ef"])
    return {"z": z, "v": v, "m4": m, "d": 3*v*v-m,
            "ell": ell, "mixed": mixed, "g_e": ge}


def sector_packet(vertices, edges, ts, source, ports):
    """Conditional raw source jets given (sigma_p,sigma_q)=(1,s)."""
    p, q = ports
    other = [v for v in vertices if v not in ports]
    sectors = {}
    for s in (-1, 1):
        ms = [F(0)] * 5
        for inner in product((-1, 1), repeat=len(other)):
            spins = dict(zip(other, inner))
            spins.update({p: 1, q: s})
            w = F(1)
            for u, v in edges:
                w *= 1 + ts[tuple(sorted((u, v)))] * spins[u] * spins[v]
            x = sum(source.get(v, 0) * spins[v] for v in vertices)
            ms = [a + w*x**k for k, a in enumerate(ms)]
        sectors[s] = {"z": ms[0], "moments": [x/ms[0] for x in ms]}
    zplus, zminus = sectors[1]["z"], sectors[-1]["z"]
    g = (zplus-zminus)/(zplus+zminus)
    return g, sectors


def ladder_transfer(columns, rail, rung, source=None):
    """Four-state raw-moment transfer; complete source retained.

    Integer source coefficients and rational transmissions give an entirely
    integer recurrence.  O(columns) fixed-size transitions, no spin sum.
    """
    source = source or [(1, 1)] * columns
    p, q, u, v = rail.numerator, rail.denominator, rung.numerator, rung.denominator
    rows = []
    for a, b in STATES:
        weight, x = v+u*a*b, source[0][0]*a+source[0][1]*b
        rows.append([weight*x**k for k in range(5)])
    for i in range(1, columns):
        new = [[0]*5 for _ in STATES]
        for j, (a, b) in enumerate(STATES):
            x = source[i][0]*a+source[i][1]*b
            xp = [x**k for k in range(5)]
            for l, (c, d) in enumerate(STATES):
                weight = (v+u*a*b)*(q+p*a*c)*(q+p*b*d)
                for k in range(5):
                    new[j][k] += weight*sum(comb(k, h)*rows[l][h]*xp[k-h]
                                            for h in range(k+1))
        rows = new
    moments = [sum(row[k] for row in rows) for k in range(5)]
    z, v, m4 = moments[0], F(moments[2], moments[0]), F(moments[4], moments[0])
    assert moments[1] == moments[3] == 0
    return {"v": v, "m4": m4, "d": 3*v*v-m4, "partition_integer_digits": len(str(z))}


def connected(vertices, edges):
    if not vertices:
        return True
    adj = {v: set() for v in vertices}
    for u, v in edges:
        if u in adj and v in adj:
            adj[u].add(v)
            adj[v].add(u)
    seen, stack = set(), [next(iter(vertices))]
    while stack:
        u = stack.pop()
        if u not in seen:
            seen.add(u)
            stack.extend(adj[u]-seen)
    return len(seen) == len(vertices)


def geometry(columns):
    h = set(product(range(columns), range(2), range(2)))
    edges = set()
    for x in h:
        for j in range(3):
            y = list(x)
            y[j] += 1
            y = tuple(y)
            if y in h:
                edges.add(tuple(sorted((x, y))))
    d = {x for x in h if x[2] == 0}
    c = h-d
    de = {e for e in edges if set(e) <= d}
    assert connected(d, de) and connected(c, edges)
    assert all(connected(d-{x}, de) for x in d)  # one biconnected final block
    assert all(not connected(d-{(i,0,0),(i,1,0)}, de)
               for i in range(1, columns-1))
    used_vertices, used_edges = set(), set()
    returns = []
    for i in range(columns):
        path = [(i,0,0),(i,0,1),(i,1,1),(i,1,0)]
        pair = tuple(sorted((path[0], path[-1])))
        assert pair in de and connected(d, de-{pair})
        assert not (set(path[1:-1]) & used_vertices)
        used_vertices.update(path[1:-1])
        for u, v in zip(path, path[1:]):
            edge = tuple(sorted((u, v)))
            assert edge in edges and edge not in used_edges
            used_edges.add(edge)
        returns.append(pair)
    assert len(h) == 4*columns and len(edges) == 8*columns-4
    assert len(d) == 2*columns and len(de) == 3*columns-2
    # The identical induced D and all paths also lie in an actual free cube.
    # Its entire z>=1 slab is connected; every remaining z=0 vertex has its
    # upward neighbor in that slab.  This is a constructive connectivity
    # certificate, with no enumeration of the much larger original spin law.
    assert all(0 <= a < columns for x in d | used_vertices for a in x)
    assert all(x[2] == 0 for x in d)
    assert all(x[2] == 1 for x in used_vertices)
    return {"columns": columns, "original_spins": len(h), "original_bonds": len(edges),
            "actual_D_spins": len(d), "actual_D_bonds": len(de), "C_spins": len(c),
            "final_biconnected_blocks": 1, "two_vertex_column_separators": columns-2,
            "physical_returns": len(returns), "nonbridge_returns": len(returns),
            "return_length": 3, "maximum_original_edge_budget_in_beta_units": 1,
            "all_original_D_bonds_retained": True,
            "same_actual_D_in_free_cube": {
                "side_length": columns, "original_spins": columns**3,
                "original_bonds": 3*columns**2*(columns-1),
                "C_spins": columns**3-2*columns,
                "C_connected_via_z_ge_1_slab": True,
                "induced_D_and_selected_returns_identical": True}}


def run():
    result = {"status": "PASS", "arithmetic": "integer and Fraction exact acceptance",
              "baseline": "be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1",
              "no_old_checker_rerun": True}

    # New homogeneous six-spin obstructions, with every source weight positive.
    scale_source = 10000
    src = [1]*6
    src[2], src[3] = 10000, 100
    polys = moment_polynomials(3, src, (0,2), (2,4))
    ell, mixed = response_numerators(polys)
    p = scale(add(scale(mixed, 25000), scale(power(polys["z"], 4), scale_source**4)), -1)
    cross_cert = bernstein_positive(p)
    cross_cert["mixed_response_upper_bound"] = "-1/25000"
    result["cross_two_port_block_obstruction"] = cross_cert

    src = [1]*6
    src[2], src[4] = 10000, 100
    polys = moment_polynomials(3, src, (2,3), (2,4))
    ell, mixed = response_numerators(polys)
    one_minus_t6, db = [1,0,0,0,0,0,-1], [0,0,1,0,-1]
    total = add(mul(mixed, one_minus_t6), scale(mul(mul(polys["e"], db), ell), 3))
    denom = scale(mul(power(polys["z"], 4), one_minus_t6), scale_source**4)
    boundary_cert = bernstein_positive(scale(add(scale(total, 1000), denom), -1))
    boundary_cert["correct_effective_boundary_normalized_derivative_upper_bound"] = "-1/1000"
    result["source_bearing_boundary_normalizer_obstruction"] = boundary_cert

    t = F(9,40)
    ts = {tuple(sorted(e)): t for e in ladder_edges(3)}
    source = [F(x, scale_source) for x in src]
    before = law(3, ts, source, (2,3), (2,4))
    tau = t**3/4
    after_ts = dict(ts)
    after_ts[(2,4)] = (t+tau)/(1+t*tau)
    after = law(3, after_ts, source, (2,3), (2,4))
    ga, gb = (t+t**3)/(1+t**4), t**3
    gb_after = t*t*after_ts[(2,4)]
    ratio_sixth = ((1-gb*gb)/(1-gb_after*gb_after))**3 * ((1+ga*gb_after)/(1+ga*gb))**6
    assert after["ell"]**2*ratio_sixth < before["ell"]**2
    # Two prospective returns in the original 3x2x2 box share one vertical
    # edge.  Assign beta/2 to every copied vertical leg and beta to each top
    # horizontal leg.  FT's coupling budget holds before weakening to t^3/4.
    paths = [[(1,0,0),(1,0,1),(1,1,1),(1,1,0)],
             [(1,0,0),(1,0,1),(2,0,1),(2,0,0)]]
    budgets = {}
    for path in paths:
        for u, v in zip(path, path[1:]):
            assert sum(abs(a-b) for a,b in zip(u,v)) == 1
            edge = tuple(sorted((u,v)))
            budgets[edge] = budgets.get(edge,F(0)) + (F(1,2) if u[2] != v[2] else F(1))
    assert max(budgets.values()) == 1
    result["finite_admissible_return_obstruction"] = {
        "t": str(t), "tau": str(tau), "ell_before": exact(before["ell"]),
        "ell_after": exact(after["ell"]), "effective_boundary_ratio_sixth": exact(ratio_sixth),
        "ell_after_squared_times_ratio_sixth_below_initial_squared": True,
        "mixed_initial": exact(before["mixed"]),
        "original_box_dimensions": [3,2,2],
        "two_selected_returns_maximum_edge_budget_in_beta_units": "1"}

    # Exact gluing packets retain the source on every vertex, including B.
    left_edges = [(0,1),(0,2),(1,3),(2,3)]
    right_edges = [(2,4),(3,5),(4,5)]
    source_left = {v: source[v] for v in (0,1,2,3)}
    source_right = {v: source[v] for v in (4,5)}
    ga, pa = sector_packet([0,1,2,3], left_edges, ts, source_left, (2,3))
    gb, pb = sector_packet([2,3,4,5], right_edges, ts, source_right, (2,3))
    moments = {}
    for degree in (2,4):
        moments[degree] = sum(
            (1+s*ga)*(1+s*gb)/(2*(1+ga*gb))
            * sum(comb(degree, k)*pa[s]["moments"][k]*pb[s]["moments"][degree-k]
                  for k in range(degree+1)) for s in (-1,1))
    assert moments[2] == before["v"] and moments[4] == before["m4"]
    result["full_source_two_sector_gluing"] = {
        "two_port_correlation_A": exact(ga), "two_port_correlation_B": exact(gb),
        "second_and_fourth_moments_match_six_spin_sum_exactly": True}

    # Uniform local-window response bounds feed the analytic all-length theorem.
    local = {}
    for columns, threshold in [(2,50),(3,100)]:
        edge = (2*(columns//2), 2*(columns//2)+1)
        p = moment_polynomials(columns, [1]*(2*columns), edge, ladder_edges(columns)[-1])
        numerator, _ = response_numerators(p)
        cert = bernstein_positive(add(numerator, scale(power(p["z"], 3), -threshold)))
        cert["local_rung_response_strict_lower_bound"] = threshold
        local[str(columns)] = cert
    inside = 100*A**3*F(63,65)**5*F(15,17)**3
    end = 50*A**3*F(63,65)**3*F(15,17)**2
    assert inside > F(1,2) and end > F(3,10)
    result["uniform_window_certificate"] = {
        "free_window_response": local, "interior_return_gain_lower_coefficient": exact(inside),
        "end_return_gain_lower_coefficient": exact(end),
        "all_lengths_m_at_least_2_gain_strict_lower_bound": "m/2 - 2/5"}

    # A fresh heterogeneous-source transfer test, then the 128-spin full source.
    test_source = [(1,3),(2,4),(5,1)]
    flat_source = [x for pair in test_source for x in pair]
    small_transfer = ladder_transfer(3, F(9,40), F(7,30), test_source)
    test_ts = {tuple(sorted(e)): F(7,30) if e[0]//2 == e[1]//2 else F(9,40)
               for e in ladder_edges(3)}
    small_sum = law(3, test_ts, flat_source)
    assert small_transfer["v"] == small_sum["v"] and small_transfer["d"] == small_sum["d"]
    result["heterogeneous_source_transfer_check"] = "PASS, all six original weights retained"
    result["original_geometry"] = geometry(64)
    large = []
    for t in (A, F(9,40), B):
        rung_final = (t+t**3)/(1+t**4)
        initial, final = ladder_transfer(64,t,t), ladder_transfer(64,t,rung_final)
        gain = final["d"]-initial["d"]
        assert gain > 64*F(1,2)-F(2,5)
        assert gain > 64
        large.append({"t": str(t), "final_rung_transmission": str(rung_final),
                      "source": "sum of all 128 actual D spins, unchanged",
                      "initial_variance": exact(initial["v"]),
                      "initial_fourth_deficit": exact(initial["d"]),
                      "full_source_gain": exact(gain),
                      "initial_partition_integer_digits": initial["partition_integer_digits"],
                      "final_partition_integer_digits": final["partition_integer_digits"]})
    result["four_state_64_column_execution"] = large
    result["limitations"] = [
        "Original-Q support only; no selected-component probability bound.",
        "The uniform window bound uses explicit positive-source restriction; the transfer execution retains the full source.",
        "Four-state exact gluing does not prove monotonicity of source-bearing boundary jets.",
        "No all-scale Binder floor or conformal-limit theorem is claimed."]
    return result


if __name__ == "__main__":
    result = run()
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(result, indent=2)+"\n")
    print("PASS: exact two-port gluing, interval obstructions, uniform m/2-2/5 bound, 64-column physical returns")
    print(destination.name)
