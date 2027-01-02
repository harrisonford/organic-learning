"""L149: what in hunger lets the robot earn its first prize from the side it flees on? In L140 and L146 the hungry robot (CL210 at 100 Hz) arrives at the prized thing from the thin side of the map,
and the sated one never does (L143). L146 showed it is not a turn that hunger asks for. The Fable line's F47: the fly's own arousal cells (pC1d, pC1e) raise the answer to the eye 2.4 times
in its cords without being a walking command, and their siblings pC1a and pC1c do not.
The life of L146 (the half rule, the map as it is, 64 episodes, nobody hungry), and all through it:
state     pC1d and pC1e fired by programme at 100 Hz
other     pC1a and pC1c the same way: a control, siblings that do not raise the eye
gain      no cell fired: what the robot's eye says is multiplied by 2.4, by hand
Before and after, the rule off: the looks of L138 plain, and with the arm's state on.
python -m experiments.lazo.l149 FOLDER_OF_F03_LIVES [arms] [cords] [episodes]; python -m experiments.lazo.l149 table"""
import multiprocessing as mp
import os
import sys
import time
from contextlib import contextmanager
from pathlib import Path

import numpy as np

from . import l02, l35, l68, l88, l98, l123, l129
from .centre import Centre
from .l136 import SHARE, SIDES
from .l137 import PRIZE
from .l138 import lived
from .l140 import fired, live
from .l146 import EPISODES, arrived, ends, front
from .learn import Plastic

G, OUT = l02.G, Path("out/lazo/l149")
ARMS = dict(state=(("pC1d", "pC1e"), 1.), other=(("pC1a", "pC1c"), 1.), gain=((), 2.4))


@contextmanager
def raised(k):
    """what the robot's eye says to its cells, times k (in this process only)"""
    call = l35.Eye.__call__
    l35.Eye.__call__ = lambda self, lum: call(self, lum) * k
    try:
        yield
    finally:
        l35.Eye.__call__ = call


def life(job):
    arm, seed, episodes = job
    types, k = ARMS[arm]
    f, rider = G["fly"], l123.Rider(seed, True)
    l129.awake(seed, l88.RATE)
    b = G["net"][0].twin(7700 + seed)
    p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
    kinds, side = f.type.astype(str), f.side.astype(str)
    rng, kc, things = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d"), [{}, {}]
    for s in SIDES:                                               # the same two things as in L136 to L148
        c = rng.permutation(kc[side[kc] == s])
        n = round(SHARE * len(c))
        things[0][s], things[1][s] = np.sort(c[:n]), np.sort(c[n:2 * n])
    cells, rng = np.flatnonzero(np.isin(kinds, types)), np.random.default_rng(140 + seed)
    order = np.concatenate([rng.permutation([(0, 1), (1, -1), (0, -1), (1, 1)]) for _ in range(-(-episodes // 4))])[:episodes]
    centre = Centre(b, kinds, order=False)
    post, pre = kinds[centre.mb][centre.post], centre.kc[centre.pre]

    def looks():
        plain = lived(b, rider, p, things)
        with fired(b, cells), raised(k):
            return plain, lived(b, rider, p, things)

    old = looks()
    with raised(k):
        log = live(b, rider, p, centre, things, np.flatnonzero(kinds == PRIZE), cells, order)
    kept, new = [[float(centre.m[np.isin(pre, t[s]) & (post == "MBON27")].mean()) for s in SIDES] for t in things], looks()      # thing x side
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{arm}_{seed}.npz", old=old[0], oldon=old[1], new=new[0], newon=new[1], log=log, kept=kept, cells=len(cells))
    return arm, seed, old, new, log, np.array(kept), len(cells)


def line(old, new, log, kept, cells):
    hand = ends(old[1])[0] - ends(old[0])[0]
    a, b, half = arrived(log, 0), arrived(log, 1), arrived(log, 0, 32)
    show = lambda x: " ".join(f"{v[0]:.2f}/{v[1]:.2f}" for v in front(x))
    return (f"{cells} cells | hand (dot alone, the state on less off, from the left/right): {hand[0]:+.0f}/{hand[1]:+.0f} deg | arrived at A from the left {a[0][0]} of {a[0][1]}, from the right {a[1][0]} of {a[1][1]} "
            f"(first 32 episodes: {half[0][0]} and {half[1][0]}); at B {b[0][0]} and {b[1][0]} | left on MBON27 of A left/right {kept[0][0]:.2f}/{kept[0][1]:.2f}, of B {kept[1][0]:.2f}/{kept[1][1]:.2f} | "
            f"in front dot/A/B from the left/right, born, state off: {show(old[0])}, on: {show(old[1])} > after, off: {show(new[0])}, on: {show(new[1])}")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else ",".join(ARMS)).split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    if sys.argv[1] == "table":
        for arm in arms:
            for s in seeds:
                if (OUT / f"{arm}_{s}.npz").exists():
                    q = np.load(OUT / f"{arm}_{s}.npz")
                    print(f"{arm:<5} cord {s} | {line((q['old'], q['oldon']), (q['new'], q['newon']), q['log'], q['kept'], int(q['cells']))}")
        sys.exit()
    episodes = int(sys.argv[4]) if len(sys.argv) > 4 else EPISODES
    if episodes != EPISODES:
        OUT = Path(f"out/tmp/l149_{episodes}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed, old, new, log, kept, cells in pool.imap_unordered(life, [(a, s, episodes) for s in seeds for a in arms], chunksize=1):
            print(f"{arm:<5} cord {seed} | {line(old, new, log, kept, cells)} | {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
