"""The orienting head in real rooms: STARSS23's 360-degree videos and their Ambisonic sound (2026-12-02 22:55;
docs/EXPERIMENT_ORIENTING.md stage 0, real data; organic/orient.py CollicularHead).

STARSS23 (Shimada et al. 2023; Zenodo 7880637, MIT licence): people talking, walking, knocking, playing music in real
rooms, filmed by a 360-degree camera and recorded by a first-order Ambisonic microphone at the same point, with every
sound event labelled by class and direction (labels used only to measure). The head lives inside each recording: its
eyes see the part of the 360-degree frame its field covers (the frame is the world, still around it), its two ears are
virtual cardioid microphones pointing to its left and right, formed from the Ambisonic channels as the head turns (so
turning changes what each ear hears, as it does for a head).

Per recording, a 50 ms step: the frame (grey, 2 degrees a pixel), the change since the last frame at each site of the
head's field (independent motion: the camera is still, the head's turn is subtracted by reading the world at the same
place), the sites' content patches (for the map's calibration), and the ears' level difference in 16 bands.

Measured on recordings the head has not lived in: while a person speaks (class 0 or 1, the labels' speech classes), the
share of time the speaker is within the fovea's +-15 degrees of the head's direction (yaw only, and yaw and pitch), and
the time to turn to a new speaker. Conditions: born, after living in the training recordings with eyes only, with eyes
and ears, then tested with ears only (camera dark); against the head with its learning off and the ears' input from
the wrong recording (control).

    python experiments/orient_starss.py            # after the data is in ~/datasets/starss23
"""
import copy, csv, glob, json, os, pickle, subprocess, sys, time, wave
import numpy as np
sys.path.insert(0, os.getcwd())
from organic.orient import CollicularHead  # noqa: E402

E = os.environ.get
D = os.path.expanduser(E("STARSS", "~/datasets/starss23"))
DT, NB, FPS = 0.05, 16, 20
W_PX, H_PX = 180, 90  # 2 degrees a pixel, 360 x 180 degrees
SEED = int(E("SEED", 0))
PRECEDENCE = E("PRECEDENCE", "0") == "1"  # (02:07) direction only at sound onsets
BIND = E("BIND", "peak")  # (03:48) 'sync': sight tied to sound where its change follows the sound's level
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
EDGES = np.geomspace(150, 10000, NB + 1)


def wrap(a):
    return (a + 180.0) % 360.0 - 180.0


