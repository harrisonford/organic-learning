"""Table of F06 from the saved lives.      python -m experiments.fable.f06_table NAME [NAME ...]"""
import glob
import json
import sys
from collections import defaultdict

import numpy as np

from .f06 import OUT

if __name__ == "__main__":
    rows = [json.loads(open(p).read()) for n in sys.argv[1:] for p in sorted(glob.glob(str(OUT / n / "*.json")))]
    group = defaultdict(list)
    for j in rows:
        group[(j["wiring"], j["rule"], j["body"], j["minutes"])].append(j)
    print("wiring   rule      body      min | front: median [each life, by seed] | speeds never lived | by minutes asleep (median) | inputs' one-sidedness, "
          "birth -> end (median) | strength moved | descending cells: mean Hz asleep (highest life), wired")
    for k, g in sorted(group.items()):
        g = sorted(g, key=lambda j: j["seed"])
        along = {m: round(float(np.median([j["along"][m] for j in g if m in j["along"]])), 2) for m in sorted({m for j in g for m in j["along"]}, key=float)}
        print(f"{k[0]:8s} {k[1]:9s} {k[2]:9s} {k[3]:3.0f} | {np.median([j['front'] for j in g]):.2f} {[round(j['front'], 2) for j in g]} | "
              f"{np.median([j['front_unseen'] for j in g]):.2f} | {along} | {np.median([j['sides'][0] for j in g]):.2f} -> {np.median([j['sides'][1] for j in g]):.2f} | "
              f"{np.median([j['changed'] for j in g]):.3f} | {max(j['rate'] for j in g):.3f}, {int(np.median([j['wired'] for j in g]))}")
    seeds = defaultdict(dict)
    for j in rows:
        seeds[(j["wiring"], j["body"], j["seed"])][j["rule"]] = j["front"]
    pairs = [(v["hebb"], v["cordon"]) for k, v in sorted(seeds.items()) if "hebb" in v and "cordon" in v and k[0] == "revuelto"]
    if pairs:
        print(f"\nscrambled, same draw with and without the inputs' rule: better with it in {sum(a > b for a, b in pairs)} of {len(pairs)}, "
              f"median gain {np.median([a - b for a, b in pairs]):+.2f}")
