"""A look at the map, nothing runs: what else does the fly's fine pursuit road hear? In the fly the gain of AOTU019 changes with arousal and with the fly's own speed (Collie et al. 2025,
doi 10.1101/2025.04.23.650240), so something besides the eye talks to it. This look lists, for AOTU019 and for AOTU025: who talks to each, by type, as a share of all it receives; how much of it is the
robot's eye; and whether the output cells of the learning centre (MBONs) reach it, straight or with one cell in between (share of what the cell in between receives times share of what the road receives).
python -m experiments.lazo.look_hears FOLDER_OF_F03_LIVES"""
import sys

import numpy as np

from . import l35, l68, l98, l129, l132
from .l02 import G

G["folder"] = sys.argv[1]
l68.ready()
l98.setup("steady")
G["map"] = G["read"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
p = l132.rule("quick", 21)                                       # only for the map under it: the same in every cord
f, b = G["fly"], p.b
kinds, side = f.type.astype(str), f.side.astype(str)
eye = np.zeros(b.n, bool)
eye[l35.Eye().cells] = True
src, size = np.repeat(np.arange(b.n), np.diff(b.ptr)), np.abs(b.w).astype("f8")
got = np.zeros(b.n)
np.add.at(got, b.dst, size)                                      # all that each cell receives
mbon = np.array([k.startswith("MBON") for k in kinds])
FAMILY = (("the robot's eye", lambda k, c: eye[c]), ("LC10a", lambda k, c: k == "LC10a"), ("learning centre's output (MBON)", lambda k, c: k.startswith("MBON")),
          ("central complex and its way out (PFL, FB, FC, hDelta, vDelta, EPG, PEN, PFN, PFR, LAL)", lambda k, c: k.startswith(("PFL", "FB", "FC", "hDelta", "vDelta", "EPG", "PEN", "PFN", "PFR", "LAL"))),
          ("steering cells", lambda k, c: c in set(p.goal.tolist())), ("the other road", None))
for road, other in (("AOTU019", "AOTU025"), ("AOTU025", "AOTU019")):
    cells = np.flatnonzero(kinds == road)
    pick = np.isin(b.dst, cells)
    s, w, total = src[pick], size[pick], size[pick].sum()
    print(f"\n{road}: {len(cells)} cells, {int(pick.sum())} synapses onto them from {len(np.unique(s))} cells")
    for name, rule in FAMILY:
        m = (kinds[s] == other) if rule is None else np.array([rule(kinds[c], c) for c in s])
        print(f"  from {name}: {w[m].sum() / total:.3f}")
    rows = sorted(((w[kinds[s] == t].sum() / total, t, len(np.unique(s[kinds[s] == t])), float(np.sign(b.w[pick][kinds[s] == t]).mean())) for t in np.unique(kinds[s])), reverse=True)
    print("  most, by type (share of all it receives | cells | excites +1 or holds back -1): " + "; ".join(f"{t or '(no name)'} {v:.3f} | {n} | {sg:+.1f}" for v, t, n, sg in rows[:16]))
    same = np.array([side[a] == side[c] for a, c in zip(s, b.dst[pick])])
    print(f"  share from cells of its own side of the brain: {w[same].sum() / total:.2f}")
    share = np.zeros(b.n)                                        # cell -> share of all the road receives that this cell says
    np.add.at(share, s, w / total)
    two = np.zeros(b.n)                                          # MBON cell -> reach with one cell in between
    for c in np.flatnonzero(mbon):
        i = slice(b.ptr[c], b.ptr[c + 1])
        two[c] = (size[i] / np.maximum(got[b.dst[i]], 1e-12) * share[b.dst[i]] * ~mbon[b.dst[i]]).sum()
    rows = sorted(((share[mbon & (kinds == t)].sum(), two[kinds == t].sum(), t) for t in np.unique(kinds[mbon])), key=lambda r: -r[1])
    print(f"  learning centre's output cells: straight {share[mbon].sum():.4f} of all it receives; with one cell in between, the whole of them {two.sum():.4f}")
    print("  the first, by type (straight | with one in between): " + "; ".join(f"{t} {a:.4f} | {v:.4f}" for a, v, t in rows[:8]))
    best = rows[0][2]
    via = np.zeros(b.n)
    for c in np.flatnonzero(kinds == best):
        i = slice(b.ptr[c], b.ptr[c + 1])
        np.add.at(via, b.dst[i], size[i] / np.maximum(got[b.dst[i]], 1e-12) * share[b.dst[i]] * ~mbon[b.dst[i]])
    top = np.argsort(-via)[:6]
    print(f"  {best} gets there through: " + "; ".join(f"{kinds[c] or '(no name)'} {side[c]} {via[c]:.4f}" for c in top if via[c] > 0))
    for t in ("MBON27", "MBON32", "MBON35"):
        print(f"  {t}: straight {share[kinds == t].sum():.4f}, with one in between {two[kinds == t].sum():.4f}")
