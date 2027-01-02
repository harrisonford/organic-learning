"""do two things light different cells of the learning centre? Each type of visual projection cell that talks to the KCg-d fires by programme, one side, 100 Hz, one second, brain alone. Which KCg-d answer (5 Hz or more), how much two
types share them (cells of both / cells of either), and what reaches the output cells that steer. Nothing learns. SPARSE=1: APL (the one cell a side that in the fly quiets all Kenyon cells) is silenced, to see what it does here.
A thing can be several types at once: aMe12+MTe32.
python -m experiments.lazo.look_things [types] [Hz]"""
import os
import sys

import numpy as np
from scipy import sparse

from .brain import DATA, Fly

f = Fly()
kinds, side = f.type.astype(str), f.side.astype(str)
m = sparse.load_npz(DATA / "r01b/counts.npz").tocsr().astype("f4")
kc = np.flatnonzero(kinds == "KCg-d")
see = np.flatnonzero(f.kind.astype(str) == "visual_projection")
u, i = np.unique(kinds[see], return_inverse=True)
w = np.bincount(i, np.asarray(m[see][:, kc].sum(1)).ravel())
types = sys.argv[1].split(",") if len(sys.argv) > 1 and sys.argv[1] else [u[k] for k in np.argsort(-w)[:12] if u[k]]
hz = float(sys.argv[2]) if len(sys.argv) > 2 else 100.
b = f.brain(1) if hasattr(f, "brain") else __import__("experiments.lazo.brain", fromlist=["Spikes"]).Spikes(f.graph(0), 1)
if os.environ.get("SPARSE"):
    for c in np.flatnonzero(kinds == "APL"):
        b.w[b.ptr[c]:b.ptr[c + 1]] = 0
on, out = {}, [t for t in ("MBON27", "MBON32", "MBON35", "MBON20", "MBON33", "DNa03", "DNa02")]
for t in types:
    c = np.flatnonzero(np.isin(kinds, t.split("+")) & (side == "left"))
    b.rest()
    b.run(200, c, np.full(len(c), hz))
    n = b.run(1000, c, np.full(len(c), hz))
    on[t] = n[kc] >= 5
    print(f"{t:<18} {len(c):>3} cells, {int(w[np.isin(u, t.split('+'))].sum()):>5} contacts on KCg-d | KCg-d that answer: {int(on[t][side[kc] == 'left'].sum())} left of {int((side[kc] == 'left').sum())}, {int(on[t][side[kc] == 'right'].sum())} right, mean {n[kc][on[t]].mean() if on[t].any() else 0:.0f} Hz | all Kenyon cells {int((n[np.char.startswith(kinds, 'KC')] >= 5).sum())} | left/right Hz "
          + " ".join(f"{q} {n[(kinds == q) & (side == 'left')].mean():.0f}/{n[(kinds == q) & (side == 'right')].mean():.0f}" for q in out)
          + f" | dopamine cells firing: PAM {int((n[np.char.startswith(kinds, 'PAM')] >= 5).sum())}, PPL1 {int((n[np.char.startswith(kinds, 'PPL1')] >= 5).sum())}", flush=True)
print("shared, cells of both / cells of either")
for a in types:
    print(f"{a:<18}", " ".join(f"{(on[a] & on[c]).sum() / max((on[a] | on[c]).sum(), 1):.2f}" for c in types))
