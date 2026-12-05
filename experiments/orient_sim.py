"""Stage 1: the orienting head in a simulated room (2026-12-03 17:00; docs/EXPERIMENT_ORIENTING.md; organic/sim_room.py).

The page's whole head (organic/orient.py CollicularHead with the switches given by the environment, as in
experiments/orient_starss.py) lives in simulated rooms: people walk and talk in turns, the head turns on its neck, its
eye a camera, its ears two cardioids in the room's echo. Tests in rooms it never lived in (other furniture, other
voices, other paths), each from three directions. Then the body is changed, as a robot's would be: the motor made half
as strong, the camera turned 15 degrees on its mount, the ears' wires swapped; each read at once and after 10 minutes
of life with it.

Measured: while someone talks, the share of time the talker is within +-15 degrees of the head's direction (azimuth;
and azimuth and height); the share with any person there; the tilt at its stop.

    SEED=0 EYES_MIN=30 EARS_MIN=30 python experiments/orient_sim.py
"""
import copy, json, os, sys, time
import numpy as np
os.environ.setdefault("MUJOCO_GL", "egl")
sys.path.insert(0, os.getcwd())
from organic.orient import CollicularHead  # noqa: E402
from organic.sim_room import SimRoom, DT  # noqa: E402

E = os.environ.get
SEED = int(E("SEED", 0))
EYES_MIN, EARS_MIN, RELEARN_MIN, TEST_MIN = float(E("EYES_MIN", 30)), float(E("EARS_MIN", 30)), float(E("RELEARN_MIN", 10)), float(E("TEST_MIN", 2))
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731


def make_head():
    h = CollicularHead(n_bands=16, seed=SEED, babble=120.0)
    for k, env, conv in (("babble_saccades", "BABBLE_SACCADES", int), ("fixation_hold", "FIXATION", int), ("proprio", "PROPRIO", int),
                         ("sound_horizon", "SOUND_HORIZON", int), ("sound_yaw_only", "SOUND_YAW_ONLY", int), ("sound_scaling", "SOUND_SCALING", int),
                         ("ei_map", "EI_MAP", int), ("saccadic", "SACCADIC", int)):
        setattr(h, k, bool(conv(E(env, "0"))))
    h.s_mean_rate = float(E("S_MEAN_RATE", 0.01))
    h.motor_noise_cv = float(E("MOTOR_NOISE_CV", 0)) or None  # (2026-12-04 07:30) motor noise in proportion to the command
    if E("REAFF") == "1":  # (01:50) the honest eye: consecutive frames, its own movement told by the learned forward model,
        from organic.orient import Reafference
        h.reaff = Reafference()
        h.reaff.mirror = E("MIRROR") == "1"  # (2026-12-05 07:33) mirrored motion detectors (nil on a still picture: organic/orient.py); the results through 2026-12-04 were obtained without
        h.calibrate_by_model = E("CALIB_MODEL", "1") == "1"  # and the map taught through it
        h.bind_at_rest = E("BIND_AT_REST", "0") == "1"  # (02:50) the sound's map taught only while the head is not turning
        if E("TEACH_UNEXPLAINED", "0") == "1":  # (04:25) the sound's map taught by the change its own movement does not account for
            h.reaff.suppress, h.reaff.suppress_teacher_only = True, True
    return h


def map_knowledge(h):
    """(01:50) What the map knows of the body, read directly: each site's turn (its command held T_REF, through the
    motor as it is now) against the site's place: correlation and slope, yaw and pitch."""
    turn = h.M * 60.0 * h.gain * h.T_REF
    return {"map_r_yaw": round(float(np.corrcoef(turn[:, 0], h.cell_dx.ravel())[0, 1]), 2), "map_slope_yaw": round(float(np.polyfit(h.cell_dx.ravel(), turn[:, 0], 1)[0]), 2),
            "map_r_pitch": round(float(np.corrcoef(turn[:, 1], h.cell_dy.ravel())[0, 1]), 2), "map_slope_pitch": round(float(np.polyfit(h.cell_dy.ravel(), turn[:, 1], 1)[0]), 2)}


