"""The resting activity of the steering cells is a current of mine. Which cell types of the map excite them on both sides alike, and how strongly? For each type, the sum of its
synapses onto DNa01, DNa02 and DNg13 in mV per spike of every cell of the type, left and right. Nothing runs. python -m experiments.lazo.look_up [how many]"""
import sys

import numpy as np

from . import l02

if __name__ == "__main__":
    l02.ready([0])
    b, f = l02.G["net"][0], l02.G["fly"]
    goal = np.flatnonzero(np.isin(f.type, ("DNa01", "DNa02", "DNg13")))
    at = np.flatnonzero(np.isin(b.dst, goal))
    src = np.searchsorted(b.ptr, at, "right") - 1
    T, inv = np.unique(f.type[src].astype(str), return_inverse=True)
    key = np.searchsorted(goal, b.dst[at])
    W = np.zeros((len(T), len(goal)))
    np.add.at(W, (inv, key), b.w[at])
    names = [f"{f.type[c]}{f.side[c][0].upper()}" for c in goal]
    print("type".ljust(22), "cells", *(n.rjust(8) for n in names))
    even = np.minimum.reduce([W[:, [i for i, n in enumerate(names) if n.startswith(t)]].min(1) for t in ("DNa01", "DNa02")])
    for i in np.argsort(-even)[:int(sys.argv[1]) if len(sys.argv) > 1 else 25]:
        print(T[i].ljust(22), str((f.type == T[i]).sum()).rjust(5), *(f"{x:8.1f}" for x in W[i]))
    print("all excitation", np.where(W > 0, W, 0).sum(0).round(), " all inhibition", np.where(W < 0, W, 0).sum(0).round())
