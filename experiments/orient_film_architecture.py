"""The film's picture of the head's architecture (2026-12-05; restyled after Kris's review). Drawn from the head's own
numbers, in out/film/assets/:

  conexiones.mp4    the learned connections from the ears' direction cells to the map's sites, as they are in the
                    heads kept at fixed ages of one life with ears (the strongest of the last age's, each drawn as
                    strong as it is at that age)
  actividad_N.mp4   take N beside the same units at work in it: each direction cell and each site as bright as it is
                    active at that step (kept while the take was filmed: out/film/raw/actividad_N.pkl)

    .venv/bin/python experiments/orient_film_architecture.py growth
    .venv/bin/python experiments/orient_film_architecture.py activity 2
"""
import glob, os, pickle, re, subprocess, sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from experiments.orient_film_style import W, H, BG, FG, MUTED, BLUE, ORANGE, font, layer, down, rounded, mix  # noqa: E402

OUT, RAW = os.environ.get("FILM_ASSETS", "out/film/assets"), "out/film/raw"
E = os.environ.get
f_title, f_name, f_lab, f_label, f_num = font(40, "SemiBold"), font(30, "SemiBold"), font(19, "Medium"), font(21, "Medium"), font(84, "SemiBold")


class Net:
    """Where each unit is drawn: the direction cells in a column, the map's sites in their grid (film pixels)."""

    def __init__(self, x_dir, x_map, step, cy=372):
        self.step = step
        self.dir_xy = [(x_dir, cy + (i - 15.5) * step * 0.52) for i in range(32)]
        self.map_xy = [(x_map + c * step, cy + (4.5 - r) * step) for r in range(10) for c in range(16)]

    def curve(self, a, b, n=18):
        t = np.linspace(0, 1, n)[:, None]
        c1, c2 = np.array([a[0] + 0.45 * (b[0] - a[0]), a[1]]), np.array([a[0] + 0.55 * (b[0] - a[0]), b[1]])
        p = (1 - t) ** 3 * np.array(a) + 3 * (1 - t) ** 2 * t * c1 + 3 * (1 - t) * t ** 2 * c2 + t ** 3 * np.array(b)
        return [(2 * x, 2 * y) for x, y in p]

    def draw(self, lines, w_line, dir_a, map_a, hot=None):
        """A transparent sheet with the connections (alpha by `w_line`) and the units (brightness by activity)."""
        im, d = layer()
        for j, k in lines:
            a = float(w_line[j, k])
            if a > 0.03:
                d.line(self.curve(self.dir_xy[j], self.map_xy[k]), fill=BLUE + (int(255 * min(1.0, 0.10 + 0.9 * a)),), width=2 if a < 0.5 else 3, joint="curve")
        glow = down(im, glow=1.0, radius=6)
        im, d = layer()
        r = 2 * 0.17 * self.step
        for j, (x, y) in enumerate(self.dir_xy):
            d.ellipse([2 * x - r, 2 * y - r, 2 * x + r, 2 * y + r], fill=mix(FG, 0.16 + 0.84 * dir_a[j]) + (255,))
        r = 2 * 0.27 * self.step
        for k, (x, y) in enumerate(self.map_xy):
            col = mix(ORANGE if hot is not None and hot[k] else FG, 0.10 + 0.90 * map_a[k])
            d.ellipse([2 * x - r, 2 * y - r, 2 * x + r, 2 * y + r], fill=col + (255,))
        return Image.alpha_composite(glow, down(im, glow=0.55, radius=8))

    def labels(self, d):
        d.text((self.dir_xy[0][0] - d.textlength("ear", font=f_lab) / 2, self.dir_xy[0][1] - 44), "ear", font=f_lab, fill=MUTED)
        x0, y0 = self.map_xy[-16]
        d.text((x0 - 0.27 * self.step, y0 - 0.27 * self.step - 34), "map", font=f_lab, fill=MUTED)


def encoder(path, fps):
    return subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", "-preset", "slow", path], stdin=subprocess.PIPE)


