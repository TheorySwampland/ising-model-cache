#!/usr/bin/env python3
"""New exact finite free-cube surface Perron certificates.

An integer slice transfer evaluates only the three boundary-orbit source
second moments.  Interlayer transfer is a tensor product of two-by-two
matrices, applied by butterfly operations; no 2^(n^3) enumeration is used.
For n=2,3,4 the number of boundary coordinates labels the exact cubic
symmetry orbits.  A positive rational vector pays the Perron upper bound
by exact integer/rational arithmetic.  Floating point is used only to
choose that vector, never to decide a certificate sign.

The analytic transfer to arbitrary-field conditional covariances is FR2--FR6.
This script does not prove a growing-scale surface estimate or certify
the conjectured conformal limit.  No existing checker is invoked.
"""

from __future__ import annotations

import argparse
import json
import time
from fractions import Fraction as F
from pathlib import Path


def exact(x):
    x = F(x)
    return {"fraction": str(x), "decimal_display": float(x)}


def ceiling_fraction(x, denominator):
    x = F(x)
    return F((x.numerator*denominator+x.denominator-1)//x.denominator,
             denominator)


def atanh_enclosure(t, order=12):
    lower = sum(t**(2*k+1)/F(2*k+1) for k in range(order))
    upper = lower+t**(2*order+1)/(F(2*order+1)*(1-t*t))
    return lower, upper


def boundary_type(x, y, z, n):
    return sum(c in (0, n-1) for c in (x, y, z))


def tensor_transfer(channels, nbits, aligned, opposed):
    """Apply the original vertical bonds exactly, one bit at a time."""
    size = 1 << nbits
    for bit in range(nbits):
        step = 1 << bit
        for values in channels:
            for base in range(0, size, 2*step):
                end = base+step
                for i in range(base, end):
                    j = i+step
                    a, b = values[i], values[j]
                    values[i] = aligned*a+opposed*b
                    values[j] = opposed*a+aligned*b


def cube_moments(n, transmission):
    if n not in (2, 3, 4):
        raise ValueError("The three boundary-coordinate orbits are exact only for n=2,3,4 here")
    a, b = transmission.numerator, transmission.denominator
    aligned, opposed = b+a, b-a
    assert opposed > 0
    nbits, size = n*n, 1 << (n*n)
    types = [k for k in (1, 2, 3)
             if any(boundary_type(x, y, z, n) == k
                    for x in range(n) for y in range(n) for z in range(n))]
    counts = [sum(boundary_type(x, y, z, n) == k
                  for x in range(n) for y in range(n) for z in range(n)) for k in types]
    p = len(types)
    pairs = [(i, j) for i in range(p) for j in range(i, p)]
    channels = [[1]*size]+[[0]*size for _ in range(p+len(pairs))]
    horizontal_mask = sum(1 << (x*n+y) for x in range(n) for y in range(n-1))
    vertical_mask = (1 << (n*(n-1)))-1
    edge_count = 2*n*(n-1)
    plane_weights = []
    for state in range(size):
        disagree = (((state ^ (state >> 1)) & horizontal_mask).bit_count()
                    + ((state ^ (state >> n)) & vertical_mask).bit_count())
        plane_weights.append(aligned**(edge_count-disagree)*opposed**disagree)

    for z in range(n):
        if z:
            tensor_transfer(channels, nbits, aligned, opposed)
        masks = [sum(1 << (x*n+y) for x in range(n) for y in range(n)
                     if boundary_type(x, y, z, n) == k) for k in types]
        mask_counts = [mask.bit_count() for mask in masks]
        for state, weight in enumerate(plane_weights):
            zeroth = channels[0][state]
            first = [channels[1+i][state] for i in range(p)]
            source = [2*(state & masks[i]).bit_count()-mask_counts[i] for i in range(p)]
            for k, (i, j) in enumerate(pairs):
                channels[1+p+k][state] = weight*(
                    channels[1+p+k][state]+source[i]*first[j]
                    +source[j]*first[i]+source[i]*source[j]*zeroth)
            for i in range(p):
                channels[1+i][state] = weight*(first[i]+source[i]*zeroth)
            channels[0][state] = weight*zeroth

    totals = [sum(values) for values in channels]
    assert all(value == 0 for value in totals[1:1+p])
    partition = totals[0]
    second = [[0]*p for _ in range(p)]
    for k, (i, j) in enumerate(pairs):
        second[i][j] = second[j][i] = totals[1+p+k]
    assert partition > 0 and all(x > 0 for row in second for x in row)
    # Each physical spin in orbit j has j face occurrences.
    quotient = [[F(types[j]*second[i][j], counts[i]*partition)
                 for j in range(p)] for i in range(p)]
    occurrence_counts = [types[i]*counts[i] for i in range(p)]
    assert sum(occurrence_counts) == 6*n*n
    assert all(occurrence_counts[i]*quotient[i][j]
               == occurrence_counts[j]*quotient[j][i]
               for i in range(p) for j in range(p))
    return types, counts, partition, second, quotient


