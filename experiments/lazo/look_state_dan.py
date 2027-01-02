"""A look after L149: does a state fire the dopamine cells of the learning centre by itself? In the model dopamine is one more excitatory contact, so a state that reaches a dopamine cell
teaches without a prize. Each state fires by programme on both sides at 100 Hz for a second, brain alone: hunger (CL210), the arousal cells (pC1d with pC1e), their siblings (pC1a with pC1c).
Read: the Hz of the prize cells of L137 to L150 (PAM01) by side, how many of the other reward cells (PAM) and punishment cells (PPL1) fire at 5 Hz or more, who they are and how many
contacts each makes on the output cells that steer, and the Hz of those output cells.
python -m experiments.lazo.look_state_dan [Hz]"""
import sys

import numpy as np

from .brain import Fly, Spikes
from .centre import UNIT

f = Fly()
kinds, side = f.type.astype(str), f.side.astype(str)
hz = float(sys.argv[1]) if len(sys.argv) > 1 else 100.
b = Spikes(f.graph(0), 1)
pam, ppl = np.flatnonzero(np.char.startswith(kinds, "PAM")), np.flatnonzero(np.char.startswith(kinds, "PPL1"))
for name, types in (("nothing", ()), ("hunger", ("CL210",)), ("arousal", ("pC1d", "pC1e")), ("siblings", ("pC1a", "pC1c"))):
    c = np.flatnonzero(np.isin(kinds, types))
    b.rest()
    b.run(200, c, np.full(len(c), hz))
    n = b.run(1000, c, np.full(len(c), hz))
    top = sorted(set(kinds[pam]), key=lambda t: -n[pam][kinds[pam] == t].mean())[:4]
    print(f"{name:<9} {len(c)} cells | PAM01 left {n[(kinds == 'PAM01') & (side == 'left')].mean():.1f} Hz, right {n[(kinds == 'PAM01') & (side == 'right')].mean():.1f} | "
          f"PAM cells at 5 Hz or more: {int((n[pam] >= 5).sum())} of {len(pam)} [{' '.join(f'{t} {n[pam][kinds[pam] == t].mean():.0f}' for t in top if n[pam][kinds[pam] == t].mean() >= 1)}] | "
          f"PPL1: {int((n[ppl] >= 5).sum())} of {len(ppl)} | " + " ".join(f"{q} L {n[(kinds == q) & (side == 'left')].mean():.0f} R {n[(kinds == q) & (side == 'right')].mean():.0f}" for q in ("MBON27", "MBON32", "MBON35")), flush=True)
    for c in np.r_[pam, ppl][n[np.r_[pam, ppl]] >= 5]:             # who they are, and how many contacts each makes on the three output cells that steer
        i = np.arange(b.ptr[c], b.ptr[c + 1])
        on = {q: round(float(np.abs(b.w[i[kinds[b.dst[i]] == q]]).sum() / UNIT)) for q in ("MBON27", "MBON32", "MBON35")}
        print(f"    {kinds[c]} {side[c]} {n[c]:.0f} Hz | contacts on " + ", ".join(f"{q} {v}" for q, v in on.items()), flush=True)
