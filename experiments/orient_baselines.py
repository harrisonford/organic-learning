"""Typical controllers in the same room, scored as the person's head is (2026-12-05 09:10; Kris: compare our results
with typical models and controllers; docs/EXPERIMENT_ORIENTING.md).

The head of organic/gaze_head.py learns its body and where sounds are, with no label and no knowledge of its
microphones. Here are what an engineer would put in its place, each *given* what the head has to learn: a body with
the right gains and a perfect gaze-holding reflex (the same eye in its orbit, the same slow neck, the same rule for
the neck following the eye), and a way of telling where a sound is that is built or fitted from outside:

  oracle      the talker's true direction, from the simulator (the ceiling for this body in this room: talkers change,
              walk, and stand behind the head)
  gcc         the classical one: the delay between the two microphones by generalised cross-correlation with phase
              transform (Knapp & Carter 1976), turned into an angle with the microphones' known spacing and the speed
              of sound; no learning at all
  ridge       a linear map fitted with labels (the simulator's true directions) from the same 16 bands of level
              difference the head's direction cells get
  mlp         a small network trained by backpropagation with the same labels and inputs

Each is examined as the head is (four rooms never used for fitting, two starts, TEST_MIN each): of the time someone
talks, the gaze within 15 degrees of the talker; then with the ears of another room (control), and with the ears'
wires swapped (none of these can do anything about that: nothing in them learns while they run).

    SEED=0 .venv/bin/python experiments/orient_baselines.py
"""
import json, os, sys, time

import numpy as np

os.environ.setdefault("MUJOCO_GL", "egl")
os.environ.setdefault("SIM_HEADLIGHT", "0")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from organic.sim_room import SimRoom, HEAD, SR  # noqa: E402

E = os.environ.get
SEED, DT, TEST_MIN, FIT_MIN = int(E("SEED", 0)), 0.05, float(E("TEST_MIN", 2)), float(E("FIT_MIN", 15))
ORBIT, EYE_ONLY, T_NECK, SPACING, C_SOUND = 26.0, 15.0, 0.6, 0.18, 343.0
T0 = time.time()


def say(*a):
    print(f"[{time.time() - T0:6.0f}s]", *a, flush=True)


def talker_from_head(room, neck):
    who = room.talking_now
    if who < 0:
        return None
    v = np.array(room.pos[who]) - HEAD[:2]
    return float((np.degrees(np.arctan2(v[1], v[0])) - neck + 180.0) % 360.0 - 180.0)


class Gcc:
    """The side a sound comes from, from the two microphones: the lag of the peak of their cross-correlation, whitened
    (phase transform), between 150 and 4,000 Hz, the cross-spectrum averaged over about a quarter of a second (as is
    usual in a reverberant room), within the lags the spacing allows; positive = to the left."""

    def __init__(self):
        self.R = None

    def angle(self, x):
        n = x.shape[1]
        X = np.fft.rfft(x * np.hanning(n), 2 * n)
        f = np.fft.rfftfreq(2 * n, 1 / SR)
        R = X[1] * np.conj(X[0])
        R = R / (np.abs(R) + 1e-9) * ((f >= 150) & (f <= 4000))
        self.R = R if self.R is None else 0.8 * self.R + 0.2 * R
        cc = np.fft.irfft(self.R, 16 * 2 * n)  # sixteen times finer in lag
        m = int(np.ceil(16 * SR * SPACING / C_SOUND))
        cc = np.concatenate([cc[-m:], cc[: m + 1]])
        lag = (int(np.argmax(cc)) - m) / (16.0 * SR)  # seconds by which the right microphone hears it later
        return float(np.degrees(np.arcsin(np.clip(lag * C_SOUND / SPACING, -1.0, 1.0))))


class Fitted:
    """A map from the 16 bands' level difference to the sine of the talker's direction from the head, fitted with the
    simulator's labels in rooms not used for the tests."""

    def __init__(self, kind, X, y, rng):
        self.kind, self.mu, self.sd = kind, X.mean(0), X.std(0) + 1e-6
        Z = (X - self.mu) / self.sd
        if kind == "ridge":
            A = np.c_[Z, np.ones(len(Z))]
            self.w = np.linalg.solve(A.T @ A + 1.0 * np.eye(A.shape[1]), A.T @ y)
        else:  # one hidden layer of 32 tanh units, Adam, 300 passes over the data
            h = 32
            P = [rng.normal(0, 0.3, (Z.shape[1], h)), np.zeros(h), rng.normal(0, 0.3, h), 0.0]
            M, V = [0 * np.asarray(p, float) for p in P], [0 * np.asarray(p, float) for p in P]
            for t in range(1, 3001):
                i = rng.integers(0, len(Z), 256)
                a = np.tanh(Z[i] @ P[0] + P[1])
                err = a @ P[2] + P[3] - y[i]
                da = np.outer(err, P[2]) * (1 - a ** 2)
                G = [Z[i].T @ da / len(i), da.mean(0), a.T @ err / len(i), float(err.mean())]
                for k in range(4):
                    M[k] = 0.9 * M[k] + 0.1 * G[k]
                    V[k] = 0.999 * V[k] + 0.001 * np.asarray(G[k]) ** 2
                    P[k] = P[k] - 0.003 * (M[k] / (1 - 0.9 ** t)) / (np.sqrt(V[k] / (1 - 0.999 ** t)) + 1e-8)
            self.P = P

    def angle(self, ild):
        z = (np.asarray(ild) - self.mu) / self.sd
        s = float(np.r_[z, 1.0] @ self.w) if self.kind == "ridge" else float(np.tanh(z @ self.P[0] + self.P[1]) @ self.P[2] + self.P[3])
        return float(np.degrees(np.arcsin(np.clip(s, -1.0, 1.0))))


