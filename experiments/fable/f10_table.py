"""Tables of F10 from the saved lives.
python -m experiments.fable.f10_table NAME [NAME ...]"""
import glob
import json
import sys
from collections import defaultdict

import numpy as np

from .f10 import OUT

if __name__ == "__main__":
    rows = [json.loads(open(p).read()) for n in sys.argv[1:] for p in sorted(glob.glob(str(OUT / n / "*.json")))]
    group = defaultdict(list)
    for j in rows:
        group[(j["body"], j["arm"])].append(j)
    mean = lambda x: float(np.mean(x))
    gain = lambda j, a, b: (mean(j["along"][b]["contact"]) - mean(j["along"][a]["contact"])) / (b - a)          # contact gained per minute
    print("body    arm    lives | error deg after the nest, median -> at the end, median [each life] | in front at the end [each life] | effort | turned deg/s | "
          "contact per unit: nest -> end, median [each life]")
    for k, g in sorted(group.items()):
        g = sorted(g, key=lambda j: j["seed"])
        end = lambda key, nd=0: [round(j["end"][key], nd) for j in g]
        print(f"{k[0]:7s} {k[1]:6s} {len(g)} | {np.median([j['after_nest']['err'] for j in g]):.0f} -> {np.median(end('err')):.0f} {end('err')} | {end('front', 2)} | "
              f"{np.median(end('effort', 2)):.2f} | {np.median(end('turned')):.0f} | {np.median([mean(j['contact_nest']) for j in g]):.1f} -> "
              f"{np.median([mean(j['contact']) for j in g]):.1f} {[round(mean(j['contact']), 1) for j in g]}")
    print("\nContact gained per minute, first 5 minutes awake -> last 5, each life; and the same cord with its contacts scaled: error deg (turned deg/s), median")
    for k, g in sorted(group.items()):
        g = sorted(g, key=lambda j: j["seed"])
        n = len(g[0]["along"])
        scaled = "  ".join(f"x{s}: {np.median([j['scaled'][s]['err'] for j in g]):.0f} ({np.median([j['scaled'][s]['turned'] for j in g]):.0f})" for s in g[0]["scaled"])
        print(f"{k[0]:7s} {k[1]:6s} | {[f'{gain(j, 0, 5):.2f}->{gain(j, n - 6, n - 1):.2f}' for j in g] if n > 10 else ''} | x1: {np.median([j['end']['err'] for j in g]):.0f} "
              f"({np.median([j['end']['turned'] for j in g]):.0f})  {scaled}")
    print("\nShare of the contact that is one-sided, each life | that pushes a wheel both ways, median | contact at minute 40 -> at the end, each life | "
          "in front over the first 10 minutes awake, each life")
    for k, g in sorted(group.items()):
        g = sorted(g, key=lambda j: j["seed"])
        at40 = [f"{mean(j['along'][min(39, len(j['along']) - 1)]['contact']):.1f}->{mean(j['contact']):.1f}" for j in g]
        print(f"{k[0]:7s} {k[1]:6s} | {[j.get('one_sided') for j in g]} | {np.median([j.get('both_ways') or 0 for j in g]):.2f} | {at40} | "
              f"{[round(mean([x['front'] for x in j['along'][:10]]), 2) for j in g]}")
    print("\nIn front, by stretches of 5 minutes awake, each life:")
    for k, g in sorted(group.items()):
        for j in sorted(g, key=lambda j: j["seed"]):
            a = j["along"]
            print(f"{k[0]:7s} {k[1]:6s} {j['seed']:3d} | {[round(float(np.mean([x['front'] for x in a[i:i + 5]])), 2) for i in range(0, len(a), 5)]}")


def caused(spikes, twitch, w, a, b, when=None):
    """what a twitch causes, from minute a to minute b awake: spikes added, in the 40 to 300 ms after a twitch starts against the 260 ms
    before it, in the cells wired to the units that turn the other way (the ones that would correct it). Mean over twitches and units.
    when: one truth value per step; only the twitches that start on a true step count."""
    per, way = 3000, np.array([-1, 1, 1, -1])                       # steps in a minute; the way each unit of the two-wheel bodies turns
    t0, t1 = max(int(a * per), 0), min(int(b * per), len(twitch) - 16)                # a life shorter than the stretch asked for starts at its first step
    out = []
    for u in range(twitch.shape[1]):
        other = w[way != way[u]].sum(0)
        cells = np.flatnonzero(other > .01 * other.sum())
        on = np.flatnonzero((twitch[t0 + 1:t1, u] > 0) & (twitch[t0:t1 - 1, u] == 0)) + t0 + 1
        on = on[on > 14]
        on = on if when is None else on[when[on]]
        if len(on) and len(cells):
            post = np.array([spikes[t + 2:t + 15, cells].sum() for t in on], float)
            pre = np.array([spikes[t - 13:t, cells].sum() for t in on], float)
            out.append((post - pre).mean())
    return float(np.mean(out)) if out else float("nan")


if __name__ == "__main__":
    print("\nWhat a twitch causes in the cells that would correct it (spikes per twitch): first 5 minutes awake -> last 5, each life kept on disk")
    for n in sys.argv[1:]:
        for p in sorted(glob.glob(str(OUT / n / "*_twitch.npy"))):
            base = p[:-len("_twitch.npy")]
            j, w = json.loads(open(base + ".json").read()), np.maximum(np.load(base + ".npz")["s"], 0)
            w = w.sum(0) if w.ndim == 3 else w
            spikes, twitch, m = np.load(base + ".npy", mmap_mode="r"), np.load(p, mmap_mode="r"), len(j["along"])
            z = np.load(base + ".npz")
            far = np.abs(z["err"].astype(float)) >= 30 if "err" in z else None
            split = "" if far is None else (f" | twitches that start with the dot within 30 deg of the gaze: {caused(spikes, twitch, w, 0, m, ~far):.2f}, "
                                            f"beyond: {caused(spikes, twitch, w, 0, m, far):.2f} (share of the time beyond {far.mean():.2f})")
            print(f"{j['body']:7s} {j['arm']:6s} {j['seed']:3d} | {caused(spikes, twitch, w, 0, 5):.2f} -> {caused(spikes, twitch, w, m - 5, m):.2f}{split}")
