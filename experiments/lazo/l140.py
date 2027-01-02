"""L140: the prize comes from the robot's own life (the proposal H13 of the ideas line, on the robot of L138).
The robot of L138 lives 32 episodes. In each a dot appears 40 deg to one side of where it looks, for up to 8 s; the dot is thing A or thing B (their fifth of the seeing Kenyon cells fires on the side where
the dot is, by how much the eye sees it, as in L138). When the robot has held the dot within 20 deg of the front for half a second it has ARRIVED: the thing stays one more second and is gone. Arriving at
thing A fires the prize (PAM01 at 100 Hz, by hand, that second); arriving at thing B fires nothing. Then 5 s with nothing to see. The fly's rule is on all the time. Nobody gives a prize by the calendar.
Born, the robot turns away from any thing (L138): does it ever arrive? Hunger (the fly's walking command CL210 at 100 Hz, as in the hunting line) may take it there.
hungry    hunger on during the life; the fly's whole rule (L139)
fed       no hunger
half      hunger on; the half rule of L137 (dopamine only weakens)
Before and after, the rule off: the looks of L138 (dot alone, thing A, thing B; both sides; 8 s), fed and hungry.
python -m experiments.lazo.l140 FOLDER_OF_F03_LIVES [arms] [cords] [episodes]; python -m experiments.lazo.l140 table"""
import multiprocessing as mp
import os
import sys
import time
from contextlib import contextmanager
from pathlib import Path

import numpy as np

from . import l02, l35, l55, l68, l88, l98, l123, l129
from .centre import Centre
from .l136 import SHARE, SIDES, steps
from .l137 import PRIZE
from .l138 import NEAR, SECONDS, START, WHAT, lived, read
from .learn import MET, Plastic
from .world import STEP, wrap

G, OUT = l02.G, Path("out/lazo/l140")
HUNGER, HOLD, EATS, PAUSE, EPISODES = "CL210", .5, 1., 5., 32
ARMS = dict(hungry=(True, True), fed=(False, True), half=(True, False))       # hunger in the life, the whole rule


@contextmanager
def fired(b, cells):
    """every step of the brain also fires these cells at 100 Hz"""
    run = b.run
    b.run = lambda ms, c, hz, *q, **w: run(ms, np.r_[c, cells], np.r_[hz, np.full(len(cells), 100.)], *q, **w)
    try:
        yield
    finally:
        b.run = run


def live(b, rider, p, centre, things, prize, hunger, order):
    """the episodes in a row, one body, the rule on. Per episode: thing, side, s it took to arrive (nan = it did not), share of the episode with the dot in front"""
    eye, body, now, none, log = l35.Eye(), l123.Pulled("eje", strength=(-1., -1.)), np.zeros(len(rider.dn)), np.zeros(0, int), []

    def step(at, thing, teacher):
        a = np.radians(0. if at is None else at)
        body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), -5. if at is None else .17]
        cells, hz = [eye.cells], [eye(body.look())]
        seen = min(1., eye.near.seen / MET)
        if at is not None and seen > 0:
            left = float(np.clip(.5 + wrap(at - body.gaze()) / 10., 0., 1.))          # in front, within 5 deg, both sides share it
            cells += [thing["left"], thing["right"]]
            hz += [np.full(len(thing["left"]), 100. * seen * left), np.full(len(thing["right"]), 100. * seen * (1. - left))]
        for more in (hunger, teacher):
            cells, hz = cells + [more], hz + [np.full(len(more), 100.)]
        n = b.run(STEP * 1e3, np.concatenate(cells), np.concatenate(hz), p.goal, l55.REST)
        centre.step(n)
        now[:] += (n[rider.dn] / STEP - now) * STEP / .05
        body.act(np.maximum(0, rider.w @ (now * rider.sign)))
        return 0. if at is None else float(wrap(at - body.gaze()))

    b.rest()
    centre.x[:], centre.y[:] = 0., 0.
    for which, side in order:
        at, held, front, took = body.gaze() + side * START, 0, 0, np.nan
        for i in range(steps(SECONDS)):
            near = abs(step(at, things[which], none)) < NEAR
            held, front = (held + 1) * near, front + near
            if held >= steps(HOLD):
                took = (i + 1) * STEP
                break
        if took == took:                                          # it arrived: the thing stays a second, with the prize if it is thing A
            for _ in range(steps(EATS)):
                step(at, things[which], prize if which == 0 else none)
        for _ in range(steps(PAUSE)):
            step(None, None, none)
        log.append((which, side, took, front / (i + 1)))
    centre.put()
    return np.array(log)


