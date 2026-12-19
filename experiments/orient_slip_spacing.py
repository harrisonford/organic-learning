"""What each spacing of the motion detectors reads (2026-12-19; docs/LOOP.md, the entry of that date).

The head's motion detectors are pairs of mirrored correlators at several spacings (organic/orient.py `Reafference`,
`scales`): 1, 3, 6 and 12 degrees for the eye's forward model, 1, 3 and 6 for the neck's reflex
(organic/gaze_head.py). The spacings were set by hand. This reads, for a plain shift of the picture in one step, what
a pair at each spacing answers, and what the two sets answer summed.

No room and no head: the picture is a smooth random texture (white noise through a Gaussian low-pass; `grain` is
its width in degrees), read at the 160 places of the eye's window (16 by 10, 3.75 by 4 degrees apart), with the
class as the standard head has it (`mirror` on) and a forward model that predicts no shift, so the slip is the
whole shift. Mean of six textures. The sign is the code's; read the size.

    .venv/bin/python experiments/orient_slip_spacing.py
"""
import os, sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from organic.orient import Reafference  # noqa: E402

SIZE, PER_DEG = 400, 4  # the texture: 400 degrees across (it wraps), four points to a degree


def texture(grain, seed):
    rng = np.random.default_rng(seed)
    n = SIZE * PER_DEG
    f = np.fft.fftfreq(n, d=1.0 / PER_DEG)
    fx, fy = np.meshgrid(f, f)
    low = np.exp(-0.5 * (np.hypot(fx, fy) * grain * 2.0) ** 2)
    img = np.fft.ifft2(np.fft.fft2(rng.normal(size=(n, n))) * low).real
    return (img - img.mean()) / img.std()


def sampler(img, shift):
    """f(dx, dy) -> (values, inside), as `Reafference.change` asks: the texture read at those places, shifted."""
    n = img.shape[0]

    def f(x, y):
        u = (np.asarray(x, float) + shift[0] + SIZE / 2) * PER_DEG
        v = (np.asarray(y, float) + shift[1] + SIZE / 2) * PER_DEG
        i0, j0 = np.floor(u).astype(int), np.floor(v).astype(int)
        a, b = u - i0, v - j0
        i0, j0 = i0 % n, j0 % n
        i1, j1 = (i0 + 1) % n, (j0 + 1) % n
        val = img[j0, i0] * (1 - a) * (1 - b) + img[j0, i1] * a * (1 - b) + img[j1, i0] * (1 - a) * b + img[j1, i1] * a * b
        return val, np.ones(len(val), bool)

    return f


def slip(img, scales, shift):
    re = Reafference(taus=(0.01, 0.03, 0.1, 0.3), scales=scales, dt=0.05)
    re.mirror = True
    re.sent(np.array([1.0, 0.0]))  # a command's copy, so that the slip is read; the model is born at zero
    gx, gy = np.meshgrid((np.arange(16) - 7.5) * 3.75, (np.arange(10) - 4.5) * 4.0)
    re.change(sampler(img, (shift, 0.0)), sampler(img, (0.0, 0.0)), gx.ravel(), gy.ravel(), True)
    return float(re.slip[0])


if __name__ == "__main__":
    shifts = [0.25, 0.5, 1, 2, 3, 4.5, 6, 9, 12, 16, 20]
    sets = [(1.0,), (3.0,), (6.0,), (12.0,), (1.0, 3.0, 6.0), (1.0, 3.0, 6.0, 12.0)]
    for grain in (2.0, 5.0):
        imgs = [texture(grain, seed) for seed in range(6)]
        print(f"\ntexture grain {grain} degrees; slip along the shift, mean of {len(imgs)} textures")
        print("shift".rjust(7) + "".join(str(s).rjust(24) for s in sets))
        for sh in shifts:
            row = [np.mean([slip(img, sc, sh) for img in imgs]) for sc in sets]
            print(f"{sh:7.2f}" + "".join(f"{v:24.3f}" for v in row))
