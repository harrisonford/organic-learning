"""The head as a person's in the simulated room: an eye that jumps inside the camera's frame, a slow neck that follows
(organic/gaze_head.py; Kris 2026-12-04 09:05; docs/EXPERIMENT_ORIENTING.md). A life with eyes, then with eyes and ears;
at each stage the same tests in rooms never lived in, and what was learned read directly.

Tests (four rooms, two starting directions, TEST_MIN each): of the time someone talks, the gaze (neck + eye) within 15
degrees of the talker, and the head (neck) within 15; saccades a second, neck movements a minute, time all at rest.
Read directly: the eye's motor map and the neck's (slope against the place); the reflex (predicted against true neck
turn); the sound's map with the eye held at three places in its orbit (the map's peak, in the eye's field, against the
talker's direction from the head and the eye's place: a map that takes the eye's place into account moves its peak
against the eye, compensation 1; one that does not, 0).

    SEED=0 python experiments/orient_gaze.py       # EYE_POS=5: eye-place cells to the sound's map; FOLLOW=smooth
"""
import copy, json, os, sys, time
import numpy as np
os.environ.setdefault("MUJOCO_GL", "egl")
os.environ.setdefault("SIM_HEADLIGHT", "0")
sys.path.insert(0, os.getcwd())
from organic.sim_room import SimRoom  # noqa: E402
from organic.gaze_head import GazeHead  # noqa: E402

E = os.environ.get
SEED, DT = int(E("SEED", 0)), 0.05
EYES_MIN, EARS_MIN, TEST_MIN = float(E("EYES_MIN", 30)), float(E("EARS_MIN", 30)), float(E("TEST_MIN", 2))
T0 = time.time()
if E("ROOM") == "isaac":
    # (2026-12-04 19:37) the same room drawn by Isaac Sim (organic/isaac_room.py; run with ~/isaac-sim/venv/bin/python)
    from organic.isaac_room import start, IsaacRoom  # noqa: E402
    start()
    Room = lambda seed, ears_only=False: IsaacRoom(seed=seed, H=144, W=264, ears_only=ears_only)  # noqa: E731
else:
    Room = lambda seed, ears_only=False: SimRoom(seed=seed, H=144, W=264)  # noqa: E731  (a finer camera: the eye's sites are 3.75 degrees apart)
if E("ROOM") == "prey":
    # (2026-12-06 11:38; docs/RESEARCH_LADDER_PREY.md section 9) the room with prey in place of people; PREY_SOUNDING:
    # the share of prey that buzz when they move (a half)
    from organic.prey_room import PreyRoom
    Room = lambda seed, ears_only=False: PreyRoom(seed=seed, H=144, W=264, sounding=float(E("PREY_SOUNDING", 0.5)), rule=E("PREY_RULE", "hold"), speed=float(E("PREY_SPEED", 1)), decoy=E("PREY_DECOY") == "1", size=float(E("PREY_SIZE", 1)), light=float(E("PREY_LIGHT", 1)))  # noqa: E731
if E("ROOM") == "hunt":
    # (2026-12-08; docs/RESEARCH_LADDER_PREY.md section 47) stage 2a's world: the prey room with a reach of half a metre
    # and a body that advances in bouts (organic/hunt_room.py)
    from organic.hunt_room import HuntRoom
    Room = lambda seed, ears_only=False: HuntRoom(seed=seed, H=144, W=264, n_prey=int(E("PREY_N", 3)), sounding=float(E("PREY_SOUNDING", 0.5)), rule=E("PREY_RULE", "hold"), speed=float(E("PREY_SPEED", 1)), decoy=E("PREY_DECOY") == "1", size=float(E("PREY_SIZE", 1)))  # noqa: E731  (decoy: section 121; size: the prey's radius times this)


JOINT_METER = bool(E("RANGE") or E("JOINT"))


def say(*a):
    print(f"[{time.time() - T0:6.0f}s]", *a, flush=True)


def live(h, room, minutes, vision=True, hearing=True):
    h.eye.vision, h.eye.hearing = vision, hearing
    for _ in range(int(minutes * 60 / DT)):
        h.step(room, learn=True)


