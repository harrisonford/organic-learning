"""Sim-to-sim (2026-12-13; docs/RESEARCH_SIM2SIM.md; Kris: MuJoCo and Isaac Sim, transfer between the two before any
real robot): a kept adult of the standard life, raised in the room one renderer draws, examined with learning off in
the same rooms as another draws them. The standard examination (experiments/orient_gaze.py `test`): both senses, ears
off, camera dark, and the dark control with the ears in another room.

    .venv/bin/python experiments/sim2sim_exam.py std5_s110_adult 110                      # in the MuJoCo room
    OMNI_KIT_ACCEPT_EULA=YES ROOM=isaac ~/isaac-sim/venv/bin/python experiments/sim2sim_exam.py std5_s110_adult 110

What differs between the two rooms is the picture (the renderer, its light and materials); the sound at the ears and
the head's own movement are the same code in both (organic/sim_room.py), so the dark rows are a check of the
examination, not a transfer. Rows go to out/bench/orient_sim2sim.jsonl (or to the file `S2S_OUT` names: a repeat of
the same examination, kept apart from the rows that are read).
"""
import json, os, pickle, sys

os.environ.setdefault("MUJOCO_GL", "egl"); os.environ.setdefault("SIM_HEADLIGHT", "0")
os.environ["JOINT"] = "1"; os.environ["HEAD_CENTRED"] = "1"
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import experiments.orient_gaze as G  # noqa: E402

name, seed = sys.argv[1], int(sys.argv[2])
G.SEED = seed
engine = "isaac" if os.environ.get("ROOM") == "isaac" else "mujoco"
h = pickle.load(open(f"out/heads/gaze_{name}.pkl", "rb"))
for label, kw in (("both senses", {}), ("ears off", {"hearing": False}), ("camera dark", {"vision": False}), ("control: camera dark, ears in another room", {"vision": False, "wrong_ears": True})):
    res = {}
    G.test("x", h, res, **kw)
    r = res["x"]
    out = {"head": name, "seed": seed, "examined_in": engine, "exam": label, **{k: r.get(k) for k in ("gaze_on_talker", "head_on_talker", "driven_saccades_per_s", "neck_moves_per_min", "height_error_deg", "eye_map_slope_yaw", "reflex_slope", "time_fatigued")}}
    print(json.dumps(out), flush=True)
    open(os.environ.get("S2S_OUT", "out/bench/orient_sim2sim.jsonl"), "a").write(json.dumps(out) + "\n")
if engine == "isaac":
    import organic.isaac_room as IR
    print(json.dumps({"room": {"pictures": IR._SC["looks"], "gpu_hottest_C": IR._SC["hot"], "waited_for_the_gpu_s": IR._SC["waited"]}}), flush=True)
print("DONE", flush=True)
