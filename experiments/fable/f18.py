"""F18 · A need that complains until the mouth is on the prey (H2 of the ideas line, on the robot, with the fly's brain and the blank cord).

The robot gets a sense of its own inside: a few cells that fire while its reserve is low and fall silent while its mouth (the front of the
chassis) is on the prey. The cord hears them beside the brain's descending cells, and treats them by the same rule: a contact is kept on
the unit whose twitch quiets the cell. Nothing tells the cord that going forward reaches food.

The nest (asleep, twitching, ten minutes): every few seconds the prey is put somewhere new. Half of the times at the mouth, a few
centimetres ahead, as food is brought to a newborn; half at .55 m anywhere around, as in F11.
The hunt (awake, nothing learns, no twitches, three minutes): a still prey appears .8 m away, anywhere around. A second on it and it is
eaten; another appears. If 30 s pass without a meal it is moved. Then one minute with the reserve held full.

arms:  hambre   the cord hears the need
       sin      it does not (the same nest, the same hunt)
       ajena    in the nest it hears the need of another life (the next seed; after the third, the first): the same complaint, not its own
       lejos    it hears its own need, and the nest never puts the prey at the mouth
python -m experiments.fable.f18 f18 "hambre libre 1,2,3" "ajena libre 1,2,3" "sin libre 1,2,3" "hambre libre 1,2,3 brain=0" "lejos libre 1,2,3"
python -m experiments.fable.f18 tabla f18
"""
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from experiments.lazo.world import STEP, Motion, wrap

from .cordon import ROOM
from .f01 import G, ready
from .f03 import HOLD, Shared
from .f06 import own
from .f11 import DIST, Eye
from .f17 import body

OUT = Path("out/fable/f18")
CELLS, RATE = 10, 100.                           # the need: how many cells, and Hz when the reserve is empty
FRONT, BALL, REACH = .10, .12, .02               # m: the mouth from the robot's middle, the prey's radius, how near its surface counts as on it
FILL, EMPTY = 2., 60.                            # s with the mouth on the prey to fill an empty reserve; s for a full one to empty
EAT, FAR, LOST = 1., .8, 30.                     # s on a prey to finish it; m at which the next appears; s after which a prey not reached is moved
NEAR = (.01, .05, 20.)                           # the nest's prey at the mouth: its surface this far ahead (m, from and to), within this many deg


class Nest:
    def __init__(self, seed, near=.5):
        self.rng, self.left, self.near = np.random.default_rng(seed), 0, near

    def prey(self, pos, head, eaten):
        if self.left <= 0:
            self.left = round(self.rng.uniform(*HOLD) / STEP)
            if self.rng.random() < self.near:
                a = head + np.radians(self.rng.uniform(-NEAR[2], NEAR[2]))
                self.at = pos + (FRONT + BALL + self.rng.uniform(NEAR[0], NEAR[1])) * np.array([np.cos(a), np.sin(a)])
            else:
                a = np.radians(self.rng.uniform(-180, 180))
                self.at = pos + DIST * np.array([np.cos(a), np.sin(a)])
        self.left -= 1
        return self.at


class Hunt:
    def __init__(self, seed):
        self.rng, self.at, self.age, self.lost = np.random.default_rng(seed), None, 0., 0

    def prey(self, pos, head, eaten):
        if self.at is None or eaten or self.age >= LOST:
            self.lost += self.at is not None and not eaten
            a = np.radians(self.rng.uniform(-180, 180))
            self.at, self.age = pos + FAR * np.array([np.cos(a), np.sin(a)]), 0.
        self.age += STEP
        return self.at


def live(brain, b, cord, world, seconds, learn, twitch, drive, seed, hears, full=False, other=None):
    """one stretch of life. hears: the cord has the need cells. full: the reserve is held full. other: the need, in Hz per step, of another
    life, fed to the cord instead of its own. Returns what happened, step by step."""
    f, lc, dn = G["fly"], G["lc"], G["dn"]
    eye, rover, rng = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), b.model.body("rover").id, np.random.default_rng(seed)
    reserve, on, eaten, out = 0., 0., False, dict(need=[], taste=[], reserve=[], pos=[], gaze=[], dist=[], meal=[])
    for i in range(round(seconds / STEP)):
        pos, head = b.d.xpos[rover][:2].copy(), np.radians(b.gaze())
        at = world.prey(pos, head, eaten)
        b.d.mocap_pos[0] = [at[0], at[1], .17]
        n = brain.run(STEP * 1e3, lc, eye(b.look()) * 100.)[dn]
        mouth = pos + FRONT * np.array([np.cos(head), np.sin(head)])
        taste = bool(np.hypot(*(at - mouth)) <= BALL + REACH)
        reserve = 1. if full else min(1., reserve + STEP / FILL) if taste else max(0., reserve - STEP / EMPTY)
        need = 0. if taste else RATE * (1 - reserve)
        if hears:
            hz = need if other is None else other[i]
            n = np.r_[n, rng.binomial(round(STEP * 1e3 / 2.2), min(1., hz * 2.2e-3), CELLS)]
        b.act(cord.step(n, learn, twitch, None, drive))
        on = on + STEP if taste else 0.
        eaten = on >= EAT
        on = 0. if eaten else on
        for k, v in zip(out, (need, taste, reserve, pos, b.gaze(), np.hypot(*(at - pos)), eaten)):
            out[k].append(v)
    return {k: np.array(v) for k, v in out.items()}


