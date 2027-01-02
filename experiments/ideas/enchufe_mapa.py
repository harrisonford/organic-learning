"""Two looks at the fly's map for H4. Counts only, nothing lived. Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. , and with a memory cap.
1. Is there a wire from the learning centre (mushroom body outputs, MBON) to the cells that hold a goal (FC2) and steer (PFL3)?
2. Which of those cells excite themselves, so that they could keep a goal once it is out of sight?
Contacts of 5 or more. Shares are of the contacts a cell receives."""
import numpy as np
from scipy import sparse

from experiments.lazo.brain import DATA, Fly

fly = Fly()
m = sparse.load_npz(DATA / "r01b/counts.npz").tocsr().astype("f4")
m.data[m.data < 5] = 0
m.eliminate_zeros()
w = (m @ sparse.diags(1 / np.maximum(1, np.asarray(m.sum(0)).ravel()), dtype="f4")).tocsr()
x = (fly.cells.cell_class.fillna("").to_numpy(str) == "MBON").astype("f4")
one = np.asarray(x @ w).ravel()
two = np.asarray(one @ w).ravel()
central = fly.kind == "central"
print(f"{int(x.sum())} MBON | median central cell, through one cell {np.median(two[central]):.4f}")
for t in ("FB4R", "FC2A", "FC2B", "FC2C", "PFL3", "AOTU042", "AOTU019", "AOTU025", "LC10a"):
    i = fly.pick(t)
    print(f"  {t:8} {len(i):3} cells | from MBON, direct {one[i].mean():.4f} | through one cell {two[i].mean():.4f}, higher than {np.mean(two[central] < two[i].mean()):.2f} of central cells")
i = fly.pick("FB4R")
out = np.asarray(m[i].sum(0)).ravel()
b = fly.pick("hDeltaB")
print(f"  FB4R sends {out.sum():.0f} contacts, {out[b].sum():.0f} of them to hDeltaB")

ty = np.array([t if isinstance(t, str) and t else "?" for t in fly.type])
names, inv = np.unique(ty, return_inverse=True)
g = sparse.csr_matrix((np.ones(fly.n, "f4"), (inv, np.arange(fly.n))), shape=(len(names), fly.n))
size = np.asarray(g.sum(1)).ravel()
t = (g @ sparse.diags(np.asarray(fly.sign(), "f4")) @ w @ g.T @ sparse.diags(1 / size)).tocsr()       # signed share of the input of type j that comes from type i, kept sparse
t.data[t.data < 1e-4] = 0
keep = sparse.diags((names != "?").astype("f4"))
t = (keep @ t @ keep).tocsr()
t.eliminate_zeros()


def back(k):
    y = sparse.csr_matrix((np.ones(len(k), "f4"), (np.arange(len(k)), k)), shape=(len(k), len(names))).toarray()
    total = 0
    for _ in range(6):
        y = (t.T @ y.T).T
        total = total + y[np.arange(len(k)), k]
    return total


known = np.flatnonzero((names != "?") & (size <= 100) & (size > 1))
ref = back(np.random.default_rng(0).choice(known, 400, replace=False))
say = [n for n in ("EPG", "PEG", "hDeltaB", "FC2A", "FC2B", "FC2C", "PFL3", "AOTU042", "AOTU019", "AOTU025") if n in names]
print("excitation that comes back to a type within 6 contacts, against 400 types drawn at random")
for n, v in zip(say, back(np.array([np.flatnonzero(names == n)[0] for n in say]))):
    print(f"  {n:8} {v:.3f}  higher than {np.mean(ref < v):.2f}")
