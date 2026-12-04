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


DELAY = int(float(E("DELAY_S", 5)) / DT)  # (03:55) the passive head's film and sound come this late


def pair_life(A, P, room, minutes, hearing, room_p=None):
    """The active head A moves the camera. The passive head P gets A's film and sounds DELAY_S seconds late (in step
    with each other) and learns by the same rules; its own commands, made from what it sees now, have nothing to do
    with how the camera was moving then. (As first built, 01:15, P got the film at once: being the same function of
    the same film, it issued nearly the active head's commands and was not passive.)"""
    # (2026-12-04 10:15) `room_p`: the passive head is in ANOTHER room, its camera carried by the active head's
    # movements. With the active head's own film, even 5 s late, the passive head was not passive: both heads answer the
    # same events by the same rules with the same latency, so the film's turns came just when the passive head sent its
    # own commands (with saccadic heads it learned its map and its ears almost as the active one did, 10:11). In another
    # room what it answers to and how its camera moves have nothing to do with each other; it still sees and hears
    # that room's people together.
    for h in (A, P):
        h.learning, h.vision, h.hearing = True, True, hearing
    floor, prevA, prevP, tape = None, None, None, []
    dx, dy = A.cell_dx.ravel(), A.cell_dy.ravel()

    def one(h, after, prev, ild, level, patches):
        if prev is None:
            cm = np.zeros(h.cell_dx.shape, np.float32)
        else:
            cm = h.reaff.change(lambda a, b: room.sample(after, a, b, smooth=True, mask=True), lambda a, b: room.sample(prev, a, b, smooth=True, mask=True), dx, dy, True).reshape(h.cell_dx.shape)
        sal, snd, sc = h.salience(cm, ild)
        cmd = h.act(sal, snd)
        h.reaff.sent(cmd)
        h.calibrate(patches, cmd)
        h.bind_sound(sal, sc, level if hearing else None)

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
        if room_p is not None:
            room_p.set_head(A.yaw, A.pitch)
            _, after_p = room_p.step()
            ild_p, level_p = room_p.ears() if hearing else (None, 0.0)
            if ild_p is not None:
                floor_p = level_p if getattr(pair_life, "floor_p", None) is None else min(level_p, pair_life.floor_p + 0.002)
                pair_life.floor_p = floor_p
                if level_p < floor_p + 1.0:
                    ild_p = None
            one(P, after_p, prevP, ild_p, level_p, None)
            prevP = after_p
        one(A, after, prevA, ild, level, P_)
        prevA = after
        if room_p is not None:
            continue
        tape.append((after, ild, level, P_))
        if len(tape) > DELAY:
            f, i2, l2, p2 = tape.pop(0)
            one(P, f, prevP, i2, l2, p2)
            prevP = f


def body_knowledge(h):
    turn = h.M * 60.0 * h.gain * h.T_REF
    return {"map_r_yaw": round(float(np.corrcoef(turn[:, 0], h.cell_dx.ravel())[0, 1]), 2), "map_slope_yaw": round(float(np.polyfit(h.cell_dx.ravel(), turn[:, 0], 1)[0]), 2),
            "map_r_pitch": round(float(np.corrcoef(turn[:, 1], h.cell_dy.ravel())[0, 1]), 2)}


def read(h):
    out = {"both": SELF.exam(h), "eyes": SELF.exam(h, hearing=False), "dark": SELF.exam(h, vision=False)}
    r = {"talker_in_front": {k: v["talker_in_front"] for k, v in out.items()}, **body_knowledge(h)}
    r["shift_slope"], r["shift_r"], r["change_left_over_raw"] = out["eyes"].get("shift_slope"), out["eyes"].get("shift_r"), out["eyes"].get("change_left_over_raw")
    k = [OS.sound_knowledge(h, 22_000 + 100 * SEED + j) for j in range(4)]  # (03:55) the sound's map read directly
    sd = [x["sound_map_side"] for x in k if x["sound_map_side"] is not None]
    r["sound_map_side"] = round(float(np.mean(sd)), 2) if sd else None
    return r


if __name__ == "__main__":
    A = OS.make_head()
    A.reaff = Reafference()
    A.calibrate_by_model = True  # (03:55) the map taught through the forward model, as since 01:50
    P = copy.deepcopy(A)
    P.rng = np.random.default_rng(SEED + 7)  # its own noise and babble, or it would issue the active head's commands
    res = {"seed": SEED, "born": read(A)}
    say("born", res["born"])
    other = E("YOKE", "delay") == "room"  # (10:15) the passive head in another room, carried by the active head's movements
    res["yoke"] = "another room" if other else f"same film {E('DELAY_S', 5)} s late"
    pair_life(A, P, SimRoom(seed=SEED), 30, hearing=False, room_p=SimRoom(seed=SEED + 500) if other else None)
    pair_life.floor_p = None
    pair_life(A, P, SimRoom(seed=SEED + 1), 30, hearing=True, room_p=SimRoom(seed=SEED + 501) if other else None)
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
