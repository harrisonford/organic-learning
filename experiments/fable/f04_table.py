"""Tables of F04 from the saved lives.
python -m experiments.fable.f04_table NAME [NAME ...]"""
import glob
import json
import sys
from collections import defaultdict

import numpy as np

from .f04 import BODY, OUT


def med(xs):
    return float(np.median(xs)) if len(xs) else float("nan")


if __name__ == "__main__":
    rows = [json.loads(open(p).read()) for n in sys.argv[1:] for p in sorted(glob.glob(str(OUT / n / "*.json")))]
    group = defaultdict(list)
    for j in rows:
        lot = j["body"].startswith("sorteo")
        group[(j["wiring"], j["hears"], "sorteo" if lot else j["body"], j["minutes"])].append(j)
    print("wiring     hears  body      asleep | front: median [each life] | speeds never lived | by minutes asleep: median (lowest to highest) | "
          "descending cells above 0.2 Hz asleep | their mean Hz | cells wired")
    for k, g in sorted(group.items()):
        g = sorted(g, key=lambda j: (j["seed"], j["body"]))
        fr = [round(j["front"], 2) for j in g]
        times = sorted({t for j in g for t in j["along"]}, key=float)
        curve = {t: f"{med([j['along'][t] for j in g]):.2f} ({min(j['along'][t] for j in g):.2f} to {max(j['along'][t] for j in g):.2f})" for t in times}
        print(f"{k[0]:10s} {k[1]:6s} {k[2]:9s} {k[3]:3.0f} | {med(fr):.2f} {fr} | {med([j['front_unseen'] for j in g]):.2f} | {curve} | "
              f"{med([j['firing'] for j in g]):.0f} | {med([j['rate'] for j in g]):.3f} | {med([j['wired'] for j in g]):.0f}")
    lots = sorted((j for j in rows if j["body"].startswith("sorteo")), key=lambda j: int(j["body"][6:]))
    if lots:
        print("\nBodies drawn by lot (frame, share of full command each motor gets with its direction, delay in steps of 20 ms): front")
        for j in lots:
            b = BODY[j["body"]]
            print(f"  {j['body']:9s} {b['kind']:6s} {str(b['strength']):22s} {b['lag']} | {j['front']:.2f}  by minutes asleep {j['along']}")
