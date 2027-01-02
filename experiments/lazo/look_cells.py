"""A count on saved lives, nothing runs: is what the steering rule writes a lesson of the cell or of the synapse? In L156 (`back` of l153: the cord's pull, the opposite, the first again) the rule moved a
few hundred of the 21,136 synapses onto the 45 steering cells, and returning to the first pull saved nothing. Synapse by synapse little of the change falls in the same place (the ideas line's count).
Here the change of every stage is summed by steering cell: what the cell receives more (+) or less (-), in the map's units (the synapse as born times the change of its multiplier, so a weaker
inhibition counts as more). Across the 45 cells: does the opposite pull undo the first stage's change cell by cell, and does returning redo it? And inside a cell, do its synapses move together?
The count was proposed by the ideas line (its page H33).
python -m experiments.lazo.look_cells FOLDER_OF_F03_LIVES [arm]"""
import sys

import numpy as np

from . import l68, l98, l129
from .l02 import G
from .look_flight import evened

G["folder"], arm = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "back"
l68.ready()
l98.setup("steady")
G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
f, b = G["fly"], G["net"][0]                                     # the map itself: no brain is made
kinds, side = f.type.astype(str), f.side.astype(str)
evened(b, kinds, side, "inout")                                   # as in the lives
goal = np.unique(np.concatenate([ix for k in G["map"].values() for ix, _ in k]))
mine = np.zeros(b.n, bool)
mine[goal] = True
slot = np.flatnonzero(mine[b.dst])                                # as the rule lists them (learn.Plastic)
post, w0 = np.searchsorted(goal, b.dst[slot]), b.w[slot].astype(float)
left = side[goal] == "left"
r = lambda x, y: float(np.corrcoef(x, y)[0, 1]) if x.std() > 0 and y.std() > 0 else float("nan")
print(f"{len(slot)} synapses onto {len(goal)} steering cells ({int(left.sum())} left); types: {', '.join(f'{t} {n}' for t, n in zip(*np.unique(kinds[goal], return_counts=True)))}")
for seed in (21, 22, 23):
    q = np.load(f"out/lazo/l153/{arm}_{seed}.npz")
    m = q["steer"][:, -1].astype(float)                           # the multipliers at the end of each stage
    assert m.shape[1] == len(slot), m.shape
    d = np.diff(np.concatenate([np.ones((1, len(slot))), m]), axis=0)          # the change of each stage, by synapse
    cell = np.array([np.bincount(post, w0 * x, len(goal)) for x in d])         # by cell: what it receives more or less
    gross = np.array([np.bincount(post, np.abs(w0 * x), len(goal)) for x in d])
    print(f"\ncord {seed} | pull {float(q['pull']):+.0f} | {arm}")
    for k in range(len(d)):
        moved, on = np.abs(d[k]) >= .05, gross[k] > 0
        top = np.argsort(-np.abs(cell[k]))[:5]
        print(f"  stage {k + 1}: synapses changed .05 or more {int(moved.sum())}, on {len(np.unique(post[moved]))} cells | net over all the change, by cell (mean of |sum| / sum of ||, weighted by the cell's "
              f"change): {np.abs(cell[k]).sum() / gross[k].sum():.2f} | left cells {cell[k][left].mean():+.3f}, right cells {cell[k][~left].mean():+.3f} (mean by cell) | of the variance across cells, "
              f"the side explains {r(cell[k], left.astype(float)) ** 2:.2f} | largest: {', '.join(f'{kinds[goal[c]]} {side[goal[c]][0]} {cell[k][c]:+.2f}' for c in top)}")
    for a, c in ((1, 0), (2, 0), (2, 1)):
        if a < len(d):
            both = (np.abs(d[a]) >= .05) | (np.abs(d[c]) >= .05)
            print(f"  stage {a + 1} against stage {c + 1}: by cell r = {r(cell[a], cell[c]):+.2f} | by synapse (those changed in either, {int(both.sum())}) r = {r(d[a][both], d[c][both]):+.2f} | "
                  f"by synapse, all r = {r(d[a], d[c]):+.2f} | what stage {a + 1} leaves of stage {c + 1}'s change by cell (slope) {float(np.polyfit(cell[c], cell[a], 1)[0]):+.2f}")
