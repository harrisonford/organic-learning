"""A look at saved lives, nothing runs: what moved in the steering synapses of a life that ends spinning? In L151 a rule that never stops learning leaves one cord of three spinning after 40 minutes, and
in all three the pull moves the dot less and less after every stage, pulled or not (the ideas line read it from the looks). The rule can move what any cell says to the 45 steering cells, between a tenth
and ten times what the map gives. For each saved moment of each life: what the steering cells receive (sum of size x multiplier, as a share of what they had at birth), apart for what excites and what
holds back, and by who says it: steering cells that turn the same way, steering cells that turn the other way, cells of the eye (the map's optic and visual projection classes), everyone else.
Then, for the last stage, the types whose say changed most, and on which cells. Lives of L151 (one array of multipliers per stage) or L152 (per block of episodes; give the arm).
python -m experiments.lazo.look_drift FOLDER_OF_F03_LIVES [l151 | l152 ARM]"""
import sys
from collections import Counter
from pathlib import Path

import numpy as np

from . import l68, l98, l129, l132
from .l02 import G

G["folder"], which = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "l151"          # the folder of F03's lives: the map's steering cells are read from there
files = sorted(Path("out/lazo/l151").glob("*.npz")) if which == "l151" else sorted(Path("out/lazo/l152").glob(f"{sys.argv[3]}_*.npz"))
l68.ready()
l98.setup("steady")
G["map"] = G["read"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
p = l132.rule("quick", 21)                                       # only for its list of synapses: the same in every cord
f = G["fly"]
kinds, klass = f.type.astype(str), f.kind.astype(str)
turn = p.turn[p.post]                                            # +1: the synapse is on a cell that turns left
mine = np.zeros(p.b.n)
mine[p.goal] = p.turn
eye = np.isin(klass[p.pre], ("optic", "visual_projection", "visual_centrifugal"))
who = np.where(mine[p.pre] * turn > 0, 0, np.where(mine[p.pre] * turn < 0, 1, np.where(eye, 2, 3)))
NAMES = ("steering cells, same way", "steering cells, other way", "the eye", "everyone else")
size = np.abs(p.w0).astype("f8")
print(f"{len(p.slot)} synapses on {len(p.goal)} steering cells | at birth, share of what excites / holds back, by who says it: " +
      " | ".join(f"{NAMES[k]} {size[(who == k) & (p.sign > 0)].sum() / size[p.sign > 0].sum():.2f} / {size[(who == k) & (p.sign < 0)].sum() / size[p.sign < 0].sum():.2f}" for k in range(4)))
for file in files:
    q = np.load(file)
    steer = q["steer"] if which == "l151" else np.vstack([np.ones((1, len(p.slot)), "f4"), q["steer"]])      # L152 saves after each block; birth is all ones
    assert steer.shape[1] == len(p.slot), (steer.shape, len(p.slot))
    print(f"\n{file.stem} | pull {float(q['pull']):+.0f} | rows: saved moments (0 = birth). Sum of size x multiplier over its sum at birth; cells that turn left / right")
    for k in range(4):
        for s, word in ((1, "excites"), (-1, "holds back")):
            pick = (who == k) & (p.sign == s)
            row = " | ".join(f"{(size * m)[pick & (turn > 0)].sum() / size[pick & (turn > 0)].sum():.2f}/{(size * m)[pick & (turn < 0)].sum() / size[pick & (turn < 0)].sum():.2f}" for m in steer)
            print(f"  {NAMES[k]:<26} {word:<10} {row}")
    edge = " | ".join(f"{int((m >= 9.9).sum())}/{int((m <= .101).sum())}" for m in steer)
    print(f"  synapses at the top (10 times) / at the bottom (a tenth): {edge}")
    change, by = size * (steer[-1] - steer[-2]) * p.sign, Counter()
    for i in np.flatnonzero(np.abs(steer[-1] - steer[-2]) >= .05):
        by[(kinds[p.pre[i]] or "?", NAMES[who[i]], "left" if turn[i] > 0 else "right")] += change[i]
    top = sorted(by.items(), key=lambda x: -abs(x[1]))[:10]
    print("  last stage, the ten that changed most (mV a spike; + excites more): " + " | ".join(f"{t} ({w}) on {side}-turning {v:+.1f}" for (t, w, side), v in top))
