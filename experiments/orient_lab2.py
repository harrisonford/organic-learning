"""Does orienting emerge, take in a new sense, survive a lost one and adapt to a changed one? The second design
(2026-12-02 22:25; organic/orient.py CollicularHead: a retinotopic map calibrated by reafference from babbling, sound tied
to it by co-occurrence). Same world and phases as experiments/orient_lab.py, but the panorama has a still texture (the
reafference needs a scene with structure), and the map's calibration is reported (how well each site's command matches
the turn that brings it to the centre).

The world: a 360 x 120 degree panorama around the head, still, and one target at a time: a bright blob that wanders and
flickers (it changes by itself) and, when SOUND, talks in bursts; after 4-8 s it is gone and another appears anywhere
around. Its sound reaches two ears as a level difference per band that grows with frequency and with how far to the
side it is (a head's shadow; front and back give the same difference). The head (organic/orient.py) learns from what
lands in its fovea; nothing tells it where the target is.

Phases (each test with learning off, over TEST targets):
  random    the head as born, its own movement only
  reflex    a hand-written reflex (turn toward the strongest change in view): the innate ceiling, for reference
  shuffled  learned with the teaching signal taken from another moment (control: no contingency, no orienting)
  vision    learned with the eyes only (VISION_MIN minutes); tested with the eyes
  sound     the vision brain goes on learning with sound added (SOUND_MIN); tested with both, and with the eyes dark
  sound_ctl as `sound`, but the sound comes from a random place, not the target (control: a sense that tells nothing)
  swap      the sound brain with its ears swapped: tested at once, then after RELEARN_MIN with both senses
  gain      the sound brain with its neck twice as strong: tested at once, then after RELEARN_MIN
Measured: the share of targets brought into the fovea within 3 s, the median time to bring them, the share of time
on target, and the first turn's direction (toward the target's side or away).

    SEED=0 python experiments/orient_lab2.py
"""
import json, os, sys, time
import numpy as np
sys.path.insert(0, os.getcwd())
from organic.orient import CollicularHead as _Head  # noqa: E402


def OrientingHead(*a, **k):
    """(2026-12-03 04:14) BABBLE_SACCADES=1: babbling as turns and holds (organic/orient.py)"""
    h = _Head(*a, **k)
    h.babble_saccades = os.environ.get("BABBLE_SACCADES", "0") == "1"
    h.fixation_hold = os.environ.get("FIXATION", "0") == "1"  # (05:09) the fovea's pool holds the gaze
    h.s_mean_rate = float(os.environ.get("S_MEAN_RATE", 0.01))  # (08:00) the direction cells' usual activity over 5 s or longer
    h.sound_horizon = os.environ.get("SOUND_HORIZON", "0") == "1"  # (08:53) a sound with no height placed at the head's level
    h.proprio = os.environ.get("PROPRIO", "0") == "1"  # (09:51) the tilt's stop reports what was carried out
    h.sound_yaw_only = os.environ.get("SOUND_YAW_ONLY", "0") == "1"  # (11:46) a sound turns the neck only
    h.sound_scaling = os.environ.get("SOUND_SCALING", "0") == "1"  # (13:32) each site's sound weights held to one norm
    h.ei_map = os.environ.get("EI_MAP", "0") == "1"  # (15:05) the map's competition as an excitatory-inhibitory circuit
    return h

E = os.environ.get
SEED = int(E("SEED", 0))
BABBLE = float(E("BABBLE", 120))  # (22:52) spontaneous turns up to this speed (degrees a second); 40 calibrated the map too slowly
VISION_MIN, SOUND_MIN, RELEARN_MIN, TEST = float(E("VISION_MIN", 20)), float(E("SOUND_MIN", 20)), float(E("RELEARN_MIN", 10)), int(E("TEST", 60))
DT, NB = 0.05, 16
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
A_BAND = np.linspace(0.2, 2.0, NB).astype(np.float32)  # the head's shadow grows with frequency


