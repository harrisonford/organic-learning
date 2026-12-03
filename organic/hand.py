"""A hand that types key by key (2026-12-02 00:33; docs/RESEARCH_KEYS.md; Kris: "dado que salen words espero que no sea
básicamente bag of words con extra steps, deja que escriba bytes out").

Until now the brain typed by choosing one whole word form and playing its stored keys. Here the word forms stay what
they are made from, perceptual templates of what was read (a proto-sequence splits into chunks that become templates:
Okubo et al. 2015), and the keys come one at a time from three learned parts, each by a local rule:

- **A mirror map** (byte read -> key): babbled keys are read back, and Hebb's rule ties the key pressed to the byte that
  comes back (mirror neurons from correlated doing and perceiving: Prather et al. 2008; Keysers & Gazzola 2014;
  Hanuschkin, Ganguli & Hahnloser 2013). On a keyboard the map it finds is one to one; it is learned all the same.
- **A key chain** (which key follows the one or two before): counts of the transitions in what it reads, a Hebbian
  association between the trace of the keys just read and the key that comes (HVC chains: Long, Jin & Fee 2010;
  transition statistics learned locally: Fiete et al. 2010; Kappel, Nessler & Maass 2014).
- **Plans from templates**: when a run of keys read is recognised as a form, the form's unit is tied to the run's keys
  by their place in the run (an item-and-position plan, as in competitive-queuing models of spelling and typing:
  Houghton 1990; Bohland, Bullock & Guenther 2010). At a turn, the forms in mind (heard, read, seen) load their keys into
  one plan, blended by how much each is in mind, and the bytes just read load theirs through the mirror map (imitation
  of what was just typed to it, a known word or not).

Typing is competitive queuing (Houghton 1990; Bullock 2004; Rumelhart & Norman 1982): every key of the plan is active at
once, earlier places more (a primacy gradient); at each key the item most supported by the plan, its place and the chain
after the keys just typed wins, is typed and is spent with its place; the word ends when nothing of the plan stands.
Several forms in mind blend into one plan, so it can type a blend or a slip; nothing in mind, the chain alone babbles a
short run. Mine: the chain's mix of one and two keys back (half each), the plan's weight (2), the primacy gradient (0.3
a place), the plan's floor (0.15), the babble's length (2-6 keys), 14 places.
"""
import numpy as np

SPACE, PLACES = 32, 14


