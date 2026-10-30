#!/usr/bin/env python3
"""Exact new checks for bridge-localized return responses (BL).

No inherited checker or large ladder partition sum is rerun.  Standard library.
"""
from collections import Counter, deque
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


LOWER = F(2043, 10000)
UPPER = F(1, 4)


def q(x):
    x = F(x)
    return {"exact": str(x), "decimal": float(x)}


def moments(n, edges, weights):
    """Exact finite sum using product(1+t_e sigma_u sigma_v)."""
    nums = [F(0)] * (1 << n)
    raw = [F(0)] * 5
    root_odd = [[F(0), F(0)] for _ in range(n)]
    for spins in product((-1, 1), repeat=n):
        weight = F(1)
        for u, v, t in edges:
            weight *= 1 + t * spins[u] * spins[v]
        source = sum(w * s for w, s in zip(weights, spins))
        for k in range(5):
            raw[k] += weight * source**k
        for root in range(n):
            root_odd[root][0] += weight * source * spins[root]
            root_odd[root][1] += weight * source**3 * spins[root]
        products = [1] * (1 << n)
        for mask in range(1, 1 << n):
            bit = mask & -mask
            products[mask] = products[mask ^ bit] * spins[bit.bit_length() - 1]
        for mask, value in enumerate(products):
            nums[mask] += weight * value
    z = nums[0]
    spin = [v / z for v in nums]
    raw = [v / z for v in raw]
    roots = []
    for first, third in root_odd:
        c, p = first / z, third / z
        roots.append({"c": c, "d": 3 * raw[2] * c - p, "p": p})
    return {"spin": spin, "raw": raw, "roots": roots,
            "V": raw[2], "D": 3 * raw[2]**2 - raw[4]}


def spin_moment(data, marks):
    mask = 0
    for x in marks:
        mask ^= 1 << x
    return data["spin"][mask]


def defect(data, marks):
    a, b, c, d = marks
    return (spin_moment(data, (a, b)) * spin_moment(data, (c, d))
            + spin_moment(data, (a, c)) * spin_moment(data, (b, d))
            + spin_moment(data, (a, d)) * spin_moment(data, (b, c))
            - spin_moment(data, marks))


def cut_component(n, edges, omitted, start):
    adj = [[] for _ in range(n)]
    for index, (u, v, _t) in enumerate(edges):
        if index != omitted:
            adj[u].append(v)
            adj[v].append(u)
    seen = {start}
    queue = deque([start])
    while queue:
        for nxt in adj[queue.popleft()]:
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen


def restricted_moments(vertices, edges, weights):
    vertices = sorted(vertices)
    index = {v: i for i, v in enumerate(vertices)}
    induced = [(index[u], index[v], t) for u, v, t in edges
               if u in index and v in index]
    data = moments(len(vertices), induced, [weights[v] for v in vertices])
    return data, index


def bridge_derivative(n, edges, weights, index):
    u, v, t = edges[index]
    left = cut_component(n, edges, index, u)
    assert v not in left
    right = set(range(n)) - left
    ma, ia = restricted_moments(left, edges, weights)
    mb, ib = restricted_moments(right, edges, weights)
    ca, da = ma["roots"][ia[u]]["c"], ma["roots"][ia[u]]["d"]
    cb, db = mb["roots"][ib[v]]["c"], mb["roots"][ib[v]]["d"]
    dt = 4 * (da * cb + ca * db) + 24 * t * ca**2 * cb**2
    return dt, (1 - t*t) * dt


