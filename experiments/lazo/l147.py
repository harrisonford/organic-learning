"""L147: does the rule that learns the body straighten a lean that comes from inside the brain?
With a thing's cells fired on both sides at once the robot leans 19 to 29 deg toward the thin side of the map (L144). The steering rule of L132 (`quick`) learns a pull of the body in ten minutes.
A lean is a pull from inside. Ten minutes following a dot on the searching brain of L132, the steering rule on, the map as it is, no pull:
thing     thing A in sight the whole life: its cells of both sides fire together, by how much the eye sees the dot
alone     the dot alone (what ten minutes of the rule do with no lean)
Before and after, on the searching brain and nothing learning: looks of 8 s with the dot 40 deg to one side, three times each: the dot alone, thing A, thing B (never lived with).
Where the correction is left (a question of the ideas line): if after the life the dot ALONE leans the other way, it is one correction for everything and not the thing's.
python -m experiments.lazo.l147 FOLDER_OF_F03_LIVES [arms] [cords] [seconds] [repeats]; python -m experiments.lazo.l147 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l68, l88, l98, l123, l129, l132, l142
from .l136 import SHARE, SIDES, steps
from .l138 import NEAR, SECONDS, START
from .learn import MET
from .world import STEP, wrap

G, OUT, LONG, REPEATS = l02.G, Path("out/lazo/l147"), 600., 3
ARMS, WHAT = ("thing", "alone"), ("dot", "A", "B")


class Robot(l142.Robot):
    def step(self, at, cells=(), rule=None):
        """at: deg in the world where the dot is. cells: fired together by how much the eye sees the dot, whichever side it is on. Returns the error, deg (+ = the dot is to the left)"""
        a = np.radians(at)
        self.body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
        c, hz = [self.eye.cells], [self.eye(self.body.look())]
        seen = min(1., self.eye.near.seen / MET)
        if len(cells) and seen > 0:
            c, hz = c + [cells], hz + [np.full(len(cells), 100. * seen)]
        n = self.b.run(STEP * 1e3, np.concatenate(c), np.concatenate(hz), self.goal, l55.REST if rule is None else rule.own())
        self.now += (n[self.rider.dn] / STEP - self.now) * STEP / .05
        self.body.act(np.maximum(0, self.rider.w @ (self.now * self.rider.sign)))
        if rule is not None:
            rule.step(n, self.eye.near.seen)
        return float(wrap(at - self.body.gaze()))


def looks(p, rider, things, repeats):
    """repeat x what (dot alone, A, B) x side the dot comes from (left, right) x step: the error, deg. The searching brain, nothing learns"""
    out = []
    for _ in range(repeats):
        for cells in (np.zeros(0, int), *things):
            for s in (1, -1):
                r = Robot(p.b, rider, p.goal)
                p.b.rest()
                out.append([r.step(s * START, cells) for _ in range(steps(SECONDS))])
    return np.reshape(out, (repeats, 3, 2, -1))


def read(x):
    """what: share of the last 6 s with the dot within 20 deg of the front, and where the dot is in the last second (deg, + = to the left of the front); mean of sides and repeats"""
    return (np.abs(x[..., steps(2.):]) < NEAR).mean((0, 2, 3)), x[..., -steps(1.):].mean((0, 2, 3))


def life(job):
    arm, seed, seconds, repeats = job
    f, rider = G["fly"], l123.Rider(seed, True)
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the steering rule on its searching brain
    kinds, side = f.type.astype(str), f.side.astype(str)
    rng, kc, things = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d"), [[], []]
    for s in SIDES:                                               # the same two things as in L136 to L146, both sides of each together
        c = rng.permutation(kc[side[kc] == s])
        k = round(SHARE * len(c))
        things[0].append(c[:k]), things[1].append(c[k:2 * k])
    things = [np.sort(np.concatenate(t)) for t in things]
    old = looks(p, rider, things, repeats)
    r, cells = Robot(p.b, rider, p.goal), things[0] if arm == "thing" else np.zeros(0, int)
    err = np.array([r.step(a, cells, p) for a in l02.path(13200 + seed, seconds)])
    new = looks(p, rider, things, repeats)
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{arm}_{seed}.npz", old=old, new=new, err=err, steer=p.m)
    return arm, seed, old, new, err


def line(old, new, err):
    (a, x), (b, y), e = read(old), read(new), err.reshape(10, -1)
    show = lambda near, end: " ".join(f"{w} {end[k]:+.0f} ({near[k]:.2f})" for k, w in enumerate(WHAT))
    return (f"where the dot ends, deg (share of the time in front), before: {show(a, x)} > after: {show(b, y)} | the life by tenths, lean: {' '.join(f'{v:+.0f}' for v in e.mean(1))}; "
            f"in front: {' '.join(f'{v:.2f}' for v in (np.abs(e) < NEAR).mean(1))}")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else ",".join(ARMS)).split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    if sys.argv[1] == "table":
        for arm in arms:
            for s in seeds:
                if (OUT / f"{arm}_{s}.npz").exists():
                    q = np.load(OUT / f"{arm}_{s}.npz")
                    print(f"{arm:<5} cord {s} | {line(q['old'], q['new'], q['err'])}")
        sys.exit()
    seconds, repeats = float(sys.argv[4]) if len(sys.argv) > 4 else LONG, int(sys.argv[5]) if len(sys.argv) > 5 else REPEATS
    if (seconds, repeats) != (LONG, REPEATS):
        OUT = Path(f"out/tmp/l147_{seconds:.0f}_{repeats}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed, old, new, err in pool.imap_unordered(life, [(a, s, seconds, repeats) for s in seeds for a in arms], chunksize=1):
            print(f"{arm:<5} cord {seed} | {line(old, new, err)} | {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