def fit_data(rng):
    """FIT_MIN minutes in three rooms, the head turned to a new direction every two seconds; a sample whenever a
    talker is heard above the room's floor."""
    X, y = [], []
    for r in range(3):
        room, floor, neck = SimRoom(seed=500 + 10 * SEED + r, H=144, W=264), None, 0.0
        room.two_looks = False
        for i in range(int(FIT_MIN / 3 * 60 / DT)):
            if i % 40 == 0:
                neck = float(rng.uniform(-180, 180))
            room.set_head(neck, 0.0)
            room.step()
            ild, level = room.ears()
            floor = level if floor is None else min(level, floor + 0.002)
            az = talker_from_head(room, neck)
            if az is not None and level > floor + 1.0:
                X.append(ild)
                y.append(np.sin(np.radians(az)))
    return np.array(X, np.float64), np.array(y, np.float64)


def test(name, estimate, res, wrong_ears=False, swap=False):
    """`estimate(room, ears_room, neck)` gives the direction of what is heard, from the head, or None."""
    c = {"talk": 0, "gaze": 0, "head": 0}
    for j in range(4):
        for start in (0.0, 180.0):
            room = SimRoom(seed=9_000 + 10 * SEED + j, H=144, W=264)
            other = SimRoom(seed=9_500 + 10 * SEED + j, H=144, W=264) if wrong_ears else None
            room.two_looks = False
            room.swap_ears = swap
            neck, eye, vn, following, target, floor = start, 0.0, 0.0, False, 0.0, None
            for _ in range(int(TEST_MIN * 60 / DT)):
                room.set_head(neck, 0.0)
                room.step()
                src = room
                if other is not None:
                    other.two_looks = False
                    other.set_head(neck, 0.0)
                    other.step()
                    src = other
                _, level = src.ears()
                floor = level if floor is None else min(level, floor + 0.002)
                est = estimate(room, src, neck) if level > floor + 1.0 else None
                if est is not None:
                    target = float(np.clip(est, -ORBIT, ORBIT))
                # the eye: a saccade toward where the sound is put, at 400 degrees a second, inside its orbit
                eye += float(np.clip(target - eye, -400.0 * DT, 400.0 * DT))
                # the neck follows the eye as the head's does, with the right gain; the reflex holds the gaze exactly
                if not following and abs(eye) > EYE_ONLY:
                    following = True
                elif following and abs(eye) < EYE_ONLY / 3.0:
                    following = False
                vn = 0.7 * vn + 0.3 * float(np.clip((eye / T_NECK) if following else 0.0, -60.0, 60.0))
                turn = vn * DT
                neck = (neck + turn + 180.0) % 360.0 - 180.0
                eye = float(np.clip(eye - turn, -ORBIT, ORBIT))
                target = float(np.clip(target - turn, -ORBIT, ORBIT))
                az = talker_from_head(room, neck)
                if az is not None:
                    c["talk"] += 1
                    c["gaze"] += abs(az - eye) <= 15.0
                    c["head"] += abs(az) <= 15.0
    res[name] = {"talk_steps": c["talk"], "gaze_on_talker": round(c["gaze"] / max(1, c["talk"]), 3), "head_on_talker": round(c["head"] / max(1, c["talk"]), 3)}
    say(name, res[name])


if __name__ == "__main__":
    rng = np.random.default_rng(SEED)
    res = {"seed": SEED, "fit_min": FIT_MIN}
    test("oracle: the talker's true direction", lambda room, src, neck: talker_from_head(room, neck), res)
    for nm, kw in (("camera dark", {}), ("control, ears in another room", {"wrong_ears": True}), ("ears swapped", {"swap": True})):
        g = Gcc()
        test(f"gcc-phat: {nm}", lambda room, src, neck, g=g: g.angle(src.last_ears), res, **kw)
    X, y = fit_data(rng)
    res["fit_samples"] = int(len(X))
    say("fitted on", len(X), "labelled samples")
    for kind in ("ridge", "mlp"):
        f = Fitted(kind, X, y, rng)
        pred = np.array([f.angle(x) for x in X[:2000]])
        res[f"{kind}: fit error (median, degrees)"] = round(float(np.median(np.abs(np.degrees(np.arcsin(np.clip(y[:2000], -1, 1))) - pred))), 1)
        est = lambda room, src, neck, f=f: f.angle(src.ears()[0])  # noqa: E731
        test(f"{kind} with labels: camera dark", est, res)
        test(f"{kind} with labels: control, ears in another room", est, res, wrong_ears=True)
        test(f"{kind} with labels: ears swapped", est, res, swap=True)
    os.makedirs("out/bench", exist_ok=True)
    open("out/bench/orient_baselines.jsonl", "a").write(json.dumps(res) + "\n")
    say("DONE")
