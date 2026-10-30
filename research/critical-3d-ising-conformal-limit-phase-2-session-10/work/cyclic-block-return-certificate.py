#!/usr/bin/env python3
"""New exact articulation-block response and physical cactus certificate.

Standard library only. Enumerates the new seven-spin two-square graph,
not the large doubled cactus. No prior checker is run or imported.
"""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


BASELINE = "6a41cfee1244e2ca767db896370cc0484056e14f"
LOWER, UPPER = F(2043, 10000), F(1, 4)
HERE = Path(__file__).resolve().parent


def encode(value):
    if isinstance(value, F):
        return {"exact": str(value), "decimal": float(value)}
    if isinstance(value, dict):
        return {key: encode(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(item) for item in value]
    return value


class Law:
    def __init__(self, vertices, edges, transmissions):
        self.vertices = list(vertices)
        self.index = {x: i for i, x in enumerate(self.vertices)}
        self.edges = list(edges)
        self.edge_masks = [(1 << self.index[x]) ^ (1 << self.index[y])
                           for x, y in self.edges]
        self.n = len(vertices)
        size = 1 << self.n
        weights = []
        for config in range(size):
            weight = F(1)
            for mask, t in zip(self.edge_masks, transmissions):
                edge_spin = 1 if (config & mask).bit_count() % 2 == 0 else -1
                weight *= 1+t*edge_spin
            weights.append(weight)
        self.z_high_temperature = sum(weights, F(0)) / size
        # Walsh transform, with sigma_i=-1 on bit zero and +1 on bit one.
        table = weights[:]
        stride = 1
        while stride < size:
            for start in range(0, size, 2*stride):
                for j in range(stride):
                    a, b = table[start+j], table[start+j+stride]
                    table[start+j], table[start+j+stride] = a+b, a-b
            stride *= 2
        z = table[0]
        self.moments = [v * (-1)**i.bit_count() / z for i, v in enumerate(table)]

    def moment(self, marks):
        mask = 0
        for x in marks:
            mask ^= 1 << self.index[x]
        return self.moments[mask]

    def d4(self, a, b, c, d):
        return (self.moment((a,b))*self.moment((c,d))
                +self.moment((a,c))*self.moment((b,d))
                +self.moment((a,d))*self.moment((b,c))
                -self.moment((a,b,c,d)))

    def source_packet(self, source_weights):
        coeff = [0] * (1 << self.n)
        coeff[0] = 1
        powers = [coeff]
        for _ in range(4):
            new = [0] * len(coeff)
            for mask, value in enumerate(coeff):
                if value:
                    for x, w in source_weights.items():
                        new[mask ^ (1 << self.index[x])] += value*w
            coeff = new
            powers.append(coeff)

        def moment_power(k, mask=0):
            return sum((F(c)*self.moments[i^mask] for i, c in enumerate(powers[k]) if c), F(0))

        v, raw4 = moment_power(2), moment_power(4)
        defect = 3*v*v-raw4
        g, h, ell = [], [], []
        for mask in self.edge_masks:
            ge = self.moments[mask]
            he = moment_power(2,mask)-v*ge
            le = 6*v*he-(moment_power(4,mask)-raw4*ge)
            assert he >= 0 and le >= 0
            g.append(ge); h.append(he); ell.append(le)
        mixed = []
        for e, me in enumerate(self.edge_masks):
            row = []
            for f, mf in enumerate(self.edge_masks):
                gf = self.moments[me^mf]
                hz = moment_power(2,me^mf)-v*gf
                lz = 6*v*hz-(moment_power(4,me^mf)-raw4*gf)
                row.append(6*h[e]*h[f]+lz-g[f]*ell[e]-g[e]*ell[f])
            mixed.append(row)
        return {"variance": v, "defect": defect, "g": g, "h": h,
                "ell": ell, "mixed": mixed}


VERTICES = list(range(7))
EDGES = [(0,1),(1,3),(3,2),(2,0),(3,4),(4,6),(6,5),(5,3)]
LEFT, RIGHT, PIN = {0,1,2,3}, {3,4,5,6}, 3
SOURCE = {i: 1 for i in VERTICES}


def articulation_check():
    transmissions = [F(20+i, 100) for i in range(4)] + [F(24-i, 100) for i in range(4)]
    full = Law(VERTICES, EDGES, transmissions)
    left = Law(sorted(LEFT), EDGES[:4], transmissions[:4])
    right = Law(sorted(RIGHT), EDGES[4:], transmissions[4:])
    categories = [0]*5
    for marks in product(VERTICES, repeat=4):
        a = [x for x in marks if x in LEFT]
        b = [x for x in marks if x not in LEFT]
        categories[len(a)] += 1
        if len(a) == 4:
            expected = left.d4(*a)
        elif len(a) == 0:
            expected = right.d4(*b)
        elif len(a) == 1:
            expected = left.moment((a[0],PIN))*right.d4(PIN,*b)
        elif len(a) == 3:
            expected = right.moment((b[0],PIN))*left.d4(PIN,*a)
        else:
            expected = (2*left.moment((a[0],PIN))*left.moment((a[1],PIN))
                        *right.moment((b[0],PIN))*right.moment((b[1],PIN)))
        assert full.d4(*marks) == expected
    packet = full.source_packet(SOURCE)
    cross = [packet["mixed"][e][f] for e in range(4) for f in range(4,8)]
    assert min(cross) > 0
    assert full.z_high_temperature == left.z_high_temperature*right.z_high_temperature
    return {"spins": 7, "states": 128, "ordered_quartets": 7**4,
            "mark_split_counts": categories, "distinct_block_edge_pairs": 16,
            "minimum_cross_block_mixed_response": min(cross), "passed": True}


def response_checks(t):
    tau = t**3/16
    updated = (t+tau)/(1+t*tau)
    laws = [Law(VERTICES, EDGES, ts) for ts in [
        [t]*8, [updated]*4+[t]*4, [t]*4+[updated]*4, [updated]*8]]
    packets = [law.source_packet(SOURCE) for law in laws]
    d0, dl, dr, df = [p["defect"] for p in packets]
    gain = df-d0
    separate_gain = dl+dr-2*d0
    nu = ((1+t*tau)**4/(1-tau*tau)**2
          *(1+updated**4)/(1+t**4))
    assert nu >= 1
    # lambda=atanh(tau)>=tau, and each block has the same exact nu.
    certificate = tau*sum(packets[0]["ell"], F(0))/nu**3
    assert gain >= separate_gain >= certificate > 0
    for e in range(4):
        assert packets[2]["ell"][e] >= packets[0]["ell"][e]
    for e in range(4,8):
        assert packets[1]["ell"][e] >= packets[0]["ell"][e]
    # In each block's own update the marked coefficient theorem pays nu^3.
    for e in range(8):
        assert packets[3]["ell"][e]*nu**3 >= packets[0]["ell"][e]
    g_expected = (t+t**3)/(1+t**4)
    assert all(g == g_expected for g in packets[0]["g"])
    # Exact single-pair-in-each-block corollary, including nonbridge pairs.
    tau_one = t**3
    one_t = (t+tau_one)/(1+t*tau_one)
    single_ts = [one_t if i in (0,4) else t for i in range(8)]
    single_gain = Law(VERTICES, EDGES, single_ts).source_packet(SOURCE)["defect"]-d0
    single_certificate = tau_one/(1+tau_one*g_expected)*(packets[0]["ell"][0]+packets[0]["ell"][4])
    assert single_gain >= single_certificate > 0
    return {"t": t, "virtual_transmission": tau,
            "local_normalized_partition_ratio": nu,
            "exact_full_gain": gain, "sum_separate_block_gains": separate_gain,
            "initial_local_normalizer_certificate": certificate,
            "cross_block_surplus": gain-separate_gain,
            "one_update_per_block_gain": single_gain,
            "one_update_per_block_initial_certificate": single_certificate,
            "all_response_transport_checks_passed": True}


def connected(vertices, edges):
    adj = {v: [] for v in vertices}
    for u,v in edges:
        adj[u].append(v); adj[v].append(u)
    seen, stack = set(), [next(iter(vertices))]
    while stack:
        x = stack.pop()
        if x in seen:
            continue
        seen.add(x); stack.extend(adj[x])
    return len(seen) == len(vertices)


def physical_geometry(cycles=64):
    bottom = set()
    prescribed_blocks = []
    for i in range(cycles):
        block = {(i,i,0),(i+1,i,0),(i,i+1,0),(i+1,i+1,0)}
        prescribed_blocks.append(block)
        bottom |= block
    vertices = set(product(range(cycles+1), range(cycles+1), range(2)))
    component = vertices-bottom
    edges = set()
    for x in vertices:
        for j in range(3):
            y = tuple(x[k]+int(j == k) for k in range(3))
            if y in vertices:
                edges.add(tuple(sorted((x,y))))
    bottom_edges = {e for e in edges if all(v in bottom for v in e)}
    component_edges = {e for e in edges if all(v in component for v in e)}
    assert len(vertices) == 2*(cycles+1)**2 and len(edges) == (cycles+1)*(5*cycles+1)
    assert len(bottom_edges) == 4*cycles
    assert connected(bottom,bottom_edges) and connected(component,component_edges)
    # The induced edges are exactly the m edge-disjoint four-cycles.
    covered = set()
    for block in prescribed_blocks:
        local = {e for e in bottom_edges if all(v in block for v in e)}
        assert len(local) == 4 and not (local & covered)
        covered |= local
    assert covered == bottom_edges
    for i, block in enumerate(prescribed_blocks):
        for j in range(i):
            intersection = block & prescribed_blocks[j]
            assert len(intersection) == int(i-j == 1)
    # Every selected pair lies on one retained original four-cycle.
    budgets = {}
    for u,v in bottom_edges:
        up = (u[0],u[1],1); vp = (v[0],v[1],1)
        path = [u,up,vp,v]
        for j,(x,y) in enumerate(zip(path,path[1:])):
            edge = tuple(sorted((x,y)))
            assert edge in edges
            budgets[edge] = budgets.get(edge,F(0)) + (F(1) if j == 1 else F(1,4))
    assert max(budgets.values()) == 1
    assert all(value <= 1 for value in budgets.values())
    return {"cycles": cycles, "original_box_shape": [cycles+1,cycles+1,2],
            "original_spins": len(vertices),
            "original_bonds": len(edges), "complement_spins": len(bottom),
            "component_spins": len(component),
            "connected_original_component": True, "connected_actual_complement": True,
            "final_biconnected_blocks": cycles, "selected_nonbridge_pairs": len(bottom_edges),
            "returns_per_cyclic_block": 4, "maximum_physical_edge_budget_in_units_beta": max(budgets.values()),
            "return_transmission_lower": "t^3/16", "large_spin_sum_evaluated": False}


g_upper = (UPPER+UPPER**3)/(1+UPPER**4)
tau_upper = UPPER**3/16
local_factor = ((1-tau_upper)/(1+tau_upper))**6
gain_per_cycle = 4*(LOWER**3/16)*16*(1-g_upper*g_upper)*local_factor
assert tau_upper == F(1,1024)
assert local_factor == F(1023,1025)**6
assert gain_per_cycle > F(1,32)
single_gain_per_cycle = LOWER**3/(1+UPPER**3*g_upper)*16*(1-g_upper*g_upper)
assert single_gain_per_cycle > F(1,8)

report = {
    "status": "PASS", "read_baseline": BASELINE,
    "date": "2026-10-30 (UTC)",
    "interval": [LOWER,UPPER],
    "articulation_factorization": articulation_check(),
    "cyclic_local_response_checks": [response_checks(t) for t in (LOWER,F(9,40),UPPER)],
    "physical_cactus": physical_geometry(),
    "full_interval_bounds": {"square_edge_correlation_upper": g_upper,
                             "block_local_normalizer_factor_lower": local_factor,
                             "gain_per_cycle": gain_per_cycle,
                             "simple_gain_per_cycle": F(1,32),
                             "one_return_per_cycle_gain": single_gain_per_cycle,
                             "one_return_per_cycle_simple_gain": F(1,8)},
    "scope": ["The final reduced support determines the articulation blocks; no actual complement bond is deleted.",
              "The marked CJN response and numerator coefficient results are inherited with the explicit private-leaf extension of RC12-RC13.",
              "The new theorem pays only each response's own cyclic block normalizer.",
              "The cactus has original-current support but no useful original-current probability lower bound.",
              "No all-scale Binder floor or original conformal-limit theorem is established."]
}
(HERE / "cyclic-block-return-certificate.json").write_text(json.dumps(encode(report),indent=2)+"\n")
print("PASS: 2401 repeated-mark articulation identities, 16 cross-block mixed signs,")
print("three exact cyclic transport experiments, 64-cycle original geometry, and uniform gain >m/32.")
