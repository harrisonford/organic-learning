"""H34: does a scrap tune itself with its own activity, before it is used? The fly's optic lobe in rates. Map only: no spikes, none of the lines' engines.
Cells: the map's optic and visual projection classes. rate = clip(G x (signed contacts @ rates) + b, 0, 1). The lamina cells L1, L2, L3 are drawn: 1 inside a disc, 0 outside
(as in the Fable line's F59, where the same disc on the same cells reached no LC10a cell in the spiking model).
Each cell has two numbers of its own that the map does not bring: b, how much it fires by itself, and G, how much it answers to a contact.
Tuning, with no eye open: waves (bands across the lamina, at any slant and place). After each batch of waves every cell moves b to bring its mean rate to R0
and scales G so that the spread of all it hears over the waves fits its range, S0. Local and slow; no labels, no task, nothing about LC10a.
Then F59's look: a dark disc of 22 deg (and of 8.5) at -60, -30, +30, +60 deg. Do the LC10a cells that look at it change more than those that look away?
Arms: tuned (each cell its own numbers); alike (every cell with the median numbers of the tuned ones); born (G = 1 / the contacts it receives, b = 0; no prediction).
Needs the plasticity line's code for the map and the lines of sight: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.
    ondas.py          tunes and looks          ondas.py tune      tunes and says how far each cell got, no look          ondas.py settle 30      the same, every 5 rounds          ondas.py fake
"""
import sys
import time

import numpy as np

R0, S0, A, T, B, ROUNDS = .1, .1, .6, 10, 16, 20
AT, SIZE, BAR = (-60, -30, 30, 60), (22., 8.5), 3.


def wrap(a):
    return (np.asarray(a) + 180) % 360 - 180


def run(W, G, b, lam, X):
    """rates of every cell (cells x looks) with the lamina held at X"""
    r = np.repeat(np.clip(b, 0, 1)[:, None], X.shape[1], 1).astype("f4")
    r[lam] = X
    for _ in range(T):
        r = ((1 - A) * r + A * np.clip(G[:, None] * (W @ r) + b[:, None], 0, 1)).astype("f4")
        r[lam] = X
    return r


def disc(where, up, at, lift, size):
    return (np.hypot(wrap(where - at), up - lift) <= size).astype("f4")


def waves(rng, where, up, n=B):
    """bands of 30 to 90 deg across the lamina, at any slant and place: each covers about a quarter of the field, so every cell is inside one often enough to know its own range"""
    got = []
    for _ in range(n):
        slant = rng.uniform(0, np.pi)
        p = where * np.cos(slant) + up * np.sin(slant)
        got.append((np.abs(p - rng.uniform(p.min(), p.max())) <= rng.uniform(30, 90) / 2).astype("f4"))
    return np.stack(got, 1)


def born(W):
    c = np.asarray(abs(W).sum(1)).ravel()
    return (1 / np.maximum(c, 1)).astype("f4"), np.zeros(W.shape[0], "f4")


def tune(W, lam, where, up, rng, rounds=ROUNDS):
    """where, up: the lamina cells' lines of sight. Returns each cell's own G and b"""
    G, b = born(W)
    for _ in range(rounds):
        G, b = once(W, G, b, lam, where, up, rng)
    return G, b


def once(W, G, b, lam, where, up, rng):
    """one batch of waves, and every cell moves its two numbers"""
    r = run(W, G, b, lam, waves(rng, where, up))
    hears = G * (W @ r).std(1)                                                       # the spread, over the waves, of all that the cell hears
    b = np.clip(b + .5 * (R0 - r.mean(1)), -1, 1).astype("f4")                       # how much it fires by itself: back to its mean rate
    G = np.where(hears > 1e-6, G * np.sqrt(S0 / np.maximum(hears, 1e-6)), G).astype("f4")          # how much it answers: what it hears is scaled to fit its range (half the way each round)
    return G, b


