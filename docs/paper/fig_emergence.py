"""Figures of the emergence paper (docs/paper/DRAFT_EMERGENCE.md): black, few things, big labelled points.
    .venv/bin/python docs/paper/fig_emergence.py
Numbers are those of docs/PAPER_DATA_V2.md (the standard head of 2026-12-06; draft 2, with the further lives of 2026-12-09); the lives' figures read their logs."""
import ast, glob, os, re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "emergence")
os.makedirs(OUT, exist_ok=True)
# (2026-12-05, Kris: a paper is white paper; figures in light mode)
BG, FG, MUTED, FAINT, BLUE, ORANGE, GREEN = "#ffffff", "#14161a", "#5c6470", "#e2e5ea", "#1f6fd1", "#d2541e", "#128a61"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": FG, "axes.labelcolor": MUTED,
                     "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": FAINT, "font.size": 15, "font.family": "DejaVu Sans",
                     "axes.spines.top": False, "axes.spines.right": False})


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=160, bbox_inches="tight")
    plt.close(fig)


# 1. the ladder: neurons and what each animal does; our head as a line
# (2026-12-17, Kris: brief labels; owl and cat out, bee, mouse and dog in. Whole-brain counts: White 1986; zebrafish
#  larva ~1e5; FlyWire 139,255; bee 960,000 Menzel & Giurfa 2001; mouse 70.9M Herculano-Houzel 2006; dog 2.25B
#  Jardim-Messeder 2017 table 1; human 86B Azevedo 2009)
A = [("C. elegans", 302, "basic\nmovement"), ("our model", 244, None), ("zebrafish", 9e4, "eye–body\ncoordination"),
     ("fruit fly", 139255, "spatial\nawareness"), ("bee", 9.6e5, "primitive\ncognition"), ("mouse", 7.09e7, "bonds\nwith kin"),
     ("dog", 2.25e9, "primitive\nlanguage"), ("human", 8.6e10, "language")]
fig, ax = plt.subplots(figsize=(13, 6.2))
for i, (n, c, lab) in enumerate(A):
    if lab is None:
        ax.axvline(i, color=FG, lw=1.5, alpha=0.7)
        ax.scatter([i], [c], s=260, color=FG, zorder=3)
        ax.text(i + 0.12, c * 4, "244 neurons:\norients by sound,\nre-aims by sight", color=FG, fontsize=13, va="bottom")
    else:
        ax.scatter([i], [c], s=260, color=BLUE if i < 5 else ORANGE if i < 7 else GREEN, zorder=3)
        ax.text(i, c * 3.2, lab, ha="center", va="bottom", fontsize=13)
ax.set_yscale("log"); ax.set_ylim(30, 3e12); ax.set_xlim(-0.6, len(A) - 0.4)
ax.set_xticks(range(len(A))); ax.set_xticklabels([a[0] for a in A]); ax.set_ylabel("neurons")
ax.yaxis.grid(True, color=FAINT, lw=1); ax.set_axisbelow(True)
save(fig, "fig_ladder.png")

# 2. twenty-three lives: gaze on the talker with the camera dark, and the control (the first seven as in draft 2; the
#    sixteen further lives of 2026-12-08/09 read from their logs: docs/PAPER_DATA_V2.md, "More lives behind the headline numbers")
def _read(f):
    o = {}
    for l in open(f, errors="replace"):
        m = re.match(r"\[ *\d+s\] (.*?) (\{.*\})$", l.strip())
        if m:
            try:
                o[m.group(1)] = ast.literal_eval(m.group(2))
            except Exception:
                pass
    return o
_C = "control: camera dark, ears in another room"
dark, ctrl, born = [0.41, 0.33, 0.38, 0.44, 0.35, 0.40, 0.38], [0.10, 0.07, 0.06, 0.08, 0.05, 0.07, 0.10], [0.13, 0.12, 0.10, 0.14, 0.10, 0.07, 0.12]
more = [f"out/bench/orient_gaze_std4_s{k}.log" for k in range(14, 20)] + [("out/bench/orient_gaze_std4_s33.log" if k == 33 else f"out/bench/orient_gaze_size4_16x10_d32_s{k}.log") for k in range(30, 40)]
for f in more:
    r = _read(f)
    dark.append(r["camera dark"]["gaze_on_talker"]); ctrl.append(r[_C]["gaze_on_talker"]); born.append(r["born"]["gaze_on_talker"])
fig, ax = plt.subplots(figsize=(12, 5.5))
x = np.arange(len(dark))
ax.scatter(x, dark, s=200, color=BLUE, zorder=3, label="camera dark: by ear alone")
ax.scatter(x, ctrl, s=200, color=MUTED, zorder=3, label="control: another room's sound")
ax.scatter(x, born, s=70, color=FAINT, edgecolor=MUTED, zorder=2, label="at birth")
for i in x:
    ax.plot([i, i], [ctrl[i], dark[i]], color=FAINT, lw=2, zorder=1)
