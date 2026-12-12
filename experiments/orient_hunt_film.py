"""A film of the hunter (stage 2a): what its camera gives beside the room from above, one scene a hunter, the same
room and the same start for every scene (2026-12-12; docs/RESEARCH_LADDER_PREY.md, sections 132 to 146).

Kept adults (out/heads/hunt_h27_state3_prey3f_s<seed>.pkl, local) are put, without learning, into a room they never
lived in, with the parts of the scene's kind. Left: the camera's picture, the gaze's place marked. Right: the room
from above (the open floor, the furniture, the hunter's body and where it has been, its gaze, the prey; a ring when
the hunter strikes). Below: prey caught and flights so far. No sound is put in the film.

    .venv/bin/python experiments/orient_hunt_film.py out/film/stage2/hunter.mp4 "one|Un ojo|7|0" "two|Dos ojos|7|0" ...
    EVENTS=1 .venv/bin/python experiments/orient_hunt_film.py - "one|x|7|0"      # no film: the times of catches and flights

A scene is "kind | title | seed of the adult | room (0..3)". Kinds: `one` (one eye, the strike's call given: the
hunter before section 127), `two` (two eyes, the call learned: the standard; the strike's synapses are those the
adult's own four-hour life in the fleeing world ended with, out/bench/orient_hunt40.jsonl), `hold` (the same with the
J-turn beyond 15 degrees and the hold: sections 144 and 145, options under test). Env: SECONDS (95), WORLD (flee |
standard), ROOM_BASE (9800: the rooms of section 134's diagnostic), FPS (30: the room's 20 steps a second played at
one and a half times their speed).
"""
import copy, json, os, pickle, subprocess, sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

E = os.environ.get
os.environ.setdefault("MUJOCO_GL", "egl"); os.environ.setdefault("SIM_HEADLIGHT", "0"); os.environ["JOINT"] = "1"; os.environ["HEAD_CENTRED"] = "1"; os.environ["ROOM"] = "hunt"
os.environ["PREY_RULE"] = "strike"; os.environ.setdefault("PREY_N", "1"); os.environ.setdefault("PREY_SPEED", "0.3")
if E("WORLD", "flee") == "flee":
    os.environ["PREY_FLEE"] = "1"
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import experiments.orient_gaze as G  # noqa: E402
from organic.prey_room import PREY  # noqa: E402
from organic.sim_room import ROOM  # noqa: E402
from organic.hunt_room import BOUT  # noqa: E402

DT, SECONDS, BASE = 0.05, float(E("SECONDS", 95)), int(E("ROOM_BASE", 9_800))
W, H = 1280, 720
BG, FG, MUTED, FAINT, PREYC, GAZE = (11, 12, 14), (242, 244, 249), (169, 176, 189), (38, 41, 46), (217, 89, 38), (57, 135, 229)
FONT = "/usr/share/fonts/liberation/LiberationSans-Regular.ttf"
BOLD = "/usr/share/fonts/liberation/LiberationSans-Bold.ttf"
f_title, f_text, f_small = ImageFont.truetype(BOLD, 34), ImageFont.truetype(FONT, 26), ImageFont.truetype(FONT, 18)


def hunter(kind, seed):
    h = pickle.load(open(f"out/heads/hunt_h27_state3_prey3f_s{seed}.pkl", "rb"))
    h.trunk["touch"] = 2.0
    h.trunk["size"] = {"r": 1.0 * np.sqrt(2.0) ** np.arange(8), "R": float(PREY["radius"]), "share": 0.105, "tile": True}
    if kind == "one":
        h.trunk["strike"] = {"aim": 10.0, "zone": 0.55}
        return h
    w = None
    for l in open("out/bench/orient_hunt40.jsonl"):
        r = json.loads(l)
        if r["kind"] == "two_learned" and r["adult"] == f"prey3f_s{seed}" and r["stage"] == "after 240 min":
            w = np.array(r["strike_synapses"], float)
    h.trunk["binoc"] = {"half": 0.09, "alpha": 2.6 * 1.1 ** np.arange(22), "share": 0.105, "floor": 3.0}
    h.trunk["strike"] = {"aim": 10.0, "zone": 0.55, "w": w.copy(), "rate": 0.1, "floor": 0.05, "go": 0.3, "n": np.zeros(22, int), "hit": np.zeros(22), "try": None}
    if kind == "hold":
        h.trunk["face"] = 15.0
        h.trunk["strike"]["hold"] = True
    return h


def furniture(room):
    out = []
    for i in range(room.m.ngeom):
        if int(room.m.geom_type[i]) != 6:  # boxes
            continue
        (x, y, z), (sx, sy, sz) = room.m.geom_pos[i], room.m.geom_size[i]
        if 0.0 < x < ROOM[0] and 0.0 < y < ROOM[1] and sx < 0.8 and sy < 0.8 and z > 0.05:
            out.append((float(x), float(y), float(sx), float(sy)))
    return out


