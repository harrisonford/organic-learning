"""H9: does a state of the fly meet what the eye asks inside the brain, or only at the output cells (the neck)? Bench with spikes, nothing learns, no robot.
The measure is the Fable line's (F25): how many times more turn the eye (LC10a of one side, 30 Hz) asks for when a state is on (CL210, the walking command used as hunger,
or pC1d with pC1e, both at 100 Hz). The turn is read through two cords that line finished with LC10a as the only sense.
The state's cells: those that fire over 5 Hz with the state alone and not with the eye alone (whole brain), and the cells fired by programme.
"seam": every contact between the state's cells and all the others is cut, in both directions, unless it lands on an output (descending) cell.
"neck": the state's cells keep everything inside and lose their contacts on output cells.
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.   cuello.py CORD.npz CORD.npz"""
import sys

import numpy as np
from scipy import sparse

from recorte import WAY, asks, fire

from experiments.lazo.brain import Fly, Spikes

LEAST, EYE = 5., 30.

fly = Fly()
m, dn, sign = fly.graph(), np.load(sys.argv[1])["dn"], fly.sign()
dn = np.flatnonzero(np.isin(fly.ids, dn)) if dn.max() > fly.n else dn
m.data = m.data.astype("f4")
pull = [WAY @ np.maximum(np.load(p)["s"], 0) * sign[dn] / 100 for p in sys.argv[1:3]]
eye = [fly.pick("LC10a", s) for s in ("left", "right")]
states = {"hunger (CL210)": fly.pick("CL210"), "pC1d with pC1e": fly.pick(["pC1d", "pC1e"])}
out = fly.kind == "descending"
row, col = np.repeat(np.arange(fly.n, dtype="i4"), np.diff(m.indptr)), m.indices


def both(cells):
    return [(np.r_[e, cells], np.r_[np.full(len(e), EYE), np.full(len(cells), 100.)]) for e in eye]


def times(brain, cells):
    """turn the eye asks for, alone and with the state: one value a cord"""
    t = asks(fire(brain, [(e, EYE) for e in eye] + both(cells))[dn], pull)
    return t[0], t[1]


whole = Spikes(m)
r0 = fire(whole, [(e, 100.) for e in eye] + [(c, 100.) for c in states.values()])
seen = (r0[:, 0] > LEAST) | (r0[:, 1] > LEAST)
seen[np.r_[eye[0], eye[1]]] = True
print(f"the eye alone (LC10a, 100 Hz, either side) fires {int(seen.sum())} cells, {int((seen & out).sum())} of them output cells")
for k, (name, cells) in enumerate(states.items()):
    own = (r0[:, 2 + k] > LEAST) & ~seen
    own[cells] = True
    alone, with_ = times(whole, cells)
    base = with_ / alone
    print(f"\n{name}: {len(cells)} cells fired; its own cells {int(own.sum())} ({int((own & out).sum())} output cells); fired by both {int(((r0[:, 2 + k] > LEAST) & seen).sum())}")
    print(f"  whole brain: the eye asks {alone.round(2)} alone and {with_.round(2)} with the state: x{base.round(2)}")
    cross = (own[row] != own[col]) & ~out[col]
    neck = own[row] & ~out[row] & out[col]
    for arm, cut in (("seam", cross), ("neck", neck)):
        g = sparse.csr_matrix((np.where(cut, 0, m.data).astype("f4"), col, m.indptr), shape=m.shape)
        g.eliminate_zeros()
        a, w = times(Spikes(g), cells)
        kept = (w / a - 1) / (base - 1)
        print(f"  {arm}: {int(cut.sum())} contact pairs cut ({np.abs(m.data[cut]).sum():.0f} contacts; the state's cells make {np.abs(m.data[own[row]]).sum():.0f}): "
              f"the eye asks {a.round(2)} alone and {w.round(2)} with the state: x{(w / a).round(2)}; kept of what the state adds {kept.round(2)}", flush=True)