def perron_certificate(n, transmission, types, counts, partition, second, quotient):
    p = len(types)
    # This float iteration is merely a discovery aid.  Acceptance below
    # uses the retained integer vector and exact row inequalities only.
    vector = [1.0]*p
    for _ in range(60):
        product = [sum(float(quotient[i][j])*vector[j] for j in range(p))
                   for i in range(p)]
        pivot = min(product)
        vector = [x/pivot for x in product]
    integers = [max(1, round(x*10**6)) for x in vector]
    ratios = [sum(quotient[i][j]*integers[j] for j in range(p))/integers[i]
              for i in range(p)]
    lower, upper = min(ratios), max(ratios)
    r = ceiling_fraction(upper/n, 1000)
    slacks = [n*r*integers[i]
              -sum(quotient[i][j]*integers[j] for j in range(p)) for i in range(p)]
    assert all(x > 0 for x in slacks)
    beta_lower, beta_upper = atanh_enclosure(transmission)
    normalized_upper = ceiling_fraction(beta_upper**2*r, 10000)
    assert normalized_upper >= beta_upper**2*upper/n
    occurrence_counts = [types[i]*counts[i] for i in range(p)]
    extra = {}
    if transmission == F(1, 4) and n in (3, 4):
        simple_bound = {3: F(1073, 1000), 4: F(13, 10)}[n]
        simple_margin = transmission*lower/2-simple_bound
        assert simple_margin > 0
        extra = {"simple_three_face_feedback_strict_lower": str(simple_bound),
                 "simple_three_face_feedback_margin": exact(simple_margin)}
    return {
        "side": n,
        "spins": n**3,
        "bonds": 3*n*n*(n-1),
        "transmission": str(transmission),
        "boundary_coordinate_types": types,
        "physical_orbit_counts": counts,
        "face_occurrence_orbit_counts": occurrence_counts,
        "partition_integer": str(partition),
        "second_moment_numerators": [[str(x) for x in row] for row in second],
        "positive_integer_perron_vector": integers,
        "row_ratio_interval": {"lower": exact(lower), "upper": exact(upper)},
        "lambda_max_over_side_upper": str(r),
        "exact_row_slacks": [str(x) for x in slacks],
        "beta_enclosure": {"lower": str(beta_lower), "upper": str(beta_upper)},
        "normalized_covariance_operator_upper": str(normalized_upper),
        "normalized_covariance_extremum_lower_at_this_t": exact(beta_lower**2*lower/n),
        "crude_gluing_beta_lambda_lower": exact(beta_lower*lower),
        "three_face_gluing_feedback_lower_at_this_t": exact(beta_lower*lower/2),
        "three_face_resolvent_endpoint_rejected": beta_lower*lower/2 > 1,
        **extra,
        "scope": (
            "Upper bounds transfer to every original conditional cube covariance "
            "at any beta with tanh(beta)<=this transmission. The lower bounds "
            "are only for the all-field supremum at this specified transmission. "
            "No lower bound for every field and no all-scale induction is claimed."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", type=int, nargs="+", default=[2, 3, 4])
    parser.add_argument("--transmissions", nargs="+", default=["1/4"])
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    results = []
    for value in args.transmissions:
        transmission = F(value)
        for n in args.sides:
            started = time.monotonic()
            result = perron_certificate(n, transmission, *cube_moments(n, transmission))
            results.append(result)
            print(f"PASS n={n}, t={transmission}: lambda/n <= "
                  f"{result['lambda_max_over_side_upper']}; "
                  f"conditional covariance op <= {result['normalized_covariance_operator_upper']}; "
                  f"{time.monotonic()-started:.2f}s", flush=True)
            # Preserve each completed new calculation if a larger transfer
            # is interrupted.  These are proof data, not floating logs.
            report = {
                "status": "PASS",
                "scope": "Exact new finite free-cube orbit moments and rational Perron certificates.",
                "method": "Integer slice transfer with tensor-product vertical bonds and quadratic source jets",
                "analytic_inputs_not_reproved": [
                    "Cube-symmetry Perron reduction for n=2,3,4",
                    "DSS arbitrary-field covariance domination, FR2--FR6",
                    "GKS coupling monotonicity, FR20--FR22",
                ],
                "all_scale_surface_estimate_proved": False,
                "results": results,
            }
            args.output.write_text(json.dumps(report, indent=2)+"\n")


if __name__ == "__main__":
    main()
