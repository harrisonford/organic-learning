"""A kept adult lives on with both senses and is examined in the dark at ages fixed beforehand (2026-12-07).

Why: on the standard head a head of 2,740 units is at its control after the hour that is enough for 84 to 756
units, and the gap experiment says its body carries a good hearing: its sound map is what is unfinished
(docs/PAPER_DATA_V2.md, the sizes). Does more life finish it? Nothing in the head is changed; copies of the kept
adult go on living as in the second half of their life, each stretch in a room not lived before.

    .venv/bin/python experiments/orient_live_on.py size4_64x40_d128_s30 30
"""
import copy, json, os, pickle, sys

os.environ.setdefault("MUJOCO_GL", "egl"); os.environ.setdefault("SIM_HEADLIGHT", "0"); os.environ["JOINT"] = "1"; os.environ["HEAD_CENTRED"] = "1"
sys.path.insert(0, ".")
import experiments.orient_gaze as G

name, seed = sys.argv[1], int(sys.argv[2])
AGES = [float(x) for x in os.environ.get("ON_AGES", "30,60,120").split(",")]
OUT = os.environ.get("LIVEON_OUT", "out/bench/orient_live_on.jsonl")
G.SEED = seed
h = copy.deepcopy(pickle.load(open(f"out/heads/gaze_{name}_adult.pkl", "rb")))


def exam(stage, wrong_ears=False):
    res = {}
    G.test("x", h, res, vision=False, wrong_ears=wrong_ears)
    r = res["x"]
    out = {"adult": name, "stage": stage, **{k: r.get(k) for k in ("gaze_on_talker", "driven_saccades_per_s", "height_error_deg", "eye_map_slope_yaw", "reflex_slope")}}
    if not wrong_ears:
        out["sound map"] = G.sound_map(h, 21_000 + 100 * seed)
    print(json.dumps(out), flush=True)
    open(OUT, "a").write(json.dumps(out) + "\n")


age = 0.0
exam("as kept")
for a in AGES:
    G.live(h, G.Room(seed + 700 + int(a)), a - age)
    age = a
    exam(f"after {a:g} min more")
    if os.environ.get("KEEP_ON") == "1":  # (2026-12-12) the head kept at each age (out/heads/, local), to examine how fine it is
        pickle.dump(h, open(f"out/heads/gaze_{name}_on{int(a)}_adult.pkl", "wb"))
exam(f"after {age:g} min more, ears in another room", wrong_ears=True)
print("DONE", flush=True)
