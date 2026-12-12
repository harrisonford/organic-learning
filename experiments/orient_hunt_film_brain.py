"""The hunter's film with its cells on a map of a brain (stage 2a; 2026-12-12, Kris: as the fruit fly's films show the
brain and its parts lighting up).

Left: what the camera gives and the room from above (as experiments/orient_hunt_film.py). Right: a brain seen from
above, head up, drawn as the larval zebrafish's is laid out (the hunter's parts were taken from that animal), with
every cell of the head a point where its part lies in the fish, glowing as it is active at that step (read from the
head's own state; the capture and the count of cells are those of experiments/orient_hunt_film_arch.py):
  the eyes; the optic tectum's two lobes (the eye's map: a site's side of the gaze goes to the lobe across the
  midline, the middle of the field to the front of the lobe; the memory cells beside the sites; the far cells at
  the rim); the pretectum (the size cells and the binocular cells); the torus under the tectum (the ears' direction
  cells) and the ears beside the hindbrain (their channels); the cerebellum (the eye's model of its own movement);
  the hindbrain (the reflex that holds the gaze, the state cell at the raphe, the circuit of the body's own bouts,
  the strike's command, touch at its sides); the hunger cell under the forebrain; the motor cells of the eye, the
  neck and the body down the midline to the cord.
The placing is a sketch: this head is not a fish, and where a part has no agreed home in the fish it is put by its
kind. Nothing is staged: a point is as bright as its cell is active.

    .venv/bin/python experiments/orient_hunt_film_brain.py out/film/stage2/x.mp4 "two|Dos ojos, golpe aprendido|7|1" ...
"""
import json, os, subprocess, sys

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import experiments.orient_hunt_film_arch as A  # noqa: E402
from organic.sim_room import ROOM  # noqa: E402
from organic.hunt_room import BOUT  # noqa: E402

F, E = A.F, os.environ.get
W, H = 1280, 720
BG, FG, MUTED, FAINT, PREYC, GAZE = F.BG, F.FG, F.MUTED, F.FAINT, F.PREYC, F.GAZE
SIGHT, SOUND, WHITE, INNER = (150, 195, 255), (255, 130, 60), (240, 244, 250), (190, 150, 255)
OUTL, REST = (52, 57, 66), (40, 44, 52)
f_title, f_text, f_lab, f_num = ImageFont.truetype(F.BOLD, 30), ImageFont.truetype(F.FONT, 22), ImageFont.truetype(F.FONT, 14), ImageFont.truetype(F.BOLD, 46)
CX = 880  # the brain's midline


def lobe(side, u, v, cx_off=82, cy=304, rx=74, ry=90):
    """A place in a tectal lobe: u 0..1 from its front to its back, v 0..1 from the midline outward; side -1 left, +1 right."""
    y = cy + (u - 0.5) * 2 * ry * 0.84
    half = rx * 0.86 * np.sqrt(max(0.0, 1.0 - ((u - 0.5) * 2 * 0.84) ** 2))
    x = CX + side * (cx_off + (v - 0.5) * 2 * half)
    return float(x), float(y)


