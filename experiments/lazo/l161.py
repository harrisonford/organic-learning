"""L161: the body writes a cell's own number. The fly's knob is 49 synapses times 3 (look_where), a steady current on the two AOTU019 cells does as much (look_dose), the right size depends on the
body (look_late), and nothing in the robot sets it: the steering rule writes a push by side (look_cells). Here the rule of learn.py is put on a cell and not on its synapses. Each of the four cells
of the fly's two pursuit roads (AOTU019 and AOTU025, left and right) has a current of its own, 0 mV at birth. That current fluctuates by itself (the size and the time of the steering cells' own
fluctuation in learn.py), and the cell keeps the fluctuation that seeing more of the object follows: current += rate * trace(fluctuation) * (seen - its usual value), with the rate, the trace and
the usual value of the steering rule. The steering rule itself does not learn (its search stays). Ten minutes following a dot that wanders:
pull    the body pulls at 120 deg/s
late    the same, and the wheels answer 0.3 s late (look_late)
free    no pull
hold, holdlate    as pull and late, and the dot does not wander: it is put 40 deg to a side of where the robot looks, stays 8 s, then goes to the other side (the dot of the looks where the knob was
        measured). Added after a trial of 20 s and before any life ran: under the pull the newborn robot cannot follow the dot that wanders and has it within 20 deg 0 to 16 % of the time
At birth and at the end, nothing learning and no fluctuation: looks of 8 s with the dot 40 deg to a side, with no pull, with the cord's pull and with its opposite, in the body of the arm.
That cells of the fly learn their own excitability so is a hypothesis (in Aplysia, Brembs et al. 2002, doi 10.1126/science.1069434). The fluctuation is put in by the programme, not made by cells.
python -m experiments.lazo.l161 FOLDER_OF_F03_LIVES [arms] [cords] [seconds]; python -m experiments.lazo.l161 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l68, l88, l98, l123, l129, l132
from .l136 import steps
from .l138 import SECONDS, START
from .l142 import LONG, PULL, Robot
from .learn import HOLD, SIZE, TRACE, USUAL
from .look_late import Late
from .world import STEP, wrap

G, OUT = l02.G, Path("out/lazo/l161")
KINDS, TOP, TRIED = ("AOTU019", "AOTU025"), 10., (0, 1, -1)       # mV the current stays within; the pulls of the looks, in units of the cord's pull
ARMS = dict(pull=(1, 0., True), late=(1, .3, True), free=(0, 0., True), hold=(1, 0., False), holdlate=(1, .3, False))  # the life's pull, in units of the cord's; s the wheels answer late; the dot wanders


class Cells:
    """a number of each cell: a steady current of its own (mV). It fluctuates by itself and keeps the fluctuation that seeing more follows"""
    def __init__(self, who, seed, eta):
        self.who, self.eta, self.rng = who, eta, np.random.default_rng(seed)
        self.lift, self.noise, self.e, self.usual = np.zeros(len(who)), np.zeros(len(who)), np.zeros(len(who)), 0.

    def own(self):
        k = STEP / HOLD
        self.noise += -self.noise * k + SIZE * np.sqrt(2 * k) * self.rng.normal(size=len(self.noise))
        return self.lift + self.noise

    def step(self, seen):
        better = seen - self.usual
        self.usual += better * STEP / USUAL["attempt"]
        self.e += (self.noise / SIZE * .1 - self.e) * STEP / TRACE
        self.lift = np.clip(self.lift + self.eta * STEP * self.e * better, -TOP, TOP)


class Celled(Robot):
    """Robot.step for a dot alone, with a few more cells held by a current of their own"""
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
            cells.step(self.eye.near.seen)
        return float(wrap(at - self.body.gaze()))


def robot(p, rider, pull, lag):
    r = Celled(p.b, rider, p.goal, pull)
    if lag:
        r.body.__class__, r.body.lag = Late, lag
    return r


def looks(p, rider, pull, cells, lag):
    """pull (none, the cord's, its opposite) x side x step: the error, deg (+ = the dot is to the left). Nothing learns, nothing fluctuates"""
    out = []
    for k in TRIED:
        for s in (1, -1):
            r = robot(p, rider, k * pull, lag)
            p.b.rest()
            out.append([r.step(s * START, cells) for _ in range(steps(SECONDS))])
    return np.reshape(out, (len(TRIED), 2, -1))


def dots(wander, seed, seconds, r):
    """where the dot is at each step of the life, deg in the world"""
    if wander:
        yield from l02.path(13200 + seed, seconds)               # the path of L151's first stage
        return
    for i in range(steps(seconds)):                               # the dot of the looks: 40 deg to a side of where the robot looks now, still for 8 s, then to the other side
        if i % steps(SECONDS) == 0:
            at = r.body.gaze() + (1 if i // steps(SECONDS) % 2 == 0 else -1) * START
        yield at


def life(job):
    arm, seed, seconds = job
    f, rider, pull = G["fly"], l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the steering rule on its searching brain
    who = np.concatenate([f.pick(t, s) for t in KINDS for s in ("left", "right")])
    assert len(who) == 2 * len(KINDS), len(who)
    cells = Cells(who, 161 + seed, p.eta)                         # the steering rule's own rate
    p.eta *= 0                                                    # the steering rule does not learn; its search stays
    k, lag, wander = ARMS[arm]
    tests, errs, lifts = [looks(p, rider, pull, cells, lag)], [], []
    r = robot(p, rider, k * pull, lag)
    p.b.rest()
    for i, a in enumerate(dots(wander, seed, seconds, r)):
        if i % steps(10.) == 0:
            lifts.append(cells.lift.copy())
        errs.append(r.step(a, cells, rule=p, learn=True))
    lifts.append(cells.lift.copy())
    tests.append(looks(p, rider, pull, cells, lag))
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{arm}_{seed}.npz", tests=np.array(tests), errs=np.array(errs), lifts=np.array(lifts), pull=pull)
    return arm, seed, pull, np.array(tests), np.array(errs), np.array(lifts)


def show(arm, seed, pull, tests, errs, lifts):
    last = tests[..., steps(2.):]                                 # (born, end) x pull tried x side x step
    mid, sd, e, q = np.median(last, -1), last.std(-1), errs[:len(errs) // 10 * 10].reshape(10, -1), lifts[np.linspace(0, len(lifts) - 1, 11).round().astype(int)]
    print(f"{arm:<8} cord {seed}, its pull {pull:+.0f} | own current at the end, mV (left/right): " + " | ".join(f"{t} {lifts[-1][2 * j]:+.1f}/{lifts[-1][2 * j + 1]:+.1f}" for j, t in enumerate(KINDS)))
    for j, t in enumerate(KINDS):
        print(f"    {t}, mean of its two cells, by tenths of the life: " + " ".join(f"{v:+.1f}" for v in q[:, 2 * j:2 * j + 2].mean(1)))
    print(f"    the dot in the life, by tenths: {' '.join(f'{v:+.0f}' for v in np.median(e, 1))} | within 20 deg: {' '.join(f'{v:.2f}' for v in (np.abs(e) < 20).mean(1))}")
    for i, name in enumerate(("born", "end")):
        print(f"    {name:<4} holds the dot alone at (left/right, sd): " + " | ".join(f"{tag} {mid[i, k, 0]:+.0f}/{mid[i, k, 1]:+.0f} ({sd[i, k, 0]:.0f}/{sd[i, k, 1]:.0f})" for k, tag in enumerate(("no pull", "its pull", "the opposite"))), flush=True)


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
        OUT = Path(f"out/tmp/l161_{seconds:.0f}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for got in pool.imap_unordered(life, [(a, s, seconds) for s in seeds for a in arms], chunksize=1):
            show(*got)
            print(f"    {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
