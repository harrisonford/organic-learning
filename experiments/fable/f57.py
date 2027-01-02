"""F57 · The fly's own knob. Everything one cell type says, multiplied by hand in the brain (AOTU019, the fine path from LC10a to the
turning cells, whose gain rises with arousal in the fly: Collie et al. 2025), on cords already grown. Nothing learns.

The runners are F49's follow and F19f's hunt, with the brain's own copy of the map changed after it is made.

python -m experiments.fable.f57 sigue NAME TYPE BY "SEEDS eye=LC10a source=f22" ...            results in out/fable/f19/f49_NAME
python -m experiments.fable.f57 caza NAME FROM TYPE BY "azucar libre SEEDS world=1" ...         results in out/fable/f19/NAME
python -m experiments.fable.f57 banco                                                           prints
"""
import os
import sys

import numpy as np

from . import f19_caza, f49
from .f01 import G, ready
from .f06 import own


def knob(types, by):
    def make(net, seed):
        brain, f = own(net, seed), G["fly"]
        cells = np.flatnonzero(np.isin(f.type, types.split("+")))
        brain.w[np.concatenate([np.arange(net.ptr[i], net.ptr[i + 1]) for i in cells])] *= by      # every contact these cells make
        return brain
    return make


def bench(seed=91, seconds=30.):
    """Looked at after the result, no prediction: the robot held still and sated, the ball going round at 60 deg/s. What the two paths
    and the descending cells fire, and what the cord asks, with the usual eye and with it doubled, with and without the knob."""
    from experiments.lazo.world import STEP, Motion
    from .f09 import Late
    from .f17 import body
    from .f19 import OUT
    from .f26 import FAR
    from .sentidos import WAY
    f, dn, net, lc = G["fly"], G["dn"], G["net"][0], G["lc"]
    s = np.load(OUT / "f22" / f"azucar_libre_{seed}.npz")["s"]
    read = {t: np.flatnonzero(f.type == t) for t in ("AOTU019", "AOTU025")}
    for gain in (100., 200.):
        for by in (1., 3.):
            b, brain = body("libre"), knob("AOTU019", by)(net, 3000 + seed)
            cord = Late(len(dn), b.units, G["sign"][dn], 3000 + seed, .5, tuple(range(1, len(s) + 1)))
            cord.s[:] = s
            eye, rover, fired, ask = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), b.model.body("rover").id, [], []
            for i in range(round(seconds / STEP)):
                pos, a = b.d.xpos[rover][:2].copy(), 60. * i * STEP
                at = pos + FAR * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
                b.d.mocap_pos[0] = [at[0], at[1], .17]
                n = brain.run(STEP * 1e3, lc, eye(b.look()) * gain)
                ask.append(float(cord.step(n[dn], False, False, None, True) @ WAY))
                fired.append(np.r_[n[read["AOTU019"]], n[read["AOTU025"]], n[dn].sum(), (n[dn] > 0).sum()])
                b.act(np.zeros(b.units))
            fired, ask = np.array(fired), np.array(ask)
            print(f"eye x{gain / 100:g}, AOTU019 x{by:g} | Hz of AOTU019 {fired[:, 0].mean() / STEP:5.1f} {fired[:, 1].mean() / STEP:5.1f}, of AOTU025 {fired[:, 2].mean() / STEP:5.1f} {fired[:, 3].mean() / STEP:5.1f} | "
                  f"descending cells: {fired[:, 4].mean() / STEP:6.0f} spikes/s in all, {fired[:, 5].mean():4.1f} cells firing per step | the cord asks to turn, mean size {np.abs(ask).mean():.3f}", flush=True)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    ready([0])
    if sys.argv[1] == "banco":
        bench()
    elif sys.argv[1] == "sigue":
        f49.own = knob(sys.argv[3], float(sys.argv[4]))
        for spec in sys.argv[5:]:
            seeds, *rest = spec.split()
            opt = {k: (v if k in ("eye", "mute", "source", "arm") else float(v)) for k, v in (x.split("=") for x in rest)}
            for s in seeds.split(","):
                f49.follow(dict(name=sys.argv[2], seed=int(s)) | opt)
    else:
        f19_caza.own = knob(sys.argv[4], float(sys.argv[5]))
        for spec in sys.argv[6:]:
            arm, bod, seeds, *rest = spec.split()
            for s in seeds.split(","):
                f19_caza.show(f19_caza.hunt({"name": sys.argv[2], "from": sys.argv[3], "arm": arm, "body": bod, "seed": int(s)} | {k: float(v) for k, v in (x.split("=") for x in rest)}))
