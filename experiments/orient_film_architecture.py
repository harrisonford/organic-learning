"""The film's picture of the head's architecture at work (2026-12-05; Kris: "mostrar la arquitectura prendiendo sus
clusters de neuronas y brotes conexiones"). Two clips in out/film/assets/, both drawn from the head's own numbers:

  conexiones.mp4   the learned connections from the ears' 32 direction cells to the map's 160 sites, as they are in
                   kept heads of one life at 0, 2, 5, 10, 15, 20 and 30 minutes of its life with ears (the strongest
                   of the adult's, drawn as strong as they are at each age)
  actividad.mp4    the same units while the adult orients in the dark: each direction cell and each site as bright as
                   it is active at that step, the eye in its orbit, the neck (data kept while the clip was filmed:
                   out/film/assets/actividad_a_oscuras.pkl); the left of the frame is left empty for the clip

    .venv/bin/python experiments/orient_film_architecture.py
"""
import os, pickle, subprocess, sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W, H, OUT = 1280, 720, "out/film/assets"
BG, FG, MUTED, FAINT, TALK, GAZE = (11, 12, 14), (242, 244, 249), (169, 176, 189), (38, 41, 46), (217, 89, 38), (57, 135, 229)
FONT, BOLD = "/usr/share/fonts/liberation/LiberationSans-Regular.ttf", "/usr/share/fonts/liberation/LiberationSans-Bold.ttf"
f_title, f_lab, f_big = ImageFont.truetype(BOLD, 34), ImageFont.truetype(FONT, 20), ImageFont.truetype(BOLD, 56)
E = os.environ.get
LIFE = E("LIFE", "curve_s0")
AGES = [0, 2, 5, 10, 15, 20, 30]


def mix(c, a):
    return tuple(int(BG[i] + (c[i] - BG[i]) * float(np.clip(a, 0, 1))) for i in range(3))


class Net:
    """Where each unit is drawn. x0: the left edge of the picture of the network."""

    def __init__(self, x0, scale=1.0):
        s = scale
        self.dir_xy = [(x0 + 40 * s, 150 + i * (430 / 31) * s) for i in range(32)]
        gx, gy = 16, 10
        self.map_xy = [(x0 + 190 * s + c * 24 * s, 250 + (gy - 1 - r) * 24 * s) for r in range(gy) for c in range(gx)]
        self.eye_c, self.neck_c, self.r = (x0 + 650 * s, 260), (x0 + 650 * s, 480), 62 * s
        self.x0, self.s = x0, s

    def draw(self, d, A, w_line, dir_a, map_a, eye=None, neck=None, talker=None, lines=None):
        for j, k in (lines if lines is not None else []):
            a = w_line[j, k]
            if a > 0.02:
                d.line([self.dir_xy[j], self.map_xy[k]], fill=mix(GAZE, 0.15 + 0.85 * a), width=1 if a < 0.5 else 2)
        for j, (x, y) in enumerate(self.dir_xy):
            r = 5
            d.ellipse([x - r, y - r, x + r, y + r], fill=mix(FG, 0.18 + 0.82 * dir_a[j]))
        for k, (x, y) in enumerate(self.map_xy):
            r = 7
            d.ellipse([x - r, y - r, x + r, y + r], fill=mix(TALK if map_a[k] > 0.6 else FG, 0.12 + 0.88 * map_a[k]))
        d.text((self.dir_xy[0][0] - 28, 104), "oídos", font=f_lab, fill=MUTED)
        d.text((self.map_xy[-16][0], self.map_xy[-16][1] - 40), "mapa", font=f_lab, fill=MUTED)
        for (cx, cy), name in ((self.eye_c, "ojo"), (self.neck_c, "cuello")):
            d.ellipse([cx - self.r, cy - self.r, cx + self.r, cy + self.r], outline=MUTED, width=2)
            d.text((cx - 22, cy - self.r - 30), name, font=f_lab, fill=MUTED)
        if eye is not None:
            ex, ey = self.eye_c[0] - eye[0] / 26.0 * (self.r - 12), self.eye_c[1] - eye[1] / 26.0 * (self.r - 12)
            d.ellipse([ex - 11, ey - 11, ex + 11, ey + 11], fill=GAZE)
        if neck is not None:
            a = np.radians(neck + 90.0)  # straight ahead drawn upward
            cx, cy = self.neck_c
            d.line([cx, cy, cx + self.r * np.cos(a), cy - self.r * np.sin(a)], fill=FG, width=4)
            if talker is not None:
                b = np.radians(neck + talker + 90.0)
                tx, ty = cx + (self.r + 12) * np.cos(b), cy - (self.r + 12) * np.sin(b)
                d.ellipse([tx - 8, ty - 8, tx + 8, ty + 8], fill=TALK)


