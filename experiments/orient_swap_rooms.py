"""The ears swapped, with the rooms lived in counterbalanced (2026-12-07; the external review of 2026-12-06:
docs/revisiones_externas/2026-12-06-orientacion.md).

Why: in the life script (experiments/orient_gaze.py, SWAP_AGES) each stretch between two examinations is lived in a
room of its own, always in the same order, so what is read as the effect of time with the swapped ears could be an
effect of which room came when. Here copies of the same kept adult live the 120 minutes with swapped ears three ways:

  as before   the four rooms in the life script's order (10, 20, 30 and 60 minutes in them)
  reversed    the same four rooms in the opposite order
  one room    the first room alone, never left

examined in the dark at once and after 10, 30, 60 and 120 minutes (ages fixed beforehand). Then the wires are put
back and the copy is examined at once (what the adaptation left behind) and after 30 minutes more with its own ears
in a room not lived before (retention and the way back). Nothing in the head is changed.

    .venv/bin/python experiments/orient_swap_rooms.py std4_s10 10 "one room"
"""
import copy, json, os, pickle, sys

os.environ.setdefault("MUJOCO_GL", "egl"); os.environ.setdefault("SIM_HEADLIGHT", "0"); os.environ["JOINT"] = "1"; os.environ["HEAD_CENTRED"] = "1"
sys.path.insert(0, ".")
import experiments.orient_gaze as G

name, seed, order = sys.argv[1], int(sys.argv[2]), sys.argv[3]
AGES = [float(x) for x in os.environ.get("SWAP_AGES", "10,30,60,120").split(",")]
BACK = float(os.environ.get("BACK_MIN", 30))
OUT = os.environ.get("SWAPROOMS_OUT", "out/bench/orient_swap_rooms.jsonl")
G.SEED = seed
h = copy.deepcopy(pickle.load(open(f"out/heads/gaze_{name}_adult.pkl", "rb")))
starts = [0.0] + AGES[:-1]
seeds = [seed + 2 + int(a) for a in starts]  # the life script's rooms, one a stretch
assert order in ("as before", "reversed", "one room")
if order == "reversed":
    seeds = seeds[::-1]


def exam(stage, swap):
    res = {}
    G.test("x", h, res, vision=False, swap=swap)
    r = res["x"]
    out = {"adult": name, "order": order, "stage": stage, "gaze_on_talker": r["gaze_on_talker"], "driven_saccades_per_s": r["driven_saccades_per_s"], "height_error_deg": r.get("height_error_deg")}
    print(json.dumps(out), flush=True)
    open(OUT, "a").write(json.dumps(out) + "\n")


exam("own ears, before", False)
exam("swapped, at once", True)
one, age = None, 0.0
for a, s in zip(AGES, seeds):
    if order == "one room":
        one = one or G.Room(seeds[0])
        r = one
    else:
        r = G.Room(s)
    r.swap_ears = True
    G.live(h, r, a - age)
    age = a
    exam(f"swapped, after {a:g} min", True)
exam("own ears again, at once", False)
G.live(h, G.Room(seed + 970), BACK)
exam(f"own ears again, after {BACK:g} min", False)
print("DONE", flush=True)
