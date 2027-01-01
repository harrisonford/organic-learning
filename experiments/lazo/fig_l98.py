"""Figure of L97 and L98: how fast the same seven brains settle into each pull with three ways of searching. The lives of L80 (see-saw lit at 14 mV), the same with cells that tire
slowly, and the same with the see-saw at 8 mV all life. Static PNG, in English. python -m experiments.lazo.fig_l98 [out.png [seeds]]"""
import sys
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from .fig_l80 import FACE, GRID, INK, SOFT  # noqa: E402
from .look_leap import minutes  # noqa: E402

ARMS = (("l80", "#257de0", "Strong search"), ("l98", "#f47230", "Strong search, with cells that tire slowly"), ("l98soft", "#00b894", "Softer search"))


def lives(folder, pull, seeds):
    out = []
    for s in seeds:
        if (p := Path("out/lazo", folder, f"six_own_{s}.npz")).exists():
            with np.load(p) as z:
                out += [minutes(e)[0] for q, e in zip(z["pulls"], z["err"]) if q == pull and np.isfinite(e).all()]
    return np.array([x for x in out if len(x) == 10])


if __name__ == "__main__":
    seeds = [int(s) for s in (sys.argv[2] if len(sys.argv) > 2 else "41,42,43,44,45,46,47").split(",")]
    plt.rcParams.update({"font.family": ["DejaVu Sans"], "font.size": 10, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT})
    fig, axs = plt.subplots(1, 2, figsize=(10, 5), dpi=160, facecolor=FACE, sharey=True)
    keys, x = [], np.arange(1, 11)
    for ax, (pull, name) in zip(axs, ((-180, "The body pulls to the right"), (180, "The body pulls to the left"))):
        ax.set_facecolor(FACE)
        for folder, color, label in ARMS:
            Y = lives(folder, pull, seeds)
            if not len(Y):
                continue
            for y in Y:
                ax.plot(x, y, color=color, lw=.8, alpha=.3, solid_capstyle="round")
            h, = ax.plot(x, Y.mean(0), color=color, lw=2.4, marker="o", ms=6, mec=FACE, mew=1.5, solid_joinstyle="round", zorder=5)
            if ax is axs[0]:
                keys.append((h, f"{label} (mean of {len(Y)} brains)"))
            print(name, "|", label, len(Y), Y.mean(0).round(2).tolist())
        ax.set_title(name, loc="left", fontsize=10.5, color=INK)
        ax.set(xlim=(.6, 10.4), ylim=(-.02, 1.05), xlabel="Minute in this body")
        ax.set_xticks(x), ax.set_yticks(np.arange(0, 1.01, .25))
        ax.grid(axis="y", color=GRID, lw=1), ax.set_axisbelow(True)
        for s in ("top", "right", "left"):
            ax.spines[s].set_visible(False)
        ax.spines["bottom"].set_color("#bdbdbd"), ax.tick_params(length=0)
    axs[0].set_ylabel("Share of the minute with the target ahead")
    fig.legend(*zip(*keys), loc="upper left", bbox_to_anchor=(.065, .925), ncol=1, frameon=False, fontsize=10, handlelength=1.6, labelcolor=INK)
    fig.text(.07, .945, "With a softer search, every brain settles into the body that pulls to the right", fontsize=12.5, fontweight="bold", color=INK)
    fig.subplots_adjust(left=.07, right=.985, top=.70, bottom=.11, wspace=.06)
    out = sys.argv[1] if len(sys.argv) > 1 else "docs/loops/plasticidad/l98.png"
    fig.savefig(out, facecolor=FACE)
    print(out)
