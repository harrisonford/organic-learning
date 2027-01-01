"""Figure of L87: which bodies each brain can drive after it learned its last one. Nothing learns in these exams. The pull of 0 and the one it lived come from L82.
Static PNG, in English. python -m experiments.lazo.fig_l87 [out.png]"""
import sys

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from .fig_l80 import FACE, GRID, INK, SOFT  # noqa: E402

GROUPS = ((1, (41, 43, 45, 47), "#257de0", "Last lived in a body that pulls left"), (-1, (42, 44, 46), "#f47230", "Last lived in a body that pulls right"))
PULLS = np.arange(-180, 181, 60)


def curve(seed, side):
    with np.load(f"out/lazo/l82/own_{seed}_know.npz") as a, np.load(f"out/lazo/l87/after2_{seed}.npz") as b:
        y = {0: a["pulled in inverted"].mean(), side * 180: a["pulled in pulled"].mean(), **{int(k): b[k].mean() for k in b}}
    return [float(y[q]) for q in PULLS]


if __name__ == "__main__":
    plt.rcParams.update({"font.family": ["DejaVu Sans"], "font.size": 10, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT})
    fig, ax = plt.subplots(figsize=(10, 5), dpi=160, facecolor=FACE)
    ax.set_facecolor(FACE)
    keys = []
    for side, seeds, color, label in GROUPS:
        Y = np.array([curve(s, side) for s in seeds])
        for y in Y:
            ax.plot(PULLS, y, color=color, lw=.8, alpha=.35, solid_capstyle="round")
        h, = ax.plot(PULLS, Y.mean(0), color=color, lw=2.4, marker="o", ms=6, mec=FACE, mew=1.5, solid_joinstyle="round", zorder=5)
        k = list(PULLS).index(side * 180)
        ax.plot(PULLS[k], Y.mean(0)[k], "o", ms=13, mfc=FACE, mec=color, mew=2.4, zorder=6, clip_on=False)
        keys.append((h, f"{label} (mean of {len(seeds)} lives)"))
        print(label, dict(zip(PULLS.tolist(), Y.mean(0).round(2).tolist())))
    keys.append((ax.plot([], [], "o", ms=10, mfc=FACE, mec=SOFT, mew=2)[0], "The body it lived in last. It never met the others, except the one with no pull"))
    ax.set(xlim=(-192, 192), ylim=(-.02, 1.05), ylabel="Share of time within 30 cm of the target", xlabel="How hard the body pulls to one side, degrees per second. Turns are inverted in all. Thin lines: one life each")
    ax.set_yticks(np.arange(0, 1.01, .25)), ax.set_xticks(PULLS, ["180 right", "120 right", "60 right", "no pull", "60 left", "120 left", "180 left"])
    ax.grid(axis="y", color=GRID, lw=1), ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#bdbdbd"), ax.tick_params(length=0)
    fig.legend(*zip(*keys), loc="upper left", bbox_to_anchor=(.065, .925), ncol=1, frameon=False, fontsize=10, handlelength=1.6, labelcolor=INK)
    fig.text(.07, .945, "A fly brain learns a band of bodies, not a single one", fontsize=12.5, fontweight="bold", color=INK)
    fig.subplots_adjust(left=.07, right=.985, top=.745, bottom=.11)
    out = sys.argv[1] if len(sys.argv) > 1 else "docs/loops/plasticidad/l87.png"
    fig.savefig(out, facecolor=FACE)
    print(out)
