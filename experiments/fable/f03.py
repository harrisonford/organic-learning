"""F03: the quiet nest. In F01 the robot slept while the dot kept moving at 75 deg/s, so what a twitch did to a cell was buried under what
the dot did to it: about as much noise as evidence per minute, one life in seven wired on one side only, and a life that heard another's
cells reached .73 by chance. A pup twitches in a still nest, where the only thing that follows a twitch is the twitch's own return.
Here the world is still while the robot sleeps: the dot holds its place, and every few seconds it is somewhere else.

In a still world a twitch can only make a cell fire MORE (the dot sweeps across the eye), never less. That is the half of the rule the rat
pups showed (Petersson et al. 2003: the input that grows after a twitch is weakened). For the other half, a cell shares out its changes:
what it withdraws from one unit it puts on its other units (`Shared`). And a contact that is gone keeps no account of what went against
it: it can come back as fast as it first came. Both are assumptions of this line; docs/loops/fable/FUENTES.md says what supports them.

worlds   quieto   the dot holds still 4 to 8 s, then is somewhere else
         movido   the dot of F01, 75 deg/s, turning back every 1 to 3 s
rules    repartida  shared out, nothing kept below zero
         memoria    shared out, and the account can go below zero as in F01
         sola       the rule of F01 as it is
         ajena      repartida, but the rule hears the descending cells of another life
         alreves    repartida turned around
bodies   a body of cuerpo.py; invertido (both wheels answer the other way); mixto (wheels and head, only the wheels the other way);
         or A>B: asleep in A, then the body is B with no word to anyone, and it sleeps in B

A life: asleep MINUTES in A (and THEN in B), with awake exams (no rule, no twitches) when it has slept AT minutes in its last body.
With awake=1 it does not sleep: it lives those minutes awake, the cells driving the units through what is wired, twitching and learning.
python -m experiments.fable.f03 NAME "RULE WORLD BODY SEEDS [key=value ...]" ...      results in out/fable/f03/NAME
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

from .cordon import FAST, FULL, LAST, MARK, USUAL, Cord
from .f01 import BODY, EXAM, G, body, exam, live, ready

OUT = Path("out/fable/f03")
HOLD = (4., 8.)                                  # s the dot stays where it is
BODY.update(invertido=dict(kind="eje", strength=(-1., -1.)),            # both wheels answer the other way
            mixto=dict(kind="ambos", strength=(-1., -1., 1.)))          # wheels and head: the wheels the other way, the head as before


class Shared(Cord):
    """the cord of F01, and a cell's changes are shared out among its units: they add up to zero.
    depth: how far below zero an account can go. 0: a contact that is gone remembers nothing."""
    depth = 0.

    def step(self, spikes, learn=True, twitch=True, heard=None, drive=True):
        self.now += (spikes / STEP - self.now) * STEP / FAST
        if heard is None:
            told = self.now
        else:
            self.told = getattr(self, "told", np.zeros_like(self.now))
            self.told += (heard / STEP - self.told) * STEP / FAST
            told = self.told
        if twitch:
            start = (self.left <= 0) & (self.rng.random(len(self.left)) < STEP / self.every)
            self.left[start] = round(LAST / STEP)
        self.twitch = np.where(self.left > 0, self.size, 0.) if twitch else np.zeros_like(self.twitch)
        self.left -= self.left > 0
        if learn:
            dw = -self.eta * STEP * np.outer(self.mark, (told - self.usual) / FULL * self.sign)
            dw -= dw.mean(0, keepdims=True)
            self.s += dw
            total = self.w.sum(1, keepdims=True)
            self.s = np.where(self.s > 0, self.s * np.minimum(1, self.room / np.maximum(total, 1e-9)), np.maximum(self.s, -self.depth))
        self.usual += (told - self.usual) * STEP / USUAL
        self.mark += (self.twitch - self.mark) * STEP / MARK
        return np.maximum(0, (self.w @ (self.now * self.sign / FULL) if drive else 0.) + self.twitch)


def still(seed, seconds):
    rng, out, n = np.random.default_rng(seed), [], round(seconds / STEP)
    while len(out) < n:
        out += [rng.uniform(-180, 180)] * round(rng.uniform(*HOLD) / STEP)
    return np.array(out[:n])


def world(name, seed, seconds):
    return still(seed, seconds) if name == "quieto" else l02.path(seed, seconds)


def front(rows, part=slice(0, 3), key="front"):
    return round(float(np.mean([r[key] for r in rows[part]])), 2)


def life(job):
    j = dict(minutes=3., then=0., at="", eta=.5, awake=0.) | job
    dn, seed = G["dn"], j["seed"]
    a, b = (j["body"].split(">") + [None])[:2]
    brain = G["net"][0].twin(3000 + seed)
    cord = (Cord if j["rule"] == "sola" else Shared)(len(dn), body(a).units, G["sign"][dn], 3000 + seed, -j["eta"] if j["rule"] == "alreves" else j["eta"])
    if j["rule"] == "memoria":
        cord.depth = cord.room
    name = f"{j['rule']}{'-despierto' if j['awake'] else ''}_{j['world']}_{j['body'].replace('>', '_')}_{seed}"
    heard = np.load(OUT / j["name"] / f"repartida_{j['world']}_{a}_{j['other']}.npz")["spikes"] if j["rule"] == "ajena" else None
    per, at, snaps, keep = round(60 / STEP), [float(x) for x in str(j["at"]).split(",") if x], [], ([], [])

    def awake(which, paths=EXAM):
        hold = (cord.now.copy(), cord.usual.copy(), cord.mark.copy(), cord.left.copy(), cord.twitch.copy())
        rows = exam(brain, which, cord, "sueno", paths)
        cord.now, cord.usual, cord.mark, cord.left, cord.twitch = hold
        brain.rest()
        return rows

    def sleep(which, path, stops, log):
        """asleep in a body; an exam each time it has slept one of the stops (minutes), and a full one at the end"""
        bd, k, rows = body(which), 0, None
        if 0. in stops:
            log[0.] = front(awake(which, EXAM[:3]))
        for stop in sorted({round(m * per) for m in stops if 0 < m * per < len(path)} | {len(path)}):
            live(brain, bd, cord, path[k:stop], True, True, None if heard is None else heard[k:stop], keep=keep if which == a else None, drive=bool(j["awake"]))
            snaps.append(cord.s.copy())
            k = stop
            rows = awake(which) if stop == len(path) else awake(which, EXAM[:3])
            log[round(stop / per, 2)] = front(rows)
        return rows

    j["along"], j["after"] = {}, {}
    rows = sleep(a, world(j["world"], 5000 + seed, j["minutes"] * 60), [] if b else at, j["along"])
    if b:
        j["old"], j["front_old"] = rows, front(rows)
        rows = sleep(b, world(j["world"], 6000 + seed, j["then"] * 60), at, j["after"])
        j["front_back"] = front(awake(a, EXAM[:3]))
    j["exam"] = rows
    for key in ("ahead", "front", "err", "effort", "still", "turned"):
        j[key] = float(np.mean([r[key] for r in rows[:3]]))
        j[key + "_unseen"] = float(np.mean([r[key] for r in rows[3:]]))
    j["wired"], j["room"] = int((cord.s.max(0) > .01).sum()), [round(float(x), 2) for x in cord.w.sum(1)]
    (OUT / j["name"]).mkdir(parents=True, exist_ok=True)
    np.savez_compressed(OUT / j["name"] / name, s=cord.s, snaps=np.array(snaps, "f4"), spikes=np.array(keep[0], "u1"), twitch=np.array(keep[1], bool), dn=dn)
    (OUT / j["name"] / f"{name}.json").write_text(json.dumps(j))
    return j


def parse(name, spec):
    rule, wld, bod, seeds, *rest = spec.split()
    extra = {k: v if k == "at" else float(v) for k, v in (x.split("=") for x in rest)}
    seeds = [int(s) for s in seeds.split(",")]
    jobs = [dict(name=name, rule=rule, world=wld, body=bod, seed=s) | extra for s in seeds]
    for i, j in enumerate(jobs):
        if rule == "ajena":
            j["other"] = seeds[(i + 1) % len(seeds)]
    return jobs


def show(j):
    change = ">" in j["body"]
    print(f"{j['rule']:9s} {'awake ' if j['awake'] else ''}{j['world']:6s} {j['body']:13s} seed {j['seed']:3d}  front {j['front']:.2f} ahead {j['ahead']:.2f} still {j['still']:.2f} | each path "
          f"{[round(r['front'], 2) for r in j['exam']]} | room used {j['room']}"
          + (f" | in the old body {j['front_old']:.2f} | in the new one by minutes asleep in it {j['after']} | back in the old one {j['front_back']:.2f}" if change
             else f" | by minutes asleep {j['along']}"), flush=True)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name = time.time(), sys.argv[1]
    jobs = [j for spec in sys.argv[2:] for j in parse(name, spec)]
    ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(life, jobs, chunksize=1):
            show(r)
    print(round(time.time() - t), "s")
