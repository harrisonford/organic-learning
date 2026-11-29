"""What is worth looking at, learned from what changes with the voice (2026-11-29 14:04; docs/VISION.md 14:04;
docs/RESEARCH_TRACKING.md 6: a learned kind of thing worth staying on, taught by synchrony with the ear; CONLERN).

The eye has no sense of what a thing is against its ground (VISION.md 13:13). Here a priority over its nine places is
learned, no detector inside: in videos of people speaking that are NOT the exam's, at five frames a second, each
place's look (the eye's first-layer code averaged over the place's window) is tied by Hebb's rule to how much that
place changes in step with the sound over the surrounding second (the correlation of its frame-to-frame change with
the sound's loudness), against the other places of the frame. A place whose look goes with "changes when the voice
does" (a mouth, a face) comes to rank high; one that changes with nothing, or with other things (a hand, a car), low.

Read on the thirty clips of the eye's exam (out/bench/gaze_exam_clips_n30_s0.json), five frames a second: of the
place this priority ranks first, is its middle on the face (the exam's headline measure), and does its window hold
the face's centre? Beside it: the middle place, a place at chance, the place most changed (motion) and the place
that stands out most (contrast), and a control learned with the sound taken from another video.

    python experiments/sync_prior_lab.py
"""
import json, os, pickle, re, subprocess, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from organic.live import LiveEar  # noqa: E402
from organic.stream import places  # noqa: E402

D = os.path.expanduser("~/datasets/commons_video")
TRAIN, SECONDS, SKIP, SEED = int(os.environ.get("TRAIN", 60)), 20, 15, 0
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
L1 = pickle.load(open("out/bench/cortex_ph_d_s0.pkl", "rb")).layers[0]
PL = [(r, c) for r in (0, 32, 64) for c in (0, 32, 64)]  # the nine windows of half the frame (128 x 128)
pat = re.compile(r"interview|speech|speaks|speaking|talks|address|lecture|statement|message|explains|greeting", re.I)
A = {a["page"]: a for a in map(json.loads, open(os.path.join(D, "audio.jsonl")))}
vids = [v for v in map(json.loads, open(os.path.join(D, "videos.jsonl"))) if pat.search(v["title"]) and A.get(v["page"], {}).get("sound")
        and v["duration"] > SKIP + SECONDS and os.path.exists(os.path.join(D, "raw", v.get("raw", "")))]
exam_pages = json.load(open("out/bench/gaze_exam_clips_n30_s0.json"))
rng = np.random.default_rng(SEED)


