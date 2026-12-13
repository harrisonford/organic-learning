"""Orienting that is learned: a head that turns its eyes to what moves and to what sounds (2026-12-02 22:15;
docs/EXPERIMENT_ORIENTING.md; Kris: "focus on eye and neck movement to follow objects, add sound, play with the senses").

No controller is written and no target is given. The head has a field of view and a fovea at its centre; four motor
units (left, right, up, down) turn it, with inertia; at first it moves by itself (spontaneous movement, as infants and
songbirds' basal-ganglia loop do: Ölveczky et al. 2005). What it learns is which motor command, from which state of its
senses, is followed by something new landing in the fovea:

- **Vision**: a coarse periphery of the whole field (cells of a few degrees, the magnocellular glance) reports change
  that the head's own movement does not explain: the view is compared with the world as it was, shifted by the head's
  own movement (efference copy; the corollary discharge that keeps the world still during eye movements: Sommer & Wurtz
  2006). Only independent motion counts.
- **Hearing** (optional): two ears on the sides of the head give, in each frequency band, the level difference between
  them; a population of direction cells with tuning at random reads it (no formula of direction is given; the map is
  calibrated by what follows, as the barn owl's is by vision: Knudsen & Knudsen 1989). Turning the head changes the
  difference, which is how front and back are told apart.
- **The signal that teaches**: how much independent motion lands in the fovea after a movement, against its usual
  level; a short-latency dopamine-like signal for unexpected sensory events reinforces the action that caused them
  (Redgrave & Gurney 2006, "action discovery"). Three factors: the trace of (what the senses reported) x (how the motor
  units deviated from their usual drive) x (that signal less its mean) (node perturbation: Fiete, Fee & Seung 2007).

The parts that can be cut or changed for the tests: the eyes (`vision=False`: the periphery and fovea go dark), the ears
(`hearing=False`), the ears swapped (`swap_ears`), the motor gain (`gain`).
Mine: the field (120 x 80 degrees), the periphery's cells (16 x 10), the fovea (+-15 degrees), the motor noise, the
trace (0.3 s), the rate, the direction cells (32).
"""
import numpy as np


class OrientingHead:
    def __init__(self, n_bands=16, n_dir=32, seed=0, field=(120.0, 80.0), grid=(16, 10), fovea=15.0,
                 noise=0.6, rate=0.02, trace=0.3, dt=0.05, max_speed=120.0):
        self.rng = np.random.default_rng(seed)
        self.field, self.grid, self.fovea, self.dt = field, grid, fovea, dt
        gx, gy = grid
        xs = (np.arange(gx) + 0.5) / gx * field[0] - field[0] / 2
        ys = (np.arange(gy) + 0.5) / gy * field[1] - field[1] / 2
        self.cell_dx, self.cell_dy = np.meshgrid(xs, ys)  # offsets of the periphery's cells from the head's direction
        self.n_vis, self.n_dir = gx * gy, n_dir
        # hearing: direction cells with random tuning on the bands' level differences (born, not learned here)
        self.Wd = self.rng.normal(0, 1, (n_dir, n_bands)).astype(np.float32) / np.sqrt(n_bands)
        self.bd = self.rng.normal(0, 0.3, n_dir).astype(np.float32)
        self.W = self.rng.normal(0, 0.01, (4, self.n_vis + n_dir)).astype(np.float32)
        self.noise, self.rate, self.k_trace = noise, rate, float(np.exp(-dt / trace))
        self.E = np.zeros_like(self.W)
        self.m_mean = np.zeros(4, np.float32)
        self.r_mean, self.r_var = 0.0, 1.0
        self.yaw, self.pitch, self.v = 0.0, 0.0, np.zeros(2, np.float32)
        self.max_speed, self.gain = max_speed, 1.0
        self.vision, self.hearing, self.swap_ears, self.learning = True, True, False, True
        self.x_mean = None

    def senses(self, change_map, ild):
        """The input: the periphery's independent change (gy x gx) and the direction cells from the bands' level
        differences (or zeros for a sense that is cut), each scaled to unit length."""
        v = change_map.ravel().astype(np.float32) if self.vision else np.zeros(self.n_vis, np.float32)
        v = v / (np.linalg.norm(v) + 1e-6)
        if self.hearing and ild is not None:
            d = np.asarray(ild, np.float32)
            if self.swap_ears:
                d = -d
            s = np.maximum(self.Wd @ d + self.bd, 0)
            s = s / (np.linalg.norm(s) + 1e-6)
        else:
            s = np.zeros(self.n_dir, np.float32)
        return np.concatenate([v, s])

    def act(self, x):
        """Motor units: their drive from the senses plus spontaneous noise; the head turns by the difference of the
        opposing pairs, with inertia and a speed limit. Returns the deviation of the motor units from their usual drive
        (what the trace credits)."""
        # (22:15) the senses as departures from their usual pattern (a running mean): a constant input is no signal, and
        # without this the always-positive input acted as a bias that the noise of the teaching signal pushed one way
        # (the head ended pinned at the end of its tilt)
        if self.x_mean is None:
            self.x_mean = x.copy()
        self.x_mean += 0.01 * (x - self.x_mean)
        x = x - self.x_mean
        drive = self.W @ x
        m = np.maximum(drive + self.rng.normal(0, self.noise, 4).astype(np.float32), 0)
        dev = m - self.m_mean
        self.m_mean += 0.01 * (m - self.m_mean)
        cmd = np.array([m[1] - m[0], m[2] - m[3]], np.float32) * 60.0 * self.gain  # degrees a second
        self.v = 0.7 * self.v + 0.3 * cmd
        sp = float(np.linalg.norm(self.v))
        if sp > self.max_speed:
            self.v *= self.max_speed / sp
        self.yaw = (self.yaw + self.v[0] * self.dt + 180.0) % 360.0 - 180.0
        self.pitch = float(np.clip(self.pitch + self.v[1] * self.dt, -60.0, 60.0))
        self.E = self.k_trace * self.E + np.outer(dev, x)
        return dev

    def learn(self, r):
        """The third factor: the change landing in the fovea, against its usual size."""
        if not self.learning:
            return
        d = r - self.r_mean
        self.r_mean += 0.01 * d
        self.r_var += 0.01 * (d * d - self.r_var)
        self.W += self.rate * (d / (np.sqrt(self.r_var) + 1e-6)) * self.E
        n = np.linalg.norm(self.W, axis=1, keepdims=True)
        self.W *= np.minimum(1.0, 3.0 / (n + 1e-9))  # each unit's synapses share a budget


