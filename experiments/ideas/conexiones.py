"""H17: a hole may sit in a connection and not in a cell. Map only, no spikes. Every connection between two cell types is compared with its mirror:
what type P makes onto type Q on the left against the same on the right (and left-to-right against right-to-left).
Only types whose number of cells differs by a tenth at most between the sides, and connections with 200 contacts or more on the larger side.
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB."""
import numpy as np
import pandas as pd
from scipy import sparse

from experiments.lazo.brain import TABLE, Fly

LEAST = 200
fly = Fly()
A = abs(fly.graph()).tocsr().astype("f4")
status = pd.read_csv(TABLE, sep="\t", usecols=["root_id", "status"], low_memory=False).set_index("root_id").reindex(fly.ids).status.fillna("").to_numpy(str)
types, side = fly.type.astype(str), fly.side.astype(str)
name, inv = np.unique(types, return_inverse=True)
L, R = side == "left", side == "right"
nL, nR = np.bincount(inv, L, len(name)), np.bincount(inv, R, len(name))
ok = (np.abs(nL - nR) <= .1 * np.maximum(nL, nR)) & (nL > 0) & (nR > 0) & ~np.isin(name, ("", "nan"))       # KCg-d has 147 and 148 cells: "the same number" left it out
k = len(name)
grp = np.where(L, inv, np.where(R, inv + k, -1))                           # type on the left, type on the right
use = (grp >= 0) & ok[inv]
S = sparse.csr_matrix((np.ones(int(use.sum()), "f4"), (np.flatnonzero(use), grp[use])), shape=(fly.n, 2 * k))
G = (S.T @ A @ S).tocoo()                                                  # group x group contacts
seg = np.bincount(grp[use], (status[use] == "outlier_seg"), 2 * k) > 0
any_flag = np.bincount(grp[use], (status[use] != ""), 2 * k) > 0
D = G.tocsr()
mirror = lambda g: np.where(g < k, g + k, g - k)
a = G.data
b = np.asarray(D[mirror(G.row), mirror(G.col)]).ravel()
first = (G.row < k)                                                        # count each connection once: the one that leaves the left side
big = first & (np.maximum(a, b) >= LEAST)
lop = np.abs(np.log2((a + 1) / (b + 1)))
print(f"{int(ok.sum())} types with about the same number of cells a side (a tenth at most apart); {int(big.sum())} connections with {LEAST} contacts or more on the larger side")
q = np.percentile(lop[big], [50, 90, 99])
print(f"the larger side over the smaller: median x{2 ** q[0]:.2f}, 90% under x{2 ** q[1]:.2f}, 99% under x{2 ** q[2]:.2f}; over x2: {int((lop[big] > 1).sum())}, over x3: {int((lop[big] > np.log2(3)).sum())}")
thin_pre, thin_post = np.where(a < b, G.row, mirror(G.row)), np.where(a < b, G.col, mirror(G.col))
two = big & (lop > 1)
print(f"of those over x2: a cell flagged outlier_seg on the thin side (either end) in {int((seg[thin_pre] | seg[thin_post])[two].sum())}; any flag at either end on either side in {int((any_flag[G.row] | any_flag[G.col] | any_flag[mirror(G.row)] | any_flag[mirror(G.col)])[two].sum())}")
label = lambda g: f"{name[g % k]} {'L' if g < k else 'R'}"
for p, t in (("KCg-d", "MBON32"), ("KCg-d", "MBON35"), ("KCg-d", "MBON27"), ("KCg-d", "MBON11")):
    i = np.flatnonzero(first & (name[G.row % k] == p) & (name[G.col % k] == t) & (G.col < k))
    for j in i:
        print(f"   {p} onto {t}, same side: left {a[j]:.0f}, right {b[j]:.0f} (x{(b[j] + 1) / (a[j] + 1):.2f}); number {int((lop[big] > lop[j]).sum()) + 1} from the most lopsided of {int(big.sum())} (more than {100 * (lop[big] < lop[j]).mean():.2f}%)")
kc = np.flatnonzero(first & (name[G.row % k] == "KCg-d") & (G.col < k) & (np.maximum(a, b) >= 100))
order = kc[np.argsort((b[kc] + 1) / (a[kc] + 1))]
print("what the KCg-d make onto each type of their side, right over left (100 contacts or more), thinnest first: " + ", ".join(f"{name[G.col[j] % k]} {(b[j] + 1) / (a[j] + 1):.2f}" for j in order[:14]))
print("   ... and fullest: " + ", ".join(f"{name[G.col[j] % k]} {(b[j] + 1) / (a[j] + 1):.2f}" for j in order[-8:]))
out = np.zeros(2 * k, bool)
desc = np.unique(inv[fly.kind == "descending"])
out[desc], out[desc + k] = True, True
onto_out = two & out[G.col]
print(f"connections over x2 that end on an output (descending) type: {int(onto_out.sum())} of {int((big & out[G.col]).sum())}; the largest: " + ", ".join(f"{label(G.row[j])} onto {label(G.col[j])} {a[j]:.0f} vs {b[j]:.0f}" for j in np.flatnonzero(onto_out)[np.argsort(-np.maximum(a, b)[onto_out])][:8]))
