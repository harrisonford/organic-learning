"""A vocal tract that can close (2026-11-28 14:48; docs/VISION.md 14:18, steps 0 and 1; docs/RESEARCH_SPEAKING.md).

organic/vocal.py is a pulse train through three fixed resonators: it can only make a vowel, and each vowel is one
frozen pair of formants. An infant gets to words through the mouth opening and closing on top of voicing, and a
formant filter has no mouth to close. This is a body in its place: a tube of ten sections, 7.3 cm from glottis to
lips (an infant's tract is 7 to 8 cm against 15 to 18 in adults; Vorperian 2009, as cited in the survey), with a
nose that leaves it behind a soft palate. Sound is travelling waves scattered wherever the tube changes width
(Kelly & Lochbaum's tube), so nothing about a consonant is written down: closing the lips stops the sound and bends
the resonances on the way, opening them lets go what was held, a narrow place hisses, an open soft palate lets the
nose murmur. The design is borrowed from the tract of N. Thapen's Pink Trombone (MIT licence), shortened to an
infant's length and written anew; the inner loop is C (organic/_tube.c), compiled once.

What the muscles set (a `shape`):
    tongue   where along the tract its hump is (0 back, 1 front)
    height   how close the hump comes to the roof (0 low, the tract open; 1 high, nearly touching)
    lips     how far the mouth is open (0 closed, 1 wide)
    velum    how far the soft palate is open to the nose (0 shut, 1 open)
The tube steps 48,000 times a second (a section is the distance sound travels in one step) and what comes out is
taken down to 16 kHz. The voice: pulses of a glottis at an infant's pitch (about 400 Hz), a little irregular,
drifting, with breath in it.

    tract = TubeTract()
    samples = tract.say((0.7, 0.2, 1.0, 0.0), ms=200)   # the tract moves from where it was to this shape, voicing
    tract.say((0.7, 0.2, 0.0, 0.0), ms=120)            # the lips close: the sound stops, the resonances fall
"""
import ctypes, os, subprocess
import numpy as np

RATE, TUBE = 16000, 48000
N, NOSE, NOSE_AT = 10, 6, 4  # sections of the mouth's tube and of the nose; the section before which the nose leaves
HERE = os.path.dirname(os.path.abspath(__file__))


def _kernel():
    so, src = os.path.join(HERE, "_tube.so"), os.path.join(HERE, "_tube.c")
    if not os.path.exists(so) or os.path.getmtime(so) < os.path.getmtime(src):
        subprocess.run(["cc", "-O2", "-shared", "-fPIC", "-o", so, src, "-lm"], check=True)
    lib = ctypes.CDLL(so)
    f, fp, i = ctypes.c_float, np.ctypeslib.ndpointer(np.float32, flags="C_CONTIGUOUS"), ctypes.c_int
    lib.tube_run.argtypes = [i, fp, fp, i, fp, fp, i, fp, f, f, i, fp, fp, fp, fp, f, f, f, f, f, ctypes.POINTER(f), fp]
    lib.tube_run.restype = None
    return lib


def diameters(tongue, height, lips):
    """The tube's ten widths for a shape (after the Pink Trombone's tract, its 44 sections taken down to 10): narrow
    above the glottis, a throat, and from there to the lips a tongue whose hump narrows the tube where it is and
    widens it elsewhere; the lips narrow the last section and, half as much, the one before."""
    d = np.where(np.arange(N) < 2, 0.6, np.where(np.arange(N) == 2, 1.1, 1.5)).astype(np.float32)
    at = 2.9 + 3.7 * float(np.clip(tongue, 0, 1))  # the hump's place, from the back of the mouth to behind the teeth
    hump = 3.5 - 1.45 * float(np.clip(height, 0, 1))  # the Pink Trombone's tongue "diameter": 3.5 low, 2.05 high
    for i in range(2, N - 1):
        curve = (1.5 - (2 + (hump - 2) / 1.5) + 1.7) * np.cos(1.1 * np.pi * (at - i) / 5.0)
        d[i] = max(1.5 - (0.8 * curve if i in (2, N - 2) else curve), 0.05)
    mouth = 1.5 * float(np.clip(lips, 0, 1))
    d[N - 1] = min(d[N - 1], mouth)
    d[N - 2] = min(d[N - 2], 0.5 * (d[N - 2] + max(mouth, 0.3)))
    return d


