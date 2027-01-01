"""F11 · The free body: the cord of F03 in the rover that can also travel. Nobody sets how much it advances.

Until here every body turned on the spot. Here the rover is free on the floor (`libre`): each wheel has its two motor units, and the twitch
of one unit both turns the robot and moves it. So the dot is a thing in the world and not a direction:
  nest    it stays still, DIST from where the robot was when it appeared, and appears somewhere else every few seconds. Only twitches move the robot
  exam    the five paths of F01, around the point where the robot starts. If the robot walks away, the dot does not come along
  comes   the dot starts FAR ahead of the robot and comes to NEAR at SPEED, then waits
  goes    the dot starts NEAR ahead and goes to FAR, then waits
  stays   the dot waits NEAR ahead, as long as the other two last
Read from the robot: where the dot is from its gaze, how far it is, and how much the robot went forward or back.

Arms:  sueno  the cord of F03, limit and all: `minutes` of nest, then the exams with nothing learning and nothing twitching
       mano   the interface written by hand, which turns on the spot, for reference

python -m experiments.fable.f11 NAME "ARM BODY SEEDS [minutes=10 eta=.5 room=2]" ...     results in out/fable/f11/NAME
"""
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from experiments.lazo import l02
from experiments.lazo.world import STEP, Motion, wrap

from .cordon import ROOM
from .f01 import EXAM, G, body, hand, ready
from .f03 import Shared, still
from .f06 import own          # f06 also adds the body `flojo`
from .f10 import order

OUT = Path("out/fable/f11")
DIST, FAR, NEAR, SPEED, WAIT = .55, 1.2, .3, .3, 5.          # m, m, m, m/s, s. DIST is where the dot has been since F01


def circle(path, dist=DIST):
    a = np.radians(path)
    return dist * np.c_[np.cos(a), np.sin(a)]


def line(start, end):
    """the dot on the line ahead of the robot: from `start` to `end` m at SPEED, then it waits"""
    x = np.r_[np.linspace(start, end, round(abs(end - start) / SPEED / STEP)), np.full(round(WAIT / STEP), end)]
    return np.c_[x, np.zeros(len(x))]


def live(brain, b, cord, dots, learn, twitch, arm="sueno", drive=True, anchor=False):
    """one stretch of life with the dot at `dots` on the floor, m, step by step. anchor: each new place of the dot is counted from where the
    robot is at that moment (the nest). Returns, per step: error (deg, where the dot is minus the gaze), commands, gaze, distance to the dot
    and where the robot is."""
    f, lc, dn = G["fly"], G["lc"], G["dn"]
    eye, rate, rover, base = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), np.zeros(2), b.model.body("rover").id, np.zeros(2)
    err, cmd, gaze, dist, pos = [], [], [], [], []
    for i, p in enumerate(dots):
        if anchor and (i == 0 or (p != dots[i - 1]).any()):
            base = b.d.xpos[rover][:2].copy()
        dot = base + p
        b.d.mocap_pos[0] = [dot[0], dot[1], .17]
        n = brain.run(STEP * 1e3, lc, eye(b.look()) * 100.)
        c = b.hand(hand(n, rate)) if arm == "mano" else b.act(cord.step(n[dn], learn, twitch, None, drive))
        here = b.d.xpos[rover][:2].copy()
        gaze.append(b.gaze())
        err.append(wrap(np.degrees(np.arctan2(dot[1] - here[1], dot[0] - here[0])) - gaze[-1]))
        dist.append(np.hypot(*(dot - here)))
        pos.append(here)
        cmd.append(c)
    return np.array(err, "f4"), np.array(cmd, "f4"), np.array(gaze), np.array(dist), np.array(pos)


def moved(gaze, pos):
    """m the robot went along its own gaze, step by step (+ forward)"""
    d, a = np.diff(pos, axis=0), np.radians(gaze[1:])
    return d[:, 0] * np.cos(a) + d[:, 1] * np.sin(a)


def read(err, cmd, gaze, dist, pos, b, skip=50):
    e, fwd, turn = np.abs(err[skip:]), moved(gaze, pos), np.abs(np.diff(gaze[skip:]))
    return dict(ahead=float((e < 30).mean()), front=float((e < 60).mean()), err=float(np.median(e)), effort=float(np.abs(cmd / b.top).mean()),
                turned=float(turn.sum() / (len(gaze) - skip) / STEP), forward=float(fwd.sum()), walked=float(np.abs(fwd).sum()),
                away=float(np.hypot(*(pos[-1] - pos[0]))), dist=float(np.median(dist[skip:])), dist_end=float(dist[-50:].mean()))


def fresh(brain, cord):
    brain.rest()
    if cord is not None:
        cord.now[:], cord.usual[:], cord.mark[:], cord.left[:] = 0, 0, 0, 0


