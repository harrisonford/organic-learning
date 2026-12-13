"""The README's two charts (2026-12-13; Kris: direct titles, the classical controller as the reference).

    .venv/bin/python docs/media/fig_readme.py        # writes docs/media/fig_adaptability.png and fig_scale.png

The numbers are written here as they stand in docs/PAPER_DATA_V2.md (each block names its entry there); the logs they
were read from are on the shared machine (out/bench/, not in git).
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager

HERE = os.path.dirname(os.path.abspath(__file__))
BG, FG, MUTED, FAINT, RED = "#000000", "#EDE6D6", "#9A958A", "#2A2925", "#EB2D23"
JOST = os.path.join(HERE, "..", "..", "out", "fonts", "Jost.ttf")
if os.path.exists(JOST):
    font_manager.fontManager.addfont(JOST)
    plt.rcParams["font.family"] = font_manager.FontProperties(fname=JOST).get_name()
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": FG, "axes.labelcolor": MUTED,
                     "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": FAINT, "font.size": 15})


def frame(title, ylabel):
    fig, ax = plt.subplots(figsize=(10, 5.6), dpi=170)
    fig.subplots_adjust(left=0.09, right=0.97, top=0.84, bottom=0.14)
    fig.text(0.09, 0.925, title, fontsize=27, color=FG, ha="left", va="center")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_ylim(0, 0.56)
    ax.set_yticks([0, 0.1, 0.2, 0.3, 0.4, 0.5])
    ax.set_yticklabels(["0", "10%", "20%", "30%", "40%", "50%"])
    ax.set_ylabel(ylabel, fontsize=14)
    ax.tick_params(length=0, labelsize=14)
    ax.grid(axis="y", color=FAINT, lw=0.8)
    ax.set_axisbelow(True)
    return fig, ax


def adaptability():
    # docs/PAPER_DATA_V2.md, "Read 2026-12-13 07:33: the ten std5 lives whole": the standard head (joint felt, range
    # learned), camera dark; before the swap, at once, and after 10, 30, 60, 120 minutes of living with swapped ears
    lives = [[0.364, 0.027, 0.018, 0.023, 0.259, 0.392], [0.374, 0.036, 0.029, 0.021, 0.304, 0.380], [0.447, 0.028, 0.040, 0.026, 0.028, 0.440],
             [0.427, 0.023, 0.018, 0.032, 0.381, 0.434], [0.374, 0.032, 0.020, 0.024, 0.027, 0.385], [0.385, 0.017, 0.022, 0.023, 0.026, 0.391],
             [0.424, 0.022, 0.022, 0.018, 0.029, 0.433], [0.373, 0.041, 0.025, 0.021, 0.389, 0.397], [0.323, 0.045, 0.050, 0.041, 0.282, 0.367],
             [0.399, 0.016, 0.017, 0.022, 0.366, 0.446]]
    # the same file, "the controllers on the rooms of the ten standard lives": cross-correlation of the two ears, camera
    # dark 0.45, with the ears swapped 0.03; nothing in it learns, so its line stays where the swap leaves it
    classical = [0.45, 0.03, 0.03, 0.03, 0.03, 0.03]
    L = np.array(lives)
    x = np.arange(6)
    fig, ax = frame("Sensory adaptability", "time looking at the voice, in the dark")
    ax.axvspan(0.5, 5.4, color="#0F0E0C", lw=0)
    ax.text(0.58, 0.535, "left and right ears swapped", color=MUTED, fontsize=14, va="center")
    for v in L:
        ax.plot(x, v, color=FG, lw=1.0, alpha=0.22, solid_capstyle="round")
    ax.plot(x, classical, color=RED, lw=2.0, ls=(0, (5, 4)))
    ax.text(5.12, 0.03, "classical controller", color=FG, fontsize=14, va="center", ha="left")
    med = np.median(L, 0)
    ax.plot(x, med, color=FG, lw=3.0, marker="o", ms=10, mec=BG, mew=2.0, solid_capstyle="round")
    for i, (dx, dy, ha) in {0: (-0.12, 0.0, "right"), 1: (0.2, 0.045, "left"), 4: (-0.14, 0.03, "right"), 5: (-0.14, 0.045, "right")}.items():
        ax.text(x[i] + dx, med[i] + dy, f"{100 * med[i]:.0f}%", color=FG, fontsize=17, ha=ha, va="center")
    ax.text(5.12, med[5], "this head\n(median of 10 lives)", color=FG, fontsize=14, va="center", ha="left", linespacing=1.1)
    ax.set_xticks(x)
    ax.set_xticklabels(["before", "at once", "10 min", "30 min", "60 min", "120 min"])
    ax.set_xlim(-0.55, 6.6)
    ax.set_ylim(-0.012, 0.56)
    fig.savefig(os.path.join(HERE, "fig_adaptability.png"))
    plt.close(fig)


def scale():
    # docs/PAPER_DATA_V2.md, "The size curve on ten lives a size" (seeds 30 to 39; one hour of life; camera dark); 244
    # units: the standard head on the same ten lives
    hour = {64: [0.07, 0.129, 0.125, 0.099, 0.11, 0.119, 0.115, 0.075, 0.106, 0.08],
            84: [0.275, 0.292, 0.418, 0.046, 0.342, 0.356, 0.288, 0.241, 0.322, 0.321],
            108: [0.362, 0.402, 0.415, 0.21, 0.384, 0.364, 0.275, 0.226, 0.263, 0.376],
            172: [0.339, 0.395, 0.432, 0.131, 0.363, 0.38, 0.363, 0.316, 0.388, 0.363],
            244: [0.365, 0.381, 0.45, 0.14, 0.375, 0.403, 0.363, 0.367, 0.375, 0.393],
            460: [0.396, 0.397, 0.451, 0.159, 0.43, 0.394, 0.341, 0.357, 0.414, 0.4],
            756: [0.37, 0.373, 0.471, 0.351, 0.403, 0.4, 0.37, 0.377, 0.411, 0.169]}
    # the two largest heads (three lives each): after the same hour, and living on (the paper's draft, section 4; the
    # same file, "6,004 units, living on"): 2,740 units after 4.5 hours of life, 6,004 after 5
    big_hour = {2740: [0.116, 0.144, 0.158], 6004: [0.136, 0.15, 0.165]}
    big_long = {2740: [0.47, 0.37, 0.44], 6004: [0.36, 0.44, 0.47]}
    classical = 0.46  # "the controllers on the rooms of the size study's ten lives": cross-correlation, camera dark (0.39 to 0.58)
    fig, ax = frame("Convergence of behaviour with scale", "time looking at the voice, in the dark")
    ax.set_xscale("log")
    ax.axhline(classical, color=RED, lw=2.0, ls=(0, (5, 4)))
    ax.text(52, classical + 0.028, "classical controller (engineered, nothing learned)", color=FG, fontsize=14, va="center", ha="left")
    ax.axhspan(0.08, 0.10, color=FAINT, lw=0)
    ax.text(10200, 0.09, "no sound cue", color=MUTED, fontsize=13, va="center", ha="right")
    for u, v in hour.items():
        ax.scatter([u] * len(v), v, s=16, color=FG, alpha=0.25, lw=0, zorder=2)
    xs = sorted(hour)
    m = [float(np.mean(hour[u])) for u in xs]
    ax.plot(xs, m, color=FG, lw=3.0, marker="o", ms=10, mec=BG, mew=2.0, zorder=3)
    bx = sorted(big_long)
    for u in bx:
        ax.scatter([u] * 3, big_long[u], s=16, color=FG, alpha=0.25, lw=0, zorder=2)
        ax.scatter([u] * 3, big_hour[u], s=16, color=MUTED, alpha=0.5, lw=0, zorder=2)
    bl, bh = [float(np.mean(big_long[u])) for u in bx], [float(np.mean(big_hour[u])) for u in bx]
    ax.plot([xs[-1]] + bx, [m[-1]] + bl, color=FG, lw=2.0, ls=(0, (1, 2.2)), zorder=2)
    ax.plot(bx, bl, color=FG, lw=0, marker="o", ms=10, mfc=BG, mec=FG, mew=2.4, zorder=3)
    ax.plot([xs[-1]] + bx, [m[-1]] + bh, color=MUTED, lw=1.4, ls=(0, (1, 2.2)), zorder=1)
    ax.plot(bx, bh, color=MUTED, lw=0, marker="o", ms=7, zorder=2)
    ax.text(4000, 0.205, "same one hour", color=MUTED, fontsize=13, ha="center", va="center")
    ax.text(4000, 0.335, "longer childhood", color=FG, fontsize=13, ha="center", va="center")
    ax.text(64, m[0] - 0.062, f"{100 * m[0]:.0f}%", color=FG, fontsize=17, ha="center", va="center")
    ax.text(80, m[1] + 0.022, f"{100 * m[1]:.0f}%", color=FG, fontsize=17, ha="right", va="center")
    ax.text(756, m[-1] - 0.06, f"{100 * m[-1]:.0f}%", color=FG, fontsize=17, ha="center", va="center")
    ax.text(6800, bl[-1], f"{100 * bl[-1]:.0f}%", color=FG, fontsize=17, ha="left", va="center")
    ax.set_xticks(xs + bx)
    ax.set_xticklabels(["64", "84", "108", "172", "244", "460", "756", "2,740", "6,004"])
    ax.minorticks_off()
    ax.set_xlim(48, 10500)
    ax.set_xlabel("units in the head (each point: the mean of its lives; small dots: single lives)", fontsize=14, labelpad=8)
    fig.subplots_adjust(bottom=0.17)
    fig.savefig(os.path.join(HERE, "fig_scale.png"))
    plt.close(fig)


if __name__ == "__main__":
    adaptability()
    scale()
    print("written", HERE)
