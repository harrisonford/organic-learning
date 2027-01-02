"""A look: the newborn robot of L136 with a thing on one side and nothing to see. Deg it turns in a second (+ = to the left), side by side, and the Hz of the output cells of each side meanwhile.
L140 found the flight lopsided with a dot in sight (it arrives from the left, never from the right): is it so on the bench too, where L136 only read the difference between the sides?
python -m experiments.lazo.look_flight FOLDER_OF_F03_LIVES [cords]"""
import os
import sys

import numpy as np

from . import l02, l68, l88, l98, l123, l129
from .l136 import SHARE, SIDES, show, steps
from .learn import Plastic

G = l02.G
READ = ("MBON27", "MBON32", "MBON35")

if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    G["folder"] = sys.argv[1]
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    f = G["fly"]
    kinds, side = f.type.astype(str), f.side.astype(str)
    watch = [np.flatnonzero((kinds == t) & (side == s)) for t in READ for s in SIDES]
    a, z = steps(.4), steps(1.4)
    for seed in [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "21,22,23").split(",")]:
        rider = l123.Rider(seed, True)
        l129.awake(seed, l88.RATE)
        b = G["net"][0].twin(7700 + seed)
        p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
        rng, kc, things = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d"), [{}, {}]
        for s in SIDES:
            c = rng.permutation(kc[side[kc] == s])
            k = round(SHARE * len(c))
            things[0][s], things[1][s] = np.sort(c[:k]), np.sort(c[k:2 * k])
        b.rest()
        x = show(b, rider, p, [], z)[0]
        print(f"cord {seed} | nothing shown: {x[-1] - x[a - 1]:+.0f} deg", flush=True)
        for name, thing in zip("AB", things):
            for s in SIDES:
                g, h = [], []
                for _ in range(3):
                    b.rest()
                    x, log = show(b, rider, p, [(thing[s], a, z)], z, watch=watch)
                    g.append(x[-1] - x[a - 1]), h.append(log[a + 5:].mean(0))
                h = np.mean(h, 0)
                print(f"cord {seed} | thing {name} on the {s:<5}: turns {np.mean(g):+.0f} deg ({' '.join(f'{v:+.0f}' for v in g)}) | " + " ".join(f"{t} L {h[2 * i]:.0f} R {h[2 * i + 1]:.0f}" for i, t in enumerate(READ)), flush=True)
