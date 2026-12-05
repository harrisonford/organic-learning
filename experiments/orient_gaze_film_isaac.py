"""The film of the person's head, in Isaac Sim's room, seen from outside (2026-12-05; Kris: "ver el experimento en
acción en Isaac Sim"; docs/EXPERIMENT_ORIENTING.md). As experiments/orient_gaze_film.py, with a third panel: the room
from a corner, the head visible as a small box with its two microphones, the people as Isaac Sim draws them.

The heads are those kept by experiments/orient_gaze.py (KEEP=1; they lived in the MuJoCo room: the same room, the
same sound, another renderer). They are run without learning. Nothing is added to what the head sees: its body is
behind its own lens, and the gaze and the talker's mark are drawn on the outside picture afterwards, by projection.
No sound is put in the film (the voices are recordings that are not published).

    ISAAC_OBSERVER=1 ~/isaac-sim/venv/bin/python experiments/orient_gaze_film_isaac.py out/film/isaac.mp4 "s0_adult|Adulta: ojos y oidos|both|nota" ...
"""
import json, os, pickle, subprocess, sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

os.environ["ISAAC_OBSERVER"] = "1"
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import organic.isaac_room as IR  # noqa: E402
from organic.sim_room import HEAD, ROOM  # noqa: E402

E = os.environ.get
DT, SECONDS, ROOM_SEED = 0.05, float(E("SECONDS", 30)), int(E("ROOM_SEED", 9_000))
W, H = 1280, 720
BG, FG, MUTED, FAINT, TALK, GAZE = (11, 12, 14), (242, 244, 249), (169, 176, 189), (38, 41, 46), (217, 89, 38), (57, 135, 229)
FONT, BOLD = "/usr/share/fonts/liberation/LiberationSans-Regular.ttf", "/usr/share/fonts/liberation/LiberationSans-Bold.ttf"
f_title, f_text, f_small = ImageFont.truetype(BOLD, 32), ImageFont.truetype(FONT, 22), ImageFont.truetype(FONT, 16)
CLEAN = E("FILM_CLEAN") == "1"  # (2026-12-05 12:00) the outside view fills the frame; a title, one number, a small inset
if CLEAN:
    IR.OBSERVER["size"] = (W, H)
OB = IR.OBSERVER
OW, OH = OB["size"]
f_big, f_head = ImageFont.truetype(BOLD, 84), ImageFont.truetype(BOLD, 40)


def _axes(yaw, pitch):
    y, p = np.radians(yaw), np.radians(pitch)
    fwd = np.array([np.cos(p) * np.cos(y), np.cos(p) * np.sin(y), np.sin(p)])
    left = np.array([-np.sin(y), np.cos(y), 0.0])
    return fwd, left, np.cross(fwd, left)


O_FWD, O_LEFT, O_UP = _axes(OB["yaw"], OB["pitch"])
O_F = (OH / 2) / np.tan(np.radians(OB["fov_v"] / 2))


def project(pt):
    """A point of the room in the outside camera's picture (pixels), or None behind it."""
    v = np.asarray(pt, float) - np.asarray(OB["at"], float)
    z = float(v @ O_FWD)
    if z < 0.1:
        return None
    return OW / 2 - O_F * float(v @ O_LEFT) / z, OH / 2 - O_F * float(v @ O_UP) / z


RAW = E("FILM_RAW") == "1"  # (2026-12-05 13:05; Kris: no text burnt into the film) the outside view alone, and beside
# it what a later edit needs to draw anything over it: experiments/orient_film_compose.py


def frame_raw(room, h, cond, on, talk, meta):
    e = h.eye
    out = IR._SC["outside_frame"]
    im = Image.fromarray(out if out is not None else np.zeros((OH, OW, 3), np.uint8)).convert("RGB")
    g_fwd, _, _ = _axes(h.neck_yaw + e.yaw, h.neck_pitch + e.pitch)
    who = room.talking_now
    pic = np.clip(h.prev if h.prev is not None else np.zeros((144, 264)), 0, 1)
    meta.append({"gaze": (project(np.asarray(HEAD, float) + 0.15 * g_fwd), project(np.asarray(HEAD, float) + 2.4 * g_fwd)),
                 "talker": project([room.pos[who][0], room.pos[who][1], 1.9]) if who >= 0 else None,
                 "people": [project([q[0], q[1], 1.9]) for q in room.pos], "on": int(on), "talk": int(talk),
                 "cam": (pic * 255).astype(np.uint8), "eye": (float(e.yaw), float(e.pitch)), "neck": (float(h.neck_yaw), float(h.neck_pitch)), "f": float(room.f), "cond": cond})
    return im