def check_tree_quartets():
    coords = [(0, 0, 0), (1, 0, 0), (2, 0, 0), (1, 1, 0),
              (1, 2, 0), (1, 0, 1), (1, 0, 2)]
    pairs = [(0, 1), (1, 2), (1, 3), (3, 4), (1, 5), (5, 6)]
    edges = [(u, v, F(20+i, 100)) for i, (u, v) in enumerate(pairs)]
    weights = [F(1), F(2), F(1), F(1, 2), F(3, 2), F(1), F(2)]
    data = moments(7, edges, weights)
    cuts = [cut_component(7, edges, i, e[0]) for i, e in enumerate(edges)]
    contracted = F(0)
    for marks in product(range(7), repeat=4):
        expected = F(2)
        for (_u, _v, t), side in zip(edges, cuts):
            number = sum(x in side for x in marks)
            expected *= t**min(number, 4-number)
        assert defect(data, marks) == expected
        contracted += expected * product_weights(weights, marks)
    assert contracted == data["D"]
    assert all(sum(abs(a-b) for a, b in zip(coords[u], coords[v])) == 1
               for u, v, _ in edges)
    return {"states": 128, "ordered_quartets": 7**4,
            "heterogeneous_source_defect": q(contracted), "passed": True}


def product_weights(weights, marks):
    value = F(1)
    for x in marks:
        value *= weights[x]
    return value


def check_two_port_block():
    # A cyclic four-spin block has two distinct attachment ports, 0 and 2.
    core = [(0, 1, F(1, 5)), (1, 2, F(1, 5)),
            (2, 3, F(1, 5)), (3, 0, F(1, 5))]
    edges = core + [(0, 4, F(1, 10)), (2, 5, F(3, 20))]
    weights = [F(1), F(2), F(1), F(3), F(2), F(1)]
    initial = moments(6, edges, weights)
    taus = {4: F(1, 7), 5: F(1, 9)}
    final_edges = list(edges)
    additive = F(0)
    derivatives = {}
    for index, tau in taus.items():
        u, v, t = edges[index]
        dt, ell = bridge_derivative(6, edges, weights, index)
        new_t = (t + tau) / (1 + t * tau)
        final_edges[index] = (u, v, new_t)
        additive += (new_t - t) * dt
        derivatives[index] = dt
        assert (new_t - t) * dt == tau / (1+t*tau) * ell
    final = moments(6, final_edges, weights)
    gain = final["D"] - initial["D"]
    assert 0 < additive < gain
    orders = []
    for order in ((4, 5), (5, 4)):
        live = list(edges)
        staged = F(0)
        for index in order:
            dt, _ell = bridge_derivative(6, live, weights, index)
            assert dt >= derivatives[index]
            staged += (final_edges[index][2] - live[index][2]) * dt
            live[index] = final_edges[index]
        assert additive <= staged <= gain
        orders.append({"order": list(order), "staged_first_response": q(staged)})

    # Exact message from both leaf branches into their different core ports.
    # Each leaf source is w sigma; the bridge conditional moment is t w sigma_port.
    core_data = moments(4, core, weights[:4])
    coefficient = [F(0)] * 5
    for k in range(5):
        for ka in range(k+1):
            for kb in range(k-ka+1):
                kc = k-ka-kb
                # Small direct block expectation; no independent exterior law.
                coefficient[k] += mixed_core_source(core, weights[:4], kc,
                    (0,) * (ka % 2) + (2,) * (kb % 2)) \
                    * weights[4]**ka * weights[5]**kb \
                    * (edges[4][2] if ka % 2 else 1) \
                    * (edges[5][2] if kb % 2 else 1) \
                    * F(factorial(k), factorial(ka)*factorial(kb)*factorial(kc))
        assert coefficient[k] == initial["raw"][k]
    assert core_data["D"] > 0
    return {"full_states_per_law": 64, "core_states": 16,
            "distinct_core_ports": [0, 2], "initial_additive": q(additive),
            "exact_gain": q(gain), "orders": orders,
            "multiport_message_moments_match": True, "passed": True}


def factorial(k):
    answer = 1
    for i in range(2, k+1):
        answer *= i
    return answer


def mixed_core_source(edges, weights, power, marks):
    numerator = F(0)
    denominator = F(0)
    for spins in product((-1, 1), repeat=4):
        weight = F(1)
        for u, v, t in edges:
            weight *= 1 + t*spins[u]*spins[v]
        value = sum(w*s for w, s in zip(weights, spins))**power
        for x in marks:
            value *= spins[x]
        numerator += weight * value
        denominator += weight
    return numerator / denominator


