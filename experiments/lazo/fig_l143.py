"""Figure of L140's looks and L143: one side of the fly's learning centre is thin in the map; with that side raised by hand the robot earns its prize from both sides and learns. Three cords. Static PNG, in English.
Needs out/lazo/flight/{asis,inout}.npz (look_flight.py) and out/lazo/l143.
python -m experiments.lazo.fig_l143 [out.png] [folder of the results, out/lazo]"""
import sys
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from .fig_l80 import FACE, GRID, INK, SOFT  # noqa: E402
from .fig_l137 import GREEN, ORANGE, lines  # noqa: E402

CORDS = (21, 22, 23)
MAPS = (("asis", ORANGE, "The map as it is"), ("even", GREEN, "The thin side raised by hand to its twin's contacts"))


def front(x):
    """what x side the dot comes from (left, right): share of the last 6 s of a look with the dot within 20 deg of the front"""
    return (np.abs(x[..., 100:, 0]) < 20).mean(-1)


if __name__ == "__main__":
    out, data = sys.argv[1] if len(sys.argv) > 1 else "docs/loops/plasticidad/l143.png", Path(sys.argv[2] if len(sys.argv) > 2 else "out/lazo")
    plt.rcParams.update({"font.family": ["DejaVu Sans"], "font.size": 10, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT})
    fig, axs = plt.subplots(1, 3, figsize=(12.6, 5.1), dpi=160, facecolor=FACE)
    for (name, color, label), file in zip(MAPS, ("asis", "inout")):
        t = np.load(data / f"flight/{file}.npz")["turn"][:, 0] * np.array([-1., 1.])                 # thing A; cords x side; deg away from the thing
        lines(axs[0], t, color, label)
        print("flight from thing A, whole side and thin side,", name, t.round().tolist())
    axs[0].set_xticks(range(2), ("Thing on the\nwhole side", "Thing on the\nthin side"))
    axs[0].set_title("At birth, nothing to see: the robot flees\na thing four times more on the thin side", loc="left", fontsize=10.5, color=INK, pad=46)
    axs[0].set_ylabel("Degrees turned away from the thing in one second")
    for k, (ax, side) in enumerate(zip(axs[1:], ("whole", "thin"))):
        for name, color, label in MAPS:
            z = [np.load(data / f"l143/{name}_{s}.npz") for s in CORDS]
            y = np.array([[front(q[key])[1, k] for key in ("old", "new")] for q in z])                # cords x (newborn, after); thing A
            lines(ax, y, color, label)
            print(f"thing A ahead, coming from the {side} side, {name}:", y.round(2).tolist(), "arrivals", [int((q["log"][(q["log"][:, 0] == 0) & (q["log"][:, 1] == 1 - 2 * k)][:, 2] > 0).sum()) for q in z])
        ax.set_xticks(range(2), ("At birth", "After a life of\n32 episodes"))
        ax.set_ylabel("Share of the time with the prized thing ahead")
    axs[1].set_title("The prized thing, coming from the whole side:\nas the map is, learning that side alone makes it worse", loc="left", fontsize=10.5, color=INK, pad=46)
    axs[2].set_title("Coming from the thin side: as the map is the robot\nnever arrives; repaired, it earns the prize and learns", loc="left", fontsize=10.5, color=INK, pad=46)
    for k, ax in enumerate(axs):
        ax.set_facecolor(FACE), ax.grid(axis="y", color=GRID, lw=1), ax.set_axisbelow(True), ax.tick_params(length=0)
        ax.set_xlim(-.25, 1.25)
        for s in ("top", "right", "left"):
            ax.spines[s].set_visible(False)
        ax.spines["bottom"].set_color("#bdbdbd")
        if k:
            ax.set_ylim(-.03, 1.05), ax.set_yticks(np.arange(0, 1.01, .25))
        else:
            ax.set_ylim(0, 140), ax.set_yticks(range(0, 141, 20))
    axs[0].legend(loc="lower left", bbox_to_anchor=(-.03, 1.0), frameon=False, fontsize=9, handlelength=2.6, labelcolor=INK, borderaxespad=0.)
    fig.text(.05, .945, "One side of the fly's learning centre is thin in the map. Raised by hand, the robot earns its prize from both sides and learns", fontsize=12.5, fontweight="bold", color=INK)
    fig.subplots_adjust(left=.05, right=.99, top=.72, bottom=.13, wspace=.27)
    fig.savefig(out, facecolor=FACE)
    print(out)
