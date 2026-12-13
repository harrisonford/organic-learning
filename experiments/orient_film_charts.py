"""The film's animated charts (2026-12-05; restyled after Kris's review: plain titles, "focus time", more data).
Three clips in out/film/assets/:

  grafico_tamano.mp4       Focus time vs neurons: the same head born at other sizes (three lives a size; the heads
                           whose map and direction cells were varied one at a time are the fainter points), then the
                           axis opens to the animals' sizes
  grafico_aprendizaje.mp4  Focus time vs minutos de vida: lives examined in the dark at ages fixed beforehand
                           (out/bench/orient_gaze_curve*_s*.log), beside the classical controller, which does not learn
  grafico_adaptacion.mp4   Adaptación a cambios sensoriales: the ears swapped, four lives and the controller

"Focus time": of the time someone talks, the share with the gaze within 15 degrees of the talker, camera dark.
Numbers not read from logs are those of docs/EXPERIMENT_ORIENTING.md.

    .venv/bin/python experiments/orient_film_charts.py [size] [learning] [swap]
"""
import ast, glob, os, re, sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from experiments.orient_film_style import BG, FG, MUTED, FAINT, BLUE, ORANGE, hexc, ease, mpl  # noqa: E402

plt = mpl()
from matplotlib.animation import FFMpegWriter  # noqa: E402

OUT, FPS = os.environ.get("FILM_ASSETS", "out/film/assets"), 30
os.makedirs(OUT, exist_ok=True)
C = {k: hexc(v) for k, v in {"bg": BG, "fg": FG, "muted": MUTED, "faint": FAINT, "blue": BLUE, "orange": ORANGE}.items()}
PCT = [0, 0.1, 0.2, 0.3, 0.4, 0.5]


def fig_ax():
    fig, ax = plt.subplots(figsize=(12.8, 7.2), dpi=100)
    fig.subplots_adjust(left=0.105, right=0.94, top=0.78, bottom=0.15)
    return fig, ax


def dress(ax, title, xlabel, top=0.42):
    ax.set_ylim(0, top)
    ax.set_yticks([p for p in PCT if p <= top]); ax.set_yticklabels([f"{int(100 * p)}%" for p in PCT if p <= top])
    ax.set_ylabel("focus time"); ax.set_xlabel(xlabel)
    ax.grid(axis="y", color=C["faint"], lw=1, zorder=0)
    ax.set_axisbelow(True)
    ax.text(0, 1.16, title, transform=ax.transAxes, ha="left", va="bottom", fontsize=31, color=C["fg"], fontfamily="Film Sans SemiBold")


def legend(ax, items):
    """Names of the lines, in a row under the title."""
    x = 0.008
    for name, col in items:
        ax.scatter([x], [1.068], s=130, color=col, transform=ax.transAxes, clip_on=False, lw=0)
        ax.text(x + 0.018, 1.068, name, transform=ax.transAxes, ha="left", va="center", fontsize=18, color=C["fg"])
        x += 0.018 + 0.0118 * len(name) + 0.045


def chance(ax, x):
    ax.axhspan(0.06, 0.13, color=C["faint"], alpha=0.75, zorder=0, lw=0)
    ax.text(x, 0.095, "chance", color=C["muted"], fontsize=15, va="center", ha="right", transform=ax.get_yaxis_transform())


def rows(f):
    o = {}
    for l in open(f, errors="replace"):
        m = re.match(r"\[ *\d+s\] (.*?) (\{.*\})$", l.strip())
        if m:
            try:
                o[m.group(1)] = ast.literal_eval(m.group(2))
            except Exception:
                pass
    return o


def writer():
    return FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p", "-crf", "16"])


