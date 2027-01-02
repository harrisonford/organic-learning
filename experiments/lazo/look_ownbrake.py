"""A look, nothing learns: does each numbered cell hear, through its own synapses, that the thing is leaving? In L169 the four cells that carry a number (AOTU019 and AOTU025, one a side) learned
the pulls when what follows was the firing of TuTuAa, and the programme passed that firing to the rule. In the map TuTuAa hardly touches those four cells (under .005 of what each hears). AOTU041,
which said the same in look_says with less force, brakes them directly: .07 to .09 of the brake AOTU019 receives and .17 to .22 of AOTU025's. If the brake a cell receives says "it is leaving",
the rule needs nobody to pass it anything: what follows is in the cell's own input.
The sweep of look_says (the dot held at a place of the eye that moves at a steady speed, 30 and 90 deg/s, with and without the cord's pull; the brain as born). Read, by place (bins of 15 deg)
and by way, for each of the four cells: the brake it receives (spikes of the cells that brake it, each times its synapse, mV/s), what excites it, the part of the brake that comes from AOTU041 and
from TuTuAa, and its own firing.
python -m experiments.lazo.look_ownbrake FOLDER_OF_F03_LIVES [cords] [share of the seconds]; python -m experiments.lazo.look_ownbrake table [cords]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l68, l88, l98, l123, l129, l132
from .l136 import steps
from .l142 import PULL, Robot
from .l161 import KINDS
from .look_says import ARMS, B, BIN, FIELD, SPAN
from .world import STEP

G, OUT = l02.G, Path("out/lazo/look_ownbrake")
TELL, SIDES = ("AOTU041", "TuTuAa"), ("left", "right")         # the cells that said "it is leaving" in look_says
READ = ("brake", "push") + TELL                                 # what is kept of each cell's input
APART = .1                                                       # it says it when leaving and coming differ by this share of their mean, or more


def inputs(b, kind, who):
    """for each numbered cell: the rows that speak to it, the slots of their synapses and which of them are of each type of TELL"""
    out = []
    for c in who:
        slot = np.flatnonzero(b.dst == c)
        src = np.searchsorted(b.ptr, slot, side="right") - 1
        out.append((src, slot, [kind[src] == t for t in TELL]))
    return out


def life(job):
    seed, share = job
    f, rider, pull = G["fly"], l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the searching brain of the lives; here it neither learns nor fluctuates
    who = np.concatenate([f.pick(t, s) for t in KINDS for s in SIDES])
    heard = [(src, p.b.w[slot], told) for src, slot, told in G["heard"]]
    got, fired, count = np.zeros((len(ARMS), 2, B, len(who), len(READ))), np.zeros((len(ARMS), 2, B, len(who))), np.zeros((len(ARMS), 2, B))
    for j, (speed, k, seconds) in enumerate(ARMS.values()):
        r = Robot(p.b, rider, p.goal, k * pull)
        p.b.rest()
        x = (speed * STEP * np.arange(steps(seconds * share))) % (4 * SPAN)
        place = np.where(x < 2 * SPAN, x - SPAN, 3 * SPAN - x)                    # from -120 to 120 and back; + = the dot is to the left
        coming = np.where(x < 2 * SPAN, place < 0, place > 0)                     # it moves towards the front
        for i in range(len(x)):
            a = np.radians(r.body.gaze() + place[i])
            r.body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
            n = p.b.run(STEP * 1e3, r.eye.cells, r.eye(r.body.look()), r.goal, l55.REST)      # Robot.step for a dot alone, keeping the spikes
            r.now += (n[rider.dn] / STEP - r.now) * STEP / .05
            r.body.act(np.maximum(0, rider.w @ (r.now * rider.sign)))
            c, q = int(coming[i]), min(B - 1, int((place[i] + SPAN) // BIN))
            for m, (src, w, told) in enumerate(heard):
                says = n[src] * w                                                 # mV that each speaker gave this cell in the step
                got[j, c, q, m] += [-says[w < 0].sum(), says[w > 0].sum()] + [-says[t & (w < 0)].sum() for t in told]
            fired[j, c, q] += n[who]
            count[j, c, q] += 1
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{seed}.npz", got=got, fired=fired, count=count, pull=pull)
    return seed


def by_side(q):
    """per second, arm x way x bin x kind x (the cell of the side where the dot is, the other) x READ; and the firing of the cells the same way"""
    per = np.maximum(q["count"], 1)[..., None, None] * STEP
    got, fired = q["got"] / per, q["fired"] / per[..., 0]
    left = (np.arange(B) >= B // 2)[:, None]
    out, rate = [], []
    for k in range(len(KINDS)):
        a, b = got[..., 2 * k, :], got[..., 2 * k + 1, :]                          # the left cell, the right cell
        out.append(np.stack([np.where(left, a, b), np.where(left, b, a)], -2))
        a, b = fired[..., 2 * k], fired[..., 2 * k + 1]
        rate.append(np.stack([np.where(left[:, 0], a, b), np.where(left[:, 0], b, a)], -1))
    return np.stack(out, -3), np.stack(rate, -2)


def says(v):
    """of the 14 places: in how many is it higher while the thing leaves, APART or more of the mean of the two ways"""
    leaving, coming = v[0][FIELD], v[1][FIELD]
    return int((leaving - coming >= APART * (leaving + coming) / 2).sum())


def show(q, seed):
    got, rate = by_side(q)
    out = {}
    for k, kind in enumerate(KINDS):
        for j, arm in enumerate(ARMS):
            brake, push = got[j, :, :, k, 0, 0], got[j, :, :, k, 0, 1]
            part = np.median(got[j, 0, FIELD, k, 0, 2] / np.maximum(got[j, 0, FIELD, k, 0, 0], 1e-9))
            out[kind, arm] = dict(brake=says(brake), push=says(push), other=says(got[j, :, :, k, 1, 0]), tell=says(got[j, :, :, k, 0, 2]), part=float(part),
                                  leaving=got[j, 0, FIELD, k, 0, 0])
            print(f"cord {seed} {kind} {arm:<6} | the brake on the cell of that side, mV/s, leaving/coming by place from -120 to +120: "
                  + " ".join(f"{a:.0f}/{b:.0f}" for a, b in zip(brake[0], brake[1]))
                  + f" | higher leaving in {out[kind, arm]['brake']} of 14 | what excites it: {out[kind, arm]['push']} | the brake on the cell of the other side: {out[kind, arm]['other']}"
                  + f" | the part from AOTU041 alone: {out[kind, arm]['tell']}, and it is {part:.2f} of the brake while it leaves (median) | from TuTuAa: "
                  + f"{np.median(got[j, 0, FIELD, k, 0, 3] / np.maximum(got[j, 0, FIELD, k, 0, 0], 1e-9)):.3f} | the cell fires, leaving/coming (median): "
                  + f"{np.median(rate[j, 0, FIELD, k, 0]):.0f}/{np.median(rate[j, 1, FIELD, k, 0]):.0f}")
    return out


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0 = time.time()
    seeds = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "21,22,23").split(",")]
    share = float(sys.argv[3]) if len(sys.argv) > 3 else 1.
    if sys.argv[1] != "table":
        G["folder"] = sys.argv[1]
        if share != 1:
            OUT = Path(f"out/tmp/look_ownbrake_{share}")
        l68.ready()
        l98.setup("steady")
        G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
        f = G["fly"]
        G["heard"] = inputs(G["net"][0], f.type.astype(str), np.concatenate([f.pick(t, s) for t in KINDS for s in SIDES]))      # once, before the fork
        with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
            for seed in pool.imap_unordered(life, [(s, share) for s in seeds], chunksize=1):
                print(f"cord {seed} done | {round(time.time() - t0)} s", flush=True)
    got = {s: show(np.load(OUT / f"{s}.npz"), s) for s in seeds if (OUT / f"{s}.npz").exists()}
    if got:
        v = lambda kind, arm, key: [x[kind, arm][key] for x in got.values()]
        grow = [int((x["AOTU019", "fast"]["leaving"] >= 1.2 * x["AOTU019", "slow"]["leaving"]).sum()) for x in got.values()]
        print(f"\n1 the brake on AOTU019 of that side is higher leaving, of 14: {v('AOTU019', 'slow', 'brake')} | 2 on AOTU025: {v('AOTU025', 'slow', 'brake')}"
              f" | 3 AOTU041's part of AOTU019's brake while it leaves: {[round(x, 2) for x in v('AOTU019', 'slow', 'part')]} | 4 the brake on AOTU019 of the other side: {v('AOTU019', 'slow', 'other')}"
              f" | 5 what excites AOTU019: {v('AOTU019', 'slow', 'push')} | 6 at 90 deg/s the brake is 20 % higher or more, of 14: {grow} | 7 with the pull: {v('AOTU019', 'pulled', 'brake')}")
    print(round(time.time() - t0), "s")
