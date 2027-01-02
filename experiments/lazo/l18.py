"""L18: does it matter that the wiring is the fly's? Only the inputs of the ten steering cells are shuffled, the rest of the brain stays.
Every source keeps how many of those contacts it makes and how strong, every steering cell keeps how many it gets of each sign.
What is lost is who talks to whom, and with it the mirror symmetry of the two sides. Each seed is a different shuffle and one life.
python -m experiments.lazo.l18 inverted|whole SEEDS [seconds]   (15 minutes, calm rule of L06, then the clean minute as in L15)"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02
from .l05 import episode
from .learn import Plastic

OUT = Path("out/lazo/l18")
G = l02.G
BODY = dict(inverted=-1, whole=1)
PATHS = (94, 95, 96)                                            # those of L15


def shuffled(dst, w, pre, slot, seed, rounds=20):
    """dst with the targets of these synapses swapped in pairs of the same sign, never the same pair of cells twice"""
    rng, new = np.random.default_rng(seed), dst.copy()
    have = set(zip(pre.tolist(), dst[slot].tolist()))
    for sign in (1, -1):
        k = np.flatnonzero(np.sign(w[slot]) == sign)
        for a, b in rng.choice(k, (rounds * len(k), 2)):
            i, j = slot[a], slot[b]
            p, q, s, t = int(pre[a]), int(pre[b]), int(new[i]), int(new[j])
            if p == q or s == t or (p, t) in have or (q, s) in have:
                continue
            have -= {(p, s), (q, t)}
            have |= {(p, t), (q, s)}
            new[i], new[j] = t, s
    return new


def wired(seed, world):
    """a brain with its own shuffle"""
    brain = G["net"][0].twin(world)
    goal = np.unique(np.concatenate([ix for s in G["read"].values() for ix, _ in s]))
    slot = np.flatnonzero(np.isin(brain.dst, goal))
    brain.dst = shuffled(brain.dst, brain.w, np.searchsorted(brain.ptr, slot, side="right") - 1, slot, seed)
    return brain


def clean(brain, m, seed, sign):
    b = brain.twin(300 + seed)
    p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
    p.put(m)
    err, _ = episode(b, p, seed, 60, sign, spin=120. * (seed % 3), learn=False, tries=False)
    return round(float((np.abs(err[500:]) < 60).mean()), 2)


def life(job):
    body, seed, seconds = job
    sign, base = BODY[body], wired(seed, seed)                 # base stays as born: learning copies the synapses it changes
    brain = base.twin(seed)
    one = np.ones(1, "f4")
    born = [clean(base, one, s, sign) for s in PATHS]
    p = Plastic(brain, G["read"], G["lc"], 300., seed, calm=True)
    err, _ = episode(brain, p, 500 + seed, seconds, sign)       # the path and attempts of L15 with this seed
    after = [clean(base, p.m, s, sign) for s in PATHS] if seconds >= 60 else []
    np.savez(OUT / f"{body}_{seed}", err=err, m=p.m, snaps=np.array(p.snaps, "f4"), born=born, after=after)
    return body, seed, born, after, [round(float((np.abs(x) < 60).mean()), 2) for x in np.array_split(err, 15)]


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, body = time.time(), sys.argv[1]
    OUT.mkdir(parents=True, exist_ok=True)
    l02.ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(life, [(body, int(s), float(sys.argv[3]) if len(sys.argv) > 3 else 900) for s in sys.argv[2].split(",")], chunksize=1):
            print(f"{r[0]} shuffle {r[1]}  clean minute at birth {r[2]} mean {np.mean(r[2]):.2f}  after {r[3]} mean {np.mean(r[3]) if r[3] else 0:.2f}  while learning {r[4]}", flush=True)
    print(round(time.time() - t), "s")
