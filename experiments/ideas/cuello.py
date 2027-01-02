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


def both(cells, hz=100.):
    return [(np.r_[e, cells], np.r_[np.full(len(e), EYE), np.full(len(cells), hz)]) for e in eye]


def times(brain, cells, first=3001, hz=100.):
    """turn the eye asks for, alone and with the state: one value a cord"""
    t = asks(fire(brain, [(e, EYE) for e in eye] + both(cells, hz), first=first)[dn], pull)
    return t[1] / t[0]


SEEDS = [3001 + 1000 * s for s in range(int(sys.argv[3]) if len(sys.argv) > 3 else 1)]
whole = Spikes(m)
r0 = fire(whole, [(e, 100.) for e in eye] + [(c, 100.) for c in states.values()])
seen = (r0[:, 0] > LEAST) | (r0[:, 1] > LEAST)
seen[np.r_[eye[0], eye[1]]] = True
print(f"the eye alone (LC10a, 100 Hz, either side) fires {int(seen.sum())} cells, {int((seen & out).sum())} of them output cells. {len(SEEDS)} draws; times the eye asks for more with the state, cord 1 and cord 2")
if "match" in sys.argv:                                                                     # the seam-cut brain with hunger turned down until the output cells fire as in the whole brain
    cells = states["hunger (CL210)"]
    own = (r0[:, 2] > LEAST) & ~seen
    own[cells] = True
    g = sparse.csr_matrix((np.where((own[row] != own[col]) & ~out[col], 0, m.data).astype("f4"), col.copy(), m.indptr.copy()), shape=m.shape)
    g.eliminate_zeros()
    cut, base = Spikes(g), np.array([times(whole, cells, s) for s in SEEDS])
    ref = np.array([fire(whole, [(cells, 100.)], first=s)[out, 0].sum() for s in SEEDS])
    print(f"whole brain, hunger at 100 Hz: the output cells add up to {ref.mean():.0f} Hz (lowest {ref.min():.0f}, highest {ref.max():.0f}); the eye asks x{base.mean(0).round(2)}")
    for hz in (100., 90., 80., 70., 60.):
        v = np.array([times(cut, cells, s, hz) for s in SEEDS])
        tot = np.array([fire(cut, [(cells, hz)], first=s)[out, 0].sum() for s in SEEDS])
        print(f"no seam, hunger at {hz:.0f} Hz: output cells {tot.mean():.0f} Hz ({tot.mean() / ref.mean():.2f} of the whole) | the eye asks x{v.mean(0).round(2)}, each draw " + " ".join(f"{a:.2f},{b:.2f}" for a, b in v)
              + f" | draws above the whole brain's {(v > base).sum(0)} of {len(SEEDS)}", flush=True)
    sys.exit()
for k, (name, cells) in enumerate(states.items()):
    own = (r0[:, 2 + k] > LEAST) & ~seen
    own[cells] = True
    print(f"\n{name}: {len(cells)} cells fired; its own cells {int(own.sum())} ({int((own & out).sum())} output cells); fired by both {int(((r0[:, 2 + k] > LEAST) & seen).sum())}")
    cross = (own[row] != own[col]) & ~out[col]
    neck = own[row] & ~out[row] & out[col]
    got = {"whole": np.array([times(whole, cells, s) for s in SEEDS])}
    for arm, cut in (("seam", cross), ("neck", neck)):
        g = sparse.csr_matrix((np.where(cut, 0, m.data).astype("f4"), col.copy(), m.indptr.copy()), shape=m.shape)   # copies: eliminate_zeros works in place
        g.eliminate_zeros()
        b = Spikes(g)
        got[arm] = np.array([times(b, cells, s) for s in SEEDS])
        print(f"  {arm}: {int(cut.sum())} contact pairs cut ({np.abs(m.data[cut]).sum():.0f} contacts; the state's cells make {np.abs(m.data[own[row]]).sum():.0f})")
    for arm, v in got.items():
        kept = (v.mean(0) - 1) / (got["whole"].mean(0) - 1)
        print(f"  {arm:5}: each draw " + " ".join(f"{a:.2f},{b:.2f}" for a, b in v) + f" | mean x{v.mean(0).round(2)}, lowest x{v.min(0).round(2)}, highest x{v.max(0).round(2)} | kept of what the state adds {kept.round(2)}", flush=True)
    print(f"  draws where seam > whole: {(got['seam'] > got['whole']).sum(0)} of {len(SEEDS)}; where neck < whole: {(got['neck'] < got['whole']).sum(0)} of {len(SEEDS)}")
