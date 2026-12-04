"""What teaches the ear, and its course over time (2026-12-03 21:40; the external review's priorities 1 and 3,
docs/revisiones_externas/2026-12-03-orientacion.md; the simulated room of organic/sim_room.py).

One adult head (raised as in experiments/orient_sim.py) has its ears' wires swapped. Copies of that adult then live
the same rooms for the same time three ways: with sight and sound in step (concordant), with sight 3 s behind sound
(the eye's frames delayed: what is seen no longer goes with what is heard), and with plasticity frozen (it lives, it
does not learn). Each is examined in the dark at ages chosen beforehand (0, 1, 3, 10, 30 and 60 minutes after the
swap) from a frozen copy, in rooms it never lived in, from three directions. Then the concordant head lives 30 minutes
in another room and is examined again (retention), and its ears are swapped back (the original body) and examined at
once and after 10 minutes (recovery and interference). The replicate is the life; three seeds.

    SEED=0 python experiments/orient_dev.py
"""
import copy, json, os, sys, time
import numpy as np
os.environ.setdefault("MUJOCO_GL", "egl")
sys.path.insert(0, os.getcwd())
from organic.sim_room import SimRoom  # noqa: E402
import experiments.orient_sim as OS  # noqa: E402

E = os.environ.get
SEED = int(E("SEED", 0))
AGES = [int(a) for a in E("AGES", "0,1,3,10,30,60").split(",")]  # minutes after the swap, fixed beforehand
CONDS = E("CONDS", "concordant,sight 3 s behind sound,plasticity frozen").split(",")
EXAM_ROOMS = int(E("EXAM_ROOMS", 2))
BACK_AGES = [int(a) for a in E("BACK_AGES", "0,10").split(",")]  # minutes after the ears are swapped back
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
orig_init = SimRoom.__init__


def swapped(on):
    def init(self, *a, **k):
        orig_init(self, *a, **k)
        self.swap_ears = on
    SimRoom.__init__ = init


def exam(h):
    st = {"steps": 0, "stop": 0, "any": 0, "talk": 0, "on": 0, "on2": 0}
    for k in range(EXAM_ROOMS):
        for y0 in (0.0, 120.0, 240.0):
            hd = copy.deepcopy(h)
            hd.yaw, hd.pitch, hd.v = y0, 0.0, np.zeros(2, np.float32)
            OS.live(hd, SimRoom(seed=20_000 + 100 * SEED + k), 1.5, learn=False, vision=False, stats=st)
    score = round(st["on"] / max(1, st["talk"]), 3)
    if E("READ_MAP", "0") == "1":  # (02:20) the sound's map read directly beside the score (SimRoom.__init__ is patched: the ears are as the life has them)
        k = [OS.sound_knowledge(h, 21_000 + 100 * SEED + j) for j in range(2)]
        rs = [x["sound_map_r"] for x in k if x["sound_map_r"] is not None]
        sd = [x["sound_map_side"] for x in k if x["sound_map_side"] is not None]
        return {"score": score, "map_r": round(float(np.mean(rs)), 2) if rs else None, "map_side": round(float(np.mean(sd)), 2) if sd else None}
    return score


if __name__ == "__main__":
    h = OS.make_head()
    OS.live(h, SimRoom(seed=SEED), 30, learn=True, hearing=False)
    OS.live(h, SimRoom(seed=SEED + 1), 30, learn=True)
    swapped(False)
    res = {"seed": SEED, "ages": AGES, "exam_rooms": EXAM_ROOMS, "adult, ears as raised (dark)": exam(h)}
    say("adult", res)
    swapped(True)
    for name, kw, learn in (("concordant", {}, True), ("sight 3 s behind sound", {"vis_delay": 60}, True), ("plasticity frozen", {}, False)):
        if name not in CONDS:
            continue
        hc = copy.deepcopy(h)
        curve, age = {}, 0
        for a in AGES:
            if a > age:
                OS.live(hc, SimRoom(seed=SEED + 30 + age), a - age, learn=learn, **kw)
                age = a
            curve[a] = exam(hc)
            say(name, a, curve[a])
        res[name] = curve
        if name == "concordant":
            OS.live(hc, SimRoom(seed=SEED + 99), 30, learn=True)
            res["concordant, after 30 min in another room"] = exam(hc)
            swapped(False)
            back, age_b = {}, 0
            for a in BACK_AGES:
                if a > age_b:
                    OS.live(hc, SimRoom(seed=SEED + 98 + age_b), a - age_b, learn=True)
                    age_b = a
                back[a] = exam(hc)
            res["ears swapped back: at once"], res["ears swapped back: curve"] = back[BACK_AGES[0]], back
            if 10 in back:
                res["ears swapped back: after 10 min"] = back[10]
            swapped(True)
            say("retention and recovery", {k: res[k] for k in res if "after 30" in k or "back" in k})
    SimRoom.__init__ = orig_init
    open("out/bench/orient_dev.jsonl", "a").write(json.dumps(res) + "\n")
    say("DONE")
