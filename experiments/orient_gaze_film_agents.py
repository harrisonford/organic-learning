"""A typical controller with the person's head's body, as an agent that can be filmed like the head (2026-12-05;
experiments/orient_baselines.py has the same controller scored on the standard examination).

GccAgent: the delay between the two microphones (generalised cross-correlation with phase transform) turned into an
angle with the microphones' known spacing; the eye jumps there, the neck follows with the right gain, and the gaze is
held exactly while the neck turns. Nothing in it learns."""
import os, sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from experiments.orient_baselines import Gcc, ORBIT, EYE_ONLY, T_NECK, DT  # noqa: E402


class _Eye:
    yaw, pitch = 0.0, 0.0


class GccAgent:
    def __init__(self):
        self.eye, self.neck_yaw, self.neck_pitch, self.prev = _Eye(), 0.0, 0.0, None
        self.g, self.vn, self.following, self.target, self.floor = Gcc(), 0.0, False, 0.0, None

    def step(self, room, learn=False, ears_from=None):
        room.set_head(self.neck_yaw, 0.0)
        _, after = room.step()
        self.prev = after
        _, level = room.ears()
        self.floor = level if self.floor is None else min(level, self.floor + 0.002)
        if level > self.floor + 1.0:
            self.target = float(np.clip(self.g.angle(room.last_ears), -ORBIT, ORBIT))
        e = self.eye
        e.yaw += float(np.clip(self.target - e.yaw, -400.0 * DT, 400.0 * DT))
        if not self.following and abs(e.yaw) > EYE_ONLY:
            self.following = True
        elif self.following and abs(e.yaw) < EYE_ONLY / 3.0:
            self.following = False
        self.vn = 0.7 * self.vn + 0.3 * float(np.clip((e.yaw / T_NECK) if self.following else 0.0, -60.0, 60.0))
        turn = self.vn * DT
        self.neck_yaw = (self.neck_yaw + turn + 180.0) % 360.0 - 180.0
        e.yaw = float(np.clip(e.yaw - turn, -ORBIT, ORBIT))
        self.target = float(np.clip(self.target - turn, -ORBIT, ORBIT))
