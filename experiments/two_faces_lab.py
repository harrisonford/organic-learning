"""Two faces, one voice: which one is speaking? (2026-11-29 14:13; docs/VISION.md 14:13; docs/RESEARCH_TRACKING.md:
sound tells people *which* face and where in it, not where a lone face is; infants match a voice to the face that
moves with it (Dodd 1979; Kuhl and Meltzoff 1982; Lewkowicz 2010, synchrony).)

On the eye's exam (one centred talking face) motion and the middle already find the face, and synchrony with the voice
adds nothing (VISION.md 14:12). The exam where only synchrony can help: two clips of people speaking side by side, the
middle half of each (64 x 128 of the page's 128 x 128 view), with the sound of only one. Both faces move; one moves with
the sound. At five moments a second, over the surrounding second, which half does each way pick?

  motion        the half that changed more (frame to frame): cannot know, so about half
  synchrony     the half whose change goes most with the sound's loudness (the correlation over SPAN frames, each less
                its mean): what a Hebbian link between "this place changed" and "the sound rose" holds
  control       the same synchrony with the other clip's sound: picks the other half as often
Which side each half sits on does not enter these measures (each half's change is read alone); 120 ordered pairs
of the exam's thirty clips, the first of each the voice's.

    python experiments/two_faces_lab.py
"""
import json, os, subprocess, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from organic.live import LiveEar  # noqa: E402

D = os.path.expanduser("~/datasets/commons_video")
SECONDS, SKIP = 20, 15
SPANS = [int(s) for s in os.environ.get("SPANS", "10,20,40").split(",")]  # frames at 20 a second: half a second, one, two
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
exam_pages = json.load(open("out/bench/gaze_exam_clips_n30_s0.json"))
V = {v["page"]: v for v in map(json.loads, open(os.path.join(D, "videos.jsonl")))}
rng = np.random.default_rng(0)


def decode(v):
    path = os.path.join(D, "raw", v["raw"])
    base = ["ffmpeg", "-v", "error", "-nostdin", "-ss", str(SKIP), "-t", str(SECONDS), "-i", path]
    f = subprocess.run(base + ["-vf", "fps=20,crop=min(iw\\,ih):min(iw\\,ih),scale=128:128:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1"], capture_output=True, timeout=400).stdout
    a = subprocess.run(base + ["-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "pipe:1"], capture_output=True, timeout=400).stdout
    frames = np.frombuffer(f, np.uint8).reshape(-1, 128, 128, 3)
    if len(frames) < 20 * SECONDS - 5:
        return None
    rows = np.asarray(LiveEar().hear(np.frombuffer(a, "<i2").astype(np.float32) / 32768))
    loud = np.array([rows[i * 5: i * 5 + 5].sum() for i in range(len(frames))], np.float32)  # 50 ms a frame
    half = frames[:, :, 32:96].astype(np.float32)  # the middle half, where the speaker mostly is
    change = np.concatenate([[0.0], np.abs(np.diff(half, axis=0)).mean(axis=(1, 2, 3))])
    return change, loud


clips = {}
for p in exam_pages:
    try:
        c = decode(V[p])
    except Exception:
        c = None
    if c is not None and c[1].std() > 1e-6:
        clips[p] = c
pages = sorted(clips)
say(f"{len(pages)} clips of the eye's exam decoded")
n = min(len(clips[p][0]) for p in pages)
pairs = [(pages[i], pages[j]) for i in range(len(pages)) for j in range(len(pages)) if i != j]
pairs = [pairs[k] for k in rng.permutation(len(pairs))[:120]]  # the first is the voice's; it sits left or right at random


def corr(x, y):
    x, y = x - x.mean(), y - y.mean()
    return float((x * y).mean() / (x.std() * y.std() + 1e-8))


for span in SPANS:
    res = {"motion": [], "synchrony": [], "control (the other's sound)": []}
    for a, b in pairs:
        ca, la = clips[a][0][:n], clips[a][1][:n]
        cb, lb = clips[b][0][:n], clips[b][1][:n]
        for t in range(span, n - span, 4):
            s = slice(t - span // 2, t + span // 2)
            res["motion"].append(ca[s].mean() > cb[s].mean())
            res["synchrony"].append(corr(ca[s], la[s]) > corr(cb[s], la[s]))
            res["control (the other's sound)"].append(corr(ca[s], lb[s]) > corr(cb[s], lb[s]))
    say(f"over {span / 20:.1f} s ({len(res['motion'])} moments of {len(pairs)} pairs): the speaking half picked by " + "; ".join(f"{k} {np.mean(v):.2f}" for k, v in res.items()))
