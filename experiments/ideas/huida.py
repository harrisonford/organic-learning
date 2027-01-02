"""H22: does the lopsided flight from a thing fade when a state adds common drive? (What the plasticity line saw in its L149 and could not explain.)
Bench with spikes, no robot, nothing learns. A "thing" is a fifth of the KCg-d of one side, drawn by lot, at 100 Hz (as in gemelas.py). It shows alone and with one thing more
switched on: the alert state (pC1d, pC1e), its sisters (pC1a, pC1c), hunger (CL210), all at 100 Hz, or the eye of the thing's side (LC10a) at 50 and at 120 Hz.
The flight is what the Fable line's cords ask with the thing minus what they ask without it, counted away from the thing.
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.   huida.py CORD.npz [CORD.npz ...] [draws] [save=FILE | load=FILE]"""
import sys

import numpy as np

ARG = {a.split("=")[0]: a.split("=")[1] for a in sys.argv[1:] if "=" in a}
CORDS = [a for a in sys.argv[1:] if a.endswith(".npz") and "=" not in a]
N = next((int(a) for a in sys.argv[1:] if a.isdigit()), 3)
STATES, EYES, WATCH = ("nothing", "alert", "sisters", "hunger"), (50., 120.), ("MBON32", "MBON35", "MBON27", "DNa02")


def measure():
    from recorte import WAY, fire
    from experiments.lazo.brain import Fly, Spikes
    fly = Fly()
    m, dn, sign = fly.graph(), np.load(CORDS[0])["dn"], fly.sign()
    m.data = m.data.astype("f4")
    cord = lambda s: s.sum(0) if s.ndim == 3 else s
    pull = np.stack([WAY @ cord(np.maximum(np.load(p)["s"], 0)) * sign[dn] / 100 for p in CORDS])        # cord x output cell
    both = lambda *names: np.concatenate([fly.pick(n) for n in names]).astype(int)
    group = dict(nothing=np.zeros(0, int), alert=both("pC1d", "pC1e"), sisters=both("pC1a", "pC1c"), hunger=both("CL210"))
    kc, eye = {s: fly.pick("KCg-d", s) for s in ("left", "right")}, {s: fly.pick("LC10a", s) for s in ("left", "right")}
    sets = lambda *a: (np.concatenate([c for c, _ in a]).astype(int), np.concatenate([np.full(len(c), hz) for c, hz in a]).astype("f4"))
    whole, t, seen = Spikes(m), [], []
    for k in range(N):
        rng = np.random.default_rng(901 + k)
        thing = {s: rng.permutation(kc[s])[:round(len(kc[s]) / 5)] for s in ("left", "right")}
        drives = []
        for name in STATES:                                                                             # alone, with the thing on the left, with it on the right
            drives += [sets((group[name], 100.)), sets((group[name], 100.), (thing["left"], 100.)), sets((group[name], 100.), (thing["right"], 100.))]
        for hz in EYES:                                                                                 # the eye of each side alone, then with the thing of that side
            drives += [sets((eye["left"], hz)), sets((eye["right"], hz)), sets((eye["left"], hz), (thing["left"], 100.)), sets((eye["right"], hz), (thing["right"], 100.))]
        r = fire(whole, drives, first=7001 + 1000 * k)                                                  # cell x drive
        t.append(pull @ r[dn])                                                                          # cord x drive
        seen.append([[r[fly.pick(n, s)].mean(0) for s in ("left", "right")] for n in WATCH])            # type x side x drive
    return dict(t=np.array(t), seen=np.array(seen), cells=[len(v) for v in group.values()] + [len(eye["left"]), len(eye["right"])])


def report(z):
    t, seen = z["t"], z["seen"]                                                                         # draw x cord x drive | draw x type x side x drive
    med = lambda x: np.median(x, 1)                                                                     # over cords: one value a draw
    row = lambda v, f="+.2f": " ".join(format(float(x), f) for x in v)
    flights = {}
    for i, name in enumerate(STATES):
        a = 3 * i
        flights[name] = (-(med(t[:, :, a + 1]) - med(t[:, :, a])), med(t[:, :, a + 2]) - med(t[:, :, a]), a + 1, a + 2, med(t[:, :, a]))
    for j, hz in enumerate(EYES):
        a = 3 * len(STATES) + 4 * j
        flights[f"eye {hz:.0f} Hz"] = (-(med(t[:, :, a + 2]) - med(t[:, :, a])), med(t[:, :, a + 3]) - med(t[:, :, a + 1]), a + 2, a + 3, (med(t[:, :, a]) + med(t[:, :, a + 1])) / 2)
    print(f"{len(t)} draws, {t.shape[1]} cords; cells: alert {z['cells'][1]}, sisters {z['cells'][2]}, hunger {z['cells'][3]}, eye {z['cells'][4]} and {z['cells'][5]}. Flight = what the cords ask with the thing minus without it, away from the thing")
    base = flights["nothing"]
    for name, (fl, fr, il, ir, alone) in flights.items():
        s = seen.mean(0)
        print(f"   {name:11} alone asks {alone.mean():+.2f} | flight from the left {fl.mean():+.2f} [{row(fl)}], from the right {fr.mean():+.2f} [{row(fr)}]; right over left x{fr.mean() / fl.mean():.2f}; "
              f"right over its value with nothing {fr.mean() / base[1].mean():.2f}, left {fl.mean() / base[0].mean():.2f} | "
              + "; ".join(f"{n} L {s[k, 0, il]:.0f} R {s[k, 1, ir]:.0f}" for k, n in enumerate(WATCH[:3])) + f" Hz with the thing on its side; DNa02 with the thing on the right L {s[3, 0, ir]:.0f} R {s[3, 1, ir]:.0f}")
    part = [flights[n][1].mean() / base[1].mean() for n in STATES[1:]]
    ratio = [flights[n][1].mean() / flights[n][0].mean() for n in STATES[1:]]
    eye = flights["eye 120 Hz"][1].mean() / flights["eye 50 Hz"][1].mean()
    print(f"1. flight from the right under each state over its value with nothing: {row(part, '.2f')} -> under 0.5 in {sum(p < .5 for p in part)} of 3 (predicted two or more)")
    print(f"2. right over left under each state: {row(ratio, '.2f')} -> under 2 in {sum(abs(x) < 2 for x in ratio)} of 3 (predicted two or more); with nothing x{base[1].mean() / base[0].mean():.2f}")
    print(f"3. with the eye on, flight from the right at 120 Hz over at 50 Hz: {eye:.2f} (predicted under 0.67)")
    print(f"what kills the reading: flight from the right over 0.8 of its value with nothing under all three states -> {'met' if all(p > .8 for p in part) else 'not met'}")


if __name__ == "__main__":
    if "load" in ARG:
        report(np.load(ARG["load"]))
    else:
        z = measure()
        if "save" in ARG:
            np.savez(ARG["save"], **z)
        report(z)
