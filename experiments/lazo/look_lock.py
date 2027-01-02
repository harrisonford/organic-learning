"""the first minute of the lives of L131 that locked in L129 (cords 22 and 24), without exams: in front by sixths, how fast the robot turns, and the sizes of the synapses.
python -m experiments.lazo.look_lock FOLDER_OF_F03_LIVES ARM[,ARM...] SEEDS [seconds] [pull]
HUSH=3: the see-saw learns not to hear what can be foreseen (hush.py), at that rate. SCALE=.5: the rule that many times as fast. QUICK=.2: no foreseeing, but only what changes within that many seconds counts as a try (the delta rule of foresee.py at .1 forgets that fast when the inputs hold still). TEACH=1: the teachers that each brain finds (L112). TEN=1: the ten steering cells from the literature instead of those of the map (arm plain: at full speed). FORESEE=.02: each steering cell takes credit only for what it did not foresee (foresee.py), at that rate. BLIND=1: the see-saw hears nothing from the rest of the brain (L128); BLIND=AOTU025+LAL014: only not those types; BLIND=45: only not the steering cells. Turns are signed by the pull: + is with it"""
import functools
import multiprocessing as mp
import os
import sys

from pathlib import Path

import numpy as np

from . import l02, l55, l65, l68, l88, l98, l112, l123, l128, l129, l131, learn
from .foresee import foresees, quick
from .hush import hushed
from .world import STEP

G = l02.G


def life(job):
    arm, seed = job
    rider = l123.Rider(seed, True)
    if not os.environ.get("TEN"):
        l129.awake(seed, l88.RATE)
    p = l131.rule(arm, seed)
    if os.environ.get("HUSH"):
        hushed(p, float(os.environ["HUSH"]))
    p.eta *= float(os.environ.get("SCALE", 1))
    if os.environ.get("FORESEE"):
        foresees(p, float(os.environ["FORESEE"]))
    if os.environ.get("QUICK"):
        quick(p, float(os.environ["QUICK"]))
    if os.environ.get("TEACH"):
        b = G["net"][0].twin(10300 + seed)
        b.__class__ = l65.Lit
        b.light(10300 + seed)
        sides = l112.found(b, l55.REST, p.goal)
        l112.hear(p, sides)
        print(seed, "teachers", [(len(c), round(float(x), 1), dict(zip(*[q.tolist() for q in np.unique(G["fly"].type[c].astype(str), return_counts=True)]))) for c, x in sides], flush=True)
    gaze, err = rider.ride(p.b, l02.path(8300 + seed, SECONDS), (1 if seed % 2 else -1) * PULL, p.goal, p.own, p)
    turn = np.diff(gaze) / STEP * (1 if seed % 2 else -1)
    cut = lambda x: x[:len(x) // 6 * 6].reshape(6, -1).mean(1)
    return arm, seed, cut((np.abs(err) < 60).astype(float)).round(2), cut(turn).round(), np.log(p.m).std(), (p.m > 9.9).sum(), p.m.mean(), f"see-saw hears {p.h_m.mean():.2f}, at a limit {((p.h_m < .101) | (p.h_m > 9.9)).mean():.2f}" if hasattr(p, "h_m") else f"foreseen {1 - p.f_sq[1] / max(p.f_sq[0], 1e-9):.2f} of what is felt" if hasattr(p, "f_sq") else ""


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    G["folder"], arms, seeds = sys.argv[1], sys.argv[2].split(","), [int(x) for x in sys.argv[3].split(",")]
    SECONDS, PULL = float(sys.argv[4]) if len(sys.argv) > 4 else 60., float(sys.argv[5]) if len(sys.argv) > 5 else 0.
    l68.ready()
    l98.setup("steady")
    if os.environ.get("BLIND"):
        b, who = G["net"][0], os.environ["BLIND"]
        if who == "1":
            print("cut", *l128.blind(b), flush=True)
        else:
            f = G["fly"]
            pre = np.concatenate(list(l129.steers().values())) if who == "45" else np.flatnonzero(np.isin(f.type, who.split("+")))
            at = np.concatenate([np.arange(b.ptr[c], b.ptr[c + 1]) for c in pre])
            at = at[np.isin(b.dst[at], np.flatnonzero(np.isin(f.type, l55.TURNS)))]
            b.w = b.w.copy()
            print("cut from", who, len(at), "connections,", round(float(np.abs(b.w[at]).sum() / .275)), "contacts", flush=True)
            b.w[at] = 0
        learn.own = functools.partial(learn.own, file=Path("out/lazo/synapses_l128.f4"))
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 2)), maxtasksperchild=1) as pool:
        for arm, seed, front, turn, sd, top, mean, more in pool.imap_unordered(life, [(a, s) for a in arms for s in seeds], chunksize=1):
            print(f"{arm:<5} {seed} pull {PULL:.0f} | in front {front} | turns {turn} deg/s | sizes: sd of the log {sd:.3f}, at the top {top}, mean {mean:.2f} {more}", flush=True)
