"""Word forms: what the brain types (2026-11-30 00:41; LIVE.md decision 35: "su voz es typear texto en la pantalla por
ahora").

A word as one unit chosen whole, then played out key by key (docs/RESEARCH_SEQUENCES.md: chunks and competitive
queuing; experiments/chunk_lab.py was the bench). The typed stream the brain is given has runs of keys between spaces;
a run becomes a unit the second time it is met (formed by use; met once it is nothing yet), and its keys, in order, are
what it plays out. Each form unit keeps a trace that fades over `tau` seconds once the form has been typed to it, and,
by Hebb's rule every 50 ms while the trace lasts, a link to what the eye holds and a link to which sound units are
sounding (each less its running mean, read over the form's own use). So a form comes to stand for the things seen and
the sounds heard when it is met; nothing is told to it about words, sounds or things.

To type: what is in mind (the sound units' trace, what the eye holds) excites each form by how well its own links
match; `choose` gives the most excited form and how far it stands out from the rest. The forms grow by use and, over
`cap`, the least used is given up (growth and pruning in every organ; Kris, 2026-11-28).
This is not a transcription of sound into text: no recogniser, no text given for the sound; the link from sounds to a
form is learned as any other association is, from a person typing while speaking (subtitles) or while showing a thing.
"""
import numpy as np

DT = 0.01


