"""Exact independent four-site checks; optionally run the production sampler on this graph."""

import argparse
import csv
import itertools
import math
import os
import subprocess
import tempfile
from pathlib import Path
from statistics import mean, stdev


EDGES = ((0, 1), (1, 2), (2, 3), (3, 0))
BETA, K = 0.221654626, 1.7
WEIGHT = (.65, .35, .4, .6)
VERTICES = frozenset(range(4))
SIDE = (0, 0, 1, 1)
TANH = tuple(math.tanh(K * b) for b in WEIGHT)


def components(mask):
    groups = [{i} for i in VERTICES]
    for edge, (x, y) in enumerate(EDGES):
        if mask & (1 << edge):
            a, b = next(s for s in groups if x in s), next(s for s in groups if y in s)
            if a is not b:
                a.update(b)
                groups.remove(b)
    return groups


def odd_vertices(mask):
    odd = set()
    for e, ends in enumerate(EDGES):
        if mask & (1 << e):
            odd.symmetric_difference_update(ends)
    return odd


def endpoints_in_both(s):
    return len(s) == 2 and {SIDE[i] for i in s} == {0, 1}


def spins(vertices, k):
    sites = sorted(vertices)
    sums = [0.] * 5
    for signs in itertools.product((-1, 1), repeat=len(sites)):
        spin = dict(zip(sites, signs, strict=True))
        l, r = (sum(WEIGHT[i]*spin[i] for i in sites if SIDE[i] == a) for a in (0, 1))
        mass = math.exp(k*(l+r) + BETA*sum(spin[i]*spin[j] for i,j in EDGES if i in spin and j in spin))
        for i, val in enumerate((1, l, r, l*r, (l+r)**2)):
            sums[i] += mass*val
    return sums[0], [z/sums[0] for z in sums[1:]]


def field_polynomial(vertices):
    return spins(vertices, K)[0] / spins(vertices, 0)[0] / math.prod(math.cosh(K*WEIGHT[i]) for i in vertices)


