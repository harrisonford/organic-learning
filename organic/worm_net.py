"""The worm's wiring where the eye's map stands (2026-12-12; docs/RESEARCH_CONNECTOME.md sections 4 to 7; Kris: start
stage 1 from the mapped brain of C. elegans, apply local rules, and set it against our baseline).

The 280 neurons of the adult hermaphrodite outside the pharynx (Cook et al. 2019), wired as mapped: a chemical
connection's strength is the map's count times one number, its sign the predicted one (Fenyves et al. 2020, joined
by experiments/connectome_sign_worm.py); a gap junction pulls two cells' activities together by its count times a
second number. Rate cells with a time constant, as the head's own.

Given, and said in full:
- *Senses in.* What the camera sees to stand out, gathered into six sectors round the gaze (dorsal left, dorsal
  right, left, right, ventral left, ventral right; a sector's drive grows with how far out the thing stands), drives
  the nose's neurons of each sector (IL1 and IL2, six-fold; OLQ, CEP and URY, four-fold, a lateral sector driving the
  dorsal and ventral cell of its side at half). Which ear is louder drives the left or the right of the amphid
  neurons the worm steers toward a source by (ASE, AWC, AWA), against the ears' own usual difference.
- *Command out.* Every neuron that reaches a muscle of the head drives the eye's command through those synapses:
  right quadrants against left for the turn, dorsal against ventral for the tilt, each counted with its sign.
- *Three numbers, none from a score.* The chemical scale puts the wiring's largest eigenvalue at 0.9 (activity
  neither dies at once nor runs away); the gap scale makes the strongest cell's coupling 0.5; the read-out's scale
  makes the born commands, one sector driven at a time, as large on average as the born map's (a third of the turn
  to 30 degrees). The same three criteria for every wiring compared.

Learned (version a): the synapses onto the read-out. After an eye movement the network called, when the eye is at
rest and something seen stands out, what is left between the gaze and that thing, written as the command that would
close it, is added to each read-out synapse in proportion to its cell's activity when the movement was launched (the
rule of the head's reflex: what the movement left undone teaches the synapses that were active). The rate is the
map's (0.05). This is not the map's own rule, which needs sites with places.

Controls (`wiring`): "none" (the cells with no connection between them: only the nose cells that themselves reach a
muscle carry anything to the read-out), "rewired" (chemical and gap connections swapped in pairs so that every cell keeps its numbers
of connections in and out; strengths and signs travel with the sending cell's connection), "random" (the same
numbers of connections, strengths and signs between cells drawn at random). Senses and read-out stay on the same
named cells.
"""
import json

import numpy as np

SECTORS = ("DL", "DR", "L", "R", "VL", "VR")
SIX = ("IL1", "IL2")
FOUR = ("OLQ", "CEP", "URY")
AMPHID = ("ASE", "AWC", "AWA")