def live(h, room, minutes, learn, vision=True, hearing=True, other=None, stats=None, vis_delay=0):
    h.learning, h.vision, h.hearing = learn, vision, hearing
    floor = None
    seen = []  # (21:40) `vis_delay` steps: what the eye gets is what it saw that long ago (sight out of step with sound)
    reaff, prev, prev_yaw = getattr(h, "reaff", None), None, h.yaw  # (22:46) consecutive frames from the moving camera (organic/orient.py Reafference)
    for _ in range(int(minutes * 60 / DT)):
        room.set_head(h.yaw, h.pitch)
        before, after = room.step()
        if other is not None:
            other.set_head(h.yaw, h.pitch)
            other.step()
        dx, dy = h.cell_dx.ravel(), h.cell_dy.ravel()
        if vis_delay:
            seen.append((before, after))
            before, after = seen[0] if len(seen) > vis_delay else (before, before)
            if len(seen) > vis_delay:
                seen.pop(0)
        if vision and reaff is not None:
            if prev is None:
                cm = np.zeros(h.cell_dx.shape, np.float32)
            else:
                cm = reaff.change(lambda a, b: room.sample(after, a, b, smooth=True, mask=True), lambda a, b: room.sample(prev, a, b, smooth=True, mask=True), dx, dy, learn).reshape(h.cell_dx.shape)
                if stats is not None and "self" in stats:
                    d_yaw = (h.yaw - prev_yaw + 180.0) % 360.0 - 180.0
                    if abs(d_yaw) > 0.5:
                        now_v, m1 = room.sample(after, dx, dy, smooth=True, mask=True)
                        raw_v, m0 = room.sample(prev, dx, dy, smooth=True, mask=True)
                        stats["self"].append((reaff.s[0], d_yaw, getattr(reaff, "passed", reaff.left) if getattr(reaff, "suppress", False) else reaff.left, float((np.abs(now_v - raw_v) * (m0 & m1)).sum() / max(1, (m0 & m1).sum()))))
                    elif abs(d_yaw) < 0.01 and float(np.linalg.norm(h.v)) < 0.2:
                        stats["rest"].append(reaff.left)
            prev, prev_yaw = after, h.yaw
        else:
            cm = np.abs(room.sample(after, dx, dy) - room.sample(before, dx, dy)).reshape(h.cell_dx.shape) if vision else np.zeros(h.cell_dx.shape, np.float32)
        ild, level = (other or room).ears() if hearing else (None, 0.0)
        if ild is not None:
            floor = level if floor is None else min(level, floor + 0.002)
            if level < floor + 1.0:
                ild = None
        sal, snd, sc = h.salience(cm, ild)
        cmd = h.act(sal, snd)
        if reaff is not None:
            reaff.sent(cmd)
        if learn:
            if vision:
                P = np.stack([room.sample(after, dx + ox, dy + oy) for ox in (-4, -2, 0, 2, 4) for oy in (-4, -2, 0, 2, 4)], -1)
                P = P - P.mean(1, keepdims=True)
                h.calibrate(P / (np.linalg.norm(P, axis=1, keepdims=True) + 1e-8), cmd)
            teach = sal
            if reaff is not None and getattr(reaff, "suppress_teacher_only", False) and getattr(reaff, "unexplained", None) is not None and vision:
                teach = np.asarray(reaff.unexplained, np.float32).ravel()  # what stands above what its own turn usually leaves there
            h.bind_sound(teach, sc, level if hearing else None)
        if stats is not None and "hook" in stats:
            stats["hook"](h, room)  # (00:45) a reader's own measures, step by step
        if stats is not None:
            ppl = room.people_from_head()
            talk = [p for p in ppl if p[2]]
            stats["steps"] += 1
            stats["stop"] += abs(h.pitch) > 55
            stats["any"] += any(abs(p[0]) <= h.fovea for p in ppl)
            if talk:
                stats["talk"] += 1
                stats["on"] += abs(talk[0][0]) <= h.fovea
                stats["on2"] += abs(talk[0][0]) <= h.fovea and abs(talk[0][1]) <= h.fovea


