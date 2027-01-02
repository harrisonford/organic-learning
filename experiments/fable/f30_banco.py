"""F30, bench from saved firing (no brain is run): what the eye of one side and hunger ask of a car's drive and steering through a saved cord.
Saved firing: out/fable/sentidos/visual.npz (LC10a of one side lit) and dulce_CL210.npz (hunger alone). This is how F21's numbers for the
drive were read.

python -m experiments.fable.f30_banco NAME ...        cords in out/fable/f19/NAME/*_auto_*.npz (not the _nido ones)
"""
import sys
from pathlib import Path

import numpy as np

FULL, OUT = 100., Path("out/fable/f19")      # cordon.FULL and f19.OUT, without loading the robot

if __name__ == "__main__":
    v = np.load("out/fable/sentidos/visual.npz", allow_pickle=True)
    left, right = v["rate"][list(v["types"]).index("LC10a")]
    sign, hungry = v["sign"], np.load("out/fable/sentidos/dulce_CL210.npz")["alone"]
    print("cord | drive, forward minus back: left eye, right eye, hunger | steering towards the eye's own side: left eye, right eye | lean (hunger alone, + = left) | "
          "steering contact, and the part of it in branches that remember over 200 ms")
    for name in sys.argv[1:]:
        for p in sorted(q for q in (OUT / name).glob("*_auto_*.npz") if not any(x in q.name for x in ("_nido", "_caza", "_see"))):
            s = np.maximum(0, np.load(p)["s"])
            if s.shape[-1] != len(sign):                       # a life with no brain hears other cells
                continue
            w = s.sum(0)
            l, r, h = (w @ (x * sign / FULL) for x in (left, right, hungry))
            long = s[4:, 2:].sum() / max(s[:, 2:].sum(), 1e-9) if len(s) > 4 else 0.
            print(f"{name:12s} {p.stem:18s} | {l[0] - l[1]:+.2f} {r[0] - r[1]:+.2f} {h[0] - h[1]:+.2f} | {l[3] - l[2]:+.2f} {r[2] - r[3]:+.2f} | {h[3] - h[2]:+.2f} | {w[2:].sum():.2f}, {long:.2f}")