def exact():
    _, (_, _, cross0, var0) = spins(VERTICES, 0)
    z_field, (l, r, cross, _) = spins(VERTICES, K)
    covariance = cross-l*r
    t = math.tanh(BETA)
    masks = range(1 << len(EDGES))
    bond_weight = [t**m.bit_count() for m in masks]
    vertices = [odd_vertices(m) for m in masks]
    pieces = [components(m) for m in masks]
    endpoint_weight = [math.prod(TANH[i] for i in v) for v in vertices]
    counts = [sum(endpoints_in_both(c & vertices[m]) for c in pieces[m]) for m in masks]
    raw = [e*b for e,b in zip(endpoint_weight, bond_weight, strict=True)]
    partition = sum(raw)
    prob = [v/partition for v in raw]
    p12 = sum(x*n for x,n in zip(prob, counts, strict=True))

    # Sum the ordinary field FK marginal and the conditional compatible parity samples.
    p_bond = -math.expm1(-2*BETA)
    from_fk = [0.]*len(prob)
    fk_partition = first_l = first_r = moment_lr = rb_count = capacity = 0.
    for omega in masks:
        edges = omega.bit_count()
        components_w = [[sum(WEIGHT[i] for i in c if SIDE[i] == a) for a in (0,1)] for c in pieces[omega]]
        w = p_bond**edges * (1-p_bond)**(len(EDGES)-edges)
        w *= math.prod(2*math.cosh(K*(left+right)) for left,right in components_w)
        fk_partition += w
        signs = [math.tanh(K*sum(pair)) for pair in components_w]
        ml = sum(t*q[0] for t,q in zip(signs,components_w,strict=True))
        mr = sum(t*q[1] for t,q in zip(signs,components_w,strict=True))
        first_l += w*ml
        first_r += w*mr
        moment_lr += w*(ml*mr + sum((1-t*t)*q[0]*q[1] for t,q in zip(signs,components_w,strict=True)))
        compatible = [m for m in masks if (m & ~omega) == 0]
        z = sum(endpoint_weight[m] for m in compatible)
        for m in compatible:
            weight = w*endpoint_weight[m]/z
            from_fk[m] += weight
            for c in pieces[omega]:
                mark_counts = [sum(SIDE[i] == a for i in c & vertices[m]) for a in (0,1)]
                capacity += weight * min(mark_counts)
                if len(vertices[m] & c) > 2:
                    rb_count += weight*sum(endpoints_in_both(block & vertices[m]) for block in pieces[m] if block <= c)
        for c, (left,right) in zip(pieces[omega],components_w,strict=True):
            pair = [sum(TANH[i] for i in c if SIDE[i] == a) for a in (0,1)]
            rb_count += w*pair[0]*pair[1]*math.prod(math.cosh(K*WEIGHT[i]) for i in c)/math.cosh(K*(left+right))
    assert max(abs(x/fk_partition-y) for x,y in zip(from_fk,prob,strict=True)) < 1e-12
    assert abs(rb_count/fk_partition-p12) < 1e-12 and p12 <= capacity / fk_partition
    assert abs(moment_lr/fk_partition-first_l*first_r/fk_partition**2-covariance) < 1e-12

    # Enumerate all two-current physical edge states. Integrate multiplicities
    # analytically on each edge: zero, positive odd, positive even.
    current = []
    for states in itertools.product(range(3), repeat=len(EDGES)):
        occupied = sum(1 << i for i,s in enumerate(states) if s)
        odd = odd_vertices(sum(1 << i for i,s in enumerate(states) if s == 1))
        mass = math.prod((1.,math.sinh(BETA),math.cosh(BETA)-1)[s] for s in states)
        ghost_weight = [math.sinh(K*b) if i in odd else math.cosh(K*b) for i,b in enumerate(WEIGHT)]
        ghost_minimum = [(K*b if i in odd else 1.) / ghost_weight[i] for i,b in enumerate(WEIGHT)]
        current.append((occupied, odd, mass * math.prod(ghost_weight), ghost_minimum))
    normalizer = sum(c[2] for c in current)
    n12 = 0.
    for occ1, odd1, mass1, min1 in current:
        for occ2, odd2, mass2, min2 in current:
            for c in pieces[occ1 | occ2]:
                if endpoints_in_both(c & odd1) and not c & odd2:
                    n12 += (mass1/normalizer)*(mass2/normalizer)*math.prod(min1[i]*min2[i] for i in c)
    assert abs(n12-K*K*covariance) < 1e-12

    # Complete zero-field sourced parity record and the deleted-domain formula (2a).
    z_even = sum(b for b,v in zip(bond_weight,vertices,strict=True) if not v)
    full = field_polynomial(VERTICES)
    mass = native = ceiling = log_weight = 0.
    for m in masks:
        if not endpoints_in_both(vertices[m]):
            continue
        x,y = vertices[m]
        source_mass = WEIGHT[x]*WEIGHT[y]*bond_weight[m]/(z_even*cross0)
        rest = VERTICES-next(c for c in pieces[m] if x in c)
        ends = TANH[x]*TANH[y]/(K*K*WEIGHT[x]*WEIGHT[y])
        survival = ends*field_polynomial(rest)/full
        mass += source_mass
        native += source_mass*survival
        ceiling += source_mass*ends
        log_weight += source_mass*math.log(survival)
    assert abs(mass-1) < 1e-12 and abs(native-p12/(K*K*cross0)) < 1e-12
    assert covariance/cross0 <= native <= ceiling <= 1 and math.exp(log_weight) <= native
    assert (spins(VERTICES,0)[0]/z_field)**2 <= covariance/cross0
    print(f"exact: c12={cross0:.9f}, E[P12]={p12:.9f}, E[N12]={n12:.9f}, "
          f"cov/c12={covariance/cross0:.9f}, native={native:.9f}, "
          f"Jensen={math.exp(log_weight):.9f}, endpoint={ceiling:.9f}, "
          f"FK cap={capacity/(fk_partition*K*K*cross0):.9f}")
    return dict(parity=p12, cov=covariance, raw=p12, zero=var0, capacity=capacity/fk_partition)


def compare_sampler(target):
    with tempfile.TemporaryDirectory(prefix="ising-square-") as tmp:
        executable = Path(tmp) / "sample"
        subprocess.run([os.environ.get("CXX","c++"), "-O3", "-std=c++20",
                        str(Path(__file__).with_name("parity-diagnostic.cpp")), "-o", str(executable)], check=True)
        values = {key: [] for key in target}
        for chain in range(12):
            def observe(mode, seed):
                run = subprocess.run([str(executable),mode,"0","0",str(seed),"128","1","65536",str(K)],
                                     capture_output=True,text=True,check=True)
                return list(map(float,next(csv.reader(run.stdout.splitlines()))))
            z = observe("zero", 522000+chain)
            a = observe("field", 523000+chain)
            values["zero"].append(z[3])
            values["parity"].append(a[8]+a[9])
            values["raw"].append(a[10])
            values["capacity"].append(a[8]+a[11])
            values["cov"].append(a[6]-a[4]*a[5])
        for key, obs in values.items():
            se = stdev(obs)/math.sqrt(len(obs))
            print(f"square sampler {key}: {mean(obs):.7f} ± {se:.7f}, exact {target[key]:.7f}")
            assert abs(mean(obs)-target[key]) < 6*se


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample", action="store_true")
    options = parser.parse_args()
    result = exact()
    if options.sample:
        compare_sampler(result)
