"""How a kept hunter hunts when its prey changes (2026-12-07; Kris: check this before stage 2; docs/RESEARCH_LADDER_PREY.md
section 38).

Copies of an adult raised among prey of which a half buzz live an hour more in one of four worlds and are examined
there by sense (both senses, ears off, camera dark) at once and after 30 and 60 minutes; then they are put back in
the world they were raised in and examined at once (what the hour left in the head).

  as raised   a half of the prey buzz (the control: the same hour, nothing changed)
  silent      no prey buzzes
  small       the prey half as wide (harder to see); a half buzz
  decoy       a half buzz, and each buzz is heard from somewhere else in the room: the sound misleads

Nothing in the head is changed. What is asked: does the head come to lean on the sense that still tells, and off
the one that misleads?

    .venv/bin/python experiments/orient_prey_senses.py prey3f_s6 6 decoy
"""
import copy, json, os, pickle, sys

os.environ.setdefault("MUJOCO_GL", "egl"); os.environ.setdefault("SIM_HEADLIGHT", "0"); os.environ["JOINT"] = "1"; os.environ["HEAD_CENTRED"] = "1"; os.environ["ROOM"] = "prey"
sys.path.insert(0, ".")
import experiments.orient_gaze as G

name, seed, world = sys.argv[1], int(sys.argv[2]), sys.argv[3]
WORLDS = {"as raised": {}, "silent": {"PREY_SOUNDING": "0"}, "small": {"PREY_SIZE": "0.5"}, "decoy": {"PREY_DECOY": "1"}}
if world.startswith("dusk:"):  # (2026-12-07 13:50) dusk: this share of the light, the picture noisier in proportion (organic/prey_room.py `light`)
    WORLDS[world] = {"PREY_LIGHT": world.split(":")[1]}
assert world in WORLDS
AGES = [float(x) for x in os.environ.get("SENSE_AGES", "30,60").split(",")]
OUT = os.environ.get("PREYSENSES_OUT", "out/bench/orient_prey_senses.jsonl")
G.SEED = seed
h = copy.deepcopy(pickle.load(open(f"out/heads/gaze_{name}_adult.pkl", "rb")))
if os.environ.get("OWN_FLOOR"):  # (section 42) sight's say is what stands out above sight's own level
    h.eye.own_floor = float(os.environ["OWN_FLOOR"])
if os.environ.get("TEACH_GATE") == "1":  # (section 46) nothing is taught or fades under a quality of picture
    h.eye.reaff.teach_gate = h.re_n.teach_gate = (2.0, 4.0)
TRUST = os.environ.get("TRUST") in ("1", "need", "over")
if os.environ.get("TRUST") == "over":  # (section 43) the third version: the worth over what a spontaneous saccade earns, with recovery
    h.eye.trust = {"rule": "need", "s": 0.05, "v": 0.05, "base": 0.05, "rate": 0.003, "base_rate": 0.02, "window": 4.0, "recover": 1200.0, "n": 0, "found": 0}
if os.environ.get("TRUST") == "1":  # (section 40) the worth of each sense, born equal as the hour begins and taught where saccades land
    h.eye.trust = {"s": 0.5, "v": 0.5, "rate": 0.05, "n": 0, "found": 0}
if os.environ.get("TRUST") == "need":  # (section 41) the second version: taught by prey eaten within four seconds of a saccade
    h.eye.trust = {"rule": "need", "s": 0.05, "v": 0.05, "rate": 0.003, "window": 4.0, "n": 0, "found": 0}


def set_world(w):
    for k in ("PREY_SOUNDING", "PREY_SIZE", "PREY_DECOY", "PREY_LIGHT"):
        os.environ.pop(k, None)
    os.environ.update(WORLDS[w])


def exam(stage, w):
    set_world(w)
    if os.environ.get("READ_MAP") == "1":  # (2026-12-07 17:30) the sound's map read directly at each stage (full light does not matter: it is read by ear)
        m = G.sound_map(h, 21_000 + 100 * seed)
        out = {"adult": name, "world lived in": world, "stage": stage, "sound map": m}
        print(json.dumps(out), flush=True)
        open(OUT.replace(".jsonl", "_maps.jsonl"), "a").write(json.dumps(out) + "\n")
    senses = (("both senses", {}), ("ears off", {"hearing": False}), ("camera dark", {"vision": False}))
    if os.environ.get("PS_SENSES"):  # (2026-12-10, section 115) only these senses examined, e.g. "both senses,ears off"
        senses = tuple(x for x in senses if x[0] in os.environ["PS_SENSES"].split(","))
    for sense, kw in senses:
        res = {}
        G.test("x", h, res, **kw)
        r = res["x"]
        out = {"adult": name, "world lived in": world, "own_floor": getattr(h.eye, "own_floor", None), "teach gate (eye, neck)": [getattr(h.eye.reaff, "teach_q", None), getattr(h.re_n, "teach_q", None)], "trust": {k: v for k, v in h.eye.trust.items() if k not in ("log", "pending")} if TRUST else None, "trust course": list(h.eye.trust.get("log", []))[-12:] if TRUST else None, "stage": stage, "examined in": w, "sense": sense,
               **{k: r.get(k) for k in ("caught_per_min", "caught_silent_per_min", "prey_in_reach", "prey_silent_share", "gaze_on_talker", "driven_saccades_per_s", "height_error_deg", "eye_map_slope_yaw", "eye_model_slope", "reflex_slope", "neck_gain_yaw")}}
        print(json.dumps(out), flush=True)
        open(OUT, "a").write(json.dumps(out) + "\n")


exam("at once", world)
age = 0.0
for a in AGES:
    set_world(world)
    G.live(h, G.Room(seed + 800 + int(a)), a - age)
    age = a
    exam(f"after {a:g} min", world)
exam(f"back in the world as raised, after {age:g} min", "as raised")
print("DONE", flush=True)
