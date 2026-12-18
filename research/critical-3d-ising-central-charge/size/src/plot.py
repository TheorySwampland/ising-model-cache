# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5", "matplotlib==3.11.2"]
# ///
"""Comparison of the pilot and fixed-budget statistical projections."""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import numpy as np
from matplotlib import font_manager
from matplotlib import pyplot as plt
from matplotlib.ticker import NullLocator

out = Path(__file__).resolve().parents[1] / "report"
ink = "#172B40"
grey = "#516479"
blue = "#234DA3"
teal = "#007E72"
orange = "#AC4B24"
grid = "#DCE5ED"


def rows(name, **select):
    with (out / name).open() as f:
        return [r for r in csv.DictReader(f) if all(r[k] == str(v) for k, v in select.items())]


def get(tab, key):
    return np.array([float(row[key]) for row in tab])


def main():
    fonts = {t.name for t in font_manager.fontManager.ttflist}
    zh = next(
        (
            t
            for t in [
                "PingFang SC",
                "Noto Sans CJK SC",
                "Hiragino Sans GB",
                "Microsoft YaHei",
                "Arial Unicode MS",
            ]
            if t in fonts
        ),
        "DejaVu Sans",
    )
    plt.rcParams.update(
        {
            "font.family": [zh, "DejaVu Sans"],
            "axes.edgecolor": grid,
            "font.size": 11.5,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.spines.left": False,
            "legend.frameon": False,
            "text.color": ink,
            "axes.labelcolor": grey,
            "axes.titlecolor": ink,
            "xtick.color": grey,
            "ytick.color": grey,
            "xtick.major.size": 0,
            "ytick.major.size": 0,
            "axes.axisbelow": True,
            "axes.unicode_minus": False,
        }
    )
    fig, (a, b) = plt.subplots(1, 2, figsize=(13.8, 6.4))
    fig.subplots_adjust(left=0.073, right=0.975, top=0.69, bottom=0.235, wspace=0.245)
    fig.text(0.045, 0.9, "同等格点规模下，中心荷能测多准？", fontsize=21)
    fig.text(
        0.045,
        0.822,
        "左图为周期立方盒的短跑数据，右图为按实测剪切噪声推算的单一尺寸统计误差。",
        fontsize=12.2,
        color=grey,
    )
    fig.add_artist(plt.Line2D([0.045, 0.973], [0.784, 0.784], color=grid))
    fig.add_artist(plt.Line2D([0.045, 0.973], [0.127, 0.127], color=grid))
    for ax in [a, b]:
        ax.grid(axis="y", color=grid, lw=0.8)
        ax.set_xlabel("格距数 n", labelpad=8)
        ax.tick_params(pad=6)
    a.set_title("实测比值与自举基准", loc="left", pad=16)
    for L, c, m, dx in [(96, blue, "s", -0.06), (348, teal, "o", 0.06)]:
        tab = [r for r in rows("pilot.csv", mode="full", L=L) if 4 <= int(r["n"]) <= 8 and r["R"]]
        x = get(tab, "n")
        y = get(tab, "R")
        err = get(tab, "R_se_ind")
        a.errorbar(
            x + dx,
            y,
            yerr=err,
            color=c,
            fmt=m + "-",
            markersize=6.4,
            capsize=4,
            label=f"L = {L}",
            lw=1.6,
        )
    a.axhline(0.946538675, lw=1.2, ls="--", color=ink)
    a.text(8.2, 0.957, "自举 0.946539", ha="right", fontsize=10.3)
    a.set_xlim(3.72, 8.3)
    a.set_xticks(range(4, 9))
    a.set_ylim(0.58, 1.01)
    a.legend(loc="lower left", ncol=2)
    b.set_title("集中投入 60 万核时的条件预测", loc="left", pad=16)
    b.set_yscale("log")
    b.set_xlim(11, 33)
    b.set_ylim(0.000035, 0.36)
    b.set_yticks([0.0001, 0.001, 0.01, 0.1], ["0.0001", "0.001", "0.01", "0.1"])
    b.yaxis.set_minor_locator(NullLocator())
    b.set_xticks([12, 16, 20, 24, 28, 32])
    for method, label, c, m in [
        ("quick", "内层 32 次", orange, "s"),
        ("full", "内层 384 次", teal, "o"),
    ]:
        tab = [r for r in rows("budget.csv", mode=method) if int(r["n"]) >= 12]
        x = get(tab, "n")
        y = get(tab, "R_se_600k")
        b.plot(x, y, m + "-", color=c, label=label, ms=5, lw=1.7)
        if method == "full":
            b.fill_between(
                x,
                get(tab, "R_se_600k_amp018"),
                get(tab, "R_se_600k_amp008"),
                color=c,
                alpha=0.15,
                lw=0.0,
            )
    b.axhline(0.029, color=ink, lw=1.1, ls="--")
    b.text(11.6, 0.033, "0.029", fontsize=10.3)
    b.legend(loc="lower right")
    fig.text(
        0.045,
        0.066,
        "左图误差条仅表示短跑内的统计波动。右图色带反映信号幅度假设，虚线为文献换算值的误差量级。预测不含自相关修正和两次外推的误差。",
        color=grey,
        fontsize=10.35,
    )
    fig.savefig(out / "budget.png", dpi=148)
    plt.close(fig)


if __name__ == "__main__":
    main()
