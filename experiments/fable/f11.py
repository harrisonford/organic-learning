"""F11 · The free body: the cord of F03 in the rover that can also travel. Nobody sets how much it advances.

Until here every body turned on the spot. Here the rover is free on the floor (`libre`): each wheel has its two motor units, and the twitch
of one unit both turns the robot and moves it. So the dot is a thing in the world and not a direction:
  nest    it stays still, DIST from where the robot was when it appeared, and appears somewhere else every few seconds. Only twitches move the robot
  exam    the five paths of F01, around the point where the robot starts. If the robot walks away, the dot does not come along
  comes   the dot starts FAR ahead of the robot and comes to NEAR at SPEED, then waits
  goes    the dot starts NEAR ahead and goes to FAR, then waits
  stays   the dot waits NEAR ahead, as long as the other two last
  past    (F12) the first three paths of the exam again, with a second dot just like the first that never moves, AWAY from where the robot
          starts. Every turn the robot makes moves the image of that still dot, so a reflex that cancels motion should hold on to it
  two     (F12) the same three paths with a second dot that goes its own way, at the same distance: two things to follow and one gaze
Read from the robot: where the dot is from its gaze, how far it is, and how much the robot went forward or back.

Arms:  sueno  the cord of F03, limit and all: `minutes` of nest, then the exams with nothing learning and nothing twitching
       mano   the interface written by hand, which turns on the spot, for reference
brain=0 is the control of the plasticity line (PR 39), with any arm: there is no brain, and the cord hears the 234 cells of the eye (LC10a), each
firing at random at the rate the eye gives it. If that cord does the same, the result speaks of the cord and the eye and not of the connectome.

cord=NAME takes the cord a life of the same arm, body and seed left in out/fable/f11/NAME, with no nest: only the exams are run again.
do=exam,probes,past,two says which exams are run (all by default); the result is added to what the life already has in NAME.
eyes=2 adds the second given eye, one that sees growth (crece.Loom, on the LPLC2 cells); near=1 puts the nest's dot at .3 m half of the times (F15).
do=luz is Wu et al. 2016 on the robot: the cells of one visual type and one side fire by programme for a second (a bench control).

python -m experiments.fable.f11 NAME "ARM BODY SEEDS [minutes=10 eta=.5 room=2 brain=0 cord=NAME]" ...     results in out/fable/f11/NAME
"""
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from experiments.lazo import l02
from experiments.lazo.world import STEP, Motion, wrap

from . import cuerpo
from .cordon import ROOM
from .crece import Loom
from .f01 import BODY, EXAM, G, body, hand, ready
from .f03 import Shared, still
from .f06 import own          # f06 also adds the body `flojo`
from .f10 import order
from .tacto import CELLS, RATE, Pen

OUT = Path("out/fable/f11")
BODY.update(libre_inv=dict(kind="libre", strength=(-1., -1.)),           # free on the floor, both wheels answer the other way (F16b)
            libre_debil=dict(kind="libre", strength=(.3, 1.)))            # free on the floor, the left wheel at three tenths


class Eye:
    """in the place of the brain (after sin_cerebro.py of PR 39): the cells told to fire do so at random, one spike at most every 2.2 ms, and no
    other cell exists"""
    def __init__(self, n, seed):
        self.n, self.rng = n, np.random.default_rng(seed)

    def rest(self):
        pass

    def run(self, ms, cells=(), hz=(), **_):
        n = np.zeros(self.n, "i4")
        n[cells] = self.rng.binomial(round(ms / 2.2), np.minimum(1, np.asarray(hz) * 2.2e-3))
        return n

DIST, FAR, NEAR, SPEED, WAIT = .55, 1.2, .3, .3, 5.          # m, m, m, m/s, s. DIST is where the dot has been since F01
AWAY, ASIDE = .8, 60.                                        # m and deg: the still dot of `past` is farther than the moving one, and starts this far to its left
DOT = '<body name="prey" mocap="true" pos="1 0 .17"><geom name="prey" type="sphere" size=".12" rgba=".03 .03 .03 1" contype="0" conaffinity="0"/></body>'


class Two(cuerpo.Body):
    """the same body in a world with a second dot, equal to the first"""
    def __init__(self, *a, **k):
        one = cuerpo.build
        assert DOT in one("eje")
        cuerpo.build = lambda kind: one(kind).replace(DOT, DOT + DOT.replace('"prey"', '"still"').replace('pos="1 0 .17"', 'pos="1 1 .17"'))
        try:
            super().__init__(*a, **k)
        finally:
            cuerpo.build = one


