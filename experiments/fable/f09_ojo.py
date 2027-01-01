"""F09 with no brain (addendum of 1 January 2027, after PR 39): the same lives, and the cord hears the 234 cells of the given eye directly.
Nothing of f09.py changes: here its brain is replaced by the stand-in of f11 (`Eye`) and its descending cells by the eye's cells.

python -m experiments.fable.f09_ojo NAME "ARM BODY SEEDS [...]" ...       results in out/fable/f09/NAME (use a NAME of its own, e.g. ojo)
python -m experiments.fable.f09_table NAME
"""
import multiprocessing as mp
import os
import sys
import time

from . import f09
from .f01 import G, ready
from .f11 import Eye

if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name = time.time(), sys.argv[1]
    assert name != "f09", "the lives with the brain are in out/fable/f09/f09"
    jobs = [j for spec in sys.argv[2:] for j in f09.parse(name, spec)]
    ready([0])
    G["dn"] = G["lc"]                                            # the workers are forked from here: they see both changes
    f09.own = lambda net, seed: Eye(G["fly"].n, seed)
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(f09.life, jobs, chunksize=1):
            f09.show(r)
    print(round(time.time() - t), "s")
