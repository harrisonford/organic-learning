"""Does the fly's brain carry its own signal of value? A look, not an experiment. Nothing learns, nothing moves.

Fires the fly's sugar and bitter taste cells, with and without hunger (type CL210), and reads the cells that in the fly teach by reward and
punishment (dopamine cells of the PAM and PPL1 clusters) and the octopamine cells. If sugar lifts them and bitter does not, a cord could
use the brain's own cells as the signal that something was good, with nobody telling it.

python -m experiments.fable.valor      prints; rates saved in out/fable/sentidos/valor.npz
"""
import numpy as np

from experiments.lazo.world import STEP

from .f01 import G, ready
from .f06 import own
from .f19 import WALK, plugs

ON, END = 1.0, 3.0                                                 # taste starts at 1 s of a 3 s run; hunger, when there is, is on throughout


def run(brain, walk, taste, hungry):
    n = len(G["fly"].type)
    cells = np.r_[walk, taste]
    before, after, along = np.zeros(n), np.zeros(n), []
    for i in range(round(END / STEP)):
        t = i * STEP
        hz = np.r_[np.full(len(walk), 100. if hungry else 0.), np.full(len(taste), 100. if t >= ON else 0.)]
        s = brain.run(STEP * 1e3, cells, hz)
        if .5 <= t < ON:
            before += s
        elif t >= ON + .5:
            after += s
        along.append(s)
    return before / (ON - .5), after / (END - ON - .5), np.array(along, "f4")


if __name__ == "__main__":
    ready([0])
    f = G["fly"]
    tx, types, walk = f.tx, f.type, np.flatnonzero(f.type == WALK)
    groups = {"PAM (reward, dopamine)": np.flatnonzero(np.char.startswith(types, "PAM")), "PPL1 (punishment, dopamine)": np.flatnonzero(np.char.startswith(types, "PPL1")),
              "other dopamine": np.flatnonzero((tx == "dopamine") & ~np.char.startswith(types, "PAM") & ~np.char.startswith(types, "PPL1")),
              "octopamine": np.flatnonzero(tx == "octopamine"), "serotonin": np.flatnonzero(tx == "serotonin"), "output cells": G["dn"]}
    for name in ("dopamine", "octopamine", "serotonin"):           # the modulatory cells that do reach a cord
        groups[f"output-{name}"] = G["dn"][tx[G["dn"]] == name]
    print({k: len(v) for k, v in groups.items()})
    saved = {}
    for arm in ("azucar", "amargo"):
        taste = plugs(arm)[1]
        for hungry in (False, True):
            b, a, along = zip(*[run(own(G["net"][0], 3000 + d), walk, taste, hungry) for d in (1, 2)])
            b, a, along = np.mean(b, 0), np.mean(a, 0), np.mean(along, 0)
            saved[f"{arm}_{int(hungry)}_before"], saved[f"{arm}_{int(hungry)}_after"] = b, a
            print(f"\n{arm} ({len(taste)} taste cells at 100 Hz from 1 s){', hungry' if hungry else ''}: Hz per cell before -> with the taste | cells over 1 Hz before -> with | cells that rise by 2 Hz or more, that fall by 2 Hz or more")
            for k, c in groups.items():
                print(f"  {k:28s} {b[c].mean():6.2f} -> {a[c].mean():6.2f} | {int((b[c] > 1).sum()):4d} -> {int((a[c] > 1).sum()):4d} | {int((a[c] - b[c] >= 2).sum()):4d}, {int((b[c] - a[c] >= 2).sum()):4d}")
            pam = groups["PAM (reward, dopamine)"]
            k = round(.1 / STEP)
            course = along[:, pam].sum(1).reshape(-1, k).sum(1) / .1 / len(pam)
            print("  PAM, Hz per cell in stretches of 0.1 s from 0.5 s:", " ".join(f"{x:.1f}" for x in course[5:20]))
            top = sorted(((a[c].sum() - b[c].sum(), t) for t in np.unique(types[np.r_[pam, groups['PPL1 (punishment, dopamine)']]]) for c in [np.flatnonzero(types == t)]), reverse=True)
            print("  types that change most (summed Hz):", ", ".join(f"{t} {d:+.0f}" for d, t in top[:6]), "...", ", ".join(f"{t} {d:+.0f}" for d, t in top[-3:]))
            mod = np.r_[groups["output-dopamine"], groups["output-octopamine"], groups["output-serotonin"]]
            print("  modulatory output cells, Hz before -> with:", ", ".join(f"{types[c]}({tx[c][:3]},{f.side[c][:1]}) {b[c]:.0f}->{a[c]:.0f}" for c in mod if abs(a[c] - b[c]) >= 2))
    np.savez_compressed("out/fable/sentidos/valor", **saved, **{"g_" + k.split(" ")[0]: v for k, v in groups.items()})
