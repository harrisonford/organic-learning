"""A look, not a test: with the body still and the dot sweeping to each side, which descending cells fire, and how much more for one side?
python -m experiments.fable.look_dn"""
import os
import time

import numpy as np

from experiments.lazo import l02
from experiments.lazo.world import STEP, Motion, Rover

G = l02.G

if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t = time.time()
    l02.ready([0])
    f, lc = G["fly"], G["lc"]
    print("ready", round(time.time() - t, 1), "s; cells", f.n, "LC10a", len(lc))
    dn = np.flatnonzero(f.kind == "descending")
    brain, body = G["net"][0].twin(5), Rover()
    act = {}
    t = time.time()
    steps = 0
    for side in (1, -1):
        eye = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left")
        brain.rest()
        total = np.zeros(f.n)
        for rep in range(3):
            for b in np.arange(0, 120, 75 * STEP):
                body.place(b * side, .55)
                body.mj.mj_forward(body.model, body.d)
                n = brain.run(STEP * 1e3, lc, eye(body.look()) * 100.)
                steps += 1
                if b >= 15:
                    total += n
        act[side] = total / (3 * (120 - 15) / 75)
    dt = time.time() - t
    print(f"{steps} steps of {STEP * 1e3:.0f} ms in {dt:.1f} s: {steps * STEP / dt:.2f} x real time")
    L, R = act[1], act[-1]
    print(f"whole brain {L.sum() / f.n:.3f} Hz; descending cells firing over 1 Hz: {(np.maximum(L, R)[dn] > 1).sum()} of {len(dn)}")
    import pandas as pd
    d = pd.DataFrame(dict(type=f.type[dn], side=f.side[dn], tx=f.tx[dn], left=L[dn].round(1), right=R[dn].round(1)))
    d["diff"] = d.left - d.right
    d = d[np.maximum(d.left, d.right) > 2].sort_values("diff")
    print(d.to_string(index=False, max_rows=70))
    np.savez("out/fable/look_dn", dn=dn, left=L[dn], right=R[dn])
