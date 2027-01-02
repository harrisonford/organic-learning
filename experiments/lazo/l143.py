"""L143: is "it earns the prize by itself" the thin side of the map? (asked by the ideas line in its review of the pull request of L134 to L141)
One side of the learning centre is thin in the map: a thing's cells of the right make on MBON32 and MBON35 (toward) 0.28 of the contacts that the left's make, and the right MBON32 says a third of what the left
one says further down (the ideas line's count). The newborn flees a thing on the right four times more (L140), never arrives from there, and all its first prizes come from the left.
The life of L140 (32 episodes; arriving at thing A fires the prize), sated, the half rule (dopamine only weakens), three arms:
asis      the map as it is, the episodes of L140 (half on each side)
right     the map as it is, the thing always on the right
even      the thin side raised by hand to the other side's sum of contacts (look_flight.evened, `inout`), the episodes of L140. A control by hand: nobody knows that the fly is like that
Before and after, the rule off: the looks of L138, read side by side.
python -m experiments.lazo.l143 FOLDER_OF_F03_LIVES [arms] [cords] [episodes]; python -m experiments.lazo.l143 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129
from .centre import Centre
from .l136 import SHARE, SIDES, steps
from .l137 import PRIZE
from .l138 import NEAR, WHAT, lived
from .l140 import EPISODES, live
from .learn import Plastic
from .look_flight import evened

G, OUT = l02.G, Path("out/lazo/l143")
ARMS = dict(asis=(0, False), right=(-1, False), even=(0, True))               # the side every episode starts on (0 = as in L140), the thin side raised by hand


def front(x):
    """what x side (left, right): share of the last 6 s of a look with the dot within 20 deg of the front"""
    return (np.abs(x[..., 0][:, :, steps(2.):]) < NEAR).mean(2)


def arrived(log):
    """thing x side (left, right): in how many episodes it arrived, of how many"""
    return [[(int((t[:, 2] == t[:, 2]).sum()), len(t)) for t in (log[(log[:, 0] == k) & (log[:, 1] == s)] for s in (1, -1))] for k in (0, 1)]


def life(job):
    arm, seed, episodes = job
    where, even = ARMS[arm]
    f = G["fly"]
    kinds, side = f.type.astype(str), f.side.astype(str)
    by = evened(G["net"][0], kinds, side, "inout") if even else {}             # in this process only: every life is its own fork
    rider = l123.Rider(seed, True)
    l129.awake(seed, l88.RATE)
    b = G["net"][0].twin(7700 + seed)
    p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
    rng, kc, things = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d"), [{}, {}]
    for s in SIDES:                                               # the same two things as in L136 to L142
        c = rng.permutation(kc[side[kc] == s])
        k = round(SHARE * len(c))
        things[0][s], things[1][s] = np.sort(c[:k]), np.sort(c[k:2 * k])
    rng = np.random.default_rng(140 + seed)
    order = np.concatenate([rng.permutation([(0, 1), (1, -1), (0, -1), (1, 1)]) for _ in range(-(-episodes // 4))])[:episodes]
    if where:
        order[:, 1] = where
    centre = Centre(b, kinds, order=False)
    post, pre = kinds[centre.mb][centre.post], centre.kc[centre.pre]
    old = lived(b, rider, p, things)
    log = live(b, rider, p, centre, things, np.flatnonzero(kinds == PRIZE), np.zeros(0, int), order)
    kept = [[float(centre.m[np.isin(pre, t[s]) & (post == "MBON27")].mean()) for s in SIDES] for t in things]         # thing x side
    new = lived(b, rider, p, things)
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{arm}_{seed}.npz", old=old, new=new, log=log, kept=kept, by=str(by))
    return arm, seed, front(old), front(new), log, kept, by


def line(old, new, log, kept):
    a, show = arrived(log), lambda x: " ".join(f"{w} {x[k, 0]:.2f}/{x[k, 1]:.2f}" for k, w in enumerate(WHAT))
    return (f"in front from the left/right, born: {show(old)} > after: {show(new)} | arrived at A from the left {a[0][0][0]} of {a[0][0][1]}, right {a[0][1][0]} of {a[0][1][1]}; "
            f"at B left {a[1][0][0]} of {a[1][0][1]}, right {a[1][1][0]} of {a[1][1][1]} | left on MBON27, left/right: A {kept[0][0]:.2f}/{kept[0][1]:.2f} B {kept[1][0]:.2f}/{kept[1][1]:.2f}")


def table(arms, seeds):
    for arm in arms:
        for s in seeds:
            if (OUT / f"{arm}_{s}.npz").exists():
                q = np.load(OUT / f"{arm}_{s}.npz")
                print(f"{arm:<6} cord {s} | {line(front(q['old']), front(q['new']), q['log'], q['kept'])}")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    if sys.argv[1] == "table":
        sys.exit(table(ARMS, (21, 22, 23)))
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else ",".join(ARMS)).split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    episodes = int(sys.argv[4]) if len(sys.argv) > 4 else EPISODES
    if episodes != EPISODES:
        OUT = Path(f"out/tmp/l143_{episodes}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed, old, new, log, kept, by in pool.imap_unordered(life, [(a, s, episodes) for s in seeds for a in arms], chunksize=1):
            print(f"{arm:<6} cord {seed} | {line(old, new, log, kept)} | {by} | {round(time.time() - t0)} s", flush=True)
    table(arms, seeds)
    print(round(time.time() - t0), "s")
