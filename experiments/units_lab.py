"""Designs of the sound-unit layer tried on the very same sound, in minutes (2026-11-28 18:06; docs/VISION.md 17:10,
17:33, 18:07; docs/RESEARCH_STRUCTURE.md).

A one-pass run of the born ear with DUMP (experiments/grounded_online_probe.py) writes out, caption by caption in
the order heard, the stretches the sound units are given (runs of two and of three), the held-out captions' as the
ear is at the end, and the photographs' codes. Here a layer reads them once in that order, a caption's bag of unit
activity is tied to its photograph by Hebb's rule exactly as in the probe (the bag less the running mean of the
bags, at unit length), and the held-out captions are read at the end: the caption among 1,000 for its photograph.

    DESIGN=proto     the units as they were: prototypes founded by the first stretches, one winner, a counter that
                     keeps every unit in use (the number to reproduce: the dump run's own)
    DESIGN=fly       units wired by chance and never learned, a set of them held active by one inhibitory unit
    DESIGN=shaped    the fly's wiring, shaped by use: each unit reads a chance part of the code (FAN of it) and the
                     links it has move towards what it is active for (the more it is driven above the layer's
                     inhibition, the more), its rate falling with its own use; a set of units answers; which units
                     win is not forced by a counter but tilted by each unit's own slowly wandering excitability
                     (EXC: its spread, in spreads of the layer's drive)

Printed beside the score, for a layer that learns: how the units are used (the share of the layer active for a
stretch; how many units carry half of all activity; how many were never active), observations and not targets.

    DUMP=out/bench/stretches_top2_s0 DESIGN=shaped python experiments/units_lab.py
"""
import os, sys, time
import numpy as np

DUMP, DESIGN, SEED = os.environ.get("DUMP", "out/bench/stretches_top2_s0"), os.environ.get("DESIGN", "proto"), int(os.environ.get("SEED", 0))
K23, FAN, GAIN, EXC = int(os.environ.get("K23", 1024)), float(os.environ.get("FAN", 1 / 23)), float(os.environ.get("GAIN", 48)), float(os.environ.get("EXC", 0.3))
MAXU = int(os.environ.get("MAXU", 0))
# (2026-11-28 19:17) HOMEO: how strongly a unit that has been more active than the layer's average is held back (its
# threshold rises with its own activity: the homeostasis of a cell's firing rate; 0.3 is what the prototypes' counter
# used, 0: none). EXCUP: how much taking part raises a unit's excitability (0: it only wanders).
HOMEO, EXCUP = float(os.environ.get("HOMEO", 0)), float(os.environ.get("EXCUP", 0.1))
# (2026-11-28 20:05) Links that form and are pruned (docs/VISION.md 20:05; docs/RESEARCH_STRUCTURE.md, mechanisms 1 and 3).
# A unit keeps FAN of the code's lines as links. BORN: the share it is born with (more than FAN: overproduced, then
# pruned by use down to FAN, at most a tenth of its links each time it takes part). TURN: each time it takes part it
# also tries new links at chance places (TURN times its budget of them); a new link starts at nothing and learns by
# the unit's own rate, so a young unit's new links can displace old ones and a mature unit's cannot: the turnover
# closes by itself as the unit settles. What goes is always the unit's weakest links: pruning by relative use.
BORN, TURN = float(os.environ.get("BORN", 0)), float(os.environ.get("TURN", 0))
# (2026-11-28 21:35) OWN=<step>: the homeostasis is each cell's own (docs/RESEARCH_BIO_AI.md 3(c); the rule of Lazar,
# Pipa & Triesch 2009): a threshold that rises by OWN times (the cell's activity less its target rate TARGET) at every
# stretch, in place of the count against the layer's average (HOMEO). A cell that has been active more than its
# target becomes harder to drive, one that has been idle easier, each by its own history alone.
OWN, TARGET = float(os.environ.get("OWN", 0)), float(os.environ.get("TARGET", 0.003))
# (2026-11-28 21:55) TSPREAD=<sigma>: each cell's target rate is its own, log-normally spread about TARGET (cortical
# rates span a thousandfold and each cell returns to its own: docs/RESEARCH_HOMEOSTASIS.md A). 0: one target for all.
TSPREAD = float(os.environ.get("TSPREAD", 0))
unit = lambda X: X / (np.linalg.norm(X, axis=-1, keepdims=True) + 1e-8)  # noqa: E731
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731

z = np.load(os.path.join(DUMP, "index.npz"))
n, LIFE, (DP, DT) = z["n"], int(z["life"]), z["dims"]
V_life, V_test = z["V_life"].astype(np.float32), z["V_test"].astype(np.float32)
Pm = np.memmap(os.path.join(DUMP, "pairs.f16"), np.float16, "r").reshape(-1, DP)
Tm = np.memmap(os.path.join(DUMP, "triples.f16"), np.float16, "r").reshape(-1, DT)
offP, offT = np.concatenate([[0], np.cumsum(n[:, 0])]), np.concatenate([[0], np.cumsum(n[:, 1])])
stretches = lambda c: (np.asarray(Pm[offP[c]: offP[c + 1]], np.float32), np.asarray(Tm[offT[c]: offT[c + 1]], np.float32))  # noqa: E731


