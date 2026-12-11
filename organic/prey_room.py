"""A room with prey: stage 1 of the ladder as reordered on 2026-12-06 (docs/RESEARCH_LADDER_PREY.md section 9).

The same room, furniture, acoustics, camera and ears as organic/sim_room.py, behind the same interface; where the
people stood there are prey: small dark things that move in bouts, stopping and starting, anywhere a person could
stand and at heights around the head's own (the zebrafish larva's prey moves in bouts and is told by its size and
speed: Trivedi & Bollmann 2013; Semmelhack et al. 2014). Some of them sound while they move (a buzz with a colour of
its own, not speech); some are silent. Prey that is heard as well as seen is this robot's second sense and unusual at
this scale (docs/RESEARCH_LADDER_PREY.md section 2).

Looking counts as hunting (Kris, 2026-12-06): a prey is caught when the gaze has held it in the fovea, in both axes,
for `hold` seconds while it is within `reach` metres of the head, as a toad snaps at what is centred and near (Ewert
1987). It then vanishes and another appears somewhere else a little later. Being caught is the room's rule; the head
has no word of it.
Three rules of catching (`rule`, 2026-12-06 21:37): "hold" as above; "strike": the prey is in the fovea in the tenth
of a second after a saccade lands; "touch": the gaze is on the prey at any step.

    room = PreyRoom(seed=0)
    room.set_head(yaw, pitch); before, after = room.step()      # as SimRoom
    room.people_from_head()         # [(azimuth, elevation, sounding now)] for each prey (labels, for scoring)
    n = room.hunt(eye_yaw, eye_pitch)   # the gaze this step; returns how many prey were caught by it
    room.caught, room.prey_seconds      # the count so far; seconds with at least one prey within reach
    room.caught_silent                  # how many of them made no sound (an ear alone cannot find those)
"""
import os

import numpy as np

from organic.sim_room import BODY, DT, HEAD, ROOM, SR, SimRoom

PREY = {"radius": 0.06, "speed": (0.3, 1.0), "bout": (0.3, 1.5), "rest": (0.3, 2.5), "height": (0.8, 1.7), "back": (1.0, 4.0)}


