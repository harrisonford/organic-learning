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

    def met_form(self, form):
        """A run of keys has ended (a space, a new line or a pause): the second meeting makes it a unit."""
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
        self.trace[k] += 1.0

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
