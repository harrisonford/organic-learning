"""The tube vocal tract (organic/vocal_tube.py) as a body, before any brain is given it (2026-11-28 14:50; VISION.md 14:18).

Moved here by hand, as a physiotherapist moves a limb: nothing in this file is behaviour. It asks whether the body
can do what an infant's does: three vowels a listener could tell apart (their resonances at the corners of the vowel
space), silence when the lips close, the resonances bending on the way into and out of a closure, something let go
at the release, a murmur through the nose; and it writes sounds for a person to hear (out/tmp/tube_*.wav), beside
the old tract's vowels. I cannot hear them: the numbers below are what I can check.

    python experiments/tube_tract_check.py
"""
import os, sys, wave
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from organic.vocal import VocalTract  # noqa: E402
from organic.vocal_tube import RATE, TubeTract  # noqa: E402

AH, EE, OO = (0.3, 0.0, 1.0, 0.0), (0.95, 1.0, 0.8, 0.0), (0.1, 0.9, 0.25, 0.0)
os.makedirs("out/tmp", exist_ok=True)


def save(name, y):
    with wave.open(f"out/tmp/{name}.wav", "wb") as w:
        w.setnchannels(1), w.setsampwidth(2), w.setframerate(RATE)
        w.writeframes((np.clip(y / (np.abs(y).max() + 1e-9) * 0.7, -1, 1) * 32767).astype("<i2").tobytes())


def db(y):
    return 20 * np.log10(np.sqrt(np.mean(np.square(y))) + 1e-9)


def harmonics(y, f0=400.0, n=16):
    """What a listener gets of a 400 Hz voice: the level of each harmonic (dB below the strongest), 400 Hz apart. A
    resonance shows as the harmonics near it standing up."""
    S = np.abs(np.fft.rfft(y * np.hanning(len(y))))
    f = np.fft.rfftfreq(len(y), 1 / RATE)
    lv = np.array([S[(f > f0 * k - 120) & (f < f0 * k + 120)].max() for k in range(1, n + 1)])
    return np.round(20 * np.log10(lv / lv.max() + 1e-9)).astype(int)


silence = np.zeros(int(0.25 * RATE), np.float32)
t = TubeTract(seed=0)
parts = []
for name, shape in (("ah", AH), ("ee", EE), ("oo", OO)):
    t.say((0.5, 0, 1, 0), ms=60, voiced=0.0)
    y = np.concatenate([t.say(shape, ms=250), t.say(shape, ms=150), t.say((0.5, 0, 1, 0), ms=100)])
    print(f"{name}: harmonics 400 ... 6,400 Hz, dB under the strongest: {' '.join(f'{v:4d}' for v in harmonics(y[int(0.15 * RATE): int(0.4 * RATE)]))}; level {db(y):.0f} dB")
    parts += [y, silence]
save("tube_vowels_ah_ee_oo", np.concatenate(parts))

old = VocalTract(f0=280.0, seed=0)
save("old_vowels_ah_ee_oo", np.concatenate([np.concatenate([old.say(f1, f2, ms=200), old.say(f1, f2, ms=200), silence]) for f1, f2 in ((750, 1250), (300, 2300), (350, 800))]))

# the mouth closing and opening three times a second on a voiced "ah", the tongue left where it is: is it "bababa"?
t = TubeTract(seed=1)
shut, cycle, levels = (AH[0], AH[1], 0.0, 0.0), [], []
t.say(shut, ms=80, voiced=0.3)
for k in range(6):
    a = t.say(AH, ms=200, move=0.35)  # the mouth opens
    c = t.say(shut, ms=130, move=0.6)  # and closes; the voice goes on behind the lips
    levels.append((db(a[int(0.08 * RATE):]), db(c[int(0.09 * RATE):]), db(a[: int(0.02 * RATE)])))
    cycle += [a, c]
y = np.concatenate(cycle)
save("tube_bababa", y)
o, c, r = np.mean(levels, 0)
print(f"lips closing and opening on 'ah', three times a second: open {o:.0f} dB, closed {c:.0f} dB (a fall of {o - c:.0f} dB), the first 20 ms after release {r:.0f} dB")

# the same with the soft palate open while the lips are shut: is it "mamama"?
t = TubeTract(seed=2)
cycle, hum = [], []
for k in range(6):
    m = t.say((AH[0], AH[1], 0.0, 1.0), ms=150, move=0.5)
    a = t.say(AH, ms=200, move=0.35)
    hum.append(db(m[int(0.09 * RATE):]))
    cycle += [m, a]
save("tube_mamama", np.concatenate(cycle))
print(f"the same with the nose open while the lips are shut: the hum is at {np.mean(hum):.0f} dB (lips shut and nose shut: {c:.0f} dB)")

# the lips nearly shut with breath only: does a narrow place hiss?
t = TubeTract(seed=3)
h = t.say((0.5, 0.0, 0.12, 0.0), ms=300, voiced=0.0)
w = t.say((0.5, 0.0, 1.0, 0.0), ms=300, voiced=0.0)
print(f"breath only: through nearly shut lips {db(h[2000:]):.0f} dB, through an open mouth {db(w[2000:]):.0f} dB")
print("sounds written: out/tmp/tube_vowels_ah_ee_oo.wav, tube_bababa.wav, tube_mamama.wav, old_vowels_ah_ee_oo.wav")
