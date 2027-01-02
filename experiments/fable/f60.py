"""F60 · A brain that is not silent: the senses fire at rest.

The model's cells fire only when driven, so a sated robot's brain is almost silent (F57: two output cells firing per step) and a brake
of the fly has nothing to brake. In the fly the olfactory receptor neurons fire by themselves with no odour, each class at its own
rate, and that keeps the cells after them active (sources in docs/loops/fable/F60.md). Here every olfactory receptor neuron of the map
fires at REST Hz all the time, on both sides alike. No other cell is chosen. Everything else is the wiring.

python -m experiments.fable.f60 reposo                       what the output cells do with the nose at rest and nothing else (prints)
python -m experiments.fable.f60 banco "rest 60 1" ...        the open loop of F45 with arms rest (sated) and hungry_rest; traces in out/fable/sentidos/f60
python -m experiments.fable.f60 tabla [knob=AOTU019x3]
python -m experiments.fable.f60 sigue NAME "SEEDS eye=LC10a source=f22 [gain= hz=]" ...          F49's follow with the nose at rest; out/fable/f19/f49_NAME
python -m experiments.fable.f60 caza NAME FROM "azucar libre SEEDS world=1" ...                   F19f's hunt with the nose at rest; out/fable/f19/NAME
Add knob=AOTU019x3 as the first word after the mode to multiply what that type says as well (F57).
"""
import os
import sys
from pathlib import Path

import numpy as np

from . import f19_caza, f45_banco, f49
from .cordon import FULL
from .f01 import G, ready
from .f06 import own
from .f57 import knob
from .sentidos import WAY

REST = 8.          # Hz: "On average, a Drosophila ORN fires 8 spikes/s in the absence of an odor" (Wilson 2013, doi 10.1146/annurev-neuro-062111-150533)


class Rest:
    """a brain whose nose fires by itself: these cells at this rate, added to whatever the runner drives"""

    def __init__(self, brain, cells, hz):
        self.brain, self.cells, self.hz = brain, np.asarray(cells, "i4"), np.full(len(cells), hz, "f4")

    def run(self, ms, cells=(), hz=(), **more):
        cells = np.asarray(cells, "i4")
        hz = np.broadcast_to(np.asarray(hz, "f4"), len(cells))
        return self.brain.run(ms, np.r_[cells, self.cells], np.r_[hz, self.hz], **more)

    def __getattr__(self, k):
        return getattr(self.brain, k)


def nose():
    f = G["fly"]
    return np.flatnonzero(np.char.startswith(f.type.astype(str), "ORN_"))


def alive(make=own, hz=REST):
    return lambda net, seed: Rest(make(net, seed), nose(), hz)


def rest(seconds=4.):
    """the nose at rest and nothing else: what the output cells do, and what the seven cords of F22 ask of their units"""
    f, dn, brain = G["fly"], G["dn"], G["net"][0]
    sign = G["sign"][dn]
    cords = [np.maximum(0, np.load(f"out/fable/f19/f22/azucar_libre_{s}.npz")["s"]).sum(0) for s in range(91, 98)]
    pn = np.flatnonzero(f.cells.cell_class.fillna("").to_numpy(str) == "ALPN")      # the cells the nose talks to first: measured at rest, 1 to 5 spikes/s
    print(f"olfactory receptor neurons: {len(nose())}, {len(set(f.type[nose()]))} classes; projection neurons {len(pn)}")
    for hz in (0., REST / 2, REST, 2 * REST):
        brain.rest()
        brain.run(1000., nose(), hz)                               # a second to settle
        n = brain.run(seconds * 1e3, nose(), hz) / seconds
        d = n[dn]
        ask = [w @ (d * sign / FULL) for w in cords]
        side = f.side[dn]
        print(f"nose at {hz:4.1f} Hz | cells firing in the brain {int((n > 0).sum()):6d} | output cells at 2 Hz or more {int((d >= 2).sum()):4d} (left {int(((d >= 2) & (side == 'left')).sum())}, right {int(((d >= 2) & (side == 'right')).sum())}), "
              f"{d.sum():7.0f} spikes/s in all | projection neurons {n[pn].mean():5.1f} Hz on average, {float((n[pn] > 0).mean()):.2f} of them firing | cords ask to turn {' '.join(f'{float(WAY @ a):+.2f}' for a in ask)} | to advance {' '.join(f'{float(a[[0, 2]].sum() - a[[1, 3]].sum()):+.2f}' for a in ask)}", flush=True)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    mode, args = sys.argv[1], sys.argv[2:]
    make = own
    if args and args[0].startswith("knob="):
        t, by = args[0][5:].split("x")
        make, args = knob(t, float(by)), args[1:]
    where = Path("out/fable/sentidos/f60" if make is own else "out/fable/sentidos/f60_perilla")
    if mode == "tabla":
        f45_banco.DIR = where
        f45_banco.ARMS = ("sated", "hungry", "rest", "hungry_rest")
        f45_banco.table()
        sys.exit()
    ready([0])
    if mode == "reposo":
        rest()
    elif mode == "banco":
        old = f45_banco.brain_of

        def brain_of(arm, draw):                                   # the arms of F45, and each with the nose at rest
            b, hz = old(arm.replace("_rest", "").replace("rest", "sated"), draw)
            return (Rest(b, nose(), REST) if "rest" in arm else b), hz

        f45_banco.brain_of, f45_banco.own, f45_banco.DIR = brain_of, make, where
        for spec in args:
            arm, speed, draw = spec.split()
            f45_banco.run(arm, float(speed), int(draw))
    elif mode == "sigue":
        f49.own = alive(make)
        for spec in args[1:]:
            seeds, *rest_ = spec.split()
            opt = {k: (v if k in ("eye", "mute", "source", "arm") else float(v)) for k, v in (x.split("=") for x in rest_)}
            for s in seeds.split(","):
                f49.follow(dict(name=args[0], seed=int(s)) | opt)
    elif mode == "caza":
        f19_caza.own = alive(make)
        for spec in args[2:]:
            arm, bod, seeds, *rest_ = spec.split()
            for s in seeds.split(","):
                f19_caza.show(f19_caza.hunt({"name": args[0], "from": args[1], "arm": arm, "body": bod, "seed": int(s)} | {k: float(v) for k, v in (x.split("=") for x in rest_)}))
