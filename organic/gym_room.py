"""The orienting room as a Gymnasium world (2026-12-14; Kris: put Gymnasium results into our analysis).

Why: the head of stage 1 is compared in the paper with a classical controller only. This file gives the same room,
the same body and the same senses the standard interface of reinforcement learning (gymnasium.Env), so that a
standard agent can live in it and be examined exactly as the head is (docs/RESEARCH_GYM.md has the design and what
was stated before any run).

    from organic.gym_room import OrientRoomEnv
    env = OrientRoomEnv(seed=110)            # obs, info = env.reset(); obs, r, term, trunc, info = env.step(action)

What the agent is given that the head is not: a reward (the examination's own measure, or its distance form), at
every step of its life. What it is given that the head also has: the room (organic/sim_room.py, the same seeds), the
body (an eye that turns up to 400 degrees a second inside an orbit of 26 by 20 degrees on a neck that pans up to 60
degrees a second), and the senses' front ends (the ears' level difference in 16 bands and the level; the light at
the eye's 160 sites, 16 by 10, 3.75 by 4 degrees apart, now and one step before; where its eye and neck are).
What it lacks of the head's body: the neck's tilt (the head's neck also tilts) and the stabilising reflex.
"""
import numpy as np
import gymnasium as gym
from gymnasium import spaces

from organic.sim_room import SimRoom

DT = 0.05
EYE_SPEED, NECK_SPEED = 400.0, 60.0   # degrees a second (organic/gaze_head.py GazeHead)
ORBIT = (26.0, 20.0)                  # the eye's orbit, degrees each way
XS = (np.arange(16) - 7.5) * 3.75     # the eye's sites, degrees left of the gaze
YS = (np.arange(10) - 4.5) * 4.0      # and up
SITE_DX, SITE_DY = (a.ravel() for a in np.meshgrid(XS, YS))
ON_DEG = 15.0                         # the examination's measure: the gaze within 15 degrees of the talking target's bearing
N_OBS = 16 + 1 + 160 + 160 + 4 + 3


def make_room(seed):
    r = SimRoom(seed=seed, H=144, W=264)
    r.two_looks = False  # one picture a step is enough here (the head asks for the one before the world moves too)
    return r


