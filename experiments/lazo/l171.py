"""L171: a cell tries only while its sense speaks (the ideas line's H45). In L169 the four numbered cells learned the cord's pull and its opposite hearing TuTuAa, and at the end held one body,
not two: the number a pull writes, the opposite pull takes away (the AOTU019 that helps: +6.6 > +2.8, +6.3 > +2.4, +3.1 > -1.6 mV). The ideas line's reading: the cell tries with a current of
its own, so it fires and turns the body also when the thing is on the other side of the eye; there every try sends the thing further, the complaint rises and the rule lowers the number. In
its bench of two cells (oye.py) a try that multiplies what the cell hears leaves the number alone while the cell's sense is silent.
Here the life of L169 `tutu` (two things, a prize at thing A; the cord's pull, its opposite, the first again; no play, no hand knob; the four cells hear the two TuTuAa) with the fluctuation
multiplied by how much the cell hears: what excites it through its own synapses (spikes of the cells that excite it, each times its synapse, mV/s, heard over TAU), over FULL, at most 1. As a
current it is what a fluctuation of the strength of those synapses would add. The trace of the rule is of that fluctuation as it was given.
trial   only the fluctuation is multiplied; the number stays a current of the cell's own
gain    the number too: it is the cell's response to what it hears, and does nothing while the cell hears nothing
L169's `tutu` is the same life with the fluctuation as a current, whatever the cell hears.
python -m experiments.lazo.l171 FOLDER_OF_F03_LIVES [arms] [cords] [episodes per stage]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l68, l98, l129, l163, l169
from .l136 import steps
from .l152 import EPISODES
from .l161 import KINDS, TOP
from .learn import HOLD, MET, SIZE, TRACE, USUAL
from .look_ownbrake import SIDES, inputs
from .world import STEP, wrap

G, OUT = l02.G, Path("out/lazo/l171")
ARMS = dict(trial=False, gain=True)                               # whether the number too is multiplied by how much the cell hears
FULL = np.repeat([5370., 4680.], 2)                               # mV/s that count as hearing in full, for the cells of AOTU019 and of AOTU025: what excites the cell of the dot's side while a thing
#                                                                   leaves at 30 deg/s in look_ownbrake (median of the 14 places, mean of the three cords: 5372 and 4679)
TAU = l169.TAU                                                    # s over which it is heard (L169)


class Spoken(l169.Hearing):
    """l169.Hearing, and the fluctuation (in `gain` the number too) is multiplied by how much the cell hears, 0 to 1"""
    def __init__(self, who, seed, eta, tell, both):
        super().__init__(who, seed, eta, tell)
        w = G["net"][0].w
        self.src, self.w, self.both = [], [], both
        for src, slot, _ in G["heard"]:
            m = w[slot] > 0
            self.src.append(src[m]), self.w.append(w[slot][m])
        self.push, self.s, self.tried = np.zeros(len(who)), np.zeros(len(who)), np.zeros(len(who))
        self.spoke, self.ssum = [], np.zeros(len(who))

    def listen(self, n):
        """what excites each cell in this step, through its own synapses"""
        now = np.array([n[src] @ w for src, w in zip(self.src, self.w)]) / STEP
        self.push += (now - self.push) * STEP / TAU
        self.s = np.minimum(1., self.push / FULL)

    def own(self):
        k = STEP / HOLD
        self.noise += -self.noise * k + SIZE * np.sqrt(2 * k) * self.rng.normal(size=len(self.noise))
        self.tried = self.noise * self.s                          # the fluctuation as it is given in this step
        return (self.lift * self.s if self.both else self.lift) + self.tried

    def held(self):
        """in the looks: the number alone, nothing fluctuating"""
        return self.lift * self.s if self.both else self.lift

    def step(self, seen):
        better = seen - self.usual
        self.usual += better * STEP / USUAL["attempt"]
        self.e += (self.tried / SIZE * .1 - self.e) * STEP / TRACE
        self.lift = np.clip(self.lift + self.eta * STEP * self.e * better, -TOP, TOP)
        self.ssum += self.s
        if self.count % steps(10.) == steps(10.) - 1:             # hear() counts after this step
            self.spoke.append(self.ssum / steps(10.))             # how much each cell heard, by 10 s of life
            self.ssum = np.zeros(len(self.s))


def numbered(num):
    """l169.numbered, and the cells listen at every step, in the looks too"""
    def step(self, at, thing=None, fire=(), centre=None, rule=None):
        a = np.radians(0. if at is None else at)
        self.body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), -5. if at is None else .17]
        cells, hz = [self.eye.cells], [self.eye(self.body.look())]
        seen = min(1., self.eye.near.seen / MET)
        if thing is not None and at is not None and seen > 0:
            left = float(np.clip(.5 + wrap(at - self.body.gaze()) / 10., 0., 1.))      # in front, within 5 deg, both sides share it
            cells += [thing["left"], thing["right"]]
            hz += [np.full(len(thing["left"]), self.rate * seen * left), np.full(len(thing["right"]), self.rate * seen * (1. - left))]
        if len(fire):
            cells, hz = cells + [fire], hz + [np.full(len(fire), 100.)]
        own = l55.REST if rule is None else rule.own()
        n = self.b.run(STEP * 1e3, np.concatenate(cells), np.concatenate(hz), np.r_[self.goal, num.who],
                       np.r_[np.broadcast_to(own, len(self.goal)), num.held() if rule is None else num.own()])
        self.now += (n[self.rider.dn] / STEP - self.now) * STEP / .05
        self.body.act(np.maximum(0, self.rider.w @ (self.now * self.rider.sign)))
        num.listen(n)
        if centre is not None:
            centre.step(n)
        if rule is not None:
            rule.step(n, self.eye.near.seen)
            num.hear(n)
        return 0. if at is None else float(wrap(at - self.body.gaze()))
    return step


def life(job):
    arm, seed, _ = job
    tell, made = np.flatnonzero(np.isin(G["fly"].type, l169.TELL["tutu"])), []
    assert len(tell) == 2, len(tell)
    l163.Cells = lambda who, seed, eta: made.append(Spoken(who, seed, eta, tell, ARMS[arm])) or made[0]      # in this process only: L163's life with these cells and this step
    l163.numbered, l163.OUT, l163.ARMS = numbered, OUT, {arm: 0.}
    got = l163.life(job)
    np.save(OUT / f"{arm}_{seed}_heard.npy", np.array(made[0].log))
    np.save(OUT / f"{arm}_{seed}_spoke.npy", np.array(made[0].spoke))
    return got


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else ",".join(ARMS)).split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    episodes = int(sys.argv[4]) if len(sys.argv) > 4 else EPISODES
    if episodes != EPISODES:
        OUT = Path(f"out/tmp/l171_{episodes}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    f = G["fly"]
    G["heard"] = inputs(G["net"][0], f.type.astype(str), np.concatenate([f.pick(t, s) for t in KINDS for s in SIDES]))      # once, before the fork
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed in pool.imap_unordered(life, [(a, s, episodes) for s in seeds for a in arms], chunksize=1):
            print(f"{arm} cord {seed} done | {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
