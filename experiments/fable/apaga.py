"""F13, a cut: the bench of sentidos.py with chosen cells silenced (every contact they make is set to zero in this copy of the brain).
Does the turn away that the escape types ask for pass through those cells? One side of a type fires at 100 Hz; the turn the cords ask is
read whole and cut, in units of what LC10a of one side asks at 20 Hz through the whole brain.

python -m experiments.fable.apaga PVLP141 CORD.npz [CORD.npz ...]      and, as a control, five pairs of central cells drawn by lot among
                                                                       those with as many outgoing contacts as the cut ones (within a tenth)"""
import sys

import numpy as np

from .cordon import FULL
from .f01 import G, ready
from .f06 import own
from .sentidos import WAY, fire

TYPES = ("LPLC2", "LC4", "LPLC1", "LC6", "LC16", "LC15", "LC22", "LC12", "LC9", "LC17", "LC10a", "LC10d")


def asks(brain, f, dn, turn, unit):
    """for each type: the turn towards the firing side each cord asks, mean of the two sides"""
    out = {}
    for t in TYPES:
        row = [[sgn * x / u for x, u in zip(turn(fire(brain, np.flatnonzero((f.type == t) & (f.side == s)), 100., dn, seconds=2.)), unit)] for s, sgn in (("left", 1), ("right", -1))]
        out[t] = np.mean(row, 0)
    return out


if __name__ == "__main__":
    ready([0])
    f, dn = G["fly"], G["dn"]
    sign, net = G["sign"][dn], G["net"][0]
    cut, paths = sys.argv[1], [p for p in sys.argv[2:] if p.endswith(".npz")]
    cords = [np.maximum(np.load(p)["s"], 0) for p in paths]
    turn = lambda r: [float(WAY @ (w @ (r * sign / FULL))) for w in cords]
    whole = own(net, 3001)
    ref = [turn(fire(whole, np.flatnonzero((f.type == "LC10a") & (f.side == s)), 20., dn)) for s in ("left", "right")]
    unit = [(a - b) / 2 for a, b in zip(*ref)]
    base = asks(whole, f, dn, turn, unit)

    def silenced(cells):
        b = own(net, 3001)
        for c in cells:
            b.w[b.ptr[c]:b.ptr[c + 1]] = 0
        return asks(b, f, dn, turn, unit)

    cells = np.flatnonzero(f.type == cut)
    out = np.diff(net.ptr)
    print(f"cut: {cut}, {len(cells)} cells, sides {f.side[cells].tolist()}, transmitter {f.tx[cells].tolist()}, outgoing contacts {out[cells].tolist()}")
    rng = np.random.default_rng(0)
    like = np.flatnonzero((f.kind == "central") & (out > .9 * out[cells].min()) & (out < 1.1 * out[cells].max()) & (f.type != cut))
    runs = [("cut " + cut, silenced(cells))] + [(f"lot {k}", silenced(rng.choice(like, len(cells), replace=False))) for k in range(5)]
    print(f"type   | whole brain, each cord | " + " | ".join(name for name, _ in runs) + "   (what is left of the ask: cut over whole, mean of the cords)")
    for t in TYPES:
        print(f"{t:6s} | {np.round(base[t], 2).tolist()} | " + " | ".join(f"{np.round(r[t], 2).tolist()} {np.mean(r[t]) / np.mean(base[t]):+.2f}" for _, r in runs), flush=True)
