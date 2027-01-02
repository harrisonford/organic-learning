"""A look, nothing learns and the body stands still: which cells of the map say how near the front the dot is, over the whole field? The steering rule learns from one number of mine, how much of
the dark object the eye's cells cover (`seen`); it is not the same kind of signal everywhere (a flat zone, a slope the wrong way beyond 70 deg: look_seen), and a long life slides there. The fly adjusts
its turning by how the image moves when it tries (Wolf and Heisenberg 1990, doi 10.1007/BF00188119), which says the same thing all over the field. A cell whose firing falls steadily as the dot leaves
the front would say it too: its rise after a try is "the dot came nearer". The dot goes round the still body every 6 deg; at each place the brain runs 0.6 s and every cell's rate is kept (the last 0.4 s).
python -m experiments.lazo.look_front FOLDER_OF_F03_LIVES"""
import sys
from pathlib import Path

import numpy as np

from . import l35, l55, l68, l88, l98, l123, l129, l132
from .l02 import G
from .world import STEP, wrap

OUT = Path("out/lazo/look_front")
G["folder"] = sys.argv[1]
l68.ready()
l98.setup("steady")
G["map"] = G["read"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
l129.awake(21, l88.RATE)
p = l132.rule("quick", 21)                                       # for its brain; it never learns here
f, b = G["fly"], p.b
kinds, side = f.type.astype(str), f.side.astype(str)
eye, body = l35.Eye(), l123.Pulled("eje", strength=(-1., -1.))
places, rates, seen = np.arange(-120., 121., 6.), [], []
for at in places:
    a = np.radians(at)
    body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
    b.rest()
    got = np.zeros(b.n)
    for k in range(30):
        body.act(np.zeros(body.units))
        n = b.run(STEP * 1e3, eye.cells, eye(body.look()), p.goal, l55.REST)
        if k >= 10:
            got += n
    rates.append(got / (20 * STEP))
    seen.append(eye.near.seen)
rates, seen, where = np.array(rates, "f4"), np.array(seen), wrap(places - body.gaze())
OUT.mkdir(parents=True, exist_ok=True)
np.savez(OUT / "21.npz", where=where, seen=seen, live=np.flatnonzero(rates.max(0) > 0), rates=rates[:, rates.max(0) > 0])
far = np.abs(where)


def rank(x):
    return np.argsort(np.argsort(x)).astype(float)


def falls(x, pick):
    """Spearman of a rate against the distance from the front, over the places picked: -1 = falls steadily"""
    if x[pick].std() == 0:
        return 0.
    return float(np.corrcoef(rank(x[pick]), rank(far[pick]))[0, 1])


left, right = where >= 0, where <= 0
show = [int(np.argmin(np.abs(where - v))) for v in (0, 12, 24, 48, 72, 96, 120)] + [int(np.argmin(np.abs(where + v))) for v in (12, 24, 48, 72, 96, 120)]
line = lambda x: " ".join(f"{x[i]:.1f}" for i in show[:7]) + " | " + " ".join(f"{x[i]:.1f}" for i in show[7:])
print(f"{len(places)} places, {int((rates.max(0) > 0).sum())} cells fire somewhere | rate by where the dot is: at 0, 12, 24, 48, 72, 96, 120 deg to the left | 12 ... 120 deg to the right")
print(f"seen (the rule's number, x100): {line(100 * seen)} | falls with distance: left {falls(seen, left):+.2f}, right {falls(seen, right):+.2f}")
rows = []
for t in np.unique(kinds):
    if t in ("", "nan"):
        continue
    cells = np.flatnonzero(kinds == t)
    x = rates[:, cells].sum(1)                                   # the type's cells of both sides together, spikes/s
    if x.max() - x.min() < 5:
        continue
    rows.append((max(falls(x, left), falls(x, right)), t, len(cells), x, falls(x, left), falls(x, right)))
rows.sort(key=lambda r: r[0])
print(f"\n{len(rows)} types whose summed rate changes by 5 spikes/s or more over the field. Those that fall most steadily with distance on both sides (the worse of the two sides first):")
for _, t, n, x, a, z in rows[:14]:
    print(f"{t:<12} {n:>3} cells | {line(x)} | left {a:+.2f}, right {z:+.2f} | in the eye: {bool(np.isin(np.flatnonzero(kinds == t), eye.cells).any())}")
print(f"steadily on both sides (-0.9 or beyond): {sum(r[0] <= -.9 for r in rows)} types; not cells of the eye: {sum(r[0] <= -.9 and not np.isin(np.flatnonzero(kinds == r[1]), eye.cells).any() for r in rows)}")
print("\nthe fly's pursuit roads and the steering cells:")
for t in ("AOTU019", "AOTU025", "LC10a"):
    x = rates[:, kinds == t].sum(1)
    print(f"{t:<12} {int((kinds == t).sum()):>3} cells | {line(x)} | left {falls(x, left):+.2f}, right {falls(x, right):+.2f}")
for t in ("AOTU019", "AOTU025"):
    for s in ("left", "right"):
        x = rates[:, (kinds == t) & (side == s)].sum(1)
        print(f"{t} {s:<5} | {line(x)}")
x = rates[:, p.goal] @ p.turn
print(f"steering cells, turn-left minus turn-right, spikes/s | {line(x)}")
