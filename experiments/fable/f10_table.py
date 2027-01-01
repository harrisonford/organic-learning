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


def caused(spikes, twitch, w, a, b, when=None, seed=0):
    """what a twitch causes, from minute a to minute b awake, in the cells wired to the units that turn the other way (the ones that
    would correct it): their spikes in the 40 to 300 ms after a twitch starts, less those of the 260 ms before it, and less the same
    difference at sham starts (steps with no start of that unit within 400 ms; twenty for each twitch). Without the shams, choosing the
    twitches by what was happening before them gives a difference by itself: after a calm stretch the cells fire more, twitch or not.
    when: one truth value per step; only the twitches and the shams that start on a true step count.
    Returns the mean over twitches, and the same in standard deviations of the shams' difference."""
    per, way, rng = 3000, np.array([-1, 1, 1, -1]), np.random.default_rng(seed)   # steps in a minute; the way each unit of a two-wheel body turns
    t0, t1 = max(int(a * per), 0), min(int(b * per), len(twitch))       # a life shorter than the stretch asked for starts at its first step
    real, shams = [], []
    for u in range(twitch.shape[1]):
        other = w[way != way[u]].sum(0)
        cells = np.flatnonzero(other > .01 * other.sum())
        if not len(cells):
            continue
        total = np.concatenate([[0.], np.cumsum(np.asarray(spikes[t0:t1][:, cells]).sum(1, dtype=float))])
        tw = np.asarray(twitch[t0:t1, u]) > 0
        on = np.flatnonzero(tw[1:] & ~tw[:-1]) + 1
        near = np.zeros(len(tw), bool)
        for t in on:
            near[max(t - 20, 0):t + 20] = True
        free = np.flatnonzero(~near)
        sham = rng.choice(free, min(len(free), 20 * len(on)), replace=False)
        for x, out in ((on, real), (sham, shams)):
            x = x[(x > 14) & (x < len(tw) - 16)]
            x = x if when is None else x[when[t0 + x]]
            out.append((total[x + 15] - total[x + 2]) - (total[x] - total[x - 13]))
    real, shams = np.concatenate(real or [[]]), np.concatenate(shams or [[]])
    if not len(real) or not len(shams):
        return float("nan"), float("nan")
    effect = float(real.mean() - shams.mean())
    return effect, effect / max(float(shams.std()), 1e-12)


if __name__ == "__main__":
    print("\nWhat a twitch causes in the cells that would correct it (spikes per twitch, less the same at sham twitches): first 10 minutes awake -> last 10 "
          "(last / first), each life kept on disk | in standard deviations of the shams, twitches that start with the dot within 30 deg of the gaze, and beyond")
    pooled = defaultdict(list)
    for n in sys.argv[1:]:
        for p in sorted(glob.glob(str(OUT / n / "*_twitch.npy"))):
            base = p[:-len("_twitch.npy")]
            j, z = json.loads(open(base + ".json").read()), np.load(base + ".npz")
            w = np.maximum(z["s"], 0)
            w = w.sum(0) if w.ndim == 3 else w
            spikes, twitch, m = np.load(base + ".npy", mmap_mode="r"), np.load(p, mmap_mode="r"), len(j["along"])
            first, last = caused(spikes, twitch, w, 0, 10)[0], caused(spikes, twitch, w, m - 10, m)[0]
            pooled[(n, j["body"], j["arm"])].append((first, last))
            split = ""
            if "err" in z:
                far = np.abs(z["err"].astype(float)) >= 30
                split = f" | {caused(spikes, twitch, w, 0, m, ~far)[1]:+.2f}, {caused(spikes, twitch, w, 0, m, far)[1]:+.2f} (share of the time beyond {far.mean():.2f})"
            print(f"{j['body']:7s} {j['arm']:6s} {j['seed']:3d} | {first:.2f} -> {last:.2f} ({last / first:.2f}){split}")
    for k, v in sorted(pooled.items()):
        v = np.array(v)
        print(f"{k[0]} {k[1]:7s} {k[2]:6s} | mean of the {len(v)} lives: {v[:, 0].mean():.2f} -> {v[:, 1].mean():.2f} ({v[:, 1].mean() / v[:, 0].mean():.2f})")
