"""A room with prey and a body that advances: stage 2a of the ladder (docs/RESEARCH_LADDER_PREY.md sections 39, 47;
Kris, 2026-12-07: first a body that advances in bouts, then the robot that walks).

The prey room (organic/prey_room.py) with two things changed. The reach is half a metre, so looking is no longer
enough: the prey has to be gone to. And the head stands on a body that moves over the floor in bouts, as a fish
larva does (a hunt is a short chain of discrete bouts, the prey read again between them: Trivedi & Bollmann 2013;
Patterson et al. 2013; Bolton et al. 2019).

Given, below the head (the pattern for advancing: nothing of it is learned). A bout is asked for with two numbers, a
turn and an advance. The body then turns by that much and goes forward by that much along its heading over
`BOUT["time"]` seconds, fast in the middle and slow at the ends, and rests for `BOUT["rest"]` seconds before it will
begin another; a bout asked for meanwhile is not begun. A bout cannot be larger than `BOUT["turn"]` degrees and
`BOUT["advance"]` metres, what the body does differs from what was asked by its own noise (`BOUT["noise"]`, a
share), and it stops at the edge of the open floor (the furniture stands along the walls). The body's strength
(`body_gain`: what a unit of command does) can be changed, as the eye's and the neck's can.

What the body feels: `room.felt`, the turn (degrees) and the advance (metres) of the last step, as the neck feels its
own turn; and `room.bout_on`, whether a bout is running.

The head's direction given to `set_head` is the neck's, from the body: the room adds the body's heading.

    room = HuntRoom(seed=0)
    began = room.go(turn_deg, advance_m)         # ask the body for a bout; False if it is busy or resting
    room.set_head(neck_yaw, pitch); before, after = room.step()
    room.felt, room.bout_on, room.heading, room.head[:2]
    felt = room.move_body()                      # (optional) the body's 50 ms taken before set_head, so the neck can answer it
"""
import numpy as np

from organic.prey_room import PreyRoom
from organic.sim_room import BODY, DT, HEAD, ROOM, SR, head_z

# set once (2026-12-08) and stated in section 47; not tuned to a result
BOUT = {"time": 0.3, "rest": 0.2, "turn": 60.0, "advance": 0.3, "noise": 0.1, "edge": 1.0}


