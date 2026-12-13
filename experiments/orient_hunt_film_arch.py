"""The hunter's film with its whole architecture at work (stage 2a; 2026-12-12, Kris: as the fruit fly's films show
the entire brain, show ours with the biological parts that light up).

Left: what the camera gives and the room from above (as experiments/orient_hunt_film.py). Right: every cell of the
head drawn as a dot in its part, as bright as it is active at that step, read from the head's own state while it
hunts (nothing is staged):
  the eye's map (the tectum's 160 sites: what sight excites in blue-white, what sound calls up in orange, the place
  that stands out ringed), the ears' 32 level cells, the size cells (8), the binocular cells (22) and their learned
  synapses onto the strike, the strike's command, the cells of the reflex that holds the gaze against the head's own
  turn (vestibulo-ocular) and of the eye's model of its own movement, the motors (eye, neck, body), and the body's
  inner cells: hunger (the store), the state cell (the larva's raphe group), the circuit of the body's own bouts,
  the two touch cells.

    .venv/bin/python experiments/orient_hunt_film_arch.py out/film/stage2/x.mp4 "two|Dos ojos, golpe aprendido|7|1" ...

Scenes, kinds and env as experiments/orient_hunt_film.py.
"""
import copy, json, os, subprocess, sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import experiments.orient_hunt_film as F  # noqa: E402  (sets the room's environment; hunter(), furniture())
from organic.sim_room import ROOM  # noqa: E402
from organic.hunt_room import BOUT  # noqa: E402

G, E = F.G, os.environ.get
DT, SECONDS, BASE = F.DT, F.SECONDS, F.BASE
W, H = 1280, 720
BG, FG, MUTED, FAINT, PREYC, GAZE = F.BG, F.FG, F.MUTED, F.FAINT, F.PREYC, F.GAZE
DIM = (46, 50, 58)
f_title, f_text, f_lab, f_num = ImageFont.truetype(F.BOLD, 30), ImageFont.truetype(F.FONT, 22), ImageFont.truetype(F.FONT, 15), ImageFont.truetype(F.BOLD, 52)


def mix(a, b, t):
    t = float(np.clip(t, 0.0, 1.0))
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def dot(d, x, y, r, t, col=FG):
    t = float(np.clip(t, 0.0, 1.0)) ** 0.6  # a faint activity is still seen
    r = r * (1.0 + 0.35 * t)
    d.ellipse([x - r, y - r, x + r, y + r], fill=mix(DIM, col, t))


class Level:
    """A part's activity scaled by its own recent largest (so that every part can be seen), with a slow fall."""

    def __init__(self, n, fall=0.0):
        self.top, self.v, self.fall = 1e-9, np.zeros(n), fall

    def __call__(self, x):
        x = np.maximum(np.nan_to_num(np.asarray(x, float).ravel()), 0.0) if x is not None else None
        if x is not None and len(x) == len(self.v):
            self.v = np.maximum(x, self.v * self.fall)
        else:
            self.v = self.v * self.fall
        self.top = max(self.top * 0.985, float(self.v.max()), 1e-9)
        return np.clip(self.v / self.top, 0.0, 1.0)


