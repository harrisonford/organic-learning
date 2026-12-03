"""The eye's page exam: is the brain looking at the person who is speaking to it? (2026-11-28 23:59; docs/VISION.md
23:59; rule 12; Kris, 2026-11-28 22:40: "the fixations are not following my face as humans would".)

Videos of one person speaking to a camera (Wikimedia Commons, ~/datasets/commons_video/raw; SECONDS seconds of each,
as the page sends them: 128 x 128, 20 frames a second, with their sound through the cochlea, 10 ms at a time) are
given to the raised brain through the code the page runs (the stream brain's step: its nine places, its race, its
habits, its pursuit). Where the face is in each second is found with a face detector, for measuring only, as
transcripts measure the ear: nothing of it reaches the brain. Clips are kept when one face is found throughout and
it is between a seventh and two thirds of the frame wide, as a person at a laptop is.

Read: the share of time the face's centre is inside the window the eye holds (a quarter of the frame), against the
same for the eye's nine places taken at chance; the share of time the middle of the eye's window is on the face
itself; and how long the eye stays once it is on the face against how long it stays elsewhere.

    HOME_DIR=out/live_raised N=30 python experiments/gaze_exam.py
"""
import json, os, re, shutil, subprocess, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from organic.live import LiveBrain, LiveEar  # noqa: E402

D = os.path.expanduser("~/datasets/commons_video")
HOME, SEED, N, SECONDS, SKIP = os.environ.get("HOME_DIR", "out/live_raised"), int(os.environ.get("SEED", 0)), int(os.environ.get("N", 30)), int(os.environ.get("SECONDS", 20)), int(os.environ.get("SKIP", 15))
SOUND = os.environ.get("SOUND", "1") != "0"
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
pat = re.compile(r"interview|speech|speaks|speaking|talks|address|lecture|statement|message|explains|greeting", re.I)
A = {a["page"]: a for a in map(json.loads, open(os.path.join(D, "audio.jsonl")))}
videos = [v for v in map(json.loads, open(os.path.join(D, "videos.jsonl"))) if pat.search(v["title"]) and A.get(v["page"], {}).get("sound")
          and v["duration"] > SKIP + SECONDS and os.path.exists(os.path.join(D, "raw", v.get("raw", "")))]
rng = np.random.default_rng(SEED)
videos = [videos[i] for i in rng.permutation(len(videos))]
# (2026-11-29 08:20) the clips an exam is run on are written down the first time and used ever after: on a busy machine
# some clips were dropped when their decoding ran out of time and others took their place, so two runs were not on
# the same thirty and a difference between them was read as a result (docs/VISION.md 08:11, 08:20).
CLIPS = f"out/bench/gaze_exam_clips_n{N}_s{SEED}.json"
if os.path.exists(CLIPS):
    keep = json.load(open(CLIPS))
    videos = sorted([v for v in videos if v["page"] in keep], key=lambda v: keep.index(v["page"]))
used_pages = []


