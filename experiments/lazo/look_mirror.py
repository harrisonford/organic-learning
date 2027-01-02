"""Is the world itself left-right symmetric? Asked by the reader of L80: all its misses are with the pull to the right, so is it the map of the fly or the body and the code?
No brain. One robot gets a target path and random wheel orders, another the mirror image of both. If body, physics, camera and motion detector are fair, the second sees the
mirror image of what the first sees and turns the other way: then the same brain with its sides exchanged at eyes and wheels would only mirror the results of L80.
MUJOCO_GL=egl python -m experiments.lazo.look_mirror [seconds]"""
import sys

import numpy as np

from .world import AZ, EL, STEP, Motion, Rover

if __name__ == "__main__":
    n, rng = round((float(sys.argv[1]) if len(sys.argv) > 1 else 20) / STEP), np.random.default_rng(1)
    az, el = (x.ravel() for x in np.meshgrid(np.arange(-116, 117, 8.), [-10., 0., 10.]))
    a, b = Rover(), Rover()
    see = Motion(np.abs(az), el, az > 0), Motion(np.abs(az), el, az < 0)                # each eye counts from the front to its own side; the second has the sides exchanged
    turn, way, out = 0., 0., []
    for k in range(n):
        turn += -turn * STEP / .3 + 400 * np.sqrt(STEP) * rng.normal()
        way += 60 * STEP + 3 * rng.normal()
        a.place(way, .6), b.place(-way, .6)
        va, vb = a.look(), b.look()
        ma, mb = see[0](va), see[1](vb)
        a.drive(.0, turn), b.drive(.0, -turn)
        out.append((a.heading(), b.heading(), np.abs(va - vb[:, ::-1]).max(), (va - vb[:, ::-1]).mean(), np.abs(ma - mb).max(), (ma - mb).mean(), np.abs(ma).max()))
    o = np.array(out)
    print(f"{n * STEP:.0f} s, turned up to {np.abs(o[:, 0]).max():.0f} deg; headings that should cancel add up to {np.abs(o[:, 0] + o[:, 1]).max():.3f} deg at most, mean {(o[:, 0] + o[:, 1]).mean():+.4f}")
    print(f"luminance: largest difference of a pixel {o[:, 2].max():.3f}, mean {o[:, 3].mean():+.1e}")
    print(f"motion detector: largest difference {o[:, 4].max():.3f} against a largest answer of {o[:, 6].max():.3f}, mean {o[:, 5].mean():+.1e}")
