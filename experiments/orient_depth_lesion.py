"""The lesion, as in the animal (docs/RESEARCH_DEPTH.md D8 step 4, 2026-12-05). An adult grown with more routes from
its ears to its map than it needs (experiments/orient_gaze.py SCAFFOLD=64, KEEP=1) has one of them destroyed for
good (the projection gone, not only silenced for an exam) and lives on with eyes and ears; examined in the dark
before, at once and at ages fixed beforehand. In the owl, orienting after the tectum is silenced comes back within
two weeks by the forebrain's route, never wholly (Knudsen, Knudsen & Masino 1993). Does the route that is left take
over here, and how far?

    SEED=0 CUT=direct NAME=scaf64_s0_adult .venv/bin/python experiments/orient_depth_lesion.py
"""
import json, os, pickle, sys

import numpy as np

os.environ.setdefault("MUJOCO_GL", "egl")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import experiments.orient_gaze as G  # noqa: E402

E = os.environ.get
SEED, CUT = G.SEED, E("CUT", "direct")
NAME = E("NAME", f"scaf64_s{SEED}_adult")
AGES = [float(x) for x in E("AGES", "10,30,60").split(",")]


def state(h):
    sc = h.eye.scaffold
    return {"direct synapses": int(sc["m_dm"].sum()), "between-to-map synapses": int(sc["m_im"].sum()), "units between alive": int(sc["alive"].sum()),
            "weight direct": round(float(np.abs(h.eye.A).sum()), 2), "weight through the units between": round(float(np.abs(sc["B"]).sum()), 2)}


if __name__ == "__main__":
    h = pickle.load(open(f"out/heads/gaze_{NAME}.pkl", "rb"))
    res = {"head": NAME, "seed": SEED, "cut": CUT, "before": state(h)}
    G.test("before: camera dark", h, res, vision=False)
    sc = h.eye.scaffold
    if CUT == "direct":
        h.eye.A[:] = 0
        sc["m_dm"][:] = False
    elif CUT == "between":
        sc["B"][:] = 0
        sc["m_im"][:] = False
    G.test("at once: camera dark", h, res, vision=False)
    age = 0.0
    for a in AGES:
        G.live(h, G.Room(SEED + 70 + int(age)), a - age)
        age = a
        G.test(f"after {a:g} min: camera dark", h, res, vision=False)
        res[f"state after {a:g} min"] = state(h)
        G.say("state", res[f"state after {a:g} min"])
    G.test("after: control, camera dark, ears in another room", h, res, vision=False, wrong_ears=True)
    os.makedirs("out/bench", exist_ok=True)
    open("out/bench/orient_depth_lesion.jsonl", "a").write(json.dumps(res) + "\n")
    G.say("DONE")
