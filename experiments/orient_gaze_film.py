"""A film of the person's head in the simulated room, one scene a condition (2026-12-05; docs/EXPERIMENT_ORIENTING.md).

Heads kept at their ages by experiments/orient_gaze.py (KEEP=1: out/heads/, local) are put, without learning, into a
room they never lived in, the same room and the same start for every scene. Each frame shows, left, what the head's
camera gives (dimmed when the camera is dark: the head is not given it) with the eye's window drawn; right, the room
from above (the people, who talks, where the neck points, where the gaze points); below, the scene's name and the
share of the talk time so far with the gaze within 15 degrees of the talker. No sound is put in the film (the voices
are recordings that are not published): who talks is drawn.

    .venv/bin/python experiments/orient_gaze_film.py out/film/orienting.mp4 "born|Recien nacida|both" "adult|Adulta: ojos y oidos|both" ...

A scene is "name of the kept head | title | condition", condition one of: both, dark (ears only), deaf (eyes only),
swap (ears swapped, camera dark), swap_both (ears swapped, camera on).
"""
import os, pickle, subprocess, sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

os.environ.setdefault("MUJOCO_GL", "egl")
os.environ.setdefault("SIM_HEADLIGHT", "0")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from organic.sim_room import SimRoom, HEAD, ROOM  # noqa: E402

E = os.environ.get
DT, SECONDS, ROOM_SEED = 0.05, float(E("SECONDS", 30)), int(E("ROOM_SEED", 9_000))
W, H = 1280, 720
BG, FG, MUTED, FAINT, TALK, GAZE = (11, 12, 14), (242, 244, 249), (169, 176, 189), (38, 41, 46), (217, 89, 38), (57, 135, 229)
FONT = "/usr/share/fonts/liberation/LiberationSans-Regular.ttf"
BOLD = "/usr/share/fonts/liberation/LiberationSans-Bold.ttf"
f_title, f_text, f_small = ImageFont.truetype(BOLD, 34), ImageFont.truetype(FONT, 24), ImageFont.truetype(FONT, 18)


