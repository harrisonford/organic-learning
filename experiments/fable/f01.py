"""F01: does the fly's brain find its own motors? The cord is born blank (cordon.py) in a body it was not born for (cuerpo.py).
Nothing in the brain changes. No cell is named as steering, no cell is named as judge, no motor is named as turning.
A life: asleep for some minutes (the cord's drive cut, the units twitching, the rule running, the dot moving around), then awake for the exam.

arms    sueno    the contacts form asleep, from the life's own descending cells
        vigilia  the same rule while awake and acting: the cells drive the units through what is already wired, and the units also twitch
        ajena    asleep, but the rule hears the descending cells of another life (same statistics, not the consequence of its own twitches)
        alreves  asleep, the rule turned around: a contact is favoured if the cell fires MORE after the unit's twitch
        mano     no cord: the interface written by hand in L02 (five cell types of Yang et al. 2024, fixed mixer), for reference
        nacer    the blank cord, never taught
python -m experiments.fable.f01 NAME "ARM BODY WIRING SEEDS [key=value ...]" ...      results in out/fable/f01/NAME
    e.g.  piloto "sueno eje 0 1,2,3 minutes=5"
"""
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from experiments.lazo import l02
from experiments.lazo.brain import Spikes
from experiments.lazo.world import STEP, Motion

from .cordon import Cord
from .cuerpo import Body, wrap

G = l02.G
OUT = Path("out/fable/f01")
GAIN = 3.                                       # deg/s per Hz, the hand-made interface as L05 uses it
EXAM = ((701, 75.), (702, 75.), (703, 75.), (704, 40.), (705, 110.))          # paths never lived: seed, deg/s of the dot. 40 and 110 were never seen
BODY = dict(eje={}, torre={}, ambos={}, libre={}, debil=dict(kind="eje", strength=(.3, 1.)), tardio=dict(kind="eje", lag=5),
            debil_torre=dict(kind="torre", strength=(.4,)))


def body(name):
    return Body(**({"kind": name} | BODY[name]))


def hand(n, rate):
    f = G["read"]
    now = np.array([sum(s * n[ix].mean() for ix, s in f[k]) for k in ("left", "right")]) / STEP
    rate += (now - rate) * STEP / .05
    return GAIN * (rate[0] - rate[1])


def live(brain, b, cord, path, learn, twitch, heard=None, arm="sueno", keep=None, drive=True):
    """one stretch of life. Returns error (deg, dot minus gaze), the commands sent and the gaze, per step."""
    f, lc, dn = G["fly"], G["lc"], G["dn"]
    eye, rate, err, cmd, gaze = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), np.zeros(2), [], [], []
    for i, a in enumerate(np.radians(path)):
        b.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
        n = brain.run(STEP * 1e3, lc, eye(b.look()) * 100.)
        if arm == "mano":
            c = b.hand(hand(n, rate))
        else:
            c = b.act(cord.step(n[dn], learn, twitch, None if heard is None else heard[i % len(heard)], drive))
        if keep is not None:
            keep[0].append(np.minimum(n[dn], 255).astype("u1"))
            keep[1].append(cord.twitch > 0)
        gaze.append(b.gaze())
        err.append(wrap(np.degrees(a) - gaze[-1]))
        cmd.append(c)
    return np.array(err, "f4"), np.array(cmd, "f4"), np.array(gaze)


def exam(brain, name, cord, arm, paths=EXAM):
    out = []
    for seed, speed in paths:
        brain.rest()
        b = body(name)
        if cord is not None:
            cord.now[:], cord.usual[:], cord.mark[:], cord.left[:] = 0, 0, 0, 0
        err, cmd, gaze = live(brain, b, cord, l02.path(seed, 20, speed), False, False, arm=arm)
        e = np.abs(err[50:])
        out.append(dict(path=seed, speed=speed, ahead=float((e < 30).mean()), front=float((e < 60).mean()), err=float(np.median(e)),
                        effort=float(np.abs(cmd / b.top).mean()), still=float((np.abs(np.diff(gaze[50:])) < .02).mean()),
                        turned=float(np.abs(np.diff(gaze[50:])).sum() / (len(gaze) - 50) / STEP)))
    return out


