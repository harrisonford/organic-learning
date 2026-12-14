"""A head as a person's: an eye that jumps inside what the camera sees, on a neck that follows slowly (2026-12-04 09:15;
Kris 09:05: "prefiero que sea una cabeza como un ser humano no como una lechuza, entonces es cuello con movimientos
lentos y movimientos sacádicos dentro de lo que ve la cámara"; docs/EXPERIMENT_ORIENTING.md).

The camera is fixed to the head and sees wide. The EYE is a window in the camera's frame (60 by 40 degrees of it), held
at a place in its orbit; it moves in saccades (organic/orient.py CollicularHead with `saccadic`: latency, a short burst,
rest; nothing seen in movement drives or teaches), quick as an eye is (a burst of 0.1 s, a plant that follows its
command at once), and stops at the orbit's edge. The NECK turns the camera, slowly, and only when the eye has come to
rest far from the middle of its orbit (beyond the range people cover with the eyes alone, about 15 degrees: Stahl
1999): then it makes one slow movement that brings the head to where the eye looks (gaze shifts made of an eye saccade
and a head movement that follows: Bizzi, Kalil & Tagliasco 1971; Guitton 1992; Freedman & Sparks 1997).

While the neck turns, the eye turns back in its orbit by what the neck's movement is predicted to do to the view, so
the gaze stays where it was (the vestibulo-ocular reflex). The prediction is a forward model from the copies of the
neck's commands (organic/orient.py Reafference, `vor`), born knowing nothing; what still slips across the eye teaches it
(retinal slip teaching the reflex's gain: Ito 1982; Miles & Fuller 1974). In this version the copy of the command
stands where the canals would; the reflex's output moves the eye exactly (the eye's own plant is not in its path).

The ears are on the head, the eye is not: a sound's direction is known from the head, a sight's from the eye. Cells of
the eye's place in its orbit multiply the sound's direction cells before the sound's map (`eye_pos_cells`; in the
monkey's colliculus the auditory fields move with the eyes: Jay & Sparks 1984; gain fields: Zipser & Andersen 1988;
Pouget & Sejnowski 1997), and the same Hebbian rule ties those products to the sites where something is seen.

Given (laid out, as a newborn's reflexes are): the eye leads and the neck recentres it beyond the eye-only range; the
reflex's path. Learned: the eye's motor map and its own forward model; the reflex's gain; the neck's map (how far a
command turns the head, read from how far the reflex had to turn the eye back); the sound's map with the eye's place.

    head = GazeHead(seed=0)                # organic/gaze_head.py (organic/gaze.py is the reading gaze, another thing)
    out = head.step(room, learn=True)      # one 50 ms step in a SimRoom (organic/sim_room.py)
"""
import numpy as np

from organic.orient import CollicularHead, Reafference