def path_packet(size, t):
    c = d = variance = deficit = F(0)
    cp = dp = vp = derivative = F(0)
    for _ in range(size):
        c, d, variance, deficit, cp, dp, vp, derivative = (
            1+t*c, 2+t*d+6*t*c+6*t*t*c*c,
            1+variance+2*t*c,
            2+deficit+4*t*(2*c+d)+12*t*t*c*c,
            c+t*cp,
            d+t*dp+6*c+6*t*cp+12*t*c*c+12*t*t*c*cp,
            vp+2*c+2*t*cp,
            derivative+4*(2*c+d)+4*t*(2*cp+dp)
            +24*t*c*c+24*t*t*c*cp)
    return {"c": c, "d": d, "V": variance, "D": deficit,
            "uniform_transmission_derivative": derivative}


def check_ladder():
    n, k = 1088, 8
    vertices = {(i, j, 0) for i in range(n+1) for j in range(2)}
    complement = {(i, 0, 0) for i in range(n+1)}
    component = vertices - complement
    edges = set()
    for x in vertices:
        for axis in (0, 1):
            y = list(x)
            y[axis] += 1
            y = tuple(y)
            if y in vertices:
                edges.add(tuple(sorted((x, y))))
    budgets = Counter()
    for i in range(n):
        path = [(i, 0, 0), (i, 1, 0), (i+1, 1, 0), (i+1, 0, 0)]
        assert all(v in component for v in path[1:-1])
        for index in range(3):
            edge = tuple(sorted((path[index], path[index+1])))
            assert edge in edges
            budgets[edge] += F(1) if index == 1 else F(1, 2)
    assert all(cost <= 1 for cost in budgets.values())
    assert len(vertices) == 2178 and len(edges) == 3265
    assert all((i, 1, 0) in component for i in range(n+1))
    assert all((i, 0, 0) in complement for i in range(n+1))
    assert len(budgets) == 2*n+1

    # Endpoint-rooted path moment bounds proved in BL, not asymptotic fits.
    loss = (3*k+2) * UPPER**k
    effective_edges = (n-2*k+2) * (1-loss)
    ratio_floor = 3*LOWER**4/(4+LOWER**4)*effective_edges
    assert ratio_floor > F(7, 5)
    delta_floor = LOWER**3/F(4) * (1-UPPER**2)/(1+UPPER**4/F(4))
    response_floor = 8*(2+5*LOWER+2*LOWER**2)/(1-LOWER)**4
    additive_floor = delta_floor * effective_edges * response_floor
    assert additive_floor > F(n, 10)

    # New finite packet check, not an enumeration of the large ladder.
    nsmall, tsmall = 6, F(9, 40)
    packet = path_packet(nsmall, tsmall)
    finite = moments(nsmall, [(i, i+1, tsmall) for i in range(nsmall-1)],
                     [F(1)]*nsmall)
    assert packet["D"] == finite["D"] and packet["V"] == finite["V"]
    assert packet["c"] == finite["roots"][-1]["c"]
    assert packet["d"] == finite["roots"][-1]["d"]
    derivative_sum = sum(bridge_derivative(nsmall,
        [(i, i+1, tsmall) for i in range(nsmall-1)],
        [F(1)]*nsmall, i)[0] for i in range(nsmall-1))
    assert packet["uniform_transmission_derivative"] == derivative_sum
    return {"original_shape": [1089, 2, 1], "vertices": len(vertices),
            "physical_bonds": len(edges), "actual_component_connected": True,
            "actual_complement_connected_path": True,
            "selected_three_bond_returns": n,
            "maximum_physical_edge_budget_in_units_beta": q(max(budgets.values())),
            "weakened_virtual_transmission": "t^3/4",
            "protected_end_depth": k, "relative_bulk_response_loss": q(loss),
            "ratio_to_ceiling_for_all_simultaneous_weakenings": q(ratio_floor),
            "uniform_additive_certificate_lower_bound": q(additive_floor),
            "claimed_lower_bound": q(F(n, 10)),
            "small_packet_states": 2**nsmall, "large_partition_sum_evaluated": False,
            "passed": True}


