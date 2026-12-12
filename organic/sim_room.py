"""A simulated room for the orienting head: stage 1 of docs/EXPERIMENT_ORIENTING.md (2026-12-03 17:00).

A room of 6 x 5 x 3 metres with textured walls and furniture (MuJoCo, rendered on the GPU); people who walk, stand, and
talk to one another in turns, their heads nodding a little while they speak; a head at 1.2 m on a pan-tilt neck, its
eye a camera of about 113 x 80 degrees; two ears 18 cm apart, cardioids facing left and right, in the same room's
acoustics (pyroomacoustics image sources, about 0.35 s of reverberation); the voices are real recorded speech (single
words of SpokenCOCO's speakers, strung into utterances). Everything the head gets is what a body in that room would
get; the people's places and who is talking are known to the room only to measure.

    room = SimRoom(seed=0)
    room.set_head(yaw, pitch)            # degrees; yaw counter-clockwise from the room's +x, pitch up
    before, after = room.step()          # grey frames of the eye at the head's pose, before and after 50 ms of the world
    ild, level = room.ears()             # the ears' level difference in 16 bands for those 50 ms, and the level
    room.people_from_head()              # [(azimuth, elevation, talking)] relative to the head (labels)
"""
import glob, os, wave
import numpy as np

DT, SR, NB = 0.05, 16000, 16
EDGES = np.geomspace(150, 7900, NB + 1)
ROOM = (6.0, 5.0, 3.0)
HEAD = np.array([3.0, 2.5, 1.2])
WORDS = os.path.expanduser("~/datasets/spokencoco/words")


# (2026-12-05 15:42; Kris: change the body's dimensions too and see whether the head adapts) The body's measures a
# life can be made to wake up with (experiments/orient_gaze.py BODIES): half the distance between the ears (m); a
# gain on each ear (left, right), as a plug in one ear; the camera's true vertical field (degrees), while the head
# goes on reading its picture as an 80-degree one: a lens that magnifies or shrinks what it sees.
BODY = {"ear_half": 0.09, "ear_gain": (1.0, 1.0), "fovy": 80.0}
BODY_BORN = dict(BODY)

# (2026-12-05 20:20; docs/RESEARCH_DEPTH.md D12) What ears give besides level: the timing between them. `EARS["taus"]`
# is None (levels only, as every result before this), or an array of delays in seconds, bands x cells: each cell is a
# coincidence detector on one band, answering by how well the left ear's sound matches the right ear's shifted by
# its delay (the cross-correlation of the band at that lag, between -1 and 1). `ear_code` builds the two codes found
# in animals: "owl", an array of cells at delays that span what the head's width allows, the same in every band (the
# barn owl's nucleus laminaris: Carr & Konishi 1990); "mammal", two broadly tuned cells a band, one for each side,
# their best delay an eighth of the band's period (the hemispheric code of the mammal's medial superior olive:
# McAlpine, Jiang & Palmer 2001; Grothe & Pecka 2014). Given, as the brainstem is; nothing here is learned.
EARS = {"taus": None}

# (2026-12-05 23:28; docs/RESEARCH_DEPTH.md D16) How a talker moves while talking. "steady": the head bobs 2 cm at 4 Hz
# whatever is being said (every result before this). "voice": the head rises and falls with the loudness of the
# voice over the last tenth of a second, up to 3 cm, as a talker's mouth and head do (the mouth's opening follows the
# speech envelope at 2-7 Hz: Chandrasekaran et al. 2009; the head's movement follows loudness and pitch: Munhall et
# al. 2004). A property of the world, not of the head; it gives sight and sound something that goes together in time.
WORLD = {"nod": "steady", "faces": False}
# (2026-12-06 10:35; docs/RESEARCH_VALUE_AND_COST.md 6.6; Kris: "concuerdo, intentemos eso") "faces": people have eyes
# (two dark spheres and a mouth on the front of a head that stands on a neck) and look at somebody, by chance and in
# glances as people in conversation do (LOOKS below; _move_people): who walks faces where they walk; who listens
# looks at whoever talks most of the time; who talks looks, about half the time, at one listener chosen at random
# for each utterance among the others and the head. And the head has a fovea: a second small camera of
# 15 degrees and 64 x 64 points along its gaze (on a robot, the middle of the camera's picture at its own
# resolution). Off by default: every life before this date was lived among people with no faces.
FOVEA_N, FOVEA_DEG = 64, 15.0
CENTRE_N, CENTRE_DEG = 128, 40.0  # (2026-12-06 11:03) the middle of the field at the fovea's grain: where a face can be told
# Mean lengths (s) of glances at and away, by role, and how often a talker begins an utterance looking away
LOOKS = {"talks at": 1.5, "talks away": 1.5, "talker begins away": 0.7, "listens at": 4.0, "listens away": 1.2}
# (2026-12-06 10:59; Kris: "dale, sigue con las salas de control") Two control rooms, to read what a head's learning
# from faces rests on. WORLD["looks"]: "as people" (above); "never at the head": a talker's listener is drawn among
# the other people only, so the head is never addressed; "unrelated to talking": everybody who stands looks, in the
# same glances, at somebody drawn at random among the others and the head whoever is talking, so a face turned to
# the head says nothing about who talks.
WORLD["looks"] = "as people"


