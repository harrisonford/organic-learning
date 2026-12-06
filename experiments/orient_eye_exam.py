"""The eye examined as an optometrist would (2026-12-06 18:04; docs/RESEARCH_LADDER_PREY.md section 25).

Among prey, saccades called by sight are few and go within 5 degrees of a prey four times in ten (section 24). In
the wild nothing says why. Here a kept head sits in the prey room with one silent prey whose path is scripted, the
head free to act but learning nothing, and at every step the place where what it sees stands out (the eye's own
reading, as the turn its map would ask: organic/orient.py `cv_seen`) is set against the prey's true place.

  nothing   no prey in view for 20 s: saccades called (by what?)
  appears   the prey appears at a place and stays: is a saccade called, and where to
  crosses   the prey crosses the field at a steady speed, level, at three heights and two ways
  bout      the prey moves for half a second and rests two seconds: where is the gaze when it rests

For every trial a fresh copy of the head, the eye in the middle of its orbit, the neck level; the prey 1.5 m away,
placed by its angle from the head's first pose. Read: the share of steps on which the moving prey is seen at all;
the seen place's error (degrees) and how far behind the prey it is along the prey's way; whether a saccade is called
and when; how far from the prey the command aims and how far from it the gaze is 0.2 s after the launch.

    ROOM=prey .venv/bin/python experiments/orient_eye_exam.py prey2_s0_adult 0
"""
import copy, json, os, pickle, sys, time

import numpy as np

os.environ.setdefault("MUJOCO_GL", "egl")
os.environ.setdefault("SIM_HEADLIGHT", "0")
os.environ["ROOM"] = "prey"
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from organic.prey_room import PreyRoom  # noqa: E402
from organic.sim_room import HEAD  # noqa: E402

DT, DIST = 0.05, 1.5
T0 = time.time()


def say(*a):
    print(f"[{time.time() - T0:6.0f}s]", *a, flush=True)


def trial(H, seed, path, seconds):
    """`path(t)` gives the prey's (bearing, height) in degrees from the head's first pose, or None (out of sight).
    Returns one row a step: t, the prey's true place from the gaze (2), the seen place as a turn (2, nan: none), the
    eye's movement this step, whether a saccade began, its asked turn (2)."""
    h = copy.deepcopy(H)
    e = h.eye
    e.vision, e.hearing = True, True
    h.neck_yaw, h.neck_pitch, h.prev, e.yaw, e.pitch = 0.0, 0.0, None, 0.0, 0.0
    e.v = np.zeros(2, np.float32)
    room = PreyRoom(seed=seed, n_prey=1, sounding=0.0, H=144, W=264)
    room.hold, room.rest[0], room.bout[0] = 1e9, 1e9, 0.0
    rows, n0 = [], e.sac_count
    for k in range(int(seconds / DT)):
        t = k * DT
        ab = path(t)
        if ab is None:
            room.pos[0], room.z[0] = np.array([0.5, 0.5]), -5.0
        else:
            a, b = np.radians(ab[0]), np.radians(ab[1])
            room.pos[0] = HEAD[:2] + DIST * np.cos(b) * np.array([np.cos(a), np.sin(a)])
            room.z[0] = float(HEAD[2] + DIST * np.sin(b))
        y0, p0 = e.yaw, e.pitch
        h.step(room, learn=False)
        P = room.people_from_head()[0]
        true = (P[0] - e.yaw, P[1] - e.pitch) if ab is not None else (np.nan, np.nan)
        cv = getattr(e, "cv_seen", None)
        seen = tuple(np.asarray(cv, float) * 60.0 * e.gain * e.T_REF) if cv is not None else (np.nan, np.nan)
        began = e.sac_count > n0
        n0 = e.sac_count
        ask = tuple(np.asarray(e.sac_cmd, float) * 60.0 * e.gain * e.T_REF) if began else (np.nan, np.nan)
        rows.append((t, true[0], true[1], seen[0], seen[1], float(np.hypot(e.yaw - y0, e.pitch - p0)), float(began), ask[0], ask[1]))
    return np.array(rows, float)


