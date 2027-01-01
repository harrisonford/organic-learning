"""L16: are eight synapses enough to follow the dot in the inverted body? Writes the brains to test; hold.py gives each its clean minute.
The eight: AOTU023 onto the DNb06 of its own side (2) and CB1080 onto the DNg13 of the other side (6), all excitatory."""
from pathlib import Path

import numpy as np

from .which import table

OUT = Path("out/lazo/l16")


def eight(d):
    exc, same = d.mv > 0, d.side == d.pside
    return ((exc & (d.type == "AOTU023") & (d.post == "DNb06") & same).to_numpy(),
            (exc & (d.type == "CB1080") & (d.post == "DNg13") & ~same).to_numpy())


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    d, _, _ = table()
    two, six = eight(d)
    other = np.zeros(len(d), bool)                              # as many onto the same cells, the strongest excitatory ones of any other type
    for post, skip, n in (("DNb06", "AOTU023", 1), ("DNg13", "CB1080", 3)):
        for side in ("left", "right"):
            other[d[(d.post == post) & (d.pside == side) & (d.mv > 0) & (d.type != skip)].nlargest(n, "mv").index] = True
    print("two", two.sum(), "six", six.sum(), "mV", round(float(d.mv[two | six].sum()), 1), "| other", other.sum(), "mV", round(float(d.mv[other].sum()), 1), sorted(set(d.type[other])))
    for name, which, k in [("eight_x10", two | six, 10), ("eight_x5", two | six, 5), ("two_x10", two, 10), ("six_x10", six, 10), ("other_x10", other, 10)]:
        np.savez(OUT / name, m=np.where(which, k, 1.).astype("f4"))
    for s in (21, 22, 23, 26, 27):
        m = np.load(f"out/lazo/l06/constant_0_{s}.npz")["m"]
        np.savez(OUT / f"without_{s}", m=np.where(two | six, 1., m).astype("f4"))
