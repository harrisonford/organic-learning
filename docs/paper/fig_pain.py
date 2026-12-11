"""Figure 7 of the emergence paper: pain, what it does (section 6). Twenty lives of the standard head, ten a side: the
range where the neck begins to follow the eye fixed at 15 degrees, or learned from the joint's fatigue; read with the
camera dark (out/bench/orient_gaze_pain4_<fixed|learned>_s70..79.log; docs/PAPER_DATA_V2.md, the row on pain).
Same look as docs/paper/fig_emergence.py.    .venv/bin/python docs/paper/fig_pain.py"""
import ast, os, re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(HERE, "emergence")
BG, FG, MUTED, FAINT, BLUE = "#ffffff", "#14161a", "#5c6470", "#e2e5ea", "#1f6fd1"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": FG, "axes.labelcolor": MUTED,
                     "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": FAINT, "font.size": 15, "font.family": "DejaVu Sans",
                     "axes.spines.top": False, "axes.spines.right": False})


def read(f):
    o = {}
    for l in open(f, errors="replace"):
        m = re.match(r"\[ *\d+s\] (.*?) (\{.*\})$", l.strip())
        if m:
            try:
                o[m.group(1)] = ast.literal_eval(m.group(2))
            except Exception:
                pass
    return o


G = {}
for k in ("fixed", "learned"):
    rows = [read(os.path.join(ROOT, f"out/bench/orient_gaze_pain4_{k}_s{s}.log")) for s in range(70, 80)]
    G[k] = {"fatigued": [r["camera dark"]["time_fatigued"] for r in rows], "gaze": [r["camera dark"]["gaze_on_talker"] for r in rows],
            "control": [r["control: camera dark, ears in another room"]["gaze_on_talker"] for r in rows],
            "range": [r["camera dark"]["eye_only_range"] for r in rows]}
LAB = ["range fixed\nat 15°", "range learned\nfrom fatigue"]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 5.2), gridspec_kw={"wspace": 0.35})
for ax, key, title, top in ((a1, "fatigued", "the neck fatigued (share of the time)", 0.35), (a2, "gaze", "gaze on the talking target, camera dark", 0.5)):
    if key == "gaze":
        lo = min(G["fixed"]["control"] + G["learned"]["control"]); hi = max(G["fixed"]["control"] + G["learned"]["control"])
        ax.axhspan(lo, hi, color=FAINT, zorder=0)
        ax.text(1.42, (lo + hi) / 2, "controls", color=MUTED, fontsize=12, va="center")
    for i, k in enumerate(("fixed", "learned")):
        v = G[k][key]
        ax.scatter([i + 0.035 * (q - (len(v) - 1) / 2) for q in range(len(v))], v, s=160, color=BLUE, zorder=3, clip_on=False)
        m = sum(v) / len(v)
        ax.plot([i - 0.24, i + 0.24], [m, m], color=FG, lw=2.5, zorder=4)
        ax.text(i + 0.29, m, f"{m:.3f}".rstrip("0") if m < 0.1 else f"{m:.2f}", color=FG, fontsize=14, va="center")
    ax.set_xticks([0, 1]); ax.set_xticklabels(LAB); ax.set_xlim(-0.5, 1.75); ax.set_ylim(0, top)
    ax.set_yticks([0, 0.1, 0.2, 0.3] if key == "fatigued" else [0, 0.1, 0.2, 0.3, 0.4, 0.5])
    ax.set_title(title, loc="left", fontsize=15, color=MUTED)
    ax.yaxis.grid(True, color=FAINT, lw=1); ax.set_axisbelow(True)
fig.savefig(os.path.join(OUT, "fig_pain.png"), dpi=160, bbox_inches="tight")
print("written", os.path.join(OUT, "fig_pain.png"), {k: {q: v for q, v in G[k].items()} for k in G})
