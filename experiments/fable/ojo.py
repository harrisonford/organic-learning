"""The given eye with what the fly's LC10a cells also have and the given eye lacks: an antagonistic motion surround at the
neighbouring elevations (Ribeiro et al. 2018, Fig. 5B), so that a tall object drives a cell little (Schretter et al. 2025, Fig. 3a:
LC10a prefer about 15 to 30 deg in width and height, with almost nothing at 45 to 90 deg of height).

The centre is the base's eye, number for number (with K = 0 this class gives the same output). What is mine and not from the papers:
the neighbours sit one receptive field above and below (NEXT = 25 deg, the span Ribeiro et al. give for the field), they have the
centre's shape, and they take away as much as the centre gives (K = 1), so that motion that covers the centre and both neighbours
gives nothing. Given, not learned.

python -m experiments.fable.ojo      the bench: what each eye answers to a ball that comes nearer and to a ball that passes
"""
import numpy as np

from experiments.lazo.world import EL, STEP, Motion


class Small(Motion):
    NEXT, K = 25., 1.

    def __init__(self, az, el, left):
        super().__init__(az, el, left)
        el = np.asarray(el, float)
        whole = np.exp(-((EL[None] - el[:, None]) ** 2) / (2 * 10 ** 2)).T                       # the centre before its scaling, rows x cells
        scale = np.where(whole > 0, self.up / np.maximum(whole, 1e-300), 0.).max(0)               # the centre's own scaling, one number per cell
        self.near = [np.exp(-((EL[None] - (el[:, None] + d)) ** 2) / (2 * 10 ** 2)).T * scale for d in (self.NEXT, -self.NEXT)]

    def __call__(self, lum):
        dark = np.maximum(0, 1 - lum / max(lum.mean(), 1e-3))
        here = np.maximum(0, .9 - lum / np.maximum(lum.mean(1, keepdims=True), 1e-3))
        self.seen = float((self.every * here[:, :-self.GAP]).sum() / 20)
        if self.slow is None:
            self.slow = dark.copy()
        m = self.slow[:, :-self.GAP] * dark[:, self.GAP:] - self.slow[:, self.GAP:] * dark[:, :-self.GAP]
        self.slow += (dark - self.slow) * STEP / self.TAU
        out = np.empty(len(self.left))
        for cells, p in zip(self.sides, (np.maximum(m, 0), np.maximum(-m, 0))):
            q = np.maximum(0, p - p.mean())
            across = q @ self.across[:, cells]                                                  # rows x cells: the motion along each row, through the cell's width
            centre = (across * self.up[:, cells]).sum(0)
            around = sum((across * n[:, cells]).sum(0) for n in self.near) / 2
            out[cells] = np.maximum(0, centre - self.K * around)
        return out / (out + self.HALF)


def bench():
    import os
    os.environ.setdefault("MUJOCO_GL", "egl")
    from .f01 import G, ready
    from .f17 import body
    ready([0])
    f, lc = G["fly"], G["lc"]
    b, left = body("libre"), f.side[lc] == "left"
    rover = b.model.body("rover").id
    b.act(np.zeros(b.units))
    pos, head = b.d.xpos[rover][:2].copy(), np.radians(b.gaze())

    def show(at):
        b.d.mocap_pos[0] = [at[0], at[1], .17]
        b.act(np.zeros(b.units))
        return b.look()

    for name, make in (("given eye", Motion), ("with the surround", Small), ("surround with K = 0 (must equal the given eye)", lambda *a: type("Zero", (Small,), dict(K=0.))(*a))):
        eye, d, rows = make(G["az"][lc], G["el"][lc], left), 1.6, {}
        while d > .24:                                                                          # a still ball dead ahead, coming nearer at 0.3 m/s
            o = eye(show(pos + d * np.array([np.cos(head), np.sin(head)])))
            rows.setdefault(round(d * 10) / 10, []).append(o.sum())
            d -= .3 * STEP
        eye, acc = make(G["az"][lc], G["el"][lc], left), []
        for i in range(100):                                                                    # the ball at 0.8 m passing to the left at 60 deg/s
            a = np.radians(-30 + 60 * i * STEP)
            acc.append(eye(show(pos + .8 * np.array([np.cos(head + a), np.sin(head + a)]))).sum())
        print(f"{name}: summed output with the ball coming nearer, by distance: " + "  ".join(f"{k}: {np.mean(rows[k]):.1f}" for k in (1.2, .8, .6, .4, .3, .2))
              + f" | ball passing at 0.8 m: {np.mean(acc[5:]):.1f}", flush=True)


if __name__ == "__main__":
    bench()
