"""L145: can the robot change its mind? The thing that paid stops paying and the other one pays.
The life of L143 on the even map (the thin side of the learning centre raised by hand, look_flight.evened `inout`; there the sated robot learns by itself in 3 of 3), sated, in two stages of 32 episodes:
first arriving at thing A fires the prize, then arriving at thing B does and A pays nothing. The rule of the learning centre:
half      dopamine only weakens what a firing Kenyon cell says (L137). Nothing comes back
restore   and dopamine on a SILENT Kenyon cell brings its synapse back toward its born strength, as fast as it weakens (centre.py order="restore": Berry et al. 2018, Cohn et al. 2015, Aso and Rubin 2016)
slow      the same, four times slower (BACK .25): no paper gives the speed
At birth and after each stage, the rule off: the looks of L138 three times, read side by side.
python -m experiments.lazo.l145 FOLDER_OF_F03_LIVES [arms] [cords] [episodes per stage] [repeats of the looks]; python -m experiments.lazo.l145 table"""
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

G, OUT = l02.G, Path("out/lazo/l145")
ARMS, REPEATS = dict(half=(False, 0.), restore=("restore", 1.), slow=("restore", .25)), 3      # the centre's rule, and how fast dopamine alone restores beside how fast it weakens


def front(x):
    """what x side (left, right): share of the last 6 s of the looks with the dot within 20 deg of the front, mean of the repeats"""
    return (np.abs(x[..., 0][..., steps(2.):]) < NEAR).mean((0, -1))


def arrived(log, k):
    """for the thing k: arrivals from the left and from the right, and episodes on each side"""
    return [(int((t[:, 2] == t[:, 2]).sum()), len(t)) for t in (log[(log[:, 0] == k) & (log[:, 1] == s)] for s in (1, -1))]


def life(job):
    arm, seed, episodes = job
    rule, back = ARMS[arm]
    f = G["fly"]
    kinds, side = f.type.astype(str), f.side.astype(str)
    evened(G["net"][0], kinds, side, "inout")                     # in this process only: every life is its own fork
    rider = l123.Rider(seed, True)
    l129.awake(seed, l88.RATE)
    b = G["net"][0].twin(7700 + seed)
    p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
    rng, kc, things = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d"), [{}, {}]
    for s in SIDES:                                               # the same two things as in L136 to L143
        c = rng.permutation(kc[side[kc] == s])
        k = round(SHARE * len(c))
        things[0][s], things[1][s] = np.sort(c[:k]), np.sort(c[k:2 * k])
    rng = np.random.default_rng(140 + seed)
    order = lambda: np.concatenate([rng.permutation([(0, 1), (1, -1), (0, -1), (1, 1)]) for _ in range(-(-episodes // 4))])[:episodes]
    centre = Centre(b, kinds, order=rule, back=back)
    post, pre = kinds[centre.mb][centre.post], centre.kc[centre.pre]
    kept = lambda: [[float(centre.m[np.isin(pre, t[s]) & (post == "MBON27")].mean()) for s in SIDES] for t in things]      # thing x side
    looks = lambda: np.array([lived(b, rider, p, things) for _ in range(REPEATS)])
    tests, logs, keeps, prize, none = [looks()], [], [], np.flatnonzero(kinds == PRIZE), np.zeros(0, int)
    for pays in (0, 1):                                           # live pays the first thing of the list it is given
        log = live(b, rider, p, centre, things if pays == 0 else things[::-1], prize, none, order())
        if pays:
            log[:, 0] = 1 - log[:, 0]                             # back to thing A = 0, thing B = 1
        logs.append(log), keeps.append(kept()), tests.append(looks())
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{arm}_{seed}.npz", tests=np.array(tests), logs=np.array(logs), kept=np.array(keeps))
    return arm, seed, np.array([front(x) for x in tests]), np.array(logs), np.array(keeps)


def line(near, logs, kept):
    show = lambda x: " ".join(f"{w} {x[k, 0]:.2f}/{x[k, 1]:.2f}" for k, w in enumerate(WHAT))
    went = lambda log, k: "+".join(f"{a}" for a, _ in arrived(log, k))
    return (f"in front from the left/right, born: {show(near[0])} > after A paid: {show(near[1])} > after B paid: {show(near[2])} | arrivals left+right, while A paid: at A {went(logs[0], 0)}, at B {went(logs[0], 1)}; "
            f"while B paid: at A {went(logs[1], 0)}, at B {went(logs[1], 1)} | left on MBON27 left/right, after A paid: A {kept[0][0][0]:.2f}/{kept[0][0][1]:.2f} B {kept[0][1][0]:.2f}/{kept[0][1][1]:.2f}; "
            f"after B paid: A {kept[1][0][0]:.2f}/{kept[1][0][1]:.2f} B {kept[1][1][0]:.2f}/{kept[1][1][1]:.2f}")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else ",".join(ARMS)).split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    if sys.argv[1] == "table":
        for arm in arms:
            for s in seeds:
                if (OUT / f"{arm}_{s}.npz").exists():
                    q = np.load(OUT / f"{arm}_{s}.npz")
                    print(f"{arm:<7} cord {s} | {line(np.array([front(x) for x in q['tests']]), q['logs'], q['kept'])}")
        sys.exit()
    episodes = int(sys.argv[4]) if len(sys.argv) > 4 else EPISODES
    if len(sys.argv) > 5:
        REPEATS = int(sys.argv[5])
    if episodes != EPISODES or len(sys.argv) > 5:
        OUT = Path(f"out/tmp/l145_{episodes}_{REPEATS}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed, near, logs, kept in pool.imap_unordered(life, [(a, s, episodes) for s in seeds for a in arms], chunksize=1):
            print(f"{arm:<7} cord {seed} | {line(near, logs, kept)} | {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
