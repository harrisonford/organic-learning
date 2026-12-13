"""Draws the web films from real recorded runs (experiments/web_capture.py; out/web_videos/): every point is one unit
of the head, lit by its recorded activity; nothing is animated that did not happen. What is drawing and not
measurement is said in each film's .txt: activity is shown against each part's own largest in the run and smoothed
between the room's steps; a flash along a pathway is drawn when cells at both its ends are active at that step, its
travel time is the drawing's; the sound rings round the voice are a sign that it is sounding.

    .venv/bin/python experiments/web_render.py stage1 wide|square out/web_videos/<name>.mp4 [poster_second]
    .venv/bin/python experiments/web_render.py stage2 wide|square out/web_videos/<name>.mp4 [poster_second]

The cut (which stretch of which run, the words) is in CUTS below. Black, cream and red (the target and the strike);
Jost. 60 frames a second; the first and the last frame are the same picture, so the film loops.
"""
import json, os, subprocess, sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = f"{ROOT}/out/web_videos/work"
CREAM, RED = np.array([237, 230, 214], np.float32) / 255, np.array([235, 45, 35], np.float32) / 255
COL = {"sense": np.array([120, 190, 240], np.float32) / 255, "map": np.array([245, 200, 95], np.float32) / 255, "mem": np.array([185, 160, 255], np.float32) / 255,
       "motor": np.array([120, 225, 165], np.float32) / 255, "aside": np.array([200, 196, 188], np.float32) / 255, "strike": RED}
FPS, DT = 60, 0.05
SS = 2  # the static line work is drawn at twice the size and brought down


def font(px, weight=500):
    f = ImageFont.truetype(f"{ROOT}/out/fonts/Jost.ttf", int(px))
    f.set_variation_by_axes([weight])
    return f


def ray(hx, hy, a, L, box):
    """The end of a line of length L from (hx, hy) at angle a (picture coordinates, y down), stopped at the box's walls."""
    dx, dy = np.cos(a), -np.sin(a)
    x0, y0, x1, y1 = box
    for lim, d0, p0 in ((x0, dx, hx), (x1, dx, hx), (y0, dy, hy), (y1, dy, hy)):
        if abs(d0) > 1e-9:
            u = (lim - p0) / d0
            if 0 < u < L:
                L = u
    return hx + L * dx, hy + L * dy


def ease(u):
    u = float(np.clip(u, 0.0, 1.0))
    return u * u * (3 - 2 * u)


# ---------------------------------------------------------------- the cut: which stretch of which run, and the words
CUTS = {
    "stage1": {"runs": {"a": "s1_born.npz", "b": "s1_adult.npz"}, "segments": [
        {"run": "a", "src": 0.0, "len": 7.0, "text": "Born: it cannot tell\nwhere a voice comes from"},
        {"run": None, "len": 3.0, "text": "One hour of life later", "learn": True},
        {"run": "b", "src": 0.0, "len": 14.0, "text": "In the dark, it finds\nthe voice by ear"},
    ]},
    "stage2": {"runs": {"a": "s2_young.npz", "b": "s2_learned.npz"}, "segments": [
        {"run": "a", "src": 0.0, "len": 8.0, "text": "First hunt: it strikes\nfrom too far"},
        {"run": None, "len": 3.0, "text": "Four hours of hunting later", "learn": True},
        {"run": "b", "src": 0.0, "len": 15.0, "text": "It turns, waits,\nand strikes in reach"},
    ]},
}
if os.path.exists(f"{WORK}/cuts.json"):  # the stretches chosen after looking at the runs
    for k, v in json.load(open(f"{WORK}/cuts.json")).items():
        for seg, new in zip(CUTS[k]["segments"], v):
            seg.update(new)
FADE = 0.7  # seconds a stretch takes to come up and to go


# ---------------------------------------------------------------- drawing: points with a small close halo, added in light
class Canvas:
    def __init__(self, W, H):
        self.W, self.H = W, H
        self.k = {}

    def kern(self, r):
        key = round(float(r), 1)
        if key not in self.k:
            m = int(np.ceil(key * 3.4)) + 2
            yy, xx = np.mgrid[-m: m + 1, -m: m + 1]
            d = np.hypot(xx, yy)
            self.k[key] = (np.clip(key + 0.5 - d, 0.0, 1.0).astype(np.float32)[..., None], (0.34 * np.exp(-(d / (1.7 * key)) ** 2)).astype(np.float32)[..., None], m)
        return self.k[key]

    def stamp(self, buf, x, y, r, rgb, glow=0.0):
        core, halo, m = self.kern(r)
        xi, yi = int(round(x)), int(round(y))
        if xi - m < 0 or yi - m < 0 or xi + m + 1 > self.W or yi + m + 1 > self.H:
            return
        s = buf[yi - m: yi + m + 1, xi - m: xi + m + 1]
        s += core * rgb
        if glow > 0:
            s += halo * (rgb * glow)


