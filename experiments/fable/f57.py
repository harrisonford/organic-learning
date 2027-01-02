"""F57 · The fly's own knob. Everything one cell type says, multiplied by hand in the brain (AOTU019, the fine path from LC10a to the
turning cells, whose gain rises with arousal in the fly: Collie et al. 2025), on cords already grown. Nothing learns.

The runners are F49's follow and F19f's hunt, with the brain's own copy of the map changed after it is made.

python -m experiments.fable.f57 sigue NAME TYPE BY "SEEDS eye=LC10a source=f22" ...            results in out/fable/f19/f49_NAME
python -m experiments.fable.f57 caza NAME FROM TYPE BY "azucar libre SEEDS world=1" ...         results in out/fable/f19/NAME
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


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    ready([0])
    if sys.argv[1] == "sigue":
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
