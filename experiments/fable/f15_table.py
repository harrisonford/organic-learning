"""F15: what its predictions ask for, read from the lives in out/fable/f11/NAME.
python -m experiments.fable.f15_table f15"""
import json
import sys
from pathlib import Path

import numpy as np

FLEES = ("LPLC2", "LC6", "LC16", "LC15", "LC22", "LC12", "LC4", "LPLC1")
BACK = ("LPLC2", "LC6", "LC17", "LC15", "LC4", "LC16", "LC22", "LC10a", "LC10d", "LC11", "LC25")

if __name__ == "__main__":
    lives = sorted((json.loads(p.read_text()) for p in Path("out/fable/f11", sys.argv[1]).glob("*.json")), key=lambda j: (-j["brain"], -j["eyes"], j["seed"]))
    for j in lives:
        arm = ("two eyes" if j["eyes"] == 2 else "one eye") + ("" if j["brain"] else ", no brain")
        e, p, lt = j.get("exam"), j.get("probe", {}), j.get("light", {})
        print(f"{arm:20s} seed {j['seed']} | wired {j['wired']}, share on the units that pull back {j['back']}" + (f", among growth cells {j['back_grows']}" if "back_grows" in j else ""))
        if e:
            print(f"    exam: front {e['front']:.2f}, error {e['err']:.0f} deg")
        for k in ("comes", "goes", "stays"):
            if k in p:
                print(f"    the ball {k}: forward {p[k]['forward']:+.3f} m, ends at {p[k]['dist_end']:.2f} m, second by second {p[k]['forward_by_second']}")
        if lt:
            print("    both sides lit 1 s, m forward: " + ", ".join(f"{t} {lt[t + ' both']['forward']:+.3f}" for t in BACK if t + " both" in lt))
            turn = {t: (lt[t + " left"]["turn"] - lt[t + " right"]["turn"]) / 2 for t in FLEES + ("LC10a", "LC10d")}
            print(f"    one side lit: of the 8 that flee, away (under -2 deg) {sum(turn[t] < -2 for t in FLEES)} | LC10a {turn['LC10a']:+.0f}, LC10d {turn['LC10d']:+.0f} deg | " +
                  ", ".join(f"{t} {turn[t]:+.0f}" for t in FLEES))