def frame_of(room, h, title, st, t, cap, lv):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    e, b = h.eye, h.trunk
    d.text((30, 22), title, font=f_title, fill=FG)
    # ---- left: the camera, the room from above
    pic = np.clip(h.prev if h.prev is not None else np.zeros((144, 264)), 0, 1)
    x0, y0, cw, ch = 30, 78, 418, 228
    im.paste(Image.fromarray((pic * 255).astype(np.uint8)).resize((cw, ch), Image.BILINEAR).convert("RGB"), (x0, y0))
    d.rectangle([x0, y0, x0 + cw, y0 + ch], outline=FAINT, width=2)
    f = room.f * cw / 264.0
    cx = x0 + cw / 2 - f * np.tan(np.radians(float(e.yaw)))
    cy = y0 + ch / 2 - f * np.tan(np.radians(float(e.pitch))) / max(np.cos(np.radians(float(e.yaw))), 1e-3)
    if x0 + 8 < cx < x0 + cw - 8 and y0 + 8 < cy < y0 + ch - 8:
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], outline=GAZE, width=2)
    s = 50.0
    mx, my = x0 + (cw - ROOM[0] * s) / 2, 330

    def mp(x, y):
        return mx + x * s, my + (ROOM[1] - y) * s

    d.rectangle([mx, my, mx + ROOM[0] * s, my + ROOM[1] * s], outline=MUTED, width=2)
    p, q = mp(BOUT["edge"], ROOM[1] - BOUT["edge"]), mp(ROOM[0] - BOUT["edge"], BOUT["edge"])
    d.rectangle([p[0], p[1], q[0], q[1]], outline=FAINT, width=1)
    for x, y, sx, sy in st["furniture"]:
        p, q = mp(x - sx, y + sy), mp(x + sx, y - sy)
        d.rectangle([p[0], p[1], q[0], q[1]], fill=FAINT)
    if len(st["path"]) > 1:
        d.line([mp(x, y) for x, y in st["path"][-400:]], fill=(70, 75, 84), width=2)
    if len(st["prey_path"]) > 1:
        d.line([mp(x, y) for x, y in st["prey_path"][-24:]], fill=(110, 52, 28), width=2)
    hx, hy = mp(room.head[0], room.head[1])
    for ang, col, wid, ln in ((room.heading, MUTED, 3, 0.45), (room.heading + h.neck_yaw + float(e.yaw), GAZE, 2, 1.6)):
        r = np.radians(ang)
        d.line([hx, hy, hx + ln * s * np.cos(r), hy - ln * s * np.sin(r)], fill=col, width=wid)
    d.ellipse([hx - 7, hy - 7, hx + 7, hy + 7], fill=FG)
    struck = st["strike_t"] is not None and t - st["strike_t"] < 0.45
    if struck:
        d.ellipse([hx - 18, hy - 18, hx + 18, hy + 18], outline=FG, width=3)
    if st["catch_t"] is not None and t - st["catch_t"] < 0.8:
        d.ellipse([hx - 25, hy - 25, hx + 25, hy + 25], outline=PREYC, width=4)
    for i in range(room.n):
        if room.gone[i] <= 0:
            x, y = mp(room.pos[i][0], room.pos[i][1])
            d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=PREYC)
    d.text((30, 610), f"caught: {st['caught']}", font=f_text, fill=FG)
    d.text((210, 610), f"escapes: {st['flights']}", font=f_text, fill=FG)
    d.text((398, 610), f"{int(t) // 60}:{int(t) % 60:02d}", font=f_text, fill=MUTED)
    d.rectangle([30, 676, 30 + int(418 * t / SECONDS), 680], fill=MUTED)

    # ---- right: the architecture, every cell a dot
    def label(x, y, text, anchor="la"):
        d.text((x, y), text, font=f_lab, fill=MUTED, anchor=anchor)

    gx, gy = e.grid
    sp = 16
    ax, ay = 648, 112  # the map's first site
    site = lambda i, j: (ax + i * sp, ay + j * sp)
    mcx, map_r, map_b = ax + (gx - 1) * sp / 2, ax + (gx - 1) * sp + 12, ay + (gy - 1) * sp + 12
    my2 = 292  # the memory cells' first row
    ear_x, ear_y = 500, 124
    size_x, bin_x, cell_y = 962, 1062, 96
    strike = (1140, 222)
    mot = {"ojo": (1218, 122), "cuello": (1218, 232), "cuerpo": (1218, 342)}
    # the paths between the parts (faint), drawn first
    for pts in ([(ear_x + 76, ear_y + 96), (ax - 12, ay + 72)], [(map_r, ay + 40), (size_x - 10, cell_y + 60)], [(map_r, ay + 110), (bin_x - 10, cell_y + 150)],
                [(mcx, ay - 12), (mcx, 64), (mot["ojo"][0], 64), (mot["ojo"][0], mot["ojo"][1] - 22)], [(mot["ojo"][0], mot["ojo"][1] + 44), (mot["cuello"][0], mot["cuello"][1] - 22)],
                [(mot["cuello"][0], mot["cuello"][1] + 44), (mot["cuerpo"][0], mot["cuerpo"][1] - 22)], [(strike[0] + 14, strike[1] + 8), (mot["cuerpo"][0] - 20, mot["cuerpo"][1] - 10)],
                [(mcx, map_b), (mcx, my2 - 26)]):
        d.line(pts, fill=FAINT, width=1)
    # the eye's map: sight in blue-white, what sound calls up in orange; the place that stands out ringed
    sal, snd = lv["sal"](cap.get("sal")), lv["snd"](cap.get("snd"))
    for j in range(gy):
        for i in range(gx):
            k = j * gx + i
            x, y = site(i, j)
            a1, a2 = float(sal[k]) ** 0.6, float(snd[k]) ** 0.6
            c = mix(mix(DIM, (175, 208, 255), a1), PREYC, 0.85 * a2)
            r = 3 + 3.4 * max(a1, a2)
            d.ellipse([x - r, y - r, x + r, y + r], fill=c)
    loc = getattr(e, "locus", None)
    if loc is not None:
        k = int(np.argmin((e.cell_dx.ravel() - loc[0]) ** 2 + (e.cell_dy.ravel() - loc[1]) ** 2))
        x, y = site(k % gx, k // gx)
        d.ellipse([x - 10, y - 10, x + 10, y + 10], outline=FG, width=2)
    label(ax - 6, ay - 32, f"eye map (tectum) · {gx * gy}")
    mem = getattr(e, "mem", None)
    if mem is not None:
        m_ = lv["mem"](mem.get("m"))
        for j in range(gy):
            for i in range(gx):
                dot(d, ax + i * sp, my2 + j * 8, 2.6, m_[j * gx + i], (165, 200, 255))
        label(ax - 6, my2 - 26, f"memory · {gx * gy}")
    # the ears: the two ears' channels, and the direction cells
    ch = lv["ild"](cap.get("ears"))
    for k in range(len(ch)):
        dot(d, ear_x + 13 * (k // 16), ear_y + 12 * (k % 16), 3.6, ch[k], PREYC)
    s_ = lv["dir"](cap.get("dir"))
    for k in range(len(s_)):
        dot(d, ear_x + 50 + 13 * (k // 16), ear_y + 12 * (k % 16), 3.6, s_[k], PREYC)
    label(ear_x - 8, ear_y - 34, "ears · 32 + 32")
    # the size cells, the binocular cells, the strike
    sz, bn, sk = b.get("size") or {}, b.get("binoc"), b.get("strike") or {}
    a_ = lv["size"](sz.get("ans") if st["fresh_size"] else None)
    for k in range(8):
        dot(d, size_x, cell_y + 30 + 17 * k, 5, a_[k])
    label(size_x, cell_y - 16, "size · 8", "ma")
    hot = t - (st["strike_t"] if st["strike_t"] is not None else -9) < 0.45
    if bn is not None:
        a_ = lv["binoc"](bn.get("ans") if st["fresh_binoc"] else None)
        w_ = sk.get("w")
        for k in range(22):
            y = cell_y + 30 + 11.5 * k
            if w_ is not None and w_[k] > 0.12:
                d.line([(bin_x + 6, y), (strike[0] - 14, strike[1])], fill=mix(BG, (120, 126, 138), float(w_[k])), width=1 + int(2 * float(w_[k])))
            dot(d, bin_x, y, 4.5, a_[k])
        label(bin_x, cell_y - 16, "binocular · 22", "ma")
    else:
        d.line([(size_x + 8, cell_y + 90), (strike[0] - 14, strike[1])], fill=FAINT, width=1)
    d.ellipse([strike[0] - 14, strike[1] - 14, strike[0] + 14, strike[1] + 14], fill=FG if hot else DIM)
    label(strike[0], strike[1] + 22, "strike", "ma")
    # the motors: eye, neck, body
    felt = getattr(room, "felt", (0.0, 0.0))
    for name, vec, on in (("ojo", (-float(e.v[0]) / 400.0, float(e.v[1]) / 400.0), float(np.hypot(*e.v)) / 200.0),
                          ("cuello", (-float(h.vn[0]) / 60.0, float(h.vn[1]) / 60.0), float(np.hypot(*h.vn)) / 40.0),
                          ("cuerpo", (-float(felt[0]) / 6.0, float(felt[1]) / 0.03), 1.0 if getattr(room, "bout_on", False) else 0.0)):
        x, y = mot[name]
        d.ellipse([x - 20, y - 20, x + 20, y + 20], outline=mix(DIM, FG, on), width=3)
        vx, vy = float(np.clip(vec[0], -1, 1)), float(np.clip(vec[1], -1, 1))
        d.line([x, y, x + 17 * vx, y - 17 * vy], fill=mix(DIM, FG, on), width=3)
        label(x, y + 24, {"ojo": "eye", "cuello": "neck", "cuerpo": "body"}[name], "ma")  # (2026-12-13, Kris: the films' words in English)
    # the cells below: the reflex, the eye's model, hunger, the state cell, the body's own bouts, touch, the far cells
    by = 424
    d.line([(480, by - 20), (1250, by - 20)], fill=FAINT, width=1)
    u = lv["vor"](np.abs(h.re_n.u))
    for k in range(len(u)):
        dot(d, 506 + 18 * k, by + 38, 6, u[k])
    label(498, by, "vestibulo-ocular reflex · 8")
    um = lv["model"](np.abs(e.reaff.u))
    for k in range(len(um)):
        dot(d, 506 + 18 * k, by + 118, 6, um[k])
    label(498, by + 80, "eye model · 8")
    hunger = float(np.clip(getattr(e, "hunger", 0.0), 0.0, 1.0))
    dot(d, 790, by + 38, 13, hunger, PREYC)
    label(790, by, "hunger · 1", "ma")
    xst = float(np.clip((b.get("state") or {}).get("x", 0.0), 0.0, 1.0))
    dot(d, 900, by + 38, 13, xst)
    label(900, by, "state (raphe) · 1", "ma")
    gen = b.get("gen") or {}
    pair = lv["gen"](np.abs(np.asarray(gen.get("pair", [0, 0, 0, 0]), float)))
    for k in range(4):
        dot(d, 1010 + 20 * k, by + 38, 7, pair[k])
    dot(d, 1040, by + 62, 5, float(np.clip(gen.get("v", 0.0), 0.0, 1.0)))
    label(1040, by, "own advance · 5", "ma")
    tc = lv["touch"](getattr(room, "touch", (0.0, 0.0)))
    for k in range(2):
        dot(d, 1180 + 26 * k, by + 38, 8, tc[k])
    label(1193, by, "touch · 2", "ma")
    fr = getattr(h, "far", None)
    if fr is not None:
        r_ = lv["far"](fr.get("resp"))
        for k in range(len(r_)):
            dot(d, 760 + 18 * k, by + 118, 6, r_[k], (165, 200, 255))
        label(752, by + 80, f"far cells · {len(r_)}")
    d.text((1250, by + 150), str(st["cells"]), font=f_num, fill=FG, anchor="rs")
    label(1250, by + 156, "cells", "ra")
    label(498, by + 172, "each point is a cell; it glows when active")
    return im


def cells(h):
    """The head's cells, counted as the paper counts the stage-1 head (sites, direction cells, ear channels, motor and
    model units: 244) and the hunter's own beside them. Every one of them is drawn."""
    e, b = h.eye, h.trunk
    n = e.n + e.Wd.shape[0] + 2 * e.Wd.shape[1] + len(h.re_n.u) + len(e.reaff.u) + 2 + 2  # the stage-1 head: 244
    n += len(e.mem["m"]) if getattr(e, "mem", None) is not None else 0
    n += len(h.far["resp"]) if getattr(h, "far", None) is not None else 0
    n += 2  # the body's two motor units (turn, advance)
    n += len(b["size"]["r"]) if b.get("size") else 0
    n += len(b["binoc"]["alpha"]) if b.get("binoc") else 0
    n += 1 if b.get("strike") else 0
    n += (1 if b.get("state") else 0) + 1 + (5 if b.get("gen") else 0) + 2  # the state cell, hunger, the own-bout circuit, touch
    return int(n)


def scene(kind, title, seed, j, out):
    hd = copy.deepcopy(F.hunter(kind, seed))
    hd.neck_yaw, hd.prev, hd.eye.sac_count = 0.0, None, 0
    room = G.Room(BASE + 10 * seed + j)
    cap = {}
    sal0, dir0 = hd.eye.salience, hd.eye.dir_cells

    def sal1(change_map, ild):
        o = sal0(change_map, ild)
        cap["sal"], cap["snd"] = np.array(o[0], float), np.array(o[1], float)
        return o

    def dir1(ild):
        s = dir0(ild)
        if s is None:
            cap["dir"], cap["ears"] = None, None
        else:
            sm = getattr(hd.eye, "s_mean", None)
            cap["dir"] = np.abs(np.array(s[:32], float) - (np.array(sm[:32], float) if sm is not None else 0.0))  # as the map takes them: departures from their usual
            lv_ = np.asarray(ild, float)[:16]
            cap["ears"] = np.concatenate([np.maximum(lv_, 0.0), np.maximum(-lv_, 0.0)])  # the two ears' 16 channels: which ear is the louder in each band
        return s

    hd.eye.salience, hd.eye.dir_cells = sal1, dir1
    lv = {"sal": Level(hd.eye.n, 0.6), "snd": Level(hd.eye.n, 0.6), "dir": Level(32, 0.5), "ild": Level(32, 0.5), "size": Level(8, 0.93), "binoc": Level(22, 0.93), "vor": Level(len(hd.re_n.u), 0.7),
          "model": Level(len(hd.eye.reaff.u), 0.7), "gen": Level(4, 0.8), "touch": Level(2, 0.85), "mem": Level(hd.eye.n, 0.0), "far": Level(12, 0.5)}
    st = {"furniture": F.furniture(room), "path": [], "prey_path": [], "strike_t": None, "catch_t": None, "caught": 0, "flights": 0, "fresh_size": False, "fresh_binoc": False, "cells": cells(hd)}
    for i in range(int(SECONDS / DT)):
        t = i * DT
        b = hd.trunk
        c0, f0, s0 = int(room.caught), int(getattr(room, "flights", 0)), int(getattr(room, "strikes", 0))
        a0, n0 = (b.get("size") or {}).get("asked", 0), (b.get("binoc") or {}).get("asked", 0)
        cap["dir"], cap["ears"] = None, None
        hd.step(room, learn=False)
        st["fresh_size"], st["fresh_binoc"] = (b.get("size") or {}).get("asked", 0) > a0, (b.get("binoc") or {}).get("asked", 0) > n0
        st["path"].append((float(room.head[0]), float(room.head[1])))
        live = [k for k in range(room.n) if room.gone[k] <= 0]
        st["prey_path"] = st["prey_path"] + [(float(room.pos[live[0]][0]), float(room.pos[live[0]][1]))] if live else []
        if int(getattr(room, "strikes", 0)) > s0:
            st["strike_t"] = t
        if int(room.caught) > c0:
            st["catch_t"], st["prey_path"] = t, []
        st["caught"], st["flights"] = int(room.caught), int(getattr(room, "flights", 0))
        out.stdin.write(np.asarray(frame_of(room, hd, title, st, t, cap, lv)).tobytes())
    return st["caught"], st["flights"]


if __name__ == "__main__":
    dst, scenes = sys.argv[1], [a.split("|") for a in sys.argv[2:]]
    os.makedirs(os.path.dirname(dst) or ".", exist_ok=True)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", E("FPS", "30"), "-i", "-",
                           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "23", dst], stdin=subprocess.PIPE)
    for kind, title, seed, j in scenes:
        c, f = scene(kind, title, int(seed), int(j), ff)
        print(json.dumps({"kind": kind, "seed": int(seed), "room": int(j), "caught": c, "flights": f}), flush=True)
    ff.stdin.close()
    ff.wait()
    print("written", dst, os.path.getsize(dst) // 1024, "kB")
