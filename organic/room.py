"""The ear's adaptation to the room (2026-12-01 20:15; docs/LIVE.md, the page-like exam: the page's hearing halves the
typing, 0.22 to 0.12 for strangers' words and 0.33 to 0.13 for the raising voices'; ROADMAP.md near 3).

In a room every sound goes on after it ends: the walls give it back, fading by 60 dB in the room's reverberation time
(RT60; a living room about 0.4-0.6 s). Hearing adapts to that. Neurons of the auditory cortex are inhibited by sound
energy further into the past in a more reverberant room, with no change to their excitation, as a model trained to
recover the dry sound from the reverberant one predicts (Ivanov et al. 2022, eLife 11:e75090); synaptic depression with
gain normalisation gives the cortex's robustness to noise and reverberation (Mesgarani et al. 2014, PNAS 111:6792); and
listeners understand speech better in a room after hearing it for a while (Brandewie & Zahorik 2010, JASA 128:291).

Here, on the cochlea's bands (organic/cochlea.py: band power to the 0.3), two things, both from what is heard:
- **the room, learned**: how fast sound energy falls when a sound stops. In each stretch where the whole band power falls
  frame after frame for 50 ms or more, the slope of its log is a decay rate; the room is the fast end of them (a running
  90th percentile: speech fades slowly by itself often, but no sound can fade faster than the room gives it back; the
  first try, the slow end, learned a 0.5 s room from dry speech). In close recordings (the childhood's) sounds can stop
  at once, the rate is high, and the inhibition below is nearly nothing, so what the ear learned on is not changed;
- **a delayed inhibition by it**: each band's power less what the room is giving back of the power DELAY ago (that power
  times the room's fall over DELAY), never below a floor of the band's own power (late reverberation taken off, as in
  Lebart, Boucher & Denbigh 2001, which is the same arithmetic as the cortex's delayed inhibition).
Mine: DELAY 50 ms, the 90th percentile, the floor 0.1, the quantile's pace.
"""
import numpy as np

EXP = 0.3  # the cochlea's compression (organic/cochlea.py)
DT = 0.01


class RoomAdapt:
    def __init__(self, bands=64, delay=0.05, floor=0.1, q=0.9, start_rate=100.0, learn=True):
        self.d, self.learn = int(round(delay / DT)), learn
        self.floor, self.q = floor, q
        self.rate = start_rate  # power decay, nepers a second (60 dB in RT60: 13.8 / RT60); dry at first
        self.past = np.zeros((self.d, bands), np.float32)
        self.k, self.fall, self.prev = 0, [], None

    def rt60(self):
        return float(np.log(1e6) / max(self.rate, 1e-3))

    def __call__(self, rows):
        out = []
        for r in rows:
            p = np.maximum(np.asarray(r, np.float32), 0) ** (1 / EXP)
            tot = float(np.log(p.sum() + 1e-9))
            # the room: stretches of falling energy
            if self.prev is not None and tot < self.prev - 0.01:
                self.fall.append(tot)
            else:
                if self.learn and len(self.fall) >= 5 and self.fall[0] - self.fall[-1] > 1.0:
                    s = (self.fall[0] - self.fall[-1]) / (len(self.fall) * DT)
                    self.rate += 2.0 * ((self.q if s > self.rate else self.q - 1.0))
                    self.rate = max(self.rate, 2.0)
                self.fall = []
            self.prev = tot
            # the delayed inhibition
            old = self.past[self.k]
            late = old * np.float32(np.exp(-self.rate * self.d * DT))
            y = np.maximum(p - late, self.floor * p)
            self.past[self.k] = p
            self.k = (self.k + 1) % self.d
            out.append((y ** EXP).astype(np.float32))
        return out


class RoomHomeo:
    """(2026-12-01 20:50) The room's inhibition set by homeostasis instead of a decay estimate: the fast-end estimate of
    RoomAdapt learned rooms too small (the direct sound falls fast in any room), the slow end took dry speech for a room.
    Here the ear keeps how alike its bands are to themselves 50 ms before (a running correlation of each band's power now
    with its power DELAY ago, over the moments with sound), the one statistic a room changes most, and the inhibition's
    strength g moves until that likeness is back at what the ear is used to (`target`: what it was in the hearing it
    learned on). Neurons adapt their tuning to keep their input's statistics where they were (adaptation to stimulus
    statistics: Dean et al. 2005; homeostasis of the inputs' statistics: Turrigiano 2008), and the cortex's delayed
    inhibition grows with the room (Ivanov et al. 2022). In the hearing it learned on, g stays near 0 and nothing changes.
    Mine: DELAY 50 ms, the pace (about 5 s of sound), the floor 0.1.
    Measured (20:52, 150 words a room): it does not work as written. The likeness (of the bands' pattern now and 50 ms
    before, centred across bands) is about the same in every room (0.40-0.44; dry 0.437), so g wanders (0.35 dry, 0.01 at
    0.5 s). Kept as the record; not used."""

    def __init__(self, target, bands=64, delay=0.05, floor=0.1, tau=5.0, eta=0.02):
        self.target, self.d, self.floor = float(target), int(round(delay / DT)), floor
        self.k_avg, self.eta = DT / tau, eta
        self.past = np.zeros((self.d, bands), np.float32)
        self.k, self.g = 0, 0.0
        self.sxy, self.sxx, self.syy = 0.0, 1e-6, 1e-6
        self.level = None

    def likeness(self):
        return float(self.sxy / np.sqrt(self.sxx * self.syy))

    def __call__(self, rows):
        out = []
        for r in rows:
            p = np.maximum(np.asarray(r, np.float32), 0) ** (1 / EXP)
            old = self.past[self.k]
            y = np.maximum(p - self.g * old, self.floor * p)
            lv = float(np.log(p.sum() + 1e-9))
            self.level = lv if self.level is None else self.level + 0.001 * (lv - self.level)
            if lv > self.level + 1.0 and old.any():  # a moment with sound (above the running level)
                a, c = y - y.mean(), old - old.mean()
                k = self.k_avg
                self.sxy += k * (float(a @ c) - self.sxy)
                self.sxx += k * (float(a @ a) - self.sxx)
                self.syy += k * (float(c @ c) - self.syy)
                self.g = float(np.clip(self.g + self.eta * (self.likeness() - self.target), 0.0, 0.95))
            self.past[self.k] = p
            self.k = (self.k + 1) % self.d
            out.append((y ** EXP).astype(np.float32))
        return out

