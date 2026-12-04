"""Active against passive experience (2026-12-04 01:15; the external review's priority 2, after Held & Hein 1963:
kittens that moved themselves learned visually guided behaviour, yoked kittens carried through the same scenes did
not; organic/sim_room.py).

Two heads born alike. The active one moves the camera. The passive one gets the same film and the same sounds, frame
for frame (the camera's, as the active head turns it), and goes on issuing its own commands, which move nothing. Both
learn all the while by the same rules (the motor map from the view's shifts and their own commands, the forward model
of their own movement from the slip left, the sound's map from sight). After 30 minutes with eyes and 30 with eyes and
ears, each takes control alone in rooms never lived in (learning off): the talker in front with both senses, with
eyes, in the dark; and what each learned of its body: the motor map's calibration (correlation and slope of each
site's turn with its place), the forward model's predicted shift against the true turn. Then both live 20 minutes
more, each moving its own camera, and are examined again (does the passive one catch up once it acts?).

    SEED=0 python experiments/orient_passive.py
"""
import copy, json, os, sys, time
import numpy as np
os.environ.setdefault("MUJOCO_GL", "egl")
sys.path.insert(0, os.getcwd())
from organic.orient import Reafference  # noqa: E402
from organic.sim_room import SimRoom, DT  # noqa: E402
import experiments.orient_sim as OS  # noqa: E402
import experiments.orient_self as SELF  # noqa: E402

E = os.environ.get
SEED = int(E("SEED", 0))
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731


def pair_life(A, P, room, minutes, hearing):
    """The active head A moves the camera; the passive head P gets A's film and sounds and learns by the same rules."""
    for h in (A, P):
        h.learning, h.vision, h.hearing = True, True, hearing
    floor, prev = None, None
    dx, dy = A.cell_dx.ravel(), A.cell_dy.ravel()
    for _ in range(int(minutes * 60 / DT)):
        room.set_head(A.yaw, A.pitch)
        _, after = room.step()
        ild, level = room.ears() if hearing else (None, 0.0)
        if ild is not None:
            floor = level if floor is None else min(level, floor + 0.002)
            if level < floor + 1.0:
                ild = None
        P_ = np.stack([room.sample(after, dx + ox, dy + oy) for ox in (-4, -2, 0, 2, 4) for oy in (-4, -2, 0, 2, 4)], -1)
        P_ = P_ - P_.mean(1, keepdims=True)
        P_ = P_ / (np.linalg.norm(P_, axis=1, keepdims=True) + 1e-8)
        for h in (A, P):
            if prev is None:
                cm = np.zeros(h.cell_dx.shape, np.float32)
            else:
                cm = h.reaff.change(lambda a, b: room.sample(after, a, b, smooth=True, mask=True), lambda a, b: room.sample(prev, a, b, smooth=True, mask=True), dx, dy, True).reshape(h.cell_dx.shape)
            sal, snd, sc = h.salience(cm, ild)
            cmd = h.act(sal, snd)  # the passive head's turn changes only where it believes it looks
            h.reaff.sent(cmd)
            h.calibrate(P_, cmd)
            h.bind_sound(sal, sc, level if hearing else None)
        prev = after


def body_knowledge(h):
    turn = h.M * 60.0 * h.gain * h.T_REF
    return {"map_r_yaw": round(float(np.corrcoef(turn[:, 0], h.cell_dx.ravel())[0, 1]), 2), "map_slope_yaw": round(float(np.polyfit(h.cell_dx.ravel(), turn[:, 0], 1)[0]), 2),
            "map_r_pitch": round(float(np.corrcoef(turn[:, 1], h.cell_dy.ravel())[0, 1]), 2)}


def read(h):
    out = {"both": SELF.exam(h), "eyes": SELF.exam(h, hearing=False), "dark": SELF.exam(h, vision=False)}
    r = {"talker_in_front": {k: v["talker_in_front"] for k, v in out.items()}, **body_knowledge(h)}
    r["shift_slope"], r["shift_r"], r["change_left_over_raw"] = out["eyes"].get("shift_slope"), out["eyes"].get("shift_r"), out["eyes"].get("change_left_over_raw")
    return r


if __name__ == "__main__":
    A = OS.make_head()
    A.reaff = Reafference()
    P = copy.deepcopy(A)
    P.rng = np.random.default_rng(SEED + 7)  # its own noise and babble, or it would issue the active head's commands
    res = {"seed": SEED, "born": read(A)}
    say("born", res["born"])
    pair_life(A, P, SimRoom(seed=SEED), 30, hearing=False)
    pair_life(A, P, SimRoom(seed=SEED + 1), 30, hearing=True)
    for name, h in (("active", A), ("passive", P)):
        res[name] = read(h)
        say(name, res[name])
    for name, h in (("active, 20 min more", A), ("passive, 20 min acting", P)):
        hc = copy.deepcopy(h)
        hc.yaw, hc.pitch, hc.v = 0.0, 0.0, np.zeros(2, np.float32)
        OS.live(hc, SimRoom(seed=SEED + 2), 20, learn=True)
        res[name] = read(hc)
        say(name, res[name])
    open("out/bench/orient_passive.jsonl", "a").write(json.dumps(res) + "\n")
    say("DONE")
