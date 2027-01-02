"""A look with no brain: how much does the robot's eye say it sees of the dot, by where the dot is? The steering rule learns from one number, how much dark object both eyes see (world.Motion.seen):
a try that is followed by seeing more is kept. If that number is the same over a wide zone around the front, inside it the rule has nothing to climb, and the dot can rest anywhere there: it would be
the leftover of L148, L151 and L152 (the dot left 15 to 23 deg to a side), and a place to wander off from. The body stands still; the dot goes round it every 3 deg at the distance and height of the lives.
Read: how much the eye says it sees, as the rule gets it and as a share of what counts as seen in front (MET), and the part of each eye.
python -m experiments.lazo.look_seen"""
import numpy as np

from . import l02, l35, l68, l98, l123
from .learn import MET
from .world import wrap

G = l02.G
l68.ready()
l98.setup("steady")
eye, body = l35.Eye(), l123.Pulled("eje", strength=(-1., -1.))
m = eye.near
part = [m.up[:, c] @ m.across[:, c].T for c in m.sides]           # what the cells of each eye take from each pixel: left, right
rows = []
for at in np.arange(-120., 121., 3.):
    a = np.radians(at)
    body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
    for _ in range(3):
        body.act(np.zeros(body.units))
        lum = body.look()
        eye(lum)
    here = np.maximum(0, .9 - lum / np.maximum(lum.mean(1, keepdims=True), 1e-3))[:, :-m.GAP]
    rows.append((wrap(at - body.gaze()), m.seen, *(float((p * here).sum() / 20) for p in part)))
r = np.array(rows)
top = r[:, 1].max()
print(f"{len(m.left)} cells, {int(m.left.sum())} of the left eye | the most it sees: {top:.3f} at {r[r[:, 1].argmax(), 0]:+.0f} deg | seen in front counts from {MET} on")
print("where the dot is, deg (+ = left) | seen | as a share of its most | left eye | right eye")
for e, s, a, b in r:
    print(f"{e:+5.0f} | {s:.3f} | {s / top:.2f} | {a:.3f} | {b:.3f} | {'#' * round(40 * s / top)}")
for share in (.9, .8, .5):
    z = r[r[:, 1] >= share * top, 0]
    print(f"at {share:.0%} or more of its most from {z.min():+.0f} to {z.max():+.0f} deg ({len(z)} of {len(r)} places)")
