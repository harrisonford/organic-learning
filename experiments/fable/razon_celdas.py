"""F28, looked at afterwards: where a cord's lean sits, cell by cell. No brain is run: saved bench firing (out/fable/sentidos/visual.npz,
LC10a of one side lit; out/fable/sentidos/dulce_CL210.npz, hunger alone) times saved cords.

python -m experiments.fable.razon_celdas ROVER.npz,... CAR.npz,...
"""
import sys

import numpy as np

from experiments.lazo.brain import Fly

from .cordon import FULL
from .sentidos import WAY

if __name__ == "__main__":
    f = Fly()
    dn = np.flatnonzero(f.kind == "descending")
    side, typ = f.side[dn], f.type[dn]
    v = np.load("out/fable/sentidos/visual.npz", allow_pickle=True)
    left, right = v["rate"][list(v["types"]).index("LC10a")]
    sign, hungry = v["sign"], np.load("out/fable/sentidos/dulce_CL210.npz")["alone"]
    seen, fed = (left > 1) | (right > 1), hungry > 1
    print(f"output cells over 1 Hz: the eye of one side fires {int(seen.sum())}, hunger {int(fed.sum())}, both {int((seen & fed).sum())}")
    cord = lambda p: (lambda w: w.sum(0) if w.ndim == 3 else w)(np.maximum(0, np.load(p)["s"]))
    rows = [("rover", p, lambda w: WAY @ w) for p in sys.argv[1].split(",")] + [("car", p, lambda w: w[3] - w[2]) for p in sys.argv[2].split(",")]
    print("body | lean = from cells the eye also fires + from cells only hunger fires | what the eye asks (left minus right, halved) | turning contact on the eye's cells, "
          "on hunger-only cells | how well the turning contact follows the eye's left-right pattern (correlation) | largest parts of the lean")
    for body, p, turn in rows:
        c = turn(cord(p)) * sign / FULL                         # what one Hz of each output cell asks to turn; + = left
        a, b = float(c[seen] @ hungry[seen]), float(c[~seen] @ hungry[~seen])
        top = np.argsort(-np.abs(c * hungry))[:5]
        print(f"{body:5s} | {a + b:+.2f} = {a:+.2f} + {b:+.2f} | {float(c @ (left - right) / 2):+.2f} | {np.abs(c[seen]).sum():.3f}, {np.abs(c[fed & ~seen]).sum():.3f} | "
              f"{np.corrcoef(c[seen], (left - right)[seen])[0, 1]:+.2f} | " + ", ".join(f"{typ[k] or '?'}-{side[k][0]} {c[k] * hungry[k]:+.2f}" for k in top))
