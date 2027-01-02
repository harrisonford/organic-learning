"""After F38 of the Fable line: what tells the cells whose push helps the robot follow from those whose push gets in the way? A look with the map and spikes.
The two sets are the ones that line saved (f38_empuje.npz): "shared", the cells of the eye's path that hunger also fires, and "other", 79 cells of the eye's path
that hunger alone does not fire. For each: transmitters, signed contacts onto the output (descending) cells, firing with the eye at 30 Hz, and how much that
firing follows the side of the eye.
Second count, asked by that line: how far the cells hunger fires and sugar silences (DNg34, and the octopamine cells) fall during 0.15 s of sugar.
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.   quien_oye.py SETS.npz"""
import sys
from collections import Counter

import numpy as np

from recorte import fire

from experiments.lazo.brain import Fly, Spikes

fly = Fly()
m = fly.graph()
m.data = m.data.astype("f4")
sets, out = np.load(sys.argv[1]), fly.kind == "descending"
eye, walk = [fly.pick("LC10a", s) for s in ("left", "right")], fly.pick("CL210")
whole = Spikes(m)
r = fire(whole, [(e, 30.) for e in eye] + [(e, 100.) for e in eye])
seen = (r[:, 2] > 5) | (r[:, 3] > 5)
csc = m.tocsc()
for name in ("shared", "other"):
    g = sets[name]
    onto, a, b = m[g][:, out], r[g, 0], r[g, 1]
    lit = m[g][:, seen & out]
    from_eye = csc[np.r_[eye[0], eye[1]]][:, g]
    print(f"\n{name}: {len(g)} cells; transmitters {dict(Counter(fly.tx[g]).most_common())}; kinds {dict(Counter(fly.kind[g]).most_common())}")
    print(f"  onto output cells: {onto.nnz} pairs, {abs(onto).sum():.0f} contacts, {onto.sum():+.0f} with sign; onto the output cells the eye fires: {abs(lit).sum():.0f} contacts, {lit.sum():+.0f} with sign")
    print(f"  cells that add on output cells {int((np.asarray(onto.sum(1)).ravel() > 0).sum())}, that take away {int((np.asarray(onto.sum(1)).ravel() < 0).sum())}")
    print(f"  with the eye at 30 Hz: {((a + b) / 2).sum():.0f} Hz in all, median cell {np.median((a + b) / 2):.1f} Hz; follows the side of the eye {abs(a - b).sum() / max((a + b).sum(), 1e-9):.2f} (0 the same on both sides, 1 one side only)")
    print(f"  contacts straight from LC10a: {abs(from_eye).sum():.0f} onto {int((np.asarray(abs(from_eye).sum(0)).ravel() > 0).sum())} cells")
    print("  types:", ", ".join(f"{k} {n}" for k, n in Counter(fly.type[g]).most_common(14)))

cls, sub = (fly.cells[c].fillna("").to_numpy(str) for c in ("cell_class", "cell_sub_class"))
sugar = np.flatnonzero((cls == "gustatory") & (sub == "sugar"))
watch = {"DNg34": fly.pick("DNg34"), "octopamine cells hunger fires": None}
rows = []
for s in range(7):
    b = whole.twin(3001 + 1000 * s)
    b.run(1000, walk, 100.)
    base = b.run(600, walk, 100.) / .6
    both = np.r_[walk, sugar]
    touch = [b.run(50, both, 100.) / .05 for _ in range(3)]
    after = [b.run(150, walk, 100.) / .15 for _ in range(4)]
    rows.append(np.stack([base] + touch + after))
rows = np.array(rows).mean(0)                                                              # window x cell, Hz
oa = np.flatnonzero(np.char.startswith(fly.type, "OA-") & (rows[0] > 5))
watch["octopamine cells hunger fires"] = oa
print(f"\nsugar: {len(sugar)} cells at 100 Hz for 0.15 s over hunger (CL210 at 100 Hz). Mean Hz a cell, 7 draws: hungry | contact 0-50, 50-100, 100-150 ms | after 0-150, 150-300, 300-450, 450-600 ms")
for name, c in watch.items():
    v = rows[:, c].mean(1)
    print(f"{name} ({len(c)} cells{', ' + ', '.join(sorted(set(fly.type[c]))) if name != 'DNg34' else ''}): {v[0]:.1f} | " + " ".join(f"{x:.1f}" for x in v[1:4]) + " | " + " ".join(f"{x:.1f}" for x in v[4:])
          + f" | the whole contact {v[1:4].mean():.1f} ({v[1:4].mean() / max(v[0], 1e-9):.2f} of hungry)")
