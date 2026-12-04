"""Its own movement told from the world's, learned or given (2026-12-03 22:55; the external review; organic/orient.py
Reafference; the simulated room of organic/sim_room.py).

Three heads per seed, raised alike (30 minutes with eyes, 30 with eyes and ears) and tested alike (four rooms never
lived in, three directions):
  given       the room hands the head the world's change (two frames from one pose), as every run until now
  raw         consecutive frames from the moving camera, nothing done about the head's own movement
  learned     consecutive frames; a forward model from the command's copy predicts the view's shift, each site compares
              with where its field was going to be, and the slip left teaches the model (born zero)
Read: the talker in front with eyes, with both senses, in the dark; for the consecutive-frame heads, how much of the
change during its own turns is left (against the raw change), the predicted shift against the true turn (slope, r),
and the change at rest. Then the learned head's motor is made half as strong, and the same readings are taken from
frozen copies at 0, 1, 3, 10 and 30 minutes of life with it (a trajectory, not a time).

    SEED=0 python experiments/orient_self.py
"""
import copy, json, os, sys, time
import numpy as np
os.environ.setdefault("MUJOCO_GL", "egl")
sys.path.insert(0, os.getcwd())
from organic.orient import Reafference  # noqa: E402
from organic.sim_room import SimRoom  # noqa: E402
import experiments.orient_sim as OS  # noqa: E402

E = os.environ.get
SEED = int(E("SEED", 0))
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731


def exam(h, **kw):
    st = {"steps": 0, "stop": 0, "any": 0, "talk": 0, "on": 0, "on2": 0, "self": [], "rest": []}
    for k in range(4):
        for y0 in (0.0, 120.0, 240.0):
            hd = copy.deepcopy(h)
            hd.yaw, hd.pitch, hd.v = y0, 0.0, np.zeros(2, np.float32)
            OS.live(hd, SimRoom(seed=10_000 + 100 * SEED + k), 2.0, learn=False, stats=st, **kw)
    out = {"talker_in_front": round(st["on"] / max(1, st["talk"]), 3), "in_azimuth_and_height": round(st["on2"] / max(1, st["talk"]), 3)}
    S = np.array(st["self"])
    if len(S) > 30:
        out.update({"change_left_over_raw": round(float(S[:, 2].mean() / S[:, 3].mean()), 2), "shift_slope": round(float(np.polyfit(S[:, 1], S[:, 0], 1)[0]), 2),
                    "shift_r": round(float(np.corrcoef(S[:, 0], S[:, 1])[0, 1]), 2) if S[:, 0].std() > 0 else 0.0,
                    "change_at_rest_over_moving": round(float(np.mean(st["rest"]) / S[:, 2].mean()), 3) if st["rest"] else None, "moving_steps": len(S)})
    return out


if __name__ == "__main__":
    res = {"seed": SEED}
    for mode in E("MODES", "given;raw;learned").split(";"):
        h = OS.make_head()
        h.reaff = None if mode == "given" else Reafference(learn=(mode != "raw"))
        if mode == "learned, turned down":  # (23:42) and what is left during its own turns is expected and turned down
            h.reaff.suppress = True
        OS.live(h, SimRoom(seed=SEED), 30, learn=True, hearing=False)
        r = {"eyes, after the eyes' life": exam(h, hearing=False)}
        OS.live(h, SimRoom(seed=SEED + 1), 30, learn=True)
        r["both senses"] = exam(h)
        r["eyes only, same adult"] = exam(h, hearing=False)
        r["camera dark"] = exam(h, vision=False)
        res[mode] = r
        say(mode, r)
        if mode.startswith("learned"):
            hc = copy.deepcopy(h)
            hc.gain = 0.5
            curve, age = {}, 0
            for a in (0, 1, 3, 10, 30):
                if a > age:
                    OS.live(hc, SimRoom(seed=SEED + 40 + age), a - age, learn=True)
                    age = a
                curve[a] = exam(hc, hearing=False)
                say("motor half as strong, minute", a, curve[a])
            res[mode + ", motor half as strong"] = curve
    open("out/bench/orient_self.jsonl", "a").write(json.dumps(res) + "\n")
    say("DONE")
