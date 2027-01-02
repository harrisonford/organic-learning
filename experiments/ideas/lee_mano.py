"""H17: can the hand of a group of cells be read in the map without firing anything? Bench with spikes, nothing learns, no robot.
Groups: cell types of the central brain with the same number of cells on each side and 200 direct contacts or more onto output (descending) cells, drawn by lot.
The map's reading: the turn the Fable line's cords would ask for if every output cell fired by the direct contacts it receives from the group (signed; only what excites).
What happens: the whole group fires, both sides at once, at 100 Hz, and the turn those cords ask for is read (+ = left).
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.   lee_mano.py CORD.npz [CORD.npz ...] [draws] [groups]"""
import sys

import numpy as np

from recorte import WAY, fire

from experiments.lazo.brain import Fly, Spikes

CORDS = [a for a in sys.argv[1:] if a.endswith(".npz")]
nums = [int(a) for a in sys.argv[1:] if a.isdigit()]
DRAWS, GROUPS = (nums + [2, 48])[:2] if len(nums) < 2 else nums[:2]
fly = Fly()
m, dn, sign = fly.graph(), np.load(CORDS[0])["dn"], fly.sign()
m.data = m.data.astype("f4")
cord = lambda s: s.sum(0) if s.ndim == 3 else s
pull = np.mean([WAY @ cord(np.maximum(np.load(p)["s"], 0)) * sign[dn] / 100 for p in CORDS], 0)      # the cords read alike: their mean
types, side, out = fly.type.astype(str), fly.side.astype(str), fly.kind == "descending"
A, todn = abs(m).tocsr(), None
onto = np.asarray(A[:, np.flatnonzero(out)].sum(1)).ravel()
pool = []
for t in np.unique(types[(fly.kind == "central") & (onto > 0)]):
    c = np.flatnonzero(types == t)
    L, R = int((side[c] == "left").sum()), int((side[c] == "right").sum())
    if L == R and 0 < L <= 10 and L + R == len(c) and onto[c].sum() >= 200:
        pool.append(t)
rng = np.random.default_rng(17)
groups = [str(t) for t in rng.permutation(pool)[:GROUPS]]
known = [("CL210 (hunger)", fly.pick("CL210")), ("LC10a, both eyes", fly.pick("LC10a")), ("pC1d with pC1e", fly.pick(["pC1d", "pC1e"]))]
cells = [np.flatnonzero(types == t) for t in groups] + [c for _, c in known]
names = groups + [k for k, _ in known]
direct = np.stack([np.asarray(m[c][:, dn].sum(0)).ravel() for c in cells])                           # group x output cell, signed contacts
said = np.maximum(direct, 0) @ pull
whole = Spikes(m)
r = np.mean([fire(whole, [(c, 100.) for c in cells], first=3001 + 1000 * s) for s in range(DRAWS)], 0)[dn]
did, hz = pull @ r, r.sum(0)
count = (hz[:len(groups)] > 20) & (np.abs(did[:len(groups)]) > 0)
a, b = said[:len(groups)][count], did[:len(groups)][count]
rank = lambda v: np.argsort(np.argsort(v)).astype(float)
print(f"{len(pool)} types in the pool, {len(groups)} drawn, {DRAWS} draws, {len(CORDS)} cords. {int(count.sum())} groups fire output cells (over 20 Hz in all)")
print(f"the map says the side right in {int((np.sign(a) == np.sign(b)).sum())} of {len(a)}; rank correlation of the sizes (signed) {np.corrcoef(rank(a), rank(b))[0, 1]:+.2f}, of the sizes without sign {np.corrcoef(rank(np.abs(a)), rank(np.abs(b)))[0, 1]:+.2f}")
big = np.abs(b) > np.median(np.abs(b))
print(f"   among the half with the larger hand: side right in {int((np.sign(a[big]) == np.sign(b[big])).sum())} of {int(big.sum())}")
unit = np.abs(did[len(groups) + 1])
print("group | cells | output cells Hz in all | the map says (in its own units) | the cords ask, in units of both eyes (LC10a) alone (+ left)")
order = np.argsort(-np.abs(did[:len(groups)]))
for i in list(order[:14]) + list(range(len(groups), len(names))):
    print(f"   {names[i]:18} {len(cells[i]):3} | {hz[i]:6.0f} | {said[i]:+9.1f} | {did[i] / unit:+.2f}")
