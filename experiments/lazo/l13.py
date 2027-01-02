"""L13: turning attempts that start in the central complex and reach the steering cells through the fly's own wiring.

PFL3, 12 per side, turn the difference between heading and goal into steering (Mussells Pires et al. 2024). Here a goal that
wanders pushes one side's PFL3 up and the other's down. Given: the wandering, its size and its 0.2 s. From the wiring: everything it does.
credit "copy": each steering cell is told the attempt (as in L05). "local": each cell only has the current that its own PFL3
synapses bring, against its last second. Cells without PFL3 synapses learn nothing under "local".
credit "calm": "copy" with a goal that wanders less the better it goes, as the attempts of L06."""
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l05
from .brain import Spikes
from .learn import HOLD, SIZE, Plastic
from .world import STEP

OUT = Path("out/lazo/l13")
G = l02.G


class Steered(Spikes):
    """Spikes whose PFL3 fire at `next` Hz (left, right) in the coming call only"""
    def __init__(self, graph, left, right):
        super().__init__(graph)
        self.pfl, self.next = (left, right), None

    def twin(self, seed):
        new = super().twin(seed)
        new.__class__, new.pfl, new.next = Steered, self.pfl, None
        return new

    def run(self, ms, cells=(), hz=(), *a, **k):
        if self.next is None:
            return super().run(ms, cells, hz, *a, **k)
        cells, (l, r), (x, y) = np.asarray(cells, "i4"), self.pfl, self.next
        self.next = None
        hz = np.broadcast_to(np.asarray(hz, "f4"), len(cells))
        return super().run(ms, np.r_[cells, l, r].astype("i4"), np.r_[hz, np.full(len(l), x), np.full(len(r), y)].astype("f4"), *a, **k)


class Central(Plastic):
    base, local, surprise = 10., False, None                    # surprise: what of it the cell did not foresee (foresee.py); nobody uses it unless asked

    def __init__(self, brain, *a, **k):
        super().__init__(brain, *a, **k)
        self.z, self.cells = 0., np.concatenate(brain.pfl)
        on = np.zeros((len(self.goal), len(self.cells)))        # contacts of each PFL3 onto each steering cell
        for j, c in enumerate(self.cells):
            i = slice(brain.ptr[c], brain.ptr[c + 1])
            hit = np.isin(brain.dst[i], self.goal)
            on[np.searchsorted(self.goal, brain.dst[i][hit]), j] = brain.w[i][hit]
        self.on, self.fast, self.slow = on / max(on.sum(1).max(), 1e-9), np.zeros(len(self.goal)), np.zeros(len(self.goal))
        self.per = 1. / self.base

    def own(self):
        k = STEP / HOLD
        self.z += -self.z * k + np.sqrt(2 * k) * self.rng.normal()
        z = self.z * self.size() / SIZE                         # the same size as ever without calm
        self.b.next = (max(0., self.base * (1 - z)), max(0., self.base * (1 + z)))     # z > 0: a turn to the left, by the right PFL3
        if not self.local:
            self.noise = SIZE * z * self.turn
        return 0.

    def step(self, n, consequence=None):
        if self.local:
            now = self.on @ n[self.cells] / STEP * self.per                       # 1 when its PFL3 fire at their usual rate
            self.fast += (now - self.fast) * STEP / .1
            self.slow += (self.fast - self.slow) * STEP / 1.
            self.noise = SIZE * (self.fast - self.slow)
            if self.surprise:
                self.noise = self.surprise(self.noise)
        super().step(n, consequence)


def ready(base, local):
    l02.ready([0])
    f = G["fly"]
    G["net"][0] = Steered(f.graph(0), f.pick("PFL3", "left"), f.pick("PFL3", "right"))
    Central.base, Central.local = base, local
    l05.Plastic = Central


def swing(base, seconds=10):
    """how the turn command moves with nothing in view: Hz between the sides"""
    ready(base, False)
    b = G["net"][0].twin(4)
    p = (Central if base else Plastic)(b, G["read"], G["lc"], 0., 4, learn=False)
    d, rate = [], np.zeros(2)
    for _ in range(round(seconds / STEP)):
        n = b.run(STEP * 1e3, [], [], p.goal, p.own())
        now = np.array([sum(s * n[ix].mean() for ix, s in G["read"][k]) for k in ("left", "right")]) / STEP
        rate += (now - rate) * STEP / .05
        d.append(rate[0] - rate[1])
    d = np.array(d[50:])
    x = d - d.mean()
    ac = np.array([(x[k:] * x[:len(x) - k]).mean() for k in range(40)]) / x.var()
    return dict(base=base, lean=round(float(d.mean()), 1), swing=round(float(d.std()), 1), lasts=round(float(np.argmax(ac < 1 / np.e) * STEP), 2))


def main(credit, bases, etas, seeds, seconds):
    t = time.time()
    OUT.mkdir(parents=True, exist_ok=True)
    l05.OUT = OUT
    for base in bases:
        ready(base, credit == "local")
        jobs = [dict(arm=f"{credit}{base:g}x{e:g}", seed=int(s), sign=-1, seconds=seconds, eta=e, calm=credit == "calm") for s in seeds for e in etas]
        with mp.get_context("fork").Pool(7) as pool:
            for j in pool.imap_unordered(l05.life, jobs, chunksize=1):
                l05.show([j])
    print(round(time.time() - t), "s")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    if sys.argv[1] == "swing":
        for b in sys.argv[2:]:
            print(swing(float(b)), flush=True)
    else:
        main(sys.argv[1], *[[float(a) for a in x.split(",")] for x in sys.argv[2:5]], int(sys.argv[5]))
