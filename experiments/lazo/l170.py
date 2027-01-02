"""L170: what follows is in the cell's own input. In L169 the four numbered cells (AOTU019 and AOTU025, one a side) learned the pulls when what follows was the firing of TuTuAa, and the
programme passed that firing to the rule. In the map TuTuAa hardly touches the four cells; AOTU041, which says the same, brakes them directly (look_ownbrake). Here each cell hears only what
arrives at its own synapses: the fluctuation that less brake follows is kept. Nothing is passed to the rule from outside the cell.
Two lives, both lived before with the programme's number and with TuTuAa:
brake   the staged life of L163 `cells` and L169 `tutu` (two things, a prize at thing A; the cord's pull, its opposite, the first again; no play, no hand knob)
told    the same life, and each cell hears only the part of its brake that AOTU041 gives it (a cell cannot tell one speaker from another: this arm says how much of `brake` is that cell)
whole   the same life, and each cell hears all that reaches it, what excites it and what brakes it, without sign (the ideas line's proposal, its H44)
late    the control where there is nothing to learn: L161's ten minutes with a dot alone and wheels that answer .3 s late, hearing the brake. A number that moves there moves without the body
python -m experiments.lazo.l170 FOLDER_OF_F03_LIVES [arms] [cords] [episodes per stage, or seconds of `late`]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l68, l98, l129, l161, l163, l169
from .l136 import steps
from .l142 import LONG
from .l152 import EPISODES
from .l161 import KINDS, Cells
from .look_ownbrake import SIDES, inputs
from .world import STEP, wrap

G, OUT = l02.G, Path("out/lazo/l170")
ARMS = dict(brake="brake", told="told", whole="whole", late="brake")      # what a cell hears: all that brakes it, only what look_ownbrake.TELL[0] (AOTU041) brakes it with, or all that reaches it
TAU = l169.TAU                                                    # s over which it is heard (L169)
UNIT = dict(brake=.2 / 2800, told=.2 / 2350, whole=.2 / 7850)     # what 1 mV/s is worth: the swing of each signal on AOTU019 of the dot's side in the look (leaving less coming at 30 deg/s, median of the
#                                                                   14 places, mean of the three cords: 2808, 2353 and 7849 mV/s) is worth .2, as the swing of TuTuAa was in L169


class Own(Cells):
    """l161.Cells, and for each cell what follows is the brake that cell receives (mV/s that its braking synapses give it): less of it is better"""
    def __init__(self, who, seed, eta, what):
        super().__init__(who, seed, eta)
        w = G["net"][0].w                                         # this life's synapses; nothing in the life changes the ones these four cells hear
        self.src, self.w, self.unit = [], [], UNIT[what]
        for src, slot, told in G["heard"]:
            m = np.ones(len(slot), bool) if what == "whole" else (w[slot] < 0) & (told[0] if what == "told" else True)
            self.src.append(src[m]), self.w.append(np.abs(w[slot][m]))
        self.heard, self.log, self.sum, self.count = np.zeros(len(who)), [], np.zeros(len(who)), 0

    def hear(self, n):
        now = np.array([n[src] @ w for src, w in zip(self.src, self.w)]) / STEP
        self.heard += (now - self.heard) * STEP / TAU
        self.step(-self.heard * self.unit)
        self.sum, self.count = self.sum + self.heard, self.count + 1
        if self.count % steps(10.) == 0:
            self.log.append(self.sum / steps(10.))                # the brake each cell heard, by 10 s of life
            self.sum = np.zeros(len(self.heard))


class Heard(l161.Celled):
    """l161.Celled.step, and while it learns the cells are told the spikes of the step and not the programme's number"""
    def step(self, at, cells, rule=None, learn=False):
        a = np.radians(at)
        self.body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
        own = l55.REST if rule is None else rule.own()
        n = self.b.run(STEP * 1e3, self.eye.cells, self.eye(self.body.look()), np.r_[self.goal, cells.who],
                       np.r_[np.broadcast_to(own, len(self.goal)), cells.own() if learn else cells.lift])
        self.now += (n[self.rider.dn] / STEP - self.now) * STEP / .05
        self.body.act(np.maximum(0, self.rider.w @ (self.now * self.rider.sign)))
        if rule is not None:
            rule.step(n, self.eye.near.seen)
        if learn:
            cells.hear(n)
        return float(wrap(at - self.body.gaze()))


def life(job):
    arm, seed, _ = job
    made = []
    build = lambda who, seed, eta: made.append(Own(who, seed, eta, ARMS[arm])) or made[0]      # in this process only
    if arm == "late":
        l161.Cells, l161.Celled, l161.OUT, l161.ARMS = build, Heard, OUT, dict(late=l161.ARMS["late"])
        got = l161.life(job)[:2]
    else:
        l163.Cells, l163.numbered, l163.OUT, l163.ARMS = build, l169.numbered, OUT, {arm: 0.}
        got = l163.life(job)
    np.save(OUT / f"{arm}_{seed}_heard.npy", np.array(made[0].log))
    return got


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else "brake").split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    assert all(UNIT[ARMS[a]] is not None for a in arms) and ("late" not in arms or arms == ["late"]), "the unit comes from the look; `late` is a life of another length and runs alone"
    whole = LONG if arms == ["late"] else EPISODES
    size = float(sys.argv[4]) if len(sys.argv) > 4 else whole
    if size != whole:
        OUT = Path(f"out/tmp/l170_{size:.0f}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    f = G["fly"]
    G["heard"] = inputs(G["net"][0], f.type.astype(str), np.concatenate([f.pick(t, s) for t in KINDS for s in SIDES]))      # once, before the fork
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed in pool.imap_unordered(life, [(a, s, size if a == "late" else int(size)) for s in seeds for a in arms], chunksize=1):
            print(f"{arm} cord {seed} done | {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
