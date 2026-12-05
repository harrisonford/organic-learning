"""Does the person's head get out of the state its lost lives fell into? (2026-12-05 05:00; docs/EXPERIMENT_ORIENTING.md)

A life's course is chaotic: a head with a change lives another life from its first minute, so "seed 5 lived this time"
says nothing of the change. Here every head is *put* into the state, and what it does next is read. The state (read
in seeds 0, 2 and 5): the neck at its tilt's stop, 40 degrees up, under the room's plain ceiling; the eye at the corner
of its orbit (26 aside, 20 up); the reflex nil (its model's weights zero).

Each head lives PRE_MIN minutes with eyes alone, is put into the state, and lives TRAP_MIN more. Read: seconds until
the neck first leaves the stop (tilt under 30 degrees), the share of the time at the stop and with the neck moving,
and the reflex's strength for a steady pan (1 = the whole turn) at the end.

    SEEDS=0,1,2,3,4,5 NECK_LAT=0.2 EYE_FREE=1 FIELD=5 .venv/bin/python experiments/orient_gaze_escape.py
"""
import json, os, sys, time

import numpy as np

os.environ.setdefault("MUJOCO_GL", "egl")
os.environ.setdefault("SIM_HEADLIGHT", "0")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from organic.sim_room import SimRoom  # noqa: E402
from organic.gaze_head import GazeHead  # noqa: E402

E = os.environ.get
DT, PRE_MIN, TRAP_MIN = 0.05, float(E("PRE_MIN", 2)), float(E("TRAP_MIN", 8))
T0 = time.time()


def steady(h):
    return float(h.re_n.F[0, 0::2].sum() / (60.0 * h.neck_gain * DT))


if __name__ == "__main__":
    out = {"neck_latency": float(E("NECK_LAT", 0)), "eye_free": E("EYE_FREE", "1") == "1", "field": E("FIELD"), "feel_turn": E("FEEL_TURN", "1") == "1",
           "pre_min": PRE_MIN, "trap_min": TRAP_MIN, "lives": []}
    for seed in [int(x) for x in E("SEEDS", "0,1,2,3,4,5").split(",")]:
        h = GazeHead(seed=seed, head_centred=False)
        h.follow, h.feel_turn = "smooth", out["feel_turn"]
        h.neck_latency, h.eye_free = out["neck_latency"], out["eye_free"]
        if E("FIELD"):
            h.reflex_by_elevation(int(E("FIELD")))
        h.eye.vision, h.eye.hearing = True, False
        room = SimRoom(seed=seed, H=144, W=264)
        for _ in range(int(PRE_MIN * 60 / DT)):
            h.step(room, learn=True)
        before = steady(h)
        h.neck_pitch, h.vn = 40.0, np.zeros(2)
        h.eye.yaw, h.eye.pitch = 26.0, 20.0
        h.re_n.F[:] = 0.0
        if getattr(h.re_n, "Fg", None) is not None:
            h.re_n.Fg[:] = 0.0
        h.following, h.move, h.prev = False, None, None
        left_at, stop, moving, edge = None, 0, 0, 0
        n = int(TRAP_MIN * 60 / DT)
        for i in range(n):
            h.step(room, learn=True)
            stop += h.neck_pitch > 39.9
            moving += float(np.linalg.norm(h.vn)) >= 5.0
            edge += abs(h.eye.yaw) >= h.orbit[0] - 1.0
            if left_at is None and h.neck_pitch < 30.0:
                left_at = round((i + 1) * DT, 1)
        k = h.knowledge()
        row = {"seed": seed, "reflex_before": round(before, 2), "left_the_stop_after_s": left_at, "at_stop": round(stop / n, 2), "neck_moving": round(moving / n, 2),
               "eye_at_edge": round(edge / n, 2), "reflex_at_end": round(steady(h), 2), "eye_map": k["eye_map_slope_yaw"], "eye_model": k["eye_model_slope"], "neck_gain": k["neck_gain_yaw"]}
        if getattr(h.re_n, "Fg", None) is not None:
            row["reflex_by_elevation"] = [round(float(f[0, 0::2].sum() / (60.0 * h.neck_gain * DT)), 2) for f in h.re_n.Fg]
        out["lives"].append(row)
        print(f"[{time.time() - T0:6.0f}s]", json.dumps(row), flush=True)
    os.makedirs("out/bench", exist_ok=True)
    open("out/bench/orient_gaze_escape.jsonl", "a").write(json.dumps(out) + "\n")
    print(f"[{time.time() - T0:6.0f}s] DONE", flush=True)
