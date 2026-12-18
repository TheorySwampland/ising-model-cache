"""Block-wise inference for the local measurement. One row per saved MC block."""

import csv
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
REPORT = ROOT / "report"
REPORT.mkdir(exist_ok=True)
SEED = 2026121701
BETA = 0.221654626
REFERENCE = 0.946538675


def load(path):
    with path.open() as f:
        head = f.readline().split()
    meta = dict(pair.split("=") for pair in head[2:])
    meta = {
        key: (v if key == "mode" else float(v) if key == "beta" else int(v))
        for key, v in meta.items()
    }
    x = np.genfromtxt(path, names=True, skip_header=1, delimiter=",", dtype=None, encoding="utf8")
    assert meta["beta"] == BETA
    count = meta["blocks"]
    for n in np.unique(x["n"]):
        a = x[x["n"] == n]
        for method in np.unique(a["method"]) if "method" in a.dtype.names else [None]:
            r = a[a["method"] == method] if method else a
            np.testing.assert_array_equal(r["block"], np.arange(count))
    return meta, x


def read_set(folder, pattern="*.csv"):
    return [load(f) for f in sorted((DATA / folder).glob(pattern))]


def write(name, rows):
    rows = list(rows)
    with (REPORT / name).open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        for row in rows:
            w.writerow(
                {
                    k: format(v, ".10g") if isinstance(v, (float, np.floating)) else v
                    for k, v in row.items()
                }
            )


def quantity(x, suffix=""):
    return np.stack([x[k + suffix] for k in ("q", "t", "A", "M")], axis=-1)


def delta(q, t, b=2):
    return np.log(q / t) / (2 * np.log(b))


def charge(x):
    q, t, a, m = np.moveaxis(x, -1, 0)
    return 48 * delta(q, t) ** 2 * t**2 * a / m**2


def gradient(x):
    q, t, a, m = np.moveaxis(x, -1, 0)
    d = np.log(q / t)
    f = 12 * (t / (m * np.log(2))) ** 2
    return np.stack(
        (2 * f * a * d / q, 2 * f * a * d * (d - 1) / t, f * d * d, -2 * f * a * d * d / m), axis=-1
    )


def mean_se(x):
    return x.mean(axis=0), x.std(axis=0, ddof=1) / np.sqrt(len(x))


def jack(x, fun=charge):
    n = len(x)
    leave = fun((x.sum(axis=0) - x) / (n - 1))
    return fun(x.mean(axis=0)), leave.std(axis=0) * np.sqrt(n - 1)


def group(x, k):
    assert len(x) % k == 0
    return x.reshape(len(x) // k, k, *x.shape[1:]).mean(axis=1)


def corr(y):
    return np.corrcoef(y[:-1], y[1:])[0, 1]


def signals(y):
    mx, se = mean_se(y)
    r, re = jack(y)
    d, de = jack(y, lambda x: delta(x[..., 0], x[..., 1]))
    vals = {"delta": d, "delta_se": de, "R": r, "R_se": re}
    for a, b, k in zip(mx, se, ["q", "t", "A", "M"]):
        vals[k] = a
        vals[k + "_se"] = b
    return vals
