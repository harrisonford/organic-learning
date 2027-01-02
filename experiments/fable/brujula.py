"""The fly's compass, read from the wiring alone (no brain is run here).

Where each EPG cell sits on the ring is not in the annotation table. It is recovered from the contacts: two EPG cells are alike if they contact,
and are contacted by, the same cells of the compass (EPG, PEN, PEG, Delta7, EL). The two leading directions of that likeness put the cells on a
circle; the angle on the circle is the cell's place. Nothing is fitted to behaviour.

From those places: the heading each PFL3 and PFL2 cell prefers (its EPG and Delta7 contacts) and the goal direction each FC2 cell stands for
(the preferred headings of the PFL3 it contacts, both sides). Written to experiments/fable/brujula.json.

python -m experiments.fable.brujula
"""
import json
from pathlib import Path

import numpy as np

from experiments.lazo.brain import Fly

RING = ["EPG", "PEN_a(PEN1)", "PEN_b(PEN2)", "PEG", "Delta7", "EL", "EPGt"]
FILE = Path(__file__).with_name("brujula.json")


def circle(like):
    """angles from the two leading directions of a likeness matrix (classical scaling), and how round the cloud is"""
    n = len(like)
    centre = np.eye(n) - 1 / n
    val, vec = np.linalg.eigh(centre @ like @ centre)
    xy = vec[:, -2:] * np.sqrt(np.maximum(val[-2:], 0))
    radius = np.hypot(*xy.T)
    return np.degrees(np.arctan2(xy[:, 1], xy[:, 0])), radius, val[::-1][:5] / np.abs(val).sum()


def cosine(a):
    a = a / np.maximum(np.linalg.norm(a, axis=1, keepdims=True), 1e-9)
    return a @ a.T


def mean_angle(weights, angles):
    z = weights @ np.exp(1j * np.radians(angles))
    return np.degrees(np.angle(z)), np.abs(z) / np.maximum(np.abs(weights).sum(-1), 1e-9)


if __name__ == "__main__":
    f = Fly()
    m = abs(f.graph()).tocsr()
    sign = f.sign()
    pick = lambda types: np.flatnonzero(np.isin(f.type, types))
    ring, epg = pick(RING), pick(["EPG"])
    out, inp = m[epg][:, ring].toarray(), m[ring][:, epg].toarray().T
    like = cosine(np.hstack([out, inp]))
    angle, radius, share = circle(like)
    order = np.argsort(angle)
    print(f"EPG {len(epg)}; the two leading directions hold {share[0]:.2f} and {share[1]:.2f} of the likeness (next {share[2]:.2f}, {share[3]:.2f}); "
          f"radius, lowest over median {radius.min() / np.median(radius):.2f}; largest empty arc {np.diff(np.r_[angle[order], angle[order][0] + 360]).max():.0f} deg")
    print("sides along the ring: " + "".join(f.side[epg][order][k][0] for k in range(len(epg))))
    near = np.abs((angle[:, None] - angle[None] + 180) % 360 - 180)
    direct = m[epg][:, epg].toarray()
    direct = direct + direct.T
    print("direct contacts between two EPG cells, by how far apart on the ring: " + ", ".join(
        f"{a}-{b} deg {direct[(near >= a) & (near < b) & ~np.eye(len(epg), dtype=bool)].mean():.1f}" for a, b in ((0, 30), (30, 60), (60, 120), (120, 181))))
    got = dict(EPG={int(f.ids[c]): round(float(a), 1) for c, a in zip(epg, angle)})
    d7 = pick(["Delta7"])
    for name in ("PFL3", "PFL2"):
        cells = pick([name])
        w = m[epg][:, cells].toarray().T - m[d7][:, cells].toarray().T @ (m[epg][:, d7].toarray().T > 0) * 0   # Delta7 is read apart, below
        a, firm = mean_angle(w, angle)
        got[name] = {int(f.ids[c]): round(float(x), 1) for c, x in zip(cells, a)}
        print(f"{name}: {len(cells)} cells; EPG contacts a cell {w.sum(1).min():.0f} to {w.sum(1).max():.0f}; how firm the preferred heading is (0 to 1) {firm.min():.2f} to {firm.max():.2f}")
        for s in ("left", "right"):
            k = f.side[cells] == s
            print(f"   soma {s}: preferred headings " + " ".join(f"{x:+.0f}" for x in np.sort(a[k])))
    pfl3 = pick(["PFL3"])
    prefer = np.array([got["PFL3"][int(i)] for i in f.ids[pfl3]])
    fc2 = pick(["FC2A", "FC2B", "FC2C"])
    w = m[fc2][:, pfl3].toarray()
    a, firm = mean_angle(w, prefer)
    reach = w.sum(1) > 0
    got["FC2"] = {int(f.ids[c]): round(float(x), 1) for c, x, r in zip(fc2, a, reach) if r}
    print(f"FC2: {len(fc2)} cells, {int(reach.sum())} contact a PFL3 ({w.sum():.0f} contacts; by type " + ", ".join(f"{t} {w[f.type[fc2] == t].sum():.0f}" for t in ("FC2A", "FC2B", "FC2C"))
          + f"); how firm the goal direction is {firm[reach].min():.2f} to {firm[reach].max():.2f}; largest empty arc {np.diff(np.r_[np.sort(a[reach]), np.sort(a[reach])[0] + 360]).max():.0f} deg")
    print(f"EPG to PFL3 contacts {m[epg][:, pfl3].sum():.0f}; Delta7 to PFL3 {m[d7][:, pfl3].sum():.0f}; EPG to Delta7 {m[epg][:, d7].sum():.0f}; PFL3 sign {set(sign[pfl3])}, Delta7 sign {set(sign[d7])}, FC2 sign {set(sign[fc2])}")
    FILE.write_text(json.dumps(got, indent=0))