def sound_knowledge(h, seed, minutes=1.5, swap=None):
    """(02:20) What the sound's map knows, read directly: the head held still facing four directions in a room it never
    lived in; at each moment someone talks within its field, the azimuth of the sound map's strongest column against
    the talker's (correlation, and the share on the right side). No turning, no score."""
    hd = copy.deepcopy(h)
    hd.learning, hd.vision, hd.hearing = False, False, True
    room = SimRoom(seed=seed)
    if swap is not None:
        room.swap_ears = swap
    gx, gy = hd.grid
    cols, got, floor = hd.cell_dx[0], [], None
    n = int(minutes * 60 / DT)
    for i in range(n):
        room.set_head(90.0 * (i * 4 // n), 0.0)
        room.step()
        ild, level = room.ears()
        floor = level if floor is None else min(level, floor + 0.002)
        if level < floor + 1.0:
            continue
        talk = [p for p in room.people_from_head() if p[2]]
        _, snd, sc = hd.salience(np.zeros(hd.cell_dx.shape, np.float32), ild)
        if not talk or sc is None or snd.max() <= 0 or abs(talk[0][0]) > 60:
            continue
        got.append((float(cols[int(np.argmax(snd.reshape(gy, gx).max(0)))]), talk[0][0]))
    G = np.array(got)
    if len(G) < 30 or G[:, 0].std() == 0:
        return {"sound_map_r": None, "sound_map_side": None, "n": len(G)}
    return {"sound_map_r": round(float(np.corrcoef(G[:, 0], G[:, 1])[0, 1]), 2), "sound_map_side": round(float(np.mean(np.sign(G[:, 0]) == np.sign(G[:, 1]))), 2), "n": len(G)}


def test(name, h, res, **kw):
    st = {"steps": 0, "stop": 0, "any": 0, "talk": 0, "on": 0, "on2": 0, "self": [], "rest": []}
    for k in range(4):  # four rooms it never lived in
        for y0 in (0.0, 120.0, 240.0):
            hd = copy.deepcopy(h)
            hd.yaw, hd.pitch, hd.v = y0, 0.0, np.zeros(2, np.float32)
            other = SimRoom(seed=10_000 + 100 * SEED + 50 + k) if kw.pop("wrong_ears", False) else None
            live(hd, SimRoom(seed=10_000 + 100 * SEED + k), TEST_MIN, learn=False, other=other, stats=st, **kw)
            if other is not None:
                kw["wrong_ears"] = True
    kw.pop("wrong_ears", None)
    out = {"talk_steps": st["talk"], "on_yaw": round(st["on"] / max(1, st["talk"]), 3), "on_yaw_pitch": round(st["on2"] / max(1, st["talk"]), 3),
           "any_on_yaw": round(st["any"] / max(1, st["steps"]), 3), "tilt_at_stop": round(st["stop"] / max(1, st["steps"]), 3), **map_knowledge(h)}
    if getattr(h, "reaff", None) is not None and len(st.get("self", [])) > 30:
        S = np.array(st["self"])
        out.update({"shift_slope": round(float(np.polyfit(S[:, 1], S[:, 0], 1)[0]), 2), "change_left_over_raw": round(float(S[:, 2].mean() / S[:, 3].mean()), 2)})
    res[name] = out
    say(name, out)


if __name__ == "__main__":
    res = {"seed": SEED, "switches": {k: E(k) for k in ("BABBLE_SACCADES", "FIXATION", "PROPRIO", "SOUND_HORIZON", "SOUND_YAW_ONLY", "SOUND_SCALING", "EI_MAP", "S_MEAN_RATE", "REAFF", "CALIB_MODEL", "SACCADIC", "MOTOR_NOISE_CV", "SIM_HEADLIGHT")}}
    h = make_head()
    test("born", h, res)
    live(h, SimRoom(seed=SEED), EYES_MIN, learn=True, hearing=False)
    test("lived with eyes, tested with eyes", h, res, hearing=False)
    live(h, SimRoom(seed=SEED + 1), EARS_MIN, learn=True)
    test("lived with eyes and ears, tested with both", h, res)
    test("the same adult, ears off (vision only)", h, res, hearing=False)  # (20:50) the senses read on one adult, same scenes
    test("camera dark", h, res, vision=False)
    test("control: camera dark, ears in another room", h, res, vision=False, wrong_ears=True)
    # the body changed, as a robot's would be
    for name, change in (("motor half as strong", lambda x: setattr(x, "gain", 0.5)), ("camera turned 15 degrees on its mount", None),
                         ("ears' wires swapped", None)):
        hc = copy.deepcopy(h)
        if change is not None:
            change(hc)
        mount, swap = (15.0 if "camera" in name else 0.0), ("ears" in name)

        def room_of(seed):
            r = SimRoom(seed=seed)
            r.mount_yaw, r.swap_ears = mount, swap
            return r
        orig = SimRoom.__init__
        def patched(self, *a, **k):  # noqa: E306
            orig(self, *a, **k)
            self.mount_yaw, self.swap_ears = mount, swap
            self.mujoco_set_head()
        SimRoom.__init__ = patched
        kw = {"vision": False} if swap else {}
        test(f"{name}: at once", hc, res, **kw)
        age = 0.0
        for a in [float(x) for x in E("RELEARN_AGES", str(RELEARN_MIN)).split(",")]:  # (01:55) exams at ages fixed beforehand
            live(hc, SimRoom(seed=SEED + 2 + int(age)), a - age, learn=True)
            age = a
            test(f"{name}: after {a:g} min", hc, res, **kw)
        SimRoom.__init__ = orig
    os.makedirs("out/bench", exist_ok=True)
    res["mirror"] = E("MIRROR") == "1"
    open("out/bench/orient_sim.jsonl", "a").write(json.dumps(res) + "\n")
    say("DONE")
