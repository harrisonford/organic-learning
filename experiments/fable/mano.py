"""Which way the ball was going: the tracking runs of F34, F38 and F40 read again, split by the ball's way round (it changes every 15 s in
every run), and what the robot asks as lean + gain * how far off the ball is. Nothing is run. The ideas line asked: the brain leans to one
side with what it sees and to the other with hunger, so one score over both ways mixes hunger with the brain's hand.

python -m experiments.fable.mano
"""
import json

import numpy as np

from experiments.lazo.world import STEP

from .f19 import AHEAD, OUT
from .f26 import SKIP, TURNS

ARMS = (("whole, sated", "f34_entero", False), ("whole, hungry", "f34_entero", True), ("no seam, hungry", "f34_costura", True), ("no neck, hungry", "f34_cuello", True),
        ("F38 shared, bias", "f38_comp_sesgo", False), ("F38 other, bias", "f38_otras_sesgo", False), ("entrance, bias", "f40_entrada", False), ("inside, bias", "f40_adentro", False))


def read(name, hungry):
    """per cord: ball ahead while it goes left, while it goes right, gain and lean of what the robot asks (ball within 60 deg)"""
    got = {}
    for p in sorted((OUT / name).glob("*.json")):
        j = json.loads(p.read_text())
        if (j["hz"] > 0) != hungry or (name == "f34_costura" and j["hz"] != 100):
            continue
        z = np.load(p.with_suffix(".npz"))
        rng = np.random.default_rng(8000 + j["seed"])            # the run's own draw of where the ball starts and which way it goes first
        rng.uniform(-180, 180)
        i = np.arange(len(z["bear"])) + round(SKIP / STEP)
        left = rng.choice([-1, 1]) * (-1) ** (i * STEP // TURNS) > 0
        ok, near = np.abs(z["bear"]) < AHEAD, np.abs(z["bear"]) <= 60
        gain, lean = np.polyfit(z["bear"][near], z["ask"][near], 1) if near.sum() > 50 else (np.nan, np.nan)
        got[j["seed"]] = (ok[left].mean(), ok[~left].mean(), gain, lean)
    return got


def report(arms, n=7):
    print("cords in order | ball ahead while it goes to the robot's left | while it goes to its right | gain, x0.001 of turn per deg | lean (+ left) | deg off at which it asks nothing")
    for arm, name, hungry in arms:
        got = read(name, hungry)
        if len(got) != n:
            print(f"{arm:28s} | {len(got)} runs found")
            continue
        l, r, g, k = (np.array([got[s][i] for s in sorted(got)]) for i in range(4))
        print(f"{arm:28s} | " + " ".join(f"{x:.2f}" for x in l) + " | " + " ".join(f"{x:.2f}" for x in r) + " | " + " ".join(f"{x * 1e3:4.1f}" for x in g) + " | " + " ".join(f"{x:+.2f}" for x in k)
              + " | " + " ".join(f"{-b / a:+4.0f}" if a > 1e-4 else "   ." for a, b in zip(g, k)) + f" | both ways 0.5 or more in {int(((l >= .5) & (r >= .5)).sum())} of {n}; medians: gain {np.median(g) * 1e3:.1f}, lean {np.median(k):+.2f}")


if __name__ == "__main__":
    report(ARMS)
