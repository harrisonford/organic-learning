"""F07: a sense the fly's map has no wiring for. The robot has two ears, and two afferent cells fire by how loud the dot's sound is at
each. They are cells of the cord like those of F05: born with no contact, under the same rule (f03.Shared), no constant of their own.

A cell that says WHERE something is goes up and comes down again around the circle. So if the sound can come from anywhere, what a small
turn does to an ear adds up to nothing, and twitching in the nest cannot wire it (tests/test_fable.py, the toy of the two ears). It can
only wire once sounds come mostly from ahead. Nothing here puts them ahead except the robot's own eye: awake, it turns to what it sees,
and what it sees is what sounds.

ears    each fires from 0 to FULL Hz by how much to its side the sound comes from: half of FULL from straight ahead or straight behind,
        FULL from its own side, silent from the other. Regular firing. They turn with the gaze. A given, like the eye.
life    NEST minutes asleep in the quiet nest of F03 (the dot holds still, and sounds), then AWAKE minutes awake: the dot of F01 moves
        and sounds, the cells drive the units through what is wired, and the cord goes on twitching and learning
arms    oido     the cord hears the descending cells and the two ears
        sorda    only the descending cells (the ears fire and reach nothing)
        ciega    the eye is cut all life long: the cord hears the ears, and nothing ever puts the sound ahead
        ajena    its own descending cells, and the ears of another life of the arm oido (same firing, not what its own turns did)
        suelta   as oido, but the sound comes from another place than the dot, moving by itself

python -m experiments.fable.f07 NAME "ARM BODY SEEDS [nest=5 awake=5]" ...      results in out/fable/f07/NAME
"""
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from experiments.lazo import l02
from experiments.lazo.world import STEP, Motion

from .cordon import FULL
from .cuerpo import Body, wrap
from .f01 import BODY, EXAM, G, ready
from .f03 import front, still
from .f04 import Deaf

OUT = Path("out/fable/f07")
STAY = 4.                                        # s the sounding dot stays in each place in the exam of facing a still sound
NEAR = 30.                                       # deg from the front that count as facing it


def loud(where):
    """Hz of the two ears (left, right) for a sound at `where` deg from the front of the gaze, + = left. Ahead and behind sound the same."""
    side = np.sin(np.radians(where))
    return FULL * .5 * np.array([1 + side, 1 - side])


class Ears(Body):
    def __init__(self, kind="eje"):
        super().__init__(**({"kind": kind} | BODY[kind]))
        self.acc = np.zeros(2)

    def hear(self, where):
        """spikes of the two ears in this step, fired regularly. where: nan = silence"""
        if np.isfinite(where):
            self.acc += loud(where) * STEP
        n = np.floor(self.acc)
        self.acc -= n
        return n


def live(brain, b, cord, path, learn, twitch, drive, keep=None, other=None, sound=True, sight=True, apart=None):
    """one stretch of life. Returns the error (deg, dot minus gaze) per step. sound: whether the dot sounds. sight: whether the eye works.
    apart: where the sound comes from if not from the dot (deg in the world, per step)."""
    f, lc, dn = G["fly"], G["lc"], G["dn"]
    eye, err = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), []
    sees = sight and cord.hears[:len(dn)].any()
    for i, a in enumerate(np.radians(path)):
        b.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
        n = brain.run(STEP * 1e3, lc, eye(b.look()) * 100.)[dn] if sees else np.zeros(len(dn))
        e = wrap(np.degrees(a) - b.gaze())
        cells = np.concatenate([n, b.hear((e if apart is None else wrap(apart[i] - b.gaze())) if sound else np.nan)])
        b.act(cord.step(cells, learn, twitch, None if other is None else np.concatenate([n, other[i]]), drive))
        if keep is not None:
            keep.append(np.minimum(cells, 255).astype("u1"))
        err.append(e)
    return np.array(err, "f4")


def places(seed, n=10):
    """where the still sound is put, one place after another: each at least 45 deg from the one before"""
    rng, out = np.random.default_rng(seed), [0.]
    while len(out) <= n:
        a = rng.uniform(-180, 180)
        if abs(wrap(a - out[-1])) >= 45:
            out.append(a)
    return np.repeat(out[1:], round(STAY / STEP))


