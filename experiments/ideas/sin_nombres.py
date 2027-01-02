"""H5: can the door of an axis be found in a scrap with no body, no cord and no names? Light each sense on one side, read only the output cells, and look for the one pattern
of left-right difference that the senses share the most (first component of sense x output cell). Reads the firing the Fable line saved. No map, no cord.
Written before running: among the first five output types there are 3 or more of the 4 of the turning door (DNae002, DNa02, DNa13, DNb01), which were found WITH cords.
      python experiments/ideas/sin_nombres.py VISUAL.npz IDS.npy ANNOTATIONS.tsv"""
import csv
import sys

import numpy as np

z, ids = np.load(sys.argv[1], allow_pickle=True), np.load(sys.argv[2])
types, rate, dn = [str(t) for t in (z["types"] if "types" in z.files else z["names"])], z["rate"].astype(float), z["dn"]
who = {int(i): k for k, i in enumerate(ids[dn])}
name, side = np.array([""] * len(dn), object), np.array([""] * len(dn), object)
for r in csv.DictReader(open(sys.argv[3]), delimiter="\t"):
    if int(r["root_id"]) in who:
        name[who[int(r["root_id"])]], side[who[int(r["root_id"])]] = r["cell_type"], r["side"]
DOOR = ("DNae002", "DNa02", "DNa13", "DNb01")
both = [t for t in np.unique(name) if t and {"left", "right"} <= set(side[name == t])]
mean = lambda k, s, t, w: rate[k, s][(name == t) & (side == w)].mean()
D = np.array([[(mean(k, 0, t, "left") - mean(k, 0, t, "right") + mean(k, 1, t, "right") - mean(k, 1, t, "left")) / 2 for t in both] for k in range(len(types))])
live = np.abs(D).max(0) > 5
D, both = D[:, live], [t for t, x in zip(both, live) if x]
print(f"{len(types)} senses, {len(both)} output types with cells on both sides that differ by over 5 Hz for some sense")
names = lambda order, v: ", ".join(f"{both[i]}{'*' if both[i] in DOOR else ''} {v[i]:+.2f}" for i in order)
for label, X in (("as they fire", D), ("each sense with the same weight", D / np.maximum(np.linalg.norm(D, axis=1, keepdims=True), 5))):
    u, s, v = np.linalg.svd(X, full_matrices=False)
    print(f"\n{label}: the first component holds {s[0] ** 2 / (s ** 2).sum():.0%}, the second {s[1] ** 2 / (s ** 2).sum():.0%}")
    for c in (0, 1):
        order = np.argsort(-np.abs(v[c]))
        print(f"  component {c + 1}: {names(order[:8], v[c])} | places of the door: " + ", ".join(f"{d} {both[int(i)] and int(np.flatnonzero(order == i)[0]) + 1}" for d in DOOR if d in both for i in [both.index(d)]))
    w = u[:, 0] * s[0]
    o = np.argsort(w)
    print("  senses at one end: " + " ".join(f"{types[i]} {w[i]:+.1f}" for i in o[:9]) + "\n  at the other:      " + " ".join(f"{types[i]} {w[i]:+.1f}" for i in o[::-1][:9]))
plain = np.argsort(-np.abs(D).mean(0))
print("\nplain: mean size of the difference, " + names(plain[:8], np.abs(D).mean(0)) + " | places of the door: " + ", ".join(f"{d} {int(np.flatnonzero(plain == both.index(d))[0]) + 1}" for d in DOOR if d in both))

# looked at after the first run: does that first component, read with no cord, already say which senses go towards and which away? Against the turn two finished cords ask
if sys.argv[4:]:
    WAY, sign = np.array([-1, 1, 1, -1]), z["sign"]
    pull = np.mean([WAY @ np.maximum(np.load(p)["s"], 0) * sign for p in sys.argv[4:]], 0)
    turn = (rate[:, 0] @ pull - rate[:, 1] @ pull) / 2
    FLEE, LC10 = ("LC6", "LC4", "LPLC1", "LPLC2", "LC16", "LC15", "LC22", "LC12", "LC9"), ("LC10a", "LC10b", "LC10c-1", "LC10c-2", "LC10d", "LC10e")
    rank = lambda x: np.argsort(np.argsort(x))
    first = lambda X: (lambda u, s, v: u[:, 0] * s[0])(*np.linalg.svd(X, full_matrices=False))
    cor = lambda a, b: np.corrcoef(rank(a), rank(b))[0, 1]
    X = D / np.maximum(np.linalg.norm(D, axis=1, keepdims=True), 5)
    w, rng = first(X), np.random.default_rng(0)
    lot = [abs(cor(first(np.stack([rng.permutation(x) for x in X])), turn)) for _ in range(500)]
    w *= np.sign(cor(w, turn))
    print(f"\nfirst component (same weight) against the turn asked through the cords, {len(types)} senses: rank correlation {cor(w, turn):+.2f} | outputs dealt by lot inside each sense, size: mean {np.mean(lot):.2f}, highest 1 % {np.percentile(lot, 99):.2f}")
    a, b = [w[types.index(t)] for t in FLEE if t in types], [w[types.index(t)] for t in LC10 if t in types]
    print(f"pairs (one that makes a live fly flee, one LC10) that it puts in the right order: {sum(x < y for x in a for y in b)} of {len(a) * len(b)}; by the turn of the cords {sum(turn[types.index(x)] < turn[types.index(y)] for x in FLEE if x in types for y in LC10 if y in types)}")
