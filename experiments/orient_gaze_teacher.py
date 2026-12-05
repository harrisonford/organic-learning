"""What teaches the person's head's sound map, moment by moment (2026-12-04 21:55; docs/EXPERIMENT_ORIENTING.md): in
real rooms and now in the Isaac Sim room the map has come out INVERTED in some lives and stayed so. In the simulated
room the talker's place is known, so at every moment the map is taught (during the life with ears, in ten-minute
parts) this is written down: where the talker is from the head, where the eye is in its orbit, where the seen locus is
in the eye's field. Read for each part: how often the talker is inside the eye's field at all; the correlation of the
talker's direction from the head with (a) the locus in the eye's field (what an eye-centred map is taught) and (b) the
locus plus the eye's place (what a head-centred map is taught); how often each is on the talker's side; the eye's mean
distance from its orbit's middle; and the map's side read directly at the end of each part.

    SEED=0 HEAD_CENTRED=0 python experiments/orient_gaze_teacher.py
"""
import json, os, sys
import numpy as np
os.environ.setdefault("MUJOCO_GL", "egl")
os.environ.setdefault("SIM_HEADLIGHT", "0")
sys.path.insert(0, os.getcwd())
import experiments.orient_gaze as G  # noqa: E402
from organic.gaze_head import GazeHead  # noqa: E402

E = os.environ.get
SEED = int(E("SEED", 0))
h = GazeHead(seed=SEED, head_centred=E("HEAD_CENTRED", "0") == "1")
h.follow = E("FOLLOW", "smooth")
G.live(h, G.Room(SEED), float(E("EYES_MIN", 30)), hearing=False)
e, rec, room = h.eye, [], G.Room(SEED + 1)
orig = e.bind_sound


def spy(sal, s, level=None):
    if e.learning and s is not None and e.vision and getattr(e, "was_still", True) and sal.max() > 4 * np.median(sal) + 0.05:
        talk = [p for p in room.people_from_head() if p[2]]
        if talk:
            gx, gy = e.grid
            prof = ((sal / sal.max()) ** 8).reshape(gy, gx).max(0)
            rec.append((talk[0][0], float(getattr(e, "yaw_seen", e.yaw)), float(e.cell_dx[0][int(np.argmax(prof))])))
    return orig(sal, s, level)


e.bind_sound = spy
h.eye.vision, h.eye.hearing = True, True
out = {"seed": SEED, "head_centred": E("HEAD_CENTRED", "0") == "1", "parts": []}
for part in range(int(float(E("EARS_MIN", 30)) // 10)):
    rec.clear()
    for _ in range(int(10 * 60 / G.DT)):
        h.step(room, learn=True)
    R = np.array(rec)
    e.bind_sound = orig
    m = G.sound_map(h, 21_000 + 100 * SEED, minutes=2.0)
    e.bind_sound = spy
    if len(R) > 30:
        az, ex, loc = R[:, 0], R[:, 1], R[:, 2]
        seen = np.abs(az - ex) < 30
        far = np.abs(az) > 5
        k = {"minutes": 10 * (part + 1), "teaching_moments": len(R), "talker_in_the_eye's_field": round(float(seen.mean()), 2),
             "eye_from_orbit_middle_mean_abs": round(float(np.abs(ex).mean()), 1),
             "r_eye_centred": round(float(np.corrcoef(az, loc)[0, 1]), 2), "r_head_centred": round(float(np.corrcoef(az, loc + ex)[0, 1]), 2),
             "side_eye_centred": round(float(np.mean(np.sign(loc[far]) == np.sign(az[far]))), 2), "side_head_centred": round(float(np.mean(np.sign((loc + ex)[far]) == np.sign(az[far]))), 2),
             "r_eye_place_with_talker": round(float(np.corrcoef(az, ex)[0, 1]), 2), "map_side": m.get("side_from_the_eye"), "map_r": m.get("r_from_the_eye")}
        out["parts"].append(k)
        print(json.dumps(k), flush=True)
open("out/bench/orient_gaze_teacher.jsonl", "a").write(json.dumps(out) + "\n")
print("DONE", flush=True)
