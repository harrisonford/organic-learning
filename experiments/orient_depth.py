"""The depth a head has, read off its own wiring (organic/depth.py; docs/RESEARCH_DEPTH.md D4 step 1).

    NAMES=s0_born,s0_adult,s1_adult .venv/bin/python experiments/orient_depth.py
"""
import json, os, pickle, sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from organic.depth import depth, graph_of_gaze_head, learned_hops, loops  # noqa: E402

for name in os.environ.get("NAMES", "s0_born,s0_adult,s1_adult,s2_adult").split(","):
    p = f"out/heads/gaze_{name}.pkl"
    if not os.path.exists(p):
        print(name, "not kept")
        continue
    g = graph_of_gaze_head(pickle.load(open(p, "rb")))
    res = {"head": name, "nodes (the retina's patches included)": g.n, "in loops": loops(g)}
    for sense in ("ear", "retina"):
        d = depth(g, sense)
        res[sense] = {"to the effectors": d["to the effectors"], "shortest route": learned_hops(g, sense),
                      "first hop of each population": {k: v["first"] for k, v in d.items() if v and k != "to the effectors" and "first" in v}}
    print(json.dumps(res), flush=True)
    os.makedirs("out/bench", exist_ok=True)
    open("out/bench/orient_depth.jsonl", "a").write(json.dumps(res) + "\n")
