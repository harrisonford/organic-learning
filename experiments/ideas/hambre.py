"""A hunger that hushes at the sight of food: does the cord rule then give approaching, searching and taking turns between needs? Arithmetic, no fly.

A robot with 4 motors mixed at random into turning and advancing. KINDS of things lie in a room; touching one fills that need and the thing reappears
elsewhere. Each need grows from 0 to 1 in KINDS minutes. Cells, per kind: two eyes (it is to the left, to the right) and one of need.
The only thing that learns is the cord, by the rule of docs/loops/fable/F01.md: a cell stays on the unit whose twitch quiets it, and shares one budget of
contact among its units. Nobody tells it what a motor does, where anything is, or that it ate. Ten minutes in the nest, twitching; then thirty awake, still
twitching and still learning; meals are counted in the last ten.

  python -I experiments/ideas/hambre.py KINDS SEED NEST [ARM ...]      NEST: round or front, and _floor, _motion, _motion_grow, _motion_grow_calm_need, _motion_grow_calm_near, _wheels, _equal, _still.  48 random bodies at once, a few seconds an arm
Prints: meals of each kind a minute in the median body | of the worst-fed kind | bodies that eat every kind at half the pace it is needed | mean need | share of left eyes that
turn left, of right eyes that turn right, of needs that go forward, of eyes that go backward, when the nest ends | and at the end of life (0.5 is chance)"""
import sys

import numpy as np

DRAWS, MOTORS, DT, ROOM, NEAR, NOISE = 48, 4, .05, 4., .25, .15
relu = lambda a: np.maximum(0, a)
ARMS = {"whole": "need hushed by the sight of its thing, and it opens its own eyes",
        "ungated": "the same, but the eyes are open to every thing all the time",
        "untilfed": "need that only eating hushes",
        "noneed": "eyes only",
        "wrong": "need hushed by the sight of another life's thing",
        "rivals": "whole, and the needs hold each other back: one at a time speaks and opens its eyes",
        "rivals_ungated": "needs hold each other back, but every eye is open all the time",
        "shared": "the loudest need chooses what one shared pair of eyes looks at",
        "shared_deaf": "one shared pair of eyes that looks at a thing chosen by chance",
        "cut": "whole, and the eyes learn but do not reach the motors",
        "unborn": "whole, and the cord never learns"}


