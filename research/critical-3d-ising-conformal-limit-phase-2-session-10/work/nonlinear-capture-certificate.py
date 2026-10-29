#!/usr/bin/env python3
"""Exact new cubic-generator capture witness on an original 2x2x3 prism.

No old partition sum is imported or repeated.  The trial is fixed rational
data; its preliminary floating-point search is not part of the proof.
Run with: uv run --offline --no-project python work/nonlinear-capture-certificate.py
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, prod
from pathlib import Path
import json
import time


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(*ps):
    q = [0] * max(map(len, ps))
    for p in ps:
        for i, a in enumerate(p):
            q[i] += a
    return trim(q)


def scale(p, a):
    return trim([a * x for x in p])


def mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                out[i + j] += a * b
    return trim(out)


def ev(p, x):
    y = 0
    for c in reversed(p):
        y = y * x + c
    return y


def bernstein(p, lo, hi, degree=None):
    """Exact Bernstein coefficients of p(lo+(hi-lo)x), 0<=x<=1."""
    n = max(len(p) - 1, degree or 0)
    d = hi - lo
    power = [sum(F(p[k]) * comb(k, j) * lo ** (k-j) * d ** j
                 for k in range(j, len(p))) for j in range(n + 1)]
    return [sum(power[j] * F(comb(i, j), comb(n, j))
                for j in range(i + 1)) for i in range(n + 1)]


def strf(x):
    return str(F(x))


def run():
    started = time.monotonic()
    vertices = sorted(product(range(2), range(2), range(3)),
                      key=lambda v: (v[2], v[1], v[0]))
    index = {v: i for i, v in enumerate(vertices)}
    edges = [(i, j) for i, v in enumerate(vertices)
             for j, w in enumerate(vertices)
             if i < j and sum(abs(a-b) for a, b in zip(v, w)) == 1]
    neighbors = [[j if i == k else i for i, j in edges if k in (i, j)]
                 for k in range(12)]
    assert len(edges) == 20
    assert [len(n) for n in neighbors] == [3]*4 + [4]*4 + [3]*4
    domain, source = list(range(8)), list(range(4))

    symmetries = []
    for swap, flipx, flipy in product(range(2), repeat=3):
        permutation = {}
        for i in domain:
            x, y, z = vertices[i]
            if swap:
                x, y = y, x
            permutation[i] = index[(1-x if flipx else x,
                                    1-y if flipy else y, z)]
        symmetries.append(permutation)

    def canonical(mark):
        return min(tuple(sorted(p[i] for i in mark)) for p in symmetries)

    orbits = {}
    for k in (1, 3):
        for mark in combinations(domain, k):
            orbits.setdefault(canonical(mark), []).append(mark)
    keys, basis = list(orbits), list(orbits.values())
    assert len(basis) == 12
    assert [len(o) for o in basis] == [4, 4, 4, 8, 8, 4, 4, 8, 4, 4, 8, 4]

    # Integer coefficients, denominator 10^6, at t=1/5, 9/40, 1/4.
    # These merely define the quadratic trial; no optimality is asserted.
    minus = [1727369, 496235, -706, -738, -987, -1332,
             -8821, -578, -545, -2632, -922, -594]
    middle = [1895849, 632462, -1228, -1302, -1799, -2345,
              -13664, -1124, -1081, -4718, -1701, -1165]
    plus = [2092432, 796148, -2024, -2181, -3118, -3935,
            -20494, -2040, -2006, -8027, -2984, -2128]
    trial_denominator = 2000000
    xpoly = [-9, 40]
    coeff = [add([2*b], scale(xpoly, c-a),
                 scale(mul(xpoly, xpoly), c+a-2*b))
             for a, b, c in zip(minus, middle, plus)]
    for i in range(12):
        assert ev(coeff[i], F(1, 5)) == 2*minus[i]
        assert ev(coeff[i], F(9, 40)) == 2*middle[i]
        assert ev(coeff[i], F(1, 4)) == 2*plus[i]

    q2, q3, q4 = [1, 0, 1], [1, 0, 3], [1, 0, 6, 0, 1]
    denominator = mul(mul(q2, q3), q4)
    numerator = {
        0: [0],
        1: mul([0, 1], denominator),
        2: mul([0, 2], mul(q3, q4)),
        3: mul([0, 3, 0, 1], mul(q2, q4)),
        4: mul([0, 4, 0, 4], mul(q2, q3)),
    }
    # Verify all allowed heat-bath values algebraically by the tanh addition
    # formula: tanh(h atanh t)=[(1+t)^h-(1-t)^h]/[(1+t)^h+(1-t)^h].
    for h in range(1, 5):
        aa = [comb(h, k) * (1-(-1)**k) for k in range(h+1)]
        bb = [comb(h, k) * (1+(-1)**k) for k in range(h+1)]
        assert mul(numerator[h], bb) == mul(denominator, aa)

    dn2 = mul(denominator, denominator)
    # Group by the number of disagreeing edges.  The original physical
    # weight is (1+t)^(20-k) (1-t)^k; all cosh factors cancel.
    grouped_objective = [[0] for _ in range(21)]
    grouped_s2 = [0]*21
    grouped_z = [0]*21
    endpoint = F(1, 4)
    local_den = 1
    g_at = {}
    for h in range(-4, 5):
        value = ev(numerator[abs(h)], endpoint)/ev(denominator, endpoint)
        if h < 0:
            value = -value
        g_at[h] = value
        local_den = local_den*value.denominator//gcd(local_den, value.denominator)
    gn = {h: int(v*local_den) for h, v in g_at.items()}
    linear_gram = [[0, 0], [0, 0]]
    linear_cross = [0, 0]
    z_at = s2_at = trial_f2_at = trial_sf_at = 0
    records = {}
    for spins in product((-1, 1), repeat=12):
        bad = sum(spins[i] != spins[j] for i, j in edges)
        S = sum(spins[i] for i in source)
        grouped_s2[bad] += S*S
        grouped_z[bad] += 1
        fields = [sum(spins[j] for j in neighbors[i]) for i in domain]
        fn = [0]
        for cp, orbit in zip(coeff, basis):
            constant = 0
            signed_counts = [0]*5
            for mark in orbit:
                monomial = prod(spins[i] for i in mark)
                constant += len(mark)*monomial
                for i in mark:
                    h = fields[i]
                    if h:
                        signed_counts[abs(h)] -= monomial*spins[i]*(1 if h > 0 else -1)
            residual = add(scale(denominator, constant),
                           *(scale(numerator[h], signed_counts[h]) for h in range(1, 5)))
            fn = add(fn, mul(cp, residual))
        objective = add(
            scale(mul(fn, denominator), 72*trial_denominator*S),
            scale(mul(fn, fn), -36),
            scale(dn2, -35*trial_denominator**2*S*S))
        grouped_objective[bad] = add(grouped_objective[bad], objective)

        # Endpoint data in integer weights, with full physical exterior law.
        W = 5**(20-bad)*3**bad
        z_at += W
        s2_at += W*S*S
        Fnum = ev(fn, endpoint)
        trial_sf_at += W*S*Fnum
        trial_f2_at += W*Fnum*Fnum
        lf = [sum(local_den*spins[i]-gn[fields[i]] for i in layer)
              for layer in (range(4), range(4, 8))]
        for i in range(2):
            linear_cross[i] += W*S*lf[i]
            for j in range(2):
                linear_gram[i][j] += W*lf[i]*lf[j]
        tau = spins[8:]
        rz, rm = records.get(tau, (0, 0))
        records[tau] = (rz+W, rm+W*S)

    physical_weight = []
    for k in range(21):
        physical_weight.append(mul([comb(20-k, j) for j in range(21-k)],
                                   [(-1)**j*comb(k, j) for j in range(k+1)]))
    P = add(*(mul(physical_weight[k], grouped_objective[k]) for k in range(21)))
    Z = add(*(scale(physical_weight[k], grouped_z[k]) for k in range(21)))
    ZS2 = add(*(scale(physical_weight[k], grouped_s2[k]) for k in range(21)))
    Q = scale(mul(dn2, ZS2), 36*trial_denominator**2)
    assert ev(Z, endpoint)*4**20 == z_at
    assert ev(ZS2, endpoint)*4**20 == s2_at
    assert ev(P, endpoint) > 0

    # P/Q = [E(2SF-F^2)-(35/36) E(S^2)] / E(S^2).
    margin = F(1, 2000)
    target = add(P, scale(Q, -margin))
    degree = len(target)-1
    lo, hi = F(101, 500), F(1, 4)
    certificate = bernstein(target, lo, hi)
    assert all(x > 0 for x in certificate)
    bbq = bernstein(Q, lo, hi, degree=degree)
    assert all(x > 0 for x in bbq)
    extra_margin = min(b/q for b, q in zip(certificate, bbq))
    assert extra_margin > 0

    # The two layer sums exhaust the optimal linear trial after averaging
    # over the square symmetry group; convexity of E(F^2) proves this.
    h00, h01, h11 = linear_gram[0][0], linear_gram[0][1], linear_gram[1][1]
    c0, c1 = linear_cross
    determinant = h00*h11-h01*h01
    assert h00 > 0 and determinant > 0
    linear_captured_fraction = F(c0*c0*h11 - 2*c0*c1*h01 + c1*c1*h00,
                                 determinant*s2_at)
    linear_residual = 1-linear_captured_fraction
    assert linear_residual > F(1, 36)
    assert linear_residual > F(29, 1000)
    actual_predictable_fraction = sum(F(rm*rm, rz) for rz, rm in records.values())/s2_at
    fden_at = trial_denominator*ev(denominator, endpoint)
    cubic_captured_fraction = (2*trial_sf_at/fden_at-trial_f2_at/fden_at**2)/s2_at
    cubic_residual = 1-cubic_captured_fraction
    assert actual_predictable_fraction <= cubic_residual < F(1, 36)-margin
    assert ev(P, endpoint)/ev(Q, endpoint) == F(1, 36)-cubic_residual

    report = {
        "status": "PASS",
        "scope": "Original finite free 2x2x3 nearest-neighbor prism; no infinite-state or growing-scale claim.",
        "vertices": vertices,
        "edges": edges,
        "interior": domain,
        "source": source,
        "exterior": list(range(8, 12)),
        "coupling_interval": [strf(lo), strf(hi)],
        "states": 4096,
        "trial_orbits": [dict(representative=k, size=len(o), monomials=o,
                               numerator_polynomial=p)
                         for k, o, p in zip(keys, basis, coeff)],
        "trial_denominator": trial_denominator,
        "heatbath_common_denominator": denominator,
        "objective_polynomial": P,
        "source_variance_scaled_polynomial": Q,
        "partition_polynomial": Z,
        "source_second_moment_numerator": ZS2,
        "strict_capture_rho": "1/36",
        "certified_extra_captured_fraction": strf(margin),
        "stronger_predictability_bound": strf(F(1, 36)-margin),
        "bernstein_degree": degree,
        "bernstein_coefficients": list(map(strf, certificate)),
        "bernstein_minimum": strf(min(certificate)),
        "additional_normalized_margin": strf(extra_margin),
        "endpoint": {
            "t": "1/4",
            "partition_integer": z_at,
            "source_second_moment_integer": s2_at,
            "linear_local_denominator": local_den,
            "linear_gram_integer": linear_gram,
            "linear_cross_integer": linear_cross,
            "linear_gram_determinant": determinant,
            "optimal_linear_residual_fraction": strf(linear_residual),
            "optimal_linear_residual_decimal": float(linear_residual),
            "cubic_trial_residual_fraction": strf(cubic_residual),
            "cubic_trial_residual_decimal": float(cubic_residual),
            "actual_predictable_fraction": strf(actual_predictable_fraction),
            "actual_predictable_decimal": float(actual_predictable_fraction),
            "physical_exterior_record_weights_and_source_sums": {
                "".join("+" if v == 1 else "-" for v in tau): [rz, rm]
                for tau, (rz, rm) in records.items()
            },
        },
        "elapsed_seconds": round(time.monotonic()-started, 3),
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps({"status": report["status"],
                      "coupling_interval": report["coupling_interval"],
                      "stronger_predictability_bound": report["stronger_predictability_bound"],
                      "bernstein_degree": degree,
                      "endpoint_linear_residual": float(linear_residual),
                      "endpoint_cubic_residual": float(cubic_residual),
                      "endpoint_actual_predictable": float(actual_predictable_fraction),
                      "elapsed_seconds": report["elapsed_seconds"]}, indent=2))


if __name__ == "__main__":
    run()
