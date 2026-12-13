"""The one film, cut from the pieces in out/film/assets/ (2026-12-05; after Kris's review: the title over the first
seconds of the first clip, cross-dissolves, no closing card, a fade out).

    .venv/bin/python experiments/orient_film_assemble.py out/film/organic_orienting.mp4
"""
import os, subprocess, sys

A, W, H, FPS, X = os.environ.get("FILM_ASSETS", "out/film/assets"), 1280, 720, 30, 0.5  # X: seconds of each cross-dissolve
PARTS = [("clip_1.mp4", 15), ("conexiones.mp4", None), ("actividad_2.mp4", 16), ("grafico_tamano.mp4", None), ("grafico_aprendizaje.mp4", None),
         ("clip_3.mp4", 8), ("grafico_adaptacion.mp4", None), ("clip_4.mp4", 14)]


def length(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip())


if __name__ == "__main__":
    dst = sys.argv[1]
    args, filt, durs = [], [], []
    for i, (name, t) in enumerate(PARTS):
        p = f"{A}/{name}"
        d = min(t, length(p)) if t else length(p)
        durs.append(d)
        args += ["-t", f"{d:.3f}", "-i", p]
        filt.append(f"[{i}:v]fps={FPS},scale={W}:{H},format=yuv420p,settb=AVTB,setpts=PTS-STARTPTS[v{i}]")
    cur, total = "v0", durs[0]
    for i in range(1, len(PARTS)):
        filt.append(f"[{cur}][v{i}]xfade=transition=fade:duration={X}:offset={total - X:.3f}[x{i}]")
        cur, total = f"x{i}", total + durs[i] - X
    filt.append(f"[{cur}]fade=t=in:st=0:d=0.5,fade=t=out:st={total - 1.0:.3f}:d=1.0[v]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + args + ["-filter_complex", ";".join(filt), "-map", "[v]", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-crf", os.environ.get("CRF", "19"), "-preset", "slow", "-movflags", "+faststart", dst], check=True)
    print("written", dst, os.path.getsize(dst) // 1024, "kB,", round(total, 1), "s")
