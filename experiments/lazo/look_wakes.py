"""A look at the map, nothing runs: who could raise the fly's state in the robot, and where does the state go? In the female fly the aIPg cells (with pC1d and pC1e above them) carry an aggressive
state that changes how sight of a fly-sized object is used, through cells read from the connectome: AOTU015 and AOTU023 (where aIPg and the LC10 cells meet), IB112 (which releases the LC10 dendrites)
and the two TuTuA cells (a switch between LC10a and LC10c) (Schretter et al. 2025, doi 10.1038/s41586-024-08255-6). This look lists, in the map the robot's brain runs on: who talks to the aIPg cells
and to pC1d and pC1e, by type and by family (the robot's eye, the pursuit roads, the steering cells, the learning centre's output, hunger, each other); and how much of what the paper's cells, the two
pursuit roads and the steering cells receive comes from the state cells.
python -m experiments.lazo.look_wakes FOLDER_OF_F03_LIVES"""
import sys

import numpy as np

from . import l68, l98, l129
from .l02 import G

G["folder"] = sys.argv[1]
l68.ready()
l98.setup("steady")
G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
f, b = G["fly"], G["net"][0]                                     # the map itself: no brain is made, so it fits in little memory
goal = np.unique(np.concatenate([ix for k in G["map"].values() for ix, _ in k]))
kinds, old = f.type.astype(str), f.cells.hemibrain_type.fillna("").to_numpy(str)
name = np.where(kinds == "", np.char.add(old, "*"), kinds)       # a cell with no type in this map goes by its older name, starred
eye, steer = np.zeros(b.n, bool), np.zeros(b.n, bool)
eye[G["lc"]], steer[goal] = True, True                           # the LC10a cells the camera drives, and the 45 steering cells
src, size = np.repeat(np.arange(b.n, dtype="i4"), np.diff(b.ptr)), np.abs(b.w)
got = np.bincount(b.dst, size, b.n)                                      # all that each cell receives
state = dict(aIPg=np.char.startswith(old, "aIPg"), pC1=np.isin(kinds, ("pC1d", "pC1e")))
FAMILY = (("the robot's eye (LC10a)", eye), ("the other LC10 cells", np.char.startswith(kinds, "LC10") & ~eye), ("the pursuit roads (AOTU019, AOTU025)", np.isin(kinds, ("AOTU019", "AOTU025"))),
          ("steering cells", steer), ("learning centre's output (MBON)", np.char.startswith(kinds, "MBON")), ("hunger (CL210)", kinds == "CL210"),
          ("aIPg", state["aIPg"]), ("pC1d and pC1e", state["pC1"]), ("pC1a, pC1b, pC1c", np.isin(kinds, ("pC1a", "pC1b", "pC1c"))))
for word, cells in state.items():
    pick = cells[b.dst]
    s, w, total = src[pick], size[pick], size[pick].sum()
    print(f"\n{word}: {int(cells.sum())} cells ({', '.join(f'{t} {n}' for t, n in zip(*np.unique(name[cells], return_counts=True)))}), {int(pick.sum())} synapses onto them from {len(np.unique(s))} cells")
    for fam, m in FAMILY:
        print(f"  from {fam}: {w[m[s]].sum() / total:.3f}")
    rows = sorted(((w[name[s] == t].sum() / total, t, len(np.unique(s[name[s] == t])), float(np.sign(b.w[pick][name[s] == t]).mean())) for t in np.unique(name[s])), reverse=True)
    print("  most, by type (share of all they receive | cells | excites +1 or holds back -1): " + "; ".join(f"{t} {v:.3f} | {n} | {sg:+.1f}" for v, t, n, sg in rows[:14]))
    says = cells[src]
    to, sz = name[b.dst[says]], size[says]                       # names only of the cells they talk to: the names of all 15 million synapses' cells do not fit in memory
    print(f"  of all they say ({int(says.sum())} synapses), by type: " + "; ".join(f"{t} {v:.3f}" for v, t in sorted(((sz[to == t].sum() / sz.sum(), t) for t in np.unique(to)), reverse=True)[:14]))
TARGETS = (("AOTU015", np.char.startswith(kinds, "AOTU015")), ("AOTU023", kinds == "AOTU023"), ("IB112", old == "IB112"), ("TuTuAa", kinds == "TuTuAa"), ("TuTuAb", kinds == "TuTuAb"),
           ("SMP054", (kinds == "SMP054") | (old == "SMP054")), ("the robot's eye (LC10a)", eye), ("AOTU019", kinds == "AOTU019"), ("AOTU025", kinds == "AOTU025"), ("steering cells", steer))
print("\nof all that each of these receives, the share that comes from the state cells (aIPg | pC1d and pC1e), and its sign:")
for word, cells in TARGETS:
    row = []
    for m in state.values():
        i = cells[b.dst] & m[src]
        row.append(f"{size[i].sum() / max(got[cells].sum(), 1e-12):.4f} ({'+' if i.any() and b.w[i].sum() > 0 else '-' if i.any() else ' '})")
    print(f"  {word} ({int(cells.sum())} cells): " + " | ".join(row))
one = np.zeros(b.n)                                              # cell -> share of what it receives that comes from aIPg
i = state["aIPg"][src]
np.add.at(one, b.dst[i], size[i] / np.maximum(got[b.dst[i]], 1e-12))
for word, cells in TARGETS[-4:]:                                 # with one cell in between
    i = cells[b.dst] & ~state["aIPg"][src]
    via = np.zeros(b.n)
    np.add.at(via, src[i], one[src[i]] * size[i] / max(got[cells].sum(), 1e-12))
    top = np.argsort(-via)[:5]
    print(f"  aIPg to {word} with one cell in between: {via.sum():.4f}; through " + "; ".join(f"{name[c]} {via[c]:.4f}" for c in top if via[c] > 0))
