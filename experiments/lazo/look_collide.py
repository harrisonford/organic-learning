"""A look after L148: on the searching brain, once the steering rule has learned a pull, the robot holds a thing about 30 deg off the front. What do the thing's outputs add to the body's correction?
(Written when I read that as "it loses every thing"; and the searching brain of L148's first run never had what was learned of the thing. Here the thing is a newborn one, so neither matters.)
The steering synapses that a life of L148 left (out/lazo/l148/things_body_CORD.npz, `steer`: learned on the searching brain, following a dot alone) are put on a newborn searching brain,
on the same map (the thin side raised by hand). Nothing learns. One brain only: the cuts go into the synapses that brain runs on.
Looks of 8 s from both sides, without the pull and with it, with the newborn steering synapses and with the learned ones:
dot        the dot alone
B          thing B, never prized
B-27       thing B with what its Kenyon cells say to MBON27 (away) cut by hand: what a prized thing is after learning
B-toward   thing B with what they say to MBON32 and MBON35 (toward) cut
B-all      thing B with what they say to every output cell of the learning centre cut: the Kenyon cells fire and no output cell hears them
Read: the share of the last 6 s with the dot within 20 deg of the front, where the robot holds it (median and sd of those 6 s), and the Hz of the steering cells the cord reads, left and right.
python -m experiments.lazo.look_collide FOLDER_OF_F03_LIVES [cords]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129, l132
from .l136 import SHARE, SIDES, steps
from .l138 import NEAR, SECONDS, START
from .l142 import Robot
from .look_flight import evened

G, OUT, READ = l02.G, Path("out/lazo/collide"), ("DNa02", "DNa03", "DNa13", "DNg13")


def life(seed):
    f, rider = G["fly"], l123.Rider(seed, True)
    kinds, side = f.type.astype(str), f.side.astype(str)
    base = G["net"][0]
    evened(base, kinds, side, "inout")                            # in this process only
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)
    b = p.b                                                       # the rule gives its brain its own copy of the synapses (learn.own): everything here reads and writes that copy
    rng, kc = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d")
    thing = {}
    for s in SIDES:                                               # thing B of L136 to L148
        c = rng.permutation(kc[side[kc] == s])
        n = round(SHARE * len(c))
        thing[s] = np.sort(c[n:2 * n])
    with np.load(f"out/lazo/l148/things_body_{seed}.npz") as q:
        learned, pull = q["steer"], float(q["pull"])
    slots = np.concatenate([np.arange(base.ptr[c], base.ptr[c + 1]) for s in SIDES for c in thing[s]])
    to, keep = kinds[base.dst[slots]], b.w[slots].copy()
    cuts = {"dot": None, "B": (), "B-27": ("MBON27",), "B-toward": ("MBON32", "MBON35"), "B-all": tuple(sorted(t for t in set(to) if t.startswith("MBON")))}
    dn = {(t, s): np.flatnonzero((kinds[rider.dn] == t) & (side[rider.dn] == s)) for t in READ for s in SIDES}
    err, hz = [], []
    for m in (p.m.copy(), learned):
        p.put(m)
        for what, cut in cuts.items():
            b.w[slots] = keep
            if cut:
                b.w[slots[np.isin(to, cut)]] = 0.
            for x in (0., pull):
                for s in (1, -1):
                    r = Robot(b, rider, p.goal, x)
                    b.rest()
                    e, now = [], []
                    for _ in range(steps(SECONDS)):
                        e.append(r.step(s * START, None if cut is None else thing))
                        now.append([r.now[i].mean() if len(i) else 0. for i in dn.values()])
                    err.append(e)
                    hz.append(np.mean(now[steps(2.):], 0))
    b.w[slots] = keep
    shape = (2, len(cuts), 2, 2)
    err, hz = np.reshape(err, shape + (-1,)), np.reshape(hz, shape + (-1,))        # steering (newborn, learned) x what x pull (none, this one) x side x ...
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{seed}.npz", err=err, hz=hz, pull=pull, what=list(cuts), read=[f"{t} {s}" for t, s in dn], cells=[len(i) for i in dn.values()])
    return seed, pull, err, hz, list(cuts), [len(i) for i in dn.values()]


def show(seed, pull, err, hz, what, cells):
    last = err[..., steps(2.):]
    front, mid, sd = (np.abs(last) < NEAR).mean(-1), np.median(last, -1), last.std(-1)
    print(f"cord {seed}, pull {pull:+.0f} deg/s. Cells the cord reads, left/right: " + ", ".join(f"{t} {cells[2 * i]}/{cells[2 * i + 1]}" for i, t in enumerate(READ)))
    for j, name in enumerate(("newborn steering", "learned steering")):
        for k, w in enumerate(what):
            for x, tag in enumerate(("no pull", "pulled ")):
                rates = " ".join(f"{t} {hz[j, k, x, :, 2 * i].mean():.0f}/{hz[j, k, x, :, 2 * i + 1].mean():.0f}" for i, t in enumerate(READ))
                print(f"  {name} | {w:<8} | {tag} | in front from the left/right {front[j, k, x, 0]:.2f}/{front[j, k, x, 1]:.2f} | where it holds the dot, deg (median of the last 6 s; + = to the left) {mid[j, k, x, 0]:+.0f}/{mid[j, k, x, 1]:+.0f}, sd {sd[j, k, x, 0]:.0f}/{sd[j, k, x, 1]:.0f} | Hz left/right: {rates}", flush=True)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0 = time.time()
    seeds = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "21,22,23").split(",")]
    if sys.argv[1] == "table":
        for s in seeds:
            with np.load(OUT / f"{s}.npz") as q:
                show(s, float(q["pull"]), q["err"], q["hz"], list(q["what"]), list(q["cells"]))
        sys.exit()
    G["folder"] = sys.argv[1]
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(life, seeds, chunksize=1):
            show(*r)
            print(round(time.time() - t0), "s", flush=True)
