"""F19 · Three looks behind the results of F19, F19b and F19c. Nothing learned here is kept.

python -m experiments.fable.f19_mira hambre                 how hungry is the newborn when food reaches its mouth? The nest replayed
                                                            without brain (asleep the brain does not move the robot, so the twitches,
                                                            the prey and the reserve are those of the lives), filling in 2 s and in 20 s
python -m experiments.fable.f19_mira umbral                 bench: how much do the W cells fire for a weaker hunger? CL210 at several rates
python -m experiments.fable.f19_mira nido [FILL SECONDS SEED]   with the brain, in the nest: do the W cells fall silent when the mouth
                                                            reaches the prey, and how long after the twitch that took it there?
"""
import sys

import numpy as np

from experiments.lazo.world import STEP, Motion

from . import f18, f19
from .cordon import LAST, MARK
from .f01 import G, ready
from .f03 import Shared
from .f06 import own
from .f11 import Eye
from .f17 import body


def hambre():
    plug, G["dn"] = (np.zeros(0, int), np.zeros(0, int)), G["lc"]
    for fill in (2., 20.):
        for seed in (1, 2, 3):
            b = body("libre")
            cord = Shared(len(G["dn"]), b.units, G["sign"][G["dn"]], 3000 + seed)
            r = f19.live(Eye(G["fly"].n, 3000 + seed), b, cord, f18.Nest(5000 + seed), 600, False, True, False, plug, fill)
            t = r["taste"].astype(int)
            on = np.flatnonzero(np.diff(t) > 0) + 1
            need = r["need"][on - 1]
            print(f"fill {fill:4.0f} s, seed {seed}: mouth on the prey {t.mean():.2f} of the time, {len(on)} stretches, reserve mean {r['reserve'].mean():.2f} | need when the taste "
                  f"begins: mean {need.mean():.0f} Hz, under 20 Hz in {int((need < 20).sum())}, over 60 Hz in {int((need > 60).sum())}", flush=True)


def umbral():
    from .dulce import fire
    f, dn, brain = G["fly"], G["dn"], own(G["net"][0], 3001)
    sub = f.cells.cell_sub_class.fillna("").to_numpy(str)
    walk, sugar, W = np.flatnonzero(f.type == f19.WALK), np.flatnonzero(sub == "sugar"), np.load(f19.SETS)["W"]
    for hz in (10, 20, 30, 40, 50, 75, 100):
        a = fire(brain, walk, np.full(len(walk), float(hz)))[dn]
        b = fire(brain, np.r_[walk, sugar], np.r_[np.full(len(walk), float(hz)), np.full(len(sugar), 100.)])[dn]
        print(f"{f19.WALK} at {hz:3d} Hz: W fires {a[W].sum():5.0f} Hz in all ({int((a[W] > 5).sum())} cells over 5 Hz); with sugar {b[W].sum():5.0f} Hz", flush=True)


def nido(fill=20., seconds=300., seed=1):
    f, lc, dn = G["fly"], G["lc"], G["dn"]
    z = np.load(f19.SETS)
    W, T, plug = z["W"], z["T"], f19.plugs("azucar")
    brain, b = own(G["net"][0], 3000 + seed), body("libre")
    cord, world = Shared(len(dn), b.units, G["sign"][dn], 3000 + seed), f18.Nest(5000 + seed)
    eye, rover = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), b.model.body("rover").id
    cells, reserve, rows = np.r_[lc, plug[0], plug[1]], 0., []
    for _ in range(round(seconds / STEP)):
        pos, head = b.d.xpos[rover][:2].copy(), np.radians(b.gaze())
        at = world.prey(pos, head, False)
        b.d.mocap_pos[0] = [at[0], at[1], .17]
        mouth = pos + f18.FRONT * np.array([np.cos(head), np.sin(head)])
        taste = bool(np.hypot(*(at - mouth)) <= f18.BALL + f18.REACH)
        reserve = min(1., reserve + STEP / fill) if taste else max(0., reserve - STEP / f18.EMPTY)
        need = f18.RATE * (1 - reserve)
        n = brain.run(STEP * 1e3, cells, np.r_[eye(b.look()) * 100., np.full(len(plug[0]), need), np.full(len(plug[1]), f18.RATE * taste)])[dn]
        b.act(cord.step(n, False, True, None, False))
        rows.append([taste, n[W].sum() / STEP, n[T].sum() / STEP, need, *(cord.twitch > 0)])
    r = np.array(rows, float)
    t, tw = r[:, 0].astype(int), r[:, 4:8]
    on, off = np.flatnonzero(np.diff(t) > 0) + 1, np.flatnonzero(np.diff(t) < 0) + 1
    print(f"{seconds:.0f} s of nest, filling in {fill:.0f} s, seed {seed}: mouth on the prey {t.mean():.2f} of the time, {len(on)} stretches; need mean {r[:, 3].mean():.0f} Hz")
    print(f"W summed Hz: mouth off {r[t == 0, 1].mean():.0f}, mouth on {r[t == 1, 1].mean():.0f} | T summed Hz: off {r[t == 0, 2].mean():.0f}, on {r[t == 1, 2].mean():.0f}")
    start = [np.flatnonzero(np.diff(np.r_[0, tw[:, k]]) > 0) for k in range(4)]

    def since(e, units):                                       # s from the start of the last twitch of these units
        c = [e - st[st <= e].max() for k, st in enumerate(start) if k in units and (st <= e).any()]
        return min(c) * STEP if c else np.nan

    d_on, d_off = np.array([since(e, (0, 2)) for e in on]), np.array([since(e, (1, 3)) for e in off])
    print("s from the start of the last forward twitch to the start of each taste:", np.round(np.sort(d_on), 2).tolist())
    print("s from the start of the last backward twitch to the end of each taste:  ", np.round(np.sort(d_off), 2).tolist())
    lat = []                                                   # the first step at which W (mean of 3 steps) is under half of its mean in the 200 ms before
    for e in on:
        if e >= 10 and e + 20 <= len(r):
            base = r[e - 10:e, 1].mean()
            k = next((i for i in range(18) if r[e + i:e + i + 3, 1].mean() < base / 2), None)
            lat.append(np.nan if k is None else k * STEP)
    print("s from the start of the taste to W under half:", np.round(np.sort(lat), 2).tolist())
    gap = float(np.nanmedian(d_on) + np.nanmedian(lat))
    left = (1 - np.exp(-LAST / MARK)) * np.exp(-max(0., gap - LAST) / MARK)
    print(f"from the start of the forward twitch to W under half, median: {gap:.2f} s. A twitch lasts {LAST} s and its mark fades with {MARK} s: {left:.2f} of a full mark is left by then")


if __name__ == "__main__":
    ready([0])
    mode, a = sys.argv[1], [float(x) for x in sys.argv[2:]]
    dict(hambre=hambre, umbral=umbral)[mode]() if mode != "nido" else nido(*a[:2], *(int(x) for x in a[2:3]))
