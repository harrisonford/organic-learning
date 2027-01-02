"""L166: all a cell knows of itself is its own firing. In L161 to L165 the current of a cell fluctuates because the programme makes it, and the rule reads that fluctuation itself. A cell cannot
tell which part of its current is its own fluctuation: what it has is its firing. Here the trace of l161.Cells is of (the cell's rate - its usual rate), the "rate" credit of learn.py (the form
of Legenstein et al. 2010, doi 10.1523/JNEUROSCI.4284-09.2010: a global reward and the neuron's own noise, with nothing outside the cell telling noise from signal), with learn.py's times
(rate over 0.1 s, its usual value over 1 s). Everything else is L161's: the four cells of the two pursuit roads, the rate, the limit, lives of ten minutes, the looks.
fired    the current still fluctuates by itself (6 mV), and the cell reads only its firing
quiet    nothing fluctuates in these cells: what varies in their firing comes from the rest of the brain
each in three bodies of L161: free (no pull), pull (120 deg/s) and late (the pull, and wheels that answer 0.3 s late: nothing to learn, the control)
In L05 this credit, on the steering synapses, only judged what the cell already did: it stopped a wrong turn and did not make the right one.
python -m experiments.lazo.l166 FOLDER_OF_F03_LIVES [arms] [cords] [seconds]; python -m experiments.lazo.l166 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l68, l88, l98, l123, l129, l132
from .l136 import steps
from .l142 import LONG, PULL
from .l161 import ARMS as BODIES, KINDS, TOP, Celled, Cells, dots, looks, show
from .learn import FAST, SLOW, TRACE, USUAL
from .look_late import Late
from .world import STEP, wrap

G, OUT = l02.G, Path("out/lazo/l166")
ARMS = {f"{a}_{b}": (a == "fired", b) for a in ("fired", "quiet") for b in ("free", "pull", "late")}     # the current fluctuates by itself; the body of L161


class Fired(Cells):
    """l161.Cells, and what the cell keeps track of is its own firing: its rate less its usual rate"""
    def __init__(self, who, seed, eta, noisy):
        super().__init__(who, seed, eta)
        self.y, self.ymean, self.noisy = np.zeros(len(who)), np.zeros(len(who)), noisy

    def own(self):
        return super().own() if self.noisy else self.lift

    def heard(self, n):
        self.y += (n / STEP / 100 - self.y) * STEP / FAST
        self.ymean += (self.y - self.ymean) * STEP / SLOW

    def step(self, seen):
        better = seen - self.usual
        self.usual += better * STEP / USUAL["attempt"]
        self.e += (self.y - self.ymean - self.e) * STEP / TRACE
        self.lift = np.clip(self.lift + self.eta * STEP * self.e * better, -TOP, TOP)


class Hears(Celled):
    """l161.Celled.step, and while they learn the cells are told their own spikes of the step"""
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
            cells.heard(n[cells.who])
            cells.step(self.eye.near.seen)
        return float(wrap(at - self.body.gaze()))


def life(job):
    arm, seed, seconds = job
    f, rider, pull = G["fly"], l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the steering rule on its searching brain
    who = np.concatenate([f.pick(t, s) for t in KINDS for s in ("left", "right")])
    assert len(who) == 2 * len(KINDS), len(who)
    noisy, body = ARMS[arm]
    cells = Fired(who, 161 + seed, p.eta, noisy)                  # the steering rule's own rate
    p.eta *= 0                                                    # the steering rule does not learn; its search stays
    k, lag, wander = BODIES[body]
    tests, errs, lifts, rates = [looks(p, rider, pull, cells, lag)], [], [], []
    r = Hears(p.b, rider, p.goal, k * pull)
    if lag:
        r.body.__class__, r.body.lag = Late, lag
    p.b.rest()
    for i, a in enumerate(dots(wander, seed, seconds, r)):
        if i % steps(10.) == 0:
            lifts.append(cells.lift.copy()), rates.append(cells.ymean * 100)
        errs.append(r.step(a, cells, rule=p, learn=True))
    lifts.append(cells.lift.copy()), rates.append(cells.ymean * 100)
    tests.append(looks(p, rider, pull, cells, lag))
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{arm}_{seed}.npz", tests=np.array(tests), errs=np.array(errs), lifts=np.array(lifts), rates=np.array(rates), pull=pull)
    return arm, seed, pull, np.array(tests), np.array(errs), np.array(lifts)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0 = time.time()
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else ",".join(ARMS)).split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    if sys.argv[1] == "table":
        for arm in arms:
            for s in seeds:
                if (OUT / f"{arm}_{s}.npz").exists():
                    with np.load(OUT / f"{arm}_{s}.npz") as q:
                        show(arm, s, float(q["pull"]), q["tests"], q["errs"], q["lifts"])
        sys.exit()
    G["folder"], seconds = sys.argv[1], float(sys.argv[4]) if len(sys.argv) > 4 else LONG
    if seconds != LONG:
        OUT = Path(f"out/tmp/l166_{seconds:.0f}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for got in pool.imap_unordered(life, [(a, s, seconds) for s in seeds for a in arms], chunksize=1):
            show(*got)
            print(f"    {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
