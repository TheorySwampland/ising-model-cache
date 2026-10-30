#!/usr/bin/env python3
"""New exact algebra and geometry record for fixed-depth Krylov capture.

This is not a rerun of the previous cubic-prism spin sum.  It checks the
degree-five heat-bath coefficient, uniform finite-energy constants, and
the positive top-degree comb channels of successive local generators.
The analytic Gram bound and its infinite-volume implication are proved
in multiscale-capture-certificate.md.
"""

from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import json


BASELINE = "72fac8dfd3ce22046613bbb7708529c565556f4f"


def add(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def scale(c, a):
    return [c * x for x in a]


def neighbors(x):
    out = []
    for axis in range(3):
        for sign in (-1, 1):
            y = list(x)
            y[axis] += sign
            out.append(tuple(y))
    return out


def comb(j):
    sites = {(j, 0, 0)}
    for m in range(j):
        sites.update({(m, 1, 0), (m, -1, 0), (m, 0, 1), (m, 0, -1)})
    assert len(sites) == 4 * j + 1
    return frozenset(sites)


def translate_class(sites):
    origin = min(sites)
    return tuple(sorted(tuple(x[i] - origin[i] for i in range(3)) for x in sites))


def top_degree_step(poly):
    """Strip the common factor -a5, retaining all maximal-degree terms."""
    out = defaultdict(int)
    for sites, count in poly.items():
        for site in sites:
            retained = sites - {site}
            near = neighbors(site)
            for omitted in near:
                chosen = frozenset(x for x in near if x != omitted)
                if retained.isdisjoint(chosen):
                    result = retained | chosen
                    assert len(result) == len(sites) + 4
                    out[result] += count
    return dict(out)


def elementary_bounds(r):
    b = (16 * r**3) ** r
    u = 100 * r**3 * b
    c = 27 * r**3 * b
    q = r * u * 1000**r
    inverse_bound = r * 1000**r * q ** (r - 1)
    capture_bound = 65536 * r**5 * 25 ** (294 * r**3) * inverse_bound**2 * c**2
    assert capture_bound.bit_length() <= 1600 * r**3
    return {
        "degree": r,
        "minimum_source_side": 32 * r * r,
        "cell_spacing": 8 * r + 8,
        "buffer_site_bound": 294 * r**3,
        "operator_sup_bound": str(b),
        "triangular_entry_bound": str(u),
        "source_overlap_bound_per_site": str(c),
        "triangular_inverse_bound": str(inverse_bound),
        "explicit_capture_constant_bit_length": capture_bound.bit_length(),
        "uniform_power_of_two_exponent": 1600 * r**3,
    }


def run():
    # u=t^2.  Clear the common denominator in
    # [tanh(6 beta)-4 tanh(4 beta)+5 tanh(2 beta)]/32.
    b = [1, 6, 1]
    c = [1, 15, 15, 1]
    numerator = add(
        add(mul(mul([3, 10, 3], [1, 1]), b), scale(-8, mul([1, 2, 1], c))),
        scale(5, mul(b, c)),
    )
    assert numerator == [0, 0, 256, 256, 0, 0]
    tlo, thi = F(1, 5), F(1, 4)
    a5_lower = 16 * tlo**5 / ((1 + 6 * thi**2 + thi**4) * (1 + 15 * thi**2 + 15 * thi**4 + thi**6))
    finite_energy = F(729, 16354)
    assert a5_lower > F(1, 1000)
    assert finite_energy > F(1, 25)

    polynomial = {frozenset({(0, 0, 0)}): 1}
    channels = []
    for degree in range(1, 4):
        polynomial = top_degree_step(polynomial)
        target = comb(degree)
        target_class = translate_class(target)
        translated_count = sum(count for sites, count in polynomial.items() if translate_class(sites) == target_class)
        assert translated_count >= 1
        assert all(len(sites) == 4 * degree + 1 and count > 0 for sites, count in polynomial.items())
        assert all(max(sum(abs(x) for x in site) for site in sites) <= degree for sites in polynomial)
        # Exhibit the ordered comb-producing update sequence explicitly.
        current = frozenset({(0, 0, 0)})
        for m in range(degree):
            center = (m, 0, 0)
            chosen = frozenset({(m + 1, 0, 0), (m, 1, 0), (m, -1, 0), (m, 0, 1), (m, 0, -1)})
            assert center in current and (current - {center}).isdisjoint(chosen)
            current = (current - {center}) | chosen
        assert current == target
        channels.append({
            "generator_degree": degree,
            "spin_polynomial_degree": 4 * degree + 1,
            "number_of_distinct_top_monomials_from_one_spin": len(polynomial),
            "sum_of_positive_update_counts": sum(polynomial.values()),
            "comb_sites": sorted(target),
            "bulk_translated_comb_coefficient": f"{translated_count} * (-a5)^{degree}",
            "positive_integer_coefficient": translated_count,
        })

    report = {
        "status": "PASS",
        "baseline": BASELINE,
        "scope": "New finite algebra/geometry record; the Gram and large-scale assertions are author derivations in the companion note.",
        "coupling_interval": [str(tlo), str(thi)],
        "heat_bath_identity": {
            "common_numerator_in_u": numerator,
            "a5": "16*t^5/[(1+6*t^2+t^4)*(1+15*t^2+15*t^4+t^6)]",
            "uniform_exact_a5_lower": str(a5_lower),
            "simple_a5_lower": "1/1000",
            "uniform_finite_energy_lower": str(finite_energy),
            "simple_finite_energy_lower": "1/25",
        },
        "new_top_degree_channels": channels,
        "explicit_small_degree_constants": [elementary_bounds(r) for r in range(1, 5)],
        "analytic_result": {
            "source": "S_L=sum_{x in {1,...,L}^3} sigma_x",
            "update_domain": "any finite Lambda containing the source cube",
            "trial": "F=sum_{j=1}^r alpha_j A_Lambda^j S_L, arbitrary deterministic real coefficients",
            "source_side_requirement": "L >= 32*r^2",
            "capture_ceiling": "sup_alpha E(2*S_L*F-F^2) <= 2^(1600*r^3) * L^3",
            "critical_consequence": "fixed r, or r=o((log chi_L)^(1/3)), captures a vanishing source-variance fraction",
        },
        "limitations": [
            "The theorem is for scalar Krylov polynomials of the original unit-rate single-site generator, not every local nonlinear residual basis.",
            "It does not bound the true conditional variance or exclude growing-degree, growing-block, or non-Krylov capture trials.",
            "No unchanged previous checker or finite Ising partition sum is rerun.",
        ],
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({
        "status": "PASS",
        "a5_lower": str(a5_lower),
        "comb_coefficients": [item["positive_integer_coefficient"] for item in channels],
        "top_monomial_counts": [item["number_of_distinct_top_monomials_from_one_spin"] for item in channels],
        "report": str(output),
    }, indent=2))


if __name__ == "__main__":
    run()
