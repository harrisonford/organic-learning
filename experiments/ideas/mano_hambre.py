"""Does hunger's lean come from CL210 being 3 cells on the left and 4 on the right? A look with spikes, no cord, no robot (for the Fable line's F42).
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB."""
import numpy as np
from recorte import fire
from experiments.lazo.brain import Fly, Spikes
fly = Fly()
m = fly.graph(); m.data = m.data.astype("f4")
out = fly.kind == "descending"
left, right = out & (fly.side == "left"), out & (fly.side == "right")
L, R = fly.pick("CL210", "left"), fly.pick("CL210", "right")
arms = [("all 7 (3 left, 4 right)", np.r_[L, R])] + [(f"3 and 3, without right cell {k + 1}", np.r_[L, np.delete(R, k)]) for k in range(len(R))] + [("the 3 left alone", L), ("the 4 right alone", R)] + [(f"right cell {k + 1} alone", R[k:k + 1]) for k in range(len(R))] + [(f"left cell {k + 1} alone", L[k:k + 1]) for k in range(len(L))]
whole = Spikes(m)
r = np.mean([fire(whole, [(c, 100.) for _, c in arms], first=3001 + 1000 * s) for s in range(5)], 0)
M = abs(m).tocsr()
print("arm | output cells Hz in all: left, right | lean (+ left) | DNa02 left, right Hz")
for i, (name, c) in enumerate(arms):
    a, b = r[left, i].sum(), r[right, i].sum()
    print(f"{name:34} {a:6.0f} {b:6.0f} | {(a - b) / max(a + b, 1e-9):+.3f} | {r[fly.pick('DNa02', 'left'), i].mean():5.1f} {r[fly.pick('DNa02', 'right'), i].mean():5.1f}")
for name, c in (("left", L), ("right", R)):
    print(f"CL210 {name}: contacts each cell makes {[int(M[k].sum()) for k in c]}; onto left output cells {[int(M[k][:, left].sum()) for k in c]}, onto right {[int(M[k][:, right].sum()) for k in c]}")