class PreyRoom(SimRoom):
    keep_off = 0.8  # metres a moving prey keeps from the head (a room with a body that advances sets it under its reach)
    heights = PREY["height"]  # where prey fly, metres above the floor
    margin, spawn_margin = 0.5, 0.7  # how near the walls a prey goes, and how near it appears
    def __init__(self, seed=0, n_prey=3, sounding=0.5, H=72, W=132, reach=2.5, hold=1.0, fovea=5.0, rule="hold", speed=1.0, decoy=False, size=1.0, light=1.0, **kw):
        self.prng = np.random.default_rng(seed + 9_100)  # the prey's own stream of chance
        self.share, self.reach, self.hold, self.fov = float(sounding), float(reach), float(hold), float(fovea)
        # (2026-12-06 21:37; Kris: play with what counts as hunting, and watch what the gaze does under each) the rule of
        # catching. "hold": the prey kept in the fovea for `hold` seconds (the toad that fixes, then snaps); "strike":
        # the prey in the fovea in the tenth of a second after the gaze comes to rest from a saccade (the salamander's
        # tongue goes where it was aimed: a prey that has moved on is missed); "touch": the gaze on the prey at any
        # step, moving or not (passing over it is enough).
        self.rule, self._gz, self._mv = str(rule), None, []
        self.speed = float(speed)  # (2026-12-06 22:00) the prey's speeds times this (1: 0.3 to 1.0 m/s, as every room so far)
        # (2026-12-07 10:20; Kris: see how the head hunts as the prey changes, before stage 2; docs/RESEARCH_LADDER_PREY.md
        # section 38) two more kinds of world. `size`: the prey's radius times this (smaller: harder to see). `decoy`: a
        # prey's buzz is heard from somewhere else in the room, a place drawn anew each time another prey begins to
        # buzz: the sound still says that a prey moves and says nothing true of where.
        self.decoy, self.size = bool(decoy), float(size)
        # (2026-12-07 13:50) `light`: dusk. The eye gets this share of the light, and with less light its picture is
        # noisier in proportion (photon noise: a standard deviation of 0.05 x the square root of the light at a
        # point), so what changes stands out less against what does not. At 1 the picture is as it always was (no
        # noise is added). Half-width prey (`size`) turned out no harder to see; this is the world where sight is.
        self.light, self.lrng = float(light), np.random.default_rng(seed + 9_200)
        super().__init__(seed=seed, n_people=n_prey, H=H, W=W, **kw)
        n = self.n
        self.z = self.prng.uniform(*self.heights, n)
        self.sounds = self.prng.random(n) < self.share  # which prey buzz when they move
        self.vel = np.zeros((n, 3))
        self.flee, self.flights = os.environ.get("PREY_FLEE") == "1", 0  # (section 119) a prey that flees an approach; off unless asked for
        self.bout, self.rest = np.zeros(n), self.prng.uniform(*PREY["rest"], n)
        self.gone = np.zeros(n)  # seconds until a caught prey's successor appears
        self.held = np.zeros(n)  # seconds the gaze has held each prey
        self.colour = [self._colour() for _ in range(n)]
        self.buzz_i = np.zeros(n, np.int64)
        self.caught, self.prey_seconds, self.caught_at = 0, 0.0, []
        self.caught_silent, self.silent_sum, self.silent_n = 0, 0.0, 0  # (2026-12-06 16:16) silent prey caught; the share of prey there that are silent
        self.talking_now = -1
        for i in range(n):
            self._place(i, self.pos[i][0], self.pos[i][1], self.z[i])
        if self.decoy:
            self.pos = np.vstack([self.pos, [[1.0, 1.0]]])  # one more place, where the misleading buzz is heard from (no body there)

    # ------------------------------------------------------------------ what stands in the room, what sounds
    def _bodies_xml(self, n):
        return "".join(f'<body name="p{p}" mocap="true" pos="1 1 1"><geom type="sphere" size="{PREY["radius"] * getattr(self, "size", 1.0)}" rgba=".08 .07 .06 1"/></body>' for p in range(n))

    def _voices(self, n):
        return None

    def look(self):
        img = super().look()
        if self.light >= 1.0:
            return img
        img = self.light * img
        return (img + 0.05 * np.sqrt(np.maximum(img, 0.0)) * self.lrng.normal(0, 1, img.shape)).astype(np.float32)

    def _colour(self):
        """A prey's buzz: two seconds of noise through a resonance of its own, fluttering (it is looped)."""
        n = 2 * SR
        f = np.fft.rfftfreq(n, 1 / SR)
        fc, q = float(np.exp(self.prng.uniform(np.log(400.0), np.log(3500.0)))), float(self.prng.uniform(1.0, 3.0))
        shape = 1.0 / np.sqrt(1.0 + (q * (f / fc - fc / np.maximum(f, 1.0))) ** 2)
        x = np.fft.irfft(np.fft.rfft(self.prng.normal(0, 1, n)) * shape, n)
        t = np.arange(n) / SR
        x *= 0.6 + 0.4 * np.sin(2 * np.pi * float(self.prng.uniform(15.0, 40.0)) * t)  # the wings' flutter
        return (x / (np.abs(x).max() + 1e-9) * 0.5).astype(np.float32)

    def _spawn(self, i):
        for _ in range(50):
            g = np.array([self.prng.uniform(self.spawn_margin, ROOM[0] - self.spawn_margin), self.prng.uniform(self.spawn_margin, ROOM[1] - self.spawn_margin)])
            if np.linalg.norm(g - self.head[:2]) > 1.0:
                break
        self.pos[i], self.z[i] = g, float(self.prng.uniform(*self.heights))
        self.sounds[i] = self.prng.random() < self.share
        self.colour[i] = self._colour()
        self.bout[i], self.rest[i], self.held[i] = 0.0, float(self.prng.uniform(*PREY["rest"])), 0.0

    def _move_people(self):
        for i in range(self.n):
            if self.gone[i] > 0:  # caught: nothing there until its successor appears
                self.gone[i] -= DT
                if self.gone[i] <= 0:
                    self._spawn(i)
                    self.__dict__.get("_fd", {}).pop(i, None)
                else:
                    self.d.mocap_pos[i] = [0.4, 0.4 + 0.3 * i, -5.0]
                    continue
            if getattr(self, "flee", False):
                # (2026-12-11; docs/RESEARCH_LADDER_PREY.md sections 112, 119) `flee`: the prey senses an approach as a
                # copepod senses a larval fish's (the water pushed: closing speed over the cube of the distance; Tuttle et
                # al. 2019; Holzman & Wainwright 2009), the threshold set in each animal's own units (strike lengths and
                # bouts): 1.64 here; the closing speed is the mean of the last 0.3 s. It then darts straight away, 1 to
                # 4.6 m in a quarter of a second. A strike is not sensed in time (the strike is built to beat the escape).
                fd_ = self.__dict__.setdefault("_fd", {}).setdefault(i, [])
                d_ = float(np.linalg.norm(np.asarray(self.pos[i][:2], float) - self.head[:2]))
                if getattr(self, "_strike", False) and getattr(self, "_plan", None) is not None:
                    fd_.clear()
                else:
                    fd_.append(d_); del fd_[:-7]
                    if len(fd_) == 7 and (fd_[0] - fd_[-1]) / (6 * DT) / max(d_, 1e-3) ** 3 > 1.64:
                        away_ = (np.asarray(self.pos[i][:2], float) - self.head[:2]) / max(d_, 1e-9)
                        far_ = float(self.prng.uniform(1.0, 4.6))
                        self.vel[i] = [away_[0] * far_ / 0.25, away_[1] * far_ / 0.25, 0.0]
                        self.bout[i], self.flights = 0.25, getattr(self, "flights", 0) + 1
                        fd_.clear()
            if self.bout[i] > 0:
                self.bout[i] -= DT
                p = np.array([self.pos[i][0], self.pos[i][1], self.z[i]]) + self.vel[i] * DT
                lo, hi = np.array([self.margin, self.margin, self.heights[0]]), np.array([ROOM[0] - self.margin, ROOM[1] - self.margin, self.heights[1]])
                out = (p < lo) | (p > hi)
                if getattr(self, "flee", False) and float(np.linalg.norm(self.vel[i][:2])) > 2.0:
                    self.vel[i][out] = 0.0  # (section 119, mended) a dart ends at a wall: turned back by it, the prey came at the head and fled again
                else:
                    self.vel[i][out] *= -1.0  # it turns at a wall
                p = np.clip(p, lo, hi)
                if np.linalg.norm(p[:2] - self.head[:2]) < self.keep_off:  # and keeps off the head itself
                    away = p[:2] - self.head[:2]
                    p[:2] = self.head[:2] + away / (np.linalg.norm(away) + 1e-9) * self.keep_off
                    self.vel[i][:2] *= -1.0
                self.pos[i], self.z[i] = p[:2], float(p[2])
                if self.bout[i] <= 0:
                    self.rest[i] = float(self.prng.uniform(*PREY["rest"]))
            else:
                self.rest[i] -= DT
                if self.rest[i] <= 0:  # a new bout: some way, at some speed
                    a, sp = self.prng.uniform(0, 2 * np.pi), self.prng.uniform(*PREY["speed"]) * self.speed
                    self.vel[i] = [sp * np.cos(a), sp * np.sin(a), self.prng.uniform(-0.3, 0.3)]
                    self.bout[i] = float(self.prng.uniform(*PREY["bout"]))
            self._place(i, self.pos[i][0], self.pos[i][1], self.z[i])

    def _talk(self):
        """50 ms of the room's sound: one prey at a time is heard, the buzzing one that has been moving longest."""
        n = int(SR * DT)
        moving = [i for i in range(self.n) if self.sounds[i] and self.gone[i] <= 0 and self.bout[i] > 0]
        if self.talker not in moving:
            self.talker = moving[0] if moving else -1
            if self.decoy and self.talker >= 0:
                for _ in range(50):
                    g = np.array([self.prng.uniform(self.spawn_margin, ROOM[0] - self.spawn_margin), self.prng.uniform(self.spawn_margin, ROOM[1] - self.spawn_margin)])
                    if np.linalg.norm(g - self.head[:2]) > 1.0:
                        break
                self.pos[self.n] = g
        if self.talker < 0:
            return -1, np.zeros(n, np.float32)
        i, c = self.talker, self.colour[self.talker]
        k = int(self.buzz_i[i])
        chunk = np.take(c, np.arange(k, k + n), mode="wrap")
        self.buzz_i[i] = (k + n) % len(c)
        return (self.n if self.decoy else i), chunk

    # ------------------------------------------------------------------ labels, and the rule of catching
    def people_from_head(self):
        """[(azimuth, elevation, sounding now)] of each prey relative to where the head points (degrees); a caught
        prey that has not come back is far below (elevation -90)."""
        out = []
        for i in range(self.n):
            if self.gone[i] > 0:
                out.append((0.0, -90.0, False))
                continue
            v = np.array([self.pos[i][0], self.pos[i][1], self.z[i]]) - self.head
            az = np.degrees(np.arctan2(v[1], v[0])) - self.yaw - self.mount_yaw
            el = np.degrees(np.arctan2(v[2], np.hypot(v[0], v[1])))
            out.append((float((az + 180) % 360 - 180), float(el - self.pitch), i == self.talking_now))
        return out

    def hunt(self, eye_yaw=0.0, eye_pitch=0.0):
        """The gaze this step (the eye's place in its orbit, degrees): a prey held in the fovea in both axes for
        `hold` seconds, within `reach`, is caught. Returns how many were caught by this step."""
        got, near = 0, False
        P = self.people_from_head()
        gz = np.array([self.yaw + self.mount_yaw + eye_yaw, self.pitch + eye_pitch])
        mv = 0.0 if self._gz is None else float(np.hypot((gz[0] - self._gz[0] + 180.0) % 360.0 - 180.0, gz[1] - self._gz[1]))
        landed = mv < 1.0 and max(self._mv[-3:] or [0.0]) >= 3.0  # the gaze at rest again, within a tenth of a second of a saccade
        self._gz, self._mv = gz, (self._mv + [mv])[-4:]
        for i in range(self.n):
            if self.gone[i] > 0:
                continue
            d = float(np.linalg.norm(np.array([self.pos[i][0], self.pos[i][1], self.z[i]]) - self.head))
            near = near or d <= self.reach
            on = d <= self.reach and abs(P[i][0] - eye_yaw) <= self.fov and abs(P[i][1] - eye_pitch) <= self.fov
            self.held[i] = self.held[i] + DT if on else 0.0
            # (2026-12-10; docs/RESEARCH_LADDER_PREY.md section 117) rule "strike": only a strike's end catches, a prey
            # then touching the head (its centre within its radius plus the head's half-width: contact)
            # (2026-12-11; section 118) mended: the first contact (0.15 m in three dimensions) could never be met by a
            # prey in motion, which the room itself holds `keep_off` from the head, nor by one 0.15 m above a body that
            # moves on the floor. Contact is now on the floor, within the room's own stand-off (and 2 cm for rounding).
            if (getattr(self, "struck", False) and float(np.linalg.norm(np.asarray(self.pos[i][:2], float) - self.head[:2])) <= self.keep_off + 0.02) if self.rule == "strike" else \
               (self.held[i] >= self.hold) if self.rule == "hold" else (on and (landed or self.rule == "touch")):
                got += 1
                self.caught += 1
                self.caught_silent += int(not self.sounds[i])
                self.caught_at.append(round(self.t, 2))
                self.gone[i], self.held[i] = float(self.prng.uniform(*PREY["back"])), 0.0
                self.d.mocap_pos[i] = [0.4, 0.4 + 0.3 * i, -5.0]
                if self.talker == i:
                    self.talker = -1
        self.prey_seconds += DT if near else 0.0
        here = [not self.sounds[i] for i in range(self.n) if self.gone[i] <= 0]
        if here:
            self.silent_sum, self.silent_n = self.silent_sum + float(np.mean(here)), self.silent_n + 1
        return got
