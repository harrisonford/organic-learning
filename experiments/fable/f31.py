"""F31 · A room with things in it. Every robot of this line lived and hunted in an empty grey room: a flat grey sky, a plain grey floor
and the prey. Here saved cords hunt (f19_caza.hunt, untouched) in rooms with something else to see.

  room=0   the grey room
  room=1   a tiled floor, mild: squares of 0.25 m (about the robot's own length), grey .85 and .70
  room=2   a tiled floor, strong: .85 and .40
  room=3   twelve still posts as dark as the prey (12 cm wide, 60 cm tall) at places drawn by lot within 3 m; seen, not touched
  room=4   the strong floor and the posts

python -m experiments.fable.f31 foto                                       what the three cameras see in each room (out/fable/f31/*.png)
python -m experiments.fable.f31 vista                                      saves where each cell of the given eye looks (needs the fly's map once)
python -m experiments.fable.f31 ojo                                        bench, no brain: what the given eye fires in each room, the robot moved by programme
python -m experiments.fable.f31 ojo2                                       the same with the prey standing still in the room (in ojo it is carried along, so a motion eye cannot see it)
python -m experiments.fable.f31 NAME SOURCE "ARM BODY SEEDS room=2 [options of f19_caza]" ...     hunts in out/fable/f19/NAME
python -m experiments.fable.f19_caza tabla NAME
"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from experiments.lazo.world import STEP, Motion

from . import auto, cuerpo

FLOOR = '<geom type="plane" size="20 20 .1" rgba=".85 .85 .85 1"/>'
PREY = '<body name="prey" mocap="true"'
TILES = {1: .70, 2: .40, 4: .40}
POSTS, WITHIN, CLEAR = 12, 3., .6                 # posts, m to each side of the start, m around the start with none
ROOMS = dict(gris=0, piso=1, piso2=2, postes=3, todo=4)
VISTA, OUT = Path("out/fable/sentidos/lc10a_vista.npz"), Path("out/fable/f31")


def posts():
    rng, at = np.random.default_rng(31), []
    while len(at) < POSTS:
        p = rng.uniform(-WITHIN, WITHIN, 2)
        if np.hypot(*p) > CLEAR:
            at.append(p)
    return "".join(f'<geom type="cylinder" size=".06 .3" pos="{x:.2f} {y:.2f} .3" rgba=".03 .03 .03 1" contype="0" conaffinity="0"/>' for x, y in at)


def furnish(x, room):
    assert FLOOR in x and PREY in x and "</asset>" in x
    if room in TILES:
        d = TILES[room]
        x = x.replace("</asset>", f'<texture name="tiles" type="2d" builtin="checker" rgb1=".85 .85 .85" rgb2="{d} {d} {d}" width="64" height="64"/>'
                                  '<material name="tiles" texture="tiles" texrepeat="80 80"/></asset>').replace(FLOOR, FLOOR.replace('rgba=".85 .85 .85 1"', 'material="tiles"'))
    if room in (3, 4):
        x = x.replace(PREY, posts() + PREY)
    return x


def enter(room):
    """from here on, every body built in this process stands in this room"""
    if room:
        one, two = cuerpo.build, auto.build
        cuerpo.build, auto.build = (lambda kind: furnish(one(kind), room)), (lambda: furnish(two(), room))


def hunt(job):
    from . import f19_caza
    enter(int(job.get("room", 0)))
    return f19_caza.hunt(job)


def photo():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, room in ROOMS.items():
        with mp.get_context("fork").Pool(1) as pool:            # a room lasts as long as its process
            pool.apply(shot, (name, room))


def shot(name, room):
    from PIL import Image
    enter(room)
    b = cuerpo.Body("libre")
    b.d.mocap_pos[0] = [.8 * np.cos(np.radians(30)), .8 * np.sin(np.radians(30)), .17]
    b.mj.mj_forward(b.model, b.d)
    im = []
    for c in ("c0", "c1", "c2"):
        b.eye.update_scene(b.d, camera=c)
        im.append(b.eye.render().copy())
    Image.fromarray(np.hstack(im)).resize((3 * 360, 240), Image.NEAREST).save(OUT / f"{name}.png")
    lum = b.look()
    print(f"{name:7s} mean luminance {lum.mean():.2f}, darkest {lum.min():.2f}, by row from the lowest " + " ".join(f"{v:.2f}" for v in lum.mean(1)), flush=True)


MOVES = dict(quieto=(0, 0, 0, 0), avanza=(.5, 0, .5, 0), gira=(0, .5, .5, 0))       # units: 0 left forward, 1 left back, 2 right forward, 3 right back


def eye_of(name, room):
    enter(room)
    z = np.load(VISTA)
    for prey in (False, True):
        row = []
        for move, u in MOVES.items():
            b, eye, fired = cuerpo.Body("libre"), Motion(z["az"], z["el"], z["left"]), []
            rover = b.model.body("rover").id
            for i in range(round(6 / STEP)):
                pos, head = b.d.xpos[rover][:2], np.radians(b.gaze())
                # the prey of the bench keeps 0.8 m away and 30 deg to the left of the heading, as if carried; with no prey it is put under the floor
                b.d.mocap_pos[0] = [pos[0] + .8 * np.cos(head + np.radians(30)), pos[1] + .8 * np.sin(head + np.radians(30)), .17 if prey else -5.]
                r = eye(b.look())
                if i * STEP >= 1:
                    fired.append((r[z["left"]].mean(), r[~z["left"]].mean()))
                b.act(np.array(u, float))
            l, r = np.mean(fired, 0) * 100
            row.append(f"{move} {l:5.1f} {r:5.1f}")
        print(f"{name:7s} {'prey 30 deg left' if prey else 'no prey':16s} | " + " | ".join(row), flush=True)


def eye_fixed(name, room):
    """as eye_of, with the prey standing still in the room, 0.8 m away and 30 deg to the left of where the robot starts: half a second still,
    then a second and a half moving, which is what is read"""
    enter(room)
    z = np.load(VISTA)
    for prey in (False, True):
        row = []
        for move, u in MOVES.items():
            b, eye, fired = cuerpo.Body("libre"), Motion(z["az"], z["el"], z["left"]), []
            b.d.mocap_pos[0] = [.8 * np.cos(np.radians(30)), .8 * np.sin(np.radians(30)), .17 if prey else -5.]
            for i in range(round(2 / STEP)):
                r = eye(b.look())
                if i * STEP >= .5:
                    fired.append((r[z["left"]].mean(), r[~z["left"]].mean()))
                b.act(np.array(u if i * STEP >= .5 else MOVES["quieto"], float))
            l, r = np.mean(fired, 0) * 100
            row.append(f"{move} {l:5.1f} {r:5.1f}")
        print(f"{name:7s} {'prey 30 deg left' if prey else 'no prey':16s} | " + " | ".join(row), flush=True)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    if sys.argv[1] == "foto":
        photo()
    elif sys.argv[1] == "vista":
        from experiments.lazo.brain import Fly
        from experiments.lazo.retina import views
        f = Fly()                                              # as l02.ready, without building the brain
        az, el, _ = views(f, f.graph())
        lc = f.pick("LC10a")
        lc = lc[~np.isnan(az[lc])]
        np.savez_compressed(VISTA, az=az[lc], el=el[lc], left=f.side[lc] == "left", lc=lc)
        print(len(lc), "cells")
    elif sys.argv[1] == "ojo2":
        print("the prey stands still in the room. Mean Hz asked of the eye's cells, left eye and right eye, over a second and a half of movement")
        for name, room in ROOMS.items():
            with mp.get_context("fork").Pool(1) as pool:
                pool.apply(eye_fixed, (name, room))
    elif sys.argv[1] == "ojo":
        print("mean Hz asked of the eye's cells, left eye and right eye, from second 1 to 6 (100 Hz is the most)")
        for name, room in ROOMS.items():
            with mp.get_context("fork").Pool(1) as pool:
                pool.apply(eye_of, (name, room))
    else:
        from . import f19_caza
        t, name, source, jobs = time.time(), sys.argv[1], sys.argv[2], []
        for spec in sys.argv[3:]:
            arm, bod, seeds, *rest = spec.split()
            jobs += [{"name": name, "from": source, "arm": arm, "body": bod, "seed": int(s)} | {k: float(v) for k, v in (x.split("=") for x in rest)} for s in seeds.split(",")]
        f19_caza.ready([0])
        with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
            for r in pool.imap(hunt, jobs, chunksize=1):
                f19_caza.show(r)
        print(round(time.time() - t), "s")
