"""L168: a cell's own is what it fires beyond what its input asked for (the ideas line's H39). In L161 the rule reads the fluctuation the programme puts in the cell's current; a cell cannot read
that. In L166 it reads its firing less its usual firing, which also moves with what the cell only hears. Here the trace of l161.Cells is of (what the cell fired - what its input asked for). What
the input asks is a line over the synaptic current the cell received (the spikes of the cells that talk to it, times their contacts), which the cell fits as it lives: the slope fast, the floor
slow (in a neuron with a tree, what its dendrite predicts of its soma; Urbanczik and Senn 2014, doi 10.1016/j.neuron.2013.11.030, a model). The fluctuation of the current stays, as in L161:
it is what the line cannot explain. Everything else is L166's: the four cells of the two pursuit roads, the rate, the limit, lives of ten minutes, the looks.
rest      the three bodies of L161: free (no pull), pull (120 deg/s) and late (the pull, and wheels that answer 0.3 s late: nothing to learn, the control)
python -m experiments.lazo.l168 FOLDER_OF_F03_LIVES [arms] [cords] [seconds]; python -m experiments.lazo.l168 table"""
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
from .learn import FAST, LATELY, TRACE, USUAL
from .look_late import Late
from .world import STEP, wrap

G, OUT = l02.G, Path("out/lazo/l168")
ARMS = {f"rest_{b}": b for b in ("free", "pull", "late")}         # the body of L161
FIT, BASE = 5., .2                                                # 1/s: how fast the cell fits the slope and the floor of its line (the ideas line's bench: slope fast, floor slow)


class Rest(Cells):
    """l161.Cells, and what the cell keeps track of is what it fired beyond what its input asked for"""
    def __init__(self, who, seed, eta, b):
        super().__init__(who, seed, eta)
        at = [np.flatnonzero(b.dst == c) for c in who]                                # the contacts each cell receives
        self.src, self.w = [np.searchsorted(b.ptr, i, side="right") - 1 for i in at], [b.w[i].astype(float) for i in at]
        z = np.zeros(len(who))
        self.y, self.x, self.size, self.fit, self.base, self.err, self.left = z.copy(), z.copy(), z.copy(), z.copy(), z.copy(), z.copy(), z.copy()

    def heard(self, n):
        """n: the spikes of every cell of the brain in this step"""
        self.y += (n[self.who] / STEP / 100 - self.y) * STEP / FAST                   # what it fires, as learn.py counts it
        self.x += (np.array([w @ n[s] for s, w in zip(self.src, self.w)]) - self.x) * STEP / FAST      # what it received, over the same time
        self.size += (self.x ** 2 - self.size) * STEP / LATELY                        # the usual size of what it receives
        self.err = self.y - np.maximum(self.fit * self.x + self.base, 0)              # what it fired beyond what its input asked for
        self.fit += FIT * STEP * self.err * self.x / np.maximum(np.maximum(self.size, self.x ** 2), 1e-12)      # a step of the slope never larger than the error asks
        self.base += BASE * STEP * self.err
        self.left += (self.err ** 2 - self.left) * STEP / LATELY

    def step(self, seen):
        better = seen - self.usual
        self.usual += better * STEP / USUAL["attempt"]
        self.e += (self.err - self.e) * STEP / TRACE
        self.lift = np.clip(self.lift + self.eta * STEP * self.e * better, -TOP, TOP)


class Told(Celled):
    """l161.Celled.step, and while they learn the cells are told the spikes of the step"""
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
            cells.heard(n)
            cells.step(self.eye.near.seen)
        return float(wrap(at - self.body.gaze()))


def life(job):
    arm, seed, seconds = job
    f, rider, pull = G["fly"], l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the steering rule on its searching brain
    who = np.concatenate([f.pick(t, s) for t in KINDS for s in ("left", "right")])
    assert len(who) == 2 * len(KINDS), len(who)
    cells = Rest(who, 161 + seed, p.eta, p.b)                     # the steering rule's own rate, and the fluctuations of L161
    p.eta *= 0                                                    # the steering rule does not learn; its search stays
    k, lag, wander = BODIES[ARMS[arm]]
    tests, errs, lifts, fits = [looks(p, rider, pull, cells, lag)], [], [], []
    r = Told(p.b, rider, p.goal, k * pull)
    if lag:
        r.body.__class__, r.body.lag = Late, lag
    p.b.rest()
    keep = lambda: (lifts.append(cells.lift.copy()), fits.append(np.array([cells.fit * np.sqrt(cells.size), cells.base, cells.left, cells.y])))
    for i, a in enumerate(dots(wander, seed, seconds, r)):
        if i % steps(10.) == 0:
            keep()
        errs.append(r.step(a, cells, rule=p, learn=True))
    keep()
    tests.append(looks(p, rider, pull, cells, lag))
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{arm}_{seed}.npz", tests=np.array(tests), errs=np.array(errs), lifts=np.array(lifts), fits=np.array(fits), pull=pull)
    return arm, seed, pull, np.array(tests), np.array(errs), np.array(lifts), np.array(fits)[-1]


def say(got):
    show(*got[:6])
    slope, floor, left, y = got[6]
    print("    the cell's line at the end (cell by cell): slope x the usual size of its input " + " ".join(f"{v:+.2f}" for v in slope) + " | floor " + " ".join(f"{v:+.2f}" for v in floor)
          + " | what it leaves unexplained (rms, in 100 Hz) " + " ".join(f"{v:.3f}" for v in np.sqrt(left)) + " | firing (100 Hz) " + " ".join(f"{v:.2f}" for v in y), flush=True)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0 = time.time()
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else ",".join(ARMS)).split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    if sys.argv[1] == "table":
        for arm in arms:
            for s in seeds:
                if (OUT / f"{arm}_{s}.npz").exists():
                    with np.load(OUT / f"{arm}_{s}.npz") as q:
                        say((arm, s, float(q["pull"]), q["tests"], q["errs"], q["lifts"], q["fits"][-1]))
        sys.exit()
    G["folder"], seconds = sys.argv[1], float(sys.argv[4]) if len(sys.argv) > 4 else LONG
    if seconds != LONG:
        OUT = Path(f"out/tmp/l168_{seconds:.0f}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for got in pool.imap_unordered(life, [(a, s, seconds) for s in seeds for a in arms], chunksize=1):
            say(got)
            print(f"    {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