class WormNet:
    def __init__(self, base, seed=0, wiring="worm", dt=0.05, tau=0.1, born_cmd=0.33 * 30.0, t_ref=0.3, rate=0.05, learn_inside=False, readout="reach"):
        d = json.load(open(base + ".json"))
        z, s = np.load(base + ".npz"), np.load(base + "_sign.npz")
        nodes, kind = d["nodes"], d["kind"]
        ix = {n: i for i, n in enumerate(nodes)}
        neur = [i for i, k in enumerate(kind) if k in ("sensory", "inter", "motor")]
        self.names = [nodes[i] for i in neur]
        self.n, self.dt, self.tau, self.rate, self.t_ref, self.wiring = len(neur), dt, tau, rate, t_ref, wiring
        loc = {n: i for i, n in enumerate(self.names)}
        rng = np.random.default_rng(10_000 + seed)
        chem = (z["chem"] * s["sign"])[np.ix_(neur, neur)].T.astype(np.float64)  # [to, from], signed counts
        gap = z["gap"][np.ix_(neur, neur)].astype(np.float64)
        gap = np.maximum(gap, gap.T)
        np.fill_diagonal(chem, 0.0)
        np.fill_diagonal(gap, 0.0)
        if wiring == "rewired":
            chem, gap = self._rewire(chem, rng), self._rewire_sym(gap, rng)
        elif wiring == "random":
            chem, gap = self._random(chem, rng), self._random_sym(gap, rng)
        elif wiring == "none":  # (2026-12-13) no connection between the cells: only what a sensed cell itself sends to the read-out
            chem, gap = np.zeros_like(chem), np.zeros_like(gap)
        elif wiring != "worm":
            raise ValueError(wiring)
        rad = float(np.max(np.abs(np.linalg.eigvals(chem)))) if wiring != "none" else 1.0
        gmax = float(gap.sum(1).max()) if wiring != "none" else 1.0
        self.W = (0.9 / rad * chem).astype(np.float32)
        self.G = (0.5 / gmax * gap).astype(np.float32)
        self.Gd = self.G.sum(1)
        self.scales = {"chem": 0.9 / rad, "gap": 0.5 / gmax}
        # senses in
        self.sense_in = np.zeros((6, self.n), np.float32)
        side = {"DL": "L", "DR": "R", "VL": "L", "VR": "R"}
        for q, sec in enumerate(SECTORS):
            for c in SIX:
                if c + sec in loc:
                    self.sense_in[q, loc[c + sec]] = 1.0
            for c in FOUR:
                if sec in ("L", "R"):
                    for dv in ("D", "V"):
                        if c + dv + sec in loc:
                            self.sense_in[q, loc[c + dv + sec]] = 0.5
                elif c + sec in loc:
                    self.sense_in[q, loc[c + sec]] = 1.0
        self.ear_in = np.zeros((2, self.n), np.float32)  # left louder, right louder
        for k, lr in enumerate("LR"):
            for c in AMPHID:
                if c + lr in loc:
                    self.ear_in[k, loc[c + lr]] = 1.0
        # command out: synapses onto the head's muscles, by quadrant
        mus = {"DL": [], "DR": [], "VL": [], "VR": []}
        for m, i in ix.items():
            if len(m) == 5 and m[:3] in ("MDL", "MDR", "MVL", "MVR") and m[3:].isdigit() and int(m[3:]) <= 8:
                mus[m[1:3]].append(i)
        onto = {q: (z["chem"] * s["sign"])[np.ix_(neur, v)].sum(1) for q, v in mus.items()}
        R = np.stack([onto["DR"] + onto["VR"] - onto["DL"] - onto["VL"], onto["DL"] + onto["DR"] - onto["VL"] - onto["VR"]]).astype(np.float64)
        self.R_cells = int((np.abs(R).sum(0) > 0).sum())
        # (2026-12-13) which cells' synapses onto the read-out the lesson may change. "reach": only the cells that
        # reach a muscle of the head in the map (a lesson changes a synapse that is there; it does not make one).
        # "all": every cell, as the first twelve lives ran without my saying so (found when the control with no
        # connections showed its ear cells with a learned command): a read-out free to take from any cell.
        self.readout = readout
        self.out_mask = (np.abs(R).sum(0) > 0) if readout == "reach" else np.ones(self.n, bool)
        self.out = R.astype(np.float32)
        self.r = np.zeros(self.n, np.float32)
        self.ild, self.ild_usual, self.pending, self.lessons, self.launches = None, None, None, 0, 0
        self.learn_inside = learn_inside
        # the read-out's scale: the born commands, one sector driven at a time, as large on average as the born map's
        sizes = []
        for q in range(6):
            r = self._settle(self.sense_in[q])
            sizes.append(float(np.hypot(*(self.out @ r))))
        k = (born_cmd / (60.0 * t_ref)) / (np.mean(sizes) + 1e-12)
        self.out *= np.float32(k)
        self.scales["out"] = float(k)
        self.born = {SECTORS[q]: [round(float(x) * 60.0 * t_ref, 1) for x in self.out @ self._settle(self.sense_in[q])] for q in range(6)}
        self.born.update({"left ear": [round(float(x) * 60.0 * t_ref, 1) for x in self.out @ self._settle(self.ear_in[0])],
                          "right ear": [round(float(x) * 60.0 * t_ref, 1) for x in self.out @ self._settle(self.ear_in[1])]})

    # ---- the wirings compared
    @staticmethod
    def _rewire(M, rng, rounds=10):
        to, fr = np.nonzero(M)
        w = M[to, fr].copy()
        have = set(zip(to.tolist(), fr.tolist()))
        to = to.copy()
        for _ in range(rounds * len(to)):
            a, b = rng.integers(0, len(to), 2)
            ta, tb = int(to[a]), int(to[b])
            fa, fb = int(fr[a]), int(fr[b])
            if a == b or ta == tb or fa == fb or tb == fa or ta == fb or (tb, fa) in have or (ta, fb) in have:
                continue
            have.discard((ta, fa)); have.discard((tb, fb)); have.add((tb, fa)); have.add((ta, fb))
            to[a], to[b] = tb, ta
        out = np.zeros_like(M)
        out[to, fr] = w
        return out

    @staticmethod
    def _rewire_sym(M, rng, rounds=10):
        iu = np.triu_indices_from(M, 1)
        keep = M[iu] > 0
        a, b, w = iu[0][keep].copy(), iu[1][keep].copy(), M[iu][keep].copy()
        have = set(zip(a.tolist(), b.tolist()))
        for _ in range(rounds * len(a)):
            i, j = rng.integers(0, len(a), 2)
            p, q, r, s_ = int(a[i]), int(b[i]), int(a[j]), int(b[j])
            if i == j or len({p, q, r, s_}) < 4:
                continue
            e1, e2 = (min(p, s_), max(p, s_)), (min(r, q), max(r, q))
            if e1 in have or e2 in have:
                continue
            have.discard((p, q)); have.discard((r, s_)); have.add(e1); have.add(e2)
            a[i], b[i], a[j], b[j] = e1[0], e1[1], e2[0], e2[1]
        out = np.zeros_like(M)
        out[a, b] = w
        return np.maximum(out, out.T)

    @staticmethod
    def _random(M, rng):
        n = M.shape[0]
        w = M[np.nonzero(M)]
        out = np.zeros(M.shape, M.dtype)
        off = np.flatnonzero(~np.eye(n, dtype=bool).ravel())
        out.flat[rng.choice(off, len(w), replace=False)] = rng.permutation(w)
        return out

    @staticmethod
    def _random_sym(M, rng):
        iu = np.triu_indices_from(M, 1)
        w = M[iu][M[iu] > 0]
        pick = rng.choice(len(iu[0]), len(w), replace=False)
        out = np.zeros_like(M)
        out[iu[0][pick], iu[1][pick]] = rng.permutation(w)
        return np.maximum(out, out.T)

    # ---- the cells
    def _f(self, x):
        return np.tanh(np.maximum(x, 0.0))

    def _settle(self, ext, steps=40):
        r = np.zeros(self.n, np.float32)
        for _ in range(steps):
            r = r + self.dt / self.tau * (-r + self._f(self.W @ r + self.G @ r - self.Gd * r + ext))
        return r

    def sense(self, eye, sal):
        """One step of the cells with what the senses give now. Returns the sites' weights of what is seen (or ones)
        when anything is seen to stand out or heard, else None; teaches the read-out when a lesson is due."""
        ext = np.zeros(self.n, np.float32)
        seen, locus, w = False, None, None
        if eye.vision and sal.max() > 4 * eye._med(sal) + 0.05:
            seen = True
            w = ((sal / sal.max()) ** 8).ravel()
            dx, dy = eye.cell_dx.ravel(), eye.cell_dy.ravel()
            ecc = np.hypot(dx, dy)
            ang = np.degrees(np.arctan2(dy, dx))
            sec = np.select([np.abs(ang) < 30, (ang >= 30) & (ang < 90), (ang >= 90) & (ang < 150), np.abs(ang) >= 150, (ang > -150) & (ang <= -90)],
                            [3, 1, 0, 2, 4], default=5)
            drive = np.bincount(sec, weights=w * ecc / (ecc.max() + 1e-9), minlength=6) / (w.sum() + 1e-9)
            ext += drive.astype(np.float32) @ self.sense_in
            locus = np.array([float((w * dx).sum() / w.sum()), float((w * dy).sum() / w.sum())])
        heard = False
        if eye.hearing and self.ild is not None:
            d = float(np.mean(np.asarray(self.ild, float)[:16]))
            self.ild_usual = abs(d) if self.ild_usual is None else self.ild_usual + 0.01 * (abs(d) - self.ild_usual)
            a = float(np.tanh(abs(d) / (self.ild_usual + 1e-9)))
            ext += a * self.ear_in[0 if d > 0 else 1]
            heard = True
        self.r = self.r + self.dt / self.tau * (-self.r + self._f(self.W @ self.r + self.G @ self.r - self.Gd * self.r + ext))
        # the lesson: what the movement left undone, to the synapses that were active when it was launched
        if self.pending is not None:
            self.pending["age"] += 1
            at_rest = float(np.linalg.norm(eye.v)) < 5.0 and getattr(eye, "sac_left", 0.0) <= 1e-9 and not getattr(eye, "busy", False)
            if self.pending["age"] > 16:
                self.pending = None
            elif at_rest and self.pending["age"] >= 2 and locus is not None:
                if eye.learning:
                    r0 = self.pending["r"] * self.out_mask
                    left = locus / (60.0 * self.t_ref)
                    self.out += (self.rate * np.outer(left, r0) / (float(r0 @ r0) + 1e-6)).astype(np.float32)
                    self.lessons += 1
                    self.left_deg = (getattr(self, "left_deg", []) + [round(float(np.hypot(*locus)), 1)])[-400:]
                self.pending = None
        if not (seen or heard):
            return None
        return w if w is not None else np.ones(eye.n, np.float32)

    def command(self):
        return (self.out @ self.r).astype(np.float32)

    def launch(self, cmd):
        """A saccade the network called is launched: its command, and what was active, kept for the lesson."""
        cmd = self.command()
        self.pending = {"r": self.r.copy(), "age": 0}
        self.launches += 1
        return cmd

    def knowledge(self):
        return {"net": self.wiring, "net_readout": getattr(self, "readout", "all"), "net_lessons": int(self.lessons), "net_launches": int(self.launches),
                "net_left_deg_last": (round(float(np.mean(self.left_deg[-100:])), 1) if getattr(self, "left_deg", None) else None),
                "net_cmd_deg": {SECTORS[q]: [round(float(x) * 60.0 * self.t_ref, 1) for x in self.out @ self._settle(self.sense_in[q])] for q in range(6)},
                "net_cmd_deg_ears": [[round(float(x) * 60.0 * self.t_ref, 1) for x in self.out @ self._settle(self.ear_in[k])] for k in range(2)]}
