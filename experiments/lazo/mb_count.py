"""what does the learning centre of the fly say to the cells that turn a robot? Counts of contacts, no spikes. For each type of output cell of the mushroom body (MBON) with cells on both sides: how many contacts the Kenyon cells that
see (KCg-d) make on it and from which side; which dopamine cells reach it (PAM, reward, or PPL1, punishment); and which way it pushes the robot of Fable's F03 when it fires, relative to its own side: + toward, straight onto the output
cells (sign x contacts / all the contacts that cell gets, times what that cell turns in the cord, mean of seven) and through one cell in between.
python -m experiments.lazo.mb_count FOLDER_OF_F03_LIVES"""
import sys
from pathlib import Path

import numpy as np
from scipy import sparse

from .brain import DATA, Fly

f = Fly()
kinds, side, sg = f.type.astype(str), f.side.astype(str), f.sign()
m = sparse.load_npz(DATA / "r01b/counts.npz").tocsc().astype("f4")
total, T = np.asarray(m.sum(0)).ravel(), []
for s in range(21, 28):
    with np.load(Path(sys.argv[1]) / f"repartida_quieto_eje_invertido_{s}.npz") as z:
        w, dn = np.maximum(z["snaps"][-1], 0), z["dn"]
    d = (w * sg[dn] / 100.)[0::2] - (w * sg[dn] / 100.)[1::2]
    T.append(d[0] - d[1])
T = np.mean(T, 0)
left = np.array([T[side[dn] == s].sum() for s in ("left", "right")])
T *= np.sign(left[0] - left[1])                                 # + : turns left. In these cords, as in the fly, the output cells of a side turn toward it (L129: 44 of 45)
kc = np.flatnonzero(kinds == "KCg-d")
mb = np.flatnonzero(np.char.startswith(kinds, "MBON"))
one = m[:, dn].multiply(1 / np.maximum(total[dn], 1)).tocsr()   # share of what each output cell gets
mid = one @ T * sg                                               # what a cell does straight onto the output cells
rows = m[mb].tocsr()
two = np.asarray(rows.multiply(1 / np.maximum(total, 1)[None, :]) @ mid).ravel() * sg[mb]
see, pam, ppl = (np.asarray(m[np.flatnonzero(c)][:, mb].sum(0)).ravel() for c in (kinds == "KCg-d", np.char.startswith(kinds, "PAM"), np.char.startswith(kinds, "PPL1")))
same = np.array([m[kc[side[kc] == side[c]]][:, [c]].sum() for c in mb])
way = np.where(side[mb] == "left", 1, -1)
print("output cells of the left and of the right turn the cord", left.round(2), "| what turns it straight from the map:", round(float(np.abs(T).sum()), 1))
out = []
for t in sorted(set(kinds[mb])):
    i = np.flatnonzero(kinds[mb] == t)
    if see[i].sum() >= 20 and len(set(side[mb[i]])) == 2:
        out.append((t, len(i), "excites" if sg[mb[i[0]]] > 0 else "inhibits", int(see[i].sum()), same[i].sum() / see[i].sum(), int(pam[i].sum()), int(ppl[i].sum()), 1e3 * (mid[mb[i]] * way[i]).mean(), 1e3 * (two[i] * way[i]).mean()))
print("type | cells | contacts from KCg-d, same side | PAM, PPL1 | push toward its own side, straight and through one cell (thousandths)")
for o in sorted(out, key=lambda o: -abs(o[7])):
    print(f"{o[0]:<16} {o[1]} {o[2]:<8} | {o[3]:>5} {o[4]:.2f} | {o[5]:>4} {o[6]:>4} {'reward' if o[5] > 2 * o[6] else 'punishment' if o[6] > 2 * o[5] else 'both'} | {o[7]:+.2f} {o[8]:+.2f}")
