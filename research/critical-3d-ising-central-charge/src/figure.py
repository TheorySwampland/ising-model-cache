# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5","matplotlib==3.11.2"]
# ///
"""Rebuild figures from the reported tables. No CFT benchmark enters a fit."""

import csv

import matplotlib

matplotlib.use("Agg")
import numpy as np
from matplotlib import font_manager
from matplotlib import pyplot as plt
from matplotlib.ticker import NullLocator

from stats import REFERENCE, REPORT

available = {t.name for t in font_manager.fontManager.ttflist}
zh = next(
    (
        n
        for n in (
            "PingFang SC",
            "Noto Sans CJK SC",
            "Hiragino Sans GB",
            "Arial Unicode MS",
            "Microsoft YaHei",
            "Heiti SC",
        )
        if n in available
    ),
    "DejaVu Sans",
)
ink = "#192E42"
slate = "#51677A"
teal = "#087E74"
blue = "#2652AA"
orange = "#B44B21"
purple = "#7650A5"
grid = "#DDE4E9"
cols = {32: "#899AA9", 48: blue, 64: teal, 80: orange, 96: purple}
plt.rcParams.update(
    {
        "font.family": [zh, "DejaVu Sans"],
        "font.size": 11,
        "axes.edgecolor": grid,
        "axes.linewidth": 0.75,
        "axes.labelcolor": slate,
        "xtick.color": slate,
        "ytick.color": slate,
        "text.color": ink,
        "axes.spines.right": False,
        "axes.spines.top": False,
        "axes.spines.left": False,
        "xtick.major.size": 0,
        "ytick.major.size": 0,
        "axes.unicode_minus": False,
        "mathtext.fontset": "dejavusans",
        "legend.frameon": False,
        "axes.axisbelow": True,
        "axes.titlelocation": "left",
        "axes.titleweight": "normal",
        "axes.titlecolor": ink,
    }
)


def table(file, **sel):
    with (REPORT / file).open() as f:
        return [r for r in csv.DictReader(f) if all(r[k] == str(v) for k, v in sel.items())]


def values(rows, key):
    return np.array([float(r[key]) for r in rows])


def base(title, sub, caption):
    fig, axes = plt.subplots(1, 3, figsize=(15.9, 6.2), gridspec_kw={"width_ratios": [1, 1, 1.04]})
    fig.subplots_adjust(left=0.055, right=0.981, top=0.695, bottom=0.226, wspace=0.245)
    fig.text(0.04, 0.91, title, fontsize=22, color=ink, weight="normal")
    fig.text(0.04, 0.84, sub, fontsize=12.5, color=slate)
    fig.add_artist(plt.Line2D([0.04, 0.98], [0.805, 0.805], color=grid, lw=1))
    fig.add_artist(plt.Line2D([0.04, 0.98], [0.123, 0.123], color=grid, lw=1))
    fig.text(0.04, 0.055, caption, fontsize=10.6, color=slate)
    for ax in axes:
        ax.yaxis.grid(True, color=grid, lw=0.8)
        ax.tick_params(pad=6)
        ax.set_xlabel("格距数 n", labelpad=7)
        ax.set_xticks(np.arange(4, 9))
        ax.set_xlim(3.7, 8.3)
    return fig, axes


def logy(ax, ticks, minimum, maximum):
    ax.set_yscale("log")
    ax.set_ylim(minimum, maximum)
    ax.set_yticks(ticks, [f"{x:g}×" for x in ticks])
    ax.yaxis.set_minor_locator(NullLocator())
    ax.axhline(1, color="#6C8398", lw=1.2, ls="--")


def group_line(ax, x, rows, val, col, label, marker="o", ci=False):
    y = values(rows, val)
    err = [y - values(rows, "lo95"), values(rows, "hi95") - y] if ci else values(rows, val + "_se")
    ax.plot(x, y, color=col, lw=1.65, alpha=0.72, zorder=2)
    ax.errorbar(
        x,
        y,
        yerr=err,
        fmt=marker,
        color=col,
        markeredgecolor="white",
        markeredgewidth=0.7,
        elinewidth=1.4,
        capsize=3.4,
        label=label,
        ms=6.8,
        zorder=3,
    )


def key(ax, loc="upper right", ncol=1):
    ax.legend(
        loc=loc,
        ncol=ncol,
        columnspacing=0.95,
        handlelength=1.1,
        handletextpad=0.38,
        fontsize=10.2,
        labelspacing=0.38,
        borderaxespad=0.25,
    )


