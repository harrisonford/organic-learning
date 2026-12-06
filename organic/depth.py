"""How deep a learner is: the number of synapses its signals cross from a sense to a muscle, measured on its own
wiring (2026-12-05; docs/RESEARCH_DEPTH.md, C-b and D3).

Kris (2026-12-05): the architecture has to decide its own depth. Then depth has to be something we read off the
learner, not a number in its constructor. The measure is the signal cascade of the fly larva's connectome study
(Winding et al. 2023, Science): the sense's own units start active; at each hop a unit becomes active with a
probability equal to the share of its input weight that comes from units active at the hop before; a unit that has
been active is spent for the rest of that cascade. Over many cascades each unit
gets a distribution of the hops at which it was reached. In the larva no brain neuron is more than 4 hops from a
sense, signals reach the descending neurons in 3 to 6, and 41% of neurons sit in loops.

A learner is described here as populations and weighted projections between them, so the same measure serves the
present head (whose depth is set by its construction: the check of this tool) and a head whose wiring grows.

    g = Graph(); g.pop("ear", 16, "sense"); ...; g.link("ear", "dir", W, learned=False); cascade(g, "ear")
"""
import numpy as np


class Graph:
    def __init__(self):
        self.pops, self.links = {}, []  # name -> (first index, size, kind); (pre, post, |W| pre x post, learned)

    def pop(self, name, n, kind="inter"):
        """kind: "sense", "inter" or "effector"."""
        self.pops[name] = (self.n, int(n), kind)

    @property
    def n(self):
        return sum(p[1] for p in self.pops.values())

    def link(self, pre, post, W, learned=True, scale=None):
        # Each projection is scaled to its own strongest weight: the projections of a model are not in one unit (a
        # retinal patch drives its site with "1", a learned weight is some small number), and what the cascade needs
        # is, within a projection, which connections are there and how strong beside their neighbours. A projection
        # whose weights are all zero (the ears' map at birth) stays zero: no route.
        W = np.abs(np.asarray(W, np.float64))
        assert W.shape == (self.pops[pre][1], self.pops[post][1]), (pre, post, W.shape)
        # `scale`: projections that end on the same units and are in the same unit (two routes onto one site) are
        # scaled together, by the strongest weight of either.
        top = float(scale) if scale else float(W.max())
        self.links.append((pre, post, W / top if top > 0 else W, bool(learned)))

    def matrix(self, floor=0.0):
        """The whole wiring, pre x post; weights under `floor` times the strongest input of their target are not
        connections (a silent synapse carries nothing)."""
        M = np.zeros((self.n, self.n))
        for pre, post, W, _ in self.links:
            a, na, _ = self.pops[pre]
            b, nb, _ = self.pops[post]
            M[a:a + na, b:b + nb] += W
        if floor:
            M[M < floor * (M.max(0, keepdims=True) + 1e-12)] = 0.0
        return M

    def idx(self, name):
        a, n, _ = self.pops[name]
        return np.arange(a, a + n)

    def of_kind(self, kind):
        return np.concatenate([self.idx(k) for k, p in self.pops.items() if p[2] == kind]) if any(p[2] == kind for p in self.pops.values()) else np.array([], int)


def cascade(g, sense, n=2000, hops=12, floor=0.02, seed=0):
    """For every unit, how often it was reached at each hop from `sense` (units x hops, as shares of the cascades)."""
    rng = np.random.default_rng(seed)
    M = g.matrix(floor)
    share = M / (M.sum(0, keepdims=True) + 1e-12)  # of each unit's input weight, the part that comes from each other unit
    eff = np.zeros(g.n, bool)
    eff[g.of_kind("effector")] = True
    seen = np.zeros((g.n, hops + 1))
    for _ in range(n):
        active = np.zeros(g.n, bool)
        active[g.idx(sense)] = True
        spent = active.copy()
        for h in range(1, hops + 1):
            p = np.clip(share[active].sum(0), 0, 1)  # (an eye's motor unit passes on to the neck's: effectors do not end a cascade here)
            new = (rng.random(g.n) < p) & ~spent
            if not new.any():
                break
            seen[new, h] += 1
            spent |= new
            active = new
    return seen / n


def depth(g, sense, **kw):
    """The depth the learner has from `sense`: per population, the first hop at which it is reached in at least 5% of
    cascades and the mean hop; for the effectors together, the shortest, the typical (mean) and the number of
    distinct path lengths."""
    seen = cascade(g, sense, **kw)
    out = {}
    for name, (a, n, kind) in g.pops.items():
        s = seen[a:a + n].mean(0)
        if s.sum() < 0.05:
            out[name] = None
            continue
        h = np.arange(len(s))
        out[name] = {"first": int(np.argmax(s >= 0.05)) if (s >= 0.05).any() else int(np.argmax(s > 0)), "mean": round(float((s * h).sum() / s.sum()), 2), "reached": round(float(s.sum()), 2)}
    e = seen[g.of_kind("effector")].mean(0)
    hh = np.nonzero(e >= 0.05)[0]
    out["to the effectors"] = None if not len(hh) else {"shortest": int(hh[0]), "typical": round(float((e * np.arange(len(e))).sum() / e.sum()), 2), "path lengths": [int(x) for x in hh]}
    return out


