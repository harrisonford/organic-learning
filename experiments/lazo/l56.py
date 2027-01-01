"""L56: born in the wrong body, driving, with the attempts, the judgement and the search from its own cells. The life of L27 and L50: 20 encounters of 45 s
after a target that strolls, nobody puts the robot back within one. The attempts start in CB0500 and DNae005 (L48), as big as the target slips away (L52);
each cell takes credit for what it felt; the rule hears the two AOTU025; while it drives, the ten steering cells rest at the current of L55 and the ten cells
of L54, that inhibit each other across the midline, are lit evenly. The credit does not know about the turns of these.
own: all that. cut: the same without that inhibition. lent: as own, with the signal of the next seed's life, for the rule and for the size of the attempts.
Then six new encounters without learning, as it lived, and the clean minute in place.
python -m experiments.lazo.l56 own|cut|lent SEEDS [encounters]"""
import gc
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l35
from .l13 import Steered
from .l27 import meet
from .l37 import Burst
from .l42 import Bare
from .l48 import ready
from .l52 import Settles
from .l55 import LIT, NOISE, REST, TAU, TIRE, TURNS, across
from .learn import SIZE
from .teach import SLIP, WEIGHT
from .world import STEP

OUT, PATHS = Path("out/lazo/l56"), (216, 217, 218)
G = l02.G


class Lit(Steered):
    """the cells of L54 get the same current on both sides, tire as they fire, and have their own noise"""
    def light(self, seed, cut):
        f = G["fly"]
        self.turns, self.rng = np.flatnonzero(np.isin(f.type, TURNS)), np.random.default_rng((56, seed))
        self.z, self.tired = np.zeros(len(self.turns)), np.zeros(len(self.turns))
        if cut:
            self.w[across(self, self.turns)] = 0

    def run(self, ms, cells=(), hz=(), biased=(), mv=(), **k):
        self.z += -self.z * STEP / .1 + np.sqrt(2 * STEP / .1) * self.rng.normal(size=len(self.z)) * NOISE
        n = super().run(ms, cells, hz, np.r_[biased, self.turns], np.r_[np.broadcast_to(mv, len(biased)), np.maximum(0, LIT + self.z) - TIRE * self.tired], **k)
        self.tired += (n[self.turns] / STEP / 100 - self.tired) * STEP / TAU
        return n


class Walks(Settles):
    def own(self):
        return super().own() + REST


def rule(base, seed, eta, cut):
    p = Walks(base.twin(seed), G["read"], G["lc"], eta, seed).listen(np.arange(1), np.flatnonzero(np.isin(G["fly"].type, SLIP)), 0., WEIGHT)
    p.sizes, p.b.__class__ = [], Lit
    p.b.light(seed, cut)
    return p


def life(job):
    arm, seed, bouts = job
    l35.Eye = Bare                                              # the eye of meet, for the clean minute too; one process per life
    base, heard = G["net"][0].twin(seed), []
    p = rule(base, seed, 300., arm == "cut")
    if arm == "lent":
        with np.load(OUT / f"own_{seed % 7 + 41}.npz") as z:
            lent = z["used"]

    def step(n, consequence=None):
        if arm == "lent":
            Burst.step(p, n, lent[len(heard)])
            p.sizes.append(p.size() / SIZE)
        else:
            Walks.step(p, n, consequence)
        heard.append(p.slip)
    p.step = step
    logs, snaps = [], []
    for k in range(bouts):
        snaps.append(p.m.copy())
        logs.append(meet(p.b, p, seed, k))
    m, log, test, sizes, q = p.m.copy(), np.array(logs), [], np.array(p.sizes, "f4"), None
    del p, step                                                 # each keeps its own copy of the synapses, 60 MB: one at a time
    gc.collect()
    full = bouts > 1
    for k in range(1000, 1006) if full else ():
        q = None
        q = rule(base, 10000 * seed + k, 0., arm == "cut")
        q.m[:] = m
        q.put()
        test.append(meet(q.b, q, seed, k))
    after = [l35.clean(base, m, s, -1) for s in PATHS] if full else []
    touch = [round(float((t[len(t) // 2:, 1] < .3).mean()), 2) for t in test]
    np.savez(OUT / f"{arm}_{seed}", log=log, used=np.array(heard, "f4"), sizes=sizes, m=m, snaps=np.array(snaps, "f4"), test=test, touch=touch, after=after)
    return arm, seed, dict(chase=touch, clean=after, front=(np.abs(log[..., 0]) < 60).mean(1).round(2).tolist(), near=(log[..., 1] < .3).mean(1).round(2).tolist(),
                           tries=sizes.reshape(bouts, -1).mean(1).round(2).tolist())


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, bouts = time.time(), sys.argv[1], int(sys.argv[3]) if len(sys.argv) > 3 else 20
    OUT.mkdir(parents=True, exist_ok=True)
    ready("two")
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, r in pool.imap_unordered(life, [(arm, int(s), bouts) for s in sys.argv[2].split(",")], chunksize=1):
            print(arm, seed, "  ".join(f"{k} {np.mean(v) if len(v) else 0:.2f} {v}" for k, v in r.items()), flush=True)
    print(round(time.time() - t), "s")
