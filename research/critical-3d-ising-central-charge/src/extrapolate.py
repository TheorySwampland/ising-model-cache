# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5"]
# ///
"""Sensitivity study of volume and separation extrapolations, without fitting to C_T."""

import argparse
from collections import defaultdict

import numpy as np

from stats import SEED, charge, delta, group, read_set, write

P = 1.41262528
OMEGA = 0.83
NS = np.arange(4, 9)
FIELDS = ["q", "t", "A", "M", "parallel", "T1", "N1", "T2", "N2"]
MOMENTS = len(FIELDS)
LATER = ["survey", "benchmark", "distance", "local", "probe", "slab", "project"]


def resample(rng, block, reps):
    """Row zero is the empirical mean. Use whole blocks across observables and n."""
    n = len(block)
    weights = rng.multinomial(n, np.full(n, 1 / n), size=reps)
    sample = weights @ block.reshape(n, -1) / n
    return np.concatenate((block.mean(0, keepdims=True), sample.reshape((reps,) + block.shape[1:])))


def gather(k=2, reps=2000, seed=SEED + 11, record=True):
    rng = np.random.default_rng(seed)
    data = defaultdict(list)
    detail = []
    geoms = []
    energy = defaultdict(list)
    for family in LATER:
        for meta, x in read_set(family):
            L = meta["L"]
            if "method" in x.dtype.names:
                x = x[x["method"] == "star"]
            if L < 32 and family != "survey":
                continue
            nstart = min(x["n"])
            a = x[x["n"] == nstart]
            if "energy" in a.dtype.names:
                ev = group(a["energy"], k)
                energy[L].append(resample(rng, ev, reps))
            if L < 32:
                continue
            primitive = np.zeros((len(a), len(NS), MOMENTS))
            for i, n in enumerate(NS):
                sub = x[x["n"] == n]
                if len(sub) == 0:
                    continue
                for j, key in enumerate(FIELDS):
                    name = key + "star" if family == "survey" else key
                    if name in sub.dtype.names:
                        primitive[:, i, j] = sub[name]
                if "N1" in sub.dtype.names:
                    y = group(primitive[:, i, :], k)
                    ratio = y.mean(0)
                    se = y.std(0, ddof=1) / len(y) ** 0.5
                    geoms.append(
                        dict(
                            family=family,
                            seed=meta["seed"],
                            L=L,
                            n=n,
                            **{
                                key: val
                                for j, f in enumerate(FIELDS)
                                for key, val in ((f, ratio[j]), (f + "_se", se[j]))
                            },
                        )
                    )
            z = group(primitive, k)
            means = resample(rng, z, reps)
            var = z.var(axis=0, ddof=1) / len(z)
            w = np.divide(1.0, var, where=var > 0, out=np.zeros_like(var))
            data[L].append((family, meta["seed"], means, w))
            detail.append(
                {
                    "family": family,
                    "L": L,
                    "seed": meta["seed"],
                    "blocks": meta["blocks"],
                    "stride": meta["stride"],
                    "inner": meta.get("inner", 1),
                    "cpu_s": a["cpu_s"].sum(),
                }
            )
    if record:
        write("chain.csv", detail)
        write("geometry-chain.csv", geoms)
    return data, energy


def combine(data, omit=(), record=True):
    aggregated = []
    Ls = []
    shares = []
    for L in sorted(data):
        active = [r for r in data[L] if r[0] not in omit]
        if not active:
            continue
        vals = np.stack([r[2] for r in active])
        w = np.stack([r[3] for r in active])
        if not (w.sum(0) > 0).all():
            continue
        w = w / w.sum(axis=0)
        for (family, seed, _, _), weights in zip(active, w):
            for n, j in zip(NS, weights):
                shares.append(dict(L=L, n=n, method=family, seed=seed, **dict(zip(FIELDS, j))))
        total = (vals * w[:, None, :, :]).sum(0)
        Ls.append(L)
        aggregated.append(total)
    if not omit and record:
        write("weight.csv", shares)
    return np.array(Ls), np.stack(aggregated, axis=1)


def estimate(x):
    return float(x[0]), float(x[1:].std(ddof=1))


def add(row, k, values):
    row[k], row[k + "_se"] = estimate(values)


