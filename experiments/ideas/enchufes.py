"""H21: does the map tell the states that open a sense from the states that push the body? Map only, no spikes.
The entrance of a sense: the 142 cells inside the brain (not optic, not visual projection, not output) that receive the most direct contacts from it, as in the Fable line's F40.
Ten senses of the eye. For every type of inside cell: contacts it makes onto entrances and onto output (descending) cells.
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB."""
import numpy as np

from experiments.lazo.brain import Fly

SENSES = ("LC10a", "LC10d", "LPLC2", "LPLC1", "LC4", "LC6", "LC16", "LC15", "LC22", "LC12")
SIZE, LEAST = 142, 200
fly = Fly()
m = fly.graph().tocsr()
A = abs(m).astype("f4")
types, kind = fly.type.astype(str), fly.kind.astype(str)
out = (kind == "descending").astype("f4")
inner = ~np.isin(kind, ("optic", "visual_projection", "descending"))
E = np.zeros((len(SENSES), fly.n), "f4")
for i, s in enumerate(SENSES):
    heard = np.asarray(A[fly.pick(s)].sum(0)).ravel() * inner
    top = np.argsort(-heard)[:SIZE]
    E[i, top[heard[top] > 0]] = 1
union, alone = E.max(0), E * (E.sum(0) == 1)                                # in any entrance; in the entrance of one sense only
print(f"{len(SENSES)} senses, entrances of {SIZE} cells: {int(union.sum())} cells in all, {int((E.sum(0) == 1).sum())} in one entrance only")
name, inv = np.unique(types, return_inverse=True)
agg = lambda v: np.bincount(inv, v, len(name))
cells = agg(np.ones(fly.n))
toE, toO, toS, toA = agg(A @ union), agg(A @ out), np.stack([agg(A @ e) for e in E], 1), np.stack([agg(A @ e) for e in alone], 1)
exc = agg(m.maximum(0) @ union) / np.maximum(toE, 1)                       # share of its contacts onto entrances that excite
ok = (agg(inner.astype(float)) == cells) & (agg(union) < .5 * cells) & ~np.isin(name, ("", "nan"))
big = ok & (toE + toO >= LEAST)
share = toE / np.maximum(toE + toO, 1)
mid = (share[big] > .25) & (share[big] < .75)
print(f"types of inside cell that are not themselves an entrance: {int(ok.sum())}; with {LEAST} contacts or more onto entrances plus outputs: {int(big.sum())}")
print(f"1. share of those contacts that go to entrances: under 0.25 in {int((share[big] <= .25).sum())}, between in {int(mid.sum())} ({mid.mean():.2f}), over 0.75 in {int((share[big] >= .75).sum())}; "
      f"deciles {' '.join(f'{x:.2f}' for x in np.percentile(share[big], range(10, 100, 10)))}")
per = toS[:, 0] / np.maximum(cells, 1)                                      # contacts a cell onto the entrance of LC10a
rank = lambda n: (int((per[ok] > per[name == n][0]).sum()) + 1, 100 * (per[ok] > per[name == n][0]).mean())
for n in [x for x in name if x.startswith("pC1")] + ["CL210"]:
    i = np.flatnonzero(name == n)[0]
    print(f"2. {n}: {cells[i]:.0f} cells, onto the entrance of LC10a {toS[i, 0]:.0f} contacts ({per[i]:.0f} a cell), number {rank(n)[0]} of {int(ok.sum())} types (top {rank(n)[1]:.1f}%); onto all entrances {toE[i]:.0f}, onto outputs {toO[i]:.0f}, share {share[i]:.2f}")
plug = ok & (toE >= 100)
one = toA[plug].max(1) / np.maximum(toA[plug].sum(1), 1)
print(f"3. types with 100 contacts or more onto entrances: {int(plug.sum())}; of what they put on cells of one entrance only, 70% or more goes to a single sense in {int((one >= .7).sum())} ({(one >= .7).mean():.2f}); "
      f"median {np.median(one):.2f}; those contacts are {np.median(toA[plug].sum(1) / toE[plug]):.2f} of their entrance contacts (median)")
print("   by sense, how many types have it as their main one: " + ", ".join(f"{s} {int((toA[plug].argmax(1) == i).sum())}" for i, s in enumerate(SENSES)))
order = np.flatnonzero(ok & (cells > 0))
order = order[np.argsort(-(toE[order] / cells[order]))][:18]
print("the types that put the most contacts a cell onto entrances: " + "; ".join(f"{name[i]} ({cells[i]:.0f} cells) {toE[i] / cells[i]:.0f} a cell, share {share[i]:.2f}, mainly {SENSES[toA[i].argmax()]}, excites {exc[i]:.2f}" for i in order))