def head_z():
    """The height of a person's head (and mouth: where the voice comes from): 1.5 m as it always was; 1.64 m in the
    world with faces, where the head stands on a neck."""
    return 1.64 if WORLD["faces"] else 1.5


def ear_code(kind, n_owl=13, span=0.6e-3):
    if kind in (None, "", "0", "levels"):
        EARS["taus"] = None
    elif kind == "owl":
        EARS["taus"] = np.tile(np.linspace(-span, span, n_owl), (NB, 1))
    elif kind == "mammal":
        fc = np.sqrt(EDGES[:-1] * EDGES[1:])
        EARS["taus"] = np.stack([-1.0 / (8.0 * fc), 1.0 / (8.0 * fc)], 1)
    else:
        raise ValueError(kind)
    return EARS["taus"]


def _layout(rng):
    """The room's furniture: five boxes along the walls (x, y, half-height, half-width, half-depth, which of two
    materials), drawn from the room's own random numbers in a fixed order (so that any renderer builds the same room
    from the same seed: organic/isaac_room.py)."""
    W, D, H = ROOM
    out = []
    for k in range(5):  # boxes along the walls: tables, shelves, a sofa
        side = rng.integers(4)
        x, y = (rng.uniform(0.5, W - 0.5), 0.4) if side == 0 else (rng.uniform(0.5, W - 0.5), D - 0.4) if side == 1 else (0.4, rng.uniform(0.5, D - 0.5)) if side == 2 else (W - 0.4, rng.uniform(0.5, D - 0.5))
        h = rng.uniform(0.3, 1.0)
        sx = rng.uniform(0.2, 0.5)
        sy = rng.uniform(0.2, 0.4)
        out.append((float(x), float(y), float(h), float(sx), float(sy), k % 2))
    return out


