"""L73 turned only half of what the pull asks. Is what it learned there, and the see-saw in the way? The brains left by stages 2 and 3, each with the pull of that stage,
nothing learns, a path outside the exams: see-saw dark, and see-saw lit as in life. born: the same with the brain at birth.
look.sh -m experiments.lazo.look_held SEEDS [seconds] [1,2] [1: with the synapses it had before that stage, only dark]"""
import multiprocessing as mp
import os
import sys
import time

import numpy as np

from . import l02, l35, l65, l68
from .l45 import Hurt
from .l73 import pulls
from .learn import Plastic
from .world import STEP, wrap

G, PATH = l02.G, 263


def go(job):
    seed, stage, lights, seconds, before = job
    l35.Rover, Hurt.pull = Hurt, pulls(seed)[stage]
    with np.load(f"out/lazo/l73/six_own_{seed}.npz") as z:
        m = z["m"][stage - before]
    p = Plastic(G["net"][0].twin(300 + PATH), G["read"], G["lc"], 0., 1, learn=False)
    p.put(m)
    if lights:
        p.b.__class__ = l65.Lit
        p.b.light(seed)
    err = l35.ride(p.b, PATH, seconds, -1, l65.Rest(p))[0]
    own = np.diff(np.unwrap(np.radians(l02.path(PATH, seconds)[:len(err)] - err))) * 180 / np.pi / STEP - Hurt.pull
    return job, float((np.abs(err[250:]) < 60).mean()), float(own[250:].mean()), Hurt.pull


if __name__ == "__main__":
    t, seconds = time.time(), float(sys.argv[2]) if len(sys.argv) > 2 else 20
    l68.ready()
    J, before = [], int(sys.argv[4]) if len(sys.argv) > 4 else 0
    J = [(int(s), k, lights, seconds, before) for s in sys.argv[1].split(",") for k in [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "1,2").split(",")] for lights in ((0,) if before else (0, 1))]
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 5)), maxtasksperchild=1) as q:
        for (s, k, lights, *_), front, own, pull in q.imap(go, J, chunksize=1):
            print(f"life {s} after stage {k + 1 - before}, pull {pull:+.0f}: see-saw {'lit ' if lights else 'dark'}  in front {front:.2f}  own turn {own:+.0f} deg/s", flush=True)
    print(round(time.time() - t), "s")