def lines_layer(W, H, draw):
    """Static line work, drawn large and brought down; returns float RGB to add."""
    im = Image.new("RGB", (W * SS, H * SS), (0, 0, 0))
    draw(ImageDraw.Draw(im), SS)
    return np.asarray(im.resize((W, H), Image.LANCZOS), np.float32) / 255.0


def text_layer(W, H, items):
    """items: (x, y, text, px, weight, colour 0..255, anchor). Returns premultiplied RGB and alpha as floats."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for x, y, s, px, wt, col, anchor in items:
        d.multiline_text((x, y), s, font=font(px, wt), fill=tuple(col) + (255,), anchor=anchor, spacing=int(px * 0.28))
    a = np.asarray(im, np.float32) / 255.0
    return a[..., :3] * a[..., 3:], a[..., 3:]


# ---------------------------------------------------------------- stage 1: the head, drawn as the worm's nervous system
def worm_layout(aside_x=700):
    """Virtual coordinates (1200 x 800, the nose at the left). Each of our units at its nearest counterpart in the worm:
    the ears' channels as sensory cells with their processes to the nose; the sound's direction cells as the first
    interneurons beside the ring; the map's sites round the nerve ring, where the worm joins its senses and steers its
    head; the motors along the ventral cord. The eye's own model and the stabilising reflex have no counterpart in
    the worm and stand aside."""
    P = {}
    P["ears"] = [(318 + 15 * (k % 4), (262 if s == 0 else 496) + 14 * (k // 4)) for s in (0, 1) for k in range(16)]
    P["dir"] = [(602 + 15 * (k % 4), (262 if s == 0 else 496) + 14 * (k // 4)) for s in (0, 1) for k in range(16)]
    site = []
    for j in range(10):  # the map's rows: from the ring's inner edge outward
        for i in range(16):  # its columns: round the ring
            th = 2 * np.pi * (i + 0.5) / 16 + np.pi / 2
            r = 66 + 7.4 * j
            site.append((478 + 0.58 * r * np.cos(th), 400 + r * np.sin(th)))
    P["site"] = site
    P["m_eye"] = [(742, 543), (760, 543)]
    P["m_neck"] = [(836, 541), (854, 541)]
    P["model"] = [(aside_x + 17 * k, 640) for k in range(8)]
    P["vor"] = [(aside_x + 17 * k, 660) for k in range(8)]
    return P


def worm_outline(d, s, T):
    """The worm's head from the side, faint: body wall, pharynx (two bulbs and the isthmus), the ventral cord, the
    sensory processes to the nose. T maps virtual coordinates to the picture."""
    c = (58, 56, 52)
    hw = lambda x: 150.0 * (1.0 - np.exp(-(x - 40.0) / 105.0))
    xs = np.linspace(40, 900, 160)
    for sign in (-1, 1):
        d.line([T(x, 400 + sign * hw(x)) for x in xs], fill=c, width=2 * s)
    el = lambda cx, cy, rx, ry: d.ellipse([T(cx - rx, cy - ry), T(cx + rx, cy + ry)], outline=c, width=2 * s)
    el(250, 400, 78, 40)
    el(640, 400, 62, 50)
    for sign in (-1, 1):
        d.line([T(328, 400 + sign * 9), T(578, 400 + sign * 9)], fill=c, width=2 * s)
    d.line([T(x, 400 + hw(x) - 20) for x in np.linspace(500, 900, 80)], fill=(44, 43, 40), width=2 * s)  # the ventral cord
    for r0 in (58, 141):  # the nerve ring's inner and outer edge
        d.ellipse([T(478 - 0.58 * r0, 400 - r0), T(478 + 0.58 * r0, 400 + r0)], outline=(40, 39, 36), width=1 * s)
    for cy in (283, 517):  # the sensory processes to the nose
        d.line([T(318, cy), T(180, 400 + (cy - 400) * 0.5), T(46, 400)], fill=(40, 39, 36), width=1 * s)


def larva_layout(CX=600.0):
    """Virtual coordinates (1200 x 800): the larval zebrafish's brain from above, as in the team's film (tectum,
    pretectum, cerebellum, hindbrain and cord, the eyes and ears outside)."""
    def lobe(side, u, v, cx_off=82, cy=304, rx=74, ry=90):
        y = cy + (u - 0.5) * 2 * ry * 0.84
        half = rx * 0.86 * np.sqrt(max(0.0, 1.0 - ((u - 0.5) * 2 * 0.84) ** 2))
        return float(CX + side * (cx_off + (v - 0.5) * 2 * half)), float(y)
    gx, gy = 16, 10
    az = (np.arange(gx) + 0.5) / gx * 120.0 - 60.0
    order = np.argsort(np.abs(az))
    half_cols = {+1: [i for i in order if az[i] < 0], -1: [i for i in order if az[i] >= 0]}
    pos = {}
    for side, cols in half_cols.items():
        for r, i in enumerate(cols):
            for j in range(gy):
                pos[(i, j)] = lobe(-side, r / max(1, len(cols) - 1), j / max(1, gy - 1))
    P = {"sal": [], "mem": []}
    for j in range(gy):
        for i in range(gx):
            x, y = pos[(i, j)]
            P["sal"].append((x, y)); P["mem"].append((x + 4.5, y + 4.5))
    P["snd"] = P["sal"]
    P["far"] = [lobe(s, 0.55 + 0.09 * k, 1.12) for s in (-1, 1) for k in range(6)]
    P["size"] = [(CX + s * (16 + 13 * k), 168) for s in (-1, 1) for k in range(4)]
    P["binoc"] = [(CX + s * (12 + 9.5 * (k % 6)), 184 + 11 * (k // 6)) for s in (-1, 1) for k in range(11)]
    P["dir"] = [(CX + s * (22 + 11 * (k % 4)), 392 + 10 * (k // 4)) for s in (-1, 1) for k in range(16)]
    P["ear"] = [(CX + s * (196 + 10 * (k % 4)), 446 + 11 * (k // 4)) for s in (1, -1) for k in range(16)]
    P["model"] = [(CX + (k - 3.5) * 17, 436) for k in range(8)]
    P["vor"] = [(CX + s * (58 + 13 * (k % 2)), 470 + 14 * (k // 2)) for s in (-1, 1) for k in range(4)]
    P["state"] = [(CX, 468)]
    P["gen"] = [(CX - 20, 494), (CX + 20, 494), (CX - 20, 512), (CX + 20, 512)]
    P["genv"] = [(CX, 503)]
    P["strike"] = [(CX, 548)]
    P["touch"] = [(CX - 112, 474), (CX + 112, 474)]
    P["hunger"] = [(CX, 112)]
    P["m_eye"] = [(CX - 7, 304), (CX + 7, 304)]
    P["m_neck"] = [(CX - 8, 592), (CX + 8, 592)]
    P["m_body"] = [(CX - 8, 640), (CX + 8, 640)]
    return P


def larva_outline(d, s, T, CX=600.0, k=1.0):
    c = (58, 56, 52)
    el = lambda cx, cy, rx, ry, w=2: d.ellipse([T(cx - rx, cy - ry), T(cx + rx, cy + ry)], outline=c, width=w * s)
    el(CX, 112, 56, 34)
    for sg in (-1, 1):
        el(CX + sg * 176, 168, 44, 62)
        el(CX + sg * 82, 304, 80, 96)
        el(CX + sg * 212, 462, 34, 44)
    d.rounded_rectangle([T(CX - 84, 420), T(CX + 84, 452)], radius=int(14 * s * k), outline=c, width=2 * s)
    d.polygon([T(CX - 86, 456), T(CX + 86, 456), T(CX + 30, 606), T(CX + 12, 700), T(CX - 12, 700), T(CX - 30, 606)], outline=c)
    d.rounded_rectangle([T(CX - 76, 154), T(CX + 76, 206)], radius=int(16 * s * k), outline=c, width=1 * s)


# ---------------------------------------------------------------- the films
class Film:
    def __init__(self, stage, shape):
        self.stage, self.shape = stage, shape
        self.W, self.H = (1920, 1080) if shape == "wide" else (1080, 1080)
        self.cv = Canvas(self.W, self.H)
        cut = CUTS[stage]
        self.runs = {k: np.load(f"{WORK}/{v}", allow_pickle=False) for k, v in cut["runs"].items()}
        self.meta = {k: json.loads(str(r["meta"])) for k, r in self.runs.items()}
        self.segs = []
        t = 0.6  # the film begins and ends on the resting head
        for sg in cut["segments"]:
            self.segs.append({**sg, "t0": t})
            t += sg["len"]
        self.T_END = t + 0.6
        W, H = self.W, self.H
        if shape == "wide":
            self.brain = (20, -110, 1.45) if stage == "stage1" else (-70, 14, 1.40)
            self.panel = (1370, 230, 480)
            self.cap_xy, self.cap_px = (96, 1000), 60
        else:
            self.brain = (0, -110, 1.18) if stage == "stage1" else (-110, 16, 1.03)
            self.panel = (730, 720, 300)
            self.cap_xy, self.cap_px = (60, 1020), 50
        bx, by, bk = self.brain

        def T(x, y, s=1):
            return ((bx + x * bk) * s, (by + y * bk) * s)
        T.k = bk
        self.T = T
        self.setup1() if stage == "stage1" else self.setup2()
        self.caps = {}
        for sg in self.segs:  # the words of each stretch, kept as the box they fill (to blend only there)
            rgb, al = text_layer(W, H, [(self.cap_xy[0], self.cap_xy[1], sg["text"], self.cap_px, 500, (237, 230, 214), "ld")])
            ys, xs = np.nonzero(al[..., 0] > 0)
            y0, y1, x0, x1 = int(ys.min()), int(ys.max()) + 1, int(xs.min()), int(xs.max()) + 1
            self.caps[sg["text"]] = (rgb[y0:y1, x0:x1].copy(), al[y0:y1, x0:x1].copy(), (y0, y1, x0, x1))
        self.base = self.base + self.labels[0]  # the parts' names never lie over a cell: they are part of the still picture
        self.pulses = []
        self.rng = np.random.default_rng(3)

    # ---- stage 1
    def setup1(self):
        T, W, H = self.T, self.W, self.H
        ax = 700 if self.shape == "wide" else 90
        P = worm_layout(ax)
        k = self.T.k
        self.parts = [("ears", "sense", 3.6 * k), ("dir", "sense", 3.6 * k), ("site", "map", 3.0 * k), ("m_eye", "motor", 5.2 * k), ("m_neck", "motor", 5.2 * k), ("model", "aside", 3.6 * k), ("vor", "aside", 3.6 * k)]
        self.pos = {k: [T(x, y) for x, y in v] for k, v in P.items()}
        a, b = self.runs["a"], self.runs["b"]
        top = lambda key: max(float(np.percentile(np.concatenate([a[key].ravel(), b[key].ravel()]), 99.7)), 1e-6)
        self.norm = {"ears": top("ears"), "dir": top("dir"), "site": top("snd"), "model": top("model"), "vor": top("vor")}
        self.held = {}
        for rk, r in self.runs.items():  # what is drawn: the activity, kept for a moment so that the eye can see it (0.75 of the last step's)
            for key in ("ears", "dir", "snd", "model", "vor"):
                x = np.array(r[key], np.float32)
                for i in range(1, len(x)):
                    x[i] = np.maximum(x[i], 0.75 * x[i - 1])
                self.held[(rk, key)] = x
        self.base = lines_layer(W, H, lambda d, s: worm_outline(d, s, lambda x, y: T(x, y, s)))
        # the learned pathway: the direction cells' synapses onto the map (the adult's; none at birth)
        A = np.abs(np.asarray(b["A"], float))
        idx = np.argsort(A.ravel())[-520:]
        amax = float(A.max()) + 1e-9

        def learned(d, s):
            for f in idx:
                i, k = divmod(int(f), A.shape[1])
                v = int(20 + 70 * (A[i, k] / amax))
                d.line([T(*worm_layout()["dir"][i], s), T(*worm_layout()["site"][k], s)], fill=(int(v * 0.95), int(v * 0.78), int(v * 0.37)), width=1 * s)
        self.learned = lines_layer(W, H, learned)
        self.born_A = float(np.abs(np.asarray(a["A"], float)).max())
        lab = [(T(300, 236), "ears", "ls"), (T(600, 236), "sound direction", "ls"), (T(452, 236), "map", "ls"), (T(742, 600), "motors", "ls"), (T(ax, 712), "not in the worm", "ls")]
        px = 34 if self.shape == "wide" else 32
        items = [(x, y, s, px, 400, (150, 145, 135), an) for (x, y), s, an in lab]
        units = self.meta["b"]["units"]
        items.append((T(52, 150 if self.shape == "wide" else 196)[0], T(52, 150 if self.shape == "wide" else 196)[1], f"{units} cells", int(px * 1.5), 500, (237, 230, 214), "ls"))
        self.labels = text_layer(W, H, items)

    def cells1(self, run, f):
        r = self.runs[run]
        n = len(r["gaze"])
        i0 = int(np.clip(np.floor(f), 0, n - 1)); i1 = min(i0 + 1, n - 1); u = float(f - i0)
        lp = lambda key: (1 - u) * r[key][i0] + u * r[key][i1]
        hp = lambda key: (1 - u) * self.held[(run, key)][i0] + u * self.held[(run, key)][i1]
        g = lambda key, nk: np.clip(hp(key) / self.norm[nk], 0, 1) ** 0.6
        ev, nv = lp("eye_v"), lp("neck_v")
        return {"ears": g("ears", "ears"), "dir": g("dir", "dir"), "site": g("snd", "site"), "model": g("model", "model"), "vor": g("vor", "vor"),
                "m_eye": np.clip(np.array([max(0.0, ev[0]), max(0.0, -ev[0])]) / 200.0, 0, 1) ** 0.6,
                "m_neck": np.clip(np.array([max(0.0, nv[0]), max(0.0, -nv[0])]) / 40.0, 0, 1) ** 0.6}

    def panel1(self, d, run, f, alpha, s, t):
        """The room from above: the head at its place, its gaze, the voices; the one sounding in red."""
        px, py, size = self.panel
        r = self.runs[run]
        room, head = r["room"], r["head"]
        k = size / max(room) * s
        ox, oy = px * s + (size * s - room[0] * k) / 2, py * s + (size * s - room[1] * k) / 2
        mp = lambda x, y: (ox + x * k, oy + (room[1] - y) * k)
        c = lambda v: tuple(int(x * alpha) for x in v)
        d.rectangle([mp(0, room[1]), mp(room[0], 0)], outline=c((70, 68, 63)), width=2 * s)
        n = len(r["gaze"])
        i0 = int(np.clip(np.floor(f), 0, n - 1)); i1 = min(i0 + 1, n - 1); u = float(f - i0)
        who = int(r["talk"][i0])
        for i, p in enumerate((1 - u) * r["pos"][i0] + u * r["pos"][i1]):
            x, y = mp(p[0], p[1])
            if i == who:
                for ph in (0.0, 0.5):  # a sign that it is sounding
                    w = ((t * 1.1 + ph) % 1.0)
                    rr = (10 + 34 * w) * s
                    d.ellipse([x - rr, y - rr, x + rr, y + rr], outline=c(tuple(int(v * (1 - w)) for v in (235, 45, 35))), width=2 * s)
                d.ellipse([x - 9 * s, y - 9 * s, x + 9 * s, y + 9 * s], fill=c((235, 45, 35)))
            else:
                d.ellipse([x - 6 * s, y - 6 * s, x + 6 * s, y + 6 * s], outline=c((110, 106, 98)), width=2 * s)
        g0, g1 = float(r["gaze"][i0]), float(r["gaze"][i1])
        g = g0 + ((g1 - g0 + 180) % 360 - 180) * u
        hx, hy = mp(head[0], head[1])
        L = 1.5 * k
        box = (*mp(0, room[1]), *mp(room[0], 0))
        for da, col, wd in ((-15, (90, 87, 80), 1), (15, (90, 87, 80), 1), (0, (237, 230, 214), 3)):
            a = np.radians(g + da)
            d.line([hx, hy, *ray(hx, hy, a, L, box)], fill=c(col), width=wd * s)
        d.ellipse([hx - 9 * s, hy - 9 * s, hx + 9 * s, hy + 9 * s], fill=c((237, 230, 214)))

    # ---- stage 2
    def setup2(self):
        T, W, H = self.T, self.W, self.H
        P = larva_layout()
        self.order = self.meta["a"]["order"]
        self.off, o = {}, 0
        for k, m in self.order:
            self.off[k] = (o, m); o += m
        kind = {"sal": "map", "snd": "sense", "mem": "mem", "far": "map", "size": "sense", "binoc": "sense", "dir": "sense", "ear": "sense", "model": "aside", "vor": "aside", "state": "motor", "gen": "motor",
                "genv": "motor", "strike": "strike", "touch": "sense", "hunger": "aside", "m_eye": "motor", "m_neck": "motor", "m_body": "motor"}
        rad = {"sal": 3.0, "mem": 1.9, "far": 3.2, "size": 3.6, "binoc": 3.2, "dir": 3.0, "ear": 3.0, "model": 3.6, "vor": 3.6, "state": 6.0, "gen": 4.2, "genv": 3.2, "strike": 9.0, "touch": 4.6, "hunger": 7.0,
               "m_eye": 4.2, "m_neck": 4.6, "m_body": 5.2}
        self.parts = [(k, kind[k], rad[k] * self.T.k / 1.0) for k in ("mem", "sal", "far", "size", "binoc", "dir", "ear", "model", "vor", "state", "gen", "genv", "strike", "touch", "hunger", "m_eye", "m_neck", "m_body")]
        self.pos = {k: [T(x, y) for x, y in v] for k, v in P.items()}
        self.base = lines_layer(W, H, lambda d, s: larva_outline(d, s, lambda x, y: T(x, y, s), k=T.k))
        self.base_T = T
        self.w = {"a": np.array(self.meta["a"]["w"], float), "b": np.array(self.meta["b"]["w"], float)}

        def syn(w):
            def draw(d, s):
                for kk in range(22):
                    v = int(26 + 150 * float(w[kk]))
                    d.line([T(*P["binoc"][kk], s), T(*P["strike"][0], s)], fill=(v, int(v * 0.28), int(v * 0.24)), width=1 * s)
            return lines_layer(W, H, draw)
        self.syn = {"a": syn(self.w["a"]), "b": syn(self.w["b"])}
        px = 34 if self.shape == "wide" else 32
        lab = [(T(668, 122), "hunger", "ls"), (T(836, 176), "distance cells", "ls"), (T(770, 300), "map and memory", "ls"), (T(254, 392), "hearing", "ls"), (T(640, 558), "strike", "ls"), (T(640, 650), "body", "ls")]
        items = [(x, y, s, px, 400, (150, 145, 135), an) for (x, y), s, an in lab]
        items.append((T(250, 96)[0], T(250, 96)[1], f"{self.meta['b']['units']} cells", int(px * 1.5), 500, (237, 230, 214), "ls"))
        self.labels = text_layer(W, H, items)

    def cells2(self, run, f):
        r = self.runs[run]["cells"]
        n = len(r)
        i0 = int(np.clip(np.floor(f), 0, n - 1)); i1 = min(i0 + 1, n - 1); u = float(f - i0)
        row = ((1 - u) * r[i0] + u * r[i1]) ** 0.6
        out = {k: row[o: o + m] for k, (o, m) in self.off.items()}
        out["sal"] = np.maximum(out["sal"], 0.0)
        return out

    def panel2(self, d, run, f, alpha, s, t):
        px, py, size = self.panel
        m, r = self.meta[run], self.runs[run]["room"]
        room = m["room_size"]
        k = size / max(room) * s
        ox, oy = px * s + (size * s - room[0] * k) / 2, py * s + (size * s - room[1] * k) / 2
        mp = lambda x, y: (ox + x * k, oy + (room[1] - y) * k)
        c = lambda v: tuple(int(x * alpha) for x in v)
        d.rectangle([mp(0, room[1]), mp(room[0], 0)], outline=c((70, 68, 63)), width=2 * s)
        for x, y, sx, sy in m["furniture"]:
            d.rectangle([mp(x - sx, y + sy), mp(x + sx, y - sy)], fill=c((34, 33, 31)))
        n = len(r)
        i0 = int(np.clip(np.floor(f), 0, n - 1)); i1 = min(i0 + 1, n - 1); u = float(f - i0)
        lp = lambda col: float((1 - u) * r[i0, col] + u * r[i1, col])
        ang = lambda col: float(r[i0, col] + ((r[i1, col] - r[i0, col] + 180) % 360 - 180) * u)
        j0 = max(0, i0 - 160)
        path = [mp(float(a), float(b)) for a, b in r[j0: i0 + 1, :2]]
        if len(path) > 1:
            d.line(path, fill=c((60, 58, 54)), width=2 * s)
        hx, hy = mp(lp(0), lp(1))
        gz, hd = np.radians(ang(3)), np.radians(ang(2))
        d.line([hx, hy, *ray(hx, hy, gz, 1.5 * k, (*mp(0, room[1]), *mp(room[0], 0)))], fill=c((237, 230, 214)), width=3 * s)
        d.line([hx, hy, hx + 0.4 * k * np.cos(hd), hy - 0.4 * k * np.sin(hd)], fill=c((140, 136, 126)), width=5 * s)
        if not np.isnan(r[i0, 4]) and not np.isnan(r[i1, 4]) and np.hypot(r[i1, 4] - r[i0, 4], r[i1, 5] - r[i0, 5]) < 0.5:
            x, y = mp(lp(4), lp(5))
            d.ellipse([x - 10 * s, y - 10 * s, x + 10 * s, y + 10 * s], fill=c((235, 45, 35)))
        # a strike: a ring that opens; a catch: a larger one
        for col, rad, wid in ((8, 34, 3), (6, 60, 5)):
            ev = np.flatnonzero(np.diff(r[max(0, i0 - 14): i0 + 2, col]) > 0)
            if len(ev):
                age = (f - (max(0, i0 - 14) + ev[-1] + 1)) * DT
                if 0 <= age < 0.6:
                    w = age / 0.6
                    rr = (10 + rad * w) * s
                    d.ellipse([hx - rr, hy - rr, hx + rr, hy + rr], outline=c(tuple(int(v * (1 - w)) for v in (235, 45, 35))), width=wid * s)
        d.ellipse([hx - 9 * s, hy - 9 * s, hx + 9 * s, hy + 9 * s], fill=c((237, 230, 214)))

    # ---- flashes along the pathways
    def emit(self, cells, env):
        if env < 0.5:
            return
        if self.stage == "stage1":
            ways = [("ears", "dir", "sense", 4, 0.45), ("dir", "site", "map", 6, 0.45), ("site", "m_eye", "motor", 3, 0.5)]
        else:
            ways = [("ear", "dir", "sense", 3, 0.5), ("dir", "sal", "map", 4, 0.5), ("binoc", "strike", "strike", 5, 0.25), ("sal", "m_eye", "motor", 2, 0.6), ("sal", "m_body", "motor", 2, 0.6)]
        for src, dst, col, n, th in ways:
            a, b = np.asarray(cells[src]), np.asarray(cells["site" if (dst == "site") else dst])
            if dst == "sal" and self.stage == "stage2":
                b = np.maximum(np.asarray(cells["sal"]), 0)
            if a.max() < th or b.max() < th:
                continue
            ia = np.argsort(a)[-n:]
            ib = np.argsort(b)[-max(1, min(n, len(b))):]
            for q in range(n):
                i, j = int(ia[q]), int(ib[q % len(ib)])
                if a[i] < th or b[j] < th * 0.8:
                    continue
                if src == "binoc":
                    amp = float(a[i]) * float(self.cur_w[i]) * 2.0  # what the cell sends is its activity times its synapse
                    if amp < 0.12:
                        continue
                else:
                    amp = float(a[i] * b[j])
                self.pulses.append({"p0": self.pos[src][i], "p1": self.pos[dst if dst != "site" else "site"][j], "t": 0.0, "dur": 0.22 + 0.1 * self.rng.random(), "rgb": COL[col], "amp": min(1.0, amp)})

    # ---- one frame
    def frame(self, t, step_emit):
        W, H = self.W, self.H
        seg = None
        for sg in self.segs:
            if sg["t0"] <= t < sg["t0"] + sg["len"]:
                seg = sg
        buf = self.base.copy()
        env, run, f = 0.0, None, 0.0
        learn = 0.0  # how much of what was learned is drawn: 0 as born, 1 as after the life
        first_learn = next(s for s in self.segs if s.get("learn"))
        if t >= first_learn["t0"] + first_learn["len"]:
            learn = 1.0
        elif t >= first_learn["t0"]:
            learn = ease((t - first_learn["t0"] - 0.4) / (first_learn["len"] - 0.8))
        end_fade = ease((self.T_END - t) / 1.0)  # the film goes back to the head as born, so that it loops
        learn *= end_fade
        if seg is not None:
            u = t - seg["t0"]
            env = min(ease(u / FADE), ease((seg["len"] - u) / FADE))
            if seg["run"] is not None:
                run, f = seg["run"], (seg["src"] + u) / DT
        if self.stage == "stage1":
            buf += self.learned * learn
            cells = self.cells1(run, f) if run else None
        else:
            buf += self.syn["a"] * (1 - learn) + self.syn["b"] * learn
            self.cur_w = self.w["a"] * (1 - learn) + self.w["b"] * learn
            cells = self.cells2(run, f) if run else None
        # the cells: a dim point each, brighter with its activity
        for key, kind, r in self.parts:
            col = COL[kind]
            pts = self.pos[key if key in self.pos else "sal"]
            act = None if cells is None else np.asarray(cells["site" if key == "site" else key]) * env
            snd = None if (cells is None or key != "sal" or self.stage != "stage2") else np.asarray(cells["snd"]) * env
            for i, (x, y) in enumerate(pts):
                a = 0.0 if act is None else float(act[i])
                c = col
                if snd is not None and snd[i] > a:
                    a, c = float(snd[i]), COL["sense"]
                self.cv.stamp(buf, x, y, r * (1.0 + 0.25 * a), c * (0.30 + 0.70 * a) + (0.40 * a * a), glow=1.0 * a)
        # the flashes
        if cells is not None and step_emit:
            self.emit(cells, env)
        keep = []
        for p in self.pulses:
            p["t"] += 1.0 / FPS
            u = p["t"] / p["dur"]
            if u < 1.0:
                keep.append(p)
                for back, amp in ((0.0, 1.0), (0.09, 0.5), (0.18, 0.22)):
                    v = ease(max(0.0, u - back))
                    x = p["p0"][0] + (p["p1"][0] - p["p0"][0]) * v
                    y = p["p0"][1] + (p["p1"][1] - p["p0"][1]) * v
                    self.cv.stamp(buf, x, y, 2.3, (p["rgb"] * 0.7 + 0.3) * p["amp"] * amp * env, glow=0.8)
        self.pulses = keep
        img = np.clip(buf, 0.0, 1.0, out=buf)
        # the words of this stretch
        if seg is not None:
            rgb, al, (y0, y1, x0, x1) = self.caps[seg["text"]]
            img[y0:y1, x0:x1] = img[y0:y1, x0:x1] * (1 - al * env) + rgb * env
        out = Image.fromarray((img * 255).astype(np.uint8))
        # the room from above
        px, py, size = self.panel
        pim = Image.new("RGB", (size * SS + 80 * SS, size * SS + 80 * SS), (0, 0, 0))
        pd = ImageDraw.Draw(pim)

        if run is not None:
            old = self.panel
            self.panel = (40, 40, size)
            (self.panel1 if self.stage == "stage1" else self.panel2)(pd, run, f, env, SS, t)
            self.panel = old
        else:
            room = self.runs["a"]["room"] if self.stage == "stage1" else np.array(self.meta["a"]["room_size"], float)
            k = size / max(room) * SS
            ox, oy = 40 * SS + (size * SS - room[0] * k) / 2, 40 * SS + (size * SS - room[1] * k) / 2
            pd.rectangle([ox, oy, ox + room[0] * k, oy + room[1] * k], outline=(70, 68, 63), width=2 * SS)
        out.paste(pim.resize((size + 80, size + 80), Image.LANCZOS), (px - 40, py - 40))
        return out


def render(stage, shape, dst, poster_s=None):
    film = Film(stage, shape)
    n = int(round(film.T_END * FPS))
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{film.W}x{film.H}", "-r", str(FPS), "-i", "-", "-an",
                           "-c:v", "libx264", "-preset", "slow", "-pix_fmt", "yuv420p", "-crf", os.environ.get("CRF", "20"), "-movflags", "+faststart", dst], stdin=subprocess.PIPE)
    first = None
    for i in range(n):
        t = i / FPS if i < n - 1 else 0.0  # the last frame is the first
        if i == n - 1:
            film.pulses = []
        im = film.frame(t, step_emit=(i % 3 == 0))
        if first is None:
            first = im
        if poster_s is not None and i == int(round(poster_s * FPS)):
            im.save(dst.replace(".mp4", "_poster.png"))
        ff.stdin.write(np.asarray(im).tobytes())
    ff.stdin.close()
    ff.wait()
    print("written", dst, os.path.getsize(dst) // 1024, "kB", round(film.T_END, 1), "s", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "still":  # one frame, to look at: still <stage> <shape> <second> <png>
        f = Film(sys.argv[2], sys.argv[3])
        t = float(sys.argv[4])
        for i in range(int(max(0.0, t - 0.5) * FPS), int(t * FPS) + 1):  # the half second before, so that the flashes are there
            im = f.frame(i / FPS, step_emit=(i % 3 == 0))
        im.save(sys.argv[5])
    else:
        render(sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]) if len(sys.argv) > 4 else None)
