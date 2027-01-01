"""L98: the four-body life of L80 with cells of the see-saw that tire as the motor neurons of the fly larva do (the sodium pump, look_pump; L97 says how strong and what is a guess).
From birth and all life long, in every body. All the rest is L80, which is its control. The exams are those of L80: nobody searches there, so the pump has nothing to do.
soft, examsoft: the same life with no pump and a see-saw always lit with 8 mV instead of 14, as soft as the tired one (L97). Is there anything in tiring beyond searching softer?
steady, examsteady (L99): soft, and it never changes. Nothing tells the see-saw how it is going; the formula of L44 that lit it more as the target slipped away is out.
python -m experiments.lazo.l98 own|exam|soft|examsoft|steady|examsteady SEEDS [seconds per stage]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

from . import l55, l65, l68, l73, l80
from .l97 import PUMP
from .look_pump import Pumped


class Tires(Pumped):
    pump = PUMP


def setup(arm="own"):
    """before the fork: l65.rule turns every brain into an l65.Lit"""
    l80.setup()
    if arm.endswith(("soft", "steady")):
        l55.LIT, l73.OUT = 8., Path("out/lazo/l98soft" if arm.endswith("soft") else "out/lazo/l99")
        if arm.endswith("steady"):
            rule = l65.rule
            l65.rule = lambda base, seed, eta, _, m=None: rule(base, seed, eta, "turns", m)     # lit the same all along, as in L82
    else:
        l65.Lit, l73.OUT = Tires, Path("out/lazo/l98")
    l73.OUT.mkdir(parents=True, exist_ok=True)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, seconds = time.time(), sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 600
    l68.ready()
    setup(arm)
    if seconds != 600:
        l73.OUT = Path("out/lazo/l98_short")
        l73.OUT.mkdir(parents=True, exist_ok=True)
    arm, label = "exam" if arm.startswith("exam") else "own", arm
    jobs = [(arm, int(s), "six", seconds) for s in sys.argv[2].split(",")]
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, *r in pool.imap_unordered(l73.exam if arm == "exam" else l73.life, jobs, chunksize=1):
            print(f"{label} life {seed}" + (f"  exam without pull, first, second: born {r[0][0]}" if len(r) == 1 else ""))
            for k, name in enumerate(l73.STAGES):
                print(f"    {name:<10} " + (f"exam {r[0][k + 1]}" if len(r) == 1 else f"in front by fifths {r[0][k]}  attempts {r[1][k]}"), flush=True)
    print(round(time.time() - t), "s")
