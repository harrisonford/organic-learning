"""L80: the left AOTU025 complains earlier and louder than the right one. In the map both get the same excitation (1253 and 1258 mV per spike of all their inputs) and the right one
27 % more inhibition (519 and 407), mostly from AOTU041 and LT52. Is that the reason? Each is given the other's inhibition and measured again, brain as born, body held.
look.sh -m experiments.lazo.look_even"""
import multiprocessing as mp

import numpy as np

from . import l02
from .look_brake import place

AT = 50, 60, 75, 90, 110

if __name__ == "__main__":
    l02.ready([0])
    b, f = l02.G["net"][0], l02.G["fly"]
    left, right = (int(np.flatnonzero((f.type == "AOTU025") & (f.side == s))[0]) for s in ("left", "right"))
    born, held = b.w, lambda c: float(born[(b.dst == c) & (born < 0)].sum())
    for name, cell, k in (("as the map", right, 1.), ("right with the left's", right, held(left) / held(right)), ("left with the right's", left, held(right) / held(left))):
        b.w = born.copy()
        b.w[(b.dst == cell) & (born < 0)] *= k
        with mp.get_context("fork").Pool(4) as pool:
            hz = {a: r[[left, right]].round(1) for a, r in pool.imap(place, [s * a for a in AT for s in (-1, 1)], chunksize=1)}
        print(f"{name:<22} x{k:.2f}  at {AT} deg, Hz: left cell {[float(hz[a][0]) for a in AT]}  right cell {[float(hz[-a][1]) for a in AT]}", flush=True)
