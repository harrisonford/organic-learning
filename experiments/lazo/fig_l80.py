"""Figure of L80 and its two controls, L73 and the lives that learn from the signal of another one: the target ahead minute by minute, one brain per line, through four bodies. Static PNG, in English.
python -m experiments.lazo.fig_l80 [out.png]"""
import sys
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

INK, SOFT, GRID, FACE = "#191919", "#666666", "#e6e6e6", "#ffffff"
ARMS = (("l80/six_own", "#257de0", "Learns from its own cells"), ("l73/six_own", "#f47230", "The same, with its steering cells silenced by its own search"),
        ("l80/six_lent", "#00b894", "Learns from the cells of another life"))
STAGES = ("Turns are inverted", "… and the body pulls\nto one side", "… and pulls\nto the other side", "… and the pull is gone")


def lives(name):
    for p in sorted(Path("out/lazo").glob(f"{name}_4?.npz")):
        with np.load(p) as z:
            if len(z["err"]) == 4:
                yield np.concatenate([(np.abs(e[:len(e) // 3000 * 3000]) < 60).reshape(-1, 3000).mean(1) for e in z["err"]])


if __name__ == "__main__":
    plt.rcParams.update({"font.family": ["DejaVu Sans"], "font.size": 10, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT})
    fig, ax = plt.subplots(figsize=(10, 5.4), dpi=160, facecolor=FACE)
    ax.set_facecolor(FACE)
    keys = []
    for name, color, label in ARMS:
        X = np.array(list(lives(name)))
        t = np.arange(X.shape[1]) + .5
        for k in range(4):                                      # a line is not drawn across a change of body
            s = slice(10 * k, 10 * k + 10)
            for x in X:
                ax.plot(t[s], x[s], color=color, lw=.8, alpha=.28, solid_capstyle="round")
            h, = ax.plot(t[s], X[:, s].mean(0), color=color, lw=2.4, solid_capstyle="round", solid_joinstyle="round", zorder=5)
        keys.append((h, f"{label} (mean of {len(X)} lives)"))
        print(name, len(X), "lives; mean of the last 4 minutes of each body", [round(float(X[:, 10 * k + 6:10 * k + 10].mean()), 2) for k in range(4)])
    for k, text in enumerate(STAGES):
        ax.text(10 * k + .3, 1.06, text, color=INK, fontsize=10, va="bottom")
        if k:
            ax.axvline(10 * k, color="#bdbdbd", lw=1, zorder=0)
    ax.set(xlim=(0, 40), ylim=(0, 1.03), xlabel="Minutes of one life, nothing reset between bodies. Thin lines: one life each", ylabel="Share of time with the target ahead")
    ax.set_yticks(np.arange(0, 1.01, .25)), ax.set_xticks(range(0, 41, 5))
    ax.grid(axis="y", color=GRID, lw=1), ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#bdbdbd"), ax.tick_params(length=0)
    fig.legend(*zip(*keys), loc="upper left", bbox_to_anchor=(.065, .915), ncol=1, frameon=False, fontsize=10, handlelength=1.6, labelcolor=INK)
    fig.text(.07, .945, "The same fly brain through four bodies, learning on its own", fontsize=12.5, fontweight="bold", color=INK)
    fig.subplots_adjust(left=.07, right=.985, top=.68, bottom=.105)
    out = sys.argv[1] if len(sys.argv) > 1 else "docs/loops/plasticidad/l80.png"
    fig.savefig(out, facecolor=FACE)
    print(out)
