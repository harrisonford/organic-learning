"""A look: the newborn robot of L136 with a thing on one side and nothing to see. Deg it turns in a second (+ = to the left), side by side, and the Hz of the output cells of each side meanwhile.
L140 found the flight lopsided with a dot in sight (it arrives from the left, never from the right): is it so on the bench too, where L136 only read the difference between the sides?
A control by hand, asked by the review of the ideas line: the map says that a thing's cells of one side make on MBON32 and MBON35 (toward) 0.28 of the contacts that the other side's make.
`in` raises what the thing's cells of the thin side say to those two output cells until it adds up to the other side's; `inout` also raises what those two output cells of the thin side say further down. `out` raises only the second.
python -m experiments.lazo.look_flight FOLDER_OF_F03_LIVES [cords] [in|out|inout]"""
import os
import sys
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129
from .l136 import SHARE, SIDES, show, steps
from .learn import Plastic

G = l02.G
READ = ("MBON27", "MBON32", "MBON35")


def evened(b, kinds, side, how):
    """a control by hand, not the fly: the thin side of MBON32 and MBON35 raised to the other side's sum of contacts. Changes the synapses of b; returns what it multiplied by"""
    kc, by = np.flatnonzero(kinds == "KCg-d"), {}
    slots = lambda cells: np.concatenate([np.arange(b.ptr[c], b.ptr[c + 1]) for c in cells])
    for t in ("MBON32", "MBON35"):
        cells = np.flatnonzero(kinds == t)
        hears, says, own = {}, {}, {}
        for s in SIDES:                                           # an output cell belongs to the side whose thing cells talk to it
            i = slots(kc[side[kc] == s])
            i = i[np.isin(b.dst[i], cells)]
            mine = np.unique(b.dst[i])
            hears[s], own[s], says[s] = i, mine, slots(mine)
        assert not set(own["left"]) & set(own["right"]), t
        w = {s: (np.abs(b.w[hears[s]]).sum(), np.abs(b.w[says[s]]).sum()) for s in SIDES}
        thin = min(SIDES, key=lambda s: w[s][0])
        full = SIDES[1 - SIDES.index(thin)]
        by[t] = (thin, round(float(w[full][0] / w[thin][0]), 2), round(float(w[full][1] / w[thin][1]), 2))
        if how in ("in", "inout"):
            b.w[hears[thin]] *= by[t][1]
        if how in ("out", "inout"):
            b.w[says[thin]] *= by[t][2]
    return by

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
    how = sys.argv[3] if len(sys.argv) > 3 else ""
    if how:
        print(f"by hand ({how}): thin side, what its thing cells say x, what the output cell says x:", evened(G["net"][0], kinds, side, how), flush=True)
    seeds, turns = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "21,22,23").split(",")], []
    for seed in seeds:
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
                turns.append(np.mean(g))
                print(f"cord {seed} | thing {name} on the {s:<5}: turns {np.mean(g):+.0f} deg ({' '.join(f'{v:+.0f}' for v in g)}) | " + " ".join(f"{t} L {h[2 * i]:.0f} R {h[2 * i + 1]:.0f}" for i, t in enumerate(READ)), flush=True)
    Path("out/lazo/flight").mkdir(parents=True, exist_ok=True)
    np.savez(f"out/lazo/flight/{how or 'asis'}.npz", turn=np.array(turns).reshape(len(seeds), 2, 2), seeds=seeds)        # cords x thing (A, B) x side the thing is on (left, right); deg, + = to the left