def test(name, h, res, vision=True, hearing=True, wrong_ears=False, swap=False):
    c = {"talk": 0, "gaze": 0, "head": 0, "still": 0, "steps": 0, "sac": 0, "neck": 0, "pred": []}
    for j in range(4):
        for start in (0.0, 180.0):
            hd = copy.deepcopy(h)
            hd.eye.vision, hd.eye.hearing = vision, hearing
            hd.neck_yaw, hd.prev, hd.eye.sac_count, hd.neck_moves = start, None, 0, 0
            room = Room(9_000 + 10 * SEED + j)
            room.swap_ears = swap
            other = Room(9_500 + 10 * SEED + j, ears_only=True) if wrong_ears else None
            for _ in range(int(TEST_MIN * 60 / DT)):
                y0 = hd.neck_yaw
                o = hd.step(room, learn=False, ears_from=other)
                if JOINT_METER:  # the pan motor read by a fresh body at every examination (a meter: organic/body.py)
                    if c["steps"] % int(TEST_MIN * 60 / DT) == 0:
                        import types
                        from organic.body import NeckBody
                        c.setdefault("J", [])
                        c["jm"], c["jfake"], c["jt"], c["jf"], c["ja"] = NeckBody(learn=False, consequences=False, brake=False), types.SimpleNamespace(v=np.zeros(2), pitch=0.0), 0.0, 0, 0
                        c["jm"].load = getattr(getattr(hd, "body", None), "load", 1.0)
                    c["jfake"].v, c["jfake"].pitch = np.array(hd.vn, np.float64), float(hd.neck_pitch)
                    c["jm"].after(c["jfake"], 0.0)
                    c["jt"] += abs(float(hd.vn[0])) * DT
                    c["jf"] += c["jm"].chan[0, 1] > 0.5
                    c["ja"] += c["jm"].chan[0, 2] > 0
                d = (hd.neck_yaw - y0 + 180.0) % 360.0 - 180.0
                if abs(d) > 0.2:
                    c["pred"].append((d, float(hd.re_n.s[0])))
                c["steps"] += 1
                c["still"] += bool(o["eye_still"] and not o["neck_busy"])
                talk = [p for p in room.people_from_head() if p[2]]
                if talk:
                    c["talk"] += 1
                    c["gaze"] += abs(talk[0][0] - hd.eye.yaw) <= 15.0
                    if abs(talk[0][0] - hd.eye.yaw) <= 15.0:  # (2026-12-06 11:38; the external review) the gaze's height when its bearing is right
                        c.setdefault("hgt", []).append(abs(talk[0][1] - hd.eye.pitch))
                    c["head"] += abs(talk[0][0]) <= 15.0
            c["sac"] += getattr(hd.eye, "sac_count", 0)
            c["neck"] += hd.neck_moves
            if hasattr(room, "caught"):
                c["caught"] = c.get("caught", 0) + room.caught
                c["reach_s"] = c.get("reach_s", 0.0) + room.prey_seconds
                c["silent"] = c.get("silent", 0) + getattr(room, "caught_silent", 0)
                c["sil_sum"], c["sil_n"] = c.get("sil_sum", 0.0) + getattr(room, "silent_sum", 0.0), c.get("sil_n", 0) + getattr(room, "silent_n", 0)
            if "J" in c:
                c["J"].append((c["jt"] / (int(TEST_MIN * 60 / DT) * DT / 60), c["jf"] / int(TEST_MIN * 60 / DT), c["ja"] / int(TEST_MIN * 60 / DT)))
    P = np.array(c["pred"]) if len(c["pred"]) > 30 else None
    out = {"talk_steps": c["talk"], "gaze_on_talker": round(c["gaze"] / max(1, c["talk"]), 3), "head_on_talker": round(c["head"] / max(1, c["talk"]), 3),
           "all_at_rest": round(c["still"] / c["steps"], 2), "driven_saccades_per_s": round(c["sac"] / (c["steps"] * DT), 2),
           "neck_moves_per_min": round(c["neck"] / (c["steps"] * DT / 60), 1),
           "reflex_slope": round(float(np.polyfit(P[:, 0], P[:, 1], 1)[0]), 2) if P is not None else None, **h.knowledge(),
           **({"height_error_deg": round(float(np.mean(c["hgt"])), 1)} if c.get("hgt") else {}),
           **({"caught_per_min": round(c["caught"] / (c["steps"] * DT / 60), 2), "prey_in_reach": round(c["reach_s"] / (c["steps"] * DT), 2),
               "caught_silent_per_min": round(c["silent"] / (c["steps"] * DT / 60), 2), "prey_silent_share": round(c["sil_sum"] / max(1, c["sil_n"]), 2)} if "caught" in c else {}),
           **({"neck_travel_deg_min": round(float(np.mean([j[0] for j in c["J"]])), 0), "time_fatigued": round(float(np.mean([j[1] for j in c["J"]])), 3),
               "time_aching": round(float(np.mean([j[2] for j in c["J"]])), 3)} if c.get("J") else {})}
    res[name] = out
    say(name, out)