class OrientRoomEnv(gym.Env):
    """One life in the orienting room. Actions (3, each in [-1, 1]): the eye's velocity left and up (x 400 degrees a
    second) and the neck's pan velocity (x 60). The life goes through `rooms` (seeds), `minutes_per_room` in each, and
    does not start again at an episode's end: `reset` only cuts the bookkeeping (episodes are truncated, never
    terminated), as an animal's life has no episodes. A reset given a seed begins the life afresh.
    reward: "measure" (1 on every step the gaze is within 15 degrees of the target that is talking, else 0),
    "distance" (that, less the gaze's angular error over 180 while a target talks) or "none" (0 always: the reward
    taken away, for the ears swapped; 2026-12-15)."""
    metadata = {"render_modes": []}

    def __init__(self, seed=0, rooms=None, minutes_per_room=30.0, reward="measure", vision=True, hearing=True, start_yaw=0.0, ears_from=None, swap_ears=False):
        super().__init__()
        self.rooms = list(rooms) if rooms is not None else [seed, seed + 1]
        self.steps_per_room = int(minutes_per_room * 60 / DT)
        self.reward_kind, self.vision, self.hearing, self.swap_ears = reward, vision, hearing, swap_ears
        self.ears_from = ears_from  # a second room whose ears are heard in place of this room's (the control)
        self.observation_space = spaces.Box(-np.inf, np.inf, (N_OBS,), np.float32)
        self.action_space = spaces.Box(-1.0, 1.0, (3,), np.float32)
        self.start_yaw = float(start_yaw)
        self._begin()

    def _begin(self):
        """The life from its start: the first room, the head facing its start, nothing seen or done before."""
        self.t, self.k, self.room = 0, -1, None
        self.neck, self.eye = self.start_yaw, np.zeros(2)
        self.prev_light, self.prev_action = np.zeros(160, np.float32), np.zeros(3, np.float32)
        self.count = {"talk": 0, "on": 0}

    def _room_now(self):
        k = min(self.t // self.steps_per_room, len(self.rooms) - 1)
        if k != self.k:
            self.k, self.room = k, make_room(self.rooms[k])
            self.room.swap_ears = self.swap_ears
        return self.room

    def _observe(self, frame):
        r = self.room
        if self.hearing:
            src = self.ears_from if self.ears_from is not None else r
            ild, lvl = src.ears()
            ild, lvl = np.asarray(ild, np.float32)[:16], np.float32(lvl / 10.0)
        else:
            ild, lvl = np.zeros(16, np.float32), np.float32(0.0)
        light = np.asarray(r.sample(frame, SITE_DX + self.eye[0], SITE_DY + self.eye[1], smooth=True), np.float32).ravel() if self.vision else np.zeros(160, np.float32)
        obs = np.concatenate([ild, [lvl], light, self.prev_light, [self.eye[0] / ORBIT[0], self.eye[1] / ORBIT[1], np.sin(np.radians(self.neck)), np.cos(np.radians(self.neck))], self.prev_action]).astype(np.float32)
        self.prev_light = light
        return obs

    def reset(self, *, seed=None, options=None):
        # Gymnasium's rule: a reset given a seed fixes all that follows, so it begins the life afresh (the agent's
        # first reset is one). A reset without one (after an episode is cut) carries the life on where it was.
        super().reset(seed=seed)
        if seed is not None:
            self._begin()
        r = self._room_now()
        r.set_head(self.neck, 0.0)
        _, after = r.step()
        if self.ears_from is not None:
            self.ears_from.set_head(self.neck, 0.0); self.ears_from.step()
        self.t += 1
        return self._observe(after), {}

    def step(self, action):
        a = np.clip(np.asarray(action, np.float64), -1.0, 1.0)
        self.eye[0] = float(np.clip(self.eye[0] + a[0] * EYE_SPEED * DT, -ORBIT[0], ORBIT[0]))
        self.eye[1] = float(np.clip(self.eye[1] + a[1] * EYE_SPEED * DT, -ORBIT[1], ORBIT[1]))
        self.neck = float((self.neck + a[2] * NECK_SPEED * DT + 180.0) % 360.0 - 180.0)
        r = self._room_now()
        r.set_head(self.neck, 0.0)
        _, after = r.step()
        if self.ears_from is not None:
            self.ears_from.set_head(self.neck, 0.0); self.ears_from.step()
        self.t += 1
        self.prev_action = a.astype(np.float32)
        talk = [p for p in r.people_from_head() if p[2]]
        rew, on, err = 0.0, False, None
        if talk:
            err = abs((talk[0][0] - self.eye[0] + 180.0) % 360.0 - 180.0)
            on = err <= ON_DEG
            self.count["talk"] += 1
            self.count["on"] += bool(on)
            rew = 0.0 if self.reward_kind == "none" else float(on) - (err / 180.0 if self.reward_kind == "distance" else 0.0)
        return self._observe(after), rew, False, False, {"talking": bool(talk), "on": bool(on), "error": err}


def examine(act, seed, vision=True, hearing=True, wrong_ears=False, swap=False, minutes=2.0):
    """The head's own examination (experiments/orient_gaze.py `test`): four rooms (9000 + 10 seed + j), each begun
    facing 0 and 180 degrees, two minutes each, nothing learned; the share of the steps with a target talking on
    which the gaze is within 15 degrees of its bearing. `act`: observation -> action."""
    talk = on = steps = 0
    moved = 0.0
    for j in range(4):
        for start in (0.0, 180.0):
            other = make_room(9_500 + 10 * seed + j) if wrong_ears else None
            env = OrientRoomEnv(rooms=[9_000 + 10 * seed + j], minutes_per_room=1e9, vision=vision, hearing=hearing, start_yaw=start, ears_from=other, swap_ears=swap)
            obs, _ = env.reset()
            for _ in range(int(minutes * 60 / DT)):
                n0 = env.neck
                obs, _, _, _, info = env.step(act(obs))
                moved += abs((env.neck - n0 + 180.0) % 360.0 - 180.0)
                steps += 1
            talk += env.count["talk"]; on += env.count["on"]
    return {"talk_steps": talk, "gaze_on_talker": round(on / max(1, talk), 3), "neck_travel_deg_min": round(moved / (steps * DT / 60.0), 0)}
