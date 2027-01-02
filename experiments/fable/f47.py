"""F47 · Do the female fly's own arousal cells open pursuit both ways, in cords that have not been tried with them? And where do they act?

In F26 three cords followed a circling ball to both sides with pC1d and pC1e fired (read again by the ball's way on 2 January). Hunger,
in the seven cords of F22, follows to one side only (F41). Here the seven cords of F22, sated, with pC1d and pC1e at 100 Hz; with pC1c;
and with hunger and pC1d, pC1e together. Firing cells by programme is a bench control.

python -m experiments.fable.f26 f47 "91,...,97 speed=60 state=pC1d+pC1e source=f22" ...      the closed-loop runs (the runner of F26)
python -m experiments.fable.f47 banco "ARM SPEED DRAW" ...      open loop as in F45 (robot held still); arms: the keys of ARMS
python -m experiments.fable.f47 sigue NAME "SEEDS cut=entrance|out [state=pC1d+pC1e]"      closed loop with the state cells' direct contacts cut
python -m experiments.fable.f47 cuenta                            direct contacts of the state cells, from the map alone
python -m experiments.fable.f47 tabla
"""
import json
import os
import sys
from pathlib import Path

import numpy as np

from experiments.lazo.world import STEP, Motion, wrap

from . import f26, f45_banco
from .f01 import G, ready
from .f06 import own
from .f09 import Late
from .f17 import body
from .f19 import AHEAD, OUT, WALK
from .f26 import FAR, SKIP, TURNS
from .sentidos import WAY

DIR = Path("out/fable/sentidos/f47")
ARMS = dict(aroused=("pC1d+pC1e", 0., ""), aroused_hungry=("pC1d+pC1e", 100., ""), pC1c=("pC1c", 0., ""),
            pC1a_pC1c=("pC1a+pC1c", 0., ""), no_entrance=("pC1d+pC1e", 0., "entrance"), no_out=("pC1d+pC1e", 0., "out"))
RUNS = (("sated (F26c)", "f26c", "none", 0.), ("hungry (F26c)", "f26c", "none", 100.), ("pC1d + pC1e", "f47", "pC1d+pC1e", 0.), ("pC1c", "f47", "pC1c", 0.), ("hungry and pC1d + pC1e", "f47", "pC1d+pC1e", 100.),
        ("pC1a + pC1c", "f47", "pC1a+pC1c", 0.), ("pC1d + pC1e, not on the entrance", "f47_entrance", "pC1d+pC1e", 0.), ("pC1d + pC1e, not on output cells", "f47_out", "pC1d+pC1e", 0.))


def cut(brain, names, where):
    """silence the direct contacts of the state cells on the 142 cells at the eye's entrance (F40), or on the output cells"""
    if where:
        f, net = G["fly"], G["net"][0]
        to = np.zeros(f.n, bool)
        to[np.load("out/fable/sentidos/f40_empuje.npz")["entrada"] if where == "entrance" else G["dn"]] = True
        row = np.repeat(np.arange(f.n, dtype="i4"), np.diff(net.ptr))
        brain.w[np.flatnonzero(np.isin(f.type, names.split("+"))[row] & to[net.dst])] = 0
    return brain


def follow(job):
    where, names = job.pop("cut"), job.setdefault("state", "pC1d+pC1e")
    f26.own = lambda net, seed: cut(own(net, seed), names, where)
    return f26.follow(job | dict(name=f"f47_{where}", speed=60., source="f22"))


