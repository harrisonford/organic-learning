"""L150: a thing that the fly's own eye picks. From L136 on a "thing" was a fifth of the seeing Kenyon cells (KCg-d) of a side, drawn by me. In the map those cells hear the eye of their side
(look_eyeside.py) through a few types of cell, and two groups of those types light Kenyon cells with none in common (look_channels.py). Here a thing is a group of eye types:
thing A   aMe12, MTe30, LTe25          thing B   MTe32, aMe20, MTe40
and its Kenyon cells are those that answer (5 Hz or more) when the programme fires those eye cells of a side for a second at 100 Hz, robot with nothing to see. The map picks which cells; how strongly
they fire in a life is still the plug's (100 Hz times how much the eye sees), because through the eye they answer at about 10 Hz and the output cells stay silent.
The life of L143's `even` arm (the thin side of the learning centre raised by hand, sated, half rule, 32 episodes; arriving at the prized thing fires the prize):
a_pays    thing A is the prized one
b_pays    thing B is
Before and after, the rule off: the looks of L138.
python -m experiments.lazo.l150 FOLDER_OF_F03_LIVES [arms] [cords] [episodes]; python -m experiments.lazo.l150 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129
from .centre import Centre
from .l136 import SIDES, show
from .l137 import PRIZE
from .l138 import lived
from .l140 import EPISODES, live
from .l143 import arrived, front
from .learn import Plastic
from .look_channels import THINGS
from .look_flight import evened
from .world import STEP

G, OUT = l02.G, Path("out/lazo/l150")
ARMS = dict(a_pays=("A", "B"), b_pays=("B", "A"))                 # the prized thing first


def chosen(b, rider, p, kinds, side, types):
    """side -> the Kenyon cells that answer when the eye cells of these types on that side fire"""
    kc, a, z, out = np.flatnonzero(kinds == "KCg-d"), round(.4 / STEP), round(1.4 / STEP), {}
    for s in SIDES:
        b.rest()
        log = show(b, rider, p, [(np.flatnonzero(np.isin(kinds, types) & (side == s)), a, z)], z, watch=[np.array([c]) for c in kc])[1]
        out[s] = kc[log[a + 5:].mean(0) >= 5.]
    b.rest()
    return out


def life(job):
    arm, seed, episodes = job
    f = G["fly"]
    kinds, side = f.type.astype(str), f.side.astype(str)
    evened(G["net"][0], kinds, side, "inout")                     # in this process only: every life is its own fork
    rider = l123.Rider(seed, True)
    l129.awake(seed, l88.RATE)
    b = G["net"][0].twin(7700 + seed)
    p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
    things = [chosen(b, rider, p, kinds, side, THINGS[k]) for k in ARMS[arm]]              # the prized one, the other
    rng = np.random.default_rng(140 + seed)
    order = np.concatenate([rng.permutation([(0, 1), (1, -1), (0, -1), (1, 1)]) for _ in range(-(-episodes // 4))])[:episodes]
    centre = Centre(b, kinds, order=False)
    post, pre = kinds[centre.mb][centre.post], centre.kc[centre.pre]
    old = lived(b, rider, p, things)
    log = live(b, rider, p, centre, things, np.flatnonzero(kinds == PRIZE), np.zeros(0, int), order)
    kept = [[float(centre.m[np.isin(pre, t[s]) & (post == "MBON27")].mean()) for s in SIDES] for t in things]         # (prized, other) x side
    new = lived(b, rider, p, things)
    size = [[len(t[s]) for s in SIDES] for t in things]
    shared = [len(set(things[0][s]) & set(things[1][s])) for s in SIDES]
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{arm}_{seed}.npz", old=old, new=new, log=log, kept=kept, size=size, shared=shared)
    return arm, seed, front(old), front(new), log, kept, size, shared


def line(old, new, log, kept, size, shared):
    a, show = arrived(log), lambda x: " ".join(f"{w} {x[k, 0]:.2f}/{x[k, 1]:.2f}" for k, w in enumerate(("dot", "prized", "other")))
    return (f"Kenyon cells left/right: prized {size[0][0]}/{size[0][1]}, other {size[1][0]}/{size[1][1]}, shared {shared[0]}/{shared[1]} | in front from the left/right, born: {show(old)} > after: {show(new)} | "
            f"arrived at the prized from the left {a[0][0][0]} of {a[0][0][1]}, right {a[0][1][0]} of {a[0][1][1]}; at the other left {a[1][0][0]} of {a[1][0][1]}, right {a[1][1][0]} of {a[1][1][1]} | "
            f"left on MBON27, left/right: prized {kept[0][0]:.2f}/{kept[0][1]:.2f} other {kept[1][0]:.2f}/{kept[1][1]:.2f}")


def table(arms, seeds):
    for arm in arms:
        for s in seeds:
            if (OUT / f"{arm}_{s}.npz").exists():
                q = np.load(OUT / f"{arm}_{s}.npz")
                print(f"{arm:<6} cord {s} | {line(front(q['old']), front(q['new']), q['log'], q['kept'], q['size'], q['shared'])}")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else ",".join(ARMS)).split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    if sys.argv[1] == "table":
        sys.exit(table(arms, seeds))
    episodes = int(sys.argv[4]) if len(sys.argv) > 4 else EPISODES
    if episodes != EPISODES:
        OUT = Path(f"out/tmp/l150_{episodes}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed, old, new, log, kept, size, shared in pool.imap_unordered(life, [(a, s, episodes) for s in seeds for a in arms], chunksize=1):
            print(f"{arm:<6} cord {seed} | {line(old, new, log, kept, size, shared)} | {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
