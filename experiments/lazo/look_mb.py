"""the fly's own learning centre in the robot (the mushroom body). Its cells that see (KCg-d) hear the eye of their own side, and some of its output cells go straight to the cells that steer (count: mb_count.py). Nothing learns here.
The KCg-d of one side fire by programme for a second, nothing to see, in the robot of L122 and L129 (the cord that knows the inverted body, the 45 output cells awake): deg turned toward the lit side, half of left minus right.
born       every contact as in the map
punished   the contacts of the KCg-d onto MBON32, MBON35, MBON20 and MBON33 (compartments whose dopamine cells are PPL1, punishment) at zero, as if learning had gone to the end
rewarded   those onto MBON27 and MBON26 (dopamine cells PAM, reward) at zero
other      control: those onto every other MBON at zero
brake      those onto MBON11 at zero: the output cell on which the pain lines of the body drop their dopamine (L135); in the fly it brakes other output cells and learning to avoid weakens it (Perisse et al. 2016, https://doi.org/10.1016/j.neuron.2016.04.034)
In the fly, dopamine that comes with a stimulus weakens what the cells of that stimulus say to the output cells of its compartment (Hige et al. 2015, https://doi.org/10.1016/j.neuron.2015.11.003).
THING=aMe12+MTe32+MTe30: instead of the Kenyon cells, the fly's own visual cells of those types fire (one side, 100 Hz), and the Kenyon cells answer what they answer.
python -m experiments.lazo.look_mb FOLDER_OF_F03_LIVES SEEDS [share of the KCg-d that fire] [arms]"""
import multiprocessing as mp
import os
import sys

import numpy as np

from . import l02, l55, l68, l88, l98, l123, l129
from .learn import Plastic
from .world import STEP

G = l02.G
THING = os.environ.get("THING", "")
ARMS = dict(born=(), brake=("MBON11",), punished=("MBON32", "MBON35", "MBON20", "MBON33"), rewarded=("MBON27", "MBON26"), both=("MBON32", "MBON35", "MBON20", "MBON33", "MBON27", "MBON26"))


def life(job):
    seed, arm = job
    f, rider, out = G["fly"], l123.Rider(seed, True), []
    l129.awake(seed, l88.RATE)
    b = G["net"][0].twin(7700 + seed)
    p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
    kc, mb = np.flatnonzero(f.type == "KCg-d"), np.flatnonzero(np.isin(f.type, ARMS.get(arm, ())))
    if arm == "other":
        mb = np.flatnonzero(np.char.startswith(f.type.astype(str), "MBON") & ~np.isin(f.type, ARMS["both"]))
    for c in kc:
        i = np.arange(b.ptr[c], b.ptr[c + 1])
        b.w[i[np.isin(b.dst[i], mb)]] = 0
    a, z, rng, fired = round(.4 / STEP), round(1.4 / STEP), np.random.default_rng(seed), {}
    watch = [(t, s, np.flatnonzero((f.type == t) & (f.side == s))) for t in ("KCg-d", "MBON27", "MBON32", "MBON35", "DNa03", "DNa02", "DNa13", "DNg13") for s in ("left", "right")]
    for k in range(3):
        g = []
        for s in ("left", "right"):
            c = kc[f.side[kc] == s]
            c = np.sort(rng.choice(c, round(SHARE * len(c)), replace=False))
            if THING:
                c = np.flatnonzero(np.isin(f.type, THING.split("+")) & (f.side == s))
            b.rest()
            run, log = b.run, []
            b.run = lambda *q, **w: (log.append(run(*q, **w)), log[-1])[1]
            x = rider.ride(b, np.zeros(z), 0., p.goal, l55.REST, lit=(c, a, z), hide=True)[0]
            b.run = run
            n = np.mean(log[a + 5:], 0) / STEP
            for t, q, ix in watch:
                fired.setdefault((t, "same" if q == s else "other"), []).append(n[ix].mean())
            g.append(x[-1] - x[a - 1])
        out.append((g[0] - g[1]) / 2)
    return seed, arm, out, {k: np.mean(v) for k, v in fired.items()}


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    G["folder"], seeds, SHARE = sys.argv[1], [int(x) for x in sys.argv[2].split(",")], float(sys.argv[3]) if len(sys.argv) > 3 else 1.
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 2)), maxtasksperchild=1) as pool:
        for seed, arm, out, fired in pool.imap_unordered(life, [(s, a) for s in seeds for a in (sys.argv[4].split(",") if len(sys.argv) > 4 else ("born", "punished", "rewarded", "other"))], chunksize=1):
            print(f"{arm:<9} cord {seed} | toward the lit side {np.round(out)} mean {np.mean(out):+.0f} deg | Hz same/other side:", " ".join(f"{t} {fired[t, 'same']:.0f}/{fired[t, 'other']:.0f}" for t in ("KCg-d", "MBON27", "MBON32", "MBON35", "DNa03", "DNa02", "DNa13", "DNg13")), flush=True)
