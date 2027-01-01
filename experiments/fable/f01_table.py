"""Tables of F01 from the saved lives. The evaluator knows which way each unit turns the gaze (it tries each on a fresh body); the cord never did.
python -m experiments.fable.f01_table NAME [NAME ...]"""
import glob
import json
import os
import sys
from collections import defaultdict

import numpy as np

from experiments.lazo.brain import Fly
from experiments.lazo.l02 import READ

from .f01 import OUT, body

KNOWN = {t: s for t, s in READ.items()}                      # Yang et al. 2024 as L02 wrote it: +1 turns to its own side, -1 to the other


def ways(name):
    """+1 if the unit alone turns the gaze to the left, -1 to the right"""
    b, out = body(name), []
    for u in range(b.units):
        b = body(name)
        x = np.zeros(b.units)
        x[u] = 1
        for _ in range(5):
            b.act(x)
        out.append(np.sign(b.gaze()))
    return np.array(out)


def lean(s, way, sign):
    """for each cell: which way it pushes the gaze when it fires. Room it holds on units that turn left minus on units that turn right,
    times its transmitter's sign: an inhibitory cell on the units that turn right holds back the right turn."""
    w = np.maximum(s, 0)
    return (w[way > 0].sum(0) - w[way < 0].sum(0)) * sign


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    f, way = Fly(), {}
    sign = f.sign()
    rows = [json.loads(open(p).read()) | dict(file=p) for n in sys.argv[1:] for p in sorted(glob.glob(str(OUT / n / "*.json")))]
    group = defaultdict(list)
    for j in rows:
        group[(j["arm"], j["body"], j["wiring"], j.get("minutes", 0))].append(j)
    print("arm      body       wiring min | front: median [each life] | ahead | front at speeds never lived | still | effort | exam along the way (median)")
    for k, g in sorted(group.items()):
        g = sorted(g, key=lambda j: j["seed"])
        fr = [j["front"] for j in g]
        along = {m: float(np.median([j["along"][m] for j in g if m in j.get("along", {})])) for m in sorted({m for j in g for m in j.get("along", {})}, key=int)}
        print(f"{k[0]:8s} {k[1]:10s} {k[2]:5d} {k[3]:4.0f} | {np.median(fr):.2f} {[round(x, 2) for x in fr]} | {np.median([j['ahead'] for j in g]):.2f} | "
              f"{np.median([j['front_unseen'] for j in g]):.2f} | {np.median([j['still'] for j in g]):.2f} | {np.median([j['effort'] for j in g]):.2f} | {along}")
    print("\nWhich way the cord wired the cells that L02 wired by hand (left-side cell: + = onto units that turn left). Yang et al. 2024: "
          + ", ".join(f"{t} {'own side' if s > 0 else 'other side'}" for t, s in KNOWN.items()))
    votes = defaultdict(list)
    for k, g in sorted(group.items()):
        if k[0] in ("mano", "nacer"):
            continue
        way[k[1]] = way[k[1]] if k[1] in way else ways(k[1])
        agree = []
        for j in sorted(g, key=lambda j: j["seed"]):
            z = np.load(j["file"].replace(".json", ".npz"))
            dn = z["dn"]
            ln = lean(z["s"], way[k[1]], sign[dn])
            ok, bad = [], []
            for t, sgn in KNOWN.items():
                for side, q in (("left", 1), ("right", -1)):
                    c = np.flatnonzero((f.type[dn] == t) & (f.side[dn] == side))
                    v = ln[c].sum()
                    if abs(v) > 1e-3:
                        ok.append(bool(np.sign(v) == q * sgn))
                        if not ok[-1]:
                            bad.append(f"{t}{side[0].upper()}")
            agree.append(f"{sum(ok)}/{len(ok)}" + (" not " + "+".join(bad) if bad else ""))
            if k[0] == "sueno":
                for c in np.flatnonzero(np.abs(ln) > .01):
                    own = 1 if f.side[dn[c]] == "left" else -1 if f.side[dn[c]] == "right" else 0
                    if own:
                        votes[(k[1], k[2], str(f.type[dn[c]]), str(f.tx[dn[c]]))].append(float(np.sign(ln[c]) * own))
        print(f"  {k[0]:8s} {k[1]:10s} {k[2]:5d}: agree with the hand interface, cells wired {agree}")
    print("\nWhat the cord says each cell type does (sueno lives; + = turns to its own side), types wired the same way in at least 6 cells-lives and 85 % of them:")
    for key in sorted({k[:2] for k in votes}):
        own, other = [], []
        for (bd, wr, t, tx), v in sorted(votes.items()):
            if (bd, wr) == key and len(v) >= 6 and abs(np.mean(v)) >= .7:
                (own if np.mean(v) > 0 else other).append(f"{t}({len(v)})")
        print(f"  {key[0]} {key[1]}: to its own side: {' '.join(own)}\n      to the other side: {' '.join(other)}")
