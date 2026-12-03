"""A stream brain: no turns, a 10 ms clock, streams in and streams out at once (docs/ASYNC.md; Kris, 2026-11-26).

Kris: "every neuron ticks and send info ... stream in stream out". Every population here updates at each step of
the clock (DT, 10 ms) with its own time constant, and passes on only what changed (as spikes carry only events);
every output is a population racing to its own threshold, and whichever wins acts, while everything else goes on.
Nothing waits for anything: the eye moves when its drive wins, the mouth sounds when its drive wins, hearing and
seeing never stop.

This first version is the substrate, not a learner: the eye (reflex salience and a race between places), hearing
(the cochlea's frames through a hearing cortex built by the eye's own rule) and a babbling mouth, with one plastic
link (sight and sound associated by Hebb's rule while both stream). What it is for: to show the parts running at
once and to measure their rhythms and their cost, before the learned organs move in (docs/ASYNC.md).

    brain = StreamBrain(cortex, hearing_layer)
    for t, frame, sound_row in world:        # frame or None (a new picture), sound_row or None (10 ms of sound)
        events = brain.step(frame, sound_row) # what the brain did in these 10 ms: looked, sounded
"""
import numpy as np

DT = 0.010  # seconds a step



SPACE_BYTE = 32


class _HandKeys:
    """(2026-12-02 00:33) The keys of a turn typed by the hand (organic/hand.py), one asked for at a time: its keys while
    it has a plan, then one space; empty after it."""

    def __init__(self, hand):
        self.hand, self.done = hand, False

    def __bool__(self):
        return not self.done

    def pop(self, i=0):
        k = self.hand.next_key()
        if k is None:
            self.done = True
            return " "
        return chr(k)


class Leaky:
    """A population's state: it follows its input with time constant tau (seconds); `changed` says whether it moved
    enough to be worth sending on (change-only propagation)."""

    def __init__(self, n, tau, eps=1e-3):
        self.x, self.k, self.eps, self.sent = np.zeros(n, np.float32), DT / tau, eps, np.zeros(n, np.float32)

    def step(self, drive):
        self.x += self.k * (drive - self.x)
        if np.abs(self.x - self.sent).max() > self.eps * (np.abs(self.sent).max() + 1e-6):
            self.sent = self.x.copy()
            return True
        return False


class Race:
    """Outputs racing to a threshold of 1: each accumulates its drive plus noise; the first to cross acts, and all
    start again (the race of movement populations before a saccade; a LATER-like accumulator). The drives are taken
    relative to the strongest (divisive normalisation), times `rate`: the strongest crosses in about 1 / rate seconds,
    the rate the act is known to have (3-4 fixations a second); noise lets a weaker one win at times."""

    def __init__(self, n, rate, noise, rng):
        self.acc, self.rate, self.noise, self.rng = np.zeros(n, np.float32), rate, noise, rng

    def step(self, drive, hold=0.0):
        """`hold`: the drive of what is held now (the place the eye is on). Another gathers only by what it draws above
        that; while what is held is the strongest thing there is, only noise can carry the eye off (2026-11-29 00:32,
        01:23; the fixation cells that hold down the cells that launch a saccade)."""
        top = max(float(drive.max()), float(hold))
        d = self.rate * np.maximum(drive - hold, 0) / top if top > 0 else np.zeros_like(drive)
        self.acc += DT * d + self.noise * np.sqrt(DT) * self.rng.standard_normal(len(d)) * (drive > 0)
        self.acc = np.maximum(self.acc, 0)
        k = int(np.argmax(self.acc))
        if self.acc[k] >= 1.0:
            self.acc[:] = 0
            return k
        return None


