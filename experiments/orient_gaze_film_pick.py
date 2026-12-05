"""Choosing what to film (2026-12-05 10:45; Kris: "prefiero que vean un video donde el performance es bueno").

A kept head is run without learning in several rooms it never lived in, from two starts, two minutes each, and the
stretch of WINDOW seconds with the highest share of talk time on the talker is found. With the camera dark the head's
course depends on the sound alone, which is the same whatever draws the room, so a stretch chosen here is the same
stretch in Isaac Sim's room. What is chosen is said in the film (a chosen stretch, beside the whole examination's
figure).

    .venv/bin/python experiments/orient_gaze_film_pick.py s0_adult dark 9000,9001,9002,9003
"""
import json, os, pickle, sys

import numpy as np

os.environ.setdefault("MUJOCO_GL", "egl")
os.environ.setdefault("SIM_HEADLIGHT", "0")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from organic.sim_room import SimRoom, HEAD  # noqa: E402

DT, WINDOW, RUN = 0.05, float(os.environ.get("WINDOW", 45)), float(os.environ.get("RUN", 120))


def flags(make_agent, cond, room_seed, start, Room=SimRoom):
    h = make_agent()
    h.neck_yaw = start
    room = Room(seed=room_seed, H=144, W=264)
    room.swap_ears = cond.startswith("swap")
    out = []
    for _ in range(int(RUN / DT)):
        h.step(room, learn=False)
        who = room.talking_now
        if who >= 0:
            v = np.array(room.pos[who]) - HEAD[:2]
            az = np.degrees(np.arctan2(v[1], v[0])) - (h.neck_yaw + h.eye.yaw)
            out.append((1, int(abs((az + 180) % 360 - 180) <= 15.0)))
        else:
            out.append((0, 0))
    return np.array(out)


def best_window(F):
    n = int(WINDOW / DT)
    c = np.cumsum(np.r_[[[0, 0]], F], 0)
    best = (-1.0, 0)
    for t in range(0, len(F) - n + 1, 20):
        talk, on = c[t + n] - c[t]
        if talk >= 0.5 * n:  # someone talks at least half of the stretch
            best = max(best, (on / talk, t))
    return {"share": round(float(best[0]), 3), "t0": round(best[1] * DT, 2), "whole_run": round(float(F[:, 1].sum() / max(1, F[:, 0].sum())), 3)}


def head_agent(name, cond):
    def make():
        h = pickle.load(open(f"out/heads/gaze_{name}.pkl", "rb"))
        h.eye.vision, h.eye.hearing = cond in ("both", "deaf", "swap_both"), cond != "deaf"
        h.neck_pitch, h.prev, h.vn, h.following, h.move = 0.0, None, np.zeros(2), False, None
        return h
    return make


if __name__ == "__main__":
    name, cond, rooms = sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3].split(",")]
    if name == "ctrl_gcc":
        from experiments.orient_gaze_film_agents import GccAgent
        make = GccAgent
    else:
        make = head_agent(name, cond)
    res = []
    for r in rooms:
        for start in (0.0, 180.0):
            b = best_window(flags(make, cond, r, start))
            res.append({"room": r, "start": start, **b})
            print(name, cond, res[-1], flush=True)
    os.makedirs("out/film", exist_ok=True)
    json.dump(res, open(f"out/film/pick_{name}_{cond}_{rooms[0]}.json", "w"))
