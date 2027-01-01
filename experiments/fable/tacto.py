"""A pen and a sense of touch at the front (F16). Both are given, as the eye is.

The pen: a round wall, low (under the cameras' horizon) and of the colour of the floor, so the eye sees nothing of it; the robot is born
in its middle. ACROSS is one and a half times the robot's length. Chosen before any cord was made, from twitches alone (no brain):
at .40 m the front touches 3 to 7 % of the time, at .30 m 13 to 19 % (some 100 times in a ten-minute nest) and the robot still turns at
four fifths of its free rate; at .27 m it turns at half.

The touch: the front of the chassis is at a wall, or it is not (a bumper with 5 mm of give; all or none). While it is, the pair of
ascending cells that puts the most contacts on the backward-walking cells of the map fires (`AN_LAL_1`, one cell on each side, both
at once: one bumper). In the fly a pair of ascending cells carries touch on the front of the body to those cells and makes it walk
backward (Sen, Wang and Dickson 2019, the TwoLumps cells). The map does not name the TwoLumps cells: that `AN_LAL_1` are the same pair is
my guess from what they contact, not an annotation.
"""
import numpy as np

from . import cuerpo

ACROSS, TALL, THICK, PARTS, GIVE = .3, .08, .01, 24, .005       # m: the pen's inner width, the wall's height and thickness; the bumper's give
FRONT = .09                                                       # m ahead of the chassis' middle from where a contact counts as the front (its face is at .10)
CELLS, RATE = "AN_LAL_1", 100.                                    # the cells that carry the touch, and Hz while touching (the eye's full rate)


def walls():
    r, out = ACROSS / 2, []
    half = (r + 2 * THICK) * np.tan(np.pi / PARTS)
    for k in range(PARTS):
        a = 2 * np.pi * k / PARTS
        out.append(f'<geom name="wall{k}" type="box" size="{THICK} {half:.4f} {TALL / 2}" pos="{(r + THICK) * np.cos(a):.4f} {(r + THICK) * np.sin(a):.4f} {TALL / 2}" '
                   f'euler="0 0 {np.degrees(a):.3f}" rgba=".85 .85 .85 1" margin="{GIVE}" gap="{GIVE}"/>')
    return "".join(out)


class Pen(cuerpo.Body):
    """the same body, born in the middle of the pen, looking `turn` deg to the left of the world's x"""
    def __init__(self, *a, turn=0., **k):
        one = cuerpo.build
        cuerpo.build = lambda kind: one(kind).replace("</worldbody>", walls() + "</worldbody>")
        try:
            super().__init__(*a, **k)
        finally:
            cuerpo.build = one
        m = self.model
        self.rover = m.body("rover").id
        self.chassis = next(g for g in range(m.ngeom) if m.geom_bodyid[g] == self.rover and m.geom_type[g] == self.mj.mjtGeom.mjGEOM_BOX)
        self.wall = np.array([(m.geom(g).name or "").startswith("wall") for g in range(m.ngeom)])
        self.felt = []
        self.d.qpos[3:7] = [np.cos(np.radians(turn) / 2), 0, 0, np.sin(np.radians(turn) / 2)]
        self.mj.mj_forward(m, self.d)

    def touch(self):
        """1 while the front of the chassis is at a wall, else 0"""
        d, on = self.d, 0.
        for c in d.contact[:d.ncon]:
            if (c.geom1 == self.chassis and self.wall[c.geom2]) or (c.geom2 == self.chassis and self.wall[c.geom1]):
                if (d.xmat[self.rover].reshape(3, 3).T @ (c.pos - d.xpos[self.rover]))[0] > FRONT:
                    on = 1.
        self.felt.append(on)
        return on

    def gap(self):
        """m from the front face of the chassis to the wall, along where it points"""
        r, here, a = ACROSS / 2, self.d.xpos[self.rover][:2], np.radians(self.heading())
        u = np.array([np.cos(a), np.sin(a)])
        return float(-here @ u + np.sqrt(max((here @ u) ** 2 - here @ here + r * r, 0.)) - .10)
