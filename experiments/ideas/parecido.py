"""H7: can what a sense will do, without ever being lived, be told BEFORE sewing any cord? From the firing of the scrap alone and which sense the nest uses.
The Fable line's rule (F16c): every output cell takes the act that hushes the sense that lights it the most in the nest. If so, a sense that was never lived does what the
nest's sense does, as much as both light the same output cells: likeness = sum over output cells of (rate with the new sense) x (rate with the nest's sense).
  turning:  nest LC10a; the same sum on left minus right, over 50 visual types, against the turn that finished cords ask for
  backing:  nest the front touch, AN_LAL_1 (F16) or AN_multi_63 (F16c); against how many cm further back than the cord without touch the robot goes, over the types F16 lit
Written before running: (1) turning, rank correlation .86 or more (what the axis without a nest already gives) and 7 or more of the 9 types that make a live fly flee come
out below zero; (2) backing, .6 or more in both nests. Dead if (2) is under .3 in either.   No map, no new firing.
      python experiments/ideas/parecido.py VISUAL.npz SUBEN.npz IDS.npy ANNOTATIONS.tsv CORD.npz CORD.npz F16_FOLDER F16C_FOLDER"""
import csv
import glob
import json
import sys

import numpy as np

z, up, ids = np.load(sys.argv[1], allow_pickle=True), np.load(sys.argv[2], allow_pickle=True), np.load(sys.argv[3])
types, rate, dn = [str(t) for t in z["types"]], z["rate"].astype(float), z["dn"]
assert (up["dn"] == dn).all()
who = {int(i): k for k, i in enumerate(ids[dn])}
name, side = np.array([""] * len(dn), object), np.array([""] * len(dn), object)
for r in csv.DictReader(open(sys.argv[4]), delimiter="\t"):
    if int(r["root_id"]) in who:
        name[who[int(r["root_id"])]], side[who[int(r["root_id"])]] = r["cell_type"], r["side"]
rank = lambda x: np.argsort(np.argsort(x))
cor = lambda a, b: np.corrcoef(rank(np.asarray(a)), rank(np.asarray(b)))[0, 1]
rng = np.random.default_rng(0)

both = [t for t in np.unique(name) if t and {"left", "right"} <= set(side[name == t])]
mean = lambda k, s, t, w: rate[k, s][(name == t) & (side == w)].mean()
D = np.array([[(mean(k, 0, t, "left") - mean(k, 0, t, "right") + mean(k, 1, t, "right") - mean(k, 1, t, "left")) / 2 for t in both] for k in range(len(types))])
WAY = np.array([-1, 1, 1, -1])
pull = np.mean([WAY @ np.maximum(np.load(p)["s"], 0) * z["sign"] for p in sys.argv[5:7]], 0)
turn = (rate[:, 0] @ pull - rate[:, 1] @ pull) / 2
like = D @ D[types.index("LC10a")]
rest = np.array([t != "LC10a" for t in types])
FLEE = ("LC6", "LC4", "LPLC1", "LPLC2", "LC16", "LC15", "LC22", "LC12", "LC9")
lot = [cor((D @ rng.permutation(D[types.index("LC10a")]))[rest], turn[rest]) for _ in range(1000)]
print(f"turning, nest LC10a: likeness against the turn asked, {rest.sum()} senses: rank correlation {cor(like[rest], turn[rest]):+.2f} | nest's outputs dealt by lot: mean {np.mean(lot):+.2f}, highest 1 % {np.percentile(lot, 99):+.2f}")
print("  types that make a live fly flee: " + " ".join(f"{t} {like[types.index(t)]:+.0f}" for t in FLEE) + f" | below zero {sum(like[types.index(t)] < 0 for t in FLEE)} of 9")


def cm(pattern):
    d = [json.load(open(p)) for p in sorted(glob.glob(pattern))]
    def find(x):
        if isinstance(x, dict):
            if any(str(k).endswith(" both") for k in x):
                return x
            for v in x.values():
                if (y := find(v)) is not None:
                    return y
    d = [find(x) for x in d]
    return {k[:-5]: 100 * np.mean([x[k]["forward"] for x in d]) for k in d[0] if k.endswith(" both")}, len(d)


for folder, touch, pat in ((sys.argv[7], "AN_LAL_1", "sueno-corral-tacto_libre_[123].json"), (sys.argv[8], "AN_multi_63", "sueno-corral-tacto-AN_multi_63_libre_[123].json")):
    (a, n), (b, _) = cm(f"{folder}/{pat}"), cm(f"{sys.argv[7]}/sueno-corral_libre_[123].json")
    use = [t for t in a if t in b and t in types]
    back = np.array([b[t] - a[t] for t in use])
    nest = up["rate"][[str(x) for x in up["names"]].index(touch)].astype(float)
    lit = np.array([rate[types.index(t)].sum(0) for t in use])
    like = lit @ nest
    eye = np.array([t not in ("LC10a", "LC10d") for t in use])
    lot = [cor((lit @ rng.permutation(nest))[eye], back[eye]) for _ in range(1000)]
    print(f"\nbacking, nest {touch}, {n} lives: likeness against cm further back, {len(use)} types: {cor(like, back):+.2f} | without the two that follow, {eye.sum()}: {cor(like[eye], back[eye]):+.2f}"
          f" | by lot mean {np.mean(lot):+.2f}, highest 1 % {np.percentile(lot, 99):+.2f}")
    print("  " + " | ".join(f"{use[k]} {back[k]:+.1f} cm, {like[k]:.0f}" for k in np.argsort(-back)))
