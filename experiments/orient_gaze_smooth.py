"""How smooth and how fine the head's orienting is, read on kept adults (2026-12-12; docs/RESEARCH_NEUROGENESIS.md,
section 6; Kris: would more neurons make it more fluid?).

A kept adult (out/heads/gaze_<name>_s<seed>_adult.pkl) is put, without learning, into rooms it never lived in. Each
time a person begins to talk more than 20 degrees from the gaze, the episode is followed: where the first saccade
lands (the gaze's error to the talker, degrees, at the first rest after a saccade), how many saccades and how long
until the gaze is within 5 degrees, and, once within 15 degrees, how the gaze wanders (the spread of its error while
it stays, degrees). A row an adult and condition goes to out/bench/orient_gaze_smooth.jsonl.

    NAMES=psz64,psz244 SEEDS=6,7 .venv/bin/python experiments/orient_gaze_smooth.py
Env: NAMES, SEEDS, ROOMS (2), TEST_MIN (2), OUT.
"""
import copy, json, os, pickle, sys
import numpy as np

os.environ.setdefault("MUJOCO_GL", "egl"); os.environ.setdefault("SIM_HEADLIGHT", "0")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from organic.sim_room import SimRoom  # noqa: E402

E = os.environ.get
DT, TEST_MIN, ROOMS = 0.05, float(E("TEST_MIN", 2)), int(E("ROOMS", 2))
OUT = E("OUT", "out/bench/orient_gaze_smooth.jsonl")
wrap = lambda a: (a + 180.0) % 360.0 - 180.0


def exam(h, seed, vision):
    eps, on, talk = [], 0, 0
    for j in range(ROOMS):
        hd = copy.deepcopy(h)
        hd.eye.vision, hd.eye.hearing = vision, True
        hd.neck_yaw, hd.prev, hd.eye.sac_count, hd.neck_moves = 0.0, None, 0, 0
        room = SimRoom(seed=9_700 + 10 * seed + j, H=144, W=264)
        cur, who0 = None, -1
        for i in range(int(TEST_MIN * 60 / DT)):
            o = hd.step(room, learn=False)
            who = room.talking_now
            p = [q for q in room.people_from_head() if q[2]]
            if not p:
                if cur is not None:
                    eps.append(cur); cur = None
                who0 = who
                continue
            err = wrap(p[0][0] - float(hd.eye.yaw))
            talk += 1; on += abs(err) <= 15.0
            if who != who0:  # another person begins to talk
                if cur is not None:
                    eps.append(cur)
                cur = {"err0": abs(err), "t": 0, "sac0": int(hd.eye.sac_count), "land": None, "sacs_to_5": None, "t_to_5": None, "t_to_15": None, "stay": []} if abs(err) > 20.0 else None
                who0 = who
            if cur is None:
                continue
            cur["t"] += 1
            n_sac = int(hd.eye.sac_count) - cur["sac0"]
            if cur["land"] is None and n_sac >= 1 and o["eye_still"]:
                cur["land"] = abs(err)
            if cur["t_to_15"] is None and abs(err) <= 15.0:
                cur["t_to_15"] = cur["t"] * DT
            if cur["t_to_5"] is None and abs(err) <= 5.0:
                cur["t_to_5"], cur["sacs_to_5"] = cur["t"] * DT, n_sac
            if cur["t_to_15"] is not None and abs(err) <= 15.0 and o["eye_still"] and not o["neck_busy"]:
                cur["stay"].append(err)
        if cur is not None:
            eps.append(cur)
    g = lambda k: [e[k] for e in eps if e[k] is not None]
    med = lambda x: round(float(np.median(x)), 2) if len(x) else None
    wander = [float(np.std(e["stay"])) for e in eps if len(e["stay"]) >= 20]
    resid = [float(np.mean(np.abs(e["stay"]))) for e in eps if len(e["stay"]) >= 20]
    return {"episodes": len(eps), "gaze_on_talker": round(on / max(1, talk), 3), "first_landing_deg (median)": med(g("land")), "landed_within_5 (share of episodes)": round(float(np.mean([l <= 5.0 for l in g("land")])), 2) if g("land") else None,
            "reached_15 (share)": round(len(g("t_to_15")) / max(1, len(eps)), 2), "reached_5 (share)": round(len(g("t_to_5")) / max(1, len(eps)), 2), "s_to_15 (median)": med(g("t_to_15")), "s_to_5 (median)": med(g("t_to_5")),
            "saccades_to_5 (median)": med(g("sacs_to_5")), "wander_deg (median spread at rest on the talker)": med(wander), "error_at_rest_deg (median)": med(resid), "episodes_with_a_rest": len(wander)}


if __name__ == "__main__":
    for name in E("NAMES", "psz244").split(","):
        for seed in [int(s) for s in E("SEEDS", "6").split(",")]:
            p = f"out/heads/gaze_{name}_s{seed}_adult.pkl"
            if not os.path.exists(p):
                print("no adult:", p, flush=True); continue
            h = pickle.load(open(p, "rb"))
            for cond, vision in (("camera dark", False), ("both senses", True)):
                r = {"name": name, "seed": seed, "sites": int(h.eye.n), "condition": cond, **exam(h, seed, vision)}
                open(OUT, "a").write(json.dumps(r) + "\n")
                print(json.dumps(r), flush=True)
    print("DONE", flush=True)