def frame_clean(room, h, title, cond, on, talk, t, note):
    """Kris, 2026-12-05: little text. The room from outside over the whole frame, the gaze and the talker's mark drawn
    on it; a short title, the share as one large number, and the head's own camera as a small inset."""
    e = h.eye
    out = IR._SC["outside_frame"]
    im = Image.fromarray(out if out is not None else np.zeros((OH, OW, 3), np.uint8)).convert("RGB")
    d = ImageDraw.Draw(im, "RGBA")
    g_fwd, _, _ = _axes(h.neck_yaw + e.yaw, h.neck_pitch + e.pitch)
    a, b = project(np.asarray(HEAD, float) + 0.15 * g_fwd), project(np.asarray(HEAD, float) + 2.4 * g_fwd)
    if a and b:
        d.line([a, b], fill=GAZE + (255,), width=6)
    who = room.talking_now
    if who >= 0:
        p = project([room.pos[who][0], room.pos[who][1], 1.9])
        if p:
            d.polygon([(p[0] - 18, p[1] - 32), (p[0] + 18, p[1] - 32), (p[0], p[1])], fill=TALK + (255,))
    d.rectangle([0, 0, W, 96], fill=(11, 12, 14, 170))
    d.text((36, 24), title, font=f_head, fill=FG)
    if note:
        d.text((W - 36 - d.textlength(note, font=f_small), 40), note, font=f_small, fill=MUTED)
    d.rectangle([0, H - 150, 430, H], fill=(11, 12, 14, 170))
    d.text((36, H - 140), f"{100 * on / talk:.0f}%" if talk > 40 else "", font=f_big, fill=FG)
    d.text((40, H - 44), "del tiempo mira a quien habla", font=f_text, fill=MUTED)
    # the head's own camera, small
    pic = np.clip(h.prev if h.prev is not None else np.zeros((144, 264)), 0, 1)
    dark = cond in ("dark", "swap")
    sc = 1.25
    cw, ch = int(264 * sc), int(144 * sc)
    cx0, cy0 = W - cw - 28, H - ch - 28
    im.paste(Image.fromarray((pic * (60 if dark else 255)).astype(np.uint8)).resize((cw, ch), Image.BILINEAR).convert("RGB"), (cx0, cy0))
    f = room.f * sc

    def px(aa, bb):
        return cx0 + 132 * sc - f * np.tan(np.radians(aa)), cy0 + 72 * sc - f * np.tan(np.radians(bb)) / max(np.cos(np.radians(aa)), 1e-3)

    d.line([px(e.yaw + u, e.pitch + v) for u, v in ((30, 20), (-30, 20), (-30, -20), (30, -20), (30, 20))], fill=GAZE + (255,), width=2)
    d.rectangle([cx0, cy0, cx0 + cw, cy0 + ch], outline=(242, 244, 249, 160), width=2)
    d.text((cx0, cy0 - 24), "su cámara" + (" (apagada)" if dark else ""), font=f_small, fill=FG)
    return im


