"""Scalar bounds for the temperature bridge and a finite Ising enumeration check."""

from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import product
from math import cosh, exp, expm1, fsum, log, log1p, sqrt, tanh


def variance_bound(pressure, hot_weight, hot_variance, cold_variance):
    effective = 1 / (hot_weight / hot_variance + (1 - hot_weight) / cold_variance)
    if effective >= 1:
        return 0.0
    gap = 1 - effective
    if gap < 1e-4:
        cost = gap * gap * (0.5 + gap / 3 + gap * gap / 4)
    else:
        cost = -gap - log1p(-gap)
    return 3 * cost / pressure


def matrix_bound(pressure, hot_weight, hot_variance, cold_variance, hot_fourth, cold_fourth):
    """Use the 2x2 weighted matrix geometric mean of endpoint moment matrices."""
    hot_spread = hot_fourth - hot_variance**2
    cold_spread = cold_fourth - cold_variance**2
    if min(hot_spread, cold_spread) <= 0:
        raise ValueError("this formula uses positive definite endpoint moment matrices")
    s = 1 - hot_weight
    gap2 = (hot_variance - cold_variance)**2
    trace = (hot_spread + cold_spread + gap2) / hot_spread
    disc = ((hot_spread - cold_spread)**2
            + 2 * gap2 * (hot_spread + cold_spread) + gap2**2)
    high = (trace + sqrt(disc) / hot_spread) / 2
    low = cold_spread / (high * hot_spread)
    distance = log(high / low)
    if distance == 0:
        a, b = (1 - s) * low**s, s * low**(s - 1)
    else:
        a = high**s * expm1((1 - s) * distance) / expm1(distance)
        b = low**(s - 1) * expm1(s * distance) / expm1(distance)
    mass_gap = expm1(pressure + log(a + b))
    moment_gap = exp(pressure) * (a * hot_variance + b * cold_variance) - 1
    fourth = exp(pressure) * (a * hot_fourth + b * cold_fourth)
    if mass_gap < -1e-12:
        raise ValueError("endpoint moments and pressure violate the mass compression bound")
    if mass_gap > 1e-12:
        fourth -= moment_gap**2 / mass_gap
    return max(0.0, 3 - fourth)


def symmetric_bound(pressure, hot_variance, cold_variance, hot_fourth, cold_fourth):
    """Use the full symmetric endpoint Gram matrix, with affinity exp(-pressure)."""
    mass_gap = -expm1(-2 * pressure)
    if mass_gap <= 0:
        raise ValueError("choose a positive symmetric pressure defect")
    affinity = exp(-pressure)
    hot_gap, cold_gap = 1 - hot_variance, 1 - cold_variance
    hot_rest = hot_fourth - hot_variance**2 - (affinity * hot_gap)**2 / mass_gap
    cold_rest = cold_fourth - cold_variance**2 - (affinity * cold_gap)**2 / mass_gap
    if min(hot_rest, cold_rest) < -1e-11:
        raise ValueError("endpoint moments and pressure violate the Gram constraint")
    central_spread = (-hot_gap * cold_gap / mass_gap
                      + sqrt(max(0, hot_rest) * max(0, cold_rest)) / affinity)
    return max(0.0, 2 - central_spread)


def distribution_bound(pressure, hot_weight, hot_mass, cold_mass):
    """Bound the central fourth moment from two exact |Y| histograms."""
    hot = dict(hot_mass)
    cold = dict(cold_mass)
    if hot.keys() != cold.keys():
        raise ValueError("exact endpoint magnetization distributions have common support")
    caps = {m * m: exp(pressure) * hot[m]**hot_weight * cold[m]**(1 - hot_weight)
            for m in hot}
    if len(caps) == 1:
        return 2.0
    upper = min(
        left + right - left * right
        + fsum(mass * max(0, (z - left) * (z - right)) for z, mass in caps.items())
        for left in caps for right in caps if left < right
    )
    return max(0.0, 3 - upper)


def field_bound(field, upper_pressure):
    """Invert the central Lee--Yang lower envelope for one given field."""
    if field == 0:
        return 0.0
    ratio = 2 * upper_pressure / field**2
    if ratio >= 1:
        return 0.0
    if ratio <= 0:
        raise ValueError("a nonzero field needs a positive pressure upper bound")
    lower, upper = 0.0, 1.0
    while log1p(upper) / upper > ratio:
        upper *= 2
    for _ in range(65):
        mid = (lower + upper) / 2
        if log1p(mid) / mid > ratio:
            lower = mid
        else:
            upper = mid
    return 6 * lower / field**2


def moment_envelope(field, variance, binder):
    """Return the pressure upper envelope from moments two and four, and its slope."""
    c = variance * sqrt(binder / 12)
    z = c * field**2
    value = (variance / 2 - c) * field**2 + log1p(z)
    slope = (variance - 2 * c) * field + 2 * c * field / (1 + z)
    return value, slope


def minimum_cost(field, hot_weight, hot_magnetic, cold_magnetic):
    """Minimize over nonnegative endpoint fields with the given barycenter."""
    lower, upper = 0.0, field / hot_weight
    for _ in range(48):
        hot_field = (lower + upper) / 2
        cold_field = (field - hot_weight * hot_field) / (1 - hot_weight)
        if hot_magnetic(hot_field)[1] < cold_magnetic(cold_field)[1]:
            lower = hot_field
        else:
            upper = hot_field
    hot_field = (lower + upper) / 2
    cold_field = (field - hot_weight * hot_field) / (1 - hot_weight)
    return hot_weight * hot_magnetic(hot_field)[0] + (1 - hot_weight) * cold_magnetic(cold_field)[0]