def live(arm, kinds, seed, nest="front", nest_min=10, awake_min=30, last=10, twitch_s=.2, jump_s=2., speed=(2., 1.), keep=300., floor=False, sees="place"):
    rng = np.random.default_rng(seed)
    b = rng.normal(size=(DRAWS, 2, MOTORS)) / np.sqrt(MOTORS) * np.array(speed)[:, None]       # rad/s and m/s at full effort
    if "wheels" in sees:                                                                          # the rover of F11: two wheels, each with a unit forward and one backward, unequal by a tenth
        b = np.array([[-1., 1], [.5, .5]])[None] * np.array(speed)[:, None] * rng.normal(1, 0 if "equal" in sees else .1, (DRAWS, 1, 2))
    b = np.concatenate([b, -b], 2)
    units, eyes = b.shape[2], 1 if "shared" in arm else kinds                                     # eyes: how many pairs, each with its cell of need
    cells = 3 * eyes
    at, head, thing = rng.uniform(0, ROOM, (DRAWS, 2)), rng.uniform(-np.pi, np.pi, DRAWS), rng.uniform(0, ROOM, (DRAWS, kinds, 2))
    need, w = rng.uniform(0, 1, (DRAWS, kinds)), np.zeros((DRAWS, units, cells))
    on, now, usual, mark, left, meals, hungry = np.zeros(DRAWS, int), np.zeros((DRAWS, cells)), np.zeros((DRAWS, cells)), np.zeros((DRAWS, units)), np.zeros((DRAWS, units)), np.zeros((DRAWS, kinds)), 0.
    luck, was, big, back = np.zeros(DRAWS, int), 0, 0, []
    steps, end, way = round(nest_min * 60 / DT), round((nest_min + awake_min) * 60 / DT), []

    def put(awake):
        """where a thing appears: anywhere in the room, or, in a front nest, before its face"""
        if awake or nest == "round":
            return rng.uniform(0, ROOM, thing.shape)
        a, d = head[:, None] + rng.normal(0, .8, need.shape), rng.uniform(.4, 2, need.shape)
        return at[:, None] + d[..., None] * np.stack([np.cos(a), np.sin(a)], -1)
    for s in range(end):
        awake = s >= steps
        if s == steps:
            out = ((thing < 0) | (thing > ROOM)).any(2).mean()                                    # the front nest may leave things behind a wall, where nobody can eat them
            thing = put(True)
        if s in (steps, end - 1):                  # what does each cell ask of the body?
            p = b @ relu(w)
            c = relu(w)[:, :, :2 * eyes].sum(2)
            back.append(c[b[:, 1] < 0].sum() / c.sum())                                           # of the eyes' contact, how much sits on units that go backward (F11 measures it)
            way.append([np.mean(p[:, 0, :eyes] > 0), np.mean(p[:, 0, eyes:2 * eyes] < 0), np.mean(p[:, 1, 2 * eyes:] > 0), np.mean(p[:, 1, :2 * eyes] < 0)])
        to = thing - at[:, None]
        far = np.linalg.norm(to, axis=2)
        side = (np.arctan2(to[..., 1], to[..., 0]) - head[:, None] + np.pi) % (2 * np.pi) - np.pi
        seen = np.exp(-far / 1.5) * relu(np.cos(side))
        if arm == "wrong":
            seen = np.roll(seen, 1, 0)
        voice = need
        if "rivals" in arm or "shared" in arm:                                                                       # stands for cells that inhibit each other: the loudest stays until another beats it
            on = np.argmax(need + .15 * (np.arange(kinds) == on[:, None]), 1)
            if arm == "shared_deaf":
                on = luck = np.where(rng.random(DRAWS) < DT / 10, rng.integers(0, kinds, DRAWS), luck)
            voice = need * (np.arange(kinds) == on[:, None])
        gate = 1 if "ungated" in arm or arm == "noneed" else voice
        slip, was = (side - was + np.pi) % (2 * np.pi) - np.pi if s else 0 * side, side              # how the image moved in this step
        slip = np.where(np.abs(slip) < .5, slip / DT, 0)                                          # a thing that changes place is not seen moving
        size = .25 / np.maximum(far, .25) * (np.cos(side) > 0)                                    # half the angle a thing fills, when it is ahead
        grow, big = (size - big) / DT if s else 0 * size, size
        grow = np.where(np.abs(grow) < 5, grow, 0) * ("grow" in sees)                             # a thing that comes near spreads over both eyes, front to back
        if "calm" in sees:                                                                        # what holds back the cells that see growth: the need, or how near its goal is
            grow = grow * relu(1 - (need if "calm_need" in sees else 1.5 * seen))
        if "motion" in sees:                                                                      # front to back in each eye: away to the left in the left, to the right in the right
            eye = relu(slip * (side > 0) + grow) * gate, relu(-slip * (side < 0) + grow) * gate
        else:
            eye = relu(np.sin(side)) * gate, relu(-np.sin(side)) * gate
        want = voice * (0 if arm == "noneed" else 1 if arm == "untilfed" else relu(1 - 1.5 * seen))
        if "shared" in arm:
            eye, want = [e.sum(1, keepdims=True) for e in eye], want.sum(1, keepdims=True)
        rate = relu(np.concatenate([*eye, want], 1) + rng.normal(0, NOISE, (DRAWS, cells)))
        now += (rate - now) * DT / .1
        left = np.where((left <= 0) & (rng.random((DRAWS, units)) < DT / 4), twitch_s, left - DT)
        if "still" in sees and s >= end - last * 60 / DT:                                         # as in the exam of F11: no twitching while it is watched
            left = 0 * left
        twitch = (left > 0) * 1.
        if arm != "unborn":
            w += -2 * DT * mark[..., None] * (now - usual)[:, None]
            w *= 1 - DT / keep
            if floor:                                                                             # a lost contact keeps no debt
                w = relu(w)
        elif s == 0:
            w = rng.exponential(.4, w.shape)
        usual += (now - usual) * DT / (4 * twitch_s)
        mark += (twitch - mark) * DT / twitch_s
        c = 3 * relu(w) / np.maximum(1e-9, relu(w).sum(1, keepdims=True))      # a cell shares one budget among its motors
        if arm == "cut":
            c = c * (np.arange(cells) >= 2 * eyes)
        u = (c @ now[..., None])[..., 0] * awake
        u = relu(u - np.roll(u, units // 2, 1))                                                       # a unit holds back its opposite
        u = u / np.maximum(1, u.max(1, keepdims=True)) + twitch
        turn, go = (b @ u[..., None])[..., 0].T
        head = head + DT * turn
        at = np.clip(at + DT * go[:, None] * np.stack([np.cos(head), np.sin(head)], 1), 0, ROOM)
        ate = far < NEAR
        need = np.where(ate, 0, np.minimum(1, need + DT / 60 / kinds))
        move = ate | ((not awake) & (rng.random((DRAWS, kinds)) < DT / jump_s))
        thing = np.where(move[..., None], put(awake), thing)
        if s >= end - last * 60 / DT:
            meals += ate / last
            hungry = hungry + need.mean(1) * DT / last / 60
    return meals, hungry, way, (out, *back)


if __name__ == "__main__":
    kinds, seed, nest = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    for arm in sys.argv[4:] or ARMS:
        m, h, way, out = live(arm, kinds, seed, nest.split("_")[0], floor="floor" in nest, sees=nest)
        print(f"{kinds} {seed} {nest} | {ARMS[arm]} | {np.median(m.mean(1)):.2f} | {np.median(m.min(1)):.2f} | {np.mean(m.min(1) >= .5 / kinds):.2f} | {np.median(h):.2f} | " + " | ".join(" ".join(f"{v:.2f}" for v in t) for t in way) + f" | out of reach when the nest ended {out[0]:.2f} | of the eyes' contact, on units that go back {out[1]:.2f}, at the end {out[2]:.2f}", flush=True)
