"""F28 · The hungry robot's lean against what its eye can ask. Bench: no robot, nothing learns; programmed firing is a bench control.

A robot that leans to one side and whose eye pulls it back settles with the object off its heading, by about the lean divided by what the
eye asks per degree. Here, for cords that robots grew: the turn that hunger alone asks (the lean), the turn towards its own side that the
eye of one side asks while the robot is hungry (both firing, minus hunger alone), and the first over the second. For the free rover the
turn is read on its four wheel units; for the car, on its two steering muscles.

python -m experiments.fable.razon ROVER.npz,... CAR.npz,...
"""
import sys

import numpy as np

from .cordon import FULL
from .dulce import fire
from .f01 import G, ready
from .f06 import own
from .f19 import WALK
from .sentidos import WAY

EYE, RATES, HZ = "LC10a", (30., 100.), 100.

if __name__ == "__main__":
    ready([0])
    f, dn = G["fly"], G["dn"]
    sign, brain = G["sign"][dn], own(G["net"][0], 3001)
    load = lambda paths: [(lambda w: w.sum(0) if w.ndim == 3 else w)(np.maximum(0, np.load(p)["s"])) for p in paths.split(",")]
    cords = [("rover", w, lambda u: float(u @ WAY)) for w in load(sys.argv[1])] + [("car", w, lambda u: float(u[3] - u[2])) for w in load(sys.argv[2])]
    walk = np.flatnonzero(f.type == WALK)
    eye = {s: np.flatnonzero((f.type == EYE) & (f.side == s)) for s in ("left", "right")}
    hungry = fire(brain, walk, np.full(len(walk), HZ))[dn]
    alone = {(s, r): fire(brain, eye[s], np.full(len(eye[s]), r))[dn] for s in eye for r in RATES}
    both = {(s, r): fire(brain, np.r_[eye[s], walk], np.r_[np.full(len(eye[s]), r), np.full(len(walk), HZ)])[dn] - hungry for s in eye for r in RATES}
    print("turn asked: + = left. lean = what hunger alone asks. eye = what the eye of one side asks towards its own side (left eye, right eye)")
    print("body cord | lean | " + " | ".join(f"eye alone {r:.0f} Hz | eye while hungry {r:.0f} Hz | lean / eye while hungry" for r in RATES))
    for k, (body, w, turn) in enumerate(cords):
        ask = lambda hz: turn(w @ (hz * sign / FULL))
        lean, row = ask(hungry), []
        for r in RATES:
            a = [ask(alone["left", r]), -ask(alone["right", r])]
            b = [ask(both["left", r]), -ask(both["right", r])]
            row.append(f"{np.mean(a):+.2f} ({a[0]:+.2f}, {a[1]:+.2f}) | {np.mean(b):+.2f} ({b[0]:+.2f}, {b[1]:+.2f}) | {abs(lean) / max(np.mean(b), 1e-9):5.2f}")
        print(f"{body:5s} {k % (len(cords) // 2) + 1} | {lean:+.2f} | " + " | ".join(row), flush=True)
