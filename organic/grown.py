"""A layer of units whose wiring comes about by use (2026-11-28; docs/VISION.md 17:10 to 20:33; docs/RESEARCH_STRUCTURE.md).

What the bench (experiments/units_lab.py) arrived at for the ear's sound units, as one class:

- **Units are born by chance and become something by use.** No unit is claimed by the first input that arrives. A
  unit's links start at chance strengths; when it is active its links move towards what it sees of the input, the
  more the further it stands above the layer's inhibition, at a rate that falls with its own use.
- **A set answers, held by one inhibitory unit** that sums the layer's activity and holds every unit back by GAIN
  times its mean. Where that comes to rest is solved exactly (thirty half-steps towards it do not come to rest:
  VISION.md 19:29). With the default gain about three units of a thousand answer.
- **A busy unit is held back** in proportion to how far its use stands above the layer's average (HOMEO): the
  homeostasis of a cell's firing. Without it a couple of dozen units take everything (VISION.md 19:49).
- **Links are overproduced, pruned by relative use, and turned over.** A unit is born with BORN of the input's
  lines and keeps FAN of them: each time it takes part it loses its weakest links, at most a tenth at a time, down
  to its budget. Each time it takes part it also tries new links at chance places (TURN times its budget); a new
  link starts at nothing and learns at the unit's rate, so a young unit's new links can displace old ones and a
  mature unit's cannot. The turnover closes by what is learned (VISION.md 20:33): no clock, no threshold.

Not in it yet: a number of units that grows, novelty as a gate, a threshold that is each cell's own.

    layer = GrownLayer(1024, dim, seed)
    bag = layer.bag(S, learning=True)   # S: the inputs of one utterance (rows at unit length); the summed activity
"""
import numpy as np

unit = lambda X: X / (np.linalg.norm(X, axis=-1, keepdims=True) + 1e-8)  # noqa: E731


