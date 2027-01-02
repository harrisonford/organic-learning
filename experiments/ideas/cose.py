"""SUPERSEDED by piso.py: here the blind piece adds nothing. It only passes the request on, blurred; A does better alone (last rows of `main`, controls by the
Fable line). Kept because docs/loops/ideas/H1.md says so.

The body sews: can two pieces of foreign brains, with no code in common, be joined by the twitches of one body? Arithmetic, no fly.

A body: 3 numbers say where it is, 6 motors move it through a random matrix. A piece: 40 cells that sense where the body is, and 128 cells behind
them through random signed contacts. Every piece is another random draw, so no cell of one means anything to another. Each has its own sense.
Two units per motor, one for each pull; each holds back its opposite, as antagonist muscles do.

One rule, both ways, at every contact between a unit and a cell:
    it gains when the unit's twitch silences the cell and loses when it excites it; only the positive part transmits.
  cell onto unit (a cord): 'do this, it quiets me'.        unit onto cell (the new part): 'someone is asking for this; it would quiet you too'.
Every echo carries noise of NOISE times its own size. Then piece Z goes blind and has to live on what piece A tells it through the units.

  python -I experiments/ideas/cose.py PART SEED       PART: body main limits pieces.  40 draws each, under a minute on one core."""
import sys

import numpy as np

AXES, SENSE, CELLS, MOTORS, DRAWS, PLACES, TWITCHES, NOISE = 3, 40, 128, 6, 40, 24, 1200, 2.
relu, t = lambda a: np.maximum(0, a), lambda a: np.swapaxes(a, -1, -2)
places = lambda n: rng.normal(size=(DRAWS, n, AXES)) * 1.5


def body(motors=MOTORS):
    b = rng.normal(size=(DRAWS, AXES, motors)) / np.sqrt(motors)
    return np.concatenate([b, -b], 2)


def piece(cells=CELLS, feels=(1, 1, 1)):
    g = rng.normal(size=(DRAWS, SENSE, AXES))
    g, m = g / np.linalg.norm(g, axis=-1, keepdims=True) * np.array(feels), rng.normal(size=(DRAWS, SENSE, cells)) / np.sqrt(SENSE)
    return lambda x: relu(relu(x @ t(g)) @ m)


def echoes(pieces, b, n=TWITCHES, noise=NOISE, step=.1):
    """n twitches, one unit at a time, each from a place at random: which unit, and what it did to every cell of every piece"""
    x, unit = places(n), rng.integers(0, b.shape[2], (DRAWS, n))
    moved = x + step * np.take_along_axis(t(b), unit[..., None], 1)
    d = [(f(moved) - f(x)) / step for f in pieces]
    return np.eye(b.shape[2])[unit], [e + noise * e.std() * rng.normal(size=e.shape) for e in d]


learn = lambda who, echo: relu(-t(who) @ echo / echo.shape[1])                              # contacts between units and cells, either way


def rival(u):
    half = u.shape[-1] // 2
    d = u[..., :half] - u[..., half:]
    return relu(np.concatenate([d, -d], -1)) if RIVAL else u


def hears(f, onto, back):
    """a blind piece: its cells fire only by what piece f asks of the units"""
    size = (rival(f(places(50)) @ t(onto)) @ back).std((1, 2), keepdims=True)
    return lambda x: relu(rival(f(x) @ t(onto)) @ back / size)


def lives(name, cells, b, cord, steps=250, dt=.06):
    x0 = places(PLACES)
    x, cord = x0, cord / np.maximum(1e-9, (cells(x0) @ t(cord)).mean((1, 2)))[:, None, None]
    for _ in range(steps):
        u = rival(cells(x) @ t(cord))
        x = np.clip(x + dt * (u / np.maximum(1, np.linalg.norm(u, axis=2, keepdims=True))) @ t(b), -40, 40)
    left = np.median(np.linalg.norm(x, axis=2) / np.linalg.norm(x0, axis=2), axis=1)
    print(f"{part} {seed} | {name} | {np.mean(left < .5):.2f} | {np.median(left):.2f}", flush=True)