def top_lines(A, n):
    idx = np.argsort(np.abs(A).ravel())[::-1][:n]
    return [(int(i // A.shape[1]), int(i % A.shape[1])) for i in idx]


def growth():
    life = E("LIFE") or ("curveL_s0" if os.path.exists("out/heads/gaze_curveL_s0_ears120.pkl") else "curve_s0")
    kept = sorted((float(re.search(r"ears([\d.]+)\.pkl", p).group(1)), p) for p in glob.glob(f"out/heads/gaze_{life}_ears*.pkl"))
    assert len(kept) >= 2, "kept heads of the life with ears are not there yet"
    ages, As = [a for a, _ in kept], [np.asarray(pickle.load(open(p, "rb")).eye.A, np.float64) for _, p in kept]
    top = np.percentile(np.abs(As[-1]), 99.7)
    lines = top_lines(As[-1], 420)
    net, fps, dur = Net(330, 520, 31), 30, 8.0
    ff = encoder(f"{OUT}/conexiones.mp4", fps)
    for f in range(int((dur + 2.0) * fps)):
        t = min(1.0, f / fps / dur)
        age = ages[-1] * t ** 1.6  # slower through the first minutes, where most of it happens
        i = min(int(np.searchsorted(ages, age, side="right") - 1), len(ages) - 2)
        u = (age - ages[i]) / (ages[i + 1] - ages[i])
        A = np.clip(np.abs((1 - u) * As[i] + u * As[i + 1]) / top, 0, 1)
        im = Image.new("RGBA", (W, H), BG + (255,))
        im = Image.alpha_composite(im, net.draw(lines, A, np.clip(A.sum(1) / 14.0, 0, 1) * 0.7, np.clip(A.sum(0) / 5.0, 0, 1) * 0.7))
        d = ImageDraw.Draw(im)
        d.text((48, 40), "Learned connections", font=f_name, fill=FG)
        net.labels(d)
        d.text((50, H - 168), "minutes of life", font=f_label, fill=MUTED)
        d.text((46, H - 142), f"{age:.0f}", font=f_num, fill=FG)
        ff.stdin.write(im.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()
    print("written conexiones.mp4:", life, "ages", ages)


def activity(i=2, name="Ears only"):
    from experiments.orient_film_compose import frames, marks
    act = pickle.load(open(f"{RAW}/actividad_{i}.pkl", "rb"))
    meta = pickle.load(open(f"{RAW}/toma_{i}.pkl", "rb"))
    head = {2: "s0_adult", 3: "s0_swap0", 4: "s0_swap120"}[i]
    A = np.asarray(pickle.load(open(f"out/heads/gaze_{head}.pkl", "rb")).eye.A, np.float64)
    lines = top_lines(A, 260)
    An = np.clip(np.abs(A) / np.percentile(np.abs(A), 99.7), 0, 1)
    D = np.array([np.abs(a["dir"]) for a in act]); M = np.array([a["map"] for a in act])
    dn, mn = np.percentile(D, 99) + 1e-9, np.percentile(M, 99.5) + 1e-9
    rn = np.percentile(M.reshape(len(M), 10, 16).mean(1), 99.5) + 1e-9

    def shown(m):
        # a sound tells no height: what it calls up at each column is put on the two rows at the eye's own level
        # (organic/orient.py); the sites' own inputs are drawn faintly behind
        g = m.reshape(10, 16)
        o = 0.22 * np.clip(g / mn, 0, 1)
        o[4:6] = np.clip(g.mean(0) / rn, 0, 1)
        return o.ravel()

    cw, ch = 712, 400
    net, fps = Net(822, 884, 23.5), 20
    ff = encoder(f"{OUT}/actividad_{i}.mp4", fps)
    sm_d, sm_m, prev_on = np.zeros(32), np.zeros(160), 0
    for a, m, fr in zip(act, meta, frames(f"{RAW}/toma_{i}.mp4")):
        sm_d = np.maximum(0.82 * sm_d, np.clip(np.abs(a["dir"]) / dn, 0, 1))  # lights at once, fades over half a second
        sm_m = np.maximum(0.82 * sm_m, shown(a["map"]))
        hit, prev_on = m["on"] > prev_on, m["on"]
        im = Image.new("RGBA", (W, H), BG + (255,))
        take = Image.alpha_composite(fr.convert("RGBA"), marks(m, hit, 0.0)).resize((cw, ch), Image.LANCZOS)
        im.alpha_composite(rounded(take, 14), (48, 150))
        im = Image.alpha_composite(im, net.draw(lines, An * sm_d[:, None] * (0.25 + 0.75 * sm_m[None, :]), sm_d, sm_m, hot=sm_m > 0.6))
        d = ImageDraw.Draw(im)
        d.text((48, 40), name, font=f_name, fill=FG)
        net.labels(d)
        d.text((50, H - 138), "focus time", font=f_label, fill=MUTED)
        if m["talk"] > 40:
            d.text((176, H - 152), f"{100 * m['on'] / m['talk']:.0f}%", font=font(44, "SemiBold"), fill=FG)
        ff.stdin.write(im.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()
    print(f"written actividad_{i}.mp4,", len(act), "steps")


if __name__ == "__main__":
    a = sys.argv[1:] or ["growth"]
    if a[0] == "growth":
        growth()
    else:
        activity(int(a[1]) if len(a) > 1 else 2, *(a[2:3]))
