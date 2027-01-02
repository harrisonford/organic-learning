"""After F34 of the Fable line (H9 dead in the robot): where do hunger and the eye meet inside the brain? A look with spikes and the map; nothing learns, no robot.
The same sets as cuello.py: the eye's cells (fire over 5 Hz with LC10a of either side at 100 Hz), hunger's own cells (fire with CL210 at 100 Hz and not with the eye),
and the shared cells (fire with both). Counts the contacts between hunger's own cells and the shared cells that are not output (descending) cells, says which types
the shared cells are, and how much hunger raises their firing when the eye is on at 30 Hz.
"cut" (H12): the bench check. Hunger's own cells lose their contacts on the shared cells that are not output cells; the control loses as many pairs, drawn by lot
among the other contacts they make inside the brain. Read: how much hunger still raises the firing of those shared cells with the eye at 30 Hz.
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.   compartidas.py [cut]"""
import sys
from collections import Counter

import numpy as np
from scipy import sparse

from recorte import fire

from experiments.lazo.brain import Fly, Spikes

LEAST, EYE = 5., 30.

fly = Fly()
m = fly.graph()
m.data = m.data.astype("f4")
eye, walk, out = [fly.pick("LC10a", s) for s in ("left", "right")], fly.pick("CL210"), fly.kind == "descending"
both = [(np.r_[e, walk], np.r_[np.full(len(e), EYE), np.full(len(walk), 100.)]) for e in eye]
r = fire(Spikes(m), [(e, 100.) for e in eye] + [(walk, 100.)] + [(e, EYE) for e in eye] + both)
seen = (r[:, 0] > LEAST) | (r[:, 1] > LEAST)
seen[np.r_[eye[0], eye[1]]] = True
hungry = r[:, 2] > LEAST
own, shared = hungry & ~seen, hungry & seen
own[walk] = True
mid = shared & ~out
row, col = np.repeat(np.arange(fly.n, dtype="i4"), np.diff(m.indptr)), m.indices
size = np.abs(m.data)


def say(name, mask):
    print(f"  {name}: {int(mask.sum())} pairs, {size[mask].sum():.0f} contacts ({m.data[mask].sum():+.0f} with sign), from {len(set(row[mask]))} cells onto {len(set(col[mask]))}")


print(f"the eye's cells {int(seen.sum())} ({int((seen & out).sum())} output); hunger's own {int(own.sum())} ({int((own & out).sum())} output); shared {int(shared.sum())} ({int((shared & out).sum())} output, {int(mid.sum())} not)")
print("contacts:")
say("hunger's own -> shared, not output", own[row] & mid[col])
say("shared, not output -> hunger's own", mid[row] & own[col])
say("hunger's own -> shared output cells", own[row] & (shared & out)[col])
say("hunger's own, not output -> any output cell (the neck cut)", own[row] & ~out[row] & out[col])
say("between hunger's own and all the rest, not landing on output (the seam cut)", (own[row] != own[col]) & ~out[col])
say("shared, not output -> output cells", mid[row] & out[col])
say("the walking command itself -> shared, not output", np.isin(row, walk) & mid[col])
print("shared cells that are not output, by kind:", dict(Counter(fly.kind[mid]).most_common()))
print("  types:", ", ".join(f"{k} {n}" for k, n in Counter(fly.type[mid]).most_common(25)))
print("shared output cells, types:", ", ".join(f"{k} {n}" for k, n in Counter(fly.type[shared & out]).most_common(20)))
a, b = r[:, 3:5].mean(1), r[:, 5:7].mean(1)                                               # the eye at 30 Hz alone, and with hunger (mean of the two sides)
for name, g in (("shared, not output", mid), ("shared output cells", shared & out), ("the eye's other cells, not output", seen & ~shared & ~out), ("the eye's other output cells", seen & ~shared & out)):
    print(f"{name}: {int(g.sum())} cells; with the eye at 30 Hz they add up to {a[g].sum():.0f} Hz, with hunger on {b[g].sum():.0f} Hz (x{b[g].sum() / max(a[g].sum(), 1e-9):.2f})")
late = (b > LEAST) & ~seen & ~hungry
print(f"cells that fire only with the eye at 30 Hz and hunger together (with neither alone): {int(late.sum())} ({int((late & out).sum())} output)")
if "cut" in sys.argv:
    def lift(mask, first=3001):
        g = sparse.csr_matrix((np.where(mask, 0, m.data).astype("f4"), col.copy(), m.indptr.copy()), shape=m.shape)   # copies: eliminate_zeros works in place
        g.eliminate_zeros()
        q = fire(Spikes(g), [(e, EYE) for e in eye] + both, first=first)
        return q[mid, 2:].sum() / q[mid, :2].sum(), q[out, 2:].sum() / 2, q[mid, 2:].sum() / 2
    seam = own[row] & ~own[col] & ~out[col]
    cross = seam & mid[col]
    rest, rng = np.flatnonzero(seam & ~mid[col]), np.random.default_rng(1)
    print(f"\nhunger's own cells make {int(seam.sum())} pairs inside the brain that do not land on output cells; {int(cross.sum())} of them land on the shared cells")
    print("brain | times hunger raises the shared cells that are not output | output cells with the eye and hunger, Hz in all | the shared cells, Hz in all")
    for name, mask in [("whole", np.zeros(len(row), bool)), ("cut onto the shared cells", cross)] + [(f"as many pairs by lot, {k + 1}", np.isin(np.arange(len(row)), rng.choice(rest, int(cross.sum()), replace=False))) for k in range(3)]:
        x, o, s = lift(mask)
        print(f"{name:28} x{x:.2f} | {o:6.0f} | {s:6.0f}", flush=True)