class TubeTract:
    kind = "tube"  # a gesture of this mouth is a shape (tongue, height, lips, velum), not a pair of formants

    def __init__(self, f0=400.0, seed=0, tense=0.6):
        self.lib, self.rng, self.f0, self.tense = _kernel(), np.random.default_rng(seed), f0, tense
        self.R, self.L = np.zeros(N, np.float32), np.zeros(N, np.float32)
        self.nR, self.nL = np.zeros(NOSE, np.float32), np.zeros(NOSE, np.float32)
        self.nose = np.concatenate([np.linspace(0.4, 1.2, NOSE // 2), np.linspace(1.2, 0.5, NOSE - NOSE // 2)]).astype(np.float32)
        self.shape = (0.5, 0.0, 1.0, 0.0)  # at rest: the tongue low in the middle, the mouth open, the nose shut
        self.phase, self.pitch, self.flow = 0.0, 1.0, ctypes.c_float(0.0)
        self.drop = 1.0  # the pressure across the glottis, as a share of the lungs': it falls when no air can leave
        self.at, self.speed = np.asarray(self.shape, np.float32), np.zeros(4, np.float32)  # where the muscles are, and how fast they move
        self.lungs = 0.0  # the breath behind the voice now (0 none, 1 full): it comes up and dies away, it does not switch

    def __getstate__(self):
        return {k: v for k, v in self.__dict__.items() if k not in ("lib", "flow")}

    def __setstate__(self, d):
        self.__dict__.update(d)
        self.lib, self.flow = _kernel(), ctypes.c_float(0.0)
        self.__dict__.setdefault("drop", 1.0)
        self.__dict__.setdefault("at", np.asarray(self.shape, np.float32))
        self.__dict__.setdefault("speed", np.zeros(4, np.float32))
        self.__dict__.setdefault("lungs", 0.0)

    def _glottis(self, n, voiced):
        """n steps of the glottis: one rounded pulse a cycle that shuts faster than it opens (so the voice has
        overtones), the cycle a little irregular and its pitch drifting, breath always there and more when the
        folds are slack."""
        f = self.f0 * self.pitch * (1 + 0.015 * self.rng.standard_normal(n).cumsum() / np.sqrt(np.arange(1, n + 1)))
        ph = (self.phase + np.cumsum(f / TUBE)) % 1.0
        self.phase = float(ph[-1])
        self.pitch = float(np.clip(self.pitch + 0.004 * self.rng.standard_normal(), 0.9, 1.12))
        opening = 0.62 - 0.12 * self.tense  # the share of a cycle the folds take to open
        closing = 0.16 - 0.06 * self.tense
        x = np.where(ph < opening, 0.5 * (1 - np.cos(np.pi * ph / opening)),
                     np.where(ph < opening + closing, np.cos(0.5 * np.pi * (ph - opening) / closing), 0.0))
        pulse = np.diff(x, prepend=x[0]) * (TUBE / self.f0) * 0.12  # what drives the tube is how fast the flow changes
        breath = (0.03 + 0.05 * (1 - self.tense)) * self.rng.standard_normal(n) * (0.4 + 0.6 * x)
        return (voiced * pulse + breath).astype(np.float32)  # breath passes whether or not the folds vibrate

    def say(self, shape, ms=200, voiced=1.0, move=0.6):
        """`ms` of sound while the tract goes from the shape it has to `shape` (in the first `move` of the time, easing
        in and out) and the glottis voices with strength `voiced` (0: silent breath only). 16 kHz, float32."""
        shape = tuple(float(np.clip(v, 0, 1)) for v in shape)
        steps = int(TUBE * ms / 1000) // 3 * 3
        glot, noise = self._glottis(steps, voiced), self.rng.standard_normal(steps).astype(np.float32)
        out, chunk = np.zeros(steps, np.float32), 240  # the shape is moved every 5 ms
        a, b = np.asarray(self.shape, np.float32), np.asarray(shape, np.float32)
        ease = lambda t: 0.5 - 0.5 * np.cos(np.pi * np.clip(t / max(move, 1e-6), 0, 1))  # noqa: E731
        for s in range(0, steps, chunk):
            e = min(s + chunk, steps)
            p0, p1 = a + ease(s / steps) * (b - a), a + ease(e / steps) * (b - a)
            d0, d1 = diameters(*p0[:3]), diameters(*p1[:3])
            # The folds vibrate only while air flows through them. With the mouth and the nose both shut the air
            # above the glottis fills and the voice dies away; when a way out opens it comes back. (The two times, 70 ms
            # to die and 30 ms to return, are mine and to be checked: voicing is known to last only tens of
            # milliseconds into a full closure.)
            shut = float(d1[2:].min()) <= 0.0 and p1[3] < 0.05
            self.drop += ((0.0 if shut else 1.0) - self.drop) * (1 - np.exp(-(e - s) / TUBE / (0.07 if shut else 0.03)))
            glot[s:e] *= np.float32(self.drop)
            self.lib.tube_run(e - s, glot[s:e].copy(), noise[s:e].copy(), N, d0, d1, NOSE, self.nose, 0.4 * float(p0[3]), 0.4 * float(p1[3]),
                              NOSE_AT, self.R, self.L, self.nR, self.nL, 0.75, -0.85, 0.999, 0.3, 0.6, ctypes.byref(self.flow), out[s:e])
        self.shape = shape
        from scipy.signal import resample_poly
        y = resample_poly(out, 1, 3)  # down to 16 kHz
        return np.clip(0.25 * y, -1, 1).astype(np.float32)

    def voice(self, ms, target=None, breath=1.0, quick=5.0):
        """The next `ms` of one breath (2026-11-28 16:17): in place of a sound for each gesture with a stop between, the
        voice goes on while the muscles move. Each of the four is a mass on a spring drawn to its `target` (the shape
        last asked for if none is given), as fast as it can without swinging past it; `quick` is the fastest rhythm
        the mouth could keep, in cycles a second (a jaw manages five or six: to be checked). `breath` is how hard the
        lungs push (0 to stop): the pressure comes up in some 50 ms and dies away in some 80, the pitch and the
        loudness follow it, so a breath that runs out falls in pitch as a real one does. 16 kHz, float32."""
        if target is not None:
            self.shape = tuple(float(np.clip(v, 0, 1)) for v in target)
        goal, w, breath = np.asarray(self.shape, np.float32), 2 * np.pi * quick, float(np.clip(breath, 0, 1))
        steps = int(TUBE * ms / 1000) // 3 * 3
        chunk, dt = 240, 240 / TUBE  # the muscles and the breath are moved every 5 ms
        out, noise = np.zeros(steps, np.float32), self.rng.standard_normal(steps).astype(np.float32)
        base = self.f0
        for s in range(0, steps, chunk):
            e = min(s + chunk, steps)
            p0 = self.at.copy()
            self.speed += dt * (w * w * (goal - self.at) - 2 * w * self.speed)  # a spring that just does not overshoot
            self.at = np.clip(self.at + dt * self.speed, -0.05, 1.05)
            self.lungs = float(np.clip(self.lungs + (breath - self.lungs) * (1 - np.exp(-dt / (0.05 if breath > self.lungs else 0.08))), 0, 1))
            d0, d1 = diameters(*np.clip(p0[:3], 0, 1)), diameters(*np.clip(self.at[:3], 0, 1))
            shut = float(d1[2:].min()) <= 0.0 and self.at[3] < 0.05
            self.drop += ((0.0 if shut else 1.0) - self.drop) * (1 - np.exp(-dt / (0.07 if shut else 0.03)))
            self.f0 = base * (0.8 + 0.2 * self.lungs)  # less breath, lower pitch
            glot = self._glottis(e - s, self.drop * self.lungs ** 1.5) * np.float32(0.3 + 0.7 * self.lungs)
            self.lib.tube_run(e - s, glot, noise[s:e].copy(), N, d0, d1, NOSE, self.nose, 0.4 * float(np.clip(p0[3], 0, 1)), 0.4 * float(np.clip(self.at[3], 0, 1)),
                              NOSE_AT, self.R, self.L, self.nR, self.nL, 0.75, -0.85, 0.999, 0.3, 0.6, ctypes.byref(self.flow), out[s:e])
        self.f0 = base
        from scipy.signal import resample_poly
        return np.clip(0.25 * resample_poly(out, 1, 3), -1, 1).astype(np.float32)

