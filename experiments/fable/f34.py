"""F34 · Where does need meet sight? The tracking runs of F26c with the fly's brain cut in two ways. Nothing learns. Cutting contacts is a
bench control.

In F26c the robot follows a ball when it is hungry and hardly when it is sated, and only with the fly's brain. The ideas line (H9) asked on
the bench where hunger meets what the eye asks: inside the brain, or only on the output (descending) cells. Its two cuts, made here on the
brain of each run (its page: docs/loops/ideas/H9.md on its branch; its code was read, not used):

  the state's own cells   those that fire over 5 Hz with hunger alone (CL210, 100 Hz, 2 s) and not with the eye alone (LC10a of either side,
                          100 Hz), and the CL210 themselves
  cut=1  seam             every contact between an own cell and any other cell is cut, both ways, unless it lands on an output cell
  cut=2  neck             the own cells that are not output cells lose their contacts on output cells, and keep everything inside

python -m experiments.fable.f34 cortes                          finds the cells and the cuts (out/fable/sentidos/f34_cortes.npz) and, on the bench, what
                                                                hunger alone fires under each cut
python -m experiments.fable.f34 NAME "SEEDS cut=1 hz=100 speed=60 source=f22" ...       runs in out/fable/f19/NAME, read with f26b's table
"""
import multiprocessing as mp
import os
import sys
import time

import numpy as np

from . import f26
from .cordon import FULL
from .dulce import LEAST, fire
from .f01 import G, ready
from .f06 import own
from .f19 import OUT, WALK

CUTS, NAMES = "out/fable/sentidos/f34_cortes.npz", {1: "seam", 2: "neck"}


def cut(brain, which):
    if which:
        brain.w[np.load(CUTS)[NAMES[which]]] = 0
    return brain


def follow(job):
    which = int(job.get("cut", 0))
    f26.own = lambda net, seed: cut(own(net, seed), which)
    return f26.follow(job)


def find():
    f, dn, net = G["fly"], G["dn"], G["net"][0]
    brain = own(net, 3001)
    walk = np.flatnonzero(f.type == WALK)
    eye = [np.flatnonzero((f.type == "LC10a") & (f.side == s)) for s in ("left", "right")]
    hungry, left, right = (fire(brain, c, np.full(len(c), 100.)) for c in (walk, *eye))
    seen = (left > LEAST) | (right > LEAST)
    seen[np.r_[eye[0], eye[1]]] = True
    inner = (hungry > LEAST) & ~seen
    inner[walk] = True
    out = f.kind == "descending"
    row, col = np.repeat(np.arange(f.n, dtype="i4"), np.diff(net.ptr)), net.dst
    seam, neck = np.flatnonzero((inner[row] != inner[col]) & ~out[col]), np.flatnonzero(inner[row] & ~out[row] & out[col])
    print(f"hunger's own cells {int(inner.sum())}, of them output cells {int((inner & out).sum())}; fired by hunger and by the eye {int(((hungry > LEAST) & seen).sum())}; "
          f"contact pairs cut: seam {len(seam)}, neck {len(neck)} (the ideas line counted 143, 47, 127, 138,518 and 4,284)")
    np.savez_compressed(CUTS, inner=inner, seam=seam, neck=neck)
    cords = [np.maximum(0, np.load(OUT / "f22" / f"azucar_libre_{k}.npz")["s"]).sum(0) for k in range(91, 98)]
    sign, fwd = G["sign"][dn], np.array([1, -1, 1, -1])
    print("hunger alone on the bench (2 s): Hz given to CL210 | output cells over 5 Hz | summed Hz of the output cells | push forward minus back through the seven cords of F22")
    base, got = None, {}
    for which, rates in ((0, (100.,)), (1, (100., 70., 50., 35., 25.)), (2, (100.,))):
        b = cut(own(net, 3001), which)
        for hz in rates:
            r = fire(b, walk, np.full(len(walk), hz))[dn]
            base = r.sum() if base is None else base
            got[which, hz] = r.sum()
            print(f"{NAMES.get(which, 'whole'):5s} | {hz:3.0f} | {int((r > LEAST).sum()):3d} | {r.sum():6.0f} | " + " ".join(f"{float(fwd @ (w @ (r * sign / FULL))):+.2f}" for w in cords), flush=True)
    hz, tot = zip(*sorted((h, t) for (w, h), t in got.items() if w == 1))
    print(f"with the seam cut, the hunger that fires the output cells as much as 100 Hz does in the whole brain ({base:.0f} Hz summed): "
          + (f"{np.interp(base, tot, hz):.0f} Hz" if tot[0] <= base <= tot[-1] else "outside 25 to 100 Hz"))


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    if sys.argv[1] == "cortes":
        ready([0])
        find()
        sys.exit()
    t, name, jobs = time.time(), sys.argv[1], []
    for spec in sys.argv[2:]:
        seeds, *rest = spec.split()
        opt = {k: (v if k in ("state", "source", "arm") else float(v)) for k, v in (x.split("=") for x in rest)}
        jobs += [dict(name=name, seed=int(s)) | opt for s in seeds.split(",")]
    ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap(follow, jobs, chunksize=1):
            f26.show(r)
    print(round(time.time() - t), "s")
