"""L115: an eye that can be silenced. Until now the program made the cells of the eye fire, so nothing in the brain could stop them: 15,000 inhibitory contacts that
the map puts on the LC10a did nothing. Half of them come from TuTuAa, one cell a side, which hears the LC10a of its eye and inhibits them back.
Here the eye gives each cell a current with noise, as much as makes it fire at that same rate when nobody else speaks to it. Then the brain can quiet it or help it.
Two dots at once, as in L113. Nothing learns; the steering cells have the resting activity of walking in every arm.
walk: nothing else. deaf: nobody reaches the cells of the eye, the connections onto them are cut. The same current without the brain's say: the control.
no25, no19: the two AOTU025, or the two AOTU019, tell nobody anything (H3 of the line of ideas: the first looks to the sides and pulls to the middle, the second to the front).
python -m experiments.lazo.l115 walk,deaf,no25,no19 SEEDS [seconds] [separations]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l35, l65, l68, l98, l113
from .learn import Plastic
from .world import STEP, Rover, wrap

OUT, NOISE, TAU, REFR, LEVEL = Path("out/lazo/l115"), 3., 20., 2.2, 7.       # mV of noise, new every step and for every cell; ms, ms and mV of the cells of the engine
G = l02.G


def steady(hz):
    """mV that make a cell alone fire at hz, without noise"""
    return LEVEL / (1 - np.exp(-(1e3 / np.maximum(hz, 1e-3) - REFR) / TAU))


def rate(mv):
    """Hz of a cell alone with that current"""
    mv = np.asarray(mv, float)
    return np.where(mv > LEVEL, 1e3 / (REFR + TAU * np.log(np.maximum(mv, LEVEL + 1e-9) / np.maximum(mv - LEVEL, 1e-9))), 0.)


def table():
    """the current for each rate once the noise is counted: the mean over the noise of what a cell alone does"""
    mv, z = np.linspace(-10, 40, 1001), np.random.default_rng(0).normal(size=4000) * NOISE
    return mv, np.array([rate(m + z).mean() for m in mv])


class Softly:
    """a world whose eye is heard as a current; the cells given in `cells` are not forced"""
    def __init__(self, brain, seed):
        self.b, self.rng, (self.mv, self.hz) = brain, np.random.default_rng((115, seed)), table()

    def run(self, ms, cells, hz, goal=(), own=()):
        i = np.interp(hz, self.hz, self.mv) + self.rng.normal(size=len(cells)) * NOISE
        return self.b.run(ms, (), (), np.r_[np.asarray(goal, int), cells], np.r_[np.broadcast_to(own, len(goal)), np.maximum(i, 0)])


def cut(brain, src, dst):
    """takes out the connections from src (None: from anybody) onto dst (None: onto anybody); the twin gets its own copy"""
    hit = np.isin(brain.dst, dst) if dst is not None else np.ones(len(brain.dst), bool)
    if src is not None:
        who = np.zeros(len(brain.dst), bool)
        for c in src:
            who[brain.ptr[c]:brain.ptr[c + 1]] = True
        hit &= who
    brain.w = np.where(hit, 0, brain.w).astype("f4")
    return int(hit.sum())


def ride(arm, seed, apart, seconds):
    f, lc, eye = G["fly"], G["lc"], l35.Eye()
    q = Plastic(G["net"][0].twin(10000 * seed + apart), G["read"], lc, 0., 1, learn=False)
    p = l65.Rest(q)
    if arm != "walk":
        cut(q.b, *((None, eye.cells) if arm == "deaf" else (np.flatnonzero(f.type == "AOTU0" + arm[2:]), None)))
    world, body, speed, out, fired = Softly(q.b, seed), Rover(), np.zeros(2), [], np.zeros(f.n)
    who = [np.intersect1d(lc, np.flatnonzero(f.side == s)) for s in ("left", "right")]
    centre = l02.path(seed, seconds)
    for c in centre - centre[0]:
        for k, s in enumerate((1, -1)):
            a = np.radians(c + s * apart / 2)
            body.d.mocap_pos[k] = [.55 * np.cos(a), .55 * np.sin(a), .17]
        x = eye(body.look())
        n = world.run(STEP * 1e3, eye.cells, x, p.goal, p.own())
        fired += n
        now = np.array([sum(s * n[ix].mean() for ix, s in G["read"][k]) for k in ("left", "right")]) / STEP
        speed += (now - speed) * STEP / .05
        turn = l35.GAIN * (speed[0] - speed[1])
        body.drive(0., turn)
        out.append((wrap(body.heading() - c), turn, *(n[w].mean() / STEP for w in who), *(x[np.searchsorted(lc, w)].mean() for w in who)))
    return np.array(out, "f4"), fired / len(out) / STEP


def job(j):
    arm, seed, apart, seconds = j
    log, fired = ride(arm, seed, apart, seconds)
    np.savez(OUT / f"{arm}_{seed}_{apart}", log=log, fired=fired.astype("f4"))
    few = {t: round(float(fired[G["fly"].type == t].mean()), 1) for t in ("TuTuAa", "AOTU025", "AOTU019", "AOTU042")}
    return arm, seed, apart, dict(l113.read(log[:, 0], apart), effort=round(float(np.abs(log[:, 1]).mean())), eye=log[:, 2:4].mean(0).round(1).tolist(), given=log[:, 4:].mean(0).round(1).tolist(), **few)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arms, seeds = time.time(), sys.argv[1].split(","), [int(s) for s in sys.argv[2].split(",")]
    seconds = float(sys.argv[3]) if len(sys.argv) > 3 else 60
    apart = [int(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 else l113.APART
    OUT = OUT if seconds == 60 else OUT.with_name("l115_short")
    OUT.mkdir(parents=True, exist_ok=True)
    l113.two()
    l68.ready()
    l98.setup("steady")
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=4) as pool:
        for arm, seed, s, r in pool.imap(job, [(a, s, d, seconds) for a in arms for s in seeds for d in apart], chunksize=1):
            print(f"{arm} {seed} apart {s:>3}", *(f"{k} {v}" for k, v in r.items()), flush=True)
    print(round(time.time() - t), "s")