def frame_of(room, h, title, cond, on, talk, t, note):
    if CLEAN:
        return frame_clean(room, h, title, cond, on, talk, t, note)
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    e = h.eye
    # 1. the room from outside
    out = IR._SC["outside_frame"]
    ox, oy = 24, 104
    view = Image.fromarray(out if out is not None else np.zeros((OH, OW, 3), np.uint8))
    dv = ImageDraw.Draw(view)
    g_fwd, _, _ = _axes(h.neck_yaw + e.yaw, h.neck_pitch + e.pitch)
    a, b = project(np.asarray(HEAD, float) + 0.12 * g_fwd), project(np.asarray(HEAD, float) + 2.2 * g_fwd)
    if a and b:
        dv.line([a, b], fill=GAZE, width=4)
    who = room.talking_now
    if who >= 0:
        p = project([room.pos[who][0], room.pos[who][1], 1.85])
        if p:
            dv.polygon([(p[0] - 12, p[1] - 22), (p[0] + 12, p[1] - 22), (p[0], p[1])], fill=TALK)
    im.paste(view, (ox, oy))
    d.rectangle([ox, oy, ox + OW, oy + OH], outline=FAINT, width=2)
    d.text((ox, oy - 26), "Isaac Sim, desde una esquina: la cabeza (dibujada al doble), su mirada (azul), quien habla (triángulo)", font=f_small, fill=MUTED)
    # 2. what the head's camera gives
    pic = np.clip(h.prev if h.prev is not None else np.zeros((144, 264)), 0, 1)
    dark = cond in ("dark", "swap")
    cx0, cy0, sc = 850, 104, 1.55
    cam = Image.fromarray((pic * (70 if dark else 255)).astype(np.uint8)).resize((int(264 * sc), int(144 * sc)), Image.BILINEAR).convert("RGB")
    im.paste(cam, (cx0, cy0))
    f = room.f * sc

    def px(aa, bb):
        return cx0 + 132 * sc - f * np.tan(np.radians(aa)), cy0 + 72 * sc - f * np.tan(np.radians(bb)) / max(np.cos(np.radians(aa)), 1e-3)

    d.line([px(e.yaw + u, e.pitch + v) for u, v in ((30, 20), (-30, 20), (-30, -20), (30, -20), (30, 20))], fill=GAZE, width=2)
    d.rectangle([cx0, cy0, cx0 + int(264 * sc), cy0 + int(144 * sc)], outline=FAINT, width=2)
    d.text((cx0, cy0 - 26), "su cámara" + (" (apagada: no la recibe)" if dark else "") + " y la ventana del ojo", font=f_small, fill=MUTED)
    # 3. the room from above
    mx, my, s = 890, 372, 54.0
    d.rectangle([mx, my, mx + ROOM[0] * s, my + ROOM[1] * s], outline=MUTED, width=2)
    d.text((cx0, my - 26), "la sala desde arriba", font=f_small, fill=MUTED)

    def mp(x, y):
        return mx + x * s, my + (ROOM[1] - y) * s

    hx, hy = mp(HEAD[0], HEAD[1])
    for ang, col, wid, ln in ((h.neck_yaw, MUTED, 3, 0.9), (h.neck_yaw + e.yaw, GAZE, 4, 2.0)):
        r = np.radians(ang)
        d.line([hx, hy, hx + ln * s * np.cos(r), hy - ln * s * np.sin(r)], fill=col, width=wid)
    d.ellipse([hx - 8, hy - 8, hx + 8, hy + 8], fill=FG)
    for i in range(room.n):
        x, y = mp(room.pos[i][0], room.pos[i][1])
        if i == who:
            d.ellipse([x - 17, y - 17, x + 17, y + 17], outline=TALK, width=3)
        d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=TALK if i == who else MUTED)
    # the scene
    d.text((24, 22), title, font=f_title, fill=FG)
    share = f"{100 * on / talk:.0f}%" if talk > 40 else "..."
    d.text((24, 578), f"mirada sobre quien habla (a menos de 15 grados): {share} del tiempo en que alguien habla", font=f_text, fill=FG)
    if note:
        import textwrap
        for k, line in enumerate(textwrap.wrap(note, 108)[:2]):
            d.text((24, 612 + 22 * k), line, font=f_small, fill=MUTED)
    d.rectangle([24, 676, 24 + int(1232 * t), 682], fill=MUTED)
    return im


def make_agent(name, cond):
    if name == "ctrl_gcc":  # a typical controller with the head's body (experiments/orient_gaze_film_agents.py)
        from experiments.orient_gaze_film_agents import GccAgent
        return GccAgent()
    h = pickle.load(open(f"out/heads/gaze_{name}.pkl", "rb"))
    h.eye.vision, h.eye.hearing = cond in ("both", "deaf", "swap_both"), cond != "deaf"
    h.neck_pitch, h.prev, h.vn = 0.0, None, np.zeros(2)
    h.following, h.move = False, None
    return h


