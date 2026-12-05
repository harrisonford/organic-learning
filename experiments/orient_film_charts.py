"""The film's animated charts (2026-12-05; Kris: one film that shows the ability emerging and adapting, little text).
Three clips in out/film/assets/: the head's size against the animals', the life's curve beside a classical controller,
and the ears swapped. Numbers are those of docs/EXPERIMENT_ORIENTING.md; the life's curve is read from the lives
examined as they grew (out/bench/orient_gaze_curve_s*.log).

    .venv/bin/python experiments/orient_film_charts.py [size] [learning] [swap]
"""
import ast, glob, os, re, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter
import numpy as np

OUT = "out/film/assets"
os.makedirs(OUT, exist_ok=True)
BG, FG, MUTED, FAINT, BLUE, ORANGE, GREEN = "#0b0c0e", "#f2f4f9", "#a9b0bd", "#26292e", "#3987e5", "#d95926", "#199e70"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": FG, "axes.labelcolor": MUTED,
                     "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": FAINT, "font.size": 20, "font.family": "DejaVu Sans",
                     "axes.spines.top": False, "axes.spines.right": False})
FPS = 30


def ease(t):
    t = float(np.clip(t, 0, 1))
    return t * t * (3 - 2 * t)


def fig_ax():
    fig, ax = plt.subplots(figsize=(12.8, 7.2), dpi=100)
    fig.subplots_adjust(left=0.1, right=0.95, top=0.82, bottom=0.14)
    return fig, ax


def size():
    S = {64: [0.09, 0.09, 0.08], 84: [0.26, 0.17, 0.14], 108: [0.30, 0.28, 0.25], 244: [0.27, 0.29, 0.31, 0.29, 0.27, 0.29], 756: [0.30, 0.31, 0.31]}
    A = [("gusano", 302), ("larva de pez", 9e4), ("mosca", 1.4e5), ("lechuza", 6.9e8), ("gato", 1.2e9), ("humano", 8.6e10)]
    sizes = sorted(S)
    fig, ax = fig_ax()
    w = FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p", "-crf", "18"])
    T1, HOLD, T2, END = 1.6, 1.2, 3.5, 3.5  # a size appears; pause; the axis opens to the animals; hold
    n1 = int(len(sizes) * T1 * FPS)
    total = n1 + int((HOLD + T2 + END) * FPS)
    with w.saving(fig, f"{OUT}/grafico_tamano.mp4", 100):
        for f in range(total):
            ax.clear()
            t = f / FPS
            k = min(len(sizes), int(t / T1) + 1)  # sizes shown so far
            z = ease((t - len(sizes) * T1 - HOLD) / T2)  # 0: among its own sizes; 1: among the animals
            ax.set_xscale("log")
            ax.set_xlim(40, 10 ** (np.log10(1200) + z * (np.log10(4e11) - np.log10(1200))))
            ax.set_ylim(0, 0.42)
            ax.axhspan(0.06, 0.13, color=FAINT, zorder=0)
            ax.text(0.99, 0.095 / 0.42, "azar", transform=ax.transAxes, color=MUTED, fontsize=16, va="center", ha="right")
            means = []
            for i, u in enumerate(sizes[:k]):
                grow = ease((t - i * T1) / 0.5)
                ax.scatter([u] * len(S[u]), S[u], s=260 * grow, color=BLUE, zorder=3, alpha=0.9)
                means.append((u, float(np.mean(S[u]))))
            if len(means) > 1:
                ax.plot([m[0] for m in means], [m[1] for m in means], color=BLUE, lw=2, alpha=0.5, zorder=2)
            cur = sizes[k - 1]
            if z < 0.05:
                ax.text(0.5, 1.08, f"{cur} unidades", transform=ax.transAxes, ha="center", fontsize=40, fontweight="bold")
                ax.set_xticks(sizes[:k])
                ax.set_xticklabels([str(u) for u in sizes[:k]])
            else:
                ax.text(0.5, 1.08, "menos unidades que neuronas tiene un gusano", transform=ax.transAxes, ha="center", fontsize=30, fontweight="bold", alpha=z)
                ax.set_xticks([302, 1.1e5, 9e8, 8.6e10])
                ax.set_xticklabels(["gusano", "larva de pez · mosca", "lechuza · gato", "humano"], fontsize=17)
                for name, n in A:
                    ax.axvline(n, color=MUTED, lw=1.2, alpha=0.6 * z, zorder=1)
                ax.text(150, 0.35, "esta cabeza", color=BLUE, fontsize=20, alpha=z, ha="center")
            ax.minorticks_off()
            ax.set_ylabel("mira a quien habla, a oscuras")
            ax.set_yticks([0, 0.1, 0.2, 0.3, 0.4])
            ax.set_yticklabels(["0", "10%", "20%", "30%", "40%"])
            w.grab_frame()
    plt.close(fig)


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


