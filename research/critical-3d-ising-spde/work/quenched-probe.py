# /// script
# dependencies = ["numpy>=2,<3", "scipy>=1.12,<2"]
# ///
"""Enumerate an Ising layer at independent Gaussian fields and average over the fields."""

import argparse
import csv
from functools import lru_cache
import math
from pathlib import Path
import runpy
import sys

import numpy as np
from scipy.integrate import quad
from scipy.special import erf, ndtri, roots_legendre
from scipy.stats import qmc


RELEASE = runpy.run_path(str(Path(__file__).with_name("release-entropy.py")))
BETA = RELEASE["BETA"]
STRENGTHS = (0.25, 1., 2., 4.)
FREQUENCY = 2.
THRESHOLD = 0.1
REPEATS, POWER = 32, 12
RAW = ("V", "V2", "p", "r2", "hs2", "diaghs2", "sinc", "intrinsic", "h3",
       "h3direct", "slopecheck")
OUTPUT = ("V", "bias", "sdV", "p", "r2", "nonlinear", "hs2", "diaghs2", "sinc", "intrinsic", "h3",
          "slopecheck", "h3check")


def gaussian_sinc(variance):
    x = FREQUENCY * np.sqrt(variance / 2)
    return np.sqrt(np.pi) * erf(x) / (2*x)


class Probe:
    def __init__(self, shape, beta):
        box = RELEASE["FreeBox"](shape, beta)
        self.shape, self.n = shape, box.n
        self.w = box.w
        a = np.full(box.n, 1 / math.sqrt(box.n * box.chi))
        self.u = a / np.sqrt(box.w)
        self.X = box.spins * np.sqrt(box.w)
        self.log_mu = np.log(box.mu)
        self.K = self.X.T @ (box.mu[:, None] * self.X)
        self.i, self.j = np.triu_indices(self.n, 1)
        self.Y = np.arange(-box.n, box.n + 1, 2) * a[0]
        labels = ((box.magnet + box.n)/2).astype(int)
        self.features = np.column_stack((
            self.X, self.X[:, self.i] * self.X[:, self.j], np.eye(self.n + 1)[labels],
        ))
        e = np.zeros(self.n)
        e[0] = 1
        direction = e - self.u
        self.rotation = np.eye(self.n) - 2*np.outer(direction, direction)/(direction @ direction)
        np.testing.assert_allclose(self.K @ self.u, self.u, atol=2e-13, rtol=0)
        np.testing.assert_allclose(self.u @ self.u, 1., atol=1e-13, rtol=0)

    @lru_cache(maxsize=None)
    def predictor(self, t):
        return np.linalg.solve(np.eye(self.n) + t*self.K, self.K)

    def quadratic_bias(self):
        mu = np.exp(self.log_mu)
        y2 = (self.X @ self.u)**2
        pair_energy = np.sum((self.X @ self.K) * self.X, axis=1)
        return 1 - 0.5*(mu @ (y2*pair_energy) - (mu @ y2)*(mu @ pair_energy))

    def weak_coefficients(self):
        physical = np.einsum("s,si,sj,sk->ijk", np.exp(self.log_mu)*(self.X @ self.u),
                             self.X, self.X, self.X, optimize=True)
        first = self.u[:, None, None] * self.K[None, :, :]
        tensor = first + np.swapaxes(first, 0, 1) + np.swapaxes(first, 0, 2) - physical
        variance_tensor = np.tensordot(self.u, tensor, axes=1)
        return np.sum(tensor**2)/6, np.sum(tensor*physical)/6, np.sum(variance_tensor**2)/2

    def fields(self, repeat, power):
        # The first randomized coordinate is u·g; the physical g remains standard Gaussian.
        seed = np.random.SeedSequence([403129, *self.shape, repeat]).generate_state(1)[0]
        points = qmc.Sobol(self.n, scramble=True, bits=52, seed=int(seed)).random_base2(power)
        if np.any((points <= 0) | (points >= 1)):
            raise ArithmeticError("Sobol point hit a normal quantile boundary")
        return ndtri(points) @ self.rotation

    def evaluate(self, t, g):
        rt, target = math.sqrt(t), 1 / (1+t)
        logits = (rt*g) @ self.X.T + self.log_mu
        probability = np.exp(logits - logits.max(axis=1, keepdims=True))
        probability /= probability.sum(axis=1, keepdims=True)
        moments = probability @ self.features
        mean = moments[:, :self.n]
        second = moments[:, self.n:self.n + len(self.i)]
        histogram = moments[:, self.n + len(self.i):]
        pair = second - mean[:, self.i]*mean[:, self.j]
        cov = np.zeros((len(g), self.n, self.n))
        cov[:, self.i, self.j] = pair
        cov[:, self.j, self.i] = pair
        diag = np.arange(self.n)
        cov[:, diag, diag] = self.w - mean**2
        response = cov @ self.u
        V = response @ self.u
        M = mean @ self.u
        U = g @ self.u
        residual = M - rt*target*U
        diff = cov - self.predictor(t)
        hs2 = np.sum(diff**2, axis=(1, 2))
        diaghs2 = np.sum(diff[:, diag, diag]**2, axis=1)
        centered = self.Y - M[:, None]
        sinc = np.sum(histogram * np.sinc(FREQUENCY*centered/np.pi), axis=1)
        k4 = np.sum(histogram * centered**4, axis=1) - 3*V**2
        stats = np.column_stack((
            V, V**2, np.abs(V-target)>THRESHOLD, residual**2, hs2, diaghs2,
            sinc-gaussian_sinc(target), sinc-gaussian_sinc(V),
            t**1.5*k4/math.sqrt(6), (U**3-3*U)*residual/math.sqrt(6),
            U*M-rt*V, rt*(response-target*self.u),
        ))
        return stats

    def integrals(self, t, g):
        total = np.zeros(len(RAW) + self.n)
        for start in range(0, len(g), 128):
            total += self.evaluate(t, g[start:start+128]).sum(axis=0)
        return total / len(g)


