"""L142: two learnings in one life. The robot learns which thing pays in the fly's learning centre (L140: arriving at it fires the prize), and learns its body with the steering rule of L132 (`quick`: something pulls
it at 120 deg/s to one side for ten minutes while it follows a dot). Each works alone. In one life, one after the other, does either undo the other? They change different synapses (Kenyon cells to the centre's output
cells; the search cells to the 45 output cells that steer), but both end in the same wheels.
things_body   the 32 episodes of L140 with no pull; then the pull comes and the ten minutes
body_things   the ten minutes pulled first; then the 32 episodes, still pulled
mirror        as things_body, but thing B is the one that pays (a control asked by the ideas line: the flight is lopsided, L140)
Looks at birth and after each stage, nothing learning: the dot alone, thing A, thing B, from both sides, 8 s, without the pull and with it.
The looks and the episodes run on a brain without the search; the ten minutes on the searching brain of L132. Both are the same synapses.
python -m experiments.lazo.l142 FOLDER_OF_F03_LIVES [arms] [cords] [seconds of the pulled stage] [episodes]; python -m experiments.lazo.l142 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l35, l55, l68, l88, l98, l123, l129, l132
from .centre import Centre
from .l136 import SHARE, SIDES, steps
from .l137 import PRIZE
from .l138 import NEAR, SECONDS, START, WHAT
from .l140 import EATS, EPISODES, HOLD, PAUSE, arrivals
from .learn import MET
from .world import STEP, wrap

G, OUT = l02.G, Path("out/lazo/l142")
PULL, LONG, RULE = 120., 600., False                                   # the centre's rule: the half that weakens (the other half does not learn in a life, L141)
ARMS = dict(things_body=(("things", "body"), 0), body_things=(("body", "things"), 0), mirror=(("things", "body"), 1))      # the stages in order, and the thing that pays


class Robot:
    """a body, its eye and the cord, under a brain; 20 ms at a time"""
    rate = 100.                                                    # Hz at which the programme fires the cells of a thing fully seen
    def __init__(self, b, rider, goal, pull=0.):
        self.b, self.rider, self.goal = b, rider, goal
        self.eye, self.body, self.now = l35.Eye(), l123.Pulled("eje", strength=(-1., -1.)), np.zeros(len(rider.dn))
        self.body.pull = pull

    def step(self, at, thing=None, fire=(), centre=None, rule=None):
        """at: deg in the world where the dot is, None = nothing to see. thing: the cells the dot lights, by side. fire: cells fired by programme at 100 Hz. Returns the error, deg (+ = the dot is to the left)"""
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
        n = self.b.run(STEP * 1e3, np.concatenate(cells), np.concatenate(hz), self.goal, l55.REST if rule is None else rule.own())
        self.now += (n[self.rider.dn] / STEP - self.now) * STEP / .05
        self.body.act(np.maximum(0, self.rider.w @ (self.now * self.rider.sign)))
        if centre is not None:
            centre.step(n)
        if rule is not None:
            rule.step(n, self.eye.near.seen)
        return 0. if at is None else float(wrap(at - self.body.gaze()))


def looks(b, rider, goal, things, pull):
    """pull (none, this one) x what (dot alone, A, B) x side x step: the error, deg. Nothing learns"""
    out = []
    for x in (0., pull):
        for thing in (None, *things):
            for s in (1, -1):
                r = Robot(b, rider, goal, x)
                b.rest()
                out.append([r.step(s * START, thing) for _ in range(steps(SECONDS))])
    return np.reshape(out, (2, 3, 2, -1))


def front(x):
    """per pull and what: share of the last 6 s with the dot within 20 deg of the front"""
    return (np.abs(x[..., steps(2.):]) < NEAR).mean((-2, -1))


def live(b, rider, goal, centre, things, prize, pays, order, pull):
    """the episodes of L140 in one body, the centre's rule on. Per episode: thing, side, s it took to arrive (nan = it did not), share of the episode with the dot in front"""
    r, none, log = Robot(b, rider, goal, pull), np.zeros(0, int), []
    b.rest()
    centre.x[:], centre.y[:], centre.p[:] = 0., 0., 0.
    for which, side in order:
        at, held, front, took = r.body.gaze() + side * START, 0, 0, np.nan
        for i in range(steps(SECONDS)):
            near = abs(r.step(at, things[which], none, centre)) < NEAR
            held, front = (held + 1) * near, front + near
            if held >= steps(HOLD):
                took = (i + 1) * STEP
                break
        if took == took:                                          # it arrived: the thing stays a second, with the prize if it is the thing that pays
            for _ in range(steps(EATS)):
                r.step(at, things[which], prize if which == pays else none, centre)
        for _ in range(steps(PAUSE)):
            r.step(None, None, none, centre)
        log.append((which, side, took, front / (i + 1)))
    centre.put()
    return np.array(log)


