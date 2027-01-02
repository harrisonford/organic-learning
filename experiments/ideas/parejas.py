"""A look: how lopsided is the fly's map between its two sides? Map only, no spikes. For every cell type with cells on both sides: the contacts its left and its right
cells make and receive. A scrap of a map brings a hand wherever a pair is lopsided (H13); this is a way to read it before sewing.
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB."""
import numpy as np

from experiments.lazo.brain import Fly

fly = Fly()
A = abs(fly.graph())
made, got = np.asarray(A.sum(1)).ravel(), np.asarray(A.sum(0)).ravel()
types, side = fly.type.astype(str), fly.side.astype(str)
rows = []
for t in np.unique(types):
    c = types == t
    L, R = c & (side == "left"), c & (side == "right")
    if L.any() and R.any() and t not in ("", "nan"):
        rows.append((t, int(L.sum()), int(R.sum()), made[L].sum(), made[R].sum(), got[L].sum(), got[R].sum(), fly.kind[np.flatnonzero(c)[0]]))
name = np.array([r[0] for r in rows])
n = np.array([r[1:3] for r in rows], float)
mk, gt = np.array([r[3:5] for r in rows]) + 1, np.array([r[5:7] for r in rows]) + 1
big = (mk.sum(1) > 2000) & (n[:, 0] == n[:, 1])                       # pairs with the same number of cells a side and enough contacts to count
lop = np.abs(np.log2(mk[:, 1] / mk[:, 0]))
print(f"{len(rows)} types with cells on both sides; {int(big.sum())} with the same number of cells a side and over 2,000 contacts made")
q = np.percentile(lop[big], [50, 90, 95, 99])
print(f"contacts made, the larger side over the smaller: median x{2 ** q[0]:.2f}, 90% under x{2 ** q[1]:.2f}, 95% under x{2 ** q[2]:.2f}, 99% under x{2 ** q[3]:.2f}")
print(f"right over left, all of those types together: made {mk[big, 1].sum() / mk[big, 0].sum():.3f}, received {gt[big, 1].sum() / gt[big, 0].sum():.3f}; types where the right makes less than half: {int((mk[big, 1] < mk[big, 0] / 2).sum())}, where the left does: {int((mk[big, 0] < mk[big, 1] / 2).sum())}")
for t in ("MBON32", "MBON35", "MBON27", "MBON11", "MBON26", "DNa02", "DNa03", "CL210"):
    i = np.flatnonzero(name == t)
    if len(i):
        i = i[0]
        print(f"   {t:7} cells {n[i, 0]:.0f}+{n[i, 1]:.0f}: made L {mk[i, 0]:.0f} R {mk[i, 1]:.0f} (x{mk[i, 1] / mk[i, 0]:.2f}), received L {gt[i, 0]:.0f} R {gt[i, 1]:.0f} (x{gt[i, 1] / gt[i, 0]:.2f}); number {int((lop[big] > lop[i]).sum()) + 1} from the most lopsided of the pairs (more than {100 * (lop[big] < lop[i]).mean():.2f}%)")
kc = np.array([t.startswith("KC") for t in name])
print("Kenyon cells, by type: cells L+R | made right/left | received right/left")
for i in np.flatnonzero(kc):
    print(f"   {name[i]:10} {n[i, 0]:.0f}+{n[i, 1]:.0f} | {mk[i, 1] / mk[i, 0]:.2f} | {gt[i, 1] / gt[i, 0]:.2f}")
print(f"   all Kenyon cells: {n[kc, 0].sum():.0f}+{n[kc, 1].sum():.0f} | made {mk[kc, 1].sum() / mk[kc, 0].sum():.2f} | received {gt[kc, 1].sum() / gt[kc, 0].sum():.2f}; per cell made {mk[kc, 1].sum() / n[kc, 1].sum() / (mk[kc, 0].sum() / n[kc, 0].sum()):.2f}")
mb = np.array([t.startswith("MBON") for t in name]) & (n[:, 0] == n[:, 1])
r = mk[mb, 1] / mk[mb, 0]
print(f"the {int(mb.sum())} MBON types with the same number of cells a side: made right/left, median {np.median(r):.2f}, lowest " + ", ".join(f"{name[mb][k]} {r[k]:.2f}" for k in np.argsort(r)[:6]) + "; highest " + ", ".join(f"{name[mb][k]} {r[k]:.2f}" for k in np.argsort(-r)[:4]))
out = np.array([r[7] == "descending" for r in rows]) & big
r = mk[out, 1] / mk[out, 0]
print(f"the {int(out.sum())} output (descending) types that count: made right/left median {np.median(r):.2f}; over x2 either way: {int((np.abs(np.log2(r)) > 1).sum())}; received right/left median {np.median(gt[out, 1] / gt[out, 0]):.2f}, over x1.5 either way: {int((np.abs(np.log2(gt[out, 1] / gt[out, 0])) > np.log2(1.5)).sum())}")
