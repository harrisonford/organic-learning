"""What the gap between the head and a typical controller is made of (2026-12-05 11:35; docs/EXPERIMENT_ORIENTING.md).

In the dark the classical controller has the talker in its gaze 0.38-0.49 of the talk time and the head 0.27-0.31
(the oracle: 0.66). The controller was given two things the head has to learn: where a sound is (from the
microphones' geometry) and a body that is right (true gains, a perfect reflex). Which of the two makes the
difference? A kept adult (experiments/orient_gaze.py, KEEP=1) is examined in the dark four ways, in the standard
examination's rooms:

  head        the head as it is: its own hearing, its own learned body
  ears->body  the classical hearing (cross-correlation of the microphones) driving the head's own learned body: the
              sound is put on the head's map where the classical estimate says, and the head's map, eye, neck and
              reflex do the rest
  map->ideal  the head's own learned hearing (the peak of its sound map) driving the ideal body of the baselines
  classical   the classical hearing driving the ideal body (as in experiments/orient_baselines.py)

    NAME=s0_adult SEED=0 .venv/bin/python experiments/orient_gap.py
"""
import json, os, pickle, sys, time

import numpy as np

os.environ.setdefault("MUJOCO_GL", "egl")
os.environ.setdefault("SIM_HEADLIGHT", "0")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from organic.sim_room import SimRoom, HEAD  # noqa: E402
from experiments.orient_baselines import Gcc, ORBIT, EYE_ONLY, T_NECK  # noqa: E402

E = os.environ.get
NAME, SEED, DT, TEST_MIN = E("NAME", "s0_adult"), int(E("SEED", 0)), 0.05, float(E("TEST_MIN", 2))
T0 = time.time()


def say(*a):
    print(f"[{time.time() - T0:6.0f}s]", *a, flush=True)


def load():
    h = pickle.load(open(f"out/heads/gaze_{NAME}.pkl", "rb"))
    h.eye.vision, h.eye.hearing = False, True
    h.neck_pitch, h.prev, h.vn, h.following, h.move = 0.0, None, np.zeros(2), False, None
    return h


def on_talker(room, gaze):
    who = room.talking_now
    if who < 0:
        return None
    v = np.array(room.pos[who]) - HEAD[:2]
    return abs((np.degrees(np.arctan2(v[1], v[0])) - gaze + 180.0) % 360.0 - 180.0) <= 15.0


def rooms():
    for j in range(4):
        for start in (0.0, 180.0):
            room = SimRoom(seed=9_000 + 10 * SEED + j, H=144, W=264)
            room.two_looks = False
            yield room, start


def with_head_body(classical_ears):
    talk = on = 0
    for room, start in rooms():
        h = load()
        h.neck_yaw = start
        if classical_ears:
            g, e = Gcc(), h.eye
            cols, (gx, gy) = e.cell_dx[0], e.grid

            def heard(change_map, ild, g=g, e=e, room=room):
                sal = np.zeros(e.n, np.float32)
                if ild is None:
                    return sal, np.zeros(e.n, np.float32), None
                rel = float(np.clip(g.angle(room.last_ears) - e.yaw, cols.min(), cols.max()))  # where that is in the eye's window
                snd = np.zeros((gy, gx), np.float32)
                snd[gy // 2 - 1: gy // 2 + 1] = np.exp(-0.5 * ((cols - rel) / (cols[1] - cols[0])) ** 2)
                return sal, snd.ravel(), np.ones(1, np.float32)
            e.salience = heard
        for _ in range(int(TEST_MIN * 60 / DT)):
            h.step(room, learn=False)
            r = on_talker(room, h.neck_yaw + h.eye.yaw)
            if r is not None:
                talk += 1
                on += r
    return round(on / max(1, talk), 3)


def with_ideal_body(head_ears):
    talk = on = 0
    for room, start in rooms():
        h, g = (load() if head_ears else None), Gcc()
        neck, eye, vn, following, target, floor = start, 0.0, 0.0, False, 0.0, None
        for _ in range(int(TEST_MIN * 60 / DT)):
            room.set_head(neck, 0.0)
            room.step()
            ild, level = room.ears()
            floor = level if floor is None else min(level, floor + 0.002)
            if level > floor + 1.0:
                if head_ears:
                    e = h.eye
                    e.yaw = eye
                    _, snd, s = e.salience(np.zeros(e.cell_dx.shape, np.float32), ild)
                    if s is not None and snd.max() > 0:
                        gx, gy = e.grid
                        target = float(np.clip(float(e.cell_dx[0][int(np.argmax(snd.reshape(gy, gx).max(0)))]) + eye, -ORBIT, ORBIT))
                else:
                    target = float(np.clip(g.angle(room.last_ears), -ORBIT, ORBIT))
            eye += float(np.clip(target - eye, -400.0 * DT, 400.0 * DT))
            if not following and abs(eye) > EYE_ONLY:
                following = True
            elif following and abs(eye) < EYE_ONLY / 3.0:
                following = False
            vn = 0.7 * vn + 0.3 * float(np.clip((eye / T_NECK) if following else 0.0, -60.0, 60.0))
            turn = vn * DT
            neck = (neck + turn + 180.0) % 360.0 - 180.0
            eye = float(np.clip(eye - turn, -ORBIT, ORBIT))
            target = float(np.clip(target - turn, -ORBIT, ORBIT))
            r = on_talker(room, neck + eye)
            if r is not None:
                talk += 1
                on += r
    return round(on / max(1, talk), 3)


if __name__ == "__main__":
    res = {"head": NAME, "seed": SEED}
    for k, f in (("head: its hearing, its body", lambda: with_head_body(False)), ("classical hearing, the head's body", lambda: with_head_body(True)),
                 ("the head's hearing, ideal body", lambda: with_ideal_body(True)), ("classical hearing, ideal body", lambda: with_ideal_body(False))):
        res[k] = f()
        say(k, res[k])
    os.makedirs("out/bench", exist_ok=True)
    open("out/bench/orient_gap.jsonl", "a").write(json.dumps(res) + "\n")
    say("DONE")
