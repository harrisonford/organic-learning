"""The classical controller's reaction times, read as the head's are (2026-12-07; experiments/orient_reaction.py).

The same rooms, onsets and measure; the controller of experiments/orient_baselines.py (the microphones' delay by
cross-correlation, an ideal body with the right gains and a perfect reflex). It has no saccades: its eye goes toward
where the sound is put at up to 400 degrees a second, so `first` here is the first step after an onset on which the
eye moves more than 3 degrees. Conditions: camera dark (its only mode), and the ears in another room.

    .venv/bin/python experiments/orient_reaction_classical.py 10
"""
import json, os, sys

os.environ.setdefault("MUJOCO_GL", "egl"); os.environ.setdefault("SIM_HEADLIGHT", "0")
sys.path.insert(0, ".")
import numpy as np
from organic.sim_room import SimRoom
from experiments.orient_baselines import Gcc, ORBIT, EYE_ONLY, T_NECK, talker_from_head

seed = int(sys.argv[1])
DT, MIN = 0.05, float(os.environ.get("TEST_MIN", 2))
OUT = os.environ.get("REACTION_OUT", "out/bench/orient_reaction.jsonl")


def run(wrong_ears):
    first, arrive, already, missed, onsets = [], [], 0, 0, 0
    for j in range(4):
        for start in (0.0, 180.0):
            g = Gcc()
            room = SimRoom(seed=9_000 + 10 * seed + j, H=144, W=264)
            other = SimRoom(seed=9_500 + 10 * seed + j, H=144, W=264) if wrong_ears else None
            room.two_looks = False
            neck, eye, vn, following, target, floor = start, 0.0, 0.0, False, 0.0, None
            prev, quiet, cur = -1, 0.0, None
            for _ in range(int(MIN * 60 / DT)):
                room.set_head(neck, 0.0); room.step()
                src = room
                if other is not None:
                    other.two_looks = False; other.set_head(neck, 0.0); other.step(); src = other
                _, level = src.ears()
                floor = level if floor is None else min(level, floor + 0.002)
                est = g.angle(src.last_ears) if level > floor + 1.0 else None
                if est is not None:
                    target = float(np.clip(est, -ORBIT, ORBIT))
                d_eye = float(np.clip(target - eye, -400.0 * DT, 400.0 * DT))
                eye += d_eye
                if not following and abs(eye) > EYE_ONLY:
                    following = True
                elif following and abs(eye) < EYE_ONLY / 3.0:
                    following = False
                vn = 0.7 * vn + 0.3 * float(np.clip((eye / T_NECK) if following else 0.0, -60.0, 60.0))
                turn = vn * DT
                neck = (neck + turn + 180.0) % 360.0 - 180.0
                eye = float(np.clip(eye - turn, -ORBIT, ORBIT))
                target = float(np.clip(target - turn, -ORBIT, ORBIT))
                who = room.talking_now
                az = talker_from_head(room, neck)
                on = az is not None and abs(az - eye) <= 15.0
                if who >= 0 and who != prev and (prev < 0 and quiet >= 0.5 or prev >= 0):
                    if cur is not None:
                        missed += 1
                    onsets += 1
                    if on:
                        already += 1; cur = None
                    else:
                        cur = [who, 0.0, None]
                elif cur is not None:
                    cur[1] += DT
                    if who != cur[0] or cur[1] > 5.0:
                        missed += 1; cur = None
                    else:
                        if cur[2] is None and abs(d_eye) > 3.0:
                            cur[2] = cur[1]; first.append(cur[1])
                        if on:
                            arrive.append(cur[1]); cur = None
                quiet = 0.0 if who >= 0 else quiet + DT
                prev = who
    q = lambda v, p: round(float(np.percentile(v, p)), 2) if v else None
    return {"onsets": onsets, "already on the talker": already, "reached": len(arrive), "not reached": missed,
            "share reached of those to reach": round(len(arrive) / max(1, len(arrive) + missed), 3),
            "first saccade, s (quartiles)": [q(first, 25), q(first, 50), q(first, 75)],
            "arrival, s (quartiles)": [q(arrive, 25), q(arrive, 50), q(arrive, 75)],
            "reached within 1 s / 2 s, share of those to reach": [round(sum(a <= 1.0 for a in arrive) / max(1, len(arrive) + missed), 3), round(sum(a <= 2.0 for a in arrive) / max(1, len(arrive) + missed), 3)]}


for label, wrong in (("camera dark", False), ("camera dark, ears in another room", True)):
    out = {"adult": f"classical controller, rooms of s{seed}", "condition": label, **run(wrong)}
    print(json.dumps(out), flush=True)
    open(OUT, "a").write(json.dumps(out) + "\n")
print("DONE", flush=True)
