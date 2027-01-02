"""F45 · Open loop: the robot held still and the ball going round it, so that what it asks does not depend on how well it follows.
Nothing learns, nothing moves. The turn is read through the seven cords of F22; they all read the same brain firing, so the replicates
are the brain's draws (two), not the cords.

In F41 I read a gain from runs in which the robot moved; it depended on the bearings each run visited and on how much the ball slipped on
a motion eye. Here the ball passes every bearing at a fixed speed, both ways, in every arm.

arms: sated | hungry | hungry, no neck (F34) | hungry, right cells only (F42) | entrance bias (F40) | inside bias (F40) | other cells bias (F38)
python -m experiments.fable.f45_banco ARM SPEED DRAW ...      one run each; traces in out/fable/sentidos/f45/
python -m experiments.fable.f45_banco tabla
"""
import os
import sys
from pathlib import Path

import numpy as np

from experiments.lazo.world import STEP, Motion, wrap

from . import f34, f38
from .f01 import G, ready
from .f06 import own
from .f09 import Late
from .f17 import body
from .f19 import OUT, WALK
from .f26 import FAR, SKIP, TURNS
from .f42 import Some
from .sentidos import WAY

DIR = Path("out/fable/sentidos/f45")
ARMS = ("sated", "hungry", "no_neck", "right_only", "entrance", "inside", "other")
BINS = ((-40, -20), (-20, -5), (-5, 5), (5, 20), (20, 40))


def brain_of(arm, draw):
    f, b = G["fly"], own(G["net"][0], 3000 + draw)
    walk = np.flatnonzero(f.type == WALK)
    if arm == "no_neck":
        return f34.cut(b, 2), 100.
    if arm == "right_only":
        return Some(b, walk[f.side[walk] == "left"]), 100.
    if arm in ("entrance", "inside", "other"):
        z = np.load("out/fable/sentidos/f38_empuje.npz" if arm == "other" else "out/fable/sentidos/f40_empuje.npz")
        cells = z[dict(entrance="entrada", inside="adentro", other="other")[arm]]
        return f38.Push(b, biased=cells, mv=np.full(len(cells), float(z["mv"]))), 0.
    return b, 100. if arm == "hungry" else 0.


def run(arm, speed, draw):
    f, lc, dn = G["fly"], G["lc"], G["dn"]
    b, (brain, hz) = body("libre"), brain_of(arm, draw)
    cords = []
    for k in range(91, 98):
        s = np.load(OUT / "f22" / f"azucar_libre_{k}.npz")["s"]
        c = Late(len(dn), b.units, G["sign"][dn], 1, .5, tuple(range(1, len(s) + 1)))
        c.s[:] = s
        cords.append(c)
    walk = np.flatnonzero(f.type == WALK)
    eye, rover, rng = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), b.model.body("rover").id, np.random.default_rng(8000 + draw)
    cells, a, way = np.r_[lc, walk], rng.uniform(-180, 180), rng.choice([-1, 1])
    bear, going, ask = [], [], []
    for i in range(round(60 / STEP)):
        pos = b.d.xpos[rover][:2].copy()
        d = way * (-1) ** (i * STEP // TURNS)
        a += d * speed * STEP
        at = pos + FAR * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        b.d.mocap_pos[0] = [at[0], at[1], .17]
        n = brain.run(STEP * 1e3, cells, np.r_[eye(b.look()) * 100., np.full(len(walk), hz)])[dn]
        ask.append([float(c.step(n, False, False, None, True) @ WAY) for c in cords])
        b.act(np.zeros(b.units))                                   # the robot stays where it is
        bear.append(float(wrap(a - b.gaze())))
        going.append(d)
    k = round(SKIP / STEP)
    DIR.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(DIR / f"{arm}_{speed:g}_{draw}", bear=np.array(bear[k:], "f4"), going=np.array(going[k:], "i1"), ask=np.array(ask[k:], "f4"))
    print(arm, speed, draw, "done", flush=True)


def read(arm, speed):
    """per cord, both draws pooled: ask with the ball in each bin (mean of the two ways), and the same for each way at the centre"""
    z = [np.load(p) for p in sorted(DIR.glob(f"{arm}_{speed:g}_*.npz"))]
    if not z:
        return None
    bear, going, ask = (np.concatenate([x[k] for x in z]) for k in ("bear", "going", "ask"))
    m = lambda lo, hi, way: ask[(bear >= lo) & (bear < hi) & (going == way)].mean(0)
    by = np.array([(m(lo, hi, 1) + m(lo, hi, -1)) / 2 for lo, hi in BINS])               # bins x cords
    return dict(by=by, centre=by[2], gain=(by[3] - by[1]) / 25 * 1e3, way=m(-5, 5, 1) - m(-5, 5, -1), draws=len(z))


def table():
    for speed in (60., 30.):
        ref = read("sated", speed)
        print(f"\nball at {speed:.0f} deg/s round a still robot; median of the seven cords (range); turn asked, + left")
        print("arm | ball at -40..-20 | -20..-5 | -5..+5 | +5..+20 | +20..+40 | asked with the ball dead ahead | slope between the two inner bands, x0.001 per deg | times the sated slope | dead ahead, ball going left minus going right | draws")
        for arm in ARMS:
            r = read(arm, speed)
            if r is None:
                continue
            ratio = r["gain"] / ref["gain"] if ref else np.full(7, np.nan)
            print(f"{arm:10s} | " + " | ".join(f"{np.median(x):+.2f}" for x in r["by"]) + f" | {np.median(r['centre']):+.2f} ({r['centre'].min():+.2f} to {r['centre'].max():+.2f}) | "
                  f"{np.median(r['gain']):5.1f} ({r['gain'].min():.1f} to {r['gain'].max():.1f}) | {np.median(ratio):.2f} ({ratio.min():.2f} to {ratio.max():.2f}) | {np.median(r['way']):+.2f} | {r['draws']}")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    if sys.argv[1] == "tabla":
        table()
        sys.exit()
    ready([0])
    for spec in sys.argv[1:]:
        arm, speed, draw = spec.split()
        run(arm, float(speed), int(draw))