class CollicularHead:
    """(2026-12-02 22:20; the second design, after the reward-only motor learning above did not learn) Orienting the way
    the superior colliculus is thought to work and to be calibrated.

    - **A retinotopic map** of sites over the field of view (the periphery's cells). Each site holds a motor vector: the
      command that turns the head so that what is at that site lands in the fovea (the colliculus's motor map:
      Robinson 1972; Sparks 1986). At birth the vectors are small and random: the map is not yet calibrated.
    - **Calibration by reafference, from every movement, with no reward**: after the head has moved, what is now in the
      fovea was, before the movement, at some site; that site's motor vector moves toward the command that was issued (a
      Hebbian, delta-like association between the site's trace and the efference copy, gated by how alike the site's
      old content is to the fovea's new one). Movement made at random (spontaneous babbling) is enough; any scene with
      structure teaches. It is how saccades are kept calibrated when the eye or its muscles change (saccadic
      adaptation: McLaughlin 1967; Hopp & Fuchs 2004) and how infants' first reaches and looks are calibrated by
      babbling (von Hofsten 1982; Rolf, Steil & Gienger 2010).
    - **Orienting**: what changes by itself in the field (independent motion: the efference copy explains the rest)
      excites its sites; the command is the map's vectors averaged by that excitation (the population vector of the
      colliculus: Lee, Rohrer & Sparks 1988). The drive to look at what changes is innate, as a newborn's orienting is
      (Wertheimer 1961; Johnson 1991); where to move to do it is what the map learns.
    - **Sound joins the map**: direction cells (tuned at random on the ears' level differences) are tied by Hebb to the
      sites where something is seen while it sounds, with a slow decay, so that a sound alone comes to excite the site
      of its source (the owl's auditory map aligned by vision: Knudsen & Knudsen 1989; Knudsen 2002); a sound that never
      goes with anything seen ties to nothing.
    Cut or changed for the tests: `vision`, `hearing`, `swap_ears`, `gain` (the neck's strength).
    Mine: the field and grid (as above), the content patches (3 x 3), the rates (map 0.05, sound 0.02, decay 0.0005),
    the babble (a random command every 0.4 s, 40 degrees a second), the readout's threshold.
    """
    T_REF = 0.3  # (22:40) the time a site's command is held to bring it to the fovea: a saccade's

    def __init__(self, n_bands=16, n_dir=32, seed=0, field=(120.0, 80.0), grid=(16, 10), fovea=15.0, dt=0.05,
                 map_rate=0.05, sound_rate=0.02, sound_decay=0.0005, babble=40.0, max_speed=120.0, born_gain=0.33):
        self.rng = np.random.default_rng(seed)
        self.field, self.grid, self.fovea, self.dt = field, grid, fovea, dt
        gx, gy = grid
        xs = (np.arange(gx) + 0.5) / gx * field[0] - field[0] / 2
        ys = (np.arange(gy) + 0.5) / gy * field[1] - field[1] / 2
        self.cell_dx, self.cell_dy = np.meshgrid(xs, ys)
        self.n = gx * gy
        # (22:35) each site's command (in units of 60 degrees a second, held for T_REF: 0.3 s, a saccade's time; 1.5 s
        # at first made the turns three times slower than the reflex's and the head lagged every moving target). At birth a rough topography with a
        # third of the gain and noise: the colliculus's map is laid out before birth by molecular gradients and refined
        # by activity (Triplett & Feldheim 2012), and infants' first saccades fall short, in steps (Aslin & Salapatek
        # 1975). Without it the outer sites, which babbling seldom brings to the centre, were never calibrated.
        topo = np.stack([self.cell_dx.ravel(), self.cell_dy.ravel()], 1) / (60.0 * self.T_REF)
        self.M = (topo * born_gain + self.rng.normal(0, 0.05, (self.n, 2))).astype(np.float32)
        self.Wd = self.rng.normal(0, 1, (n_dir, n_bands)).astype(np.float32) / np.sqrt(n_bands)
        self.bd = self.rng.normal(0, 0.3, n_dir).astype(np.float32)
        self.A = np.zeros((n_dir, self.n), np.float32)  # direction cells -> sites
        self.map_rate, self.sound_rate, self.sound_decay, self.babble = map_rate, sound_rate, sound_decay, babble
        self.yaw, self.pitch, self.v = 0.0, 0.0, np.zeros(2, np.float32)
        self.max_speed, self.gain = max_speed, 1.0
        self.vision, self.hearing, self.swap_ears, self.learning = True, True, False, True
        self.cmd_hist, self.patch_hist = [], []
        self.babble_cmd, self.babble_left = np.zeros(2, np.float32), 0.0

    def _med(self, x):
        """(2026-12-12; docs/RESEARCH_NEUROGENESIS.md section 5) The median of the map's sites, over the living ones
        when the sheet has places where no site is born yet (`alive`: a mask of the sites; absent: the head born whole,
        and this is the median over all of them, as before)."""
        al = getattr(self, "alive", None)
        return np.median(x) if al is None else np.median(np.asarray(x).ravel()[al])

    def dir_cells(self, ild):
        if not self.hearing or ild is None:
            return None
        d = np.asarray(ild, np.float32)
        nb = self.Wd.shape[1]
        c, d = (d[nb:], d[:nb]) if len(d) > nb else (None, d)
        if self.swap_ears:
            d = -d
        s = np.maximum(self.Wd @ d + self.bd, 0)
        s = s / (np.linalg.norm(s) + 1e-6)
        if c is None:
            return s
        # (2026-12-05 20:20) the ears' coincidence cells (organic/sim_room.py EARS), beside the cells of level: their
        # answers as rates (nothing below zero), the two kinds weighing the same
        c = c.reshape(nb, -1)
        if self.swap_ears:
            c = c[:, ::-1]
        c = np.maximum(c, 0).ravel()
        return np.concatenate([s, c / (np.linalg.norm(c) + 1e-6)]) / np.sqrt(2.0)

    def grow_scaffold(self, n_inter=64, lam=1.5, seed=0, prune_frac=0.02, patience=5, supply=None, stage_delay=0.0, silent=False, remove_after=30, teach=False, lam_back=0.25,
                      eye_place=0, eye_direct=True, active=0.2, centre=False):
        """(2026-12-05 16:25; docs/RESEARCH_DEPTH.md D3-D4, step 2; Kris: the architecture has to decide its own depth)
        More routes from the ears to the map than will be used, and pruning. Given: a place for every unit (the
        direction cells on the ears' side, depth 0; the map's sites at depth 1, each at its column; `n_inter` units
        of no assigned stage scattered between); axons that grow away from the ears and connect with a probability
        that falls with distance, exp(-d / lam) (Kaiser & Hilgetag 2004); so at birth there is the direct projection
        the head always had (direction cells to sites), and routes through one, two or more units between. The
        units between are point units here, their inborn weights random (exuberant, tuned to nothing), each with a
        threshold that keeps it active a fifth of the time. Learned, by the rule the head already has (what is seen
        changing while something sounds): every synapse onto a site, whichever route it ends. Each site's inputs
        are held to one norm together (synaptic scaling), so the routes compete for it. Pruned: a synapse onto a
        site that stays under `prune_frac` of that site's strongest input for `patience` minutes is removed; a unit
        left with no output has no support and dies with its inputs (Levi-Montalcini's rule for neurons whose axons
        find no target). Not given: which routes are kept. Read with organic/depth.py.

        (2026-12-05 17:55; docs/RESEARCH_DEPTH.md part E and D8 step 3) Three things an animal's synapses have and
        these lacked, each off unless asked for. `supply`: what a site can sustain, the summed strength of its
        working synapses; over it, all are scaled back together, so a synapse grows only at the others' expense
        (Hebbian growth with a limited factor at the target segregates inputs without any other normalisation:
        Harris, Ermentrout & Small 1997; with plenty of it there is no competition). `stage_delay`: seconds a signal
        loses at each synapse more than the direct route crosses (a few milliseconds a stage in a real pathway;
        the head's step is 50 ms, so a delay is a blend of this step's signal and the last one's). `silent`: a
        synapse that stays weak is silenced, not removed: it passes nothing and takes no supply, goes on being
        taught, and comes back if it grows (silent synapses: Kerchner & Nicoll 2008; a quarter of an adult cortex's:
        Vardalaki, Chung & Harnett 2022; the owl's old map: Zheng & Knudsen 1999); silent for `remove_after`
        minutes on end, it is removed.

        (2026-12-05 19:00; docs/RESEARCH_DEPTH.md D10) `teach`: the synapses *into* the units between learn. With
        the last synapse alone taught, the route through them stayed a poor copy and could not take over after a
        lesion: the map can only read what the stage before writes. In the owl the stage before the map is the
        plastic one, and the map teaches it: a topographic template of what the eyes found, sent back point to
        point (Knudsen 2002; Hyde & Knudsen 2002). Here: the sites send axons back by the same distance rule with
        a short reach (`lam_back`), so a unit near the map hears from the sites of its own column and a unit far
        from it from none. Each unit has two compartments (Urbanczik & Senn 2014): a dendrite, which sums what
        comes from the ears' side and alone decides what the unit sends on; and a soma, which the template also
        reaches. Every synapse on the dendrite changes by its own input times the difference between what the
        template says at the soma and what the dendrite said: the dendrite learns to predict its soma. No template
        (nothing seen standing out), no difference, no change.

        (2026-12-06 00:47; docs/RESEARCH_DEPTH.md D17) `eye_place`: that many cells telling where the eye is in its
        orbit (broad, across the orbit: the eye's place reaches the colliculi and changes the answers to sound there,
        Jay & Sparks 1984; Groh et al. 2001), on the ears' side beside the direction cells, their axons growing by
        the same rule: onto the units between, and (`eye_direct`) straight onto the sites. The ears are on the head
        and the map is where the eye looks, so a sound's site depends on both; one synapse from either kind of
        cell cannot say it, a unit that hears from both and answers over a threshold can (read offline first, on
        kept adults: out/tmp/probe_eyeplace3.py). Nothing says which route the life keeps. `active`: the share of
        the time each unit between is active (its threshold follows it)."""
        rng = np.random.default_rng(31_000 + seed)
        gx, gy = self.grid
        nd = self.A.shape[0]  # the cells that reach the map (with the ears of timing more than the level cells: 2026-12-06 01:57)
        pd = np.stack([np.zeros(nd), rng.uniform(-1, 1, nd)], 1)
        pi = np.stack([np.sort(rng.uniform(0.2, 0.8, n_inter)), rng.uniform(-1, 1, n_inter)], 1)  # in the order of their depth
        nm = self.A.shape[1]  # (2026-12-08) the map the ears reach: the eye's sites, or the head's columns when the sound's map is head-centred
        pm = np.stack([np.ones(nm), np.tile(np.linspace(-1, 1, gx), gy) if nm == self.n else np.linspace(-1, 1, nm)], 1)

        def wire(a, b):
            d = np.linalg.norm(a[:, None, :] - b[None, :, :], axis=2)
            return rng.random(d.shape) < np.exp(-d / lam)

        m_ii = wire(pi, pi) & (pi[:, None, 0] < pi[None, :, 0])  # onward only: toward the map
        sc = {"lam": lam, "prune_frac": prune_frac, "patience": patience, "pos": (pd, pi, pm), "m_dm": wire(pd, pm), "m_di": wire(pd, pi), "m_ii": m_ii,
              "m_im": wire(pi, pm), "alive": np.ones(n_inter, bool), "theta": np.zeros(n_inter, np.float32), "steps": 0, "pruned": [],
              "supply": supply, "stage_delay": stage_delay, "silent": silent, "remove_after": remove_after}
        sc["s_dm"], sc["s_im"] = np.zeros(sc["m_dm"].shape, bool), np.zeros(sc["m_im"].shape, bool)  # silenced synapses
        sc["q_dm"], sc["q_im"] = np.zeros(sc["m_dm"].shape, np.int16), np.zeros(sc["m_im"].shape, np.int16)  # minutes silent
        sc["W1"] = (rng.random((nd, n_inter)) * sc["m_di"]).astype(np.float32)
        sc["W2"] = (0.5 * rng.random((n_inter, n_inter)) * sc["m_ii"]).astype(np.float32)
        sc["B"] = np.zeros((n_inter, nm), np.float32)
        sc["c_dm"], sc["c_im"] = np.zeros(sc["m_dm"].shape, np.int16), np.zeros(sc["m_im"].shape, np.int16)
        sc["teach"] = bool(teach)
        if teach:
            d_back = np.linalg.norm(pm[:, None, :] - pi[None, :, :], axis=2)
            sc["m_fb"] = rng.random(d_back.shape) < np.exp(-d_back / lam_back)  # sites -> units between: the template's way back
            sc["taught"] = sc["m_fb"].any(0)
        sc["born"] = {"direct": int(sc["m_dm"].sum()), "ear to between": int(sc["m_di"].sum()), "between to between": int(m_ii.sum()), "between to map": int(sc["m_im"].sum()), "units between": n_inter}
        sc["active"] = float(active)
        sc["centre"] = bool(centre)
        if eye_place:  # drawn last, so that a scaffold without them is born as it was before
            k = int(eye_place)
            pe = np.stack([np.zeros(k), rng.uniform(-1, 1, k)], 1)
            sc["pos_c"] = np.linspace(-float(getattr(self, "yaw_limit", 26.0)), float(getattr(self, "yaw_limit", 26.0)), k)
            sc["m_pi"] = wire(pe, pi)
            sc["Wp"] = (rng.random((k, n_inter)) * sc["m_pi"]).astype(np.float32)
            sc["m_pm"] = wire(pe, pm) if eye_direct else np.zeros((k, nm), bool)
            sc["P"] = np.zeros((k, nm), np.float32)  # the eye-place cells' own synapses onto the sites, taught as the others
            sc["c_pm"], sc["s_pm"], sc["q_pm"] = np.zeros((k, nm), np.int16), np.zeros((k, nm), bool), np.zeros((k, nm), np.int16)
            sc["p_mean"] = None
            sc["born"].update({"eye-place cells": k, "eye's place to between": int(sc["m_pi"].sum()), "eye's place to map": int(sc["m_pm"].sum())})
        self.A *= sc["m_dm"]
        self.scaffold, self._hn = sc, None
        return sc["born"]

    def _scaffold_forward(self, s):
        """The units between, swept once from the ears' side to the map's (their order is their depth)."""
        sc = self.scaffold
        W2, th, alive = sc["W2"], sc["theta"], sc["alive"]
        late = min(1.0, sc.get("stage_delay", 0.0) / self.dt)  # the part of a step lost at each synapse more
        if late and sc.get("s_last") is not None:
            drive = ((1 - late) * s + late * sc["s_last"]) @ sc["W1"]
            h_last = sc["h_last"]
        else:
            drive, h_last = s @ sc["W1"], None
        if sc.get("pos_c") is not None:  # where the eye is in its orbit, as a few broad cells
            c = sc["pos_c"]
            pc = np.exp(-0.5 * ((float(self.yaw) - c) / (c[1] - c[0])) ** 2).astype(np.float32)
            pc /= np.linalg.norm(pc) + 1e-6
            drive = drive + pc @ sc["Wp"]
            if sc["p_mean"] is None:
                sc["p_mean"] = pc.copy()
            sc["p_mean"] += 0.01 * (pc - sc["p_mean"])
            sc["p_in"] = pc - sc["p_mean"]  # for their own synapses onto the sites: the departure from the usual, as for the direction cells
        h = np.zeros(len(th), np.float32)
        dend = np.zeros(len(th), np.float32)  # what each unit's dendrite sums, before its threshold
        for i in np.nonzero(alive)[0]:
            pre = h if h_last is None else (1 - late) * h + late * h_last
            dend[i] = float(drive[i] + pre @ W2[:, i])
            h[i] = max(dend[i] - float(th[i]), 0.0)
            if sc.get("teach"):
                h[i] = min(h[i], 1.0)  # a rate has a ceiling; without one the taught chain of units ran away (first try: NaN)
        sc["dend"], sc["h_raw"], sc["s_in"] = dend, h.copy(), (s if not (late and sc.get("s_last") is not None) else (1 - late) * s + late * sc["s_last"])
        if late:
            sc["s_last"], sc["h_last"] = s.copy(), h.copy()
        if self.learning:
            th += 0.002 * ((h > 0) - sc.get("active", 0.2)) * alive  # each unit active about a fifth of the time (`active`)
        hn = h / (np.linalg.norm(h) + 1e-6)
        if sc.get("centre"):
            # (2026-12-06 03:08; docs/RESEARCH_DEPTH.md D18) one rule for every synapse onto a site: the units between
            # as departures from their usual activity, as the direction cells are (what every sound shares maps
            # nowhere). Without it their synapses also learned where lessons mostly fall, whatever the sound, and
            # the route through them blunted the map (cutting it raised gaze in the dark in all twelve lives of 02:06)
            if sc.get("h_mean") is None:
                sc["h_mean"] = hn.copy()
            sc["h_mean"] += getattr(self, "s_mean_rate", 0.01) * (hn - sc["h_mean"])
            hn = hn - sc["h_mean"]
        return hn

    def _scaffold_prune(self):
        sc = self.scaffold
        A, B = self.A, sc["B"]
        top = np.maximum(np.abs(A).max(0), np.abs(B).max(0)) if len(B) else np.abs(A).max(0)
        routes = [(A, sc["m_dm"], sc["c_dm"], sc.get("s_dm"), sc.get("q_dm")), (B, sc["m_im"], sc["c_im"], sc.get("s_im"), sc.get("q_im"))]
        if sc.get("P") is not None:
            top = np.maximum(top, np.abs(sc["P"]).max(0))
            routes.append((sc["P"], sc["m_pm"], sc["c_pm"], sc["s_pm"], sc["q_pm"]))
        for W, m, c, sl, q in routes:
            weak = m & (np.abs(W) < sc["prune_frac"] * top[None, :]) & (top[None, :] > 0)
            c[weak] += 1
            c[~weak] = 0
            if sc.get("silent"):
                sl |= c >= sc["patience"]  # silenced: passes nothing, takes no supply, is still taught
                sl &= weak                 # grown again: it speaks again
                q[sl] += 1
                q[~sl] = 0
                gone = q >= sc["remove_after"]
                sl[gone] = False
            else:
                gone = c >= sc["patience"]
            m[gone] = False
            W[gone] = 0
        while True:  # no output, no support
            if not len(B):
                break
            out = sc["m_im"].any(1) | (sc["m_ii"] & sc["alive"][None, :]).any(1)
            dead = sc["alive"] & ~out
            if not dead.any():
                break
            sc["alive"][dead] = False
            if sc.get("m_pi") is not None:
                sc["m_pi"][:, dead] = False
                sc["Wp"][:, dead] = 0
            sc["m_di"][:, dead] = False
            sc["W1"][:, dead] = 0
            sc["m_ii"][dead, :] = False
            sc["m_ii"][:, dead] = False
            sc["W2"][dead, :] = 0
            sc["W2"][:, dead] = 0
        sc["pruned"].append((sc["steps"], int(sc["m_dm"].sum()), int(sc["m_im"].sum()), int(sc["alive"].sum())) + ((int(sc["s_dm"].sum()), int(sc["s_im"].sum())) if sc.get("silent") else ()))

    def salience(self, change_map, ild):
        """Excitation of the sites: independent change seen there, and what the sound in the ears calls up there."""
        sal = change_map.ravel().astype(np.float32).copy() if self.vision else np.zeros(self.n, np.float32)
        s = self.dir_cells(ild)
        if s is not None:
            # (22:45) the direction cells as departures from their usual activity: what every sound shares maps nowhere
            if getattr(self, "s_mean", None) is None:
                self.s_mean = s.copy()
            # (2026-12-03 06:04) `s_mean_rate` (0.01 as before: a 5 s mean at 50 ms steps): over a few seconds the "usual"
            # activity became the sound now playing, so a voice that went on from one side mapped nowhere after a
            # moment, and in a real room the map learned little (05:36: same side 0.54 while its teacher was right
            # 0.75 of the time and the cells carry the side, r 0.44 held out)
            self.s_mean += getattr(self, "s_mean_rate", 0.01) * (s - self.s_mean)
            s = s - self.s_mean
        sc = getattr(self, "scaffold", None)
        if s is not None and sc is not None:
            # every route's synapses onto a site, held to one norm together; a route can be cut for an examination
            hn = self._hn = self._scaffold_forward(s)
            cut = getattr(self, "route_cut", None)
            Aw, Bw = (self.A * ~sc["s_dm"], sc["B"] * ~sc["s_im"]) if sc.get("silent") else (self.A, sc["B"])
            a = s @ Aw if cut != "direct" else 0.0
            b = hn @ Bw if cut != "between" else 0.0
            sq = (Aw ** 2).sum(0) + (Bw ** 2).sum(0)
            if sc.get("P") is not None:  # the eye-place cells' own synapses onto the sites: one synapse, cut with the direct route
                Pw = sc["P"] * ~sc["s_pm"] if sc.get("silent") else sc["P"]
                a = a + (sc["p_in"] @ Pw if cut != "direct" else 0.0)
                sq = sq + (Pw ** 2).sum(0)
            snd = np.maximum((a + b) / (np.sqrt(sq) + 1e-6), 0).astype(np.float32)
            if self.learning:
                sc["steps"] += 1
                if sc["steps"] % int(60 / self.dt) == 0:
                    self._scaffold_prune()
        elif s is not None and getattr(self, "sound_scaling", False):
            # (2026-12-03 13:32) synaptic scaling: each site's incoming weights from the direction cells held to one norm
            # (Turrigiano et al. 1998), so the sites sight taught most (the middle: the head is mostly already looking at
            # what it hears) do not win the readout by the size of their weights. Read offline on six kept heads: the
            # maps' correlation with where sounds are 0.24 → 0.33 and 0.12 → 0.20 on average, none left pointing the
            # wrong way (one had, r -0.06 → 0.20)
            snd = np.maximum(s @ (self.A / (np.linalg.norm(self.A, axis=0, keepdims=True) + 1e-6)), 0)
        else:
            snd = np.maximum(s @ self.A, 0) if s is not None else np.zeros(self.n, np.float32)
        if s is not None:
            # (23:45) two ears without pinnae tell only the side: the sound's map is one row of azimuths, spread over every
            # height alike; as a full map its strongest site sat at the top or bottom by chance and pulled the head's
            # tilt to its end (on target 0.01-0.03 after the sound phase in two seeds of three)
            gx, gy = self.grid
            if getattr(self, "sound_horizon", False):
                # (2026-12-03 08:53) a sound with no height heard is placed at the head's own level: the two rows about
                # the horizontal meridian, not every row alike (without pinna cues listeners put a sound near the
                # horizontal plane: Middlebrooks & Green 1991). Spread over a whole column, the sound's pull was the
                # column's mean tilt command, and once the real room's map was calibrated unevenly in height the tilt ran
                # to its stop while anything sounded (the page's head in real rooms, 08:53: on target in azimuth and
                # height 0.00 in the dark, and one seed lost entirely with both senses)
                row = snd.reshape(gy, gx).mean(0)
                snd = np.zeros((gy, gx), np.float32)
                snd[gy // 2 - 1: gy // 2 + 1] = row
                snd = snd.ravel()
            else:
                snd = np.repeat(snd.reshape(gy, gx).mean(0, keepdims=True), gy, 0).ravel()
        return sal, snd, s

    def act(self, sal, snd, threshold=0.15):
        """The command: the map's vectors averaged by the sites' excitation (when anything stands out), else babble."""
        # (23:24) the senses joined as the colliculus joins them: a sound enhances what is seen where it agrees (its
        # multisensory neurons answer more to sight and sound together at one place: Stein & Meredith 1993), and pulls on
        # its own, relative to its strongest site, when nothing is seen; added as it was, the sound map grew until it
        # outweighed sight and the head chased the sound's column (it gives no height) and lost the target (0.01 on
        # target after the sound phase in one seed)
        snd_n = snd / (snd.max() + 1e-9) if snd.max() > 0 else snd
        ff = getattr(self, "face_f", 0.0)
        has_face = bool(np.any(np.asarray(ff) > 0))
        sf = getattr(self, "spot_f", 0.0)  # (2026-12-08) the sustained cells' answer (organic/gaze_head.py `spot`), entering as the face's does
        has_spot = bool(np.any(np.asarray(sf) > 0))
        if self.vision and getattr(self, "sal_usual", None) is not None or has_face or has_spot:
            # (2026-12-06 10:36, 11:03; docs/RESEARCH_VALUE_AND_COST.md 6.6, 6.10) a face-like pattern counts, at the
            # sites where it is seen in the middle of the field, as much as the changes this eye usually sees
            # standing out (`sal_usual`, its own running level): it enters the map as something seen there, so the
            # map's own competition brings the eye onto it, a sound from the same place enhances it, and the
            # fixation zone holds the gaze on it as on anything that goes on changing. Given: the template
            # (organic/face.py) and that it counts as a seen change. The teacher of the ears is not touched.
            if getattr(self, "sal_usual", None) is None:
                self.sal_usual = 0.2
            if sal.max() > 4 * self._med(sal) + 0.05:
                self.sal_usual += 0.01 * (float(sal.max()) - self.sal_usual)
            if has_face and self.vision:
                sal = sal + np.asarray(ff, np.float32).reshape(sal.shape) * self.sal_usual
            if has_spot and self.vision and not getattr(self, "spot_marks", False):
                sal = sal + np.asarray(sf, np.float32).reshape(sal.shape) * self.sal_usual
        mm = getattr(self, "mem", None)
        if mm is not None and self.vision:
            # (2026-12-09; docs/RESEARCH_LADDER_PREY.md sections 71-72) `mem`: the memory response of the map. One
            # cell beside each site, charged by its own site's visual answer when what is seen there stands out by the
            # map's own test and the eye is at rest (nothing seen during a saccade charges it), falling with its own
            # time constant once the input is gone, and handed on across the map by the eye's own movement
            # (organic/gaze_head.py does the fall and the hand-on each step, with the eye's learned model of its own
            # movement). The colliculus's quasi-visual cells hold the place of a target no longer on the retina
            # until a saccade goes there (Mays & Sparks 1980); its visual cells keep a memory response that the
            # eye's movement updates (Dash et al. 2015); what keeps it going is recurrent excitation (Goddard et al.
            # 2012). It counts in the competition as a seen change usually does (`sal_usual`). It is charged by
            # seen change only, never by sound, the sustained cells or itself. Given: the cells, their time
            # constant, that they count as a seen change. Absent: the head as it was.
            m_ = mm.get("m")
            if m_ is None or m_.size != sal.size:
                m_ = mm["m"] = np.zeros(sal.size, np.float32)
            still_ = float(np.linalg.norm(self.v)) < 5.0 and getattr(self, "sac_left", 0.0) <= 1e-9 and not getattr(self, "busy", False)
            if still_ and sal.max() > 4 * self._med(sal) + 0.05:
                np.maximum(m_, ((sal / sal.max()) ** 8).ravel().astype(np.float32), out=m_)
                mm["charged"] = mm.get("charged", 0) + 1
                mm["last_peak"] = float(sal.max())  # (for reading only) how strong the seen change was that charged it
            if getattr(self, "sal_usual", None) is None:
                self.sal_usual = 0.2
            sal = sal + m_.reshape(sal.shape) * self.sal_usual
        ht = getattr(self, "habit_tau", 0.0)
        if ht and self.vision:
            # (2026-12-06 07:20; docs/RESEARCH_VALUE_AND_COST.md section 6, part 1) `habit_tau`: a site's answer to what
            # goes on changing at it falls, and recovers when the change stops (the colliculus's visual responses
            # decrease with repetition and recover in seconds: Boehnke et al. 2011). Each site keeps one state, raised
            # by its own share of the strongest change in view over `habit_tau` seconds and falling back over
            # `habit_rec` seconds; what drives the saccade is the change less that share. The sites are the eye's
            # (retinotopic), so the state stays with the site when the eye moves. What teaches the ears is not
            # touched. Off unless set.
            ha = getattr(self, "habit_a", None)
            if ha is None or ha.shape != sal.shape:
                ha = self.habit_a = np.zeros(sal.shape, np.float32)
            drive = sal / (sal.max() + 1e-9) if sal.max() > 0 else sal
            ha += self.dt / ht * drive * (1.0 - ha) - self.dt / getattr(self, "habit_rec", 5.0) * ha
            np.clip(ha, 0.0, 1.0, out=ha)
            sal = sal * (1.0 - ha)
        # (2026-12-07 11:25; docs/RESEARCH_LADDER_PREY.md section 40; Kris: build the weighing of the senses,
        # biologically) `trust` (absent: the head as it was): each sense's projection onto the map has one strength,
        # its worth (`q`), the two normalised between them: the more worthy sense speaks at full strength and the
        # other in proportion. The worths are taught where a saccade lands (below). What animals have: concordant
        # pairs teach the colliculus to join sight and sound and random ones do not (Xu et al. 2012); in the fly
        # dopamine at a turn strengthens a cue's hold on the heading cells (Fisher et al. 2022) and its dopamine
        # cells take feedback from the output cells, so the lesson is an error (Eschbach et al. 2020); the weight
        # shows as a gain with normalisation between cues (Ohshiro, Angelaki & DeAngelis 2011). Given: that each
        # sense has a worth, born equal, and that they are normalised. Learned: the worths.
        tr = getattr(self, "trust", None)
        g_s = g_v = 1.0
        # (2026-12-07 15:40; docs/RESEARCH_LADDER_PREY.md section 42) `own_floor` (absent or 0: the head as it was):
        # what sight says to the map is what stands out within sight: each site's change less `own_floor` times
        # the level of change over the whole map (its median), cut at nothing. Found at dusk: with a noisy picture
        # every site reports some change, the level every place must stand above rises with it, and a sound's
        # call no longer stands out: the head caught more with its camera dark than with poor sight. With this the
        # noise of one sense is taken out by that sense's own pool before the senses meet (each of the colliculus's
        # inputs has its own inhibition before the layers where they join; the weight of a sense falls with its
        # own noise: Ohshiro, Angelaki & DeAngelis 2011; Fetsch et al. 2012). Given: the pool and its factor (the
        # competition's own, four). In full light the level is near nothing and little changes. What teaches the
        # ears is not touched.
        of = getattr(self, "own_floor", 0.0)
        sal_e = np.maximum(sal - of * float(self._med(sal)), 0.0) if (of and self.vision) else sal
        if tr is not None:
            if tr.get("base") is not None:
                # (2026-12-07 18:10; docs/RESEARCH_LADDER_PREY.md section 43) third version: a sense's say is its worth
                # *over what a spontaneous saccade earns* (`base`, learned the same way from the saccades nothing
                # called): a sense whose calls end in a meal no more often than looking at random is worth nothing,
                # however often meals come. When neither beats chance the senses speak as they were born to.
                a_s, a_v = max(tr["s"] - tr["base"], 0.0), max(tr["v"] - tr["base"], 0.0)
                top = max(a_s, a_v)
                g_s, g_v = (a_s / top, a_v / top) if top > 1e-6 else (1.0, 1.0)
            else:
                top = max(tr["s"], tr["v"], 1e-6)
                g_s, g_v = tr["s"] / top, tr["v"] / top
            e = sal_e * g_v * (1.0 + g_s * snd_n) + 0.3 * g_s * snd_n if self.vision else g_s * snd_n
        else:
            e = sal_e * (1.0 + snd_n) + 0.3 * snd_n if self.vision else snd_n
        # (22:40) the map's sites compete (the colliculus's lateral inhibition leaves one locus of activity: Trappenberg
        # et al. 2001): a site counts by its excitation to the eighth power, and only when the peak stands well above
        # the map's usual level; summing every site above a share of the peak let the noise pull the command to nothing
        # (2026-12-04 07:55) `saccadic`: a turn is a saccade of the head. A command, once begun, is held for T_REF (what a
        # site's command in the map means) and nothing new begins until the neck's own report says it has come to rest
        # (spindles signal speed); then a locus must stand out for the saccade's latency (0.2 s: the rise to threshold
        # of the colliculus's build-up cells, Carpenter & Williams 1995; Hanes & Schall 1996) before the next turn
        # begins, and what is seen while the head moves neither drives a turn nor teaches (saccadic suppression: Burr,
        # Morrone & Ross 1994). Before this a locus renewed the command every 50 ms: the head pursued without rest
        # while anyone talked (at rest 3-13% of talk time, read 07:04), and all that taught the sound's map was seen
        # through its own movement; read 07:47, the honest eye at rest sees the talker's side nearly as the gift does
        # (0.83-0.86 against 0.92-0.94) and while moving hardly at all (0.59-0.65).
        sac = getattr(self, "saccadic", False)
        self.was_still = float(np.linalg.norm(self.v)) < 5.0 and not getattr(self, "busy", False)  # `busy`: another part of the body is moving the view (organic/gaze.py: the neck)
        sac_now, driven = None, False
        if sac:
            if getattr(self, "sac_left", 0.0) > 1e-9:
                sac_now = self.sac_cmd
                self.sac_left -= self.dt
            elif not self.was_still:
                sac_now = np.zeros(2, np.float32)
        holding = False
        if getattr(self, "fixation_hold", False) and sac_now is None:
            # (2026-12-03 05:09) the colliculus's fixation zone: the sites at the fovea and the rest of the map inhibit
            # each other, and the fovea's pool holds the gaze while it has been the more active over the last second
            # (rostral fixation neurons, Munoz & Wurtz 1993); so the head stays on what it has been watching change
            # (a speaking face) instead of babbling away whenever nothing stands out at that moment
            fov = (np.abs(self.cell_dx) <= self.fovea).ravel() & (np.abs(self.cell_dy) <= self.fovea).ravel()
            if not fov.any():  # (2026-12-05 08:18) a map too coarse to have a site inside the fovea: its sites nearest the middle stand for it
                d = np.hypot(self.cell_dx, self.cell_dy).ravel()
                fov = d <= d.min() + 1e-6
            a = self.dt / 1.0
            self.fix_in = getattr(self, "fix_in", 0.0) + a * (float(e[fov].mean()) - getattr(self, "fix_in", 0.0))
            self.fix_all = getattr(self, "fix_all", 0.0) + a * (float(e.mean()) - getattr(self, "fix_all", 0.0))
            # (2026-12-06 12:40) and only while the fovea's pool is itself active (`hold_floor`). Both pools are leaky
            # sums of the same rate, so in a scene where nothing changes they fall together and keep their order for
            # ever: whichever was ahead when the last thing was seen stayed ahead, and a head that had last seen
            # something at its fovea held its gaze there without end (found among prey, most of which are out of
            # view: with its ears off the adult stared at one place for the whole examination, prey behind it; in
            # the room with people something always moved). Heads kept before this have no floor and act as they did.
            holding = self.fix_in > self.fix_all and self.fix_in > getattr(self, "hold_floor", 0.0)
        self.locus = None  # set below when a place stands out on the map
        self._lead_rest = sac_now is None  # no saccade under way and the eye at rest: what is seen now can teach the lead
        bump = None
        if getattr(self, "ei_map", False):
            # (2026-12-03 15:06) the map's competition as a circuit, not a formula: each site is an excitatory unit
            # that excites its neighbours (a Gaussian of one site) and drives one shared pool of inhibitory cells, which
            # holds every site back by the map's total activity (an Amari field; the colliculus's local excitation and
            # wide inhibition: Trappenberg et al. 2001; inhibitory cells apart from excitatory ones, as Dale's law has
            # them). Its rest state replaces the eighth power and the "four times the median" test: a lone strong place
            # keeps a bump of activity, many weak ones hold each other down.
            E = self._ei_settle(e)
            self.ei_E = E
            if E.max() > 0:
                bump = E
        # (2026-12-06 11:46; docs/RESEARCH_LADDER_PREY.md section 9) `hunger` (0 fed to 1 empty; absent: a head with no
        # store, as every head before): a state that sets gains and picks nothing. It lowers the level at which a
        # place must stand out before the eye goes to it and shortens the holds between spontaneous saccades; a
        # full store does the opposite (hunger shifts a larva from avoiding to approaching small things and
        # recruits more of the tectum's prey cells: Filosa et al. 2016; the starved worm roams). At 0.5 nothing is
        # changed.
        # (13:13) Written as what it is: one need cell whose activity is the hunger, with two modulatory synapses
        # here (`need_w`: onto the level of the map's competition, and onto the rhythm of spontaneous saccades),
        # both given and both -1: the cell's departure from half activity lowers each by as much.
        hg = getattr(self, "hunger", None)
        nw = getattr(self, "need_w", None) or {"level": -1.0, "hold": -1.0}
        kh = 1.0 if hg is None else 1.0 + nw["level"] * (float(hg) - 0.5)
        kh_hold = 1.0 if hg is None else 1.0 + nw["hold"] * (float(hg) - 0.5)
        cv_now = None
        # (2026-12-12; docs/RESEARCH_CONNECTOME.md section 6) `net`: a wired network stands where the map stands
        # (organic/worm_net.py): the senses drive its cells, and the command is its read-out; absent: the map, as ever
        net = getattr(self, "net", None)
        net_w = net.sense(self, sal) if net is not None else None
        if net_w is not None:
            w, driven, cmd = net_w, True, net.command()
        elif net is None and (bump is not None or (not getattr(self, "ei_map", False) and e.max() > (4 * self._med(e) + 0.05) * kh)):
            w = bump if bump is not None else (e / e.max()) ** 8
            driven = True
            cmd = (w[:, None] * self.M).sum(0) / w.sum()
            # (2026-12-08) a tap for the body (organic/gaze_head.py `trunk`): where on the map the locus stands, degrees from the gaze
            self.locus = (float((w * self.cell_dx.ravel()).sum() / w.sum()), float((w * self.cell_dy.ravel()).sum() / w.sum()))
            if getattr(self, "sound_yaw_only", False):
                # (2026-12-03 11:46) a sound tells the side, not the height (two ears without pinnae), so the turn it
                # calls for is a turn of the neck only: the tilt comes from what is seen standing out, or none. Read
                # through the map's rows, any sound pulled the tilt by the rows' own calibration (in a kept head the
                # two middle rows command +0.15 on average: +3 degrees a turn), and after a life with ears the tilt
                # sat at its stop 0.9 of the time, whatever the sound's rows (10:44, 11:46)
                wv = None
                if self.vision and getattr(self, "ei_map", False):
                    Ev = self._ei_settle(sal)
                    wv = Ev if Ev.max() > 0 else None
                elif self.vision and sal.max() > 4 * self._med(sal) + 0.05:
                    wv = (sal / sal.max()) ** 8
                up = float((wv * self.M[:, 1]).sum() / wv.sum()) if wv is not None else 0.0
                cv_now = (wv[:, None] * self.M).sum(0) / wv.sum() if wv is not None else None  # where what is seen stands out, as a command (`lead`, below)
                if wv is None and getattr(self, "recentre_v", False) and hasattr(self, "pitch"):
                    # (2026-12-06 14:29; docs/RESEARCH_LADDER_PREY.md section 17) `recentre_v`: a saccade that has no
                    # reason to go up or down (a sound tells no height, and nothing seen stands out) goes toward the
                    # middle of the orbit in height: the command the map itself holds for the place that far up or
                    # down (the re-centring bias is in the saccade cells, for all saccades: Pare & Munoz 2001).
                    # Given: that it leans to the middle. Not given: how far a command moves the eye (the map's own).
                    k = int(np.argmin(np.abs(self.cell_dx.ravel()) + np.abs(self.cell_dy.ravel() + float(self.pitch))))
                    up = float(self.M[k, 1])
                cmd = np.array([cmd[0], up], np.float32)
        elif holding:
            cmd = np.zeros(2, np.float32)
        elif getattr(self, "babble_saccades", False):
            # (2026-12-03 04:14) babbling as the eyes babble: a spontaneous turn (a burst of T_REF in a random direction,
            # of random size) and then a hold, a fixation of about 0.6 s (exponential), as an infant's spontaneous
            # saccades and fixations (about 1.6 a second at ten weeks; organic/stream.py's eye rate); the earlier babble
            # was a command renewed every 0.4 s and never held, so that with nothing standing out the head swept without
            # rest, and on the page's small frame it lay against the frame's edges (the face in the window 0.48 of the
            # time against the page's eye's 0.82)
            self.babble_left -= self.dt
            if self.babble_left <= 0:
                ang = self.rng.uniform(0, 2 * np.pi)
                way = np.array([np.cos(ang), np.sin(ang)])
                rc = getattr(self, "recentre", 0.0)
                if rc and hasattr(self, "yaw_limit"):
                    # (2026-12-06 13:56; docs/RESEARCH_LADDER_PREY.md section 15) `recentre`: a spontaneous saccade
                    # leans toward the middle of the orbit by how far out the eye is (the colliculus's saccades
                    # carry a re-centring bias: Pare & Munoz 2001). Given. Without it nothing brought the eye back.
                    way = way - rc * np.array([self.yaw / self.yaw_limit, self.pitch / self.pitch_limit])
                    way = way / (np.linalg.norm(way) + 1e-9)
                self.babble_cmd = way.astype(np.float32) * self.babble / 60.0 * float(self.rng.uniform(0, 1))
                self.babble_burst = self.T_REF
                self.babble_left = self.T_REF + float(self.rng.exponential(0.6)) * kh_hold  # hungry: shorter holds, more searching
                if tr is not None and tr.get("base") is not None:
                    tr.setdefault("pending", []).append([None, 0.0])  # `trust`, third version: what a saccade nothing called goes on to earn
            self.babble_burst = getattr(self, "babble_burst", 0.0) - self.dt
            cmd = self.babble_cmd if self.babble_burst > -1e-9 else np.zeros(2, np.float32)
        else:
            self.babble_left -= self.dt
            if self.babble_left <= 0:
                ang = self.rng.uniform(0, 2 * np.pi)
                self.babble_cmd = np.array([np.cos(ang), np.sin(ang)], np.float32) * self.babble / 60.0 * float(self.rng.uniform(0, 1))
                self.babble_left = 0.4
            cmd = self.babble_cmd
        self.cv_seen = cv_now  # (2026-12-06 18:04) a tap for experiments/orient_eye_exam.py: where what is seen stands out, as a command; None: nothing does
        if getattr(self, "lead_d", None) is not None:
            # the lead's lesson: with the eye at rest again, the thing is found somewhere in the map; the part of
            # that place that lies along the drift it had says how many more steps of drift the saccade should have
            # added (or fewer). The error left after a saccade changes the next ones (saccadic adaptation:
            # McLaughlin 1967). Nothing found within about half a second of landing: no lesson.
            self.lead_age += 1
            if self._lead_rest and cv_now is not None:
                d = self.lead_d
                if self.learning:
                    # (2026-12-06 19:52) the lesson is weighed by the drift it came from: divided by the usual size
                    # of a drift (a slow running mean, `lead_dd`), not by this one's. As first written every lesson
                    # was divided by its own drift, so the least a thing moved the louder its lesson, and the weight
                    # walked (read on three adults: to 4 steps and back to 0.4 within five minutes).
                    dd = float((d * d).sum())
                    self.lead_dd = dd if getattr(self, "lead_dd", None) is None else self.lead_dd + 0.02 * (dd - self.lead_dd)
                    more = float(np.clip((cv_now * d).sum() / (self.lead_dd + 1e-9), -10.0, 10.0))
                    self.lead = float(np.clip(self.lead + getattr(self, "lead_rate", 0.05) * more, 0.0, 20.0))
                    self.lead_lessons = getattr(self, "lead_lessons", 0) + 1
                    self.lead_more = (getattr(self, "lead_more", []) + [round(more, 2)])[-400:]  # the last lessons, to read
                self.lead_d = None
            elif self.lead_age > getattr(self, "lead_wait", 16):  # (2026-12-06 19:22) `lead_wait`: how many steps after the launch the thing may be found for the lesson
                self.lead_d = None
        if tr is not None and tr.get("rule") != "need" and getattr(self, "tr_share", None) is not None:
            # `trust`, the lesson: when the eye has landed from a saccade that the map called, what it finds is the
            # outcome: something seen standing out at the fovea within `wait` steps of the saccade's end (1), or
            # nothing (0). The outcome less what the two worths foretold, each by its share in calling the saccade,
            # is one signal sent to both, and each worth moves by its share times that signal: a sense that calls
            # the eye to places where nothing is loses, and one whose calls the other already foretells gains
            # nothing more. The landing is the signal of when to learn. In the dark nothing is found or learned.
            if sac_now is not None:
                self.tr_moved = True
            elif getattr(self, "tr_moved", False) and self._lead_rest:
                self.tr_age = getattr(self, "tr_age", 0) + 1
                found = False
                if self.vision and sal.max() > 4 * self._med(sal) + 0.05:
                    fv = (np.abs(self.cell_dx) <= self.fovea).ravel() & (np.abs(self.cell_dy) <= self.fovea).ravel()
                    if not fv.any():
                        dd_ = np.hypot(self.cell_dx, self.cell_dy).ravel()
                        fv = dd_ <= dd_.min() + 1e-6
                    found = float(sal[fv].max()) >= 0.5 * float(sal.max())
                if found or self.tr_age >= tr.get("wait", 6):
                    if self.learning and self.vision:
                        sh = self.tr_share
                        err = (1.0 if found else 0.0) - (sh[0] * tr["s"] + sh[1] * tr["v"])
                        tr["s"] = float(np.clip(tr["s"] + tr.get("rate", 0.05) * sh[0] * err, 0.02, 1.0))
                        tr["v"] = float(np.clip(tr["v"] + tr.get("rate", 0.05) * sh[1] * err, 0.02, 1.0))
                        tr["n"] = tr.get("n", 0) + 1
                        tr["found"] = tr.get("found", 0) + int(found)
                        if tr["n"] % 25 == 0:  # the course of the two worths, a reading every 25 lessons (to read, not used)
                            tr.setdefault("log", []).append((tr["n"], round(tr["s"], 3), round(tr["v"], 3)))
                    self.tr_share = None
        if sac:
            if sac_now is not None:
                cmd = sac_now  # a saccade under way, or the neck still coming to rest
            elif driven:
                self.sac_build = getattr(self, "sac_build", 0.0) + self.dt / 0.2
                if tr is not None and (self.vision or tr.get("rule") == "need"):  # `trust`: each sense's share in calling this saccade, gathered over the latency
                    part = (np.array([float((w * (sal_e * g_v * g_s * snd_n + 0.3 * g_s * snd_n)).sum()), float((w * sal_e * g_v).sum())]) if self.vision
                            else np.array([float((w * g_s * snd_n).sum()), 0.0]))
                    self.tr_acc = part if getattr(self, "tr_acc", None) is None else self.tr_acc + part
                ssum = getattr(self, "sac_sum", 0.0)
                if ssum:
                    # (2026-12-06 05:38; docs/EXPERIMENT_ORIENTING.md) `sac_sum`: the latency is a build-up at the sites,
                    # not only a wait: while a place stands out its activity gathers there, and the saccade goes where
                    # it has gathered. What is shown in the colliculus: activity builds at a place of the map before a
                    # saccade there and tells when and how likely it is (Munoz & Wurtz 1995; Dorris, Pare & Munoz 1997;
                    # Dorris & Munoz 1998), prelude activity tells which saccade is chosen (Glimcher & Sparks 1992), and
                    # the saccade's vector is the average of the whole active population (Lee, Rohrer & Sparks 1988).
                    # That the endpoint is set by activity summed over the latency is our reading of these together,
                    # not a finding (literature checked 2026-12-06 06:07, docs/RESEARCH_DEPTH.md). Before, the four
                    # steps of the latency only counted time and the last step's answer alone chose the place.
                    # `sac_sum`: what is kept of the gathered activity from one step to the next (1: all of it).
                    if getattr(self, "sac_w", None) is None or not hasattr(self, "sac_cv"):
                        self.sac_cv = []
                    if cv_now is not None:
                        self.sac_cv.append(cv_now)
                    self.sac_w = w.copy() if getattr(self, "sac_w", None) is None else ssum * self.sac_w + w
                if self.sac_build >= 1.0 - 1e-9:
                    wsp_ = self.sac_w.copy() if (ssum and getattr(self, "sac_w", None) is not None) else w  # the saccade's own sites (for `mem["spend"]`)
                    if net is not None:
                        cmd = net.launch(cmd)
                        self.sac_w = None
                    elif ssum:
                        cs = (self.sac_w[:, None] * self.M).sum(0) / self.sac_w.sum()
                        cmd = np.array([cs[0], cmd[1] if getattr(self, "sound_yaw_only", False) else cs[1]], np.float32)
                        self.lead_d = None
                        cvs = getattr(self, "sac_cv", [])
                        if getattr(self, "lead", None) is not None and len(cvs) >= 3:
                            # (2026-12-06 16:53; docs/RESEARCH_LADDER_PREY.md sections 22-23) `lead`: a saccade to a thing
                            # that moves goes ahead of it. Over the latency the place where what is seen stands out
                            # drifts across the map (`cvs`: its centre at each step, as a command); the saccade adds
                            # that drift a step times `lead`, a single weight that starts at nothing and is taught
                            # after each such saccade by where the thing is then found (below). Animals at this scale
                            # aim ahead by their own delay (the salamander's tongue: Borghuis & Leonardo 2015; the
                            # retina's activity runs at a moving thing's leading edge: Berry et al. 1999). Given: that
                            # the map reads the drift of what is seen (a formula here, where the tectum has
                            # direction-selective cells) and that it adds to the saccade. Learned: by how much. A
                            # sound's place has no drift here (these ears have no cells for it).
                            d = (cvs[-1] - cvs[0]) / (len(cvs) - 1)
                            if float(np.hypot(d[0], d[1])) > 0.01 * float(np.abs(self.M[:, 0]).mean()):
                                cmd = cmd + (float(self.lead) * d).astype(np.float32)
                                self.lead_d, self.lead_age = d, 0
                        self.sac_w = None
                    self.sac_cmd, self.sac_left, self.sac_build = np.array(cmd, np.float32), self.T_REF - self.dt, 0.0
                    self.sac_count = getattr(self, "sac_count", 0) + 1
                    mmsp_ = getattr(self, "mem", None)
                    if mmsp_ is not None and mmsp_.get("spend") and mmsp_.get("m") is not None and float(np.max(wsp_)) > 0:
                        # (2026-12-09; docs/RESEARCH_LADDER_PREY.md section 91) `mem["spend"]`: the memory cells of the
                        # places that made this saccade stop as it is launched, each by its site's share in it (the
                        # weights gathered over the latency, as a share of their largest); a place held elsewhere and not
                        # chosen is kept. The colliculus's quasi-visual cells hold a place "until a saccade occurs or is
                        # cancelled" (Mays & Sparks 1980) and its build-up cells fire "until generation of the saccade"
                        # (Munoz & Wurtz 1995); section 72's cells went on holding the place after the eye had gone
                        # there. Given: that a place's cells stop when its saccade is made. Absent: as section 72 built.
                        ws_ = np.asarray(wsp_, np.float32).ravel()
                        if ws_.size == mmsp_["m"].size:
                            mmsp_["m"] = (mmsp_["m"] * (1.0 - ws_ / float(ws_.max()))).astype(np.float32)
                            mmsp_["spent"] = mmsp_.get("spent", 0) + 1
                    if tr is not None:
                        acc = getattr(self, "tr_acc", None)
                        self.tr_share = acc / acc.sum() if acc is not None and acc.sum() > 1e-9 else None
                        if tr.get("rule") == "need" and self.tr_share is not None:
                            tr.setdefault("pending", []).append([self.tr_share, 0.0])  # read by the head, which knows when it has eaten (organic/gaze_head.py)
                            self.tr_share = None
                        self.tr_acc, self.tr_moved, self.tr_age = None, False, 0
                else:
                    cmd = np.zeros(2, np.float32)
            else:
                self.sac_build = 0.0
                self.sac_w = None
                self.tr_acc = None
                if getattr(self, "babble_saccades", False) and getattr(self, "babble_burst", 0.0) > 1e-9 and not holding:
                    self.sac_cmd, self.sac_left = np.array(cmd, np.float32), float(self.babble_burst)  # a spontaneous saccade runs its course too
        cv = getattr(self, "motor_noise_cv", None)
        if cv:
            # (2026-12-04 07:30) motor noise grows with the command and is nothing without one (signal-dependent noise:
            # Harris & Wolpert 1998; Jones, Hamilton & Wolpert 2002), so a head that sends no command holds still. The
            # constant noise below shook the head by about 0.15 degrees every step of its life, and at this eye's grain
            # that shake changed the light at every site five times more than a talker's own movement did
            cmd = np.asarray(cmd, np.float32)
            cmd = cmd + (self.rng.normal(0, 1.0, 2) * cv * float(np.hypot(cmd[0], cmd[1]))).astype(np.float32)
        else:
            cmd = np.asarray(cmd, np.float32) + self.rng.normal(0, 0.05, 2).astype(np.float32)
        # (2026-12-04 06:00) a command saturates (motor neurons have a top rate): no more than twice what the neck's top
        # speed asks. In ordinary life nothing reaches it; a passive head's map, taught through a model that nothing
        # confirmed, had fed on its own commands and grown to millions
        cap = 2.0 * self.max_speed / 60.0
        n_c = float(np.hypot(cmd[0], cmd[1]))
        if n_c > cap:
            cmd = cmd * (cap / n_c)
        if getattr(self, "body_heat", None) is not None:
            cmd = self.body_heat.gate(cmd)  # (2026-12-03 18:00) the vigor unit, driven by the motors' warmth
        if getattr(self, "neck_body", None) is not None:
            cmd = self.neck_body.gate(self, cmd)  # (2026-12-03 19:15) the neck's body: vigor, brake, capacity, shutdown (organic/body.py)
        lag = getattr(self, "plant_lag", 0.7)  # (2026-12-04 09:15) how slowly the plant follows its command (a neck 0.7; an eye is quicker)
        self.v = lag * self.v + (1.0 - lag) * cmd * 60.0 * self.gain
        sp = float(np.linalg.norm(self.v))
        if sp > self.max_speed:
            self.v *= self.max_speed / sp
        y_lim = getattr(self, "yaw_limit", None)
        if y_lim is None:
            self.yaw = (self.yaw + self.v[0] * self.dt + 180.0) % 360.0 - 180.0
        else:
            # (09:15) an eye in its orbit: the turn stops at the orbit's edge, and the stop is felt as the tilt's is
            want_y = self.yaw + self.v[0] * self.dt
            self.yaw = float(np.clip(want_y, -y_lim, y_lim))
            if self.yaw != want_y:
                if getattr(self, "proprio", False):
                    asked = self.v[0] * self.dt
                    cmd = np.array(cmd, np.float32)
                    cmd[0] *= max(0.0, float((self.yaw - (want_y - asked)) / asked)) if abs(asked) > 1e-9 else 1.0
                self.v[0] = 0.0
        p_lim = getattr(self, "pitch_limit", 60.0)
        want = self.pitch + self.v[1] * self.dt
        self.pitch = float(np.clip(want, -p_lim, p_lim))
        if getattr(self, "proprio", False) and self.pitch != want:
            # (2026-12-03 09:51) the tilt at its stop: the body reports where it is (as organic/orient.py CameraNeck's
            # stop, 03:03), so the command the map learns from is the part carried out and the stop takes the momentum.
            # Without it, in real rooms, every turn into the stop taught the middle row that a tilt moves nothing, the
            # map's height went wrong and the head ended its life looking at the ceiling or the floor (08:53, 09:51:
            # the tilt at its stop 0.84-1.00 of the test time after the life with ears)
            moved = self.pitch - (want - self.v[1] * self.dt)
            asked = self.v[1] * self.dt
            cmd = np.array(cmd, np.float32)
            cmd[1] *= max(0.0, float(moved / asked)) if abs(asked) > 1e-9 else 1.0
            self.v[1] = 0.0
        if getattr(self, "spot_marks", False) and has_spot and self.vision and self.locus is None:
            # (2026-12-09; docs/RESEARCH_LADDER_PREY.md section 67) the sustained cells mark and hold nothing: everything
            # above (what calls a saccade, what holds the gaze, the eye's own saccades) was computed without them.
            # Here, with nothing else standing out, a dark thing at the fixation zone that the eye was called to
            # gives the map a place for the body and the state cell, by the map's own test.
            e2 = e + np.asarray(sf, np.float32).reshape(e.shape) * (self.sal_usual if getattr(self, "sal_usual", None) is not None else 0.2)
            if e2.max() > (4 * self._med(e2) + 0.05) * kh:
                w2 = (e2 / e2.max()) ** 8
                self.locus = (float((w2 * self.cell_dx.ravel()).sum() / w2.sum()), float((w2 * self.cell_dy.ravel()).sum() / w2.sum()))
        return cmd

    def _ei_settle(self, x, a=0.18, self_e=0.6, g=1.0, th=3.0, iters=60):
        """(15:06) The rest state of the map's excitatory sites: their input divided by the map's mean (the shared
        inhibitory pool's divisive normalization: Carandini & Heeger 2012), less a resting threshold of three times
        the mean, plus each site's own recurrent excitation and its neighbours' (a Gaussian of one site), less the
        shared inhibition of all the active sites (Dale's law: the inhibition is its own cells, driven by the total).
        Read on test inputs (15:06): noise and broad change leave nothing active; one place a quarter above the noise
        keeps a bump; of two distant places the stronger alone survives (0.5 against 0.4); two neighbouring places
        share the bump, so the turn lands between them, as the colliculus's averaging saccades do for near targets
        (Ottes et al. 1984). Sixty damped steps."""
        if getattr(self, "K_ei", None) is None:
            gx, gy = self.grid
            yy, xx = np.divmod(np.arange(self.n), gx)
            d2 = (yy[:, None] - yy[None, :]) ** 2 + (xx[:, None] - xx[None, :]) ** 2
            self.K_ei = np.exp(-d2 / 2.0).astype(np.float32)
            np.fill_diagonal(self.K_ei, 0.0)
        x = np.asarray(x, np.float32)
        x = x / (x.mean() + 0.01)
        E = np.zeros(self.n, np.float32)
        for _ in range(iters):
            E = 0.5 * E + 0.5 * np.maximum(x - th + a * (self.K_ei @ E) + self_e * E - g * E.sum(), 0.0)
        return E

    def calibrate(self, patches, cmd, window=60, spans=(10, 30)):
        """Reafference: the fovea's content now against each site's content some steps ago (several spans, so that far
        sites are reached by longer turns); the site where it clearly was moves its command toward the command that
        brought it, scaled to the map's T_REF."""
        if not self.vision:
            return
        re = getattr(self, "reaff", None)
        if re is not None and getattr(self, "calibrate_by_model", False):
            # (2026-12-04 01:50) the map taught through the forward model: how far the view has moved over a turn is the
            # sum of the shifts the forward model predicted from the command's copies (the displacement of one's own
            # movements kept from their corollary discharge: Sommer & Wurtz 2002), not a match of the sites' patches
            # (which failed with the simulated room's camera, 01:45); the site that far from the fovea moves its
            # command toward the mean command of the turn, as before. Slip teaches the forward model, the forward model
            # teaches the map (Jordan & Rumelhart 1992; Wolpert & Kawato 1998). No update for a displacement under half
            # a site (so a forward model still at zero teaches nothing).
            self.cmd_hist.append(np.asarray(cmd, np.float32))
            sh = self.__dict__.setdefault("shift_hist", [])
            sh.append(np.asarray(re.s, np.float32).copy())
            if len(self.cmd_hist) > window:
                self.cmd_hist.pop(0)
            if len(sh) > window:
                sh.pop(0)
            if not self.learning:
                return
            gx, gy = self.grid
            half = 0.5 * min(self.field[0] / gx, self.field[1] / gy)
            for span in spans:
                if len(sh) > span and len(self.cmd_hist) > span:
                    S = np.sum(sh[-span:], axis=0)
                    if float(np.hypot(S[0], S[1])) < half or abs(S[0]) > self.field[0] / 2 or abs(S[1]) > self.field[1] / 2:
                        continue
                    k = int(np.argmin((self.cell_dx.ravel() - S[0]) ** 2 + (self.cell_dy.ravel() - S[1]) ** 2))
                    C = np.sum(self.cmd_hist[-span:], axis=0) / span * (span * self.dt / self.T_REF)
                    self.M[k] += self.map_rate * (C - self.M[k])
            return
        self.cmd_hist.append(np.asarray(cmd, np.float32))
        self.patch_hist.append(patches)
        if len(self.cmd_hist) > window:
            self.cmd_hist.pop(0)
            self.patch_hist.pop(0)
        if not self.learning:
            return
        for span in spans:
            if len(self.patch_hist) > span:
                self._calibrate_span(patches, span)

    def _calibrate_span(self, patches, span):
        """(22:50) How far the whole view has moved since `span` steps ago, from all its sites at once (the shift that best
        lines up the old view with the new: the global flow by which a brain reads its own movement; a single patch at
        the fovea matched the wrong site four times in five, so that the map learned turns a quarter of their size), then
        the site at that offset from the fovea moves its command toward the command that moved the view."""
        gx, gy = self.grid
        old = self.patch_hist[-1 - span].reshape(gy, gx, -1)
        new = patches.reshape(gy, gx, -1)
        best, bs = -1.0, None
        for sy in range(-4, 5):
            for sx in range(-6, 7):
                o = old[max(sy, 0): gy + min(sy, 0), max(sx, 0): gx + min(sx, 0)]
                nw = new[max(-sy, 0): gy + min(-sy, 0), max(-sx, 0): gx + min(-sx, 0)]
                if o.shape[0] * o.shape[1] < 20:
                    continue
                m = float(np.mean(np.sum(o * nw, -1)))
                if m > best:
                    best, bs = m, (sx, sy)
        if bs is None or best < 0.7:
            return
        flat = np.argmin(self.cell_dx.ravel() ** 2 + self.cell_dy.ravel() ** 2)
        y0, x0 = divmod(int(flat), gx)
        y, x = y0 + bs[1], x0 + bs[0]
        if not (0 <= y < gy and 0 <= x < gx):
            return
        k = y * gx + x
        # the mean command since then, as the command that would bring it in the map's T_REF
        C = np.sum(self.cmd_hist[-span:], axis=0) / span * (span * self.dt / self.T_REF)
        self.M[k] += self.map_rate * (C - self.M[k])

    def bind_sound(self, sal, s, level=None):
        """Direction cells tied to the sites where something is seen while it sounds; everything decays slowly."""
        if getattr(self, "bind_sync", False) and level is not None and self.vision:
            # (2026-12-03 03:48) binding by synchrony: what is seen is tied to the sound where its change rises and falls
            # with the sound's level over the last second (the colliculus joins sight and sound that coincide in time,
            # Meredith, Nemitz & Stein 1987; infants link a voice to the face that moves with it, Lewkowicz 2010); the
            # strongest change at the moment of a sound was, in a real room, as often someone walking as the speaker
            a = self.dt / 1.0
            if getattr(self, "sync_c", None) is None:
                self.sync_c, self.sync_l = sal.copy(), float(level)
                self.sync_cov = np.zeros_like(sal)
            dc, dl = sal - self.sync_c, float(level) - self.sync_l
            self.sync_c += a * dc
            self.sync_l += a * dl
            self.sync_cov += a * (dc * dl - self.sync_cov)
            sal = np.maximum(self.sync_cov, 0.0)
        if not self.learning or s is None or not self.vision:
            return
        re = getattr(self, "reaff", None)
        if re is not None and getattr(self, "bind_at_rest", False) and float(np.hypot(re.s[0], re.s[1])) > 0.3:
            # (2026-12-04 02:50) the sound's map is taught only while the head is not turning: during its own turns
            # what is left of its own movement's change stands out at places that have nothing to do with the sound
            # (with the honest eye the map, read directly, swung between right and wrong from exam to exam); vision and
            # what is learned from it are suppressed around the eye's own fast movements (Burr, Morrone & Ross 1994)
            return
        if getattr(self, "saccadic", False) and not getattr(self, "was_still", True):
            return  # (2026-12-04 07:55) what is seen while the head moves does not teach (see act)
        if sal.max() <= 4 * self._med(sal) + 0.05 * (0.0 if getattr(self, "bind_sync", False) else 1.0) or sal.max() <= 0:  # (22:45) nothing stands out in view: nothing to tie the sound to
            return
        v = (sal / sal.max()) ** 8  # the locus the map's competition leaves, not the whole field and its noise
        v = v / (np.linalg.norm(v) + 1e-6)
        self.A += self.sound_rate * np.outer(s, v) - self.sound_decay * self.A
        sc = getattr(self, "scaffold", None)
        if sc is not None and getattr(self, "_hn", None) is not None:
            self.A *= sc["m_dm"]
            sc["B"] += self.sound_rate * np.outer(self._hn, v) - self.sound_decay * sc["B"]
            sc["B"] *= sc["m_im"]
            if sc.get("P") is not None and sc.get("p_in") is not None:
                sc["P"] += self.sound_rate * np.outer(sc["p_in"], v) - self.sound_decay * sc["P"]
                sc["P"] *= sc["m_pm"]
            if sc.get("teach") and sc.get("dend") is not None:
                # the template reaches the somas of the units it is wired back to; their dendrites learn to predict it
                tmpl = np.minimum(v @ sc["m_fb"], 1.0)
                err = np.where(sc["taught"] & sc["alive"], tmpl - sc["dend"], 0.0).astype(np.float32)
                sc["W1"] += self.sound_rate * np.outer(sc["s_in"], err) * sc["m_di"]
                sc["W2"] += self.sound_rate * np.outer(sc["h_raw"], err) * sc["m_ii"]
            if sc.get("supply"):
                wa, wb = (~sc["s_dm"], ~sc["s_im"]) if sc.get("silent") else (1.0, 1.0)
                f = np.minimum(1.0, sc["supply"] / ((np.abs(self.A) * wa).sum(0) + (np.abs(sc["B"]) * wb).sum(0) + 1e-9)).astype(np.float32)
                if sc.get("silent"):  # only working synapses draw on the supply
                    self.A *= np.where(sc["s_dm"], 1.0, f[None, :]).astype(np.float32)
                    sc["B"] *= np.where(sc["s_im"], 1.0, f[None, :]).astype(np.float32)
                else:
                    self.A *= f[None, :]
                    sc["B"] *= f[None, :]


class CameraNeck:
    """(2026-12-03 02:08; docs/EXPERIMENT_ORIENTING.md stage 0 on the page) The head on a flat camera: a window of the
    camera's frame is what the head looks at, and the neck moves the window. The camera's frames are the world (the
    camera is still); the head's sites are read from the frame at their place around the window's centre, the change
    since the last frame there is the independent motion, and the window cannot leave the frame (its centre stays a
    half window from the edges). Degrees become pixels by the camera's field of view (`fov`, horizontal degrees),
    which is a guess; a wrong guess is a body the map recalibrates to by its own movements.

        neck = CameraNeck(head, fov=70.0)
        centre_xy = neck.step(frame)        # frame: (H, W) grey in [0, 1]; returns the window's centre in pixels
    """

    def __init__(self, head, fov=70.0, window=0.5):
        self.head, self.fov, self.window = head, fov, window
        self.before = None

    def _read(self, frame, dx_deg, dy_deg):
        H, W = frame.shape
        ppd = W / self.fov
        cx = W / 2 + (self.head.yaw + dx_deg) * ppd
        cy = H / 2 - (self.head.pitch + dy_deg) * ppd
        inside = (cx >= 0) & (cx < W) & (cy >= 0) & (cy < H)
        vals = frame[np.clip(cy, 0, H - 1).astype(int), np.clip(cx, 0, W - 1).astype(int)]
        return np.where(inside, vals, 0.0).astype(np.float32), inside

    def limits(self, frame):
        H, W = frame.shape
        ppd = W / self.fov
        half = self.window * H / 2
        return max(0.0, (W / 2 - half) / ppd), max(0.0, (H / 2 - half) / ppd)

    def step(self, frame, dt_learn=True):
        frame = np.asarray(frame, np.float32)
        h = self.head
        now, inside = self._read(frame, h.cell_dx, h.cell_dy)
        if self.before is not None and self.before.shape == frame.shape:
            was, _ = self._read(self.before, h.cell_dx, h.cell_dy)
            cm = np.abs(now - was) * inside
        else:
            cm = np.zeros_like(now)
        sal, snd, sc = h.salience(cm, None)
        y0, p0 = h.yaw, h.pitch
        cmd = h.act(sal, snd)
        ly, lp = self.limits(frame)
        if getattr(self, "proprio", True):
            # (2026-12-03 03:03) the neck at its stop: the body reports where it is (proprioception: the muscle spindles
            # and joint receptors give the head's actual position, not the command's), so the command the map learns
            # from is the part of it the body carried out, and the stop absorbs the momentum; without it every babble
            # into the frame's edge taught the map that a turn moves nothing (the view did not shift)
            want = np.array([h.yaw - y0, h.pitch - p0], np.float32)
            h.yaw = float(np.clip(h.yaw, -ly, ly))
            h.pitch = float(np.clip(h.pitch, -lp, lp))
            got = np.array([h.yaw - y0, h.pitch - p0], np.float32)
            for i in range(2):
                if abs(want[i]) > 1e-6 and abs(got[i] - want[i]) > 1e-6:
                    cmd = np.array(cmd, np.float32)
                    cmd[i] *= max(0.0, float(got[i] / want[i]))
                    h.v[i] = 0.0
        else:
            h.yaw = float(np.clip(h.yaw, -ly, ly))
            h.pitch = float(np.clip(h.pitch, -lp, lp))
        if h.learning:
            P = []
            for ox in (-4, -2, 0, 2, 4):
                for oy in (-4, -2, 0, 2, 4):
                    v, _ = self._read(frame, h.cell_dx + ox, h.cell_dy + oy)
                    P.append(v)
            P = np.stack(P, -1).reshape(-1, 25)
            P = P - P.mean(1, keepdims=True)
            P = P / (np.linalg.norm(P, axis=1, keepdims=True) + 1e-8)
            h.calibrate(P, cmd)
        self.before = frame
        H, W = frame.shape
        ppd = W / self.fov
        return W / 2 + h.yaw * ppd, H / 2 - h.pitch * ppd


class MotorHeat:
    """(2026-12-03 18:00; docs/EXPERIMENT_ORIENTING.md stage 1, body signals) The neck's motors warm with effort and
    cool at rest, and their warmth is a sense. A robot's motors fail by heat (Kris and a colleague, 2026-12-02), and a
    muscle's metabolites excite group III/IV afferents that turn the central motor drive down (Amann et al. 2011); here
    nothing is wired to turn it down: one vigor unit scales every command, driven by the warmth afferent through a
    learned weight, and learns by node perturbation (its own noise, Fiete & Seung 2006) from two rewards that are the
    head's own: what lands in the fovea (the drive that makes it look) and the reduction of the warmth's drive
    (homeostatic reinforcement learning: Keramati & Gutkin 2014). Whether it learns to rest when warm, and what that
    costs its looking, is the question.

        heat = MotorHeat(learn=True)
        cmd = heat.gate(cmd)                 # before the head moves
        heat.after(head, fovea_change)       # after: warms or cools, learns
    """

    def __init__(self, learn=True, dt=0.05, heat_rate=0.2, cool_tau=60.0, comfort=0.5, sigma=0.15, rate=0.02, seed=0,
                 innate_w=0.0, look_weight=1.0, heat_weight=4.0):
        self.rng = np.random.default_rng(seed)
        self.learn, self.dt, self.heat_rate, self.cool_tau, self.comfort = learn, dt, heat_rate, cool_tau, comfort
        self.sigma, self.rate, self.look_weight, self.heat_weight = sigma, rate, look_weight, heat_weight
        self.T = 0.0
        self.w, self.b = float(innate_w), 3.0  # vigor = sigmoid(b - w * afferent); born near full vigor
        self.elig_w = self.elig_b = 0.0
        self.r_mean, self.v_prev = 0.0, np.zeros(2, np.float32)
        self.xi, self.g, self.on = 0.0, 1.0, True

    def afferent(self):
        if getattr(self, "lactate_tau", 0) > 0:
            # (2026-12-03 18:56; Kris 18:40: the warmth should be felt as lactate and the body's other processes are)
            # two pools, as a muscle has: lactate and acidity, which rise within seconds of effort and are cleared in
            # tens of seconds (sensed by group III/IV afferents through ASIC3 channels: Light et al. 2008; Amann et al.
            # 2011), and the slow temperature; their afferents are summed by weights the vigor unit learns
            return np.array([max(self.L - self.comfort, 0.0), max(self.T - self.comfort, 0.0)], np.float32)
        return max(self.T - self.comfort, 0.0)

    def gate(self, cmd):
        if not self.on:
            return cmd
        a = self.afferent()
        g = 1.0 / (1.0 + np.exp(-(self.b - float(np.dot(self.w, a)))))
        if self.learn and getattr(self, "noise_tau", 0) > 0:
            # (18:33) the vigor's own variability is slow (held for seconds, an Ornstein-Uhlenbeck drift), so that
            # what it does lasts long enough to warm or cool the motors: exploration noise in motor learning is
            # structured in time (the songbird's LMAN drives slow variability: Olveczky et al. 2005)
            k = self.dt / self.noise_tau
            self.xi = float((1 - k) * self.xi + np.sqrt(2 * k) * self.sigma * self.rng.normal())
        else:
            self.xi = float(self.rng.normal(0, self.sigma)) if self.learn else 0.0
        self.g_mean, self.g = g, float(np.clip(g + self.xi, 0.0, 1.0))
        return np.asarray(cmd, np.float32) * self.g

    def after(self, head, fovea_change):
        """The motors' warmth follows the effort just made; the vigor unit learns from what was seen and what warmed."""
        if not self.on:
            return
        effort = float(np.linalg.norm(head.v - self.v_prev)) / (self.dt * 600.0) + float(np.linalg.norm(head.v)) / 600.0
        self.v_prev = head.v.copy()
        drive_before = float(np.sum(np.square(self.afferent())))
        self.T += self.dt * (self.heat_rate * effort - self.T / self.cool_tau)
        if getattr(self, "lactate_tau", 0) > 0:
            self.L = getattr(self, "L", 0.0) + self.dt * (self.lactate_rate * effort - getattr(self, "L", 0.0) / self.lactate_tau)
        drive_after = float(np.sum(np.square(self.afferent())))
        if not self.learn:
            return
        r = self.look_weight * float(fovea_change) - self.heat_weight * (drive_after - drive_before) / self.dt
        a = self.afferent()
        dg = self.g_mean * (1 - self.g_mean)  # the sigmoid's slope
        decay = np.exp(-self.dt / getattr(self, "elig_tau", 5.0))  # what was done in the last seconds is credited (warmth comes late)
        self.elig_w = decay * self.elig_w + self.xi * dg * (-np.asarray(a, np.float32))
        self.elig_b = decay * self.elig_b + self.xi * dg
        self.w += self.rate * (r - self.r_mean) * self.elig_w
        self.b += self.rate * (r - self.r_mean) * self.elig_b
        self.r_mean += 0.01 * (r - self.r_mean)


class Reafference:
    """(2026-12-03 22:46; the external review's point: the simulated room handed the head the difference between its own
    movement and the world's, by comparing two frames taken from one pose) Telling what the head's own movement does to
    its view from what moves by itself, learned. The eye now gets consecutive frames from a camera that moves.

    - A copy of each command sent to the neck (the corollary discharge; von Holst & Mittelstaedt 1950; Sommer & Wurtz
      2002) is kept as traces at several time constants; a learned linear map F from those traces gives the shift the
      view is about to make (a forward model of the body: the motor's strength and lag are in F, unknown at birth, F
      born zero).
    - Each site compares what it sees now with what lay, before the movement, where its field was going to be
      (predictive remapping of receptive fields: Duhamel, Colby & Goldberg 1992): the previous frame is read at the
      site's place plus the predicted shift. What is left is change the movement does not explain.
    - The error that teaches F is the slip that is left: opponent pairs of correlators read the previous frame a little
      further and a little less far along each axis, at three scales (elementary motion detectors: Hassenstein &
      Reichardt 1956; Borst & Euler 2011); the slip's sign moves F by a delta rule with the command traces (retinal slip
      teaching the gain of a reflex through the cerebellum: Ito 1982; Lisberger 1988; the same error recalibrates the
      vestibulo-ocular reflex under magnifying or reversing spectacles: Miles & Fuller 1974; Gonshor & Melvill Jones
      1976).

        re = Reafference()
        cm = re.change(sample_now, sample_prev, dx, dy, learn)   # samplers: f(dx, dy) -> (values, inside)
        re.sent(cmd)                                             # after the head acts: the command's copy
    """

    def __init__(self, taus=(0.05, 0.1, 0.2, 0.4), dt=0.05, rate=0.03, scales=(1.0, 3.0, 6.0), learn=True):
        self.decay = np.exp(-dt / np.asarray(taus, np.float64))
        self.tr = np.zeros((len(taus), 2))
        self.F = np.zeros((2, 2 * len(taus)))
        self.u = np.zeros(2 * len(taus))
        self.s = np.zeros(2)
        self.rate, self.scales, self.learn = rate, scales, learn
        self.slip = np.zeros(2)
        self.left = self.raw = 0.0  # the last step's change with the prediction, and without it (for reading only)

    def sent(self, cmd):
        """The copy of the command just sent: its traces, and the shift the view is predicted to make by the next frame."""
        c = np.asarray(cmd, np.float64)
        self.tr = self.decay[:, None] * self.tr + (1 - self.decay)[:, None] * c[None, :]
        self.u = self.tr.ravel()
        if getattr(self, "field", None) is not None:
            # (2026-12-05 04:06) a gain field: the model's weights are a blend of several sets, each for a range of
            # some felt quantity (`field`: how much each set counts now, summing to one); see `change`
            self.g = np.asarray(self.field, np.float64)
            self.F = np.tensordot(self.g, self.Fg, 1)
        c = 2.0 * max(self.scales)
        self.s = np.clip(self.F @ self.u, -c, c)  # (04:25) no shift is predicted beyond twice what the motion detectors span
        return self.s

    def change(self, sample_now, sample_prev, dx, dy, learn=True):
        """The change at each site that the head's own movement does not explain; F learns from the slip left."""
        # (2026-12-04 09:15) `vor`: the predicted shift has already been taken out by a movement of the eye (the
        # vestibulo-ocular reflex: organic/gaze.py), so the last frame is read where it was, and what slips teaches F
        # (13:20) ... as far as the eye could turn: `applied` is the part of the predicted shift the eye carried out
        # (all of it, unless the orbit's edge stopped it); the last frame is read at the rest, so that what slips is
        # always the prediction's error. (Before: no teaching at the stop; then a gain grown too large, which sends the
        # eye to the stop every time, could never be corrected, and in the real rooms the reflex ran away to 5 times
        # the true turn or lost its sign, and took the eye's map with it)
        if getattr(self, "vor", False):
            ap = getattr(self, "applied", None)
            s0, s1 = (0.0, 0.0) if ap is None else (float(self.s[0] - ap[0]), float(self.s[1] - ap[1]))
        else:
            s0, s1 = float(self.s[0]), float(self.s[1])
        now, m1 = sample_now(dx, dy)
        prev, m0 = sample_prev(dx + s0, dy + s1)
        m = m0 & m1
        cm = np.abs(now - prev) * m
        # (2026-12-07 23:40; docs/RESEARCH_LADDER_PREY.md sections 45-46) `teach_gate` (absent: the head as it was):
        # below a quality of picture nothing is taught and nothing fades. Found at dusk: with a noisy picture the
        # slip reads less of a true shift (its two half-detectors share the noise), the lesson shrinks, the fading
        # goes on as before, and the model of the eye's own movement is taught down (0.93 to 0.69-0.78 of its turns
        # in an hour). What animals have: the gaze-holding reflex adapts only when the target's contrast is high,
        # and in the dark what was learned is kept, not lost (Miles & Lisberger 1981; Mahfuz et al. 2018). Here the
        # quality is the picture's contrast over its own noise: the spread of light across the sites, over the
        # least change between two frames that the last seconds have shown (a floor: what is left when nothing
        # moves). `teach_gate` = (shut at or under, open at or over) that ratio. Given: that such a gate exists and
        # its two numbers. In full light the floor is near nothing and the gate stays open.
        tg, tq = getattr(self, "teach_gate", None), 1.0
        if tg is not None:
            mm = np.asarray(m, bool)
            if mm.sum() >= 8:
                con = float(np.std(now[mm]))
                self.tg_con = con if getattr(self, "tg_con", None) is None else self.tg_con + 0.02 * (con - self.tg_con)
                nz = float(np.median(np.abs(now - prev)[mm]))
                self.tg_noise = nz if getattr(self, "tg_noise", None) is None else min(nz, self.tg_noise * 1.01 + 1e-6)
            if getattr(self, "tg_noise", None) is not None:
                tq = float(np.clip((self.tg_con / (self.tg_noise + 1e-6) - tg[0]) / (tg[1] - tg[0]), 0.0, 1.0))
            self.teach_q = tq
        sn = int(getattr(self, "sub_n", 0) or 0)
        if sn > 1:
            # (2026-12-06 18:07; docs/RESEARCH_LADDER_PREY.md section 25) `sub_n`: a site is a receptive field, not a
            # point. As first written each site read the picture at its centre alone (a point under a degree wide,
            # the sites 3.75 degrees apart), so a small thing moving through the field changed a site's light only
            # when one of its edges passed that point: a prey crossing at 10 degrees a second was seen on four steps
            # in ten (experiments/orient_eye_exam.py). Here the field is read at sub_n x sub_n points spread over
            # it, each point's change is taken by itself, and the site pools them (`sub_pool`: their mean, or the
            # largest): the retina's transient cells pool rectified subunits and so answer to movement anywhere
            # inside their field (Victor & Shapley 1979; Demb et al. 2001; they sum the subunits: taking the largest is
            # our choice, the mean lost small things under the map's threshold). Heads kept before read points, as they did.
            ux, uy = np.unique(np.round(dx, 3)), np.unique(np.round(dy, 3))
            px = float(np.median(np.diff(ux))) if len(ux) > 1 else 3.75
            py = float(np.median(np.diff(uy))) if len(uy) > 1 else px
            off = (np.arange(sn) - (sn - 1) / 2.0) / sn
            acc, cnt, top = np.zeros(len(dx)), np.zeros(len(dx)), np.zeros(len(dx))
            for a_ in off:
                for b_ in off:
                    n_, k1_ = sample_now(dx + a_ * px, dy + b_ * py)
                    p_, k0_ = sample_prev(dx + a_ * px + s0, dy + b_ * py + s1)
                    k_ = k0_ & k1_
                    c_ = np.abs(n_ - p_) * k_
                    acc, cnt, top = acc + c_, cnt + k_, np.maximum(top, c_)
            m = cnt > 0
            cm = (top if getattr(self, "sub_pool", "mean") == "max" else acc / np.maximum(cnt, 1)).astype(np.float32) * m
        self.left = float(cm.sum() / max(1, m.sum()))
        if getattr(self, "suppress", False):
            # (2026-12-03 23:42) what prediction cannot cancel is expected, and turned down: each site keeps the usual
            # size of what is left at it per degree of predicted shift, and its spread, and lets through only what
            # stands above the usual by 2.5 spreads (vision's gain falls around the eye's own fast movements, driven by
            # the corollary discharge: saccadic suppression, Burr, Morrone & Ross 1994; the rule is the project's own
            # adaptation to a signal's statistics, as the ear's evidence floor). At rest nothing is taken away.
            mag = float(np.hypot(self.s[0], self.s[1]))
            if getattr(self, "sup_m", None) is None:
                self.sup_m, self.sup_s = np.zeros(len(cm)), np.zeros(len(cm))
            self.unexplained = cm
            if mag > 0.3:
                if self.learn and learn:
                    r = cm / mag
                    self.sup_m += 0.02 * (r - self.sup_m)
                    self.sup_s += 0.02 * (np.abs(r - self.sup_m) * 1.2533 - self.sup_s)
                self.unexplained = np.maximum(cm - (self.sup_m + 2.5 * self.sup_s) * mag, 0.0) * m
                if not getattr(self, "suppress_teacher_only", False):
                    cm = self.unexplained
            self.passed = float(self.unexplained.sum() / max(1, m.sum()))
        if self.learn and learn and float(self.u @ self.u) > 1e-6:
            # the slip left, read on a denser set of points around the sites (five to a site)
            ox = np.concatenate([dx, dx + 3, dx - 3, dx, dx])
            oy = np.concatenate([dy, dy, dy, dy + 3, dy - 3])
            n2, k1 = sample_now(ox, oy)
            e = np.zeros(2)
            # `still_is_still` (2026-12-04 23:55): a motion detector answers to change in time, and to nothing in a
            # picture that stands still (Hassenstein & Reichardt 1956). These correlators, as first written, did answer
            # on a still picture: the two readings differ by the picture's own unevenness, and their ratio was taken as
            # slip (read step by step in the person's head, experiments/orient_gaze_reflex.py: nine teaching moments in
            # ten came with the neck all but still, command traces fading, mean "slip" 0.12 against 0.2 while turning;
            # they pulled the reflex down and twice through zero). With the option the slip reported is no more than
            # the change between the two pictures supports (for a plain shift the two are equal, so nothing is lost).
            sis, mirror = getattr(self, "still_is_still", False), getattr(self, "mirror", False)
            if sis or mirror:
                p0, k0 = sample_prev(ox + s0, oy + s1)
            for d in self.scales:
                for ax in range(2):
                    sh = np.zeros(2)
                    sh[ax] = d
                    pp, kp = sample_prev(ox + s0 + sh[0], oy + s1 + sh[1])
                    pm, km = sample_prev(ox + s0 - sh[0], oy + s1 - sh[1])
                    k = k1 & kp & km
                    if mirror:
                        # `mirror` (2026-12-05 00:52): each pair of points is read by two half-detectors that mirror
                        # each other (this point now against that one before, and that one now against this one
                        # before), as Hassenstein & Reichardt's correlator is built; on a still picture the two halves
                        # read the same two lights and cancel exactly. As first written each point now was compared
                        # with the earlier picture on either side of it (three points, not two), and the picture's own
                        # unevenness was read as slip: in a still room, nothing moving, up to 0.7 sideways and 0.8 up
                        # and down, as much as a true turn of 0.6 degrees gives (measured 00:50)
                        nm_, kn = sample_now(ox - sh[0], oy - sh[1])
                        np_, kq = sample_now(ox + sh[0], oy + sh[1])
                        k = k & kn & kq & k0
                        if k.sum() < getattr(self, "min_points", 50):
                            continue
                        rp = float((np.abs(n2 - pp) + np.abs(nm_ - p0))[k].mean())
                        rm = float((np.abs(n2 - pm) + np.abs(np_ - p0))[k].mean())
                    else:
                        if k.sum() < getattr(self, "min_points", 50):
                            continue
                        rp, rm = float(np.abs(n2 - pp)[k].mean()), float(np.abs(n2 - pm)[k].mean())
                    # `floor` (2026-12-04 14:10): a motion detector's answer grows with contrast; with none (a dim or
                    # blank view) the two readings differ by nothing but noise, and their ratio is then a coin's toss
                    # at full size. The floor (as large as the eye's own grain of light) lets that fade instead
                    r = (rp - rm) / (rp + rm + getattr(self, "floor", 1e-6))
                    if sis:
                        kk = k & k0
                        b = 2.0 * float(np.abs(n2 - p0)[kk].mean()) / (rp + rm + getattr(self, "floor", 1e-6)) if kk.sum() >= getattr(self, "min_points", 50) else 0.0
                        r = float(np.clip(r, -b, b))
                    e[ax] += r
            self.slip = e
            uu = float(self.u @ self.u)
            if getattr(self, "field", None) is not None and getattr(self, "g", None) is not None:
                # each set is taught and fades as far as it was in use for the prediction being corrected
                g = self.g
                self.Fg -= tq * self.rate * g[:, None, None] * np.outer(e, self.u)[None] / (0.02 + float(g @ g) * uu)
                self.Fg *= 1.0 - tq * getattr(self, "forget", 2e-4) * uu / (0.02 + uu) * g[:, None, None]
                self.F = np.tensordot(g, self.Fg, 1)
                return cm.astype(np.float32)
            self.F -= tq * self.rate * np.outer(e, self.u) / (0.02 + uu)
            if sis or mirror:
                # ... and synapses fade as far as they are in use (the same measure as the rule's own): through the long
                # tail of a command's traces the old fading, a fixed share each taught step, took most of a model away
                # in a life (5,000 such steps at 2e-4)
                self.F *= 1.0 - tq * getattr(self, "forget", 2e-4) * uu / (0.02 + uu)
                return cm.astype(np.float32)
            # (2026-12-04 04:25) synapses that nothing confirms fade (a slow decay), so a model fed slip that has nothing
            # to do with its commands settles near "my commands move nothing" instead of wandering off (a passive head's
            # model had reached shifts of tens of degrees a step, beyond anything its motion detectors can report)
            self.F *= 1.0 - getattr(self, "forget", 2e-4)
        return cm.astype(np.float32)
