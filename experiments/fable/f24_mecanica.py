"""F24, a check of the body: what one twitch of each unit of the car does to the chassis, at rest and while driving, against the same
car with no twitch. No brain, no cord. It shows whether the two steering muscles are mirror images of each other.

python -m experiments.fable.f24_mecanica
"""
import numpy as np
from experiments.lazo.world import STEP
from experiments.fable.f17 import body
from experiments.fable import f18

def state(b, rover):
    pos, head = b.d.xpos[rover][:2].copy(), np.radians(b.gaze())
    return pos + f18.FRONT * np.array([np.cos(head), np.sin(head)]), np.degrees(head)

for moving in (0., .5, 1.):
    for unit in range(4):
        b = body("auto"); rover = b.model.body("rover").id
        for _ in range(100):                                   # two seconds to settle, driving or not
            b.act(np.array([moving, 0, 0, 0.]))
        m0, h0 = state(b, rover)
        ref = body("auto")
        for _ in range(100):
            ref.act(np.array([moving, 0, 0, 0.]))
        for k in range(25):                                    # a twitch of 0.1 s, then 0.4 s more
            u = np.array([moving, 0, 0, 0.]); u[unit] = max(u[unit], 1. if k < 5 else 0.)
            if k < 5: u[unit] = 1.
            b.act(u); ref.act(np.array([moving, 0, 0, 0.]))
        m1, h1 = state(b, rover); r1, rh = state(ref, ref.model.body("rover").id)
        d = m1 - r1; a = np.radians(rh)
        print(f"drive {moving:.1f} | twitch of unit {unit}: mouth moves {d[0]*np.cos(a)+d[1]*np.sin(a):+.4f} m ahead, {-d[0]*np.sin(a)+d[1]*np.cos(a):+.4f} m to the left, heading {((h1 - rh + 180) % 360) - 180:+.2f} deg (against no twitch)")