low = int(np.argmin(dark))
ax.annotate("a poor childhood", (low, dark[low]), (low - 0.3, 0.24), color=MUTED, fontsize=12, ha="right", arrowprops=dict(arrowstyle="-", color=MUTED))
ax.set_ylim(0, 0.6); ax.set_xticks(x); ax.set_xticklabels([str(i + 1) for i in x]); ax.set_xlabel("life"); ax.set_ylabel("share of talk time with the gaze on the talker")
ax.legend(frameon=False, loc="upper right", fontsize=13, ncol=3)
save(fig, "fig_dark.png")

# 3. ears swapped: the gaze in the dark at the ages examined, ten lives (std4_s10..19, read from their logs)
ages = ["before", "at once", "10", "30", "60", "120 min"]
S = []
for k in range(10, 20):
    r = _read(f"out/bench/orient_gaze_std4_s{k}.log")
    S.append([r["camera dark"]["gaze_on_talker"]] + [r[f"ears swapped: {a}"]["gaze_on_talker"] for a in ("at once", "after 10 min", "after 30 min", "after 60 min", "after 120 min")])
fig, ax = plt.subplots(figsize=(9.5, 5.5))
ax.axhspan(0.05, 0.11, color=FAINT, zorder=0)
ax.text(5.05, 0.08, "controls", color=MUTED, fontsize=12, va="center")
for sv in S:
    ax.plot(range(6), sv, color=BLUE, lw=1.8, alpha=0.55, zorder=2)
    ax.scatter(range(6), sv, s=130, color=BLUE, zorder=3)
ax.axvline(0.5, color=MUTED, lw=1, ls="--"); ax.text(0.55, 0.47, "ears swapped", color=MUTED, fontsize=13)
ax.set_ylim(0, 0.5); ax.set_xlim(-0.3, 5.6); ax.set_xticks(range(6)); ax.set_xticklabels(ages); ax.set_ylabel("gaze on the talker, camera dark")
save(fig, "fig_swap.png")

# 4. the reflex's strength by the gaze's elevation, three lives, and the cosine
el = np.array([-60, -30, 0, 30, 60])
G = [[0.42, 0.93, 0.99, 0.93, 0.38], [0.48, 0.90, 1.04, 0.77, 0.40], [0.40, 0.85, 1.12, 0.77, 0.44]]
fig, ax = plt.subplots(figsize=(9, 5.5))
xx = np.linspace(-65, 65, 100)
ax.plot(xx, np.cos(np.radians(xx)), color=MUTED, lw=2, ls="--"); ax.text(-63, 0.30, "cosine\n(the geometry)", color=MUTED, fontsize=13)
for g, c in zip(G, (BLUE, ORANGE, GREEN)):
    ax.plot(el, g, color=c, lw=2); ax.scatter(el, g, s=200, color=c, zorder=3)
ax.set_xticks(el); ax.set_xlabel("how high the gaze points (degrees)"); ax.set_ylabel("learned strength of the reflex (1 = the whole turn)"); ax.set_ylim(-0.1, 1.25)
save(fig, "fig_geometry.png")

# 5. the escape test
fig, ax = plt.subplots(figsize=(9, 4.6))
names, left = ["head as it was", "+ the neck feels its turn", "+ the eye free while the neck moves"], [1, 2, 6]
ax.barh(range(3), [6, 6, 6], color=FAINT, height=0.5); ax.barh(range(3), left, color=BLUE, height=0.5)
for i, v in enumerate(left):
    ax.text(6.15, i, f"{v} of 6", va="center", fontsize=16)
ax.set_yticks(range(3)); ax.set_yticklabels(names); ax.invert_yaxis(); ax.set_xlim(0, 7.2); ax.set_xticks([]); ax.spines["bottom"].set_visible(False)
ax.set_title("heads that leave the trap they were put into", loc="left", fontsize=15, color=MUTED)
save(fig, "fig_escape.png")

# 6. size: the lives at other sizes, read from their logs as they end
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
pts = {}  # (2026-12-09) every size on the same ten lives (seeds 30..39); the standard head's own tenth is the life of seed 33
_r33 = read("out/bench/orient_gaze_std4_s33.log")
pts[244] = ([_r33["camera dark"]["gaze_on_talker"]], [_r33["control: camera dark, ears in another room"]["gaze_on_talker"]])
for f in sorted(glob.glob("out/bench/orient_gaze_size4_*_s*.log")):
    r = read(f)
    if "control: camera dark, ears in another room" in r and "size" in r:
        if r["size"]["units"] == 10548:  # (2026-12-17) the 10,548-unit heads are in the text, not in this figure (as the Doc has it)
            continue
        d, c = pts.setdefault(r["size"]["units"], ([], []))
        d.append(r["camera dark"]["gaze_on_talker"]); c.append(r["control: camera dark, ears in another room"]["gaze_on_talker"])
