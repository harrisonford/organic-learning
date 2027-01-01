"""L35: the brain judges by itself how it goes. The rule hears two signals that the wiring already carries, and nothing from the program:
"I see it" (CB0732 and PVLP099) minus twice "it is getting away" (AOTU025). Found by scanning, L34. Inverted body on a pivot, 15 minutes, calm rule of L06.
The eye: LC10a, and LC11, LC21, LC26 and LC12, which leave the inborn approach as it is.
own: hears its own cells. lent: the same signal, from the life of the next seed. Run own first. program: hears what both eyes see, with the same eye.
born: no learning, both bodies. The clean minute is taken with this eye.
python -m experiments.lazo.l35 own|lent|program|born SEEDS [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02
from .l05 import GAIN, STEP, Motion, Rover, wrap
from .learn import Plastic
from .teach import SIGHT, SLIP, WEIGHT, Spot

OUT = Path("out/lazo/l35")
MORE = ("LC11", "LC21", "LC26", "LC12")
UNIT, TAU = .01, .1                                             # 24.7 Hz in front is worth .24, what the program says there; s
PATHS = (139, 140, 141)                                         # new
G = l02.G


class Eye:
    """what both groups of cells get, in Hz, and what both eyes see for the program's arm"""
    def __init__(self):
        f, lc = G["fly"], G["lc"]
        more = np.flatnonzero(np.isin(f.type, MORE))
        self.cells = np.concatenate([lc, more])
        self.near = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left")
        self.spot = Spot(G["az"][more], G["el"][more], f.side[more] == "left")

    def __call__(self, lum):
        return np.concatenate([self.near(lum), self.spot(lum)]) * 100.


class Judge(Plastic):
    """the rule of learn.py; the consequence is read from spikes"""
    def listen(self, sight, slip):
        self.sight, self.slips, self.heard = sight, slip, 0.
        return self

    def step(self, n, consequence=None):
        y = (n[self.sight].mean() - WEIGHT * n[self.slips].mean()) / STEP
        self.heard += (y - self.heard) * STEP / TAU
        super().step(n, self.heard * UNIT)


def ride(brain, path, seconds, sign, p=None, lent=None, pivot=False, spin=0.):
    """one life or one exam. p: the rule, learning and trying; without it the brain only acts"""
    eye, body, rate, err, used, where, snaps = Eye(), Rover(), np.zeros(2), [], [], [], []
    for i, a in enumerate(np.radians(l02.path(path, seconds) + spin)):
        if p and i % round(60 / STEP) == 0:
            snaps.append(p.m.copy())
        if pivot and i % round(60 / STEP) == 0:
            body.d.qpos[:2] = 0
        body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
        n = brain.run(STEP * 1e3, eye.cells, eye(body.look()), *((p.goal, p.own()) if p else ()))
        now = np.array([sum(s * n[ix].mean() for ix, s in G["read"][k]) for k in ("left", "right")]) / STEP
        rate += (now - rate) * STEP / .05
        body.drive(0., sign * GAIN * (rate[0] - rate[1]))
        if p:
            p.step(n, eye.near.seen if lent is None else lent[i % len(lent)])
            used.append(p.slip)
        err.append(wrap(np.degrees(a) - body.heading()))
        where.append(body.d.qpos[:2].copy())
    return np.array(err, "f4"), np.array(used, "f4"), np.array(where, "f4"), np.array(snaps, "f4")


def clean(base, m, path, sign):
    b = base.twin(300 + path)
    Plastic(b, G["read"], G["lc"], 0., 1, learn=False).put(m)
    err = ride(b, path, 60, sign, spin=120. * (path % 3))[0]
    return round(float((np.abs(err[500:]) < 60).mean()), 2)


def life(job):
    arm, seed, seconds = job
    f, base = G["fly"], G["net"][0].twin(seed)
    if arm == "born":
        one = np.ones(1, "f4")
        return arm, seed, dict(normal=[clean(base, one, s + 10 * seed, 1) for s in PATHS], inverted=[clean(base, one, s + 10 * seed, -1) for s in PATHS])
    p = (Judge if arm == "own" else Plastic)(base.twin(seed), G["read"], G["lc"], 300., seed, calm=True)
    lent = None
    if arm == "own":
        p.listen(*(np.flatnonzero(np.isin(f.type, t)) for t in (SIGHT, SLIP)))
    if arm == "lent":
        with np.load(OUT / f"own_{seed % 7 + 41}.npz") as z:        # 41 hears 47, 42 hears 41 and so on
            lent = z["used"]
    err, used, where, snaps = ride(p.b, 500 + seed, seconds, -1, p, lent, pivot=True)
    after = [clean(base, p.m, s, -1) for s in PATHS] if seconds >= 60 else []
    np.savez(OUT / f"{arm}_{seed}", err=err, used=used, where=where, snaps=snaps, m=p.m, after=after)
    front = np.abs(err) < 60
    return arm, seed, dict(clean=after, learning=[round(float(x.mean()), 2) for x in np.array_split(front, 15)],
                           signal=[round(float(used[k].mean()), 2) if k.any() else 0. for k in (front, ~front)])


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, seconds = time.time(), sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 900
    OUT.mkdir(parents=True, exist_ok=True)
    l02.ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, r in pool.imap_unordered(life, [(arm, int(s), seconds) for s in sys.argv[2].split(",")], chunksize=1):
            print(arm, seed, "  ".join(f"{k} {np.mean(v) if len(v) else 0:.2f} {v}" for k, v in r.items()), flush=True)
    print(round(time.time() - t), "s")