def walked(r):
    return float(np.hypot(*np.diff(r["pos"], axis=0).T).sum())


def life(job):
    j = dict(minutes=10., eta=.5, room=ROOM, brain=1, hunt=180., rest=60.) | job
    seed, arm = j["seed"], j["arm"]
    if not j["brain"]:
        G["dn"] = G["lc"]
    dn, b, hears, tag = G["dn"], body(j["body"]), arm != "sin", "" if j["brain"] else "-ojo"
    brain = own(G["net"][0], 3000 + seed) if j["brain"] else Eye(G["fly"].n, 3000 + seed)
    cord = Shared(len(dn) + CELLS * hears, b.units, np.r_[G["sign"][dn], np.ones(CELLS * hears)], 3000 + seed, j["eta"], j["room"])
    (OUT / j["name"]).mkdir(parents=True, exist_ok=True)
    name = f"{arm}{tag}_{j['body']}_{seed}"
    other = np.load(OUT / j["name"] / f"hambre{tag}_{j['body']}_{seed % 3 + 1}.npz")["need"] if arm == "ajena" else None      # fails if that life is not there yet
    nest = live(brain, b, cord, Nest(5000 + seed, 0. if arm == "lejos" else .5), j["minutes"] * 60, True, True, False, 6000 + seed, hears, other=other)
    w = cord.w
    j["eyes"] = [round(float(x), 2) for x in w[:, :len(dn)].sum(1)]
    j["nest"] = dict(taste=round(float(nest["taste"].mean()), 3), begins=int((np.diff(nest["taste"].astype(int)) > 0).sum()), need=round(float(nest["need"].mean()), 1),
                     reserve=round(float(nest["reserve"].mean()), 2), walked=round(walked(nest), 2))
    j["contact"] = [round(float(x), 2) for x in w.sum(1)]
    if hears:
        own_ = w[:, len(dn):]
        j["need"] = dict(contact=round(float(own_.sum()), 3), units=[round(float(x), 3) for x in own_.sum(1)])
    np.savez_compressed(OUT / j["name"] / name, s=cord.s, dn=dn, need=nest["need"].astype("f4"))
    for key, seconds, full in (("hunt", j["hunt"], False), ("full", j["rest"], True)):
        brain.rest()
        cord.now[:], cord.usual[:], cord.mark[:], cord.left[:] = 0, 0, 0, 0
        b, world = body(j["body"]), Hunt(7000 + seed)
        r = live(brain, b, cord, world, seconds, False, False, True, 8000 + seed, hears, full=full)
        at = np.flatnonzero(r["meal"]) * STEP
        j[key] = dict(meals=int(r["meal"].sum()), lost=int(world.lost), walked=round(walked(r), 2), reserve=round(float(r["reserve"].mean()), 2),
                      need=round(float(r["need"].mean()), 1), at=[round(float(x), 1) for x in at],
                      turned=round(float(np.abs(wrap(np.diff(r["gaze"]))).sum() / seconds), 1), nearest=round(float(r["dist"].min()), 2))
    (OUT / j["name"] / f"{name}.json").write_text(json.dumps(j))
    return j


def show(j):
    n = j.get("need")
    print(f"{j['arm']:6s} {j['body']:6s} seed {j['seed']}{'' if j['brain'] else ' NO BRAIN'} | nest: mouth on the prey {j['nest']['taste']:.2f} of the time, begins {j['nest']['begins']} times, need {j['nest']['need']:.0f} Hz, "
          f"reserve {j['nest']['reserve']:.2f}, walked {j['nest']['walked']:.1f} m | contact of the brain's cells by unit {j['eyes']}" + (f" | the need's contact {n['contact']}, by unit {n['units']}" if n else ""))
    for key, label in (("hunt", "hunt, 3 min"), ("full", "reserve held full, 1 min")):
        h = j[key]
        print(f"      {label}: meals {h['meals']} (at s {h['at']}), prey moved after 30 s {h['lost']}, walked {h['walked']:.2f} m, turned {h['turned']:.0f} deg/s, nearest to a prey {h['nearest']:.2f} m, reserve {h['reserve']:.2f}, need {h['need']:.0f} Hz", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "tabla":
        for j in sorted((json.loads(p.read_text()) for p in (OUT / sys.argv[2]).glob("*.json")), key=lambda j: (j["body"], not j["brain"], j["arm"], j["seed"])):
            show(j)
        sys.exit()
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name = time.time(), sys.argv[1]
    jobs = []
    for spec in sys.argv[2:]:
        arm, bod, seeds, *rest = spec.split()
        jobs += [dict(name=name, arm=arm, body=bod, seed=int(s)) | {k: float(v) for k, v in (x.split("=") for x in rest)} for s in seeds.split(",")]
    ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap(life, jobs, chunksize=1):
            show(r)
    print(round(time.time() - t), "s")