def summary(blocks, t):
    n = len(blocks)
    avg = dict(zip(RAW, blocks.mean(axis=0)[:len(RAW)], strict=True))
    # Different scrambles give independent, unbiased slope estimates. Use
    # different scrambles for the two factors in the squared slope error.
    slopes = blocks[:, len(RAW):]
    total = slopes.sum(axis=0)
    slope2 = (total @ total - np.sum(slopes**2)) / (n*(n-1))
    mean_v2 = (blocks[:, 0].sum()**2 - blocks[:, 0] @ blocks[:, 0]) / (n*(n-1))
    return np.array([
        avg["V"], avg["V"]-1/(1+t), math.sqrt(max(0.0, avg["V2"]-mean_v2)), avg["p"],
        avg["r2"], avg["r2"]-slope2, avg["hs2"], avg["diaghs2"], avg["sinc"], avg["intrinsic"],
        avg["h3"], avg["slopecheck"], avg["h3direct"]-avg["h3"],
    ])


def report(blocks, t):
    central = summary(blocks, t)
    leave = np.array([summary(np.delete(blocks, k, axis=0), t) for k in range(len(blocks))])
    stderr = np.sqrt((len(blocks)-1)/len(blocks) * np.sum((leave - leave.mean(axis=0))**2, axis=0))
    return dict(zip(OUTPUT, zip(central, stderr, strict=True), strict=True))


def collect(shape, beta, strengths, repeats, power):
    probe = Probe(shape, beta)
    blocks = {t: [] for t in strengths}
    for j in range(repeats):
        g = probe.fields(j, power)
        for t in strengths:
            blocks[t].append(probe.integrals(t, g))
    return {t: report(np.array(values), t) for t, values in blocks.items()}


def gaussian_average(function):
    value, error = quad(lambda z: function(z)*math.exp(-z*z/2)/math.sqrt(2*np.pi),
                        -11., 11., epsabs=4e-14, epsrel=4e-13, limit=160)
    if error > 3e-12:
        raise ArithmeticError(f"single-spin quadrature error {error}")
    return value


