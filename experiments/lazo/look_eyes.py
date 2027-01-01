"""Did a brain learn with both eyes? The clean minute can give .99 with one of them the wrong way round (life 45 of L52). No body, nothing learns, 2.5 s each.
With the resting current of L55, the turn it orders with nothing in sight, and what the LC10a of each eye add to it when lit at 25 Hz. In the inverted body
the left eye has to add turns of one sign and the right eye of the other: + for the left, - for the right.
PYTHON=... experiments/lazo/look.sh -m experiments.lazo.look_eyes out/lazo/l52/calm_{}.npz [another pattern ...]
PATTERN@k: the brain left by stage k, from 0, of a life with several (L73, L80). Lives whose file is not there are left out."""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55
from .l11 import GAIN
from .l48 import ready
from .learn import Plastic

G = l02.G


def eyes(job):
    name, seed = job
    b, lc = G["net"][0].twin(9), G["lc"]
    p, side, out = Plastic(b, G["read"], lc, 0., 1, learn=False), G["fly"].side[lc], []
    if name != "born":
        file, _, k = name.partition("@")
        with np.load(file.format(seed)) as z:
            p.put(z["m"][int(k)] if k else z["m"])
    for c in (lc[:0], lc[side == "left"], lc[side == "right"]):
        n = np.zeros(b.n)
        for i in range(140):
            n += b.run(20., c, np.full(len(c), 25.), p.goal, np.full(len(p.goal), l55.REST)) * (i >= 15)
        turn = [sum(s * n[ix].mean() for ix, s in G["read"][k]) / 2.5 for k in ("left", "right")]
        out.append(-GAIN * (turn[0] - turn[1]))
    return name, seed, round(out[0]), round(out[1] - out[0]), round(out[2] - out[0])


if __name__ == "__main__":
    t = time.time()
    ready("two")
    jobs = [(n, s) for n in sys.argv[1:] for s in range(41, 48) if Path(n.partition("@")[0].format(s)).exists()] + [("born", 0)]
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 5)), maxtasksperchild=4) as pool:
        for name, seed, rest, left, right in pool.imap(eyes, jobs, chunksize=1):
            print(name, seed, f"alone {rest} left eye {left:+d} right eye {right:+d} deg/s", "" if left > 100 and right < -100 else "<- not both", flush=True)
    print(round(time.time() - t), "s")