def places(img, side=None):
    """The nine places the eye can point to (3 x 3 windows of half the view) and how far each stands out from its
    surround (organic/gaze.py's centre-surround, every place kept)."""
    img = np.asarray(img, np.float32)
    H, W = img.shape[:2]
    side = side or H // 2
    ring, step = side // 8, side // 2
    energy = np.abs(img - np.median(img.reshape(-1, img.shape[2]), axis=0)).mean(axis=2)
    total = np.pad(np.pad(energy, ring).cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    area = lambda r0, c0, r1, c1: total[r1, c1] - total[r0, c1] - total[r1, c0] + total[r0, c0]  # noqa: E731
    out = []
    for r in range(0, H - side + 1, step):
        for c in range(0, W - side + 1, step):
            inside = area(r + ring, c + ring, r + ring + side, c + ring + side)
            outside = area(r, c, r + side + 2 * ring, c + side + 2 * ring) - inside
            r0, c0, r1, c1 = max(r - ring, 0), max(c - ring, 0), min(r + side + ring, H), min(c + side + ring, W)
            ring_area = max((r1 - r0) * (c1 - c0) - side * side, 1)
            out.append((r, c, max(inside / (side * side) - outside / ring_area, 0.0)))
    return out


def motion(img, before, reach=3):
    """What changed between two frames against the view's own flow: the frame before is shifted by the whole-pixel
    step (up to `reach` each way) that matches it best, and what still changes moved by itself (the self-motion of
    head and camera discounted, as the optokinetic system and MST do; to verify). Each place's change less the
    frame's median change; zero at the edge the shift cannot reach (2026-11-27, experiments/core50_pursuit_probe.py)."""
    a, b = np.asarray(img, np.float32), np.asarray(before, np.float32)
    H, W = a.shape[:2]
    best, m = None, None
    for dy in range(-reach, reach + 1):
        for dx in range(-reach, reach + 1):
            d = np.abs(a[reach: H - reach, reach: W - reach] - b[reach - dy: H - reach - dy, reach - dx: W - reach - dx]).mean(axis=2)
            if best is None or d.mean() < best:
                best, m = d.mean(), d
    m = np.pad(m, reach)
    return np.maximum(m - np.median(m), 0)


class TraceLink:
    """Units that leave a trace fading over `tau` seconds, tied by Hebb's rule to what the eye holds while the trace
    lasts (every 50 ms, a sum; the kinds' link in StreamBrain is the same rule). `recall`: what the eye held with the
    units now active, less what it held with units on the whole."""

    def __init__(self, n, tau):
        self.tau, self.trace, self.time, self.steps = tau, np.zeros(n, np.float32), np.zeros(n, np.float64), 0
        self.link, self.sight_sum, self.sight_time = None, None, 0.0

    def step(self, sight):
        self.trace *= np.float32(np.exp(-DT / self.tau))
        self.steps += 1
        if sight is not None and self.steps % 5 == 0:
            idx = np.nonzero(self.trace > 0.02)[0]
            if len(idx):
                if self.link is None:
                    self.link, self.sight_sum = np.zeros((len(self.trace), len(sight)), np.float32), np.zeros(len(sight), np.float64)
                w = self.trace[idx] * np.float32(5 * DT / self.tau)
                self.link[idx] += w[:, None] * sight[None, :]
                self.time[idx] += w
                self.sight_sum += float(w.sum()) * sight
                self.sight_time += float(w.sum())

    def recall(self, q=None):
        q = self.trace if q is None else q
        if self.link is None or self.sight_time <= 0:
            return None
        idx = np.nonzero((q > 0.02) & (self.time > 0))[0]
        t = float(q[idx] @ self.time[idx]) if len(idx) else 0.0
        if t <= 0:
            return None
        return (q[idx] @ self.link[idx]) / t - (self.sight_sum / self.sight_time).astype(np.float32)


class StreamBrain:
    def __init__(self, cortex, hearing, seed=0, motor_units=32, fixation_rate=3.5, babble_rate=2.0, tract=None, bands=4, habit_step=1.0, echo_tau=None, heard_habit=0.0,
                 motion_drive=False, pursuit_tau=None, view=None):
        self.rng = np.random.default_rng(seed)
        # Two reflexes of the eye, off by default (2026-11-27, docs/VISION.md 04:57): `motion_drive`, what moves against
        # the view's own flow draws saccades as well as what stands out (each relative to its own strongest, then
        # added: the colliculus's priority map; to verify); `pursuit_tau` (seconds), between saccades the eye drifts
        # toward the centre of that motion within its own field (smooth pursuit: Lisberger 2010).
        self.motion_drive, self.pursuit_tau = motion_drive, pursuit_tau
        # `view` (pixels; None: the frame's own size, as before): the size the fixated half of the frame is brought to for
        # the cortex. A camera frame of 128 with view 64 gives the fovea the picture's own pixels (2026-11-27, docs/LIVE.md).
        self.view_size, self.said_pcm = view, None
        # `sight_later` (None: the cortex answers within the step, as before): an object the fixated window is handed
        # to, `sight_later(window)`, whose `code` is the cortex's answer to the last window it finished, or None. The
        # cortex then works beside the clock and the sight population gets each view when it is ready (tens of
        # milliseconds late, as a visual cortex is), and the frame is looked at once, not twice (organic/live.py).
        self.sight_later = None
        # `room` (None: a sound is anything above digital silence, as in the probes): for a microphone, which is never
        # silent. The ear keeps the quietest level of the last while (it sinks at once, rises over room[0] seconds: the
        # background it has adapted to) and the loudest (rises at once, fades over room[1] seconds); a sound is what
        # stands more than a tenth of the way from the one to the other, the text-free ear's rule for quiet (a tenth
        # of the loudest moment) measured above the background. Provisional (docs/LIVE.md): set for the live page.
        self.room, self.floor, self.top = None, None, None
        # The text-free ear and its link to sight (None: not there, as before; `give_ear`; docs/VISION.md 2026-11-28
        # 00:36 and 00:38): sound kinds as organic/hear_stream.py hears them, each leaving a trace that fades over
        # `kind_tau` seconds, tied by Hebb's rule to what the eye holds while the trace lasts.
        self.kinds_ear = None
        # Typed letters as a stream (None: not there; `give_letters`; docs/VISION.md 2026-11-28 01:28, 01:29): each
        # letter typed excites the unit of the run of 3 and of 4 letters that ends with it (a fixed hash, as the
        # lives' ear codes runs of bytes; no word is cut), and each unit's trace is tied to what the eye holds.
        self.letters = None
        self.before, self.moving, self.pos, self.pos_seen, self.target = None, None, None, None, None
        self.cortex, self.hearing = cortex, hearing  # a VisualCortex2 with its relay; a Layer2 on the cochlea's frames
        self.t, self.frame, self.places, self.where = 0.0, None, [], 4  # the centre place to begin with
        self.ior = np.zeros(9, np.float32)  # inhibition of return, fading over about a second
        self.eye = Race(9, fixation_rate, 0.5, self.rng)
        self.blind = 0.0  # a saccade takes about 30 ms, in which nothing new is seen
        self.sight = Leaky(cortex.relay.Z.shape[0], tau=0.05)  # what is seen, settling over 50 ms after each change
        self.sound_rows = []  # the last 80 ms of the cochlea, for the hearing cortex's window
        self.sound = None  # the hearing population, sized at the first sound
        self.mouth = Race(motor_units, babble_rate, 0.5, self.rng)  # spontaneous babble, a few a second
        self.habit = np.ones(motor_units, np.float32)
        self.habit_step = habit_step  # how much a gesture made becomes more likely (0: babbling explores evenly)
        self.bands = bands  # stretches of the bands the hearing code keeps apart
        # a vocal tract (organic/vocal.py): each motor unit a gesture, a place in the vowel space; what it sounds like is
        # heard, not known. None: the mouth makes symbols, as in the first version.
        self.tract, self.gestures, self.own = tract, None, []
        if tract is not None and getattr(tract, "kind", "") == "tube":
            self.gestures = self._shapes(motor_units)
        elif tract is not None:
            f1 = self.rng.uniform(250, 850, motor_units)
            f2 = np.maximum(self.rng.uniform(700, 2500, motor_units), f1 + 300)
            self.gestures = np.stack([f1, f2], 1)
        self.saying, self.said_codes = None, []  # the gesture being said and the hearing codes while it sounds
        self.amap, self.amap_n = None, np.zeros(motor_units)  # what each gesture sounds like (Hebb: the running mean of the hearing while it is said)
        self.imitate = tract is not None  # what is heard drives the gestures whose learned sound matches it (covert imitation)
        # an echo of what was heard (echoic memory lasts a second or more; to verify: Cowan 1984): the last stretch of
        # sound, from its onset to the silence after it, held as a whole and fading over echo_tau seconds until the next
        # stretch replaces it (a fading average mixed each sound with the one before: tried 2026-11-26, imitation fell to
        # chance). Not taken in while the mouth sounds (speaking-induced suppression: Houde et al. 2002, to verify).
        # Imitation reads the stretch being heard, or else the echo. None: the 50 ms hearing population, as before.
        self.echo_tau, self.echo, self.echo_strength, self.stretch, self.stretch_n = echo_tau, None, 0.0, None, 0
        self.heard_habit = heard_habit  # habits from what is heard: a heard sound strengthens the habits of the gestures it matches
        # sight <-> sound, Hebb's rule while both stream (experiments/av_probe.py): `assoc` is the running mean of the
        # two populations' product; kept as the sum and the count (2026-11-27: one pass over the synapses a step
        # instead of three, for the live brain; the same numbers to rounding)
        self.link_sum = None
        self.n_assoc = 0
        self.log = []

    def _shapes(self, n):
        """A gesture of a mouth that can close (organic/vocal_tube.py): a shape the tract moves to. The motor units are
        scattered at random through what the muscles can do: the tongue's place and height anywhere; the lips from
        pressed shut to wide (a quarter of the range is past touching, so one unit in five shuts the mouth); the soft
        palate shut for half the units and open to some degree for the rest. These ranges are mine (2026-11-28)."""
        return np.stack([self.rng.uniform(0, 1, n), self.rng.uniform(0, 1, n), np.clip(self.rng.uniform(-0.25, 1, n), 0, 1),
                         np.clip(self.rng.uniform(-1, 1, n), 0, 1)], 1).astype(np.float32)

    def give_tube(self, tract):
        """A new mouth for a brain that had the mouth of formants: what its old gestures sounded like is no use to it,
        so the mouth's habits and its map from gesture to sound begin again; nothing else is touched."""
        self.tract, self.gestures = tract, self._shapes(len(self.habit))
        self.habit[:] = 1.0
        self.amap, self.amap_n = None, np.zeros(len(self.habit))
        self.saying, self.said_codes, self.own, self.said_pcm = None, [], [], None

    def give_letters(self, units=2048, tau=2.0):
        self.letters, self.typed, self.typed_at = TraceLink(units, tau), b" ", self.t

    def give_word_forms(self, cap=4096):
        """(2026-11-30 00:41) Word forms (organic/word_forms.py): what the brain will type (LIVE.md decision 35)."""
        from .word_forms import WordForms
        n = len(self.kind_trace) if getattr(self, "kind_trace", None) is not None else 0
        self.word_forms, self.run = WordForms(n, len(self.sight.x) if getattr(self.sight, "x", None) is not None else 4096, cap=cap), b""

    def _begin_typing(self, events):
        """(2026-11-30 03:17) The turn has come (the drive's call) and the voice is the keys: the word form most excited by
        what is in mind (the sounds heard in the last seconds, `mind_trace`, and what the eye holds) is chosen whole and
        will be played out key by key (organic/word_forms.py `choose`). Sound units under the floor that counts a trace
        as live elsewhere (0.02) are not in mind. Its own keys are not read back (as its own voice is taken out of what
        it hears)."""
        fm = getattr(self, "form_mind", None)
        if getattr(self, "byte_hand", None) is not None:
            self._begin_hand(events)
            return
        if getattr(self, "channel_gain", False):
            form, stand = self._choose_by_channels()
        elif fm:
            form = max(fm, key=fm.get)  # the word held most in mind of those heard (`_hold_forms`)
            stand = fm[form]
        else:
            mt = getattr(self, "mind_trace", None)
            q = None if mt is None else np.where(mt > 0.02, mt, 0).astype(np.float32)
            form, stand = self.word_forms.choose(sound_trace=q, sight=self.sight.x if self.frame is not None else None)
        if form is None:
            return
        self.typing, self.key_due = list(form) + [" "], self.t
        # (2026-12-01 19:03) its keys at the pace it met them: the form's own learned duration spread over its letters,
        # else the pace of the keys it has met, else (a brain that has met none) `key_s`
        secs = self.word_forms.seconds(form) if getattr(self, "learned_pace", False) else None
        kp = getattr(self, "key_pace", None) if getattr(self, "learned_pace", False) else None
        self.key_every = secs / max(1, len(form)) if secs else (float(np.exp(kp)) if kp is not None else getattr(self, "key_s", 0.15))
        events.append(("word", form, stand))

    def _begin_hand(self, events):
        """(2026-12-02 00:33; organic/hand.py; docs/RESEARCH_KEYS.md) The turn, typed key by key: the forms in mind (the
        channels' scores, `_channel_scores`: the few within one spread of the best, each by how far it stands) and the run
        just read (if read within `mind_tau`) load one plan, weighed by their channels' surprise; the hand types it out one
        key at a time (`_type_keys`), and the word is told when its last key is typed."""
        hand, wf = self.byte_hand, self.word_forms
        score, g = self._channel_scores()
        forms = {}
        if score is not None and np.any(score):
            z = (score - score.mean()) / (score.std() + 1e-8)
            top = np.argsort(-z)[:3]
            forms = {int(k): float(np.exp(z[k] - z[top[0]])) for k in top if z[k] > 0 and z[top[0]] - z[k] < 1.0}
        read = getattr(self, "read_last", b"") if self.t - getattr(self, "read_last_t", -1e9) < getattr(self, "mind_tau", 8.0) else b""
        g_read = g.get("read", 0.0) if g else 0.0
        g_forms = (g.get("heard", 0.0) + g.get("seen", 0.0)) if g else 1.0
        if read and g_read == 0.0 and g_forms == 0.0:
            g_read = 1.0
        hand.begin(forms=forms, read_bytes=read, weights={"forms": g_forms if forms else 0.0, "read": g_read if read else 0.0})
        self.typing, self.key_due, self.hand_word = _HandKeys(hand), self.t, ""
        best = max(forms, key=forms.get) if forms else None
        secs = wf.seconds(wf.forms[best]) if (best is not None and getattr(self, "learned_pace", False)) else None
        kp = getattr(self, "key_pace", None) if getattr(self, "learned_pace", False) else None
        self.key_every = secs / max(1, len(wf.forms[best])) if secs else (float(np.exp(kp)) if kp is not None else getattr(self, "key_s", 0.15))
        self.hand_stand = float(score.max()) if score is not None and np.any(score) else 0.0

    def _channel_scores(self):
        """The channels' scores over the forms, weighed by their surprise (as `_choose_by_channels`), and the gains."""
        wf = self.word_forms
        n = len(wf.forms)
        if n == 0:
            return None, {}
        z = self._channel_vectors()
        a, cm = self._channel_activity(), self.__dict__.get("channel_mean", {})
        s = {c: max(0.0, a[c] - cm.get(c, 0.0)) / (cm.get(c, 0.0) + 1e-3) for c in z}
        tot = sum(s.values())
        g = {c: (s[c] / (1.0 + tot)) if tot > 0 else 1.0 for c in z}
        score = np.zeros(n, np.float32)
        for c, v in z.items():
            if np.any(v):
                score += g[c] * (v - v.mean()) / (v.std() + 1e-8)
        self.channel_gains = {c: round(float(g[c]), 3) for c in g}
        return score, g

    def _channel_vectors(self):
        """Each channel's scores over the forms: held as heard (`form_mind`; without it, the forms' match to the sounds
        in mind, `mind_trace`), held as read (`read_mind`), and the forms' match to what the eye holds."""
        wf = self.word_forms
        n = len(wf.forms)
        z = {}
        for c, store in (("heard", getattr(self, "form_mind", None)), ("read", getattr(self, "read_mind", None))):
            v = np.zeros(n, np.float32)
            for f, h in (store or {}).items():
                k = wf.index.get(f)
                if k is not None:
                    v[k] = h
            z[c] = v
        if not isinstance(getattr(self, "form_mind", None), dict):
            mt = getattr(self, "mind_trace", None)
            z["heard"] = wf.sound_scores(np.where(mt > 0.02, mt, 0).astype(np.float32)) if mt is not None else z["heard"]
        x = getattr(self.sight, "x", None) if self.frame is not None else None
        z["seen"] = wf.sight_scores(x) if x is not None else np.zeros(n, np.float32)
        return z

    def _channel_activity(self):
        """(2026-12-02 00:23) How active each channel is now: the words held as heard (their summed hold), the words held as
        read, and how far the eye's view departs from the view it has been seeing (1 - cosine with its running mean)."""
        fm = getattr(self, "form_mind", None)
        if isinstance(fm, dict):
            heard = float(sum(fm.values()))
        else:  # (20:56) without held forms (as the page runs), how much of what was heard is still in mind
            mt = getattr(self, "mind_trace", None)
            heard = float(np.sum(np.where(mt > 0.02, mt, 0))) if mt is not None else 0.0
        a = {"heard": heard, "read": float(sum((getattr(self, "read_mind", None) or {}).values()))}
        x = getattr(self.sight, "x", None) if self.frame is not None else None
        if x is not None:
            m = self.__dict__.get("view_mean")
            if m is None or len(m) != len(x):
                m = self.view_mean = np.asarray(x, np.float32).copy()
            a["seen"] = float(1 - np.dot(x, m) / (np.linalg.norm(x) * np.linalg.norm(m) + 1e-8))
        else:
            a["seen"] = 0.0
        return a

    def _channel_tick(self):
        """Every 100 ms: read words fade as heard ones do (`mind_tau`); each channel's running mean activity (about 30 s)
        and the eye's running mean view (about 10 s) move."""
        k = float(np.exp(-10 * DT / getattr(self, "mind_tau", 8.0)))
        rm = getattr(self, "read_mind", None)
        if rm:
            for f in list(rm):
                rm[f] *= k
                if rm[f] < 1e-3:
                    del rm[f]
        a = self._channel_activity()
        cm = self.__dict__.setdefault("channel_mean", dict(a))
        for c, v in a.items():
            cm[c] = cm.get(c, v) + (10 * DT / 30.0) * (v - cm.get(c, v))
        x = getattr(self.sight, "x", None) if self.frame is not None else None
        if x is not None and self.__dict__.get("view_mean") is not None and len(self.view_mean) == len(x):
            self.view_mean += (10 * DT / 10.0) * (np.asarray(x, np.float32) - self.view_mean)

    def _choose_by_channels(self):
        """(2026-12-02 00:23; docs/RESEARCH_ATTENTION_CHANNELS.md candidate 1; Kris: "si escribo y la pantalla no cambia
        debería ser capaz de dirigir su atención plena a lo escrito y viceversa") The word typed at the turn, from three
        channels: the words held as heard (`form_mind`), the words held as read (`read_mind`) and what the eye holds (each
        form's link to sight). Each channel's scores over the forms are put on one scale (less their mean, over their
        spread), and weighed by that channel's surprise: how far its activity now stands above its own usual level,
        relative to it, over the sum of the three and one (divisive normalisation: Ohshiro, Angelaki & DeAngelis 2011;
        unattended or unchanging inputs are turned down in thalamus and cortex: Wimmer et al. 2015; Nakajima, Schmitt &
        Halassa 2019; the unchanging adapts away, the change is attended: stimulus-specific adaptation and the mismatch
        response). A still view gives the eye no weight and the words typed or said take the turn; a new view with no
        words gives it to the eye. With no surprise anywhere, the three count alike."""
        wf = self.word_forms
        n = len(wf.forms)
        if n == 0:
            return None, 0.0
        z = self._channel_vectors()
        a, cm = self._channel_activity(), self.__dict__.get("channel_mean", {})
        s = {c: max(0.0, a[c] - cm.get(c, 0.0)) / (cm.get(c, 0.0) + 1e-3) for c in z}
        tot = sum(s.values())
        g = {c: (s[c] / (1.0 + tot)) if tot > 0 else 1.0 for c in z}
        score = np.zeros(n, np.float32)
        for c, v in z.items():
            if np.any(v):
                score += g[c] * (v - v.mean()) / (v.std() + 1e-8)
        self.channel_gains = {c: round(float(g[c]), 3) for c in g}
        if not np.any(score):
            return None, 0.0
        k = int(np.argmax(score))
        return wf.forms[k], float((score[k] - score.mean()) / (score.std() + 1e-8))

    def _turn_learning(self, vd, heard, calling, events):
        """(2026-12-01 11:31; LIVE.md, Kris: "pq no emerge... no está aprendiendo el ritmo de conversación") A fast answer to
        the partner's stopping, learned from the partner's replies; off unless the drive has a "W".

        - **An offset unit**: when a voice that lasted 0.2 s or more ends, a unit fires a burst that fades over 0.3 s
          (auditory cortex and brainstem have neurons that answer the end of a sound: Scholl, Gao & Wehr 2010;
          Kopp-Scheinpflug, Sinclair & Linden 2018). Its synapse onto the drive has a weight W, 0 at birth: the drive
          gets W times the burst. Its trace for learning fades over 2 s (eligibility for dopamine in the striatum lasts
          about 0.3-2 s: Yagishita et al. 2014).
        - **A reply as the third factor**: when its turn is taken, the offset's trace at that moment is kept; if a voice
          starts (0.2 s or more) within 3 s after its turn ends, the turn was answered (r = 1), else not (r = 0). W moves by
          the rate times (r less the usual r) times the kept trace: answering soon after the partner stops strengthens the
          offset's push when that brings replies, and nothing changes when replies come whatever its timing (the yoked
          control). Infants learn from contingent replies (Goldstein & Schwade 2008), and marmoset infants' calling is
          shaped by their parents' replies (Takahashi et al. 2015). Nobody labels anything: the reply is a voice its own
          ear hears after its own turn. Mine: the 0.2 s, 0.3 s, 2 s and 3 s from the sources above, the rate (40) and
          the usual r's pace (0.05)."""
        on = heard > 0.1
        k_o, k_e = float(np.exp(-DT / 0.3)), float(np.exp(-DT / 2.0))
        vd["O"], vd["E"] = vd.get("O", 0.0) * k_o, vd.get("E", 0.0) * k_e
        # (2026-12-01 14:00) how often a voice begins anyway: the share of moments with a voice's onset in the last 3 s,
        # a running mean over a minute. A reply counts only by how much more often it comes after its own turn than at
        # any time: contingency against the base rate (Watson's contingency detection in infants; Gergely & Watson
        # 1999). Without it a talkative partner rewarded early turns whatever the brain did (the yoked control grew W
        # as fast as the contingent one: LIVE.md 13:59).
        if on and vd.get("voiced", 0.0) + DT >= 0.2 > vd.get("voiced", 0.0):
            vd["last_onset"] = self.t
        # (14:32) the window is the contingent reply's, 1.5 s after the turn ends (caregivers answer infants within about
        # 1 s: Hilbrink et al. 2015; Goldstein & Schwade 2008 had mothers answer at once), and the base rate is taken
        # over the same window: with 3 s, a talkative partner's own rhythm put a voice after early turns whatever the
        # brain did (the yoked control grew W more than the contingent one: LIVE.md 14:32)
        win = vd.get("win", 1.5)
        recent = 1.0 if self.t - vd.get("last_onset", -1e9) <= win else 0.0
        vd["p_on"] = vd.get("p_on", 0.5) + (DT / 60.0) * (recent - vd.get("p_on", 0.5))
        # (2026-12-01 15:35; DIALOGUE_PLAN.md mechanism 1, minimal) which stop is the end of the partner's turn: at each
        # offset, what the ear has been hearing (the sound units' trace) predicts whether the voice comes back within
        # 0.5 s (a pause inside the turn) or not (its end), by a delta rule on that outcome (an error-driven synapse, as
        # the cerebellum's; turn ends are predicted from prosody and words in people: de Ruiter et al. 2006, Bögels &
        # Torreira 2015; the voice-activity projection models learn the same from the audio alone: Ekstedt & Skantze
        # 2022). The offset's push on the drive is weighed by how much the stop is expected to be an end (1 - p). Off
        # unless the drive has a "P" (the predictor's weights). Without it the learned turn jumped into the caregiver's
        # pauses (0.59 of its turns begun while she spoke: LIVE.md 15:03).
        pred = "P" in vd
        if pred and vd.get("pending_off") is not None:
            t_off, c_off, p_off = vd["pending_off"]
            back = on and vd.get("voiced", 0.0) + DT >= 0.05
            if back or self.t - t_off > 0.5:
                y = 1.0 if back else 0.0
                vd["P"] += vd.get("eta_p", 0.5) * (y - p_off) * c_off
                vd["Pb"] = vd.get("Pb", 0.0) + vd.get("eta_p", 0.5) * 0.1 * (y - p_off)
                vd["pending_off"] = None
                events.append(("stop_was", "pause" if back else "end"))
        if on:
            vd["voiced"] = vd.get("voiced", 0.0) + DT
        else:
            if vd.get("voiced", 0.0) >= 0.2 and not calling:  # a voice of 0.2 s or more has just ended
                vd["O"], vd["E"] = 1.0, 1.0
                if pred:
                    kt = self.kind_trace
                    if len(vd["P"]) != len(kt):
                        vd["P"] = np.concatenate([vd["P"], np.zeros(len(kt) - len(vd["P"]), np.float32)]) if len(kt) > len(vd["P"]) else vd["P"][: len(kt)]
                    c = kt / (float(np.linalg.norm(kt)) + 1e-8)
                    p = float(1 / (1 + np.exp(-(float(vd["P"] @ c) + vd.get("Pb", 0.0)))))
                    vd["pending_off"], vd["O"] = (self.t, c.astype(np.float32), p), 1.0 - p
                events.append(("offset", 0))
            vd["voiced"] = 0.0
        vd["D"] += DT * vd["W"] * vd["O"]
        if vd.get("turn_end") is not None and self.t > vd["turn_end"]:
            if on and vd.get("voiced", 0.0) >= 0.2 and self.t - vd["voiced"] >= vd["turn_end"]:  # a voice begun after its turn
                r = 1.0
            elif self.t > vd["turn_end"] + vd.get("win", 1.5):
                r = 0.0
            else:
                return
            if vd.get("rule") == "cov":
                # (2026-12-01 17:25) the covariance rule: W moves by how the reply goes with the trace kept at its turn,
                # both against their own running means: (r - mean r) (trace - mean trace). It is the contingency itself
                # (zero when replies do not depend on its timing, the yoked control, with no base rate to measure), and it
                # stops by itself: once its answers come soon after every stop and are answered, neither varies and W
                # stays. Reward-modulated covariance rules give the matching law of operant behaviour, which settles
                # instead of growing (Loewenstein & Seung 2006; the covariance rule: Sejnowski 1977). Without it W grew
                # through the hour and the gap went below an adult's, to 0.1 s (LIVE.md 15:03, 16:08).
                e = vd.get("elig", 0.0)
                vd["W"] = max(0.0, vd["W"] + vd.get("eta", 40.0) * (r - vd.get("rbar", 0.5)) * (e - vd.get("ebar", e)))
                vd["ebar"] = vd.get("ebar", e) + 0.05 * (e - vd.get("ebar", e))
            else:
                rbar = vd.get("p_on", 0.5) if vd.get("base", True) else vd.get("rbar", 0.5)
                vd["W"] = max(0.0, vd["W"] + vd.get("eta", 40.0) * (r - rbar) * vd.get("elig", 0.0))
            vd["rbar"] = vd.get("rbar", 0.5) + 0.05 * (r - vd.get("rbar", 0.5))
            vd["turn_end"] = None
            events.append(("reply", r))

    def _hold_forms(self):
        """(2026-11-30 05:31; off unless `form_mind` is a dict) Words are recognised as they are heard, not from the
        whole of what was heard: each 100 ms with a sound live in the short trace, the word forms compete for what sounds
        now (and what the eye holds), and the one that stands out wins the moment and is held in mind by how far it
        stood out, fading as `mind_trace` does (8 s). Spoken words are recognised incrementally, the candidates competing
        as the sound comes in (Marslen-Wilson's cohort, 1987; McClelland and Elman's TRACE, 1986; the eyes follow it
        within 200-400 ms of a word's start, Allopenna, Magnuson and Tanenhaus 1998), and what was recognised is what
        short-term memory holds. At the turn the word held most is typed (`_begin_typing`); with none held, as before.
        Mine: the 100 ms (about a syllable's quarter), and a moment counts only when the winner stands out at all."""
        fm = self.form_mind
        k = float(np.exp(-10 * DT / getattr(self, "mind_tau", 8.0)))
        for f in list(fm):
            fm[f] *= k
            if fm[f] < 1e-3:
                del fm[f]
        # (2026-11-30 06:20) `recog_tau` (None: the 1 s trace that ties sound to sight): the window a moment's competition
        # reads. In running speech 1 s spans about three words; auditory cortex integrates over 50-400 ms, longer away
        # from the primary field (Norman-Haignere et al. 2022), a syllable's 150-300 ms in Poeppel's account (2003).
        nt = getattr(self, "now_trace", None) if getattr(self, "recog_tau", None) else None
        q = np.where((self.kind_trace if nt is None else nt) > 0.02, self.kind_trace if nt is None else nt, 0).astype(np.float32)
        if not np.any(q):
            return
        # (2026-11-30 06:20) `form_adapt` (None: off): a form that has just won is less excitable for a while (adaptation,
        # its time `form_adapt` s), so that one broad form cannot hold every moment of a sentence (VISION.md 05:43)
        ad = getattr(self, "form_adapt", None)
        damp = None
        if ad:
            fa = self.__dict__.setdefault("form_fatigue", {})
            ka = float(np.exp(-10 * DT / ad))
            for f in list(fa):
                fa[f] *= ka
                if fa[f] < 1e-3:
                    del fa[f]
            damp = fa
        form, stand = self.word_forms.choose(sound_trace=q, sight=self.sight.x if self.frame is not None else None, damp=damp)
        if form is not None and stand > 0:
            fm[form] = fm.get(form, 0.0) + stand * 10 * DT
            if ad:
                damp[form] = damp.get(form, 0.0) + 1.0

    def _type_keys(self, events):
        """One key every `key_every` seconds while a word is being typed: learned, if `learned_pace` (2026-12-01 19:03, the
        pace it met keys at: `type` and `_begin_typing`); else `key_s` (0.15 s, about as fast as a person types; mine)."""
        keys = getattr(self, "typing", None)
        while keys and self.t >= self.key_due:
            key = keys.pop(0)
            events.append(("key", key))
            if isinstance(keys, _HandKeys):
                if key == " ":
                    events.append(("word", self.hand_word, getattr(self, "hand_stand", 0.0)))
                else:
                    self.hand_word += key
            self.key_due += getattr(self, "key_every", None) or getattr(self, "key_s", 0.15)
            vd = getattr(self, "voice_drive", None)
            if not keys and vd is not None and "W" in vd and vd.get("turn_end") is not None:
                vd["turn_end"] = self.t  # (14:32) the turn ends with its last key, not with the call's 1.5 s

    def type(self, byte, events=None):
        """A letter typed now. A pause of two seconds, or a new line, begins a new run (as a space does)."""
        import zlib
        # (2026-12-01 19:03; Kris: "lo de escribir una tecla cada 0.15 s me parece muy fixed, que escriba a la velocidad
        # que los subtítulos hablan las personas... emergente y orgánico") the pace of the keys it meets, a running mean
        # of the log interval between keys inside a run (over about 2,000 keys): in childhood its keys came as the
        # caption was spoken, so this is the pace of speech; on the page, of whoever types to it
        paused = self.t - self.typed_at > 2.0
        hand = getattr(self, "byte_hand", None)
        if hand is not None:
            # (2026-12-02 00:33; organic/hand.py) every key read teaches the hand's chain; a run read is kept a while as
            # what was just typed to it (the mirror's plan at its turn, `_begin_typing`)
            if paused:
                hand.read(SPACE_BYTE)
            hand.read(byte)
            if byte in (10, 13, 32) or paused:
                if self.run:
                    self.read_last, self.read_last_t = self.run, self.t
        if self.run and not paused and self.t > self.typed_at:
            li = float(np.log(self.t - self.typed_at))
            self.key_pace = li if getattr(self, "key_pace", None) is None else self.key_pace + 0.0005 * (li - self.key_pace)
        if getattr(self, "word_forms", None) is not None:
            # (2026-11-30 00:41) a run of keys between spaces (or a new line, or a pause) is met as a word form
            if paused or byte in (10, 13, 32):
                if getattr(self, "channel_gain", False) and self.run and self.run.decode("latin-1") in self.word_forms.index:
                    # (2026-12-02 00:23; Kris: "no pesca lo que escribo en teclado para nada") a word read is recognised
                    # and held in mind as a word heard is (`form_mind`): the visual word form reaches the same lexical
                    # entry and verbal short-term memory (Dehaene & Cohen 2011; Baddeley 2003); it fades over `mind_tau`
                    rm = self.__dict__.setdefault("read_mind", {})
                    w = self.run.decode("latin-1")
                    rm[w] = rm.get(w, 0.0) + 1.0
                t0 = getattr(self, "run_t0", None)
                # how long its keys took: to this key, or, after a pause, to its last key and one interval more
                secs = None if t0 is None or not self.run else ((self.typed_at - t0 + float(np.exp(self.key_pace))) if paused and getattr(self, "key_pace", None) is not None else (None if paused else self.t - t0))
                self.word_forms.met_form(self.run.decode("latin-1"), secs)
                if hand is not None and self.run:
                    k = self.word_forms.index.get(self.run.decode("latin-1"))
                    if k is not None:
                        hand.word_read(k, self.run.decode("latin-1"))
                self.run = b""
            if byte not in (10, 13, 32):
                if not self.run:
                    self.run_t0 = self.t
                self.run += bytes([byte]).lower()
        if self.t - self.typed_at > 2.0 or byte in (10, 13):
            self.typed = b" "
        self.typed_at = self.t
        if byte in (10, 13):
            return
        self.typed = (self.typed + bytes([byte]).lower())[-4:]
        for n in (3, 4):
            if len(self.typed) >= n:
                u = zlib.crc32(self.typed[-n:]) % len(self.letters.trace)
                self.letters.trace[u] += 1.0
                if events is not None:
                    events.append(("letters", u))

    def give_ear(self, ear, kind_tau=1.0):
        n = ear.n_units()
        self.kinds_ear, self.kind_tau, self.kind_learn, self.kind_steps = ear, kind_tau, True, 0
        self.kind_trace, self.kind_time = np.zeros(n, np.float32), np.zeros(n, np.float64)
        self.kind_link, self.sight_sum, self.sight_time = None, None, 0.0

    def _hear_kinds(self, row, is_loud, events):
        """10 ms of the kinds' ear, on the world's sound: what is under the room's level is quiet to it. Every 50 ms, Hebb's
        rule: each sounding kind's synapses grow by its trace times what the eye holds (the sum; `recall` reads it)."""
        ear = self.kinds_ear
        self.kind_trace *= np.float32(np.exp(-DT / self.kind_tau))
        if row is not None:
            quiet = not is_loud
            if getattr(self, "room", None) is not None and self.floor is not None:
                # the room's level against the ear's own smoothed loudness (a row's own level dips between syllables, and
                # the loudest moment is one voice's peak): a sound is what stands clear of the background the ear has
                # adapted to, by `room_clear` (set by hand, provisional: docs/LIVE.md)
                quiet = getattr(self, "room_clear", 1.25) * self.floor
            if getattr(self, "bg_k", None) is not None:
                # (2026-12-01 11:06; LIVE.md, Kris: noise control as the auditory pathway does it) the ear adapts to its
                # background's statistics, not to its quietest moment: the log level's usual value and spread, kept from
                # the moments that belong to the background (within three spreads of it; it sinks at once when the room
                # gets quieter), over `bg_tau` seconds; a sound is what stands `bg_k` spreads above it. Neurons of the
                # auditory midbrain and cortex shift their range to the mean level of the recent sound and their gain to
                # its spread (Dean, Harper & McAlpine 2005; Wen et al. 2009; Rabinowitz et al. 2013): steady noise, however
                # loud, becomes the background, and what departs from it is heard. The units' evidence floor
                # (organic/grown.py `floor_k`) is the same rule one stage up.
                lv = float(np.log(max(float(np.sum(row)), 1e-6)))
                if getattr(self, "bg_m", None) is None:
                    self.bg_m, self.bg_s = lv, 0.1
                a = DT / getattr(self, "bg_tau", 2.0)
                q = getattr(self, "bg_q", None)
                if q is not None:
                    # (2026-12-02 00:20; Kris on the page: "dice banana todo el rato", its state "hearing 1.0" with nobody
                    # speaking) the background's level as a running low quantile of the log level, moved every moment
                    # whatever it is: down by (1 - q) steps when below it, up by q steps when above, so it settles where
                    # a share q of moments are quieter, falls fast when the room gets quieter and rises in about
                    # `bg_rise` seconds a nat when it gets louder. As written before, it moved only on moments within
                    # three spreads of it: once the room got louder than that for good (a microphone's gain, a new
                    # noise, a stretch of digital silence first), it never moved again and every moment was a sound.
                    # Adaptation to the level's statistics follows increases as well as decreases, within a second or
                    # so (Dean, Robinson, Harper & McAlpine 2008; Wen et al. 2009 in the auditory nerve); the low
                    # quantile is how a background is told from speech that comes and goes (the minimum statistics of
                    # noise estimation: Martin 2001).
                    eta = DT / (q * getattr(self, "bg_rise", 3.0))
                    self.bg_m += eta * (q - (1.0 if lv < self.bg_m else 0.0))
                    if lv < self.bg_m + 3 * self.bg_s:
                        self.bg_s += a * (abs(lv - self.bg_m) * 1.2533 - self.bg_s)
                else:
                    if lv < self.bg_m:  # a quieter room is taken at once (as the floor sinks)
                        self.bg_m += 5 * a * (lv - self.bg_m)
                    if lv < self.bg_m + 3 * self.bg_s:
                        self.bg_m += a * (lv - self.bg_m)
                        self.bg_s += a * (abs(lv - self.bg_m) * 1.2533 - self.bg_s)  # mean |dev| times sqrt(pi/2): a spread
                quiet = float(np.exp(self.bg_m + self.bg_k * self.bg_s))
            for what, k, *w in ear.step(row, quiet=quiet):  # (a grown layer's unit comes with how much it answered)
                i = ear.index(what, k)
                self.kind_trace[i] += w[0] if w else 1.0
                events.append(("kind", i))
                if getattr(self, "type_voice", False):
                    # (2026-11-30 03:17) what was heard stays in mind for some seconds (`mind_tau`), longer than the trace
                    # that ties a sound to what the eye holds: verbal short-term memory, unrehearsed, is mostly gone in
                    # 15 to 20 s (Peterson and Peterson 1959; an exponential through their curve: about 8 s). It is what
                    # the word typed when the turn comes is chosen by (`_begin_typing`).
                    mt = getattr(self, "mind_trace", None)
                    if mt is None or len(mt) < len(self.kind_trace):
                        mt = self.mind_trace = np.concatenate([np.zeros(0, np.float32) if mt is None else mt, np.zeros(len(self.kind_trace) - (0 if mt is None else len(mt)), np.float32)])
                    mt[i] += w[0] if w else 1.0
                    if getattr(self, "recog_tau", None):
                        nt = getattr(self, "now_trace", None)
                        if nt is None or len(nt) < len(self.kind_trace):
                            nt = self.now_trace = np.concatenate([np.zeros(0, np.float32) if nt is None else nt, np.zeros(len(self.kind_trace) - (0 if nt is None else len(nt)), np.float32)])
                        nt[i] += w[0] if w else 1.0
        if getattr(self, "mind_trace", None) is not None:
            self.mind_trace *= np.float32(np.exp(-DT / getattr(self, "mind_tau", 8.0)))
        if getattr(self, "recog_tau", None) and getattr(self, "now_trace", None) is not None:
            self.now_trace *= np.float32(np.exp(-DT / self.recog_tau))
        self.kind_steps += 1
        if self.kind_steps % 10 == 0 and getattr(self, "channel_gain", False):
            self._channel_tick()
        if self.kind_steps % 10 == 0 and isinstance(getattr(self, "form_mind", None), dict) and getattr(self, "word_forms", None) is not None:
            self._hold_forms()
        if self.kind_learn and self.kind_steps % 5 == 0 and self.frame is not None:
            idx = np.nonzero(self.kind_trace > 0.02)[0]
            if len(idx):
                v = self.sight.x
                if self.kind_link is None:
                    self.kind_link, self.sight_sum = np.zeros((len(self.kind_trace), len(v)), np.float32), np.zeros(len(v), np.float64)
                w = self.kind_trace[idx] * np.float32(5 * DT / self.kind_tau)
                self.kind_link[idx] += w[:, None] * v[None, :]
                self.kind_time[idx] += w
                self.sight_sum += float(w.sum()) * v
                self.sight_time += float(w.sum())
                if getattr(self, "fast_link", False):
                    # (2026-11-29 07:15) a fast link beside the slow one (the two learning systems: one that takes a
                    # thing in at once and is written over, one that gathers for ever). Each sounding unit's fast
                    # link moves towards what the eye holds now by the same weight the slow link grows by, as a
                    # share: a unit that sounds for its second of trace writes about two thirds of the present
                    # sight over what its fast link held. No rate of its own; what is new overwrites what was.
                    if getattr(self, "kind_fast", None) is None or len(self.kind_fast) != len(self.kind_trace):
                        self.kind_fast, self.fast_held = np.zeros((len(self.kind_trace), len(v)), np.float32), np.zeros(len(self.kind_trace), np.float32)
                    r = np.minimum(w, 1.0)[:, None]
                    if getattr(self, "tag_mode", "all") == "agree":
                        # (2026-11-29 18:04) how far the moment agrees with what the unit's fast link already held (before
                        # this write): a pairing that comes again is a waking reactivation (docs/RESEARCH_REPLAY.md 2:
                        # what is reactivated awake is what sleep replays)
                        m0 = (v - (self.sight_sum / self.sight_time).astype(np.float32))[None, :]
                        f0 = self.kind_fast[idx]
                        agree = np.clip((f0 * m0).sum(1) / (np.linalg.norm(f0, axis=1) * np.linalg.norm(m0) + 1e-8), 0, 1).astype(np.float32)
                    self.kind_fast[idx] += r * ((v - (self.sight_sum / self.sight_time).astype(np.float32))[None, :] - self.kind_fast[idx])
                    self.fast_held[idx] += r[:, 0] * (1 - self.fast_held[idx])
                    if getattr(self, "fast_tag", None) is None or len(self.fast_tag) != len(self.kind_trace):
                        self.fast_tag = np.zeros(len(self.kind_trace), np.float32)
                    mode = getattr(self, "tag_mode", "all")
                    if getattr(self, "fast_used", None) is None or len(self.fast_used) != len(self.kind_trace):
                        self.fast_used = np.zeros(len(self.kind_trace), np.float32)
                    self.fast_used[idx] += r[:, 0]  # how much was lived since the last sleep (sets how long it replays)
                    if mode == "all":
                        self.fast_tag[idx] += r[:, 0]  # how much each unit's fast link was written since the last sleep
                    elif mode == "agree":
                        self.fast_tag[idx] += r[:, 0] * agree
                    else:
                        # (2026-11-29 17:35) `tag_mode` "surprise": a unit is tagged by how far the moment is from what
                        # its slow link expects (one less the cosine of the two, each less the sight's mean); "surprise_freq":
                        # and that over the square root of how long the unit has sounded in its life (docs/RESEARCH_REPLAY.md
                        # 1: replay goes to what is novel and little learned; a familiar experience is hardly replayed)
                        mean = (self.sight_sum / self.sight_time).astype(np.float32)
                        mom = v[None, :] - mean[None, :]
                        tt = np.maximum(self.kind_time[idx], 1e-6).astype(np.float32)
                        slow = self.kind_link[idx] / tt[:, None] - mean[None, :]
                        cos = (slow * mom).sum(1) / (np.linalg.norm(slow, axis=1) * np.linalg.norm(mom) + 1e-8)
                        nov = np.clip(1 - cos, 0, 1).astype(np.float32)
                        if mode == "surprise_freq":
                            nov = nov / np.sqrt(1 + tt)
                        self.fast_tag[idx] += r[:, 0] * nov

    def consolidate(self, replays=10, budget=None):
        """(2026-11-29 16:34) Sleep: what the fast link holds is handed to the slow one (docs/VISION.md 16:34). Each unit
        whose fast link was written since the last sleep (its tag: how much) has the moment its fast link holds replayed
        `replays` times into its slow link, as if lived again with the tag's weight each time; then the tags are
        cleared. In the animal: the hippocampus replays recent experience in sleep and the cortex takes it in slowly
        (Wilson and McNaughton 1994; McClelland, McNaughton and O'Reilly 1995); what is consolidated is what was tagged
        by recent use (synaptic tagging and capture: Frey and Morris 1997). The number of replays is mine."""
        tag = getattr(self, "fast_tag", None)
        if tag is None or self.kind_link is None or getattr(self, "kind_fast", None) is None or not tag.any():
            return 0
        idx = np.nonzero(tag > 0)[0]
        mean = (self.sight_sum / self.sight_time).astype(np.float32)
        used = getattr(self, "fast_used", None)
        mass = float(replays) * float(used.sum() if used is not None and len(used) == len(tag) else tag.sum())
        # what is replayed is shared by the tags; how much, by how much was lived (or by `budget`)
        w = (mass * tag[idx] / float(tag[idx].sum())).astype(np.float32)
        if budget is not None:
            # (2026-11-29 17:35) a sleep of fixed length: the same total replay whatever was tagged, shared by the tags
            # (docs/RESEARCH_REPLAY.md: each trace has a small chance of being replayed in a night)
            w = (float(budget) * tag[idx] / float(tag[idx].sum())).astype(np.float32)
        self.last_sleep = (len(idx), float(tag.sum()), float(w.sum()))
        moment = self.kind_fast[idx] + mean[None, :]
        self.kind_link[idx] += w[:, None] * moment
        self.kind_time[idx] += w
        self.sight_sum += (w[:, None] * moment).sum(0)
        self.sight_time += float(w.sum())
        self.fast_tag[:] = 0
        if used is not None:
            used[:] = 0
        return len(idx)

    def grow_kinds(self):
        """The ear has been given more units (`add_singles`) in a brain that is already living: their traces and their
        links to sight begin empty beside the ones there are."""
        more = self.kinds_ear.n_units() - len(self.kind_trace)
        if more > 0:
            self.kind_trace = np.concatenate([self.kind_trace, np.zeros(more, np.float32)])
            self.kind_time = np.concatenate([self.kind_time, np.zeros(more, np.float64)])
            if self.kind_link is not None:
                self.kind_link = np.concatenate([self.kind_link, np.zeros((more, self.kind_link.shape[1]), np.float32)])
            if getattr(self, "kind_fast", None) is not None:
                self.kind_fast = np.concatenate([self.kind_fast, np.zeros((more, self.kind_fast.shape[1]), np.float32)])
                self.fast_held = np.concatenate([self.fast_held, np.zeros(more, np.float32)])
            if getattr(self, "fast_tag", None) is not None:
                self.fast_tag = np.concatenate([self.fast_tag, np.zeros(more, np.float32)])

    def recall(self, trace=None):
        """What the eye held with the kinds now sounding (or with `trace`), less what it held with kinds on the whole."""
        q = self.kind_trace if trace is None else trace
        if self.kind_link is None or self.sight_time <= 0:
            return None
        slow, fast = None, None
        idx = np.nonzero((q > 0.02) & (self.kind_time > 0))[0]
        if getattr(self, "recall_each", False) and len(idx):
            # (2026-11-29 02:29) each sounding unit says what the eye held with IT (its link over its own time), and
            # they are averaged by how much each sounds. As it was, the links were summed and then divided by the
            # units' summed time, so a unit with hours behind it outweighed one that has met its thing three times.
            each = self.kind_link[idx] / self.kind_time[idx][:, None].astype(np.float32)
            slow = (q[idx] @ each) / float(q[idx].sum()) - (self.sight_sum / self.sight_time).astype(np.float32)
        else:
            t = float(q[idx] @ self.kind_time[idx]) if len(idx) else 0.0
            if t > 0:
                slow = (q[idx] @ self.kind_link[idx]) / t - (self.sight_sum / self.sight_time).astype(np.float32)
        if getattr(self, "fast_link", False) and getattr(self, "kind_fast", None) is not None and len(self.kind_fast) == len(q):
            # (2026-11-29 07:15) and what the eye held the last times these units sounded (the fast link), each unit by
            # how much it sounds and how much it holds; the two readings each at unit length, added
            wf = q * self.fast_held * (q > 0.02)
            if wf.sum() > 0:
                fast = (wf @ self.kind_fast) / float(wf.sum())
        if slow is None or fast is None:
            return slow if fast is None else fast
        return slow / (np.linalg.norm(slow) + 1e-8) + fast / (np.linalg.norm(fast) + 1e-8)

    def _loud(self, row):
        if row is None:
            return False
        level = float(np.sum(row))
        if getattr(self, "room", None) is None:
            return level > 1e-3
        if self.floor is None:
            self.floor = self.top = level
        self.floor = min(level, self.floor + (DT / self.room[0]) * (level - self.floor))
        self.top = max(level, self.top + (DT / self.room[1]) * (self.floor - self.top))
        return level - self.floor > 0.1 * (self.top - self.floor) and self.top - self.floor > 0.1 * self.floor

    @property
    def assoc(self):
        return None if self.link_sum is None else self.link_sum / max(self.n_assoc, 1)

    def _see(self):
        """The code of what the eye is on: the fixated half of the frame, enlarged to fill the view."""
        from PIL import Image
        r, c, _ = self.places[self.where]
        if self.pursuit_tau:  # the eye is where pursuit has carried it, not only on one of the nine places
            r, c = int(round(self.pos[0])), int(round(self.pos[1]))
            self.pos_seen = self.pos.copy()
        side = self.frame.shape[0] // 2
        w = self.frame[r: r + side, c: c + side]
        size = self.frame.shape[:2][::-1] if getattr(self, "view_size", None) is None else (self.view_size, self.view_size)
        if w.shape[:2][::-1] != size:
            w = np.asarray(Image.fromarray((np.clip(w, 0, 1) * 255).astype(np.uint8)).resize(size, Image.BILINEAR), np.float32) / 255
        if getattr(self, "sight_later", None) is not None:
            self.sight_later(w)
            return self.view if getattr(self, "view", None) is not None else self.cortex.whole(w, 4)
        return self.cortex.whole(w, 4)

    def _template_target(self):
        """(2026-11-29 12:54) `template`: a template of what the eye holds, learned while it holds it, and pursuit of
        where it is now (docs/RESEARCH_TRACKING.md 1-2: what every working tracker has and this eye lacked; in the
        animal, a template held in V4/IT and priming of what was just looked at). The frame at a quarter of its size;
        the window the eye is on there; each new frame, the place within six cells of it where the frame is most like
        the template (normalised correlation), and how far that peak stands out from the rest (the peak-to-sidelobe
        ratio, PSR). The template moves towards what is at the peak by an eighth a frame, a slow copy by a hundredth,
        only while the peak stands out; a saccade starts a new template at the new place. Gives (target, confidence)."""
        H = self.frame.shape[0]
        # (2026-11-29 13:03) `template_fovea`: the template is of the middle of the window (half its side, at half the
        # frame's size), what a fovea holds, not of the whole window: a window half the frame wide is mostly background,
        # and its template followed the background off the face (VISION.md 13:03)
        fov = getattr(self, "template_fovea", False)
        f = 2 if fov else 4
        Hs, ws = H // f, (H // 2) // f
        small = self.frame[: Hs * f, : Hs * f].reshape(Hs, f, Hs, f, -1).mean(axis=(1, 3))
        r0, c0 = int(round(float(self.pos[0]) / f)), int(round(float(self.pos[1]) / f))
        r0, c0 = min(max(r0, 0), Hs - ws), min(max(c0, 0), Hs - ws)
        q = ws // 4 if fov else 0  # the fovea's offset inside the window
        fs = ws - 2 * q

        def patch(r, c):
            v = small[r + q: r + q + fs, c + q: c + q + fs].ravel()
            v = v - v.mean()
            return v / (np.linalg.norm(v) + 1e-6)

        if getattr(self, "tmpl", None) is None or getattr(self, "tmpl_where", None) != self.where:
            self.tmpl, self.tmpl_slow, self.tmpl_where = patch(r0, c0), patch(r0, c0), self.where
            return None, 0.0
        R = 8 if fov else 6
        spots = [(r, c) for r in range(max(0, r0 - R), min(Hs - ws, r0 + R) + 1) for c in range(max(0, c0 - R), min(Hs - ws, c0 + R) + 1)]
        P = np.stack([patch(r, c) for r, c in spots])
        score = P @ self.tmpl
        k = int(np.argmax(score))
        pr, pc = spots[k]
        far = np.array([abs(r - pr) > 1 or abs(c - pc) > 1 for r, c in spots])
        side = score[far] if far.any() else score
        psr = float((score[k] - side.mean()) / (side.std() + 1e-6))
        conf = float(np.clip((psr - 3.0) / 5.0, 0.0, 1.0))
        if conf > 0:
            self.tmpl = self.tmpl + 0.125 * (P[k] - self.tmpl)
            self.tmpl = self.tmpl / (np.linalg.norm(self.tmpl) + 1e-6)
            self.tmpl_slow = self.tmpl_slow + 0.01 * (P[k] - self.tmpl_slow)
        return np.array([pr * f, pc * f], np.float32), conf

    def _sync_update(self):
        """(2026-11-29 14:19) `sync_drive`: what changes in step with the sound draws the eye (docs/VISION.md 14:19;
        two_faces_lab.py: of two faces, the one whose change goes with the voice is the speaker's 0.61 of the time over a
        second, where motion cannot tell, 0.49). In the animal, the superior colliculus's multisensory cells answer most
        to sight and sound that come together in time (Stein and Meredith 1993), and infants look to the face that moves
        with a voice. Each new frame, each of the nine places' change since the frame before and the sound's loudness
        since then; for each place a running correlation of the two over `sync_tau` seconds (exponentially weighted
        means, variances and covariance; what a Hebbian link between "this place changed" and "the sound rose" holds,
        less what each does alone). Its positive part, 0 to 1, is the place's draw from synchrony."""
        H = self.frame.shape[0]
        side = H // 2
        prev, self.sync_prev = getattr(self, "sync_prev", None), self.frame
        loud, self.sync_acc = float(getattr(self, "sync_acc", 0.0)), 0.0
        if prev is None or prev.shape != self.frame.shape:
            return
        d = np.abs(self.frame - prev).mean(axis=2)
        x = np.array([d[int(r): int(r) + side, int(c): int(c) + side].mean() for r, c, _ in self.places] + [loud], np.float64)
        dt, self.sync_t = self.t - getattr(self, "sync_t", self.t), self.t
        a = min(1.0, max(dt, 0.01) / getattr(self, "sync_tau", 1.0))
        if getattr(self, "sync_m", None) is None or len(self.sync_m) != len(x):
            self.sync_m, self.sync_v, self.sync_cov = x.copy(), np.zeros_like(x), np.zeros(len(x) - 1)
            return
        dx = x - self.sync_m
        self.sync_m += a * dx
        self.sync_v = (1 - a) * (self.sync_v + a * dx * dx)
        self.sync_cov = (1 - a) * (self.sync_cov + a * dx[:-1] * dx[-1])
        self.sync_places = np.clip(self.sync_cov / np.sqrt(self.sync_v[:-1] * self.sync_v[-1] + 1e-12), 0.0, 1.0).astype(np.float32)

    def _pursuit_target(self):
        """Where pursuit carries the eye: the fixated half centred on the centre of the motion within the eye's own
        field (the half it is on and a quarter of it around), or None when nothing there moves."""
        if self.moving is None:
            return None
        H, W = self.frame.shape[:2]
        side = H // 2
        margin = side // 4
        r0, c0 = int(max(self.pos[0] - margin, 0)), int(max(self.pos[1] - margin, 0))
        r1, c1 = int(min(self.pos[0] + side + margin, H)), int(min(self.pos[1] + side + margin, W))
        field = self.moving[r0:r1, c0:c1]
        if field.sum() <= 1e-6:
            return None
        rr, cc = np.mgrid[r0:r1, c0:c1]
        if getattr(self, "pursuit_fovea", False):
            # (2026-11-29 14:54) `pursuit_fovea`: pursuit is driven by the motion near the middle of the gaze, weighed
            # by a Gaussian about the window's middle (sigma a quarter of its side), not by all motion in the window and
            # a margin (docs/VISION.md 14:54: on two faces the margin's motion of the other face dragged the eye into
            # the middle, straddling both). In the animal pursuit follows the target's slip on and near the fovea and
            # the selected one of two moving things, little the periphery's (Lisberger and Westbrook 1985; Recanzone
            # and Wurtz 1999).
            mr, mc = float(self.pos[0]) + side / 2, float(self.pos[1]) + side / 2
            field = field * np.exp(-((rr - mr) ** 2 + (cc - mc) ** 2) / (2 * (side / 4) ** 2))
            if field.sum() <= 1e-6:
                return None
        centre = np.array([(rr * field).sum(), (cc * field).sum()], np.float32) / field.sum()
        return np.clip(centre - side / 2, 0, H - side).astype(np.float32)

    def _hear(self, row):
        self.sound_rows.append(np.asarray(row, np.float32))
        if len(self.sound_rows) > 8:
            self.sound_rows.pop(0)
        if len(self.sound_rows) < 8:
            return None
        r = self.hearing.respond(np.stack(self.sound_rows)[..., None], pooled=False)  # (1, bands, kinds)
        n = self.bands
        b = r.shape[1] // n
        v = r[0, : n * b].reshape(n, b, -1).mean(axis=1).ravel()
        return v / (np.linalg.norm(v) + 1e-8)

    def step(self, frame=None, sound_row=None):
        """10 ms of life. Returns the events of this step: ('saccade', place), ('sound', unit)."""
        self.t += DT
        events = []
        if sound_row is not None and getattr(self, "sync_drive", 0):
            self.sync_acc = getattr(self, "sync_acc", 0.0) + float(np.sum(sound_row))
        if frame is not None:  # a new picture: the places that stand out are measured again
            self.frame = np.asarray(frame, np.float32)
            self.places = places(self.frame)
            if getattr(self, "sync_drive", 0):
                self._sync_update()
            if self.motion_drive or self.pursuit_tau:  # what moved since the frame before, against the view's own flow
                f = self.frame.shape[0] // self.view_size if getattr(self, "view_size", None) else 1
                if f > 1:  # a frame larger than the eye's view: what moves is found at the view's scale, each point f x f pixels
                    H = self.frame.shape[0] // f * f
                    small = self.frame[:H, :H].reshape(H // f, f, H // f, f, -1).mean(axis=(1, 3))
                    self.moving = np.kron(motion(small, self.before_small), np.ones((f, f), np.float32)) if self.before is not None else None
                    self.before_small = small
                else:
                    self.moving = motion(self.frame, self.before) if self.before is not None else None
                self.before = self.frame
                if self.moving is not None:
                    self.moving_places = np.array([s for _, _, s in places(np.repeat(self.moving[..., None], 3, axis=2))], np.float32)
                if self.pursuit_tau:
                    if self.pos is None:
                        self.pos = np.array(self.places[self.where][:2], np.float32)
                    self.target = self._pursuit_target()
                    if getattr(self, "template", False):
                        t_, self.tmpl_conf = self._template_target()
                        if t_ is not None and self.tmpl_conf > 0 and not getattr(self, "template_draw_only", False):
                            self.target = t_  # (`template_draw_only`: pursuit stays with motion; the template only holds)
            self.view = self._see()
        if self.frame is not None:
            self.ior *= np.exp(-DT / 1.0)
            sal = np.array([s for _, _, s in self.places], np.float32)
            if self.motion_drive and self.moving is not None:  # each source relative to its own strongest, then added
                mot = self.moving_places
                # (`still_draw`, for a diagnosis only: how much what merely stands out, unmoving, draws the eye; 1 as always)
                still = getattr(self, "still_draw", 1.0)
                tau = getattr(self, "habituate", 0)
                if tau:
                    # (2026-11-29 08:03) `habituate`: what stands out and does not change stops drawing the eye. Each
                    # place has a measure of how used the eye is to it, rising towards 1 over `habituate` seconds
                    # while nothing changes there and cut back at once by change there (by the place's share of the
                    # strongest movement); only what stands out *unmoving* is weighed by it, movement draws as ever.
                    if getattr(self, "used_to", None) is None or len(self.used_to) != len(sal):
                        self.used_to = np.zeros(len(sal), np.float32)
                    self.used_to += (DT / tau) * (1 - self.used_to)
                    if frame is not None:
                        self.used_to *= 1 - mot / (mot.max() + 1e-8)
                    still = still * (1 - self.used_to)
                drive = (still * sal / (sal.max() + 1e-8) + mot / (mot.max() + 1e-8)) * (1 - self.ior)
            else:
                drive = sal / (sal.sum() + 1e-8) * (1 - self.ior)
            if getattr(self, "sync_drive", 0) and getattr(self, "sync_places", None) is not None and len(self.sync_places) == len(drive):
                drive = drive + float(self.sync_drive) * self.sync_places * (1 - self.ior)  # (2026-11-29 14:19) see _sync_update
            if getattr(self, "prio_tau", 0):
                # (2026-11-29 15:25) `prio_tau`: a priority map with memory. Each place's draw is the leaky integral of what
                # drew it over the last `prio_tau` seconds, not the moment's alone, so a talking face keeps its draw
                # through a pause and agreement with the voice adds up over seconds (docs/VISION.md 15:25). In the
                # animal, the colliculus's build-up cells and the priority maps of LIP and FEF hold and accumulate
                # (Munoz and Wurtz 1995; Bisley and Goldberg 2010). The race then runs on the held map.
                if getattr(self, "prio", None) is None or len(self.prio) != len(drive):
                    self.prio = np.asarray(drive, np.float32).copy()
                self.prio += (DT / float(self.prio_tau)) * (drive - self.prio)
                drive = self.prio.copy()
            # (2026-11-29 00:32, 01:23) `hold`: the place the eye is on takes part in the race as what holds it. Until now
            # a saccade left for the strongest *other* place about every 1 / rate seconds whatever the eye was on: the
            # eye was a clock (3.2 jumps a second on a speaker's face: experiments/gaze_exam.py). With `hold` another
            # place gathers towards a saccade only by what it draws *above* the place the eye is on (the fixation cells
            # hold the saccade cells down), so the eye stays while what it is on outdraws the rest; noise still lets it
            # go. Two earlier forms (dividing by the strongest of all; measuring the others outside the window) did
            # little or harm (docs/VISION.md 00:55, 01:23). Off unless asked.
            here = self.where
            if getattr(self, "hold_where_is", False) and self.pursuit_tau and self.pos is not None:
                # (2026-11-29 13:14) the hold is the drive of the place the eye is actually at after pursuit has carried
                # it (the nearest of the nine), not of the grid place it last jumped to (docs/RESEARCH_TRACKING.md 2)
                here = int(np.argmin([(p_[0] - self.pos[0]) ** 2 + (p_[1] - self.pos[1]) ** 2 for p_ in self.places]))
            own = float(drive[here] / max(1 - self.ior[here], 1e-6)) if getattr(self, "hold", False) else 0.0
            if getattr(self, "template", False) and getattr(self, "hold", False):
                # (2026-11-29 12:54) while the held thing is found again with confidence, it keeps a draw of its own (as
                # strong as the strongest place, times the confidence), even when it stands still
                own = max(own, float(getattr(self, "tmpl_conf", 0.0)) * float(drive.max()))
            drive[self.where] = 0.0  # a saccade goes elsewhere
            k = self.eye.step(drive, hold=own) if self.blind <= 0 else None
            if k is not None:
                # (2026-11-29 15:07) `ior_strength`: how fully the place left is shut (1 as always). In free viewing the
                # return to a place just left is not rare but about 2.7 times as frequent as chance (inhibition of return
                # is weak in scenes; "facilitation of return": Smith and Henderson 2009, Wilming et al. 2013)
                self.ior[self.where] = float(getattr(self, "ior_strength", 1.0))
                self.where, self.blind = k, 0.03
                events.append(("saccade", k))
                if self.pursuit_tau:
                    self.pos = np.array(self.places[k][:2], np.float32)
                    self.target = self._pursuit_target()
            self.blind -= DT
            drifted = False
            if self.pursuit_tau and self.target is not None and self.blind <= 0:  # pursuit: the eye drifts after the motion
                self.pos += (DT / self.pursuit_tau) * (self.target - self.pos)
                drifted = np.abs(self.pos - self.pos_seen).max() >= 2 if self.pos_seen is not None else True
            neck = getattr(self, "orient_neck", None)
            if neck is not None and self.pursuit_tau:
                # (2026-12-03 03:01; docs/EXPERIMENT_ORIENTING.md stage 0) the window placed by the learned head
                # (organic/orient.py CameraNeck: a map calibrated by its own movements) over the race and pursuit, which
                # stay as they were but no longer decide where the eye is (between frames too); off unless `orient_neck`
                # is set
                if frame is not None:
                    g = self.frame.mean(axis=2) if self.frame.ndim == 3 else self.frame
                    cx, cy = neck.step(g)
                    # (2026-12-03 14:00, 14:10) a turn begins when the head starts to move after resting: its speed
                    # rises above 10 degrees a second from below 5 (a velocity threshold with hysteresis, as saccades are
                    # told from fixations in eye tracking: Salvucci & Goldberg 2000; 30 degrees a second, the usual one for
                    # eyes, missed the head's smaller turns on a frame 30 degrees across); the page marks these
                    sp = float(np.linalg.norm(neck.head.v))
                    if sp >= 10.0 and getattr(self, "neck_resting", True):
                        events.append(("turn",))
                        self.neck_resting = False
                    elif sp < 5.0:
                        self.neck_resting = True
                    side = self.frame.shape[0] // 2
                    H, W = self.frame.shape[:2]
                    self.neck_pos = np.array([np.clip(cy - side / 2, 0, H - side), np.clip(cx - side / 2, 0, W - side)], np.float32)
                if getattr(self, "neck_pos", None) is not None:
                    self.pos = self.neck_pos.copy()
                    drifted = self.pos_seen is None or bool(np.abs(self.pos - self.pos_seen).max() >= 2)
            later = getattr(self, "sight_later", None)
            if self.blind <= 0 and (k is not None or drifted or (frame is not None and later is None)):
                self.view = self._see()
            if later is not None and later.code is not None:
                self.view = later.code
            moved = self.sight.step(self.view if self.blind <= 0 else 0 * self.view)
        else:
            moved = False
        world_row = sound_row  # what the world sounds like, before the mouth's own sound is added
        if self.own:  # the mouth's own sound reaches the ear with the world's (energies add; the cochlea compresses by 0.3)
            own = self.own.pop(0)
            sound_row = own if sound_row is None else (np.asarray(sound_row, np.float32) ** (1 / 0.3) + own ** (1 / 0.3)) ** 0.3
        if sound_row is not None:
            h = self._hear(sound_row)
            if h is not None:
                if self.sound is None:
                    self.sound = Leaky(len(h), tau=0.05)
                    self.link_sum = np.zeros((len(h), len(self.sight.x)), np.float32)
                heard = self.sound.step(h)
                self.steps_since_link = getattr(self, "steps_since_link", 0) + 1
                # Hebb's rule while both stream (the running mean of their product), at the pace the two populations
                # change (their 50 ms time constant), not every 10 ms
                if (heard or moved) and self.frame is not None and self.steps_since_link >= 5:
                    self.steps_since_link = 0
                    self.n_assoc += 1
                    from scipy.linalg.blas import sger
                    sger(1.0, self.sight.x, self.sound.x, a=self.link_sum.T, overwrite_a=1)  # link_sum += outer(sound, sight), in place
        self.since_said = 0 if (self.saying is not None or self.own) else getattr(self, "since_said", 10 ** 6) + 1
        if self.saying is not None and self.sound is not None:  # while a gesture sounds, what is heard is kept for its map
            self.said_codes.append(self.sound.x.copy())
            # the gesture has ended (on one breath: its time is up, the voice goes on): Hebb's rule, the running mean of
            # what was heard while it sounded
            if (self.t >= getattr(self, "say_end", 0.0)) if getattr(self, "breath_voice", False) else (not self.own):
                u0 = self.saying
                if self.amap is None:
                    self.amap = np.zeros((len(self.habit), len(self.sound.x)), np.float32)
                self.amap_n[u0] += 1
                self.amap[u0] += (np.mean(self.said_codes, 0) - self.amap[u0]) / self.amap_n[u0]
                self.saying, self.said_codes = None, []
        drive = self.habit / self.habit.max()
        strength = 1.0
        # with a room's level kept (`room`), what counts as a sound is the world's; the kinds' ear hears the world's
        # sound without the mouth's own (its own voice is taken out, as speaking-induced suppression does; to verify)
        is_loud = self._loud(sound_row if getattr(self, "room", None) is None else world_row)
        if getattr(self, "kinds_ear", None) is not None:
            self._hear_kinds(world_row, is_loud, events)
        if getattr(self, "letters", None) is not None:
            self.letters.step(self.sight.x if self.frame is not None else None)
        if getattr(self, "word_forms", None) is not None:
            self.word_forms.step(self.sight.x if self.frame is not None else None, getattr(self, "kind_trace", None))
        if self.echo_tau and self.sound is not None:
            self.echo_strength *= np.exp(-DT / self.echo_tau)
            loud = is_loud
            if loud and self.saying is None:  # a stretch of sound goes on (not one's own: suppressed while saying)
                self.stretch = self.sound.x.copy() if self.stretch is None else self.stretch + self.sound.x
                self.stretch_n += 1
            elif self.stretch is not None and not loud:  # it ended: it becomes the echo, whole
                self.echo, self.echo_strength, self.stretch, self.stretch_n = self.stretch / self.stretch_n, 1.0, None, 0
        if self.imitate and self.amap is not None and self.sound is not None and self.saying is None:
            if self.echo_tau:
                src = self.stretch / self.stretch_n if self.stretch is not None else self.echo
                strength = 1.0 if self.stretch is not None else self.echo_strength
            else:
                src = self.sound.x
            src = src if src is not None else 0 * self.sound.x
            heard_now = src / (np.linalg.norm(src) + 1e-8)
            c = self.amap @ heard_now / (np.linalg.norm(self.amap, axis=1) + 1e-8)
            known = self.amap_n > 0
            m = np.maximum(c - c[known].mean(), 0) * known  # above the average gesture, as the filters answer above the average kind
            if m.max() > 0:
                drive = drive + strength * m / m.max()  # each source taken relative to its own strongest, then together
                world_loud = is_loud
                if self.heard_habit and world_loud and self.since_said >= 10:
                    # covert imitation leaves habits, while sound comes in and not from one's own voice: the suppression
                    # lasts while the hearing population still holds it (100 ms, twice its time constant). Tried without
                    # both (2026-11-26): the habits fed on the mouth's own echo, even its faint tail.
                    self.habit += self.heard_habit * m / m.max()
        gate = True
        vd = getattr(self, "voice_drive", None)
        typing_voice = getattr(self, "type_voice", False) and getattr(self, "word_forms", None) is not None
        if vd is not None:
            # (2026-11-28 12:38) In place of a mouth that is always open: a drive to vocalise that builds up, opens the
            # mouth for one call when it reaches a threshold, is spent by the call, and is held down by a heard voice.
            # The model is Choi, Takahashi & Ghazanfar 2015 (J Neurophysiol 114:274; marmosets), its equations and
            # constants unchanged:  D' = a|D| - A + noise,  A' = -b A + I while a voice is heard,  a call of 1.5 s when
            # D reaches T, then D = 0;  a = 0.0003, b = 0.001, T = 1000, noise's spread 0.5, I = 0.0002 for a loud
            # call and 0.0001 for a soft one. Read as: the constants are per millisecond (per second the model never
            # calls in an hour, and the inhibition is 300 times too weak; the paper gives its step as 0.01 and its
            # figure's time in seconds), the noise scaled by the root of the step, A fading by its own equation when
            # the voice ends (the paper does not say), and I rising with how far the sound stands between the room's
            # level and the loudest lately, up to the paper's loud call (the paper has two levels). Which gesture is
            # made while the mouth is open is the race's, as before. Off unless `voice_drive` is given
            # (docs/VISION.md 2026-11-28 12:38; docs/RESEARCH_TURNS.md).
            calling = self.t < vd["until"]
            if vd["until"] > 0 and not calling:  # the call has ended: the drive is spent
                vd["D"], vd["until"] = 0.0, -1.0
            heard = 0.0
            if is_loud and world_row is not None:
                if getattr(self, "room", None) is not None and self.floor is not None:
                    heard = float(np.clip((float(np.sum(world_row)) - self.floor) / (self.top - self.floor + 1e-8), 0, 1))
                else:
                    heard = 1.0
            if calling:
                vd["A"] = 0.0
            else:
                vd["A"] += 10 * (-0.001 * vd["A"] + 0.0002 * heard)
            vd["D"] += 10 * (0.0003 * abs(vd["D"]) - vd["A"]) + 0.5 * np.sqrt(10.0) * float(self.rng.standard_normal())
            if "R" in vd:
                # (2026-11-30 03:22) A heard voice also raises arousal, on a slower timescale, and arousal feeds the
                # drive: so a voice holds the call down while it lasts and brings it on for the seconds after. Without
                # it the drive answers only by its own clock: a parent talking twelve times a minute holds it silent for
                # good, and after one word it calls some 25 s later (out/tmp drive simulations, docs/VISION.md 03:22).
                # In infants of 3 to 5 months a voice brings vocalising on (a third of their sounds overlap the
                # mother's) and they answer within about a second of her stopping (medians 0.3 to 0.9 s at 3 months,
                # Hilbrink, Gattis and Levinson 2015; about 1 s across 26 studies, Nguyen et al. 2022); in marmosets the
                # chance of a call stays raised until about 4.6 s after the partner's call (Grijseels et al. 2024);
                # docs/RESEARCH_TURNS.md, candidate 2 ("a voice both holds the drive down now and raises it for the
                # seconds after"). R' = -R / tauR + heard; D' += c R. tauR = 2 s (the marmosets' window, about two
                # time constants); c = 500 is the one value fitted: of those tried (25 to 4,000, with tauR 1, 2, 4, 8 s),
                # the one that answers a talking parent within a second with overlap near the infants' third (0.84 s;
                # 0.44 of its calls begun while the parent speaks; alone it calls 3 times a minute, infants about 4).
                vd["R"] += DT * (-vd["R"] / vd.get("tauR", 2.0) + heard)
                vd["D"] += DT * vd.get("c", 500.0) * vd["R"]
            if "W" in vd:
                self._turn_learning(vd, heard, calling, events)
            if not calling and vd["D"] >= 1000.0:
                vd["until"], calling = self.t + 1.5, True
                events.append(("call", 0))
                if "W" in vd:  # the offset's trace when the turn is taken: what a reply after it will credit
                    vd["elig"], vd["turn_end"], vd["replied"] = vd.get("E", 0.0), vd["until"], None
                if typing_voice:
                    self._begin_typing(events)
            # (2026-11-30 03:17) with `type_voice` the voice is the keys (LIVE.md decision 35: "su voz es typear texto en
            # la pantalla por ahora"): the call is the turn, the mouth stays shut, and a word is typed in it
            gate = calling and not typing_voice
        if typing_voice:
            self._type_keys(events)
        u = self.mouth.step(drive) if self.saying is None and gate else None
        breath = getattr(self, "breath_voice", False) and getattr(self.tract, "kind", "") == "tube"
        if breath:
            # (2026-11-28 16:32) One breath a call (organic/vocal_tube.py `voice`): while the mouth is open the voice goes
            # on, made 50 ms at a time as the clock runs, and a gesture only says where the muscles are to go; the
            # lungs run down along the call (by three tenths over its 1.5 s: mine), and when the call ends the voice
            # dies away by itself. With no drive to open and shut the mouth, the voice lasts while a gesture does.
            if u is not None:
                self.habit[u] += self.habit_step
                events.append(("sound", u))
                self.tract.shape = tuple(float(v) for v in self.gestures[u])
                self.saying, self.said_codes, self.say_end = u, [], self.t + 0.2
            on = (gate and vd is not None) or (vd is None and self.saying is not None)
            self.voice_steps = getattr(self, "voice_steps", 0) + 1
            if self.voice_steps % 5 == 0 and (on or self.tract.lungs > 0.02):
                spent = float(np.clip((self.t - (vd["until"] - 1.5)) / 1.5, 0, 1)) if (vd is not None and on) else 0.0
                self.said_pcm = self.tract.voice(50, breath=(1.0 - 0.3 * spent) if on else 0.0)
                from .cochlea import Cochlea, HOP
                self._ear = getattr(self, "_ear", None) or Cochlea()
                x = np.concatenate([getattr(self, "_own_tail", np.zeros(0, np.float32)), self.said_pcm])
                rows = list(self._ear.hear(x))
                self._own_tail = x[len(rows) * HOP:]
                self.own += rows
                events.append(("voice", -1))
        elif u is not None:
            self.habit[u] += self.habit_step  # a gesture made becomes a little more likely (habit)
            events.append(("sound", u))
            if self.tract is not None:
                from .cochlea import Cochlea
                self._ear = getattr(self, "_ear", None) or Cochlea()
                # kept for whoever plays it aloud (the live page); a mouth that can close moves to the gesture's shape
                self.said_pcm = self.tract.say(self.gestures[u], ms=200) if getattr(self.tract, "kind", "") == "tube" else self.tract.say(*self.gestures[u], ms=200)
                self.own = list(self._ear.hear(self.said_pcm))
                self.saying, self.said_codes = u, []
        for e in events:
            self.log.append((round(self.t, 3),) + e)
        return events