def wrap(a):
    return (a + 180.0) % 360.0 - 180.0


class World:
    def __init__(self, seed, sound=False, sound_random=False):
        self.r = np.random.default_rng(seed)
        self.sound, self.sound_random = sound, sound_random
        # a still texture around the head: smooth random light, 2 degrees a pixel, 360 x 160 degrees
        tex = self.r.normal(0, 1, (80, 180))
        k = np.exp(-np.arange(-6, 7) ** 2 / 8.0)
        tex = np.apply_along_axis(lambda r: np.convolve(np.concatenate([r[-6:], r, r[:6]]), k, "valid"), 1, tex)
        tex = np.apply_along_axis(lambda c: np.convolve(np.pad(c, 6, mode="edge"), k, "valid"), 0, tex)
        self.tex = (tex - tex.mean()) / tex.std()
        self.new_target()

    def patches(self, head):
        """Each site's content: the texture's light at 25 points around the site's place in the world, less their
        mean, at unit length."""
        out = []
        for oy in (-4, -2, 0, 2, 4):
            for op in (-4, -2, 0, 2, 4):
                wy = (wrap(head.yaw + head.cell_dx + oy) + 180) / 2.0
                wp = (np.clip(head.pitch + head.cell_dy + op, -79, 79) + 80) / 2.0
                out.append(self.tex[np.clip(wp.astype(int), 0, 79), np.clip(wy.astype(int), 0, 179)])
        P = np.stack(out, -1).reshape(-1, 25).astype(np.float32)
        P = P - P.mean(1, keepdims=True)
        return P / (np.linalg.norm(P, axis=1, keepdims=True) + 1e-8)

    def new_target(self):
        self.ty, self.tp = float(self.r.uniform(-180, 180)), float(self.r.uniform(-40, 40))
        self.vel = self.r.normal(0, 15, 2)
        self.life, self.age = float(self.r.uniform(4, 8)), 0.0
        self.amp_prev = self.amp = 1.0
        self.talk, self.talk_left = False, 0.0
        self.fake_y = float(self.r.uniform(-180, 180))
        self.prev_pos = (self.ty, self.tp)

    def step(self):
        """Advances the world by one step; True when a new target has just appeared."""
        self.prev_pos, self.amp_prev = (self.ty, self.tp), self.amp
        self.age += DT
        if self.age > self.life:
            self.new_target()
            return True
        self.vel += self.r.normal(0, 4, 2)
        self.vel = np.clip(self.vel, -30, 30)
        self.ty = wrap(self.ty + self.vel[0] * DT)
        self.tp = float(np.clip(self.tp + self.vel[1] * DT, -45, 45))
        self.amp = 1.0 + 0.5 * np.sin(self.age * 2 * np.pi * 3.0)  # it flickers: it changes even when still
        if self.talk_left <= 0:
            self.talk = (not self.talk) if self.r.random() < 0.5 else self.talk
            self.talk_left = float(self.r.uniform(0.8, 2.0))
        self.talk_left -= DT
        return False

    def change_map(self, head, noise=0.02):
        """Independent change at each periphery cell: the target's light now less what it was, both read at the cell's
        place in the world (the head's own movement explains nothing away and adds nothing)."""
        wy = wrap(head.yaw + head.cell_dx)
        wp = head.pitch + head.cell_dy
        def light(pos, amp):
            dy = wrap(wy - pos[0]); dp = wp - pos[1]
            return amp * np.exp(-(dy ** 2 + dp ** 2) / (2 * 6.0 ** 2))
        c = np.abs(light((self.ty, self.tp), self.amp) - light(self.prev_pos, self.amp_prev))
        return c + noise * np.abs(self.r.normal(0, 1, c.shape))

    def ild(self, head):
        """The bands' level differences between the ears while the target talks (None in silence)."""
        if not (self.sound and self.talk):
            return None
        src = self.fake_y if self.sound_random else self.ty
        rel = np.radians(wrap(src - head.yaw))
        return A_BAND * np.sin(rel) + self.r.normal(0, 0.15, NB).astype(np.float32)


