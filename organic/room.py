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
