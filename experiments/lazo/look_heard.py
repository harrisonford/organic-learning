"""A count in the map, nothing runs: who hears the robot's eye. In L161 four cells chosen by hand (the two AOTU019 and the two AOTU025) had a number of their own, and a body that plays raised the
two AOTU019, the cell the fly's state raises. If every cell the eye talks to had that number, which would be the candidates? For the cells that receive from LC10a (the robot's eye):
how many there are, by how much of their input comes from the eye, by type, and where the cells of the two pursuit roads stand among them. The 45 steering cells are left out: they have their own
fluctuation in the steering rule.
python -m experiments.lazo.look_heard FOLDER_OF_F03_LIVES"""
import sys
import time

import numpy as np

from . import l02, l68, l98, l129

G = l02.G
SHARES = (0., .01, .02, .05, .1, .2)


def heard():
    """(cells that receive from the eye and are neither eye nor steering cells, the share of each one's input that comes from the eye)"""
    b = G["net"][0]
    goal = np.unique(np.concatenate([ix for k in G["map"].values() for ix, _ in k]))
    src, size = np.repeat(np.arange(b.n, dtype="i4"), np.diff(b.ptr)), np.abs(b.w)
    eye = np.zeros(b.n, bool)
    eye[G["lc"]] = True
    got, from_eye = np.bincount(b.dst, size, b.n), np.bincount(b.dst, size * eye[src], b.n)
    share = from_eye / np.maximum(got, 1e-12)
    share[eye], share[goal] = 0, 0
    who = np.flatnonzero(share > 0)
    return who, share[who], from_eye[who]


if __name__ == "__main__":
    t0, G["folder"] = time.time(), sys.argv[1]
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    f, b = G["fly"], G["net"][0]
    kinds, (who, share, weight) = f.type.astype(str), heard()
    print(f"cells that hear the eye ({len(G['lc'])} LC10a cells): {len(who)} of {b.n} | of all the eye says, they get {weight.sum() / np.abs(b.w)[np.isin(np.repeat(np.arange(b.n), np.diff(b.ptr)), G['lc'])].sum():.3f}")
    for s in SHARES:
        k = share > s
        print(f"  the eye is more than {s:.2f} of their input: {int(k.sum()):>5} cells of {len(np.unique(kinds[who[k]])):>4} types | they get {weight[k].sum() / weight.sum():.3f} of what the eye says to all these")
    print("\nby type, the 40 that get most from the eye: type, cells, mean share of their input that is the eye, share of what the eye says to all these")
    rows = sorted(((weight[kinds[who] == t].sum() / weight.sum(), t) for t in np.unique(kinds[who])), reverse=True)
    for i, (v, t) in enumerate(rows[:40]):
        k = kinds[who] == t
        print(f"  {i + 1:>3} {t or '(no type)':<14} {int(k.sum()):>4} | {share[k].mean():.3f} | {v:.3f}")
    rank = {t: i + 1 for i, (_, t) in enumerate(rows)}
    order = np.argsort(-share)
    for t in ("AOTU019", "AOTU025"):
        k = np.flatnonzero(kinds[who] == t)
        print(f"\n{t}: {len(k)} cells | type rank by what it gets from the eye: {rank.get(t)} of {len(rows)} | each cell's share of input from the eye: {' '.join(f'{v:.3f}' for v in share[k])} | rank of each among the {len(who)} cells by that share: {' '.join(str(int(np.flatnonzero(order == j)[0]) + 1) for j in k)}")
    print(round(time.time() - t0), "s")
