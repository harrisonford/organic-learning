"""Tables of F05 from the saved lives.
python -m experiments.fable.f05_table NAME [NAME ...]"""
import glob
import json
import sys
from collections import defaultdict

import numpy as np

from .f05 import OUT


def med(g, key):
    return float(np.median([j[key] for j in g]))


if __name__ == "__main__":
    rows = [json.loads(open(p).read()) for n in sys.argv[1:] for p in sorted(glob.glob(str(OUT / n / "*.json")))]
    group = defaultdict(list)
    for j in rows:
        group[(j["arm"], j["feel"] + ("" if j["pan"] > 0 else " r"), j["minutes"])].append(j)
    print("arm      feels      asleep | front: median [each life] | speeds never lived | head off the middle, deg [each life] | near the stop | "
          "chassis share of the turning | let go at 55 deg: where it is after 4 s [each life]")
    for k, g in sorted(group.items()):
        g = sorted(g, key=lambda j: j["seed"])
        print(f"{k[0]:8s} {k[1]:10s} {k[2]:3.0f} | {med(g, 'front'):.2f} {[round(j['front'], 2) for j in g]} | {med(g, 'front_unseen'):.2f} | {med(g, 'turned'):.1f} "
              f"{[round(j['turned'], 1) for j in g]} | {med(g, 'edge'):.2f} | {med(g, 'chassis'):.2f} | {med(g, 'let'):.1f} {[round(j['let'], 1) for j in g]}")
    print("\nThe dot goes round at 75 deg/s, 12 s each way: front | the head leads by, deg | near the stop | the chassis goes this share of the way")
    for k, g in sorted(group.items()):
        print(f"{k[0]:8s} {k[1]:10s} | {med(g, 'round_front'):.2f} | {med(g, 'lead'):.1f} | {med(g, 'round_edge'):.2f} | {med(g, 'round_chassis'):.2f}")
    print("\nContacts of the two neck afferents, [onto the unit that takes the head away from its side, onto the one that brings it], each life:")
    for k, g in sorted(group.items()):
        print(f"{k[0]:8s} {k[1]:10s} | " + "  ".join(str(j["reflex"]) for j in sorted(g, key=lambda j: j["seed"])))
