"""L138: what the robot learned about a thing, while it lives with a dot it can see. The robot of L137 (cords of F03, inverted wheels, the 45 output cells awake) follows a dot with the fly's eye and wiring, as always.
Now the dot is thing A or thing B: while the eye sees it, that thing's fifth of the seeing Kenyon cells (KCg-d) fires on the side where the dot is, the more the more of it the eye sees (the plug by hand of L136).
Born, the learning centre turns the robot away from any thing (L136). After the prize on A (L137: on the bench, nothing to see), does it look at A and not at B?
A look: the dot appears 40 deg to one side and stays there 8 s. Read: the share of the last 6 s with the dot within 20 deg of the front, and where the dot is at the end, deg to the side it appeared on
(0 in front, 40 the robot never turned, more it turned away). Both sides; the dot alone (the eye only), thing A, thing B. Before and after the six trials, the rule off.
prize, unprize: as in L137. none: the two things, no prize.
python -m experiments.lazo.l138 FOLDER_OF_F03_LIVES [arms] [cords] [share of the KCg-d in a thing] [trials]; python -m experiments.lazo.l138 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l35, l55, l68, l88, l98, l123, l129
from .centre import Centre
from .l136 import SHARE, SIDES, TRIALS, steps
from .l137 import PRIZE, teach
from .learn import MET, Plastic
from .world import STEP, wrap

G, OUT = l02.G, Path("out/lazo/l138")
START, SECONDS, NEAR = 40., 8., 20.
WHAT = ("dot", "A", "B")


def look(b, rider, p, thing, start):
    """the error, deg (+ = the dot is to the left of the front), and how much of the dot the eye sees, every step"""
    eye, body, now, out, e = l35.Eye(), l123.Pulled("eje", strength=(-1., -1.)), np.zeros(len(rider.dn)), [], start
    a = np.radians(start)
    b.rest()
    for _ in range(steps(SECONDS)):
        body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
        cells, hz = eye.cells, eye(body.look())
        seen = min(1., eye.near.seen / MET)
        if thing is not None and seen > 0:
            left = float(np.clip(.5 + e / 10., 0., 1.))          # in front, within 5 deg, both sides share it
            cells = np.r_[cells, thing["left"], thing["right"]]
            hz = np.r_[hz, np.full(len(thing["left"]), 100. * seen * left), np.full(len(thing["right"]), 100. * seen * (1. - left))]
        n = b.run(STEP * 1e3, cells, hz, p.goal, l55.REST)
        now += (n[rider.dn] / STEP - now) * STEP / .05
        body.act(np.maximum(0, rider.w @ (now * rider.sign)))
        e = float(wrap(start - body.gaze()))
        out.append((e, seen))
    return np.array(out, "f4")


def lived(b, rider, p, things):
    """what x side x step x (error, seen)"""
    return np.array([[look(b, rider, p, thing, s * START) for s in (1, -1)] for thing in (None, *things)])


def read(x):
    """per what: share of the last 6 s in front, and where the dot ends, deg to the side it appeared on (mean of the two sides)"""
    e = x[..., 0] * np.array([1., -1.])[None, :, None]
    return (np.abs(e[:, :, steps(2.):]) < NEAR).mean((1, 2)), e[:, :, -steps(1.):].mean((1, 2))


def life(job):
    arm, seed, share, trials = job
    f, rider = G["fly"], l123.Rider(seed, True)
    l129.awake(seed, l88.RATE)
    b = G["net"][0].twin(7700 + seed)
    p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
    kinds, side = f.type.astype(str), f.side.astype(str)
    rng, kc, things = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d"), [{}, {}]
    for s in SIDES:                                               # the same two things as in L136 and L137
        c = rng.permutation(kc[side[kc] == s])
        k = round(share * len(c))
        things[0][s], things[1][s] = np.sort(c[:k]), np.sort(c[k:2 * k])
    centre = Centre(b, kinds)
    old = lived(b, rider, p, things)
    teach(b, rider, p, centre, things[0], things[1], np.flatnonzero(kinds == PRIZE) if arm != "none" else np.zeros(0, int), "unpaired" if arm == "unprize" else "paired", trials, [])
    post = kinds[centre.mb][centre.post]
    kept = [float(centre.m[np.isin(centre.kc[centre.pre], np.r_[t["left"], t["right"]]) & (post == "MBON27")].mean()) for t in things]
    new = lived(b, rider, p, things)
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{arm}_{seed}.npz", old=old, new=new, kept=kept)
    return arm, seed, read(old), read(new), kept


def table(arms, seeds):
    for arm in arms:
        z = [np.load(OUT / f"{arm}_{s}.npz") for s in seeds if (OUT / f"{arm}_{s}.npz").exists()]
        if not z:
            continue
        old, new = [read(q["old"]) for q in z], [read(q["new"]) for q in z]
        for k, what in enumerate(WHAT):
            print(f"{arm:<8} {what:<3} | in front, before {[round(float(o[0][k]), 2) for o in old]} after {[round(float(o[0][k]), 2) for o in new]} | the dot ends at, before {[round(float(o[1][k])) for o in old]} after {[round(float(o[1][k])) for o in new]}")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    if sys.argv[1] == "table":
        sys.exit(table(("prize", "unprize", "none"), (21, 22, 23)))
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else "prize,unprize,none").split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    share, trials = float(sys.argv[4]) if len(sys.argv) > 4 else SHARE, int(sys.argv[5]) if len(sys.argv) > 5 else TRIALS
    if (share, trials) != (SHARE, TRIALS):
        OUT = Path(f"out/tmp/l138_{share}_{trials}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed, old, new, kept in pool.imap_unordered(life, [(a, s, share, trials) for s in seeds for a in arms], chunksize=1):
            print(f"{arm:<8} cord {seed} | in front, dot/A/B: before {old[0].round(2)} after {new[0].round(2)} | the dot ends at: before {old[1].round()} after {new[1].round()} | left on MBON27 of A {kept[0]:.2f}, of B {kept[1]:.2f} | {round(time.time() - t0)} s", flush=True)
    table(arms, seeds)
    print(round(time.time() - t0), "s")
