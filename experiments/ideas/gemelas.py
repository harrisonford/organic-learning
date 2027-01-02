"""H18: do twins even out by themselves? Bench with spikes, no robot. The case is the hole of the right MBON32 (the plasticity line's lopsided flight).
A "thing" is a fifth of the KCg-d of one side, drawn by lot, firing at 100 Hz. Every output cell of the learning centre (MBON) has a bias of its own, 0 at first
and 5 mV at most either way. In each round a thing shows on the left and another on the right; each cell compares its mean firing over the two with the mean of
its type and moves its bias towards it (intrinsic excitability with a set point shared by twins). Then, with new things, the flight the Fable line's cords ask for
is read on each side (+ = turn left; a thing on the right should turn the robot left, away).
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.   gemelas.py CORD.npz [CORD.npz ...] [rounds] [scale]"""
import sys

import numpy as np

from recorte import WAY, fire

from experiments.lazo.brain import Fly, Spikes

CORDS = [a for a in sys.argv[1:] if a.endswith(".npz")]
ROUNDS, STEP, TOP = next((int(a) for a in sys.argv[1:] if a.isdigit()), 8), .15, 5.         # mV of bias per Hz away from the type's mean
SCALE = "scale" in sys.argv                                                                  # instead of a bias, each cell multiplies the contacts it receives (4 times at most)
fly = Fly()
m, dn, sign = fly.graph(), np.load(CORDS[0])["dn"], fly.sign()
m.data = m.data.astype("f4")
cord = lambda s: s.sum(0) if s.ndim == 3 else s
pull = np.mean([WAY @ cord(np.maximum(np.load(p)["s"], 0)) * sign[dn] / 100 for p in CORDS], 0)
types, side = fly.type.astype(str), fly.side.astype(str)
kc = {s: fly.pick("KCg-d", s) for s in ("left", "right")}
mb = np.flatnonzero(np.char.startswith(types, "MBON"))
kind = np.unique(types[mb], return_inverse=True)[1]
whole, bias, grow, base = Spikes(m), np.zeros(len(mb), "f4"), np.ones(len(mb), "f4"), m.data.copy()


def scaled(f):
    """the brain with what each MBON cell receives multiplied by its own factor"""
    k = np.ones(fly.n, "f4")
    k[mb] = f
    g = m.copy()
    g.data = (base * k[m.indices]).astype("f4")
    return Spikes(g)


def things(seed):
    rng = np.random.default_rng(seed)
    return [rng.permutation(kc[s])[:round(len(kc[s]) / 5)] for s in ("left", "right")]


def show(seed, b, first, brain=None):
    return fire(brain or whole, [(c, 100., mb, b) for c in things(seed)], first=first)        # cells x (thing on the left, thing on the right)


def read(b, seeds=(901, 902, 903), brain=None):
    r = np.mean([show(s, b, 5001 + 1000 * k, brain) for k, s in enumerate(seeds)], 0)
    t = pull @ r[dn]
    cell = lambda name, s: float(r[fly.pick(name, s)].mean(0)[0 if s == "left" else 1])       # firing with the thing on its own side
    return t, {n: (cell(n, "left"), cell(n, "right")) for n in ("MBON27", "MBON32", "MBON35")}, r


t0, c0, r0 = read(bias)
print(f"{len(mb)} MBON cells of {kind.max() + 1} types; {ROUNDS} rounds; {len(CORDS)} cords")
print(f"before: a thing on the left asks {t0[0]:+.3f}, on the right {t0[1]:+.3f} (+ = turn left); flight from the right over flight from the left x{abs(t0[1] / t0[0]):.2f} | " + ", ".join(f"{n} with the thing on its side L {a:.0f} R {b:.0f} Hz" for n, (a, b) in c0.items()))
brain = None
for k in range(ROUNDS):
    r = show(100 + k, bias, 3001 + 1000 * k, brain)[mb].mean(1)
    aim = (np.bincount(kind, r) / np.bincount(kind))[kind]
    if SCALE:
        grow = np.clip(grow * (1 + .05 * np.clip(aim - r, -10, 10)), .25, 4.).astype("f4")
        brain = scaled(grow)
    else:
        bias = np.clip(bias + STEP * (aim - r), -TOP, TOP).astype("f4")
t1, c1, r1 = read(bias, brain=brain)
if SCALE:
    print("what each cell receives, multiplied by: " + ", ".join(f"{types[mb[i]]} {side[mb[i]][0]} x{grow[i]:.2f}" for i in np.argsort(-np.abs(np.log(grow)))[:10]) + f"; at a limit: {int(((grow >= 4) | (grow <= .25)).sum())} of {len(mb)}")
print(f"after:  a thing on the left asks {t1[0]:+.3f}, on the right {t1[1]:+.3f}; flight from the right over flight from the left x{abs(t1[1] / t1[0]):.2f} | " + ", ".join(f"{n} L {a:.0f} R {b:.0f} Hz" for n, (a, b) in c1.items()))
moved = np.argsort(-np.abs(bias))[:8]
print("the largest biases, mV: " + ", ".join(f"{types[mb[i]]} {side[mb[i]][0]} {bias[i]:+.1f}" for i in moved) + f"; at the limit: {int((np.abs(bias) >= TOP).sum())} of {len(mb)}")
for n in ("MBON32", "MBON35", "MBON27"):
    print(f"   {n}: bias left {bias[np.isin(mb, fly.pick(n, 'left'))].mean():+.2f}, right {bias[np.isin(mb, fly.pick(n, 'right'))].mean():+.2f} mV")
out = fly.kind == "descending"
for label, r in (("before", r0), ("after", r1)):
    print(f"{label}: output cells in all, thing on the left: left {r[out & (side == 'left'), 0].sum():.0f} right {r[out & (side == 'right'), 0].sum():.0f} Hz; thing on the right: left {r[out & (side == 'left'), 1].sum():.0f} right {r[out & (side == 'right'), 1].sum():.0f} Hz")