def loops(g, floor=0.02):
    """The share of units that sit in a loop (can reach themselves)."""
    R = g.matrix(floor) > 0
    reach = R.copy()
    for _ in range(int(np.ceil(np.log2(max(2, g.n)))) + 1):
        reach = reach | ((reach.astype(np.uint8) @ reach.astype(np.uint8)) > 0)
    return round(float(np.mean(np.diag(reach))), 3)


def learned_hops(g, sense, floor=0.02):
    """Of the shortest route from `sense` to an effector, how many of its projections are learned."""
    best = {sense: (0, 0)}
    frontier = [sense]
    while frontier:
        nxt = []
        for a in frontier:
            for pre, post, W, learned in g.links:
                if pre == a and (W > floor * W.max()).any():
                    cand = (best[a][0] + 1, best[a][1] + int(learned))
                    if post not in best or cand < best[post]:
                        best[post] = cand
                        nxt.append(post)
        frontier = nxt
    ends = [best[k] for k, p in g.pops.items() if p[2] == "effector" and k in best]
    return None if not ends else {"hops": min(ends)[0], "of them learned": min(ends)[1]}


def graph_of_gaze_head(h):
    """The present head (organic/gaze_head.py) as populations and projections. What is a hop here: the ears' bands to
    the direction cells (given, random tuning); direction cells to the map's sites (learned by coincidence with
    sight); the retina to the sites (given, one patch a site); sites to the eye's two motor units (learned); the
    eye's turn to the neck's motors (learned gain); each motor's command to its trace units (given) and from them
    back to the eye (the reflex, learned) or to the map (what a movement does to the picture, learned)."""
    e, g = h.eye, Graph()
    g.pop("ear", e.Wd.shape[1], "sense")
    g.pop("retina", e.n, "sense")
    nd, nb = e.A.shape[0] if getattr(e, "scaffold", None) is not None else e.Wd.shape[0], e.Wd.shape[1]
    g.pop("dir", nd)  # with the ears of timing (2026-12-06 02:00) the coincidence cells stand beside the cells of level
    g.pop("map", e.n)
    g.pop("eye motor", 2, "effector")
    g.pop("neck motor", 2, "effector")
    g.pop("eye's traces", e.reaff.F.shape[1])
    g.pop("neck's traces", h.re_n.F.shape[1])
    W_ed = e.Wd.T
    if nd > W_ed.shape[1]:  # each band's own coincidence cells: one given hop from the ears, as the cells of level
        k = (nd - W_ed.shape[1]) // nb
        W_ed = np.concatenate([W_ed, np.kron(np.eye(nb), np.ones((1, k))).astype(W_ed.dtype)], 1)
    g.link("ear", "dir", W_ed, learned=False)
    sc = getattr(e, "scaffold", None)
    if sc is not None:  # the routes that were grown between the ears and the map, as they stand (organic/orient.py grow_scaffold)
        top = max(float(np.abs(e.A).max()), float(np.abs(sc["B"]).max()) if sc["B"].size else 0.0)
        g.link("dir", "map", e.A, learned=True, scale=top)
        if len(sc["alive"]):
            g.pop("between", len(sc["alive"]))
            g.link("between", "map", sc["B"], learned=True, scale=top)
            g.link("dir", "between", sc["W1"], learned=bool(sc.get("teach")))
            g.link("between", "between", sc["W2"], learned=bool(sc.get("teach")))
            if sc.get("pos_c") is not None:  # cells of the eye's place in its orbit (D17): a sense of the body, beside the ears
                g.pop("eye's place", len(sc["pos_c"]), "sense")
                g.link("eye's place", "between", sc["Wp"], learned=False)
                if sc["m_pm"].any():
                    g.link("eye's place", "map", sc["P"], learned=True, scale=max(top, float(np.abs(sc["P"]).max())))
    else:
        g.link("dir", "map", e.A if e.A.shape[1] == e.n else np.repeat(e.A, int(np.ceil(e.n / e.A.shape[1])), 1)[:, :e.n], learned=True)
    g.link("retina", "map", np.eye(e.n), learned=False)
    g.link("map", "eye motor", e.M, learned=True)
    g.link("eye motor", "neck motor", h.Wn, learned=True)
    g.link("eye motor", "eye's traces", np.ones((2, e.reaff.F.shape[1])), learned=False)
    g.link("neck motor", "neck's traces", np.ones((2, h.re_n.F.shape[1])), learned=False)
    g.link("neck's traces", "eye motor", h.re_n.F.T, learned=True)
    g.link("eye's traces", "map", np.abs(e.reaff.F).sum(0)[:, None] * np.ones((1, e.n)) / e.n, learned=True)
    return g