def read(R, way=None, moving=None):
    """One trial's reading. `way`: the prey's direction of travel (unit vector, degrees space) or None; `moving`:
    which steps the prey is moving."""
    out = {}
    still = R[:, 5] < 0.2
    there = ~np.isnan(R[:, 1])
    mv = there if moving is None else (there & moving)
    seen = ~np.isnan(R[:, 3])
    out["seen_share"] = float(np.mean(seen[mv & still])) if (mv & still).any() else None
    ok = mv & still & seen
    if ok.any():
        err = R[ok, 3:5] - R[ok, 1:3]
        out["seen_error"] = float(np.median(np.hypot(err[:, 0], err[:, 1])))
        if way is not None:
            out["seen_behind"] = float(np.median(-(err @ np.asarray(way))))
    L = np.where(R[:, 6] > 0)[0]
    out["saccades"] = int(len(L))
    if len(L) and there[L[0]]:
        i = L[0]
        out["first_at"] = float(R[i, 0])
        out["aim_error"] = float(np.hypot(R[i, 7] - R[i, 1], R[i, 8] - R[i, 2]))  # the prey's place from the gaze is read after this step's own movement: a step of the saccade is in it
        j = min(i + 4, len(R) - 1)
        if there[j]:
            out["landing_error"] = float(np.hypot(R[j, 1], R[j, 2]))
    if there.any():
        out["end_error"] = float(np.hypot(R[there][-1, 1], R[there][-1, 2]))
    return out


def gather(rs):
    keys = sorted({k for r in rs for k in r})
    g = {"trials": len(rs)}
    for k in keys:
        v = [r[k] for r in rs if r.get(k) is not None]
        if k == "saccades":
            g["trials_with_a_saccade"] = round(float(np.mean([x > 0 for x in v])), 2)
            g["saccades_a_trial"] = round(float(np.mean(v)), 1)
        elif v:
            g[k] = round(float(np.median(v)), 1 if "share" not in k else 2)
            if k in ("landing_error", "end_error", "aim_error"):
                g[k + "_within_5"] = round(float(np.mean(np.array(v) <= 5.0)), 2)
    return g


if __name__ == "__main__":
    name, seed = sys.argv[1], int(sys.argv[2])
    H = pickle.load(open(f"out/heads/gaze_{name}.pkl", "rb"))
    res = {"head": name, "seed": seed}
    if os.environ.get("SUBUNITS"):  # (18:07) a site reads its field at n x n points and pools their changes (organic/orient.py `sub_n`)
        H.eye.reaff.sub_n, H.eye.reaff.sub_pool = int(os.environ["SUBUNITS"]), os.environ.get("SUB_POOL", "mean")
        res["site"] = f"{H.eye.reaff.sub_n} x {H.eye.reaff.sub_n} points, pooled by their {H.eye.reaff.sub_pool}"
    R = trial(H, 100 + seed, lambda t: None, 20.0)
    res["nothing in view, 20 s"] = {"saccades": int(R[:, 6].sum()), "steps_something_seen": round(float(np.mean(~np.isnan(R[:, 3]))), 3)}
    say("nothing in view", res["nothing in view, 20 s"])
    rs = []
    for a in (-20, -12, -6, 6, 12, 20):
        for b in (-8, 0, 8):
            R = trial(H, 200 + seed, lambda t, a=a, b=b: None if t < 1.0 else (a, b), 3.0)
            rs.append(read(R))
    res["appears and stays"] = gather(rs)
    say("appears and stays", res["appears and stays"])
    for speed in (5.0, 10.0, 20.0, 40.0):
        rs = []
        for sgn in (-1, 1):
            for b in (-8, 0, 8):
                span = min(25.0, speed * 2.5)
                path = lambda t, s=sgn, b=b, v=speed, sp=span: None if t < 1.0 else ((-s * sp + s * v * (t - 1.0), b) if v * (t - 1.0) <= 2 * sp else None)  # noqa: E731
                R = trial(H, 300 + seed, path, 1.0 + 2 * span / speed + 0.5)
                rs.append(read(R, way=(sgn, 0.0)))
        res[f"crosses at {speed:g} degrees a second"] = gather(rs)
        say(f"crosses at {speed:g} deg/s", res[f"crosses at {speed:g} degrees a second"])
    for speed in (10.0, 20.0, 40.0):
        rs = []
        for sgn in (-1, 1):
            for a0 in (-15, -5, 5):
                for b in (-8, 0, 8):
                    path = lambda t, s=sgn, a0=a0, b=b, v=speed: None if t < 1.0 else (a0 + s * v * min(t - 1.0, 0.5), b)  # noqa: E731
                    R = trial(H, 400 + seed, path, 3.5)
                    rs.append(read(R, way=(sgn, 0.0), moving=(R[:, 0] >= 1.0) & (R[:, 0] < 1.5)))
        res[f"a bout of half a second at {speed:g} degrees a second, then rest"] = gather(rs)
        say(f"bout at {speed:g} deg/s then rest", res[f"a bout of half a second at {speed:g} degrees a second, then rest"])
    os.makedirs("out/bench", exist_ok=True)
    open("out/bench/orient_eye_exam.jsonl", "a").write(json.dumps(res) + "\n")
    say("DONE")
