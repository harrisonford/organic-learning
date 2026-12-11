"""Stage 2a, section 114: prey eaten in the hour by size (ten adults a size, raised anew). Reads out/bench/orient_hunt32.jsonl.
    .venv/bin/python docs/figs/fig_hunt_size.py"""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BG, FG, MUTED, FAINT, BLUE = "#ffffff", "#14161a", "#5c6470", "#e2e5ea", "#1f6fd1"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": FG, "axes.labelcolor": MUTED,
                     "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": FAINT, "font.size": 15, "font.family": "DejaVu Sans",
                     "axes.spines.top": False, "axes.spines.right": False})
rows = [json.loads(l) for l in open(os.path.join(ROOT, "out/bench/orient_hunt32.jsonl"))]
end = {(r["kind"], r["adult"]): r for r in rows if r["stage"] == "after 60 min" and r["sense"] == "both senses"}
U = (64, 84, 108, 172, 244, 756)
fig, ax = plt.subplots(figsize=(11, 5.6))
med = []
for u in U:
    v = [r["eaten_in_life"] for (k, a), r in end.items() if k == f"u{u}"]
    ax.scatter([u] * len(v), v, s=150, color=BLUE, zorder=3, alpha=0.85, edgecolor=BG, linewidth=1.5)
    med.append(float(np.median(v)))
    ax.text(u, max(v) + 4, f"{med[-1]:g}", ha="center", fontsize=14, color=FG)
ax.plot(U, med, color=FG, lw=2.2, zorder=2)
ax.text(70, 8, "starves: no store left\nin 10 of 10", color=MUTED, fontsize=13, ha="left", va="center")
ax.set_xscale("log"); ax.set_xticks(U); ax.set_xticklabels([str(u) for u in U]); ax.minorticks_off()
ax.set_xlabel("units"); ax.set_ylabel("prey eaten in the hour"); ax.set_ylim(0, 90)
ax.yaxis.grid(True, color=FAINT, lw=1); ax.set_axisbelow(True)
fig.savefig(os.path.join(ROOT, "docs/figs/fig_hunt_size.png"), dpi=160, bbox_inches="tight")
print("written", med)