def frame_of(room, h, title, cond, on, talk, t, note):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    # the camera's picture, three times its size
    pic = np.clip(h.prev if h.prev is not None else np.zeros((144, 264)), 0, 1)
    dark = cond in ("dark", "swap")
    g = (pic * (70 if dark else 255)).astype(np.uint8)
    cam = Image.fromarray(g).resize((792, 432), Image.BILINEAR).convert("RGB")
    x0, y0 = 40, 120
    im.paste(cam, (x0, y0))
    d.rectangle([x0, y0, x0 + 792, y0 + 432], outline=FAINT, width=2)
    # the eye's window in the camera's frame (60 by 40 degrees about the eye's place in its orbit)
    f = room.f * 3.0

    def px(a, b):
        return x0 + 396 - f * np.tan(np.radians(a)), y0 + 216 - f * np.tan(np.radians(b)) / max(np.cos(np.radians(a)), 1e-3)

    e = h.eye
    corners = [px(e.yaw + a, e.pitch + b) for a, b in ((30, 20), (-30, 20), (-30, -20), (30, -20), (30, 20))]
    d.line(corners, fill=GAZE, width=3)
    cx, cy = px(e.yaw, e.pitch)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], outline=GAZE, width=3)
    # who talks, marked for the viewer (the head is never given this)
    who = room.talking_now
    if who >= 0:
        v = np.array([room.pos[who][0], room.pos[who][1], 1.5]) - HEAD
        az = (np.degrees(np.arctan2(v[1], v[0])) - h.neck_yaw + 180) % 360 - 180
        el = np.degrees(np.arctan2(v[2], np.hypot(v[0], v[1]))) - h.neck_pitch
        if abs(az) < 55 and abs(el) < 38:
            tx, ty = px(az, el)
            if x0 + 10 < tx < x0 + 782 and y0 + 30 < ty < y0 + 422:
                d.polygon([(tx - 10, ty - 44), (tx + 10, ty - 44), (tx, ty - 26)], fill=TALK)
    d.text((x0, y0 - 34), "lo que da la cámara" + (" (apagada: la cabeza no lo recibe)" if dark else "") + "; en azul, la ventana del ojo; el triángulo marca a quien habla", font=f_small, fill=MUTED)
    # the room from above
    mx, my, s = 880, 150, 60.0
    d.rectangle([mx, my, mx + ROOM[0] * s, my + ROOM[1] * s], outline=MUTED, width=2)
    d.text((mx, my - 34), "la sala desde arriba", font=f_small, fill=MUTED)

    def mp(x, y):
        return mx + x * s, my + (ROOM[1] - y) * s

    hx, hy = mp(HEAD[0], HEAD[1])
    for ang, col, wid, ln in ((h.neck_yaw, MUTED, 3, 1.0), (h.neck_yaw + e.yaw, GAZE, 4, 2.2)):
        a = np.radians(ang)
        d.line([hx, hy, hx + ln * s * np.cos(a), hy - ln * s * np.sin(a)], fill=col, width=wid)
    d.ellipse([hx - 9, hy - 9, hx + 9, hy + 9], fill=FG)
    for i in range(room.n):
        x, y = mp(room.pos[i][0], room.pos[i][1])
        talking = i == room.talking_now
        if talking:
            d.ellipse([x - 20, y - 20, x + 20, y + 20], outline=TALK, width=3)
        d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=TALK if talking else MUTED)
    ly = my + ROOM[1] * s + 18
    d.ellipse([mx, ly + 4, mx + 14, ly + 18], fill=TALK)
    d.text((mx + 22, ly), "quien habla", font=f_small, fill=MUTED)
    d.line([mx + 150, ly + 11, mx + 180, ly + 11], fill=GAZE, width=4)
    d.text((mx + 188, ly), "mirada", font=f_small, fill=MUTED)
    d.line([mx + 270, ly + 11, mx + 300, ly + 11], fill=MUTED, width=3)
    d.text((mx + 308, ly), "cuello", font=f_small, fill=MUTED)
    # the scene
    d.text((40, 28), title, font=f_title, fill=FG)
    share = f"{100 * on / talk:.0f}%" if talk > 40 else "..."
    d.text((40, 580), f"mirada sobre quien habla (a menos de 15 grados): {share} del tiempo en que alguien habla", font=f_text, fill=FG)
    if note:
        d.text((40, 620), note, font=f_small, fill=MUTED)
    d.rectangle([40, 676, 40 + int(1200 * t), 682], fill=MUTED)
    return im


def scene(name, title, cond, out, note=""):
    h = pickle.load(open(f"out/heads/gaze_{name}.pkl", "rb"))
    h.eye.vision, h.eye.hearing = cond in ("both", "deaf", "swap_both"), cond != "deaf"
    h.neck_yaw, h.neck_pitch, h.prev, h.vn = 0.0, 0.0, None, np.zeros(2)
    h.following, h.move = False, None
    room = SimRoom(seed=ROOM_SEED, H=144, W=264)
    room.swap_ears = cond.startswith("swap")
    on = talk = 0
    n = int(SECONDS / DT)
    for i in range(n):
        h.step(room, learn=False)
        who = room.talking_now
        if who >= 0:
            v = np.array(room.pos[who]) - HEAD[:2]
            az = np.degrees(np.arctan2(v[1], v[0])) - (h.neck_yaw + h.eye.yaw)
            talk += 1
            on += abs((az + 180) % 360 - 180) <= 15.0
        out.stdin.write(np.asarray(frame_of(room, h, title, cond, on, talk, (i + 1) / n, note)).tobytes())
    return round(on / max(1, talk), 3), talk


if __name__ == "__main__":
    dst, scenes = sys.argv[1], [a.split("|") for a in sys.argv[2:]]
    os.makedirs(os.path.dirname(dst) or ".", exist_ok=True)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(int(1 / DT)), "-i", "-",
                           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "23", dst], stdin=subprocess.PIPE)
    for sc in scenes:
        name, title, cond = sc[:3]
        r = scene(name, title, cond, ff, sc[3] if len(sc) > 3 else "")
        print(name, cond, "gaze on the talker", r[0], "of", r[1], "talk steps", flush=True)
    ff.stdin.close()
    ff.wait()
    print("written", dst, os.path.getsize(dst) // 1024, "kB")
