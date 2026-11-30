# /// script
# dependencies = ["numpy>=2,<3", "scipy>=1.12,<2"]
# ///
"""Enumerate the kinetic Ising curvature and check it with the momentum generator."""

import argparse
from functools import lru_cache
from itertools import product
import math
from pathlib import Path
import runpy

import numpy as np
from scipy.integrate import quad_vec
from scipy.special import roots_hermitenorm


RELEASE = runpy.run_path(str(Path(__file__).with_name("release-entropy.py")))
BETA = RELEASE["BETA"]
STRENGTHS = (0., 0.125, 0.5, 1., 2., 4., 8., 16.)
ROOT_2PI = math.sqrt(2 * math.pi)


class Cube:
    def __init__(self, shape=(2, 2, 2)):
        source = RELEASE["FreeBox"](shape, BETA)
        self.spins, self.mu, self.n = source.spins, source.mu, source.n
        self.G = self.spins.T @ (self.mu[:, None] * self.spins)
        sites = np.asarray(list(product(*(range(d) for d in shape))))
        self.adjacency = (np.abs(sites[:, None, :] - sites[None, :, :]).sum(axis=2) == 1)
        self.neighbor_sum = (self.spins @ self.adjacency).astype(int)
        self.deleted = []
        for i in range(self.n):
            # Sum each spin state of the genuinely smaller free graph once.
            selected = self.spins[:, i] == -1
            subset = self.spins[selected].copy()
            subset[:, i] = 0
            energy = ((subset @ self.adjacency) * subset).sum(axis=1) / 2
            weight = np.exp(BETA * energy)
            nu = weight / weight.sum()
            self.deleted.append((subset, nu, self.neighbor_sum[selected, i] * BETA))

    def profiles(self):
        b = np.array([1., 0.4, 0., 0., 0., 0., 0., 0.2])
        return {name: a / math.sqrt(a @ self.G @ a)
                for name, a in (("flat", np.ones(self.n)), ("three-source", b))}


def log_sech(z):
    return math.log(2) - abs(z) - math.log1p(math.exp(-2 * abs(z)))


@lru_cache(maxsize=None)
def local_integral(lam, u, spin):
    # spin=0 integrates sech under N(u,lam). spin=±1 instead integrates
    # exp(lam/2) sech² under N(u+lam*spin,lam), in stable tail coordinates.
    def integrand(z):
        displacement = z - u
        log_w = -displacement**2 / (2*lam)
        if spin:
            log_w += spin * displacement + 2 * log_sech(z)
        else:
            log_w += log_sech(z)
        weight = math.exp(log_w) / (ROOT_2PI * math.sqrt(lam))
        return weight * np.array([1., displacement, displacement**2])

    result, error = quad_vec(integrand, -np.inf, np.inf, epsabs=5e-15, epsrel=2e-13)
    if error > 5e-12:
        raise ArithmeticError(f"conditional quadrature error {error} at {(lam, u, spin)}")
    return result


def spin_curvature(cube, i, s):
    degree = cube.adjacency[i].sum()
    lam = s*s + BETA*degree
    keys = np.column_stack((cube.spins[:, i], cube.neighbor_sum[:, i])).astype(int)
    pairs, inverse = np.unique(keys, axis=0, return_inverse=True)
    values = np.array([local_integral(lam, BETA*k, sign) for sign, k in pairs])
    k0, k1, k2 = values[inverse].T
    mean_k0 = cube.mu @ k0
    other = cube.spins.copy()
    other[:, i] = 0
    raw = mean_k0 * cube.G - other.T @ ((cube.mu*k0)[:, None] * other)
    row = ((cube.mu*k1) @ other) / lam
    raw[:, i] -= row
    raw[i, :] -= row
    raw[i, i] += mean_k0/lam - (cube.mu @ k2)/lam**2
    return lam, mean_k0, raw


def deletion_coefficients(cube, i, lam):
    other, nu, u = cube.deleted[i]
    G_minus = other.T @ (nu[:, None] * other)
    delta = cube.G - G_minus
    e = np.eye(cube.n)[i]
    cosh_mean = nu @ np.cosh(u)
    u2 = nu @ (u*u)
    cov_u2 = other.T @ ((nu*(u*u-u2))[:, None] * other)
    linear = (nu*u) @ other
    first = (-0.5*u2*delta + 0.5*cov_u2 + np.outer(e, linear)
             + np.outer(linear, e) + np.outer(e, e))

    distinct, reverse = np.unique(u, return_inverse=True)
    moments = np.array([local_integral(lam, float(v), 0) for v in distinct])[reverse]
    g, gp, gpp = moments[:, 0], moments[:, 1]/lam, moments[:, 2]/lam**2 - moments[:, 0]/lam
    alpha = (nu @ g) / cosh_mean
    diff = alpha * np.cosh(u) - g
    cross = (nu * (alpha * np.sinh(u)-gp)) @ other
    deletion = (other.T @ ((nu*diff)[:, None] * other) + np.outer(e, cross)
                + np.outer(cross, e) + np.outer(e, e)*(nu @ (alpha * np.cosh(u)-gpp)))
    deletion /= cosh_mean
    amplitude = local_integral(lam, 0., 0)[0] / cosh_mean
    return delta, first, amplitude, deletion