class ByteHand:
    def __init__(self, seed=0):
        self.rng = np.random.default_rng(seed)
        self.M = np.zeros((256, 256), np.float32)          # byte read -> key pressed (mirror)
        self.C1 = np.ones((256, 256), np.float32) * 1e-3    # key after one key
        self.C2 = np.ones((4096, 256), np.float32) * 1e-3   # key after two keys (their pair, hashed)
        self.P = np.zeros((0, PLACES, 256), np.float32)     # form -> its keys by place (counts over its readings)
        self.Pn = np.zeros(0, np.float32)                   # readings of each form
        self.prev, self.prev2 = SPACE, SPACE
        self.plan, self.babble, self.out_prev, self.out_prev2, self.typed = None, 0, SPACE, SPACE, 0

    @staticmethod
    def _ctx(a, b):
        return (a * 31 + b * 7) % 4096

    # --- learning
    def babble_mirror(self, presses=3000):
        """Keys pressed at random and read back: Hebb between the key's trace and the byte that comes back."""
        keys = list(range(97, 123)) + [SPACE] + list(range(48, 58)) + [39]
        for _ in range(presses):
            k = int(self.rng.choice(keys))
            self.M[k, k] += 1.0  # the keyboard gives back the byte the key makes

    def mirror(self, byte):
        row = self.M[int(byte)]
        return int(np.argmax(row)) if row.any() else None

    def read(self, byte):
        """A key read (typed to it now, or in childhood as the caption was spoken): the chain learns."""
        byte = SPACE if int(byte) in (10, 13) else int(byte)
        self.C1[self.prev, byte] += 1.0
        self.C2[self._ctx(self.prev2, self.prev), byte] += 1.0
        self.prev2, self.prev = self.prev, byte

    def word_read(self, k, word):
        """The run just read was recognised as form k: the form's unit is tied to the run's keys by their place."""
        if k >= len(self.P):
            more = k + 1 - len(self.P)
            self.P = np.concatenate([self.P, np.zeros((more, PLACES, 256), np.float32)])
            self.Pn = np.concatenate([self.Pn, np.zeros(more, np.float32)])
        w = word.encode("latin-1", "ignore")[: PLACES - 1]
        for i, ch in enumerate(w):
            self.P[k, i, ch] += 1.0
        self.P[k, len(w), SPACE] += 1.0  # (20:56) the word's end is part of its plan: the space after its last key
        self.Pn[k] += 1.0

    def forget_form(self, k):
        """The form's unit was given up for another (organic/word_forms.py, over its cap): its plan goes with it."""
        if k < len(self.P):
            self.P[k] = 0.0
            self.Pn[k] = 0.0

    # --- typing
    def begin(self, forms=None, read_bytes=b"", weights=None):
        """A plan from the forms in mind ({form index: weight}) and the bytes just read (through the mirror map), each
        part weighed by `weights` ({"forms": g, "read": g})."""
        weights = weights or {}
        parts = []
        if forms:
            tot = sum(forms.values()) or 1.0
            fp = np.zeros((PLACES, 256), np.float32)
            for k, w in forms.items():
                if k < len(self.P) and self.Pn[k] > 0:
                    fp += (w / tot) * self.P[k] / self.Pn[k]
            if fp.sum() > 0:
                parts.append((weights.get("forms", 1.0), fp))
        if read_bytes:
            rp = np.zeros((PLACES, 256), np.float32)
            i = 0
            for ch in read_bytes:
                key = self.mirror(ch)
                if key is not None and key != SPACE and i < PLACES:
                    rp[i, key] += 1.0
                    i += 1
            if rp.sum() > 0:
                rp[min(i, PLACES - 1), SPACE] += 1.0  # the end of what was read
                parts.append((weights.get("read", 1.0), rp))
        plan = np.zeros((PLACES, 256), np.float32)
        gt = sum(g for g, _ in parts)
        if gt > 0:
            for g, p in parts:
                plan += (g / gt) * p
        self.plan = plan
        self.babble = 0 if plan.sum() >= 1.0 else int(self.rng.integers(2, 7))
        self.out_prev, self.out_prev2, self.typed = SPACE, SPACE, 0

    def chain(self, a, b):
        p1 = self.C1[b] / self.C1[b].sum()
        r2 = self.C2[self._ctx(a, b)]
        return 0.5 * p1 + 0.5 * r2 / r2.sum()

    def next_key(self):
        """The next key, or None when the word is done."""
        if self.plan is None:
            return None
        pc = self.chain(self.out_prev2, self.out_prev)
        pc[[10, 13]] = 0.0
        if self.babble:
            if self.typed >= self.babble:
                self.plan = None
                return None
            pc = pc * self.M.any(axis=0)  # only the keys it has found on its keyboard
            pc[SPACE] = 0.0
            k = int(self.rng.choice(256, p=pc / pc.sum()))
        else:
            live = self.plan > 0.15
            if not live.any() or self.typed >= PLACES:
                self.plan = None
                return None
            place = np.arange(PLACES, dtype=np.float32)[:, None] * getattr(self, "place_w", float(np.log(0.3))) + getattr(self, "_xi", 0.0) * np.arange(PLACES, dtype=np.float32)[:, None]
            score = np.where(live, np.log(pc + 1e-6)[None, :] + 2.0 * np.log(self.plan + 1e-6) + place, -np.inf)
            i, k = np.unravel_index(int(np.argmax(score)), score.shape)
            k = int(k)
            self.plan[i] = 0.0  # the item is spent, and its place with it
            if k == SPACE:  # (20:56) the plan's end won: the word is done (a blend of a longer form's tail cannot go on)
                self.plan = None
                return None
        self.out_prev2, self.out_prev = self.out_prev, k
        self.typed += 1
        return k

    def practice(self, templates, attempts=3000, sigma=0.3, rate=0.5):
        """(2026-12-02 00:34) Practice: the hand types words it has templates for, reads back what it typed and compares
        it with the template; the strength of the plan's order (`place_w`, the primacy gradient) is tried a little off
        each time (exploration noise, as LMAN gives the song: Ölveczky et al. 2005) and moved by how much better or worse
        the attempt went than usual (a three-factor rule, node perturbation: Fiete, Fee & Seung 2007; the dopamine
        signal of performance error: Gadagkar et al. 2016). `templates`: [(form index, word)]. Returns the share typed
        right in the first and last tenths of the attempts."""
        self.place_w = getattr(self, "place_w", float(np.log(0.3)))
        rbar, hist = 0.5, []
        for n in range(attempts):
            k, word = templates[int(self.rng.integers(len(templates)))]
            self._xi = float(self.rng.normal(0, sigma))
            self.begin(forms={k: 1.0})
            out = ""
            while True:
                c = self.next_key()
                if c is None:
                    break
                out += chr(c)
            r = 1.0 if out == word else 0.0
            self.place_w += rate * (r - rbar) * self._xi
            rbar += 0.02 * (r - rbar)
            self._xi = 0.0
            hist.append(r)
        t = max(1, attempts // 10)
        return float(np.mean(hist[:t])), float(np.mean(hist[-t:]))

