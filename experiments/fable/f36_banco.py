"""F36 · Bench: the smell of food, through cords that never smelled. No robot, nothing learns; programmed firing is a bench control.

In F31 the robot cannot tell a prey from a dark post. A fly does not find food by sight: it smells it. Two glomeruli carry the attraction to
vinegar, DM1 and VA2 (Semmelhack and Wang 2009, doi 10.1038/nature07983). A walking fly turns towards the antenna that smells more, though most
receptor cells project to both sides; the side is carried by about 40% more release on the cell's own side (Gaudry et al. 2013,
doi 10.1038/nature11747), which a map of contact counts may not hold. After an attractive smell a flying fly is more attracted to small things
it sees (van Breugel and Dickinson 2014, doi 10.1016/j.cub.2013.12.023).

Fired for 3 s at 100 Hz: the receptor cells of DM1 and VA2 of one antenna, of both, and every receptor cell of one antenna. Read: the output
cells fired; the turn asked through each cord in units of what the LC10a of one side ask at 20 Hz (+ = towards the antenna that smells); what
the eye of one side asks (LC10a, 30 Hz) with and without the smell on both antennae; the push forward with hunger, with and without the smell.

python -m experiments.fable.f36_banco CORD.npz,...
"""
import sys

import numpy as np

from .cordon import FULL
from .dulce import fire
from .f01 import G, ready
from .f06 import own
from .f19 import WALK
from .sentidos import WAY, verdict

FOOD = ["ORN_DM1", "ORN_VA2"]

if __name__ == "__main__":
    ready([0])
    f, dn = G["fly"], G["dn"]
    sign, brain = G["sign"][dn], own(G["net"][0], 3001)
    s2 = ("left", "right")
    food = {s: np.flatnonzero(np.isin(f.type, FOOD) & (f.side == s)) for s in s2}
    nose = {s: np.flatnonzero(np.char.startswith(f.type, "ORN_") & (f.side == s)) for s in s2}
    eye = {s: np.flatnonzero((f.type == "LC10a") & (f.side == s)) for s in s2}
    walk, both = np.flatnonzero(f.type == WALK), np.r_[food["left"], food["right"]]
    print(f"cells an antenna: DM1 with VA2 {len(food['left'])}/{len(food['right'])}, every receptor cell {len(nose['left'])}/{len(nose['right'])}")
    go = lambda *g: fire(brain, np.concatenate([c for c, _ in g]), np.concatenate([np.full(len(c), r) for c, r in g]), 3.)[dn]
    r = {("unit", s): go((eye[s], 20.)) for s in s2}
    for s in s2:
        r["food", s], r["nose", s] = go((food[s], 100.)), go((nose[s], 100.))
        r["eye", s], r["eye+food", s] = go((eye[s], 30.)), go((eye[s], 30.), (both, 100.))
    r["food", "both"], r["hungry", ""], r["hungry+food", ""] = go((both, 100.)), go((walk, 100.)), go((walk, 100.), (both, 100.))
    typ, side = f.type[dn], f.side[dn]
    for k in (("food", "left"), ("food", "right"), ("food", "both"), ("nose", "left"), ("nose", "right")):
        v, top = r[k], np.argsort(-r[k])[:6]
        print(f"{k[0]} {k[1]:5s}: output cells over 5 Hz {int((v > 5).sum())}, summed {v.sum():.0f} Hz; most fired " + ", ".join(f"{typ[i] or '?'}-{side[i][:1]} {v[i]:.0f}" for i in top), flush=True)
    np.savez_compressed("out/fable/sentidos/f36.npz", dn=dn, **{f"{a}_{b}".strip("_"): v.astype("f4") for (a, b), v in r.items()})
    ws = [(lambda w: w.sum(0) if w.ndim == 3 else w)(np.maximum(0, np.load(p)["s"])) for p in sys.argv[1].split(",")]
    turn = lambda w, hz: float(WAY @ (w @ (hz * sign / FULL)))
    fwd = lambda w, hz: float(np.array([1, -1, 1, -1]) @ (w @ (hz * sign / FULL)))
    units = [(turn(w, r["unit", "left"]) - turn(w, r["unit", "right"])) / 2 for w in ws]
    print("turn towards the antenna that smells, each cord (left / right), in units of LC10a at 20 Hz")
    for k in ("food", "nose"):
        row = [(turn(w, r[k, "left"]) / u, -turn(w, r[k, "right"]) / u) for w, u in zip(ws, units)]
        print(f"{k:4s} | " + " ".join(f"{a:+.2f}/{b:+.2f}" for a, b in row) + f" | {verdict(np.array(row).T)} | under 0.1 in size on both sides in {sum(abs(a) < .1 and abs(b) < .1 for a, b in row)} of {len(row)}, "
              f"towards with 0.1 or more on both in {sum(a >= .1 and b >= .1 for a, b in row)}")
    gain = [((turn(w, r["eye+food", "left"]) - turn(w, r["eye+food", "right"])) / (turn(w, r["eye", "left"]) - turn(w, r["eye", "right"]))) for w in ws]
    print("times the eye asks for more turn with the smell on both antennae, each cord: " + " ".join(f"{g:.2f}" for g in gain))
    print("push forward minus back: smell alone | hunger alone -> hunger with the smell: " + " ".join(f"{fwd(w, r['food', 'both']):+.2f}|{fwd(w, r['hungry', '']):+.2f}->{fwd(w, r['hungry+food', '']):+.2f}" for w in ws))
