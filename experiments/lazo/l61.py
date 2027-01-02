"""L61: learned in place, then out to drive, and it never stops learning. The brains of L52 calm, that know the inverted body and are at rest, live the 20
encounters of 45 s of L56 with learning on, the resting current of L55 and no LAL cells lit. Does what they know last, get better or wear away?
before: no life, only the exam. on: it hears its own cells. lent: the same life with the signal of another of the seven.
Exam: six new encounters and the clean minute, on the paths of L56. Nothing learns there. The eye is that of L48 and L52, five classes of cells (see L62).
python -m experiments.lazo.l61 before|on|lent SEEDS [encounters]"""
import gc
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l35
from .l11 import GAIN, wander
from .l27 import BOUT, SPEED
from .l37 import Burst
from .l48 import ready
from .l52 import Settles
from .l55 import REST
from .l56 import PATHS
from .learn import SIZE
from .teach import SLIP, WEIGHT
from .world import STEP, Rover, wrap

OUT, FROM = Path("out/lazo/l61"), "out/lazo/l52/calm_{}.npz"
G = l02.G


def meet(b, p, seed, k):
    """one encounter as in L27, seen with the whole eye; bearing and distance to the target at every step"""
    eye, body, rate, log = l35.Eye(), Rover(), np.zeros(2), []
    a = np.random.default_rng((seed, k)).uniform(0, 2 * np.pi)
    for g in wander(10000 * seed + k, BOUT, .10, 99) @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]]):
        body.d.mocap_pos[0] = [*g, .17]
        n = b.run(STEP * 1e3, eye.cells, eye(body.look()), p.goal, p.own())
        now = np.array([sum(s * n[ix].mean() for ix, s in G["read"][q]) for q in ("left", "right")]) / STEP
        rate += (now - rate) * STEP / .05
        body.drive(SPEED, -GAIN * (rate[0] - rate[1]))
        p.step(n, 0.)
        d = g - body.d.qpos[:2]
        log.append([wrap(np.degrees(np.arctan2(d[1], d[0])) - body.heading()), np.hypot(*d)])
    return np.array(log, "f4")


class Walks(Settles):
    def own(self):
        return super().own() + REST


def rule(base, seed, eta, m):
    p = Walks(base.twin(seed), G["read"], G["lc"], eta, seed).listen(np.arange(1), np.flatnonzero(np.isin(G["fly"].type, SLIP)), 0., WEIGHT)
    p.sizes, p.m[:] = [], m
    p.put()
    return p


def life(job):
    arm, seed, bouts = job
    base, heard, logs, snaps, sizes = G["net"][0].twin(seed), [], [], [], np.zeros(0)
    with np.load(FROM.format(seed)) as z:
        m = z["m"]
    if arm != "before":
        p = rule(base, 6100 + seed, 300., m)
        if arm == "lent":
            with np.load(OUT / f"on_{seed % 7 + 41}.npz") as z:
                lent = z["used"]

        def step(n, consequence=None):
            if arm == "lent":
                Burst.step(p, n, lent[len(heard)])
                p.sizes.append(p.size() / SIZE)
            else:
                Walks.step(p, n, consequence)
            heard.append(p.slip)
        p.step = step
        for k in range(bouts):
            snaps.append(p.m.copy())
            logs.append(meet(p.b, p, 6100 + seed, k))
        m, sizes = p.m.copy(), np.array(p.sizes, "f4")
        del p, step
        gc.collect()
    log, test, q = np.array(logs), [], None
    for k in range(1000, 1006) if bouts > 1 else ():
        q = None                                                # one copy of the synapses at a time
        q = rule(base, 10000 * seed + k, 0., m)
        test.append(meet(q.b, q, seed, k))
    after = [l35.clean(base, m, s, -1) for s in PATHS] if bouts > 1 else []
    touch = [round(float((t[len(t) // 2:, 1] < .3).mean()), 2) for t in test]
    np.savez(OUT / f"{arm}_{seed}", log=log, used=np.array(heard, "f4"), sizes=sizes, m=m, snaps=np.array(snaps, "f4"), test=test, touch=touch, after=after)
    r = dict(chase=touch, clean=after)
    if bouts and len(logs):
        r.update({k: x.mean(1).round(2).tolist() for k, x in dict(front=np.abs(log[..., 0]) < 60, near=log[..., 1] < .3, tries=sizes.reshape(bouts, -1)).items()})
    return arm, seed, r


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, bouts = time.time(), sys.argv[1], int(sys.argv[3]) if len(sys.argv) > 3 else 20
    OUT.mkdir(parents=True, exist_ok=True)
    ready("two")
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, r in pool.imap_unordered(life, [(arm, int(s), bouts) for s in sys.argv[2].split(",")], chunksize=1):
            print(arm, seed, "  ".join(f"{k} {np.mean(v) if len(v) else 0:.2f} {v}" for k, v in r.items()), flush=True)
    print(round(time.time() - t), "s")