class Proto:
    """As the probe's Kinds."""

    def __init__(self, k, dim, seed):
        self.U, self.wins, self.founded = np.zeros((k, dim), np.float32), np.zeros(k), 0

    def bag(self, S, learning):
        out = np.zeros(len(self.U), np.float32)
        if not len(S):
            return out
        if not learning:
            np.add.at(out, np.argmax(self.U[: self.founded] @ S.T, axis=0), 1)
            return out
        for s in S:
            if self.founded < len(self.U):
                self.U[self.founded], self.wins[self.founded] = s, 1
                c, self.founded = self.founded, self.founded + 1
            else:
                c = int(np.argmax(self.U @ s - 0.3 * (self.wins / (self.wins.mean() + 1e-8) - 1)))
                self.wins[c] += 1
                w = self.U[c] + (1.0 / (1 + self.wins[c] / 5)) * (s - self.U[c])
                self.U[c] = w / (np.linalg.norm(w) + 1e-8)
            out[c] += 1
        return out

    def used(self):
        return self.wins


class Fly:
    """Chance wiring, one inhibitory unit; nothing learns. With SHAPED: the links a unit has move towards what it is
    active for."""

    def __init__(self, k, dim, seed, shaped=False):
        self.r = np.random.default_rng(seed)
        self.mask = self.r.random((k, dim)) < (BORN or FAN)
        self.budget, self.formed, self.pruned = int(round(FAN * dim)), 0, 0
        # a link that exists has a strength of its own, by chance (2026-11-28 18:54: with every link alike, a unit that
        # read the whole code was the same as every other)
        self.W = (self.mask * self.r.random(self.mask.shape)).astype(np.float32)
        self.W /= np.linalg.norm(self.W, axis=1, keepdims=True)
        self.shaped, self.use, self.share = shaped, np.zeros(k), []
        self.T = np.zeros(k, np.float32)  # each unit's own threshold (OWN)
        self.target = (TARGET * np.exp(TSPREAD * self.r.standard_normal(k) - TSPREAD ** 2 / 2)).astype(np.float32) if TSPREAD else TARGET
        self.exc = np.zeros(k, np.float32)  # each unit's own excitability: wanders slowly, a little up when it has taken part

    def settle(self, Dr):
        """Where one inhibitory unit that sums the layer's activity and holds it back by GAIN times its mean comes to
        rest: I = GAIN * mean(max(Dr - I, 0)), solved exactly (2026-11-28 19:29). The loop used until then (thirty
        half-steps towards it) only comes to rest while GAIN times the share of the layer active stays under about
        three; on this sound it swung and ended anywhere at every gain tried (48, 400, 3,000), so every
        reading taken before this time is void (docs/VISION.md 19:29). SETTLE=loop: the old loop."""
        if os.environ.get("SETTLE") == "loop":
            I = np.zeros((len(Dr), 1), np.float32)
            for _ in range(30):
                A = np.maximum(Dr - I, 0)
                I = 0.5 * I + 0.5 * GAIN * A.mean(axis=1, keepdims=True)
            return np.maximum(Dr - I, 0)
        g = GAIN / Dr.shape[1]
        S = -np.sort(-Dr, axis=1)  # each row's drives, the largest first
        I = g * np.cumsum(S, axis=1) / (1 + g * np.arange(1, Dr.shape[1] + 1))  # the inhibition if the k most driven were active
        k = (S > I).sum(axis=1)  # the units that stay above it: the k most driven, for the largest k that holds
        rest = np.where(k > 0, I[np.arange(len(Dr)), np.maximum(k - 1, 0)], 0.0).astype(np.float32)
        return np.maximum(Dr - rest[:, None], 0)

    def bag(self, S, learning):
        out = np.zeros(len(self.W), np.float32)
        if not len(S):
            return out
        if not (self.shaped and learning):
            A = self.settle(S @ self.W.T - self.T)
            self.share.append(float((A > 0).mean()))
            return unit(A).sum(0)
        for s in S:  # one stretch at a time: what a stretch teaches is there for the next
            d = self.W @ s
            sd = float(d.std()) + 1e-8
            a = self.settle((d + EXC * sd * self.exc - self.T - HOMEO * (self.use / (self.use.mean() + 1e-8) - 1))[None])[0]
            if OWN:
                self.T += OWN * (a / (a.max() + 1e-8) - self.target)
            self.share.append(float((a > 0).mean()))
            act = np.nonzero(a > 0)[0]
            if len(act):
                g = a[act] / a[act].max()  # the more a unit is driven above the inhibition, the more it learns
                self.use[act] += g
                rate = (g / (1 + self.use[act] / 5))[:, None]
                added = np.zeros(len(act), int)
                if TURN:  # new links at chance places, starting at nothing
                    for j, i in enumerate(act):
                        new = self.r.integers(0, len(s), int(TURN * self.budget))
                        new = new[~self.mask[i, new]]
                        self.mask[i, new], self.W[i, new] = True, 0.0
                        self.formed += len(new)
                        added[j] = len(new)
                        self.fresh = getattr(self, "fresh", {})
                        self.fresh[int(i)] = new
                # a unit moves towards what it sees of the stretch, at unit length (2026-11-28 20:05: until now towards
                # the part it sees at that part's own small length, which made a unit that reads little learn slowly)
                W = self.W[act] + rate * (unit(s[None, :] * self.mask[act]) - self.W[act])
                if TURN or BORN:  # the weakest links go: down to the budget, at most a tenth of a unit's links at a time
                    for j, i in enumerate(act):
                        n = int(self.mask[i].sum())
                        # (2026-11-28 20:15) down to the budget: what was just added, and while the unit is over its
                        # budget a tenth of its links besides (before, a unit born with too many that also tried new
                        # links stopped losing them at about twice its budget: the run "both" of 20:14 is not at budget)
                        drop = min(n - self.budget, int(added[j]) + (n // 10 if n - added[j] > self.budget else 0))
                        if drop > 0:
                            links = np.nonzero(self.mask[i])[0]
                            out_ = links[np.argpartition(np.abs(W[j, links]), drop - 1)[:drop]]
                            self.mask[i, out_], W[j, out_] = False, 0.0
                            self.pruned += drop
                            if added[j]:  # how many of the links just tried outlived this pruning
                                self.kept = getattr(self, "kept", 0) + int(self.mask[i, self.fresh[int(i)]].sum())
                self.W[act] = W / (np.linalg.norm(W, axis=1, keepdims=True) + 1e-8)
                self.exc[act] += EXCUP * g  # taking part leaves a unit a little readier (it fades below)
            self.exc += -0.01 * self.exc + 0.05 * self.r.standard_normal(len(self.exc)).astype(np.float32)  # and it wanders
            out += a / (np.linalg.norm(a) + 1e-8)
        return out

    def used(self):
        return self.use


make = {"proto": lambda k, d, s: Proto(k, d, s), "fly": lambda k, d, s: Fly(k, d, s), "shaped": lambda k, d, s: Fly(k, d, s, shaped=True)}[DESIGN]
pairs, triples = make(K23, int(DP), SEED), make(K23, int(DT), SEED + 1)
say(f"{DESIGN}: {K23} + {K23} units; {LIFE} captions of the life, {len(n) - LIFE} held out" + (f"; each unit reads {FAN:.3f} of the code" if DESIGN != "proto" else ""))
rec = lambda r: " ".join(f"R@{k} {np.mean(r < k):.3f}" for k in (1, 5, 10))  # noqa: E731


def bag(c, learning):
    P, T = stretches(c)
    return np.concatenate([pairs.bag(P, learning), triples.bag(T, learning)])


def read(name):
    Bt = np.stack([bag(c, False) for c in range(LIFE, len(n))])
    S = unit(unit(Bt - mean) @ M) @ V_test.T
    r = (S > np.diag(S)[None, :]).sum(0)
    say(f"{name}: photograph -> its caption among {len(Bt)}: {rec(r)}; median rank {np.median(r) + 1:.0f}")


M, mean, seen = np.zeros((2 * K23, V_life.shape[1]), np.float32), np.zeros(2 * K23, np.float32), [0, 0]
last = min(LIFE, MAXU or LIFE)
for c in range(last):
    b = bag(c, True)
    mean += (b - mean) / (c + 1)
    M += unit(b - mean)[:, None] * V_life[c][None, :]
    if c + 1 in (250, 1000, 2500, 5000, 7500) or c + 1 == last:
        read(f"after {c + 1} captions")
        if DESIGN != "proto":
            u = np.sort(np.concatenate([pairs.used(), triples.used()]))[::-1]
            share = np.median(pairs.share[-2000:])
            msg = f"   the share of the layer active for a stretch: {share:.3f}"
            if u.sum() > 0:
                msg += f"; units carrying half of all activity: {int(np.searchsorted(np.cumsum(u) / u.sum(), 0.5)) + 1} of {len(u)}; never active: {int((u == 0).sum())}"
            say(msg)
            if OWN:
                T = np.concatenate([pairs.T, triples.T])
                say(f"   the cells' own thresholds: from {T.min():.3f} to {T.max():.3f}, quartiles {np.percentile(T, 25):.3f} / {np.median(T):.3f} / {np.percentile(T, 75):.3f}")
            if TURN or BORN:
                L = np.concatenate([pairs.mask.sum(1), triples.mask.sum(1)])
                f, k = pairs.formed + triples.formed, getattr(pairs, "kept", 0) + getattr(triples, "kept", 0)
                say(f"   links a unit: median {int(np.median(L))} (from {int(L.min())} to {int(L.max())}) of {int(DP)} and {int(DT)} lines; formed so far {f}, pruned {pairs.pruned + triples.pruned}"
                    + (f"; of the links tried since the last reading, {(k - seen[1]) / max(f - seen[0], 1):.3f} outlived the pruning that followed" if TURN else ""))
                seen[:] = [f, k]
