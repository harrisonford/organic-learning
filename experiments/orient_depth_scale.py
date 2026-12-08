"""The second route's weight, scaled in a kept adult (docs/RESEARCH_DEPTH.md D19, D21). An adult grown with more
routes from its ears to its map than it needs (experiments/orient_gaze.py SCAFFOLD=64 KEEP=1) is examined in the
dark, not learning, with the synapses of the units between onto the map scaled (0, 1/2, 1, 2) and with the units'
rows shuffled (the same sizes, what each unit says about place destroyed). Is the route's cost or gain graded with
its weight, and does it need what the route says?

    .venv/bin/python experiments/orient_depth_scale.py depth4_on_s90_adult 90
"""
import copy, json, os, pickle, sys

import numpy as np

os.environ.setdefault("MUJOCO_GL", "egl")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import experiments.orient_gaze as G  # noqa: E402

if __name__ == "__main__":
    name, seed = sys.argv[1], int(sys.argv[2])
    G.SEED = seed
    H = pickle.load(open(f"out/heads/gaze_{name}.pkl", "rb"))
    rng = np.random.default_rng(5)
    sc0 = H.eye.scaffold
    out = {"adult": name, "between to map synapses": int(sc0["m_im"].sum()), "direct synapses": int(sc0["m_dm"].sum()),
           "units between alive": int(sc0["alive"].sum()), "weight direct": round(float(np.abs(H.eye.A).sum()), 2),
           "weight through the units between": round(float(np.abs(sc0["B"]).sum()), 2), "dark": {}}
    for label, k in (("x0", 0.0), ("x1/2", 0.5), ("x1", 1.0), ("x2", 2.0), ("rows shuffled", None)):
        hc = copy.deepcopy(H)
        sc = hc.eye.scaffold
        sc["B"] = (sc["B"][rng.permutation(len(sc["B"]))] if k is None else k * sc["B"]).astype(np.float32)
        res = {}
        G.test("dark", hc, res, vision=False)
        out["dark"][label] = res["dark"]["gaze_on_talker"]
        print(name, "units' synapses", label, "| dark", res["dark"]["gaze_on_talker"], flush=True)
    open("out/bench/orient_depth_scale.jsonl", "a").write(json.dumps(out) + "\n")
    print("DONE", flush=True)
