"""The one film (2026-12-05; Kris): the clips and animated charts of out/film/assets/ cut together, with a title and an
end card. Order: the head with all its senses; its connections growing; its units at work in the dark; its size among
the animals'; its life's curve beside a classical controller; its ears swapped; the adaptation; 120 minutes later.

    .venv/bin/python experiments/orient_film_assemble.py out/film/organic_orienting.mp4
"""
import os, subprocess, sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

A = "out/film/assets"
W, H, FPS = 1280, 720, 30
BG, FG, MUTED = (11, 12, 14), (242, 244, 249), (169, 176, 189)
BOLD, FONT = "/usr/share/fonts/liberation/LiberationSans-Bold.ttf", "/usr/share/fonts/liberation/LiberationSans-Regular.ttf"


def card(path, big, small, seconds=3.0):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    fb, fs = ImageFont.truetype(BOLD, 60), ImageFont.truetype(FONT, 28)
    d.text(((W - d.textlength(big, font=fb)) / 2, 280), big, font=fb, fill=FG)
    d.text(((W - d.textlength(small, font=fs)) / 2, 380), small, font=fs, fill=MUTED)
    im.save(path + ".png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-t", str(seconds), "-i", path + ".png", "-r", str(FPS), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", path], check=True)


def run(args):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + args, check=True)


if __name__ == "__main__":
    dst = sys.argv[1]
    card(f"{A}/tarjeta_inicio.mp4", "Aprende sola a mirar a quien habla", "244 unidades · sin etiquetas · sin recompensa")
    card(f"{A}/tarjeta_fin.mp4", "Emerge. Se adapta.", "lo que sigue: el cuello real")
    # its units at work beside the clip of the same seconds (camera dark)
    run(["-i", f"{A}/actividad.mp4", "-i", f"{A}/clip_2.mp4", "-filter_complex", "[1:v]scale=540:-2[c];[0:v][c]overlay=30:150", "-r", "20", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", f"{A}/actividad_con_toma.mp4"])
    parts = [(f"{A}/tarjeta_inicio.mp4", None), (f"{A}/clip_1.mp4", 14), (f"{A}/conexiones.mp4", None), (f"{A}/actividad_con_toma.mp4", 16), (f"{A}/grafico_tamano.mp4", None),
             (f"{A}/grafico_aprendizaje.mp4", None), (f"{A}/clip_3.mp4", 8), (f"{A}/grafico_adaptacion.mp4", None), (f"{A}/clip_4.mp4", 14), (f"{A}/tarjeta_fin.mp4", None)]
    args, filt = [], []
    for i, (p, t) in enumerate(parts):
        args += (["-t", str(t)] if t else []) + ["-i", p]
        d = t or float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip())
        filt.append(f"[{i}:v]fps={FPS},scale={W}:{H},format=yuv420p,fade=t=in:st=0:d=0.3,fade=t=out:st={d - 0.3:.2f}:d=0.3[v{i}]")
    filt.append("".join(f"[v{i}]" for i in range(len(parts))) + f"concat=n={len(parts)}:v=1:a=0[v]")
    run(args + ["-filter_complex", ";".join(filt), "-map", "[v]", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", os.environ.get("CRF", "20"), "-preset", "slow", dst])
    print("written", dst, os.path.getsize(dst) // 1024, "kB")
