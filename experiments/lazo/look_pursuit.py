"""A look at the map and at saved lives, nothing runs: the fly's two roads from the eye to the steering cells. In the fly, pursuit of an object runs on two parallel loops (Collie et al. 2026, Neuron,
doi 10.1016/j.neuron.2026.01.001; cells AOTU019 and AOTU025 onto DNa02): one steers the object coarsely toward the midline and is constant, the other steers it precisely to the midline and its gain
changes with arousal, the pursuer's speed and the object's motion. The robot's steering rule may change anything that any cell says to the 45 steering cells. This look asks the map three things:
1. who stands between the robot's eye cells and its steering cells, one cell in between: for each such type, how much of the eye it hears, from where in the eye (deg from the front), and how much it says;
2. the two cells of the paper: are they there, which part of the eye each hears, what each says to the steering cells of its side and of the other;
3. in the saved lives of L153, whose synapses onto the steering cells the rule moved, stage by stage.
python -m experiments.lazo.look_pursuit FOLDER_OF_F03_LIVES"""
import sys
from pathlib import Path

import numpy as np

from . import l35, l68, l98, l129, l132
from .l02 import G

G["folder"] = sys.argv[1]
l68.ready()
l98.setup("steady")
G["map"] = G["read"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
p = l132.rule("quick", 21)                                       # only for its list of synapses: the same in every cord
f, b = G["fly"], p.b
kinds, side = f.type.astype(str), f.side.astype(str)
eye = l35.Eye().cells                                            # the cells the robot's camera drives
az = np.full(b.n, np.nan)
az[eye] = np.abs(G["az"][eye])                                   # deg from the front
BINS = ((0, 15), (15, 45), (45, 90), (90, 181))
hears, lc10 = np.zeros((b.n, len(BINS))), np.zeros((b.n, len(BINS)))      # cell x part of the eye: size of what the eye cells there say to it; the same from LC10a alone
for c in eye:
    i = slice(b.ptr[c], b.ptr[c + 1])
    k = next(j for j, (lo, hi) in enumerate(BINS) if lo <= az[c] < hi)
    np.add.at(hears[:, k], b.dst[i], np.abs(p.b.w[i]))
    if kinds[c] == "LC10a":
        np.add.at(lc10[:, k], b.dst[i], np.abs(p.b.w[i]))
size, turn, on = np.abs(p.w0).astype("f8"), p.turn[p.post], p.goal[p.post]      # p.post counts along the steering cells: `on` is the cell each synapse is on
mine = np.zeros(b.n)
mine[p.goal] = p.turn
here = np.array([(np.abs(G["az"][eye]) >= lo) & (np.abs(G["az"][eye]) < hi) for lo, hi in BINS]).sum(1)
print(f"{len(eye)} eye cells: {', '.join(f'{n} at {lo} to {hi} deg' for n, (lo, hi) in zip(here, BINS))} | {len(p.goal)} steering cells: " +
      ", ".join(f"{t} {n}" for t, n in zip(*np.unique(kinds[p.goal], return_counts=True))))
direct = np.isin(p.pre, eye)
print(f"eye cells straight onto steering cells: {int(direct.sum())} synapses, {size[direct].sum() / size.sum():.3f} of all they receive")

rows = []
for t in np.unique(kinds[p.pre]):
    cells = np.flatnonzero(kinds == t)
    h = hears[cells].sum(0)
    if h.sum() <= 0 or t in ("", "nan"):
        continue
    pick = np.isin(p.pre, cells)
    same = (side[p.pre[pick]] == side[on[pick]])
    rows.append((h.sum() * size[pick].sum(), t, len(cells), h, size[pick].sum(), float(np.sign(p.sign[pick]).mean()), size[pick][same].sum() / max(size[pick].sum(), 1e-12)))
rows.sort(key=lambda r: -r[0])
total = size.sum()
print("\n1. one cell between the eye and the steering cells, by type (first: what it hears of the eye times what it says)")
print("type | cells | hears of the eye, share by part (0-15, 15-45, 45-90, 90+ deg) | says to the steering cells, share of all they receive | excites (+1) or holds back (-1) | share of it on its own side")
for _, t, n, h, say, sign, same in rows[:14]:
    print(f"{t:<10} | {n:>3} | {h.sum():8.1f}: {' '.join(f'{v:.2f}' for v in h / h.sum())} | {say / total:.4f} | {sign:+.1f} | {same:.2f}")

print("\n2. the two cells of the paper")
for t in ("AOTU019", "AOTU025"):
    cells = np.flatnonzero(kinds == t)
    for c in cells:
        pick = p.pre == c
        way = {w: size[pick & (turn * (1 if side[c] == "left" else -1) * k > 0)].sum() for w, k in (("turn to its side", 1), ("turn away", -1))}
        h, l = hears[c], lc10[c]
        top = sorted(((size[pick & (on == g)].sum(), kinds[g], side[g]) for g in np.unique(on[pick])), reverse=True)[:5]
        print(f"{t} {side[c]:<5} | hears of the eye {h.sum():7.1f}: {' '.join(f'{v:.2f}' for v in h / max(h.sum(), 1e-12))} | of LC10a alone {l.sum():7.1f}: {' '.join(f'{v:.2f}' for v in l / max(l.sum(), 1e-12))} | "
              f"on steering cells: {int(pick.sum())} synapses, {size[pick].sum() / total:.4f} of all they receive, sign {float(np.sign(p.sign[pick]).mean()) if pick.any() else 0:+.1f} | "
              f"share on cells of its own side of the brain {size[pick & (side[on] == side[c])].sum() / max(size[pick].sum(), 1e-12):.2f} | on cells that {' / '.join(f'{w} {v / max(size[pick].sum(), 1e-12):.2f}' for w, v in way.items())} | "
              f"most on: {', '.join(f'{k} {s} {v:.1f}' for v, k, s in top)}")
    if not len(cells):
        print(f"{t}: not in this map under that name")

print("\n3. the saved lives of L153 (`change`): synapses onto the steering cells 0.05 or more from 1 after each stage, by who says it, and the mean multiplier of that group")
groups = {"AOTU019": np.isin(p.pre, np.flatnonzero(kinds == "AOTU019")), "AOTU025": np.isin(p.pre, np.flatnonzero(kinds == "AOTU025")), "steering cells": mine[p.pre] != 0}
groups["everyone else"] = ~np.any(list(groups.values()), 0)
print("group sizes: " + ", ".join(f"{k} {int(v.sum())}" for k, v in groups.items()))
for file in sorted(Path("out/lazo/l153").glob("change_*.npz")):
    q = np.load(file)
    last = q["steer"][:, -1]                                     # stage x synapse, at the end of each stage
    print(f"{file.stem} | " + " | ".join(f"{k}: {' '.join(f'{int((np.abs(m[v] - 1) >= .05).sum())} ({m[v].mean():.3f})' for m in last)}" for k, v in groups.items()))
