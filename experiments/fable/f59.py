"""F59 · The fly's own eye, from the lamina. Bench, no robot.

Every eye of this line is made by hand: a correlator whose output is put on the 234 LC10a cells (world.Motion). The map has the whole
optic lobe, and the shared base already says where each of its cells looks (lazo/retina.py). Here a dark disc on a bright wall is drawn
on the first cells after the photoreceptors (the lamina cells L1, L2 and L3, which fire to darkening): a cell fires at 100 Hz if its
line of sight falls inside the disc and is silent otherwise. Everything else is the fly's wiring in the model's own terms. Nothing is
learned and nothing moves. The disc is still: the model's cells keep no time, so a still disc and a moving one are the same to it.

What is read, with the disc at several places and of two sizes (the prey at .8 m and at .3 m):
  how many of the 1,303 descending cells fire, and what the seven cords of F22 (grown with the hand-made eye, never with this one)
  ask of their units: to turn (+ = left) and to advance (+ = forward); what the LC10a cells do, by side and by size.
Control: as many lamina cells as the large disc holds, scattered over the whole field.

python -m experiments.fable.f59            prints, and writes out/fable/f59/banco.json
"""
import json
import os
from pathlib import Path

import numpy as np

from .cordon import FULL
from .f01 import G, ready
from .sentidos import WAY

OUT = Path("out/fable/f59")
AT = (-90, -60, -30, -10, 0, 10, 30, 60, 90)      # deg, + = left
SIZE = (8.5, 22.)                                  # deg of radius: the prey at .8 m and at .3 m
SEEDS = range(91, 98)
FWD, BACK = [0, 2], [1, 3]


def wrap(a):
    return (np.asarray(a) + 180) % 360 - 180


def lamina():
    f, az, el = G["fly"], G["az"], G["el"]
    c = np.flatnonzero(np.isin(f.type, ("L1", "L2", "L3")) & np.isfinite(az) & np.isfinite(el))
    return c, np.where(f.side[c] == "left", az[c], -az[c]), el[c]


def bench(ms=1000.):
    f, dn, lc, brain = G["fly"], G["dn"], G["lc"], G["net"][0]
    cells, where, up = lamina()
    sign = G["sign"][dn]
    cords = [np.maximum(0, np.load(f"out/fable/f19/f22/azucar_libre_{s}.npz")["s"]).sum(0) for s in SEEDS]
    left = f.side[lc] == "left"
    look = np.where(left, G["az"][lc], -G["az"][lc])
    print(f"lamina cells with a line of sight: {len(cells)} ({', '.join(f'{t} {int((f.type[cells] == t).sum())}' for t in ('L1', 'L2', 'L3'))}); left eye {int((f.side[cells] == 'left').sum())}", flush=True)
    rows, rng = [], np.random.default_rng(0)

    def show(name, on, at=None, size=None):
        brain.rest()
        n = brain.run(ms, on, 100.) / (ms / 1e3)
        d = n[dn]
        ask = [w @ (d * sign / FULL) for w in cords]
        turn, go = [float(WAY @ a) for a in ask], [float(a[FWD].sum() - a[BACK].sum()) for a in ask]
        r = dict(name=name, at=at, size=size, cells=len(on), fired=int((n > 0).sum()), dn=int((d >= 2).sum()), dn_hz=round(float(d.sum()), 1), turn=[round(x, 3) for x in turn], go=[round(x, 3) for x in go],
                 lc_left=round(float(n[lc][left].mean()), 2), lc_right=round(float(n[lc][~left].mean()), 2))
        if at is not None:
            near = np.abs(wrap(look - at)) <= size + 8
            r |= dict(lc_in=round(float(n[lc][near].mean()), 2) if near.any() else None, lc_out=round(float(n[lc][~near].mean()), 2))
        rows.append(r)
        print(f"{name:26s} lamina cells on {r['cells']:4d} | cells firing in the brain {r['fired']:6d} | descending cells at 2 Hz or more {r['dn']:3d}, {r['dn_hz']:7.1f} spikes/s in all | "
              f"cords ask to turn {' '.join(f'{x:+.2f}' for x in turn)} | to advance {' '.join(f'{x:+.2f}' for x in go)} | LC10a Hz left {r['lc_left']:.1f} right {r['lc_right']:.1f}"
              + (f", looking at the disc {r['lc_in']} and away {r['lc_out']}" if at is not None else ""), flush=True)

    for size in SIZE:
        for at in AT:
            show(f"disc {size:g} deg at {at:+4d}", cells[np.hypot(wrap(where - at), up) <= size], at, size)
    many = int((np.hypot(wrap(where - 30), up) <= SIZE[1]).sum())
    for k in range(3):
        show(f"scattered, draw {k}", rng.choice(cells, many, replace=False))
    show("nothing", cells[:0])
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "banco.json").write_text(json.dumps(rows))


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    ready([0])
    bench()
