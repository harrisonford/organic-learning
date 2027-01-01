"""F09 · The body's time: contacts that remember a twitch for different lengths of time.

The cord of F01 and F03 remembers a twitch for about 50 ms (MARK). A body whose motors answer 100 ms late returns the consequence when
that memory is gone, and the cord stays blank. Here each motor unit takes its input through several branches. All of them see the unit's
twitches. Each remembers them through a chain of 1, 2, 3 ... stages of MARK, so the memory of the next one peaks about MARK later. Each
branch is the cord of F03 by itself, learning at its rate divided by the number of branches, and with no limit to its contact. What a cell
sends to a unit is the sum over the branches. Nobody says which branch suits the body.

In the cerebellum the timing of plasticity matches the delay of the feedback, and cells differ in the interval they are tuned to
(Suvrathan, Payne and Raymond 2016, doi 10.1016/j.neuron.2016.10.022).

Arms:
  una        one branch, a chain of one stage: the cord of F03 with no limit to its contact
  varias     four branches, chains of 1, 2, 3 and 4 stages
  tarde      one branch, a chain of 4 stages: every contact looks back late (is it the variety, or only looking later?)
  ajena      varias, and the rule hears the descending cells of another life in the same body: the next seed of the list, or other=

A life is MINUTES asleep in the still nest: the units twitch and nothing of what the brain says reaches the motors. Then the exam of F01,
with the cord as it is and with every contact multiplied by each number in scale=.

python -m experiments.fable.f09 NAME "ARM BODY SEEDS [minutes=10 scale=4 other=1]" ...       results in out/fable/f09/NAME
"""
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from experiments.lazo.world import STEP

from .cordon import FAST, FULL, LAST, MARK, USUAL
from .f01 import BODY, EXAM, G, body, exam, ready
from .f03 import Shared, still
from .f06 import own, sleep

OUT = Path("out/fable/f09")
CHAIN = dict(una=(1,), varias=(1, 2, 3, 4), tarde=(4,), ajena=(1, 2, 3, 4))
BODY.update(tardio2=dict(kind="eje", lag=10))              # 200 ms late; tardio is 100 ms


class Late(Shared):
    """one cord of F03 per branch; branch k remembers a twitch through a chain of chain[k] stages of MARK"""

    def __init__(self, cells, units, sign, seed, eta, chain=(1,)):
        super().__init__(cells, units, sign, seed, eta, 1e9)
        self.chain = tuple(chain)
        self.s = np.zeros((len(self.chain), units, cells))
        self.m = np.zeros((max(self.chain), units))            # the chain of memories of the twitch; the first is the mark of F03
        self.tape, self.t, self.told = None, 0, np.zeros(cells)

    @property
    def w(self):                                               # what each cell sends to each unit
        return np.maximum(0, self.s).sum(0)

    def step(self, spikes, learn=True, twitch=True, heard=None, drive=True):
        self.now += (spikes / STEP - self.now) * STEP / FAST
        told = self.now
        if self.tape is not None and learn:                    # the rule hears another life
            self.told += (self.tape[self.t] / STEP - self.told) * STEP / FAST
            told, self.t = self.told, self.t + 1
        if twitch:
            start = (self.left <= 0) & (self.rng.random(len(self.left)) < STEP / self.every)
            self.left[start] = round(LAST / STEP)
        self.twitch = np.where(self.left > 0, self.size, 0.) if twitch else np.zeros_like(self.twitch)
        self.left -= self.left > 0
        if learn:
            rise = (told - self.usual) / FULL * self.sign
            for k, n in enumerate(self.chain):
                dw = -self.eta / len(self.chain) * STEP * np.outer(self.m[n - 1], rise)
                dw -= dw.mean(0, keepdims=True)
                self.s[k] = np.maximum(self.s[k] + dw, 0)
        self.usual += (told - self.usual) * STEP / USUAL
        for n in range(len(self.m) - 1, 0, -1):
            self.m[n] += (self.m[n - 1] - self.m[n]) * STEP / MARK
        self.m[0] += (self.twitch - self.m[0]) * STEP / MARK
        return np.maximum(0, (self.w @ (self.now * self.sign / FULL) if drive else 0.) + self.twitch)


def brief(rows):
    mean = lambda key, part: round(float(np.mean([r[key] for r in rows[part]])), 3)
    return dict(front=mean("front", slice(0, 3)), ahead=mean("ahead", slice(0, 3)), err=mean("err", slice(0, 3)), effort=mean("effort", slice(0, 3)),
                turned=mean("turned", slice(0, 3)), slow=mean("front", slice(3, 4)), fast=mean("front", slice(4, 5)))


def life(job):
    j = dict(minutes=10., eta=.5, scale="4", other=0) | job
    dn, seed, bd = G["dn"], j["seed"], body(j["body"])
    brain = own(G["net"][0], 3000 + seed)
    cord = Late(len(dn), bd.units, G["sign"][dn], 3000 + seed, j["eta"], CHAIN[j["arm"]])
    (OUT / j["name"]).mkdir(parents=True, exist_ok=True)
    if j["arm"] == "ajena":
        cord.tape = np.load(OUT / j["name"] / f"varias_{j['body']}_{int(j['other'])}.npz")["spikes"]
    keep = [] if j["arm"] == "varias" else None
    sleep(brain, bd, cord, still(5000 + seed, j["minutes"] * 60), keep=keep)
    j["contact"] = [round(float(x), 3) for x in cord.w.sum(1)]
    j["branches"] = [round(float(np.maximum(cord.s[k], 0).sum() / max(cord.w.sum(), 1e-12)), 3) for k in range(len(cord.chain))]
    j["wired"], j["exam"], s0 = int((cord.w.max(0) > .01).sum()), {}, cord.s.copy()
    for k in ["1"] + [x for x in str(j["scale"]).split(",") if x]:
        cord.s = s0 * float(k)
        brain.rest()
        j["exam"][k] = brief(exam(brain, j["body"], cord, "sueno"))
    name = f"{j['arm']}_{j['body']}_{seed}"
    np.savez_compressed(OUT / j["name"] / name, s=s0, dn=dn, **({} if keep is None else dict(spikes=np.array(keep))))
    (OUT / j["name"] / f"{name}.json").write_text(json.dumps(j))
    return j


def parse(name, spec):
    arm, bod, seeds, *rest = spec.split()
    extra = {k: v if k == "scale" else float(v) for k, v in (x.split("=") for x in rest)}
    seeds = [int(s) for s in seeds.split(",")]                 # ajena: each life hears the next seed of the list, the last hears the first
    return [dict(name=name, arm=arm, body=bod, seed=s, other=seeds[(i + 1) % len(seeds)]) | extra for i, s in enumerate(seeds)]


def show(j):
    say = lambda v: f"front {v['front']:.2f}, ahead {v['ahead']:.2f}, error {v['err']:.0f} deg, effort {v['effort']:.2f}, turned {v['turned']:.0f} deg/s"
    print(f"{j['arm']:6s} {j['body']:7s} seed {j['seed']:3d} | contact {j['contact']}, wired {j['wired']}, share by branch {j['branches']}"
          + "".join(f"\n      contacts x{k}: {say(v)}" for k, v in j["exam"].items()), flush=True)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name = time.time(), sys.argv[1]
    jobs = [j for spec in sys.argv[2:] for j in parse(name, spec)]
    ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(life, jobs, chunksize=1):
            show(r)
    print(round(time.time() - t), "s")
