"""L73: why does the lit see-saw take half of the turn the brain learned? Either it taxes both sides, or its cells also hear where the target is and push the way a fly in its
own body would, against what was learned in the inverted one; no rule touches the synapses onto them. Brains left by a stage of L73 with the pull of that stage, nothing learns,
path outside the exams. dark: cells unlit. lit: as in life. deaf: lit, but they hear only each other. Also how much more the cells of the eye's side fire (Hz, with the sign
of the eye that sees more, from LC10a). An arm may carry another resting current for the steering cells, lit:15 (9 mV in life, awake: those of L80), and with an x in front, xlit:15, the synapses
the brain had before that stage. FROM=l80: the lives of L80. look.sh -m experiments.lazo.look_deaf SEEDS [seconds] [stage 1,2] [arms]"""
import multiprocessing as mp
import os
import sys
import time

import numpy as np

from . import l02, l35, l55, l65, l68, l80
from .l45 import Hurt
from .l73 import pulls
from .learn import Plastic
from .look_held import PATH
from .world import STEP

G = l02.G


def deafen(b, cells):
    """takes away every synapse onto these cells that does not come from one of them"""
    at = np.flatnonzero(np.isin(b.dst, cells))
    at = at[~np.isin(np.searchsorted(b.ptr, at, "right") - 1, cells)]
    b.w[at] = 0
    return len(at)


def go(job):
    seed, stage, arm, seconds = job
    arm, _, rest = arm.partition(":")
    if rest == "awake":
        l80.setup()
    elif rest:
        l55.REST = float(rest)
    before = arm.startswith("x")
    arm = arm.lstrip("x")
    l35.Rover, Hurt.pull = Hurt, pulls(seed)[stage]
    with np.load(f"out/lazo/{os.environ.get('FROM', 'l73')}/six_own_{seed}.npz") as z:
        m = z["m"][stage - before]
    p = Plastic(G["net"][0].twin(300 + PATH), G["read"], G["lc"], 0., 1, learn=False)
    p.put(m)
    b, f, log = p.b, G["fly"], []
    six, lc = np.flatnonzero(np.isin(f.type, ("CB0757", "LAL124"))), G["lc"]
    if arm != "dark":
        b.__class__ = l65.Lit
        b.light(seed)
    if arm == "deaf":
        deafen(b, six)
    run = b.run

    def seen(*a, **k):
        n = run(*a, **k)
        log.append([n[c][f.side[c] == s].mean() / STEP for c in (six, lc) for s in ("left", "right")])
        return n
    b.run = seen
    err = l35.ride(b, PATH, seconds, -1, l65.Rest(p))[0]
    own = np.diff(np.unwrap(np.radians(l02.path(PATH, seconds)[:len(err)] - err))) * 180 / np.pi / STEP - Hurt.pull
    x = np.array(log)[250:]
    eye = np.convolve(x[:, 2] - x[:, 3], np.ones(10) / 10, "same")
    return job, [float((np.abs(err[250:]) < 60).mean()), float(own[250:].mean() * -np.sign(Hurt.pull)), float(x[:, :2].mean()), float(((x[:, 0] - x[:, 1]) * np.sign(eye)).mean())]


if __name__ == "__main__":
    t, seconds, A = time.time(), float(sys.argv[2]) if len(sys.argv) > 2 else 15, {}
    stages, arms = [[int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else [1]][0], sys.argv[4].split(",") if len(sys.argv) > 4 else ["dark", "lit", "deaf"]
    l68.ready()
    seeds = [int(s) for s in sys.argv[1].split(",")]
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 5)), maxtasksperchild=1) as q:
        for (s, k, arm, _), r in q.imap(go, [(s, k, a, seconds) for k in stages for a in arms for s in seeds], chunksize=1):
            A.setdefault((k, arm), []).append(r)
            if len(A[k, arm]) == len(seeds):
                x = np.array(A[k, arm])
                print(f"stage {k + 1} {arm:<7} in front {x[:, 0].mean():.2f} {x[:, 0].round(2).tolist()}  turn against the pull {x[:, 1].mean():.0f} of 180 {x[:, 1].round().tolist()}"
                      f"  six cells {x[:, 2].mean():.1f} Hz, side of the eye {x[:, 3].mean():+.1f}", flush=True)
    print(round(time.time() - t), "s")
