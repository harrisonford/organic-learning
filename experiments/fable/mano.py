"""Which way the ball was going: the tracking runs of F26c, F34, F38 and F40 read again, split by the ball's way round (it changes every
15 s in every run). Nothing is run. The ideas line asked: the brain leans to one side with what it sees and to the other with hunger, so a
ball that always circles one way would mix hunger with the brain's hand.

python -m experiments.fable.mano
"""
import json

import numpy as np

from experiments.lazo.world import STEP

from .f19 import AHEAD, OUT
from .f26 import SKIP, TURNS

ARMS = (("whole, sated", "f34_entero", False), ("whole, hungry", "f34_entero", True), ("no seam, hungry", "f34_costura", True), ("no neck, hungry", "f34_cuello", True),
        ("F38 shared, bias", "f38_comp_sesgo", False), ("F38 other, bias", "f38_otras_sesgo", False), ("entrance, bias", "f40_entrada", False), ("inside, bias", "f40_adentro", False))

if __name__ == "__main__":
    print("ball ahead, share of the time, cords 91 to 97: while the ball goes to the robot's left | while it goes to its right | mean gaze turn asked (+ left) over the run")
    for arm, name, hungry in ARMS:
        rows = {}
        for p in sorted((OUT / name).glob("*.json")):
            j = json.loads(p.read_text())
            if (j["hz"] > 0) != hungry or j.get("cut", 0) not in (0, 1, 2) or (name == "f34_costura" and j["hz"] != 100):
                continue
            z = np.load(p.with_suffix(".npz"))
            rng = np.random.default_rng(8000 + j["seed"])            # the run's own draw of where the ball starts and which way it goes first
            rng.uniform(-180, 180)
            i = np.arange(len(z["bear"])) + round(SKIP / STEP)
            left = rng.choice([-1, 1]) * (-1) ** (i * STEP // TURNS) > 0
            ok = np.abs(z["bear"]) < AHEAD
            rows[j["seed"]] = (ok[left].mean(), ok[~left].mean(), z["ask"].mean())
        if len(rows) == 7:
            l, r, k = (np.array([rows[s][i] for s in sorted(rows)]) for i in range(3))
            print(f"{arm:18s} | " + " ".join(f"{x:.2f}" for x in l) + " | " + " ".join(f"{x:.2f}" for x in r) + f" | left minus right, median {np.median(l - r):+.2f}, left better in {int((l > r).sum())} of 7 | ask " + " ".join(f"{x:+.2f}" for x in k))
        else:
            print(f"{arm:18s} | {len(rows)} runs found")
    print("\nwhat the robot asks, ball within 60 deg: ask = lean + gain * (deg the ball is off, + left); cords 91 to 97; gain x0.001 of turn per deg | lean | deg off at which it asks nothing")
    for arm, name, hungry in ARMS:
        fit = {}
        for p in sorted((OUT / name).glob("*.json")):
            j = json.loads(p.read_text())
            if (j["hz"] > 0) != hungry or (name == "f34_costura" and j["hz"] != 100):
                continue
            z = np.load(p.with_suffix(".npz"))
            near = np.abs(z["bear"]) <= 60
            fit[j["seed"]] = np.polyfit(z["bear"][near], z["ask"][near], 1) if near.sum() > 50 else (np.nan, np.nan)
        if len(fit) == 7:
            g, l = (np.array([fit[s][i] for s in sorted(fit)]) for i in range(2))
            print(f"{arm:18s} | " + " ".join(f"{x * 1e3:+5.1f}" for x in g) + " | " + " ".join(f"{x:+.2f}" for x in l) + " | " + " ".join(f"{-b / a:+4.0f}" if a > 1e-4 else "   ." for a, b in zip(g, l)))