def measure(cube, s):
    rows = {name: [] for name in cube.profiles()}
    min_ratio = math.inf
    max_representation_error = 0.
    max_zero = 0.
    for i in range(cube.n):
        lam, k0, raw = spin_curvature(cube, i, s)
        delta, first, amplitude, deletion = deletion_coefficients(cube, i, lam)
        max_representation_error = max(max_representation_error, np.max(np.abs(raw-deletion)))
        good = delta > 1e-12
        max_zero = max(max_zero, np.max(np.abs(raw[~good])))
        min_ratio = min(min_ratio, np.min(raw[good] / (k0*delta[good])))
        for name, a in cube.profiles().items():
            d = a @ delta @ a
            predicted = amplitude*d
            target = a @ raw @ a
            rows[name].append((a[i]**2, target, predicted, amplitude * (a @ first @ a)))
    report = {}
    for name, measurements in rows.items():
        w, target, predicted, first = np.array(measurements).T
        Q = (w @ target) / (w @ predicted)
        B = (w @ first) / (w @ predicted)
        truth = 3 * math.exp(-lam/2) * (w @ target)
        report[name] = (truth, Q, lam*(Q-1), B)
    return report, min_ratio, max_representation_error, max_zero


def generator(cube, a, s, order):
    """Evaluate the momentum-integrated generator via genuine tanh pairs."""
    lam = s*s + 3*BETA
    z, weights = roots_hermitenorm(order)
    weights = weights / ROOT_2PI
    standardized = math.sqrt(lam) * z
    Y = cube.spins @ a
    v_spin = cube.mu @ Y**2
    value = v_spin**2 - cube.mu @ Y**4
    for i in range(cube.n):
        if a[i] == 0:
            continue
        for j in range(i, cube.n):
            if a[j] == 0:
                continue
            means = lam*cube.spins[:, i] + BETA*cube.neighbor_sum[:, i]
            keys = np.column_stack((cube.spins[:, i], cube.neighbor_sum[:, i]))
            if i == j:
                displacement = (a[i]/lam) * standardized
                regression_var = a[i]**2 / lam
                quadrature = weights
            else:
                corr = BETA / lam if cube.adjacency[i, j] else 0.
                x_i = standardized[:, None]
                x_j = corr * x_i + math.sqrt(1-corr**2) * standardized[None, :]
                bi = (a[i] - corr*a[j]) / (lam*(1-corr**2))
                bj = (a[j] - corr*a[i]) / (lam*(1-corr**2))
                displacement = bi*x_i + bj*x_j
                regression_var = a[i]*bi + a[j]*bj
                quadrature = weights[:, None] * weights[None, :]
                keys = np.column_stack((keys, cube.spins[:, j], cube.neighbor_sum[:, j]))
            unique, first, index = np.unique(keys, axis=0, return_index=True, return_inverse=True)
            mass = np.bincount(index, cube.mu)
            moment1 = np.bincount(index, cube.mu*Y)
            moment2 = np.bincount(index, cube.mu*Y**2)
            for k, row in enumerate(first):
                if i == j:
                    marks = np.tanh(means[row]+standardized)**2
                else:
                    second_mean = lam*unique[k, 2] + BETA*unique[k, 3]
                    marks = np.tanh(means[row]+x_i) * np.tanh(second_mean+x_j)
                centered_square = (moment2[k] + 2*moment1[k]*displacement
                                   + mass[k]*(displacement**2-regression_var-v_spin))
                factor = (1 if i == j else 2) * a[i] * a[j]
                value += factor * np.sum(quadrature*marks*centered_square)
    return 3*value


def run(check=False):
    cube = Cube()
    for s in STRENGTHS:
        report, smallest, agreement, zero = measure(cube, s)
        if agreement > 6e-13 or zero > 3e-13 or smallest < 1-1e-10:
            raise ArithmeticError((s, agreement, zero, smallest))
        if not check:
            for name, (fourth, ratio, scaled, coeff) in report.items():
                print(f"{s:g},{name},{fourth:.12g},{ratio:.10f},{scaled:.10f},{coeff:.10f},"
                      f"{smallest:.10f},{agreement:.3g}")
    if check:
        for s in (0.5, 1.):
            report, *_ = measure(cube, s)
            for name, a in cube.profiles().items():
                direct = [generator(cube, a, s, order) for order in (96, 192)]
                exact = report[name][0]
                if abs(direct[-1]-exact) > 1.5e-12 or abs(direct[0]-direct[-1]) > 2e-8:
                    raise ArithmeticError((s, name, direct, exact))
                print(f"s={s:g}, {name}: L^4={direct[-1]:.12g}, one-row={exact:.12g}, "
                      f"order increment={direct[-1]-direct[0]:.3g}")
        print("Full-spin and deleted-spin integrals, zero entries and both momentum quadratures passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("run", "check"))
    action = parser.parse_args().action
    if action == "run":
        print("s,source,A4,Q,lambda*(Q-1),first_coefficient,min_entry_ratio,method_discrepancy")
    run(check=action == "check")