def exam(brain, name, cord, arm, paths=EXAM):
    out = []
    for seed, speed in paths:
        fresh(brain, cord)
        b = body(name)
        out.append(dict(path=seed, speed=speed) | read(*live(brain, b, cord, circle(l02.path(seed, 20, speed)), False, False, arm=arm), b))
    return out


def probes(brain, name, cord, arm):
    out = {}
    for kind, dots in (("comes", line(FAR, NEAR)), ("goes", line(NEAR, FAR)), ("stays", line(NEAR, NEAR)[:len(line(FAR, NEAR))])):
        fresh(brain, cord)
        b = body(name)
        r = live(brain, b, cord, dots, False, False, arm=arm)
        out[kind] = read(*r, b, skip=0) | dict(forward_by_second=[round(float(x), 3) for x in np.add.reduceat(moved(r[2], r[4]), np.arange(0, len(dots) - 1, 50))])
    return out


def brief(rows):
    mean = lambda key, part: round(float(np.mean([r[key] for r in rows[part]])), 3)
    return {k: mean(k, slice(0, 3)) for k in ("front", "ahead", "err", "effort", "turned", "forward", "walked", "away", "dist", "dist_end")} | dict(
        slow=mean("front", slice(3, 4)), fast=mean("front", slice(4, 5)))


def life(job):
    j = dict(minutes=10., eta=.5, room=ROOM) | job
    dn, seed, arm = G["dn"], j["seed"], j["arm"]
    brain, bd = own(G["net"][0], 3000 + seed), body(j["body"])
    cord = None if arm == "mano" else Shared(len(dn), bd.units, G["sign"][dn], 3000 + seed, j["eta"], j["room"])
    (OUT / j["name"]).mkdir(parents=True, exist_ok=True)
    name = f"{arm}_{j['body']}_{seed}"
    if arm == "sueno":
        err, cmd, gaze, dist, pos = live(brain, bd, cord, circle(still(5000 + seed, j["minutes"] * 60)), True, True, drive=False, anchor=True)
        fwd = moved(gaze, pos)
        j["nest"] = dict(walked=round(float(np.abs(fwd).sum()), 2), forward=round(float(fwd.sum()), 2), away=round(float(np.hypot(*(pos[-1] - pos[0]))), 2),
                         dist=[round(float(x), 2) for x in np.percentile(dist, [5, 50, 95])])
        w = cord.w
        j["contact"], j["wired"] = [round(float(x), 2) for x in w.sum(1)], int((w.max(0) > .01).sum())
        j["one_sided"], j["both_ways"] = order(w) if bd.units == 4 else (None, None)
        j["back"] = round(float((w[1] + w[3]).sum() / max(w.sum(), 1e-12)), 3) if bd.units == 4 else None       # share on the units that pull a wheel back
        np.savez_compressed(OUT / j["name"] / name, s=cord.s, dn=dn)
    j["rows"] = exam(brain, j["body"], cord, arm)
    j["exam"], j["probe"] = brief(j["rows"]), probes(brain, j["body"], cord, arm)
    (OUT / j["name"] / f"{name}.json").write_text(json.dumps(j))
    return j


def parse(name, spec):
    arm, bod, seeds, *rest = spec.split()
    extra = {k: float(v) for k, v in (x.split("=") for x in rest)}
    return [dict(name=name, arm=arm, body=bod, seed=int(s)) | extra for s in seeds.split(",")]


def show(j):
    e = j["exam"]
    print(f"{j['arm']:6s} {j['body']:7s} seed {j['seed']:3d}" + (f" | nest: walked {j['nest']['walked']} m, ended {j['nest']['away']} m away, dot at {j['nest']['dist']} m | contact "
          f"{j['contact']}, one-sided {j['one_sided']}, on the units that pull back {j['back']}" if "nest" in j else "") +
          f"\n      exam: front {e['front']:.2f}, ahead {e['ahead']:.2f}, error {e['err']:.0f} deg, effort {e['effort']:.2f}, turned {e['turned']:.0f} deg/s | went forward {e['forward']:+.2f} m of "
          f"{e['walked']:.2f} walked, ended {e['away']:.2f} m from the start, dot at {e['dist']:.2f} m (end {e['dist_end']:.2f}) | unseen speeds {e['slow']:.2f}, {e['fast']:.2f}"
          + "".join(f"\n      the dot {k}: went forward {v['forward']:+.2f} m, dot ends at {v['dist_end']:.2f} m, error {v['err']:.0f} deg, second by second {v['forward_by_second']}"
                    for k, v in j["probe"].items()), flush=True)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name = time.time(), sys.argv[1]
    jobs = [j for spec in sys.argv[2:] for j in parse(name, spec)]
    ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(life, jobs, chunksize=1):
            show(r)
    print(round(time.time() - t), "s")