if __name__ == "__main__":
    part, seed, RIVAL = sys.argv[1], int(sys.argv[2]), True
    rng = np.random.default_rng(seed)
    b, a, z = body(), piece(), piece()
    who, (ea, ez) = echoes((a, z), b)
    onto, back = learn(who, ea), learn(who, ez)                                            # A onto units; units onto Z, which is also Z's cord
    if part == "body":
        for motors in (3, 6, 12):
            b, other = body(motors), body(motors)
            for name, source in (("its own twitches", b), ("the cord of another body", other)):
                who, (e,) = echoes((z,), source)
                lives(f"{motors} motors, {name}", z, b, learn(who, e))
    if part == "main":
        lives("Z with its own sense", z, b, back)
        lives("Z blind, hears A, sewn by the same twitches", hears(a, onto, back), b, back)
        who2, (e2,) = echoes((a,), body())
        lives("sewn in different bodies", hears(a, learn(who2, e2), back), b, back)
        mixed = np.take_along_axis(back, rng.permuted(np.broadcast_to(np.arange(CELLS), back.shape), axis=2), 2)
        lives("the same contacts onto random cells of Z", hears(a, onto, mixed), b, back)
        direct = t(ea) @ ez / TWITCHES                                                      # no units: cells of A and Z that change together join
        sign = np.where(np.arange(CELLS) % 2, 1., -1.)[:, None]
        direct = relu(direct * sign) * sign
        size = (a(places(50)) @ direct).std((1, 2), keepdims=True)
        lives("no units between: change together, join together", lambda x: relu(a(x) @ direct / size), b, back)
        lives("A with its own cord, without Z", a, b, onto)
        lives("Z replaced by a table of units by units", lambda x: rival(a(x) @ t(onto)), b, t(back @ t(back)))
        RIVAL = False
        lives("units that do not hold back their opposite", hears(a, onto, back), b, back)
    if part == "limits":
        for n, noise in ((100, 2), (300, 2), (1200, 10)):
            who, (ea, e2) = echoes((a, z), b, n, noise)
            onto, back2 = learn(who, ea), learn(who, e2)
            lives(f"{n} twitches, noise {noise} times the echo", hears(a, onto, back2), b, back2)
        for cells in (16, 64):
            a2, z2 = piece(cells), piece(cells)
            who, (ea, e2) = echoes((a2, z2), b)
            lives(f"pieces of {cells} cells", hears(a2, learn(who, ea), learn(who, e2)), b, learn(who, e2))
    if part == "pieces":
        c = piece()
        who, (ea, ec, ez) = echoes((a, c, z), b)
        onto, mid, back = learn(who, ea), learn(who, ec), learn(who, ez)
        lives("three in a row, only the first one senses", hears(hears(a, onto, mid), mid, back), b, back)
        a, c = piece(feels=(1, 1, 0)), piece(feels=(0, 0, 1))
        who, (ea, ec) = echoes((a, c), b)
        ha, hc = hears(a, learn(who, ea), back), hears(c, learn(who, ec), back)
        lives("Z blind hears A, which feels two of the three axes", ha, b, back)
        lives("Z blind hears A and C, which feels only the third", lambda x: ha(x) + hc(x), b, back)
        new = body()
        s = hears(a := piece(), learn(*(lambda w, e: (w, e[0]))(*echoes((a,), b))), back)
        who, (e,) = echoes((s,), new)
        lives("old seam, new body, only the cord twitched again", s, new, learn(who, e))
        who, (ea, ez) = echoes((a, z), new)
        onto, back = learn(who, ea), learn(who, ez)
        lives("new body, seam and cord twitched again", hears(a, onto, back), new, back)
