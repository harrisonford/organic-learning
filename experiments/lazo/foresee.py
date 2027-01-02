"""A steering cell that takes credit only for what it did not see coming. It feels the see-saw (CB0757, LAL124) and all its other inputs. The see-saw also hears the brain, so part of what it says is an answer to the dot and not a try
(L128, look_lock.py). Here each steering cell learns, from its own other inputs, to foresee what the see-saw will make it feel, and the rule credits the difference. Behaviour does not change: only what is learned from it.
The prediction is learned by a delta rule on the cell's own synapses, local and always on. It is the "negative image" that cells of electric fish learn in minutes (Bastian 1998, https://doi.org/10.1152/jn.1998.79.4.1839;
Sawtell 2010, https://doi.org/10.1016/j.neuron.2010.04.018; abstracts through PubMed), used here for what is learned and not for what is said. That cells of the fly's brain do it is an assumption of mine.
The inputs from the see-saw itself and from the other steering cells, that the see-saw moves, do not take part: they carry the try."""
import numpy as np

RATE = .02                                                       # share of the error that one step of 20 ms corrects


def foresees(p, rate=RATE):
    """p: what l65.rule or l131.rule gives"""
    p.f_use = ~p.still & ~np.isin(p.pre, p.goal)
    p.f_v, p.f_sq, n = np.zeros(len(p.pre)), np.zeros(2), len(p.goal)

    def surprise(felt):
        x = p.x[p.at] * p.f_use
        wrong = felt - np.bincount(p.post, p.f_v * x, n)
        p.f_v += rate * (wrong / (np.bincount(p.post, x * x, n) + .1))[p.post] * x
        p.f_sq += (np.array([(felt ** 2).mean(), (wrong ** 2).mean()]) - p.f_sq) * .001          # how much of it is foreseen, to look at
        return wrong
    p.surprise = surprise
    return p


def quick(p, seconds=.2):
    """the control: nothing is foreseen, but only what changes within `seconds` counts as a try. With inputs that hold still, the delta rule above at .1 a step forgets that fast, so foresees() is also this filter"""
    k, usual = .02 / seconds, np.zeros(len(p.goal))

    def surprise(felt):
        usual[:] += (felt - usual) * k
        return felt - usual
    p.surprise = surprise
    return p
