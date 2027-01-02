"""H5: which cells carry an escape eye cell of one side to the turning cell DNa02 of the OTHER side? Counts on the fly's map, nothing lived. Contacts of 5 or more.
For each visual type and side: every cell one contact below it that touches DNa02, by type and side, with the product share of its input that comes from the visual type x
its share of DNa02's input. Then two contacts below. Then how much the routes of the escape types are the same cells (1 the same mix of types, 0 nothing shared).
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB."""
import numpy as np
from scipy import sparse

from experiments.lazo.brain import DATA, Fly

fly = Fly()
m = sparse.load_npz(DATA / "r01b/counts.npz").tocsr().astype("f4")
m.data[m.data < 5] = 0
m.eliminate_zeros()
n, s = fly.n, np.asarray(fly.sign(), "f4")
w = (m @ sparse.diags(1 / np.maximum(1, np.asarray(m.sum(0)).ravel()), dtype="f4")).tocsr()
wt, col = w.T.tocsr(), w.tocsc()
out = {k: fly.pick("DNa02", k)[0] for k in ("left", "right")}
ESCAPE, REF = ("LPLC2", "LC4", "LPLC1", "LC6", "LC16", "LC22", "LC15", "LC12"), ("LC10a", "LC9")
other = {"left": "right", "right": "left"}
name = lambda i: fly.type[i] or f"({fly.kind[i]})"


def table(via, side, top=6):
    """sum by type and by which side the cell's body is on, seen from the eye"""
    d, c = {}, {}
    for i in np.flatnonzero(via):
        k = (name(i), "same" if fly.side[i] == side else "other", "+" if s[i] > 0 else "-")
        d[k], c[k] = d.get(k, 0) + via[i], c.get(k, 0) + 1
    return sorted(d.items(), key=lambda z: -abs(z[1]))[:top], c, d


routes = {}
for t in ESCAPE + REF:
    print(f"\n{t}")
    for side in ("left", "right"):
        x = np.zeros(n, "f4")
        x[fly.pick(t, side)] = 1
        one = wt @ x
        two = wt @ (one * s)
        for far in (other[side], side):
            to = np.asarray(col[:, out[far]].todense()).ravel() * s
            a, b = one * to, two * to
            best, c, _ = table(a, side)
            best2, c2, d2 = table(b, side)
            routes[t, side, "other" if far != side else "same"] = d2, _
            print(f"  {side} eye -> DNa02 of the {'OTHER' if far != side else 'same '} side | direct {x @ np.abs(to):.3f} | one cell between {1e4 * a.sum():+.1f}: "
                  + ", ".join(f"{k[0]}{k[2]} {k[1]} x{c[k]} {1e4 * v:+.1f}" for k, v in best) + f" | two between {1e4 * b.sum():+.1f}: " + ", ".join(f"{k[0]}{k[2]} {k[1]} x{c2[k]} {1e4 * v:+.1f}" for k, v in best2))

print("\nare the routes to the other side the same cells? cosine between types, one cell between (upper), two between (lower)")
print("         " + " ".join(f"{t:>6}" for t in ESCAPE + REF))
for i, a in enumerate(ESCAPE + REF):
    row = []
    for j, b in enumerate(ESCAPE + REF):
        v = []
        for side in ("left", "right"):
            p, q = (routes[u, side, "other"][1 if j > i else 0] for u in (a, b))
            keys = set(p) | set(q)
            p, q = np.array([p.get(k, 0) for k in keys]), np.array([q.get(k, 0) for k in keys])
            v.append(p @ q / max(1e-12, np.linalg.norm(p) * np.linalg.norm(q)))
        row.append(f"{np.mean(v):6.2f}")
    print(f"{a:8}", " ".join(row))

print("\nthe crossing cell PVLP141: contacts it gets and gives (5 or more)")
total, mt = np.asarray(m.sum(0)).ravel(), m.T.tocsr()
for side in ("left", "right"):
    i = fly.pick("PVLP141", side)[0]
    got, gave = {}, {}
    for j, c in zip(mt[i].indices, mt[i].data):
        k = (name(j), "same" if fly.side[j] == side else "other", "+" if s[j] > 0 else "-")
        got[k] = got.get(k, 0) + c
    for j, c in zip(m[i].indices, m[i].data):
        k = (name(j), "same" if fly.side[j] == side else "other")
        gave[k] = gave.get(k, 0) + c
    f = lambda d: ", ".join(f"{' '.join(k)} {v:.0f}" for k, v in sorted(d.items(), key=lambda z: -z[1])[:14])
    print(f" {side} ({fly.tx[i]}), gets {total[i]:.0f}: {f(got)}\n   gives {m[i].sum():.0f}: {f(gave)}")
    far = out[other[side]]
    print(f"   it is {m[i, far]:.0f} of the {total[far]:.0f} contacts DNa02 of the other side gets")
vis = [t for t in np.unique(fly.type[fly.kind == "visual_projection"]) if t and min(len(fly.pick(t, "left")), len(fly.pick(t, "right"))) >= 20]
rows = []
for t in vis:
    v = []
    for side in ("left", "right"):
        x = np.zeros(n, "f4")
        x[fly.pick(t, side)] = 1
        one, i = wt @ x, fly.pick("PVLP141", side)[0]
        v.append((float(np.asarray(m[fly.pick(t, side)][:, i].sum())), 1e4 * one[i], 1e4 * float((wt[i] @ (one * s))[0])))
    rows.append((t, *np.mean(v, 0)))
print("\nvisual types onto PVLP141 of their own side, mean of both: contacts | share of its input x 1e4, direct | through one cell, signed")
for r in sorted(rows, key=lambda r: -(r[2] + r[3])):
    print(f"  {r[0]:9} {r[1]:6.0f} | {r[2]:7.1f} | {r[3]:+7.1f}")