def geom(x, n):
    q, t, a, m, parallel, T1, N1, T2, N2 = x.T
    r = ((2 * n + 1) // 3) / n
    # Subtraction here is conditional on a leading energy descendant, not part of the raw formula.
    Aeps = (parallel - a) / ((P + 1) * (P + 2))
    D1 = N1 * (1 + r * r) ** (P + 2) / ((P + 1) * r * r)
    D2 = N2 * 2 ** (P + 2) / (P + 1)
    # In the single-descendant model X and Y have no unknown factors left
    # in X - k Y^2. This test alone uses the external scalar OPE input.
    k = (P + 1) / (P * 2 ** (2 * P) * 1.05185373**2)
    X = n**6 * Aeps
    Y = n**3 * D1 / t
    check = X - k * Y**2
    s = charge(x[:, :4])
    R1 = charge(np.stack((q, t, a - Aeps, m - D1), axis=1))
    R2 = charge(np.stack((q, t, a - Aeps, m - D2), axis=1))
    return {
        "delta": delta(q, t),
        "R": s,
        "R_known": 48 * 0.518148806**2 * t**2 * a / m**2,
        "A6": n**6 * a,
        "M3": n**3 * m / t,
        "long_ratio": parallel / a,
        "N1_over_M": N1 / m,
        "N2_over_M": N2 / m,
        "tilt1": (1 + r * r) ** 3 * T1 / m,
        "tilt2": 8 * T2 / m,
        "A_fraction": Aeps / a,
        "M_fraction1": D1 / m,
        "M_fraction2": D2 / m,
        "Ddiff": (D1 - D2) / m,
        "Rproj1": R1,
        "Rproj2": R2,
        "X": X,
        "Y": Y,
        "Xpred": k * Y**2,
        "X_residual": check,
    }


def summary(x, info):
    rows = []
    for j, n in enumerate(NS):
        v = x[:, j, :]
        row = dict(**info, n=n)
        for name, y in zip(FIELDS, v.T):
            add(row, name, y)
        for name, y in geom(v, n).items():
            add(row, name, y)
        rows.append(row)
    return rows


def intercept(data, L, powers):
    """Independent boxes, fixed marginal WLS weights, shape (replicate,L,observable)."""
    X = np.stack([np.ones(len(L)), *((L / 64.0) ** (-p) for p in powers)], axis=1)
    sh = data.shape[2:]
    d = data.reshape(len(data), len(L), -1)
    sg = d[1:].std(axis=0, ddof=1)
    B = np.linalg.pinv(X[None, :, :] / sg.T[:, :, None]) / sg.T[:, None, :]
    out = np.einsum("jl,rlj->rj", B[:, 0, :], d)
    pred = np.einsum("lk,jkh,hj->lj", X, B, d[0])
    chi = (((pred - d[0]) / sg) ** 2).sum(axis=0)
    return out.reshape((len(data),) + sh), chi.reshape(sh)


def distance_fit(r, model, nmin, powers, kind):
    incl = NS >= nmin
    Y = r[:, incl]
    d = NS[incl] / 5.0
    X = np.stack([np.ones(len(d)), *(d ** (-p) for p in powers)], axis=1)
    cov = np.cov(Y[1:], rowvar=False)
    W = np.linalg.pinv(cov)
    B = np.linalg.solve(X.T @ W @ X, X.T @ W)
    params = Y @ B.T
    residual = Y[0] - X @ params[0]
    row = {
        "volume": model,
        "quantity": kind,
        "nmin": nmin,
        "nmax": max(NS),
        "powers": "+".join(f"{p:.4g}" for p in powers),
        "chi2": residual @ W @ residual,
        "dof": len(d) - len(powers) - 1,
    }
    add(row, "intercept", params[:, 0])
    return row


def analyze(k, reps):
    data, energies = gather(k, reps)
    Ls, s = combine(data)
    print("L", Ls)
    finite = []
    volume = []
    fit = []
    ids = []
    for j, L in enumerate(Ls):
        finite.extend(summary(s[:, j], {"L": L}))
    write("finite.csv", finite)
    for L, series in sorted(energies.items()):
        y = np.stack(series)
        w = 1 / y[:, 1:].var(1, ddof=1)
        row = {"L": L}
        add(row, "bond", np.average(y, axis=0, weights=w))
        ids.append(row)
    write("energy.csv", ids)
    # p is the dimension of the even scalar. Include multiple extrapolation diagnostics.
    for omit, name in [((), "all"), (("slab", "project"), "local"), (("probe",), "no-probe")]:
        ll, vals = combine(data, omit)
        if len(ll) < 3:
            continue
        for key, sel, ps in [
            ("large", ll >= 48, [P]),
            ("all", ll >= 32, [P]),
            ("high", ll >= 64, [P]),
            ("pair", np.isin(ll, [48, 96]), [P]),
            ("quadratic", ll >= 32, [P, 2 * P]),
            ("subleading", ll >= 32, [P, P + OMEGA]),
            ("shape", ll >= 32, [P, 3.83]),
            ("low-p", ll >= 48, [1.3]),
            ("high-p", ll >= 48, [1.55]),
        ]:
            if sel.sum() < len(ps) + 1:
                continue
            if name != "all" and key != "large":
                continue
            key = name + "-" + key
            limit, chi = intercept(vals[:, sel], ll[sel], ps)
            direct, rdchi = intercept(charge(vals[:, sel, :, :4]), ll[sel], ps)
            rows = summary(limit, {"model": key, "dof": int(sel.sum() - len(ps) - 1)})
            for j, row in enumerate(rows):
                add(row, "R_first", direct[:, j])
                row["R_first_chi2"] = rdchi[j]
                for t, attr in enumerate(FIELDS):
                    row[attr + "_chi2"] = chi[j, t]
            volume.extend(rows)
            if key in ("all-large", "all-quadratic", "all-shape"):
                print(
                    key,
                    [
                        (
                            r["n"],
                            round(r["R"], 4),
                            round(r["R_se"], 4),
                            round(r["Rproj1"], 4),
                            round(r["Rproj1_se"], 4),
                        )
                        for r in rows
                    ],
                )
            for kind in ("R", "R_known", "R_first", "Rproj1", "Rproj2"):
                rr = (
                    direct
                    if kind == "R_first"
                    else np.stack([geom(limit[:, j, :], n)[kind] for j, n in enumerate(NS)], axis=1)
                )
                for nmin in (4, 5):
                    for powers in ([2.0], [1.0], [OMEGA], [P - 1], [OMEGA, 2.0], [P - 1, 2.0]):
                        fit.append(distance_fit(rr, key, nmin, powers, kind))
    write("volume.csv", volume)
    write("fit.csv", fit)
    # The reported uncertainty is resampling only. No benchmark is subtracted.
    print("Main extrapolations, with fixed powers only")
    for row in fit:
        if row["volume"] == "all-large" and row["quantity"] == "R" and row["nmin"] == 4:
            print(
                f"{row['powers']} {row['intercept']:.4g} ±{row['intercept_se']:.3g} "
                f"chi {row['chi2']:.2f}/{row['dof']}"
            )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--group", type=int, default=2)
    p.add_argument("--reps", type=int, default=3000)
    args = p.parse_args()
    analyze(args.group, args.reps)
