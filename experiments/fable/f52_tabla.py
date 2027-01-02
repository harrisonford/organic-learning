"""F52 · The table: cords raised with the eye at twice and at half its strength (and the cords of F22, raised with the usual eye).

python -m experiments.fable.f52_tabla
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


def row(d, fmt):
    return " · ".join(fmt(d[s]) if s in d else "-" for s in SEEDS)


if __name__ == "__main__":
    print("seeds 91 to 97")
    for name in ("f22", "f52_doble", "f52_mitad"):
        life = {}
        for s in SEEDS:
            p = OUT / name / f"azucar_libre_{s}.json"
            if p.exists():
                life[s] = json.loads(p.read_text())
        print(f"{name:10s} raised: hunger's push {row(life, lambda j: format(j['push']['net'], '+.2f'))} | contact per unit, mean {row(life, lambda j: format(np.mean(j['contact']), '.0f'))} | meals in its own hunt {row(life, lambda j: str(j['hunt']['meals']))}")
    print("sated, ball ahead going left | right, and cords with both >= 0.70")
    for name in ("f52_doble_suyo", "f52_doble_cruce", "f52_mitad_suyo", "f52_mitad_cruce", "f52_mitad_doble"):
        r = by_way(f"f49_{name}")
        if r:
            print(f"  {name:16s} {row(r, lambda x: format(x[0], '.2f'))} | {row(r, lambda x: format(x[1], '.2f'))} | {sum(min(x) >= .7 for x in r.values())} of {len(r)}")
    print("meals hunting in new places")
    for name, see in (("f52_doble_caza", 2.), ("f52_doble_caza", 1.), ("f52_mitad_caza", .5), ("f52_mitad_caza", 1.), ("f52_mitad_caza", 2.)):
        m = meals(name, see)
        if m:
            print(f"  {name:15s} eye x{see:g}: {row(m, str)} | total {sum(m.values())} of {len(m)} cords")
