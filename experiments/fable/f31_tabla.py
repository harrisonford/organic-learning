"""F31's table: meals of each saved cord in each room against its meals in the grey room, and the time it spends near a post.

python -m experiments.fable.f31_tabla
"""
import json
import re

import numpy as np

from .f19 import OUT
from .f31 import ROOMS, posts

AT = np.array([[float(a), float(b)] for a, b in re.findall(r'pos="(-?[\d.]+) (-?[\d.]+) \.3"', posts())])
NEAR, HUNTERS = .3, (1, 2, 3, 91, 94, 95, 96, 97)       # m from a post; the cords that hunt in the grey room (F19f, F22)


def near(pos):
    return float((np.hypot(pos[:, None, 0] - AT[None, :, 0], pos[:, None, 1] - AT[None, :, 1]).min(1) < NEAR).mean())


if __name__ == "__main__":
    assert len(AT) == 12
    rows = {}
    for name, room in ROOMS.items():
        for p in sorted((OUT / f"f31_r{room}").glob("*.json")):
            j = json.loads(p.read_text())
            rows.setdefault(j["seed"], {})[name] = (j["hunt"], near(np.load(p.with_suffix(".npz"))["pos"]))
    print("cord | meals: " + " | ".join(ROOMS) + " | of its way forward with the prey ahead: the same rooms | turned, deg/s | time within 0.3 m of a post: grey room (its track against the same places), posts")
    for seed in sorted(rows):
        r = rows[seed]
        cell = lambda k, f: " · ".join(f(r[n][0][k]) if n in r else "  -" for n in ROOMS)
        print(f"{seed:3d}{' ' if seed in HUNTERS else '*'}| " + cell("meals", lambda v: f"{v:3d}") + " | " + cell("toward", lambda v: f"{v:.2f}") + " | " + cell("turned", lambda v: f"{v:3.0f}")
              + " | " + " · ".join(f"{r[n][1]:.3f}" if n in r else "  -" for n in ("gris", "postes")))
    print("* does not hunt in the grey room")
    for name in list(ROOMS)[1:]:
        g = [(rows[s]["gris"][0]["meals"], rows[s][name][0]["meals"]) for s in HUNTERS if s in rows and "gris" in rows[s] and name in rows[s]]
        if g:
            print(f"{name:7s} of {len(g)} hunters: eats a third or less of its grey-room meals in {sum(3 * b <= a for a, b in g)}, half or more in {sum(2 * b >= a for a, b in g)}")
    print("looked at afterwards, in the room with posts: the posts each cord comes within 0.3 m of, in order | how many of its moves from one post to another go back to the one before | longest stay")
    for p in sorted((OUT / f"f31_r{ROOMS['postes']}").glob("*.npz")):
        pos = np.load(p)["pos"]
        d = np.hypot(pos[:, None, 0] - AT[None, :, 0], pos[:, None, 1] - AT[None, :, 1])
        k, by = d.argmin(1), d.min(1) < NEAR
        seq = []
        for i in np.flatnonzero(by):
            if not seq or seq[-1] != k[i]:
                seq.append(int(k[i]))
        stay = np.diff(np.flatnonzero(np.diff(np.r_[0, by.astype(int), 0])).reshape(-1, 2), axis=1).ravel() * .02
        back = sum(a == c for a, c in zip(seq, seq[2:]))
        print(f"{p.stem.split('_')[2]:>3s} | {' '.join(map(str, seq)) or '-'} | {back} of {max(len(seq) - 2, 0)} | {stay.max() if len(stay) else 0:.0f} s")
    g = [(rows[s]["gris"][1], rows[s]["postes"][1]) for s in HUNTERS if s in rows and "gris" in rows[s] and "postes" in rows[s]]
    if g:
        print(f"near a post at least twice its grey-room track: {sum(b >= 2 * a and b > 0 for a, b in g)} of {len(g)}")
