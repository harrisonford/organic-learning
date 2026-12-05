"""What the units between have come to tell, read directly (docs/RESEARCH_DEPTH.md D11-D12, 2026-12-05). A kept adult
grown with the scaffold hears a room's voices with its eye held at three places and its neck facing four ways (as the
sound map is read in experiments/orient_gaze.py); at every moment a voice is heard from within 45 degrees of where
the eye looks: where the talker is from the eye, what each route alone would call up on the map's columns, and each
unit's dendrite. Reported: how well each route alone points (the side right; the correlation of its strongest column
with the talker's place), and for the units between: how much of a unit's dendrite follows the talker's place, and
whether its best place is the place of the column it sits at (which is what the template would teach).

    NAMES=scaf64_s0_adult,scafTeach_s0_adult SEED=0 .venv/bin/python experiments/orient_depth_probe.py
"""
import copy, json, os, pickle, sys

import numpy as np

os.environ.setdefault("MUJOCO_GL", "egl")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import experiments.orient_gaze as G  # noqa: E402

E = os.environ.get


def probe(name, seed, minutes=4.0):
    hd = copy.deepcopy(pickle.load(open(f"out/heads/gaze_{name}.pkl", "rb")))
    e = hd.eye
    e.learning, e.vision, e.hearing = False, False, True
    sc = e.scaffold
    room = G.Room(seed, ears_only=True)
    gx, gy = e.grid
    cols, floor, n = e.cell_dx[0], None, int(minutes * 60 / G.DT)
    az, da, db, dend = [], [], [], []
    for i in range(n):
        room.set_head(90.0 * (i * 4 // n), 0.0)
        e.yaw = (-15.0, 0.0, 15.0)[(i * 12 // n) % 3]
        room.step()
        ild, level = room.ears()
        floor = level if floor is None else min(level, floor + 0.002)
        if level < floor + 1.0:
            continue
        talk = [p for p in room.people_from_head() if p[2]]
        _, snd, s = e.salience(np.zeros(e.cell_dx.shape, np.float32), ild)
        if not talk or s is None or abs(talk[0][0] - e.yaw) > 45:
            continue
        a = np.maximum(sc["s_in"] @ e.A, 0).reshape(gy, gx).mean(0)
        b = np.maximum(e._hn @ sc["B"], 0).reshape(gy, gx).mean(0)
        az.append(talk[0][0] - e.yaw)
        da.append(float(cols[int(np.argmax(a))]) if a.max() > 0 else np.nan)
        db.append(float(cols[int(np.argmax(b))]) if b.max() > 0 else np.nan)
        dend.append(sc["dend"].copy())
    az, da, db, D = np.array(az), np.array(da), np.array(db), np.array(dend)

    def route(d):
        ok = ~np.isnan(d)
        off = ok & (np.abs(az) > 5)
        return {"answers": round(float(ok.mean()), 2), "side right": round(float(np.mean(np.sign(d[off]) == np.sign(az[off]))), 2),
                "r with the talker's place": round(float(np.corrcoef(d[ok], az[ok])[0, 1]), 2)}

    # the units between: a tuning curve over the talker's place (nine bins), and the column each sits at
    bins = np.linspace(-45, 45, 10)
    mid = (bins[:-1] + bins[1:]) / 2
    k = np.digitize(az, bins[1:-1])
    curve = np.array([[D[k == b, u].mean() if (k == b).any() else np.nan for b in range(9)] for u in range(D.shape[1])])
    explained = np.array([1 - np.nanmean([D[k == b, u].var() * (k == b).sum() for b in range(9)]) * 9 / (D[:, u].var() * len(az) + 1e-12) for u in range(D.shape[1])])
    best = mid[np.nanargmax(curve, 1)]
    place = sc["pos"][1][:, 1] * float(np.abs(cols).max())  # the unit's own column, as a place from the eye
    alive = sc["alive"] & (D.std(0) > 1e-6)
    out = {"head": name, "moments": int(len(az)), "direct route alone": route(da), "route through the units between alone": route(db),
           "units between: share of a dendrite's variance that follows the talker's place (median, top quarter)": [round(float(np.median(explained[alive])), 3), round(float(np.percentile(explained[alive], 75)), 3)],
           "units between: r of a unit's best place with its own column": round(float(np.corrcoef(best[alive], place[alive])[0, 1]), 2),
           "units between: range of a dendrite over places, over its spread (median)": round(float(np.median((np.nanmax(curve, 1) - np.nanmin(curve, 1))[alive] / (D.std(0)[alive] + 1e-9))), 2)}
    return out


if __name__ == "__main__":
    for name in E("NAMES", "scaf64_s0_adult,scafTeach_s0_adult").split(","):
        if not os.path.exists(f"out/heads/gaze_{name}.pkl"):
            print(name, "not kept")
            continue
        r = probe(name, 21_000 + 100 * G.SEED)
        print(json.dumps(r), flush=True)
        open("out/bench/orient_depth_probe.jsonl", "a").write(json.dumps(r) + "\n")
