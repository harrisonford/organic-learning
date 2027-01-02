"""F32 · Bench: does the taste of sugar silence what the eye fires? No cord learns, no robot; programmed firing is a bench control.

The cord's rule keeps a contact on the unit that quiets a cell. Taste quiets the cells that hunger fires (dulce.py), so taste can teach
"hunger -> this motor". It can teach "what I see -> this motor" only if it also quiets the cells that the eye fires.

Fired for 2 s: the eye of one side (LC10a, 30 Hz), alone and with the sugar receptors (100 Hz); the same while hungry (CL210, 100 Hz).
Read on the 1,303 output cells, and through saved cords.

python -m experiments.fable.f32_banco [ROVER.npz,... CAR.npz,...]
"""
import sys

import numpy as np

from .cordon import FULL
from .dulce import LEAST, fire
from .f01 import G, ready
from .f06 import own
from .f19 import WALK
from .sentidos import WAY

EYE, SEEN, HZ = "LC10a", 30., 100.

if __name__ == "__main__":
    ready([0])
    f, dn = G["fly"], G["dn"]
    sign, brain = G["sign"][dn], own(G["net"][0], 3001)
    sub = f.cells.cell_sub_class.fillna("").to_numpy(str)
    sugar, bitter, walk = np.flatnonzero(sub == "sugar"), np.flatnonzero(sub == "bitter"), np.flatnonzero(f.type == WALK)
    go = lambda *groups: fire(brain, np.concatenate([g for g, _ in groups]), np.concatenate([np.full(len(g), r) for g, r in groups]))[dn]
    hungry, fed = go((walk, HZ)), go((walk, HZ), (sugar, HZ))
    out = dict(hungry=hungry, fed=fed)
    print("the eye of one side fires output cells over 5 Hz: how many, and how many of them fall under half with a taste | the same for what the eye adds while hungry "
          "(over what hunger alone fires), against what is left of it with the taste (over what hunger and the taste fire)")
    for side in ("left", "right"):
        eye = np.flatnonzero((f.type == EYE) & (f.side == side))
        a = go((eye, SEEN))
        c = go((eye, SEEN), (walk, HZ)) - hungry
        row = []
        for name, taste in (("sugar", sugar), ("bitter", bitter)):
            b = go((eye, SEEN), (taste, HZ))
            d = go((eye, SEEN), (walk, HZ), (taste, HZ)) - (fed if name == "sugar" else go((walk, HZ), (taste, HZ)))
            k, m = a > LEAST, c > LEAST
            row.append(f"{name}: {int(k.sum())} cells, {int((b[k] < a[k] / 2).sum())} cut, summed Hz {a[k].sum():.0f} -> {b[k].sum():.0f} | "
                       f"{int(m.sum())} cells, {int((d[m] < c[m] / 2).sum())} cut, summed Hz {c[m].sum():.0f} -> {d[m].sum():.0f}")
            out |= {f"{side}_{name}_alone": a, f"{side}_{name}_with": b, f"{side}_{name}_hungry": c, f"{side}_{name}_hungry_with": d}
        print(f"{side:5s} eye | " + " || ".join(row), flush=True)
    np.savez_compressed("out/fable/sentidos/f32.npz", dn=dn, **{k: v.astype("f4") for k, v in out.items()})
    if len(sys.argv) > 2:
        load = lambda paths: [(p, (lambda w: w.sum(0) if w.ndim == 3 else w)(np.maximum(0, np.load(p)["s"]))) for p in paths.split(",")]
        print("through saved cords, the left eye while hungry, without the taste -> with sugar: turn asked (+ = left) | forward minus back")
        for body, cords, turn, fwd in (("rover", load(sys.argv[1]), lambda u: float(u @ WAY), lambda u: float(u[0] + u[2] - u[1] - u[3])),
                                       ("car", load(sys.argv[2]), lambda u: float(u[3] - u[2]), lambda u: float(u[0] - u[1]))):
            for p, w in cords:
                ask = lambda hz: w @ (hz * sign / FULL)
                x, y = ask(out["left_sugar_hungry"]), ask(out["left_sugar_hungry_with"])
                print(f"{body:5s} {p.split('/')[-2]}/{p.split('/')[-1]:20s} | {turn(x):+.2f} -> {turn(y):+.2f} | {fwd(x):+.2f} -> {fwd(y):+.2f}", flush=True)
