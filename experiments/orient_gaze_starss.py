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


def sound_map(h, recs):
    """(2026-12-04 17:05) The sound's map read directly in recordings never lived in: the neck held facing four ways
    in turn, the eye in the middle of its orbit, nothing acting; whenever one person speaks within 60 degrees of the
    head's front, the azimuth of the map's strongest column against the speaker's."""
    hd = copy.deepcopy(h)
    e = hd.eye
    e.learning, e.vision, e.hearing, e.yaw, e.pitch = False, False, True, 0.0, 0.0
    gx, gy = e.grid
    cols, got = e.cell_dx[0], []
    for rec in recs:
        floor = None
        for t in range(rec.steps):
            yaw = 90.0 * (t * 4 // rec.steps)
            ild, level = ST.ears(rec.X, rec.sr, t, yaw)
            floor = level if floor is None else min(level, floor + 0.002)
            spk = rec.speakers(t)
            if level < floor + 1.0 or len(spk) != 1:
                continue
            rel = ST.wrap(spk[0][0] - yaw)
            _, snd, sc = e.salience(np.zeros(e.cell_dx.shape, np.float32), ild)
            if sc is None or snd.max() <= 0 or abs(rel) > 60:
                continue
            got.append((float(cols[int(np.argmax(snd.reshape(gy, gx).max(0)))]), rel))
    G = np.array(got)
    if len(G) < 60 or G[:, 0].std() == 0:
        return {"n": len(G)}
    off = np.abs(G[:, 1]) > 5
    return {"n": len(G), "side": round(float(np.mean(np.sign(G[off, 0]) == np.sign(G[off, 1]))), 2), "r": round(float(np.corrcoef(G[:, 0], G[:, 1])[0, 1]), 2)}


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
    h = GazeHead(seed=SEED, head_centred=E("HEAD_CENTRED", "1") == "1")
    res["head_centred"] = E("HEAD_CENTRED", "1") == "1"
    h.follow = E("FOLLOW", "smooth")
    if E("RANGE") or E("JOINT"):
        # (2026-12-13; docs/PAPER_DATA_V2.md, "The standard head with the pain circuit on") as experiments/orient_gaze.py:
        # JOINT=1: the head carries the neck's body as afferents (nothing acts on them); RANGE=1: and learns from them
        # how far the eye goes alone. Off unless asked for: the ten lives read 2026-12-12 ran without either.
        import types
        from organic.body import NeckBody
        h.body, h._bf = NeckBody(seed=SEED, learn=False, consequences=False, brake=False), types.SimpleNamespace(v=np.zeros(2), pitch=0.0)
        h.learn_range = E("RANGE") == "1"
        res["joint"] = {"felt": True, "range learned": h.learn_range}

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
    map_recs = [ST.Room(st) for st in test_stems[:3]]
    res["sound map course"] = []
    for i, st in enumerate(train_stems):
        live(h, ST.Room(st), learn=True)
        if i % 5 == 4 or i == len(train_stems) - 1:  # the sound's map read directly as the life with ears goes on
            k = {"after_recordings": i + 1, **sound_map(h, map_recs), "reflex_weights": round(float(np.abs(h.re_n.F).sum()), 2), **h.knowledge()}
            res["sound map course"].append(k)
            say("sound map", k)
    if E("KEEP"):
        import pickle
        os.makedirs("out/bench/heads", exist_ok=True)
        pickle.dump(h, open(f"out/bench/heads/gaze_starss_s{SEED}.pkl", "wb"))  # kept locally, never in git
    test("lived with eyes and ears; tested with both", h)
    test("lived with eyes and ears; tested with the camera dark", h, vision=False)
    test("control: camera dark, ears from another recording", h, vision=False, wrong_ears=True)
    open("out/bench/orient_gaze_starss.jsonl", "a").write(json.dumps(res) + "\n")
    say("DONE")