def fovea_reward(head, cm):
    inside = (np.abs(head.cell_dx) <= head.fovea) & (np.abs(head.cell_dy) <= head.fovea)
    return float(cm[inside].sum())


def run(head, world, minutes, learn=True, reflex=False, shuffle=False, vision_view=True):
    """Lives `minutes` of the world. Returns per-target records: acquired within 3 s, time to acquire, share on target,
    first turn toward the target's side."""
    steps = int(minutes * 60 / DT)
    head.learning = learn
    recs, cur = [], None
    for i in range(steps):
        new = world.step()
        if new or cur is None:
            if cur is not None:
                recs.append(cur)
            cur = {"t": 0.0, "acq": None, "acq_yaw": None, "on": 0, "n": 0, "first": None, "side": np.sign(wrap(world.ty - head.yaw))}
        head.vision = vision_view
        cm = world.change_map(head)
        if reflex:
            c = cm if vision_view else np.zeros_like(cm)
            k = np.unravel_index(int(np.argmax(c)), c.shape)
            dx, dy = head.cell_dx[k], head.cell_dy[k]
            cmd = np.array([dx, dy]) / 30.0
            head.v = 0.7 * head.v + 0.3 * cmd * 60.0 * head.gain
            head.yaw = wrap(head.yaw + head.v[0] * DT)
            head.pitch = float(np.clip(head.pitch + head.v[1] * DT, -60, 60))
        else:
            sal, snd, sc = head.salience(cm, world.ild(head))
            cmd = head.act(sal, snd)
            if learn:
                head.calibrate(world.patches(head), cmd)
                head.bind_sound(sal, sc)
        err_y, err_p = wrap(world.ty - head.yaw), world.tp - head.pitch
        on = abs(err_y) <= head.fovea and abs(err_p) <= head.fovea
        cur["t"] += DT
        cur["n"] += 1
        cur["on"] += on
        if on and cur["acq"] is None:
            cur["acq"] = cur["t"]
        if abs(err_y) <= head.fovea and cur["acq_yaw"] is None:  # (22:46) sound tells the side, not the height
            cur["acq_yaw"] = cur["t"]
        if cur["first"] is None and abs(head.v[0]) > 10:
            cur["first"] = float(np.sign(head.v[0]) == cur["side"])
            cur["rt"] = cur["t"]  # (14:10) the latency of the first turn after a new target appears
    return recs


def calibration(head, T=0.3):
    """How well each site's command, held for T s (the map's T_REF), would bring it to the centre: the correlation of the commands'
    turns with the sites' offsets (yaw, pitch)."""
    turn = head.M * 60.0 * head.gain * T
    cx = float(np.corrcoef(turn[:, 0], head.cell_dx.ravel())[0, 1])
    cy = float(np.corrcoef(turn[:, 1], head.cell_dy.ravel())[0, 1])
    slope = float(np.polyfit(head.cell_dx.ravel(), turn[:, 0], 1)[0])
    return round(cx, 3), round(cy, 3), round(slope, 2)


def summary(recs):
    acq = [r["acq"] is not None and r["acq"] <= 3.0 for r in recs]
    times = [r["acq"] for r in recs if r["acq"] is not None]
    first = [r["first"] for r in recs if r["first"] is not None]
    acq_yaw = [r.get("acq_yaw") is not None and r["acq_yaw"] <= 3.0 for r in recs]
    return {"targets": len(recs), "acquired_3s": round(float(np.mean(acq)), 3), "turned_to_3s": round(float(np.mean(acq_yaw)), 3), "median_time": round(float(np.median(times)), 2) if times else None,
            "on_target": round(float(np.mean([r["on"] / max(1, r["n"]) for r in recs])), 3), "first_turn_toward": round(float(np.mean(first)), 3) if first else None,
            "median_rt": round(float(np.median([r["rt"] for r in recs if r.get("rt") is not None and r["first"]])), 2) if any(r.get("rt") is not None and r["first"] for r in recs) else None}


