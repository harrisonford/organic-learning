"""F20, a look at the saved cords of the car with hunger: what each cord asks of the drive and of the steering under hunger alone, and what
the eye adds when LC10a is lit on one side. Bench firing times saved contacts; nothing is run. Steering muscle 2 turns right going forward,
3 turns left.
python -m experiments.fable.f20_mira f20
"""
import glob
import sys

import numpy as np

from .cordon import FULL

z, v = np.load("out/fable/sentidos/dulce_CL210.npz"), np.load("out/fable/sentidos/visual.npz", allow_pickle=True)
alone, sign, types, rate = z["alone"], v["sign"], list(v["types"]), v["rate"]
assert (v["dn"] == z["dn"]).all()
lc = types.index("LC10a")
for p in sorted(glob.glob(f"out/fable/f19/{sys.argv[1]}/*_auto_?.npz")):
    c = np.load(p)
    if len(c["dn"]) != len(alone):
        continue
    w = np.maximum(0, c["s"]).sum(0)
    h = w @ (alone * sign / FULL)
    row = [f"hunger: drive fwd {h[0]:.2f} back {h[1]:.2f}, steer right {h[2]:.2f} left {h[3]:.2f}"]
    for s, side in enumerate(("left", "right")):
        e = w @ (rate[lc, s] * sign / FULL)
        row.append(f"LC10a {side}: drive fwd {e[0]:+.2f} back {e[1]:+.2f}, steer right {e[2]:+.2f} left {e[3]:+.2f}")
    print(p.split("/")[-1][:-4].ljust(16), " | ".join(row))
