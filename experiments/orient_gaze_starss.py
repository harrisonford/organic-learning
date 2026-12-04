"""The person's head (organic/gaze_head.py: an eye that saccades inside what the camera sees, a slow neck that follows,
a learned vestibulo-ocular reflex) in recordings of REAL rooms (STARSS23: 360-degree video, four-channel sound; the
same recordings, split and scoring as experiments/orient_starss.py). 2026-12-04 12:35; docs/EXPERIMENT_ORIENTING.md.

The neck turns the head inside the recording; the eye's window is read from the 360-degree frame at the neck's pose
plus the eye's place in its orbit; the ears are formed from the sound field at the neck's direction (the ears are on
the head). The labels are read only to score: of the time someone speaks, a speaker within 15 degrees of the gaze
(neck + eye), and of the head.

    SEED=0 N_TRAIN=40 N_TEST=8 python experiments/orient_gaze_starss.py
"""
import copy, json, os, sys, time
import numpy as np
sys.path.insert(0, os.getcwd())
import experiments.orient_starss as ST  # noqa: E402
from organic.gaze_head import GazeHead  # noqa: E402

E = os.environ.get
SEED = int(E("SEED", 0))
T0 = time.time()


def say(*a):
    print(f"[{time.time() - T0:6.0f}s]", *a, flush=True)


class AsRoom:
    """A recording with the simulated room's face (organic/sim_room.py), for GazeHead.step: a frame is kept with the
    pose it was seen from, and read at angles from that pose."""

    def __init__(self, rec):
        self.rec, self.t, self.yaw, self.pitch = rec, -1, 0.0, 0.0
        self.steps = rec.steps

    def set_head(self, yaw, pitch):
        self.yaw, self.pitch = yaw, pitch

    def step(self):
        self.t = min(self.t + 1, self.steps - 1)
        f = (self.rec.F[self.t], self.yaw, self.pitch)
        return f, f

    def sample(self, frame, a, b, smooth=True, mask=True):
        img, y, p = frame
        return self.rec.sample_at(img, y, p, a, b)

    def ears(self):
        return ST.ears(self.rec.X, self.rec.sr, self.t, self.yaw)


def live(h, rec, learn, vision=True, hearing=True, other=None, c=None):
    h.eye.vision, h.eye.hearing = vision, hearing
    room, oth = AsRoom(rec), (AsRoom(other) if other is not None else None)
    h.prev, h.floor = None, None
    for t in range(room.steps):
        y0 = h.neck_yaw
        h.step(room, learn=learn, ears_from=oth)
        if c is None:
            continue
        d = ST.wrap(h.neck_yaw - y0)
        if abs(d) > 0.2:
            c["pred"].append((d, float(h.re_n.s[0])))
        spk = rec.speakers(t)
        if spk:
            c["talk"] += 1
            c["gaze"] += any(abs(ST.wrap(az - h.neck_yaw - h.eye.yaw)) <= 15.0 for az, el in spk)
            c["head"] += any(abs(ST.wrap(az - h.neck_yaw)) <= 15.0 for az, el in spk)
            c["gaze2"] += any(abs(ST.wrap(az - h.neck_yaw - h.eye.yaw)) <= 15.0 and abs(el - h.neck_pitch - h.eye.pitch) <= 15.0 for az, el in spk)


if __name__ == "__main__":
    import glob
    vids = {os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(ST.D, "video_dev", "**", "*.mp4"), recursive=True)}
    stems = sorted({os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(ST.D, "metadata_dev", "**", "*.csv"), recursive=True)} & vids)
    rng = np.random.default_rng(SEED)
    stems = [stems[i] for i in rng.permutation(len(stems))]
    n_test = int(E("N_TEST", 8))
    test_stems, train_stems = stems[:n_test], stems[n_test: n_test + int(E("N_TRAIN", 40))]
    say(f"{len(stems)} recordings; living in {len(train_stems)}, tested on {len(test_stems)}")
    res = {"seed": SEED, "follow": E("FOLLOW", "smooth"), "n_train": len(train_stems)}
    h = GazeHead(seed=SEED)
    h.follow = E("FOLLOW", "smooth")

    def test(name, head, wrong_ears=False, **kw):
        c = {"talk": 0, "gaze": 0, "head": 0, "gaze2": 0, "pred": []}
        for st in test_stems:
            rec = ST.Room(st)
            other = ST.Room(test_stems[(test_stems.index(st) + 1) % len(test_stems)]) if wrong_ears else None
            for y0 in (0.0, 120.0, -120.0):
                hd = copy.deepcopy(head)
                hd.neck_yaw, hd.neck_pitch, hd.vn = y0, 0.0, np.zeros(2)
                hd.eye.yaw, hd.eye.pitch, hd.eye.v = 0.0, 0.0, np.zeros(2, np.float32)
                hd.following, hd.move = False, None
                live(hd, rec, learn=False, other=other, c=c, **kw)
        P = np.array(c["pred"]) if len(c["pred"]) > 30 else None
        out = {"speech_steps": c["talk"], "gaze_on_speaker": round(c["gaze"] / max(1, c["talk"]), 3), "head_on_speaker": round(c["head"] / max(1, c["talk"]), 3),
               "gaze_on_speaker_yaw_and_height": round(c["gaze2"] / max(1, c["talk"]), 3),
               "reflex_slope": round(float(np.polyfit(P[:, 0], P[:, 1], 1)[0]), 2) if P is not None else None, **head.knowledge()}
        res[name] = out
        say(name, out)

    test("born, eyes and ears", h)
    for st in train_stems:
        live(h, ST.Room(st), learn=True, hearing=False)
    test("lived with eyes only; tested with eyes", h, hearing=False)
    for st in train_stems:
        live(h, ST.Room(st), learn=True)
    test("lived with eyes and ears; tested with both", h)
    test("lived with eyes and ears; tested with the camera dark", h, vision=False)
    test("control: camera dark, ears from another recording", h, vision=False, wrong_ears=True)
    open("out/bench/orient_gaze_starss.jsonl", "a").write(json.dumps(res) + "\n")
    say("DONE")
