"""The typical controller among prey, examined as the head is (2026-12-06 15:52; docs/RESEARCH_LADDER_PREY.md section 20).

The body of experiments/orient_baselines.py (the same eye in its orbit, the same slow neck following it, the right
gains and a perfect gaze-holding reflex, all given) in the room of organic/prey_room.py, with what an engineer would
use to tell where a sound is:

  still       nothing: the gaze stays level where it starts (what the room's rule of catching gives by chance)
  gcc         the delay between the two microphones (GCC-PHAT, Knapp & Carter 1976) turned into a bearing with the
              microphones' known spacing; the gaze stays level, since two microphones side by side tell no height
  oracle      the buzzing prey's true bearing from the simulator, the gaze level (what a perfect bearing is worth)
  oracle 2    its true bearing and height (the ceiling for this body among prey that buzz)

None of them sees: silent prey are caught by chance only. Examined as the head is (four rooms, two starts, TEST_MIN
each): prey caught a minute (held in the fovea in both axes for a second, within reach), the gaze within 15 degrees
of the buzzing prey's bearing, and its height error when the bearing is right.

    SEED=0 PREY_SOUNDING=0.5 .venv/bin/python experiments/orient_baselines_prey.py
"""
import json, os, sys, time

import numpy as np

os.environ.setdefault("MUJOCO_GL", "egl")
os.environ.setdefault("SIM_HEADLIGHT", "0")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from experiments.orient_baselines import Gcc  # noqa: E402
from organic.prey_room import PreyRoom  # noqa: E402

E = os.environ.get
SEED, DT, TEST_MIN, SHARE = int(E("SEED", 0)), 0.05, float(E("TEST_MIN", 2)), float(E("PREY_SOUNDING", 0.5))
ORBIT, EYE_ONLY, T_NECK = (26.0, 20.0), (15.0, 11.5), 0.6
T0 = time.time()


def say(*a):
    print(f"[{time.time() - T0:6.0f}s]", *a, flush=True)


def buzzing(room):
    p = [q for q in room.people_from_head() if q[2]]
    return p[0] if p else None


def test(name, estimate, res, wrong_ears=False):
    """`estimate(room, ears_room)` gives (bearing, height or None) of what is heard, from the head, or None."""
    c = {"talk": 0, "gaze": 0, "steps": 0, "caught": 0, "reach": 0.0, "hgt": [], "travel": 0.0}
    for j in range(4):
        for start in (0.0, 180.0):
            room = PreyRoom(seed=9_000 + 10 * SEED + j, H=144, W=264, sounding=SHARE)
            other = PreyRoom(seed=9_500 + 10 * SEED + j, H=144, W=264, sounding=SHARE) if wrong_ears else None
            room.two_looks = False
            neck, eye, vn, following, target, floor = np.array([start, 0.0]), np.zeros(2), np.zeros(2), [False, False], np.zeros(2), None
            for _ in range(int(TEST_MIN * 60 / DT)):
                room.set_head(float(neck[0]), float(neck[1]))
                room.step()
                src = room
                if other is not None:
                    other.two_looks = False
                    other.set_head(float(neck[0]), float(neck[1]))
                    other.step()
                    src = other
                _, level = src.ears()
                floor = level if floor is None else min(level, floor + 0.002)
                est = estimate(room, src) if level > floor + 1.0 else None
                if est is not None:
                    target[0] = float(np.clip(est[0], -ORBIT[0], ORBIT[0]))
                    if est[1] is not None:
                        target[1] = float(np.clip(est[1], -ORBIT[1], ORBIT[1]))
                for a in range(2):  # the eye: a saccade at 400 degrees a second inside its orbit; the neck follows it
                    eye[a] += float(np.clip(target[a] - eye[a], -400.0 * DT, 400.0 * DT))
                    if not following[a] and abs(eye[a]) > EYE_ONLY[a]:
                        following[a] = True
                    elif following[a] and abs(eye[a]) < EYE_ONLY[a] / 3.0:
                        following[a] = False
                    vn[a] = 0.7 * vn[a] + 0.3 * float(np.clip((eye[a] / T_NECK) if following[a] else 0.0, -60.0, 60.0))
                    turn = vn[a] * DT
                    if a == 0:
                        neck[0] = (neck[0] + turn + 180.0) % 360.0 - 180.0
                    else:
                        new = float(np.clip(neck[1] + turn, -40.0, 40.0))
                        turn, neck[1] = new - neck[1], new
                    eye[a] = float(np.clip(eye[a] - turn, -ORBIT[a], ORBIT[a]))  # the reflex holds the gaze exactly
                    target[a] = float(np.clip(target[a] - turn, -ORBIT[a], ORBIT[a]))
                c["travel"] += abs(float(vn[0])) * DT
                room.set_head(float(neck[0]), float(neck[1]))
                room.hunt(float(eye[0]), float(eye[1]))
                b = buzzing(room)
                c["steps"] += 1
                if b is not None:
                    c["talk"] += 1
                    if abs(b[0] - eye[0]) <= 15.0:
                        c["gaze"] += 1
                        c["hgt"].append(abs(b[1] - eye[1]))
            c["caught"] += room.caught
            c["reach"] += room.prey_seconds
            c["silent"] = c.get("silent", 0) + room.caught_silent
            c["sil_sum"], c["sil_n"] = c.get("sil_sum", 0.0) + room.silent_sum, c.get("sil_n", 0) + room.silent_n
    mins = c["steps"] * DT / 60
    res[name] = {"buzz_steps": c["talk"], "caught_per_min": round(c["caught"] / mins, 2), "caught_silent_per_min": round(c["silent"] / mins, 2), "prey_silent_share": round(c["sil_sum"] / max(1, c["sil_n"]), 2), "gaze_on_buzzing_prey": round(c["gaze"] / max(1, c["talk"]), 3),
                 "height_error_deg": round(float(np.mean(c["hgt"])), 1) if c["hgt"] else None, "prey_in_reach": round(c["reach"] / (c["steps"] * DT), 2),
                 "neck_travel_deg_min": round(c["travel"] / mins, 0)}
    say(name, res[name])


if __name__ == "__main__":
    res = {"seed": SEED, "sounding": SHARE}
    test("still: the gaze level where it starts", lambda room, src: None, res)
    g = Gcc()
    test("gcc-phat, gaze level", lambda room, src, g=g: (g.angle(src.last_ears), None), res)
    g2 = Gcc()
    test("gcc-phat: control, ears in another room", lambda room, src, g=g2: (g.angle(src.last_ears), None), res, wrong_ears=True)
    test("oracle: the buzzing prey's true bearing, gaze level", lambda room, src: (lambda b: None if b is None else (b[0], None))(buzzing(room)), res)
    test("oracle: its true bearing and height", lambda room, src: (lambda b: None if b is None else (b[0], b[1]))(buzzing(room)), res)
    os.makedirs("out/bench", exist_ok=True)
    open("out/bench/orient_baselines_prey.jsonl", "a").write(json.dumps(res) + "\n")
    say("DONE")