def life(job):
    j = dict(minutes=10., eta=.5, room=2., every=2., size=1., at="2,5") | job
    f, dn = G["fly"], G["dn"]
    brain = G["net"][j["wiring"]].twin(3000 + j["seed"])
    b = body(j["body"])
    cord = Cord(len(dn), b.units, G["sign"][dn], 3000 + j["seed"], -j["eta"] if j["arm"] == "alreves" else j["eta"], j["room"], j["every"], j["size"])
    name = f"{j['arm']}_{j['body']}_{j['wiring']}_{j['seed']}"
    heard = None
    if j["arm"] == "ajena":
        heard = np.load(OUT / j["name"] / f"sueno_{j['body']}_{j['wiring']}_{j['other']}.npz")["spikes"]
    curve, snaps, keep, along = [], [], ([], []), {}
    if j["arm"] in ("sueno", "vigilia", "ajena", "alreves"):
        path = l02.path(5000 + j["seed"], j["minutes"] * 60)
        per, at = round(60 / STEP), [int(x) for x in str(j["at"]).split(",") if x]
        for k in range(0, len(path), per):
            err = live(brain, b, cord, path[k:k + per], True, True, None if heard is None else heard[k:k + per], keep=keep, drive=j["arm"] == "vigilia")[0]
            curve.append(round(float((np.abs(err) < 60).mean()), 2))
            snaps.append(cord.s.copy())
            minute = k // per + 1
            if minute in at and minute < j["minutes"]:                    # how far it has got: a short exam on a fresh body, then back to its life
                hold = (cord.now.copy(), cord.usual.copy(), cord.mark.copy(), cord.left.copy(), cord.twitch.copy())
                along[minute] = round(float(np.mean([r["front"] for r in exam(brain, j["body"], cord, j["arm"], EXAM[:3])])), 2)
                cord.now, cord.usual, cord.mark, cord.left, cord.twitch = hold
                brain.rest()
    rows = exam(brain, j["body"], None if j["arm"] == "mano" else cord, j["arm"])
    j["exam"], j["along"] = rows, along
    for k in ("ahead", "front", "err", "effort", "still", "turned"):
        j[k] = float(np.mean([r[k] for r in rows[:3]]))
        j[k + "_unseen"] = float(np.mean([r[k] for r in rows[3:]]))
    j["curve"] = curve
    w = cord.s
    j["wired"] = int((w.max(0) > .01).sum())
    top = np.argsort(-np.abs(w).sum(0))[:16]
    j["top"] = [(str(f.type[dn[c]]), str(f.side[dn[c]]), [round(float(x), 3) for x in w[:, c]]) for c in top if np.abs(w[:, c]).sum() > 0]
    (OUT / j["name"]).mkdir(parents=True, exist_ok=True)
    np.savez_compressed(OUT / j["name"] / name, s=w, snaps=np.array(snaps, "f4"), spikes=np.array(keep[0], "u1"), twitch=np.array(keep[1], bool), dn=dn)
    (OUT / j["name"] / f"{name}.json").write_text(json.dumps(j))
    return j


def ready(wirings):
    l02.ready([0])
    f = G["fly"]
    G["dn"] = np.flatnonzero(f.kind == "descending")
    G["sign"] = f.sign()
    for w in wirings:
        if w and w not in G["net"]:
            G["net"][w] = Spikes(f.graph(w))
            G["net"][w].w *= np.float32(3)                       # the strength at which rewired brains move the robot, L03


def parse(name, spec):
    arm, bod, wiring, seeds, *rest = spec.split()
    extra = {k: v if k == "at" else float(v) for k, v in (x.split("=") for x in rest)}
    seeds = [int(s) for s in seeds.split(",")]
    jobs = [dict(name=name, arm=arm, body=bod, wiring=int(wiring), seed=s) | extra for s in seeds]
    if arm == "ajena":
        for i, j in enumerate(jobs):
            j["other"] = seeds[(i + 1) % len(seeds)]
    return jobs


def show(j):
    print(f"{j['arm']:7s} {j['body']:7s} {j['wiring']:4d} seed {j['seed']:3d}  front {j['front']:.2f} ahead {j['ahead']:.2f} err {j['err']:5.1f} effort {j['effort']:.2f}"
          f" still {j['still']:.2f} | unseen speeds front {j['front_unseen']:.2f} | cells wired {j['wired']:3d} | exam along the way {j['along']}"
          + (f" | in front while it learned {j['curve']}" if j["arm"] == "vigilia" else ""), flush=True)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name = time.time(), sys.argv[1]
    jobs = [j for spec in sys.argv[2:] for j in parse(name, spec)]
    ready({j["wiring"] for j in jobs})
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(life, jobs, chunksize=1):
            show(r)
    print(round(time.time() - t), "s")
