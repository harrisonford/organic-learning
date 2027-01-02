"""A look after look_colour.py: through the fly's eye types the seeing Kenyon cells (KCg-d) answer at about 12 Hz and MBON27 stays almost silent (4 Hz); it speaks when they pass some 30 Hz.
Twice the rate at the eye does it, but that is a number of mine. Does a state of the fly do it instead? Brain alone, left side, a second, nothing learns: every eye type that brings 2 % or more
to the KCg-d of the left fires at the rate given (100 Hz), alone and with each state fired on both sides at 100 Hz:
hunger (CL210), the arousal cells (pC1d with pC1e), their siblings (pC1a with pC1c), and the prize cells (PAM01).
Then the same with the cell that makes the Kenyon cells brake each other (APL) held silent. In the fly the Kenyon cells fire APL and APL holds them back (Lin et al. 2014, https://doi.org/10.1038/nn.3660),
and a state moves that brake: after lost sleep APL holds them less and more Kenyon cells answer (Chen et al. 2026, https://doi.org/10.1016/j.cub.2026.02.028). In the locust the like cell does not spike and
releases by degrees (Papadopoulou et al. 2011, https://doi.org/10.1126/science.1201835); here APL is one more spiking cell. (The three read in their abstracts, through PubMed.)
Read: how many KCg-d of the left answer (5 Hz or more) and at what rate, and MBON27, MBON32, MBON35 by side.
python -m experiments.lazo.look_colour_state [Hz]"""
import sys

import numpy as np

from .brain import Fly, Spikes

f = Fly()
kinds, side = f.type.astype(str), f.side.astype(str)
hz = float(sys.argv[1]) if len(sys.argv) > 1 else 100.
g = f.graph(0)
b = Spikes(g, 1)
kc = np.flatnonzero((kinds == "KCg-d") & (side == "left"))
EYE, READ = ("aMe12", "MTe32", "MTe30", "LTe25", "aMe20"), ("MBON27", "MBON32", "MBON35")       # look_colour.py: the eye types that bring 2 % or more to the KCg-d of a side
eye = np.flatnonzero(np.isin(kinds, EYE) & (side == "left"))
STATES = (("nothing", ()), ("hunger", ("CL210",)), ("arousal", ("pC1d", "pC1e")), ("siblings", ("pC1a", "pC1c")), ("prize", ("PAM01",)))


def fire(name, cells, rates):
    b.rest()
    b.run(200, cells, rates)
    n = b.run(1000, cells, rates)
    on = kc[n[kc] >= 5]
    print(f"{name:<34} | KCg-d of the left answering {len(on):>3} at {n[on].mean() if len(on) else 0:>3.0f} Hz | APL L {n[(kinds == 'APL') & (side == 'left')].mean():.0f} R {n[(kinds == 'APL') & (side == 'right')].mean():.0f} | " +
          " ".join(f"{q} L {n[(kinds == q) & (side == 'left')].mean():.0f} R {n[(kinds == q) & (side == 'right')].mean():.0f}" for q in READ), flush=True)


for quiet in (False, True):
    if quiet:
        apl = np.flatnonzero(kinds == "APL")
        for c in apl:                                             # what APL says to anyone, off: the brake between Kenyon cells is gone
            b.w[b.ptr[c]:b.ptr[c + 1]] = 0.
        print(f"with APL silent ({len(apl)} cells)")
    for name, types in STATES:
        s = np.flatnonzero(np.isin(kinds, types))
        fire(f"the state alone: {name}", s, np.full(len(s), 100.))
        fire(f"the eye at {hz:.0f} Hz, with: {name}", np.r_[eye, s], np.r_[np.full(len(eye), hz), np.full(len(s), 100.)])
