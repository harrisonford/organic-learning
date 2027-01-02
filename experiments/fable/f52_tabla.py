"""F52 · The table: cords raised with the eye at twice and at half its strength (and the cords of F22, raised with the usual eye).

python -m experiments.fable.f52_tabla [f52|f53|f54|f56]
"""
import json

import numpy as np

from experiments.lazo.world import STEP

from .f19 import AHEAD, OUT
from .f26 import SKIP, TURNS

SEEDS = range(91, 98)


def by_way(name):
    """Share of the time with the ball ahead, by the way the ball goes (left, right), for each seed of a follow run."""
    rows = {}
    for p in sorted((OUT / name).glob("*.json")):
        j, z = json.loads(p.read_text()), np.load(p.with_suffix(".npz"))
        rng = np.random.default_rng(8000 + j["seed"])
        rng.uniform(-180, 180)
        i = np.arange(len(z["bear"])) + round(SKIP / STEP)
        left = rng.choice([-1, 1]) * (-1) ** (i * STEP // TURNS) > 0
        ok = np.abs(z["bear"]) < AHEAD
        rows[j["seed"]] = (ok[left].mean(), ok[~left].mean())
    return rows


def meals(name, see):
    out = {}
    for p in (OUT / name).glob("*.json"):
        j = json.loads(p.read_text())
        if j["see"] == see and j["world"] == 1:
            out[j["seed"]] = j["hunt"]["meals"]
    return out


def row(d, fmt, seeds=SEEDS):
    return " · ".join(fmt(d[s]) if s in d else "-" for s in seeds)


def show(lives, follows, hunts, seeds=SEEDS):
    print("seeds", seeds[0], "to", seeds[-1])
    for name in lives:
        life = {}
        for s in seeds:
            q = OUT / name / f"azucar_libre_{s}.json"
            if q.exists():
                life[s] = json.loads(q.read_text())
        print(f"{name:13s} raised: hunger's push {row(life, lambda j: format(j['push']['net'], '+.2f'), seeds)} | contact per unit, mean {row(life, lambda j: format(np.mean(j['contact']), '.0f'), seeds)} | meals in its own hunt {row(life, lambda j: str(j['hunt']['meals']), seeds)}")
    print("sated, ball ahead going left | right, and cords with both >= 0.70")
    for name in follows:
        r = {k: v for k, v in by_way(f"f49_{name}").items() if k in seeds}      # only the seeds asked for: a folder can hold two sets
        if r:
            print(f"  {name:19s} {row(r, lambda x: format(x[0], '.2f'), seeds)} | {row(r, lambda x: format(x[1], '.2f'), seeds)} | {sum(min(x) >= .7 for x in r.values())} of {len(r)}")
    print("meals hunting in new places")
    for name, see in hunts:
        m = {k: v for k, v in meals(name, see).items() if k in seeds}
        if m:
            print(f"  {name:18s} eye x{see:g}: {row(m, str, seeds)} | total {sum(m.values())} of {len(m)} cords")


if __name__ == "__main__":
    import sys
    which = sys.argv[1] if len(sys.argv) > 1 else "f52"
    if which == "f52":
        show(("f22", "f52_doble", "f52_mitad"), ("f52_doble_suyo", "f52_doble_cruce", "f52_mitad_suyo", "f52_mitad_cruce", "f52_mitad_doble"),
             (("f52_doble_caza", 2.), ("f52_doble_caza", 1.), ("f52_mitad_caza", .5), ("f52_mitad_caza", 1.), ("f52_mitad_caza", 2.)))
    elif which == "f53":
        show(("f22", "f52_mitad", "f53_ciego_ve", "f53_ve_ciego"), ("f53_ciego_ve_doble", "f53_ve_ciego_doble"),
             (("f53_ciego_ve_caza", 1.), ("f53_ciego_ve_caza", 2.), ("f53_ve_ciego_caza", 1.), ("f53_ve_ciego_caza", 2.)))
    elif which == "f56":
        show(("f54_uno", "f54_mitad", "f53_ciego_ve", "f53_ve_ciego"), ("f53_ciego_ve_doble", "f53_ve_ciego_doble"),
             (("f54_uno_caza", 1.), ("f54_mitad_caza", 1.), ("f53_ciego_ve_caza", 1.), ("f53_ciego_ve_caza", 2.), ("f53_ve_ciego_caza", 1.), ("f53_ve_ciego_caza", 2.)), range(101, 108))
    else:
        show(("f54_mitad", "f54_uno", "f54_doble"), ("f54_mitad_doble", "f54_uno_doble", "f54_doble_doble"),
             (("f54_mitad_caza", 1.), ("f54_uno_caza", 1.), ("f54_doble_caza", 1.), ("f54_mitad_caza", 2.), ("f54_uno_caza", 2.), ("f54_doble_caza", 2.)), range(101, 108))
