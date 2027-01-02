"""F38 · Is a need only a push on the cells it shares with the eye? The tracking runs of F26c, sated, with those cells pushed by programme.
Nothing learns. Pushing cells by programme is a bench control.

In F34 hunger helps the robot follow a ball through contacts inside the brain, and the cells it shares with the eye are left whole by the cut
that keeps following. The ideas line proposed the arm (its H12): brain whole and sated, and the shared cells that are not output cells pushed
up to the firing hunger gives them. Beside it, the same push on as many cells of the eye's path that hunger does not move.

  shared cells   fire over 5 Hz with hunger alone (CL210, 100 Hz) and with the eye alone (LC10a of either side, 100 Hz); not output cells,
                 not CL210, not LC10a
  other cells    fire over 5 Hz with the eye alone, not with hunger alone, and with the eye at 30 Hz hunger changes their firing by less
                 than a tenth; as many as the shared ones, drawn by lot
  push=1 spikes  each cell gets extra spikes at the rate hunger adds to it with the eye at 30 Hz (mean of the two eyes)
  push=2 bias    every cell gets the same steady depolarisation, the one that makes the shared cells fire in all what they fire with the
                 eye at 30 Hz and hunger (found on the bench by halving; the cell fires at 7 mV)

python -m experiments.fable.f38 banco                      finds the cells, the rates and the bias (out/fable/sentidos/f38_empuje.npz)
python -m experiments.fable.f38 NAME "SEEDS push=1 on=shared speed=60 source=f22" ...       runs in out/fable/f19/NAME
python -m experiments.fable.f38 tabla
"""
import json
import multiprocessing as mp
import os
import sys
import time

import numpy as np

from . import f26
from .cordon import STEP
from .dulce import LEAST
from .f01 import G, ready
from .f06 import own
from .f19 import OUT, WALK

SETS = "out/fable/sentidos/f38_empuje.npz"
ARMS = (("shared cells, spikes", "f38_comp_disparos"), ("shared cells, bias", "f38_comp_sesgo"), ("other cells, spikes", "f38_otras_disparos"), ("other cells, bias", "f38_otras_sesgo"))


class Push:
    """a brain some of whose cells get extra spikes or a steady depolarisation"""
    def __init__(self, brain, cells=(), hz=(), biased=(), mv=()):
        self.brain, self.cells, self.hz, self.biased, self.mv = brain, np.asarray(cells, int), np.asarray(hz, float), np.asarray(biased, int), np.asarray(mv, float)

    def run(self, ms, cells, rates):
        return self.brain.run(ms, np.r_[cells, self.cells].astype(int), np.r_[rates, self.hz], self.biased, self.mv)


def pushed(brain, job):
    z, on = np.load(SETS), job.get("on", "shared")
    if int(job["push"]) == 1:
        return Push(brain, z[on], z["added"])
    return Push(brain, biased=z[on], mv=np.full(len(z[on]), float(z["mv"])))


def follow(job):
    f26.own = lambda net, seed: pushed(own(net, seed), job)
    return f26.follow(job)


def fire(brain, cells, hz, biased=(), mv=(), seconds=2., skip=.5):
    brain.rest()
    n = np.zeros(brain.n)
    for t in range(round((seconds + skip) / STEP)):
        c = brain.run(STEP * 1e3, cells, hz, biased, mv)
        if t >= round(skip / STEP):
            n += c
    return n / seconds


