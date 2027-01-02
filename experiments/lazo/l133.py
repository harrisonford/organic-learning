"""L133: does it take the fly's own wiring between the see-saw and the output cells? L132 learns to resist a pull in the 45 output cells that the map names, because the six see-saw cells reach them. Here the same lives, but the
contacts of the see-saw onto the output cells are dealt again, once per life. Each see-saw cell keeps how many it has and how strong, and the same cells still meet: what changes is which output cells they are.
dealt    any output cell can take the place of any other
within   only one of the same side of the body: left and right are kept, who it is is not
The cells that learn are found as in L129, by the contacts they feel, and there are as many of them; each finds its own resting current before birth. Exams as in L132.
pilot: how far the see-saw moves the robot in each, nothing learns.
python -m experiments.lazo.l133 FOLDER_OF_F03_LIVES pilot[:within,dealt]|RULE-dealt,RULE-within PULL [lives: 21,22] [seconds]     RULE: an arm of L132"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l68, l88, l98, l123, l129, l132

OUT, G = Path("out/lazo/l133"), l02.G


def deal(how, seed):
    """this process's brain only"""
    f, b, rng = G["fly"], G["net"][0], np.random.default_rng((133, seed))
    dn, new = l123.Rider(seed, True).dn, np.arange(f.n if hasattr(f, "n") else len(f.type))
    for group in ([dn] if how == "dealt" else [dn[f.side[dn] == s] for s in np.unique(f.side[dn])]) if how != "fly" else []:
        new[group] = rng.permutation(group)
    b.dst = b.dst.copy()
    for c in np.flatnonzero(np.isin(f.type, l55.TURNS)):
        i = slice(b.ptr[c], b.ptr[c + 1])
        b.dst[i] = new[b.dst[i]]
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    return sum(len(x[0][0]) for x in G["map"].values())


def pilot(job):
    how, seed = job
    n, rider = deal(how, seed), l123.Rider(seed, True)
    goal = l129.awake(seed, l88.RATE)
    return how, seed, n, l129.shake(rider, goal), l123.exam(rider, None, 120. if seed % 2 else -120., light=False)[0]


def life(job):
    (arm, how), pull, seed, seconds = job
    deal(how, seed)
    l132.OUT = OUT / how
    return (how, *l132.life(((arm, pull), seed, seconds)))


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, G["folder"], what = time.time(), sys.argv[1], sys.argv[2]
    seeds = [int(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 else range(21, 28)
    pull, seconds = float(sys.argv[3]), float(sys.argv[5]) if len(sys.argv) > 5 else 600.
    OUT = OUT if seconds == 600 else Path("out/tmp/l133")
    l68.ready()
    l98.setup("steady")
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        if what.startswith("pilot"):
            for how, seed, n, moved, follow in pool.imap(pilot, [(h, s) for s in seeds for h in (what[6:] or "fly,within,dealt").split(",")], chunksize=1):
                print(f"{how:<6} {seed}: {n} cells feel the see-saw, and it moves the robot {moved:.0f} deg/s | at birth: pulled {follow[0]:.2f} free {follow[1]:.2f}", flush=True)
        else:
            arms = [tuple(x.split("-")) for x in what.split(",")]
            for _, how in arms:
                (OUT / how).mkdir(parents=True, exist_ok=True)
            for how, arm, pull, seed, last, curve, old, new in pool.imap_unordered(life, [(a, pull, s, seconds) for a in arms for s in seeds], chunksize=1):
                print(f"{arm}-{how:<6} pull {pull:>3.0f} {seed} exam pull {last:.0f} | by tenths {curve} | before: pulled {old[0][0]:.2f} free {old[0][1]:.2f} light {old[1].round()} | after: pulled {new[0][0]:.2f} free {new[0][1]:.2f} light {new[1].round()}", flush=True)
    print(round(time.time() - t), "s")
