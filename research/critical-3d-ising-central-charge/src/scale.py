# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5"]
# ///
"""Vary only the two distances in the magnetic-dimension estimate at fixed stress geometry."""

import numpy as np

from stats import delta, group, jack, read_set, write

SREF = 0.518148806


def analyze():
    estimates = []
    for L in (32, 48, 64, 80):
        series = read_set("probe", f"l{L}-*.csv")
        for n in [4, 5, 6]:
            for m in [*range(n + 1, 9), 10, 12, 14, 16, 0]:
                data = []
                for meta, z in series:
                    y = z[z["n"] == n]
                    if m == 0:
                        w = y["q"]
                    elif m <= 8:
                        w = z[z["n"] == m]["q"]
                    else:
                        w = z[z["n"] == m // 2]["t"]
                    if not len(w):
                        continue
                    data.append(group(np.array([y["q"], w, y["t"], y["A"], y["M"]]).T, 2))
                    # q(8) computed directly should agree with the translated pair at +/-4.
                    np.testing.assert_allclose(
                        z[z["n"] == 8]["q"], z[z["n"] == 4]["t"], atol=2.0e-13, rtol=0
                    )
                y = np.concatenate(data)

                def d(x, m=m, n=n):
                    if m == 0:
                        return np.full_like(x[..., 0], SREF)
                    return delta(x[..., 0], x[..., 1], m / n)

                def f(x):
                    return 48 * d(x) ** 2 * x[..., 2] ** 2 * x[..., 3] / x[..., 4] ** 2

                s, se = jack(y, d)
                R, err = jack(y, f)
                _, diag = jack(y, lambda x: d(x) * x[..., 2])
                baseline = np.std(y[:, 2], ddof=1) / np.sqrt(len(y)) / y[:, 2].mean()
                rel = diag / (s * y[:, 2].mean())
                estimates.append(
                    {
                        "L": L,
                        "n": n,
                        "m": m,
                        "b": m / n if m else "external",
                        "delta": s,
                        "delta_se": se,
                        "R": R,
                        "R_se": err,
                        "readout_noise_ratio": rel / baseline,
                    }
                )
    write("scale.csv", estimates)
    for z in estimates:
        if z["n"] == 4:
            print(
                f"L={z['L']} b={z['b']} D={z['delta']:.5g} ± {z['delta_se']:.2g}, "
                f"R={z['R']:.5g} ±{z['R_se']:.2g} rel={z['readout_noise_ratio']:.3f}"
            )


if __name__ == "__main__":
    analyze()
