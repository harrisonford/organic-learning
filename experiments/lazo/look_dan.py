"""what fires the dopamine cells of the fly's learning centre in this model? Each sense fires by programme, both sides, 100 Hz, one second, brain alone: the classes of taste cell (as Fable's F19 picks them), the cells of a threat that
grows (LPLC2), the touch pair of F16c, the walking command that F19 uses as hunger, and the eye of this line (LC10a). Read: the dopamine cells that reward a fly (PAM) and those that punish it (PPL1), by type, and the output cells of
the centre. Nothing learns. In the model dopamine is one more excitatory contact; here it is only read.
python -m experiments.lazo.look_dan [Hz]"""
import sys

import numpy as np

from .brain import Fly, Spikes

f = Fly()
kinds, side = f.type.astype(str), f.side.astype(str)
sub, cls = f.cells.cell_sub_class.fillna("").to_numpy(str), f.cells.cell_class.fillna("").to_numpy(str)
hz = float(sys.argv[1]) if len(sys.argv) > 1 else 100.
b = Spikes(f.graph(0), 1)
taste = [(f"taste: {s}", np.flatnonzero((cls == "gustatory") & (sub == s))) for s in sorted(set(sub[cls == "gustatory"])) if ((cls == "gustatory") & (sub == s)).sum() >= 10]
others = [(t, np.flatnonzero(kinds == t)) for t in ("LPLC2", "LC4", "AN_multi_63", "CL210", "LC10a")]
pam, ppl = np.flatnonzero(np.char.startswith(kinds, "PAM")), np.flatnonzero(np.char.startswith(kinds, "PPL1"))
print(f"{len(pam)} PAM cells, {len(ppl)} PPL1 cells; at rest nothing fires")
for name, c in [("nothing", np.zeros(0, int))] + taste + others:
    b.rest()
    b.run(200, c, np.full(len(c), hz))
    n = b.run(1000, c, np.full(len(c), hz))

    def top(ix, k=5):
        u = sorted(set(kinds[ix]), key=lambda t: -n[ix][kinds[ix] == t].mean())[:k]
        return " ".join(f"{t} {n[ix][kinds[ix] == t].mean():.0f}" for t in u if n[ix][kinds[ix] == t].mean() >= 1)
    print(f"{name:<26} {len(c):>3} cells | PAM: {int((n[pam] >= 5).sum())} of {len(pam)} fire, mean {n[pam].mean():.1f} Hz [{top(pam)}] | PPL1: {int((n[ppl] >= 5).sum())} of {len(ppl)}, mean {n[ppl].mean():.1f} Hz [{top(ppl)}] | MBON "
          + " ".join(f"{q} {n[kinds == q].mean():.0f}" for q in ("MBON27", "MBON32", "MBON35")), flush=True)
