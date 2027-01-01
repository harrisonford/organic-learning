"""L82: two bodies in a row, learned while it drives. L80 did it on the spot, L70 drove in one body only, and with the steering cells almost silent (9 mV, see L80).
Here a newborn brain drives 20 encounters of 45 s in the inverted body, those of L70, and then 20 more with a constant pull of 180 deg/s on top, and nothing is reset.
The search is the six cells of L68, always lit as in L70, so no formula says how much to search. The steering cells have the currents of L80. All the rest is L70,
whose seven lives with six cells (9 mV) are the control of the first body.
own: hears its own two cells. lent: the same life with the signal of another one pulled to the same side.
exam, examlent: nothing learns; six new encounters for each of: born, after body 1 and after body 2, with and without the pull, search lit; and the body just lived with it dark.
python -m experiments.lazo.l82 own|lent|exam|examlent SEEDS [encounters per body] [seconds of each, to try it]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l61, l65, l68, l70, l80
from .l37 import Burst
from .l45 import PULL, Hurt
from .learn import SIZE

OUT, BODIES = Path("out/lazo/l82"), ("inverted", "pulled")
G = l02.G


def pull(seed):
    return PULL if seed % 2 else -PULL                          # + is to the left


def life(job):
    arm, seed, bouts = job
    l61.Rover, base, heard, logs, M, lent = Hurt, G["net"][0].twin(seed), [], [], [], None      # one process per life
    p = l65.rule(base, 7000 + seed, 300., "turns")
    if arm == "lent":
        with np.load(OUT / f"own_{seed + 2 if seed < 46 else 88 - seed}.npz") as z:             # pulled to the same side, as in L73
            lent = z["used"]

    def step(n, consequence=None):
        if lent is None:
            l65.Turns.step(p, n, consequence)
        else:
            Burst.step(p, n, lent[len(heard)])
            p.sizes.append(p.size() / SIZE)
        heard.append(p.slip)
    p.step = step
    for k, Hurt.pull in enumerate((0., pull(seed))):
        logs.append([l61.meet(p.b, p, 6300 + seed, 100 * k + i) for i in range(bouts)])         # with k = 0, the encounters of L63 and L70
        M.append(p.m.copy())
        np.savez(OUT / f"{arm}_{seed}", log=np.array(logs), used=np.array(heard, "f4"), m=M, pull=pull(seed))
    near = (np.array(logs)[..., 1] < .3).mean(-1)
    return arm, seed, [[round(float(y.mean()), 2) for y in np.array_split(x, 5)] for x in near]


def exam(job):
    arm, seed, _ = job
    l61.Rover, arm, base, r = Hurt, "lent" if arm == "examlent" else "own", G["net"][0].twin(seed), {}
    with np.load(OUT / f"{arm}_{seed}.npz") as z:
        M = dict(zip(("born", *BODIES), (None, *z["m"])))
    for name, m in M.items():
        for body, Hurt.pull in zip(BODIES, (0., pull(seed))):
            r[f"{name} in {body}"] = l70.chase(base, m, seed, True)
        if m is not None:
            Hurt.pull = 0. if name == "inverted" else pull(seed)
            r[f"{name} dark"] = l70.chase(base, m, seed, False)
    np.savez(OUT / f"{arm}_{seed}_know", **r)
    return arm, seed, r


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, bouts = time.time(), sys.argv[1], int(sys.argv[3]) if len(sys.argv) > 3 else 20
    if len(sys.argv) > 4:
        l61.BOUT = float(sys.argv[4])
    if bouts < 20 or len(sys.argv) > 4:
        OUT = OUT.with_name("l82_short")                        # a try never writes over a life
    OUT.mkdir(parents=True, exist_ok=True)
    l68.ready()
    l80.setup()
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, r in pool.imap_unordered(exam if arm.startswith("exam") else life, [(arm, int(s), bouts) for s in sys.argv[2].split(",")], chunksize=1):
            print(f"{arm} {seed}", *([f"\n    {k:<22} {np.mean(v):.2f} {v}" for k, v in r.items()] if isinstance(r, dict) else ["near by fifths, inverted", r[0], "then pulled", r[1]]), flush=True)
    print(round(time.time() - t), "s")
