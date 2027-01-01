"""F17, a look at the saved cords: with one visual type lit on one side, what does each cord ask of the car's two motors, and through which
units? Nothing is run in the brain: the bench firing of each output cell (sentidos/visual.npz) times the saved contacts, unit by unit, each
unit cut at zero as the cord does. Beside it, what the robot did in the light test of its life.
python -m experiments.fable.f17_mezcla [f17]
"""
import json
import sys
from pathlib import Path

import numpy as np

from . import auto
from .cordon import FULL

TYPES = ("LC10a", "LPLC2")


def steering():
    """which steering muscle turns which way while driving forward: measured in the body, no brain, no cord"""
    for steer in (2, 3):
        b, u = auto.Auto(), np.zeros(4)
        g, u[0], u[steer] = b.gaze(), 1, 1
        for i in range(50):
            b.act(u if i < 5 else np.zeros(4))
        print(f"drive forward + steering muscle {steer}, .1 s: gaze {b.gaze() - g:+.1f} deg (+ = left)")


if __name__ == "__main__":
    z = np.load("out/fable/sentidos/visual.npz", allow_pickle=True)
    types, rate, dn = list(z["types"]), z["rate"], z["dn"]
    steering()
    for p in sorted(Path("out/fable/f11", sys.argv[1] if len(sys.argv) > 1 else "f17").glob("sueno_auto*.npz")):
        j = json.loads(p.with_suffix(".json").read_text())
        if "light" not in j:
            continue
        c = np.load(p, allow_pickle=True)
        w, at = np.maximum(0, c["s"]), np.searchsorted(dn, c["dn"])
        for t in TYPES:
            for s, side in enumerate(("left", "right")):
                u = np.maximum(0, w @ (rate[types.index(t), s, at] * z["sign"][at] / FULL))
                m = u if len(u) == 4 else [u[0] + u[4] + u[5], u[1] + u[6] + u[7], u[2] + u[4] + u[6], u[3] + u[5] + u[7]]      # pairs (0,2) (0,3) (1,2) (1,3)
                did = j["light"][f"{t} {side}"]
                print(f"{p.stem:20s} {t:6s} {side:5s} | units {np.round(u, 2).tolist()} | drive forward {m[0]:.2f}, back {m[1]:.2f} | steering muscle 2 {m[2]:.2f}, 3 {m[3]:.2f} "
                      f"| the robot turned {did['turn']:+.0f} deg and went {did['forward']:+.2f} m")