def look(W, G, b, lam, where, up, lc, lcwhere, rng):
    """F59's look. Returns {(size, at): how much more the LC cells that look at the disc change than those that look away}, the same for three scattered draws, and the rates"""
    cols = [None] + [(s, a) for s in SIZE for a in AT]
    X = np.zeros((len(lam), len(cols) + 3), "f4")
    for k, c in enumerate(cols):
        if c:
            X[:, k] = disc(where, up, c[1], 0., c[0])
    many = int(disc(where, up, 30, 0., SIZE[0]).sum())
    for k in range(3):
        X[rng.choice(len(lam), many, replace=False), len(cols) + k] = 1
    r = run(W, G, b, lam, X)
    d = np.abs(r[lc] - r[lc][:, [0]])
    more = lambda k, a, s: float(d[np.abs(wrap(lcwhere - a)) <= s + 8, k].mean() / max(d[np.abs(wrap(lcwhere - a)) > s + 8, k].mean(), 1e-6))
    got = {c: more(k, c[1], c[0]) for k, c in enumerate(cols) if c}
    return got, [more(len(cols) + k, 30, SIZE[0]) for k in range(3)], r, cols


def score(tuned, alike):
    """the verdicts written before the look; tuned, alike: what look() returns first"""
    big = lambda g: sum(g[SIZE[0], a] >= BAR for a in AT)
    small = sum(tuned[SIZE[1], a] >= BAR for a in AT)
    print(f"1. tuned, the 22 deg disc: the LC10a cells that look at it change {BAR:g} times or more than the rest, in the 4 places: {big(tuned)} -> {'met' if big(tuned) == 4 else 'failed'}")
    print(f"2. alike, the same: in 1 place of 4 or fewer: {big(alike)} -> {'met' if big(alike) <= 1 else 'failed'}")
    print(f"3. tuned, the 8.5 deg disc: in 3 places of 4 or more: {small} -> {'met' if small >= 3 else 'failed'}")
    print(f"what kills 'a scrap tunes itself with its own activity and then its wires carry the object': tuned, 1 place of 4 or fewer -> {'met' if big(tuned) <= 1 else 'not met'}")
    print(f"what kills 'what was missing were each cell's own numbers': alike reaches it in the 4 places -> {'met' if big(alike) == 4 else 'not met'}")
    return big(tuned), big(alike), small


