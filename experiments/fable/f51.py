"""F51 · The eye with the surround LC10a cells have (ojo.Small): hunts and ball-following of cords already grown with the given eye.
Nothing learns. The runners are F19f's hunt and F49's follow, with the eye swapped.

python -m experiments.fable.f51 caza NAME FROM "ARM BODY SEEDS [see=2 world=1]" ...      results in out/fable/f19/NAME
python -m experiments.fable.f51 sigue NAME "SEEDS eye=LC10a [gain=200 hz=100]" ...        results in out/fable/f19/f49_NAME
"""
import os
import sys

from . import f19_caza, f49
from .f01 import ready
from .ojo import Small

if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    f19_caza.Motion = f49.Motion = Small
    ready([0])
    if sys.argv[1] == "caza":
        for spec in sys.argv[4:]:
            arm, bod, seeds, *rest = spec.split()
            for s in seeds.split(","):
                f19_caza.show(f19_caza.hunt({"name": sys.argv[2], "from": sys.argv[3], "arm": arm, "body": bod, "seed": int(s)} | {k: float(v) for k, v in (x.split("=") for x in rest)}))
    else:
        for spec in sys.argv[3:]:
            seeds, *rest = spec.split()
            opt = {k: (v if k in ("eye", "mute", "source", "arm") else float(v)) for k, v in (x.split("=") for x in rest)}
            for s in seeds.split(","):
                f49.follow(dict(name=sys.argv[2], seed=int(s)) | opt)