def energy_rectangles(hot_gap, cold_gap, segments, energy_mean):
    """Bound the pressure defect; energy_mean takes offsets from the central beta."""
    step = hot_gap * cold_gap / ((hot_gap + cold_gap) * segments)
    values = [
        energy_mean(cold_gap * k / segments) - energy_mean(-hot_gap * k / segments)
        for k in range(segments + 1)
    ]
    return step * fsum(values[:-1]), step * fsum(values[1:])


def joint_count(shape):
    sites = list(product(*(range(n) for n in shape)))
    label = {site: i for i, site in enumerate(sites)}
    edges = []
    for i, site in enumerate(sites):
        for k in range(len(shape)):
            neighbor = tuple(a + (j == k) for j, a in enumerate(site))
            if neighbor in label:
                edges.append((i, label[neighbor]))
    counts = Counter()
    for signs in product((-1, 1), repeat=len(sites)):
        energy = sum(signs[i] * signs[j] for i, j in edges)
        counts[energy, abs(sum(signs))] += 1
    return counts


@dataclass
class Law:
    log_z: float
    mean_energy: float
    mass: tuple
    variance: float
    binder: float

    def magnetic(self, field):
        terms = [(m, p * cosh(field * m)) for m, p in self.mass]
        total = fsum(value for _, value in terms)
        slope = fsum(m * tanh(field * m) * value for m, value in terms) / total
        return log(total), slope

    def two_moments(self, field):
        return moment_envelope(field, self.variance, self.binder)


def law(counts, beta, normalization=1.0):
    total_energy = 0.0
    weights = defaultdict(float)
    for (energy, absolute_magnetization), count in counts.items():
        value = count * exp(beta * energy)
        weights[absolute_magnetization / normalization] += value
        total_energy += energy * value
    z = fsum(weights.values())
    mass = tuple((m, value / z) for m, value in sorted(weights.items()))
    v = fsum(p * m**2 for m, p in mass)
    fourth = fsum(p * m**4 for m, p in mass)
    return Law(log(z), total_energy / z, mass, v, 3 - fourth / v**2)


def check():
    beta = 0.221654626
    fields = (0.05, 0.1, 0.2, 0.4, 0.6, 0.8, 1, 1.25, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10, 12, 16)
    print("shape,hot_gap,cold_gap,pressure,hot_variance,cold_variance,variance_bound,"
          "moment_bound,field_moment,exact_end_bound,field_exact,matrix_gauss,"
          "matrix_moment,symmetric_moment,endpoint_histogram,central_binder")
    for shape in ((2, 1, 1), (2, 2, 2), (2, 2, 3)):
        counts = joint_count(shape)
        normal = sqrt(law(counts, beta).variance)
        center = law(counts, beta, normal)
        for hot_gap, cold_gap in ((0.06, 0.12), (0.12, 0.12), (0.12, 0.24)):
            w = cold_gap / (hot_gap + cold_gap)
            hot = law(counts, beta - hot_gap, normal)
            cold = law(counts, beta + cold_gap, normal)
            pressure = w * hot.log_z + (1 - w) * cold.log_z - center.log_z
            low, high = energy_rectangles(
                hot_gap, cold_gap, 8, lambda t: law(counts, beta + t).mean_energy
            )
            assert low - 1e-12 <= pressure <= high + 1e-12
            analytic = variance_bound(pressure, w, hot.variance, cold.variance)
            endpoint_variances = (hot.variance, cold.variance)
            gaussian_fourths = (3 * hot.variance**2, 3 * cold.variance**2)
            exact_fourths = ((3 - hot.binder) * hot.variance**2,
                             (3 - cold.binder) * cold.variance**2)
            gaussian_matrix = matrix_bound(pressure, w, *endpoint_variances, *gaussian_fourths)
            exact_matrix = matrix_bound(pressure, w, *endpoint_variances, *exact_fourths)
            exact_symmetric = (symmetric_bound(pressure, *endpoint_variances, *exact_fourths)
                               if hot_gap == cold_gap else None)
            histogram = distribution_bound(pressure, w, hot.mass, cold.mass)
            assert gaussian_matrix <= exact_matrix + 1e-10 <= center.binder + 2e-10
            assert exact_matrix <= histogram + 1e-10 <= center.binder + 2e-10
            if exact_symmetric is not None:
                assert exact_matrix <= exact_symmetric + 1e-10 <= center.binder + 2e-10
            best_moment, best_exact = (0.0, 0.0), (0.0, 0.0)
            for h in fields:
                exact = pressure + minimum_cost(h, w, hot.magnetic, cold.magnetic)
                moment = pressure + minimum_cost(h, w, hot.two_moments, cold.two_moments)
                central = center.magnetic(h)[0]
                assert 3 / center.binder * log1p(center.binder * h**2 / 6) <= central + 1e-10
                assert central <= exact + 1e-10 and exact <= moment + 1e-10
                best_moment = max(best_moment, (field_bound(h, moment), h))
                best_exact = max(best_exact, (field_bound(h, exact), h))
            assert max(analytic, best_moment[0], best_exact[0]) <= center.binder + 1e-10
            values = (hot_gap, cold_gap, pressure, hot.variance, cold.variance, analytic,
                      *best_moment, *best_exact, gaussian_matrix, exact_matrix,
                      exact_symmetric, histogram, center.binder)
            print("x".join(map(str, shape)) + "," + ",".join(
                "" if value is None else f"{value:.8g}" for value in values
            ))


if __name__ == "__main__":
    check()
