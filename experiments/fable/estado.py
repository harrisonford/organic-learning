"""F25 · Does a state of the fly open the eye's way down? Bench: no robot, nothing learns; programmed firing is a bench control.

A female fly that turns aggressive follows fly-sized objects with her eyes more: the state reaches the pathway of the object detectors
(LC10a among them) by three wiring motifs read from the connectome (Schretter et al. 2025, doi 10.1038/s41586-024-08255-6). The cells that
set that state in the female, pC1d and pC1e, are in the map. Here: the LC10a of one side fire alone, then with the state cells firing too,
and what the eye adds to the output cells is read through cords that robots grew (the turn towards the side that fires, and the push).

python -m experiments.fable.estado CORD.npz [CORD.npz ...]
"""
import sys

import numpy as np

from .cordon import FULL
from .dulce import LEAST, fire
from .f01 import G, ready
from .f06 import own
from .sentidos import WAY

EYE, RATES, STATE_HZ = "LC10a", (30., 100.), 100.
STATES = (("pC1d+pC1e", ("pC1d", "pC1e")), ("pC1a", ("pC1a",)), ("pC1b", ("pC1b",)), ("pC1c", ("pC1c",)), ("CL210 (hunger)", ("CL210",)))

if __name__ == "__main__":
    ready([0])
    f, dn = G["fly"], G["dn"]
    sign, brain, rng = G["sign"][dn], own(G["net"][0], 3001), np.random.default_rng(25)
    cords = []
    for p in sys.argv[1:]:
        w = np.maximum(0, np.load(p)["s"])
        cords.append(w.sum(0) if w.ndim == 3 else w)
    ask = lambda hz: [w @ (hz * sign / FULL) for w in cords]                       # what each cord asks of its four units
    turn = lambda hz, left: [float(u @ WAY) * (1 if left else -1) for u in ask(hz)]  # + = towards the side that fires
    push = lambda hz: [float(u[0] + u[2] - u[1] - u[3]) for u in ask(hz)]
    eye = {s: np.flatnonzero((f.type == EYE) & (f.side == s)) for s in ("left", "right")}
    pool = np.flatnonzero((f.kind == "central") & (f.tx == "acetylcholine"))
    states = [(k, np.flatnonzero(np.isin(f.type, t))) for k, t in STATES] + [(f"random {i + 1}", rng.choice(pool, 4, replace=False)) for i in range(5)]
    alone = {(s, r): fire(brain, eye[s], np.full(len(eye[s]), r))[dn] for s in eye for r in RATES}
    for r in RATES:
        t = np.mean([turn(alone[s, r], s == "left") for s in eye], 0)
        print(f"{EYE} of one side alone at {r:.0f} Hz: {np.mean([(alone[s, r] > LEAST).sum() for s in eye]):.0f} output cells answer; turn towards its side, each cord: "
              + " ".join(f"{x:+.2f}" for x in t) + " | push: " + " ".join(f"{x:+.2f}" for x in np.mean([push(alone[s, r]) for s in eye], 0)), flush=True)
    print("\nstate | cells | output cells it fires alone | its own push, each cord | eye rate | what the eye adds to the turn under the state / alone, each cord | "
          "output cells the eye fires alone: how many answer 1.5 times more under the state, how many under half")
    for name, cells in states:
        whole = fire(brain, cells, np.full(len(cells), STATE_HZ))
        own_ = whole[dn]
        for r in RATES:
            ratio, up, down, n = [], 0, 0, 0
            for s in eye:
                both = fire(brain, np.r_[eye[s], cells], np.r_[np.full(len(eye[s]), r), np.full(len(cells), STATE_HZ)])[dn]
                add, e = both - own_, alone[s, r]
                ratio.append(np.array(turn(add, s == "left")) / np.array(turn(e, s == "left")))
                on = e > LEAST
                up, down, n = up + int((add[on] > 1.5 * e[on]).sum()), down + int((add[on] < .5 * e[on]).sum()), n + int(on.sum())
            print(f"{name:15s} | {len(cells):2d} | {int((own_ > LEAST).sum()):3d} | " + " ".join(f"{x:+.2f}" for x in push(own_)) + f" | {r:3.0f} Hz | "
                  + " ".join(f"{x:.2f}" for x in np.mean(ratio, 0)) + f" | of {n}: {up} more, {down} less", flush=True)
        whole[cells] = 0
        top = np.argsort(-whole)[:400]
        types, counts = np.unique(f.type[top][whole[top] > LEAST], return_counts=True)
        print(f"    cells it recruits over {LEAST:.0f} Hz: {int((whole > LEAST).sum())}; types with most cells among the 400 that fire most: "
              + ", ".join(f"{t or '?'} x{c}" for t, c in sorted(zip(types, counts), key=lambda x: -x[1])[:10]), flush=True)
