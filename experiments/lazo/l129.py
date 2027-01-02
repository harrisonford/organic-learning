"""L129: who steers is written in the map. Until now the brain learned on ten steering cells named from the literature (l02.READ), and through Fable's cord they carry a sixth of what turns this robot.
Here nobody names them: the rule works on every output cell that feels the see-saw (CB0757, LAL124: FELT contacts or more, and most of them from one side). Nothing says which way each one turns the robot; each learns from what it felt.
As in L88, before birth each of them finds the current that makes it fire at one rate, the same for all, with the see-saw lit and nothing to see. The rate is given.
pilot   at birth, nothing learns: following, and how far the see-saw moves the robot, with the ten (currents of L80) and with the cells of the map, by that rate
else    the lives of L125 and L123 (cord that knows the inverted body, ten minutes), with the cells of the map. Same seeds, same exams.
python -m experiments.lazo.l129 FOLDER_OF_F03_LIVES pilot|PULL[,PULL...] [rate in Hz] [n lives] [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l65, l68, l88, l98, l123
from .world import STEP

OUT, G, FELT = Path("out/lazo/l129"), l02.G, 30


def steers():
    """{side: the output cells of that side that feel the see-saw}"""
    f, b = G["fly"], G["net"][0]
    with np.load(next(Path(G["folder"]).glob("repartida_quieto_eje_invertido_*.npz"))) as z:
        dn = z["dn"]
    got = {}
    for s in ("left", "right"):
        got[s] = np.zeros(b.n)
        for c in np.flatnonzero(np.isin(f.type, l55.TURNS) & (f.side == s)):
            i = slice(b.ptr[c], b.ptr[c + 1])
            np.add.at(got[s], b.dst[i], np.abs(b.w[i]) / .275)
    l, r = got["left"][dn], got["right"][dn]
    mine = dn[(l + r >= FELT) & (np.abs(l - r) > .5 * (l + r))]
    return {s: np.sort(mine[f.side[mine] == s]) for s in ("left", "right")}


def settle(goal, seed, rate):
    """l88.settle for any cells and rate: the current each finds by its own spikes, in mV"""
    b, own, kept = G["net"][0].twin(8800 + seed), np.zeros(len(goal)), []
    b.__class__ = l65.Lit
    b.light(8800 + seed)
    for i in range(round(l88.BEFORE / STEP)):
        n = b.run(STEP * 1e3, np.zeros(0, int), np.zeros(0), goal, own)
        own = np.maximum(0, own + (rate - n[goal] / STEP) * STEP * l88.GROW / (1 + i * STEP / l88.CALM))
        kept.append(own)
    return np.mean(kept[-round(5 / STEP):], 0)


def awake(seed, rate):
    """this process's brain works on the cells of the map, each with the current it found"""
    G["read"] = G["map"]
    goal = np.unique(np.concatenate([ix for k in G["read"].values() for ix, _ in k]))
    l55.REST = settle(goal, seed, rate)
    return goal


def shake(rider, goal):
    """deg/s of the robot when one side of the see-saw is lit and there is nothing to see; left minus right, halved"""
    f, b, out = G["fly"], G["net"][0].twin(5), []
    turns = np.flatnonzero(np.isin(f.type, l55.TURNS))
    for s in ("left", "right"):
        c = turns[f.side[turns] == s]
        b.rest()
        x = rider.ride(b, np.zeros(150), 0., np.r_[goal, c], np.r_[l55.REST, np.full(len(c), l55.LIT + 4)], hide=True)[0]
        out.append((x[-1] - x[49]) / (100 * STEP))
    return (out[0] - out[1]) / 2


def pilot(job):
    who, rate, seed = job
    rider = l123.Rider(seed, True)
    goal = awake(seed, rate) if who == "map" else np.unique(np.concatenate([ix for k in G["read"].values() for ix, _ in k]))
    return job, l55.REST, l123.exam(rider, None, 120. if seed % 2 else -120., light=False)[0], shake(rider, goal)


def life(job):
    pull, seed, seconds, rate = job
    side, rider = 1 if seed % 2 else -1, l123.Rider(seed, True)
    awake(seed, rate)
    p = l65.rule(G["net"][0], 20 + seed, 300., "turns")
    last = side * (pull or 120.)
    old = l123.exam(rider, None, last)
    err = rider.ride(p.b, l02.path(8300 + seed, seconds), side * pull, p.goal, p.own, p)[1]
    new = l123.exam(rider, p.m, last)
    np.savez(OUT / f"{pull:.0f}_{seed}", err=err, m=p.m, goal=p.goal, rest=l55.REST, pull=side * pull, follow=[old[0], new[0]], turn=[old[1], new[1]])
    return pull, seed, last, (np.abs(err).reshape(-1, len(err) // 10) < 60).mean(1).round(2), old, new


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, G["folder"], what = time.time(), sys.argv[1], sys.argv[2]
    rate = float(sys.argv[3]) if len(sys.argv) > 3 else l88.RATE
    n, seconds = int(sys.argv[4]) if len(sys.argv) > 4 else 7, float(sys.argv[5]) if len(sys.argv) > 5 else 600.
    OUT.mkdir(parents=True, exist_ok=True)
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in steers().items()}
    print("cells of the map:", {s: sorted(set(G["fly"].type[x[0][0]].tolist())) for s, x in G["map"].items()}, [len(x[0][0]) for x in G["map"].values()], flush=True)
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        if what == "pilot":
            for (who, x, seed), mv, follow, moved in pool.imap(pilot, [(w, x, s) for w, x in (("ten", 30.), ("map", 30.), ("map", 15.), ("map", 5.)) for s in (21, 22, 23)], chunksize=1):
                print(f"{who} ({len(mv)} cells, {x:.0f} Hz at rest, {mv.min():.0f} to {mv.max():.0f} mV), cord {seed}: following {follow[1]:.2f}, with the pull of 120 {follow[0]:.2f} | the see-saw moves the robot {moved:.0f} deg/s", flush=True)
        else:
            for pull, seed, last, curve, old, new in pool.imap_unordered(life, [(float(x), 21 + s, seconds, rate) for x in what.split(",") for s in range(n)], chunksize=1):
                print(f"pull {pull:>3.0f} {seed} exam pull {last:.0f} | by tenths {curve} | before: pulled {old[0][0]:.2f} free {old[0][1]:.2f} light {old[1].round()} | after: pulled {new[0][0]:.2f} free {new[0][1]:.2f} light {new[1].round()}", flush=True)
    print(round(time.time() - t), "s")