def _xml(n_people, rng, bodies=None):
    walls = []
    colours = [(".62 .58 .52", ".25 .22 .2"), (".5 .56 .6", ".2 .24 .28"), (".6 .55 .5", ".3 .2 .15"), (".55 .6 .52", ".22 .28 .2")]
    W, D, H = ROOM
    for i, (pos, size) in enumerate([((W / 2, -0.05, H / 2), (W / 2, 0.05, H / 2)), ((W / 2, D + 0.05, H / 2), (W / 2, 0.05, H / 2)),
                                     ((-0.05, D / 2, H / 2), (0.05, D / 2, H / 2)), ((W + 0.05, D / 2, H / 2), (0.05, D / 2, H / 2))]):
        walls.append(f'<geom type="box" pos="{pos[0]} {pos[1]} {pos[2]}" size="{size[0]} {size[1]} {size[2]}" material="wall{i}"/>')
    furniture = []
    for x, y, h, sx, sy, mat in _layout(rng):
        furniture.append(f'<geom type="box" pos="{x:.2f} {y:.2f} {h:.2f}" size="{sx:.2f} {sy:.2f} {h:.2f}" material="stuff{mat}"/>')
    people = []
    tint = [(".8 .3 .2", ".9 .7 .6"), (".2 .4 .8", ".8 .65 .5"), (".3 .7 .3", ".6 .45 .35"), (".7 .6 .2", ".85 .7 .55")]
    for p in range(n_people):
        body, face = tint[p % len(tint)]
        # (2026-12-06 10:42; Kris: "arreglar esto, no ser flojos") in the world with faces the head stands on a neck,
        # clear of the body: as first drawn (the sphere's middle at the capsule's top) the lower half of every head,
        # and with it the mouth, was inside the body. Without faces the figures are as they always were.
        hz = head_z()
        features = (f'<geom type="cylinder" pos="0 0 {hz - 0.12:.3f}" size="0.05 0.04" rgba="{face} 1"/>'
                    f'<geom type="sphere" pos="0.095 0.042 {hz + 0.03:.3f}" size="0.022" rgba=".08 .06 .05 1"/><geom type="sphere" pos="0.095 -0.042 {hz + 0.03:.3f}" size="0.022" rgba=".08 .06 .05 1"/>'
                    f'<geom type="ellipsoid" pos="0.1 0 {hz - 0.048:.3f}" size="0.014 0.036 0.013" rgba=".2 .08 .08 1"/>') if WORLD["faces"] else ""
        people.append(f'<body name="p{p}" mocap="true" pos="1 1 0"><geom type="capsule" pos="0 0 0.9" size="0.18 0.42" rgba="{body} 1"/>'
                      f'<geom type="sphere" pos="0 0 {hz:g}" size="0.11" rgba="{face} 1"/>{features}</body>')
    tex = "".join(f'<texture name="w{i}" type="2d" builtin="flat" rgb1="{c}" mark="random" markrgb="{m}" random="0.2" width="256" height="256"/>'
                  f'<material name="wall{i}" texture="w{i}" texrepeat="3 2"/>' for i, (c, m) in enumerate(colours))
    tex += ('<texture name="floor" type="2d" builtin="checker" rgb1=".45 .42 .38" rgb2=".35 .32 .3" width="256" height="256"/>'
            '<material name="floor" texture="floor" texrepeat="6 5"/>'
            '<texture name="s0" type="2d" builtin="checker" rgb1=".5 .35 .2" rgb2=".3 .2 .1" width="64" height="64"/><material name="stuff0" texture="s0" texrepeat="2 2"/>'
            '<texture name="s1" type="2d" builtin="flat" rgb1=".3 .3 .45" mark="random" markrgb=".8 .8 .8" random="0.1" width="64" height="64"/><material name="stuff1" texture="s1"/>')
    # (2026-12-04 06:30) MuJoCo's headlight is a lamp on the camera that turns with it, so every surface's shading changed
    # with each turn of the head: light no real room gives, and change no model of its own movement could explain.
    # SIM_HEADLIGHT=0 lights the room from fixed lamps only (the old lamp stays the default until the runs are redone)
    import os as _os
    if _os.environ.get("SIM_HEADLIGHT", "1") == "0":
        head_lamp = '<headlight ambient=".62 .62 .62" diffuse="0 0 0" specular="0 0 0"/>'
        lamps = "".join(f'<light pos="{W * a} {D * b} 2.9" dir="0 0 -1" directional="false" diffuse=".45 .45 .45" specular="0 0 0"/>'
                        for a, b in ((0.25, 0.25), (0.75, 0.25), (0.25, 0.75), (0.75, 0.75)))
    else:
        head_lamp = '<headlight ambient=".45 .45 .45" diffuse=".4 .4 .4"/>'
        lamps = f'<light pos="{W / 2} {D / 2} 2.9" dir="0 0 -1" diffuse=".5 .5 .5"/>'
    return f"""<mujoco><visual><global offwidth="1280" offheight="720"/>{head_lamp}</visual>
<asset>{tex}</asset><worldbody>{lamps}
<geom type="plane" pos="{W / 2} {D / 2} 0" size="{W / 2} {D / 2} 0.1" material="floor"/>
<geom type="box" pos="{W / 2} {D / 2} {H + 0.05}" size="{W / 2} {D / 2} 0.05" rgba=".7 .7 .68 1"/>
{''.join(walls)}{''.join(furniture)}{''.join(people) if bodies is None else bodies}
<body name="head" mocap="true" pos="{HEAD[0]} {HEAD[1]} {HEAD[2]}"><camera name="eye" fovy="{BODY['fovy']:g}"/></body>
{f'<body name="foveab" mocap="true" pos="{HEAD[0]} {HEAD[1]} {HEAD[2]}"><camera name="fovea" fovy="{FOVEA_DEG:g}"/><camera name="centre" fovy="{CENTRE_DEG:g}"/></body>' if WORLD["faces"] else ""}
</worldbody></mujoco>"""


