"""F24, a reference for the body and not conduct: what the car and the free rover can do in the hunt of F19 when a hand-made rule steers
them by the prey's true bearing (full drive, steering in proportion to the bearing up to 30 deg, stop while the mouth is on the prey).
No brain, no cord.

python -m experiments.fable.f24_mano
"""
import numpy as np
from experiments.lazo.world import STEP, wrap
from experiments.fable import f18
from experiments.fable.f17 import body
from experiments.fable.f19 import AHEAD
from experiments.fable.f19_caza import Prey

def run(kind, seed, back=True, seconds=180.):
    b, world = body(kind), Prey(7000 + seed, f18.FAR, 0.)
    rover = b.model.body("rover").id
    on, eaten, meals, go, toward, lost_turn = 0., False, 0, 0., 0., 0
    last = None
    for _ in range(round(seconds / STEP)):
        pos, head = b.d.xpos[rover][:2].copy(), np.radians(b.gaze())
        at = world.prey(pos, head, eaten)
        b.d.mocap_pos[0] = [at[0], at[1], .17]
        mouth = pos + f18.FRONT * np.array([np.cos(head), np.sin(head)])
        taste = bool(np.hypot(*(at - mouth)) <= f18.BALL + f18.REACH)
        bear = float(wrap(np.degrees(np.arctan2(at[1] - pos[1], at[0] - pos[0])) - b.gaze()))
        s = np.clip(abs(bear) / 30, 0, 1)
        if kind == "auto":
            rev = back and abs(bear) > 100                      # a prey behind: back up with the wheels turned the other way
            u = [0. if taste or rev else 1., 1. if rev and not taste else 0., s * ((bear < 0) != rev), s * ((bear > 0) != rev)]
        else:                                                   # free rover: left fwd, left back, right fwd, right back
            f = 0. if taste else 1.
            u = [f * (1 - s * (bear > 0)), s * (bear > 0) * (abs(bear) > 30), f * (1 - s * (bear < 0)), s * (bear < 0) * (abs(bear) > 30)]
        b.act(np.array(u, float))
        on += STEP * taste
        eaten = on >= f18.EAT
        meals += eaten
        on = 0. if eaten else on
        if last is not None:
            d = pos - last
            step = max(0., d[0] * np.cos(head) + d[1] * np.sin(head))
            go += step
            toward += step * (abs(bear) < AHEAD)
        last = pos
    return meals, world.lost, go, toward / max(go, 1e-9)

for kind, back in (("auto", True), ("auto", False), ("libre", True)):
    for seed in (1, 2, 3):
        m, lost, go, t = run(kind, seed, back)
        print(f"{kind:5s} {'with' if back else 'no  '} reverse seed {seed}: meals {m:2d}, prey lost {lost}, made {go:5.1f} m forward, {t:.2f} of it with the prey ahead", flush=True)
