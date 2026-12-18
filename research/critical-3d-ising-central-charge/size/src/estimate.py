# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5"]
# ///
"""Separate measured throughput from forecasts requiring signal and correlation assumptions."""

import csv
import hashlib
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "report"
OUT.mkdir(exist_ok=True)
BUDGET = 600000 * 3600.0
D = 0.518148806
P = 1.41262528
R0 = 0.946538675
AMP = 0.13
LARGE = 348
RADIAL = (10 * 64**2 + 2) * 16 * 64
NS = [4, 5, 6, 7, 8, 9, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32]


def save(name, rows):
    with (OUT / name).open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow(
                {k: format(x, ".11g") if isinstance(x, float) else x for k, x in row.items()}
            )


def load(kind, stream):
    file = DATA / f"{kind}-{stream}.csv"
    with file.open() as f:
        head = dict(t.split("=") for t in f.readline().split()[1:])
    x = np.genfromtxt(file, delimiter=",", names=True, skip_header=1)
    if kind == "warm":
        assert x[-1]["step"] == int(head["burn"])
        return x
    assert np.isclose(float(head["beta"]), 0.221654626)
    assert int(head["L"]) == (96 if stream == "small" else 348)
    assert int(head["inner"]) == (32 if kind == "quick" else 384)
    assert int(head["outer"]) == (48 if stream == "small" else (8 if kind == "quick" else 4))
    ns = NS if stream != "small" else NS[:-4]
    assert set(ns) == set(x["n"])
    for n in ns:
        np.testing.assert_array_equal(x["step"][x["n"] == n], np.arange(int(head["outer"])))
    assert np.all([np.all(np.isfinite(x[k])) for k in x.dtype.names])
    np.testing.assert_allclose(columns(x).mean(axis=1), x["A"], atol=2.0e-17, rtol=1.0e-9)
    return x


def columns(x):
    return np.stack([x["c" + str(i)] for i in range(36)], axis=1)


