"""H5: which inputs that are not visual end on the same output cells that a taught axis uses? Counts on the fly's map, nothing lived. Contacts of 5 or more.
For a set of output cells A, every cell gets a number: the signed share of A's input that comes from it through up to three contacts. Summed by type.
Checked first against firing: for the 50 visual types, the count against what they light on A in the Fable line's bench (VISUAL.npz, TACTO.npz).
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.   convergen.py VISUAL.npz TACTO.npz"""
import sys

import numpy as np
from scipy import sparse

from experiments.lazo.brain import DATA, Fly

fly = Fly()
m = sparse.load_npz(DATA / "r01b/counts.npz").tocsr().astype("f4")
m.data[m.data < 5] = 0
m.eliminate_zeros()
mdn = fly.pick("MDN")
for t in ("AN_multi_63", "AN_LAL_1"):
    i = fly.pick(t)
    print(f"{t} {fly.side[i]} {fly.tx[i]} gives {m[i].sum():.0f}, onto the four MDN {m[i][:, mdn].sum():.0f}")
    for what, v in (("gives", np.asarray(m[i].sum(0)).ravel()), ("gets", np.asarray(m[:, i].sum(1)).ravel())):
        e = {}
        for j in np.flatnonzero(v):
            k = (fly.type[j] or fly.kind[j]) + ("+" if fly.sign()[j] > 0 else "-")
            e[k] = e.get(k, 0) + v[j]
        print(f"   {what}:", ", ".join(f"{k} {c:.0f}" for k, c in sorted(e.items(), key=lambda q: -q[1])[:10]))
w = sparse.diags(np.asarray(fly.sign(), "f4")) @ m @ sparse.diags(1 / np.maximum(1, np.asarray(m.sum(0)).ravel()), dtype="f4")
del m
w = w.tocsr()


def onto(a, hops=3):
    x, total = np.zeros(fly.n, "f4"), 0
    x[a] = 1
    for _ in range(hops):
        x = w @ x
        total = total + x
    return total


vis, tac = (np.load(p, allow_pickle=True) for p in sys.argv[1:3])
dn = vis["dn"]
sets = {"the 31 cells AN_LAL_1 lights": dn[tac["touch"] > 5], "the four MDN": mdn}
rank = lambda v: np.argsort(np.argsort(v))
for name, a in sets.items():
    y = onto(a)
    count = np.array([y[fly.pick(t)].sum() for t in vis["types"]])
    fired = vis["rate"][:, :, np.isin(dn, a)].sum((1, 2))
    print(f"\n{name} ({len(a)}) | count against firing over {len(count)} visual types: rank correlation {np.corrcoef(rank(count), rank(fired))[0, 1]:+.2f}"
          f" | of the ten highest by count, {np.sum(fired[np.argsort(-count)[:10]] > 5 * 2)} light them")
    for kinds, label in ((("ascending", "sensory_ascending"), "ascending"), (("sensory",), "sensory"), (("central",), "central")):
        ok, e = np.isin(fly.kind, kinds), {}
        for j in np.flatnonzero(ok & (np.abs(y) > 0)):
            k = fly.type[j] or str(fly.cells.cell_sub_class.iloc[j])
            e.setdefault(k, [0, 0])
            e[k][0] += y[j]
            e[k][1] += 1
        o = sorted(e.items(), key=lambda q: -q[1][0])
        print(f"  {label}, lights:", ", ".join(f"{k} x{c[1]} {c[0]:.3f}" for k, c in o[:12]))
        print(f"  {label}, holds back:", ", ".join(f"{k} x{c[1]} {c[0]:.3f}" for k, c in o[::-1][:6]))
