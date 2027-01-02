"""Does this brain let the stronger eye quiet the weaker one? No robot: the LC10a of each eye are made to fire at a set rate, and the turn the
cord of a finished life would ask for is read. If the brain only adds, turn(L, R) = turn(L, 0) + turn(0, R).
The descending cells of each eye are those that tell the side of a twitch in mirada.py (seed 1).
python -m experiments.fable.cruce out/fable/f11/piloto/sueno_eje_1.npz"""
import sys
import numpy as np
from experiments.lazo.world import STEP
from experiments.fable.f01 import G, ready
from experiments.fable.f06 import own
from experiments.fable.cordon import FULL

ready([0])
f, lc, dn = G["fly"], G["lc"], G["dn"]
left = f.side[lc] == "left"
w = np.maximum(np.load(sys.argv[1])["s"], 0)                 # units x descending
sign = G["sign"][dn]
way = np.array([-1, 1, 1, -1])                               # + = the unit turns left
rates = [0, 5, 10, 20, 40]
brain = own(G["net"][0], 3001)
turn, fired = np.zeros((5, 5)), np.zeros((5, 5, 2))
z = np.load("out/fable/mirada/1.npz")["side"][dn]
gl, gr = z > 4.5, z < -4.5                                   # descending that fire after a left turn (right eye) / after a right turn (left eye)
for i, a in enumerate(rates):
    for k, b in enumerate(rates):
        brain.rest()
        hz, n = np.where(left, a, b).astype(float), np.zeros(len(dn))
        for t in range(175):
            c = brain.run(STEP * 1e3, lc, hz)[dn]
            if t >= 25:
                n += c
        r = n / (150 * STEP)
        turn[i, k] = way @ (w @ (r * sign / FULL))
        fired[i, k] = r[gr].mean(), r[gl].mean()
np.set_printoptions(precision=2, suppress=True, linewidth=200)
print("rows: left eye at", rates, "Hz; columns: right eye at", rates, "Hz")
print("turn asked by the cord (+ left):\n", turn)
print("what adding the two eyes alone would give:\n", turn[:, :1] + turn[:1, :])
print("descending cells fed by the LEFT eye (Hz):\n", fired[:, :, 0])
print("descending cells fed by the RIGHT eye (Hz):\n", fired[:, :, 1])
