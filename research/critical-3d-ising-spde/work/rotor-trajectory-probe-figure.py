# /// script
# dependencies = ["matplotlib>=3.7,<4"]
# ///
"""Render the m=16 comparison from the archived rotor trajectory summary."""

import argparse
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.transforms import ScaledTranslation


OUT = Path(__file__).resolve().parents[1] / "output"
CLOCKS = (1/16, 1/4, 1, 4, 8, 16)
OBSERVABLES = ("hard_binder", "harmonic_binder", "cubic_bracket_binder")
STYLES = {
    6: ("#176399", "o", "solid"),
    8: ("#AC4C19", "s", (0, (5, 2))),
    12: ("#26735A", "^", (0, (1.5, 1.5))),
}


def select(summary):
    entries = {}
    with summary.open(newline="") as stream:
        for row in csv.DictReader(stream):
            radius, mesh = int(row["R"]), int(row["m"])
            if mesh != 16 or radius not in STYLES:
                continue
            comparison, metric = row["comparison"], row["metric"]
            if comparison == "physical" and metric == "cancellation_fraction":
                index = float(row["u"])
            elif comparison == "static" and metric in OBSERVABLES:
                index = metric
            else:
                continue
            key = radius, index
            if key in entries:
                raise ValueError(f"Repeated estimate for {key}")
            entries[key] = float(row["estimate"]), float(row["se"])
    return entries


def plot(summary, output):
    entries = select(summary)
    plt.rcParams.update({
        "font.size": 10,
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.labelcolor": "#202B34",
        "text.color": "#202B34",
        "xtick.color": "#35424C",
        "ytick.color": "#35424C",
    })
    fig, (clock, static) = plt.subplots(1, 2, figsize=(9.25, 4.12),
                                       gridspec_kw={"width_ratios": (1.14, 1)})
    fig.subplots_adjust(left=.084, right=.98, bottom=.16, top=.77, wspace=.31)
    clock.set_title("A   Magnetization dynamics", loc="left", pad=12)
    static.set_title("B   Equilibrium estimates", loc="left", pad=12)
    for ax in (clock, static):
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#D9DEE2", linewidth=.65)
        ax.tick_params(axis="both", direction="out", length=3, pad=4)
        for side in ("left", "bottom"):
            ax.spines[side].set_color("#77838C")
            ax.spines[side].set_linewidth(.7)

    handles = []
    for group, (radius, (color, marker, line)) in enumerate(STYLES.items()):
        style = dict(color=color, marker=marker, markerfacecolor="white",
                     markeredgewidth=1.3, markersize=5.3, capsize=2.3, elinewidth=1)
        means, errors = zip(*(entries[radius, u] for u in CLOCKS))
        # All boxes use the same clocks. Offset markers only, in printer points,
        # so simultaneous errors can be read where the means nearly coincide.
        clock.plot(CLOCKS, means, linestyle=line, color=color, linewidth=1.25)
        shift = ScaledTranslation((group-1)*4/72, 0, fig.dpi_scale_trans)
        clock.errorbar(CLOCKS, means, yerr=errors, linestyle="none",
                       transform=clock.transData+shift, **style)
        offset = .16*(group-1)
        x = [i+offset for i in range(len(OBSERVABLES))]
        means, errors = zip(*(entries[radius, metric] for metric in OBSERVABLES))
        static.errorbar(x, means, yerr=errors, linestyle="none", **style)
        side = 2*radius+1
        handles.append(Line2D([], [], color=color, linestyle=line, marker=marker,
                              markerfacecolor="white", markeredgewidth=1.3, markersize=5.3,
                              linewidth=1.25, label=fr"${side}^3$"))

    clock.set_xscale("log", base=2)
    clock.set_xticks(CLOCKS, ("1/16", "1/4", "1", "4", "8", "16"))
    clock.set_xlim(.05, 20)
    clock.set_yticks([0, .25, .5, .75, 1])
    clock.set_ylim(-.015, 1.02)
    clock.set_xlabel(r"Natural time  $u=S_Rt$", labelpad=6)
    clock.set_ylabel("Cancellation fraction")
    static.set_xticks(range(3), ("Hard-spin\nBinder", "Harmonic\nBinder", "Cubic\nbracket"))
    static.set_xlim(-.43, 2.43)
    static.set_yticks([.5, .6, .7, .8, .9])
    static.set_ylim(.46, .91)
    static.set_ylabel("Normalized fourth-order readout")

    fig.text(.084, .935, "Free box", va="center", fontsize=10)
    fig.legend(handles=handles, loc="center left", bbox_to_anchor=(.156, .935),
               ncol=3, frameon=False, handlelength=2.2, columnspacing=1.3, borderaxespad=0)
    fig.text(.98, .935, r"$m=16$   ·   Error bars show ±1 SE", ha="right",
             va="center", fontsize=9, color="#42515D")
    fig.savefig(output, dpi=220, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--summary", type=Path, default=OUT / "rotor-trajectory-probe.summary.csv")
    parser.add_argument("--output", type=Path, default=OUT / "rotor-trajectory-probe.png")
    args = parser.parse_args()
    plot(args.summary, args.output)
