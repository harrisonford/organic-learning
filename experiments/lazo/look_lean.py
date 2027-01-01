"""Why does this brain look to the left of a dot? The body is held and one dot sways 20 deg to each side of an angle; the turn the ten steering cells ask for, in deg/s, angle by angle.
In front of a brain without a lean it is zero. rest: the dot is not there. Nothing learns.
look.sh -m experiments.lazo.look_lean walk|soft|lived [angles]"""
import sys

import numpy as np

from . import l02, l35, l65, l68, l98
from .l115 import Softly
from .learn import Plastic
from .world import STEP, Rover

G = l02.G

if __name__ == "__main__":
    arm, angles = sys.argv[1], [float(a) for a in sys.argv[2].split(",")] if len(sys.argv) > 2 else (-60, -30, -15, 0, 15, 30, 60)
    l68.ready()
    l98.setup("steady")
    f, eye, body = G["fly"], l35.Eye(), Rover()
    q = Plastic(G["net"][0].twin(5), G["read"], G["lc"], 0., 1, learn=False)
    p = l65.Rest(q)
    world, steer = Softly(q.b, 5) if arm == "soft" else q.b, np.unique(np.concatenate([ix for k in G["read"].values() for ix, _ in k]))
    for at in [None, *angles]:
        hz, n_ = np.zeros(f.n), 0
        for i in range(300):
            a = np.radians((at or 0) + 20 * np.sin(2 * np.pi * i * STEP / 1.))
            body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17 if at is not None else -9]
            body.mj.mj_forward(body.model, body.d)
            n = world.run(STEP * 1e3, eye.cells, eye(body.look()), p.goal, p.own())
            if i >= 50:
                hz += n
        hz /= 250 * STEP
        y = [sum(s * hz[ix].mean() for ix, s in G["read"][k]) for k in ("left", "right")]
        print(f"{arm} dot at {'nowhere' if at is None else at}: asks to turn left {l35.GAIN * (y[0] - y[1]):.0f} deg/s |", " ".join(f"{t} {hz[(f.type == t) & (f.side == 'left')].mean():.0f}/{hz[(f.type == t) & (f.side == 'right')].mean():.0f}"
              for t in (*l02.READ, "AOTU019", "AOTU025", "LC10a", "AOTU041", "LAL010", "LAL074,LAL084")), flush=True)
