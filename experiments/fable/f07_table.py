"""The table of F07 from the lives stored in out/fable/f07/NAME.   python -m experiments.fable.f07_table NAME"""
import json
import sys
from pathlib import Path

import numpy as np

from .f07 import OUT

if __name__ == "__main__":
    lives = sorted((json.loads(p.read_text()) for p in (OUT / sys.argv[1]).glob("*.json")), key=lambda j: (j["arm"], j["body"], j["seed"]))
    arms = sorted({(j["arm"], j["body"]) for j in lives})
    row = lambda x: " ".join(f"{v:.2f}" for v in x)
    print("Share of time with the dot within 60 deg of the front (dot moving), or with a still sound within 30 deg (sound that stays)\n")
    print("| Arm | Body | Seeds | Sight and hearing | Sight alone | Hearing alone (eye cut) | Still sound: facing it | reached of 10 | Ear onto the units to its side | away |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for arm, kind in arms:
        L = [j for j in lives if (j["arm"], j["body"]) == (arm, kind)]
        to, away = [np.mean([e[0] for e in j["ears"]]) for j in L], [np.mean([e[1] for e in j["ears"]]) for j in L]
        print(f"| {arm} | {kind} | {','.join(str(j['seed']) for j in L)} | {row(j['both'] for j in L)} | {row(j['silent'] for j in L)} | {row(j['blind'] for j in L)} | "
              f"{row(j['still'] for j in L)} | {' '.join(str(j['reached']) for j in L)} | {row(to)} | {row(away)} |")
    print("\nAwake, minute by minute: share of the minute with the sound in the front half, and the left ear's contacts [to its side, away]\n")
    for j in lives:
        a = [r for r in j["along"] if r["stage"] == "awake"]
        n = [r for r in j["along"] if r["stage"] == "nest"]
        print(f"{j['arm']:6s} {j['body']:6s} {j['seed']:3d}  nest: ears at the end {n[-1]['ears'] if n else None} | awake: front half {[r['half'] for r in a]} | left ear {[r['ears'][0] for r in a]}"
              + (f" | after the nest, eye cut {j['nest_blind']:.2f}" if "nest_blind" in j else ""))
