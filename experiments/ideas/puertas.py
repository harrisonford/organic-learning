"""H5: silencing PVLP141 removes the turn away of LC4, LPLC1 and LC16 and leaves LPLC2, LC6, LC22, LC15 and LC12 (Fable line, F13). Two roads. Do they end on the same few
output cells, the "door" of turning? Reads the firing that line saved (visual.npz: 50 visual types, one side at 100 Hz) and two cords it finished. No map, no new firing.
Each output cell's part of a turn = its weight on the wheels x its rate. Mean of the two sides, mirrored by cell type, and of the two cords.
      python experiments/ideas/puertas.py VISUAL.npz IDS.npy ANNOTATIONS.tsv CORD.npz CORD.npz [new CORD.npz ...]
The door was chosen looking at the first two cords; the new ones, sewn in other lives, test it."""
import csv
import sys

import numpy as np

z, ids = np.load(sys.argv[1], allow_pickle=True), np.load(sys.argv[2])
types, rate, sign, dn = [str(t) for t in z["types"]], z["rate"], z["sign"], z["dn"]
who = {int(i): k for k, i in enumerate(ids[dn])}
name, side = np.array(["?"] * len(dn), object), np.array(["?"] * len(dn), object)
for r in csv.DictReader(open(sys.argv[3]), delimiter="\t"):
    if int(r["root_id"]) in who:
        k = who[int(r["root_id"])]
        name[k], side[k] = r["cell_type"] or r["root_id"][-6:], r["side"]
WAY = np.array([-1, 1, 1, -1])                                                    # + turns left
pull = [WAY @ np.maximum(np.load(p)["s"], 0) * sign for p in sys.argv[4:6]]
CUT, LEFT, TO = ("LC4", "LPLC1", "LC16"), ("LPLC2", "LC6", "LC22", "LC15", "LC12"), ("LC10a", "LC10d")
part = {}
for t in CUT + LEFT + TO:
    d = {}
    for s, sgn in ((0, 1), (1, -1)):
        for p in pull:
            for k in np.flatnonzero(rate[types.index(t), s]):
                key = (name[k], "same" if side[k] == ("left", "right")[s] else "other")
                d[key] = d.get(key, 0) + sgn * p[k] * rate[types.index(t), s, k] / 4
    part[t] = d
print("type: turn (+ towards) | output cells, by type and side, that carry 80 % of what pushes that way | the largest")
for t, d in part.items():
    total = sum(d.values())
    go = sorted(((v, k) for k, v in d.items() if v * total > 0), key=lambda x: -abs(x[0]))
    need = int(np.searchsorted(np.cumsum([abs(v) for v, _ in go]), .8 * sum(abs(v) for v, _ in go))) + 1
    print(f"  {t:6} {total:+7.1f} | {need:2d} of {len(d)} | " + ", ".join(f"{k[0]} {k[1]} {v / total:.0%}" for v, k in go[:6]))
keys = sorted({k for d in part.values() for k in d})
v = {t: np.array([part[t].get(k, 0) for k in keys]) for t in part}
cos = lambda a, b: v[a] @ v[b] / np.linalg.norm(v[a]) / np.linalg.norm(v[b])
pairs = lambda A, B: [cos(a, b) for a in A for b in B if a != b]
print("\nsame door? cosine of the parts (1 the same cells the same way, 0 nothing shared, -1 the same cells the other way)")
for label, A, B in (("cut by PVLP141 among themselves", CUT, CUT), ("left standing among themselves", LEFT, LEFT), ("cut against left standing", CUT, LEFT), ("away against towards (LC10a, LC10d)", CUT + LEFT, TO)):
    x = pairs(A, B)
    print(f"  {label:36} mean {np.mean(x):+.2f}, from {min(x):+.2f} to {max(x):+.2f}")
print("        " + " ".join(f"{t:>6}" for t in part))
for a in part:
    print(f"  {a:6}", " ".join(f"{cos(a, b):+6.2f}" for b in part))

# the cord only has weight where LC10a sewed it, so anything might seem to use few cells. Chance: each escape type's rates dealt again among the output cells some visual type lights
P, lit = np.mean(pull, 0), np.flatnonzero((rate > 5).any((0, 1)))
DOOR, AWAY = ("DNae002", "DNa02", "DNa13", "DNb01"), CUT + LEFT
far = lambda s: side[lit] != ("left", "right")[s]
door, rng = np.isin(name[lit], DOOR), np.random.default_rng(0)


