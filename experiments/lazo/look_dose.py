"""A probe, nothing learns: can a state raise the fly's knob by pushing on the fine road, as the fly's papers suggest? Multiplying by hand what AOTU019 says makes up for a pulling body (look_gain),
and the fly's state cells fired at 100 Hz do not: they disorder the gaze (look_aipg). But the papers point at a push on AOTU019 itself: the female's arousal cells "connect more strongly to AOTU019
than to AOTU025" and forward speed is "likely copied onto AOTU019" through its dendrites (Collie et al. 2025, doi 10.1101/2025.04.23.650240). A cell held nearer its threshold answers more to the same
input. Here, in the newborn brain, the robot looks at a dot (8 s from 40 deg to a side, with the cord's pull and without it) while:
none     nothing is added
lift     the two AOTU019 cells are held up by a steady 1, 2, 4 or 8 mV (their threshold is 7 mV above rest)
aIPg     the 23 aIPg cells are fired by the programme at 5, 10, 20 or 50 Hz (at 100 Hz: look_aipg)
python -m experiments.lazo.look_dose FOLDER_OF_F03_LIVES [cords]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l68, l88, l98, l123, l129, l132
from .l136 import steps
from .l138 import NEAR, SECONDS, START
from .l142 import PULL, Robot
from .world import STEP, wrap

G, OUT = l02.G, Path("out/lazo/look_dose")
ARMS = [("none", "", 0.)] + [(f"lift {v:g} mV", "lift", v) for v in (1., 2., 4., 8.)] + [(f"aIPg {v:g} Hz", "aIPg", v) for v in (5., 10., 20., 50.)]


class Stated(Robot):
    """the robot looking at a dot alone, with some cells fired at a chosen rate and some held up by a steady current; with neither, Robot.step to the number"""
    fire, hz, lift, mv = np.zeros(0, int), 0., np.zeros(0, int), 0.

    def step(self, at):
        a = np.radians(at)
        self.body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
        cells, hz = [self.eye.cells], [self.eye(self.body.look())]
        if len(self.fire):
            cells, hz = cells + [self.fire], hz + [np.full(len(self.fire), self.hz)]
        n = self.b.run(STEP * 1e3, np.concatenate(cells), np.concatenate(hz), np.r_[self.goal, self.lift],
                       np.r_[np.broadcast_to(l55.REST, len(self.goal)), np.full(len(self.lift), self.mv)])
        self.now += (n[self.rider.dn] / STEP - self.now) * STEP / .05
        self.body.act(np.maximum(0, self.rider.w @ (self.now * self.rider.sign)))
        return float(wrap(at - self.body.gaze()))


def probe(seed):
    rider, pull = l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # for its brain and its steering cells; it never learns here
    b, f, kept = p.b, G["fly"], {}
    who = dict(lift=f.pick("AOTU019"), aIPg=np.flatnonzero(np.char.startswith(f.cells.hemibrain_type.fillna("").to_numpy(str), "aIPg")))
    for name, what, v in ARMS:
        out = []
        for k in (1, 0):
            for s in (1, -1):
                r = Stated(b, rider, p.goal, k * pull)
                if what == "lift":
                    r.lift, r.mv = who["lift"], v
                if what == "aIPg":
                    r.fire, r.hz = who["aIPg"], v
                b.rest()
                out.append([r.step(s * START) for _ in range(steps(SECONDS))])
        kept[name] = np.reshape(out, (2, 2, -1))                  # pull (the cord's, none) x side x step
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{seed}.npz", pull=pull, **kept)
    return seed, pull, kept


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    seeds = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "21,22,23").split(",")]
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for seed, pull, kept in pool.imap_unordered(probe, seeds, chunksize=1):
            print(f"\ncord {seed} | pull {pull:+.0f} | left/right: held at deg (* = sd of 20 or more), share within {NEAR:.0f} deg | {round(time.time() - t0)} s")
            for k, word in enumerate(("pulled", "no pull")):
                row = []
                for name, _, _ in ARMS:
                    t = kept[name][k][:, steps(2.):]
                    row.append(f"{name} {'/'.join(f'{np.median(x):+.0f}' + ('*' if x.std() >= 20 else '') for x in t)}, {'/'.join(f'{(np.abs(x) < NEAR).mean():.2f}' for x in t)}")
                print(f"  {word} | " + " | ".join(row), flush=True)
    print(round(time.time() - t0), "s")
