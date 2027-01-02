"""A body where one muscle alone does nothing (F17).

auto:  the rover of world.py with its two wheels on ONE motor (they share its pull, as through a differential) and, where the caster was,
       a small wheel that a second motor steers (a ball on an axle: it rolls one way and grips sideways). The steering is held by two muscles against each other: it goes where their difference
       says and comes back to the middle when they rest. Alone, the steering moves nothing the cameras can see; alone, the drive goes
       straight. To turn, both must act at once.

Pares: premotor cells. In a spinal cord, cells that end on several muscles at once carry the muscle synergies (Takei et al. 2017; Levine et
       al. 2014). Here the cord gets, besides its own line to every motor unit, one such cell for every pair of units of two different
       actuators: all the pairs, none chosen. A premotor cell twitches like a unit does, and its two units twitch with it. The brain's
       cells make contacts on units and on premotor cells by the same rule.
"""
import numpy as np

from experiments.lazo.world import XML

from . import cuerpo

CASTER = '<geom type="sphere" size=".015" pos="-.085 0 -.035" mass=".03" friction=".01 .001 .0001" priority="1"/>'
STEER = ('<body pos="-.085 0 -.03"><joint name="steer" type="hinge" axis="0 0 1" damping=".0015" range="-40 40" limited="true"/>'
         '<geom type="box" size=".005 .005 .005" mass=".01" contype="0" conaffinity="0"/>'
         '<body name="ball"><joint name="roll" type="hinge" axis="0 1 0" damping=".00002"/><geom type="sphere" size=".02" mass=".03"/></body></body>')
TENDON = '<contact><exclude body1="rover" body2="ball"/></contact><tendon><fixed name="drive"><joint joint="left" coef=".5"/><joint joint="right" coef=".5"/></fixed></tendon>'
MOTORS = '<velocity tendon="drive" kv=".08" forcerange="-.24 .24"/><position joint="steer" kp=".05" forcerange="-.05 .05"/>'
TURN = np.radians(34.)                           # the steering wheel's angle at full difference between its two muscles


def build():
    assert CASTER in XML
    x = XML.replace(CASTER, STEER)
    return x[:x.index("<actuator>")] + TENDON + "<actuator>" + MOTORS + x[x.index("</actuator>"):]


class Auto(cuerpo.Body):
    """units: 0 drive forward, 1 drive back, 2 and 3 the two muscles of the steering"""
    def __init__(self, strength=None, lag=0):
        one = cuerpo.build
        cuerpo.build = lambda kind: build()
        try:
            super().__init__(kind="libre", strength=strength, lag=lag)
        finally:
            cuerpo.build = one
        self.top = np.array([cuerpo.TOP["wheel"], TURN])


class Pares:
    def __init__(self, b):
        self.b, n = b, b.units
        self.pairs = [(i, j) for i in range(n) for j in range(i + 1, n) if i // 2 != j // 2]
        self.mix = np.r_[np.eye(n), np.zeros((len(self.pairs), n))]
        for k, (i, j) in enumerate(self.pairs):
            self.mix[n + k, [i, j]] = 1
        self.units = n + len(self.pairs)

    def act(self, units):
        return self.b.act(np.asarray(units, float) @ self.mix)

    def __getattr__(self, name):
        return getattr(self.b, name)