def read(r):
    """r: side x lit cell. turn towards the firing side, and the share of |weight x rate| that falls on the door of the other side"""
    w = np.abs(P[lit]) * r
    return np.mean([sgn * P[lit] @ r[s] for s, sgn in ((0, 1), (1, -1))]), np.mean([w[s][door & far(s)].sum() / max(w[s].sum(), 1e-9) for s in (0, 1)])


print(f"\nthe door {DOOR}: {door.sum()} of the {len(lit)} output cells some visual type lights, {np.abs(P[lit][door]).sum() / np.abs(P[lit]).sum():.0%} of the cord's weight on them")
print("share of each type's pull that falls on the other side's door | same rates dealt by lot, mean and highest of 1000 | rate of the door over 5 Hz")
for t in AWAY:
    r = rate[types.index(t)][:, lit]
    lot = [read(np.stack([rng.permutation(x) for x in r]))[1] for _ in range(1000)]
    print(f"  {t:6} {read(r)[1]:.2f} | {np.mean(lot):.2f}, {max(lot):.2f} | {(r[0][door & far(0)] > 5).sum()} of {(door & far(0)).sum()} and {(r[1][door & far(1)] > 5).sum()} of {(door & far(1)).sum()}")
val = {t: (read(rate[types.index(t)][:, lit]), np.mean([rate[types.index(t)][s][lit][door & far(s)].mean() - rate[types.index(t)][s][lit][door & ~far(s)].mean() for s in (0, 1)])) for t in types}
turn, tilt = np.array([val[t][0][0] for t in types]), np.array([val[t][1] for t in types])
rank = lambda x: np.argsort(np.argsort(x))
print(f"\nall {len(types)} types: door of the other side minus its own side, Hz, against the turn asked: rank correlation {np.corrcoef(rank(tilt), rank(turn))[0, 1]:+.2f}")
free = []
for _ in range(1000):
    c = rng.choice(np.unique(name[lit]), 4, replace=False)
    m = np.isin(name[lit], c)
    x = np.array([np.mean([rate[types.index(t)][s][lit][m & far(s)].sum() - rate[types.index(t)][s][lit][m & ~far(s)].sum() for s in (0, 1)]) for t in types])
    free.append(np.corrcoef(rank(x), rank(turn))[0, 1])
print(f"four other cell types drawn by lot, 1000 times: mean {np.mean(free):+.2f}, lowest 1 % {np.percentile(free, 1):+.2f}")
print("\nwhat is left of each turn if the cord stops hearing the door, both sides")
for t in AWAY + TO:
    r = rate[types.index(t)][:, lit]
    print(f"  {t:6} {read(np.where(door, 0, r))[0] / read(r)[0]:+.2f}")

if sys.argv[6:]:
    eight, lots, weight = [], [], []
    for p in sys.argv[6:]:
        w = np.maximum(np.load(p)["s"], 0)
        P = WAY @ (w.sum(0) if w.ndim == 3 else w) * sign                         # a contact with several branches sends their sum
        eight.append([read(rate[types.index(t)][:, lit])[1] for t in AWAY])
        lots.append([np.mean([read(np.stack([rng.permutation(x) for x in rate[types.index(t)][:, lit]]))[1] for _ in range(40)]) for t in AWAY])
        weight.append(np.abs(P[lit][door]).sum() / np.abs(P[lit]).sum())
    eight, lots = np.array(eight), np.array(lots)
    print(f"\n{len(eight)} cords not looked at before, {np.median(weight):.0%} of their weight on the door (median). Share of the pull on the other side's door: median, lowest, highest | by lot, median")
    for k, t in enumerate(AWAY):
        print(f"  {t:6} {np.median(eight[:, k]):.2f}, {eight[:, k].min():.2f}, {eight[:, k].max():.2f} | {np.median(lots[:, k]):.2f}")
    n = (eight > .5).sum(1)
    print(f"alarms over one half: {(np.median(eight, 0) > .5).sum()} of 8 by the medians; cord by cord, median {np.median(n):.0f}, from {n.min()} to {n.max()}")