class WordForms:
    def __init__(self, n_sound, dim_sight, cap=4096, tau=2.0):
        self.cap, self.tau = cap, tau
        self.forms, self.index, self.met = [], {}, {}
        self.trace = np.zeros(0, np.float32)
        self.time = np.zeros(0, np.float64)
        self.sight = np.zeros((0, dim_sight), np.float32)
        self.sound = np.zeros((0, n_sound), np.float32)
        self.sight_sum, self.sound_sum, self.total = np.zeros(dim_sight, np.float64), np.zeros(n_sound, np.float64), 0.0
        self.steps = 0

    def _grow_sound(self, n):
        if n > self.sound.shape[1]:
            more = n - self.sound.shape[1]
            self.sound = np.concatenate([self.sound, np.zeros((len(self.sound), more), np.float32)], axis=1)
            self.sound_sum = np.concatenate([self.sound_sum, np.zeros(more)])

    def _ensure_dur(self):
        if getattr(self, "dur", None) is None or len(self.dur) != len(self.forms):
            old = getattr(self, "dur", None)
            d, n = np.zeros(len(self.forms), np.float32), np.zeros(len(self.forms), np.float32)
            if old is not None:
                m = min(len(old), len(d))
                d[:m], n[:m] = old[:m], self.dur_n[:m]
            self.dur, self.dur_n = d, n

    def keep_time(self, k, secs):
        """(2026-12-01 19:03; Kris: "que escriba a la velocidad que los subtítulos hablan las personas... emergente y
        orgánico el tiempo de escritura") How long the form's keys took when it was met, kept with the form: the mean of
        its first 50 meetings, then a running mean over about 50. A word is produced with the duration it is heard with
        (word-specific durations in speech: Gahl 2008; infants' babbling takes the timing of the language around them:
        Levitt & Wang 1991), so the brain types a word at the pace its keys came while the word was said."""
        self._ensure_dur()
        if secs is None or not (0.02 < secs < 6.0):
            return
        self.dur_n[k] += 1
        self.dur[k] += (secs - self.dur[k]) / min(self.dur_n[k], 50.0)

    def seconds(self, form):
        """The learned duration of a form's keys, or None while it has none."""
        k = self.index.get(form)
        if k is None or getattr(self, "dur", None) is None or k >= len(self.dur) or self.dur_n[k] == 0:
            return None
        return float(self.dur[k])

    def met_form(self, form, secs=None):
        """A run of keys has ended (a space, a new line or a pause): the second meeting makes it a unit. `secs`: how long
        its keys took (2026-12-01 19:03)."""
        if not form or len(form) < 2 or len(form) > 24:
            return
        k = self.index.get(form)
        if k is None:
            self.met[form] = self.met.get(form, 0) + 1
            if self.met[form] < 2:
                return
            if len(self.forms) >= self.cap:  # over the cap: the least used form is given up for the new one
                k = int(np.argmin(self.time))
                del self.index[self.forms[k]]
                self.forms[k] = form
                self.time[k], self.trace[k] = 0.0, 0.0
                self.sight[k], self.sound[k] = 0.0, 0.0
            else:
                k = len(self.forms)
                self.forms.append(form)
                self.trace = np.append(self.trace, np.float32(0))
                self.time = np.append(self.time, 0.0)
                self.sight = np.concatenate([self.sight, np.zeros((1, self.sight.shape[1]), np.float32)])
                self.sound = np.concatenate([self.sound, np.zeros((1, self.sound.shape[1]), np.float32)])
            self.index[form] = k
            self._ensure_dur()
            self.dur[k], self.dur_n[k] = 0.0, 0.0
        self.trace[k] += 1.0
        self.keep_time(k, secs)

    def step(self, sight, sound_trace):
        """10 ms: the traces fade; every 50 ms Hebb's rule with what the eye holds and what sounds."""
        if not len(self.trace):
            return
        self.trace *= np.float32(np.exp(-DT / self.tau))
        self.steps += 1
        if self.steps % 5:
            return
        idx = np.nonzero(self.trace > 0.02)[0]
        if not len(idx):
            return
        w = self.trace[idx] * np.float32(5 * DT / self.tau)
        if sound_trace is not None:
            self._grow_sound(len(sound_trace))
            s = np.zeros(self.sound.shape[1], np.float32)
            s[: len(sound_trace)] = sound_trace
            self.sound[idx] += w[:, None] * s[None, :]
            self.sound_sum += float(w.sum()) * s
        if sight is not None:
            self.sight[idx] += w[:, None] * np.asarray(sight, np.float32)[None, :]
            self.sight_sum += float(w.sum()) * np.asarray(sight, np.float64)
        self.time[idx] += w
        self.total += float(w.sum())

    def sight_scores(self, sight):
        """(2026-12-02 00:23) Each form's match to what the eye holds (its sight link read over its use, less the running
        mean, cosine), times its ripeness, as `choose` reads it; 0 for forms not yet used."""
        out = np.zeros(len(self.forms), np.float32)
        ok = np.nonzero(self.time > 0)[0]
        if not len(ok) or self.total <= 0 or sight is None:
            return out
        t = self.time[ok].astype(np.float32)[:, None]
        v = np.asarray(sight, np.float32) - (self.sight_sum / self.total).astype(np.float32)
        L = self.sight[ok] / t - (self.sight_sum / self.total).astype(np.float32)[None, :]
        sc = (L @ v) / (np.linalg.norm(L, axis=1) * np.linalg.norm(v) + 1e-8)
        ripe = 1 - np.exp(-self.time[ok] / (4 * max(float(np.median(self.time[ok])), 1e-6)))
        out[ok] = sc * ripe
        return out

    def sound_scores(self, sound_trace):
        """(2026-12-02 20:56) Each form's match to the sounds in mind (its sound link read over its use, less the running
        mean, cosine), times its ripeness, as `choose` reads it; 0 for forms not yet used."""
        out = np.zeros(len(self.forms), np.float32)
        ok = np.nonzero(self.time > 0)[0]
        if not len(ok) or self.total <= 0 or sound_trace is None or not np.any(sound_trace):
            return out
        self._grow_sound(len(sound_trace))
        q = np.zeros(self.sound.shape[1], np.float32)
        q[: len(sound_trace)] = sound_trace
        t = self.time[ok].astype(np.float32)[:, None]
        L = self.sound[ok] / t - (self.sound_sum / self.total).astype(np.float32)[None, :]
        sc = (L @ q) / (np.linalg.norm(L, axis=1) * np.linalg.norm(q) + 1e-8)
        ripe = 1 - np.exp(-self.time[ok] / (4 * max(float(np.median(self.time[ok])), 1e-6)))
        out[ok] = sc * ripe
        return out

    def choose(self, sound_trace=None, sight=None, min_use=0.0, damp=None):
        """The form most excited by what is in mind, and how far it stands out (its excitement less the others' mean,
        over their spread); None when no form is formed yet. Each link is read over the form's own use, less the
        running mean; the sound and the sight each count by their own match (cosine), added."""
        ok = np.nonzero(self.time > min_use)[0]
        if not len(ok) or self.total <= 0:
            return None, 0.0
        score = np.zeros(len(ok), np.float32)
        t = self.time[ok].astype(np.float32)[:, None]
        if sound_trace is not None and np.any(sound_trace):
            self._grow_sound(len(sound_trace))
            q = np.zeros(self.sound.shape[1], np.float32)
            q[: len(sound_trace)] = sound_trace
            L = self.sound[ok] / t - (self.sound_sum / self.total).astype(np.float32)[None, :]
            score += (L @ q) / (np.linalg.norm(L, axis=1) * np.linalg.norm(q) + 1e-8)
        if sight is not None:
            v = np.asarray(sight, np.float32) - (self.sight_sum / self.total).astype(np.float32)
            L = self.sight[ok] / t - (self.sight_sum / self.total).astype(np.float32)[None, :]
            score += (L @ v) / (np.linalg.norm(L, axis=1) * np.linalg.norm(v) + 1e-8)
        # (2026-11-30 01:13) a form counts by how ripe it is: 1 - exp(-use / (4 x the median form's use)). A form met a
        # few times has a link of a few moments, noisy, and as built such forms won too often (a small life: the heard
        # word first 0.13 as built, 0.23 with ripeness; out/tmp/forms_variants.py, VISION.md 01:14). The scale is the
        # brain's own (its forms' median use); the 4 mine.
        ripe = 1 - np.exp(-self.time[ok] / (4 * max(float(np.median(self.time[ok])), 1e-6)))
        score = score * ripe.astype(np.float32)
        if damp:
            # (2026-11-30 06:20) a form that has just won is less excitable (organic/stream.py `form_adapt`): its fatigue f
            # lowers its score by f times the scores' spread
            pos = {f: j for j, f in enumerate(self.forms[i] for i in ok)}
            sd = float(score.std()) + 1e-8
            for f, a in damp.items():
                j = pos.get(f)
                if j is not None:
                    score[j] -= a * sd
        k = int(np.argmax(score))
        stand = float((score[k] - score.mean()) / (score.std() + 1e-8))
        return self.forms[ok[k]], stand