def pulled(p, rider, centre, pull, seed, seconds):
    """following a dot with the pull, the steering rule on, on its searching brain (L132 `quick`); the centre's rule on too. Returns, per tenth of the stage, the share with the dot within 60 deg"""
    r = Robot(p.b, rider, p.goal, pull)
    err = np.array([r.step(a, centre=centre, rule=p) for a in l02.path(13200 + seed, seconds)])
    return (np.abs(err).reshape(10, -1) < 60).mean(1)


def life(job):
    arm, seed, seconds, episodes = job
    stages, pays = ARMS[arm]
    f, rider, pull = G["fly"], l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the steering rule on its searching brain
    b = G["net"][0].twin(7700 + seed)                             # the same synapses with no search: the looks and the episodes
    kinds, side = f.type.astype(str), f.side.astype(str)
    rng, kc, things = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d"), [{}, {}]
    for s in SIDES:                                               # the same two things as in L136 to L141
        c = rng.permutation(kc[side[kc] == s])
        k = round(SHARE * len(c))
        things[0][s], things[1][s] = np.sort(c[:k]), np.sort(c[k:2 * k])
    rng = np.random.default_rng(140 + seed)
    order = np.concatenate([rng.permutation([(0, 1), (1, -1), (0, -1), (1, 1)]) for _ in range(-(-episodes // 4))])[:episodes]
    centre = Centre(b, kinds, order=RULE)
    post = kinds[centre.mb][centre.post]
    mine = [np.isin(centre.kc[centre.pre], np.r_[t["left"], t["right"]]) & (post == "MBON27") for t in things]
    tests, kept, log, curve, now = [looks(b, rider, p.goal, things, pull)], [], None, None, 0.
    for stage in stages:
        if stage == "things":
            log = live(b, rider, p.goal, centre, things, np.flatnonzero(kinds == PRIZE), pays, order, now)
        else:
            curve, now = pulled(p, rider, centre, pull, seed, seconds), pull
        tests.append(looks(b, rider, p.goal, things, pull))
        kept.append([float(centre.m[own].mean()) for own in mine])
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{arm}_{seed}.npz", tests=tests, log=log, curve=curve, kept=kept, pull=pull, steer=p.m)
    return arm, seed, np.array([front(t) for t in tests]), log, curve, np.array(kept)


def table(arms, seeds):
    for arm in arms:
        z = [np.load(OUT / f"{arm}_{s}.npz") for s in seeds if (OUT / f"{arm}_{s}.npz").exists()]
        if not z:
            continue
        a = [arrivals(q["log"]) for q in z]
        print(f"{arm:<12} {len(z)} cords | stages {ARMS[arm][0]}, thing {'AB'[ARMS[arm][1]]} pays | pulled stage, first and last tenth with the dot within 60 deg: {[(round(float(q['curve'][0]), 2), round(float(q['curve'][-1]), 2)) for q in z]}"
              f" | arrived at A {[f'{x[0][2]}+{x[0][3]}' for x in a]} at B {[f'{x[1][2]}+{x[1][3]}' for x in a]} of 8+8 | left on MBON27 after each stage, A {[q['kept'][:, 0].round(2).tolist() for q in z]} B {[q['kept'][:, 1].round(2).tolist() for q in z]}")
        F = np.array([[front(t) for t in q["tests"]] for q in z])             # cords x tests x pull x what
        for k, name in enumerate(("at birth", f"after {ARMS[arm][0][0]}", f"after {ARMS[arm][0][1]}")):
            for j, how in enumerate(("no pull", "pulled")):
                print(f"        {name:<13} {how:<8} in front:", " | ".join(f"{what} {F[:, k, j, i].round(2).tolist()}" for i, what in enumerate(WHAT)))


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    if sys.argv[1] == "table":
        sys.exit(table(ARMS, (21, 22, 23)))
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else ",".join(ARMS)).split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    seconds, episodes = float(sys.argv[4]) if len(sys.argv) > 4 else LONG, int(sys.argv[5]) if len(sys.argv) > 5 else EPISODES
    if (seconds, episodes) != (LONG, EPISODES):
        OUT = Path(f"out/tmp/l142_{seconds:.0f}_{episodes}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed, F, log, curve, kept in pool.imap_unordered(life, [(a, s, seconds, episodes) for s in seeds for a in arms], chunksize=1):
            a = arrivals(log)
            print(f"{arm:<12} cord {seed} | in front dot/A/B, no pull: {' > '.join(str(x.round(2)) for x in F[:, 0])} | pulled: {' > '.join(str(x.round(2)) for x in F[:, 1])} | pulled stage {curve[0]:.2f} to {curve[-1]:.2f} | arrived at A {a[0][2]}+{a[0][3]}, at B {a[1][2]}+{a[1][3]} | MBON27: A {kept[:, 0].round(2)} B {kept[:, 1].round(2)} | {round(time.time() - t0)} s", flush=True)
    table(arms, seeds)
    print(round(time.time() - t0), "s")