def circle(path, dist=DIST):
    a, d = np.radians(path), np.broadcast_to(dist, len(path))
    return np.c_[d * np.cos(a), d * np.sin(a)]


def nearby(path, seed):
    """m for every step of a nest: each time the dot changes place it lands at DIST or at NEAR, half and half"""
    new = np.r_[True, np.diff(path) != 0]
    return np.random.default_rng(seed).choice([DIST, NEAR], new.sum())[np.cumsum(new) - 1]


def line(start, end):
    """the dot on the line ahead of the robot: from `start` to `end` m at SPEED, then it waits"""
    x = np.r_[np.linspace(start, end, round(abs(end - start) / SPEED / STEP)), np.full(round(WAIT / STEP), end)]
    return np.c_[x, np.zeros(len(x))]


def live(brain, b, cord, dots, learn, twitch, arm="sueno", drive=True, anchor=False, still=None, lit=None, hide=False):
    """one stretch of life with the dot at `dots` on the floor, m, step by step. anchor: each new place of the dot is counted from where the
    robot is at that moment (the nest). Returns, per step: error (deg, where the dot is minus the gaze), commands, gaze, distance to the dot
    and where the robot is. lit = (cells, Hz, first step, last step): cells that fire by programme, a bench control. hide: the dot is under
    the floor."""
    f, lc, dn, lo = G["fly"], G["lc"], G["dn"], G.get("lo")
    eye, rate, rover, base = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), np.zeros(2), b.model.body("rover").id, np.zeros(2)
    grows = None if lo is None else Loom(G["az"][lo], G["el"][lo], f.side[lo] == "left")      # the second given eye (F15)
    feel, pen = G.get("feel"), hasattr(b, "touch")                                            # the touch at the front, in a pen (F16)
    err, cmd, gaze, dist, pos = [], [], [], [], []
    still = None if still is None else np.broadcast_to(still, (len(dots), 2))      # a second dot: one place, or a place for every step
    for i, p in enumerate(dots):
        if still is not None:
            b.d.mocap_pos[1] = [still[i, 0], still[i, 1], .17]
        if anchor and (i == 0 or (p != dots[i - 1]).any()):
            base = b.d.xpos[rover][:2].copy()
        dot = base + p
        b.d.mocap_pos[0] = [dot[0], dot[1], -5. if hide else .17]
        lum = b.look()
        cells, hz = lc, eye(lum) * 100.
        if grows is not None:
            cells, hz = np.r_[cells, lo], np.r_[hz, grows(lum) * 100.]
        if lit is not None and lit[2] <= i < lit[3]:
            cells, hz = np.r_[cells, lit[0]], np.r_[hz, np.full(len(lit[0]), lit[1])]
        if pen:
            at = b.touch()
            if feel is not None:
                cells, hz = np.r_[cells, feel], np.r_[hz, np.full(len(feel), RATE * at)]
        n = brain.run(STEP * 1e3, cells, hz)
        c = b.hand(hand(n, rate)) if arm == "mano" else b.act(cord.step(n[dn], learn, twitch, None, drive))
        here = b.d.xpos[rover][:2].copy()
        gaze.append(b.gaze())
        err.append(wrap(np.degrees(np.arctan2(dot[1] - here[1], dot[0] - here[0])) - gaze[-1]))
        dist.append(np.hypot(*(dot - here)))
        pos.append(here)
        cmd.append(c)
    return np.array(err, "f4"), np.array(cmd, "f4"), np.array(gaze), np.array(dist), np.array(pos)


def moved(gaze, pos):
    """m the robot went along its own gaze, step by step (+ forward)"""
    d, a = np.diff(pos, axis=0), np.radians(gaze[1:])
    return d[:, 0] * np.cos(a) + d[:, 1] * np.sin(a)


def read(err, cmd, gaze, dist, pos, b, skip=50):
    e, fwd, turn = np.abs(err[skip:]), moved(gaze, pos), np.abs(np.diff(gaze[skip:]))
    return dict(ahead=float((e < 30).mean()), front=float((e < 60).mean()), err=float(np.median(e)), effort=float(np.abs(cmd / b.top).mean()),
                turned=float(turn.sum() / (len(gaze) - skip) / STEP), forward=float(fwd.sum()), walked=float(np.abs(fwd).sum()),
                away=float(np.hypot(*(pos[-1] - pos[0]))), dist=float(np.median(dist[skip:])), dist_end=float(dist[-50:].mean()))