def exams(brain, cord, kind):
    """awake, nothing learning, no twitches"""
    def fresh():
        brain.rest()
        cord.now[:], cord.usual[:], cord.mark[:], cord.left[:] = 0, 0, 0, 0
        return Ears(kind)

    out = {}
    for name, kw in (("both", {}), ("silent", dict(sound=False)), ("blind", dict(sight=False))):      # the dot moves, on the paths of F01
        out[name] = [dict(path=seed, speed=speed, front=float((np.abs(live(brain, fresh(), cord, l02.path(seed, 20, speed), False, False, True, **kw)[50:]) < 60).mean()))
                     for seed, speed in EXAM[:3]]
    per = round(STAY / STEP)
    for name, kw in (("still", {}), ("still_blind", dict(sight=False))):                               # the dot sounds and stays: this eye cannot see it
        e = np.abs(live(brain, fresh(), cord, places(801), False, False, True, **kw)).reshape(-1, per)
        reach = [float(np.argmax(r < NEAR) * STEP) if (r < NEAR).any() else float("inf") for r in e]
        out[name] = dict(facing=float((e[:, per // 2:] < NEAR).mean()), reached=int(np.isfinite(reach).sum()), seconds=float(np.median(reach)),
                         end=[round(float(r[-10:].mean()), 1) for r in e])
    return out


def ways(kind):
    """+1 if the unit alone turns the gaze to the left, -1 to the right"""
    out = []
    for u in range(Ears(kind).units):
        b = Ears(kind)
        x = np.zeros(b.units)
        x[u] = 1
        for _ in range(5):
            b.act(x)
        out.append(np.sign(b.gaze()))
    return np.array(out)


def life(job):
    j = dict(nest=5., awake=5., eta=.5) | job
    dn, seed, kind, arm = G["dn"], j["seed"], j["body"], j["arm"]
    brain, bd = G["net"][0].twin(3000 + seed), Ears(kind)
    cord = Deaf(len(dn) + 2, bd.units, np.append(G["sign"][dn], [1., 1.]), 3000 + seed, j["eta"])
    cord.hears = np.ones(len(dn) + 2, bool)
    if arm == "sorda":
        cord.hears[-2:] = False
    sight, way, per, keep, k = arm != "ciega", ways(kind), round(60 / STEP), [], 0
    other = np.load(OUT / j["name"] / f"oido_{kind}_{j['other']}.npz")["spikes"][:, -2:].astype(float) if arm == "ajena" else None
    ears = lambda: [[round(float(cord.w[way == s, len(dn) + c].sum()), 3), round(float(cord.w[way == -s, len(dn) + c].sum()), 3)] for c, s in ((0, 1), (1, -1))]

    def stretch(path, drive, apart):
        nonlocal k
        e = live(brain, bd, cord, path, True, True, drive, keep, None if other is None else other[k:k + len(path)], sight=sight, apart=apart)
        k += len(path)
        return e

    def examined():
        hold = (cord.now.copy(), cord.usual.copy(), cord.mark.copy(), cord.left.copy(), cord.twitch.copy())
        out = exams(brain, cord, kind)
        cord.now, cord.usual, cord.mark, cord.left, cord.twitch = hold
        brain.rest()
        return out

    rows, stage, name = [], {}, None
    for name, minutes, path, drive in (("nest", j["nest"], still(5000 + seed, j["nest"] * 60), False), ("awake", j["awake"], l02.path(6000 + seed, j["awake"] * 60), True)):
        loose = l02.path(6500 + seed, minutes * 60) if arm == "suelta" else None
        for m in range(round(minutes)):
            e = np.abs(stretch(path[m * per:(m + 1) * per], drive, None if loose is None else loose[m * per:(m + 1) * per]))
            rows.append(dict(stage=name, minute=m + 1, front=round(float((e < 60).mean()), 2), half=round(float((e < 90).mean()), 2), ears=ears()))
        if minutes:
            stage[name] = examined()
    last = stage["awake" if "awake" in stage else "nest"]
    j.update(along=rows, exam=stage, both=front(last["both"]), silent=front(last["silent"]), blind=front(last["blind"]), still=last["still"]["facing"],
             still_blind=last["still_blind"]["facing"], reached=last["still"]["reached"], seconds=last["still"]["seconds"], ears=ears(),
             room=[round(float(x), 2) for x in cord.w.sum(1)], wired=int((cord.s[:, :len(dn)].max(0) > .01).sum()))
    if "nest" in stage and "awake" in stage:
        j["nest_blind"], j["nest_both"] = front(stage["nest"]["blind"]), front(stage["nest"]["both"])
    name = f"{arm}_{kind}_{seed}"
    (OUT / j["name"]).mkdir(parents=True, exist_ok=True)
    np.savez_compressed(OUT / j["name"] / name, s=cord.s, spikes=np.array(keep, "u1"), dn=dn, way=way)
    (OUT / j["name"] / f"{name}.json").write_text(json.dumps(j))
    return j


def parse(name, spec):
    arm, kind, seeds, *rest = spec.split()
    extra = {k: float(v) for k, v in (x.split("=") for x in rest)}
    seeds = [int(s) for s in seeds.split(",")]
    return [dict(name=name, arm=arm, body=kind, seed=s, other=seeds[(i + 1) % len(seeds)]) | extra for i, s in enumerate(seeds)]


def show(j):
    a = [r for r in j["along"] if r["stage"] == "awake"]
    print(f"{j['arm']:6s} {j['body']:6s} seed {j['seed']:3d}  dot moving: front {j['both']:.2f}, silent {j['silent']:.2f}, eye cut {j['blind']:.2f}"
          + (f" (after the nest: {j['nest_both']:.2f}, eye cut {j['nest_blind']:.2f})" if "nest_blind" in j else "")
          + f" | sound that stays: facing it {j['still']:.2f} of the time (eye cut {j['still_blind']:.2f}), reached {j['reached']} of 10 in {j['seconds']:.1f} s"
          f" | each ear's contacts [to its side, away] {j['ears']} | awake by minutes: in front {[r['front'] for r in a]}, sound in the front half {[r['half'] for r in a]},"
          f" left ear {[r['ears'][0] for r in a]} | room {j['room']} | descending cells wired {j['wired']}", flush=True)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name = time.time(), sys.argv[1]
    jobs = [j for spec in sys.argv[2:] for j in parse(name, spec)]
    ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(life, jobs, chunksize=1):
            show(r)
    print(round(time.time() - t), "s")