def run(sc, out=None):
    """One scene: the agent in room `room` from direction `start`; filmed from `t0` for `dur` seconds (the share on the
    talker counted from t0). Without `out`: nothing is filmed and every step's (talking, on the talker) is returned."""
    h = make_agent(sc["agent"], sc["cond"])
    h.neck_yaw = float(sc.get("start", 0.0))
    room = IR.IsaacRoom(seed=int(sc.get("room", ROOM_SEED)), H=144, W=264)
    room.swap_ears = sc["cond"].startswith("swap")
    t0, dur = float(sc.get("t0", 0.0)), float(sc.get("dur", SECONDS))
    n0, n = int(t0 / DT), int((t0 + dur) / DT)
    on = talk = 0
    F, act, meta = [], [], []
    for i in range(n):
        o = h.step(room, learn=False)
        if sc.get("dump") and i >= n0 and isinstance(o, dict):
            # what its units were doing, for the film's picture of the architecture
            e = h.eye
            s_ = o.get("sc")
            s_ = np.zeros(e.A.shape[0], np.float32) if s_ is None else np.asarray(s_, np.float32)
            snd = np.maximum(s_ @ (e.A / (np.linalg.norm(e.A, axis=0, keepdims=True) + 1e-6)), 0) if e.A.shape[1] == e.n else np.zeros(e.n, np.float32)
            wv = np.array(room.pos[room.talking_now]) - HEAD[:2] if room.talking_now >= 0 else None
            act.append({"dir": s_, "map": snd.astype(np.float32), "eye": (float(e.yaw), float(e.pitch)), "neck": (float(h.neck_yaw), float(h.neck_pitch)),
                        "talker_az": None if wv is None else float((np.degrees(np.arctan2(wv[1], wv[0])) - h.neck_yaw + 180) % 360 - 180), "vn": float(h.vn[0])})
        who = room.talking_now
        hit = 0
        if who >= 0:
            v = np.array(room.pos[who]) - HEAD[:2]
            az = np.degrees(np.arctan2(v[1], v[0])) - (h.neck_yaw + h.eye.yaw)
            hit = int(abs((az + 180) % 360 - 180) <= 15.0)
        F.append((int(who >= 0), hit))
        if i >= n0:
            talk += who >= 0
            on += hit
            if out is not None and RAW:
                out.stdin.write(np.asarray(frame_raw(room, h, sc["cond"], on, talk, meta)).tobytes())
            elif out is not None:
                out.stdin.write(np.asarray(frame_of(room, h, sc["title"], sc["cond"], on, talk, (i - n0 + 1) / (n - n0), sc.get("note", ""))).tobytes())
    if sc.get("dump") and act:
        pickle.dump(act, open(sc["dump"], "wb"))
    if meta and sc.get("meta"):
        pickle.dump(meta, open(sc["meta"], "wb"))
    return round(on / max(1, talk), 3), int(talk), np.array(F)


if __name__ == "__main__":
    # scenes: a JSON list of {"agent", "title", "cond", "note", "room", "start", "t0", "dur"}; a scene may instead of a
    # fixed place carry "pick": {"rooms": [...], "starts": [...], "run": seconds}: the stretch of `dur` seconds with
    # the highest share on the talker is then looked for here, in Isaac Sim's own room (needed with the camera on,
    # where the head's course depends on the picture), and that stretch is run again and filmed.
    dst, scenes = sys.argv[1], json.load(open(sys.argv[2]))
    os.makedirs(os.path.dirname(dst) or ".", exist_ok=True)
    IR.start()
    def encoder(path):
        return subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(int(1 / DT)), "-i", "-",
                                 "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", E("FILM_CRF", "26"), "-preset", "slow", path], stdin=subprocess.PIPE)
    each = "{" in dst  # "out/film/assets/clip_{i}.mp4": a file a scene (the raw material of an edited film)
    ff = None if each else encoder(dst)
    for k, sc in enumerate(scenes):
        if each:
            ff = encoder(dst.format(i=k + 1))
        if "pick" in sc:
            from experiments.orient_gaze_film_pick import best_window
            import experiments.orient_gaze_film_pick as PK
            PK.WINDOW = float(sc.get("dur", SECONDS))
            best = None
            for r in sc["pick"]["rooms"]:
                for st in sc["pick"]["starts"]:
                    _, _, F = run({**sc, "room": r, "start": st, "t0": 0.0, "dur": float(sc["pick"].get("run", 120))})
                    b = best_window(F)
                    print("FILM pick", sc["agent"], sc["cond"], "room", r, "start", st, b, flush=True)
                    if best is None or b["share"] > best[0]["share"]:
                        best = (b, r, st)
            sc = {**sc, "room": best[1], "start": best[2], "t0": best[0]["t0"]}
            sc["note"] = sc.get("note", "").replace("{picked}", f"{best[0]['share']:.2f}".replace(".", ","))
        r = run(sc, ff)
        print("FILM", sc["agent"], sc["cond"], "room", sc.get("room"), "start", sc.get("start"), "t0", sc.get("t0"), "gaze on the talker", r[0], "of", r[1], "talk steps", "| gpu hottest", IR._SC["hot"], flush=True)
        if each:
            ff.stdin.close()
            ff.wait()
    if not each:
        ff.stdin.close()
        ff.wait()
    print("FILM written", dst, flush=True)