def fresh(brain, cord):
    brain.rest()
    if cord is not None:
        cord.now[:], cord.usual[:], cord.mark[:], cord.left[:] = 0, 0, 0, 0


LIT = ("LC10a", "LC10d", "LPLC2", "LC6", "LC16", "LC15", "LC22", "LC12", "LC4", "LPLC1", "LC9", "LC11", "LC21", "LC25", "LC17")
SHOWN = ("LC10a", "LPLC2", "LC16", "LC11")                   # these also with the dot in front


def light(brain, name, cord, arm, hz=100., lead=.2, on=1., after=1.):
    """Wu et al. 2016 on the robot: all the cells of one visual type on one side (or on both) fire by programme for a second. First with no
    dot to see, then with the dot still in front. Turn: deg the gaze moved during the light, + = left. Bench control, not conduct."""
    f, out = G["fly"], {}
    for dot in (False, True):
        for t in (SHOWN if dot else LIT):
            for side in (("left", "right") if dot else ("left", "right", "both")):
                fresh(brain, cord)
                b, a = body(name), round((1. if dot else lead) / STEP)
                z = a + round(on / STEP)
                cells = np.flatnonzero((f.type == t) & (np.isin(f.side, ("left", "right")) if side == "both" else f.side == side))
                err, cmd, gaze, dist, pos = live(brain, b, cord, np.tile([DIST, 0.], (z + round(after / STEP), 1)), False, False, arm=arm,
                                                 lit=(cells, hz, a, z), hide=not dot)
                g = np.degrees(np.unwrap(np.radians(gaze)))
                out[f"{t} {side}{' dot' if dot else ''}"] = dict(turn=round(float(g[z - 1] - g[a - 1]), 1), after=round(float(g[-1] - g[a - 1]), 1),
                                                                 forward=round(float(moved(gaze[a - 1:z], pos[a - 1:z]).sum()), 3),
                                                                 err_before=round(float(abs(err[a - 1])), 1), err_end=round(float(abs(err[-1])), 1))
    return out


def exam(brain, name, cord, arm, paths=EXAM):
    out = []
    for seed, speed in paths:
        fresh(brain, cord)
        b = body(name)
        out.append(dict(path=seed, speed=speed) | read(*live(brain, b, cord, circle(l02.path(seed, 20, speed)), False, False, arm=arm), b))
    return out


def probes(brain, name, cord, arm):
    out = {}
    for kind, dots in (("comes", line(FAR, NEAR)), ("goes", line(NEAR, FAR)), ("stays", line(NEAR, NEAR)[:len(line(FAR, NEAR))])):
        fresh(brain, cord)
        b = body(name)
        r = live(brain, b, cord, dots, False, False, arm=arm)
        out[kind] = read(*r, b, skip=0) | dict(forward_by_second=[round(float(x), 3) for x in np.add.reduceat(moved(r[2], r[4]), np.arange(0, len(dots) - 1, 50))])
    return out


def wall(brain, cord, name="libre", free=3., most=2.):
    """a bench control pushes the robot ahead until its front is at the pen's wall (both wheels at the same speed ahead, by programme, whatever
    way and however hard each one answers); from then
    it is left to itself, awake, for `free` s. From three headings, with no dot. back: m the front ends farther from the wall than when it
    touched. touching: share of the last half second with the front at the wall."""
    f, lc, dn, feel, out = G["fly"], G["lc"], G["dn"], G.get("feel"), []
    for turn in (0., 120., 240.):
        fresh(brain, cord)
        b = Pen(**({"kind": name} | BODY[name]), turn=turn)
        b.d.mocap_pos[0] = [0, 0, -5.]
        push = np.zeros(b.units)
        push[2 * np.arange(len(b.strength)) + (b.strength < 0)] = .5 * np.abs(b.strength).min() / np.abs(b.strength)
        eye, t0, gaps = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), None, []
        for i in range(round((most + free) / STEP)):
            at = b.touch()
            cells, hz = lc, eye(b.look()) * 100.
            if feel is not None:
                cells, hz = np.r_[cells, feel], np.r_[hz, np.full(len(feel), RATE * at)]
            u = cord.step(brain.run(STEP * 1e3, cells, hz)[dn], False, False, None, True)
            if t0 is None and at:
                t0 = i
            if t0 is None:
                b.act(push)
                continue
            gaps.append(b.gap())
            b.act(u)
            if i - t0 >= round(free / STEP):
                break
        out.append(dict(turn=turn, reached=t0 is not None, back=round(float(gaps[-1] - gaps[0]), 3) if gaps else None, most=round(float(max(gaps) - gaps[0]), 3) if gaps else None,
                        touching=round(float(np.mean(b.felt[-25:])), 2)))
    return out


