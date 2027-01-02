"""A look, nothing learns: who in the brain says that the thing is coming to the front? The cell rule keeps the fluctuation that is followed by seeing more, and "seeing" is one number of the
programme (world.Motion.seen: how much dark object the LC10a fields cover). That number has no slope towards the front where a pull of +120 deg/s leaves the thing (L163, L151). The robot's eye fires
with motion, front to back in each eye: a thing that leaves the front should make it fire and one that comes to the front should not. If cells of the map say that in the whole field, the consequence
can be theirs and not the programme's.
The robot lives with its brain as born (its cord, its currents; nothing learns, nothing fluctuates). The programme holds the dot at a place of the eye and moves that place at a steady speed, from
120 deg on one side to 120 deg on the other and back, whatever the body does: every place is crossed once coming to the front and once leaving.
slow    the dot crosses the eye at 30 deg/s, no pull
fast    at 90 deg/s, no pull
pulled  at 30 deg/s, with the cord's pull on the body
Read, by place (bins of 15 deg) and by way (coming, leaving): the firing of every type by side, the two signals of L35 ("I see it" minus twice "it is getting away") and the programme's number.
python -m experiments.lazo.look_says FOLDER_OF_F03_LIVES [cords] [share of the seconds]; python -m experiments.lazo.look_says table [cords]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l68, l88, l98, l123, l129, l132
from .l136 import steps
from .l142 import PULL, Robot
from .teach import SIGHT, SLIP, WEIGHT
from .world import STEP, wrap

G, OUT = l02.G, Path("out/lazo/look_says")
SPAN, BIN = 120., 15.
ARMS = dict(slow=(30., 0, 64.), fast=(90., 0, 32.), pulled=(30., 1, 64.))       # deg/s of the dot in the eye, the cord's pull or none, seconds (whole turns of the sweep)
B = round(2 * SPAN / BIN)
FIELD = np.r_[0:B // 2 - 1, B // 2 + 1:B]                       # the 14 bins from 15 deg out; the first 7 are on the right (-), the last 7 on the left (+)
RIGHT, LEFT = FIELD[:7], FIELD[7:]


def life(job):
    seed, share = job
    f, rider, pull = G["fly"], l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the searching brain of the lives; here it neither learns nor fluctuates
    name, kind = np.unique(np.char.add(np.char.add(f.type.astype(str), "|"), f.side.astype(str)), return_inverse=True)
    K = len(name)
    fired, (count, seen, turn) = np.zeros((len(ARMS), 2, B, K)), np.zeros((3, len(ARMS), 2, B))
    for j, (speed, k, seconds) in enumerate(ARMS.values()):
        r = Robot(p.b, rider, p.goal, k * pull)
        p.b.rest()
        x = (speed * STEP * np.arange(steps(seconds * share))) % (4 * SPAN)
        place = np.where(x < 2 * SPAN, x - SPAN, 3 * SPAN - x)                    # from -120 to 120 and back; + = the dot is to the left
        coming = np.where(x < 2 * SPAN, place < 0, place > 0)                     # it moves towards the front
        for i in range(len(x)):
            before = r.body.gaze()
            a = np.radians(before + place[i])
            r.body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
            n = p.b.run(STEP * 1e3, r.eye.cells, r.eye(r.body.look()), r.goal, l55.REST)      # Robot.step for a dot alone, keeping the spikes
            r.now += (n[rider.dn] / STEP - r.now) * STEP / .05
            r.body.act(np.maximum(0, rider.w @ (r.now * rider.sign)))
            c, q, on = int(coming[i]), min(B - 1, int((place[i] + SPAN) // BIN)), np.flatnonzero(n)
            fired[j, c, q] += np.bincount(kind[on], n[on], K)
            count[j, c, q] += 1
            seen[j, c, q] += r.eye.near.seen
            turn[j, c, q] += wrap(r.body.gaze() - before) / STEP
    keep = fired.sum((0, 1, 2)) > 0
    types, ix = np.unique(f.type.astype(str), return_inverse=True)
    whole = np.bincount(ix)[np.searchsorted(types, [x.split("|")[0] for x in name[keep]])]          # the cells of its type on both sides, also the ones that never fired
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{seed}.npz", fired=fired[..., keep].astype("f4"), count=count, seen=seen, turn=turn, name=name[keep], size=np.bincount(kind, minlength=K)[keep], whole=whole, pull=pull)
    return seed


def rates(q, kinds, side=None):
    """Hz per cell of these types (of one side, or of both), arm x way x bin"""
    t, s = np.array([x.split("|") for x in q["name"]]).T
    k = np.isin(t, kinds) & ((s == side) if side else True)
    cells = q["size"][k].sum() if side else sum(int(q["whole"][k][t[k] == x][0]) for x in np.unique(t[k]))
    return q["fired"][..., k].sum(-1) / np.maximum(q["count"], 1) / max(1, cells) / STEP


def by_type(q, arm=0):
    """Hz per cell of every type that fired, both sides together: (types, way x bin)"""
    t = np.array([x.split("|")[0] for x in q["name"]])
    kinds, ix = np.unique(t, return_inverse=True)
    fired = np.stack([np.bincount(ix, q["fired"][arm, c, b], len(kinds)) for c in (0, 1) for b in range(B)], -1).reshape(len(kinds), 2, B)
    whole = np.zeros(len(kinds))
    whole[ix] = q["whole"]
    return kinds, fired / np.maximum(q["count"][arm], 1) / np.maximum(whole, 1)[:, None, None] / STEP


def sides(q, kinds):
    """Hz of the cells on the side where the dot is, and of those on the other side: arm x way x bin, twice"""
    a, b = rates(q, kinds, "left"), rates(q, kinds, "right")
    left = np.arange(B) >= B // 2
    return np.where(left, a, b), np.where(left, b, a)


def show(q, seed):
    seen = q["seen"] / np.maximum(q["count"], 1)
    eye, _ = sides(q, ("LC10a",))
    fine, far = sides(q, ("AOTU019",))
    slip, sight = rates(q, SLIP), rates(q, SIGHT)
    judge = sight - WEIGHT * slip
    for j, arm in enumerate(ARMS):
        print(f"\ncord {seed}, {arm} (pull {q['pull'] * list(ARMS.values())[j][1]:+.0f} deg/s; the body turned {np.abs(q['turn'][j]).sum() / max(1, q['count'][j].sum()):.0f} deg/s on average)")
        print("place, deg (+ = left) | the programme's number | LC10a of that eye, Hz | AOTU019 of that side | AOTU019 of the other | AOTU025 | I see it | the judgement of L35 || each: leaving / coming")
        for b in range(B):
            two = lambda v: f"{v[j, 0, b]:6.2f} / {v[j, 1, b]:6.2f}"
            print(f"{-SPAN + BIN * b:+5.0f} to {-SPAN + BIN * (b + 1):+5.0f} | {two(seen)} | {two(eye)} | {two(fine)} | {two(far)} | {two(slip)} | {two(sight)} | {two(judge)}")
    d = lambda v, j=0: v[j, 0] - v[j, 1]                          # leaving minus coming, by bin
    out = dict(eye=[int((d(eye)[s] > 0).sum()) for s in (RIGHT, LEFT)], slip=int((d(slip)[FIELD] > 0).sum()),
               sight=int((np.abs(d(sight)[FIELD]) < .2 * np.maximum(sight[0].mean(0)[FIELD], 1e-9)).sum()), judge=int((d(judge)[FIELD] < 0).sum()),
               flat=bool((d(judge)[[0, 1, 2, 5]] < 0).all()), pulled=[int((d(eye, 2)[s] > 0).sum()) for s in (RIGHT, LEFT)],
               fine=[int((d(fine)[s] > 0).sum()) for s in (RIGHT, LEFT)])
    kinds, r = by_type(q)
    dd = r[:, 0] - r[:, 1]
    same = np.maximum((dd[:, FIELD] > 0).sum(1), (dd[:, FIELD] < 0).sum(1))
    least = np.abs(dd[:, FIELD]).min(1)
    says = np.flatnonzero((same == len(FIELD)) & (least >= 1.))
    out["says"] = sorted(str(k) for k in kinds[says])
    print(f"\ncord {seed} | 1 the eye where the dot is fires more leaving, bins of 7 right, left: {out['eye']} | 2 AOTU025 more leaving, of 14: {out['slip']} | 3 'I see it' within 20 % both ways, of 14: {out['sight']}"
          f" | 4 the judgement higher coming, of 14: {out['judge']} | 5 also from 30 to 45 and from 75 to 120 deg on the right: {out['flat']} | 6 with the pull, the eye: {out['pulled']}"
          f" | 7 AOTU019 of that side more leaving: {out['fine']}")
    print(f"types that say it in the 14 bins (same sign, 1 Hz or more apart): {len(says)} of {len(kinds)} that fired | " + " ".join(f"{kinds[k]} {'+' if dd[k, FIELD[0]] > 0 else '-'}{least[k]:.1f}" for k in says[np.argsort(-least[says])][:40]))
    near = np.flatnonzero((same >= 12) & (same < len(FIELD)) & (np.abs(dd[:, FIELD]).mean(1) >= 1.))
    print(f"in 12 or 13 of 14 (1 Hz or more apart on average): {len(near)} | " + " ".join(f"{kinds[k]} {same[k]}" for k in near[np.argsort(-np.abs(dd[near][:, FIELD]).mean(1))][:30]))
    return out


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0 = time.time()
    seeds = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "21,22,23").split(",")]
    share = float(sys.argv[3]) if len(sys.argv) > 3 else 1.
    if sys.argv[1] != "table":
        G["folder"] = sys.argv[1]
        if share != 1:
            OUT = Path(f"out/tmp/look_says_{share}")
        l68.ready()
        l98.setup("steady")
        G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
        with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
            for seed in pool.imap_unordered(life, [(s, share) for s in seeds], chunksize=1):
                print(f"cord {seed} done | {round(time.time() - t0)} s", flush=True)
    got = {s: show(np.load(OUT / f"{s}.npz"), s) for s in seeds if (OUT / f"{s}.npz").exists()}
    if len(got) > 1:
        both = set.intersection(*(set(v["says"]) for v in got.values()))
        print(f"\ntypes that say it in every cord ({len(got)}): {len(both)} | {' '.join(sorted(both))}")
    print(round(time.time() - t0), "s")
