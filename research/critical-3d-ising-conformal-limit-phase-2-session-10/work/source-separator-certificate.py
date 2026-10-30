#!/usr/bin/env python3
"""New actual-boundary source checks and exact Riesz profile geometry.

This does not run any previous checker. The source obstruction is proved
in source-separator-capture.md; the Riesz conclusions remain conditional
on the requested two-point moment limit.
"""

from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
BASELINE = "be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1"


def encode(value):
    if isinstance(value, F):
        return {"exact": str(value), "decimal": float(value)}
    if isinstance(value, dict):
        return {key: encode(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [encode(item) for item in value]
    return value


def gaussian_sheet_interval(alpha):
    """Rational enclosure of 2 H(alpha)^2 / B(1-alpha/2,1/2).

    B(q,1/2) = sum_n binom(2n,n)/(4^n(n+q)).
    For N=257 its omitted tail is <=2/sqrt(N-1)=1/8,
    using binom(2n,n)/4^n <=1/sqrt(n+1) and an integral bound.
    H = sum_n (alpha/2)_n/[n! (2n+1) 2^n]. Its tail is bounded
    by a geometric series because 0<alpha/2<1.
    """
    p = alpha/2
    q = 1-p
    assert 0 < p < 1 and q > 0
    beta_partial = F(0)
    b = F(1)
    for n in range(257):
        assert b*b*(n+1) <= 1
        beta_partial += b/(n+q)
        b *= F(2*n+1, 2*n+2)
    beta_lower, beta_upper = beta_partial, beta_partial+F(1, 8)
    h_partial = F(0)
    pochhammer = F(1)
    for n in range(32):
        assert 0 < pochhammer <= 1
        h_partial += pochhammer/F((2*n+1)*2**n)
        pochhammer *= (p+n)/(n+1)
    h_lower = h_partial
    h_upper = h_partial+F(1, 2**31*65)
    lower = 2*h_lower*h_lower/beta_upper
    upper = 2*h_upper*h_upper/beta_lower
    assert 0 < lower < upper < 1
    if alpha <= F(3, 2):
        assert lower > F(7, 16)
    return {"alpha": alpha, "beta_series_terms": 257,
            "beta_tail_upper": F(1, 8), "H_series_terms": 32,
            "H_tail_upper": F(1, 2**31*65),
            "source_sheet_squared_correlation": [lower, upper]}


STATES = list(product((-1, 1), repeat=4))
COORDS = [(0, 0, 0), (0, 1, 0), (1, 0, 0), (1, 1, 0)]
EDGES = [(0, 1), (2, 3), (0, 2), (1, 3)]
GROUP_A_RETAINED = [[i for i, s in enumerate(STATES) if s[:2] == pair]
                    for pair in product((-1, 1), repeat=2)]
GROUP_B_RETAINED = [[i for i, s in enumerate(STATES) if s[2:] == pair]
                    for pair in product((-1, 1), repeat=2)]


def square_actual_exteriors():
    # Each corner has four distinct neighbours outside this actual
    # square in Z^3; no exterior neighbour is shared by two corners.
    outside = []
    for site in COORDS:
        neighbours = []
        for axis in range(3):
            for sign in (-1, 1):
                target = list(site)
                target[axis] += sign
                target = tuple(target)
                if target not in COORDS:
                    neighbours.append(target)
        assert len(neighbours) == 4
        outside.extend(neighbours)
    assert len(outside) == len(set(outside)) == 16
    t = F(9, 40)
    p, q = t.numerator, t.denominator
    classes = assignments = jensen_checks = strict_jensen = 0
    variational_checks = nonzero_variational_bounds = 0
    representative = []
    for fields in product((-4, -2, 0, 2, 4), repeat=4):
        multiplicity = 1
        for field in fields:
            multiplicity *= comb(4, (field+4)//2)
        assignments += multiplicity
        weights = []
        for state in STATES:
            weight = 1
            for i, j in EDGES:
                weight *= q+p*state[i]*state[j]
            for spin, field in zip(state, fields):
                weight *= (q+p*spin)**((field+4)//2)
                weight *= (q-p*spin)**((4-field)//2)
            weights.append(weight)
        partition = sum(weights)

        def expectation(values):
            return sum((w*x for w, x in zip(weights, values)), F(0))/partition

        def inner(first, second):
            return expectation([x*y for x, y in zip(first, second)])

        def centered(values):
            mean = expectation(values)
            return [x-mean for x in values]

        def projection(values, retained_groups):
            out = [F(0)]*len(STATES)
            for indices in retained_groups:
                normalizer = sum(weights[i] for i in indices)
                average = sum((weights[i]*values[i] for i in indices), F(0))/normalizer
                for i in indices:
                    out[i] = average
            return out

        def sweep(values):
            # First resample A (retain B), then resample B (retain A).
            return projection(projection(values, GROUP_B_RETAINED), GROUP_A_RETAINED)

        U = centered([F(s[0]+s[1]) for s in STATES])
        V = centered([F(s[2]+s[3]) for s in STATES])
        S = [u/F(10)+v for u, v in zip(U, V)]
        vnorm, unorm, snorm = inner(V, V), inner(U, U), inner(S, S)
        cross, source_cross = inner(U, V), inner(S, V)
        difference = [u-v for u, v in zip(U, V)]
        contrast = inner(difference, difference)
        FV = projection(V, GROUP_A_RETAINED)
        retained = inner(FV, FV)
        deficit = vnorm-retained
        assert vnorm > 0 and unorm > 0 and snorm > 0
        assert source_cross > 0 and cross >= 0
        assert 0 <= deficit <= contrast
        assert deficit*unorm <= vnorm*unorm-cross*cross
        current_v, current_s = V, S
        ratios = []
        for k in range(1, 4):
            current_v, current_s = sweep(current_v), sweep(current_s)
            residual_v, residual_s = inner(current_v, current_v), inner(current_s, current_s)
            m = 2*k-1
            left, right = residual_v*vnorm**(m-1), retained**m
            assert left >= right
            jensen_checks += 1
            strict_jensen += left > right
            # Source bound: sqrt(R V)+sqrt(s m deficit) >= Cov(S,V).
            # Check the equivalent rational inequality, without roots.
            X, Y, A2 = residual_s*vnorm, snorm*m*deficit, source_cross**2
            assert A2 <= X+Y or (A2-X-Y)**2 <= 4*X*Y
            variational_checks += 1
            nonzero_variational_bounds += A2 > Y
            ratios.append({"sweeps": k, "V_residual_ratio": residual_v/vnorm,
                           "V_Jensen_lower": (retained/vnorm)**m,
                           "positive_source_residual_ratio": residual_s/snorm})
        if fields in ((0, 0, 0, 0), (4, 4, 4, 4), (4, -4, 4, -4), (4, 4, -4, -4)):
            representative.append({"exterior_neighbour_spin_sums": fields,
                                   "multiplicity": multiplicity,
                                   "normalized_witness_energy": deficit/vnorm,
                                   "normalized_raw_contrast": contrast/vnorm,
                                   "source_witness_squared_correlation": source_cross**2/(snorm*vnorm),
                                   "sweep_results": ratios})
        classes += 1
    assert classes == 625 and assignments == 2**16
    assert jensen_checks == variational_checks == 1875
    assert strict_jensen > 0 and nonzero_variational_bounds > 0
    return {"coupling_t": t, "spins": 4, "internal_bonds": EDGES,
            "distinct_actual_exterior_neighbours": 16,
            "actual_boundary_field_classes": classes,
            "actual_exterior_spin_assignments_represented": assignments,
            "positive_source": "S=(sigma_0+sigma_1)/10+sigma_2+sigma_3, conditionally centered",
            "paired_witnesses": "U=sigma_0+sigma_1; V=sigma_2+sigma_3, conditionally centered",
            "source_variational_checks": variational_checks,
            "nonzero_source_variational_lower_bounds": nonzero_variational_bounds,
            "witness_source_Jensen_checks": jensen_checks,
            "strict_witness_source_Jensen_checks": strict_jensen,
            "representative_actual_boundaries": representative}


def sharpened_profile_bound():
    # Analytic inputs, proved in SSC33--SSC34:
    # H_alpha>=pi/(2 sqrt(2)); B(q,1/2)<=pi(1+1/sqrt(2)).
    # The following exact rational comparisons reduce their ratio
    # to a strict floor 7/16, using the elementary bound pi>3.
    assert F(5, 7)**2 > F(1, 2)
    assert F(3, 4)/(1+F(5, 7)) == F(7, 16)
    assert F(1, 3) < F(5, 12) < F(7, 16)
    return {
        "uniform_strict_residual_floor": F(7, 16),
        "uniform_analytic_residual_lower": "pi/[4(1+1/sqrt(2))]",
        "uniform_floor_proof": "H_alpha>=H_1=pi/(2sqrt(2)); Beta(1-alpha/2,1/2)<=Beta(1/4,1/2)<=pi(1+1/sqrt(2)) by the convex endpoint chord; pi>3 and 1/sqrt(2)<5/7 give strict floor 7/16",
        "compact_profile_statement": "For every fixed theta<7/16, a fixed sufficiently large smooth radial truncation of the Gaussian source and sheet profiles has squared overlap greater than theta uniformly for alpha in [1,3/2]; it is a different profile.",
        "example_compact_threshold_above_one_third": F(5, 12),
        "new_rational_comparisons": {
            "inverse_sqrt_two_upper_squared": F(5, 7)**2,
            "one_half": F(1, 2),
            "substituted_ratio": F(3, 4)/(1+F(5, 7)),
        },
    }


if sys.argv[1:] == ["--profile-bound-only"]:
    report_path = HERE / "source-separator-certificate.json"
    saved = json.loads(report_path.read_text())
    assert saved["status"] == "PASS"
    saved["date"] = "2026-10-29 (America/Los_Angeles)"
    saved["conditional_Riesz_profile_geometry"].update(encode(sharpened_profile_bound()))
    saved["analytic_profile_sharpening"] = {
        "status": "PASS",
        "mode": "new rational comparison and analytic profile-bound metadata only",
        "previous_boundary_field_calculations_rerun": False,
        "previous_profile_series_calculations_rerun": False,
    }
    report_path.write_text(json.dumps(saved, indent=2)+"\n")
    print("PASS: new analytic profile floor >7/16 and compact threshold 5/12>1/3;")
    print("saved boundary-field and profile-series calculations preserved without rerunning.")
    raise SystemExit(0)


data = {
    "status": "PASS",
    "date": "2026-10-29 (America/Los_Angeles)",
    "read_baseline": BASELINE,
    "new_actual_boundary_source_experiment": square_actual_exteriors(),
    "conditional_Riesz_profile_geometry": {
        "profiles": "normalized standard 3D Gaussian source and normalized standard 2D Gaussian sheet; these are deterministic test profiles, not a Gaussian field assumption",
        "formula": "rho(alpha)^2=2 H(alpha)^2/Beta(1-alpha/2,1/2), H(alpha)=integral_0^1 (1-u^2/2)^(-alpha/2) du",
        "exact_rational_enclosures": [gaussian_sheet_interval(a) for a in (F(1), F(5, 4), F(3, 2), F(7, 4))],
        "uniform_forced_exponent_range": "1<alpha<=3/2 follows conditionally from requested two-point moments, MMS, and SA11",
        **sharpened_profile_bound(),
        "slab_contrast_upper": "D_epsilon <= (4 epsilon)^(2-alpha)/(2-alpha) for the Gaussian tangential profile and eta supported in (1,2)",
    },
    "scope": [
        "The physical finite experiment retains actual exterior fields and uses exact rational conditional projections.",
        "The Gaussian geometry is conditional on the requested Riesz two-point moment limit; it is not a proof of that limit.",
        "Total residual includes the unchanged exterior plateau q; a conditional residual lower bound subtracts q explicitly.",
        "To isolate conditional slow mass, large finite parents may be chosen diagonally by critical uniqueness, with no parent-size rate.",
        "Smooth slab thickness stays fixed before the lattice limit; no unproved lattice-to-sheet convergence is used.",
        "Submacroscopic overlap widths retain the source obstruction; no contraction theorem is claimed for macroscopic overlap.",
    ],
}
(HERE / "source-separator-certificate.json").write_text(json.dumps(encode(data), indent=2)+"\n")
print("PASS: 625 actual boundary-field classes (65,536 exterior assignments),")
print("1,875 positive-source inequalities and 1,875 witness-source Jensen checks;")
print("four rational Gaussian/Riesz source-sheet correlation enclosures.")
