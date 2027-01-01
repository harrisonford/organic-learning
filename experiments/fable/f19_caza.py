"""F19f · New hunts for cords already grown. Nothing is learned here: a saved cord of F19c or F19d, its brain, and three minutes of hunt
that can differ from the one the life had:

  see=0      the eye is silenced (does the robot go to the prey by sight, or does it advance and sweep?)
  world=1    the preys appear at other places than in the life's own hunt
  speed=.05  the prey moves in a straight line at this speed, m/s, in a direction drawn by lot each time it appears
  far=1.5    the prey appears this far, m (the lives had .8)

python -m experiments.fable.f19_caza NAME FROM "ARM BODY SEEDS [see=0 world=1 speed=.05 far=.8 seconds=180]" ...
    FROM: the run whose cords are used (out/fable/f19/FROM). Results in out/fable/f19/NAME, one per arm, seed and set of options
python -m experiments.fable.f19_caza tabla NAME
"""
import json
import multiprocessing as mp
import os
import sys
import time

import numpy as np

from experiments.lazo.world import STEP, Motion, wrap

from . import f18
from .f01 import G, ready
from .f03 import Shared
from .f06 import own
from .f09 import Late
from .f17 import body
from .f19 import AHEAD, OUT, bouts, plugs
from .f18 import BALL, EAT, EMPTY, FRONT, LOST, RATE, REACH, walked


class Prey:
    """the hunt of F18, with the distance as an option and a prey that can move"""

    def __init__(self, seed, far, speed):
        self.rng, self.at, self.age, self.lost, self.far, self.speed, self.way = np.random.default_rng(seed), None, 0., 0, far, speed, np.zeros(2)

    def prey(self, pos, head, eaten):
        if self.at is None or eaten or self.age >= LOST:
            self.lost += self.at is not None and not eaten
            a, c = np.radians(self.rng.uniform(-180, 180, 2))
            self.at, self.age, self.way = pos + self.far * np.array([np.cos(a), np.sin(a)]), 0., self.speed * np.array([np.cos(c), np.sin(c)])
        self.at = self.at + self.way * STEP
        self.age += STEP
        return self.at


def hunt(job):
    j = dict(see=1., world=0, speed=0., far=f18.FAR, seconds=180., fill=20.) | job
    seed, arm = j["seed"], j["arm"]
    f, lc, dn, plug = G["fly"], G["lc"], G["dn"], plugs(arm)
    saved = np.load(OUT / j["from"] / f"{arm}_{j['body']}_{seed}.npz")
    assert (saved["dn"] == dn).all()
    s, b, brain = saved["s"], body(j["body"]), own(G["net"][0], 3000 + seed)
    if s.ndim == 3:                                            # the cord of F09; the chain only matters while learning
        cord = Late(len(dn), b.units, G["sign"][dn], 3000 + seed, .5, tuple(range(1, len(s) + 1)))
    else:
        cord = Shared(len(dn), b.units, G["sign"][dn], 3000 + seed)
    cord.s[:] = s
    world = Prey((9000 if j["world"] else 7000) + seed, j["far"], j["speed"])
    eye, rover = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), b.model.body("rover").id
    cells, reserve, on, eaten = np.r_[lc, plug[0], plug[1]], 0., 0., False
    r = dict(taste=[], pos=[], gaze=[], dist=[], meal=[], bear=[], prey=[])
    for _ in range(round(j["seconds"] / STEP)):
        pos, head = b.d.xpos[rover][:2].copy(), np.radians(b.gaze())
        at = world.prey(pos, head, eaten)
        b.d.mocap_pos[0] = [at[0], at[1], .17]
        mouth = pos + FRONT * np.array([np.cos(head), np.sin(head)])
        taste = bool(np.hypot(*(at - mouth)) <= BALL + REACH)
        reserve = min(1., reserve + STEP / j["fill"]) if taste else max(0., reserve - STEP / EMPTY)
        n = brain.run(STEP * 1e3, cells, np.r_[eye(b.look()) * 100. * j["see"], np.full(len(plug[0]), RATE * (1 - reserve)), np.full(len(plug[1]), RATE * taste)])[dn]
        b.act(cord.step(n, False, False, None, True))
        on += STEP * taste
        eaten = on >= EAT
        on = 0. if eaten else on
        bear = float(wrap(np.degrees(np.arctan2(at[1] - pos[1], at[0] - pos[0])) - b.gaze()))
        for k, v in zip(r, (taste, pos, b.gaze(), np.hypot(*(at - pos)), eaten, bear, at.copy())):
            r[k].append(v)
    r = {k: np.array(v) for k, v in r.items()}
    go = np.diff(r["pos"], axis=0)                             # of the way made forward, the part made with the prey ahead
    go = np.maximum(0, go[:, 0] * np.cos(np.radians(r["gaze"][:-1])) + go[:, 1] * np.sin(np.radians(r["gaze"][:-1])))
    t = bouts(r["taste"])
    j["hunt"] = dict(meals=int(r["meal"].sum()), lost=int(world.lost), walked=round(walked(r), 2), forward=round(float(go.sum()), 2),
                     toward=round(float(go[np.abs(r["bear"][:-1]) < AHEAD].sum() / max(go.sum(), 1e-9)), 3), bouts=len(t),
                     turned=round(float(np.abs(wrap(np.diff(r["gaze"]))).sum() / j["seconds"]), 1), nearest=round(float(r["dist"].min()), 2),
                     at=[round(float(x), 1) for x in np.flatnonzero(r["meal"]) * STEP])
    name = f"{arm}_{j['body']}_{seed}_see{j['see']:g}_world{int(j['world'])}_speed{j['speed']:g}_far{j['far']:g}"
    (OUT / j["name"]).mkdir(parents=True, exist_ok=True)
    np.savez_compressed(OUT / j["name"] / name, **{k: v.astype("f4") if v.dtype == float else v for k, v in r.items()})
    (OUT / j["name"] / f"{name}.json").write_text(json.dumps(j))
    return j


def show(j):
    h = j["hunt"]
    what = ("blind " if not j["see"] else "") + ("new places " if j["world"] else "") + (f"prey at {j['speed']:g} m/s " if j["speed"] else "") + (f"from {j['far']:g} m " if j["far"] != f18.FAR else "")
    print(f"{j['from']:10s} {j['arm']:9s} {j['body']:6s} seed {j['seed']} {what or 'as in its life ':26s}| meals {h['meals']:2d}, prey lost {h['lost']}, made {h['forward']:5.1f} m forward, "
          f"{h['toward']:.2f} of it with the prey ahead, turned {h['turned']:3.0f} deg/s, nearest {h['nearest']:.2f} m", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "tabla":
        for j in sorted((json.loads(p.read_text()) for p in (OUT / sys.argv[2]).glob("*.json")), key=lambda j: (j["from"], j["arm"], -j["see"], j["world"], j["speed"], j["far"], j["seed"])):
            show(j)
        sys.exit()
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name, source, jobs = time.time(), sys.argv[1], sys.argv[2], []
    for spec in sys.argv[3:]:
        arm, bod, seeds, *rest = spec.split()
        jobs += [{"name": name, "from": source, "arm": arm, "body": bod, "seed": int(s)} | {k: float(v) for k, v in (x.split("=") for x in rest)} for s in seeds.split(",")]
    ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap(hunt, jobs, chunksize=1):
            show(r)
    print(round(time.time() - t), "s")