def size():
    S = {64: [0.09, 0.09, 0.08], 84: [0.26, 0.17, 0.14], 108: [0.30, 0.28, 0.25], 244: [0.27, 0.29, 0.31, 0.29, 0.27, 0.29], 756: [0.30, 0.31, 0.31]}
    B = {76: [0.19, 0.19, 0.10], 92: [0.31, 0.25, 0.18], 96: [0.17, 0.21, 0.10], 100: [0.24, 0.24, 0.09]}  # one thing varied at a time
    for f in sorted(glob.glob("out/bench/orient_gaze_sizeC_*_s*.log")):  # the sizes added for the film, as they finish
        r = rows(f)
        if "size" in r and "camera dark" in r:
            S.setdefault(r["size"]["units"], []).append(r["camera dark"]["gaze_on_talker"])
    A = [("worm", 302), ("fish larva · fly", 1.1e5), ("owl · cat", 9e8), ("human", 8.6e10)]
    pts = sorted([(u, v, True) for u, v in S.items()] + [(u, v, False) for u, v in B.items()])
    hi = max(1200, 1.6 * max(S))
    fig, ax = fig_ax()
    w = writer()
    T1, HOLD, T2, END = 0.75, 1.0, 3.0, 3.5  # a size appears; pause; the axis opens to the animals; hold
    total = int((len(pts) * T1 + HOLD + T2 + END) * FPS)
    with w.saving(fig, f"{OUT}/grafico_tamano.mp4", 100):
        for f in range(total):
            ax.clear()
            t = f / FPS
            z = ease((t - len(pts) * T1 - HOLD) / T2)  # 0: among its own sizes; 1: among the animals
            ax.set_xscale("log")
            ax.set_xlim(40, 10 ** (np.log10(hi) + z * (np.log10(4e11) - np.log10(hi))))
            dress(ax, "Convergence of behaviour with scale", "neurons")
            chance(ax, 0.995)
            line = []
            for i, (u, v, main) in enumerate(pts):
                g = ease((t - i * T1) / 0.45)
                if g <= 0:
                    break
                ax.scatter([u] * len(v), v, s=(230 if main else 120) * g, color=C["blue"], zorder=3, alpha=0.95 if main else 0.4, lw=0)
                if main:
                    line.append((u, float(np.mean(v))))
            if len(line) > 1:
                ax.plot([m[0] for m in line], [m[1] for m in line], color=C["blue"], lw=2.5, alpha=0.55, zorder=2)
            if z < 0.03:
                tk = [x for x in (100, 1000, 10000) if x < hi]
                ax.set_xticks(tk); ax.set_xticklabels([f"{x:,}".replace(",", " ") for x in tk])
            else:
                ax.set_xticks([1e2, 1e5, 1e8, 1e11]); ax.set_xticklabels(["100", "10⁵", "10⁸", "10¹¹"])
                for name, n in A:
                    ax.axvline(n, color=C["muted"], lw=1.2, alpha=0.55 * z, zorder=1)
                    ax.text(n, 0.432, name, color=C["fg"], fontsize=16, alpha=z, ha="center", va="bottom")
            ax.minorticks_off()
            w.grab_frame()
    plt.close(fig)
    print("sizes:", {u: v for u, v, _ in pts})