if len(pts) > 1:
    fig, ax = plt.subplots(figsize=(9, 5.5))
    for u, (d, c) in sorted(pts.items()):
        if u in (76, 92, 96, 100):  # the four sizes with one part grown alone are in the table, not in this figure
            continue
        ax.scatter([u] * len(d), d, s=200, color=BLUE, zorder=3); ax.scatter([u] * len(c), c, s=200, color=MUTED, zorder=2)
    later = [0.37, 0.44, 0.47]  # the 2,740-unit adults after two hours more of life (docs/PAPER_DATA_V2.md, the sizes)
    later6 = [0.36, 0.44, 0.47]  # the 6,004-unit adults after four hours more (2026-12-09)
    ax.scatter([2740] * 3, later, s=200, facecolor="none", edgecolor=GREEN, lw=2.5, zorder=4)
    ax.scatter([6004] * 3, later6, s=200, facecolor="none", edgecolor=GREEN, lw=2.5, zorder=4)
    main = [u for u in sorted(pts) if u not in (76, 92, 96, 100)]
    ten = [u for u in main if len(pts[u][0]) >= 10]
    ax.plot(ten, [float(np.mean(pts[u][0])) for u in ten], color=BLUE, lw=2.5, zorder=2)  # the mean of the ten lives at each size
    ax.scatter([], [], s=200, color=BLUE, label="camera dark, after the hour of life"); ax.scatter([], [], s=200, color=MUTED, label="control")
    ax.scatter([], [], s=200, facecolor="none", edgecolor=GREEN, lw=2.5, label="the two largest, after two and four hours more")
    ax.set_xscale("log"); ax.set_xticks(main); ax.set_xticklabels([f"{u:,}" for u in main], rotation=40, ha="right"); ax.minorticks_off()
    ax.set_ylim(0, 0.6); ax.set_xlabel("neurons in the head"); ax.set_ylabel("gaze on the talker"); ax.legend(frameon=False, fontsize=12, loc="upper left")
    save(fig, "fig_size.png")
print(sorted(os.listdir(OUT)), {u: (len(d), len(c)) for u, (d, c) in pts.items()})

# 7. the architecture (2026-12-17, Kris: titles only, everything else in the caption): three lanes; given (grey),
#    learned (blue, numbered so the caption can name what teaches each)
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
fig, ax = plt.subplots(figsize=(14, 6.6)); ax.set_xlim(0, 14); ax.set_ylim(0.3, 7.6); ax.axis("off")
BW, BH = 2.0, 0.85
X = [0.9, 3.1, 5.3, 7.5, 9.7, 11.9]
def box(c, y, text, n=None):
    ax.add_patch(FancyBboxPatch((X[c], y), BW, BH, boxstyle="round,pad=0.03,rounding_size=0.12", fc="#f5f6f8" if n is None else "#eaf1fb",
                                ec=BLUE if n else MUTED, lw=2.6 if n else 1.3))
    ax.text(X[c] + BW / 2, y + BH / 2, text, ha="center", va="center", fontsize=13, color=FG)
    if n:
        ax.text(X[c] + 0.06, y + BH - 0.06, str(n), ha="left", va="top", fontsize=11, color=BLUE, fontweight="bold")
def arrow(a, b, rad=0.0):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=14, color=MUTED, lw=1.5, connectionstyle=f"arc3,rad={rad}"))
def right(c, y):
    arrow((X[c] + BW + 0.04, y + BH / 2), (X[c + 1] - 0.04, y + BH / 2))
S, Hh, B, T = 4.4, 2.6, 0.8, 6.3
for y, lab in ((S, "sight"), (Hh, "hearing"), (B, "neck")):
    ax.text(0.75, y + BH / 2, lab, color=MUTED, fontsize=13, ha="right", va="center")
box(0, S, "camera"); box(1, S, "eye's window"); box(2, S, "motion"); box(3, S, "map"); box(4, S, "motor map", 1); box(5, S, "eye")
for c in range(5):
    right(c, S)
box(0, Hh, "microphones"); box(1, Hh, "direction cells"); box(2, Hh, "sound map", 2)
right(0, Hh); right(1, Hh); arrow((X[2] + BW + 0.04, Hh + BH / 2), (X[3] + BW / 2, S - 0.04))
box(2, T, "forward model", 3)
arrow((X[5] + BW / 2, S + BH + 0.04), (X[2] + BW + 0.04, T + BH / 2), 0.25)
arrow((X[2] + BW / 2, T - 0.04), (X[2] + BW / 2, S + BH + 0.04))
box(3, B, "posture"); box(4, B, "neck"); box(5, B, "neck gain", 4); box(4, Hh, "reflex", 5)
arrow((X[5] + BW / 2, S - 0.04), (X[5] + BW / 2, B + BH + 0.04))            # the eye far from its middle drives the neck
arrow((X[5] - 0.04, B + BH / 2), (X[4] + BW + 0.04, B + BH / 2))            # neck gain -> neck
right(3, B)                                                                  # posture -> neck
arrow((X[4] + BW / 2, B + BH + 0.04), (X[4] + BW / 2, Hh - 0.04))           # neck -> reflex
arrow((X[4] + BW + 0.04, Hh + BH * 0.8), (X[5] + BW * 0.3, S - 0.04))      # reflex -> eye
save(fig, "fig_architecture.png")
print("fig_architecture.png")