def learning():
    ages, lives = [0, 2, 5, 10, 15, 20, 30], []
    for f in sorted(glob.glob("out/bench/orient_gaze_curve_s*.log")):
        r = rows(f)
        v = [r.get(f"ears' life: dark at {a:g} min", {}).get("gaze_on_talker") for a in ages]
        if all(x is not None for x in v):
            lives.append(v)
    assert lives, "no life examined as it grew has ended yet"
    fig, ax = fig_ax()
    w = FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p", "-crf", "18"])
    DRAW, END = 7.0, 3.0
    with w.saving(fig, f"{OUT}/grafico_aprendizaje.mp4", 100):
        for f in range(int((DRAW + END) * FPS)):
            ax.clear()
            x1 = 30 * ease(f / FPS / DRAW)
            ax.set_xlim(0, 31); ax.set_ylim(0, 0.55)
            ax.axhspan(0.06, 0.13, color=FAINT, zorder=0); ax.text(30.6, 0.095, "azar", color=MUTED, fontsize=16, va="center", ha="right")
            ax.axhspan(0.38, 0.49, color=ORANGE, alpha=0.18, zorder=0)
            ax.plot([0, 31], [0.42, 0.42], color=ORANGE, lw=3, zorder=1); ax.text(0.4, 0.505, "controlador clásico", color=ORANGE, fontsize=20)
            xs = np.linspace(0, x1, 200)
            for v in lives:
                ax.plot(xs, np.interp(xs, ages, v), color=BLUE, lw=3.5, zorder=3)
                ax.scatter([x1], [np.interp(x1, ages, v)], s=160, color=BLUE, zorder=4)
            ax.text(0.4, 0.02, "esta cabeza", color=BLUE, fontsize=20)
            ax.set_xlabel("minutos de vida con oídos"); ax.set_ylabel("mira a quien habla, a oscuras")
            ax.set_yticks([0, 0.1, 0.2, 0.3, 0.4, 0.5]); ax.set_yticklabels(["0", "10%", "20%", "30%", "40%", "50%"])
            ax.text(0.5, 1.08, "Nadie le enseña: aprende viviendo", transform=ax.transAxes, ha="center", fontsize=34, fontweight="bold")
            w.grab_frame()
    plt.close(fig)
    print("lives in the learning curve:", len(lives), lives)


def swap():
    ages = [-12, 0, 10, 30, 60, 120]
    S = [[0.29, 0.01, 0.02, 0.01, 0.02, 0.29], [0.31, 0.02, 0.02, 0.02, 0.31, 0.27], [0.29, 0.02, 0.03, 0.22, 0.32, 0.31], [0.29, 0.01, 0.03, 0.01, 0.02, 0.27]]
    ctrl = [0.42, 0.03, 0.03, 0.03, 0.03, 0.03]
    fig, ax = fig_ax()
    w = FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p", "-crf", "18"])
    DRAW, END = 8.0, 3.5
    with w.saving(fig, f"{OUT}/grafico_adaptacion.mp4", 100):
        for f in range(int((DRAW + END) * FPS)):
            ax.clear()
            x1 = -12 + 132 * ease(f / FPS / DRAW)
            ax.set_xlim(-14, 124); ax.set_ylim(0, 0.55)
            ax.axhspan(0.06, 0.13, color=FAINT, zorder=0); ax.text(123, 0.095, "azar", color=MUTED, fontsize=16, va="center", ha="right")
            ax.axvline(0, color=MUTED, lw=1.5, ls="--"); ax.text(1.5, 0.51, "oídos invertidos", color=MUTED, fontsize=20)
            xs = np.linspace(-12, x1, 300)
            ax.plot(xs, np.interp(xs, ages, ctrl), color=ORANGE, lw=3.5, zorder=2)
            for v in S:
                ax.plot(xs, np.interp(xs, ages, v), color=BLUE, lw=3.5, zorder=3)
                seen = [(a, y) for a, y in zip(ages, v) if a <= x1]
                ax.scatter([p[0] for p in seen], [p[1] for p in seen], s=150, color=BLUE, zorder=4)
            ax.text(-13, 0.445, "controlador", color=ORANGE, fontsize=18); ax.text(-13, 0.33, "esta cabeza", color=BLUE, fontsize=18)
            ax.set_xticks([0, 10, 30, 60, 120]); ax.set_xlabel("minutos viviendo con los oídos invertidos (exámenes a los 10, 30, 60 y 120)")
            ax.set_ylabel("mira a quien habla, a oscuras")
            ax.set_yticks([0, 0.1, 0.2, 0.3, 0.4, 0.5]); ax.set_yticklabels(["0", "10%", "20%", "30%", "40%", "50%"])
            ax.text(0.5, 1.08, "Solo ella vuelve", transform=ax.transAxes, ha="center", fontsize=34, fontweight="bold", alpha=ease((x1 - 30) / 40))
            w.grab_frame()
    plt.close(fig)


if __name__ == "__main__":
    which = sys.argv[1:] or ["size", "learning", "swap"]
    for k in which:
        {"size": size, "learning": learning, "swap": swap}[k]()
        print("written", k)