def bench(arm, speed, draw):
    """F45's pass with state cells fired: the robot is held still and the ball goes round it"""
    f, lc, dn = G["fly"], G["lc"], G["dn"]
    names, hz, where = ARMS[arm]
    b, brain = body("libre"), cut(own(G["net"][0], 3000 + draw), names, where)
    cords = []
    for k in range(91, 98):
        s = np.load(OUT / "f22" / f"azucar_libre_{k}.npz")["s"]
        c = Late(len(dn), b.units, G["sign"][dn], 1, .5, tuple(range(1, len(s) + 1)))
        c.s[:] = s
        cords.append(c)
    walk, state = np.flatnonzero(f.type == WALK), np.flatnonzero(np.isin(f.type, names.split("+")))
    eye, rover, rng = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), b.model.body("rover").id, np.random.default_rng(8000 + draw)
    cells, a, way = np.r_[lc, walk, state], rng.uniform(-180, 180), rng.choice([-1, 1])
    bear, going, ask = [], [], []
    for i in range(round(60 / STEP)):
        pos = b.d.xpos[rover][:2].copy()
        d = way * (-1) ** (i * STEP // TURNS)
        a += d * speed * STEP
        at = pos + FAR * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        b.d.mocap_pos[0] = [at[0], at[1], .17]
        n = brain.run(STEP * 1e3, cells, np.r_[eye(b.look()) * 100., np.full(len(walk), hz), np.full(len(state), 100.)])[dn]
        ask.append([float(c.step(n, False, False, None, True) @ WAY) for c in cords])
        b.act(np.zeros(b.units))
        bear.append(float(wrap(a - b.gaze())))
        going.append(d)
    k = round(SKIP / STEP)
    DIR.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(DIR / f"{arm}_{speed:g}_{draw}", bear=np.array(bear[k:], "f4"), going=np.array(going[k:], "i1"), ask=np.array(ask[k:], "f4"))
    print(arm, speed, draw, "done", flush=True)


def count():
    f, net, dn = G["fly"], G["net"][0], G["dn"]
    entrance, lc = set(np.load("out/fable/sentidos/f40_empuje.npz")["entrada"].tolist()), set(G["lc"].tolist())
    out = set(dn.tolist())
    print("direct contacts (mV / 0.275) of each state cell: on the 142 cells at the eye's entrance | on the 1,303 output cells | on LC10a | on anything")
    for t in ("pC1d", "pC1e", "pC1c", WALK):
        for c in np.flatnonzero(f.type == t):
            d, w = net.dst[net.ptr[c]:net.ptr[c + 1]], np.abs(net.w[net.ptr[c]:net.ptr[c + 1]]) / .275
            on = lambda s: float(w[[int(x) in s for x in d]].sum())
            print(f"  {t:6s} {f.side[c]:5s} | {on(entrance):5.0f} | {on(out):5.0f} | {on(lc):4.0f} | {w.sum():6.0f}")


def by_way(name, state, hz):
    got = {}
    for p in sorted((OUT / name).glob(f"*_hz{hz:g}_{state}.json")):
        j = json.loads(p.read_text())
        if j.get("brain", 1) == 0 or j["speed"] != 60:
            continue
        z = np.load(p.with_suffix(".npz"))
        rng = np.random.default_rng(8000 + j["seed"])
        rng.uniform(-180, 180)
        i = np.arange(len(z["bear"])) + round(SKIP / STEP)
        left = rng.choice([-1, 1]) * (-1) ** (i * STEP // TURNS) > 0
        ok, c = np.abs(z["bear"]) < AHEAD, np.abs(z["bear"]) < 5
        got[j["seed"]] = (ok[left].mean(), ok[~left].mean(), z["ask"][c].mean() if c.sum() > 25 else np.nan)
    return got


def table():
    print("closed loop, cords 91..97, ball at 60 deg/s | ball ahead while it goes left | while it goes right | both 0.70 or more, of 7 | turn asked with the ball within 5 deg (+ left)")
    for label, name, state, hz in RUNS:
        g = by_way(name, state, hz)
        s = sorted(g)
        if s:
            print(f"{label:33s} | " + " ".join(f"{g[k][0]:.2f}" for k in s) + " | " + " ".join(f"{g[k][1]:.2f}" for k in s) + f" | {sum(min(g[k][:2]) >= .7 for k in s)} | " + " ".join(f"{g[k][2]:+.2f}" for k in s))
    for speed in (60., 30.):
        f45_banco.DIR = Path("out/fable/sentidos/f45")
        ref = f45_banco.read("sated", speed)
        f45_banco.DIR = DIR
        print(f"\nopen loop, ball at {speed:.0f} deg/s, median of the seven cords (range): asked with the ball dead ahead | minus sated, each cord | slope, times the sated one | draws")
        print(f"{'sated (F45)':16s} | {np.median(ref['centre']):+.2f}")
        for arm in ARMS:
            r = f45_banco.read(arm, speed)
            if r:
                ratio = r["gain"] / ref["gain"]
                print(f"{arm:16s} | {np.median(r['centre']):+.2f} ({r['centre'].min():+.2f} to {r['centre'].max():+.2f}) | " + " ".join(f"{x:+.2f}" for x in r["centre"] - ref["centre"])
                      + f" | {np.median(ratio):.2f} ({ratio.min():.2f} to {ratio.max():.2f}) | {r['draws']}")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    if sys.argv[1] == "tabla":
        table()
        sys.exit()
    ready([0])
    if sys.argv[1] == "cuenta":
        count()
        sys.exit()
    if sys.argv[1] == "sigue":
        for spec in sys.argv[2:]:
            seeds, *rest = spec.split()
            for s in seeds.split(","):
                f26.show(follow(dict(seed=int(s)) | dict(x.split("=") for x in rest)))
        sys.exit()
    for spec in sys.argv[2:]:
        arm, speed, draw = spec.split()
        bench(arm, float(speed), int(draw))
