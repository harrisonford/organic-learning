"""A look: the first episodes of the life of L140, and what is left on MBON27 of what thing A's cells of each side say, by the rule (half, the first whole form, the whole form written again).
In L141 the whole rule left about half of thing A after eight prizes and the half rule nothing: is one side weakened and the other strengthened?
python -m experiments.lazo.look_prized FOLDER_OF_F03_LIVES [cord] [episodes] [rules: half,first,again] [hungry]"""
import os
import sys

import numpy as np

from . import l02, l68, l88, l98, l123, l129, l140
from .centre import Centre
from .l136 import SHARE, SIDES
from .l137 import PRIZE
from .learn import Plastic

G = l02.G

if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    G["folder"], seed, episodes = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 21, int(sys.argv[3]) if len(sys.argv) > 3 else 8
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    f, rider = G["fly"], l123.Rider(seed, True)
    l129.awake(seed, l88.RATE)
    kinds, side = f.type.astype(str), f.side.astype(str)
    rng, kc, things = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d"), [{}, {}]
    for s in SIDES:
        c = rng.permutation(kc[side[kc] == s])
        k = round(SHARE * len(c))
        things[0][s], things[1][s] = np.sort(c[:k]), np.sort(c[k:2 * k])
    rng = np.random.default_rng(140 + seed)
    order = np.concatenate([rng.permutation([(0, 1), (1, -1), (0, -1), (1, 1)]) for _ in range(-(-episodes // 4))])[:episodes]
    was = G["net"][0].w.copy()
    rules = dict(half=("half", False), first=("whole, first form", True), again=("whole, written again", "primed"))
    for name, rule in [rules[k] for k in (sys.argv[4] if len(sys.argv) > 4 else "half,first,again").split(",")]:
        G["net"][0].w[:] = was                                   # the twins share the synapses
        b = G["net"][0].twin(7700 + seed)
        p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
        centre = Centre(b, kinds, order=rule)
        hungry = len(sys.argv) > 5 and sys.argv[5] == "hungry"
        log = l140.live(b, rider, p, centre, things, np.flatnonzero(kinds == PRIZE), np.flatnonzero(kinds == l140.HUNGER) if hungry else np.zeros(0, int), order)
        post, pre = centre.mb[centre.post], centre.kc[centre.pre]
        on27 = kinds[post] == "MBON27"
        left = [float(centre.m[on27 & np.isin(pre, things[0][s])].mean()) for s in SIDES]
        a = log[log[:, 0] == 0]
        print(f"cord {seed}, {'hungry' if hungry else 'sated'}, {name:<21} | arrived at A {int((a[:, 2] == a[:, 2]).sum())} of {len(a)} (from the left {int(((a[:, 2] == a[:, 2]) & (a[:, 1] > 0)).sum())}) | left on MBON27 of A's cells of the left {left[0]:.2f}, of the right {left[1]:.2f}", flush=True)
