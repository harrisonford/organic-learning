"""Figure of L137, L138 and L140: a robot with the fly's brain is born avoiding things; a prize in the fly's learning centre takes the flight from one of them, and the robot can earn that prize by itself.
Three cords. Static PNG, in English.
python -m experiments.lazo.fig_l137 [out.png] [folder of the results, out/lazo]"""
import sys
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from .fig_l80 import FACE, GRID, INK, SOFT  # noqa: E402

GREEN, PURPLE, ORANGE = "#00a884", "#6a4ce2", "#e8710a"
CORDS = (21, 22, 23)


def front(x):
    """per what (dot alone, thing A, thing B): share of the last 6 s of the looks with the dot within 20 deg of the front"""
    return (np.abs(x[..., 100:, 0]) < 20).mean((1, 2))


def lines(ax, Y, color, label, style="-"):
    """Y: cords x moments"""
    for y in Y:
        ax.plot(range(len(y)), y, color=color, lw=.9, alpha=.3, ls=style)
    ax.plot(range(Y.shape[1]), Y.mean(0), color=color, lw=2.2, ls=style, marker="o", ms=6, mec=FACE, mew=1.4, label=label, zorder=5)


if __name__ == "__main__":
    out, data = sys.argv[1] if len(sys.argv) > 1 else "docs/loops/plasticidad/l137.png", Path(sys.argv[2] if len(sys.argv) > 2 else "out/lazo")
    plt.rcParams.update({"font.family": ["DejaVu Sans"], "font.size": 10, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT})
    fig, axs = plt.subplots(1, 3, figsize=(12.6, 5.1), dpi=160, facecolor=FACE)
    T = np.array([np.load(data / f"l137/both_{s}.npz")["turn"] for s in CORDS])                       # cords x tests x things
    lines(axs[0], T[:, :, 0], GREEN, "Thing A, prized first")
    lines(axs[0], T[:, :, 1], PURPLE, "Thing B, prized second")
    print("bench, A", T[:, :, 0].round().tolist(), "B", T[:, :, 1].round().tolist())
    axs[0].set_xticks(range(3), ("At birth", "After six prizes\nwith A", "After six more\nwith B"))
    axs[0].set_title("On the bench, nothing to see: the prize takes\nthe flight from that thing only", loc="left", fontsize=10.5, color=INK, pad=62)
    axs[0].set_ylabel("Degrees turned toward the thing in one second")
    old, new = (np.array([front(np.load(data / f"l138/prize_{s}.npz")[k]) for s in CORDS]) for k in ("old", "new"))      # cords x what
    for k, (color, label) in enumerate(((ORANGE, "A dot alone"), (GREEN, "The dot is thing A (prized)"), (PURPLE, "The dot is thing B"))):
        lines(axs[1], np.c_[old[:, k], new[:, k]], color, label)
    print("following a dot, at birth", old.round(2).tolist(), "after", new.round(2).tolist())
    axs[1].set_xticks(range(2), ("At birth", "After six prizes\nwith A"))
    axs[1].set_title("Following a dot it can see: it looks at\nthe prized thing and not at the other", loc="left", fontsize=10.5, color=INK, pad=62)
    axs[1].set_ylabel("Share of the time with the dot ahead")
    old, new = (np.array([front(np.load(data / f"l140/half_{s}.npz")[k]) for s in CORDS]) for k in ("old", "new"))
    for k, (color, label) in enumerate(((ORANGE, "A dot alone"), (GREEN, "The dot is thing A: arriving at it fires the prize"), (PURPLE, "The dot is thing B: arriving at it fires nothing"))):
        lines(axs[2], np.c_[old[:, k], new[:, k]], color, label)
    print("earning the prize, at birth", old.round(2).tolist(), "after", new.round(2).tolist())
    axs[2].set_xticks(range(2), ("At birth", "After a life of\n32 episodes"))
    axs[2].set_title("Nobody hands out the prize: the robot earns it\nby arriving, and learns which thing pays", loc="left", fontsize=10.5, color=INK, pad=62)
    axs[2].set_ylabel("Share of the time with the dot ahead")
    for k, ax in enumerate(axs):
        ax.set_facecolor(FACE), ax.grid(axis="y", color=GRID, lw=1), ax.set_axisbelow(True), ax.tick_params(length=0)
        ax.legend(loc="lower left", bbox_to_anchor=(-.03, 1.0), frameon=False, fontsize=9, handlelength=2.6, labelcolor=INK, borderaxespad=0.)
        ax.set_xlim(-.25, (2.25 if k == 0 else 1.25))
        for s in ("top", "right", "left"):
            ax.spines[s].set_visible(False)
        ax.spines["bottom"].set_color("#bdbdbd")
        if k == 0:
            ax.set_ylim(-85, 25), ax.set_yticks(range(-80, 21, 20)), ax.axhline(0, color="#9a9a9a", lw=1)
            ax.text(-.22, 2, "toward it", fontsize=8.5, color=SOFT, va="bottom"), ax.text(-.22, -2, "away", fontsize=8.5, color=SOFT, va="top")
    for ax in axs[1:]:
        ax.set_ylim(-.03, 1.05), ax.set_yticks(np.arange(0, 1.01, .25))
    fig.text(.05, .945, "A robot with the fly's brain is born avoiding things. A prize in the fly's learning centre teaches it which one to look at", fontsize=12.5, fontweight="bold", color=INK)
    fig.subplots_adjust(left=.05, right=.99, top=.68, bottom=.13, wspace=.27)
    fig.savefig(out, facecolor=FACE)
    print(out)
