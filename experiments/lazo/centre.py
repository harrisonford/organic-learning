"""The fly's own learning centre (the mushroom body), learning by its own dopamine. One rule, from the fly: dopamine that comes while, or shortly after, a Kenyon cell fired weakens what that cell says to the output cells of the
compartment where the dopamine fell (Hige et al. 2015, https://doi.org/10.1016/j.neuron.2015.11.003; abstract through PubMed). Nothing grows back here: in the fly that memory lasts hours.
Nobody says which dopamine cell punishes or rewards, nor which output cell it teaches: each output cell feels the dopamine cells that touch it in the map, by their contacts. What a memory then does to the body is in the map too (L134).
What is given: the rule, ETA, and the seconds a Kenyon cell stays marked after firing (TRACE).
order=True adds the other half, also the fly's: dopamine that comes BEFORE the Kenyon cell fires strengthens the synapse, in a naive fly too, and one pairing in one order reverses the other
(Handler et al. 2019, https://doi.org/10.1016/j.cell.2019.05.040: depression with the cell first or together, at 0 and 0.5 s; potentiation with dopamine 1.2 s before; almost nothing at 6 s). From the fly: the sign by the order. Mine: the form
(the dopamine that fell on the output cell stays marked TRACE seconds too, and strengthens what a Kenyon cell says when it starts firing after a silence), and the ceiling TOP: the paper gives no size for the potentiation.
order="primed" is that other half written again (L141). The form of order=True does not do what it says: it takes a cell as silent in the measure that its mark is below the mark of 100 Hz, so a cell that fires steadily
at 50 Hz with dopamine is strengthened half as much as it is weakened, against the paper (together = depression). Here each synapse is primed by the dopamine that falls on its output cell WHILE its Kenyon cell is silent
(its mark smaller than what one spike leaves); the priming fades in TRACE seconds, and a spike of the Kenyon cell strengthens the synapse by what priming is left. A cell that is firing when the dopamine comes is only weakened.order="restore" is the recovery the fly's papers support best (L144): dopamine that falls on an output cell while a Kenyon cell is SILENT brings that synapse back toward the strength it was born with, and no
further (Berry et al. 2018, https://doi.org/10.1016/j.celrep.2018.09.051: dopamine unpaired with the odor restores the depressed response and leaves the other odor's as it was; Cohn et al. 2015,
https://doi.org/10.1016/j.cell.2015.11.019; Aso and Rubin 2016, https://doi.org/10.7554/eLife.16135; full texts through PubMed). With the cell firing, dopamine weakens as in the half rule. Given: BACK, how fast it
restores beside how fast it weakens (no paper gives it), and that it stops at the born strength (Berry 2018; Cohn 2015 saw naive synapses go above).
"""
import numpy as np

from .world import STEP

ETA, TRACE, FULL, UNIT, TOP, BACK = 1., 1., 100., .275, 2., 1.
ONE = .5 * STEP / TRACE                                                  # the mark one spike leaves on its Kenyon cell                      # FULL: contacts x (rate / 100 Hz) of dopamine that weaken a marked synapse at ETA a second. UNIT: mV per contact in the model


class Centre:
    def __init__(self, brain, kinds, eta=ETA, order=False, back=BACK):
        """kinds: the type of every cell. brain.w must be this life's own"""
        self.back = back
        named = lambda p: np.flatnonzero(np.char.startswith(kinds, p))
        self.order, self.b, self.eta, self.kc, self.mb, self.dan = order, brain, eta, named("KC"), named("MBON"), np.sort(np.r_[named("PAM"), named("PPL1")])
        of = np.full(brain.n, -1)
        of[self.mb] = np.arange(len(self.mb))

        def onto(cells):
            """the synapses of these cells onto output cells: their slots, which of the cells, which output cell"""
            i = np.concatenate([np.arange(brain.ptr[c], brain.ptr[c + 1]) for c in cells])
            who = np.repeat(np.arange(len(cells)), brain.ptr[cells + 1] - brain.ptr[cells])
            keep = of[brain.dst[i]] >= 0
            return i[keep], who[keep], of[brain.dst[i[keep]]]

        self.slot, self.pre, self.post = onto(self.kc)
        felt, who, to = onto(self.dan)
        self.feel = np.zeros((len(self.mb), len(self.dan)))       # contacts of each dopamine cell on each output cell
        np.add.at(self.feel, (to, who), np.abs(brain.w[felt]) / UNIT)
        self.w0, self.m = brain.w[self.slot].copy(), np.ones(len(self.slot))
        self.x, self.d, self.y = np.zeros(len(self.kc)), np.zeros(len(self.mb)), np.zeros(len(self.mb))
        self.p = np.zeros(len(self.slot) if order == "primed" else 0)          # the priming of each synapse

    def step(self, n):
        """n: spikes of every cell in this step"""
        now, was = n[self.kc] / STEP / 100., self.x
        self.x = was + (now - was) * STEP / TRACE
        self.d = self.feel @ (n[self.dan] / STEP / 100.) / FULL
        if self.eta and not self.order:
            self.m = np.clip(self.m - self.eta * STEP * self.x[self.pre] * self.d[self.post], 0., 1.)
            self.put()
        elif self.eta and self.order == "primed":
            self.p += (self.d[self.post] * (self.x < ONE)[self.pre] - self.p) * STEP / TRACE
            self.m = np.clip(self.m + self.eta * STEP * (now[self.pre] * self.p - self.x[self.pre] * self.d[self.post]), 0., TOP)
            self.put()
        elif self.eta and self.order == "restore":
            self.m = np.clip(self.m + self.eta * STEP * self.d[self.post] * (self.back * (self.x < ONE)[self.pre] - self.x[self.pre]), 0., 1.)
            self.put()
        elif self.eta:
            fresh = now * np.clip(1. - was, 0., 1.)               # a Kenyon cell that fires now and was silent
            self.m = np.clip(self.m + self.eta * STEP * (fresh[self.pre] * self.y[self.post] - self.x[self.pre] * self.d[self.post]), 0., TOP)
            self.put()
        self.y += (self.d - self.y) * STEP / TRACE

    def put(self, m=None):
        self.b.w[self.slot] = self.w0 * (self.m if m is None else m)