def decode(v, boxes=False):
    path = os.path.join(D, "raw", v["raw"])
    base = ["ffmpeg", "-v", "error", "-nostdin", "-ss", str(SKIP), "-t", str(SECONDS), "-i", path]
    f = subprocess.run(base + ["-vf", "fps=20,crop=min(iw\\,ih):min(iw\\,ih),scale=128:128:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1"], capture_output=True, timeout=400).stdout
    a = subprocess.run(base + ["-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "pipe:1"], capture_output=True, timeout=400).stdout
    frames = np.frombuffer(f, np.uint8).reshape(-1, 128, 128, 3)
    if len(frames) < 20 * SECONDS - 5:
        return None
    rows = np.asarray(LiveEar().hear(np.frombuffer(a, "<i2").astype(np.float32) / 32768))
    loud = np.array([rows[int(i * 5): int(i * 5) + 5].sum() for i in range(len(frames))], np.float32)  # 50 ms a frame
    out = {"frames": frames, "loud": loud}
    if boxes:
        import cv2
        big = subprocess.run(base + ["-vf", "fps=1,crop=min(iw\\,ih):min(iw\\,ih),scale=256:256", "-f", "rawvideo", "-pix_fmt", "bgr24", "pipe:1"], capture_output=True, timeout=400).stdout
        big = np.frombuffer(big, np.uint8).reshape(-1, 256, 256, 3)
        det = cv2.FaceDetectorYN.create(os.path.expanduser("~/datasets/face_detector/face_detection_yunet_2023mar.onnx"), "", (256, 256), 0.7)
        bx = []
        for img in big:
            _, faces = det.detect(img)
            bx.append(np.clip(faces[0][:4] / 256, 0, 1) if faces is not None and len(faces) == 1 else None)
        out["boxes"] = bx
    return out


def place_codes(img):
    m = L1.respond(np.asarray(img, np.float32) / 255, pooled=False)  # 124 x 124 x 256
    out = np.stack([m[r: r + 60, c: c + 60].mean(axis=(0, 1)) for r, c in PL])
    return out / (np.linalg.norm(out, axis=1, keepdims=True) + 1e-8)


def synchrony(clip, t, loud):
    """For each place, the correlation over the surrounding second (20 frames) of its frame-to-frame change with the
    sound's loudness."""
    F = clip["frames"].astype(np.float32)
    a, b = max(1, t - 10), min(len(F) - 1, t + 10)
    ch = np.stack([np.abs(F[k] - F[k - 1]).mean(axis=2) for k in range(a, b)])  # frames x 128 x 128
    pc = np.stack([ch[:, r: r + 64, c: c + 64].mean(axis=(1, 2)) for r, c in PL], axis=1)  # frames x 9
    ld = loud[a:b]
    pc, ld = pc - pc.mean(0), ld - ld.mean()
    return (pc * ld[:, None]).mean(0) / (pc.std(0) * ld.std() + 1e-8), np.abs(pc).mean(0)


train = [v for v in vids if v["page"] not in set(exam_pages)]
train = [train[i] for i in rng.permutation(len(train))]
w, w_ctl, mu, n, used = np.zeros(256), np.zeros(256), np.zeros(256), 0, 0
other_loud = None
for v in train:
    if used >= TRAIN:
        break
    try:
        clip = decode(v)
    except Exception:
        clip = None
    if clip is None or clip["loud"].std() < 1e-6:
        continue
    used += 1
    for t in range(10, len(clip["frames"]) - 10, 4):  # five frames a second
        pcode = place_codes(clip["frames"][t])
        n += 1
        mu += (pcode.mean(0) - mu) / n
        s_, _ = synchrony(clip, t, clip["loud"])
        w += ((s_ - s_.mean())[:, None] * (pcode - mu)).sum(0) / np.sqrt(n)
        if other_loud is not None and len(other_loud) >= len(clip["loud"]):
            sc, _ = synchrony(clip, t, other_loud[: len(clip["loud"])])  # the control: another video's sound
            w_ctl += ((sc - sc.mean())[:, None] * (pcode - mu)).sum(0) / np.sqrt(n)
    other_loud = clip["loud"]
say(f"learned from {used} videos of people speaking (none of the exam's), {n} moments")

res = {k: [] for k in ("learned from synchrony", "learned with another video's sound", "the middle place", "a place at chance", "the place most changed", "the place that stands out most (contrast)")}
held = {k: [] for k in res}
exam = [v for v in vids if v["page"] in set(exam_pages)]
for v in exam:
    try:
        clip = decode(v, boxes=True)
    except Exception:
        clip = None
    if clip is None:
        continue
    F = clip["frames"]
    for t in range(10, len(F) - 10, 4):
        bx = clip["boxes"][min(t // 20, len(clip["boxes"]) - 1)]
        if bx is None:
            continue
        x, y, bw, bh = bx * 128
        pcode = place_codes(F[t])
        ch = np.abs(F[t].astype(np.float32) - F[t - 1]).mean(axis=2)
        moved = np.array([ch[r: r + 64, c: c + 64].mean() for r, c in PL])
        contrast = np.array([s for _, _, s in places(F[t].astype(np.float32) / 255)])
        picks = {"learned from synchrony": int(np.argmax((pcode - mu) @ w)), "learned with another video's sound": int(np.argmax((pcode - mu) @ w_ctl)),
                 "the middle place": 4, "a place at chance": int(rng.integers(9)), "the place most changed": int(np.argmax(moved)),
                 "the place that stands out most (contrast)": int(np.argmax(contrast))}
        for k, j in picks.items():
            r, c = PL[j]
            res[k].append(bool(x <= c + 32 < x + bw and y <= r + 32 < y + bh))
            held[k].append(bool(c <= x + bw / 2 < c + 64 and r <= y + bh / 2 < r + 64))
say(f"THE EXAM'S CLIPS ({len(res['the middle place'])} moments): of the place each picks, its middle on the face / its window holding the face's centre")
for k in res:
    say(f"   {k:44s} {np.mean(res[k]):.2f} / {np.mean(held[k]):.2f}")