def encoder(path, fps):
    return subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", path], stdin=subprocess.PIPE)


def top_lines(A, n=260):
    idx = np.argsort(np.abs(A).ravel())[::-1][:n]
    return [(int(i // A.shape[1]), int(i % A.shape[1])) for i in idx]


def growth():
    As = []
    for a in AGES:
        p = f"out/heads/gaze_{LIFE}_ears{a:g}.pkl"
        if not os.path.exists(p):
            break
        As.append(np.asarray(pickle.load(open(p, "rb")).eye.A, np.float64))
    assert len(As) >= 2, "kept heads of the life with ears are not there yet"
    ages = AGES[:len(As)]
    top = np.abs(As[-1]).max()
    lines = top_lines(As[-1])
    net, fps, dur = Net(300, 1.0), 30, 7.0
    ff = encoder(f"{OUT}/conexiones.mp4", fps)
    for f in range(int((dur + 2.0) * fps)):
        t = min(1.0, f / fps / dur)
        age = t * ages[-1]
        i = int(np.searchsorted(ages, age, side="right") - 1)
        i = min(i, len(ages) - 2)
        u = (age - ages[i]) / (ages[i + 1] - ages[i])
        A = (1 - u) * As[i] + u * As[i + 1]
        im = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(im)
        act = np.clip(np.abs(A) / top, 0, 1)
        net.draw(d, A, act, np.clip(act.sum(1) / (act.sum(1).max() + 1e-9), 0, 1) * 0.6, np.clip(act.sum(0) / (np.abs(As[-1]).sum(0).max() / top + 1e-9), 0, 1) * 0.6, lines=lines)
        d.text((60, 36), "Las conexiones brotan viviendo", font=f_title, fill=FG)
        d.text((60, 610), f"minuto {age:.0f}", font=f_big, fill=FG)
        d.text((60, 676), "de vida con oídos", font=f_lab, fill=MUTED)
        ff.stdin.write(np.asarray(im).tobytes())
    ff.stdin.close(); ff.wait()
    print("written conexiones.mp4, ages", ages)


def activity():
    act = pickle.load(open(f"{OUT}/actividad_a_oscuras.pkl", "rb"))
    A = np.asarray(pickle.load(open("out/heads/gaze_s0_adult.pkl", "rb")).eye.A, np.float64)
    lines = top_lines(A, 200)
    D = np.array([np.abs(a["dir"]) for a in act]); M = np.array([a["map"] for a in act])
    dn, mn = np.percentile(D, 99) + 1e-9, np.percentile(M, 99.5) + 1e-9
    rn = np.percentile(M.reshape(len(M), 10, 16).mean(1), 99.5) + 1e-9

    def shown(m):
        # a sound tells no height: what it calls up at each column is put on the two rows at the eye's own level
        # (organic/orient.py `sound_horizon`); the sites' own inputs are drawn faintly behind
        g = m.reshape(10, 16)
        o = 0.22 * np.clip(g / mn, 0, 1)
        o[4:6] = np.clip(g.mean(0) / rn, 0, 1)
        return o.ravel()
    An = np.abs(A) / np.abs(A).max()
    net, fps = Net(590, 0.92), 20
    ff = encoder(f"{OUT}/actividad.mp4", fps)
    sm_d, sm_m = np.zeros(32), np.zeros(160)
    for a in act:
        sm_d = np.maximum(0.82 * sm_d, np.clip(np.abs(a["dir"]) / dn, 0, 1))  # lights at once, fades over half a second
        sm_m = np.maximum(0.82 * sm_m, shown(a["map"]))
        im = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(im)
        net.draw(d, A, An * sm_d[:, None] * (0.3 + 0.7 * sm_m[None, :]), sm_d, sm_m, eye=a["eye"], neck=a["neck"][0], talker=a["talker_az"], lines=lines)
        d.text((40, 36), "Una voz enciende el mapa", font=f_title, fill=FG)
        d.text((40, 80), "el ojo salta, el cuello lo sigue", font=f_lab, fill=MUTED)
        ff.stdin.write(np.asarray(im).tobytes())
    ff.stdin.close(); ff.wait()
    print("written actividad.mp4,", len(act), "steps")


if __name__ == "__main__":
    for k in (sys.argv[1:] or ["growth", "activity"]):
        {"growth": growth, "activity": activity}[k]()