class EyeInOrbit(CollicularHead):
    """The eye: the colliculus's head with the eye's place in its orbit multiplying the sound's direction cells."""
    pos_c = None
    head_cols = None  # (2026-12-04 18:00) `head_centred`: the azimuths, from the head, of the sound map's columns

    def salience(self, change_map, ild):
        """With `head_cols`: the sound's map is kept in the head's coordinates, where the ears are, and read through
        the eye's place in its orbit: the eye's column at an azimuth reads the head's column that much further by the
        eye's place (in the monkey's colliculus the auditory fields move with the eyes: Jay & Sparks 1984; a sound's
        place from the head less the eye's place: Groh & Sparks 1992). The shift is given, not learned (the cells of
        the eye's place of 09:15, which were to learn it, learned a bias instead). Without it the sight that teaches a
        sound was written where the eye happened to be looking: in real rooms the map formed in three lives of nine,
        and read along three lives it never formed and was at times inverted."""
        if getattr(self, "net", None) is not None:
            self.net.ild = ild  # (docs/RESEARCH_CONNECTOME.md section 6) what the ears give now, for the wired network
        if self.head_cols is None:
            return super().salience(change_map, ild)
        sal = change_map.ravel().astype(np.float32).copy() if self.vision else np.zeros(self.n, np.float32)
        s = self.dir_cells(ild)
        gx, gy = self.grid
        if s is None:
            return sal, np.zeros(self.n, np.float32), None
        if getattr(self, "s_mean", None) is None:
            self.s_mean = s.copy()
        self.s_mean += getattr(self, "s_mean_rate", 0.01) * (s - self.s_mean)
        s = s - self.s_mean
        sc = getattr(self, "scaffold", None)
        if sc is not None:
            # (2026-12-08; docs/RESEARCH_DEPTH.md D21) the second route on the standard head: the units between reach
            # the head's columns as the direction cells do, every column's inputs held to one norm together
            hn = self._hn = self._scaffold_forward(s)
            cut = getattr(self, "route_cut", None)
            a = s @ self.A if cut != "direct" else 0.0
            b = hn @ sc["B"] if cut != "between" else 0.0
            hcol = np.maximum((a + b) / (np.sqrt((self.A ** 2).sum(0) + (sc["B"] ** 2).sum(0)) + 1e-6), 0).astype(np.float32)
            if self.learning:
                sc["steps"] += 1
                if sc["steps"] % int(60 / self.dt) == 0:
                    self._scaffold_prune()
        else:
            hcol = np.maximum(s @ (self.A / (np.linalg.norm(self.A, axis=0, keepdims=True) + 1e-6)), 0)
        row = np.interp(self.cell_dx[0] + self.yaw, self.head_cols, hcol, left=0.0, right=0.0)
        snd = np.zeros((gy, gx), np.float32)
        snd[gy // 2 - 1: gy // 2 + 1] = row  # no height heard: at the eye's own level (organic/orient.py sound_horizon)
        return sal, snd.ravel(), s

    def grow_sheet(self, patch=(6, 4), day=300.0, rules=1):
        """(2026-12-12; docs/RESEARCH_NEUROGENESIS.md sections 4, 5 and 8; Kris: the birth of neurons is part of the
        model, by local rules and no timetable) `sheet`: the eye's map is born as a patch of sites at the middle of
        its window and grows at its rim. Call before the head has lived. Every place beside a living site holds a
        progenitor; which become sites, when, how many and which live is left to the rules in `sheet_step`.
        Given: the patch at birth (the species' baseline), that the rim is where cells are made (as in the fish's
        tectum: Raymond & Easter 1983), the rules and their numbers (set once, below). `day`: seconds of this head's
        life that stand for a day of the larva's (mine: the larva's hunting ripens over some eleven days, this
        head's orienting over an hour). Times from the sources: a newborn is tuned in four days (Boulanger-Weill et
        al. 2017), it must be used within its first five (Hall & Tropepe 2018); a progenitor keeps what drove it
        for a day (activity acts on the tectum's progenitors over hours to a day: Sharma & Cline 2010; Bestman et
        al. 2012; first set to a minute, which was mine and wrong). Mine: how much unbraked drive commits a
        progenitor (10 s), how long its neighbours are held back (a day), how long a coincidence takes to make a
        point the cell's own (5 s), how much use keeps it (5 s), what counts as active (a quarter of standing
        out)."""
        gx, gy = self.grid
        alive = np.zeros((gy, gx), bool)
        x0, y0 = (gx - patch[0]) // 2, (gy - patch[1]) // 2
        alive[y0: y0 + patch[1], x0: x0 + patch[0]] = True
        nb = []  # each place's touching places (eight, fewer at the window's edge)
        for j in range(gy):
            for i in range(gx):
                nb.append(np.array([jj * gx + ii for jj in range(max(0, j - 1), min(gy, j + 2)) for ii in range(max(0, i - 1), min(gx, i + 2)) if (ii, jj) != (i, j)], int))
        n = self.n
        self.alive = alive.ravel().copy()
        self.sheet = {"nb": nb, "pts": np.where(self.alive, 9.0, 0.0), "age": np.where(self.alive, np.inf, 0.0), "use": np.zeros(n), "x": np.zeros(n), "hold": np.zeros(n),
                      "commit": 10.0, "leak": day, "hold_s": day, "syn": 5.0, "window": 5.0 * day, "use_min": 5.0, "theta": 0.25, "points": 9.0,
                      "born": 0, "died": 0, "log": [], "t": 0.0, "rules": rules}

    def sheet_step(self, raw, sal, snd, learn=True):
        """(the same sections) One step of the growing sheet; returns what the living sites carry of `sal` and `snd`.
        `raw`: what is seen to change at every place of the window, living or not (the afferents are there before the
        cells: the camera sees its whole window from birth).
        - A progenitor (a place with no site, touching a living one) is excited by the afferent activity at its own
          place, by sight or called up by sound (activity in a developing tectum turns progenitors into neurons:
          Sharma & Cline 2010; Bestman et al. 2012), and held back by the activity of the grown sites it touches (the
          cells made put a brake on their progenitors: Wu et al. 2003; Song et al. 2012). What is left adds up, and
          leaks; when it is enough the progenitor commits: a site is born there.
        - A cell that commits holds the progenitors touching it back for a while (Notch and Delta: Dong et al. 2012;
          Dray et al. 2021).
        - A newborn site holds none of its input points. The grown sites it touches excite it (GABA excites the young
          neuron: Ge et al. 2006); while it is so excited and something changes at its own place, a point becomes its
          own, one at a time (it wires to what it touches and fires with; without the eye it joins poorly:
          Boulanger-Weill et al. 2017). Its answer to sight is the share of its points it holds; what sound calls up
          there likewise. Its synapses onto the eye's command begin at its grown neighbours' gain (a contact makes a
          connection: Witvliet et al. 2021) and are taught as any site's.
        - A young site that is not driven through its own points for long enough within its window dies; the place
          holds a progenitor again (Tashiro et al. 2006; Hall & Tropepe 2018). Sites present at birth do not die.
        Nothing here says which places grow: only where something happens that no grown site answers."""
        sh, al = self.sheet, self.alive
        gain = sh["pts"] / sh["points"]
        out_sal, out_snd = sal * gain, snd * gain
        if not (learn and self.learning):
            return out_sal.astype(np.float32), out_snd.astype(np.float32)
        dt = self.dt
        sh["t"] += dt
        # (2026-12-12 21:00, mended after the build's first check: section 8) "something happens at this place" is the
        # map's own test of standing out (a change over four times the window's middle value and a floor:
        # organic/orient.py), and what sound calls up counts as the map counts it, against its strongest place; my
        # first scale (the map's usual level, 0.2) was far above what the camera's change gives at a place
        raw_, snd_ = np.asarray(raw, float).ravel(), np.asarray(snd, float).ravel()
        smax = float(snd_.max())
        aff = np.clip(raw_ / (4.0 * float(np.median(raw_)) + 0.05) + (snd_ / smax if smax > 0 else 0.0), 0.0, 1.0)  # the afferents' activity at every place
        act_ = aff * gain  # what the living sites carry of it
        sh["aff"] = aff
        grown = al & (sh["pts"] >= sh["points"])
        nb = sh["nb"]
        r2 = sh.get("rules", 1) == 2

        def around(k):
            """What the sites touching place k bring to it. Rules 1 (section 8): the mean of what its grown neighbours
            carry (sites with all their points); a site with fewer counts for nothing. Rules 2 (2026-12-13; section
            11, the mend: a young or half-joined neuron already acts on its targets and on the progenitors beside it:
            Temprana et al. 2015; Liu et al. 2005; Dong et al. 2012): every living neighbour counts by the points it
            holds: the sum of what they carry over the points they hold together, or over one whole site's worth if
            they hold less (so that a neighbour with one point is not a whole neighbour). With every neighbour whole
            the two are the same number."""
            if r2:
                q = nb[k][al[nb[k]]]
                return float(act_[q].sum() / max(float(gain[q].sum()), 1.0)) if len(q) else 0.0
            g_ = nb[k][grown[nb[k]]]
            return float(act_[g_].mean()) if len(g_) else 0.0
        sh["hold"] = np.maximum(0.0, sh["hold"] - dt)
        rim = [k for k in np.flatnonzero(~al) if al[nb[k]].any()]
        born = []
        drive = {}
        for k in rim:
            if sh["hold"][k] > 0:
                continue
            drive[k] = aff[k] * (1.0 - around(k))
        if sh.get("shuffle") and len(drive) > 1:
            # (2026-12-13; docs/RESEARCH_NEUROGENESIS.md section 11, a control, off unless asked for) the drives of this
            # step dealt out among the free progenitors at random: as much is born, and not where something happens
            ks = list(drive)
            vals = [drive[k] for k in ks]
            for k, j in zip(ks, sh["rng"].permutation(len(ks))):
                drive[k] = vals[j]
        for k, dr in drive.items():
            sh["x"][k] += dt * (dr / sh["commit"] - sh["x"][k] / sh["leak"])
            if sh["x"][k] >= 1.0:
                born.append(k)
        for k in born:
            if sh["hold"][k] > 0:  # a neighbour committed on this same step
                continue
            g_ = nb[k][grown[nb[k]]]
            topo = np.stack([self.cell_dx.ravel(), self.cell_dy.ravel()], 1) / (60.0 * self.T_REF)
            if len(g_):
                den = (topo[g_] ** 2).sum(1)
                gn = float(np.median((self.M[g_] * topo[g_]).sum(1)[den > 1e-9] / den[den > 1e-9])) if (den > 1e-9).any() else 0.33
                self.M[k] = (topo[k] * gn).astype(np.float32)
            al[k], sh["pts"][k], sh["age"][k], sh["use"][k], sh["x"][k] = True, 0.0, 0.0, 0.0, 0.0
            sh["born"] += 1
            sh["log"].append((round(sh["t"], 1), int(k), "born"))
            for q in nb[k]:
                if not al[q]:
                    sh["hold"][q], sh["x"][q] = sh["hold_s"], 0.0
        young = np.flatnonzero(al & np.isfinite(sh["age"]))
        for k in young:
            sh["age"][k] += dt
            amb = around(k)
            if sh["pts"][k] < sh["points"] and amb > sh["theta"] and aff[k] > sh["theta"]:
                sh["pts"][k] = min(sh["points"], sh["pts"][k] + dt / sh["syn"])
            if (sh["pts"][k] / sh["points"]) * aff[k] > sh["theta"]:
                sh["use"][k] += dt
            if sh["age"][k] >= sh["window"]:
                if sh["use"][k] < sh["use_min"] and not sh.get("no_death"):  # `no_death`: section 11's control, off unless asked for
                    al[k], sh["pts"][k], sh["x"][k] = False, 0.0, 0.0
                    sh["died"] += 1
                    sh["log"].append((round(sh["t"], 1), int(k), "died"))
                sh["age"][k] = np.inf  # past its window: a grown site, or gone
        if r2:
            # rules 2: a site kept at its window's end goes on taking its points as before (a new neuron's inputs go
            # on forming long after its survival is decided: Zhao et al. 2006; Toni et al. 2007; Sailor et al. 2016;
            # the tectum's receptive fields sharpen for two weeks: Boulanger-Weill & Sumbre 2019)
            for k in np.flatnonzero(al & ~np.isfinite(sh["age"]) & (sh["pts"] < sh["points"])):
                if around(k) > sh["theta"] and aff[k] > sh["theta"]:
                    sh["pts"][k] = min(sh["points"], sh["pts"][k] + dt / sh["syn"])
        return out_sal.astype(np.float32), out_snd.astype(np.float32)

    def bind_sound(self, sal, s, level=None):
        if self.head_cols is None:
            return super().bind_sound(sal, s, level)
        if not self.learning or s is None or not self.vision:
            return
        if getattr(self, "saccadic", False) and not getattr(self, "was_still", True):
            return
        gx, gy = self.grid
        seen_from = getattr(self, "yaw_seen", self.yaw)
        if getattr(self, "bind_sync", False) and level is not None:
            # (2026-12-05 22:10; docs/RESEARCH_DEPTH.md D15) the teacher by synchrony, in the head's columns: what is seen
            # teaches the sound's place where its change rises and falls with the sound's level over the last second
            # (the colliculus joins what coincides in time: Meredith, Nemitz & Stein 1987; only concordant pairs
            # instruct: Xu et al. 2012), not wherever the strongest change happens to be while something sounds
            raw = np.interp(self.head_cols - seen_from, self.cell_dx[0], sal.reshape(gy, gx).max(0), left=0.0, right=0.0)
            a = self.dt / 1.0
            if getattr(self, "sync_c", None) is None or len(self.sync_c) != len(raw):
                self.sync_c, self.sync_l, self.sync_cov = raw.copy(), float(level), np.zeros_like(raw)
            dc, dl = raw - self.sync_c, float(level) - self.sync_l
            self.sync_c += a * dc
            self.sync_l += a * dl
            self.sync_cov += a * (dc * dl - self.sync_cov)
            cov = np.maximum(self.sync_cov, 0.0)
            if cov.max() <= 6 * cov.mean() or cov.max() <= 1e-6:  # one place must stand out among the columns
                return
            v = (cov / cov.max()) ** 8
            n = float(np.linalg.norm(v))
            if n < 1e-6:
                return
            self.A += self.sound_rate * np.outer(s, v / n) - self.sound_decay * self.A
            return
        if sal.max() <= 4 * self._med(sal) + 0.05 or sal.max() <= 0:
            return
        prof = ((sal / sal.max()) ** 8).reshape(gy, gx).max(0)  # the locus's azimuth, in the eye's columns
        # where the eye WAS when it saw this (21:55: read after the eye had acted, a saccade just begun wrote the locus
        # that saccade's first step further out)
        v = np.interp(self.head_cols - seen_from, self.cell_dx[0], prof, left=0.0, right=0.0)  # written where it is from the head
        n = float(np.linalg.norm(v))
        if n < 1e-6:
            return
        self.A += self.sound_rate * np.outer(s, v / n) - self.sound_decay * self.A
        sc = getattr(self, "scaffold", None)
        if sc is not None and getattr(self, "_hn", None) is not None:  # the same lesson for every synapse onto a column
            self.A *= sc["m_dm"]
            sc["B"] += self.sound_rate * np.outer(self._hn, v / n) - self.sound_decay * sc["B"]
            sc["B"] *= sc["m_im"]

    def dir_cells(self, ild):
        s = super().dir_cells(ild)
        if s is None or self.pos_c is None:
            return s
        g = np.exp(-0.5 * ((self.yaw - self.pos_c) / (self.pos_c[1] - self.pos_c[0])) ** 2).astype(np.float32)
        x = np.outer(g, s).ravel()
        return x / (np.linalg.norm(x) + 1e-6)


class GazeHead:
    T_NECK = 0.6    # the time a neck command is held (a slow head movement)
    EYE_ONLY = 15.0  # degrees from the orbit's middle the eye covers alone (Stahl 1999: about 18)

    def __init__(self, seed=0, n_bands=16, eye_field=(60.0, 40.0), orbit=(26.0, 20.0), neck_speed=60.0, eye_speed=400.0,
                 eye_pos_cells=0, motor_noise_cv=0.1, born_gain=0.33, dt=0.05, head_centred=True, born_reflex=None, grid=(16, 10), n_dir=32):
        # spontaneous saccades up to about 15 degrees (most of a person's are smaller: Bahill, Adler & Stark 1975)
        # (2026-12-05 08:18) `grid`, `n_dir`: the head's size (the map's sites across and up; the ears' direction cells),
        # for the lives at several sizes (experiments/orient_gaze.py GRID, N_DIR). 16 by 10 and 32 is the head of every
        # result before that.
        e = EyeInOrbit(n_bands=n_bands, n_dir=n_dir, seed=seed, field=eye_field, grid=tuple(grid), fovea=7.5, dt=dt, babble=150.0,
                       max_speed=eye_speed, born_gain=born_gain)
        e.T_REF = 0.1  # an eye's saccade
        topo = np.stack([e.cell_dx.ravel(), e.cell_dy.ravel()], 1) / (60.0 * e.T_REF)
        e.M = (topo * born_gain + e.rng.normal(0, 0.05, (e.n, 2))).astype(np.float32)
        e.plant_lag, e.yaw_limit, e.pitch_limit = 0.2, orbit[0], orbit[1]
        # (2026-12-06 06:57) the saccade goes where the map's activity has gathered over its latency (organic/orient.py
        # `sac_sum`): the standard head from this date; heads kept before it have no such attribute and act as they did
        e.sac_sum = 1.0
        # (2026-12-06 12:40, 12:54) `hold_floor` (organic/orient.py): a floor under the fixation zone's hold, so that it
        # cannot hold for ever on a scene where nothing changes. Left at 0 (no floor, the head as it always was):
        # read on three adults among prey, the head with the floor searches more and catches less (sight alone 0.06,
        # 0.31, 0.31 a minute against 0.50, 0.62, 0.50; in the dark 0.62, 0.50, 0.69 against 0.69, 0.75, 0.94). Holding
        # the gaze where the last thing was sensed is this head's way of sitting and waiting, and prey come back.
        e.hold_floor = 0.0
        # (2026-12-06 14:41; docs/RESEARCH_LADDER_PREY.md section 17) two inborn reflexes that keep the gaze near level,
        # part of the standard head from this date (read on six kept adults: the gaze's height error from 21-50
        # degrees to 8-14 among people with the bearing unchanged, and under 9 among prey with more caught): a
        # saccade with no reason to go up or down goes to the orbit's middle in height, and the neck's tilt
        # returns to level over five seconds. Heads kept before this have neither and act as they did.
        e.recentre_v = True
        self.level_tau = 5.0
        for k in ("babble_saccades", "fixation_hold", "proprio", "sound_horizon", "sound_yaw_only", "sound_scaling", "saccadic"):
            setattr(e, k, True)
        e.s_mean_rate, e.motor_noise_cv = 0.001, motor_noise_cv
        # its own saccades' shifts, for its motor map. (11:25) The copies of its commands are kept at an eye's pace
        # (0.01 to 0.3 s): with the neck's (0.05 to 0.4 s) its model reached 0.2 of its true turns in 4.5 minutes and
        # stayed near 0.5-0.6 after an hour, with these 0.72 in 4.5 minutes
        e.reaff = Reafference(taus=(0.01, 0.03, 0.1, 0.3), scales=(1.0, 3.0, 6.0, 12.0), dt=dt)
        # (2026-12-06 18:59; docs/RESEARCH_LADDER_PREY.md sections 25-26) a site of the eye's map reads its field at 3 x 3
        # points and pools their changes by the largest (organic/orient.py `sub_n`), part of the standard head from
        # this date: as first written a site read one point of the picture and a small moving thing was seen on four
        # steps in ten. Heads kept before this read points and act as they did (SUBUNITS=0 gives that eye).
        e.reaff.sub_n, e.reaff.sub_pool = 3, "max"
        e.calibrate_by_model = True
        self.eye, self.dt, self.orbit = e, dt, np.asarray(orbit, np.float64)
        self.rng = np.random.default_rng(seed + 77)
        # the eye's place in its orbit, as cells (a few broad ones across the orbit), multiplying the direction cells
        if head_centred and not eye_pos_cells:
            half = orbit[0] + eye_field[0] / 2  # as far to a side as the eye can ever see
            step = eye_field[0] / grid[0]
            e.head_cols = np.arange(-half + step / 2, half, step)
            e.A = np.zeros((e.A.shape[0], len(e.head_cols)), np.float32)
        if eye_pos_cells:
            e.pos_c = np.linspace(-orbit[0], orbit[0], eye_pos_cells)
            e.A = np.zeros((e.A.shape[0] * eye_pos_cells, e.n), np.float32)
        # the neck
        self.neck_yaw, self.neck_pitch, self.vn = 0.0, 0.0, np.zeros(2)
        self.neck_speed, self.neck_gain, self.motor_noise_cv = neck_speed, 1.0, motor_noise_cv
        self.re_n = Reafference(dt=dt)  # what the neck's commands do to the view: the reflex's gain
        self.re_n.vor = True
        # the motion detectors ask for 50 points with something to read (of 800 in the head of 160 sites); a smaller
        # head has fewer points, and is asked for the same share of them
        e.reaff.min_points = self.re_n.min_points = min(50, int(0.3 * 5 * e.n))
        # (2026-12-05 02:40) `born_reflex`: the reflex born weak instead of absent (as the eye's map and the neck's gain
        # are born at a third): its model answers a steady command with that share of the true turn, spread evenly
        # over its traces. This reflex is present at birth in animals, before any sight, and sight calibrates it
        # (dark-reared animals keep a reflex of low gain). Born at zero, one life in six (seed 5) fell in its first
        # minute into a state it never left: the eye at the corner of its orbit, looking at the ceiling, the neck
        # following it without end (nothing but the reflex brings the eye back, and with the head spinning under the
        # ceiling the picture turns about a point and no slip can be read to teach it).
        # The default since 02:49 (None: as the other two, `born_gain`); `old_reflex()` takes it away again.
        born_reflex = born_gain if born_reflex is None else born_reflex
        if born_reflex:
            n = len(self.re_n.decay)
            self.re_n.F[0, 0::2] = self.re_n.F[1, 1::2] = 60.0 * dt * born_reflex / n
        # (09:45) the neck's command for a place of the eye in its orbit is a reflex with a learned gain (a linear map,
        # born at a third of what recentres the eye): a map of separate places, as first built, was taught only near
        # the middle, since a head born with a third of its gain never turns as far as the far places ask
        self.Wn = np.eye(2) / (60.0 * self.T_NECK) * born_gain + self.rng.normal(0, 0.0005, (2, 2))
        self.recentre = []
        self.neck_cmd, self.neck_left, self.move = np.zeros(2), 0.0, None
        self.neck_moves, self.prev, self.prev_win, self.floor = 0, None, None, None
        self.learn_neck, self.vor_on = True, True
        # (2026-12-05 01:35) the reflex's teaching as mended after reading it step by step (docs/EXPERIMENT_ORIENTING.md,
        # 2026-12-05 00:10 to 01:35): motion detectors built as mirrored pairs (the eye's own model's too), the reflex
        # taught whenever the eye is felt at rest, no shift of its own counted for an eye at rest, and a slower rate
        # (0.01 for 0.03: a noisy teacher, and the model never again near zero in three lives; in animals this
        # reflex's gain adapts over tens of minutes to days: Miles & Fuller 1974). `old_reflex()` gives back the head
        # as it was through 2026-12-04.
        self.rest_is_rest = True
        self.teach_reflex = "eye at rest"
        self.re_n.mirror = e.reaff.mirror = True
        self.re_n.rate = 0.01
        # (2026-12-04 10:50) `follow`: "steps" = one neck movement of T_NECK at a time, each waiting for the eye to rest
        # (the first version: with ears on, 35-46 movements a minute and the head busy most of the time); "smooth" = once
        # the eye rests beyond its own range the neck follows it without stopping, its command renewed from the eye's
        # place every step, until the eye is back near the orbit's middle (the head carries the eye while the eye waits
        # at the edge of its orbit: Guitton 1992); meanwhile a sound may still move the eye (the ears hear while the
        # head turns), sight may not
        self.follow, self.following = "steps", False
        # (2026-12-05 04:02) `feel_turn`: the neck feels how far it has turned (given: a sense, as the ears are; in an
        # animal the neck's muscle spindles and the canals of the inner ear, in a robot the servo's own angle; exact
        # here unless `turn_noise_cv`). Two uses, both of which went through the reflex before:
        #  - a following ends of its own when the head has turned as far as the eye was out when it began (plus the
        #    eye's own movements since), and the next begins only once the neck has come to rest. Before, a following
        #    ended only when the reflex had brought the eye back to the orbit's middle, so a head whose reflex was
        #    absent or untaught turned without end, sight shut the whole time (lives lost: one of six born without
        #    the reflex, two of six born with it: under the room's plain ceiling the reflex's teacher reads no shift
        #    and unteaches it within 20 seconds; docs/EXPERIMENT_ORIENTING.md 03:50-04:02). The head's final place is
        #    planned and reached without the vestibular sense in animals (Bizzi, Polit & Morasso 1976).
        #  - the neck's gain is taught by the turn felt, not by how far the reflex turned the eye back (which made the
        #    neck's gain 1/reflex: 1.4-1.6 with the reflex at 0.6-0.8).
        # Learned as before: the neck's gain, the reflex. `feel_turn = False`: the head as through 03:50.
        self.feel_turn, self.turn_noise_cv = True, 0.0
        # (2026-12-05 04:45) two options, off until measured (seed 5's eyes' life, read step by step with the felt turn:
        # under the ceiling its reflex goes to zero and below, the eye stays at its orbit's edge, each following ends
        # where planned and the next begins the same step: 1,120 steps of 1,200 with the neck moving, sight and the
        # eye's spontaneous saccades shut all the while, for the whole of that life):
        # `neck_latency`: the eye must have rested beyond its own range, the neck at rest, for this long before a
        #   following begins (a head movement is prepared as a saccade is: 0.2 s there, the build-up to threshold);
        # `eye_free`: the eye's spontaneous saccades go on while the neck moves in the life with eyes alone, as they
        #   already do in the life with ears (sight stays shut while the neck moves in both).
        # (05:25) measured by putting heads into that state (experiments/orient_gaze_escape.py: the stop, the orbit's
        # corner, the reflex nil; six seeds, 8 minutes): with neither, 2 of 6 leave the stop and 4 never do; with the
        # latency 6 of 6 (after 19 to 209 s); with the eye free 6 of 6 (6 to 66 s); with both 6 of 6 (6 to 55 s); the
        # reflex back at 0.4-0.9 by the end in all that leave. `eye_free` is now the default: it adds nothing, it takes
        # away a difference between the two lives. The latency stays an option, off.
        self.neck_latency, self.eye_free, self.waited = 0.0, True, 0.0

    trunk = None  # (2026-12-08) the body that advances; absent in every head before stage 2a (`body` is the neck's joint: organic/body.py)

    def grow_body(self, born=0.33, learn=True, roam=False, lead=False, after=False, state=False, rhythm=False):
        """(2026-12-08; docs/RESEARCH_LADDER_PREY.md sections 39, 47, 48; Kris: a body that advances in bouts, then
        the robot that walks) The body under the neck, commanded as the neck is: it follows the stage above it and
        does nothing of its own. Given: when a place stands out on the eye's map (the test that calls a saccade) a
        bout turns the body toward it by `share` of its bearing from the body's midline and, if that bearing is
        within `face` degrees, carries a stride forward; when nothing stands out and the neck rests more than
        `neck_only` degrees from the midline a bout brings the body round under the head by `share` of that angle;
        a turn under `least` degrees is not asked for; while the body
        turns the neck turns back by the turn felt (the head held in the room), to a stop at `stop` degrees; while
        a bout moves the view nothing drives a saccade and nothing teaches. Learned: the two gains (`W`: command
        for a turn of one degree, for an advance of one metre), born at a third, from the command sent against
        what was felt at each bout's end, by the neck's rule. Only in a room with a body (organic/hunt_room.py)."""
        self.trunk = {"W": np.array([born, born], np.float64), "neck_only": 30.0, "share": 0.5, "face": 30.0, "stride": 0.2, "stop": 90.0, "least": 5.0,
                     "learn": bool(learn), "move": None, "lessons": 0,
                     # (2026-12-08; section 52) `roam`: bouts of its own when nothing has stood out for `quiet` seconds, as the
                     # eye makes saccades of its own: the next after a time drawn with mean `mean`, a turn within `turn` degrees
                     "roam": {"quiet": 2.0, "mean": 1.0, "turn": 45.0} if roam else None, "since": 0.0, "next": 0.0, "own": 0,
                     # (2026-12-08; section 54) `lead`: the eye goes first. A bout toward a place is begun when the place
                     # stands inside the map's fixation zone (the eye is on it: the body goes where the gaze rests), or when
                     # the eye cannot bring it there (its bearing from the head beyond the orbit's limit and the zone's
                     # half-width): then the bout carries the head round, as the body's own bouts do. A place that
                     # stands out within the eye's reach and off the gaze calls no bout: the saccade comes first.
                     "lead": bool(lead), "calls": {"gaze": 0, "far": 0, "wait": 0, "plain": 0, "after": 0},
                     # (2026-12-08; section 55) `after`: when a saccade the map called has ended and the eye rests, one bout
                     # toward where the gaze now points, whether or not a place still stands out (by ear the place seldom
                     # falls inside the zone). (A second option of that section, `stay`, was a chance written as a formula of
                     # the time since the last call; taken out the same day at Kris's word: giving up a prey has to come
                     # from the circuit, not from a formula chosen for the behaviour. Section 56.)
                     "after": bool(after), "sacs": None, "eye_went": False,
                     # (2026-12-08; section 57; Kris: giving up a prey has to be organic) `state`: one cell whose activity
                     # is the state that holds the body near (the larva's persistent raphe group: Marques et al. 2020).
                     # While a place stands out on the map its activity rises toward its ceiling (`rise`, a second);
                     # with nothing standing out it falls by its own decay (`tau`, two minutes: the larva's local
                     # search, Horstick et al. 2017). One modulatory synapse: the stride of the bouts the body begins
                     # of itself is the body's stride less the activity's share of it. With it the body's own bouts
                     # run whenever nothing stands out (the two seconds of `roam` are gone). Both numbers are set
                     # once and are not to be tuned to a result.
                     # (section 59) `rhythm`: the cell's second synapse, onto the pace of the body's own bouts (the pace less
                     # the activity's share of it): what section 57 said and did not build.
                     "state": {"x": 0.0, "tau": 120.0, "rise": 1.0, "sum": 0.0, "n": 0, "rhythm": bool(rhythm)} if state else None}
        if state and self.trunk["roam"] is not None:
            self.trunk["roam"]["quiet"] = float(self.dt)  # nothing stands out at this step: the body's own rhythm runs

    def _body_before(self, room, learn):
        """The body's 50 ms, before the head's: the turn felt is answered by the neck within the step, and a bout
        that has ended teaches its gains."""
        b = self.trunk
        neck0_ = self.neck_yaw
        turn, went = room.move_body()
        if b["move"] is not None:
            b["move"]["turned"] += turn
            b["move"]["went"] += went
            tch_ = getattr(room, "touch", (0.0, 0.0))  # (section 102, for reading) the touch felt over the bout
            b["move"]["tl"] = b["move"].get("tl", 0.0) + tch_[0]
            b["move"]["tr"] = b["move"].get("tr", 0.0) + tch_[1]
            if not room.bout_on:  # the bout is over: the command that was sent is what a movement this large should call for
                m, b["move"] = b["move"], None
                if b.get("near") is not None and m.get("b0") is not None:  # (section 107) a bout a place called: read its shift when the eye is on a place again
                    b["near"]["watch"] = {"b0": float(m["b0"]), "turned": float(m["turned"]), "went": float(m["went"]), "wait": 0}
                if b.get("roam"):  # was it stopped by something in the way? (felt; the next bout of its own turns away)
                    b["away"] = (b.get("away") or float(self.rng.choice([-1.0, 1.0]))) if room.bumped else 0.0
                    # (section 102, for reading) the touch's side: left (+1) or right (-1) when one cell had at least
                    # twice the other over the bout, else none (head-on)
                    tl_, tr_ = m.get("tl", 0.0), m.get("tr", 0.0)
                    b["touched"] = (1.0 if tl_ >= 2.0 * tr_ and tl_ > 0 else -1.0 if tr_ >= 2.0 * tl_ and tr_ > 0 else 0.0) if room.bumped else 0.0
                    if b["touched"]:
                        b.setdefault("touch_watch", []).append([room.heading, b["touched"], int(round(2.0 / self.dt))])
                if learn and b["learn"]:
                    if abs(m["turned"]) > 2.0:
                        b["W"][0] += 0.1 * (m["C"][0] - b["W"][0] * m["turned"]) / m["turned"]
                        b["lessons"] += 1
                    if m["went"] > 0.02 and not room.bumped:
                        b["W"][1] += 0.1 * (m["C"][1] - b["W"][1] * m["went"]) / m["went"]
        if turn and not (b["move"] is not None and b["move"].get("carry")):
            # the head held in the room against the body's turn; not in a bout the body began of itself, whose turn is
            # meant to carry the head round (a reflex that would undo the animal's own movement is cancelled by the
            # command's copy: von Holst & Mittelstaedt 1950)
            self.neck_yaw = float(np.clip(self.neck_yaw - turn, -b["stop"], b["stop"]))
        self.carried = float(turn + (self.neck_yaw - neck0_))  # the body's turn, felt, that the neck did not take out: the head's turn in the room by the body this step
        return bool(room.bout_on)

    def _state3_step(self, st):
        """One step of `state3` (sections 96-97): the trigger cell and the state cell from their source."""
        s3_ = st["src"]
        # (2026-12-09; docs/RESEARCH_LADDER_PREY.md sections 96-97) `state3`: the state cell from its source (the
        # larva's exploitation state, Marques et al. 2020, Extended Data Fig. 7): trigger events raise a trigger cell
        # at once, which falls exponentially (γ = 1.3 a minute); the state cell integrates it (α = 1.5) and falls
        # linearly (β = 0.1 a minute), never below nothing; the local state is S above nothing. Triggers come at
        # random times while S is at nothing (a Poisson process), their amplitudes exponentially distributed with a
        # mean of 0.56 (from the source's durations of about 6.5 minutes), and weakly with a catch (the source: "a
        # weak activation of the trigger network"). What is seen no longer excites it. Mine, set once: the rate (one
        # in 6.5 minutes), a catch's amplitude (a fifth of the mean), the activity the body reads, S / (S + half), half the
        # model's own mean state's peak (0.58, read from the cell alone: section 97's check).
        if getattr(self, "caught_now", 0):
            s3_["T"] += 0.2 * s3_["a"]
            s3_["catches"] = s3_.get("catches", 0) + 1
        if s3_["S"] <= 0.0 and float(self.rng.random()) < self.dt / (s3_["every_min"] * 60.0):
            s3_["T"] += float(self.rng.exponential(s3_["a"]))
            s3_["spont"] = s3_.get("spont", 0) + 1
        s3_["T"] *= float(np.exp(-1.3 * self.dt / 60.0))
        s3_["S"] = max(0.0, s3_["S"] + self.dt / 60.0 * (1.5 * s3_["T"] - 0.1))  # dS/dt = α T − β, S never below nothing
        st["x"] = s3_["S"] / (s3_["S"] + s3_.get("half", 0.65))
        st["sum"] += st["x"]
        st["n"] += 1

    def _body_after(self, room):
        """Ask the body for a bout, if the stage above calls for one."""
        b, e = self.trunk, self.eye
        b["since"] = 0.0 if getattr(e, "locus", None) is not None else b.get("since", 0.0) + self.dt
        gen = b.get("gen")
        if gen is not None:
            # (2026-12-09; docs/RESEARCH_LADDER_PREY.md section 82) `gen`: the body's own bouts from the larva's circuit.
            # The side pair: two cells that inhibit each other and tire (the anterior rhombencephalic turning region,
            # whose halves alternate with a period of some 20 s: Dunn et al. 2016); whichever is ahead holds the side
            # of the body's own turns. Given: the pair, its adaptation time (8 s, chosen by running the pair alone
            # against the larva's period before anything else), its noise.
            sp_, rg_ = gen["pair"], self.rng
            L_, R_, aL_, aR_ = sp_
            k_ = self.dt / 0.1
            L_ = max(0.0, L_ + k_ * (-L_ + max(0.0, 1.0 - 2.0 * R_ - aL_)) + 0.05 * np.sqrt(self.dt) * float(rg_.normal()))
            R_ = max(0.0, R_ + k_ * (-R_ + max(0.0, 1.0 - 2.0 * L_ - aR_)) + 0.05 * np.sqrt(self.dt) * float(rg_.normal()))
            aL_ += self.dt / 8.0 * (-aL_ + 1.5 * L_)
            aR_ += self.dt / 8.0 * (-aR_ + 1.5 * R_)
            gen["pair"] = [L_, R_, aL_, aR_]
            gen["side"] = 1.0 if L_ >= R_ else -1.0
        st = b.get("state")
        s3_ = st.get("src") if st is not None else None
        if s3_ is not None:
            self._state3_step(st)
        elif st is not None:  # the state cell: excited by the map while a place stands out, else falling by itself
            st["x"] += self.dt * ((1.0 - st["x"]) / st["rise"] if getattr(e, "locus", None) is not None else -st["x"] / st["tau"])
            st["sum"] += st["x"]
            st["n"] += 1
        if b.get("after"):
            sc = getattr(e, "sac_count", 0)
            if b.get("sacs") is not None and sc > b["sacs"]:
                b["eye_went"] = True  # the map has called a saccade since the body last looked
            b["sacs"] = sc
        tw_ = b.get("touch_watch")  # (section 102, for reading) the heading two seconds after a one-sided bump
        if tw_:
            for w_ in tw_:
                w_[2] -= 1
            for w_ in [w_ for w_ in tw_ if w_[2] <= 0]:
                d_ = (room.heading - w_[0] + 180.0) % 360.0 - 180.0
                th_ = b.setdefault("touch_heading", [0, 0])
                th_[0] += int(np.sign(d_) == -w_[1]); th_[1] += 1
            b["touch_watch"] = [w_ for w_ in tw_ if w_[2] > 0]
        nr_ = b.get("near")
        if nr_ is not None:
            # (2026-12-10; docs/RESEARCH_LADDER_PREY.md sections 104-107) `near`: the near cells. Nine cells, each preferring
            # a nearness (0.25 to 4 per metre). After a bout a place called, at the first step within a second and before
            # another bout at which the eye rests on a place inside its fixation zone, each answers how well the room
            # bearing's shift over the bout matches the shift its nearness foretells for the advance felt at that bearing
            # (the cells that combine image motion with the animal's own movement: Nadler et al. 2008; the mantis's
            # parallax against its neck's sense: Kral 2012): a Gaussian of the difference, 3 degrees wide (the map's own
            # error, section 106). The answers add to what the cells hold, which falls with a time of a second (the larva's
            # interval between bouts). Given: the cells, their preferences, the width, the fall; nothing learned.
            nr_["a"] *= float(np.exp(-self.dt / nr_["tau"]))
            w_ = nr_.get("watch")
            if w_ is not None:
                if room.bout_on or b["move"] is not None:
                    nr_["watch"] = None  # another bout began first
                else:
                    w_["wait"] += 1
                    loc_ = getattr(e, "locus", None)
                    rest_ = float(np.linalg.norm(e.v)) < 5.0 and getattr(e, "sac_left", 0.0) <= 1e-9
                    if loc_ is not None and rest_ and abs(loc_[0]) <= e.fovea and abs(loc_[1]) <= e.fovea:
                        b1_ = float(self.neck_yaw + float(e.yaw) + loc_[0])
                        dphi_ = (b1_ + w_["turned"] - w_["b0"] + 180.0) % 360.0 - 180.0  # the place's shift in the room
                        phi_ = w_["b0"] - w_["turned"] / 2.0  # its bearing from the direction of travel
                        s_ = float(np.degrees(w_["went"] * np.sin(np.radians(phi_))))  # the shift a nearness of one foretells
                        nr_["a"] = nr_["a"] + np.exp(-(dphi_ - nr_["pref"] * s_) ** 2 / (2.0 * nr_["width"] ** 2))
                        nr_["reads"] = nr_.get("reads", 0) + 1
                        k_ = self._near_read()
                        nr_.setdefault("log", []).append((None if k_ is None else float(1.0 / nr_["pref"][k_]), b1_))  # for reading
                        nr_["watch"] = None
                    elif w_["wait"] >= int(round(1.0 / self.dt)):
                        nr_["watch"] = None
        if room.bout_on or b["move"] is not None:
            return
        if b.get("touch") and b.get("touched"):
            # (2026-12-10; sections 101-102, mended after its check) the escape from a touch: the touch cells of a side
            # drive the bout of the other side's turn at once, as the touched side's Mauthner cell and its homologs
            # drive the fish's (its axon crosses; crossed inhibition lets one side win; innate). A bout stopped at the
            # edge with a one-sided touch (one side's cell at least twice the other's over the bout) is followed, as soon
            # as the body can move, by a full turn away from the touched side with no stride. A head-on touch leaves the
            # side to the pair, as before. Given: the crossing, the turn's form (the body's largest turn, as before).
            turn = -60.0 * b["touched"]
            C = (b["W"][0] * turn, 0.0)
            if room.go(C[0], C[1]):
                b["move"] = {"C": C, "turned": 0.0, "went": 0.0, "carry": True}
                tt2_ = b.setdefault("touch_turns", [0, 0])
                tt2_[0] += int(np.sign(turn) == -b["touched"]); tt2_[1] += 1
                b["touched"], b["escapes"] = 0.0, b.get("escapes", 0) + 1
            return
        neck_rest = not self.following and float(np.linalg.norm(self.vn)) < 5.0 and self.neck_left <= 1e-9
        eye_rest = float(np.linalg.norm(e.v)) < 5.0 and getattr(e, "sac_left", 0.0) <= 1e-9
        loc = getattr(e, "locus", None) if eye_rest else None
        turn = go = 0.0
        far, kind_, strike_, try_ = False, "plain", False, None
        if loc is not None:  # a place stands out on the map: a bout toward it, and forward if it is ahead
            bearing = self.neck_yaw + float(e.yaw) + loc[0]  # from the body's midline
            if b.get("lead"):
                at_gaze = abs(loc[0]) <= e.fovea and abs(loc[1]) <= e.fovea
                far = not at_gaze and abs(float(e.yaw) + loc[0]) > float(self.orbit[0]) + e.fovea
                kind_ = "gaze" if at_gaze else "far" if far else "wait"
            if kind_ != "wait":
                turn = b["share"] * bearing
                if b.get("size") is not None:
                    b["size"]["k"] = None  # the cell that reads a size at this step, if one does (section 122)
                go0_ = self._near_stride(b["stride"] if abs(bearing) < b["face"] else 0.0)
                go = self._size_stride(go0_, room, loc)
                bn_ = b.get("binoc")
                if bn_ is not None:  # (section 130) two eyes: the distance from the cells that join them, where they read one
                    self._binoc(room, loc)
                    if bn_["last"] is not None and go0_:
                        go = min(go0_, bn_["share"] * bn_["last"])
                sk_ = b.get("strike")
                if sk_ is not None and sk_.get("w") is not None:
                    # (2026-12-11; docs/RESEARCH_LADDER_PREY.md section 122) `learned`: which sizes call a strike is found,
                    # not given. Each size cell's synapse onto the strike's command holds the chance that the strike is
                    # released when that cell reads the place the gaze rests on, straight ahead (the aim, given). The
                    # synapse is taught by the strike's own end (a prey eaten or none; where the room's hunt is read).
                    # Given: the cells, the aim, the strike's movement, the rule's numbers. Learned: the synapses.
                    k_ = (b.get("size") or {}).get("k") if bn_ is None else bn_["k"]  # (section 130) with two eyes: the binocular cell
                    if k_ is not None and bn_ is not None and sk_.get("pair"):
                        # (2026-12-12; docs/RESEARCH_LADDER_PREY.md sections 134-139) `pair`: the cells that call the strike
                        # stand for a size and a disparity together: the size the middle eye's size cells read at the place
                        # (one of the eight, or none) and the binocular cell that answers most. The cells that join the two
                        # tecta are prey cells, and prey cells are sorted by size (Gebhardt et al. 2019; Preuss et al. 2014).
                        # A thing near by the two eyes and small in the middle eye is not a prey within reach (half of the
                        # near reads were of that kind); which pairs catch is learned by the same rule. Given: the cells.
                        q_ = (b.get("size") or {}).get("k")
                        k_ = (int(sk_["pair"]) - 1 if q_ is None else int(q_)) * len(bn_["alpha"]) + int(k_)
                    if k_ is not None and abs(loc[0]) <= e.fovea and abs(loc[1]) <= e.fovea and abs(bearing) <= sk_["aim"] \
                            and float(self.rng.random()) < float(sk_["w"][k_]):
                        turn, go, strike_, try_ = bearing, float(sk_["go"]), True, int(k_)
                    elif k_ is not None and sk_.get("hold") and go:
                        # (2026-12-12; docs/RESEARCH_LADDER_PREY.md sections 142-145) `hold`: within its strike's zone the
                        # larva does not keep approaching: it holds, aims and strikes (the anchovy's S-posture is held a second
                        # with no forward movement: Hunter 1972; the fins hold the prey centred: Mearns et al. 2020). Here the
                        # cell that calls the strike also holds the approach back: the advance of a bout that is not a strike
                        # is what is left of it after the cell's synapse onto the strike (the chance of release it has
                        # learned): nearly all of it where strikes do not catch, nearly none where they do. Given: that the
                        # strike's cells hold the approach back. Learned: the synapses (122's rule), so where it holds.
                        go = go * (1.0 - float(sk_["w"][k_]))
                elif sk_ is not None and abs(loc[0]) <= e.fovea and abs(loc[1]) <= e.fovea and abs(bearing) <= sk_["aim"]:
                    # (2026-12-10; docs/RESEARCH_LADDER_PREY.md sections 116-117) `strike`: the gaze rests on a place straight
                    # ahead (within 10 degrees of the body's midline: Gebhardt et al. 2019) and the size cells read it within
                    # the body's strike (its largest advance plus contact): the whole bearing and the distance read, in a
                    # strike (half a bout's time). Innate, as the larva's. Given: the aim, the reach; nothing learned.
                    d_ = (b.get("size") or {}).get("last") if bn_ is None else bn_["last"]  # (section 130) with two eyes: their distance
                    if d_ is not None and d_ <= sk_["zone"]:
                        turn, go, strike_ = bearing, float(d_), True
                b["calls"]["wait"] += 1  # steps on which the body waited for the eye
        elif neck_rest and abs(self.neck_yaw) > b["neck_only"]:  # nothing stands out: the body comes round under the head
            turn = b["share"] * self.neck_yaw
        if b.get("after") and b.get("eye_went") and eye_rest:
            if not turn and not go:  # the eye has gone and rests: the body goes where the gaze now points
                bearing = self.neck_yaw + float(e.yaw)
                turn = b["share"] * bearing
                go = self._size_stride(self._near_stride(b["stride"] if abs(bearing) < b["face"] else 0.0), room, (0.0, 0.0))
                kind_ = "after"
            b["eye_went"] = False
        rm, own = b.get("roam"), False
        if rm and loc is None and not turn and b["since"] >= rm["quiet"]:  # nothing calls it: a bout of its own
            # (2026-12-08; section 65) the need cell's two synapses onto the body's own bouts (`need_w` of the trunk; absent:
            # none): its departure from half activity moves their pace and their stride by as much; hungry, sooner and
            # longer; fed, later and shorter (the larva's: Johnson et al. 2020). It never stops them.
            nw_, hg_ = b.get("need_w"), getattr(e, "hunger", None)
            need_pace = 1.0 + nw_["pace"] * (float(hg_) - 0.5) if (nw_ and hg_ is not None) else 1.0
            need_stride = 1.0 + nw_["stride"] * (float(hg_) - 0.5) if (nw_ and hg_ is not None) else 1.0
            rate_ = ((1.0 - st["x"]) if (st is not None and st.get("rhythm")) else 1.0) * need_pace
            if gen is not None:
                # (section 82) the drive cell: while nothing calls the body it rises at its rate, with noise in its
                # input, and a bout of its own begins at its threshold; then it starts again from rest. The time to
                # threshold is peaked, not exponential (the larva's waits: Karpenko et al. 2020; Johnson et al. 2020).
                # Given: a mean of 1.1 s at full rate (the larva's 1.0 to 1.22 s), a coefficient of variation of 0.5.
                mu_ = 1.0 / 1.1
                gen["v"] += self.dt * rate_ * mu_ + 0.5 * np.sqrt(mu_) * np.sqrt(self.dt * max(rate_, 0.0)) * float(self.rng.normal())
                fire_ = gen["v"] >= 1.0
            else:
                b["next"] -= self.dt * rate_
                fire_ = b["next"] <= 0
            if fire_:
                if gen is not None:
                    gen["v"] = 0.0
                    # the bout's form: a turn with a share of 0.41, its size from the larva's Gaussian of 34 degrees, to
                    # the side the pair holds; otherwise forward, its turn from 6 degrees either way (Karpenko et al. 2020)
                    if float(self.rng.random()) < 0.41:
                        tt_ = gen["side"] * abs(float(self.rng.normal(0.0, 34.0)))
                    else:
                        tt_ = float(self.rng.normal(0.0, 6.0))
                    turn, go, own = float(np.clip(tt_, -60.0, 60.0)), b["stride"], True
                else:
                    turn, go, own = float(self.rng.uniform(-rm["turn"], rm["turn"])), b["stride"], True
                if st is not None:
                    go = b["stride"] * (1.0 - st["x"])  # the state's synapse onto the stride of the body's own bouts
                go = go * need_stride
                if b.get("away"):  # the last bout was stopped: a full turn and no stride, the same way until a bout goes through
                    turn, go = 60.0 * (gen["side"] if gen is not None else b["away"]), 0.0  # (section 82) with `gen`: to the side the pair holds
                    if b.get("touched"):  # (section 102, for reading) did it turn away from the touched side?
                        tt2_ = b.setdefault("touch_turns", [0, 0])
                        tt2_[0] += int(np.sign(turn) == -b["touched"]); tt2_[1] += 1
                        b["touched"] = 0.0
                elif abs(turn) >= 10.0:  # (for reading) consecutive own turns of 10 degrees or more: to the same side?
                    sg_ = 1.0 if turn > 0 else -1.0
                    if b.get("tlast") is not None:
                        b["tpairs"] = b.get("tpairs", 0) + 1
                        b["tsame"] = b.get("tsame", 0) + int(sg_ == b["tlast"])
                    b["tlast"] = sg_
                if gen is None:
                    b["next"] = float(self.rng.exponential(rm["mean"]))
                b["own"] += 1
        if abs(turn) < b["least"]:
            turn = 0.0
        if not turn and not go:
            return
        C = (b["W"][0] * turn, b["W"][1] * go)
        if (room.go(C[0], C[1], strike=True) if strike_ else room.go(C[0], C[1])):
            if try_ is not None:
                b["strike"]["try"] = try_  # the cell that called this strike, until its end teaches it
            placed_ = (loc is not None and kind_ != "wait") or kind_ == "after"  # a bout a place called (its bearing is known)
            b["move"] = {"C": C, "turned": 0.0, "went": 0.0, "carry": own or far, "b0": float(bearing) if placed_ else None}
            if placed_:
                sz_ = b.get("size")
                b.setdefault("go_log", []).append((float(go), float(bearing), None if sz_ is None else sz_.get("last") is not None))  # (sections 107, 109, for reading) the stride asked; was a size read
            if (loc is not None or kind_ == "after") and "calls" in b:
                b["calls"][kind_] = b["calls"].get(kind_, 0) + 1

    def _binoc(self, room, loc):
        """(2026-12-12; docs/RESEARCH_LADDER_PREY.md sections 128-130) `binoc`: two eyes. The larva does not read a prey's
        distance from its size: with its eyes converged it strikes when the prey lies on a zone of both retinae at once,
        and cells that join the two tecta are needed for it (Bianco et al. 2011; Gebhardt et al. 2019; with one lens it
        strikes from too far: Mearns et al. 2020). Here the room's camera is drawn from the head's two sides (`half`
        metres either way, where the ears are) when a bout toward a place is to be chosen, and a row of cells joins
        the two pictures, each at one disparity: a cell's answer is the darkness the left eye sees at the place
        shifted one way times the darkness the right eye sees there shifted the other way, summed over a zone of 4.5
        degrees around the place (darkness: how far a point's light is under the picture's median). The cell that
        answers most is read; its disparity means a distance by the head's own width (innate). Given: all of it; the
        cells' synapses onto the strike may be learned (section 122's rule). Sets `k` (the cell) and `last` (metres),
        None when nothing is read."""
        bn_ = self.trunk["binoc"]
        bn_["k"], bn_["last"] = None, None
        if loc is None or getattr(self, "prev", None) is None or not hasattr(room, "look_from") or (hasattr(room, "ready") and not room.ready()):
            return
        if bn_.get("verge") is not None:
            # (2026-12-13; docs/RESEARCH_LADDER_PREY.md sections 147-148) `verge`: the eyes converge as a state. The
            # larva's eyes turn inward together at a hunt's onset, commanded by pretectal cells that answer a small
            # thing, and stay so through the hunt; the prey is in reach when its image lies on matching places of
            # the two retinae (Bianco et al. 2011; Antinucci et al. 2019; Dowell et al. 2025; Mearns et al. 2020).
            # Here the command is the size cells' answer at the place (a small thing is read there): only then are
            # the two eyes read, as turned inward by the vergence that makes matching places meet at the body's
            # reach, by three cells: at zero disparity, a step nearer and a step further (cells tuned to zero, near
            # and far: Poggio & Fischer 1977, in the monkey; not known in the larva). A cell at a half-disparity in
            # parallel eyes is the cell at zero in eyes turned inward by that much, so the three are read as the
            # row's cells were. The state lasts from one bout's choice to the next where the small thing is
            # answered again (the larva's is released 0.35 s after the prey is lost, less than a bout here).
            # Given: all of it. Learned: nothing; the cell that answers most calls the strike (zero or near) or
            # leaves the approach as it is (far).
            bn_["converged"] = (self.trunk.get("size") or {}).get("k") is not None
            bn_["hunts"] = bn_.get("hunts", 0) + int(bn_["converged"])
            if not bn_["converged"]:
                return
        if bn_.get("grid") is None:
            az_, el_ = np.arange(-25.0, 25.0 + 1e-9, 0.25), np.arange(-4.5, 4.5 + 1e-9, 0.25)
            g_ = np.meshgrid(az_, el_)
            bn_["grid"] = (g_[0], g_[1], np.abs(az_) <= 4.5)
        az_, el_, zone_ = bn_["grid"]
        pw_ = self.prev_win
        th_, ph_ = pw_[0] + float(loc[0]), pw_[1] + float(loc[1])
        D_, I_ = [], []
        for side_ in (1.0, -1.0):
            img_ = room.look_from(side_, bn_["half"])
            I_.append(img_)
            v_, in_ = room.sample(img_, (az_ + th_).ravel(), (el_ + ph_).ravel(), smooth=True, mask=True)
            v_, in_ = v_.reshape(az_.shape).astype(np.float64), in_.reshape(az_.shape)
            D_.append(np.where(in_, np.maximum(0.0, float(np.median(img_)) - v_), 0.0))
        ans_ = []
        for a_ in bn_["alpha"]:
            s_ = int(round(float(a_) / 0.25))
            # the left eye sees the place shifted to the right by the half-disparity, the right eye to the left
            ans_.append(float((np.roll(D_[0], s_, axis=1)[:, zone_] * np.roll(D_[1], -s_, axis=1)[:, zone_]).sum()))
        if bn_.get("prey_row"):  # (section 137) a record for reading; nothing uses it
            bn_["ans2"] = self._binoc_prey_row(room, th_, ph_, I_)
        floor_ = bn_.get("floor", 0.0)
        if bn_.get("verge") is not None and bn_.get("verge_sizes") is not None:
            # (2026-12-13; section 148, mended after its check) with converged eyes the three cells join each eye's size
            # cells of the sizes a prey has at and inside the body's reach (section 137's row, kept size by size), not
            # the two eyes' darkness: darkness also meets at the foot of dark furniture (38 strikes in 100 at nothing in
            # the check), and the cells that join the larva's two tecta are prey cells, sorted by size (Gebhardt et al.
            # 2019). Given: which sizes (the world's prey at the reach), the floor of section 137.
            self._binoc_prey_row(room, th_, ph_, I_)
            ans_ = [float(x) for x in np.asarray(bn_["ans2q"])[list(bn_["verge_sizes"])].sum(0)]
            floor_ = bn_.get("verge_floor", 0.0)
        k_ = int(np.argmax(ans_))
        bn_["ans"] = ans_  # a record for reading; nothing uses it
        bn_["asked"] = bn_.get("asked", 0) + 1
        if ans_[k_] <= floor_:
            return
        bn_["read"] = bn_.get("read", 0) + 1
        bn_["k"], bn_["last"] = k_, float(bn_["half"] / np.tan(np.radians(float(bn_["alpha"][k_]))))

    def _binoc_prey_row(self, room, th_, ph_, I_):
        """(2026-12-12; docs/RESEARCH_LADDER_PREY.md sections 134, 136, 137) The binocular cells' row when what they join
        is each eye's size cells and not its darkness. The cells that join the larva's two tecta are driven by what the
        tectum's prey cells are driven by (a small spot: Gebhardt et al. 2019; Bianco et al. 2011; Preuss et al. 2014),
        and two eyes' darkness also meets where no small thing is (wide dark furniture to both sides of a light place:
        half of the near reads were false, section 134). Each eye's picture goes through the sheet of off-centre
        centre-surround cells of `_size_stride` (the same eight sizes; the frame read at half a degree), each answer
        kept where it is above nothing; a binocular cell at one disparity is the left eye's cell at the place shifted one
        way times the right eye's cell *of the same size* at the place shifted the other way, summed over the sizes and
        over the zone of 4.5 degrees around the place. Given: all of it. Returns the 22 answers."""
        from scipy.signal import fftconvolve
        bn_ = self.trunk["binoc"]
        if bn_.get("pgrid") is None:
            r_ = (self.trunk.get("size") or {}).get("r")
            r_ = 1.0 * np.sqrt(2.0) ** np.arange(8) if r_ is None else np.asarray(r_, float)
            ax_, ay_ = np.arange(-36.0, 36.0 + 1e-9, 0.5), np.arange(-27.0, 27.0 + 1e-9, 0.5)
            px_, py_ = np.meshgrid(ax_, ay_)
            kr_ = np.arange(-2 * r_[-1], 2 * r_[-1] + 1e-9, 0.5)
            kx_, ky_ = np.meshgrid(kr_, kr_)
            kd_ = np.hypot(kx_, ky_)
            bn_["pgrid"] = (px_, py_, [(kd_ <= r).astype(np.float64) for r in r_], [((kd_ > r) & (kd_ <= 2.0 * r)).astype(np.float64) for r in r_],
                            np.abs(ay_) <= 4.5, np.abs(ax_) <= 4.5)
        px_, py_, KD_, KR_, rows_, zone_ = bn_["pgrid"]
        S_ = []
        for img_ in I_:
            v_, in_ = room.sample(img_, (px_ + th_).ravel(), (py_ + ph_).ravel(), smooth=True, mask=True)
            v_, m_ = v_.reshape(px_.shape).astype(np.float64), in_.reshape(px_.shape).astype(np.float64)
            s_ = []
            for q in range(len(KD_)):
                dn_, dc_ = fftconvolve(v_ * m_, KD_[q], mode="same"), fftconvolve(m_, KD_[q], mode="same")
                rn_, rc_ = fftconvolve(v_ * m_, KR_[q], mode="same"), fftconvolve(m_, KR_[q], mode="same")
                a_ = np.where((dc_ > 0.5) & (rc_ > 0.5), rn_ / np.maximum(rc_, 1e-9) - dn_ / np.maximum(dc_, 1e-9), 0.0)
                s_.append(np.maximum(0.0, a_)[rows_])
            S_.append(s_)
        ans_, by_ = [], []
        for a_ in bn_["alpha"]:
            n_ = int(np.floor(float(a_) / 0.5)); f_ = float(a_) / 0.5 - n_  # the shift falls between two samples: the two blended
            tot_ = []
            for q in range(len(KD_)):
                l_ = (1.0 - f_) * np.roll(S_[0][q], n_, axis=1)[:, zone_] + f_ * np.roll(S_[0][q], n_ + 1, axis=1)[:, zone_]
                r2_ = (1.0 - f_) * np.roll(S_[1][q], -n_, axis=1)[:, zone_] + f_ * np.roll(S_[1][q], -n_ - 1, axis=1)[:, zone_]
                tot_.append(float((l_ * r2_).sum()))
            ans_.append(float(sum(tot_))); by_.append(tot_)
        bn_["ans2q"] = np.array(by_).T  # (section 138) the same answers size by size (8 x 22); a record for reading
        return ans_

    def _near_read(self):
        """(section 107) The near cells read as the map is: the strongest stands out above four times their median and a
        twentieth (the map's own test); returns its index, or None when nothing near is read."""
        a_ = self.trunk["near"]["a"]
        k_ = int(np.argmax(a_))
        return k_ if float(a_[k_]) > 4.0 * float(np.median(a_)) + 0.05 else None

    def _near_stride(self, go):
        """(section 107) The stride of a bout toward a place: as given, unless the near cells read a distance; then a
        tenth of it (0.105, the larva's share a bout: Bolton et al. 2019), never more than given."""
        nr_ = self.trunk.get("near")
        if not go or nr_ is None:
            return go
        k_ = self._near_read()
        return go if k_ is None else min(go, nr_["share"] / float(nr_["pref"][k_]))

    def _size_stride(self, go, room, loc):
        """(2026-12-10; docs/RESEARCH_LADDER_PREY.md sections 108-109) `size`: the stride of a bout toward a place from
        cells that read a dark spot's size there. Off-centre centre-surround cells of eight sizes (the disc's radius 1 to
        11.3 degrees, a factor of the square root of two apart; the ring from it to twice it), read from the eye's own
        frame where the place stands (the larva's retina sorts by size: Preuss et al. 2014; Bianco et al. 2011). The
        size read is that of the cell that answers most, if its answer is above nothing. Each cell's synapse onto the
        stride carries the distance at which the world's prey shows that size (innate, as the larva's prey cells are
        tuned to its prey's angular size), and the stride is a tenth of it (0.105: Bolton et al. 2019), never more than
        given. Given: all of it; nothing learned. Absent: the stride as given."""
        sz_ = self.trunk.get("size")
        if not go or sz_ is None or loc is None or getattr(self, "prev", None) is None:
            return go
        if sz_.get("tile"):
            # (2026-12-10; section 111) `tile`: the size cells are a sheet across the retina, as retinal cells are (each
            # size class tiles the retina: Preuss et al. 2014); each size's answer is that of its best-centred cell within
            # 4.5 degrees of the place (mine: a little more than half the map's site), the frame read at half a degree.
            # 109's set, centred where the map puts the place, read the spot off its centre and so too large (section 110).
            if hasattr(room, "ready") and not room.ready():
                return go  # the body cannot begin a bout now: the stride would not be used (nothing else depends on it)
            from scipy.signal import fftconvolve
            if sz_.get("tgrid") is None:
                ax_ = np.arange(-28.0, 28.0 + 1e-9, 0.5)
                px_, py_ = np.meshgrid(ax_, ax_)
                kr_ = np.arange(-2 * sz_["r"][-1], 2 * sz_["r"][-1] + 1e-9, 0.5)
                kx_, ky_ = np.meshgrid(kr_, kr_)
                kd_ = np.hypot(kx_, ky_)
                sz_["tgrid"] = (px_, py_, [(kd_ <= r).astype(np.float64) for r in sz_["r"]], [((kd_ > r) & (kd_ <= 2.0 * r)).astype(np.float64) for r in sz_["r"]],
                                np.hypot(px_, py_) <= 4.5)
            px_, py_, KD_, KR_, near_ = sz_["tgrid"]
            pw_ = self.prev_win
            img_, in_ = room.sample(self.prev, px_.ravel() + pw_[0] + float(loc[0]), py_.ravel() + pw_[1] + float(loc[1]), smooth=True, mask=True)
            img_ = img_.reshape(px_.shape).astype(np.float64); m_ = in_.reshape(px_.shape).astype(np.float64)
            ans_ = []
            for q in range(len(sz_["r"])):
                dn_, dc_ = fftconvolve(img_ * m_, KD_[q], mode="same"), fftconvolve(m_, KD_[q], mode="same")
                rn_, rc_ = fftconvolve(img_ * m_, KR_[q], mode="same"), fftconvolve(m_, KR_[q], mode="same")
                a_ = np.where((dc_ > 0.5) & (rc_ > 0.5), rn_ / np.maximum(rc_, 1e-9) - dn_ / np.maximum(dc_, 1e-9), -9.0)
                ans_.append(float(a_[near_].max()))
            k_ = int(np.argmax(ans_))
            sz_["ans"] = ans_  # a record for reading (out/tmp/diag_122.py); nothing uses it
            sz_["asked"] = sz_.get("asked", 0) + 1
            if ans_[k_] <= 0.0:
                sz_["last"] = None
                return go
            sz_["read"] = sz_.get("read", 0) + 1
            sz_["k"] = k_
            sz_["last"] = float(sz_["R"] / np.tan(np.radians(sz_["r"][k_])))
            if sz_.get("no_stride"):  # (section 119, a comparison only) the size is read for the strike; the stride stays as given
                return go
            return min(go, sz_["share"] * sz_["last"])
        if sz_.get("grid") is None:
            gx_, gy_ = np.meshgrid(np.arange(-24.0, 24.01, 0.25), np.arange(-24.0, 24.01, 0.25))
            rr_ = np.hypot(gx_, gy_).ravel()
            sz_["grid"] = (gx_.ravel(), gy_.ravel(), [rr_ <= r for r in sz_["r"]], [(rr_ > r) & (rr_ <= 2.0 * r) for r in sz_["r"]])
        GX_, GY_, D_, R_ = sz_["grid"]
        pw_ = self.prev_win
        img_, in_ = room.sample(self.prev, GX_ + pw_[0] + float(loc[0]), GY_ + pw_[1] + float(loc[1]), smooth=True, mask=True)
        ans_ = [float(img_[R_[q] & in_].mean() - img_[D_[q] & in_].mean()) if (R_[q] & in_).any() and (D_[q] & in_).any() else 0.0 for q in range(len(sz_["r"]))]
        k_ = int(np.argmax(ans_))
        sz_["asked"] = sz_.get("asked", 0) + 1
        if ans_[k_] <= 0.0:
            sz_["last"] = None
            return go
        sz_["read"] = sz_.get("read", 0) + 1
        sz_["last"] = float(sz_["R"] / np.tan(np.radians(sz_["r"][k_])))  # the distance this size means (for reading too)
        return min(go, sz_["share"] * sz_["last"])

    def old_reflex(self):
        """The head as it was through 2026-12-04 (for comparison): three-point motion detectors, the reflex taught only
        with the eye's command traces quiet, at the eye's model's rate."""
        self.rest_is_rest, self.teach_reflex = False, "eye traces quiet"
        self.re_n.mirror = self.eye.reaff.mirror = False
        self.re_n.rate = 0.03
        self.re_n.F[:] = 0.0  # born without the reflex (call before the head has lived)

    def reflex_by_elevation(self, n=5, spread=15.0):
        """(2026-12-05 04:06; an option, off unless called before the head has lived) The reflex's strength may differ
        with how high the gaze points: its weights become `n` sets, for ranges of the gaze's elevation (the neck's tilt
        felt plus the eye's place in its orbit, from 60 degrees down to 60 up), blended by how near the elevation is to
        each; every set born alike and taught by the same slip. Why: the neck's pan turns about the vertical, so the
        picture's shift for a turn falls as the gaze rises or drops (measured: 1.00 of the turn level, 0.77 at the
        tilt's stop, 0.57 with the eye up as well; docs/EXPERIMENT_ORIENTING.md 04:03), and one strength was being
        pulled between them. Given: that the weights may differ by elevation. Learned: what they are."""
        r = self.re_n
        r.centres, r.spread = np.linspace(-60.0, 60.0, n), float(spread)
        r.Fg = np.repeat(r.F[None], n, 0).copy()
        r.field = self._elevation_field()

    def _elevation_field(self):
        r = self.re_n
        g = np.exp(-0.5 * ((self.neck_pitch + self.eye.pitch - r.centres) / r.spread) ** 2)
        return g / g.sum()

    # the gaze, from the room's axes
    @property
    def gaze_yaw(self):
        return (self.neck_yaw + self.eye.yaw + 180.0) % 360.0 - 180.0

    def step(self, room, learn=True, ears_from=None):
        """One 50 ms step in a room: look (the eye's window in the camera's frame), listen, the eye acts, the neck acts,
        the reflex turns the eye back. `ears_from`: another room whose sound is heard instead (a control)."""
        e, dt = self.eye, self.dt
        e.learning = learn
        body_busy = self._body_before(room, learn) if (self.trunk is not None and hasattr(room, "move_body")) else False
        room.set_head(self.neck_yaw, self.neck_pitch)
        before, after = room.step()
        if getattr(self, "face_sense", False) and getattr(room, "faces", False) and self.eye.vision:
            # (2026-12-06 10:36; docs/RESEARCH_VALUE_AND_COST.md 6.6, 6.10) the inborn answer to a face-like pattern
            # (organic/face.py), at every site of the middle of the field (11:03: at the fovea's centre alone it was
            # seldom on a face, because the eye arrives by ear at its own level and a face is 8-20 degrees above):
            # each site's answer as a departure from the sites' own slow average in units of their spread, 0 to 1
            from organic.face import face_map, face_at_sites
            import organic.sim_room as _SR
            fs = face_at_sites(face_map(room.fovea(self.eye.yaw, self.eye.pitch, wide=True)), self.eye.cell_dx, self.eye.cell_dy, _SR.CENTRE_DEG / 2).ravel()
            seen = fs > 0
            if getattr(self, "f_mean", None) is None:
                self.f_mean, self.f_var = float(fs[seen].mean()), 0.05 ** 2
            self.f_mean += 0.002 * (float(fs[seen].mean()) - self.f_mean)
            self.f_var += 0.002 * (float(((fs[seen] - self.f_mean) ** 2).mean()) - self.f_var)
            self.eye.face_f = np.where(seen, np.clip((fs - self.f_mean) / (3.0 * np.sqrt(self.f_var) + 1e-6), 0.0, 1.0), 0.0).astype(np.float32)
            self.face_raw = fs
        else:
            self.eye.face_f = 0.0
        if ears_from is not None:
            ears_from.set_head(self.neck_yaw, self.neck_pitch)
            ears_from.step()
        win = (float(e.yaw), float(e.pitch))
        dx, dy = e.cell_dx.ravel(), e.cell_dy.ravel()
        neck_busy = self.neck_left > 1e-9 or float(np.linalg.norm(self.vn)) >= 5.0 or body_busy
        cm = np.zeros(e.cell_dx.shape, np.float32)
        mm = getattr(e, "mem", None)
        if mm is not None and mm.get("m") is not None:
            # (2026-12-09; docs/RESEARCH_LADDER_PREY.md section 72) the memory response of the eye's map falls with its
            # own time constant and is handed on by the eye's own movement: each cell takes what lay where the eye's
            # learned model of its own command says its site was looking a step ago (`e.reaff.s`: the corollary
            # discharge through the eye's forward model, the shift its change detector already uses). Between sites
            # the activity is shared by nearness; at the map's edge there is no cell to hand to.
            gy_, gx_ = e.cell_dx.shape
            sx_, sy_ = float(e.cell_dx[0, 1] - e.cell_dx[0, 0]), float(e.cell_dy[1, 0] - e.cell_dy[0, 0])
            # (same day, after the check of the build) ... and by the head's own turn in the room where the reflexes
            # did not take it out: what the neck's command is predicted to do to the view less what the eye's reflex
            # carried out (the reflex's learned model; nothing, unless the eye stood at its orbit's edge), and the
            # body's turn, felt, that the neck did not answer (the bouts the body begins of itself carry the head
            # round). The premise of section 72 ("the head holds its gaze in the room") is false in those cases.
            # Remembered places are updated across the animal's own rotations with the labyrinth's help (Wei et al.
            # 2006; Klier & Angelaki 2008); where in the brain is not known. The body's advance is not accounted for.
            rn_ = self.re_n
            sh_ = np.array(e.reaff.s[:2], np.float64) + (np.array(rn_.s[:2], np.float64) - np.asarray(getattr(rn_, "applied", np.zeros(2)), np.float64)[:2])
            sh_[0] += float(getattr(self, "carried", 0.0))
            cc = np.arange(gx_)[None, :] + float(sh_[0]) / sx_ + np.zeros((gy_, 1))
            rr = np.arange(gy_)[:, None] + float(sh_[1]) / sy_ + np.zeros((1, gx_))
            c0, r0 = np.floor(cc).astype(int), np.floor(rr).astype(int)
            fc, fr = cc - c0, rr - r0
            old, new = mm["m"].reshape(gy_, gx_), np.zeros((gy_, gx_), np.float32)
            for dr, dc, wgt in ((0, 0, (1 - fr) * (1 - fc)), (0, 1, (1 - fr) * fc), (1, 0, fr * (1 - fc)), (1, 1, fr * fc)):
                r_, c_ = r0 + dr, c0 + dc
                ok = (r_ >= 0) & (r_ < gy_) & (c_ >= 0) & (c_ < gx_)
                new[ok] += (wgt[ok] * old[r_[ok], c_[ok]]).astype(np.float32)
            mm["m"] = (new * np.exp(-self.dt / mm.get("tau", 1.0))).ravel().astype(np.float32)
        learn_view = learn and not body_busy  # the body's own bout moves the view: the eye's model and the reflex are not taught by it
        if e.vision and self.prev is not None:
            pw, prev = self.prev_win, self.prev
            now_s = lambda a, b: room.sample(after, a + win[0], b + win[1], smooth=True, mask=True)  # noqa: E731
            prev_s = lambda a, b: room.sample(prev, a + pw[0], b + pw[1], smooth=True, mask=True)  # noqa: E731
            cm = e.reaff.change(now_s, prev_s, dx, dy, learn_view).reshape(e.cell_dx.shape)
            om = getattr(self, "oms", None)
            if om is not None and not neck_busy:
                # (2026-12-09; docs/RESEARCH_LADDER_PREY.md sections 93-95) `oms`: an object-motion surround. Each site's
                # seen change is divided by one pooling cell (the retina's polyaxonal amacrine cells; the colliculus's
                # surround) that takes the mean rectified change of the sites from 8 to 30 degrees around it at the same
                # step: a thing moving in one place while the rest is still passes; the slip of a head still turning,
                # which shows at the edges of the surround too, is held down. Object-motion cells are "strongly
                # suppressed by global image motion, as produced by the observer's head or eye movements" (Baccus et
                # al. 2008), their input scaled "by at most a factor of 0.49"; the mouse's W3 cells, which end in the
                # colliculus, see small moving things "only if the background is featureless or stationary" (Zhang et
                # al. 2012). The cell's activity is its pooled change over its usual level (a running mean of the whole
                # map's pooled change, 7.2 s: Oelveczky et al. 2007), and the site's change is scaled by one less 0.51
                # times A / (1 + A). Given: the cells, their ring (its outer edge, 30 degrees, mine), the bound, the time
                # constant. Absent: the head as it was. While the neck or the body moves the change is cut already.
                c_ = np.maximum(cm.ravel(), 0.0).astype(np.float32)
                if om.get("ring") is None:
                    X_, Y_ = e.cell_dx.ravel(), e.cell_dy.ravel()
                    D_ = np.hypot(X_[:, None] - X_[None, :], Y_[:, None] - Y_[None, :])
                    R_ = ((D_ > 8.0) & (D_ <= 30.0)).astype(np.float32)
                    om["ring"] = R_ / np.maximum(R_.sum(1, keepdims=True), 1.0)
                S_ = om["ring"] @ c_
                mS_ = float(S_.mean())
                om["usual"] = mS_ if om.get("usual") is None else om["usual"] + self.dt / 7.2 * (mS_ - om["usual"])
                A_ = S_ / (om["usual"] + 1e-9)
                g_ = 1.0 - 0.51 * A_ / (1.0 + A_)
                cm = (cm.ravel() * g_).reshape(e.cell_dx.shape).astype(cm.dtype)
                om["gain_min"], om["gain_mean"] = float(g_.min()), float(g_.mean())  # for reading
            fr = getattr(self, "far", None)
            if fr is not None:
                # (2026-12-09; docs/RESEARCH_LADDER_PREY.md sections 76-79; Kris: a periphery inside the camera's frame)
                # `far`: twelve wide cells around the eye's map, in the eye's frame. Centres 40 and 65 degrees to each
                # side, and 30 up and down of those; fields 0.74 x (eccentricity + 3) degrees across (a field's size
                # grows with eccentricity and is constant on the colliculus's map: Marino et al. 2008). Each field is
                # made of subunits a fine site apart, each seeing change as a fine site does (the eye's model of its
                # own movement taken out); a cell answers to a small thing moving somewhere in its field, not to
                # the whole view changing, and with nothing to a thing at rest (the rule is below) (the colliculus's wide-field cells: Gale & Murphy 2016; Hoy, Bishop & Niell
                # 2019). The cells have no motor map of their own: each excites, as a seen change, the site at the
                # edge of the eye's map that lies its way. Given: all of it. Absent: the head as it was.
                if "X" not in fr:
                    gxs, gys = np.arange(-88.0, 88.1, 4.0), np.arange(-60.0, 60.1, 4.0)
                    X, Y = [a_.ravel() for a_ in np.meshgrid(gxs, gys)]
                    out = ~((np.abs(X) <= float(np.abs(e.cell_dx).max()) + 2.0) & (np.abs(Y) <= float(np.abs(e.cell_dy).max()) + 2.0))
                    fr["X"], fr["Y"] = X[out], Y[out]
                    cen = [(sx_ * ex_, py_) for ex_ in (40.0, 65.0) for sx_ in (-1.0, 1.0) for py_ in (-30.0, 0.0, 30.0)]
                    fr["centres"], fr["sub"], fr["site"] = cen, [], []
                    for cx_, cy_ in cen:
                        rad = 0.5 * 0.74 * (float(np.hypot(cx_, cy_)) + 3.0)
                        fr["sub"].append(np.where(np.hypot(fr["X"] - cx_, fr["Y"] - cy_) <= rad)[0])
                        tx_, ty_ = float(np.clip(cx_, e.cell_dx.min(), e.cell_dx.max())), float(np.clip(cy_, e.cell_dy.min(), e.cell_dy.max()))
                        fr["site"].append(int(np.argmin(np.hypot(e.cell_dx.ravel() - tx_, e.cell_dy.ravel() - ty_))))
                s0_, s1_ = float(e.reaff.s[0]), float(e.reaff.s[1])
                nv_, m1_ = room.sample(after, fr["X"] + win[0], fr["Y"] + win[1], smooth=True, mask=True)
                pv_, m0_ = room.sample(prev, fr["X"] + pw[0] + s0_, fr["Y"] + pw[1] + s1_, smooth=True, mask=True)
                ok_ = m0_ & m1_
                ch_ = np.abs(nv_ - pv_) * ok_
                # (2026-12-09, prey record 79 to 81 and the checks) a cell answers as its most excited subunit less the
                # most excited subunit outside its own field: a thing moving in one place while the rest is still
                # passes whole; a picture that slips (a head still turning slowly, the reflex a little behind it)
                # shows change wherever it has a strong edge, in and out of the field, and cancels itself (the
                # retina's object-motion cells answer "only if the wider surround moves with a different
                # trajectory": Oelveczky, Baccus & Meister 2003). The first build took the mean of the whole far
                # field off, which a few strong edges hardly raise: three of its calls in four answered nothing.
                resp = np.zeros(len(fr["sub"]), np.float32)
                for k_, ix in enumerate(fr["sub"]):
                    if "rest" not in fr:
                        fr["rest"] = [np.setdiff1d(np.arange(len(fr["X"])), ix2) for ix2 in fr["sub"]]
                    if len(ix):
                        resp[k_] = max(float(ch_[ix].max()) - float(ch_[fr["rest"][k_]].max()), 0.0)
                cmf = cm.ravel().copy()
                fr["fine_max"] = float(cmf.max())  # for reading
                for k_, st_ in enumerate(fr["site"]):
                    cmf[st_] += resp[k_]
                cm = cmf.reshape(e.cell_dx.shape)
                fr["resp"], fr["cm"] = resp, cm  # for reading
                kk_ = int(np.argmax(resp))
                ix_ = fr["sub"][kk_]
                jj_ = ix_[int(np.argmax(ch_[ix_]))] if len(ix_) else 0
                fr["top"] = (float(fr["X"][jj_]), float(fr["Y"][jj_]), float(ch_[jj_]), float(win[0] - pw[0]), float(win[1] - pw[1]), s0_, s1_)  # for reading: the strongest subunit, the eye's step in its orbit, the shift used
            # (13:30) the reflex is taught only while the eye is not making a movement of its own: what an eye's
            # saccade leaves unexplained slips the same way the neck is turning whenever the eye is running ahead of
            # the neck toward a sound, and was being counted as the reflex's error (in real rooms the reflex grew to
            # twice the true turn during the life with ears)
            # (2026-12-04 23:55) ... "not making a movement of its own" was first read from the eye's command traces
            # (quiet below 1e-4), which stay alive for 1.7 s after a saccade: since the neck follows the eye, that shut
            # out 93 to 98 steps in 100 of the neck's turning (experiments/orient_gaze_reflex.py) and left the reflex
            # taught by the tails. `teach_reflex` = "eye at rest": the eye itself is felt to be still (under 5 degrees a
            # second, as elsewhere here), as vision is shut only around the saccade itself (Burr, Morrone & Ross 1994)
            quiet = float(np.linalg.norm(e.v)) < 5.0 and getattr(e, "sac_left", 0.0) <= 1e-9 if self.teach_reflex == "eye at rest" else float(e.reaff.u @ e.reaff.u) < 1e-4
            if float(self.re_n.u @ self.re_n.u) > 1e-6 and quiet:
                se = e.reaff.s  # what the eye's own command explains is left out of what teaches the reflex
                if self.teach_reflex == "eye at rest" and self.rest_is_rest:
                    # (2026-12-05 01:08) ... and an eye felt at rest has moved nothing: the eye's model still predicts a
                    # little shift for some steps after a saccade (the tails of its command traces), in the saccade's
                    # direction, which is the way the neck is then turning: a phantom slip along every turn. (Read:
                    # the reported slip agreed with the reflex's true error r = -0.77 on steps with the eye's traces
                    # quiet, -0.2 to -0.27 on steps with the eye at rest and its traces alive)
                    se = np.zeros(2)
                self.re_n.change(now_s, lambda a, b: room.sample(prev, a + pw[0] + se[0], b + pw[1] + se[1], smooth=True, mask=True), dx, dy, learn_view)
        self.prev, self.prev_win = after, win
        sp = getattr(self, "spot", None)
        if sp is not None:
            # (2026-12-08; docs/RESEARCH_LADDER_PREY.md sections 61, 63, 64; Kris: the real mechanism goes in) `spot`: a
            # sustained cell beside each site's detector of change. Its activity is how much darker the site (its
            # nine points) is than the eight sites around it: a centre and its surround, with the sign of the
            # frog's second class of fibre (a small dark thing; Lettvin et al. 1959). It answers from this step's
            # picture whether or not the thing moves; nothing is remembered. It enters the map as the inborn
            # answer to a face does (organic/orient.py `spot_f`): its departure from the sites' own slow average in
            # units of their spread, 0 to 1. Shut while the neck or the body moves; it does not teach the ears.
            e.spot_marks = bool(sp.get("marks"))  # (section 67) the cells mark a place for the body and hold nothing
            if sp.get("zone"):
                # (2026-12-08; section 66) the latch at the fovea: the cells speak only at the fixation zone's sites, and
                # only while latched. Set when a saccade the map called has landed (the arrival by movement); wiped by
                # a saccade of the eye's own. The neck's and the body's movements do not wipe it.
                mv_ = float(np.linalg.norm(e.v)) >= 5.0 or getattr(e, "sac_left", 0.0) > 1e-9
                sc_ = getattr(e, "sac_count", 0)
                if sc_ < sp.get("sacs", sc_):
                    sp["sacs"] = sc_  # the count was set back (an examination's copy)
                if mv_:
                    if sc_ > sp.get("sacs", sc_):
                        sp["pending"] = True  # a called saccade is under way
                    elif not sp.get("pending"):
                        sp["on"] = False  # a saccade nothing called
                elif sp.get("pending"):
                    sp["on"], sp["pending"] = True, False
                sp["sacs"] = sc_
            if e.vision and not neck_busy:
                gy_, gx_ = e.cell_dx.shape
                if "offs" not in sp:
                    sx_, sy_ = float(e.cell_dx[0, 1] - e.cell_dx[0, 0]), float(e.cell_dy[1, 0] - e.cell_dy[0, 0])
                    sp["offs"] = [(a_ * sx_ / 3.0, b_ * sy_ / 3.0) for a_ in (-1, 0, 1) for b_ in (-1, 0, 1)]
                m_ = np.zeros((gy_, gx_), np.float32)
                for ox_, oy_ in sp["offs"]:
                    m_ += room.sample(after, e.cell_dx + ox_ + win[0], e.cell_dy + oy_ + win[1], smooth=True)
                m_ /= len(sp["offs"])
                pad_ = np.pad(m_, 1, mode="edge")
                sur_ = sum(pad_[1 + a_: 1 + a_ + gy_, 1 + b_: 1 + b_ + gx_] for a_ in (-1, 0, 1) for b_ in (-1, 0, 1) if (a_, b_) != (0, 0)) / 8.0
                c_ = np.maximum(sur_ - m_, 0.0).ravel()
                if sp.get("mean") is None:
                    sp["mean"], sp["var"] = float(c_.mean()), float(c_.var()) + 1e-8
                sp["mean"] += 0.002 * (float(c_.mean()) - sp["mean"])
                sp["var"] += 0.002 * (float(((c_ - sp["mean"]) ** 2).mean()) - sp["var"])
                e.spot_f = np.clip((c_ - sp["mean"]) / (3.0 * np.sqrt(sp["var"]) + 1e-6), 0.0, 1.0).astype(np.float32)
                if sp.get("zone"):
                    if sp.get("on"):
                        e.spot_f = e.spot_f * ((np.abs(e.cell_dx) <= e.fovea) & (np.abs(e.cell_dy) <= e.fovea)).ravel()
                    else:
                        e.spot_f = 0.0
            else:
                e.spot_f = 0.0
        e.busy = neck_busy and not (self.follow == "smooth" and (e.hearing or self.eye_free))
        ild, level = (ears_from or room).ears() if e.hearing else (None, 0.0)
        if ild is not None:
            self.floor = level if self.floor is None else min(level, self.floor + 0.002)
            if level < self.floor + 1.0:
                ild = None
        e.yaw_seen = win[0]
        sal, snd, sc = e.salience(cm if not neck_busy else np.zeros_like(cm), ild)
        if getattr(e, "sheet", None) is not None:  # (docs/RESEARCH_NEUROGENESIS.md section 8) a map that grows: the living sites carry it
            sal, snd = e.sheet_step(cm if not neck_busy else np.zeros_like(cm), sal, snd, learn)
        y_before, p_before = float(e.yaw), float(e.pitch)
        cmd_e = e.act(sal, snd)
        own = np.array([e.yaw - y_before, e.pitch - p_before])  # the eye's own movement this step
        e.reaff.sent(cmd_e)
        if abs(e.yaw - y_before) > 0.2:  # (for reading only) the eye's own turn against what its forward model predicts
            self.eye_pred = (self.__dict__.get("eye_pred", []) + [(e.yaw - y_before, float(e.reaff.s[0]))])[-400:]
        if learn:
            e.calibrate(None, cmd_e)
            # (2026-12-05 23:28; D16) `teach_still`: the sound's map is not taught while the neck still feels itself
            # turning (after a command ends the neck coasts, and what the eye sees is written at a head's column that
            # is moving in the room: read on two adults, 45% of the map's lessons fell in such moments and pointed at
            # the talker 0.35 of the time against 0.50 with the neck at rest)
            if not neck_busy and not (getattr(self, "teach_still", False) and float(np.abs(self.vn).max()) > 1.0):
                e.bind_sound(sal, sc, level if e.hearing else None)
            elif getattr(e, "bind_sync", False):
                e.sync_c = None  # the head's columns have moved: what was seen moving in time with the sound starts over
        # the neck: one slow movement toward where the eye looks, when the eye rests far from its orbit's middle
        orb = np.array([e.yaw, e.pitch], np.float64)
        eye_resting = float(np.linalg.norm(e.v)) < 5.0 and getattr(e, "sac_left", 0.0) <= 1e-9
        # (2026-12-04 14:40) the neck's stop is felt (as the tilt's stop is in the neck-only head): where the neck is at
        # the end of its tilt and the eye asks for more that way, that part is not asked for and does not keep the neck
        # "following". Without it (real rooms, the eyes' life read recording by recording): the eye rested low at its
        # orbit's edge, the neck sat at its stop still commanded downward, the following never ended, the reflex's model
        # was taught for minutes that commands move nothing (its weights went to a tenth) and then the reflex and the
        # neck's gain ran away
        want_n = self.Wn @ orb
        blocked = (self.neck_pitch >= 40.0 - 1e-6 and want_n[1] > 0) or (self.neck_pitch <= -40.0 + 1e-6 and want_n[1] < 0)
        if blocked:
            orb = orb.copy()
            orb[1] = 0.0
        if self.trunk is not None and ((self.neck_yaw >= self.trunk["stop"] - 1e-6 and want_n[0] > 0) or (self.neck_yaw <= -self.trunk["stop"] + 1e-6 and want_n[0] < 0)):
            orb = orb.copy()  # the neck at its stop from the body: that part is not asked for (the body's turn will bring it back)
            orb[0] = 0.0
        ecc = float(np.hypot(orb[0], orb[1]))
        if self.follow == "smooth":
            arrived = False
            if self.following and self.feel_turn:
                self.move["goal"] += own
                left = self.move["goal"] - self.move["turned"]  # what is left of the turn planned
                arrived = float(np.hypot(left[0], 0.0 if blocked else left[1])) < self.EYE_ONLY / 3.0
            ready = not self.following and eye_resting and ecc > self.EYE_ONLY and not (self.feel_turn and (self.move is not None or float(np.linalg.norm(self.vn)) >= 5.0))
            self.waited = self.waited + dt if ready else 0.0
            if ready and self.waited > self.neck_latency - 1e-9:
                self.following = True
                self.move = {"D": np.zeros(2), "C": np.zeros(2), "from": ecc, "goal": np.array([e.yaw, e.pitch], np.float64), "turned": np.zeros(2)}
                self.neck_moves += 1
            elif self.following and (ecc < self.EYE_ONLY / 3.0 or arrived):
                self.following = False
            cmd_n = self.Wn @ orb if self.following else np.zeros(2)
            if blocked:
                cmd_n[1] = 0.0
        elif self.neck_left > 1e-9:
            cmd_n = self.neck_cmd
            self.neck_left -= dt
        elif not neck_busy and eye_resting and ecc > self.EYE_ONLY:
            cmd_n = self.neck_cmd = self.Wn @ orb
            self.neck_left = self.T_NECK - dt
            self.move = {"D": np.zeros(2), "C": np.zeros(2), "from": float(np.hypot(orb[0], orb[1])), "goal": orb.copy(), "turned": np.zeros(2)}
            self.neck_moves += 1
        else:
            cmd_n = np.zeros(2)
        cmd_n = cmd_n + self.rng.normal(0, 1.0, 2) * self.motor_noise_cv * float(np.hypot(cmd_n[0], cmd_n[1]))
        lag = getattr(self, "neck_lag", 0.7)
        cmd_r = np.zeros(2)
        lt = getattr(self, "level_tau", 0.0)
        if lt:
            # (2026-12-06 13:56, 14:29; docs/RESEARCH_LADDER_PREY.md sections 15-17) `level_tau`: the head knows which
            # way is down and its tilt returns toward level over `level_tau` seconds (the righting of the head by
            # the otoliths, there at birth). Given. It is added to whatever else drives the neck and is not sent to
            # the reflex that holds the gaze: the gaze goes down with the head (as first built, 13:56, it acted only
            # when the neck was idle and the reflex turned the eye the other way; the eye then called the neck
            # back, the two fought, and the neck turned toward talkers less: section 16).
            cmd_r = np.array([0.0, -(self.neck_pitch / lt) / (60.0 * self.neck_gain)])
        self.vn = lag * self.vn + (1.0 - lag) * (cmd_n + cmd_r) * 60.0 * self.neck_gain
        sp = float(np.linalg.norm(self.vn))
        if sp > self.neck_speed:
            self.vn *= self.neck_speed / sp
        yaw_step = self.vn[0] * dt
        if self.trunk is not None:  # a neck on a body has a stop each side; what is felt and copied is the part carried out
            stop = self.trunk["stop"]
            done = float(np.clip(self.neck_yaw + yaw_step, -stop, stop)) - self.neck_yaw
            if abs(done - yaw_step) > 1e-9:
                cmd_n = np.array(cmd_n, np.float64)
                cmd_n[0] *= max(0.0, done / yaw_step) if abs(yaw_step) > 1e-9 else 0.0
                self.vn[0] = 0.0
            yaw_step = done
            self.neck_yaw = self.neck_yaw + yaw_step
        else:
            self.neck_yaw = (self.neck_yaw + yaw_step + 180.0) % 360.0 - 180.0
        want = self.neck_pitch + self.vn[1] * dt
        tilt_before = self.neck_pitch
        self.neck_pitch = float(np.clip(want, -40.0, 40.0))
        if self.move is not None:  # the turn felt (what was carried out, the stop included)
            felt = np.array([yaw_step, self.neck_pitch - tilt_before])
            if self.turn_noise_cv:
                felt = felt * (1.0 + self.rng.normal(0, self.turn_noise_cv, 2))
            felt = felt * getattr(self, "turn_gain", 1.0)  # (2026-12-05 12:52) a sense of turning that reads too much or too little
            self.move["turned"] += felt
        if self.neck_pitch != want:
            # stopped on the way: the command's copy is the part carried out
            asked = self.vn[1] * dt
            cmd_n = np.array(cmd_n, np.float64)
            cmd_n[1] *= max(0.0, float((self.neck_pitch - (want - asked)) / asked)) if abs(asked) > 1e-9 else 0.0
            self.vn[1] = 0.0
        # the reflex: the eye turns back by what the neck's movement is predicted to do to the view
        if getattr(self.re_n, "field", None) is not None:
            self.re_n.field = self._elevation_field()
        s_n = self.re_n.sent(cmd_n)
        self.re_n.applied = np.zeros(2)
        if self.vor_on:
            old = np.array([e.yaw, e.pitch], np.float64)
            e.yaw = float(np.clip(e.yaw - s_n[0], -self.orbit[0], self.orbit[0]))
            e.pitch = float(np.clip(e.pitch - s_n[1], -self.orbit[1], self.orbit[1]))
            # (13:20) what the eye carried out of the reflex's command (less than asked at the orbit's edge): the
            # reflex's model is taught by the slip left once that is taken into account (organic/orient.py Reafference)
            self.re_n.applied = np.array([old[0] - e.yaw, old[1] - e.pitch])
            if self.move is not None:
                self.move["D"] += np.array([e.yaw, e.pitch]) - old
        if self.move is not None:
            self.move["C"] += cmd_n
            if self.neck_left <= 1e-9 and not self.following and float(np.linalg.norm(self.vn)) < 5.0:
                # the movement is over: how far the reflex turned the eye back is how far the head turned; the orbit's
                # place that far out moves its command toward the one just sent (as the eye's map is taught)
                # the movement is over: how far the reflex turned the eye back (D) is how far the head turned, and the
                # command that did it (C) is what a place that far out should call for: the gain moves by the delta rule
                D, C = -self.move["D"], self.move["C"] * dt / self.T_NECK
                if self.feel_turn:
                    D = self.move["turned"]
                if learn and self.learn_neck and float(np.hypot(D[0], D[1])) > 2.0:
                    self.Wn += 0.1 * np.outer(C - self.Wn @ D, D) / float(D @ D)
                self.recentre = (self.recentre + [(self.move["from"], float(np.hypot(e.yaw, e.pitch)))])[-300:]
                self.move = None
        if self.trunk is not None and hasattr(room, "go"):
            self._body_after(room)
        if hasattr(room, "hunt"):
            # (2026-12-06 11:38; docs/RESEARCH_LADDER_PREY.md section 9) a room with prey: the gaze of this step is
            # the hunt (the room's rule decides what is caught; the head is told nothing unless it has a store)
            self.caught_now = room.hunt(e.yaw, e.pitch)
            sk_ = (self.trunk or {}).get("strike") if getattr(self, "trunk", None) is not None else None
            if sk_ is not None and sk_.get("try") is not None and getattr(room, "struck", False):
                # (section 122) the strike has ended: its cell's synapse moves toward what it brought (a prey eaten, or none)
                k_, out_ = sk_["try"], 1.0 if self.caught_now > 0 else 0.0
                sk_["n"][k_] += 1; sk_["hit"][k_] += out_; sk_["try"] = None
                if learn:
                    sk_["w"][k_] = max(sk_["floor"], float(sk_["w"][k_] + sk_["rate"] * (out_ - sk_["w"][k_])))
            tr = getattr(e, "trust", None)
            if tr is not None and tr.get("rule") == "need":
                # (2026-12-07 15:30; docs/RESEARCH_LADDER_PREY.md section 41) `trust`, second version: the outcome that
                # teaches the worth of a sense is the need met (a prey eaten), the same judge for both senses, not
                # something seen at the fovea (that judge is sight itself: it favoured sight's own calls and was
                # blind at dusk). Every saccade the map called is kept for `window` seconds with each sense's share
                # in calling it; a prey eaten in that time is its outcome (1), none (0), and each worth moves toward
                # the outcome by its share: `q <- q + rate x share x (outcome - q)`, each sense foretelling for
                # itself. Given: that eating is felt, and that it reaches the two worths. Learned: the worths.
                pend, keep = tr.get("pending", []), []
                ate = self.caught_now > 0
                if learn and tr.get("recover"):
                    # third version: a worth not exercised drifts back toward the more worthy sense's over `recover`
                    # seconds (an extinguished response returns with time: spontaneous recovery, Pavlov 1927), so a
                    # sense once set aside is tried again; if it still misleads its own calls bring it down again
                    top = max(tr["s"], tr["v"])
                    if tr.get("rest"):
                        # (2026-12-11; docs/RESEARCH_LADDER_PREY.md sections 124-125) `rest`: the drift as it was
                        # described. As built above it acts at every step, also while the sense is being tried and
                        # failing, and it then holds a lying sense near half of the other's worth (124). An
                        # extinguished response returns with time away from its trials, not during them: here the
                        # drift of a sense is held back by its own calls still waiting for their outcome, by the
                        # largest share it has among them (the trace of a call is what the lesson uses; while it
                        # stands the worth is being taught, not resting). Given: that the trace holds the drift.
                        hs_ = max([float(sh[0]) for sh, _ in pend if sh is not None], default=0.0)
                        hv_ = max([float(sh[1]) for sh, _ in pend if sh is not None], default=0.0)
                        tr["s"] += self.dt / tr["recover"] * (top - tr["s"]) * (1.0 - hs_)
                        tr["v"] += self.dt / tr["recover"] * (top - tr["v"]) * (1.0 - hv_)
                        tr["rest_s"] = tr.get("rest_s", 0.0) + self.dt * (1.0 - hs_)  # (for reading) seconds each sense rested
                        tr["rest_v"] = tr.get("rest_v", 0.0) + self.dt * (1.0 - hv_)
                    else:
                        tr["s"] += self.dt / tr["recover"] * (top - tr["s"])
                        tr["v"] += self.dt / tr["recover"] * (top - tr["v"])
                for sh, age in pend:
                    age += self.dt
                    if ate or age >= tr.get("window", 4.0):
                        if learn and sh is None:  # a spontaneous saccade: what looking at random earns
                            tr["base"] = float(np.clip(tr["base"] + tr.get("base_rate", tr.get("rate", 0.003)) * ((1.0 if ate else 0.0) - tr["base"]), 0.0, 1.0))
                        elif learn:
                            o = 1.0 if ate else 0.0
                            tr["s"] = float(np.clip(tr["s"] + tr.get("rate", 0.003) * sh[0] * (o - tr["s"]), 0.002, 1.0))
                            tr["v"] = float(np.clip(tr["v"] + tr.get("rate", 0.003) * sh[1] * (o - tr["v"]), 0.002, 1.0))
                            tr["n"] = tr.get("n", 0) + 1
                            tr["found"] = tr.get("found", 0) + int(ate)
                            if tr["n"] % 250 == 0:
                                tr.setdefault("log", []).append((tr["n"], round(tr["s"], 4), round(tr["v"], 4), None if tr.get("base") is None else round(tr["base"], 4)))
                    else:
                        keep.append([sh, age])
                tr["pending"] = keep
        st = getattr(self, "store", None)
        if st is not None:
            # (2026-12-06 11:46; docs/RESEARCH_LADDER_PREY.md section 9) one store of energy: it falls with time and
            # with the neck's movement and rises with each prey caught; hunger is how empty it is. It moves only
            # while the head lives (in an examination it stays as it was, or at `hunger_clamp`). Nothing is taught
            # by eating: hunger is a state that sets gains (organic/orient.py `hunger`) and weighs the two costs of
            # the eye's range below.
            if learn:
                eff = float(np.abs(self.vn).sum()) / 120.0  # the neck's effort this step, as organic/body.py counts speed
                # (2026-12-08; section 60) a bout costs: while the body's bout runs, `trunk` of the store a minute (absent: nothing)
                trunk_cost = st.get("trunk", 0.0) * (1.0 if getattr(room, "bout_on", False) else 0.0)
                st["spent_trunk"] = st.get("spent_trunk", 0.0) + dt / 60.0 * trunk_cost
                st["empty_s"] = st.get("empty_s", 0.0) + (dt if st["E"] <= 1e-9 else 0.0)
                st["E"] = float(np.clip(st["E"] - dt / 60.0 * (st["basal"] + st["move"] * eff + trunk_cost) + st["prey"] * getattr(self, "caught_now", 0), 0.0, 1.0))
                st["eaten"] += getattr(self, "caught_now", 0)
                st["spent_moving"] += dt / 60.0 * st["move"] * eff
                st["t"] += dt
                if st["t"] >= 60.0 * (len(st["log"]) + 1):  # the store's course, a reading a minute
                    st["log"].append((round(st["E"], 3), st["eaten"]))
            clamp = getattr(self, "hunger_clamp", None)
            e.hunger = float(1.0 - st["E"]) if clamp is None else float(clamp)
        body = getattr(self, "body", None)
        if body is not None:
            # (2026-12-06 08:08; docs/RESEARCH_VALUE_AND_COST.md section 6, part 5) the neck's body (organic/body.py:
            # activity, metabolites, fatigue, ache), driven by the neck's own movement. With `learn_range` the range
            # the eye covers alone before the neck follows is no longer fixed: it widens while the pan motor's
            # afferents of fatigue and ache are active and narrows while the eye is held at the edge of its orbit
            # (two opposed costs of equal weight; in people the range is individual and plastic, wider after days in
            # a neck collar, Stahl 2001, and the head's share falls within trials when the head is made heavier,
            # Saglam et al. 2011; the muscle's afferents brake the drive, Amann et al. 2011). Given: the two costs
            # and their weight, the rate (three degrees a minute at full imbalance). Learned: the range.
            self._bf.v, self._bf.pitch = np.array(self.vn, np.float64), float(self.neck_pitch)
            body.after(self._bf, 0.0)
            if learn and getattr(self, "learn_range", False):
                # (2026-12-06 09:11) the afferents count when they are over their thresholds (fatigue over a half, any
                # ache), as the joint is read in the examinations. As first built (08:08) their raw level was used,
                # and the fatigue channel rests at 0.17 whenever any metabolite is there: the range ran to its upper
                # end in every life within the eyes' half hour, whatever the neck did
                a_neck = float(body.chan[0, 1] > 0.5) + float(body.chan[0, 2] > 0.0)
                a_eye = 1.0 if abs(e.yaw) >= self.orbit[0] - 2.0 else 0.0
                hg = getattr(e, "hunger", None)
                if hg is not None:
                    # (2026-12-06 11:46) with a store: a lasting ache counts for less while hungry (hunger suppresses
                    # lasting pain and leaves sharp pain: Alhadeff et al. 2018), and the eye held at the edge of its
                    # orbit (prey beyond it are lost) counts by how hungry the head is. At hunger 0.5 the rule is
                    # the one of 09:11; fed, the range widens and the neck rests; hungry, it narrows and the neck works.
                    # (13:13) the need cell's two other synapses (`need_w`, given): -1 onto what the ache counts for,
                    # +2 onto what the eye's strain counts for
                    nw = getattr(self, "need_w", None) or {"ache": -1.0, "edge": 2.0}
                    a_neck = float(body.chan[0, 1] > 0.5) + float(body.chan[0, 2] > 0.0) * (1.0 + nw["ache"] * float(hg))
                    a_eye *= nw["edge"] * float(hg)
                self.EYE_ONLY = float(np.clip(self.EYE_ONLY + dt / 60.0 * 3.0 * (a_neck - a_eye), 5.0, self.orbit[0] - 2.0))
        return {"eye_still": eye_resting, "neck_busy": neck_busy, "sal": sal, "sc": sc}

    def knowledge(self):
        """What the maps know, read directly: the eye's map as the slope of the turn a site's command asks (held its time)
        against the site's place; the neck's gain the same way; and how far from the orbit's middle the eye was left
        after the last neck movements, as a share of where it was before them."""
        e = self.eye
        turn_e = e.M * 60.0 * e.gain * e.T_REF
        R = np.array(self.recentre[-100:]) if len(self.recentre) >= 10 else None
        P = np.array(self.__dict__.get("eye_pred", []))
        return {"eye_map_slope_yaw": round(float(np.polyfit(e.cell_dx.ravel(), turn_e[:, 0], 1)[0]), 2),
                "eye_map_r_yaw": round(float(np.corrcoef(turn_e[:, 0], e.cell_dx.ravel())[0, 1]), 2),
"eye_model_slope": round(float(np.polyfit(P[:, 0], P[:, 1], 1)[0]), 2) if len(P) > 30 else None,
                "neck_gain_yaw": round(float(self.Wn[0, 0] * 60.0 * self.neck_gain * self.T_NECK), 2),
                "orbit_after_neck_move": round(float(R[:, 1].mean() / R[:, 0].mean()), 2) if R is not None else None,
                **({"eye_only_range": round(float(self.EYE_ONLY), 1)} if getattr(self, "body", None) is not None else {}),
                **({"saccade_lead_steps": round(float(e.lead), 2), "lead_lessons": int(getattr(e, "lead_lessons", 0))} if getattr(e, "lead", None) is not None else {}),
                **({"store": round(self.store["E"], 3), "eaten_in_life": int(self.store["eaten"])} if getattr(self, "store", None) is not None else {}),
                **({"sheet (living, grown, born, died)": [int(e.alive.sum()), int((e.sheet["pts"] >= e.sheet["points"]).sum()), int(e.sheet["born"]), int(e.sheet["died"])],
                    "sheet_living_by_row": e.alive.reshape(e.grid[1], e.grid[0]).sum(1).astype(int).tolist(),
                    "sheet_living_by_column": e.alive.reshape(e.grid[1], e.grid[0]).sum(0).astype(int).tolist()} if getattr(e, "sheet", None) is not None else {}),
                **(e.net.knowledge() if getattr(e, "net", None) is not None else {})}
