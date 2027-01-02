"""A look after L150: how far back along the fly's own eye can a thing enter, and what is missing for it to be seen and not plugged in? In L150 the programme still fires the thing's Kenyon cells at 100 Hz,
because through the eye types next to them (aMe12, MTe32 ...) they answer at about 10 Hz and the centre's output cells stay silent. Brain alone, left side, a second at the rate given, nothing learns:
1  a drawn fifth of the seeing Kenyon cells (KCg-d) fired at 10, 20, 35, 50 and 100 Hz: at what rate does MBON27 start to answer?
2  the two things of L150 by their eye types (one step before the Kenyon cells), each alone and the two together, and every eye type that brings 2 % or more to the KCg-d of that side, all at once
3  one step further back: for each thing, the excitatory types that bring most to its eye types (those that give 4 % or more of what they receive), fired in their place
Read: how many KCg-d of each side answer (5 Hz or more) and their mean rate, the rate of the eye types of each thing, and the rate of MBON27, MBON32 and MBON35 by side.
In the model the photoreceptors inhibit (histamine) and nothing fires at rest, so a thing cannot enter by them: that is why this goes back two steps and not to the retina.
python -m experiments.lazo.look_colour [Hz]"""
import sys
from collections import Counter

import numpy as np

from .brain import Fly, Spikes
from .look_channels import THINGS

f = Fly()
kinds, side, tx = f.type.astype(str), f.side.astype(str), f.tx
hz = float(sys.argv[1]) if len(sys.argv) > 1 else 100.
g = f.graph(0)
b, into = Spikes(g, 1), g.tocsc()
kc = np.flatnonzero((kinds == "KCg-d"))
READ = ("MBON27", "MBON32", "MBON35")


def fire(name, cells, rate):
    b.rest()
    b.run(200, cells, np.full(len(cells), rate))
    n = b.run(1000, cells, np.full(len(cells), rate))
    on = {s: kc[(side[kc] == s) & (n[kc] >= 5)] for s in ("left", "right")}
    eye = " ".join(f"{k} {np.mean([n[(kinds == t) & (side == 'left')].mean() for t in THINGS[k]]):.0f}" for k in THINGS)
    print(f"{name:<44} {len(cells):>5} cells at {rate:>3.0f} Hz | KCg-d answering left/right {len(on['left'])}/{len(on['right'])} at {n[on['left']].mean() if len(on['left']) else 0:.0f}/{n[on['right']].mean() if len(on['right']) else 0:.0f} Hz"
          f" | eye types of the things, left, Hz: {eye} | " + " ".join(f"{q} L {n[(kinds == q) & (side == 'left')].mean():.0f} R {n[(kinds == q) & (side == 'right')].mean():.0f}" for q in READ), flush=True)
    return on


def feeders(targets, least, only=None):
    """the types that give `least` or more of what these cells receive, with their share; only: keep those whose transmitter excites in the model"""
    sub = np.abs(into[:, targets])
    src, total, by = np.asarray(sub.sum(1)).ravel(), sub.sum(), Counter()
    for i in np.flatnonzero(src):
        by[(kinds[i], tx[i])] += src[i]
    return [(t, x, v / total) for (t, x), v in by.most_common() if t and v / total >= least and (only is None or x in only)]


left = lambda types: np.flatnonzero(np.isin(kinds, types) & (side == "left"))
rng = np.random.default_rng(136)
fifth = np.sort(rng.permutation(kc[side[kc] == "left"])[:round(.2 * (side[kc] == "left").sum())])
print("1. a drawn fifth of the KCg-d of the left")
for r in (10., 20., 35., 50., 100.):
    fire("a fifth of the KCg-d", fifth, r)
print("2. one step before the Kenyon cells")
got = {k: fire(f"thing {k}: {' '.join(THINGS[k])}", left(THINGS[k]), hz) for k in THINGS}
fire("the two things together", left(THINGS["A"] + THINGS["B"]), hz)
print("   Kenyon cells shared by the two things, left/right:", len(set(got["A"]["left"]) & set(got["B"]["left"])), len(set(got["A"]["right"]) & set(got["B"]["right"])))
near = feeders(kc[side[kc] == "left"], .02)
eye = [t for t, x, v in near if f.kind[kinds == t][0] in ("optic", "visual_projection", "visual_centrifugal")]
print("   types that bring 2 % or more to the KCg-d of the left:", ", ".join(f"{t} ({x}) {v:.2f}" for t, x, v in near), "| of the eye:", " ".join(eye))
fire("every eye type that reaches them, at once", left(eye), hz)
fire("the same, at twice the rate", left(eye), 2 * hz)
print("3. two steps before")
back = {}
for k in THINGS:
    fs = feeders(left(THINGS[k]), .04)
    back[k] = [t for t, x, v in fs if x == "acetylcholine" and t not in THINGS["A"] + THINGS["B"]]
    print(f"   thing {k}: what its eye types receive: " + ", ".join(f"{t} ({x}) {v:.2f}" for t, x, v in fs) + " | fired here: " + " ".join(back[k]))
only = {k: [t for t in back[k] if t not in back["B" if k == "A" else "A"]] for k in THINGS}
far = {k: fire(f"behind thing {k}: {' '.join(back[k])}"[:44], left(back[k]), hz) for k in THINGS}
print("   Kenyon cells shared, left/right:", len(set(far["A"]["left"]) & set(far["B"]["left"])), len(set(far["A"]["right"]) & set(far["B"]["right"])), "| the same as one step before, thing A/B, left:",
      len(set(far["A"]["left"]) & set(got["A"]["left"])), len(set(far["B"]["left"]) & set(got["B"]["left"])))
for k in THINGS:
    fire(f"behind thing {k}, only its own: {' '.join(only[k])}"[:44], left(only[k]), hz)