def find():
    f, dn = G["fly"], G["dn"]
    brain = own(G["net"][0], 3001)
    walk = np.flatnonzero(f.type == WALK)
    eye = [np.flatnonzero((f.type == "LC10a") & (f.side == s)) for s in ("left", "right")]
    hungry, left, right = (fire(brain, c, np.full(len(c), 100.)) for c in (walk, *eye))
    out = np.zeros(f.n, bool)
    out[dn] = True
    given = np.zeros(f.n, bool)
    given[np.r_[walk, eye[0], eye[1]]] = True
    seen = (left > LEAST) | (right > LEAST)
    both = (hungry > LEAST) & seen & ~given
    shared = np.flatnonzero(both & ~out)
    e30 = [fire(brain, e, np.full(len(e), 30.)) for e in eye]
    h30 = [fire(brain, np.r_[e, walk], np.r_[np.full(len(e), 30.), np.full(len(walk), 100.)]) for e in eye]
    calm, fed = (e30[0] + e30[1]) / 2, (h30[0] + h30[1]) / 2
    added = np.maximum(0, fed - calm)[shared]
    still = seen & ~(hungry > LEAST) & ~out & ~given & (np.abs(fed - calm) < .1 * np.maximum(calm, 1e-9)) & (calm > 0)
    other = np.sort(np.random.default_rng(38).choice(np.flatnonzero(still), len(shared), replace=False))
    print(f"fired by hunger and by the eye {int(both.sum())} cells, {int((both & out).sum())} of them output cells; shared cells that are not output cells {len(shared)} "
          f"(the ideas line counted 127, 46 and 81); cells of the eye's path that hunger does not move {int(still.sum())}, drawn {len(other)}")
    target = fed[shared].sum()
    print(f"with the eye at 30 Hz the shared cells fire {calm[shared].sum():.0f} Hz in all, with hunger {target:.0f} ({target / calm[shared].sum():.2f} times); the other cells {calm[other].sum():.0f} and {fed[other].sum():.0f}")

    def total(cells, mv):
        return np.mean([fire(brain, e, np.full(len(e), 30.), cells, np.full(len(cells), mv))[cells].sum() for e in eye])

    lo, hi = 0., 7.
    for _ in range(8):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if total(shared, mid) < target else (lo, mid)
    mv = (lo + hi) / 2
    np.savez_compressed(SETS, shared=shared, other=other, added=added.astype("f4"), mv=mv)
    print(f"the bias that gives the shared cells that firing: {mv:.2f} mV (they then fire {total(shared, mv):.0f} Hz in all)")
    fwd = np.array([1, -1, 1, -1])
    cords = [np.maximum(0, np.load(OUT / "f22" / f"azucar_libre_{k}.npz")["s"]).sum(0) for k in range(91, 98)]
    sign = G["sign"][dn]
    print("the eye of one side at 30 Hz (mean of the two): the cells pushed fire in all | output cells, summed Hz | push forward minus back through the seven cords of F22")
    rows = (("eye alone", (), (), (), ()), ("eye and hunger", walk, np.full(len(walk), 100.), (), ()),
            ("shared cells, spikes", shared, added, (), ()), ("shared cells, bias", (), (), shared, np.full(len(shared), mv)),
            ("other cells, spikes", other, added, (), ()), ("other cells, bias", (), (), other, np.full(len(other), mv)))
    for name, c, hz, b, m in rows:
        r = np.mean([fire(brain, np.r_[e, c].astype(int), np.r_[np.full(len(e), 30.), hz], b, m) for e in eye], 0)
        who = other if name.startswith("other") else shared
        print(f"{name:22s} | {r[who].sum():6.0f} | {r[dn].sum():6.0f} | " + " ".join(f"{float(fwd @ (w @ (r[dn] * sign / 100.))):+.2f}" for w in cords), flush=True)


def table():
    seeds = range(91, 98)
    ref = {}
    for arm, name in (("whole, sated -> hungry", "f34_entero"), ("no neck, sated -> hungry", "f34_cuello")):
        for p in (OUT / name).glob("*.json"):
            j = json.loads(p.read_text())
            ref[arm, j["seed"], j["hz"] > 0] = j["read"]
    got = {}
    for arm, name in ARMS:
        for p in (OUT / name).glob("*.json"):
            j = json.loads(p.read_text())
            got[arm, j["seed"]] = j["read"]
    sated = {s: ref["whole, sated -> hungry", s, False] for s in seeds}
    print("ball ahead, share of the time, cords 91 to 97")
    for arm in ("whole, sated -> hungry", "no neck, sated -> hungry"):
        print(f"{arm:26s} | " + " · ".join(f"{ref[arm, s, False]['ahead']:.2f} -> {ref[arm, s, True]['ahead']:.2f}" for s in seeds))
    for arm, _ in ARMS:
        if all((arm, s) in got for s in seeds):
            d = [got[arm, s]["ahead"] - sated[s]["ahead"] for s in seeds]
            print(f"{arm:26s} | " + " · ".join(f"        {got[arm, s]['ahead']:.2f}" for s in seeds) + f" | against sated " + " ".join(f"{x:+.2f}" for x in d)
                  + f" | rises 0.3 or more in {sum(x >= .3 for x in d)} of 7, under 0.15 in {sum(x < .15 for x in d)}; 0.4 or more of the time in {sum(got[arm, s]['ahead'] >= .4 for s in seeds)}"
                  + f" | turned {min(got[arm, s]['turned'] for s in seeds):.0f} to {max(got[arm, s]['turned'] for s in seeds):.0f} deg/s, advanced {min(got[arm, s]['forward'] for s in seeds):+.1f} to {max(got[arm, s]['forward'] for s in seeds):+.1f} m"
                  + f", within 3 m in {sum(abs(got[arm, s]['forward']) <= 3 for s in seeds)}")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    if sys.argv[1] == "tabla":
        table()
        sys.exit()
    if sys.argv[1] == "banco":
        ready([0])
        find()
        sys.exit()
    t, name, jobs = time.time(), sys.argv[1], []
    for spec in sys.argv[2:]:
        seeds, *rest = spec.split()
        opt = {k: (v if k in ("state", "source", "arm", "on") else float(v)) for k, v in (x.split("=") for x in rest)}
        jobs += [dict(name=name, seed=int(s)) | opt for s in seeds.split(",")]
    ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap(follow, jobs, chunksize=1):
            f26.show(r)
    print(round(time.time() - t), "s")
