"""How well the two virtual ears' level difference tells a sound's side in STARSS23's real rooms, with and without the
precedence effect's onsets (2026-12-03 03:26; docs/EXPERIMENT_ORIENTING.md). The head faces the front (yaw 0); per 50 ms
step, the mean over bands of the ears' level difference against the sine of the labelled azimuth of the sounding
events (labels only to measure): over steps with one event of any class, with one speech event, with any events (the
mean sine of all), each at every step and at onsets only (the level a nat above its half-second mean, as
experiments/orient_starss.py PRECEDENCE).

    N=20 python experiments/orient_cue.py
"""
import csv, glob, os, sys
import numpy as np
sys.path.insert(0, os.getcwd())
import experiments.orient_starss as S  # noqa: E402

N = int(os.environ.get("N", 20))
stems = sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(S.D, "foa_dev", "**", "*.wav"), recursive=True))
rng = np.random.default_rng(0)
stems = [stems[i] for i in rng.permutation(len(stems))][:N]
rows = []  # (ild, level, onset, n_events, sine mean, speech-only)
for st in stems:
    X, sr = S.foa(glob.glob(os.path.join(S.D, "foa_dev", "**", st + ".wav"), recursive=True)[0])
    ev = {}
    for r in csv.reader(open(glob.glob(os.path.join(S.D, "metadata_dev", "**", st + ".csv"), recursive=True)[0])):
        ev.setdefault(int(r[0]), []).append((int(r[1]), float(r[3])))
    m, left = None, 0
    for t in range(len(X) // int(sr * S.DT)):
        ild, lv = S.ears(X, sr, t, 0.0)
        if ild is None:
            break
        m = lv if m is None else m
        on = lv > m + 1.0
        m += 0.1 * (lv - m)
        left = 2 if on else max(left - 1, 0)
        e = ev.get(int(t * S.DT * 10), [])
        if e:
            rows.append((float(ild.mean()), lv, left > 0, len(e), float(np.mean([np.sin(np.radians(a)) for _, a in e])), all(c in (0, 1) for c, _ in e)))
R = np.array(rows, dtype=float)
ild, onset, n, sine, speech = R[:, 0], R[:, 2] > 0, R[:, 3], R[:, 4], R[:, 5] > 0
print(f"{len(stems)} recordings, {len(R)} steps with labelled events")
for name, sel in (("one event, any class", n == 1), ("one event, speech", (n == 1) & speech), ("any events", n >= 1)):
    for when, w in (("every step", sel), ("onsets only", sel & onset)):
        if w.sum() > 20:
            print(f"{name:22s} {when:12s} steps {int(w.sum()):6d}  r = {np.corrcoef(ild[w], sine[w])[0, 1]:.2f}")
