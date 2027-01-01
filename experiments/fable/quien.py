"""F13: which descending cells carry the turn that each sense asks for through a finished cord (see sentidos.py). No robot.
python -m experiments.fable.quien CORD.npz"""
import sys
import numpy as np
from experiments.fable.cordon import FULL
from experiments.fable.f01 import G, ready
from experiments.fable.f06 import own
from experiments.fable.sentidos import WAY, fire, groups
ready([0])
f, dn = G["fly"], G["dn"]
sign, brain = G["sign"][dn], own(G["net"][0], 3001)
w = np.maximum(np.load(sys.argv[1])["s"], 0)
pops = groups(f)
for name, s, hz in (("LC10a", "left", 20.), ("LPLC2", "left", 100.), ("LPLC2", "right", 100.), ("PFL3", "left", 40.), ("TRN_VP2", "left", 40.), ("LC6", "left", 100.)):
    r = fire(brain, np.flatnonzero(pops[name] & (f.side == s)), hz, dn)
    part = (WAY @ w) * r * sign / FULL                     # what each descending cell adds to the turn (+ left)
    top = np.argsort(-np.abs(part))[:7]
    left, right = f.side[dn] == "left", f.side[dn] == "right"
    print(f"{name} {s} at {hz:.0f} Hz: turn {part.sum():+.2f} | from left descending cells {part[left].sum():+.2f}, from right {part[right].sum():+.2f} | firing: left {r[left].mean():.2f} Hz, right {r[right].mean():.2f} Hz"
          f" | cells that fire over 5 Hz: left {int((r[left] > 5).sum())}, right {int((r[right] > 5).sum())}")
    print("    biggest:", ", ".join(f"{f.type[dn[i]] or '?'} {f.side[dn[i]][:1]} {r[i]:.0f} Hz {part[i]:+.2f}" for i in top))
