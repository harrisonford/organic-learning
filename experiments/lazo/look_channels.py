"""A look: can a thing reach the learning centre through the fly's own eye, one step before the Kenyon cells? The cells of the eye that bring most to the seeing Kenyon cells (KCg-d; look_eyeside.py)
are fired by programme, one type and one side at a time, a second at 100 Hz, robot with nothing to see. How many Kenyon cells of each side answer (5 Hz or more), the Hz of the output cells of each side,
and the deg the robot turns (+ = to the left). Then two groups of types as two "things": how many Kenyon cells they share, and what those Kenyon cells do when the programme fires them
directly at the rate given, as the plug of L136 fires its fifth.
python -m experiments.lazo.look_channels FOLDER_OF_F03_LIVES [cord] [Hz]"""
import os
import sys

import numpy as np

from . import l02, l68, l88, l98, l123, l129
from .l136 import SIDES, show
from .learn import Plastic
from .world import STEP

G = l02.G
TYPES, READ = ("aMe12", "MTe32", "MTe30", "LTe25", "aMe20", "MTe40", "LTe16", "LTe02", "MTe38"), ("MBON27", "MBON32", "MBON35")
THINGS = dict(A=("aMe12", "MTe30", "LTe25"), B=("MTe32", "aMe20", "MTe40"))

if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    G["folder"] = sys.argv[1]
    seed, rate = int(sys.argv[2]) if len(sys.argv) > 2 else 21, float(sys.argv[3]) if len(sys.argv) > 3 else 100.
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    f, rider = G["fly"], l123.Rider(seed, True)
    kinds, side = f.type.astype(str), f.side.astype(str)
    l129.awake(seed, l88.RATE)
    b = G["net"][0].twin(7700 + seed)
    p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
    kc = np.flatnonzero(kinds == "KCg-d")
    watch = [np.array([c]) for c in kc] + [np.flatnonzero((kinds == t) & (side == s)) for t in READ for s in SIDES]
    a, z, lit = round(.4 / STEP), round(1.4 / STEP), {}
    if rate != 100.:
        run = b.run
        b.run = lambda ms, c=(), hz=(), *q, **w: run(ms, c, np.where(np.asarray(hz) == 100., rate, hz), *q, **w)       # show() fires at 100 Hz; the eye sees nothing here, so nothing else is at 100

    def look(name, cells):
        b.rest()
        x, log = show(b, rider, p, [(cells, a, z)], z, watch=watch)
        hz = log[a + 5:].mean(0)
        on = hz[:len(kc)] >= 5.
        lit[name] = set(kc[on])
        out = " ".join(f"{t} L {hz[len(kc) + 2 * i]:.0f} R {hz[len(kc) + 2 * i + 1]:.0f}" for i, t in enumerate(READ))
        print(f"{name:<14} {len(cells):>4} cells | Kenyon cells that answer: left {int(on[side[kc] == 'left'].sum())} right {int(on[side[kc] == 'right'].sum())} (their mean {hz[:len(kc)][on].mean() if on.any() else 0:.0f} Hz) | "
              f"{out} | turns {x[-1] - x[a - 1]:+.0f} deg", flush=True)

    look("nothing", np.zeros(0, int))
    for t in TYPES:
        for s in SIDES:
            look(f"{t} {s}", np.flatnonzero((kinds == t) & (side == s)))
    for name, types in THINGS.items():
        for s in SIDES:
            look(f"thing {name} {s}", np.flatnonzero(np.isin(kinds, types) & (side == s)))
    for s in SIDES:
        x, y = lit[f"thing A {s}"], lit[f"thing B {s}"]
        print(f"on the {s}: thing A lights {len(x)} Kenyon cells, thing B {len(y)}, both {len(x & y)}")
    own = {k: np.sort(list(v)) for k, v in lit.items() if k.startswith("thing")}
    rng = np.random.default_rng(136 + seed)
    fifth = {s: np.sort(rng.permutation(kc[side[kc] == s])[:round(.2 * (side[kc] == s).sum())]) for s in SIDES}       # thing A of L136, the plug so far
    print("the Kenyon cells each thing lights through the eye, now fired by programme as the plug of L136 does (and that plug beside them), three times each:")
    for name, cells in [(f"{k}, its own", v) for k, v in own.items()] + [(f"a fifth, {s}", fifth[s]) for s in SIDES]:
        for _ in range(3):
            look(name, cells)