def spatial(x, factor):
    u = columns(x).reshape(len(x), 6 // factor, factor, 6 // factor, factor)
    return u.mean((2, 4)).reshape(len(x), -1)


def kspace(x, factor):
    y = spatial(x, factor)
    return np.mean(y.var(axis=1, ddof=1) / y.shape[1]) * x["total_s"].mean()


def ratio(a):
    q, t, A, M = np.moveaxis(a, -1, 0)
    return 12 * np.log2(q / t) ** 2 * t * t * A / (M * M)


def linear_noise(y, n, amp):
    # The short pilot cannot measure the long-distance mean. Normalize a
    # fluctuation by a CFT-scale signal, never by a noise-dominated estimate.
    q = 0.035 * (n / 8.0) ** (-2 * D)
    t = 2 ** (-2 * D) * q
    A = amp * n ** (-6)
    M = np.sqrt(48 * D * D * amp / R0) * t * n ** (-3)
    log = np.log(q / t)
    weights = R0 * np.array([2.0 / (q * log), 2 * (1.0 - 1.0 / log) / t, 1.0 / A, -2.0 / M])
    return (y - y.mean(0)) * weights


def estimate(k, n, amp=AMP, duration=BUDGET):
    return R0 * n**6 / amp * np.sqrt(k / duration)


def main():
    inv = []
    timing = []
    summary = []
    noise = []
    budget = []
    cross = {}
    for f in sorted(DATA.glob("*.csv")):
        inv.append(
            {"file": str(f.relative_to(ROOT)), "sha256": hashlib.sha256(f.read_bytes()).hexdigest()}
        )
    assert len(inv) == 9
    for tag in ("a", "b", "small"):
        warm = load("warm", tag)
        for kind in ("quick", "full"):
            x = load(kind, tag)
            a = x[x["n"] == 4]
            s = a["total_s"]
            timing.append(
                {
                    "stream": tag,
                    "L": int(warm[-1]["L"]),
                    "mode": kind,
                    "outer": len(a),
                    "warm_s_once": warm["cpu_s"].sum(),
                    "cpu_s": s.sum(),
                    "wall_s": a["wall_s"].sum(),
                    "per_outer_s": s.mean(),
                    "update_s": a["update_s"].mean(),
                    "inner_s": a["inner_s"].mean(),
                    "read_s": a["read_s"].mean(),
                    "energy": a["energy"].mean(),
                    "rms_m": np.mean(a["m"] ** 2) ** 0.5,
                }
            )
    for kind in ("quick", "full"):
        for L, tags in ((96, ["small"]), (348, ["a", "b"])):
            samples = [load(kind, t) for t in tags]
            data = np.concatenate(samples)
            for n in NS:
                x = data[data["n"] == n]
                if not len(x):
                    continue
                y = np.stack([x[c] for c in ("q", "t", "A", "M")], axis=1)
                mu = y.mean(0)
                t = x["total_s"].mean()
                K = [kspace(x, j) for j in (1, 2, 3)]
                temp = np.var(y[:, 2], ddof=1) * t
                within = np.mean([np.var(b["A"][b["n"] == n], ddof=1) for b in samples]) * t
                err = y.std(axis=0, ddof=1) / np.sqrt(len(x))
                snA = mu[2] / err[2]
                snM = mu[3] / err[3]
                resolved = snA > 3 and snM > 5
                if resolved:
                    R = ratio(mu)
                    jk = ratio((y.sum(axis=0) - y) / (len(y) - 1))
                    se = jk.std() * np.sqrt(len(y) - 1)
                else:
                    R = se = ""
                row = {
                    "L": L,
                    "mode": kind,
                    "n": n,
                    "outer": len(x),
                    "planes_A": x["na"][0],
                    "seconds_per_outer": t,
                    "q": mu[0],
                    "q_se_ind": err[0],
                    "t": mu[1],
                    "t_se_ind": err[1],
                    "A": mu[2],
                    "A_se_ind": err[2],
                    "M": mu[3],
                    "M_se_ind": err[3],
                    "A_over_se": snA,
                    "M_over_se": snM,
                    "R": R,
                    "R_se_ind": se,
                    "A_n6": mu[2] * n**6,
                    "longitudinal_A": x["parallel"].mean(),
                }
                summary.append(row)
                noise.append(
                    {
                        "L": L,
                        "mode": kind,
                        "n": n,
                        "k_A_36": K[0],
                        "k_A_9": K[1],
                        "k_A_4": K[2],
                        "k_A_time": temp,
                        "k_A_within": within,
                        "time_over_spatial": temp / K[0],
                    }
                )
                if L == 348:
                    eta = linear_noise(y, n, AMP)
                    full_se = eta.sum(axis=1).std(ddof=1) * np.sqrt(t / BUDGET)
                    magnetic_se = eta[:, [0, 1, 3]].sum(axis=1).std(ddof=1) * np.sqrt(t / BUDGET)
                    sigma = estimate(K[0], n)
                    budget.append(
                        {
                            "n": n,
                            "mode": kind,
                            "k_A": K[0],
                            "R_se_600k": sigma,
                            "R_se_600k_amp008": estimate(K[0], n, 0.08),
                            "R_se_600k_amp018": estimate(K[0], n, 0.18),
                            "R_se_600k_9tiles": estimate(K[1], n),
                            "R_se_600k_4tiles": estimate(K[2], n),
                            "R_se_600k_time_A": estimate(temp, n),
                            "R_se_600k_time_all": full_se,
                            "R_se_600k_time_spin": magnetic_se,
                            "R_se_800outer": estimate(K[0], n, duration=800 * t),
                            "hours_to_003": sigma**2 * 600000 / 0.03**2,
                            "hours_to_001": sigma**2 * 600000 / 0.01**2,
                            "geometry_factor": (2 * n / L) ** P,
                        }
                    )
                    if kind == "full":
                        cross[n] = (columns(x), t)
    for name, rows in [
        ("manifest.csv", inv),
        ("timing.csv", timing),
        ("pilot.csv", summary),
        ("noise.csv", noise),
        ("budget.csv", budget),
    ]:
        save(name, rows)
    # All selected n are measured on one configuration stream. Both the
    # factor and signed correlation of the two estimates enter the final error.
    grid = np.array([174, 218, 260, 348])
    W = np.linalg.pinv(np.stack((np.ones(len(grid)), (grid / 348.0) ** (-P)), axis=1))[0]
    gamma = np.sqrt(len(grid) * (W @ W))
    print("radial", RADIAL, "cube", 348**3, "fraction", 348**3 / RADIAL - 1)
    print("volume weights", W, "factor", gamma)
    rows = []
    for n1, n2 in [(12, 16), (16, 20), (16, 24), (20, 24), (16, 32), (24, 32)]:
        aa, t = cross[n1]
        bb, _ = cross[n2]
        X = np.stack([aa, bb], axis=2)
        E = X - X.mean(axis=1, keepdims=True)
        K = np.einsum("nli,nlj->ij", E, E) * t / (len(X) * 35 * 36)
        G = np.diag([R0 * n**6 / AMP for n in (n1, n2)])
        C = G @ K @ G * gamma**2 / BUDGET
        for a in (2.0, 1.0, 0.83, P - 1):
            factor = (n2 / n1) ** a
            weights = np.array([-1, factor]) / (factor - 1)
            sd = np.sqrt(weights @ C @ weights)
            rows.append(
                {
                    "n1": n1,
                    "n2": n2,
                    "exponent": a,
                    "volume_factor": gamma,
                    "rho_A": K[0, 1] / np.sqrt(K[0, 0] * K[1, 1]),
                    "intercept_se": sd,
                    "se_amp008": sd * AMP / 0.08,
                    "se_amp018": sd * AMP / 0.18,
                    "core_hours_to_003": 600000 * (sd / 0.03) ** 2,
                }
            )
    save("intercept.csv", rows)
    for a in timing:
        print(a["stream"], a["mode"], round(a["per_outer_s"], 3), round(a["energy"], 6))
    for r in budget:
        if r["mode"] == "full" and r["n"] >= 8:
            print(
                r["n"],
                *[
                    f"{r[k]:.3g}"
                    for k in [
                        "k_A",
                        "R_se_600k",
                        "R_se_600k_time_all",
                        "R_se_600k_time_spin",
                        "hours_to_003",
                    ]
                ],
            )


if __name__ == "__main__":
    main()
