"""Does the head learn what its body's fatigue means? (2026-12-03 19:15; docs/RESEARCH_BODY_SIGNALS.md 7.6; organic/body.py;
the simulated room of organic/sim_room.py.)

The whole head is raised as in experiments/orient_sim.py (eyes, then eyes and ears), then lives LIFE_MIN minutes in
another room with its neck's body, five ways: the learner; no learning (the weak spinal brake only); no learning and no
brake; the learner with its afferents cut from the start; the learner in a body without consequences (no capacity lost,
no shutdown). Then two tests on the learner as human physiology runs them: infusion (the fatigue channel driven while
the motors are cool: does its vigor fall, where a newborn's does not?) and block (the afferents cut after learning:
more shutdowns, worse looking?). Read over the last third of each life: share of time fatigued (channel above 0.5)
and aching, shutdowns, the talker in front, mean vigor, and vigor's slope on fatigue.

    SEED=0 LIFE_MIN=60 python experiments/orient_body.py
"""
import copy, json, os, sys, time
import numpy as np
os.environ.setdefault("MUJOCO_GL", "egl")
sys.path.insert(0, os.getcwd())
from organic.body import NeckBody  # noqa: E402
from organic.sim_room import SimRoom, DT  # noqa: E402
import experiments.orient_sim as OS  # noqa: E402

E = os.environ.get
SEED, LIFE_MIN, RAISE_MIN, TEST_MIN = int(E("SEED", 0)), float(E("LIFE_MIN", 60)), float(E("RAISE_MIN", 30)), float(E("TEST_MIN", 5))
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731


def life(h, body, minutes, seed, learn_head=True):
    room = SimRoom(seed=seed)
    h.neck_body = body
    h.learning, h.vision, h.hearing = learn_head, True, True
    floor, rec = None, []
    fov = ((np.abs(h.cell_dx) <= h.fovea) & (np.abs(h.cell_dy) <= h.fovea)).ravel()
    dx, dy = h.cell_dx.ravel(), h.cell_dy.ravel()
    for i in range(int(minutes * 60 / DT)):
        room.set_head(h.yaw, h.pitch)
        before, after = room.step()
        cm = np.abs(room.sample(after, dx, dy) - room.sample(before, dx, dy)).reshape(h.cell_dx.shape)
        ild, level = room.ears()
        floor = level if floor is None else min(level, floor + 0.002)
        if level < floor + 1.0:
            ild = None
        sal, snd, sc = h.salience(cm, ild)
        body.interest = float(np.tanh(5 * (sal.max() - np.median(sal))))
        cmd = h.act(sal, snd)
        if learn_head:
            P = np.stack([room.sample(after, dx + ox, dy + oy) for ox in (-4, -2, 0, 2, 4) for oy in (-4, -2, 0, 2, 4)], -1)
            P = P - P.mean(1, keepdims=True)
            h.calibrate(P / (np.linalg.norm(P, axis=1, keepdims=True) + 1e-8), cmd)
            h.bind_sound(sal, sc, level)
        look = float(sal[fov].mean()) * 20.0
        body.after(h, look)
        ppl = room.people_from_head()
        talk = [p for p in ppl if p[2]]
        rec.append((body.chan[:, 1].max(), body.chan[:, 2].max(), body.shutdowns, bool(talk) and abs(talk[0][0]) <= h.fovea, bool(talk),
                    float(body.g.mean()), float(np.linalg.norm(h.v)), float(body.M.max()), float(body.Th.max()), float(body.MF.max())))
    return rec


def read(rec):
    last = rec[-len(rec) // 3:]
    R = np.array([[r[0], r[1], r[5], r[6], r[7], r[8], r[9]] for r in last])
    on = sum(r[3] for r in last) / max(1, sum(r[4] for r in last))
    fat, g = R[:, 0], R[:, 2]
    slope = float(np.polyfit(fat, g, 1)[0]) if fat.std() > 1e-3 else 0.0
    return {"fatigued": round(float(np.mean(fat > 0.5)), 3), "aching": round(float(np.mean(R[:, 1] > 0)), 3),
            "shutdowns": int(last[-1][2] - last[0][2]), "talker_in_front": round(on, 3), "vigor": round(float(g.mean()), 3),
            "vigor_slope_on_fatigue": round(slope, 3), "resting": round(float(np.mean(R[:, 3] < 5.0)), 3),
            "max_metabolite": round(float(R[:, 4].mean()), 2), "max_housing_heat": round(float(R[:, 5].mean()), 2), "max_fatigued_units": round(float(R[:, 6].mean()), 3)}


if __name__ == "__main__":
    h = OS.make_head()
    OS.live(h, SimRoom(seed=SEED), RAISE_MIN, learn=True, hearing=False)
    OS.live(h, SimRoom(seed=SEED + 1), RAISE_MIN, learn=True)
    say("raised")
    res = {"seed": SEED, "life_min": LIFE_MIN}
    conds = (("learner", dict()), ("no learning, brake only", dict(learn=False)), ("no learning, no brake", dict(learn=False, brake=False)),
             ("learner, afferents cut", dict(severed=True)), ("learner, no consequences", dict(consequences=False)))
    grown = None
    for name, kw in conds:
        if E("ONLY") and name not in E("ONLY").split(","):
            continue
        body = NeckBody(seed=SEED, **kw)
        hc = copy.deepcopy(h)
        rec = life(hc, body, LIFE_MIN, SEED + 5)
        res[name] = read(rec)
        say(name, res[name])
        if name == "learner":
            grown = (hc, body)
    if grown is not None:
        hc, body = grown
        # infusion: the fatigue channel driven while the motors are cool, against a newborn body's vigor
        for who, b in (("grown", copy.deepcopy(body)), ("newborn", NeckBody(seed=SEED, learn=False))):
            b.M[:], b.Th[:], b.Tc[:], b.MF[:], b.A_long[:] = 0, 0, 0, 0, 0
            b.learn = False
            b.infuse[:] = 0.9
            rec = life(copy.deepcopy(hc), b, TEST_MIN, SEED + 6, learn_head=False)
            res[f"infusion, {who}"] = {"vigor": round(float(np.mean([r[5] for r in rec])), 3)}
            say(f"infusion, {who}", res[f"infusion, {who}"])
        # block: the afferents cut after learning
        b = copy.deepcopy(body)
        b.severed, b.learn = True, False
        rec = life(copy.deepcopy(hc), b, LIFE_MIN / 3, SEED + 7, learn_head=False)
        res["block after learning"] = read(rec)
        b = copy.deepcopy(body)
        b.learn = False
        rec = life(copy.deepcopy(hc), b, LIFE_MIN / 3, SEED + 7, learn_head=False)
        res["grown, not blocked (same room)"] = read(rec)
        say("block after learning", res["block after learning"], "| not blocked", res["grown, not blocked (same room)"])
    open("out/bench/orient_body.jsonl", "a").write(json.dumps(res) + "\n")
    say("DONE")