def learning():
    lives = []
    # FILM_CURVES: which lives' logs (globs, spaces between); the film of 2026-12-05 was drawn from the lives that had ended by then
    for f in sorted(sum((glob.glob(g) for g in os.environ.get("FILM_CURVES", "out/bench/orient_gaze_curve*_s*.log").split()), [])):
        r = rows(f)
        v = sorted((float(re.search(r"at ([\d.]+) min", k).group(1)), d["gaze_on_talker"]) for k, d in r.items() if k.startswith("ears' life: dark at"))
        if len(v) >= 7 and ("DONE" in open(f, errors="replace").read() or "curveL" not in f):
            lives.append(v)
    assert lives, "no life examined as it grew has ended yet"
    xmax = max(v[-1][0] for v in lives)
    fig, ax = fig_ax()
    w = writer()
    DRAW, END = 7.0, 3.0
    with w.saving(fig, f"{OUT}/grafico_aprendizaje.mp4", 100):
        for f in range(int((DRAW + END) * FPS)):
            ax.clear()
            x1 = xmax * ease(f / FPS / DRAW)
            ax.set_xlim(0, xmax * 1.03)
            dress(ax, "Focus time vs minutes of life", "minutes of life with ears", top=0.55)
            chance(ax, 0.995)
            ax.axhspan(0.38, 0.49, color=C["orange"], alpha=0.13, zorder=0, lw=0)
            ax.plot([0, xmax * 1.03], [0.42, 0.42], color=C["orange"], lw=3, zorder=1)
            for v in lives:
                ages, ys = [a for a, _ in v], [y for _, y in v]
                xs = np.linspace(0, min(x1, ages[-1]), 240)
                ax.plot(xs, np.interp(xs, ages, ys), color=C["blue"], lw=3, zorder=3, alpha=0.9)
                seen = [(a, y) for a, y in v if a <= x1]
                ax.scatter([p[0] for p in seen], [p[1] for p in seen], s=110, color=C["blue"], zorder=4, lw=0)
            legend(ax, [("organic", C["blue"]), ("classical controller", C["orange"])])
            ax.set_xticks([0, 5, 10, 15, 20, 30] if xmax <= 30 else [0, 10, 30, 45, 60, 90, 120] if xmax <= 120 else [0, 30, 60, 120, 180, 240])
            w.grab_frame()
    plt.close(fig)
    print("lives in the learning curve:", len(lives), "to", xmax, "min")


def swap():
    ages = [-12, -0.01, 0, 10, 30, 60, 120]  # the level before, held up to the swap; then the exams
    S = [[0.29, 0.01, 0.02, 0.01, 0.02, 0.29], [0.31, 0.02, 0.02, 0.02, 0.31, 0.27], [0.29, 0.02, 0.03, 0.22, 0.32, 0.31], [0.29, 0.01, 0.03, 0.01, 0.02, 0.27]]
    S = [[v[0]] + v for v in S]
    ctrl = [0.42, 0.42, 0.03, 0.03, 0.03, 0.03, 0.03]
    fig, ax = fig_ax()
    w = writer()
    DRAW, END = 8.0, 3.0
    with w.saving(fig, f"{OUT}/grafico_adaptacion.mp4", 100):
        for f in range(int((DRAW + END) * FPS)):
            ax.clear()
            x1 = -12 + 132 * ease(f / FPS / DRAW)
            ax.set_xlim(-14, 124)
            dress(ax, "Sensory adaptability", "minutes with the ears swapped", top=0.55)
            chance(ax, 0.995)
            ax.axvline(0, color=C["muted"], lw=1.5, ls=(0, (4, 4)))
            ax.text(1.8, 0.515, "ears swapped", color=C["muted"], fontsize=17)
            xs = np.unique(np.concatenate([np.linspace(-12, x1, 300), [a for a in ages if a <= x1]]))
            ax.plot(xs, np.interp(xs, ages, ctrl), color=C["orange"], lw=3, zorder=2)
            for v in S:
                ax.plot(xs, np.interp(xs, ages, v), color=C["blue"], lw=3, zorder=3, alpha=0.9)
                seen = [(a, y) for a, y in zip(ages, v) if a <= x1 and a >= 0]
                ax.scatter([p[0] for p in seen], [p[1] for p in seen], s=110, color=C["blue"], zorder=4, lw=0)
            legend(ax, [("organic", C["blue"]), ("classical controller", C["orange"])])
            ax.set_xticks([0, 10, 30, 60, 120])
            w.grab_frame()
    plt.close(fig)


if __name__ == "__main__":
    for k in (sys.argv[1:] or ["size", "learning", "swap"]):
        {"size": size, "learning": learning, "swap": swap}[k]()
        print("written", k)
