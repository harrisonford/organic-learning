"""Figure of L99: the same seven brains through four bodies in a row, with a search that a formula raises and lowers (L98, soft) and with one that never changes.
Static PNG, in English. python -m experiments.lazo.fig_l99 [out.png]"""
import sys
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from .fig_l80 import FACE, GRID, INK, SOFT  # noqa: E402
from .look_leap import minutes  # noqa: E402

ARMS = (("l98soft", "#00b894", "The program turns the search up and down"), ("l99", "#6a4ce2", "The search never changes"))
STAGES = (("Turns inverted", lambda k, p: k == 0), ("Inverted, pulls to the right", lambda k, p: p == -180), ("Inverted, pulls to the left", lambda k, p: p == 180), ("Inverted, pull gone", lambda k, p: k == 3))


def lives(folder, of):
    out = []
    for s in range(41, 48):
        with np.load(Path("out/lazo", folder, f"six_own_{s}.npz")) as z:
            out += [minutes(e)[0][:10] for k, (p, e) in enumerate(zip(z["pulls"], z["err"])) if of(k, p)]
    return np.array(out)


if __name__ == "__main__":
    plt.rcParams.update({"font.family": ["DejaVu Sans"], "font.size": 10, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT})
    fig, axs = plt.subplots(1, 4, figsize=(12, 4.6), dpi=160, facecolor=FACE, sharey=True)
    keys, x = [], np.arange(1, 11)
    for ax, (name, of) in zip(axs, STAGES):
        ax.set_facecolor(FACE)
        for folder, color, label in ARMS:
            Y = lives(folder, of)
            for y in Y:
                ax.plot(x, y, color=color, lw=.8, alpha=.3, solid_capstyle="round")
            h, = ax.plot(x, Y.mean(0), color=color, lw=2.2, marker="o", ms=5.5, mec=FACE, mew=1.3, solid_joinstyle="round", zorder=5)
            if ax is axs[0]:
                keys.append((h, f"{label} (mean of {len(Y)} brains)"))
            print(name, "|", label, len(Y), Y.mean(0).round(2).tolist())
        ax.set_title(name, loc="left", fontsize=10.5, color=INK)
        ax.set(xlim=(.6, 10.4), ylim=(-.02, 1.05), xlabel="Minute in this body")
        ax.set_xticks((1, 4, 7, 10)), ax.set_yticks(np.arange(0, 1.01, .25))
        ax.grid(axis="y", color=GRID, lw=1), ax.set_axisbelow(True)
        for s in ("top", "right", "left"):
            ax.spines[s].set_visible(False)
        ax.spines["bottom"].set_color("#bdbdbd"), ax.tick_params(length=0)
    axs[0].set_ylabel("Share of the minute with the target ahead")
    fig.legend(*zip(*keys), loc="upper left", bbox_to_anchor=(.052, .92), ncol=1, frameon=False, fontsize=10, handlelength=1.6, labelcolor=INK)
    fig.text(.057, .94, "A search that never changes is enough to settle into four bodies in a row", fontsize=12.5, fontweight="bold", color=INK)
    fig.subplots_adjust(left=.057, right=.99, top=.71, bottom=.12, wspace=.07)
    out = sys.argv[1] if len(sys.argv) > 1 else "docs/loops/plasticidad/l99.png"
    fig.savefig(out, facecolor=FACE)
    print(out)
