"""L96: what did the second body teach, how hard or which? Asked by the reader of L82. Between the first and the second body of L82 each synapse onto the ten steering cells changed size.
Here that change is split in two. gain: twenty numbers, how much more (or less) excitation and how much inhibition each of the ten cells gets in all, put on the brain of the first
body by multiplying all its synapses of that cell and sign alike. pattern: the brain of the second body with those twenty numbers taken out, so only which synapses weigh is new.
Nothing learns. The six encounters of L82, with its pull and without it. Whole and untouched brains are in L82.
python -m experiments.lazo.l96 SEEDS"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l61, l68, l70, l80
from .l45 import Hurt
from .l82 import pull

OUT, FROM = Path("out/lazo/l96"), "out/lazo/l82/own_{}.npz"
G = l02.G


def split(w0, post, m1, m2):
    """gain and pattern, as sizes of every synapse. In each of the groups (a steering cell, a sign) gain has the whole strength of m2 and the proportions of m1; pattern the contrary"""
    group = post * 2 + (w0 > 0)
    a, b = (np.bincount(group, np.abs(w0) * m) for m in (m1, m2))
    f = np.divide(b, a, out=np.ones_like(b), where=a > 0)[group]
    return m1 * f, m2 / f, f


def slots(b):
    """the synapses in the order of the rule of learn.py: size at birth, and which of the ten they are on"""
    goal = np.unique(np.concatenate([ix for s in G["read"].values() for ix, _ in s]))
    mine = np.zeros(b.n, bool)
    mine[goal] = True
    at = np.flatnonzero(mine[b.dst])
    return b.w[at], np.searchsorted(goal, b.dst[at])


def exam(seed):
    l61.Rover, base, r = Hurt, G["net"][0].twin(seed), {}
    with np.load(FROM.format(seed)) as z:
        m1, m2 = z["m"].astype("f8")
    gain, pattern, _ = split(*slots(base), m1, m2)
    for name, m in (("gain", gain), ("pattern", pattern)):
        for body, Hurt.pull in (("pulled", pull(seed)), ("inverted", 0.)):
            r[f"{name} in {body}"] = l70.chase(base, m.astype("f4"), seed, True)
    np.savez(OUT / f"{seed}_know", **r)
    return seed, r


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t = time.time()
    OUT.mkdir(parents=True, exist_ok=True)
    l68.ready()
    l80.setup()
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for seed, r in pool.imap_unordered(exam, [int(s) for s in sys.argv[1].split(",")], chunksize=1):
            print("life", seed, *(f"\n    {k:<20} {np.mean(v):.2f} {v}" for k, v in r.items()), flush=True)
    print(round(time.time() - t), "s")
