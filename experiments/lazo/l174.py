"""L174: everything inside the cell. In L170 each of the four numbered cells (AOTU019 and AOTU025, one a side) kept the fluctuation that less of its own brake follows, and the robot learned
the two pulls with nothing passed by the programme; the opposite pull still took away part of what the first wrote (.48, .19 and .91 of the number of the AOTU019 that helped). In L171 (the
ideas line's H45) the cell tried only while what excites it spoke, hearing TuTuAa through the programme, and the opposite pull took away almost nothing (.03 in two cords). Here the two
together, and both signals arrive at the cell's own synapses: what excites the cell says when to try (the fluctuation is multiplied by how much the cell hears, L171 `trial`), and what brakes
it says whether the try served (the fluctuation that less brake follows is kept, L170 `brake`, with its unit).
inside   the staged life of L163, L169, L170 and L171 (two things, a prize at thing A; the cord's pull, its opposite, the first again; no play, no hand knob)
L170's `brake` is the same life trying whatever the cell hears; L171's `trial` is the same life hearing TuTuAa.
python -m experiments.lazo.l174 FOLDER_OF_F03_LIVES [arms] [cords] [episodes per stage]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l98, l129, l163, l170, l171
from .l136 import steps
from .l152 import EPISODES
from .l161 import KINDS
from .look_ownbrake import SIDES, inputs
from .world import STEP

G, OUT = l02.G, Path("out/lazo/l174")
ARMS = ("inside",)
TAU, UNIT = l170.TAU, l170.UNIT["brake"]                          # s over which the brake is heard, and what 1 mV/s of it is worth (L170)


class Inside(l171.Spoken):
    """l171.Spoken (the fluctuation is multiplied by how much the cell hears of what excites it), and what follows is the brake the cell receives, as in l170.Own"""
    def __init__(self, who, seed, eta):
        super().__init__(who, seed, eta, np.zeros(0, int), False)
        w = G["net"][0].w                                         # this life's synapses; nothing in the life changes the ones these four cells hear
        self.bsrc, self.bw = [], []
        for src, slot, _ in G["heard"]:
            m = w[slot] < 0
            self.bsrc.append(src[m]), self.bw.append(-w[slot][m])
        self.heard, self.sum = np.zeros(len(who)), np.zeros(len(who))

    def hear(self, n):
        now = np.array([n[src] @ w for src, w in zip(self.bsrc, self.bw)]) / STEP
        self.heard += (now - self.heard) * STEP / TAU
        self.step(-self.heard * UNIT)
        self.sum, self.count = self.sum + self.heard, self.count + 1
        if self.count % steps(10.) == 0:
            self.log.append(self.sum / steps(10.))                # the brake each cell heard, by 10 s of life
            self.sum = np.zeros(len(self.heard))


def life(job):
    arm, seed, _ = job
    made = []
    l163.Cells = lambda who, seed, eta: made.append(Inside(who, seed, eta)) or made[0]      # in this process only: L163's life with these cells and L171's step
    l163.numbered, l163.OUT, l163.ARMS = l171.numbered, OUT, {arm: 0.}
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
        OUT = Path(f"out/tmp/l174_{episodes}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    f = G["fly"]
    G["heard"] = inputs(G["net"][0], f.type.astype(str), np.concatenate([f.pick(t, s) for t in KINDS for s in SIDES]))      # once, before the fork
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed in pool.imap_unordered(life, [(a, s, episodes) for s in seeds for a in arms], chunksize=1):
            print(f"{arm} cord {seed} done | {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
