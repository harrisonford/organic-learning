"""F49 · With the robot's eye also on the sibling cells LC10d: does the sight of the ball light the fly's arousal cell, and does the
sated robot then follow it? Nothing is fired by programme; nothing learns. The runner of F26 with a wider eye and a reading of pC1d, pC1e.

python -m experiments.fable.f49 NAME "SEEDS eye=LC10a+LC10d [mute=pC1d speed=60 hz=0 gain=100]" ...      results in out/fable/f19/f49_NAME
python -m experiments.fable.f49 tabla
"""
import json
import os
import sys

import numpy as np

from experiments.lazo.world import STEP, Motion, wrap

from .f01 import G, ready
from .f06 import own
from .f09 import Late
from .f17 import body
from .f19 import AHEAD, OUT, WALK
from .f26 import FAR, SKIP, TURNS
from .sentidos import WAY

READ = ("pC1e right", "pC1d right", "pC1e left", "pC1d left")
ARMS = (("LC10a alone, sated (F26c)", "f26c"), ("LC10a and LC10d", "f49_ad"), ("LC10d alone", "f49_d"), ("LC10a and LC10e", "f49_ae"), ("LC10a and LC10b", "f49_ab"),
        ("LC10a and LC10d, pC1d silenced", "f49_ad_mudo"), ("LC10a and LC10d, hungry", "f49_ad_hambre"),
        ("LC10a alone, eye twice as strong", "f49_a_doble"), ("LC10a and LC10d, eye half as strong", "f49_ad_mitad"),
        ("LC10a alone, twice as strong, hungry", "f49_a_doble_hambre"))


def follow(job):
    j = dict(speed=60., hz=0., eye="LC10a+LC10d", mute="", seconds=60., source="f22", arm="azucar", gain=100.) | job
    seed, f, dn, net = j["seed"], G["fly"], G["dn"], G["net"][0]
    s, b, brain = np.load(OUT / j["source"] / f"{j['arm']}_libre_{seed}.npz")["s"], body("libre"), own(net, 3000 + seed)
    cord = Late(len(dn), b.units, G["sign"][dn], 3000 + seed, .5, tuple(range(1, len(s) + 1)))
    cord.s[:] = s
    if j["mute"]:                                                   # every contact these cells make is set to zero
        row = np.repeat(np.arange(f.n, dtype="i4"), np.diff(net.ptr))
        brain.w[np.flatnonzero(np.isin(f.type, j["mute"].split("+"))[row])] = 0
    lc = np.concatenate([G["lc"] if t == "LC10a" else np.flatnonzero(f.type == t) for t in j["eye"].split("+")])     # LC10a in the order the cords grew with
    assert np.isfinite(G["az"][lc]).all() and np.isfinite(G["el"][lc]).all()
    walk, state = np.flatnonzero(f.type == WALK), np.flatnonzero(np.isin(f.type, ("pC1d", "pC1e")))
    assert [f"{f.type[c]} {f.side[c]}" for c in state] == list(READ)
    eye, rover, rng = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), b.model.body("rover").id, np.random.default_rng(8000 + seed)
    cells, a, way = np.r_[lc, walk], rng.uniform(-180, 180), rng.choice([-1, 1])
    r = dict(bear=[], ask=[], fired=[], eye=[])
    for i in range(round(j["seconds"] / STEP)):
        pos = b.d.xpos[rover][:2].copy()
        a += way * (-1) ** (i * STEP // TURNS) * j["speed"] * STEP
        at = pos + FAR * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        b.d.mocap_pos[0] = [at[0], at[1], .17]
        see = eye(b.look())
        n = brain.run(STEP * 1e3, cells, np.r_[see * j["gain"], np.full(len(walk), j["hz"])])
        u = cord.step(n[dn], False, False, None, True)
        b.act(u)
        for k, v in zip(r, (float(wrap(a - b.gaze())), float(u @ WAY), n[state].copy(), float(see.sum()))):
            r[k].append(v)
    r = {k: np.array(v)[round(SKIP / STEP):] for k, v in r.items()}
    near = np.abs(r["bear"]) < AHEAD
    j["read"] = dict(ahead=round(float(near.mean()), 3), err=round(float(np.abs(r["bear"]).mean()), 1), hz=(r["fired"].mean(0) / STEP).round(1).tolist(),
                     hz_ahead=(r["fired"][near].mean(0) / STEP).round(1).tolist() if near.sum() > 25 else None, eye=round(float(r["eye"].mean()), 2))
    (OUT / f"f49_{j['name']}").mkdir(parents=True, exist_ok=True)
    stem = OUT / f"f49_{j['name']}" / f"{seed}_speed{j['speed']:g}_hz{j['hz']:g}_none"
    np.savez_compressed(f"{stem}.npz", bear=r["bear"].astype("f4"), ask=r["ask"].astype("f4"), fired=r["fired"].astype("i1"))
    stem.with_name(stem.name + ".json").write_text(json.dumps(j))
    h = j["read"]
    print(f"{j['name']:10s} cord {seed} | eye {j['eye']:12s}{' mute ' + j['mute'] if j['mute'] else ''} | ball ahead {h['ahead']:.2f}, off by {h['err']:5.1f} deg | Hz of {', '.join(READ)}: "
          + " ".join(f"{x:5.1f}" for x in h["hz"]) + " | summed eye drive " + f"{h['eye']:.2f}", flush=True)
    return j


def table():
    print("closed loop, cords 91..97, ball at 60 deg/s, nothing fired by programme | ball ahead while it goes left | while it goes right | both 0.70 or more | Hz of pC1d right, left (median of the cords)")
    for label, name in ARMS:
        got = {}
        for p in sorted((OUT / name).glob("*_speed60_hz*_none.json")):
            j = json.loads(p.read_text())
            if j.get("brain", 1) == 0 or (name == "f26c" and j["hz"]):
                continue
            z = np.load(p.with_suffix(".npz"))
            rng = np.random.default_rng(8000 + j["seed"])
            rng.uniform(-180, 180)
            i = np.arange(len(z["bear"])) + round(SKIP / STEP)
            left = rng.choice([-1, 1]) * (-1) ** (i * STEP // TURNS) > 0
            ok = np.abs(z["bear"]) < AHEAD
            got[j["seed"]] = (ok[left].mean(), ok[~left].mean(), j["read"].get("hz", [np.nan] * 4))
        if got:
            s = sorted(got)
            hz = np.median([got[k][2] for k in s], 0)
            print(f"{label:32s} | " + " ".join(f"{got[k][0]:.2f}" for k in s) + " | " + " ".join(f"{got[k][1]:.2f}" for k in s) + f" | {sum(min(got[k][:2]) >= .7 for k in s)} of {len(s)} | {hz[1]:.1f}, {hz[3]:.1f}")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    if sys.argv[1] == "tabla":
        table()
        sys.exit()
    ready([0])
    for spec in sys.argv[2:]:
        seeds, *rest = spec.split()
        opt = {k: (v if k in ("eye", "mute", "source", "arm") else float(v)) for k, v in (x.split("=") for x in rest)}
        for s in seeds.split(","):
            follow(dict(name=sys.argv[1], seed=int(s)) | opt)
