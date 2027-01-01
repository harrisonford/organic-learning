"""Tables of F03 from the saved lives. The evaluator knows which way each unit turns the gaze; the cord never did.
python -m experiments.fable.f03_table NAME [NAME ...]"""
import glob
import json
import os
import sys
from collections import defaultdict

import numpy as np

from experiments.lazo.brain import Fly

from .f01_table import KNOWN, lean, ways
from .f03 import OUT


def med(xs):
    return float(np.median(xs)) if len(xs) else float("nan")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    f, way = Fly(), {}
    sign = f.sign()
    rows = [json.loads(open(p).read()) | dict(file=p) for n in sys.argv[1:] for p in sorted(glob.glob(str(OUT / n / "*.json")))]
    group = defaultdict(list)
    for j in rows:
        group[(j["rule"] + ("-awake" if j.get("awake") else ""), j["world"], j["body"], j["minutes"], j.get("then", 0.))].append(j)
    print("rule      world  body          asleep | front: median [each life] | speeds never lived | still | by minutes asleep: median (lowest to highest)")
    for k, g in sorted(group.items()):
        g = sorted(g, key=lambda j: j["seed"])
        fr = [round(j["front"], 2) for j in g]
        log = "after" if ">" in k[2] else "along"
        times = sorted({t for j in g for t in j[log]}, key=float)
        curve = {t: f"{med([j[log][t] for j in g if t in j[log]]):.2f} ({min(j[log][t] for j in g if t in j[log]):.2f} to {max(j[log][t] for j in g if t in j[log]):.2f})" for t in times}
        extra = f" | in the old body {med([j['front_old'] for j in g]):.2f}, back in it {med([j['front_back'] for j in g]):.2f}" if ">" in k[2] else ""
        print(f"{k[0]:15s} {k[1]:6s} {k[2]:13s} {k[3]:3.0f}{'+%.0f' % k[4] if k[4] else '':4s} | {med(fr):.2f} {fr} | {med([j['front_unseen'] for j in g]):.2f} | {med([j['still'] for j in g]):.2f} | {curve}{extra}")
    print("\nDirection given to the cells of the hand-made interface (Yang et al. 2024: "
          + ", ".join(f"{t} {'own side' if s > 0 else 'other side'}" for t, s in KNOWN.items()) + "), cells wired as there / cells wired:")
    for k, g in sorted(group.items()):
        bd = k[2].split(">")[-1]
        way[bd] = way[bd] if bd in way else ways(bd)
        agree, side = [], []
        for j in sorted(g, key=lambda j: j["seed"]):
            z = np.load(j["file"].replace(".json", ".npz"))
            dn = z["dn"]
            ln = lean(z["s"], way[bd], sign[dn])
            ok = []
            for t, sgn in KNOWN.items():
                for sd, q in (("left", 1), ("right", -1)):
                    v = ln[np.flatnonzero((f.type[dn] == t) & (f.side[dn] == sd))].sum()
                    if abs(v) > 1e-3:
                        ok.append(bool(np.sign(v) == q * sgn))
            agree.append(f"{sum(ok)}/{len(ok)}")
            a = np.abs(ln)
            side.append(round(float(a[f.side[dn] == "left"].sum() / max(a[f.side[dn] != "center"].sum(), 1e-9)), 2))
        print(f"  {k[0]:15s} {k[1]:6s} {k[2]:13s}: {agree} | share of the cord held by left-side cells {side}")
