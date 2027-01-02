"""Figure of L132, L133 and L130: a robot pulled to one side, seven lives of ten minutes, by what the rule counts as a try and by whose wiring carries the tries; and a life of four stages. Static PNG, in English.
python -m experiments.lazo.fig_l132 [out.png] [folder of the results, out/lazo]"""
import sys
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from .fig_l80 import FACE, GRID, INK, SOFT  # noqa: E402

GREEN, PURPLE, ORANGE = "#00a884", "#6a4ce2", "#e8710a"
PANELS = (("What counts as a try", (("l132/quick", GREEN, "Only what changes within 0.2 s: 7 of 7"), ("l132/slow", ORANGE, "Everything, the rule as it was: 0 of 7"), ("l132/half", PURPLE, "Everything, at half the speed: 0 of 7"))),
          ("Whose wiring carries the tries", (("l132/foresee", GREEN, "The fly's: 7 of 7"), ("l133/dealt/foresee", PURPLE, "Dealt at random: 1 of 7, and it could at birth"), ("l133/within/foresee", ORANGE, "Dealt at random within each side: 0 of 7"))))


def ahead(e, minutes):
    return (np.abs(e) < 60).reshape(minutes, -1).mean(1)


if __name__ == "__main__":
    out, data = sys.argv[1] if len(sys.argv) > 1 else "docs/loops/plasticidad/l132.png", Path(sys.argv[2] if len(sys.argv) > 2 else "out/lazo")
    plt.rcParams.update({"font.family": ["DejaVu Sans"], "font.size": 10, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT})
    fig, axs = plt.subplots(1, 3, figsize=(12, 4.9), dpi=160, facecolor=FACE, sharey=True, width_ratios=(1, 1, 1.5))
    x = np.arange(1, 11)
    for ax, (name, arms) in zip(axs, PANELS):
        for (path, color, label) in arms:
            Y = np.array([ahead(np.load(data / f"{path}_120_{s}.npz")["err"], 10) for s in range(21, 28)])
            for y in Y:
                ax.plot(x, y, color=color, lw=.8, alpha=.22)
            ax.plot(x, Y.mean(0), color=color, lw=2.2, marker="o", ms=5.5, mec=FACE, mew=1.3, label=label, zorder=5)
            print(name, "|", label, Y.mean(0).round(2).tolist(), "last minute over .85:", int((Y[:, -1] >= .85).sum()))
        ax.set_title(name, loc="left", fontsize=10.5, color=INK, pad=62)
        ax.legend(loc="lower left", bbox_to_anchor=(-.03, 1.0), frameon=False, fontsize=9, handlelength=1.6, labelcolor=INK, borderaxespad=0.)
        ax.set(xlim=(.6, 10.4), xlabel="Minute of life, pulled at 120 deg/s"), ax.set_xticks((1, 4, 7, 10))
    ax, E = axs[2], []
    for s in range(21, 28):
        with np.load(data / f"l130/{s}.npz") as z:
            y = np.concatenate([ahead(e, 10) for e in z["err"]])
            E.append(z["exams"])
        for k in range(4):
            ax.plot(np.arange(1, 11) + 10 * k, y[10 * k:10 * k + 10], color=ORANGE if s == 26 else GREEN, lw=1.4, alpha=.9 if s == 26 else .55)
    E = np.array(E)                                              # lives x exam (birth, after each stage) x pull (none, and the two)
    pulled = E[:, :, 1:].mean((0, 2))
    print("exam with the two pulls, birth and after each stage", pulled.round(2), "| with none", E[:, :, 0].mean(0).round(2))
    for k, t in enumerate(("No pull", "Pull to one side", "Pull to the other", "No pull again")):
        ax.text(10 * k + .8, 1.07, t, fontsize=9, color=INK)
        if k:
            ax.axvline(10 * k + .5, color="#bdbdbd", lw=1)
    ax.text(21, .2, "one of seven\ngets lost", fontsize=9, color=INK, ha="left", va="top")
    ax.set_title(f"It settles in each world (25 of 28 times), then forgets it.\nExam with both pulls: {pulled[0]:.2f} at birth, {pulled[-1]:.2f} at the end", loc="left", fontsize=10.5, color=INK, pad=36)
    ax.set(xlim=(.3, 40.7), xlabel="Minute of life"), ax.set_xticks((1, 10, 20, 30, 40))
    for ax in axs:
        ax.set_facecolor(FACE), ax.set_ylim(-.02, 1.05), ax.set_yticks(np.arange(0, 1.01, .25))
        ax.grid(axis="y", color=GRID, lw=1), ax.set_axisbelow(True), ax.tick_params(length=0)
        for s in ("top", "right", "left"):
            ax.spines[s].set_visible(False)
        ax.spines["bottom"].set_color("#bdbdbd")
    axs[0].set_ylabel("Share of the minute with the target ahead")
    fig.text(.057, .945, "A pulled robot learns to push back if the brain tells its own tries from its reflexes, and with the fly's wiring", fontsize=12.5, fontweight="bold", color=INK)
    fig.subplots_adjust(left=.057, right=.99, top=.69, bottom=.11, wspace=.07)
    fig.savefig(out, facecolor=FACE)
    print(out)