def _speakers(rng, n):
    by = {}
    for p in glob.glob(os.path.join(WORDS, "*", "*.wav")):
        by.setdefault(os.path.basename(p).split("-")[0], []).append(p)
    good = sorted(k for k, v in by.items() if len(v) >= 20)
    pick = rng.choice(len(good), n, replace=False)
    return [by[good[i]] for i in pick]


def _read(path):
    with wave.open(path) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32) / 32768.0
    return x / (np.abs(x).max() + 1e-6) * 0.5


class SimRoom:
    two_looks = True  # a picture before the world's 50 ms and one after (a renderer where a picture costs much gives only the one after)
    head = HEAD  # (2026-12-08; docs/RESEARCH_LADDER_PREY.md section 47) where the head is: fixed here; a room with a body that advances moves it

    def __init__(self, seed=0, n_people=3, H=72, W=132, rt60=0.35, noise=0.002, scene=None, nod=True, swap_s=45.0):
        # (2026-12-04 00:45; the external review) `scene="conflict"`: two people, one stands still and talks (and does
        # not nod when `nod` is off), the other walks and is silent; they change roles every `swap_s` seconds. Which cue
        # governs the head's turns: what sounds, or what moves?
        self.scene, self.nod, self.swap_s = scene, nod, swap_s
        if scene == "conflict":
            n_people = 2
        self.walker, self.swap_left = 0, swap_s
        self.rng = np.random.default_rng(seed)
        self.H, self.W = H, W
        self._build(n_people)  # the renderer's room (MuJoCo here; organic/isaac_room.py builds the same room in Isaac Sim)
        self.f = (H / 2) / np.tan(np.radians(40.0))  # pixels per unit tangent (vertical field 80 degrees)
        self.n = n_people
        self.pos = np.array([[self.rng.uniform(0.7, ROOM[0] - 0.7), self.rng.uniform(0.7, ROOM[1] - 0.7)] for _ in range(n_people)])
        for i in range(n_people):
            while np.linalg.norm(self.pos[i] - self.head[:2]) < 1.0:
                self.pos[i] = [self.rng.uniform(0.7, ROOM[0] - 0.7), self.rng.uniform(0.7, ROOM[1] - 0.7)]
        self.goal = self.pos.copy()
        self.wait = self.rng.uniform(1, 6, n_people)
        self.t = 0.0
        self.yaw = self.pitch = 0.0
        self.faces = bool(WORLD["faces"])
        if self.faces:
            self.rng_face = np.random.default_rng(seed + 7_700)  # its own stream: the room's other draws are as before
            self.facing = self.rng_face.uniform(-np.pi, np.pi, n_people)  # where each person faces (radians)
            self.addressed, self.addr_for = -2, -1  # whom the talker faces (-1: the head), and for which talker it was drawn
            self.look_at, self.look_left = np.ones(n_people, bool), np.zeros(n_people)
            self.look_side, self.look_role = np.zeros(n_people), [""] * n_people
            self.look_any = np.full(n_people, -2)  # (the control "unrelated to talking") whom each person is looking at
            self.rf = self.mj.Renderer(self.m, FOVEA_N, FOVEA_N)
            self.rc = self.mj.Renderer(self.m, CENTRE_N, CENTRE_N)
        # voices: each person a speaker; one talks at a time, turns pass on after pauses
        self.voices = self._voices(n_people)
        self.talker, self.utt, self.upos, self.pause = -1, None, 0, self.rng.uniform(0.5, 2.0)
        self.noise = noise
        e, mo = __import__("pyroomacoustics").inverse_sabine(rt60, list(ROOM))
        self.absorb, self.order = e, min(mo, 10)
        self.rirs = {}
        self.buf = np.zeros((2, SR), np.float32)  # what the ears are still to hear (reverberant tails)
        self.last_ears = None
        self.swap_ears = False
        self.mount_yaw = 0.0  # (stage 1 tests) the camera turned on its mount, degrees
        self.mujoco_set_head()

    def _bodies_xml(self, n_people):
        """(2026-12-06 11:35) What stands in the room besides walls and furniture, as mocap bodies in the order of
        `self.pos`; None: the people (organic/prey_room.py puts prey there)."""
        return None

    def _voices(self, n_people):
        return _speakers(self.rng, n_people)

    def _build(self, n_people):
        import mujoco
        os.environ.setdefault("MUJOCO_GL", "egl")
        self.mj = mujoco
        self.m = mujoco.MjModel.from_xml_string(_xml(n_people, self.rng, self._bodies_xml(n_people)))
        self.d = mujoco.MjData(self.m)
        self.ss = int(os.environ.get("SIM_SUPERSAMPLE", 1))  # (07:15) each point pools the light of its patch (see look)
        self.r = mujoco.Renderer(self.m, self.H * self.ss, self.W * self.ss)

    def _place(self, i, x, y, z):
        """Person i stands at (x, y), raised by z (a talker's nod)."""
        self.d.mocap_pos[i] = [x, y, z]

    # ------------------------------------------------------------------ the body
    def set_head(self, yaw, pitch):
        self.yaw, self.pitch = float(yaw), float(pitch)
        self.mujoco_set_head()

    def mujoco_set_head(self):
        y, p = np.radians(self.yaw + self.mount_yaw), np.radians(self.pitch)
        fwd = np.array([np.cos(p) * np.cos(y), np.cos(p) * np.sin(y), np.sin(p)])
        left = np.array([-np.sin(y), np.cos(y), 0.0])
        right = -left
        up = np.cross(right, fwd)
        mat = np.column_stack([right, up, -fwd]).ravel()
        q = np.zeros(4)
        self.mj.mju_mat2Quat(q, mat)
        self.d.mocap_quat[self.n] = q
        self.d.mocap_pos[self.n] = self.head

    def fovea(self, eye_yaw=0.0, eye_pitch=0.0, wide=False):
        """The fovea's picture (FOVEA_N x FOVEA_N grey, 0 to 1) along the gaze: the head's pose turned by the eye's place
        in its orbit (degrees). Only in a world with faces."""
        y, p = np.radians(self.yaw + self.mount_yaw + eye_yaw), np.radians(self.pitch + eye_pitch)
        fwd = np.array([np.cos(p) * np.cos(y), np.cos(p) * np.sin(y), np.sin(p)])
        right = -np.array([-np.sin(y), np.cos(y), 0.0])
        q = np.zeros(4)
        self.mj.mju_mat2Quat(q, np.column_stack([right, np.cross(right, fwd), -fwd]).ravel())
        self.d.mocap_quat[self.n + 1], self.d.mocap_pos[self.n + 1] = q, self.head
        self.mj.mj_forward(self.m, self.d)
        r = self.rc if wide else self.rf  # `wide`: the middle CENTRE_DEG degrees of the field at the same grain
        r.update_scene(self.d, camera="centre" if wide else "fovea")
        return r.render().astype(np.float32).mean(axis=2) / 255.0

    def look(self):
        self.mj.mj_forward(self.m, self.d)
        self.r.update_scene(self.d, camera="eye")
        img = self.r.render().astype(np.float32) / 255.0
        img = img.mean(axis=2)
        k = getattr(self, "ss", 1)
        if k > 1:
            # (2026-12-04 07:15) each of the eye's points pools the light over its own patch (a photoreceptor's
            # aperture, the optics' blur): the picture is drawn k times finer and averaged. Drawn at the eye's own grain,
            # one ray a point, fine texture aliased, and a turn of a fraction of a degree changed every point's light
            # in a way no shift of the previous picture could give back.
            img = img.reshape(self.H, k, self.W, k).mean(axis=(1, 3))
        return img

    def look_from(self, side, half):
        """(2026-12-12; docs/RESEARCH_LADDER_PREY.md section 130) The camera's picture from the head's side: `half`
        metres to the left (`side` +1) or to the right (-1) of the head's middle, looking the same way. Two eyes at
        the sides of one head. It moves nothing in the room."""
        y = np.radians(self.yaw + self.mount_yaw)
        self.d.mocap_pos[self.n] = self.head + float(side) * float(half) * np.array([-np.sin(y), np.cos(y), 0.0])
        img = self.look()
        self.d.mocap_pos[self.n] = self.head
        return img

    def sample(self, frame, dx, dy, smooth=False, mask=False):
        """The frame's light at angles (dx left, dy up, degrees) from the gaze; 0 outside the eye's field. `smooth`:
        read between the pixels (each point a blend of its four neighbours, as overlapping receptive fields are);
        `mask`: also return which points are inside the field."""
        tx = np.tan(np.radians(dx))
        ty = np.tan(np.radians(dy)) / np.maximum(np.cos(np.radians(dx)), 1e-3)
        col = self.W / 2 - self.f * tx
        row = self.H / 2 - self.f * ty
        inside = (col >= 0) & (col < self.W - 1) & (row >= 0) & (row < self.H - 1) & (np.abs(dx) < 80)
        if smooth:
            c0 = np.clip(np.floor(col), 0, self.W - 2).astype(int)
            r0 = np.clip(np.floor(row), 0, self.H - 2).astype(int)
            fc, fr = np.clip(col - c0, 0, 1), np.clip(row - r0, 0, 1)
            v = (frame[r0, c0] * (1 - fr) * (1 - fc) + frame[r0, c0 + 1] * (1 - fr) * fc
                 + frame[r0 + 1, c0] * fr * (1 - fc) + frame[r0 + 1, c0 + 1] * fr * fc)
        else:
            v = frame[np.clip(row, 0, self.H - 1).astype(int), np.clip(col, 0, self.W - 1).astype(int)]
        v = np.where(inside, v, 0.0).astype(np.float32)
        return (v, inside) if mask else v

    # ------------------------------------------------------------------ the world
    def _move_people(self):
        if self.scene == "conflict":
            self.swap_left -= DT
            if self.swap_left <= 0 and self.utt is None:  # roles change between utterances
                self.walker, self.swap_left = 1 - self.walker, self.swap_s
                self.goal[1 - self.walker] = self.pos[1 - self.walker].copy()  # the new talker stops where they are
                self.wait[self.walker] = 0.0
        for i in range(self.n):
            d = self.goal[i] - self.pos[i]
            dist = np.linalg.norm(d)
            if dist > 0.05:
                self.pos[i] += d / dist * min(dist, 0.6 * DT)
            else:
                self.wait[i] -= DT
                stands = self.scene == "conflict" and i != self.walker  # the one who talks stands where they are
                if self.wait[i] <= 0 and not stands:
                    for _ in range(20):
                        g = np.array([self.rng.uniform(0.7, ROOM[0] - 0.7), self.rng.uniform(0.7, ROOM[1] - 0.7)])
                        if np.linalg.norm(g - self.head[:2]) > 1.0:
                            break
                    self.goal[i], self.wait[i] = g, (self.rng.uniform(0.5, 2) if self.scene == "conflict" else self.rng.uniform(2, 10))
            nod = 0.02 * np.sin(self.t * 2 * np.pi * 4.0) if (i == self.talker and self.nod) else 0.0  # a speaker's head moves as they talk
            if nod and WORLD["nod"] == "voice":
                nod = 0.03 * min(1.0, getattr(self, "env", 0.0) / (getattr(self, "env_top", 0.0) + 1e-9))
            self._place(i, self.pos[i][0], self.pos[i][1], nod)
            if self.faces:
                # Where person i looks. Nothing here is a rule of the head's: it is how the room's people behave, and
                # it is by chance, in glances, with the proportions reported for people in conversation (speakers
                # look at a listener 20-65% of the time, alternating glances at and away of about equal length, and
                # mostly begin an utterance looking away; listeners look at the speaker 30-80% of the time, in long
                # gazes broken by short glances away: Kendon 1967 and the reviews that follow it). The middle of
                # those ranges is taken; LOOKS can be changed to test what depends on them.
                r = self.rng_face
                if dist > 0.05:
                    want = float(np.arctan2(d[1], d[0]))  # walking: where they walk
                else:
                    role = "talks" if i == self.talker else ("listens" if self.talker >= 0 else "idle")
                    if role == "talks" and self.addr_for != (self.talker, id(self.utt)):  # a new utterance: one listener, the head among them
                        self.addressed = int(r.choice([k for k in range(self.n) if k != i] + ([] if WORLD["looks"] == "never at the head" else [-1])))
                        self.addr_for = (self.talker, id(self.utt))
                        self.look_at[i], self.look_left[i] = bool(r.random() > LOOKS["talker begins away"]), 0.0
                    if WORLD["looks"] == "unrelated to talking":  # the control: glances as a listener's, at anybody, whoever talks
                        role = "listens"
                        if self.look_left[i] - DT <= 0 and not self.look_at[i] or self.look_any[i] < -1:
                            self.look_any[i] = int(r.choice([k for k in range(self.n) if k != i] + [-1]))
                    self.look_left[i] -= DT
                    if self.look_left[i] <= 0 and role != "idle":
                        if self.look_left[i] > -DT * 1.5 and self.look_role[i] == role:
                            self.look_at[i] = not self.look_at[i]  # the glance ended: the other state
                        mean = LOOKS[role + (" at" if self.look_at[i] else " away")]
                        self.look_left[i] = float(r.exponential(mean))
                        self.look_side[i] = float(r.choice([-1, 1]) * np.radians(r.uniform(30, 90)))  # where an averted gaze goes
                    self.look_role[i] = role
                    if role == "idle":
                        want = float(self.facing[i])
                    else:
                        if WORLD["looks"] == "unrelated to talking":
                            to = self.head[:2] if self.look_any[i] < 0 else self.pos[self.look_any[i]]
                        else:
                            to = (self.head[:2] if self.addressed < 0 else self.pos[self.addressed]) if role == "talks" else self.pos[self.talker]
                        want = float(np.arctan2(to[1] - self.pos[i][1], to[0] - self.pos[i][0])) + (0.0 if self.look_at[i] else self.look_side[i])
                turn = (want - self.facing[i] + np.pi) % (2 * np.pi) - np.pi
                self.facing[i] += float(np.clip(turn, -np.radians(180.0) * DT, np.radians(180.0) * DT))  # a head turns at up to 180 degrees a second
                self.d.mocap_quat[i] = [np.cos(self.facing[i] / 2), 0.0, 0.0, np.sin(self.facing[i] / 2)]

    def _talk(self):
        """50 ms of the room's voices: (who talks or -1, the samples)."""
        n = int(SR * DT)
        if self.utt is None:
            self.pause -= DT
            if self.pause <= 0:
                self.talker = int(self.rng.integers(self.n)) if self.scene != "conflict" else 1 - self.walker
                words = [_read(self.voices[self.talker][int(k)]) for k in self.rng.choice(len(self.voices[self.talker]), int(self.rng.integers(3, 9)))]
                gap = lambda: np.zeros(int(SR * self.rng.uniform(0.06, 0.2)), np.float32)  # noqa: E731
                self.utt = np.concatenate([np.concatenate([w, gap()]) for w in words])
                self.upos = 0
            return -1, np.zeros(n, np.float32)
        chunk = self.utt[self.upos: self.upos + n]
        self.upos += n
        loud = float(np.sqrt(np.mean(chunk ** 2))) if len(chunk) else 0.0  # for a talker who moves with the voice (WORLD)
        self.env = 0.5 * getattr(self, "env", 0.0) + 0.5 * loud
        self.env_top = max(0.9995 * getattr(self, "env_top", 0.0), self.env)
        who = self.talker
        if self.upos >= len(self.utt):
            self.utt, self.pause = None, self.rng.uniform(0.4, 3.0)
            self.talker = -1
        return who, np.pad(chunk, (0, n - len(chunk)))

    def _rir(self, src):
        import pyroomacoustics as pra
        from pyroomacoustics.directivities import Cardioid, DirectionVector
        cell = (round(src[0] * 2) / 2, round(src[1] * 2) / 2, round(self.yaw / 10) * 10 % 360)
        if self.head is not HEAD:  # a head that has moved: the room's echoes from where it stands now (to a quarter of a metre)
            cell = cell + (round(float(self.head[0]) * 4) / 4, round(float(self.head[1]) * 4) / 4)
        if cell not in self.rirs:
            y = np.radians(cell[2])
            left = np.array([-np.sin(y), np.cos(y), 0.0])
            mics = np.stack([self.head + BODY["ear_half"] * left, self.head - BODY["ear_half"] * left], 1)
            room = pra.ShoeBox(list(ROOM), fs=SR, materials=pra.Material(self.absorb), max_order=self.order)
            room.add_source([float(np.clip(cell[0], 0.3, ROOM[0] - 0.3)), float(np.clip(cell[1], 0.3, ROOM[1] - 0.3)), head_z()])
            dirs = [Cardioid(orientation=DirectionVector(azimuth=cell[2] + 90, colatitude=90, degrees=True)),
                    Cardioid(orientation=DirectionVector(azimuth=cell[2] - 90, colatitude=90, degrees=True))]
            room.add_microphone_array(pra.MicrophoneArray(mics, SR, directivity=dirs))
            room.compute_rir()
            L = min(len(room.rir[0][0]), len(room.rir[1][0]), int(0.4 * SR))
            self.rirs[cell] = np.stack([room.rir[0][0][:L], room.rir[1][0][:L]]).astype(np.float32)
        return self.rirs[cell]

    def step(self):
        """50 ms: the eye's frame at the head's pose before the world moves, and after."""
        before = self.look() if self.two_looks else None
        self.t += DT
        self._move_people()
        who, s = self._talk()
        n = len(s)
        if who >= 0 and np.abs(s).max() > 0:
            from scipy.signal import fftconvolve
            rir = self._rir(self.pos[who])
            for e in range(2):
                y = fftconvolve(s, rir[e])[: SR]
                self.buf[e, : len(y)] += y
        out = self.buf[:, :n].copy() + self.rng.normal(0, self.noise, (2, n)).astype(np.float32)
        self.buf = np.concatenate([self.buf[:, n:], np.zeros((2, n), np.float32)], 1)
        self.last_ears = out[::-1] if self.swap_ears else out
        self.talking_now = who
        after = self.look()
        return (before if before is not None else after), after

    def ears(self):
        """The ears' level difference in 16 bands (left over right, log, x0.3 as in experiments/orient_starss.py) and the
        level, for the last 50 ms."""
        x = self.last_ears
        if BODY["ear_gain"] != (1.0, 1.0):
            x = x * np.array(BODY["ear_gain"])[:, None]
        f = np.fft.rfftfreq(x.shape[1], 1 / SR)
        S = [np.abs(np.fft.rfft(o * np.hanning(len(o)))) ** 2 for o in x]
        bl = np.array([[s[(f >= EDGES[b]) & (f < EDGES[b + 1])].sum() for b in range(NB)] for s in S]) + 1e-9
        ild = (np.log(bl[0]) - np.log(bl[1])).astype(np.float32) * 0.3
        if EARS["taus"] is not None:  # the coincidence cells' answers follow the levels in the same vector
            L, R = (np.fft.rfft(o * np.hanning(len(o))) for o in x)
            cross, c = L * np.conj(R), np.zeros(EARS["taus"].shape, np.float32)
            for b in range(NB):
                m = (f >= EDGES[b]) & (f < EDGES[b + 1])
                den = np.sqrt((np.abs(L[m]) ** 2).sum() * (np.abs(R[m]) ** 2).sum()) + 1e-12
                c[b] = np.real((cross[m][None, :] * np.exp(-2j * np.pi * f[m][None, :] * EARS["taus"][b][:, None])).sum(1)) / den
            ild = np.concatenate([ild, c.ravel()])
        return ild, float(np.log(bl.sum()))

    def people_from_head(self):
        """[(azimuth, elevation, talking)] of each person's face relative to where the eye looks (degrees): the neck's
        direction plus the camera's turn on its mount (17:32: scored from the neck, a turned camera was not tested)."""
        out = []
        for i in range(self.n):
            v = np.array([self.pos[i][0], self.pos[i][1], head_z()]) - self.head
            az = np.degrees(np.arctan2(v[1], v[0])) - self.yaw - self.mount_yaw
            el = np.degrees(np.arctan2(v[2], np.hypot(v[0], v[1])))
            out.append((float((az + 180) % 360 - 180), float(el - self.pitch), i == self.talking_now))
        return out