class HuntRoom(PreyRoom):
    keep_off = 0.25  # a moving prey keeps this far from the head: inside the reach, outside the camera
    # (2026-12-08 03:05; docs/RESEARCH_LADDER_PREY.md section 49) the prey of a body that goes over the floor: where that
    # body can go (the open floor, a metre from the walls) and near the head's own height (within 0.15 m: at the
    # reach's edge that is inside the eye's field with the neck level). In the first world (prey anywhere a person
    # could stand, 0.8 to 1.7 m up) a prey within reach was outside the eye's field nine times in ten.
    heights = (HEAD[2] - 0.15, HEAD[2] + 0.15)
    margin, spawn_margin = BOUT["edge"], BOUT["edge"] + 0.2

    def __init__(self, seed=0, reach=0.5, body_gain=(1.0, 1.0), **kw):
        self.head = np.array(HEAD, float)  # this room's own: it moves
        self.heading = 0.0  # where the body points, degrees in the room
        self.neck = 0.0  # the neck's turn from the body, as last given
        self.body_gain = np.array(body_gain, float)  # what a unit of command does: (turn, advance)
        self.brng = np.random.default_rng(seed + 9_300)  # the body's own stream of chance
        self._plan, self._k, self._rest = None, 0, 0  # the bout running (its steps), the step it is at, steps of rest left
        self.felt, self.bout_on, self.bumped, self._moved = (0.0, 0.0), False, False, False
        self.touch = (0.0, 0.0)  # (section 102) the two touch cells, left and right, at this step
        self.bouts, self.travel, self.turned, self.bumps = 0, 0.0, 0.0, 0
        super().__init__(seed=seed, reach=reach, **kw)
        lo, hi = np.array([self.spawn_margin] * 2), np.array([ROOM[0] - self.spawn_margin, ROOM[1] - self.spawn_margin])
        for i in range(self.n):  # the first prey were placed by the people's room: bring them onto the open floor
            self.pos[i] = np.clip(self.pos[i], lo, hi)
            self._place(i, self.pos[i][0], self.pos[i][1], self.z[i])

    # ------------------------------------------------------------------ the body
    def set_head(self, yaw, pitch):
        self.neck = float(yaw)
        super().set_head(self.heading + self.neck, pitch)

    def go(self, turn, advance, strike=False):
        """Ask the body for a bout: `turn` degrees (left positive) and `advance` metres. Returns whether it began.
        (2026-12-10; docs/RESEARCH_LADDER_PREY.md section 117) `strike`: the same bout made in half the time (the
        larva's strike is about twice as fast as an approach bout); in a room whose rule is "strike" only its end catches."""
        if self._plan is not None or self._rest > 0:
            return False
        turn = float(np.clip(turn * self.body_gain[0], -BOUT["turn"], BOUT["turn"])) * (1.0 + BOUT["noise"] * self.brng.normal())
        adv = float(np.clip(advance * self.body_gain[1], 0.0, BOUT["advance"])) * (1.0 + BOUT["noise"] * self.brng.normal())
        n = max(1, int(round(BOUT["time"] / DT / (2.0 if strike else 1.0))))
        self._strike, self.strikes = bool(strike), getattr(self, "strikes", 0) + int(bool(strike))
        w = np.sin(np.pi * (np.arange(n) + 0.5) / n)  # fast in the middle, slow at the ends
        w = w / w.sum()
        self._plan, self._k, self.bumped = (turn * w, max(adv, 0.0) * w), 0, False
        self.bouts += 1
        return True

    def ready(self):
        """Whether a bout asked now would begin (nothing running, no rest left). Read only to spare work that a refused
        bout would not use; it changes nothing."""
        return self._plan is None and self._rest <= 0

    def move_body(self):
        """The body's 50 ms, taken before the head's own (a head that holds itself in the room against the body's
        turn has to feel that turn within the step: organic/gaze_head.py). Returns what is felt: (turn, advance)."""
        self._move_body()
        self._moved = True
        return self.felt

    def _move_body(self):
        self.touch = (0.0, 0.0)
        self.struck = False  # (section 117) set on the step a strike ends
        if self._plan is None:
            self._rest = max(0, self._rest - 1)
            self.felt, self.bout_on = (0.0, 0.0), False
            return
        dth, dx = float(self._plan[0][self._k]), float(self._plan[1][self._k])
        self.heading = (self.heading + dth + 180.0) % 360.0 - 180.0
        a = np.radians(self.heading)
        p = self.head[:2] + dx * np.array([np.cos(a), np.sin(a)])
        lo, hi = np.array([BOUT["edge"], BOUT["edge"]]), np.array([ROOM[0] - BOUT["edge"], ROOM[1] - BOUT["edge"]])
        q = np.clip(p, lo, hi)
        if not np.array_equal(p, q):
            self.bumps += 1
            self.bumped = True  # felt: this bout was stopped at the floor's edge
            # (2026-12-10; docs/RESEARCH_LADDER_PREY.md sections 101-102) felt as a touch with a side: the push into the
            # edge has a bearing from the body's midline (left positive); two touch cells, one a side, each covering its
            # side and the front (a side's whiskers or antennae reach forward). A head-on push excites both alike.
            d_ = p - q
            b_ = (np.degrees(np.arctan2(d_[1], d_[0])) - self.heading + 180.0) % 360.0 - 180.0
            self.touch = (max(0.0, float(np.cos(np.radians(b_ - 45.0)))), max(0.0, float(np.cos(np.radians(b_ + 45.0)))))
        went = float(np.linalg.norm(q - self.head[:2]))
        self.head[:2] = q
        self.felt, self.bout_on = (dth, went), True
        self.travel, self.turned = self.travel + went, self.turned + abs(dth)
        self._k += 1
        if self._k >= len(self._plan[0]):
            self._plan, self._rest = None, int(round(BOUT["rest"] / DT))
            self.struck = bool(getattr(self, "_strike", False))

    def _rir(self, src):
        """The room's echoes from a source to the two ears, as organic/sim_room.py computes them, on a finer grid:
        the head's place to a tenth of a metre, and a source within a metre and a half of it to a tenth of a metre
        too (further off, to half a metre as before). On the standing head's grid a prey half a metre away could be
        heard a quarter of a metre from where it is. The last 4,000 are kept."""
        import pyroomacoustics as pra
        from pyroomacoustics.directivities import Cardioid, DirectionVector
        near = float(np.linalg.norm(np.asarray(src[:2], float) - self.head[:2])) < 1.5
        q = 10.0 if near else 2.0
        cell = (round(float(src[0]) * q) / q, round(float(src[1]) * q) / q, round(self.yaw / 10) * 10 % 360,
                round(float(self.head[0]) * 10) / 10, round(float(self.head[1]) * 10) / 10)
        if cell not in self.rirs:
            y = np.radians(cell[2])
            left = np.array([-np.sin(y), np.cos(y), 0.0])
            at = np.array([cell[3], cell[4], self.head[2]])
            mics = np.stack([at + BODY["ear_half"] * left, at - BODY["ear_half"] * left], 1)
            room = pra.ShoeBox(list(ROOM), fs=SR, materials=pra.Material(self.absorb), max_order=self.order)
            room.add_source([float(np.clip(cell[0], 0.3, ROOM[0] - 0.3)), float(np.clip(cell[1], 0.3, ROOM[1] - 0.3)), head_z()])
            dirs = [Cardioid(orientation=DirectionVector(azimuth=cell[2] + 90, colatitude=90, degrees=True)),
                    Cardioid(orientation=DirectionVector(azimuth=cell[2] - 90, colatitude=90, degrees=True))]
            room.add_microphone_array(pra.MicrophoneArray(mics, SR, directivity=dirs))
            room.compute_rir()
            L = min(len(room.rir[0][0]), len(room.rir[1][0]), int(0.4 * SR))
            self.rirs[cell] = np.stack([room.rir[0][0][:L], room.rir[1][0][:L]]).astype(np.float32)
            if len(self.rirs) > 4000:
                self.rirs.pop(next(iter(self.rirs)))
        return self.rirs[cell]

    def step(self):
        if not self._moved:
            self._move_body()
        self._moved = False
        self.yaw = float(self.heading + self.neck)  # the neck rides on the body: the head's direction follows it within the step
        self.mujoco_set_head()
        return super().step()
