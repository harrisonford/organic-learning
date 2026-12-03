"""Stage 1, body signals: does a head whose motors warm with use learn to rest when warm? (2026-12-03 18:00;
docs/EXPERIMENT_ORIENTING.md; organic/orient.py MotorHeat; the simulated room of organic/sim_room.py.)

The whole head (raised as in experiments/orient_sim.py: 30 minutes with eyes, 30 with eyes and ears) then lives
LIFE_MIN more minutes with motors that warm with effort and cool at rest, three ways: the warmth felt but not acted on
(no link from warmth to vigor, no learning), an innate fatigue reflex (a fixed strong link: warmth turns vigor down),
and learned (the link starts at zero and is learned by node perturbation from the head's own rewards: what lands in
its fovea, and the warmth's drive falling). Read over the last third: how often the motors are too warm (warmth above
1), their mean warmth, the talker in front, and the link learned.

    SEED=0 LIFE_MIN=60 python experiments/orient_heat.py
"""
import copy, json, os, sys, time
import numpy as np
os.environ.setdefault("MUJOCO_GL", "egl")
sys.path.insert(0, os.getcwd())
from organic.orient import MotorHeat  # noqa: E402
from organic.sim_room import SimRoom, DT  # noqa: E402
import experiments.orient_sim as OS  # noqa: E402

E = os.environ.get
SEED, LIFE_MIN = int(E("SEED", 0)), float(E("LIFE_MIN", 60))
RAISE_MIN = float(E("RAISE_MIN", 30))
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731


def life(h, heat, minutes, seed):
    room = SimRoom(seed=seed)
    h.body_heat = heat
    h.learning, h.vision, h.hearing = True, True, True
    floor, rec = None, []
    fov = ((np.abs(h.cell_dx) <= h.fovea) & (np.abs(h.cell_dy) <= h.fovea)).ravel()
    for i in range(int(minutes * 60 / DT)):
        room.set_head(h.yaw, h.pitch)
        before, after = room.step()
        dx, dy = h.cell_dx.ravel(), h.cell_dy.ravel()
        cm = np.abs(room.sample(after, dx, dy) - room.sample(before, dx, dy)).reshape(h.cell_dx.shape)
        ild, level = room.ears()
        floor = level if floor is None else min(level, floor + 0.002)
        if level < floor + 1.0:
            ild = None
        sal, snd, sc = h.salience(cm, ild)
        cmd = h.act(sal, snd)
        P = np.stack([room.sample(after, dx + ox, dy + oy) for ox in (-4, -2, 0, 2, 4) for oy in (-4, -2, 0, 2, 4)], -1)
        P = P - P.mean(1, keepdims=True)
        h.calibrate(P / (np.linalg.norm(P, axis=1, keepdims=True) + 1e-8), cmd)
        h.bind_sound(sal, sc, level)
        heat.after(h, float(sal[fov].mean()))
        ppl = room.people_from_head()
        talk = [p for p in ppl if p[2]]
        rec.append((heat.T, bool(talk) and abs(talk[0][0]) <= h.fovea, bool(talk), np.array(heat.w, np.float32).copy(), heat.g, getattr(heat, "L", 0.0)))
    return rec


if __name__ == "__main__":
    os.environ.update({k: v for k, v in (("EYES_MIN", str(RAISE_MIN)), ("EARS_MIN", str(RAISE_MIN)))})
    h = OS.make_head()
    OS.live(h, SimRoom(seed=SEED), RAISE_MIN, learn=True, hearing=False)
    OS.live(h, SimRoom(seed=SEED + 1), RAISE_MIN, learn=True)
    say("raised")
    res = {"seed": SEED, "life_min": LIFE_MIN, "heat_weight": float(E("HEAT_WEIGHT", 4.0)), "lactate_tau": float(E("LACTATE_TAU", 0))}
    for name, heat in (("felt, not acted on", MotorHeat(learn=False, innate_w=0.0, seed=SEED)),
                       ("innate fatigue reflex", MotorHeat(learn=False, innate_w=6.0, seed=SEED)),
                       ("learned", MotorHeat(learn=True, innate_w=0.0, seed=SEED, rate=float(E("HEAT_RATE_L", 0.02)), heat_weight=float(E("HEAT_WEIGHT", 4.0))))):
        if heat.learn:  # (18:33) slow exploration and a long credit window, when asked
            heat.noise_tau, heat.elig_tau = float(E("NOISE_TAU", 0)), float(E("ELIG_TAU", 5))
        if float(E("LACTATE_TAU", 0)) > 0:  # (18:56) lactate (fast) and temperature (slow), each felt
            heat.lactate_tau, heat.lactate_rate, heat.L = float(E("LACTATE_TAU")), float(E("LACTATE_RATE", 0.33)), 0.0
            heat.heat_rate, heat.cool_tau = float(E("TEMP_RATE", 0.05)), float(E("TEMP_TAU", 300))
            heat.w = np.full(2, float(heat.w), np.float32)
            heat.elig_w = np.zeros(2, np.float32)
        if E("ONLY_LEARNED") == "1" and not heat.learn:
            continue
        rec = life(copy.deepcopy(h), heat, LIFE_MIN, SEED + 5)
        last = rec[-len(rec) // 3:]
        T = np.array([r[0] for r in last])
        on = sum(r[1] for r in last) / max(1, sum(r[2] for r in last))
        Lr = np.array([r[5] for r in last])
        out = {"too_warm": round(float(np.mean(T > 1.0)), 3), "mean_warmth": round(float(T.mean()), 2), "talker_in_front": round(on, 3),
               "lactate_high": round(float(np.mean(Lr > 1.0)), 3), "mean_lactate": round(float(Lr.mean()), 2),
               "link_w": np.round(np.atleast_1d(rec[-1][3]), 2).tolist(), "vigor": round(float(np.mean([r[4] for r in last])), 2),
               "warmth_by_tenth": [round(float(np.mean([r[0] for r in rec[k * len(rec) // 10:(k + 1) * len(rec) // 10]])), 2) for k in range(10)]}
        res[name] = out
        say(name, out)
    open("out/bench/orient_heat.jsonl", "a").write(json.dumps(res) + "\n")
    say("DONE")