test_min = TEST * 6 / 60  # about TEST targets (6 s each)
out = {"seed": SEED, "babble_saccades": os.environ.get("BABBLE_SACCADES", "0") == "1", "fixation": os.environ.get("FIXATION", "0") == "1", "s_mean_rate": float(os.environ.get("S_MEAN_RATE", 0.01)), "sound_horizon": os.environ.get("SOUND_HORIZON", "0") == "1", "proprio": os.environ.get("PROPRIO", "0") == "1", "sound_yaw_only": os.environ.get("SOUND_YAW_ONLY", "0") == "1", "sound_scaling": os.environ.get("SOUND_SCALING", "0") == "1", "ei_map": os.environ.get("EI_MAP", "0") == "1"}


def test(name, head, sound, vision=True, sound_random=False):
    w = World(SEED + 1000 + len(out), sound=sound, sound_random=sound_random)
    s = summary(run(head, w, test_min, learn=False, vision_view=vision))
    out[name] = s
    say(name, s)


import copy
h0 = OrientingHead(n_bands=NB, seed=SEED, babble=BABBLE)
h0.hearing = False
test("born", h0, sound=False)
out["born_calibration"] = calibration(h0)
hr = OrientingHead(n_bands=NB, seed=SEED, babble=BABBLE)
w = World(SEED + 999)
s = summary(run(hr, w, test_min, learn=False, reflex=True))
out["reflex"] = s
say("reflex", s)
# eyes only: babbling and looking, the map calibrating
hv = OrientingHead(n_bands=NB, seed=SEED, babble=BABBLE)
hv.hearing = False
curve = []
wv = World(SEED + 2)
for blk in range(int(VISION_MIN // 5)):
    run(hv, wv, 5.0, learn=True)
    curve.append(summary(run(copy.deepcopy(hv), World(SEED + 600 + blk), 2.0, learn=False))["on_target"])
out["vision_curve_on_target"] = curve
out["vision_calibration"] = calibration(hv)
say("vision: on target by 5-minute block", curve, "calibration (r yaw, r pitch, slope)", out["vision_calibration"])
test("vision", hv, sound=False)
hv.hearing = True
test("vision_brain_ears_only", hv, sound=True, vision=False)
# sound added
hsd = copy.deepcopy(hv)
hsd.hearing = True
run(hsd, World(SEED + 3, sound=True), SOUND_MIN, learn=True)
test("sound_both", hsd, sound=True)
test("sound_ears_only", hsd, sound=True, vision=False)
# control: sound that tells nothing
hc = copy.deepcopy(hv)
hc.hearing = True
run(hc, World(SEED + 4, sound=True, sound_random=True), SOUND_MIN, learn=True)
test("sound_ctl_ears_only", hc, sound=True, vision=False)
# ears swapped
hw = copy.deepcopy(hsd)
hw.swap_ears = True
test("swap_at_once_ears_only", hw, sound=True, vision=False)
run(hw, World(SEED + 5, sound=True), RELEARN_MIN, learn=True)
test("swap_relearned_ears_only", hw, sound=True, vision=False)
# a stronger neck
hg = copy.deepcopy(hsd)
hg.gain = 2.0
test("gain_at_once", hg, sound=True)
out["gain_at_once_calibration"] = calibration(hg)
run(hg, World(SEED + 6, sound=True), RELEARN_MIN, learn=True)
test("gain_relearned", hg, sound=True)
out["gain_relearned_calibration"] = calibration(hg)
os.makedirs("out/bench", exist_ok=True)
open("out/bench/orient_lab2.jsonl", "a").write(json.dumps(out) + "\n")
say("DONE")
