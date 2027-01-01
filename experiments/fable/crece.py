"""A second given eye: dark edges that move outward from the centre of a cell's field, on opposite sides at once (something that grows).
After the LPLC2 cells of the fly (Klapoetke et al. 2017): four arms, each excited by motion away from the centre and inhibited by motion
towards it. Given, not learned. The motion signal, its time constant and its saturation are the ones of the first eye (world.Motion)."""
import numpy as np

from experiments.lazo.world import AZ, EL, STEP, Motion

WIDE = 15.            # deg, how far an arm reaches (the field of an LPLC2 is about 60 deg across)


class Loom:
    TAU, GAP, HALF = Motion.TAU, Motion.GAP, Motion.HALF

    def __init__(self, az, el, left):
        """az, el of each cell (az from the front towards the cell's own side); left = belongs to the left eye"""
        see, self.slow = np.where(left, az, -az), None           # deg, + = left of the robot
        across, up = AZ[:-self.GAP] + 3, EL[:-1] + 2.5            # where each sideways and each upward motion signal sits
        fall = lambda at, centre: np.exp(-((at[None] - centre[:, None]) ** 2) / (2 * WIDE ** 2))
        share = lambda w: w / np.maximum(w.sum((1, 2), keepdims=True), 1e-6)
        ga, ge, gau, geu = fall(across, see), fall(EL, el), fall(AZ, see), fall(up, el)
        self.arms = [share(ge[:, :, None] * (ga * (across[None] > see[:, None]))[:, None]),        # left of the centre: outward is leftward
                     share(ge[:, :, None] * (ga * (across[None] < see[:, None]))[:, None]),        # right of it: outward is rightward
                     share((geu * (up[None] > el[:, None]))[:, :, None] * gau[:, None]),           # above: outward is upward
                     share((geu * (up[None] < el[:, None]))[:, :, None] * gau[:, None])]           # below: outward is downward

    def __call__(self, lum):
        dark = np.maximum(0, 1 - lum / max(lum.mean(), 1e-3))
        if self.slow is None:
            self.slow = dark.copy()
        g = self.GAP
        side = self.slow[:, :-g] * dark[:, g:] - self.slow[:, g:] * dark[:, :-g]       # + = towards the left
        rise = self.slow[:-1] * dark[1:] - self.slow[1:] * dark[:-1]                   # + = upward
        self.slow += (dark - self.slow) * STEP / self.TAU
        out = [np.maximum(0, (arm * m).sum((1, 2))) for arm, m in zip(self.arms, (side, -side, rise, -rise))]
        grows = np.sqrt(out[0] * out[1]) + np.sqrt(out[2] * out[3])                    # both sides of the centre at once: a passing thing gives nothing
        return grows / (grows + self.HALF)
