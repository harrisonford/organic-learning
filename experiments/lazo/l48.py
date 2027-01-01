"""L48: attempts that reach the cells that bring the target back. In L43 they start in CB0500, which reaches only DNb06, and the brain holds the target in
front but takes 26 s to bring it back from behind. DNae005 carries one same turn to DNa02, DNa01 and DNg13 and does not touch DNb06.
two: the see-saw lights both sources. one: only CB0500, as L43. lent: two, with the signal of the next seed's life.
In all: the rule hears the two AOTU025, nobody tells what was attempted, each cell measures the current of its attempts on its own scale, and the synapses
that carry the attempts do not learn (in L41 they grew 5 to 10 times and served nothing).
python -m experiments.lazo.l48 two|one|lent SEEDS [seconds]   or   swing two|one HZ HZ ..."""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l13, l35, l37, l41
from .l37 import Burst
from .l43 import Least
from .learn import Plastic
from .teach import SLIP, WEIGHT
from .world import STEP

OUT, PATHS, BEHIND = Path("out/lazo/l48"), (179, 180, 181), ((160, 0), (185, 1))
PEAK = dict(two=50., one=140.)                                  # Hz: the same swing of the turn command, about 100 Hz
G = l02.G


class Sources(Least):
    def __init__(self, brain, *a, **k):
        super().__init__(brain, *a, **k)
        r = self.on.sum(1, keepdims=True)
        self.on = np.divide(self.on, r, out=np.zeros_like(self.on), where=r > .02)                # each cell on its own scale, if it feels anything
        self.still = np.isin(self.pre, self.cells)

    def put(self, m=None):
        if m is None:
            self.m[self.still] = 1
        super().put(m)


def ready(arm):
    l02.ready([0])
    f = G["fly"]
    left, right = [f.pick("CB0500", "left")], [f.pick("CB0500", "right")]
    if arm != "one":                                            # the left CB0500 turns to the right, the left DNae005 to the left
        left.append(f.pick("DNae005", "right"))
        right.append(f.pick("DNae005", "left"))
    G["net"][0] = l13.Steered(f.graph(0), np.concatenate(left), np.concatenate(right))
    Least.peak = PEAK["one" if arm == "one" else "two"]
    l13.Central.base, l13.Central.local = Least.peak / l41.CREDIT, True


def back(base, m, path, side, sign=-1, seconds=30):
    """s until the target stays two seconds within 60 degrees of the front. It starts 150 to one side, or where the clean minute puts it (side 0)"""
    b = base.twin(300 + path)
    Plastic(b, G["read"], G["lc"], 0., 1, learn=False).put(m)
    spin = side * 150. - l02.path(path, seconds)[0] if side else 120. * (path % 3)
    ok = np.abs(l35.ride(b, path, seconds, sign, spin=spin)[0]) < 60
    n = round(2 / STEP)
    run = np.convolve(ok, np.ones(n), "valid") > n - .5
    return round(float(np.argmax(run) * STEP), 1) if run.any() else float(seconds)


def life(job):
    arm, seed, seconds = job
    base, lent = G["net"][0].twin(seed), None
    p = Sources(base.twin(seed), G["read"], G["lc"], 300., seed).listen(np.arange(1), np.flatnonzero(np.isin(G["fly"].type, SLIP)), 0., WEIGHT)
    if arm == "lent":
        with np.load(OUT / f"two_{seed % 7 + 41}.npz") as z:
            lent = z["used"]
        p.step = lambda n, consequence: Burst.step(p, n, consequence)
    err, used, where, snaps = l35.ride(p.b, 500 + seed, seconds, -1, p, lent, pivot=True)
    full = seconds >= 60
    after = [l35.clean(base, p.m, s, -1) for s in PATHS] if full else []
    behind = [back(base, p.m, s, d) for s, d in BEHIND] if full else []
    np.savez(OUT / f"{arm}_{seed}", err=err, used=used, where=where, snaps=snaps, m=p.m, after=after, behind=behind)
    return arm, seed, dict(clean=after, behind=behind, learning=[round(float(x.mean()), 2) for x in np.array_split(np.abs(err) < 60, 15)]), \
        sorted({str(t) for t in G["fly"].type[p.goal[p.post]][np.abs(p.m - 1) > 1e-6]}), round(float(np.abs(p.m[p.still] - 1).max()), 6)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    if sys.argv[1] == "swing":
        ready(sys.argv[2])
        with mp.get_context("fork").Pool(5) as pool:
            sys.exit(print(sys.argv[2], "Hz of the source, lean, swing", pool.map(l37.swing, [float(x) for x in sys.argv[3:]])))
    t, arm, seconds = time.time(), sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 900
    OUT.mkdir(parents=True, exist_ok=True)
    ready(arm)
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, r, moved, carrier in pool.imap_unordered(life, [(arm, int(s), seconds) for s in sys.argv[2].split(",")], chunksize=1):
            print(arm, seed, "  ".join(f"{k} {np.mean(v) if len(v) else 0:.2f} {v}" for k, v in r.items()), "| moved onto", *moved, "| carriers", carrier, flush=True)
    print(round(time.time() - t), "s")
