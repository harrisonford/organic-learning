"""The film's clips, drawn over the raw takes (2026-12-05; Kris's review). The takes are filmed in Isaac Sim with
nothing on them (experiments/orient_gaze_film_isaac.py, FILM_RAW=1: out/film/raw/toma_N.mp4 and, beside each, what
the head and the room were doing at every frame); here the gaze, the talker's mark, a plain name and the one number
("focus time": of the time someone talks, the share with the gaze within 15 degrees of the talker) are laid over
them, so the look can change without filming again.

    .venv/bin/python experiments/orient_film_compose.py            # every clip
    .venv/bin/python experiments/orient_film_compose.py 2 4        # some
"""
import os, pickle, subprocess, sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from experiments.orient_film_style import W, H, BG, FG, MUTED, BLUE, ORANGE, font, layer, down, scrim, rounded, ease  # noqa: E402

RAW, OUT, FPS = "out/film/raw", os.environ.get("FILM_ASSETS", "out/film/assets"), 20  # FILM_ASSETS: another folder for the pieces (2026-12-13: the English words went to out/film/assets_en)
TITLE = ["An emergent ability to track", "by voice and sound"] if os.environ.get("FILM_TITLE") == "1" else []  # (2026-12-13, Kris: no title inside the film, the file's name is the title; FILM_TITLE=1 draws it)
CLIPS = {1: {"name": "Eyes and ears", "inset": True, "title": True}, 2: {"name": "Ears only"}, 3: {"name": "Ears swapped"},
         4: {"name": "Ears swapped · 120 min later"}, 5: {"name": "Classical controller · ears swapped"}, 6: {"name": "Classical controller · ears only"}}
f_name, f_label, f_num, f_title = font(30, "SemiBold"), font(21, "Medium"), font(84, "SemiBold"), font(58, "SemiBold")
SCRIM = scrim()


def frames(path):
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield Image.frombuffer("RGB", (W, H), b, "raw", "RGB", 0, 1)
    p.wait()


def encoder(path):
    return subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", "-preset", "slow", path], stdin=subprocess.PIPE)


def marks(m, hit, pulse):
    """The gaze and the talker's mark, on a transparent sheet."""
    im, d = layer()
    a, b = m["gaze"]
    if a and b:
        col = (255, 255, 255) if hit else BLUE
        n = 14
        for k in range(n):  # a ray that thins out
            u0, u1 = k / n, (k + 1) / n
            p0 = (2 * (a[0] + (b[0] - a[0]) * u0), 2 * (a[1] + (b[1] - a[1]) * u0))
            p1 = (2 * (a[0] + (b[0] - a[0]) * u1), 2 * (a[1] + (b[1] - a[1]) * u1))
            d.line([p0, p1], fill=col + (int(255 * (1 - 0.75 * u0)),), width=int(2 * (7 - 4 * u0)))
        d.ellipse([2 * a[0] - 9, 2 * a[1] - 9, 2 * a[0] + 9, 2 * a[1] + 9], fill=col + (255,))
    if m.get("heads") and m.get("who", -1) >= 0:  # over the talker's head, its size by how near the person stands
        top, mid = m["heads"][m["who"]]
        if top and mid:
            u = max(6.0, mid[1] - top[1])  # 16 cm of the person, in pixels
            x, y, r0 = 2 * top[0], 2 * (top[1] - 1.5 * u), 2 * float(np.clip(0.55 * u, 7, 16))
            r = r0 * (1.6 + 0.9 * pulse)
            d.ellipse([x - r, y - r, x + r, y + r], outline=ORANGE + (int(210 * (1 - pulse)),), width=4)
            d.ellipse([x - r0, y - r0, x + r0, y + r0], fill=ORANGE + (255,))
    return down(im, glow=0.9, radius=9)


def inset(m):
    """The head's own camera, small, with the eye's window."""
    sc = 1.2
    cw, ch = int(264 * sc), int(144 * sc)
    pic = Image.fromarray(m["cam"]).resize((cw, ch), Image.BILINEAR).convert("RGB")
    d = ImageDraw.Draw(pic)
    f, (ey, ep) = m["f"] * sc, m["eye"]

    def px(aa, bb):
        return 132 * sc - f * np.tan(np.radians(aa)), 72 * sc - f * np.tan(np.radians(bb)) / max(np.cos(np.radians(aa)), 1e-3)

    d.line([px(ey + u, ep + v) for u, v in ((30, 20), (-30, 20), (-30, -20), (30, -20), (30, 20))], fill=BLUE, width=2)
    return rounded(pic, 12), (W - cw - 44, H - ch - 44)


def compose(i):
    c = CLIPS[i]
    meta = pickle.load(open(f"{RAW}/toma_{i}.pkl", "rb"))
    ff = encoder(f"{OUT}/clip_{i}.mp4")
    prev_on = 0
    for k, (fr, m) in enumerate(zip(frames(f"{RAW}/toma_{i}.mp4"), meta)):
        t = k / FPS
        hit, prev_on = m["on"] > prev_on, m["on"]
        im = fr.convert("RGBA")
        im = Image.alpha_composite(im, marks(m, hit, (t * 1.4) % 1.0))
        im = Image.alpha_composite(im, SCRIM)
        ui = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ui)
        d.text((48, 40), c["name"], font=f_name, fill=FG)
        d.text((50, H - 168), "focus time", font=f_label, fill=MUTED)
        if m["talk"] > 40:
            d.text((46, H - 142), f"{100 * m['on'] / m['talk']:.0f}%", font=f_num, fill=FG)
        if c.get("inset"):
            pic, at = inset(m)
            ui.alpha_composite(pic, at)
        if c.get("title") and TITLE:  # the film's title over the first seconds, then the clip's own marks come in
            u = ease((t - 3.2) / 0.7)
            ui.putalpha(ui.getchannel("A").point(lambda v: int(v * u)))
            if u < 1:
                veil = Image.new("RGBA", (W, H), BG + (int(165 * (1 - u)),))
                dv = ImageDraw.Draw(veil)
                a_in = ease(t / 0.6) * (1 - u)
                for j, line in enumerate(TITLE):
                    dv.text(((W - dv.textlength(line, font=f_title)) / 2, 268 + 76 * j), line, font=f_title, fill=FG + (int(255 * a_in),))
                im = Image.alpha_composite(im, veil)
        im = Image.alpha_composite(im, ui)
        ff.stdin.write(im.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()
    print("composed clip", i, "frames", k + 1, "focus time", round(meta[-1]["on"] / max(1, meta[-1]["talk"]), 3), flush=True)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i in ([int(x) for x in sys.argv[1:]] or [j for j in CLIPS if os.path.exists(f"{RAW}/toma_{j}.pkl")]):
        compose(i)
