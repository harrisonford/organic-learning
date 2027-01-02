"""L78: does the brain learn when to stop searching? Until now my program wrote it: the see-saw cells were lit as much as the target slipped away (L44, L72).
Here the four CB0757 get the same current all the time and nobody turns it down. What can quiet them is a wire of the fly: VES041 inhibits both sides (L54), and in the fly
its activity goes with fewer search turns (Ros 2024). At birth it fires with the target to one side and hardly with the target ahead (look_brake.py), so it does not help.
But it has inputs that fire with the target ahead (look_brake_in.py). They change size here with the rule of the steering cells, same signal, same pace, same limits:
trace of the input x (the signal - its usual value). That these synapses of the fly learn is a hypothesis.
own: VES041 learns from the brain's own signal. fixed: its inputs stay as born. other: they hear the signal of another life; the steering cells always hear their own.
uneasy: as fixed, but lit by my program as in L72, for reference. Inverted body, on the pivot. Run own before other.
Exams, nothing learns: lit, the cells keep their current, as in life; dark, they have none (the clean minute of L65).
python -m experiments.lazo.l78 own|fixed|other|uneasy[,ARM] SEEDS [seconds]"""
import functools
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l35, l55, l65, learn
from .l68 import DOUBT
from .learn import FAST, K, TRACE, USUAL, Plastic
from .world import STEP

OUT, PATHS, ACT = Path("out/lazo/l78"), (271, 272, 273), .1     # ACT: what an attempt of the usual size is worth in the rule of the steering cells; here always there
G = l02.G


class Brake:
    """the inputs of the two VES041"""
    def __init__(self, b, eta):
        self.b, self.eta, self.cells = b, eta, np.flatnonzero(G["fly"].type == "VES041")
        self.slot = np.flatnonzero(np.isin(b.dst, self.cells))
        pre = np.searchsorted(b.ptr, self.slot, side="right") - 1
        self.src, self.at = np.unique(pre, return_inverse=True)
        self.w0, self.m = b.w[self.slot].copy(), np.ones(len(self.slot), "f4")
        self.sign, self.x, self.e, self.usual = np.sign(self.w0), np.zeros(len(self.src)), np.zeros(len(self.src)), 0.

    def step(self, n, signal):
        self.x += (n[self.src] / STEP / 100 - self.x) * STEP / FAST
        better = signal - self.usual
        self.usual += better * STEP / USUAL["attempt"]
        self.e += (self.x * ACT - self.e) * STEP / TRACE
        if self.eta:
            self.put(np.clip(self.m + self.eta * STEP * self.sign * self.e[self.at] * better, 1 / K, K))

    def put(self, m):
        self.m = np.asarray(m, "f4")
        self.b.w[self.slot] = self.w0 * self.m


def ready():
    l55.TURNS = ("CB0757",)
    l65.ready()
    b = G["net"][0]
    b.w = b.w.copy()
    for c in np.flatnonzero(G["fly"].type == DOUBT):            # as in L68: cells of doubtful transmitter send nothing
        b.w[b.ptr[c]:b.ptr[c + 1]] = 0
    learn.own = functools.partial(learn.own, file=Path("out/lazo/synapses_l68.f4"))
    learn.own(b.w)


def watch(b, log):
    """keep what the see-saw cells and VES041 fire at every step"""
    run, v = b.run, np.flatnonzero(G["fly"].type == "VES041")

    def seen(*a, **k):
        n = run(*a, **k)
        log.append((n[b.turns].mean() / STEP, n[v].mean() / STEP))
        return n
    b.run = seen


def where(err, log):
    """Hz of the see-saw cells and of VES041 with the target ahead, to one side and behind"""
    e, x = np.abs(err), np.array(log)
    return [[round(float(x[z, k].mean()), 1) if z.any() else -1. for z in (e < 30, (e >= 30) & (e < 135), e >= 147)] for k in (0, 1)]


def lit(base, m, brake, path, seed, seconds=60):
    p = Plastic(base.twin(300 + path), G["read"], G["lc"], 0., 1, learn=False)
    p.put(m)
    Brake(p.b, 0.).put(brake)
    p.b.__class__ = l65.Lit
    p.b.light(10 * path + seed)
    log = []
    watch(p.b, log)
    err = l35.ride(p.b, path, seconds, -1, l65.Rest(p), spin=120. * (path % 3))[0]
    return round(float((np.abs(err[500:]) < 60).mean()), 2), where(err[500:], log[500:])


def life(job):
    arm, seed, seconds = job
    base, lent, log = G["net"][0].twin(seed), None, []
    p = l65.rule(base, 7800 + seed, 300., "uneasy" if arm == "uneasy" else "turns")
    brake, step = Brake(p.b, 300. if arm in ("own", "other") else 0.), p.step
    if arm == "other":
        with np.load(OUT / f"own_{seed % 7 + 41}.npz") as z:
            lent = z["used"]

    def both(n, consequence=None):
        step(n, consequence)
        brake.step(n, p.slip if lent is None else lent[len(log) - 1])
    p.step = both
    watch(p.b, log)
    err, used, _, snaps = l35.ride(p.b, 7800 + seed, seconds, -1, p, pivot=True)
    m, last = p.m.copy(), round(300 / STEP)
    full = seconds >= 60
    a = [lit(base, m, brake.m, s, seed) for s in PATHS] if full else []
    b = [l65.clean(base, m, s) for s in PATHS] if full else []
    np.savez(OUT / f"{arm}_{seed}", err=err, used=used, snaps=snaps, m=m, brake=brake.m, lit=[x[0] for x in a], dark=b, log=np.array(log, "f4"), sizes=np.array(p.sizes, "f4"))
    part = lambda x: [round(float(y.mean()), 2) for y in np.array_split(x, 10)]
    return arm, seed, dict(lit=[x[0] for x in a], dark=b, living=part(np.abs(err) < 60)), where(err[-last:], log[-last:]), [x[1] for x in a]


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, seconds = time.time(), sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 1200
    OUT.mkdir(parents=True, exist_ok=True)
    ready()
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, r, w, x in pool.imap_unordered(life, [(a, int(s), seconds) for a in arm.split(",") for s in sys.argv[2].split(",")], chunksize=1):
            print(arm, seed, "  ".join(f"{k} {np.mean(v) if len(v) else 0:.2f} {v}" for k, v in r.items()), "| last 5 min, Hz ahead/side/behind: see-saw", w[0], "VES041", w[1], "| in the lit exams", x, flush=True)
    print(round(time.time() - t), "s")
