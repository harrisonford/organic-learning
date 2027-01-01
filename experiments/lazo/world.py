"""Rover, panoramic camera and a dark moving target. The brain gets pixels, the wheels get descending spikes."""
import numpy as np

STEP = 0.02
AZ = np.arange(-135, 136, 3.)          # deg, + = left of the robot
EL = np.arange(-30, 31, 5.)
W, H = 90, 60

XML = """
<mujoco><option timestep=".002" integrator="implicitfast"/>
<visual><global offwidth="200" offheight="200"/><headlight ambient=".9 .9 .9" diffuse="0 0 0" specular="0 0 0"/><map znear=".002"/></visual>
<asset><texture name="sky" type="skybox" builtin="flat" rgb1=".85 .85 .85" rgb2=".85 .85 .85" width="64" height="64"/></asset>
<default><geom friction=".85 .003 .0001" condim="3"/></default>
<worldbody>
 <geom type="plane" size="20 20 .1" rgba=".85 .85 .85 1"/>
 <body name="rover" pos="0 0 .051"><freejoint/>
  <geom type="box" size=".10 .065 .024" mass=".75"/>
  <geom type="sphere" size=".015" pos="-.085 0 -.035" mass=".03" friction=".01 .001 .0001" priority="1"/>
  <camera name="c0" pos="0 0 .12" xyaxes="1 0 0 0 0 1" fovy="67.38"/>
  <camera name="c1" pos="0 0 .12" xyaxes="0 -1 0 0 0 1" fovy="67.38"/>
  <camera name="c2" pos="0 0 .12" xyaxes="-1 0 0 0 0 1" fovy="67.38"/>
  <body pos=".03 .082 0"><joint name="left" axis="0 1 0" damping=".002"/><geom type="cylinder" size=".05 .012" euler="90 0 0" mass=".08"/></body>
  <body pos=".03 -.082 0"><joint name="right" axis="0 1 0" damping=".002"/><geom type="cylinder" size=".05 .012" euler="90 0 0" mass=".08"/></body>
 </body>
 <body name="prey" mocap="true" pos="1 0 .17"><geom name="prey" type="sphere" size=".12" rgba=".03 .03 .03 1" contype="0" conaffinity="0"/></body>
</worldbody>
<actuator><velocity joint="left" kv=".04" forcerange="-.12 .12"/><velocity joint="right" kv=".04" forcerange="-.12 .12"/></actuator>
</mujoco>"""


def wrap(a):
    return (np.asarray(a) + 180) % 360 - 180


class Rover:
    def __init__(self):
        import mujoco as mj
        self.mj, self.model = mj, mj.MjModel.from_xml_string(XML)
        self.d = mj.MjData(self.model)
        self.eye = mj.Renderer(self.model, height=H, width=W)
        # 1 deg samples, averaged to the 3 x 5 deg grid
        az = (AZ[:, None] + [-1, 0, 1]).ravel()
        el = (EL[:, None] + [-2, 0, 2]).ravel()
        cam = np.clip(np.round(-az / 90).astype(int) + 1, 0, 2)      # c0 looks left, c1 ahead, c2 right
        off = np.radians(az - np.array([90, 0, -90])[cam])
        x = np.clip(((1 - np.tan(off)) * W / 2).astype(int), 0, W - 1)
        f = (H / 2) / np.tan(np.radians(67.38 / 2))
        y = np.clip((H / 2 - np.tan(np.radians(el))[:, None] / np.cos(off)[None] * f).astype(int), 0, H - 1)
        self.at = (np.broadcast_to(cam, y.shape), y, np.broadcast_to(x, y.shape))

    def __del__(self):
        """closing the renderer keeps 20 MB less per process after many bodies"""
        if hasattr(self, "eye"):
            self.eye.close()

    def place(self, bearing, dist):
        a = np.radians(bearing)
        self.d.mocap_pos[0] = [dist * np.cos(a), dist * np.sin(a), .17]

    def heading(self):
        q = self.d.qpos[3:7]
        return np.degrees(np.arctan2(2 * (q[0] * q[3] + q[1] * q[2]), 1 - 2 * (q[2] ** 2 + q[3] ** 2)))

    def look(self):
        """luminance on the EL x AZ grid"""
        im = []
        for c in ("c0", "c1", "c2"):
            self.eye.update_scene(self.d, camera=c)
            r, g, b = np.moveaxis(self.eye.render(), 2, 0).astype("u2")
            im.append((r + g + b) / 3)                              # .mean(2), in less than half the time
        v = np.stack(im)[self.at].astype("f4")
        return v.reshape(len(EL), 3, len(AZ), 3).mean((1, 3)) / 255

    def drive(self, speed, turn):
        """m/s and deg/s (+ = left) to wheel speeds, then 20 ms of physics"""
        t = np.radians(turn) * .164 / 2
        self.d.ctrl[:] = np.clip([(speed - t) / .05, (speed + t) / .05], -14, 14)
        self.mj.mj_step(self.model, self.d, nstep=10)


class Motion:
    """Dark local motion, front to back in each eye (Hindmarsh Sten et al. 2021). Given, not learned."""
    TAU, GAP, HALF = .04, 2, .02

    def __init__(self, az, el, left):
        """az, el of each cell; left = belongs to the left eye"""
        self.slow = None
        see = np.where(left, az, -az)
        # the field of a cell is across x up, so its sum is taken first across and then up: no table of cells x pixels. The same numbers to 1e-15
        self.across = np.exp(-((AZ[None] + 3 - see[:, None]) ** 2) / (2 * 8 ** 2))[:, :-self.GAP].T
        up = np.exp(-((EL[None] - el[:, None]) ** 2) / (2 * 10 ** 2)).T
        self.up = up * (self.across.max(0) * up.max(0) > .3) / np.maximum(self.across.sum(0) * up.sum(0), 1e-6)
        self.every = self.up @ self.across.T                    # what all the cells together take from each pixel
        self.sides = [np.flatnonzero(left), np.flatnonzero(~left)]
        self.left, self.seen = left, 0.

    def sums(self, x, cells=slice(None)):
        return ((x @ self.across[:, cells]) * self.up[:, cells]).sum(0)

    def __call__(self, lum):
        dark = np.maximum(0, 1 - lum / max(lum.mean(), 1e-3))
        here = np.maximum(0, .9 - lum / np.maximum(lum.mean(1, keepdims=True), 1e-3))     # against its own row: the floor is not an object
        self.seen = float((self.every * here[:, :-self.GAP]).sum() / 20)             # how much dark object both eyes see, still or moving
        if self.slow is None:
            self.slow = dark.copy()
        m = self.slow[:, :-self.GAP] * dark[:, self.GAP:] - self.slow[:, self.GAP:] * dark[:, :-self.GAP]   # + = towards the left
        self.slow += (dark - self.slow) * STEP / self.TAU
        # wide-field motion only suppresses. Subtracting it from the signed map (first version, L02) invented motion elsewhere.
        out = np.empty(len(self.left))
        for cells, p in zip(self.sides, (np.maximum(m, 0), np.maximum(-m, 0))):
            out[cells] = self.sums(np.maximum(0, p - p.mean()), cells)
        return out / (out + self.HALF)