def life(job):
    arm, seed, episodes = job
    hungry, whole = ARMS[arm]
    f, rider = G["fly"], l123.Rider(seed, True)
    l129.awake(seed, l88.RATE)
    b = G["net"][0].twin(7700 + seed)
    p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
    kinds, side = f.type.astype(str), f.side.astype(str)
    rng, kc, things = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d"), [{}, {}]
    for s in SIDES:                                               # the same two things as in L136 to L139
        c = rng.permutation(kc[side[kc] == s])
        k = round(SHARE * len(c))
        things[0][s], things[1][s] = np.sort(c[:k]), np.sort(c[k:2 * k])
    hunger, rng = np.flatnonzero(kinds == HUNGER), np.random.default_rng(140 + seed)
    order = np.concatenate([rng.permutation([(0, 1), (1, -1), (0, -1), (1, 1)]) for _ in range(-(-episodes // 4))])[:episodes]
    centre = Centre(b, kinds, order=whole)
    post = kinds[centre.mb][centre.post]
    mine = [np.isin(centre.kc[centre.pre], np.r_[t["left"], t["right"]]) & (post == "MBON27") for t in things]

    def looks():
        fed = lived(b, rider, p, things)
        with fired(b, hunger):
            return fed, lived(b, rider, p, things)

    old = looks()
    log = live(b, rider, p, centre, things, np.flatnonzero(kinds == PRIZE), hunger if hungry else np.zeros(0, int), order)
    kept, new = [float(centre.m[own].mean()) for own in mine], looks()
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{arm}_{seed}.npz", old=old[0], oldhungry=old[1], new=new[0], newhungry=new[1], log=log, kept=kept)
    return arm, seed, [read(x)[0] for x in (*old, *new)], log, kept


def arrivals(log):
    """per thing: how many episodes, in how many it arrived, in how many of the first half and of the second half"""
    out = []
    for k in (0, 1):
        took = log[log[:, 0] == k][:, 2]
        out.append((len(took), int((took == took).sum()), int((took[:len(took) // 2] == took[:len(took) // 2]).sum()), int((took[len(took) // 2:] == took[len(took) // 2:]).sum())))
    return out


def table(arms, seeds):
    for arm in arms:
        z = [np.load(OUT / f"{arm}_{s}.npz") for s in seeds if (OUT / f"{arm}_{s}.npz").exists()]
        if not z:
            continue
        print(f"{arm:<7} {len(z)} cords | arrived at A (first half + second half of its episodes): {[f'{a[0][2]}+{a[0][3]} of {a[0][0]}' for a in map(arrivals, (q['log'] for q in z))]} | at B: {[f'{a[1][2]}+{a[1][3]} of {a[1][0]}' for a in map(arrivals, (q['log'] for q in z))]} | left on MBON27 of A {[round(float(q['kept'][0]), 2) for q in z]} of B {[round(float(q['kept'][1]), 2) for q in z]}")
        for name, key in (("fed, before", "old"), ("hungry, before", "oldhungry"), ("fed, after", "new"), ("hungry, after", "newhungry")):
            r = [read(q[key]) for q in z]
            print(f"        {name:<15} in front:", " | ".join(f"{what} {[round(float(x[0][k]), 2) for x in r]}" for k, what in enumerate(WHAT)), "| the dot ends at:", " | ".join(f"{what} {[round(float(x[1][k])) for x in r]}" for k, what in enumerate(WHAT)))


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    if sys.argv[1] == "table":
        sys.exit(table(ARMS, (21, 22, 23)))
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else ",".join(ARMS)).split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    episodes = int(sys.argv[4]) if len(sys.argv) > 4 else EPISODES
    if episodes != EPISODES:
        OUT = Path(f"out/tmp/l140_{episodes}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed, r, log, kept in pool.imap_unordered(life, [(a, s, episodes) for s in seeds for a in arms], chunksize=1):
            a = arrivals(log)
            print(f"{arm:<7} cord {seed} | in front, dot/A/B: fed {r[0].round(2)} hungry {r[1].round(2)} > fed {r[2].round(2)} hungry {r[3].round(2)} | arrived at A {a[0][2]}+{a[0][3]} of {a[0][0]}, at B {a[1][2]}+{a[1][3]} of {a[1][0]} | left on MBON27 of A {kept[0]:.2f}, of B {kept[1]:.2f} | {round(time.time() - t0)} s", flush=True)
    table(arms, seeds)
    print(round(time.time() - t0), "s")
