"""L146: is it hunger's hand? An objection of the Fable line to L140 and L143: with hunger (CL210 at 100 Hz) the robot also learns the thing from the thin side of the map, and that may be a turn that
CL210 asks for through its direct contacts on the descending cells, pushing against the flight, and not hunger raising what the eye says. In the Fable line's cords the turn comes with the three left
CL210 and the four right ones alone raise the eye's answer with no turn.
The life of L140 with the half rule (dopamine only weakens), the map as it is, 64 episodes, and hunger in:
all       every CL210 (L140's `half` arm, twice as long)
left      the left ones only
right     the right ones only
(no hunger at all is L143's `asis`.) Before and after, the rule off: the looks of L138 fed, and with the arm's hunger on. The hand of an arm: where the dot alone ends with its hunger on, minus fed.
python -m experiments.lazo.l146 FOLDER_OF_F03_LIVES [arms] [cords] [episodes]; python -m experiments.lazo.l146 table"""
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
from .l138 import NEAR, lived
from .l140 import HUNGER, fired, live
from .learn import Plastic

G, OUT, EPISODES = l02.G, Path("out/lazo/l146"), 64
ARMS = dict(all=SIDES, left=("left",), right=("right",))


def front(x):
    """what x side (left, right): share of the last 6 s of a look with the dot within 20 deg of the front"""
    return (np.abs(x[..., 0][..., steps(2.):]) < NEAR).mean(-1)


def ends(x):
    """what x side: where the dot is in the last second, deg (+ = to the left of the front)"""
    return x[..., -steps(1.):, 0].mean(-1)


def arrived(log, k, upto=None):
    """for the thing k: arrivals from the left and from the right, and episodes on each side"""
    log = log[:upto]
    return [(int((t[:, 2] == t[:, 2]).sum()), len(t)) for t in (log[(log[:, 0] == k) & (log[:, 1] == s)] for s in (1, -1))]


def life(job):
    arm, seed, episodes = job
    f, rider = G["fly"], l123.Rider(seed, True)
    l129.awake(seed, l88.RATE)
    b = G["net"][0].twin(7700 + seed)
    p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
    kinds, side = f.type.astype(str), f.side.astype(str)
    rng, kc, things = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d"), [{}, {}]
    for s in SIDES:                                               # the same two things as in L136 to L145
        c = rng.permutation(kc[side[kc] == s])
        k = round(SHARE * len(c))
        things[0][s], things[1][s] = np.sort(c[:k]), np.sort(c[k:2 * k])
    hunger, rng = np.flatnonzero((kinds == HUNGER) & np.isin(side, ARMS[arm])), np.random.default_rng(140 + seed)
    order = np.concatenate([rng.permutation([(0, 1), (1, -1), (0, -1), (1, 1)]) for _ in range(-(-episodes // 4))])[:episodes]
    centre = Centre(b, kinds, order=False)
    post, pre = kinds[centre.mb][centre.post], centre.kc[centre.pre]

    def looks():
        fed = lived(b, rider, p, things)
        with fired(b, hunger):
            return fed, lived(b, rider, p, things)

    old = looks()
    log = live(b, rider, p, centre, things, np.flatnonzero(kinds == PRIZE), hunger, order)
    kept, new = [[float(centre.m[np.isin(pre, t[s]) & (post == "MBON27")].mean()) for s in SIDES] for t in things], looks()      # thing x side
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{arm}_{seed}.npz", old=old[0], oldhungry=old[1], new=new[0], newhungry=new[1], log=log, kept=kept, cells=len(hunger))
    return arm, seed, old, new, log, np.array(kept), len(hunger)


def line(old, new, log, kept, cells):
    hand = ends(old[1])[0] - ends(old[0])[0]
    a, b, half = arrived(log, 0), arrived(log, 1), arrived(log, 0, 32)
    show = lambda x: " ".join(f"{v[0]:.2f}/{v[1]:.2f}" for v in front(x))
    return (f"{cells} cells | hand (dot alone, hungry less fed, from the left/right): {hand[0]:+.0f}/{hand[1]:+.0f} deg | arrived at A from the left {a[0][0]} of {a[0][1]}, from the right {a[1][0]} of {a[1][1]} "
            f"(first 32 episodes: {half[0][0]} and {half[1][0]}); at B {b[0][0]} and {b[1][0]} | left on MBON27 of A left/right {kept[0][0]:.2f}/{kept[0][1]:.2f}, of B {kept[1][0]:.2f}/{kept[1][1]:.2f} | "
            f"in front dot/A/B from the left/right, born fed: {show(old[0])}, hungry: {show(old[1])} > after, fed: {show(new[0])}, hungry: {show(new[1])}")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else ",".join(ARMS)).split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    if sys.argv[1] == "table":
        for arm in arms:
            for s in seeds:
                if (OUT / f"{arm}_{s}.npz").exists():
                    q = np.load(OUT / f"{arm}_{s}.npz")
                    print(f"{arm:<5} cord {s} | {line((q['old'], q['oldhungry']), (q['new'], q['newhungry']), q['log'], q['kept'], int(q['cells']))}")
        sys.exit()
    episodes = int(sys.argv[4]) if len(sys.argv) > 4 else EPISODES
    if episodes != EPISODES:
        OUT = Path(f"out/tmp/l146_{episodes}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed, old, new, log, kept, cells in pool.imap_unordered(life, [(a, s, episodes) for s in seeds for a in arms], chunksize=1):
            print(f"{arm:<5} cord {seed} | {line(old, new, log, kept, cells)} | {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
