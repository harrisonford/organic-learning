"""look_eyes in the state the brains of L80 and L82 drive in: their own resting currents and the see-saw lit, where look_eyes has the 9 mV of L55 and the see-saw dark.
No body, nothing learns, 4 s each: the turn ordered in the inverted body with nothing in sight (+ = left), and what the LC10a of each eye add to it when lit at 25 Hz.
The left eye has to add a turn to the left (+) and the right eye one to the right (-).
look.sh -m experiments.lazo.look_eyes_awake SEEDS pattern stages [noise seed]"""
import multiprocessing as mp
import os
import sys

import numpy as np

from . import l02, l65, l68, l80
from .l11 import GAIN
from .learn import Plastic
from .world import STEP

G, NOISE = l02.G, int(sys.argv[4]) if len(sys.argv) > 4 else 77


def go(job):
    s, k = job
    b, f, lc = G["net"][0].twin(NOISE), G["fly"], G["lc"]
    p = Plastic(b, G["read"], lc, 0., 1, learn=False)
    if k >= 0:
        with np.load(sys.argv[2].format(s)) as z:
            p.put(z["m"][k])
    ten, out = np.flatnonzero(np.isin(f.type, list(l80.AWAKE))), []
    b.__class__ = l65.Lit
    b.light(NOISE)
    for c in (lc[:0], lc[f.side[lc] == "left"], lc[f.side[lc] == "right"]):
        N = np.array([b.run(STEP * 1e3, c, np.full(len(c), 25.), ten, l80.rest(ten)) / STEP for _ in range(225)])[25:].mean(0)
        turn = [sum(w * N[ix].mean() for ix, w in G["read"][e]) for e in ("left", "right")]
        out.append(-GAIN * (turn[0] - turn[1]))
    return s, k, out[0], out[1] - out[0], out[2] - out[0]


if __name__ == "__main__":
    l68.ready()
    jobs = [(0, -1)] + [(int(s), k) for k in map(int, sys.argv[3].split(",")) for s in sys.argv[1].split(",")]
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 2)), maxtasksperchild=4) as q:
        for s, k, rest, left, right in q.imap(go, jobs, chunksize=1):
            print("born          " if k < 0 else f"life {s} stage {k + 1}", f"alone {rest:+4.0f}  left eye {left:+4.0f}  right eye {right:+4.0f} deg/s", flush=True)