def clip(v):
    """The frames as the page sends them, the sound's rows, and the face's box in each second (as shares of the frame)."""
    import cv2
    path = os.path.join(D, "raw", v["raw"])
    base = ["ffmpeg", "-v", "error", "-nostdin", "-ss", str(SKIP), "-t", str(SECONDS), "-i", path]
    f = subprocess.run(base + ["-vf", "fps=20,crop=min(iw\\,ih):min(iw\\,ih),scale=128:128:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1"], capture_output=True, timeout=400).stdout
    big = subprocess.run(base + ["-vf", "fps=1,crop=min(iw\\,ih):min(iw\\,ih),scale=256:256", "-f", "rawvideo", "-pix_fmt", "bgr24", "pipe:1"], capture_output=True, timeout=400).stdout
    a = subprocess.run(base + ["-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "pipe:1"], capture_output=True, timeout=400).stdout
    frames = np.frombuffer(f, np.uint8).reshape(-1, 128, 128, 3)
    big = np.frombuffer(big, np.uint8).reshape(-1, 256, 256, 3)
    if len(frames) < 20 * SECONDS - 5 or len(big) < SECONDS - 1:
        return None
    det = cv2.FaceDetectorYN.create(os.path.expanduser("~/datasets/face_detector/face_detection_yunet_2023mar.onnx"), "", (256, 256), 0.7)
    boxes = []
    for img in big:
        _, faces = det.detect(img)
        if faces is None or len(faces) != 1 or not (256 / 7 < faces[0][2] < 256 * 2 / 3):
            return None
        boxes.append(np.clip(faces[0][:4] / 256, 0, 1))  # x, y, w, h
    rows = np.asarray(LiveEar().hear(np.frombuffer(a, "<i2").astype(np.float32) / 32768))
    return frames, rows, np.stack(boxes)


tmp = f"out/tmp/gaze_{os.getpid()}"
os.makedirs(tmp)
for f in (f"brain_s{SEED}.pkl", "childhood.npz", f"hearing_s{SEED}.pkl"):
    shutil.copy(os.path.join(HOME, f), tmp)
try:
    live = LiveBrain(seed=SEED, home=tmp, emit=lambda e: None)
finally:
    shutil.rmtree(tmp)
b = live.brain
if os.environ.get("EYE_RATE"):  # (2026-11-29 01:57) the page runs its eye at 1.6 jumps a second (brain_service.py); the exam ran the brain's own 3.3
    b.eye.rate = float(os.environ["EYE_RATE"])
b.still_draw = float(os.environ.get("STILL", 1))  # a diagnosis: how much what stands out without moving draws the eye
b.habituate = float(os.environ.get("HABIT", 0))  # (2026-11-29 08:03) seconds for what does not change to stop drawing the eye; 0: never
b.hold = os.environ.get("HOLD", "0") != "0"
b.template = os.environ.get("TEMPLATE", "0") != "0"
b.template_fovea = os.environ.get("TEMPLATE", "0") == "fovea"
b.template_draw_only = os.environ.get("TEMPLATE", "0") == "draw"
b.hold_where_is = os.environ.get("HOLD_HERE", "0") != "0"
b.sync_drive = float(os.environ.get("SYNC", 0))  # (2026-11-29 14:19) what changes in step with the sound draws the eye (organic/stream.py _sync_update)
b.sync_tau = float(os.environ.get("SYNC_TAU", 1.0))
b.prio_tau = float(os.environ.get("PRIO", 0))  # (2026-11-29 15:25) seconds a place's draw is held and added up; 0: the moment's only
b.ior_strength = float(os.environ.get("IOR", 1.0))  # (2026-11-29 15:07) how fully the place left is shut
b.pursuit_fovea = os.environ.get("FOVEA", "0") != "0"  # (2026-11-29 14:54) pursuit by the motion near the middle of the gaze
TWO = os.environ.get("TWO", "0") != "0"  # (2026-11-29 14:19) two faces side by side, the sound of one (docs/VISION.md 14:19)
if os.environ.get("ORIENT"):
    # (2026-12-03 03:24; docs/EXPERIMENT_ORIENTING.md) the window moved by the learned head (organic/orient.py), living
    # through the clips one after another as it would on the page: ORIENT=1 a head born here, ORIENT=<pickle> one raised
    # elsewhere
    import pickle as _pickle
    from organic.orient import CameraNeck, CollicularHead
    _src = os.environ["ORIENT"]
    _head = _pickle.load(open(_src, "rb")) if _src != "1" else CollicularHead(n_bands=16, seed=SEED, babble=120.0)
    _head.hearing, _head.learning = False, True
    if os.environ.get("BABBLE_SACCADES"):
        _head.babble_saccades = os.environ["BABBLE_SACCADES"] == "1"  # (04:14) babbling as turns and holds
    if os.environ.get("FIXATION"):
        _head.fixation_hold = os.environ["FIXATION"] == "1"  # (05:09) the fovea's pool holds the gaze
    b.orient_neck = CameraNeck(_head, fov=float(os.environ.get("ORIENT_FOV", 60.0)))


def source():
    for v in videos:
        try:
            got = clip(v)
        except Exception:
            got = None
        if got is not None:
            yield v["page"], got[0], got[1], got[2], None


def two_faces():
    """The middle halves of two clips of the list side by side (each clip with the next), the sound of the first; the
    speaking face left for even clips and right for odd ones; the faces' boxes moved with their halves."""
    got = [g for g in source()][:N]

    def move(bx, off):
        x0, x1 = np.clip(bx[:, 0] - 0.25, 0, 0.5), np.clip(bx[:, 0] + bx[:, 2] - 0.25, 0, 0.5)
        return np.stack([x0 + off, bx[:, 1], x1 - x0, bx[:, 3]], 1)

    for i, (pa, fa, ra, ba, _) in enumerate(got):
        _, fb, _, bb, _ = got[(i + 1) % len(got)]
        n = min(len(fa), len(fb))
        left = i % 2 == 0
        halves = (fa[:n, :, 32:96], fb[:n, :, 32:96]) if left else (fb[:n, :, 32:96], fa[:n, :, 32:96])
        yield pa, np.ascontiguousarray(np.concatenate(halves, axis=2)), ra[: 5 * n], move(ba, 0.0 if left else 0.5), move(bb, 0.5 if left else 0.0)  # (2026-11-29 13:14) the hold where the eye actually is
b.template_fovea = b.template_fovea or b.template_draw_only
b.template = b.template or b.template_fovea  # (2026-11-29 12:54) a template of what the eye holds (organic/stream.py)  # (2026-11-29 00:32) the fixated place takes part in the race (organic/stream.py)
say(("THE WINDOW MOVED BY THE LEARNED HEAD (" + os.environ["ORIENT"] + "); " if os.environ.get("ORIENT") else "") + f"the brain of {HOME}: {b.t / 3600:.1f} hours old; its eye: nine places, pursuit {'on' if b.pursuit_tau else 'off'}, a drive from change {'on' if getattr(b, 'motion_drive', False) else 'off'}, held by what it is on: {'yes' if b.hold else 'no'}; what stands out unmoving draws by {b.still_draw:g}; the race's rate {b.eye.rate:g}; used to what does not change over {b.habituate:g} s; a template of what it holds: {'yes' if b.template else 'no'}")
QUIET = np.zeros(64, np.float32)
inside, chance, on_face, stays, used, area, jumps, steps = [], [], [], {True: [], False: []}, 0, [], 0, 0
still_in, still_on = [], []
on_silent, half_talk, columns, landed, sync_gap = [], [], np.zeros(3), np.zeros(3), []
for page, frames, rows, boxes, silent in (two_faces() if TWO else source()):
    used += 1
    used_pages.append(page)
    hit_silent, in_half = [], []
    hit, hit_face, base, run, was = [], [], [], 0, None
    mid_in, mid_on = [], []  # (2026-11-29 12:50) a still eye on the middle window, as a baseline (docs/RESEARCH_TRACKING.md)
    for step in range(min(len(rows), 5 * len(frames))):
        frame = frames[step // 5].astype(np.float32) / 255 if step % 5 == 0 else None
        evs = b.step(frame, rows[step] if SOUND else QUIET)
        jumps += sum(1 for e in evs if e[0] == ("turn" if getattr(b, "orient_neck", None) is not None else "saccade"))  # (14:10) the head's turns when it moves the window
        if silent is not None:
            for e in evs:
                if e[0] == "saccade":  # where saccades land: the speaking face's column, the middle, the silent face's
                    col = int(e[1]) % 3
                    landed[(col if boxes[0][0] < 0.5 else 2 - col)] += 1
            if frame is not None and getattr(b, "sync_places", None) is not None:
                sp = b.sync_places
                sync_gap.append(float(sp[[0, 3, 6]].mean() - sp[[2, 5, 8]].mean()) * (1 if boxes[0][0] < 0.5 else -1))
        steps += 1
        if b.frame is None or not len(b.places):
            continue
        H = b.frame.shape[0]
        r, c = (b.pos if (b.pursuit_tau and b.pos is not None) else b.places[b.where][:2])
        x, y, w, h = boxes[min(step // 100, len(boxes) - 1)]
        fx, fy = (x + w / 2) * H, (y + h / 2) * H
        side = H / 2
        now = bool(c <= fx < c + side and r <= fy < r + side)  # the face's centre is inside the eye's window
        hit.append(now)
        hit_face.append(bool(x * H <= c + side / 2 < (x + w) * H and y * H <= r + side / 2 < (y + h) * H))  # the window's middle is on the face
        mid_in.append(bool(H / 4 <= fx < 3 * H / 4 and H / 4 <= fy < 3 * H / 4))
        mid_on.append(bool(x * H <= H / 2 < (x + w) * H and y * H <= H / 2 < (y + h) * H))
        base.append(np.mean([pc <= fx < pc + side and pr <= fy < pr + side for pr, pc, _ in b.places]))
        if silent is not None:
            sx, sy, sw, sh = silent[min(step // 100, len(silent) - 1)]
            hit_silent.append(bool(sx * H <= c + side / 2 < (sx + sw) * H and sy * H <= r + side / 2 < (sy + sh) * H))
            in_half.append(bool((c + side / 2 < H / 2) == (x < 0.5)))  # the window's middle is in the speaking face's half
            col = int(np.clip(round(c / (H / 4)), 0, 2))  # the speaking face's column (0), the middle (1), the silent face's (2)
            columns[(col if x < 0.5 else 2 - col)] += 1
        if was is not None and now != was:
            stays[was].append(run * 0.01)
            run = 0
        run, was = run + 1, now
    inside.append(np.mean(hit)), chance.append(np.mean(base)), on_face.append(np.mean(hit_face)), area.append(float((boxes[:, 2] * boxes[:, 3]).mean()))
    still_in.append(np.mean(mid_in)), still_on.append(np.mean(mid_on))
    if silent is not None:
        on_silent.append(np.mean(hit_silent)), half_talk.append(np.mean(in_half))
    if used >= N:
        break
live.sight.stop = True
if not os.path.exists(CLIPS):
    json.dump(used_pages, open(CLIPS, "w"))
elif used_pages != json.load(open(CLIPS)):
    say(f"NOT THE SAME CLIPS as {CLIPS}: {len(used_pages)} of them read this time")
inside, chance, on_face = np.asarray(inside), np.asarray(chance), np.asarray(on_face)
say(f"{used} clips of one person speaking to a camera, {SECONDS} s each" + ("" if SOUND else ", THE SOUND OFF") + f"; the face takes {np.mean(area):.2f} of the frame")
say(f"the face's centre is inside the eye's window for {inside.mean():.2f} of the time (a place at chance: {chance.mean():.2f}); above chance in {np.mean(inside > chance):.2f} of the clips; quartiles over clips {np.percentile(inside, 25):.2f} / {np.median(inside):.2f} / {np.percentile(inside, 75):.2f}")
if TWO:
    say(f"the eye's time by column: the speaking face's {columns[0] / columns.sum():.2f}, straddling both {columns[1] / columns.sum():.2f}, the silent face's {columns[2] / columns.sum():.2f}")
    say(f"saccades land: on the speaking face's column {landed[0] / max(landed.sum(), 1):.2f}, the middle {landed[1] / max(landed.sum(), 1):.2f}, the silent face's {landed[2] / max(landed.sum(), 1):.2f}; the synchrony draw's gap (speaking column less silent) {np.mean(sync_gap) if sync_gap else float('nan'):.3f} over {len(sync_gap)} frames")
    say(f"TWO FACES, THE SOUND OF ONE: the window's middle on the speaking face {on_face.mean():.2f}, on the silent face {np.mean(on_silent):.2f}; in the speaking face's half {np.mean(half_talk):.2f} (above half in {np.mean(np.asarray(half_talk) > 0.5):.2f} of the clips)")
say(f"A STILL EYE ON THE MIDDLE WINDOW: the face's centre inside it {np.mean(still_in):.2f}; its middle on the face {np.mean(still_on):.2f}")
say(f"the middle of the eye's window is on the face itself for {on_face.mean():.2f} of the time (the face's share of the frame: {np.mean(area):.2f})")
say(f"the eye jumps {jumps / (steps * 0.01):.2f} times a second (a fixation lasts {steps * 0.01 / max(jumps, 1):.2f} s on average)")
say(f"a stay with the face in the window lasts {np.median(stays[True]) if stays[True] else 0:.2f} s (median; {len(stays[True])} stays); a stay without it {np.median(stays[False]) if stays[False] else 0:.2f} s ({len(stays[False])})")
