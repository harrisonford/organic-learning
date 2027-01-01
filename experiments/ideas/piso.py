"""Sewn one floor up: a brain that knows where it wants to go and no rhythm, on a foreign cord that knows how to step and not where. Arithmetic, no fly.

The body: 3 numbers say where it is; 10 legs, each pushing its own random way. A leg pushes only while its foot goes back on the ground, and the foot has a
limit: holding a muscle moves the body once and then nothing. Only stepping travels.
Piece Z, a cord: for each leg two cells that inhibit each other and tire (a half-centre), which step when driven; 20 command cells, each driving a few legs
at random. Given: Z is already joined to the legs. It feels nothing and wants nothing.
Piece A, a brain: 40 cells that sense where the body is and 128 behind them through random signed contacts. It fires more the further it is. No rhythm.

The seam (variant proposed by the Fable line in its reading of H1): the command cells of Z fire bursts by themselves, one at a time; a contact from a cell
of A onto that command cell stays if the burst quiets the cell of A. One way only. Echoes carry noise of twice their size.

  python -I experiments/ideas/piso.py SEED PART       PART: seam practice brains.  40 random pairs, 12 starting places each, 40 s of life"""
import sys

import numpy as np

AXES, SENSE, CELLS, LEGS, COMMANDS, DRAWS, PLACES, BURSTS, NOISE, DT = 3, 40, 128, 10, 20, 40, 12, 600, 2., .05
relu, t = lambda a: np.maximum(0, a), lambda a: np.swapaxes(a, -1, -2)
places = lambda n: rng.normal(size=(DRAWS, n, AXES)) * 1.5


def brain(feels=(1, 1, 1)):
    g = rng.normal(size=(DRAWS, SENSE, AXES))
    g, m = g / np.linalg.norm(g, axis=-1, keepdims=True) * np.array(feels), rng.normal(size=(DRAWS, SENSE, CELLS)) / np.sqrt(SENSE)
    return lambda x: relu(relu(x @ t(g)) @ m)


def legs():
    d = rng.normal(size=(DRAWS, LEGS, AXES))
    return .3 * d / np.linalg.norm(d, axis=-1, keepdims=True)


class Body:
    """n copies of each body, with the cord's half-centres on board"""
    def __init__(self, x, push):
        self.x, self.push, shape = x, push, (*x.shape[:2], LEGS)
        self.foot, self.half, self.tired = np.zeros(shape), np.zeros((2, *shape)), np.zeros((2, *shape))
        self.tired[1] += .01

    def muscles(self, back, forth):
        foot = np.clip(self.foot + 4 * DT * (forth - back), -1, 1)
        self.x = self.x + np.where(back > forth, self.foot - foot, 0) @ self.push
        self.foot = foot

    def cord(self, drive, rhythm=True):
        x = relu(drive - 2 * self.half[::-1] - 2 * self.tired * rhythm) if rhythm else np.stack([drive, 0 * drive])
        self.half = self.half + (x - self.half) * DT / .1
        self.tired = self.tired + (self.half - self.tired) * DT / .6
        self.muscles(*self.half)


def sew(a, push, onto_legs=None, seconds=1.5, share=True):
    """spontaneous bursts, one cell at a time: of Z's commands, or, with no Z, of the muscles themselves"""
    n = COMMANDS if onto_legs is not None else 2 * LEGS
    x0, who = places(BURSTS), rng.integers(0, n, (DRAWS, BURSTS))
    b, fire = Body(x0, push), np.eye(n)[who]
    for _ in range(round(seconds / DT)):
        b.cord(fire @ onto_legs) if onto_legs is not None else b.muscles(fire[..., :LEGS], fire[..., LEGS:])
    e = a(b.x) - a(x0)
    gain = -t(fire) @ (e + NOISE * e.std() * rng.normal(size=e.shape)) / np.maximum(1, fire.sum(1))[..., None]
    return relu(gain - share * gain.mean(1, keepdims=True))                                       # F03's sharing: a cell's changes add up to zero over its outlets


def life(name, a, push, seam, onto_legs=None, rhythm=True, seconds=40, brake=True):
    x0 = places(PLACES)
    b = Body(x0, push)
    seam = seam / np.maximum(1e-9, (a(x0) @ t(seam)).max(2).mean(1))[:, None, None]
    for _ in range(round(seconds / DT)):
        u = a(b.x) @ t(seam)
        u = relu(u - brake * u.mean(2, keepdims=True))                                            # the outlets hold each other back, all alike
        u = u / np.maximum(1, u.max(2, keepdims=True))
        if onto_legs is None:
            d = u[..., :LEGS] - u[..., LEGS:]
            b.muscles(relu(d), relu(-d))
        else:
            b.cord(u @ onto_legs, rhythm)
    left = np.median(np.linalg.norm(b.x, axis=2) / np.linalg.norm(x0, axis=2), axis=1)
    print(f"{seed} | {name} | {np.mean(left < .5):.2f} | {np.median(left):.2f}", flush=True)


if __name__ == "__main__":
    seed, part = int(sys.argv[1]), sys.argv[2]
    rng = np.random.default_rng(seed)
    push, a = legs(), brain()
    z = np.where(rng.random((DRAWS, COMMANDS, LEGS)) < .2, rng.exponential(1, (DRAWS, COMMANDS, LEGS)), 0)
    z = z / np.maximum(1, z.max(2, keepdims=True))
    seam = sew(a, push, z)
    if part == "seam":
        life("A sewn onto Z by Z's own bursts", a, push, seam, z)
        life("the same, and the commands do not hold each other back", a, push, seam, z, brake=False)
        life("the same, without F03's sharing", a, push, sew(a, push, z, share=False), z)
        life("A alone: its own cord, onto the muscles", a, push, sew(a, push))
        life("the same, with short twitches", a, push, sew(a, push, seconds=.2))
        life("A onto commands of Z at random", a, push, np.take_along_axis(seam, rng.permuted(np.broadcast_to(np.arange(COMMANDS)[:, None], seam.shape), axis=1), 1), z)
        life("sewn in a body whose legs push other ways", a, push, sew(a, legs(), z), z)
        life("sewn, and the rhythm of Z is removed", a, push, seam, z, rhythm=False)
    if part == "practice":
        for BURSTS, NOISE in ((150, 2.), (600, 2.), (2400, 2.), (600, 0.)):
            life(f"{BURSTS} bursts, noise {NOISE:.0f} times the echo", a, push, sew(a, push, z), z)
    if part == "brains":
        life("one brain that feels the three axes", a, push, seam, z)
        a1, a2 = brain((1, 1, 0)), brain((0, 0, 1))
        s1, s2 = sew(a1, push, z), sew(a2, push, z)
        life("a brain that feels two of the three axes", a1, push, s1, z)
        life("a brain that feels only the third", a2, push, s2, z)
        life("both, each sewn on its own", lambda x: np.concatenate([a1(x), a2(x)], 2), push, np.concatenate([s1, s2], 2), z)