def sound_map(h, seed, minutes=3.0, swap=False):
    """The sound's map read directly, the eye held at -15, 0 and +15 degrees in its orbit, the neck facing four ways."""
    hd = copy.deepcopy(h)
    hd.eye.learning, hd.eye.vision, hd.eye.hearing = False, False, True
    room, e = Room(seed, ears_only=True), hd.eye
    room.swap_ears = swap
    gx, gy = e.grid
    cols, got, floor, n = e.cell_dx[0], [], None, int(minutes * 60 / DT)
    for i in range(n):
        room.set_head(90.0 * (i * 4 // n), 0.0)
        e.yaw = (-15.0, 0.0, 15.0)[(i * 12 // n) % 3]
        room.step()
        ild, level = room.ears()
        floor = level if floor is None else min(level, floor + 0.002)
        if level < floor + 1.0:
            continue
        talk = [p for p in room.people_from_head() if p[2]]
        _, snd, sc = e.salience(np.zeros(e.cell_dx.shape, np.float32), ild)
        if not talk or sc is None or snd.max() <= 0 or abs(talk[0][0]) > 60:
            continue
        got.append((float(cols[int(np.argmax(snd.reshape(gy, gx).max(0)))]), talk[0][0], e.yaw))
    G = np.array(got)
    if len(G) < 60 or G[:, 0].std() == 0:
        return {"n": len(G)}
    in_eye = G[:, 1] - G[:, 2]  # the talker's direction from the eye
    b = np.linalg.lstsq(np.stack([G[:, 1], G[:, 2], np.ones(len(G))], 1), G[:, 0], rcond=None)[0]
    off = np.abs(in_eye) > 5
    return {"n": len(G), "side_from_the_eye": round(float(np.mean(np.sign(G[off, 0]) == np.sign(in_eye[off]))), 2),
            "r_from_the_eye": round(float(np.corrcoef(G[:, 0], in_eye)[0, 1]), 2), "r_from_the_head": round(float(np.corrcoef(G[:, 0], G[:, 1])[0, 1]), 2),
            "eye_place_compensation": round(float(-b[1] / b[0]), 2) if abs(b[0]) > 1e-3 else None}


if __name__ == "__main__":
    res = {"seed": SEED, "eye_pos_cells": int(E("EYE_POS", 0)), "vor": E("VOR", "1")}
    size = {"grid": tuple(int(x) for x in E("GRID").split(","))} if E("GRID") else {}
    if E("N_DIR"):
        size["n_dir"] = int(E("N_DIR"))
    h = GazeHead(seed=SEED, eye_pos_cells=int(E("EYE_POS", 0)), head_centred=E("HEAD_CENTRED", "1") == "1", born_reflex=float(E("BORN_REFLEX")) if E("BORN_REFLEX") else None, **size)
    if E("NET"):  # (2026-12-12; docs/RESEARCH_CONNECTOME.md section 6) a wired network where the eye's map stands: worm | rewired | random
        from organic.worm_net import WormNet
        h.eye.net = WormNet(E("NET_DATA", "out/data/connectome/celegans_cook2019_herm"), seed=SEED, wiring=E("NET"), dt=h.eye.dt, t_ref=h.eye.T_REF, rate=float(E("NET_RATE", 0.05)), readout=E("NET_READOUT", "reach"))
    if E("SHEET"):  # (2026-12-12; docs/RESEARCH_NEUROGENESIS.md section 8) the eye's map born as a middle patch (columns,rows) that grows at its rim
        h.eye.grow_sheet(patch=tuple(int(x) for x in E("SHEET").split(",")), **({"day": float(E("SHEET_DAY"))} if E("SHEET_DAY") else {}), **({"rules": int(E("SHEET_RULES"))} if E("SHEET_RULES") else {}))
        # (2026-12-13; docs/RESEARCH_NEUROGENESIS.md section 11) the study's controls, all off in the standard head:
        # SHEET_DAY: the seconds that stand for a day (300 in the standard); SHEET_NO_DEATH=1: an unused young site is
        # kept; SHEET_SHUFFLE=1: what excites the free progenitors is dealt out among them at random at every step
        if E("SHEET_NO_DEATH") == "1":
            h.eye.sheet["no_death"] = True
        if E("SHEET_SHUFFLE") == "1":
            h.eye.sheet["shuffle"], h.eye.sheet["rng"] = True, np.random.default_rng(SEED + 4242)
        res["sheet rules"] = {k: h.eye.sheet.get(k) for k in ("rules", "commit", "leak", "hold_s", "syn", "window", "use_min", "theta", "points", "no_death", "shuffle")}
    # (2026-12-06 06:02) the map's activity gathered at the sites over a saccade's latency (organic/orient.py `sac_sum`).
    # (2026-12-06 06:57, Kris: "está bien empezar los datos desde cero si estos son mejores") the standard head from
    # now on; SAC_SUM=0 is the head as it was through 2026-12-05 (the paper's first draft)
    h.eye.sac_sum = float(E("SAC_SUM", 1))
    res["sac_sum"] = h.eye.sac_sum
    if E("HOLD_FLOOR"):  # (2026-12-09; docs/PAPER_DATA_V2.md) the floor under the fixation pool's hold, off in the standard head of the paper
        h.eye.hold_floor = float(E("HOLD_FLOOR"))
        res["hold_floor"] = h.eye.hold_floor
    if E("FACES"):
        # (2026-12-06 10:36; docs/RESEARCH_VALUE_AND_COST.md 6.6) FACES=1: the room's people have eyes and face
        # somebody, and the head has a fovea (organic/sim_room.py WORLD["faces"]); FACE_SENSE=1: the head has the
        # inborn answer to face-like patterns at its fovea (organic/face.py)
        import organic.sim_room as SRF
        SRF.WORLD["faces"] = True
        h.face_sense = E("FACE_SENSE") == "1"
        res["faces"] = {"in the room": True, "felt by the head": h.face_sense}
    if E("LEVEL"):  # (2026-12-06 13:56, 14:41) the neck's tilt returns to level over this many seconds (5 in the standard head; 0: never)
        h.level_tau = float(E("LEVEL"))
    if E("RECENTRE_V"):  # (2026-12-06 14:29, 14:41) a saccade with no reason to go up or down goes to the orbit's middle in height (on in the standard head; 0: off)
        h.eye.recentre_v = E("RECENTRE_V") == "1"
    if E("ROOM") in ("prey", "hunt"):
        res["prey world"] = {"rule of catching": E("PREY_RULE", "hold"), "prey speed x": float(E("PREY_SPEED", 1)), "share buzzing": float(E("PREY_SOUNDING", 0.5))}
    res["posture"] = {"tilt returns to level (s)": getattr(h, "level_tau", 0.0), "sound saccades go to the orbit's middle in height": bool(getattr(h.eye, "recentre_v", False))}
    if E("SUBUNITS"):  # (2026-12-06 18:09, 18:59) a site reads its field at n x n points and pools their changes (organic/orient.py `sub_n`; SUB_POOL max or mean); 3 and max in the standard head, 0: one point, the eye through 2026-12-06 18:00
        h.eye.reaff.sub_n, h.eye.reaff.sub_pool = int(E("SUBUNITS")), E("SUB_POOL", "max")
    if E("LEAD") == "1":  # (2026-12-06 16:53) a saccade to a thing seen moving goes ahead of it, by a lead it learns (organic/orient.py `lead`)
        h.eye.lead, h.eye.lead_wait, h.eye.lead_rate = 0.0, 8, float(E("LEAD_RATE", 0.01))  # (2026-12-06 23:18) the slow lesson: at 0.05 the weight walked (docs/RESEARCH_LADDER_PREY.md sections 30-31)
    if E("RECENTRE"):  # (2026-12-06 13:56) spontaneous saccades lean toward the orbit's middle
        h.eye.recentre = float(E("RECENTRE"))
    if E("STORE"):
        # (2026-12-06 11:46; docs/RESEARCH_LADDER_PREY.md section 9) STORE=1: the head has a store of energy and so a
        # hunger. Given, as properties of the body: what living costs a minute (STORE_BASAL), what the neck's
        # movement costs a minute at full effort (STORE_MOVE), what a prey gives (STORE_PREY), and the store at birth
        h.store = {"E": float(E("STORE_BORN", 0.6)), "basal": float(E("STORE_BASAL", 0.03)), "move": float(E("STORE_MOVE", 0.03)), "prey": float(E("STORE_PREY", 0.05)),
                   "eaten": 0, "spent_moving": 0.0, "t": 0.0, "log": []}
        res["store"] = {k: h.store[k] for k in ("E", "basal", "move", "prey")}
        # (2026-12-06 13:13) the need cell and its four given synapses, said as units and connections: one cell whose
        # activity is how empty the store is (a sense of the body, as the neck's afferents are), projecting onto the
        # level of the map's competition, the rhythm of spontaneous saccades, what the neck's ache counts for and
        # what the eye's strain at its orbit's edge counts for. None of the four is learned.
        h.eye.need_w, h.need_w = {"level": -1.0, "hold": -1.0}, {"ache": -1.0, "edge": 2.0}
        res["store"]["need cell"] = {"units": 1, "given synapses": {**h.eye.need_w, **h.need_w}, "learned synapses": 0}
    if E("RANGE") or E("JOINT"):
        # (2026-12-06 08:08; docs/RESEARCH_VALUE_AND_COST.md section 6, part 5) JOINT=1: the head carries the neck's
        # body as afferents (nothing acts on them); RANGE=1: and learns from them how far the eye goes alone
        import types
        from organic.body import NeckBody
        h.body, h._bf = NeckBody(seed=SEED, learn=False, consequences=False, brake=False), types.SimpleNamespace(v=np.zeros(2), pitch=0.0)
        h.learn_range = E("RANGE") == "1"
        res["joint"] = {"felt": True, "range learned": h.learn_range}
    # (2026-12-05 08:18) the head's size, counted: units (the map's sites, the ears' direction cells and bands, the
    # eye's and neck's motor and model units) and learned weights
    e_ = h.eye
    res["size"] = {"grid": list(e_.grid), "sites": int(e_.n), "direction_cells": int(e_.Wd.shape[0]), "ear_bands": int(e_.Wd.shape[1]),
                   "units": int(e_.n + e_.Wd.shape[0] + 2 * e_.Wd.shape[1] + 2 + 2 + h.re_n.F.shape[1] + e_.reaff.F.shape[1]),
                   "learned_weights": int(e_.M.size + e_.A.size + h.re_n.F.size + e_.reaff.F.size + h.Wn.size)}
    if getattr(h, "store", None) is not None:
        res["size"]["units"] += 1  # the need cell (2026-12-06 13:13)
    say("size", res["size"])
    res["born_reflex"] = E("BORN_REFLEX", "as the other maps (a third)")
    res["head_centred"] = E("HEAD_CENTRED", "1") == "1"
    if E("REFLEX") == "old":
        h.old_reflex()  # the head as it was through 2026-12-04 (organic/gaze_head.py)
    res["reflex"] = E("REFLEX", "mended 2026-12-05")
    h.feel_turn = E("FEEL_TURN", "1") == "1"  # (2026-12-05 04:02) the neck feels its turn: a following ends of its own (organic/gaze_head.py)
    res["feel_turn"] = h.feel_turn
    h.neck_latency, h.eye_free = float(E("NECK_LAT", 0)), E("EYE_FREE", "1") == "1"  # (2026-12-05 04:45) options (organic/gaze_head.py)
    res["neck_latency"], res["eye_free"] = h.neck_latency, h.eye_free
    h.turn_noise_cv, h.turn_gain = float(E("TURN_NOISE", 0)), float(E("TURN_GAIN", 1))  # (2026-12-05 12:52) an imperfect sense of the neck's turn
    res["turn_noise_cv"], res["turn_gain"] = h.turn_noise_cv, h.turn_gain
    if E("BIND") == "sync":
        h.eye.bind_sync = True  # the sound's map taught by what moves in time with the sound (organic/gaze_head.py, organic/orient.py)
    res["bind"] = E("BIND", "strongest change")
    h.teach_still = E("TEACH_STILL") == "1"  # (2026-12-05 23:28) no lesson for the sound's map while the neck feels itself turning
    res["teach_still"] = h.teach_still
    if E("NOD"):
        import organic.sim_room as SRM3
        SRM3.WORLD["nod"] = E("NOD")  # "voice": the talkers move with their voice's loudness (organic/sim_room.py WORLD)
    res["world nod"] = E("NOD", "steady")
    if E("EARS"):
        # (2026-12-05 20:20; docs/RESEARCH_DEPTH.md D12) ears that also give the timing between them, in one of the two
        # codes animals use (organic/sim_room.py ear_code: "owl" or "mammal"); the sound's map takes them in beside the
        # cells of level
        import organic.sim_room as SRM2
        taus = SRM2.ear_code(E("EARS"))
        h.eye.A = np.zeros((h.eye.A.shape[0] + taus.size, h.eye.A.shape[1]), np.float32)
        res["ears"] = {"code": E("EARS"), "coincidence cells": int(taus.size), "delays of the first and last band (ms)": [[round(float(t) * 1e3, 3) for t in taus[0]], [round(float(t) * 1e3, 3) for t in taus[-1]]]}
        res["size"]["units"] += int(taus.size)
        res["size"]["learned_weights"] += int(taus.size * h.eye.A.shape[1])
        say("ears", res["ears"], "size", res["size"])
    if E("SCAFFOLD"):
        # (2026-12-05 16:25; docs/RESEARCH_DEPTH.md D4 step 2) more routes from the ears to the map than will be used,
        # and pruning (organic/orient.py grow_scaffold): which does the life keep?
        res["scaffold born"] = h.eye.grow_scaffold(int(E("SCAFFOLD")), lam=float(E("SCAFFOLD_LAM", 1.5)), seed=SEED, supply=float(E("SCAFFOLD_SUPPLY")) if E("SCAFFOLD_SUPPLY") else None,
                                                   stage_delay=float(E("SCAFFOLD_DELAY", 0)), silent=E("SCAFFOLD_SILENT") == "1", teach=E("SCAFFOLD_TEACH") == "1",
                                                   eye_place=int(E("SCAFFOLD_EYE", 0)), eye_direct=E("SCAFFOLD_EYE_DIRECT", "1") == "1", active=float(E("SCAFFOLD_ACTIVE", 0.2)), centre=E("SCAFFOLD_CENTRE") == "1")
        res["scaffold rules"] = {k: h.eye.scaffold[k] for k in ("lam", "supply", "stage_delay", "silent", "prune_frac", "patience", "remove_after", "teach", "active", "centre")}
        if h.eye.scaffold["teach"]:
            res["scaffold born"]["units between that the template reaches"] = int(h.eye.scaffold["taught"].sum())
        say("scaffold born", res["scaffold born"])
    if E("TRUST") == "1":
        # (2026-12-07; docs/RESEARCH_LADDER_PREY.md section 40) an option: the worth of each sense, learned where saccades land
        h.eye.trust = {"s": 0.5, "v": 0.5, "rate": 0.05, "n": 0, "found": 0}
    res["trust"] = E("TRUST") == "1"
    if E("OWN_FLOOR"):  # (2026-12-07; docs/RESEARCH_LADDER_PREY.md section 42) an option: sight's say is what stands out above sight's own level
        h.eye.own_floor = float(E("OWN_FLOOR"))
    res["own_floor"] = E("OWN_FLOOR")
    if E("TEACH_GATE") == "1":  # (2026-12-07; docs/RESEARCH_LADDER_PREY.md section 46) an option: nothing is taught or fades under a quality of picture
        h.eye.reaff.teach_gate = h.re_n.teach_gate = (2.0, 4.0)
    res["teach_gate"] = E("TEACH_GATE") == "1"
    if E("FIELD"):
        h.reflex_by_elevation(int(E("FIELD")))  # (2026-12-05 04:06) an option: the reflex's weights in sets by the gaze's elevation
    res["reflex_field"] = E("FIELD")
    h.vor_on = E("VOR", "1") == "1"
    h.follow = E("FOLLOW", "smooth")  # (12:35) the neck following is the head (five lives of six at 0.31-0.36 in the dark; in steps 0.20-0.23 with one life lost)
    res["follow"] = h.follow
    def keep(tag, head):
        # (2026-12-05 08:18) KEEP=1: the head kept at this age (out/heads/, local, never in git) for filming it afterwards
        if E("KEEP") == "1":
            import pickle
            os.makedirs("out/heads", exist_ok=True)
            pickle.dump(head, open(f"out/heads/gaze_{E('KEEP_NAME', 's' + str(SEED))}_{tag}.pkl", "wb"))
    test("born", h, res)
    keep("born", h)
    res["raised"] = E("RAISED", "eyes, then eyes and ears")
    if E("RAISED") == "blind":
        # (2026-12-05 08:18) a sense never had: this head lives its whole life with the camera dark
        live(h, Room(SEED), EYES_MIN, vision=False, hearing=True)
        test("raised blind, first half: tested in the dark", h, res, vision=False)
        live(h, Room(SEED + 1), EARS_MIN, vision=False, hearing=True)
    elif E("RAISED") == "deaf":
        live(h, Room(SEED), EYES_MIN, hearing=False)
        test("lived with eyes, tested with eyes", h, res, hearing=False)
        live(h, Room(SEED + 1), EARS_MIN, hearing=False)
    else:
        live(h, Room(SEED), EYES_MIN, hearing=False)
        test("lived with eyes, tested with eyes", h, res, hearing=False)
        keep("eyes", h)
        if E("CURVE"):
            # (2026-12-05 11:50) the course of the life with ears: examined in the dark at ages fixed beforehand (and
            # the head kept at each, KEEP=1), for the curve of how orienting by ear comes about
            room2, age = Room(SEED + 1), 0.0
            test("ears' life: dark at 0 min", h, res, vision=False)
            keep("ears0", h)
            for a in [float(x) for x in E("CURVE").split(",")]:
                live(h, room2, a - age)
                age = a
                test(f"ears' life: dark at {a:g} min", h, res, vision=False)
                keep(f"ears{a:g}", h)
        else:
            # (2026-12-09; docs/PAPER_DATA_V2.md, the poor childhood) EARS_ROOM: the room of the half hour with ears, if
            # not the usual one (seed + 1); for reading whether a room or a head made a poor life
            live(h, Room(int(E("EARS_ROOM", SEED + 1))), EARS_MIN)
            res["ears_room"] = int(E("EARS_ROOM", SEED + 1))
    keep("adult", h)
    test("lived with eyes and ears, tested with both", h, res)
    if getattr(h, "store", None) is not None:
        res["store course"] = {"store and prey eaten so far, a reading a minute": h.store["log"], "eaten": int(h.store["eaten"]), "spent moving": round(h.store["spent_moving"], 3),
                               "minutes empty": int(sum(1 for s, _ in h.store["log"] if s <= 0.001))}
        say("store course", res["store course"])
    test("the same adult, ears off", h, res, hearing=False)
    test("camera dark", h, res, vision=False)
    test("control: camera dark, ears in another room", h, res, vision=False, wrong_ears=True)
    res["sound map"] = sound_map(h, 21_000 + 100 * SEED)
    say("sound map", res["sound map"])
    if E("SCAFFOLD"):
        from organic.depth import depth, graph_of_gaze_head
        sc = h.eye.scaffold
        A, B = h.eye.A, sc["B"]
        res["scaffold grown"] = {"direct": int(sc["m_dm"].sum()), "between to map": int(sc["m_im"].sum()), "units between alive": int(sc["alive"].sum()),
                                 "silent, direct": int(sc["s_dm"].sum()), "silent, between to map": int(sc["s_im"].sum()),
                                 **({"eye's place to map": int(sc["m_pm"].sum()), "eye's place to units alive": int((sc["m_pi"] & sc["alive"][None, :]).sum()),
                                     "weight on the sites, from the eye-place cells": round(float(np.abs(sc["P"]).sum()), 3)} if sc.get("P") is not None else {}),
                                 "weight on the sites, direct": round(float(np.abs(A).sum()), 3), "weight on the sites, through the units between": round(float(np.abs(B).sum()), 3),
                                 "course (minute, direct, between to map, units alive[, silent direct, silent between])": [(int(x[0] * DT / 60),) + tuple(x[1:]) for x in sc["pruned"][::10]]}
        say("scaffold grown", res["scaffold grown"])
        if h.eye.head_cols is None:  # (2026-12-08) the graph reader knows the map where the eye looks; with the head's columns the routes are read by cutting them (below)
            d = depth(graph_of_gaze_head(h), "ear")
            res["depth from the ear"] = {"to the effectors": d["to the effectors"], "first hop": {k: v["first"] for k, v in d.items() if v and "first" in v}}
            say("depth from the ear", res["depth from the ear"])
        for cut in ("direct", "between"):  # the adult examined in the dark with one of its routes cut
            hc = copy.deepcopy(h)
            hc.eye.route_cut = cut
            test(f"camera dark, the {cut} route cut", hc, res, vision=False)
    if E("SWAP_AGES"):
        # (2026-12-04 11:55) a sense changed: the ears' wires swapped; copies of the adult live on with them, examined
        # in the dark and by the sound's map read directly at ages fixed beforehand
        hc, age = copy.deepcopy(h), 0.0
        test("ears swapped: at once", hc, res, vision=False, swap=True)
        keep("swap0", hc)
        res["sound map, ears swapped: at once"] = sound_map(hc, 21_000 + 100 * SEED, swap=True)
        say("sound map, swapped, at once", res["sound map, ears swapped: at once"])
        for a in [float(x) for x in E("SWAP_AGES").split(",")]:
            r = Room(SEED + 2 + int(age))
            r.swap_ears = True
            live(hc, r, a - age)
            age = a
            test(f"ears swapped: after {a:g} min", hc, res, vision=False, swap=True)
            keep(f"swap{a:g}", hc)
            res[f"sound map, ears swapped: after {a:g} min"] = sound_map(hc, 21_000 + 100 * SEED, swap=True)
            say(f"sound map, swapped, after {a:g} min", res[f"sound map, ears swapped: after {a:g} min"])
    if E("BODIES"):
        # (2026-12-04 16:10) bodies never met, the rules fixed beforehand (the external review's priority 4): copies of
        # the adult wake in a changed body and live on; examined with both senses and by what they know of the body, at
        # once and at ages fixed beforehand. The six bodies were chosen before any was run; failures are kept.
        BODY = {"eye half as strong": lambda g: setattr(g.eye, "gain", 0.5), "eye half again as strong": lambda g: setattr(g.eye, "gain", 1.5),
                "neck half as strong": lambda g: setattr(g, "neck_gain", 0.5), "neck half again as strong": lambda g: setattr(g, "neck_gain", 1.5),
                "neck sluggish": lambda g: setattr(g, "neck_lag", 0.85),
                "orbit narrower": lambda g: (setattr(g.eye, "yaw_limit", 20.0), setattr(g.eye, "pitch_limit", 15.0), setattr(g, "orbit", np.array([20.0, 15.0]))),
                # (2026-12-05 15:42; Kris: the body's dimensions too) measures of the body itself (organic/sim_room.py BODY),
                # chosen before any was run: the ears half again as far apart (a head that grew); one ear plugged, 10 dB
                # (the ferret's earplug); a lens that magnifies 1.3 times (spectacles: the picture moves more for a turn)
                "ears half again as far apart": lambda g: SRM.BODY.update(ear_half=0.135),
                "one ear plugged": lambda g: SRM.BODY.update(ear_gain=(0.316, 1.0)),
                "a magnifying lens": lambda g: SRM.BODY.update(fovy=65.7),
                # (2026-12-06 08:08) a head three times heavier: every neck movement asks three times the effort of
                # its motor (people's heads loaded 3.3 times: Saglam, Lehnen & Glasauer 2011). Needs JOINT=1 or RANGE=1
                "neck three times heavier": lambda g: setattr(g.body, "load", 3.0)}
        import organic.sim_room as SRM

        def by_kind(g, label):
            # (2026-12-06 04:37) with ears that give timing beside level: the share of the map's synaptic weight on
            # the cells of level, and the sound's map read with each kind of cell alone (its correlation with the
            # talker's direction from the head), in the body as it now is: on which cells the map has come to rest
            nl, A = g.eye.Wd.shape[0], g.eye.A
            if A.shape[0] <= nl or getattr(g.eye, "scaffold", None) is not None:
                return
            out = {"share of the weight on the cells of level": round(float((A[:nl] ** 2).sum() / ((A ** 2).sum() + 1e-12)), 3)}
            for k, rows in (("cells of level alone", slice(nl, None)), ("coincidence cells alone", slice(0, nl))):
                g2 = copy.deepcopy(g)
                g2.eye.A[rows] = 0
                out[k] = sound_map(g2, 23_000 + 100 * SEED).get("r_from_the_head")
            res[f"{label}: the map by kind of cell"] = out
            say(f"{label}: the map by kind of cell", out)

        for bi, name in enumerate(E("BODIES").split(",") if E("BODIES") != "all" else list(BODY)):
            hc, age = copy.deepcopy(h), 0.0
            SRM.BODY.update(SRM.BODY_BORN)
            by_kind(hc, f"{name}: before")
            BODY[name](hc)
            test(f"{name}: at once", hc, res)
            by_kind(hc, f"{name}: at once")
            for a in [float(x) for x in E("BODY_AGES", "10,30,60").split(",")]:
                live(hc, Room(SEED + 40 + 10 * bi + int(age)), a - age)
                age = a
                test(f"{name}: after {a:g} min", hc, res)
                by_kind(hc, f"{name}: after {a:g} min")
        SRM.BODY.update(SRM.BODY_BORN)
    if E("ROOM") == "isaac":
        import organic.isaac_room as IR
        res["room"] = {"drawn_by": "Isaac Sim", "renders_a_picture": IR.IsaacRoom.RENDERS, "pictures": IR._SC["looks"], "gpu_hottest_C": IR._SC["hot"], "waited_for_the_gpu_s": IR._SC["waited"]}
        say("room", res["room"])
    os.makedirs("out/bench", exist_ok=True)
    open("out/bench/orient_gaze.jsonl", "a").write(json.dumps(res) + "\n")
    say("DONE")