class GrownLayer:
    def __init__(self, n, dim, seed, fan=0.25, born=1.0, turn=0.25, gain=5000.0, homeo=0.3):
        self.r = np.random.default_rng(seed)
        self.fan, self.turn, self.gain, self.homeo = fan, turn, gain, homeo
        self.mask = self.r.random((n, dim)) < max(born, fan)
        self.W = unit((self.mask * self.r.random((n, dim))).astype(np.float32))
        self.budget, self.use = int(round(fan * dim)), np.zeros(n)
        self.formed = self.pruned = self.kept = 0
        self.share, self.residual = [], []  # observations: the share of the layer active; how far from rest

    def settle(self, Dr):
        """The activity where the inhibitory unit comes to rest: I = gain * mean(max(Dr - I, 0))."""
        g = self.gain / Dr.shape[1]
        S = -np.sort(-Dr, axis=1)  # each row's drives, the largest first
        I = g * np.cumsum(S, axis=1) / (1 + g * np.arange(1, Dr.shape[1] + 1))  # if the k most driven were active
        k = (S > I).sum(axis=1)  # the k most driven stay above it, for the largest k that holds
        rest = np.where(k > 0, I[np.arange(len(Dr)), np.maximum(k - 1, 0)], 0.0).astype(np.float32)
        A = np.maximum(Dr - rest[:, None], 0)
        self.residual.append(float(np.abs(rest - self.gain * A.mean(axis=1)).max()))
        return A

    def held_back(self):
        return self.homeo * (self.use / (self.use.mean() + 1e-8) - 1) if self.homeo else 0.0

    # what the prototypes' layer is asked for by code that reads either
    founded = property(lambda self: int((self.use > 0).sum()))
    U = property(lambda self: self.W)
    wins = property(lambda self: self.use)

    def bag(self, S, learning):
        """The summed activity for the inputs of one utterance."""
        out = np.zeros(len(self.W), np.float32)
        S = np.asarray(S, np.float32)
        if not len(S):
            return out
        if not learning:
            A = self.settle(S @ self.W.T - self.held_back())
            self.share.append(float((A > 0).mean()))
            return unit(A).sum(0)
        for s in S:  # one input at a time: what one teaches is there for the next
            act, w = self.one(s, True)
            out[act] += w
        return out

    # (2026-12-01 10:23; docs/RESEARCH_ATTENTION_CHANNELS.md candidate 2) an evidence floor, off unless `floor_k` is set:
    # each unit keeps the running mean and spread of its own drive; a winner of the competition stays active only if its
    # drive stands `floor_k` spreads above its own usual level. Noise, which drives every unit a little, then brings no
    # winner, nothing learns from it and nothing is recalled by it (a second, ignition-like threshold above sensory
    # competition: van Vugt et al. 2018). `floor_rate`: how fast the usual level follows (per input).
    floor_k, floor_rate = None, 0.01

    def one(self, s, learning):
        """One input: the units that answer and how much each (their activity at unit length). Learns if asked."""
        s = np.asarray(s, np.float32)
        D = self.W @ s - self.held_back()
        a = self.settle(D[None])[0]
        if self.floor_k is not None:
            if getattr(self, "dmu", None) is None or len(self.dmu) != len(D):
                self.dmu, self.dvar = D.astype(np.float64).copy(), np.full(len(D), float(np.var(D)) + 1e-6)
            weak = D <= self.dmu + self.floor_k * np.sqrt(self.dvar)
            a = np.where(weak, 0.0, a).astype(np.float32)
            self.dmu += self.floor_rate * (D - self.dmu)
            self.dvar += self.floor_rate * ((D - self.dmu) ** 2 - self.dvar)
        self.share.append(float((a > 0).mean()))
        act = np.nonzero(a > 0)[0]
        how = a[act] / (np.linalg.norm(a) + 1e-8)
        if not len(act) or not learning:
            return act, how
        g = a[act] / a[act].max()
        self.use[act] += g
        rate = (g / (1 + self.use[act] / 5))[:, None]
        added, fresh = np.zeros(len(act), int), {}
        if self.turn:  # new links at chance places, starting at nothing
            for j, i in enumerate(act):
                new = self.r.integers(0, len(s), int(self.turn * self.budget))
                new = new[~self.mask[i, new]]
                self.mask[i, new], self.W[i, new] = True, 0.0
                added[j], fresh[j] = len(new), new
                self.formed += len(new)
        W = self.W[act] + rate * (unit(s[None, :] * self.mask[act]) - self.W[act])
        for j, i in enumerate(act):  # the weakest links go: what was just added, and a tenth besides while over budget
            n = int(self.mask[i].sum())
            drop = min(n - self.budget, int(added[j]) + (n // 10 if n - added[j] > self.budget else 0))
            if drop > 0:
                links = np.nonzero(self.mask[i])[0]
                gone = links[np.argpartition(np.abs(W[j, links]), drop - 1)[:drop]]
                self.mask[i, gone], W[j, gone] = False, 0.0
                self.pruned += drop
                if added[j]:
                    self.kept += int(self.mask[i, fresh[j]].sum())
        self.W[act] = unit(W)
        if len(self.share) > 20000:  # observations kept short in a long life
            self.share, self.residual = self.share[-5000:], self.residual[-5000:]
        return act, how

    def state(self):
        """Observations, not targets."""
        u = np.sort(self.use)[::-1]
        L = self.mask.sum(1)
        return {"share active": float(np.median(self.share[-2000:])) if self.share else 0.0,
                "units carrying half of all activity": int(np.searchsorted(np.cumsum(u) / max(u.sum(), 1e-8), 0.5)) + 1,
                "never active": int((u == 0).sum()), "links a unit (median)": int(np.median(L)),
                "links formed": self.formed, "links pruned": self.pruned, "new links that outlived their pruning": self.kept,
                "furthest from rest": max(self.residual[-2000:]) if self.residual else 0.0}
