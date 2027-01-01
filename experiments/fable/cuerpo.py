"""Bodies the brain was not born for. Each has actuators the cord knows nothing about: which they are, what they move, how hard.

Every actuator is pulled by two motor units, as a joint by two muscles: one drives it one way, one the other. A unit's activity is 0 to 1.
What the body gives back to the brain is only what the cameras see.

eje:    the rover of world.py turning on a pivot at the middle of its axle (it can rise and turn, not travel). Two wheels.
torre:  the chassis is fixed, the cameras sit on a head that pans. One motor, light and fast.
ambos:  wheels on the pivot and the panning head: three motors for one turn.
libre:  the rover of world.py as it is, free on the floor. Two wheels.
"""
import numpy as np

from experiments.lazo.world import AZ, EL, H, W, XML, Rover, wrap

FREE = "<freejoint/>"
PIVOT = '<joint name="rise" type="slide" axis="0 0 1"/><joint name="yaw" type="hinge" axis="0 0 1" pos=".03 0 0"/>'
CAMS = XML[XML.index('<camera name="c0"'):XML.index("<body pos=")]
HEAD = ('<body name="head" pos="0 0 .12"><joint name="pan" type="hinge" axis="0 0 1" damping=".0004"/>'
        '<geom type="box" size=".02 .02 .015" mass=".05" contype="0" conaffinity="0"/>' + CAMS.replace('pos="0 0 .12"', 'pos="0 0 0"') + "</body>\n  ")
WHEELS = XML[XML.index("<actuator>") + len("<actuator>"):XML.index("</actuator>")]
PAN = '<velocity joint="pan" kv=".002" forcerange="-.01 .01"/>'
TOP = dict(wheel=14., pan=5.)                    # rad/s at full command: the limit world.py gives its wheels; the head's is mine


def build(kind):
    x = XML
    if kind in ("eje", "ambos"):
        x = x.replace(FREE, PIVOT)
    if kind == "torre":
        x = x.replace(FREE, "")
    if kind in ("torre", "ambos"):
        x = x.replace(CAMS, HEAD)
        x = x.replace(WHEELS, (WHEELS if kind == "ambos" else "") + PAN)
    return x


class Body(Rover):
    """strength: share of the full command each actuator really gets (a weak motor). lag: steps of 20 ms a command takes to arrive."""
    def __init__(self, kind="eje", strength=None, lag=0):
        import mujoco as mj
        self.kind, self.mj, self.model = kind, mj, mj.MjModel.from_xml_string(build(kind))
        self.d = mj.MjData(self.model)
        self.eye = mj.Renderer(self.model, height=H, width=W)
        az = (AZ[:, None] + [-1, 0, 1]).ravel()                  # the sampling of world.Rover, unchanged
        el = (EL[:, None] + [-2, 0, 2]).ravel()
        cam = np.clip(np.round(-az / 90).astype(int) + 1, 0, 2)
        off = np.radians(az - np.array([90, 0, -90])[cam])
        x = np.clip(((1 - np.tan(off)) * W / 2).astype(int), 0, W - 1)
        f = (H / 2) / np.tan(np.radians(67.38 / 2))
        y = np.clip((H / 2 - np.tan(np.radians(el))[:, None] / np.cos(off)[None] * f).astype(int), 0, H - 1)
        self.at = (np.broadcast_to(cam, y.shape), y, np.broadcast_to(x, y.shape))
        self.top = np.array([TOP["pan"] if self.model.actuator(i).trnid[0] == self.joint("pan") else TOP["wheel"] for i in range(self.model.nu)])
        self.strength = np.ones(self.model.nu) if strength is None else np.asarray(strength, float)
        self.units = 2 * self.model.nu
        self.wait = [np.zeros(self.model.nu) for _ in range(lag)]
        mj.mj_forward(self.model, self.d)

    def joint(self, name):
        try:
            return self.model.joint(name).id
        except KeyError:
            return -1

    def angle(self, name):
        j = self.joint(name)
        return 0. if j < 0 else float(np.degrees(self.d.qpos[self.model.jnt_qposadr[j]]))

    def gaze(self):
        """deg, where the cameras' front points in the world"""
        return (self.heading() if self.kind == "libre" else self.angle("yaw")) + self.angle("pan")

    def act(self, units):
        """activity of the motor units, two per actuator, to commands; then 20 ms of physics. Returns the command sent."""
        u = np.asarray(units, float)
        cmd = np.clip(u[0::2] - u[1::2], -1, 1) * self.top * self.strength
        if self.wait:
            self.wait.append(cmd)
            cmd = self.wait.pop(0)
        self.d.ctrl[:] = cmd
        self.mj.mj_step(self.model, self.d, nstep=10)
        return cmd

    def hand(self, turn):
        """the interface written by hand in L02, for reference: deg/s (+ = left) shared among the motors this body has."""
        cmd = np.zeros(self.model.nu)
        t = np.radians(turn)
        for i in range(self.model.nu):
            j = self.model.actuator(i).trnid[0]
            cmd[i] = t if j == self.joint("pan") else (-1 if j == self.joint("left") else 1) * t * .082 / .05
        if self.kind == "ambos":
            cmd[:2] *= .5
            cmd[2] *= .5
        cmd = np.clip(cmd, -self.top, self.top) * self.strength
        if self.wait:
            self.wait.append(cmd)
            cmd = self.wait.pop(0)
        self.d.ctrl[:] = cmd
        self.mj.mj_step(self.model, self.d, nstep=10)
        return cmd


__all__ = ["Body", "wrap"]
