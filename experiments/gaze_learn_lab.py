"""Motion as the teacher of where to look: what moves in video teaches what to look at in a still picture.
(2026-11-29 11:32; docs/VISION.md 11:31, 11:32; docs/RESEARCH_BIO_AI.md 3(b), docs/RESEARCH_PAGE_GAP.md D: infants
segment by common motion before static cues; a figure defined by motion can teach a static one, with no detector.)

The eye's sense of what stands out (contrast against the surround) puts its two most salient places on a named thing
in a COCO photograph 0.23 of the time, places at chance 0.21 (VISION.md 11:31). Here a priority is learned: in
frames of video (Wikimedia Commons, 10 a second) the eye's own first-layer code of each of its nine places is tied
by Hebb's rule to how much moves there, against what moves anywhere (a place whose look goes with movement draws
the eye; one whose look goes with stillness, less): w += rate * (motion at the place - mean motion of the frame)
* (the place's code - the mean place code). No detector, nothing named. Then on still COCO photographs never
involved: the two places that w ranks highest, does their window hold at least half of an outlined thing (dog,
cat, pizza, horse, bird, bed, train, giraffe)? Beside it: the eye's contrast, and places at chance.

    python experiments/gaze_learn_lab.py
"""
import json, os, pickle, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from organic.stream import motion, places  # noqa: E402

FRAMES, SEED = int(os.environ.get("FRAMES", 20000)), int(os.environ.get("SEED", 0))
VD = os.path.expanduser("~/datasets/commons_video")
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
rng = np.random.default_rng(SEED)
L1 = pickle.load(open("out/bench/cortex_ph_d_s0.pkl", "rb")).layers[0]
PLACES = [(r, c) for r in (0, 16, 32) for c in (0, 16, 32)]  # the nine windows of half the view (organic/stream.py places)


def place_codes(img):
    """The eye's first-layer map (60 x 60 x 256), averaged over each place's window (32 x 32 of the picture)."""
    m = L1.respond(np.asarray(img, np.float32), pooled=False)
    out = np.stack([m[r: r + 28, c: c + 28].mean(axis=(0, 1)) for r, c in PLACES])
    return out / (np.linalg.norm(out, axis=1, keepdims=True) + 1e-8)


def place_motion(mv):
    return np.array([mv[r: r + 32, c: c + 32].mean() for r, c in PLACES])


store = np.memmap(os.path.join(VD, "frames_64.u8"), np.uint8, "r").reshape(-1, 64, 64, 3)
vids = [v for v in map(json.loads, open(os.path.join(VD, "videos.jsonl"))) if v["frames"] >= 30]
w, mean_code, n = np.zeros(256), np.zeros(256), 0
SHUFFLE = os.environ.get("SHUFFLE", "0") != "0"  # (2026-11-29 11:37) the control: each frame's movement paired with another frame's places
last_pm = None
for k in range(FRAMES):
    v = vids[int(rng.integers(len(vids)))]
    i = v["start"] + int(rng.integers(1, v["frames"]))
    a, b = np.asarray(store[i - 1], np.float32) / 255, np.asarray(store[i], np.float32) / 255
    if np.abs(a - b).mean() > 0.15:  # a cut, not a movement
        continue
    mv = motion(b, a)
    if mv is None:
        continue
    pm, pc = place_motion(mv), place_codes(b)
    if SHUFFLE:
        pm, last_pm = (last_pm if last_pm is not None else pm), pm
    n += 1
    mean_code += (pc.mean(0) - mean_code) / n
    if pm.max() <= 1e-6:
        continue
    pm = pm / pm.max()
    w += (0.5 / np.sqrt(n)) * ((pm - pm.mean())[:, None] * (pc - mean_code)).sum(0)
    if (k + 1) % 5000 == 0:
        say(f"   {k + 1} frames ({n} used)")
say(f"learned from {n} pairs of frames of video")

ann = json.load(open(os.path.expanduser("~/datasets/annotations/instances_train2017.json")))
cats = {c["id"]: c["name"] for c in ann["categories"]}
sizes = {i["id"]: (i["width"], i["height"]) for i in ann["images"]}
boxes = {}
for a_ in ann["annotations"]:
    boxes.setdefault(a_["image_id"], []).append((cats[a_["category_id"]], a_["bbox"]))
th = np.load(os.path.expanduser("~/datasets/coco_thumbs/train2017_64.npy"), mmap_mode="r")
ids = json.load(open(os.path.expanduser("~/datasets/coco_thumbs/train2017_ids.json")))
r2 = np.random.default_rng(0)
res = {"learned from motion": [], "contrast (as the eye has it)": [], "chance": [], "the middle place and the one under it": []}
each_place = []
for word in ["dog", "cat", "pizza", "horse", "bird", "bed", "train", "giraffe"]:
    cand = [k for k in r2.permutation(len(ids))[:40000] if any(nm == word for nm, _ in boxes.get(ids[k], []))][:60]
    for k in cand:
        W_, H_ = sizes[ids[k]]
        side = min(W_, H_)
        x0, y0 = (W_ - side) / 2, (H_ - side) / 2
        bx = [((b[0] - x0) * 64 / side, (b[1] - y0) * 64 / side, b[2] * 64 / side, b[3] * 64 / side) for nm, b in boxes[ids[k]] if nm == word]

        def holds(r, c):
            for x, y, bw, bh in bx:
                ix = max(0, min(c + 32, x + bw) - max(c, x))
                iy = max(0, min(r + 32, y + bh) - max(r, y))
                if bw * bh > 0 and ix * iy / (bw * bh) >= 0.5:
                    return True
            return False

        img = np.asarray(th[k], np.float32) / 255
        score = (place_codes(img) - mean_code) @ w
        res["learned from motion"].append(np.mean([holds(*PLACES[j]) for j in np.argsort(-score)[:2]]))
        res["contrast (as the eye has it)"].append(np.mean([holds(r, c) for r, c, _ in sorted(places(img), key=lambda p: -p[2])[:2]]))
        res["chance"].append(np.mean([holds(*PLACES[j]) for j in r2.choice(9, 2, replace=False)]))
        res["the middle place and the one under it"].append(np.mean([holds(16, 16), holds(32, 16)]))
        each_place.append([holds(*pl) for pl in PLACES])
ep = np.mean(each_place, axis=0)
say("each place alone, how often it holds the thing: " + ", ".join(f"{pl} {v:.2f}" for pl, v in zip(PLACES, ep)) + f"; the best two fixed places, chosen afterwards: {np.sort(ep)[-2:].mean():.3f}")
say(f"STILL PHOTOGRAPHS ({len(res['chance'])}), the two places ranked highest hold half of an outlined thing: " + "; ".join(f"{k} {np.mean(v):.3f}" for k, v in res.items()))
