"""L113: two dots at once. Does the robot look at one of them, or between them? Nothing learns.
Both dots move together, S degrees apart, around a centre that follows the path of L02. The robot starts looking at the centre. Body and brain as they are born.
eye: no brain; the 234 LC10a fire at random at the rates the eye gives them and the side that fires more turns the robot, as strongly as it takes to follow one dot.
fly: the brain, nothing else. walk: and the steering cells have the resting activity of walking (L55).
search: and the see-saw of L99 is lit, CB0757 and LAL124, 8 mV all along.
python -m experiments.lazo.l113 eye,fly,walk,search SEEDS [seconds] [separations] [gain of eye]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l35, l65, l68, l98, world
from .learn import Plastic
from .world import STEP, Motion, Rover, wrap

OUT, APART, EYE = Path("out/lazo/l113"), (0, 40, 80, 120), 20.
G = l02.G
ONE = '<body name="prey" mocap="true" pos="1 0 .17"><geom name="prey" type="sphere" size=".12" rgba=".03 .03 .03 1" contype="0" conaffinity="0"/></body>'


def two():
    """the same world with a second dot"""
    if "other" not in world.XML:
        assert world.XML.count(ONE) == 1
        world.XML = world.XML.replace(ONE, ONE + "\n " + ONE.replace('"prey"', '"other"'))


def ride(arm, seed, apart, seconds, gain=EYE):
    f, lc, rng = G["fly"], G["lc"], np.random.default_rng(seed)
    if arm == "search":
        q = p = l65.rule(G["net"][0].twin(seed), 10000 * seed + apart, 0., "turns")
    elif arm != "eye":
        q = Plastic(G["net"][0].twin(10000 * seed + apart), G["read"], lc, 0., 1, learn=False)
        p = l65.Rest(q) if arm == "walk" else None
    eye, body, rate, out = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left") if arm == "eye" else l35.Eye(), Rover(), np.zeros(2), []
    centre = l02.path(seed, seconds)
    for c in centre - centre[0]:
        for k, s in enumerate((1, -1)):
            a = np.radians(c + s * apart / 2)
            body.d.mocap_pos[k] = [.55 * np.cos(a), .55 * np.sin(a), .17]
        x = eye(body.look())
        if arm != "eye":
            n = q.b.run(STEP * 1e3, eye.cells, x, *((p.goal, p.own()) if p else ()))
            now = np.array([sum(s * n[ix].mean() for ix, s in G["read"][k]) for k in ("left", "right")]) / STEP
        else:
            n = rng.poisson(x * 100 * STEP)
            now = np.array([n[eye.left].mean(), n[~eye.left].mean()]) / STEP
        rate += (now - rate) * STEP / .05
        turn = (gain if arm == "eye" else l35.GAIN) * (rate[0] - rate[1])
        body.drive(0., turn)
        out.append((wrap(body.heading() - c), turn))
    return np.array(out, "f4")


def read(at, apart):
    """share of the time within a sixth of the separation (at least 10 deg) of either dot, and of the middle; longest look at one dot, s; side"""
    at, near = at[round(5 / STEP):], max(10., apart / 6)
    a, b, mid = np.abs(at - apart / 2) < near, np.abs(at + apart / 2) < near, np.abs(at) < near
    side, best, run = np.where(a, 1, np.where(b, -1, 0)), 0, 0
    now = 0
    for s in side:                                              # the look goes on until the other dot gets one
        if s and s != now:
            now, run = s, 0
        run += 1
        best = max(best, run if now else 0)
    return dict(front=round(float((np.abs(at) < 60).mean()), 2), dot=round(float((a | b).mean()), 2), middle=round(float(mid.mean()), 2), longest=round(best * STEP, 1), left=round(float(a.mean()), 2), right=round(float(b.mean()), 2),
                spread=np.percentile(at, (10, 50, 90)).round().astype(int).tolist())


def job(j):
    arm, seed, apart, seconds, gain = j
    log = ride(arm, seed, apart, seconds, gain)
    np.save(OUT / f"{arm}_{seed}_{apart}", log)
    return arm, seed, apart, dict(read(log[:, 0], apart), effort=round(float(np.abs(log[:, 1]).mean())))


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arms, seeds = time.time(), sys.argv[1].split(","), [int(s) for s in sys.argv[2].split(",")]
    seconds = float(sys.argv[3]) if len(sys.argv) > 3 else 60
    apart = [int(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 else APART
    gain = float(sys.argv[5]) if len(sys.argv) > 5 else EYE
    OUT = OUT if seconds == 60 else OUT.with_name("l113_short")
    OUT.mkdir(parents=True, exist_ok=True)
    two()
    l68.ready()
    l98.setup("steady")
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=4) as pool:
        for arm, seed, s, r in pool.imap(job, [(a, s, d, seconds, gain) for a in arms for s in seeds for d in apart], chunksize=1):
            print(f"{arm} {seed} apart {s:>3}", *(f"{k} {v}" for k, v in r.items()), flush=True)
    print(round(time.time() - t), "s")
