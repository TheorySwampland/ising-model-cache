# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5"]
# ///
"""Forecast an intercept using all simultaneously measured even distances."""

import numpy as np

from estimate import AMP, BUDGET, NS, R0, P, columns, load, save


def noise(records, ns):
    v = np.stack([columns(records[records["n"] == n]) for n in ns], axis=-1)
    z = (v - v.mean(axis=1, keepdims=True)) * ns**6 * (R0 / AMP)
    cov = np.einsum("ijk,ijl->kl", z, z) / (len(v) * 35 * 36)
    return cov * records["total_s"].mean() / BUDGET


def weights(design, cov):
    # Whiten the observations before a QR/SVD solve. Check reproduction of a
    # constant and exact rejection of each specified power.
    chol = np.linalg.cholesky(cov)
    first = np.linalg.pinv(np.linalg.solve(chol, design))[0]
    w = np.linalg.solve(chol.T, first)
    np.testing.assert_allclose(w @ design, np.eye(design.shape[1])[0], atol=1e-8)
    return w


def main():
    samples = [load("full", letter) for letter in ("a", "b")]
    z = np.array([174.0, 218.0, 260.0, 348.0])
    v = np.linalg.pinv(np.stack((np.ones_like(z), (z / z.max()) ** (-P)), axis=1))[0]
    multiple = len(z) * (v @ v)
    rows = []
    for lo, hi in ((12, 24), (16, 24), (16, 32), (20, 32), (24, 32)):
        ns = np.array([n for n in NS if lo <= n <= hi])
        c = multiple * noise(np.concatenate(samples), ns)
        a, b = [multiple * noise(table, ns) for table in samples]
        for powers in (
            (2.0,),
            (1.0,),
            (0.83,),
            (P - 1,),
            (0.83, 2.0),
            (P - 1, 2.0),
            (P - 1, 0.83, 2.0),
        ):
            H = np.stack([(ns / 16.0) ** (-p) for p in (0.0, *powers)], axis=1)
            w = weights(H, c)
            wa, wb = weights(H, a), weights(H, b)
            sigma = np.sqrt(w @ c @ w)
            cv = np.sqrt(0.5 * (wa @ b @ wa + wb @ a @ wb))
            rows.append(
                {
                    "nmin": lo,
                    "nmax": hi,
                    "distances": len(ns),
                    "powers": "+".join(f"{p:.6g}" for p in powers),
                    "dof": len(ns) - len(powers) - 1,
                    "intercept_se": sigma,
                    "cross_se": cv,
                    "sum_abs_weights": abs(w).sum(),
                    "se_amp008": sigma * AMP / 0.08,
                    "se_amp018": sigma * AMP / 0.18,
                    "hours_to_003": BUDGET / 3600 * (sigma / 0.03) ** 2,
                    "weights": " ".join(f"{x:.6g}" for x in w),
                }
            )
            if lo == 16 and hi == 24:
                print(powers, f"stat {sigma:.4f}, reciprocal check {cv:.4f}")
    save("window.csv", rows)


if __name__ == "__main__":
    main()
