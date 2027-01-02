"""A count on short lives: how loud is each teacher in the rule's own units? The cell rule keeps the fluctuation that a better signal follows, and "better" is the signal less its usual value
over 1 s. Three signals have been the teacher: the programme's number (L161, L163), the firing of the two TuTuAa times .002 (L169) and the brake each cell receives times l170.UNIT (L170). In
L170's control, where there is nothing to learn, the numbers moved several mV hearing the brake and under 1 mV hearing the programme's number. Here two minutes of L161's lives `late` (a dot
alone, the cord's pull, wheels .3 s late) and `pull` (no lag), the cells learning from their brake as in L170's control, and at every step the three signals are kept. Read: the spread of
"better" for each, and how alike they are.
python -m experiments.lazo.look_loud FOLDER_OF_F03_LIVES [arms] [cords] [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l98, l129, l161, l169, l170
from .l161 import KINDS
from .learn import USUAL
from .look_ownbrake import SIDES, inputs
from .world import STEP

G, OUT, SECONDS = l02.G, Path("out/lazo/look_loud"), 120.


class Loud(l170.Own):
    """l170.Own hearing its brake, and it keeps what the other two teachers would have said"""
    def __init__(self, who, seed, eta, tell):
        super().__init__(who, seed, eta, "brake")
        self.tell, self.tutu, self.kept = tell, 0., []

    def hear(self, n):
        super().hear(n)
        self.tutu += (n[self.tell].sum() / STEP - self.tutu) * STEP / l169.TAU
        self.kept.append(np.r_[np.nan, self.tutu * l169.UNIT, self.heard * self.unit])      # the programme's number is put in by the robot


class Watched(l170.Heard):
    def step(self, at, cells, rule=None, learn=False):
        err = super().step(at, cells, rule, learn)
        if learn:
            cells.kept[-1][0] = self.eye.near.seen
        return err


def better(x):
    """what the rule calls better: the signal less its usual value (a running mean over USUAL s), step by step"""
    out, usual = np.zeros_like(x), np.zeros(x.shape[1:])
    for i, v in enumerate(x):
        out[i] = v - usual
        usual = usual + out[i] * STEP / USUAL["attempt"]
    return out


def life(job):
    arm, seed, seconds = job
    tell, made = np.flatnonzero(np.isin(G["fly"].type, l169.TELL["tutu"])), []
    l161.Cells = lambda who, seed, eta: made.append(Loud(who, seed, eta, tell)) or made[0]      # in this process only
    l161.Celled, l161.OUT, l161.ARMS = Watched, OUT, {arm: l161.ARMS[arm]}
    l161.life(job)
    np.save(OUT / f"{arm}_{seed}_kept.npy", np.array(made[0].kept))
    return arm, seed


def show(arm, seed):
    x = np.load(OUT / f"{arm}_{seed}_kept.npy")
    x = np.c_[x[:, 0], -x[:, 1:]]                                 # more of the number is better; less complaint and less brake are better
    b = better(x)[round(5 / STEP):]                               # the first 5 s left out
    c = np.corrcoef(b.T)
    names = ["the programme's number", "TuTuAa"] + [f"the brake of {k} {s}" for k in KINDS for s in SIDES]
    print(f"{arm} cord {seed} | spread of `better`, in the rule's units: " + " | ".join(f"{n} {v:.3f}" for n, v in zip(names, b.std(0)))
          + f" | mean level: " + " | ".join(f"{v:.3f}" for v in np.abs(x[round(5 / STEP):]).mean(0))
          + f" | alike (correlation of `better`): number and TuTuAa {c[0, 1]:+.2f}; TuTuAa and each brake " + " ".join(f"{v:+.2f}" for v in c[1, 2:]) + "; number and each brake " + " ".join(f"{v:+.2f}" for v in c[0, 2:]))
    return b.std(0)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0 = time.time()
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else "late,pull").split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22").split(",")]
    seconds = float(sys.argv[4]) if len(sys.argv) > 4 else SECONDS
    if sys.argv[1] != "table":
        G["folder"] = sys.argv[1]
        if seconds != SECONDS:
            OUT = Path(f"out/tmp/look_loud_{seconds:.0f}")
        l68.ready()
        l98.setup("steady")
        G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
        f = G["fly"]
        G["heard"] = inputs(G["net"][0], f.type.astype(str), np.concatenate([f.pick(t, s) for t in KINDS for s in SIDES]))      # once, before the fork
        with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
            for arm, seed in pool.imap_unordered(life, [(a, s, seconds) for s in seeds for a in arms], chunksize=1):
                print(f"{arm} cord {seed} done | {round(time.time() - t0)} s", flush=True)
    got = [show(a, s) for a in arms for s in seeds if (OUT / f"{a}_{s}_kept.npy").exists()]
    if got:
        m = np.mean(got, 0)
        print(f"\nmean spread of `better`: the programme's number {m[0]:.3f} | TuTuAa {m[1]:.3f} ({m[1] / m[0]:.1f} times the number's) | the brake of AOTU019 {m[2:4].mean():.3f} ({m[2:4].mean() / m[0]:.1f} times; {m[2:4].mean() / m[1]:.1f} times TuTuAa's)"
              f" | of AOTU025 {m[4:6].mean():.3f}")
    print(round(time.time() - t0), "s")