def frame_of(room, h, title, st, t):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    pic = np.clip(h.prev if h.prev is not None else np.zeros((144, 264)), 0, 1)
    cam = Image.fromarray((pic * 255).astype(np.uint8)).resize((792, 432), Image.BILINEAR).convert("RGB")
    x0, y0 = 40, 110
    im.paste(cam, (x0, y0))
    d.rectangle([x0, y0, x0 + 792, y0 + 432], outline=FAINT, width=2)
    f = room.f * 3.0
    e = h.eye
    cx = x0 + 396 - f * np.tan(np.radians(float(e.yaw)))
    cy = y0 + 216 - f * np.tan(np.radians(float(e.pitch))) / max(np.cos(np.radians(float(e.yaw))), 1e-3)
    if x0 + 12 < cx < x0 + 780 and y0 + 12 < cy < y0 + 420:
        d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], outline=GAZE, width=3)
    # the room from above
    s = 62.0
    mx, my = 868, 110 + (432 - ROOM[1] * s) / 2

    def mp(x, y):
        return mx + x * s, my + (ROOM[1] - y) * s

    d.rectangle([mx, my, mx + ROOM[0] * s, my + ROOM[1] * s], outline=MUTED, width=2)
    a, b = mp(BOUT["edge"], ROOM[1] - BOUT["edge"]), mp(ROOM[0] - BOUT["edge"], BOUT["edge"])
    d.rectangle([a[0], a[1], b[0], b[1]], outline=FAINT, width=1)
    for x, y, sx, sy in st["furniture"]:
        p, q = mp(x - sx, y + sy), mp(x + sx, y - sy)
        d.rectangle([p[0], p[1], q[0], q[1]], fill=FAINT)
    if len(st["path"]) > 1:
        d.line([mp(x, y) for x, y in st["path"][-400:]], fill=(70, 75, 84), width=2)
    if len(st["prey_path"]) > 1:
        d.line([mp(x, y) for x, y in st["prey_path"][-24:]], fill=(110, 52, 28), width=2)
    hx, hy = mp(room.head[0], room.head[1])
    for ang, col, wid, ln in ((room.heading, MUTED, 4, 0.45), (room.heading + h.neck_yaw + float(e.yaw), GAZE, 3, 1.6)):
        r = np.radians(ang)
        d.line([hx, hy, hx + ln * s * np.cos(r), hy - ln * s * np.sin(r)], fill=col, width=wid)
    d.ellipse([hx - 9, hy - 9, hx + 9, hy + 9], fill=FG)
    if st["strike_t"] is not None and t - st["strike_t"] < 0.45:
        d.ellipse([hx - 22, hy - 22, hx + 22, hy + 22], outline=FG, width=3)
    if st["catch_t"] is not None and t - st["catch_t"] < 0.8:
        d.ellipse([hx - 30, hy - 30, hx + 30, hy + 30], outline=PREYC, width=4)
    for i in range(room.n):
        if room.gone[i] > 0:
            continue
        x, y = mp(room.pos[i][0], room.pos[i][1])
        d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=PREYC)
    ly = my + ROOM[1] * s + 16
    d.ellipse([mx, ly + 3, mx + 14, ly + 17], fill=PREYC)
    d.text((mx + 22, ly), "presa", font=f_small, fill=MUTED)
    d.line([mx + 100, ly + 10, mx + 130, ly + 10], fill=GAZE, width=3)
    d.text((mx + 138, ly), "mirada", font=f_small, fill=MUTED)
    d.ellipse([mx + 222, ly + 3, mx + 236, ly + 17], fill=FG)
    d.text((mx + 244, ly), "cazador", font=f_small, fill=MUTED)
    d.text((40, 30), title, font=f_title, fill=FG)
    d.text((40, 580), f"atrapadas: {st['caught']}", font=f_text, fill=FG)
    d.text((300, 580), f"huidas: {st['flights']}", font=f_text, fill=FG)
    d.text((1130, 580), f"{int(t) // 60}:{int(t) % 60:02d}", font=f_text, fill=MUTED)
    d.rectangle([40, 676, 40 + int(1200 * t / SECONDS), 682], fill=MUTED)
    return im


def scene(kind, title, seed, j, out):
    h = hunter(kind, seed)
    hd = copy.deepcopy(h)
    hd.neck_yaw, hd.prev, hd.eye.sac_count = 0.0, None, 0
    room = G.Room(BASE + 10 * seed + j)
    st = {"furniture": furniture(room), "path": [], "prey_path": [], "strike_t": None, "catch_t": None, "caught": 0, "flights": 0}
    ev = []
    for i in range(int(SECONDS / DT)):
        t = i * DT
        c0, f0, s0 = int(room.caught), int(getattr(room, "flights", 0)), int(getattr(room, "strikes", 0))
        hd.step(room, learn=False)
        st["path"].append((float(room.head[0]), float(room.head[1])))
        live = [k for k in range(room.n) if room.gone[k] <= 0]
        if live:
            st["prey_path"].append((float(room.pos[live[0]][0]), float(room.pos[live[0]][1])))
        else:
            st["prey_path"] = []
        if int(getattr(room, "strikes", 0)) > s0:
            st["strike_t"] = t
        if int(room.caught) > c0:
            st["catch_t"], st["prey_path"] = t, []
            ev.append(("catch", round(t, 2)))
        if int(getattr(room, "flights", 0)) > f0:
            ev.append(("flight", round(t, 2)))
        st["caught"], st["flights"] = int(room.caught), int(getattr(room, "flights", 0))
        if out is not None:
            out.stdin.write(np.asarray(frame_of(room, hd, title, st, t)).tobytes())
    return st["caught"], st["flights"], ev


if __name__ == "__main__":
    dst, scenes = sys.argv[1], [a.split("|") for a in sys.argv[2:]]
    ff = None
    if not E("EVENTS"):
        os.makedirs(os.path.dirname(dst) or ".", exist_ok=True)
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", E("FPS", "30"), "-i", "-",
                               "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "23", dst], stdin=subprocess.PIPE)
    for kind, title, seed, j in scenes:
        c, f, ev = scene(kind, title, int(seed), int(j), ff)
        print(json.dumps({"kind": kind, "seed": int(seed), "room": int(j), "caught": c, "flights": f, "catches at": [t for k, t in ev if k == "catch"], "flights at": [t for k, t in ev if k == "flight"]}), flush=True)
    if ff is not None:
        ff.stdin.close()
        ff.wait()
        print("written", dst, os.path.getsize(dst) // 1024, "kB")
