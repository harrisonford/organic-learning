"""A probe on saved lives, nothing learns: is the loop between the steering cells what spins the robot, and is it where the body's correction lives? In L151 what the rule learns of a pull shows in the
sums of one class of synapses only: what the 45 steering cells say to each other (8 % of what excites them). And the cord that ends spinning has one side lighting itself.
For each cord of L151 and for three saved moments (after the first pull, after the opposite one, at the end), the looks of L151 (the dot alone from both sides, 8 s, with no pull, the first pull and
its opposite) on three brains:
saved     the synapses as that life left them
outside   those between steering cells put back as at birth: only what changed in what comes from outside them
between   only those between steering cells as the life left them; the rest as at birth
python -m experiments.lazo.look_latch FOLDER_OF_F03_LIVES [cords]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129, l132
from .l136 import steps
from .l142 import PULL
from .l151 import NAMES, looks

G, MOMENTS = l02.G, (1, 3, 4)


def probe(seed):
    rider, pull = l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)
    q = np.load(f"out/lazo/l151/{seed}.npz")
    mine = np.zeros(p.b.n, bool)
    mine[p.goal] = True
    between, out, kept = mine[p.pre], [], {}                       # the synapses whose sender is itself a steering cell
    for i in MOMENTS:
        m = q["steer"][i]
        for name, use in (("saved", m), ("outside", np.where(between, 1., m)), ("between", np.where(between, m, 1.))):
            p.m[:] = use
            p.put()
            kept[f"{i}_{name}"] = looks(p, rider, pull)            # pull (none, first, opposite) x side x step
            t = kept[f"{i}_{name}"][..., steps(2.):]
            out.append((seed, i, name, np.median(t, -1), t.std(-1), int((np.abs(use - 1) >= .05).sum())))
        old = np.median(q["tests"][i][..., steps(2.):], -1)
        out.append((seed, i, "as the life saw it", old, q["tests"][i][..., steps(2.):].std(-1), -1))
    Path("out/lazo/look_latch").mkdir(parents=True, exist_ok=True)
    np.savez(f"out/lazo/look_latch/{seed}.npz", **kept)
    return int(between.sum()), out


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    seeds = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "21,22,23").split(",")]
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for n, rows in pool.imap_unordered(probe, seeds, chunksize=1):
            for seed, i, name, m, sd, moved in rows:
                print(f"cord {seed} | {NAMES[i]:<18} | {name:<18} | where it holds the dot, left/right (* = not still): " +
                      " | ".join(f"{k} {m[j, 0]:+.0f}{'*' if sd[j, 0] >= 20 else ''}/{m[j, 1]:+.0f}{'*' if sd[j, 1] >= 20 else ''} (sd {sd[j, 0]:.0f}/{sd[j, 1]:.0f})" for j, k in enumerate(("no pull", "first pull", "opposite"))) +
                      (f" | synapses 0.05 or more from birth: {moved}, of them between steering cells: see the two rows above" if name == "saved" else f" | {moved}" if moved >= 0 else ""), flush=True)
            print(f"  {n} of the rule's synapses go between steering cells | {round(time.time() - t0)} s", flush=True)