def overview():
    fig, (a, b, c) = base(
        "从三维 Ising 格点读出中心荷",
        "统计收益随距离改变。右图保留周期盒的原始读数，便于对照有限尺度偏差。",
        "左图比较相对标准误相同时的工时，中图比较绝对标准误相同时的工时。两图误差线为 95% 重采样区间，右图为一个统计标准误。",
    )
    a.set_title("同批估计维数能省多少时间", pad=19, fontsize=14)
    logy(a, [1, 2, 5, 10, 20, 50], 0.67, 62)
    for L, dx, m in [(48, -0.1, "o"), (64, 0, "s"), (80, 0.1, "D")]:
        d = table("normalization.csv", L=L, group=2)
        group_line(a, values(d, "n") + dx, d, "work_gain", cols[L], f"$L={L}$", m, True)
    key(a)
    a.text(0.4, 0.62, "基准为固定维数", transform=a.transAxes, color=slate, fontsize=10.5)
    b.set_title("局部求和与分层采样的收益", pad=19, fontsize=14)
    logy(b, [0.1, 0.3, 1, 3, 10, 30], 0.055, 45)
    for method, dx, label, col, m in [
        ("ball", -0.04, "25 自旋求和", purple, "s"),
        ("slab128", 0.04, "分层，128 次", teal, "o"),
    ]:
        d = table("cost.csv", method=method)
        group_line(b, values(d, "n") + dx, d, "gain_vs_star", col, label, m, True)
    key(b, "upper left")
    b.text(
        0.975,
        0.17,
        "基准为 7 自旋求和，L = 32",
        transform=b.transAxes,
        color=slate,
        fontsize=10.5,
        ha="right",
    )
    c.set_title("有限盒比值与自举基准", pad=19, fontsize=14)
    c.set_ylim(0.31, 1.03)
    c.set_yticks([0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0])
    c.axhline(REFERENCE, ls=(0, (4, 2)), lw=1.5, color=ink)
    c.text(8.16, REFERENCE + 0.016, "0.946539", color=ink, ha="right", fontsize=10)
    for L, dx, m in [
        (32, -0.16, "o"),
        (48, -0.08, "s"),
        (64, 0, "D"),
        (80, 0.08, "^"),
        (96, 0.16, "v"),
    ]:
        d = table("finite.csv", L=L)
        group_line(c, values(d, "n") + dx, d, "R", cols[L], f"$L={L}$", m)
    key(c, "lower left", 3)
    fig.savefig(REPORT / "overview.png", dpi=148)
    plt.close(fig)


def diagnostics():
    fig, (a, b, c) = base(
        "格距、方向与外推的影响",
        "改变倍数只作用于维数估计。旋转分离方向可以检验应力二点函数的张量结构。",
        "误差线为一个统计标准误。右图用 n = 4 至 8 做相关拟合。四个单幂模型的卡方均超过 14，自由度为 3，截距仅用于检查模型敏感性。",
    )
    a.set_title("倍数 b 对有效维数的影响", pad=19, fontsize=14)
    a.set_xlim(1.12, 4.1)
    a.set_xticks([1.25, 1.5, 2, 2.5, 3, 3.5, 4], ["1.25", "1.5", "2", "2.5", "3", "3.5", "4"])
    a.set_ylim(0.245, 0.55)
    a.set_xlabel("距离比 b", labelpad=7)
    a.axhline(0.518148806, color=ink, lw=1.4, ls="--")
    a.text(4.03, 0.525, "自举 0.518149", ha="right", fontsize=10)
    for L, m in [(32, "o"), (48, "s"), (64, "D"), (80, "^")]:
        d = [r for r in table("scale.csv", L=L, n=4) if r["b"] != "external"]
        group_line(a, values(d, "b"), d, "delta", cols[L], f"$L={L}$", m)
    key(a, "lower left", 2)
    b.set_title("纵向与横向剪切关联之比", pad=19, fontsize=14)
    b.set_ylim(0.7, 4.9)
    b.axhline(1, ls="--", color=ink, lw=1.3)
    b.text(0.03, 0.12, "纯应力项为 1", transform=b.transAxes, color=slate, fontsize=10)
    for L, dx, m in [
        (32, -0.16, "o"),
        (48, -0.08, "s"),
        (64, 0, "D"),
        (80, 0.08, "^"),
        (96, 0.16, "v"),
    ]:
        d = table("finite.csv", L=L)
        group_line(b, values(d, "n") + dx, d, "long_ratio", cols[L], f"$L={L}$", m)
    key(b, "upper left", 3)
    c.set_title("距离修正幂改变极限估计", pad=19, fontsize=14)
    c.set_xlabel("$C_T/C_B$", labelpad=7)
    rows = table("fit.csv", volume="all-large", quantity="R", nmin=4)
    rows = [r for r in rows if "+" not in r["powers"]]
    ticks = np.arange(len(rows))[::-1]
    v = values(rows, "intercept")
    se = values(rows, "intercept_se")
    lo = min(0.78, min(v - se) - 0.025)
    hi = max(1.29, max(v + se) + 0.05)
    c.set_xlim(lo, hi)
    c.set_xticks(np.arange(0.8, hi, 0.1))
    c.set_yticks(ticks, [f"$n^{{-{r['powers']}}}$" for r in rows])
    c.set_ylim(-0.6, len(rows) - 0.2)
    c.axvline(REFERENCE, color=ink, ls="--", lw=1.3)
    c.errorbar(v, ticks, xerr=se, color=blue, fmt="o", capsize=4, ms=7)
    c.text(REFERENCE + 0.009, len(rows) - 0.52, "自举", color=slate, fontsize=10.2)
    for x, y in zip(v, ticks):
        c.text(
            x + 0.042 if abs(x - REFERENCE) < 0.025 else x,
            y + 0.17,
            f"{x:.3f}",
            ha="center",
            color=blue,
            fontsize=10.4,
        )
    fig.savefig(REPORT / "diagnostic.png", dpi=148)
    plt.close(fig)


if __name__ == "__main__":
    overview()
    diagnostics()
