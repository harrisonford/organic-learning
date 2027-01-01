"""F10 · For life: the cord goes on twitching and learning awake, nothing limits its contact, and each body finds its own level.

The cord of F03 is told how much input a motor unit can hold (ROOM). That number is mine and it is the gain of the loop: it leaves the
reference body well below what it could do, and bodies with weak or late motors out. Here the limit is taken away and nothing is put in
its place. The rule is the one of F03, unchanged, and it never stops: asleep in the nest, and awake while the robot follows the dot, with
the units still twitching. The only brake is the reflex itself: once it cancels what a twitch causes, the twitch has nothing left to teach.

The fly does this in tethered flight: it compares its own torque pulses with what it sees move and "adjusts its internal gain so as to keep
the total gain constant" (Wolf and Heisenberg 1990, doi 10.1007/BF00188119).

Arms:
  vida     the cord of F03 with no limit: NEST minutes asleep, then AWAKE minutes following the dot, twitching and learning all along
  tope     the same life with the limit of F03
  ramas    vida with the four branches of F09 on each contact
  suelta   vida, but awake nothing of what the brain says reaches the motors: the robot only twitches while the dot goes by. No reflex
           acts, so nothing can cancel what a twitch causes
  ajena    vida, but awake the rule hears the descending cells of another life in the same body, a `vida` run with keep=1:
           the next seed of the list, or other=SEED

The rule runs ETA / 0.5 times faster than in F01 to F05, which stands for a life that many times longer.
A life is examined after the nest and at the end, and at the end also with every contact multiplied by each number in scale=.

python -m experiments.fable.f10 NAME "ARM BODY SEEDS [nest=5 awake=40 eta=4 scale=.5,2 keep=1 other=82]" ...     results in out/fable/f10/NAME
"""
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from experiments.lazo import l02
from experiments.lazo.world import STEP

from .cordon import ROOM
from .f01 import G, body, exam, live, ready
from .f03 import Shared, still
from .f06 import own, sleep          # f06 also adds the body `flojo`
from .f09 import CHAIN, Late, brief

OUT = Path("out/fable/f10")


class Tape:
    """what the descending cells fire, or which units twitch, step by step, kept on disk and not in memory"""

    def __init__(self, path, steps, cells):
        self.a, self.i = np.lib.format.open_memmap(path, mode="w+", dtype="u1", shape=(steps, cells)), 0

    def append(self, row):
        self.a[self.i], self.i = row, self.i + 1


def order(w):
    """for the bodies on two wheels (units: left forward, left back, right forward, right back): the share of the contact that is
    one-sided, cell by cell (1: every cell is wired to turn one way only), and the share that pushes a wheel both ways at once"""
    left, right, total = w[1] + w[2], w[0] + w[3], max(float(w.sum()), 1e-12)
    return round(float(np.abs(left - right).sum() / total), 3), round(float((np.minimum(w[0], w[1]) + np.minimum(w[2], w[3])).sum() * 2 / total), 3)


def look(brain, j, cord, k=1.):
    s0 = cord.s.copy()
    cord.s = s0 * k
    brain.rest()
    out = brief(exam(brain, j["body"], cord, "sueno"))
    cord.s = s0
    brain.rest()
    return out


