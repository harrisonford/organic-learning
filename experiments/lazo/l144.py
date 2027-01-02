"""L144: how much of the flight does the plug put in by saying on which side the thing is?
Since L136 a "thing" is a fifth of the seeing Kenyon cells OF THE SIDE WHERE IT SHOWS: the programme tells the learning centre where the thing is. Here the plug only says WHAT is in sight: the thing's cells
of both sides fire together, wherever the dot is, by how much the eye sees it. Where the dot is, the brain then knows only through the fly's eye.
Newborn robot of L138, nothing learns. Looks of 8 s with the dot 40 deg to one side, three times each:
dot       a dot alone
side      the thing's cells of the side where the dot is, 100 Hz (L138; within 5 deg of the front both sides share it)
both      the thing's cells of both sides, 100 Hz each
halves    the thing's cells of both sides, 50 Hz each (the drive of `side`, spread over the two sides)
on the map as it is and with the thin side of the learning centre raised by hand (L143, look_flight.evened `inout`).
python -m experiments.lazo.l144 FOLDER_OF_F03_LIVES [maps: asis,even,zone] [cords] [repeats]; python -m experiments.lazo.l144 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l35, l55, l68, l88, l98, l123, l129
from .l136 import SHARE, SIDES, steps
from .l138 import NEAR, SECONDS, START
from .learn import MET, Plastic
from .look_flight import evened
from .look_zone import zoned
from .world import STEP, wrap

G, OUT = l02.G, Path("out/lazo/l144")
HOW, REPEATS = ("dot", "side", "both", "halves"), 3


def look(b, rider, p, thing, how, start):
    """the error, deg (+ = the dot is to the left of the front), every step"""
    eye, body, now, out, e = l35.Eye(), l123.Pulled("eje", strength=(-1., -1.)), np.zeros(len(rider.dn)), [], start
    a = np.radians(start)
    b.rest()
    for _ in range(steps(SECONDS)):
        body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
        cells, hz = eye.cells, eye(body.look())
        seen = min(1., eye.near.seen / MET)
        if how != "dot" and seen > 0:
            left = float(np.clip(.5 + e / 10., 0., 1.)) if how == "side" else 1. if how == "both" else .5
            right = 1. - left if how == "side" else left
            cells = np.r_[cells, thing["left"], thing["right"]]
            hz = np.r_[hz, np.full(len(thing["left"]), 100. * seen * left), np.full(len(thing["right"]), 100. * seen * right)]
        n = b.run(STEP * 1e3, cells, hz, p.goal, l55.REST)
        now += (n[rider.dn] / STEP - now) * STEP / .05
        body.act(np.maximum(0, rider.w @ (now * rider.sign)))
        e = float(wrap(start - body.gaze()))
        out.append(e)
    return np.array(out)


def life(job):
    which, seed, repeats = job
    f = G["fly"]
    kinds, side = f.type.astype(str), f.side.astype(str)
    if which == "zone":                                           # every type the seeing Kenyon cells reach, the right side scaled to the left's sum (look_zone.py), and what the flagged output cell says
        zoned(G["net"][0], kinds, side)
    by = evened(G["net"][0], kinds, side, "inout" if which == "even" else "out") if which in ("even", "zone") else {}      # in this process only: every job is its own fork
    rider = l123.Rider(seed, True)
    l129.awake(seed, l88.RATE)
    b = G["net"][0].twin(7700 + seed)
    p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
    rng, kc, thing = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d"), {}
    for s in SIDES:                                               # thing A of L136 to L143
        c = rng.permutation(kc[side[kc] == s])
        thing[s] = np.sort(c[:round(SHARE * len(c))])
    x = np.array([[[look(b, rider, p, thing, how, s * START) for s in (1, -1)] for how in HOW] for _ in range(repeats)])      # repeat x how x side x step
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{which}_{seed}.npz", x=x, by=str(by))
    return which, seed, x


def read(x):
    """how x side (dot from the left, from the right): share of the last 6 s within 20 deg of the front, each repeat; and where the dot ends, deg (+ = to the left of the front), mean of the repeats"""
    return (np.abs(x[..., steps(2.):]) < NEAR).mean(-1).transpose(1, 2, 0), x[..., -steps(1.):].mean((0, -1))


def line(x):
    near, end = read(x)
    return " | ".join(f"{how}: from the left {near[k, 0].mean():.2f} ({' '.join(f'{v:.2f}' for v in near[k, 0])}) right {near[k, 1].mean():.2f} ({' '.join(f'{v:.2f}' for v in near[k, 1])}) ends {end[k, 0]:+.0f} {end[k, 1]:+.0f}" for k, how in enumerate(HOW))


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    maps, seeds = (sys.argv[2] if len(sys.argv) > 2 else "asis,even").split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    if sys.argv[1] == "table":
        for m in maps:
            for s in seeds:
                if (OUT / f"{m}_{s}.npz").exists():
                    print(f"{m:<5} cord {s} | {line(np.load(OUT / f'{m}_{s}.npz')['x'])}")
        sys.exit()
    repeats = int(sys.argv[4]) if len(sys.argv) > 4 else REPEATS
    if repeats != REPEATS:
        OUT = Path(f"out/tmp/l144_{repeats}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for which, seed, x in pool.imap_unordered(life, [(m, s, repeats) for s in seeds for m in maps], chunksize=1):
            print(f"{which:<5} cord {seed} | {line(x)} | {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