def check_cycle_obstruction():
    epsilon = F(1, 100)
    bracket_floor = 4*LOWER**2-3*epsilon*(1+UPPER**8)
    negative_floor = ((1-UPPER**2)**2*LOWER**2*8*epsilon*bracket_floor
                      /(1+UPPER**4)**4)
    assert bracket_floor > 0 and negative_floor > F(1, 2700)
    diagnostics = []
    for t in (LOWER, UPPER):
        z = t*t
        g = 2*z/(1+z*z)
        ga = (1-z*z)/(1+z*z)**2
        gab = -4*z/(1+z*z)**3
        mixed = (1-t*t)**2*t*t*(
            (8*epsilon*(1+epsilon*epsilon)+24*epsilon*epsilon*g)*gab
            +24*epsilon*epsilon*ga*ga)
        assert mixed < -F(1, 2700)
        # Derive the mixed physical-coupling response directly from the new
        # source on the homogeneous square's 16 configurations.
        edges = [(0, 1, t), (1, 2, t), (2, 3, t), (3, 0, t)]
        w = [F(1), F(0), epsilon, F(0)]
        raw = {}
        denom = F(0)
        for spins in product((-1, 1), repeat=4):
            weight = F(1)
            for u, v, transmission in edges:
                weight *= 1+transmission*spins[u]*spins[v]
            denom += weight
            x = spins[0]+epsilon*spins[2]
            e, f = spins[0]*spins[1], spins[0]*spins[3]
            for p in (0, 2, 4):
                for ie in (0, 1):
                    for jf in (0, 1):
                        key = (p, ie, jf)
                        raw[key] = raw.get(key, F(0))+weight*x**p*e**ie*f**jf
        raw = {key: val/denom for key, val in raw.items()}
        def derivative(power, edge):
            i, j = (1, 0) if edge == 0 else (0, 1)
            return raw[power, i, j]-raw[power, 0, 0]*raw[0, i, j]
        def mixed_derivative(power):
            return (raw[power, 1, 1]
                    -raw[power, 1, 0]*raw[0, 0, 1]
                    -raw[power, 0, 1]*raw[0, 1, 0]
                    -raw[power, 0, 0]*raw[0, 1, 1]
                    +2*raw[power, 0, 0]*raw[0, 1, 0]*raw[0, 0, 1])
        direct = (6*derivative(2, 0)*derivative(2, 1)
                  +6*raw[2, 0, 0]*mixed_derivative(2)
                  -mixed_derivative(4))
        assert direct == mixed
        diagnostics.append({"t": q(t), "actual_mixed_response": q(mixed)})
    return {"source": "sigma_0 + sigma_2/100 on opposite square corners",
            "response_bonds": [[0, 1], [0, 3]],
            "uniform_negative_magnitude_floor": q(negative_floor),
            "uniform_claim": "partial_Jf partial_Je D < -1/2700",
            "new_source_states_per_endpoint": 16,
            "endpoint_diagnostics": diagnostics, "passed": True}


def main():
    report = {
        "status": "PASS",
        "date": "2026-10-29 (America/Los_Angeles)",
        "read_baseline": "e476d31912218c7b6f626411a95fdb46ad755a39",
        "coupling_interval": [q(LOWER), q(UPPER)],
        "tree_quartet_identity": check_tree_quartets(),
        "arbitrary_port_block_transport": check_two_port_block(),
        "homogeneous_original_ladder": check_ladder(),
        "homogeneous_square_actual_response_obstruction": check_cycle_obstruction(),
        "scope": [
            "The bridge theorem retains all bonds of the actual free complement.",
            "The finite ladder component has no certified useful original-current probability.",
            "The square counterexample concerns the actual mixed coupling derivative.",
            "No all-scale Binder floor or conformal scaling limit is established."
        ]
    }
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(report, indent=2)+"\n")
    print("PASS: bridge quartets, multiport transport, 2178-spin geometry, actual cyclic response.")
    print(target)


if __name__ == "__main__":
    main()
