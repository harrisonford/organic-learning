"""L65: the see-saw of the attempts made by the connectome. Until now the program wrote it: a wandering number that lit CB0500 and DNae005 of one side or
the other. Here nothing of that is left. Ten cells of the LAL (CB0757, LAL124, LAL125/LAL108) get the same current on both sides, tire, have their own noise,
and take turns because the wiring makes each side inhibit the other (L54). Each side silences DNa02, DNg13, DNa01 and DNae005 of the other, so the robot turns.
The steering cells have the resting activity of L55. Each takes credit for what it felt from those ten cells. The rule hears the two AOTU025.
turns: the ten cells are always lit; only the wiring can quiet them (the sight of the target fires VES041, which inhibits CB0757). Nothing measures how it goes.
uneasy: they are lit as much as the target slips away (L44). cut: as turns, without the inhibition between the sides. lent: as turns, the signal of another life.
Inverted body, on the pivot. Exam: the resting activity stays, the ten cells are dark and nothing learns.
born: the exams of a brain that learned nothing; one seed is enough, the brain is the same.
python -m experiments.lazo.l65 turns|uneasy|cut|lent|born SEEDS [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l13, l35, l55
from .l37 import Burst
from .l43 import Least
from .l52 import Settles
from .learn import SIZE
from .teach import SLIP, WEIGHT
from .world import STEP

OUT, FEW, USUAL = Path("out/lazo/l65"), 10, 25. / 3             # contacts under which a cell does not feel them; Hz. The ten cells fire at 22 to 28 Hz. A third
#                                                                 of that makes what a cell feels as big as in L48, 6 mV, so the rule learns at the same pace
PATHS = (241, 242, 243)
G = l02.G


class Lit(l13.Steered):
    """the ten cells with the current, tiredness and noise of L54, scaled by level"""
    def light(self, seed, cut=False):
        self.turns, self.rng, self.level = np.flatnonzero(np.isin(G["fly"].type, l55.TURNS)), np.random.default_rng((65, seed)), 1.
        self.z, self.tired = np.zeros(len(self.turns)), np.zeros(len(self.turns))
        if cut:
            self.w[l55.across(self, self.turns)] = 0

    def run(self, ms, cells=(), hz=(), biased=(), mv=(), **k):
        self.z += -self.z * STEP / .1 + np.sqrt(2 * STEP / .1) * self.rng.normal(size=len(self.z)) * l55.NOISE
        mine = np.maximum(0, l55.LIT + self.z) * self.level - l55.TIRE * self.tired
        n = super().run(ms, cells, hz, np.r_[biased, self.turns], np.r_[np.broadcast_to(mv, len(biased)), mine], **k)
        self.tired += (n[self.turns] / STEP / 100 - self.tired) * STEP / l55.TAU
        return n


class Turns(Settles):
    uneasy = False

    def __init__(self, brain, *a, **k):
        super().__init__(brain, *a, **k)
        on = np.zeros((len(self.goal), len(self.cells)))        # what each of the ten brings to each steering cell; they inhibit, so it is negative
        for j, c in enumerate(self.cells):
            i = slice(brain.ptr[c], brain.ptr[c + 1])
            hit = np.isin(brain.dst[i], self.goal)
            np.add.at(on[:, j], np.searchsorted(self.goal, brain.dst[i][hit]), brain.w[i][hit])
        r = np.abs(on).sum(1, keepdims=True)
        self.on, self.per, self.sizes = np.divide(on, r, out=np.zeros_like(on), where=r > FEW * .275), 1. / USUAL, []

    def own(self):
        self.b.level = self.size() / SIZE if self.uneasy else 1.
        return l55.REST


def ready():
    l02.ready([0])
    f = G["fly"]
    turns = np.flatnonzero(np.isin(f.type, l55.TURNS))
    G["net"][0] = l13.Steered(f.graph(0), turns[f.side[turns] == "left"], turns[f.side[turns] == "right"])
    l13.Central.local = True                                    # each steering cell credits what it felt from the ten cells, nobody tells it


def rule(base, seed, eta, arm, m=None):
    p = Turns(base.twin(seed), G["read"], G["lc"], eta, seed).listen(np.arange(1), np.flatnonzero(np.isin(G["fly"].type, SLIP)), 0., WEIGHT)
    p.b.__class__, p.uneasy = Lit, arm == "uneasy"
    p.b.light(seed, arm == "cut")
    if m is not None:
        p.m[:] = m
        p.put()
    return p


class Rest:
    """no attempts and nothing learns; the steering cells keep their resting activity"""
    def __init__(self, p):
        self.goal, self.slip = p.goal, 0.

    def own(self):
        return l55.REST

    def step(self, n, consequence=None):
        pass

    m = np.zeros(0)


def clean(base, m, path, sign=-1, seconds=60):
    from .learn import Plastic
    p = Plastic(base.twin(300 + path), G["read"], G["lc"], 0., 1, learn=False)
    p.put(m)
    return round(float((np.abs(l35.ride(p.b, path, seconds, sign, Rest(p), spin=120. * (path % 3))[0][500:]) < 60).mean()), 2)


def life(job):
    arm, seed, seconds = job
    base, lent = G["net"][0].twin(seed), None
    if arm == "born":
        after = [clean(base, None, s) for s in PATHS]
        np.savez(OUT / f"born_{seed}", after=after)
        return arm, seed, dict(clean=after), []
    p = rule(base, seed, 300., arm)
    if arm == "lent":
        with np.load(OUT / f"turns_{seed % 7 + 41}.npz") as z:
            lent = z["used"]
        p.step = lambda n, consequence: Burst.step(p, n, consequence)
    err, used, where, snaps = l35.ride(p.b, 6500 + seed, seconds, -1, p, lent, pivot=True)
    m, sizes = p.m.copy(), np.array(p.sizes, "f4")
    after = [clean(base, m, s) for s in PATHS] if seconds >= 60 else []
    np.savez(OUT / f"{arm}_{seed}", err=err, used=used, where=where, snaps=snaps, m=m, after=after, sizes=sizes)
    part = lambda x: [round(float(y.mean()), 2) for y in np.array_split(x, 15)] if len(x) else []
    moved = np.unique(G["fly"].type[p.goal[p.post]][np.abs(m - 1) > .2])
    return arm, seed, dict(clean=after, living=part(np.abs(err) < 60), slips=part(sizes)), [str(t) for t in moved]


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, seconds = time.time(), sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 1800
    OUT.mkdir(parents=True, exist_ok=True)
    ready()
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, r, moved in pool.imap_unordered(life, [(arm, int(s), seconds) for s in sys.argv[2].split(",")], chunksize=1):
            print(arm, seed, "  ".join(f"{k} {np.mean(v) if len(v) else 0:.2f} {v}" for k, v in r.items()), "| moved onto", *moved, flush=True)
    print(round(time.time() - t), "s")
