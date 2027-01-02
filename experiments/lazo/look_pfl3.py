"""A probe, nothing learns: does a cell of the map push the fine road up? A steady current on the two AOTU019 cells works as the knob (look_dose), and the fly's state cells do not. In the map the
cell type that excites AOTU019 most, outside the eye, is PFL3, the output of the central complex with which the fly turns toward where it wants to go (look_hears: 0.055 of all AOTU019 receives).
Here the PFL3 cells of both sides are fired by the programme at 5, 10, 20 or 50 Hz in the newborn brain while the robot looks at a dot: 8 s from 40 deg to a side, with the cord's pull and without
it. Beside where the dot is held, what the two AOTU019 cells fire (Hz, mean of the look).
python -m experiments.lazo.look_pfl3 FOLDER_OF_F03_LIVES [cords]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l68, l88, l98, l123, l129, l132
from .l136 import steps
from .l138 import NEAR, SECONDS, START
from .l142 import PULL
from .look_dose import Stated
from .world import STEP, wrap

G, OUT = l02.G, Path("out/lazo/look_pfl3")
RATES = (0., 5., 10., 20., 50.)


class Heard(Stated):
    """Stated, and it counts what some cells fire"""
    watch, said = np.zeros(0, int), 0.

    def step(self, at):
        a = np.radians(at)
        self.body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
        cells, hz = [self.eye.cells], [self.eye(self.body.look())]
        if len(self.fire):
            cells, hz = cells + [self.fire], hz + [np.full(len(self.fire), self.hz)]
        n = self.b.run(STEP * 1e3, np.concatenate(cells), np.concatenate(hz), self.goal, l55.REST)
        self.said = self.said + n[self.watch]
        self.now += (n[self.rider.dn] / STEP - self.now) * STEP / .05
        self.body.act(np.maximum(0, self.rider.w @ (self.now * self.rider.sign)))
        return float(wrap(at - self.body.gaze()))


def probe(seed):
    rider, pull = l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # for its brain and its steering cells; it never learns here
    b, f, kept, said = p.b, G["fly"], {}, {}
    pfl, fine = f.pick("PFL3"), f.pick("AOTU019")
    for v in RATES:
        out, hz = [], []
        for k in (1, 0):
            for s in (1, -1):
                r = Heard(b, rider, p.goal, k * pull)
                r.watch = fine
                if v:
                    r.fire, r.hz = pfl, v
                b.rest()
                out.append([r.step(s * START) for _ in range(steps(SECONDS))])
                hz.append(r.said / SECONDS)
        kept[f"PFL3 {v:g} Hz"], said[f"fine {v:g} Hz"] = np.reshape(out, (2, 2, -1)), np.reshape(hz, (2, 2, -1))      # pull (the cord's, none) x side x (step | the two AOTU019 cells)
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{seed}.npz", pull=pull, cells=len(pfl), **kept, **said)
    return seed, pull, kept, said, len(pfl)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    seeds = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "21,22,23").split(",")]
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for seed, pull, kept, said, cells in pool.imap_unordered(probe, seeds, chunksize=1):
            print(f"\ncord {seed} | pull {pull:+.0f} | {cells} PFL3 cells | left/right: held at deg (* = sd of 20 or more), share within {NEAR:.0f} deg, and what the two AOTU019 fire (Hz) | {round(time.time() - t0)} s")
            for k, word in enumerate(("pulled", "no pull")):
                row = []
                for name, q in zip(kept, said.values()):
                    t = kept[name][k][:, steps(2.):]
                    row.append(f"{name} {'/'.join(f'{np.median(x):+.0f}' + ('*' if x.std() >= 20 else '') for x in t)}, {'/'.join(f'{(np.abs(x) < NEAR).mean():.2f}' for x in t)}, {'/'.join(f'{x.mean():.0f}' for x in q[k])}")
                print(f"  {word} | " + " | ".join(row), flush=True)
    print(round(time.time() - t0), "s")
