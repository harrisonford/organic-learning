"""H17, a look: are the lopsided mirror pairs of the map the cells its own annotation table flags? Map only, no spikes.
The table's column `status` marks outlier_seg (a cell with segmentation issues: part of it may be missing) and outlier_bio (a cell that differs from its twin or from the
other mapped fly); the plasticity line found it (their look_flagged.py). Pairs as in parejas.py: cell types with the same number of cells a side and over 2,000 contacts made.
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB."""
import numpy as np
import pandas as pd

from experiments.lazo.brain import TABLE, Fly

fly = Fly()
A = abs(fly.graph())
made, got = np.asarray(A.sum(1)).ravel(), np.asarray(A.sum(0)).ravel()
status = pd.read_csv(TABLE, sep="\t", usecols=["root_id", "status"], low_memory=False).set_index("root_id").reindex(fly.ids).status.fillna("").to_numpy(str)
types, side = fly.type.astype(str), fly.side.astype(str)
name, inv = np.unique(types, return_inverse=True)
L, R = side == "left", side == "right"
per = lambda w: np.stack([np.bincount(inv, w * L, len(name)), np.bincount(inv, w * R, len(name))], 1)
n, mk, gt = per(np.ones(fly.n)), per(made) + 1, per(got) + 1
seg, bio = per(status == "outlier_seg"), per(status == "outlier_bio")
pair = (n[:, 0] == n[:, 1]) & (n[:, 0] > 0) & (n.sum(1) == np.bincount(inv, minlength=len(name))) & (mk.sum(1) > 2000) & ~np.isin(name, ("", "nan"))
print(f"the whole map: {fly.n} cells, flagged outlier_seg {int((status == 'outlier_seg').sum())}, outlier_bio {int((status == 'outlier_bio').sum())}; {int(pair.sum())} pairs that count")
ratio = mk[:, 1] / mk[:, 0]
thin = np.where(ratio < 1, 1, 0)                                           # the side that makes fewer contacts
pick = lambda a: a[np.arange(len(name)), thin]
lop = np.abs(np.log2(ratio))
for edge in (2., 1.5):
    big = pair & (lop > np.log2(edge))
    print(f"pairs lopsided over x{edge}: {int(big.sum())}. A cell flagged on the thin side: outlier_seg {int((pick(seg)[big] > 0).sum())}, outlier_bio {int((pick(bio)[big] > 0).sum())}, either {int(((pick(seg) + pick(bio))[big] > 0).sum())}; flagged on the full side only: {int((((seg + bio).sum(1) > 0) & ((pick(seg) + pick(bio)) == 0))[big].sum())}; no flag at all: {int(((seg + bio).sum(1) == 0)[big].sum())}")
for label, f in (("outlier_seg", seg), ("outlier_bio", bio)):
    has = pair & (f.sum(1) > 0)
    print(f"pairs with a cell flagged {label}: {int(has.sum())}; lopsided over x1.5: {int((lop[has] > np.log2(1.5)).sum())}, over x2: {int((lop[has] > 1).sum())}; median x{2 ** np.median(lop[has]):.2f} (all pairs: x{2 ** np.median(lop[pair]):.2f}); the flagged side is the thin one in {int((pick(f)[has] > 0).sum())}")
out = np.array([fly.kind[np.flatnonzero(inv == i)[0]] == "descending" for i in np.flatnonzero(pair)])
idx = np.flatnonzero(pair)[out]
bigo = idx[lop[idx] > 1]
print(f"output (descending) pairs that count: {len(idx)}; over x2: {len(bigo)}: " + ", ".join(f"{name[i]} x{ratio[i]:.2f}{' seg' if seg[i].sum() else ''}{' bio' if bio[i].sum() else ''}" for i in bigo))
worst = np.flatnonzero(pair)[np.argsort(-lop[pair])[:12]]
print("the twelve most lopsided pairs: " + ", ".join(f"{name[i]} x{ratio[i]:.2f}{' seg' if pick(seg)[i] else ''}{' bio' if pick(bio)[i] else ''}" for i in worst))
