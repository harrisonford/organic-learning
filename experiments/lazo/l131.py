"""L131: the lives of L129 that end spinning. There, with the 45 cells that the map names, some lives follow better than ever and others, the first time they lose the dot, learn in a second to turn one way at full speed and never stop:
the cells of one side excite each other ever more. Two remedies, neither of them looks at how the robot does:
slow    the rule learns eleven times slower. What a change of a synapse does to this robot is that much bigger than with the ten cells: 3.9 times more weight in the cord and a see-saw that moves it 2.9 times more
sum     each steering cell keeps the total of what excites it, and the total of what inhibits it, as at birth: when one input grows the others shrink. Seen in neurons of the amygdala (Royer and Pare 2003,
        https://doi.org/10.1038/nature01530, abstract through PubMed); that these cells of the fly do it is an assumption
both    the two
...sight  any of them, and the rule also hears "I see it" (CB0732, PVLP099), as in L126: to lose the dot hurts
Everything else is L129. python -m experiments.lazo.l131 FOLDER_OF_F03_LIVES ARM[,ARM...] PULL[,PULL...] [n lives] [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l65, l68, l88, l98, l123, l129
from .teach import SIGHT

OUT, G, SLOW = Path("out/lazo/l131"), l02.G, 11.


class Summed(l65.Turns):
    def keep(self):
        self.kind = self.post * 2 + (self.sign > 0)
        self.size0 = np.abs(self.w0).astype("f8")
        self.total = np.bincount(self.kind, self.size0)
        return self

    def step(self, n, consequence=None):
        super().step(n, consequence)
        now = np.bincount(self.kind, self.size0 * self.m)
        self.m = (self.m * np.divide(self.total, now, out=np.ones_like(now), where=now > 0)[self.kind]).astype("f4")
        self.put()


def rule(arm, seed):
    p = l65.rule(G["net"][0], 20 + seed, 300. / (SLOW if arm.startswith(("slow", "both")) else 1), "turns")
    if arm.startswith(("sum", "both")):
        p.__class__ = Summed
        p.keep()
    if arm.endswith("sight"):
        p.a, p.ga = np.flatnonzero(np.isin(G["fly"].type, SIGHT)), 1.
    return p


def life(job):
    arm, pull, seed, seconds = job
    side, rider = 1 if seed % 2 else -1, l123.Rider(seed, True)
    l129.awake(seed, l88.RATE)
    p, last = rule(arm, seed), side * (pull or 120.)
    old = l123.exam(rider, None, last)
    err = rider.ride(p.b, l02.path(8300 + seed, seconds), side * pull, p.goal, p.own, p)[1]
    new = l123.exam(rider, p.m, last)
    np.savez(OUT / f"{arm}_{pull:.0f}_{seed}", err=err, m=p.m, goal=p.goal, pull=side * pull, follow=[old[0], new[0]], turn=[old[1], new[1]])
    return arm, pull, seed, last, (np.abs(err).reshape(-1, len(err) // 10) < 60).mean(1).round(2), old, new


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, G["folder"], arms, pulls = time.time(), sys.argv[1], sys.argv[2].split(","), [float(x) for x in sys.argv[3].split(",")]
    n, seconds = int(sys.argv[4]) if len(sys.argv) > 4 else 7, float(sys.argv[5]) if len(sys.argv) > 5 else 600.
    OUT = OUT if seconds == 600 else Path("out/tmp/l131")
    OUT.mkdir(parents=True, exist_ok=True)
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, pull, seed, last, curve, old, new in pool.imap_unordered(life, [(a, x, 21 + s, seconds) for a in arms for x in pulls for s in range(n)], chunksize=1):
            print(f"{arm:<4} pull {pull:>3.0f} {seed} exam pull {last:.0f} | by tenths {curve} | before: pulled {old[0][0]:.2f} free {old[0][1]:.2f} light {old[1].round()} | after: pulled {new[0][0]:.2f} free {new[0][1]:.2f} light {new[1].round()}", flush=True)
    print(round(time.time() - t), "s")
