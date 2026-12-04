"""What teaches the sound's map, moment by moment, with the room's gift and with the honest eye (2026-12-04 06:00;
docs/EXPERIMENT_ORIENTING.md). An adult is raised as always, then lives 15 more minutes while every moment the sound's
map is taught is written down: where sight's locus was (the azimuth of the strongest site of what teaches), where the
talker was (labels, from the head), and whether the head was turning. Read: how many teaching moments, the share with
the locus on the talker's side and within 15 degrees of the talker, for moments at rest and during turns, and the
same counted only when the talker is off the middle (more than 15 degrees to a side), where the sides are taught.

    SEED=0 REAFF=1 python experiments/orient_teacher.py
"""
import json, os, sys, time
import numpy as np
os.environ.setdefault("MUJOCO_GL", "egl")
sys.path.insert(0, os.getcwd())
from organic.sim_room import SimRoom  # noqa: E402
import experiments.orient_sim as OS  # noqa: E402

E = os.environ.get
SEED = int(E("SEED", 0))
h = OS.make_head()
OS.live(h, SimRoom(seed=SEED), 30, learn=True, hearing=False)
OS.live(h, SimRoom(seed=SEED + 1), 30, learn=True)
adult = OS.sound_knowledge(h, 21_000 + 100 * SEED)  # the adult's sound map read directly, before the reading life
rec, pend = [], [None]
orig = h.bind_sound


def spy(sal, s, level=None):
    if h.learning and s is not None and h.vision and sal.max() > 4 * np.median(sal) + 0.05 and (getattr(h, "was_still", True) or not getattr(h, "saccadic", False)):
        pend[0] = (float(h.cell_dx.ravel()[int(np.argmax(sal))]), float(np.linalg.norm(h.v)))
    return orig(sal, s, level)


rest = [0, 0]


def hook(hd, room):
    if any(p[2] for p in room.people_from_head()):
        rest[0] += 1
        rest[1] += float(np.linalg.norm(hd.v)) < 5
    if pend[0] is not None:
        talk = [p for p in room.people_from_head() if p[2]]
        if talk:
            rec.append((pend[0][0], talk[0][0], pend[0][1]))
        pend[0] = None


h.bind_sound = spy
st = {"steps": 0, "stop": 0, "any": 0, "talk": 0, "on": 0, "on2": 0, "hook": hook}
OS.live(h, SimRoom(seed=SEED + 60), 15, learn=True, stats=st)
R = np.array(rec)
out = {"seed": SEED, "honest": E("REAFF") == "1", "fixed_lamps": E("SIM_HEADLIGHT", "1") == "0", "saccadic": E("SACCADIC") == "1", "motor_noise_cv": E("MOTOR_NOISE_CV"), "adult_sound_map": adult, "talker_in_front": round(st["on"] / max(1, st["talk"]), 3), "talk_steps": st["talk"],
       "talk_steps_at_rest": round(rest[1] / max(1, rest[0]), 3), "teaching_moments": len(R)}
for name, sel in (("all", np.ones(len(R), bool)), ("at rest", R[:, 2] < 5), ("turning", R[:, 2] >= 5)):
    for which, w in (("", sel), (", talker off the middle", sel & (np.abs(R[:, 1]) > 15) & (np.abs(R[:, 1]) < 60))):
        if w.sum() < 10:
            continue
        out[name + which] = {"n": int(w.sum()), "same_side": round(float(np.mean(np.sign(R[w, 0]) == np.sign(R[w, 1]))), 2),
                             "within_15": round(float(np.mean(np.abs(R[w, 0] - R[w, 1]) <= 15)), 2)}
print(json.dumps(out, indent=1), flush=True)
open("out/bench/orient_teacher.jsonl", "a").write(json.dumps(out) + "\n")