def show(name, got, scattered):
    print(f"   {name:6s} | " + " | ".join(f"{s:g} deg: " + " · ".join(f"{got[s, a]:.1f}" for a in AT) for s in SIZE) + " | scattered: " + " · ".join(f"{x:.1f}" for x in scattered))


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    if sys.argv[1:] == ["fake"]:            # 401 lamina cells in a row, each to its own middle cell (contacts 1 or 100, every third one through a cell that holds back), each middle cell to its own LC
        from scipy.sparse import csr_matrix
        n = 401
        where, up = np.linspace(-100, 100, n), np.zeros(n)
        M = np.zeros((3 * n, 3 * n), "f4")                       # rows receive
        for i in range(n):
            M[n + i, i] = (1, 100)[i % 2] * (-1 if i % 3 == 0 else 1)
            M[2 * n + i, n + i] = (100, 1)[i % 2]
        lam, lc = np.arange(n), np.arange(2 * n, 3 * n)
        W = csr_matrix(M)
        G, b = tune(W, lam, where, up, rng)
        tuned, sc, _, _ = look(W, G, b, lam, where, up, lc, where, rng)
        show("tuned", tuned, sc)
        assert all(tuned[SIZE[0], a] >= BAR for a in AT), tuned
        P = M.copy()
        P[2 * n:, n:2 * n] = P[2 * n:, n:2 * n][:, rng.permutation(n)]                                    # the same cells, the last wires dealt at random
        W2 = csr_matrix(P)
        G2, b2 = tune(W2, lam, where, up, rng)
        mixed, sc2, _, _ = look(W2, G2, b2, lam, where, up, lc, where, rng)
        show("mixed", mixed, sc2)
        assert sum(mixed[SIZE[0], a] >= BAR for a in AT) <= 1, mixed
        assert score({k: 5. for k in tuned}, {k: 1. for k in tuned}) == (4, 0, 4) and score({k: 1. for k in tuned}, {k: 5. for k in tuned}) == (0, 4, 0)
        sys.exit(print("fake: as expected"))
    from experiments.lazo import retina
    from experiments.lazo.brain import Fly
    t0 = time.time()
    fly = Fly()
    g = fly.graph()
    az, el, _ = retina.views(fly, g)
    kind, types, side = fly.kind.astype(str), fly.type.astype(str), fly.side.astype(str)
    sub = np.flatnonzero(np.isin(kind, ("optic", "visual_projection")))
    W = g[sub][:, sub].T.tocsr().astype("f4")                                                               # rows receive
    del g
    types, where, up = types[sub], np.where(side[sub] == "left", az[sub], -az[sub]), el[sub]               # + = to the left, as the Fable line draws it
    lam = np.flatnonzero(np.isin(types, ("L1", "L2", "L3")) & np.isfinite(where) & np.isfinite(up))
    lc = np.flatnonzero((types == "LC10a") & np.isfinite(where))
    inner = np.ones(len(sub), bool)
    inner[lam] = False
    print(f"{len(sub)} cells of the optic and visual projection classes, {W.nnz} pairs in contact; {len(lam)} lamina cells with a line of sight, {len(lc)} LC10a cells | {time.time() - t0:.0f} s", flush=True)
    if sys.argv[1:2] == ["settle"]:          # no look at any disc: does the tuning keep getting closer, and do the rates come to rest? Prints every 5 rounds, up to the number given
        ok = lambda v: float(((v >= R0 / 2) & (v <= R0 * 2)).mean())
        G, b = born(W)
        for k in range(1, int(sys.argv[2]) + 1):
            G, b = once(W, G, b, lam, where[lam], up[lam], rng)
            if k % 5 == 0:
                X = waves(np.random.default_rng(1), where[lam], up[lam], 16)
                r = run(W, G, b, lam, X)
                step = np.clip(G[:, None] * (W @ r) + b[:, None], 0, 1)
                step[lam] = X
                hears = G * (W @ r).std(1)
                print(f"round {k:2d}: mean rate within a factor 2 of {R0}: all {ok(r[inner].mean(1)):.2f}, LC10a {ok(r[lc].mean(1)):.2f} | spread of what it hears within a factor 2: all {ok(hears[inner]):.2f}, LC10a {ok(hears[lc]):.2f} | "
                      f"LC10a rate: mean {r[lc].mean():.2f}, spread over waves {r[lc].std(1).mean():.3f} | still moving at the last step (mean change of rate over mean rate): all {np.abs(step - r)[inner].mean() / r[inner].mean():.3f}, "
                      f"LC10a {np.abs(step - r)[lc].mean() / r[lc].mean():.3f} | {time.time() - t0:.0f} s", flush=True)
        sys.exit()
    G, b = tune(W, lam, where[lam], up[lam], rng)
    r = run(W, G, b, lam, waves(np.random.default_rng(1), where[lam], up[lam], 32))
    m, s = r[inner].mean(1), (G * (W @ r).std(1))[inner]
    ok = lambda v: float(((v >= R0 / 2) & (v <= R0 * 2)).mean())
    print(f"after {ROUNDS} rounds of {B} waves, on 32 waves never seen: cells whose mean rate is within a factor 2 of {R0}: {ok(m):.2f}; whose spread of what they hear is: {ok(s):.2f}; LC10a: mean {r[lc].mean():.2f}, spread {r[lc].std(1).mean():.2f} | "
          f"G against born, quartiles {' · '.join(f'{x:.1f}' for x in np.percentile((G / born(W)[0])[inner], (25, 50, 75)))}; b, quartiles {' · '.join(f'{x:+.2f}' for x in np.percentile(b[inner], (25, 50, 75)))} | {time.time() - t0:.0f} s", flush=True)
    if sys.argv[1:] == ["tune"]:
        sys.exit()
    Ga, ba = np.full_like(G, np.median(G[inner])), np.full_like(b, np.median(b[inner]))
    Gb, bb = born(W)
    out = {}
    print("how many times more the LC10a cells that look at the disc change than those that look away (places -60 · -30 · +30 · +60):")
    for name, (x, y) in (("tuned", (G, b)), ("alike", (Ga, ba)), ("born", (Gb, bb))):
        got, sc, r, cols = look(W, x, y, lam, where[lam], up[lam], lc, where[lc], np.random.default_rng(2))
        out[name] = got
        show(name, got, sc)
        k = cols.index((SIZE[0], 30))
        near = np.isfinite(where) & (np.abs(wrap(where - 30)) <= SIZE[0] + 8)
        floors = " | ".join(f"{t} {np.abs(r[:, k] - r[:, 0])[near & np.char.startswith(types, t)].mean():.3f}" for t in ("Tm1", "Tm2", "Mi9", "T5", "T2", "T3", "LC10a"))
        print(f"          change of rate of the cells looking at the 22 deg disc at +30: {floors}; LC10a rate with nothing {r[lc, 0].mean():.2f}")
    score(out["tuned"], out["alike"])
    print(f"{time.time() - t0:.0f} s")