def past(brain, name, cord, arm, paths=EXAM[:3]):
    out = []
    for seed, speed in paths:
        fresh(brain, cord)
        b, path = Two(**({"kind": name} | BODY[name])), l02.path(seed, 20, speed)
        at = circle(path[:1] + ASIDE, AWAY)[0]
        r = live(brain, b, cord, circle(path), False, False, arm=arm, still=at)
        gaze, pos = r[2], r[4]
        e = np.abs(wrap(np.degrees(np.arctan2(at[1] - pos[:, 1], at[0] - pos[:, 0])) - gaze))[50:]
        out.append(dict(path=seed, speed=speed, on_still=float((e < 30).mean())) | read(*r, b))
    return out


def seen(at, gaze, pos):
    """deg, where a thing on the floor is from the gaze, step by step"""
    return wrap(np.degrees(np.arctan2(at[..., 1] - pos[:, 1], at[..., 0] - pos[:, 0])) - gaze)


def pair(a, b, near=60., skip=50):
    """two dots and one gaze, from where each dot is (deg from the gaze, per step): the share of the time with one of them within `near`, with the
    gaze between the two and neither within `near`, and how long the gaze stays with the same dot (s, time-weighted mean)"""
    a, b = np.asarray(a)[skip:], np.asarray(b)[skip:]
    which = np.where(np.minimum(np.abs(a), np.abs(b)) < near, np.where(np.abs(a) <= np.abs(b), 0, 1), -1)
    cut = np.flatnonzero(np.diff(which) != 0) + 1
    runs = [(which[i], k - i) for i, k in zip(np.r_[0, cut], np.r_[cut, len(which)])]
    held = np.array([n for w, n in runs if w >= 0], float)
    return dict(either=float((which >= 0).mean()), first=float((which == 0).mean()), second=float((which == 1).mean()),
                between=float(((which < 0) & (np.sign(a) != np.sign(b))).mean()), held=float((held ** 2).sum() / max(held.sum(), 1) * STEP))


def two(brain, name, cord, arm, paths=EXAM[:3]):
    out = []
    for seed, speed in paths:
        fresh(brain, cord)
        b, path, other = Two(**({"kind": name} | BODY[name])), l02.path(seed, 20, speed), circle(l02.path(seed + 50, 20, speed))
        r = live(brain, b, cord, circle(path), False, False, arm=arm, still=other)
        gaze, pos = r[2], r[4]
        wide, narrow = pair(r[0], seen(other, gaze, pos)), pair(r[0], seen(other, gaze, pos), 30.)
        out.append(dict(path=seed, speed=speed, turned=float(np.abs(np.diff(gaze[50:])).sum() / (len(gaze) - 50) / STEP)) | wide | {k + "30": v for k, v in narrow.items()})
    return out


def brief(rows):
    mean = lambda key, part: round(float(np.mean([r[key] for r in rows[part]])), 3)
    return {k: mean(k, slice(0, 3)) for k in ("front", "ahead", "err", "effort", "turned", "forward", "walked", "away", "dist", "dist_end")} | dict(
        slow=mean("front", slice(3, 4)), fast=mean("front", slice(4, 5)))


