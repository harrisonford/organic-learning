"""What would the sodium pump do to the see-saw? In motor neurons of the fly larva 5 s of firing leave the cell some 20 mV lower and it takes 15 to 20 s to come back; it counts spikes, whatever
their pattern (Pulver & Griffith 2010, 10.1038/nn.2444). Nobody measured it in the see-saw cells. Here they get it on top of their fast tiredness (L54): a level that rises with every spike
and fades with a time constant of 6 s. PUMP mV at a steady 100 Hz. The brain is held, sees nothing, and is told to search at the most for 40 s.
Prints, every 4 s: rate of the cells of the see-saw, and the swing it gives to the turn (deg/s, standard deviation of means over .1 s).
PUMP@LIT lights them with other mV than the 14 of L54, to find a steady see-saw as soft as the tired one.
look.sh -m experiments.lazo.look_pump PUMP[@LIT],... [seed]"""
import multiprocessing as mp
import os
import sys

import numpy as np

from . import l02, l13, l55, l65, l68, l80
from .l11 import GAIN
from .learn import Plastic
from .world import STEP

G, SLOW = l02.G, 6.


class Pumped(l65.Lit):
    pump, spent = 0., 0.

    def run(self, ms, cells=(), hz=(), biased=(), mv=(), **k):
        self.z += -self.z * STEP / .1 + np.sqrt(2 * STEP / .1) * self.rng.normal(size=len(self.z)) * l55.NOISE
        mine = np.maximum(0, l55.LIT + self.z) * self.level - l55.TIRE * self.tired - self.pump * self.spent
        n = l13.Steered.run(self, ms, cells, hz, np.r_[biased, self.turns], np.r_[np.broadcast_to(mv, len(biased)), mine], **k)
        rate = n[self.turns] / STEP / 100
        self.tired += (rate - self.tired) * STEP / l55.TAU
        self.spent = self.spent + (rate - self.spent) * STEP / SLOW
        return n


def go(job):
    (pump, l55.LIT), seed = job
    b = G["net"][0].twin(seed)
    p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
    with np.load(f"out/lazo/l80/six_own_{seed}.npz") as z:
        p.put(z["m"][list(z["pulls"]).index(-180)])
    b.__class__ = Pumped
    b.light(seed)
    b.pump = pump
    rest, rate, fire, turn, spent = l80.rest(p.goal), np.zeros(2), [], [], []
    for _ in range(round(40 / STEP)):
        n = b.run(STEP * 1e3, (), (), p.goal, rest)
        now = np.array([sum(w * n[ix].mean() for ix, w in G["read"][q]) for q in ("left", "right")]) / STEP
        rate += (now - rate) * STEP / .05
        fire.append(n[b.turns].mean() / STEP), turn.append(-GAIN * (rate[0] - rate[1])), spent.append(float(np.mean(b.spent)) * pump)
    cut = lambda x, f: [round(float(f(y)), 0) for y in np.array_split(np.array(x), 10)]
    return pump, l55.LIT, seed, cut(fire, np.mean), cut(turn, lambda y: y[:len(y) // 5 * 5].reshape(-1, 5).mean(1).std()), cut(spent, np.mean)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    l68.ready()
    seeds = [int(s) for s in (sys.argv[2] if len(sys.argv) > 2 else "44").split(",")]
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 2)), maxtasksperchild=4) as q:
        for pump, lit, seed, *r in q.imap(go, [((float(x.split("@")[0]), float(x.partition("@")[2] or l55.LIT)), s) for x in sys.argv[1].split(",") for s in seeds], chunksize=1):
            print(f"pump {pump:3.0f} lit {lit:.0f} life {seed}, last 30 s: swing {np.mean(r[1][3:]):.0f}", *(f"\n   {k:<22} {[int(v) for v in x]}" for k, x in zip(("see-saw, Hz", "swing of turn, deg/s", "pump, mV"), r)), flush=True)
