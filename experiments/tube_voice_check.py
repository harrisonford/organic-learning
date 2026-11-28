"""One breath in place of a sound a gesture (2026-11-28 16:18; docs/VISION.md 16:20): sounds for a person to compare.

The tube mouth (organic/vocal_tube.py) moved by hand through the same random shapes twice: as the page's brain uses
it now (a 200 ms sound for each gesture and nothing between), and with `voice`: one breath a call, the voice going
on while the muscles move from shape to shape, the pitch and loudness following the breath. A body's test: nothing
here is behaviour. Written to out/tmp/tube_*.wav.

    python experiments/tube_voice_check.py
"""
import os, sys, wave
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from organic.vocal_tube import RATE, TubeTract  # noqa: E402


def save(name, y):
    with wave.open(f"out/tmp/{name}.wav", "wb") as w:
        w.setnchannels(1), w.setsampwidth(2), w.setframerate(RATE)
        w.writeframes((np.clip(y / (np.abs(y).max() + 1e-9) * 0.7, -1, 1) * 32767).astype("<i2").tobytes())


def pitch(y):
    """The voice's pitch in a stretch of sound, by how far it must be shifted to lie on itself again."""
    y = y - y.mean()
    ac = np.correlate(y, y, "full")[len(y) - 1:]
    lo, hi = RATE // 600, RATE // 200
    return RATE / (lo + int(np.argmax(ac[lo:hi])))


rng = np.random.default_rng(5)
shapes = np.stack([rng.uniform(0, 1, 18), rng.uniform(0, 1, 18), np.clip(rng.uniform(-0.25, 1, 18), 0, 1), np.clip(rng.uniform(-1, 1, 18), 0, 1)], 1)
rest = np.zeros(int(0.9 * RATE), np.float32)
t, parts = TubeTract(seed=0), []
for c in range(6):  # as on the page now
    for g in shapes[3 * c: 3 * c + 3]:
        parts += [t.say(g, ms=200), np.zeros(int(0.3 * RATE), np.float32)]
    parts.append(rest)
old = np.concatenate(parts)
save("tube_page_as_now", old)
t, parts, calls = TubeTract(seed=0), [], []
for c in range(6):  # one breath a call
    call = [t.voice(500, target=g, breath=1.0 - 0.12 * k) for k, g in enumerate(shapes[3 * c: 3 * c + 3])] + [t.voice(250, breath=0.0)]
    calls.append(np.concatenate(call))
    parts += call + [rest[: int(0.65 * RATE)]]
new = np.concatenate(parts)
save("tube_one_breath", new)
quiet = lambda y: float((np.abs(y[: len(y) // 160 * 160]).reshape(-1, 160).mean(1) < 0.02 * np.abs(y).max()).mean())  # noqa: E731
first = calls[0]
print(f"inside a call, 10 ms frames with no sound: {quiet(old[: int(1.5 * RATE)]):.2f} as now, {quiet(first[: int(1.5 * RATE)]):.2f} on one breath")
print(f"pitch along the first call (each third): {pitch(first[2000:8000]):.0f}, {pitch(first[10000:16000]):.0f}, {pitch(first[18000:24000]):.0f} Hz")
for name, velum in (("bababa", 0.0), ("mamama", 1.0)):  # the lips cycling three times a second on one breath
    t, parts = TubeTract(seed=1), []
    for k in range(6):
        parts += [t.voice(165, target=(0.3, 0.0, 0.0, velum), breath=1.0 - 0.05 * k), t.voice(165, target=(0.3, 0.0, 1.0, 0.0), breath=1.0 - 0.05 * k)]
    save(f"tube_{name}_one_breath", np.concatenate(parts + [t.voice(300, breath=0.0)]))
print("written: out/tmp/tube_page_as_now.wav, tube_one_breath.wav, tube_bababa_one_breath.wav, tube_mamama_one_breath.wav")