def life(job):
    j = dict(minutes=10., eta=.5, room=ROOM, brain=1, cord="", do="exam,probes,past,two", eyes=1, near=0, pen=0, touch=0, line=CELLS) | job
    seed, arm = j["seed"], j["arm"]
    if j["touch"]:                                               # the cells that carry the touch at the front (F16)
        G["feel"] = np.flatnonzero((G["fly"].type == j["line"]) & np.isin(G["fly"].side, ("left", "right")))
    if j["eyes"] == 2:                                           # each life is its own process: nothing else sees these
        lo = np.flatnonzero(G["fly"].type == "LPLC2")
        G["lo"] = lo[~np.isnan(G["az"][lo])]
    if not j["brain"]:
        G["dn"] = np.r_[G["lc"], G["lo"] if j["eyes"] == 2 else [], G["feel"] if j["touch"] else []].astype(int)
    dn, bd = G["dn"], body(j["body"])
    brain = own(G["net"][0], 3000 + seed) if j["brain"] else Eye(G["fly"].n, 3000 + seed)
    cord = None if arm == "mano" else Shared(len(dn), bd.units, G["sign"][dn], 3000 + seed, j["eta"], j["room"])
    (OUT / j["name"]).mkdir(parents=True, exist_ok=True)
    name = f"{arm}{'' if j['brain'] else '-ojo'}{'-2' if j['eyes'] == 2 else ''}{'-corral' if j['pen'] else ''}{'-tacto' if j['touch'] else ''}{'-' + j['line'] if j['touch'] and j['line'] != CELLS else ''}_{j['body']}_{seed}"
    if arm == "sueno" and j["cord"]:
        cord.s = np.load(OUT / j["cord"] / f"{name}.npz")["s"]
    elif arm == "sueno":
        path = still(5000 + seed, j["minutes"] * 60)
        nest = Pen(**({"kind": j["body"]} | BODY[j["body"]])) if j["pen"] else bd
        err, cmd, gaze, dist, pos = live(brain, nest, cord, circle(path, nearby(path, 7000 + seed) if j["near"] else DIST), True, True, drive=False, anchor=True)
        fwd = moved(gaze, pos)
        if j["pen"]:
            on = np.array(nest.felt)
            j["felt"] = dict(share=round(float(on.mean()), 3), begins=int((np.diff(on) > 0).sum()), turned=round(float(np.abs(wrap(np.diff(gaze))).sum() / len(gaze) / STEP), 1))
        j["nest"] = dict(walked=round(float(np.abs(fwd).sum()), 2), forward=round(float(fwd.sum()), 2), away=round(float(np.hypot(*(pos[-1] - pos[0]))), 2),
                         dist=[round(float(x), 2) for x in np.percentile(dist, [5, 50, 95])])
    if arm == "sueno":
        w = cord.w
        j["contact"], j["wired"] = [round(float(x), 2) for x in w.sum(1)], int((w.max(0) > .01).sum())
        j["one_sided"], j["both_ways"] = order(w) if bd.units == 4 else (None, None)
        j["back"] = round(float((w[1] + w[3]).sum() / max(w.sum(), 1e-12)), 3) if bd.units == 4 else None       # share on the units that pull a wheel back
        if bd.units == 4 and j["eyes"] == 2 and j["brain"]:        # the same share among the cells that fire when both sides of LPLC2 do (kept by the bench)
            r = np.load("out/fable/sentidos/ambos.npz")["rate"][0]
            j["back_grows"] = round(float((w[1] + w[3]) @ r / max(w.sum(0) @ r, 1e-12)), 3)
        if bd.units == 4 and (j["pen"] or j["touch"]):           # where the contact of the backward-walking cells lies, and of the touch cells if the cord hears them
            for key, m in (("mdn", G["fly"].type[dn] == "MDN"), ("feel", G["fly"].type[dn] == j["line"])):
                if m.any():
                    j[key] = dict(contact=round(float(w[:, m].sum()), 3), back=round(float((w[1] + w[3])[m].sum() / max(w[:, m].sum(), 1e-12)), 3),
                                  units=[round(float(x), 3) for x in w[:, m].sum(1)])
        np.savez_compressed(OUT / j["name"] / name, s=cord.s, dn=dn)
    old = OUT / j["name"] / f"{name}.json"
    if j["cord"] and old.exists():                               # exams added to a life that is already there
        j = json.loads(old.read_text()) | j
    do = j["do"].split(",")
    if "exam" in do:
        j["rows"] = exam(brain, j["body"], cord, arm)
        j["exam"] = brief(j["rows"])
    if "probes" in do:
        j["probe"] = probes(brain, j["body"], cord, arm)
    if "past" in do:
        j["past_rows"] = past(brain, j["body"], cord, arm)
        j["past"] = {k: round(float(np.mean([r[k] for r in j["past_rows"]])), 3) for k in ("front", "ahead", "err", "turned", "on_still", "away")}
    if "two" in do:
        j["two_rows"] = two(brain, j["body"], cord, arm)
        j["two"] = {k: round(float(np.mean([r[k] for r in j["two_rows"]])), 3) for k in j["two_rows"][0] if k not in ("path", "speed")}
    if "luz" in do:
        j["light"] = light(brain, j["body"], cord, arm)
    if "muro" in do and cord is not None:
        j["wall"] = wall(brain, cord, j["body"])
    old.write_text(json.dumps(j))
    return j


def parse(name, spec):
    arm, bod, seeds, *rest = spec.split()
    extra = {k: v if k in ("cord", "do", "line") else float(v) for k, v in (x.split("=") for x in rest)}
    return [dict(name=name, arm=arm, body=bod, seed=int(s)) | extra for s in seeds.split(",")]


