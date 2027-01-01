"""A cord born blank. The brain's descending cells end on motor units that know nothing of the body: every synapse starts at zero.

What is given: two states. Awake, the descending cells drive the units through whatever contacts exist, and nothing is learned.
Asleep, that drive is cut (as in the atonia of a pup's active sleep), the units twitch by themselves (brief, at random, each on its
own, all or none) and the rule runs. The eyes stay open in both. So what follows a twitch never depends on what is already wired.
The rule, at each contact from a descending cell onto a unit, sees only what is there:
    the unit's own recent twitch, and the descending cell's firing now against its firing over the last fifth of a second.
If the cell fires less than usual just after the unit twitched, the contact is favoured; if it fires more, disfavoured.
A contact transmits only while it has been favoured more than disfavoured (its size is the positive part of that account).
So a cell ends on the units whose action silences whatever is driving it. Nobody tells the cord which way a wheel turns, which cells
steer, whether it went well, or where the target is. The sign of a cell's effect is its transmitter's and never changes.

A unit has a limited room for inputs: when their total passes ROOM all of its synapses shrink in proportion (they compete for it).
No account goes below minus ROOM, so that a contact that was wrong for one body can come back in another.

Where the rule comes from, and how far the sources go (docs/loops/fable/FUENTES.md says how each was read):
  rat pups, spinal cord: touch that follows a sleep twitch retunes the withdrawal reflex only when it is tied to the twitch; the authors'
    model weakens the input that grows after a module's own twitch and keeps the one that falls (Petersson et al. 2003; Waldenstrom
    et al. 2003). Behaviour was measured, not synapses, and there the synapses are onto reflex interneurons, not from descending cells.
  adult fly, behaviour: "Continue a behavior that reduces, and abandon a behavior that increases, the deviation from the desired state"
    (Heisenberg, Wolf and Brembs 2001), with about 40 minutes to bring a stripe to the front under inverted coupling.
  against, fly embryo: taking away neurally driven movement in the sensitive period did not delay coordination (Crisp et al. 2011).
No animal has a cord for wheels. That a cord should form by this rule at these synapses is the hypothesis under test, not a finding.
"""
import numpy as np

from experiments.lazo.world import STEP

FULL = 100.              # Hz at which one descending cell counts as fully active
FAST, USUAL = .05, .2    # s: the cell's firing now, and over the moment before
MARK = .05               # s a unit remembers that it twitched
EVERY, LAST, SIZE = 2., .1, 1.        # a unit twitches about every EVERY s, for LAST s, all or none: its full activity
ROOM = 2.                # total input a unit can hold


class Cord:
    def __init__(self, cells, units, sign, seed, eta=.5, room=ROOM, every=EVERY, size=SIZE):
        self.s = np.zeros((units, cells))                        # the account of each contact; its size is the positive part
        self.sign, self.eta, self.room, self.every, self.size = np.asarray(sign, float), eta, room, every, size
        self.now, self.usual = np.zeros(cells), np.zeros(cells)
        self.twitch, self.left, self.mark = np.zeros(units), np.zeros(units, int), np.zeros(units)
        self.rng = np.random.default_rng(seed)
        self.grown = 0.

    @property
    def w(self):
        return np.maximum(0, self.s)

    def step(self, spikes, learn=True, twitch=True, heard=None, drive=True):
        """spikes: counts of each descending cell in this 20 ms. heard: the counts the rule hears instead, if it is fed another life's.
        drive: whether the descending cells reach the units (awake) or not (asleep). Returns the activity of each unit."""
        self.now += (spikes / STEP - self.now) * STEP / FAST
        if heard is None:
            told = self.now
        else:
            self.told = getattr(self, "told", np.zeros_like(self.now))
            self.told += (heard / STEP - self.told) * STEP / FAST
            told = self.told
        if twitch:
            start = (self.left <= 0) & (self.rng.random(len(self.left)) < STEP / self.every)
            self.left[start] = round(LAST / STEP)
        self.twitch = np.where(self.left > 0, self.size, 0.) if twitch else np.zeros_like(self.twitch)
        self.left -= self.left > 0
        if learn:
            change = (told - self.usual) / FULL
            dw = -self.eta * STEP * np.outer(self.mark, change * self.sign)
            self.grown += float(np.abs(dw).sum())
            self.s += dw
            if self.room:
                total = self.w.sum(1, keepdims=True)
                self.s = np.where(self.s > 0, self.s * np.minimum(1, self.room / np.maximum(total, 1e-9)), np.maximum(self.s, -self.room))
        self.usual += (told - self.usual) * STEP / USUAL
        self.mark += (self.twitch - self.mark) * STEP / MARK
        return np.maximum(0, (self.w @ (self.now * self.sign / FULL) if drive else 0.) + self.twitch)
