"""A look for the review of the plasticity line's PR 44: is the lopsided flight in the wiring of the learning centre? Map only, no spikes.
Counts the contacts that the Kenyon cells of a "thing" (KCg-d) of each side make onto the output cell that pushes away (MBON27) and the ones that pull toward
(MBON32, MBON35), and what those output cells make further down, by side.
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB."""
import numpy as np

from experiments.lazo.brain import Fly

fly = Fly()
m = fly.graph()
A, sg = abs(m).tocsr(), fly.sign()
kc = {s: fly.pick("KCg-d", s) for s in ("left", "right")}
out = fly.kind == "descending"
dn = {s: np.flatnonzero(out & (fly.side == s)) for s in ("left", "right")}
print(f"KCg-d: {len(kc['left'])} left, {len(kc['right'])} right; contacts they make in all: {A[kc['left']].sum():.0f}, {A[kc['right']].sum():.0f}; receive: {A[:, kc['left']].sum():.0f}, {A[:, kc['right']].sum():.0f}")
print("cell (side it is on, transmitter sign) | contacts from KCg-d left, right | all it receives | all it makes | onto output cells left, right | onto the MBON of the table, by name")
table = [c for t in ("MBON27", "MBON32", "MBON35", "MBON11") for c in fly.pick(t)]
for c in table:
    row = A[c]
    to = ", ".join(f"{fly.type[k]} {fly.side[k][0]} {row[0, k]:.0f}" for k in table if row[0, k] > 0)
    print(f"{fly.type[c]:7} {fly.side[c]:5} {sg[c]:+.0f} | {A[kc['left']][:, c].sum():6.0f} {A[kc['right']][:, c].sum():6.0f} | {A[:, c].sum():6.0f} | {row.sum():6.0f} | {row[:, dn['left']].sum():5.0f} {row[:, dn['right']].sum():5.0f} | {to}")
for t in ("MBON27", "MBON32", "MBON35"):
    for c in fly.pick(t):
        nxt = np.asarray(A[c].todense()).ravel()
        two = {s: float(nxt @ np.asarray(A[:, dn[s]].sum(1)).ravel()) for s in dn}
        top = np.argsort(-nxt)[:6]
        print(f"{t} {fly.side[c]}: through one cell, contacts x contacts onto output cells left {two['left']:.0f}, right {two['right']:.0f}; it talks most to " + ", ".join(f"{fly.type[k]} {fly.side[k][0]} {nxt[k]:.0f}" for k in top))