def show(j):
    e, p, t = j.get("exam"), j.get("past"), j.get("two")
    print(f"{j['arm']:6s} {j['body']:7s} seed {j['seed']:3d}{'' if j['brain'] else ' NO BRAIN'}{' TWO EYES' if j.get('eyes') == 2 else ''}{' near nest' if j.get('near') else ''}" + (f" | nest: walked {j['nest']['walked']} m, ended {j['nest']['away']} m away, dot at {j['nest']['dist']} m"
          if "nest" in j else "") + (f" | contact {j['contact']}, one-sided {j['one_sided']}, on the units that pull back {j['back']}" + (f", among the cells that answer to growth {j['back_grows']}" if "back_grows" in j else "") if "contact" in j else "") +
          (f"\n      exam: front {e['front']:.2f}, ahead {e['ahead']:.2f}, error {e['err']:.0f} deg, effort {e['effort']:.2f}, turned {e['turned']:.0f} deg/s | went forward {e['forward']:+.2f} m of "
          f"{e['walked']:.2f} walked, ended {e['away']:.2f} m from the start, dot at {e['dist']:.2f} m (end {e['dist_end']:.2f}) | unseen speeds {e['slow']:.2f}, {e['fast']:.2f}" if e else "")
          + (f"\n      past a still dot: front {p['front']:.2f}, ahead {p['ahead']:.2f}, error {p['err']:.0f} deg, turned {p['turned']:.0f} deg/s, still dot within 30 deg {p['on_still']:.2f} of the time" if p else "")
          + (f"\n      two dots: one of them within 60 deg {t['either']:.2f} of the time (the first {t['first']:.2f}, the second {t['second']:.2f}), between the two with neither {t['between']:.2f}, "
             f"stays with the same one {t['held']:.1f} s | within 30 deg: {t['either30']:.2f}, stays {t['held30']:.1f} s | turned {t['turned']:.0f} deg/s" if t else "")
          + "".join(f"\n      the dot {k}: went forward {v['forward']:+.2f} m, dot ends at {v['dist_end']:.2f} m, error {v['err']:.0f} deg, second by second {v['forward_by_second']}"
                    for k, v in j.get("probe", {}).items()), flush=True)
    if "felt" in j:
        print(f"      in the pen{' WITH TOUCH' if j.get('touch') else ''}: front at the wall {j['felt']['share']:.2f} of the nest, begins {j['felt']['begins']} times, turned {j['felt']['turned']:.0f} deg/s"
              + "".join(f" | {k}: contact {j[k]['contact']}, on the units that pull back {j[k]['back']}, by unit {j[k]['units']}" for k in ("mdn", "feel") if k in j), flush=True)
    if "wall" in j:
        print("      pushed to the wall, then left to itself 3 s: " + "; ".join(f"went back {r['back'] * 100:+.1f} cm (at most {r['most'] * 100:+.1f}), touching at the end {r['touching']:.1f}" if r["reached"] else "never reached"
                                                                       for r in j["wall"]), flush=True)
    lt = j.get("light")
    if lt:
        print("      lit for 1 s at 100 Hz, no dot | gaze turned towards the lit side, deg: mean of the two sides (left lit, right lit) | both sides lit: turn, m forward")
        for t in LIT:
            if f"{t} left" not in lt:
                continue
            le, ri, bo = lt[f"{t} left"], lt[f"{t} right"], lt[f"{t} both"]
            print(f"      {t:6s} {(le['turn'] - ri['turn']) / 2:+7.1f} ({le['turn']:+.1f}, {-ri['turn']:+.1f}) | {bo['turn']:+.1f} deg, {bo['forward']:+.3f} m")
        print("      with the dot still in front | towards the lit side (left, right) | error to the dot before the light and a second after it, deg")
        for t in SHOWN:
            le, ri = lt[f"{t} left dot"], lt[f"{t} right dot"]
            print(f"      {t:6s} {(le['turn'] - ri['turn']) / 2:+7.1f} ({le['turn']:+.1f}, {-ri['turn']:+.1f}) | before {le['err_before']:.0f} and {ri['err_before']:.0f}, after {le['err_end']:.0f} and {ri['err_end']:.0f}", flush=True)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name = time.time(), sys.argv[1]
    jobs = [j for spec in sys.argv[2:] for j in parse(name, spec)]
    ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(life, jobs, chunksize=1):
            show(r)
    print(round(time.time() - t), "s")
