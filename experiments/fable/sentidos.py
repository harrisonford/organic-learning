"""F13 · Does a sense the nest never used already reach the cord that sight wired? No robot, nothing learns.
The cells of one side of a population are made to fire at a set rate for three seconds, alone, and the turn that a finished cord would ask
for is read. The cords were wired by twitching with the eye's LC10a as the only sense. Programmed firing is a bench control, not conduct.
The turn is given in units of what the LC10a of one side ask for at 20 Hz through the same cord (+ = towards the side that fires).

python -m experiments.fable.sentidos CORD.npz [CORD.npz ...]
python -m experiments.fable.sentidos visual CORD.npz [CORD.npz ...]     every visual projection type with 20 or more cells a side, at 100 Hz"""
import sys
from pathlib import Path

import numpy as np

from experiments.lazo.world import STEP

from .cordon import FULL
from .f01 import G, ready
from .f06 import own

WAY = np.array([-1, 1, 1, -1])                               # + = the unit turns left
RATES = (40., 100.)


def groups(f):
    cls, sub = f.cells.cell_class.fillna("").to_numpy(str), f.cells.cell_sub_class.fillna("").to_numpy(str)
    out = {t: f.type == t for t in ("LC10a", "TRN_VP2", "LPLC2", "PFL3", "LC4", "LPLC1", "LC16", "LC6", "TRN_VP3a", "TRN_VP1m", "PFL2")}
    out |= {"olfactory": cls == "olfactory", "gustatory": cls == "gustatory", "hygrosensory": cls == "hygrosensory"}
    out |= {k: sub == k for k in ("wind_gravity", "auditory", "eye bristle", "head bristle")}
    return out


def visual(f, least=20):
    types = [t for t in np.unique(f.type[f.kind == "visual_projection"]) if t]
    return {t: f.type == t for t in types if min(((f.type == t) & (f.side == s)).sum() for s in ("left", "right")) >= least}


def verdict(row, edge=.1):
    """row: turn towards the firing side for each cord, left fires then right fires. The mean of the two sides drops what this map asks whoever fires."""
    mean = np.mean(row, 0)
    return "away" if (mean < -edge).all() else "towards" if (mean > edge).all() else "no side"


def fire(brain, cells, hz, dn, seconds=3., skip=.5):
    brain.rest()
    n, rate = np.zeros(len(dn)), np.broadcast_to(np.asarray(hz, float), len(cells)).copy()
    for t in range(round((seconds + skip) / STEP)):
        c = brain.run(STEP * 1e3, cells, rate)[dn]
        if t >= round(skip / STEP):
            n += c
    return n / seconds


if __name__ == "__main__":
    ready([0])
    f, dn = G["fly"], G["dn"]
    sign, brain = G["sign"][dn], own(G["net"][0], 3001)
    wide, paths = "visual" in sys.argv, [p for p in sys.argv[1:] if p.endswith(".npz")]
    cords = [np.maximum(np.load(p)["s"], 0) for p in paths]
    turn = lambda r: [float(WAY @ (w @ (r * sign / FULL))) for w in cords]
    side = {s: f.side == s for s in ("left", "right")}
    pops, rates, tally, kept = (visual(f), (100.,), {}, {}) if wide else (groups(f), RATES, {}, {})
    kept["unit"] = [fire(brain, np.flatnonzero(pops["LC10a"] & side[s]), 20., dn) for s in side]
    ref = {s: turn(r) for s, r in zip(side, kept["unit"])}
    unit = [(ref["left"][k] - ref["right"][k]) / 2 for k in range(len(cords))]
    print("cords:", paths, "\nLC10a of one side at 20 Hz asks, left then right:", [[round(x, 3) for x in ref[s]] for s in side], "| the unit:", [round(u, 3) for u in unit])
    print("population | cells left, right | Hz | turn towards the side that fires, each cord: left side fires; right side fires | descending cells firing, Hz: same side, other side (left fires; right fires)")
    for name, mask in pops.items():
        for hz in rates:
            row, fired = [], []
            for s, towards in (("left", 1), ("right", -1)):
                r = fire(brain, np.flatnonzero(mask & side[s]), hz, dn)
                kept.setdefault("rate", []).append(r)
                row.append([round(towards * t / u, 2) for t, u in zip(turn(r), unit)])
                same, other = side[s][dn], side["right" if s == "left" else "left"][dn]
                fired.append((round(float(r[same].mean()), 2), round(float(r[other].mean()), 2)))
            print(f"{name:13s} | {int((mask & side['left']).sum()):4d} {int((mask & side['right']).sum()):4d} | {hz:3.0f} | {row[0]} ; {row[1]} | {fired[0]} ; {fired[1]} | {verdict(row)}", flush=True)
            tally.setdefault(verdict(row), []).append(str(name))
    if wide:
        print({k: (len(v), v) for k, v in tally.items()})
        (OUT := Path("out/fable/sentidos")).mkdir(parents=True, exist_ok=True)       # what the descending cells fire, to read other cords without firing again
        np.savez_compressed(OUT / "visual", types=np.array(list(pops)), rate=np.array(kept["rate"], "f4").reshape(len(pops), 2, -1),
                            unit=np.array(kept["unit"], "f4"), sign=sign, dn=dn)