def life(job):
    j = dict(nest=5., awake=40., eta=4., scale=".5,2", other=0, keep=0) | job
    dn, seed, bd, arm = G["dn"], j["seed"], body(j["body"]), j["arm"]
    brain, a = own(G["net"][0], 3000 + seed), (len(dn), bd.units, G["sign"][dn], 3000 + seed, j["eta"])
    cord = Late(*a, CHAIN["varias"]) if arm == "ramas" else Shared(*a, ROOM if arm == "tope" else 1e9)
    contact = lambda: [round(float(x), 2) for x in cord.w.sum(1)]
    (OUT / j["name"]).mkdir(parents=True, exist_ok=True)
    name = f"{arm}_{j['body']}_{seed}"
    sleep(brain, bd, cord, still(5000 + seed, j["nest"] * 60))
    j["contact_nest"], j["after_nest"], j["along"] = contact(), look(brain, j, cord), []
    path, per = l02.path(6000 + seed, j["awake"] * 60), round(60 / STEP)
    heard = np.load(OUT / j["name"] / f"vida_{j['body']}_{int(j['other'])}.npy", mmap_mode="r") if arm == "ajena" else None
    keep = (Tape(OUT / j["name"] / f"{name}.npy", len(path), len(dn)), Tape(OUT / j["name"] / f"{name}_twitch.npy", len(path), bd.units)) if j["keep"] else None
    seen = []                                                                               # where the dot is from the gaze, deg, each step awake
    for k in range(0, len(path), per):
        err, cmd, _ = live(brain, bd, cord, path[k:k + per], True, True, None if heard is None else heard[k:k + per], keep=keep, drive=arm != "suelta")
        e = np.abs(err)
        seen.append(err.astype("f2"))
        j["along"].append(dict(front=round(float((e < 60).mean()), 3), err=round(float(np.median(e)), 1), effort=round(float(np.abs(cmd / bd.top).mean()), 3),
                               contact=contact()))
    if keep:
        keep[0].a.flush(), keep[1].a.flush()
    j["contact"], j["wired"] = contact(), int((cord.w.max(0) > .01).sum())
    j["one_sided"], j["both_ways"] = order(cord.w) if bd.units == 4 else (None, None)
    j["branches"] = [round(float(np.maximum(cord.s[k], 0).sum() / max(cord.w.sum(), 1e-12)), 3) for k in range(len(cord.s))] if arm == "ramas" else []
    j["end"] = look(brain, j, cord)
    j["scaled"] = {k: look(brain, j, cord, float(k)) for k in str(j["scale"]).split(",") if k}
    np.savez_compressed(OUT / j["name"] / name, s=cord.s, dn=dn, err=np.concatenate(seen))
    (OUT / j["name"] / f"{name}.json").write_text(json.dumps(j))
    return j


def parse(name, spec):
    arm, bod, seeds, *rest = spec.split()
    extra = {k: v if k == "scale" else float(v) for k, v in (x.split("=") for x in rest)}
    seeds = [int(s) for s in seeds.split(",")]                 # ajena: each life hears the next seed of the list, the last hears the first
    return [dict(name=name, arm=arm, body=bod, seed=s, other=seeds[(i + 1) % len(seeds)]) | extra for i, s in enumerate(seeds)]


def show(j):
    say = lambda v: f"front {v['front']:.2f}, ahead {v['ahead']:.2f}, error {v['err']:.0f} deg, effort {v['effort']:.2f}, turned {v['turned']:.0f} deg/s"
    mean = lambda r: round(float(np.mean(r)), 1)
    every = j["along"][4::5]
    print(f"{j['arm']:6s} {j['body']:7s} seed {j['seed']:3d} | after the nest: contact {mean(j['contact_nest'])}, {say(j['after_nest'])}\n"
          f"      awake, every 5 minutes: contact {[mean(a['contact']) for a in every]}\n"
          f"      awake, every 5 minutes: in front {[round(float(np.mean([a['front'] for a in j['along'][i:i + 5]])), 2) for i in range(0, len(j['along']), 5)]}\n"
          f"      at the end: contact {j['contact']}, wired {j['wired']}, branches {j['branches']}, {say(j['end'])}"
          + "".join(f"\n      contacts x{k}: {say(v)}" for k, v in j["scaled"].items()), flush=True)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name = time.time(), sys.argv[1]
    jobs = [j for spec in sys.argv[2:] for j in parse(name, spec)]
    ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(life, jobs, chunksize=1):
            show(r)
    print(round(time.time() - t), "s")
