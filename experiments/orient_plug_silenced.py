"""(2026-12-07; the external review of 2026-12-06) Does the adult's policy lean on the timing cells? Copies of the same
adult raised with the mammal's timing cells beside the cells of level (plug4_mammal_s30..32), examined in the dark
whole and with one set of the ears' cells silenced (their synapses onto the sound's map set to nil in the copy): the
timing cells; the cells of level (as many, the other kind); a random half of all the cells (as many, both kinds).
Three stages: before the plug, at once after one ear is plugged, and after `minutes` lived with the plug.

    .venv/bin/python experiments/orient_plug_silenced.py plug4_mammal_s30 30 60
"""
import copy, json, os, pickle, sys
os.environ.setdefault("MUJOCO_GL", "egl"); os.environ.setdefault("SIM_HEADLIGHT", "0"); os.environ["JOINT"] = "1"; os.environ["HEAD_CENTRED"] = "1"
sys.path.insert(0, ".")
import numpy as np
import organic.sim_room as SRM
import experiments.orient_gaze as G

name, seed, minutes = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
G.SEED = seed
SRM.ear_code("mammal")
H = pickle.load(open(f"out/heads/gaze_{name}_adult.pkl", "rb"))
nl, n = H.eye.Wd.shape[0], H.eye.A.shape[0]
assert n > nl, "this adult has no timing cells"
half = np.sort(np.concatenate([np.random.default_rng(seed).permutation(nl)[: (n - nl) // 2], nl + np.random.default_rng(seed + 1).permutation(n - nl)[: (n - nl) - (n - nl) // 2]]))
SETS = (("whole", None), ("timing cells silenced", np.arange(nl, n)), ("cells of level silenced", np.arange(0, nl)), ("a random half silenced", half))


def exam(h, stage):
    for k, rows in SETS:
        g = copy.deepcopy(h)
        w = float((g.eye.A ** 2).sum()) + 1e-12
        cut = 0.0
        if rows is not None:
            cut = float((g.eye.A[rows] ** 2).sum()) / w
            g.eye.A[rows] = 0
        res = {}
        G.test("x", g, res, vision=False)
        r = res["x"]
        out = {"adult": name, "stage": stage, "set": k, "cells silenced": 0 if rows is None else int(len(rows)), "share of the map's weight silenced": round(cut, 3),
               "gaze_on_talker": r["gaze_on_talker"], "driven_saccades_per_s": r["driven_saccades_per_s"], "height_error_deg": r.get("height_error_deg")}
        print(json.dumps(out), flush=True)
        open(os.environ.get("PLUGSIL_OUT", "out/bench/probe_plugsil.jsonl"), "a").write(json.dumps(out) + "\n")


SRM.BODY.update(SRM.BODY_BORN)
exam(H, "before the plug")
h = copy.deepcopy(H)
SRM.BODY.update(ear_gain=(0.316, 1.0))
exam(h, "plugged, at once")
G.live(h, G.Room(seed + 940), minutes)
exam(h, f"plugged, after {minutes:g} min")
SRM.BODY.update(SRM.BODY_BORN)
print("DONE", flush=True)
