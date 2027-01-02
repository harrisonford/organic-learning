"""L173: each cell hears its brake at its own scale, and the cells are all that depend on the eye. In L170 each of four cells chosen by hand (AOTU019 and AOTU025, one a side) kept the fluctuation
that less of its own brake follows, and the robot learned the two pulls with nothing passed by the programme. Two things were still given by hand: which cells, and what 1 mV/s of brake is worth
(taken from a look). With that unit the number touched its limit in the three cords and moved where there was nothing to learn. Here the cell sets the unit itself: it keeps how much its brake
usually varies (the mean size of "better" over a minute) and hears "better" as a share of that. What one usual variation is worth is one number for every cell: the usual variation of the
programme's number in the lives where the rule was first put on a cell (look_loud). With no unit by signal the rule can go in any cell:
scale    the staged life of L163 `cells`, L169 `tutu` and L170 `brake` (two things, a prize at thing A; the cord's pull, its opposite, the first again), the four cells
many     the same life, the 295 cells for which the eye is more than .05 of the input (L165's list; the four are among them)
late, latemany    the control where there is nothing to learn: L161's ten minutes with a dot alone and wheels that answer .3 s late, with the four cells and with the 295
That a cell rescales what it hears to the range of its input is measured in the fly's motion cell H1 (Brenner et al. 2000, doi 10.1016/s0896-6273(00)81205-2), over times from tens of
milliseconds to minutes (Fairhall et al. 2001, doi 10.1038/35090500). That these cells do it, and that their own excitability learns from it, are hypotheses.
python -m experiments.lazo.l173 FOLDER_OF_F03_LIVES [arms] [cords] [episodes per stage, or seconds of the control]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l98, l129, l161, l163, l165, l169, l170
from .l136 import steps
from .l142 import LONG
from .l152 import EPISODES
from .l161 import KINDS, TOP, Cells
from .learn import SIZE, TRACE, USUAL
from .look_ownbrake import SIDES
from .world import STEP

G, OUT = l02.G, Path("out/lazo/l173")
ARMS = dict(scale=False, many=True, late=False, latemany=True)    # whether the cells are all that depend on the eye
TAU = l169.TAU                                                    # s over which the brake is heard (L169)
MINUTE = 60.                                                      # s over which a cell keeps how much its brake usually varies: several episodes, a tenth of a stage
RANGE = .045                                                      # what one usual variation is worth to the rule: the mean size of "better" of the programme's number in four lives of L161 (look_loud: .034 to .050)


def brakes(b, kinds, who):
    """every braking synapse onto the cells of `who`: (which cell of the list it reaches, the cell it comes from, its slot)"""
    at = np.full(b.n, -1)
    at[who] = np.arange(len(who))
    slot = np.flatnonzero((at[b.dst] >= 0) & (b.w < 0))
    src = np.searchsorted(b.ptr, slot, side="right") - 1
    assert not np.char.startswith(kinds[src], "KC").any()         # none is a synapse the learning centre changes
    return at[b.dst[slot]], src, slot


class Scaled(Cells):
    """l161.Cells. What follows is the brake each cell receives (less is better), heard as a share of how much that brake usually varies for that cell"""
    def __init__(self, who, seed, eta):
        super().__init__(who, seed, eta)
        self.row, self.src, slot = G["brake"][len(who) > 4]
        self.w = np.abs(G["net"][0].w[slot])                      # this life's synapses; nothing in the life changes the ones these cells hear
        n = len(who)
        self.heard, self.usual, self.spread, self.age = np.zeros(n), np.zeros(n), np.zeros(n), 0
        self.log, self.sum = [], np.zeros((2, n))

    def hear(self, n):
        now = np.bincount(self.row, self.w * n[self.src], len(self.who)) / STEP
        self.heard += (now - self.heard) * STEP / TAU
        self.step(-self.heard)
        self.sum += [self.heard, self.spread]
        if self.age % steps(10.) == 0:
            self.log.append(self.sum / steps(10.))                # the brake each cell heard and what it took for its usual variation, by 10 s of life
            self.sum = np.zeros_like(self.sum)

    def step(self, seen):
        better = seen - self.usual
        self.usual = self.usual + better * STEP / USUAL["attempt"]
        self.age += 1
        self.spread += (np.abs(better) - self.spread) * max(STEP / MINUTE, 1 / self.age)      # a plain mean until a minute has been lived
        share = np.divide(better, self.spread, out=np.zeros(len(better)), where=self.spread > 0)
        self.e += (self.noise / SIZE * .1 - self.e) * STEP / TRACE
        self.lift = np.clip(self.lift + self.eta * STEP * self.e * share * RANGE, -TOP, TOP)


def life(job):
    arm, seed, _ = job
    made = []
    build = lambda who, seed, eta: made.append(Scaled(G["many"] if ARMS[arm] else who, seed, eta)) or made[0]      # in this process only; the four cells are the first of the long list
    if arm.startswith("late"):
        l161.Cells, l161.Celled, l161.OUT, l161.ARMS = build, l170.Heard, OUT, {arm: l161.ARMS["late"]}
        got = l161.life(job)[:2]
    else:
        l163.Cells, l163.numbered, l163.OUT, l163.ARMS = build, l169.numbered, OUT, {arm: 0.}
        got = l163.life(job)
    np.save(OUT / f"{arm}_{seed}_heard.npy", np.array(made[0].log))
    return got


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else "scale,many").split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    late, long = [a.startswith("late") for a in arms], any(ARMS[a] for a in arms)
    assert RANGE is not None and len(set(late)) == 1, "the control is a life of another length and runs apart"
    whole = LONG if late[0] else EPISODES
    size = float(sys.argv[4]) if len(sys.argv) > 4 else whole
    if size != whole:
        OUT = Path(f"out/tmp/l173_{size:.0f}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    f, b = G["fly"], G["net"][0]
    four, kinds = np.concatenate([f.pick(t, s) for t in KINDS for s in SIDES]), f.type.astype(str)
    G["brake"] = {False: brakes(b, kinds, four)}                  # once, before the fork
    if long:
        many = l165.many()
        assert np.isin(four, many).all()
        G["many"] = np.r_[four, many[~np.isin(many, four)]]
        G["brake"][True] = brakes(b, kinds, G["many"])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed in pool.imap_unordered(life, [(a, s, size if late[0] else int(size)) for s in seeds for a in arms], chunksize=1):
            print(f"{arm} cord {seed} done | {round(time.time() - t0)} s", flush=True)
    if long:
        np.savez(OUT / "who.npz", who=G["many"], kind=kinds[G["many"]], side=f.side.astype(str)[G["many"]])
    print(round(time.time() - t0), "s")
