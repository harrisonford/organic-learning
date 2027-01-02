import os, numpy as np, collections
os.environ.setdefault("MUJOCO_GL", "egl")
from experiments.fable.f01 import G, ready
from experiments.fable.f59 import lamina, wrap
ready([0])
f, brain = G["fly"], G["net"][0]
cells, where, up = lamina()
on = cells[np.hypot(wrap(where - 0), up) <= 22.]
kind = f.cells.super_class.fillna("?").to_numpy(str)
for label, drive, hz in (("L1+L2+L3 at 100 Hz", on, 100.), ("L2 alone at 100 Hz", on[f.type[on] == "L2"], 100.), ("L1+L2+L3 at 200 Hz", on, 200.)):
    brain.rest()
    n = brain.run(1000., drive, hz)
    fired = np.flatnonzero(n > 0)
    rest = fired[~np.isin(fired, drive)]
    t = collections.Counter(f.type[rest])
    print(label, "| driven", len(drive), "| others firing", len(rest), "| by class", dict(collections.Counter(kind[rest])))
    print("   types (cells firing, mean Hz):", ", ".join(f"{k} {v} ({n[rest][f.type[rest] == k].mean():.0f})" for k, v in t.most_common(14)))
