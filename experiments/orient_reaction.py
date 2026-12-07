"""How fast the head reacts: from the moment someone begins to talk to its gaze on them (2026-12-07).

Kris, 2026-12-07: the paper of the first stage is to say what the head can do, its capacities of reaction among
them. Nothing so far measured time: the examinations count the share of talk time with the gaze on the talker.
Here a kept adult is examined in the standard examination's rooms (learning off), and for each onset of talk (a
person begins after at least half a second in which nobody talked, or the talker changes) two times are read:
  first    seconds to the first saccade the map calls after the onset
  arrive   seconds until the gaze (neck plus eye) is within 15 degrees of that talker's bearing, while they still
           talk (an onset is "not reached" if the talker stops or changes first, or after 5 seconds)
Onsets where the gaze is already within 15 degrees are counted apart (nothing to do).
Conditions: both senses; camera dark; camera dark with the ears in another room (the control: what arrives by chance).

    .venv/bin/python experiments/orient_reaction.py std4_s10 10
"""
import copy, json, os, pickle, sys

os.environ.setdefault("MUJOCO_GL", "egl"); os.environ.setdefault("SIM_HEADLIGHT", "0"); os.environ["JOINT"] = "1"; os.environ["HEAD_CENTRED"] = "1"
sys.path.insert(0, ".")
import numpy as np
import experiments.orient_gaze as G

name, seed = sys.argv[1], int(sys.argv[2])
G.SEED = seed
DT, MIN = 0.05, float(os.environ.get("TEST_MIN", 2))
H = pickle.load(open(f"out/heads/gaze_{name}_adult.pkl", "rb"))
OUT = os.environ.get("REACTION_OUT", "out/bench/orient_reaction.jsonl")


def run(vision, wrong_ears):
    first, arrive, already, missed, onsets = [], [], 0, 0, 0
    for j in range(4):
        for start in (0.0, 180.0):
            hd = copy.deepcopy(H)
            hd.eye.vision, hd.eye.hearing = vision, True
            hd.neck_yaw, hd.prev, hd.eye.sac_count, hd.neck_moves = start, None, 0, 0
            room = G.Room(9_000 + 10 * seed + j)
            other = G.Room(9_500 + 10 * seed + j, ears_only=True) if wrong_ears else None
            prev, quiet, cur = -1, 0.0, None  # cur: [talker, age, first seen, sac count at onset]
            for _ in range(int(MIN * 60 / DT)):
                hd.step(room, learn=False, ears_from=other)
                who = getattr(room, "talking_now", -1)
                P = room.people_from_head()
                if who >= 0 and who != prev and (prev < 0 and quiet >= 0.5 or prev >= 0):
                    if cur is not None:
                        missed += 1
                    onsets += 1
                    if abs(P[who][0] - hd.eye.yaw) <= 15.0:
                        already += 1; cur = None
                    else:
                        cur = [who, 0.0, None, getattr(hd.eye, "sac_count", 0)]
                elif cur is not None:
                    cur[1] += DT
                    if who != cur[0] or cur[1] > 5.0:
                        missed += 1; cur = None
                    else:
                        if cur[2] is None and getattr(hd.eye, "sac_count", 0) > cur[3]:
                            cur[2] = cur[1]; first.append(cur[1])
                        if abs(P[who][0] - hd.eye.yaw) <= 15.0:
                            arrive.append(cur[1]); cur = None
                quiet = 0.0 if who >= 0 else quiet + DT
                prev = who
    q = lambda v, p: round(float(np.percentile(v, p)), 2) if v else None
    return {"onsets": onsets, "already on the talker": already, "reached": len(arrive), "not reached": missed,
            "share reached of those to reach": round(len(arrive) / max(1, len(arrive) + missed), 3),
            "first saccade, s (quartiles)": [q(first, 25), q(first, 50), q(first, 75)],
            "arrival, s (quartiles)": [q(arrive, 25), q(arrive, 50), q(arrive, 75)],
            "reached within 1 s / 2 s, share of those to reach": [round(sum(a <= 1.0 for a in arrive) / max(1, len(arrive) + missed), 3), round(sum(a <= 2.0 for a in arrive) / max(1, len(arrive) + missed), 3)]}


for label, vision, wrong in (("both senses", True, False), ("camera dark", False, False), ("camera dark, ears in another room", False, True)):
    out = {"adult": name, "condition": label, **run(vision, wrong)}
    print(json.dumps(out), flush=True)
    open(OUT, "a").write(json.dumps(out) + "\n")
print("DONE", flush=True)
