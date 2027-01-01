"""Figure of L82: how long it stays near the target while it drives, one brain per line, through two bodies; the lives that learn from another one's signal are added once they are there.
Static PNG, in English. python -m experiments.lazo.fig_l82 [out.png]"""
import sys
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from .fig_l80 import FACE, GRID, INK, SOFT  # noqa: E402

ARMS = (("own", "#257de0", "Learns from its own cells"), ("lent", "#00b894", "Learns from the cells of another life"))
STAGES, PAIR, BOUT = ("Turns are inverted", "… and the body pulls to one side"), 2, .75     # encounters per point; minutes of each


def lives(arm):
    for p in sorted(Path("out/lazo/l82").glob(f"{arm}_4?.npz")):
        with np.load(p) as z:
            if len(z["log"]) == 2:
                yield (z["log"][..., 1] < .3).mean(-1).reshape(2, -1, PAIR).mean(-1)


if __name__ == "__main__":
    plt.rcParams.update({"font.family": ["DejaVu Sans"], "font.size": 10, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT})
    fig, ax = plt.subplots(figsize=(10, 5), dpi=160, facecolor=FACE)
    ax.set_facecolor(FACE)
    keys, half = [], 15.
    for arm, color, label in ARMS:
        X = np.array(list(lives(arm)))
        if not len(X):
            continue
        t = (np.arange(X.shape[2]) + .5) * PAIR * BOUT
        for k in range(2):
            for x in X[:, k]:
                ax.plot(half * k + t, x, color=color, lw=.8, alpha=.28, solid_capstyle="round")
            h, = ax.plot(half * k + t, X[:, k].mean(0), color=color, lw=2.4, solid_capstyle="round", solid_joinstyle="round", zorder=5)
        keys.append((h, f"{label} (mean of {len(X)} lives)"))
        print(arm, len(X), "lives; first and last 3 minutes of each body", [(round(float(X[:, k, :2].mean()), 2), round(float(X[:, k, -2:].mean()), 2)) for k in range(2)])
    for k, text in enumerate(STAGES):
        ax.text(half * k + .15, 1.05, text, color=INK, fontsize=10, va="bottom")
    ax.axvline(half, color="#bdbdbd", lw=1, zorder=0)
    ax.set(xlim=(0, 2 * half), ylim=(0, 1.03), xlabel="Minutes of driving, nothing reset between bodies. Thin lines: one life each", ylabel="Share of time within 30 cm of the target")
    ax.set_yticks(np.arange(0, 1.01, .25)), ax.set_xticks(range(0, 31, 5))
    ax.grid(axis="y", color=GRID, lw=1), ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#bdbdbd"), ax.tick_params(length=0)
    fig.legend(*zip(*keys), loc="upper left", bbox_to_anchor=(.065, .925), ncol=1, frameon=False, fontsize=10, handlelength=1.6, labelcolor=INK)
    fig.text(.07, .945, "The same fly brain learns two bodies in a row while it drives", fontsize=12.5, fontweight="bold", color=INK)
    fig.subplots_adjust(left=.07, right=.985, top=.745, bottom=.11)
    out = sys.argv[1] if len(sys.argv) > 1 else "docs/loops/plasticidad/l82.png"
    fig.savefig(out, facecolor=FACE)
    print(out)