def frames(mp4):
    """The video's frames, grey, 180 x 90, 20 a second (ffmpeg; the file is only read)."""
    cmd = ["ffmpeg", "-v", "error", "-i", mp4, "-vf", f"fps={FPS},scale={W_PX}:{H_PX},format=gray", "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H_PX, W_PX).astype(np.float32) / 255.0


def foa(path):
    with wave.open(path) as w:
        sr, n, ch = w.getframerate(), w.getnframes(), w.getnchannels()
        x = np.frombuffer(w.readframes(n), "<i2" if w.getsampwidth() == 2 else "<i4").reshape(-1, ch).astype(np.float32)
    return x / np.abs(x).max(), sr


def ears(x, sr, step, yaw):
    """The two ears' level difference in 16 bands for one 50 ms step: virtual cardioids at the head's left and right,
    from the Ambisonic channels (ACN order W, Y, Z, X; SN3D)."""
    n = int(sr * DT)
    seg = x[step * n: (step + 1) * n]
    if len(seg) < n:
        return None, 0.0
    W, Y, X = seg[:, 0], seg[:, 1], seg[:, 3]
    out = []
    for side in (+90.0, -90.0):  # left ear, right ear (azimuth counter-clockwise)
        a = np.radians(yaw + side)
        out.append(0.5 * W + 0.5 * (X * np.cos(a) + Y * np.sin(a)))
    f = np.fft.rfftfreq(n, 1 / sr)
    S = [np.abs(np.fft.rfft(o * np.hanning(n))) ** 2 for o in out]
    bl = np.array([[s[(f >= EDGES[b]) & (f < EDGES[b + 1])].sum() for b in range(NB)] for s in S]) + 1e-9
    level = float(np.log(bl.sum()))
    return (np.log(bl[0]) - np.log(bl[1])).astype(np.float32) * 0.3, level


def labels(csv_path, classes=(0, 1)):
    """Speech events (or any `classes`; None: all): {frame (100 ms): [(azimuth, elevation)]}."""
    ev = {}
    for row in csv.reader(open(csv_path)):
        fr, cls = int(row[0]), int(row[1])
        if classes is None or cls in classes:
            az, el = float(row[3]), float(row[4])
            ev.setdefault(fr, []).append((az, el))
    return ev


class Room:
    """One recording as the head's world."""

    def __init__(self, stem):
        self.F = frames(glob.glob(os.path.join(D, "video_dev", "**", stem + ".mp4"), recursive=True)[0])
        self.X, self.sr = foa(glob.glob(os.path.join(D, "foa_dev", "**", stem + ".wav"), recursive=True)[0])
        self.ev = labels(glob.glob(os.path.join(D, "metadata_dev", "**", stem + ".csv"), recursive=True)[0])
        self.ev_all = labels(glob.glob(os.path.join(D, "metadata_dev", "**", stem + ".csv"), recursive=True)[0], None)  # (03:48) every class
        self.steps = min(len(self.F), len(self.X) // int(self.sr * DT))
        self.level_floor = None

    def view(self, frame, head, dx_off=0.0, dy_off=0.0):
        """The frame's light at the head's sites (yaw counter-clockwise: the frame's column runs the other way)."""
        az = wrap(head.yaw + head.cell_dx + dx_off)
        el = np.clip(head.pitch + head.cell_dy + dy_off, -89, 89)
        col = ((180.0 - az) / 360.0 * W_PX).astype(int) % W_PX
        row = np.clip(((90.0 - el) / 180.0 * H_PX).astype(int), 0, H_PX - 1)
        return frame[row, col]

    def sample_at(self, frame, yaw, pitch, dx, dy):
        """(2026-12-04 05:00) The frame's light at angles (dx, dy) from a pose (yaw, pitch), read between the pixels;
        and which points are inside the picture (all but the poles)."""
        az = wrap(yaw + np.asarray(dx, np.float64))
        el = pitch + np.asarray(dy, np.float64)
        inside = np.abs(el) < 88.0
        col = ((180.0 - az) / 360.0 * W_PX - 0.5) % W_PX
        row = np.clip((90.0 - np.clip(el, -89, 89)) / 180.0 * H_PX - 0.5, 0, H_PX - 1.001)
        c0, r0 = np.floor(col).astype(int), np.floor(row).astype(int)
        fc, fr = col - c0, row - r0
        c1 = (c0 + 1) % W_PX
        v = frame[r0, c0] * (1 - fr) * (1 - fc) + frame[r0, c1] * (1 - fr) * fc + frame[r0 + 1, c0] * fr * (1 - fc) + frame[r0 + 1, c1] * fr * fc
        return v.astype(np.float32), inside

    def change_map(self, t, head):
        if t == 0:
            return np.zeros(head.cell_dx.shape, np.float32)
        return np.abs(self.view(self.F[t], head) - self.view(self.F[t - 1], head)).astype(np.float32)

    def patches(self, t, head):
        out = [self.view(self.F[t], head, ox, oy) for ox in (-4, -2, 0, 2, 4) for oy in (-4, -2, 0, 2, 4)]
        P = np.stack(out, -1).reshape(-1, 25).astype(np.float32)
        P = P - P.mean(1, keepdims=True)
        return P / (np.linalg.norm(P, axis=1, keepdims=True) + 1e-8)

    def speakers(self, t):
        return self.ev.get(int(t * DT * 10), [])

    def sources(self, t):
        return self.ev_all.get(int(t * DT * 10), [])


def live(head, room, learn, vision=True, hearing=True, other=None):
    """The head lives the recording; returns (steps with speech, steps a speaker in the fovea by yaw, by yaw and pitch)."""
    head.learning, head.vision, head.hearing = learn, vision, hearing
    head.bind_sync = BIND == "sync"
    sp = on_y = on_yp = 0
    reaff, prev_pose = getattr(head, "reaff", None), None  # (05:00) the honest eye: consecutive frames from the head as it turns
    live.any_n = getattr(live, "any_n", 0)
    live.any_on = getattr(live, "any_on", 0)
    for t in range(room.steps):
        if vision and reaff is not None:
            if t == 0 or prev_pose is None:
                cm = np.zeros(head.cell_dx.shape, np.float32)
            else:
                y1, p1, (y0, p0) = head.yaw, head.pitch, prev_pose
                cm = reaff.change(lambda a, b: room.sample_at(room.F[t], y1, p1, a, b), lambda a, b: room.sample_at(room.F[t - 1], y0, p0, a, b),
                                  head.cell_dx.ravel(), head.cell_dy.ravel(), learn).reshape(head.cell_dx.shape)
                if getattr(live, "selfm", None) is not None and not learn:
                    d_yaw = wrap(y1 - y0)
                    if abs(d_yaw) > 0.5:
                        live.selfm.append((reaff.s[0], d_yaw))
            prev_pose = (head.yaw, head.pitch)
        else:
            cm = room.change_map(t, head) if vision else np.zeros(head.cell_dx.shape, np.float32)
        src = other if other is not None else room
        ild, level = ears(src.X, src.sr, min(t, src.steps - 1), head.yaw) if hearing else (None, 0.0)
        if ild is not None:
            room.level_floor = level if room.level_floor is None else min(level, room.level_floor + 0.002)
            if level < room.level_floor + 1.0:  # nothing stands above the room's floor: no sound to place
                ild = None
            elif PRECEDENCE:
                # (02:07) the precedence effect: a sound's direction is read at its onset, before the walls' echoes
                # arrive and smear it (Litovsky et al. 1999); here, when the level rises a nat above its recent mean
                # (about half a second), and for the step after; between onsets the ears report no direction
                m = getattr(room, "level_mean", level)
                room.level_mean = m + 0.1 * (level - m)
                if level > m + 1.0:
                    room.onset_left = 2
                if getattr(room, "onset_left", 0) > 0:
                    room.onset_left -= 1
                else:
                    ild = None
        sal, snd, sc = head.salience(cm, ild)
        cmd = head.act(sal, snd)
        if reaff is not None:
            reaff.sent(cmd)
        if learn:
            if vision:
                head.calibrate(room.patches(t, head), cmd)
            head.bind_sound(sal, sc, level if ild is not None or hearing else None)
        if getattr(live, "pitches", None) is not None and not learn:
            live.pitches.append(head.pitch)  # (08:53) where the tilt sits during the tests
        src_all = room.sources(t)
        if src_all:  # (03:48) any labelled sound, of any class: the head turns to a knock or a phone as to a voice
            live.any_n += 1
            live.any_on += any(abs(wrap(az - head.yaw)) <= head.fovea for az, el in src_all)
        spk = room.speakers(t)
        if spk:
            sp += 1
            errs = [(abs(wrap(az - head.yaw)), abs(el - head.pitch)) for az, el in spk]
            on_y += any(e[0] <= head.fovea for e in errs)
            on_yp += any(e[0] <= head.fovea and e[1] <= head.fovea for e in errs)
    return sp, on_y, on_yp


if __name__ == "__main__":
    # (01:10) only recordings with a video (12 of the 168 are sound only)
    vids = {os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(D, "video_dev", "**", "*.mp4"), recursive=True)}
    stems = sorted({os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(D, "metadata_dev", "**", "*.csv"), recursive=True)} & vids)
    rng = np.random.default_rng(SEED)
    stems = [stems[i] for i in rng.permutation(len(stems))]
    n_test = int(E("N_TEST", 8))
    test_stems, train_stems = stems[:n_test], stems[n_test: n_test + int(E("N_TRAIN", 40))]
    say(f"{len(stems)} recordings; living in {len(train_stems)}, tested on {len(test_stems)}")

    def test(name, head, wrong_ears=False, **kw):
        tot = [0, 0, 0]
        live.any_n = live.any_on = 0
        live.pitches, live.selfm = [], []
        starts = [0.0, 120.0, 240.0][: int(E("STARTS", 1))]
        for st in test_stems:
            r0 = Room(st)
            other = Room(test_stems[(test_stems.index(st) + 1) % len(test_stems)]) if wrong_ears else None
            for y0 in starts:
                # (10:12) STARTS=3: each recording from three directions, each from the same head, so that one chaotic
                # trajectory does not decide the reading (two passes of nearly the same head differed by up to 0.2)
                hd = copy.deepcopy(head) if len(starts) > 1 else head
                if len(starts) > 1:
                    hd.yaw, hd.pitch, hd.v = y0, 0.0, np.zeros(2, np.float32)
                r = copy.copy(r0)
                r.level_floor = None
                res = live(hd, r, learn=False, other=other, **kw)
                tot = [a + b for a, b in zip(tot, res)]
        out = {"speech_steps": tot[0], "on_yaw": round(tot[1] / max(1, tot[0]), 3), "on_yaw_pitch": round(tot[2] / max(1, tot[0]), 3),
               "any_on_yaw": round(live.any_on / max(1, live.any_n), 3),
               "pitch_mean_abs": round(float(np.mean(np.abs(live.pitches))), 1) if live.pitches else None,
               "pitch_at_stop": round(float(np.mean(np.abs(live.pitches) > 55)), 3) if live.pitches else None}
        turn = head.M * 60.0 * head.gain * head.T_REF  # (05:00) the map read directly
        out["map_slope_yaw"] = round(float(np.polyfit(head.cell_dx.ravel(), turn[:, 0], 1)[0]), 2)
        out["map_r_yaw"] = round(float(np.corrcoef(turn[:, 0], head.cell_dx.ravel())[0, 1]), 2)
        if len(live.selfm) > 30:
            Sm = np.array(live.selfm)
            out["shift_slope"] = round(float(np.polyfit(Sm[:, 1], Sm[:, 0], 1)[0]), 2)
            out["shift_r"] = round(float(np.corrcoef(Sm[:, 0], Sm[:, 1])[0, 1]), 2) if Sm[:, 0].std() > 0 else 0.0
        say(name, out)
        return out

    res = {"seed": SEED, "precedence": PRECEDENCE, "bind": BIND, "starts": int(E("STARTS", 1))}
    h = CollicularHead(n_bands=NB, seed=SEED, babble=120.0)
    h.s_mean_rate = float(E("S_MEAN_RATE", 0.01))  # (06:57) the direction cells' usual activity over 5 s (0.01) or longer
    res["s_mean_rate"] = h.s_mean_rate
    h.babble_saccades = E("BABBLE_SACCADES", "0") == "1"  # (07:29) the page's head: turns and holds,
    h.fixation_hold = E("FIXATION", "0") == "1"  # and the fixation zone's hold
    res["babble_saccades"], res["fixation"] = h.babble_saccades, h.fixation_hold
    h.sound_horizon = E("SOUND_HORIZON", "0") == "1"  # (08:53) a sound with no height placed at the head's level
    res["sound_horizon"] = h.sound_horizon
    h.proprio = E("PROPRIO", "0") == "1"  # (09:51) the tilt's stop reports what was carried out
    res["proprio"] = h.proprio
    h.sound_yaw_only = E("SOUND_YAW_ONLY", "0") == "1"  # (11:46) a sound turns the neck only
    res["sound_yaw_only"] = h.sound_yaw_only
    h.sound_scaling = E("SOUND_SCALING", "0") == "1"  # (13:32) each site's sound weights held to one norm
    res["sound_scaling"] = h.sound_scaling
    h.ei_map = E("EI_MAP", "0") == "1"  # (15:05) the map's competition as an excitatory-inhibitory circuit
    h.saccadic = E("SACCADIC", "0") == "1"  # (2026-12-04 08:50) turns as saccades of the head (organic/orient.py act)
    h.motor_noise_cv = float(E("MOTOR_NOISE_CV", 0)) or None  # motor noise in proportion to the command
    res["saccadic"], res["motor_noise_cv"] = h.saccadic, h.motor_noise_cv
    if E("REAFF") == "1":  # (05:00) the honest eye in the real rooms
        from organic.orient import Reafference
        h.reaff = Reafference()
        h.calibrate_by_model = True
        res["reaff"] = True
    res["ei_map"] = h.ei_map
    if E("TEST_FROM"):
        # (11:46) read a kept head's tests again (after its life with ears), with the switches given here
        hb = pickle.load(open(f"out/bench/heads/{E('TEST_FROM')}_s{SEED}_both.pkl", "rb"))
        for k in ("sound_yaw_only", "sound_horizon", "proprio"):
            setattr(hb, k, getattr(h, k))
        res["test_from"] = E("TEST_FROM")
        res["both_trained_both"] = test("kept head; tested with both", copy.deepcopy(hb))
        res["both_trained_ears_only"] = test("kept head; tested with the camera dark", copy.deepcopy(hb), vision=False)
        res["ctl_ears_only_wrong"] = test("control: camera dark, ears from another recording", copy.deepcopy(hb), vision=False, wrong_ears=True)
        open("out/bench/orient_starss.jsonl", "a").write(json.dumps(res) + "\n")
        say("DONE")
        sys.exit(0)
    res["born_both"] = test("born, eyes and ears", copy.deepcopy(h))
    hv = copy.deepcopy(h)
    for st in train_stems:
        live(hv, Room(st), learn=True, hearing=False)
    tag = E("TAG", "")
    if tag:  # (10:12) the heads kept, so that their tests can be read again without living again
        os.makedirs("out/bench/heads", exist_ok=True)
        pickle.dump(hv, open(f"out/bench/heads/{tag}_s{SEED}_eyes.pkl", "wb"))
    res["eyes_trained_eyes"] = test("lived with eyes only; tested with eyes", copy.deepcopy(hv), hearing=False)
    hb = copy.deepcopy(hv)
    for st in train_stems:
        live(hb, Room(st), learn=True)
    if tag:
        pickle.dump(hb, open(f"out/bench/heads/{tag}_s{SEED}_both.pkl", "wb"))
    res["both_trained_both"] = test("lived with eyes and ears; tested with both", copy.deepcopy(hb))
    res["both_trained_ears_only"] = test("lived with eyes and ears; tested with the camera dark", copy.deepcopy(hb), vision=False)
    res["ctl_ears_only_wrong"] = test("control: camera dark, ears from another recording", copy.deepcopy(hb), vision=False, wrong_ears=True)
    open("out/bench/orient_starss.jsonl", "a").write(json.dumps(res) + "\n")
    say("DONE")
