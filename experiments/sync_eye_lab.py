"""Does what moves in step with the sound show the eye where the speaker is? (2026-11-28 23:56; docs/VISION.md 23:56;
docs/RESEARCH_PAGE_GAP.md D2, D3; rule 12: "the fixations are not following my face as humans would".)

No face detector and no template: the brain has an ear, and a talking face is the thing in view that changes when
the sound does. From videos of people speaking (Wikimedia Commons, held in ~/datasets/commons_video/raw; SECONDS
seconds from each, 25 frames a second, the middle square at 64 x 64, with its sound through the cochlea): how much
each of 8 x 8 patches changes from frame to frame, and how loud the sound is at that frame, each less its own running
mean over a second; then, for each patch, how far its change goes with the sound over the clip (a correlation: what
a Hebbian link between "this place changed" and "sound rose" would hold).

Observations, with a control that needs no labels: the same with the sound moved SHIFT seconds away from its
picture. Is the best patch's agreement with the true sound above its agreement with the moved sound; and where in
the picture does the best patch lie (speakers' heads are, for most such videos, in the upper middle)? A montage of
the clips with their maps is written for the eye: out/bench/sync_eye_lab.png.

    N=40 python experiments/sync_eye_lab.py
"""
import json, os, re, subprocess, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from organic.live import LiveEar  # noqa: E402

D = os.path.expanduser("~/datasets/commons_video")
N, SECONDS, SKIP, SHIFT, SEED, FPS = int(os.environ.get("N", 40)), int(os.environ.get("SECONDS", 30)), int(os.environ.get("SKIP", 10)), float(os.environ.get("SHIFT", 7)), int(os.environ.get("SEED", 0)), 25
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
pat = re.compile(r"interview|speech|speaks|speaking|talks|address|lecture|statement|message|explains|greeting", re.I)
A = {a["page"]: a for a in map(json.loads, open(os.path.join(D, "audio.jsonl")))}
videos = [v for v in map(json.loads, open(os.path.join(D, "videos.jsonl"))) if pat.search(v["title"]) and A.get(v["page"], {}).get("sound")
          and v["duration"] > SKIP + SECONDS and os.path.exists(os.path.join(D, "raw", v.get("raw", "")))]
rng = np.random.default_rng(SEED)
videos = [videos[i] for i in rng.permutation(len(videos))[:N]]


def clip(v):
    path = os.path.join(D, "raw", v["raw"])
    base = ["ffmpeg", "-v", "error", "-nostdin", "-ss", str(SKIP), "-t", str(SECONDS), "-i", path]
    f = subprocess.run(base + ["-vf", f"fps={FPS},crop=min(iw\\,ih):min(iw\\,ih),scale=64:64:flags=area", "-f", "rawvideo", "-pix_fmt", "gray", "pipe:1"], capture_output=True, timeout=120).stdout
    a = subprocess.run(base + ["-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "pipe:1"], capture_output=True, timeout=120).stdout
    frames = np.frombuffer(f, np.uint8).reshape(-1, 64, 64).astype(np.float32) / 255
    rows = np.asarray(LiveEar().hear(np.frombuffer(a, "<i2").astype(np.float32) / 32768))
    return frames, rows


def less_mean(x, k=FPS):
    """Less its own running mean over a second."""
    pad = np.pad(x, [(k // 2, k // 2)] + [(0, 0)] * (x.ndim - 1), mode="edge")
    c = np.cumsum(pad, axis=0)
    return x - (c[k - 1:] - np.concatenate([np.zeros_like(c[:1]), c[:-k]]))[: len(x)] / k


def maps(frames, rows):
    n = min(len(frames) - 1, len(rows) * FPS // 100 - 1)
    change = np.abs(np.diff(frames[: n + 1], axis=0)).reshape(n, 8, 8, 8, 8).mean(axis=(2, 4)).reshape(n, 64)  # each patch's change
    loud = np.array([rows[int(i * 100 / FPS): int((i + 1) * 100 / FPS)].sum() for i in range(1, n + 1)], np.float32)
    c, s = less_mean(change), less_mean(loud)

    def corr(s):
        return ((c - c.mean(0)) * (s - s.mean())[:, None]).mean(0) / (c.std(0) * s.std() + 1e-8)

    return corr(s), corr(np.roll(s, int(SHIFT * FPS))), change.mean(0)


out = []
for v in videos:
    try:
        frames, rows = clip(v)
        if len(frames) < FPS * 10 or len(rows) < 1000:
            continue
        true, moved, motion = maps(frames, rows)
        out.append((v, true, moved, motion, frames[len(frames) // 2]))
    except Exception as e:  # a file ffmpeg cannot read
        say(f"skipped {v['title'][:50]}: {type(e).__name__}")
say(f"{len(out)} clips of people speaking, {SECONDS} s each at {FPS} frames a second; 64 patches")
T, M = np.stack([o[1] for o in out]), np.stack([o[2] for o in out])
say(f"the best patch's agreement with the sound: true sound median {np.median(T.max(1)):.3f} (quartiles {np.percentile(T.max(1), 25):.3f} / {np.percentile(T.max(1), 75):.3f}); "
    f"sound moved {SHIFT:g} s away: median {np.median(M.max(1)):.3f}; true above moved in {np.mean(T.max(1) > M.max(1)):.2f} of the clips")
say(f"all patches together (mean agreement): true {np.median(T.mean(1)):.3f}, moved {np.median(M.mean(1)):.3f}")
where = lambda X: np.array([divmod(int(np.argmax(x)), 8) for x in X])  # noqa: E731  (row, column) of the best patch
for name, X in (("true sound", T), ("moved sound", M), ("where most changes (no sound)", np.stack([o[3] for o in out]))):
    w = where(X)
    say(f"the best patch, {name}: in the upper half {np.mean(w[:, 0] < 4):.2f}; in the middle four columns {np.mean((w[:, 1] >= 2) & (w[:, 1] < 6)):.2f}; both {np.mean((w[:, 0] < 4) & (w[:, 1] >= 2) & (w[:, 1] < 6)):.2f} (a patch at chance: 0.50, 0.50, 0.25)")
same = np.mean([(where(T[i: i + 1])[0] == where(np.stack([o[3] for o in out])[i: i + 1])[0]).all() for i in range(len(out))])
say(f"the patch that goes with the sound is the patch that changes most in {same:.2f} of the clips")
try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    k = min(len(out), 15)
    fig, ax = plt.subplots(3, 5, figsize=(12, 7.6))
    for a, (v, true, moved, motion, frame) in zip(ax.ravel(), out[:k]):
        a.imshow(frame, cmap="gray", vmin=0, vmax=1)
        a.imshow(np.kron(np.maximum(true, 0).reshape(8, 8), np.ones((8, 8))), cmap="magma", alpha=0.55, vmin=0, vmax=max(0.05, float(true.max())))
        a.set_title(f"{true.max():.2f} (moved {moved.max():.2f})", fontsize=9)
        a.axis("off")
    for a in ax.ravel()[k:]:
        a.axis("off")
    fig.suptitle("Where the picture changes in step with the sound (bright), over a frame of each clip", fontsize=11)
    fig.tight_layout()
    fig.savefig("out/bench/sync_eye_lab.png", dpi=110)
    say("the montage: out/bench/sync_eye_lab.png")
except Exception as e:
    say(f"no montage: {e}")
