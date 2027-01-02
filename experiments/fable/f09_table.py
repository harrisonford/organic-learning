"""Tables of F09 from the saved lives.
python -m experiments.fable.f09_table NAME [NAME ...]"""
import glob
import json
import sys
from collections import defaultdict

import numpy as np

from .f09 import OUT

if __name__ == "__main__":
    rows = [json.loads(open(p).read()) for n in sys.argv[1:] for p in sorted(glob.glob(str(OUT / n / "*.json")))]
    group = defaultdict(list)
    for j in rows:
        group[(j["body"], j["arm"])].append(j)
    each = lambda g, k, key: [round(j["exam"][k][key], 2 if key == "front" else 0) for j in g]
    print("body    arm    lives | contact per unit, median | in front, median [each life] | error deg | contacts x4: in front [each life] | error deg [each] | "
          "turned deg/s | share of the contact by branch, short to long, median")
    for k, g in sorted(group.items()):
        g = sorted(g, key=lambda j: j["seed"])
        more = [x for x in g[0]["exam"] if x != "1"]
        big = more[0] if more else "1"
        print(f"{k[0]:7s} {k[1]:6s} {len(g)} | {np.median([np.mean(j['contact']) for j in g]):.2f} | {np.median(each(g, '1', 'front')):.2f} {each(g, '1', 'front')} | "
              f"{np.median(each(g, '1', 'err')):.0f} | {np.median(each(g, big, 'front')):.2f} {each(g, big, 'front')} | {np.median(each(g, big, 'err')):.0f} {each(g, big, 'err')} | "
              f"{np.median(each(g, big, 'turned')):.0f} | {np.round(np.median([j['branches'] for j in g], 0), 2).tolist()}")
    late = lambda j: sum(j["branches"][2:])
    print("\nShare of the contact in the two long branches, each life (arm varias):")
    for k, g in sorted(group.items()):
        if k[1] == "varias":
            print(f"{k[0]:7s} | {[round(late(j), 2) for j in sorted(g, key=lambda j: j['seed'])]}")
