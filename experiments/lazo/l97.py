"""L97: do the lives of L80 that had not settled into the pull to the right ever do it, or are they caught? Each goes on from the synapses it had when that stage ended, in the same body,
with the same rule and its own signal. The synapses are kept every minute, to see what changes when it settles (look_leap says when).
on: 20 minutes more, searching as much as it was when the stage ended. rest: 5 minutes, and the search starts dark, as in a brain that feels fine; it lights again by itself within
some 15 s if the target slips away. If searching is what keeps them from settling, that breath is enough and the time is not.
pump: 5 minutes, searching as it was, but the cells of the see-saw get the slow tiredness of the sodium pump (look_pump): 20 mV after 5 s of firing at 50 Hz, gone in 15 to 20 s.
Measured in motor neurons of the fly larva, not in these cells; the 50 Hz is my guess. Nobody tells them when to stop.
weak: 5 minutes, searching as it was, no pump, but the see-saw is always lit with 8 mV and not 14, which swings the turn as much as the tired one (look_pump: 109 and 106 deg/s).
Is it to tire, or only to search softer?
python -m experiments.lazo.l97 SEEDS [on|rest|pump|weak] [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l35, l55, l65, l68, l80
from .l45 import PULL, Hurt
from .learn import LATELY
from .look_leap import leap, minutes
from .look_pump import SLOW, Pumped
from .world import STEP

OUT, FROM, LONG = Path("out/lazo/l97"), "out/lazo/l80/six_own_{}.npz", dict(on=1200., rest=300., pump=300., weak=300.)
G, PUMP = l02.G, 20. / (.5 * (1 - np.exp(-5. / SLOW)))             # mV at a steady 100 Hz: 71


def lately(slip):
    """how it felt at the end of a life, as learn.py keeps it: the signal it heard, averaged over the last 15 s"""
    well = 0.
    for x in slip.tolist():
        well += (x - well) * STEP / LATELY
    return well


def life(job):
    arm, seed, seconds = job
    l35.Rover, Hurt.pull, base = Hurt, -PULL, G["net"][0].twin(seed)                            # one process per life
    with np.load(FROM.format(seed)) as z:
        k = list(z["pulls"]).index(-PULL)
        p = l65.rule(base, 7900 + seed, 300., "uneasy", z["m"][k])
        if arm != "rest":
            p.well = lately(z["used"][:k + 1].ravel())
    if arm == "pump":
        p.b.__class__, p.b.pump = Pumped, PUMP
    if arm == "weak":
        l55.LIT = 8.
    start, feels = p.m.copy(), p.well
    err, _, _, snaps = l35.ride(p.b, 7900 + seed, seconds, -1, p, None, pivot=True)
    np.savez(OUT / f"{arm}_{seed}", err=err, sizes=np.array(p.sizes, "f4"), m=np.array([*snaps, p.m]), start=start, feels=feels)
    return arm, seed, minutes(err)[0], float(p.sizes[0])


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm = time.time(), sys.argv[2] if len(sys.argv) > 2 else "on"
    seconds = float(sys.argv[3]) if len(sys.argv) > 3 else LONG[arm]
    OUT = OUT if seconds == LONG[arm] else OUT.with_name("l97_short")
    OUT.mkdir(parents=True, exist_ok=True)
    l68.ready()
    l80.setup()
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, near, first in pool.imap_unordered(life, [(arm, int(s), seconds) for s in sys.argv[1].split(",")], chunksize=1):
            print(f"{arm} life {seed} leap at minute {leap(near) or '--'}, search at the start {first:.2f}  ", *near.round(2), flush=True)
    print(round(time.time() - t), "s")
