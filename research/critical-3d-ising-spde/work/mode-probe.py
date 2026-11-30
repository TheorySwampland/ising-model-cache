# /// script
# dependencies = ["numpy>=2,<3", "scipy>=1.12,<2"]
# ///
"""Compare zero-field covariance subspaces on the same quenched Gaussian fields."""

import argparse
import csv
import math
import os
from pathlib import Path
import runpy
import sys

for setting in ("VECLIB_MAXIMUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[setting] = "1"

import numpy as np
from scipy.integrate import quad
from scipy.special import roots_hermitenorm


QUENCHED = runpy.run_path(str(Path(__file__).with_name("quenched-probe.py")))
SHAPES = ((2, 2, 2), (2, 2, 3))
NAMES = ("bias", "bias_fraction", "mean_rmse", "variance_rmse", "nonlinear",
         "nonlinear_fraction", "paired_nonlinear_explained", "paired_variance_explained")


def subspace(probe):
    values, vectors = np.linalg.eigh(probe.K)
    values, vectors = values[::-1], vectors[:, ::-1]
    if vectors[:, 0] @ probe.u < 0:
        vectors[:, 0] *= -1
    np.testing.assert_allclose(vectors[:, 0], probe.u, rtol=0, atol=2e-13)
    ranks = [r for r in range(1, len(values)) if values[r-1]-values[r] > 1e-10]
    ranks.append(len(values))
    return values, vectors, ranks


def moments(logits, observables):
    weights = np.exp(logits-logits.max(axis=1, keepdims=True))
    probabilities = weights / weights.sum(axis=1, keepdims=True)
    first, second = (probabilities @ observables).T
    return first, second-first**2


def state_data(probe, vectors, ranks):
    y = probe.X @ probe.u
    obs = np.column_stack((y, y**2))
    ordered_x = probe.X @ vectors
    labels = np.rint((y-probe.Y[0])/(probe.Y[1]-probe.Y[0])).astype(int)
    mass = np.bincount(labels, weights=np.exp(probe.log_mu))
    cumulative_input = []
    for previous, rank in zip(ranks[:-1], ranks[1:], strict=True):
        coordinates = np.ascontiguousarray(ordered_x[:, previous:rank].T)
        cumulative_input.append((previous, rank, coordinates, np.sum(coordinates**2, axis=0)/2))
    return y, obs, mass, cumulative_input


def calculations(probe, g, vectors, states):
    y, obs, mass, cumulative_input = states
    u_field = g @ probe.u
    eigen_fields = g @ vectors
    arrays = []
    # At rank one the discrete magnetization histogram is the complete input law.
    rank_one = u_field[:, None]*probe.Y + np.log(mass)-probe.Y**2/2
    arrays.append(moments(rank_one, np.column_stack((probe.Y, probe.Y**2))))
    base = u_field[:, None]*y - y**2/2 + probe.log_mu
    for previous, rank, coordinates, penalty in cumulative_input:
        base += eigen_fields[:, previous:rank] @ coordinates - penalty
        arrays.append(moments(base, obs))
    return arrays


def blocks(probe, repeats, power):
    values, vectors, ranks = subspace(probe)
    states = state_data(probe, vectors, ranks)
    points, weight = roots_hermitenorm(192)
    weight /= math.sqrt(2*math.pi)
    principal = points[:, None]*probe.Y + np.log(states[2])-probe.Y**2/2
    pm, pv = moments(principal, np.column_stack((probe.Y, probe.Y**2)))
    control = np.array([weight @ (pv-0.5), weight @ (pm-points/2)**2,
                        weight @ (pv-0.5)**2])
    collected = []
    for j in range(repeats):
        g = probe.fields(j, power)
        sums = np.zeros((len(ranks), 5 + 2*probe.n))
        for start in range(0, len(g), 128):
            sample = g[start:start+128]
            ref = (sample @ probe.u)/2
            projected = calculations(probe, sample, vectors, states)
            full_mean, full_var = projected[-1]
            for k, (m, v) in enumerate(projected):
                residual, delta = m-ref, full_mean-m
                vdiff = full_var-v
                sums[k, :5] += [np.sum(v-0.5), residual @ residual, delta @ delta,
                                vdiff @ vdiff, np.sum((v-0.5)**2)]
                sums[k, 5:5+probe.n] += residual @ sample
                sums[k, 5+probe.n:] += delta @ sample
        block = sums/len(g)
        # Subtract the same rank-one fluctuation from every rank, while leaving
        # the same-field difference measurements untouched.
        block[:, [0, 1, 4]] += control - block[0, [0, 1, 4]]
        block[:, 5:5+probe.n] += control[0]*probe.u - block[0, 5:5+probe.n]
        collected.append(block)
    return values, ranks, np.array(collected)


def cross_squared(mean_vectors):
    repeat = len(mean_vectors)
    total = mean_vectors.sum(axis=0)
    return ((total**2).sum(axis=-1) - (mean_vectors**2).sum(axis=(0, 2))) / (repeat*(repeat-1))


def summary(data):
    n = (data.shape[2]-5)//2
    bias, raw, mean_mse, var_mse, variance_target = data.mean(axis=0)[:, :5].T
    nonlin = raw - cross_squared(data[:, :, 5:5+n])
    paired_nonlin = mean_mse - cross_squared(data[:, :, 5+n:])
    return np.column_stack((bias, bias/bias[-1], np.sqrt(mean_mse), np.sqrt(var_mse), nonlin,
                            nonlin/nonlin[-1], 1-paired_nonlin/nonlin[-1],
                            1-var_mse/variance_target[-1]))


def rank_one_1d(y, mass, t):
    z, weight = roots_hermitenorm(192)
    weight /= math.sqrt(2*math.pi)
    logits = math.sqrt(t)*z[:, None]*y + np.log(mass)-t*y**2/2
    m, v = moments(logits, np.column_stack((y, y**2)))
    mean_v = weight @ v
    # Scalar Stein coefficient uses the true retained-mode thermal variance.
    nonlinear = weight @ (m-math.sqrt(t)*mean_v*z)**2
    return mean_v, nonlinear


def weak_modes():
    print("shape,rank,weak_bias,weak_nonlinear_fraction,weak_variance_fluctuation_fraction")
    for shape in SHAPES:
        p = QUENCHED["Probe"](shape, QUENCHED["BETA"])
        ev, vec, ranks = subspace(p)
        x, y = p.X @ vec, p.X @ p.u
        tensor = -np.einsum("s,si,sj,sk->ijk", np.exp(p.log_mu)*y, x, x, x, optimize=True)
        diag = np.diag(ev)
        tensor[0, :, :] += diag
        tensor[:, 0, :] += diag
        tensor[:, :, 0] += diag
        D = tensor[0]
        np.testing.assert_allclose(p.quadratic_bias(), ev @ np.diag(D)/2, atol=3e-13, rtol=0)
        for k in ranks:
            result = (ev[:k] @ np.diag(D)[:k]/2,
                      np.sum(tensor[:k, :k, :k]**2)/np.sum(tensor**2),
                      np.sum(D[:k, :k]**2)/np.sum(D**2))
            print("x".join(map(str, shape)), k, *(f"{v:.10f}" for v in result), sep=",")


def optimal_principal(shape, repeats=24, power=8, order=48):
    p = QUENCHED["Probe"](shape, QUENCHED["BETA"])
    z, weight = roots_hermitenorm(order)
    weight /= math.sqrt(2*math.pi)
    y = p.X @ p.u
    obs = np.column_stack((y, y**2))
    records = []
    for k in range(repeats):
        base = p.fields(10000+k, power)
        base -= (base @ p.u)[:, None]*p.u
        logits = base @ p.X.T + p.log_mu
        record = []
        for value in z:
            m, v = moments(logits+value*y, obs)
            r, f = m-value/2, v-0.5
            slope = (r @ base)/len(base) + value*r.mean()*p.u
            record.append(np.r_[r.mean(), f.mean(), r @ r/len(base), f @ f/len(base), slope])
        records.append(record)
    records = np.asarray(records)

    def fractions(rows):
        slopes = np.einsum("j,ijk->ik", weight, rows[:, :, 4:])
        total_nonlin = rows[:, :, 2].mean(axis=0) @ weight - cross_squared(slopes[:, None, :])[0]
        # Products from two independent integrations of the transverse fields
        # estimate the squared conditional mean on each longitudinal quadrature node.
        squared = cross_squared(rows[:, :, :1])
        signed_slope = (rows[:, :, 0] @ (weight*z))[:, None, None]
        retained_nonlin = weight @ squared - cross_squared(signed_slope)[0]
        retained_var = weight @ cross_squared(rows[:, :, 1:2])
        return np.array((retained_nonlin/total_nonlin, retained_var/(rows[:, :, 3].mean(axis=0) @ weight)))

    estimate = fractions(records)
    left = np.array([fractions(np.delete(records, j, axis=0)) for j in range(repeats)])
    se = np.sqrt((repeats-1)/repeats*np.sum((left-left.mean(axis=0))**2, axis=0))
    return estimate, se


def checks():
    for shape in SHAPES:
        probe = QUENCHED["Probe"](shape, QUENCHED["BETA"])
        val, vec, ranks = subspace(probe)
        g = probe.fields(0, 4)
        reference = np.column_stack((probe.X @ probe.u, (probe.X @ probe.u)**2))
        full = moments(g @ probe.X.T + probe.log_mu, reference)
        trial = calculations(probe, g, vec, state_data(probe, vec, ranks))
        np.testing.assert_allclose(trial[-1], full, atol=8e-14, rtol=1e-13)
        y = reference[:, 0]
        labels = np.rint((y-probe.Y[0])/(probe.Y[1]-probe.Y[0])).astype(int)
        mass = np.bincount(labels, weights=np.exp(probe.log_mu))
        direct = moments((g @ probe.u)[:, None]*y + probe.log_mu-y**2/2, reference)
        np.testing.assert_allclose(trial[0], direct, atol=4e-14, rtol=1e-13)
        v, nonlinear = rank_one_1d(probe.Y, mass, 1.)
        print(f"{shape}: rank one Gaussian quadrature, mean V={v:.11f}, nonlinear={nonlinear:.11f}")
        coarser = optimal_principal(shape, repeats=3, power=5, order=32)[0]
        finer = optimal_principal(shape, repeats=3, power=5, order=48)[0]
        np.testing.assert_allclose(coarser, finer, atol=2e-6, rtol=0)
        print(f"{shape}: paired longitudinal quadrature change={max(abs(coarser-finer)):.3g}")
    y = np.array([-math.sqrt(2), 0, math.sqrt(2)])
    mass = np.array([0.25, 0.5, 0.25])
    for t in (1., 4., 16., 64.):
        # Integrate around the switching threshold; the divided-out leading
        # exponential stays visible even when the central null spin dominates.
        a, ratio = math.sqrt(2), 0.5
        boundary = a*math.sqrt(t)/2
        def transformed(x):
            z = boundary + x/(a*math.sqrt(t))
            logits = np.log(mass) + math.sqrt(t)*z*y-t*y**2/2
            _, v = moments(logits[None, :], np.column_stack((y, y**2)))
            return (2 / (a*math.sqrt(2*math.pi))) * math.exp(-x/2-x*x/(2*t*a*a)) * v[0]
        scaled = quad(transformed, -t*a*a/2, 65., points=[0, -math.log(ratio)],
                      epsabs=1e-13, epsrel=1e-11)[0]
        actual = scaled/math.sqrt(t)*math.exp(-t*a*a/8)
        print(f"two independent sites, t={t:g}, rank one V={actual:.11g}, scaled={scaled:.11g}")
        if t <= 4:
            np.testing.assert_allclose(actual, rank_one_1d(y, mass, t)[0], atol=2e-11, rtol=0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("run", "check", "weak", "optimal"))
    parser.add_argument("--repeats", type=int, default=QUENCHED["REPEATS"])
    parser.add_argument("--power", type=int, default=QUENCHED["POWER"])
    args = parser.parse_args()
    if args.repeats < 3 or args.power < 1:
        parser.error("require at least three scrambles and positive power")
    if args.action == "check":
        checks()
    elif args.action == "weak":
        weak_modes()
    elif args.action == "optimal":
        for shape in SHAPES:
            estimate, se = optimal_principal(shape)
            print(f"{shape}: best scalar nonlinear share={estimate[0]:.8f} +/- {se[0]:.2g}, "
                  f"variance share={estimate[1]:.8f} +/- {se[1]:.2g}")
    else:
        out = csv.writer(sys.stdout, lineterminator="\n")
        out.writerow(("shape", "rank", "last_eigenvalue", "omitted_hs", "observable", "value", "se"))
        for shape in SHAPES:
            probe = QUENCHED["Probe"](shape, QUENCHED["BETA"])
            values, ranks, data = blocks(probe, args.repeats, args.power)
            central = summary(data)
            leave = np.array([summary(np.delete(data, j, axis=0)) for j in range(args.repeats)])
            se = np.sqrt((args.repeats-1)/args.repeats*np.sum((leave-leave.mean(axis=0))**2, axis=0))
            for index, rank in enumerate(ranks):
                for key, v, e in zip(NAMES, central[index], se[index], strict=True):
                    out.writerow(("x".join(map(str, shape)), rank, f"{values[rank-1]:.12g}",
                                  f"{np.linalg.norm(values[rank:]):.12g}", key, f"{v:.11g}", f"{e:.3g}"))
