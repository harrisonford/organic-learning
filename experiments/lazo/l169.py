"""L169: what follows is said by a cell of the map. The cell rule of L161 keeps the fluctuation that seeing more follows, and seeing was one number of the programme (how much dark object the LC10a
fields cover). In L163 the cells learned the pull that leaves the thing where that number falls with distance and not the one that leaves it where the number is flat. The map has a cell that says,
in the whole field, that the thing is leaving: TuTuAa, one a side, the biggest reader of the eye (look_says: about 100 spikes/s while a thing leaves the front, under 6 while it comes). Here the life
of L163's `cells` (two things, a prize at thing A; the cord's pull, its opposite, the first again; 64 episodes each; no hand knob, no play) is lived with the four cells hearing that complaint: the
fluctuation that less complaint follows is kept. Everything else is L163's.
tutu    the four cells hear the two TuTuAa
L163's `cells` is the same life hearing the programme's number.
python -m experiments.lazo.l169 FOLDER_OF_F03_LIVES [arms] [cords] [episodes per stage]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l68, l98, l129, l163
from .l136 import steps
from .l152 import EPISODES
from .l161 import Cells
from .learn import MET
from .world import STEP, wrap

G, OUT = l02.G, Path("out/lazo/l169")
TELL, TAU, UNIT = dict(tutu=("TuTuAa",)), .1, .002                # who complains; s over which it is heard (L35); 100 spikes/s, what one TuTuAa fires while a thing leaves, are worth .2: what the programme's number changes across the field


class Hearing(Cells):
    """l161.Cells, and what follows is the complaint of cells of the map (their spikes/s, summed): less of it is better"""
    def __init__(self, who, seed, eta, tell):
        super().__init__(who, seed, eta)
        self.tell, self.heard, self.log, self.sum, self.count = tell, 0., [], 0., 0

    def hear(self, n):
        self.heard += (n[self.tell].sum() / STEP - self.heard) * STEP / TAU
        self.step(-self.heard * UNIT)
        self.sum, self.count = self.sum + self.heard, self.count + 1
        if self.count % steps(10.) == 0:
            self.log.append(self.sum / steps(10.))                # the complaint heard, by 10 s of life
            self.sum = 0.


def numbered(num):
    """l163.numbered, and in the life the cells are told the spikes of the step and not the programme's number"""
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
                       np.r_[np.broadcast_to(own, len(self.goal)), num.lift if rule is None else num.own()])
        self.now += (n[self.rider.dn] / STEP - self.now) * STEP / .05
        self.body.act(np.maximum(0, self.rider.w @ (self.now * self.rider.sign)))
        if centre is not None:
            centre.step(n)
        if rule is not None:
            rule.step(n, self.eye.near.seen)
            num.hear(n)
        return 0. if at is None else float(wrap(at - self.body.gaze()))
    return step


def life(job):
    arm, seed, _ = job
    tell, made = np.flatnonzero(np.isin(G["fly"].type, TELL[arm])), []
    assert len(tell) == 2, len(tell)
    l163.Cells = lambda who, seed, eta: made.append(Hearing(who, seed, eta, tell)) or made[0]      # in this process only: L163's life with these cells and this step
    l163.numbered, l163.OUT, l163.ARMS = numbered, OUT, {arm: 0.}
    got = l163.life(job)
    np.save(OUT / f"{arm}_{seed}_heard.npy", np.array(made[0].log))
    return got


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else ",".join(TELL)).split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    episodes = int(sys.argv[4]) if len(sys.argv) > 4 else EPISODES
    if episodes != EPISODES:
        OUT = Path(f"out/tmp/l169_{episodes}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed in pool.imap_unordered(life, [(a, s, episodes) for s in seeds for a in arms], chunksize=1):
            print(f"{arm} cord {seed} done | {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
