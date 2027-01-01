"""F19, a look at the saved cords: when hunger alone fires the brain (the walking command CL210 at 100 Hz on the bench, no taste, no eye),
what does each cord ask of the wheels, and which group of output cells asks it? Nothing is run: bench firing times saved contacts.
Units of the free rover: left forward, left back, right forward, right back.
python -m experiments.fable.f19_empuje f19b
"""
import sys
from pathlib import Path

import numpy as np

from .cordon import FULL

if __name__ == "__main__":
    z, v = np.load("out/fable/sentidos/dulce_CL210.npz"), np.load("out/fable/sentidos/visual.npz", allow_pickle=True)
    W, T, alone, sign = z["W"], z["T"], z["alone"], v["sign"]
    assert (v["dn"] == z["dn"]).all()
    groups = dict(W=W, T_exc=T[sign[T] > 0], T_inh=T[sign[T] < 0])
    groups["rest"] = np.setdiff1d(np.arange(len(alone)), np.r_[W, T])
    print("hunger alone on the bench fires, in Hz summed: " + ", ".join(f"{k} {alone[c].sum():.0f}" for k, c in groups.items()))
    for p in sorted(Path("out/fable/f19", sys.argv[1]).glob("*_libre_?.npz")):
        c = np.load(p)
        if len(c["dn"]) != len(alone):
            continue
        w, out = np.maximum(0, c["s"]), []
        w = w.sum(0) if w.ndim == 3 else w                     # the cord of F09: the sum over the branches
        for k, g in groups.items():
            u = w[:, g] @ (alone[g] * sign[g] / FULL)
            out.append(f"{k}: forward {u[0] + u[2]:+.2f}, back {u[1] + u[3]:+.2f}")
        u = w @ (alone * sign / FULL)
        print(f"{p.stem:16s} | all cells: units {np.round(u, 2).tolist()}, forward minus back {u[0] + u[2] - u[1] - u[3]:+.2f} | " + " | ".join(out))
    # the cord of F09: the same push, branch by branch (short memory of the twitch to long)
    for p in sorted(Path("out/fable/f19", sys.argv[1]).glob("*_libre_?.npz")):
        c = np.load(p)
        if c["s"].ndim == 3 and len(c["dn"]) == len(alone):
            s = np.maximum(0, c["s"])
            row = []
            for k in range(len(s)):
                u = s[k] @ (alone * sign / FULL)
                row.append(f"{u[0] + u[2] - u[1] - u[3]:+.2f}")
            print(f"{p.stem:16s} | forward minus back under hunger, by branch (short to long): " + " ".join(row))
