"""Read only, for the Fable line: with the smell receptors on at 8 Hz on both sides and nothing to see, does the brain as born ask to turn to one side?
The steering cells here have no current of their own (no settle), so nothing evens them."""
import sys
import numpy as np
from experiments.lazo import l02, l55, l68, l129
G = l02.G
G["folder"] = sys.argv[1]
l68.ready()
b, f = G["net"][0], G["fly"]
kind, side = f.type.astype(str), f.side.astype(str)
orn = np.flatnonzero(np.char.startswith(kind, "ORN_"))
steer = l129.steers()
turns = {s: np.flatnonzero(np.isin(kind, l55.TURNS) & (side == s)) for s in ("left", "right")}
dn = {t: {s: np.flatnonzero((kind == t) & (side == s)) for s in ("left", "right")} for t in ("DNa02", "DNa01", "DNb06", "DNa03", "AOTU019", "AOTU025")}
print(f"ORN cells {len(orn)} (left {np.sum(side[orn] == 'left')}, right {np.sum(side[orn] == 'right')}) | steering cells left {len(steer['left'])}, right {len(steer['right'])} | see-saw cells {l55.TURNS}: left {len(turns['left'])}, right {len(turns['right'])}")
SEC, REPS = 4., 5
for name, cells in (("nothing on", orn[:0]), ("ORN both sides at 8 Hz", orn), ("ORN left only", orn[side[orn] == "left"]), ("ORN right only", orn[side[orn] == "right"])):
    rows = []
    for r in range(REPS):
        b.rest()
        b.run(1000., cells, 8.)
        n = b.run(SEC * 1000., cells, 8.) / SEC
        rows.append([n[steer["left"]].mean(), n[steer["right"]].mean(), n[turns["left"]].mean(), n[turns["right"]].mean()]
                    + [n[dn[t][s]].mean() if len(dn[t][s]) else np.nan for t in dn for s in ("left", "right")] + [n.mean(), (n > 0).mean()])
    m, sd = np.mean(rows, 0), np.std(rows, 0)
    print(f"{name:<24} | steering cells, spikes/s left/right: {m[0]:.1f}/{m[1]:.1f} (sd {sd[0]:.1f}/{sd[1]:.1f}; left minus right by run: {' '.join(f'{x[0] - x[1]:+.1f}' for x in rows)})"
          f" | see-saw cells: {m[2]:.1f}/{m[3]:.1f} | " + " | ".join(f"{t} {m[4 + 2 * i]:.1f}/{m[5 + 2 * i]:.1f}" for i, t in enumerate(dn)) + f" | whole brain {m[-2]:.2f} spikes/s, firing {m[-1]:.3f}")