def layout(e):
    """Where every cell is drawn."""
    gx, gy = e.grid
    P = {"site": [], "mem": []}
    az = np.asarray(e.cell_dx)[0]  # the columns' azimuths from the gaze (left positive)
    order = np.argsort(np.abs(az))  # from the middle of the field outward
    half_cols = {+1: [i for i in order if az[i] < 0], -1: [i for i in order if az[i] >= 0]}  # the right of the field to the left lobe
    pos = {}
    for side, cols in half_cols.items():
        for r, i in enumerate(cols):
            for j in range(gy):
                pos[(i, j)] = lobe(-side, r / max(1, len(cols) - 1), j / max(1, gy - 1))
    for j in range(gy):
        for i in range(gx):
            x, y = pos[(i, j)]
            P["site"].append((x, y)); P["mem"].append((x + 4.5, y + 4.5))
    P["far"] = [lobe(s, 0.55 + 0.09 * k, 1.12) for s in (-1, 1) for k in range(6)]
    P["size"] = [(CX + s * (16 + 13 * k), 168) for s in (-1, 1) for k in range(4)]
    P["binoc"] = [(CX + s * (12 + 9.5 * (k % 6)), 184 + 11 * (k // 6)) for s in (-1, 1) for k in range(11)]
    P["dir"] = [(CX + s * (22 + 11 * (k % 4)), 392 + 10 * (k // 4)) for s in (-1, 1) for k in range(16)]
    P["ear"] = [(CX + s * (196 + 10 * (k % 4)), 446 + 11 * (k // 4)) for s in (1, -1) for k in range(16)]  # the left ear's channels first
    P["model"] = [(CX + (k - 3.5) * 17, 436) for k in range(8)]
    P["vor"] = [(CX + s * (58 + 13 * (k % 2)), 470 + 14 * (k // 2)) for s in (-1, 1) for k in range(4)]
    P["state"] = [(CX, 468)]
    P["gen"] = [(CX - 20, 494), (CX + 20, 494), (CX - 20, 512), (CX + 20, 512)]
    P["genv"] = [(CX, 503)]
    P["strike"] = [(CX, 540)]
    P["touch"] = [(CX - 112, 474), (CX + 112, 474)]
    P["hunger"] = [(CX, 118)]
    P["m_eye"] = [(CX - 6, 304), (CX + 6, 304)]
    P["m_neck"] = [(CX - 8, 584), (CX + 8, 584)]
    P["m_body"] = [(CX - 7, 632), (CX + 7, 632)]
    return P


def outline(d):
    """The brain's parts, faint."""
    el = lambda cx, cy, rx, ry, **k: d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], **k)
    el(CX, 112, 56, 34, outline=OUTL, width=2)  # forebrain
    for s in (-1, 1):
        el(CX + s * 176, 168, 44, 62, outline=OUTL, width=2)  # the eyes
        el(CX + s * 82, 304, 80, 96, outline=OUTL, width=2)  # the tectum's lobes
        el(CX + s * 212, 462, 34, 44, outline=OUTL, width=2)  # the ears
    d.rounded_rectangle([CX - 84, 420, CX + 84, 452], radius=14, outline=OUTL, width=2)  # the cerebellum
    d.polygon([(CX - 86, 456), (CX + 86, 456), (CX + 30, 606), (CX + 12, 690), (CX - 12, 690), (CX - 30, 606)], outline=OUTL)  # hindbrain and cord
    d.rounded_rectangle([CX - 76, 154, CX + 76, 206], radius=16, outline=OUTL, width=1)  # the pretectum


def frame_of(room, h, title, st, t, cap, lv):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    e, b = h.eye, h.trunk
    d.text((30, 22), title, font=f_title, fill=FG)
    # ---- left: the camera, the room from above (as the architecture film)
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
    mp = lambda x, y: (mx + x * s, my + (ROOM[1] - y) * s)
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
    hot = st["strike_t"] is not None and t - st["strike_t"] < 0.45
    if hot:
        d.ellipse([hx - 18, hy - 18, hx + 18, hy + 18], outline=FG, width=3)
    if st["catch_t"] is not None and t - st["catch_t"] < 0.8:
        d.ellipse([hx - 25, hy - 25, hx + 25, hy + 25], outline=PREYC, width=4)
    for i in range(room.n):
        if room.gone[i] <= 0:
            x, y = mp(room.pos[i][0], room.pos[i][1])
            d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=PREYC)
    d.text((30, 610), f"atrapadas: {st['caught']}", font=f_text, fill=FG)
    d.text((210, 610), f"huidas: {st['flights']}", font=f_text, fill=FG)
    d.text((398, 610), f"{int(t) // 60}:{int(t) % 60:02d}", font=f_text, fill=MUTED)
    d.rectangle([30, 676, 30 + int(418 * t / A.SECONDS), 680], fill=MUTED)

    # ---- right: the brain
    if "P" not in st:
        st["P"] = layout(e)
    P = st["P"]
    outline(d)
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    g = ImageDraw.Draw(glow)
    pts = []  # (x, y, radius, activity 0..1, colour)

    def add(name, acts, col, r=3.0):
        for (x, y), a in zip(P[name], acts):
            pts.append((x, y, r, float(np.clip(a, 0.0, 1.0)) ** 0.6, col))

    sal, snd = lv["sal"](cap.get("sal")), lv["snd"](cap.get("snd"))
    for k, (x, y) in enumerate(P["site"]):
        a1, a2 = float(sal[k]) ** 0.6, float(snd[k]) ** 0.6
        pts.append((x, y, 3.2, max(a1, a2), SOUND if a2 > a1 else SIGHT))
    mem = getattr(e, "mem", None)
    add("mem", lv["mem"](mem.get("m")) if mem is not None else np.zeros(e.n), SIGHT, 2.0)
    fr = getattr(h, "far", None)
    add("far", lv["far"](fr.get("resp")) if fr is not None else np.zeros(12), SIGHT, 3.0)
    sz, bn, sk = b.get("size") or {}, b.get("binoc"), b.get("strike") or {}
    add("size", lv["size"](sz.get("ans") if st["fresh_size"] else None), SIGHT, 3.4)
    if bn is not None:
        add("binoc", lv["binoc"](bn.get("ans") if st["fresh_binoc"] else None), SIGHT, 3.0)
    add("dir", lv["dir"](cap.get("dir")), SOUND, 3.0)
    add("ear", lv["ild"](cap.get("ears")), SOUND, 3.0)
    add("model", lv["model"](np.abs(e.reaff.u)), WHITE, 3.4)
    add("vor", lv["vor"](np.abs(h.re_n.u)), WHITE, 3.4)
    add("state", [float(np.clip((b.get("state") or {}).get("x", 0.0), 0.0, 1.0))], INNER, 6.0)
    gen = b.get("gen") or {}
    add("gen", lv["gen"](np.abs(np.asarray(gen.get("pair", [0, 0, 0, 0]), float))), WHITE, 4.0)
    add("genv", [float(np.clip(gen.get("v", 0.0), 0.0, 1.0))], WHITE, 3.0)
    add("strike", [1.0 if hot else 0.0], WHITE, 8.0)
    add("touch", lv["touch"](getattr(room, "touch", (0.0, 0.0))), WHITE, 4.5)
    add("hunger", [float(np.clip(getattr(e, "hunger", 0.0), 0.0, 1.0))], SOUND, 6.0)
    felt = getattr(room, "felt", (0.0, 0.0))
    add("m_eye", [max(0.0, -float(e.v[0])) / 200.0, max(0.0, float(e.v[0])) / 200.0] if abs(float(e.v[1])) < 1e9 else [0, 0], WHITE, 4.0)
    add("m_neck", [max(0.0, -float(h.vn[0])) / 40.0, max(0.0, float(h.vn[0])) / 40.0], WHITE, 4.0)
    add("m_body", [min(1.0, abs(float(felt[0])) / 4.0), min(1.0, float(felt[1]) / 0.02)], WHITE, 4.5)
    # the strike's learned synapses from the binocular cells, as faint threads
    w_ = sk.get("w")
    if bn is not None and w_ is not None and len(w_) == 22:
        for k, (x, y) in enumerate(P["binoc"]):
            if w_[k] > 0.3:
                d.line([(x, y), P["strike"][0]], fill=A.mix(BG, (70, 76, 88), float(w_[k])), width=1)
    # (2026-12-12, Kris: the halo was far too large and the map read as noise) a cell is a small crisp point that
    # brightens; its halo is thin and close (HALO: 0 none, 1 as here; POINT: the points' size)
    halo, ps = float(E("HALO", 1.0)), float(E("POINT", 0.8))
    for x, y, r, a, col in pts:
        r = r * ps
        d.ellipse([x - r, y - r, x + r, y + r], fill=A.mix(REST, col, a))
        if a > 0.15 and halo > 0:
            rr = r * (1.15 + 0.35 * a)
            g.ellipse([x - rr, y - rr, x + rr, y + rr], fill=tuple(int(c * a * 0.45 * halo) for c in col))
    if halo > 0:
        im = ImageChops.add(im, glow.filter(ImageFilter.GaussianBlur(1.6)))
    d = ImageDraw.Draw(im)

    def label(x, y, text, anchor="la"):
        d.text((x, y), text, font=f_lab, fill=MUTED, anchor=anchor)

    label(CX + 232, 150, "ojos", "la")
    label(CX + 176, 286, "tectum", "la"); label(CX + 176, 304, "mapa del ojo y memoria", "la")
    label(CX + 90, 160, "pretectum", "la"); label(CX + 90, 178, "tamaño y binoculares", "la")
    label(CX - 232, 100, "hambre", "ra"); d.line([(CX - 226, 108), (CX - 12, 118)], fill=OUTL, width=1)
    label(CX - 176, 384, "oído: dirección", "ra"); d.line([(CX - 170, 392), (CX - 66, 400)], fill=OUTL, width=1)
    label(CX + 256, 462, "oídos", "la")
    label(CX + 100, 428, "cerebelo: modelo del ojo", "la")
    label(CX + 130, 492, "reflejo, estado,", "la"); label(CX + 130, 510, "avance propio, tacto", "la")
    label(CX + 50, 540, "golpe", "la")
    label(CX + 40, 624, "médula: cuerpo", "la")
    d.text((1262, 76), str(st["cells"]), font=f_num, fill=FG, anchor="ra")
    label(1262, 126, "células", "ra")
    return im


if __name__ == "__main__":
    A.frame_of = frame_of  # the same scenes, capture and count; this picture of them
    dst, scenes = sys.argv[1], [a.split("|") for a in sys.argv[2:]]
    os.makedirs(os.path.dirname(dst) or ".", exist_ok=True)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", E("FPS", "30"), "-i", "-",
                           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "22", dst], stdin=subprocess.PIPE)
    for kind, title, seed, j in scenes:
        c, fl = A.scene(kind, title, int(seed), int(j), ff)
        print(json.dumps({"kind": kind, "seed": int(seed), "room": int(j), "caught": c, "flights": fl}), flush=True)
    ff.stdin.close()
    ff.wait()
    print("written", dst, os.path.getsize(dst) // 1024, "kB")
