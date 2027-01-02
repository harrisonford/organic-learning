"""A look, counts only: which eye do the Kenyon cells that see (KCg-d) of each side hear? If those of a side hear the eye of that side, a seen thing lights the learning centre by side in the fly too,
and the plug of L136 (a thing lights its cells on the side where it shows) follows the map. python -m experiments.lazo.look_eyeside"""
import numpy as np
from scipy import sparse

from .brain import DATA, Fly

f = Fly()
kinds, side, sup = f.type.astype(str), f.side.astype(str), f.cells.super_class.fillna("").to_numpy(str)
m = sparse.load_npz(DATA / "r01b/counts.npz").tocsc()
kc, eye = np.flatnonzero(kinds == "KCg-d"), np.isin(sup, ("visual_projection", "visual_centrifugal", "optic"))
for s in ("left", "right"):
    n = np.asarray(m[:, kc[side[kc] == s]].sum(1)).ravel()
    a = {q: int(n[eye & (side == q)].sum()) for q in ("left", "right")}
    types = {}
    for i in np.flatnonzero(eye & (n > 0)):
        types[kinds[i]] = types.get(kinds[i], 0) + int(n[i])
    print(f"KCg-d of the {s}: {int((side[kc] == s).sum())} cells, {int(n.sum())} contacts received | from cells of the eye: left {a['left']}, right {a['right']}, same side {a[s] / sum(a.values()):.2f} | "
          f"the types that bring most: {', '.join(f'{t} {c}' for t, c in sorted(types.items(), key=lambda x: -x[1])[:7])}")