def independent(n, t):
    target = 1/(1+t)
    rt = math.sqrt(t)

    def var(z):
        return 1/math.cosh(rt*z)**2

    A = gaussian_average(var)
    B = gaussian_average(lambda z: var(z)**2)
    sinc, matched = 0., 0.
    nodes, weights = roots_legendre(32)
    for r, weight in zip((nodes+1)/2, weights/2, strict=True):
        x = FREQUENCY*r/math.sqrt(n)

        def characteristic(z):
            m = math.tanh(rt*z)
            return math.cos(x)*math.cos(x*m) + m*math.sin(x)*math.sin(x*m)

        sinc += weight*gaussian_average(characteristic)**n
        matched += weight*gaussian_average(lambda z: math.exp(-x*x*var(z)/2))**n
    return dict(V=A, bias=A-target, sdV=math.sqrt((B-A*A)/n),
                r2=1-A+t*target**2-2*t*target*A, nonlinear=1-A-t*A*A,
                hs2=n*(B-2*target*A+target**2), diaghs2=n*(B-2*target*A+target**2),
                sinc=sinc-gaussian_sinc(target),
                intrinsic=sinc-matched, h3=t**1.5*(4*A-6*B)/(math.sqrt(6)*n))


def print_values(writer, shape, t, items):
    for key, (mean, stderr) in items.items():
        writer.writerow(("x".join(map(str, shape)), t, key, f"{mean:.10g}", f"{stderr:.3g}"))


def check():
    # Independent finite-spin fields and their H3 response identify all factors.
    shape = (2, 2, 2)
    data = collect(shape, 0., (1.,), 16, 10)[1.]
    truth = independent(8, 1.)
    for key, exact in truth.items():
        estimate, error = data[key]
        if abs(estimate-exact) > 7*error + 2e-6:
            raise ArithmeticError((key, estimate, error, exact))
    print("beta=0 at t=1: one-dimensional single-spin quadrature and independent scrambles")
    for key in ("V", "r2", "nonlinear", "hs2", "sinc", "intrinsic", "h3"):
        print(f"{key:10s} {truth[key]:.10f}   QMC {data[key][0]:.10f} +/- {data[key][1]:.2g}")
    probe = Probe(shape, BETA)
    sample = probe.evaluate(1., np.zeros((1, 8)))[0]
    np.testing.assert_allclose([sample[0], sample[3], sample[RAW.index("h3")]], [1., 0.,
                               -RELEASE["FreeBox"](shape, BETA).binder/math.sqrt(6)],
                               atol=1e-13, rtol=0)
    for shape in ((2, 2, 2), (2, 2, 3)):
        p = Probe(shape, BETA)
        coefficient, trace = p.quadratic_bias(), np.sum(p.K**2)
        nonlinear, bilayer, variance_fluctuation = p.weak_coefficients()
        np.testing.assert_allclose(nonlinear+bilayer, coefficient, rtol=0, atol=2e-13)
        if 2*coefficient**2/trace > RELEASE["FreeBox"](shape, BETA).binder + 1e-12:
            raise ArithmeticError("the Binder bound for the small-variance expansion failed")
        np.testing.assert_allclose(Probe(shape, 0.).quadratic_bias(), 1., atol=1e-13, rtol=0)
        print(f"{shape}: quadratic magnetic bias={coefficient:.10f}, tr(K²)={trace:.10f}, "
              f"cubic error={nonlinear:.10f}, bilayer={bilayer:.10f}, "
              f"variance fluctuation={variance_fluctuation:.10f}")
    print("Zero-field magnetization, covariance calibration and Binder response passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("run", "independent", "check"))
    parser.add_argument("--power", type=int, default=POWER)
    parser.add_argument("--repeats", type=int, default=REPEATS)
    args = parser.parse_args()
    if args.power < 1 or args.repeats < 3:
        parser.error("require positive power and at least three independent scrambles")
    if args.action == "check":
        check()
    else:
        writer = csv.writer(sys.stdout, lineterminator="\n")
        writer.writerow(("box", "t", "observable", "estimate", "scramble_se"))
        for shape in ((2, 2, 2), (2, 2, 3)):
            if args.action == "independent":
                results = {t: {k: (v, 0.) for k, v in independent(math.prod(shape), t).items()}
                           for t in STRENGTHS}
            else:
                results = collect(shape, BETA, STRENGTHS, args.repeats, args.power)
            for t, items in results.items():
                print_values(writer, shape, t, items)
