"""Stage 2a, the first lives (docs/RESEARCH_LADDER_PREY.md sections 47-48): an adult of the prey room is put in the
hunting room (a reach of half a metre; a body that advances in bouts, organic/hunt_room.py) and lives there an
hour, examined at ages fixed beforehand with both senses, with its ears off and with its camera dark.

    .venv/bin/python experiments/orient_hunt.py prey3f_s6 6 floor|learned|weak|roam

floor: no body commands (the head as it is, which cannot advance); learned: the body, its two gains born at a third
and learned; weak: the body, the gains left at a third.
"""
import copy, json, os, pickle, sys

import numpy as np

os.environ.setdefault("MUJOCO_GL", "egl"); os.environ.setdefault("SIM_HEADLIGHT", "0"); os.environ["JOINT"] = "1"; os.environ["HEAD_CENTRED"] = "1"; os.environ["ROOM"] = "hunt"
os.environ.setdefault("PREY_RULE", "touch")  # the strike: a prey within reach and in the fovea is taken at that step (section 48)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import experiments.orient_gaze as G  # noqa: E402

DT = G.DT
name, seed, kind = sys.argv[1], int(sys.argv[2]), sys.argv[3]
assert kind in ("floor", "learned", "weak", "roam", "lead", "after", "state", "state2")  # state2: the cell with both synapses (section 59);  # state: lead with the state cell in place of roam's timer (section 57);  # after: lead, and the body follows the eye's saccade (section 55)  # roam: the body with bouts of its own when nothing calls it (section 52), gains learned
WORLD = os.environ.get("HUNT_WORLD", "three fast prey")  # a label; the room itself is set by PREY_N and PREY_SPEED (section 52: "one slow prey" is PREY_N=1 PREY_SPEED=0.3)
AGES = [float(x) for x in os.environ.get("HUNT_AGES", "10,30,60").split(",")]
TEST_MIN = float(os.environ.get("TEST_MIN", 2))
OUT = os.environ.get("HUNT_OUT", "out/bench/orient_hunt.jsonl")
G.SEED = seed
h = copy.deepcopy(pickle.load(open(f"out/heads/gaze_{name}_adult.pkl", "rb")))
h.neck_yaw, h.vn, h.following, h.move, h.prev = 0.0, np.zeros(2), False, None, None
KIND = kind  # what the rows are called
if os.environ.get("HUNT_EYE_LEAD") == "1":  # (section 58) the eye's lead of a saccade, as LEAD=1 sets it in a life from birth; the rows' kind is `ahead`
    h.eye.lead, h.eye.lead_wait, h.eye.lead_rate = 0.0, 8, 0.01
    KIND = "ahead"
if os.environ.get("HUNT_STORE") == "1":  # (section 60) the store and the need cell as STORE=1 sets them, and a bout's cost; the need cut: held at a half
    h.store = {"E": 0.6, "basal": 0.03, "move": 0.03, "prey": 0.05, "trunk": 0.03, "eaten": 0, "spent_moving": 0.0, "t": 0.0, "log": []}
    h.eye.need_w, h.need_w = {"level": -1.0, "hold": -1.0}, {"ache": -1.0, "edge": 2.0}
    KIND = {"floor": "floor"}.get(kind, "fed")
    if os.environ.get("HUNT_NEED") == "cut":
        h.hunger_clamp, KIND = 0.5, "cut"
if os.environ.get("HUNT_EYE_LEAD") == "1" and os.environ.get("HUNT_STORE") == "1":
    KIND = "fed"  # with a store the row is named by HUNT_LABEL below
KIND = os.environ.get("HUNT_LABEL", KIND)  # (section 62) `standard`: the hunter as it stands; `timer`: the reference beside it
if os.environ.get("HUNT_SPOT") == "marks":  # (section 67) the sustained cells mark the place for the body and hold nothing
    h.spot = {"zone": True, "marks": True}
if os.environ.get("HUNT_FAR") == "1":  # (section 79) the far field: twelve wide cells around the eye's map
    h.far = {}
if os.environ.get("HUNT_OMS") == "1":  # (section 95) an object-motion surround on the eye's map
    h.oms = {}
if os.environ.get("HUNT_FLOOR") == "1":  # (section 74) the fixation pool holds only while it is itself active: the value of 2026-12-06, not tuned
    h.eye.hold_floor = 0.005
if os.environ.get("HUNT_MEM") == "1":  # (section 72) the memory response of the eye's map: one second, set once
    h.eye.mem = {"tau": 1.0}
    if os.environ.get("HUNT_MEM_SPEND") == "1":  # (section 91) the memory of a place spent by the saccade to it
        h.eye.mem["spend"] = True
if os.environ.get("HUNT_SPOT") == "zone":  # (section 66) the latch that also holds the eye: a reference only (the hunter starved)
    h.spot = {"zone": True}
if os.environ.get("HUNT_SPOT") == "1":  # (section 64) the whole-map dark-spot cell, a reference only; HUNT_HABIT=1: and the site that tires (5 s, back in 10 s)
    h.spot = {}
    if os.environ.get("HUNT_HABIT") == "1":
        h.eye.habit_tau, h.eye.habit_rec = 5.0, 10.0
if os.environ.get("TRUST") in ("over", "rest"):  # (sections 43, 115, 121) the worth of each sense, the third rule, as experiments/orient_prey_senses.py sets it
    h.eye.trust = {"rule": "need", "s": 0.05, "v": 0.05, "base": 0.05, "rate": 0.003, "base_rate": 0.02, "window": 4.0, "recover": 1200.0, "n": 0, "found": 0}
    if os.environ.get("TRUST") == "rest":  # (section 125) the drift back only while the sense's calls do not wait for an outcome
        h.eye.trust["rest"] = True
LIFE = {"caught": 0, "travel_m": 0.0, "bouts": 0, "longest_hold_on_nothing_s": 0.0, "bumps": 0, "strikes": 0, "flights": 0}
NEARLOG = {"read": [], "go": [], "reads_off_prey": 0, "go_off_prey": 0}  # (section 107, for reading) paired with the room's truth here only


def _prey_at(room, bearing):
    """(for reading) the true distance of the prey nearest a bearing from the body's midline, if within 10 degrees."""
    best = None
    for i in range(room.n):
        if room.gone[i] > 0:
            continue
        v = np.asarray(room.pos[i][:2], float) - room.head[:2]
        dev = abs((np.degrees(np.arctan2(v[1], v[0])) - room.heading - bearing + 180.0) % 360.0 - 180.0)
        if dev <= 10.0 and (best is None or dev < best[0]):
            best = (dev, float(np.linalg.norm(v)))
    return None if best is None else best[1]


def _near_rows():
    """(section 107, for reading) the life's near readings and strides against the true distance."""
    from scipy.stats import spearmanr
    rd = [(r, t) for r, t in NEARLOG["read"] if r is not None]
    out = {"near_reads_in_life (on prey, distance stood out, off prey)": [len(NEARLOG["read"]), len(rd), NEARLOG["reads_off_prey"]]}
    if len(rd) >= 10:
        a = np.array(rd)
        out["near_read_vs_true (rho, n)"] = [round(float(spearmanr(a[:, 0], a[:, 1])[0]), 3), len(rd)]
        out["near_read_median_by_true (under 0.8, 0.8-1.5, over 1.5 m)"] = [round(float(np.median(a[(a[:, 1] >= lo) & (a[:, 1] < hi), 0])), 2) if ((a[:, 1] >= lo) & (a[:, 1] < hi)).sum() else None for lo, hi in ((0, 0.8), (0.8, 1.5), (1.5, 99))]
    if NEARLOG.get("size_read"):
        out["size_read_in_bouts_toward_prey (share, bouts)"] = [round(NEARLOG["size_read"][0] / max(NEARLOG["size_read"][1], 1), 3), NEARLOG["size_read"][1]]
    g = [(s, t) for s, t in NEARLOG["go"] if s > 0]
    if len(g) >= 10:
        a = np.array(g)
        out["stride_vs_true (rho, n)"] = [round(float(spearmanr(a[:, 0], a[:, 1])[0]), 3), len(g)]
        out["stride_median_by_true (under 0.8, 0.8-1.5, over 1.5 m)"] = [round(float(np.median(a[(a[:, 1] >= lo) & (a[:, 1] < hi), 0])), 3) if ((a[:, 1] >= lo) & (a[:, 1] < hi)).sum() else None for lo, hi in ((0, 0.8), (0.8, 1.5), (1.5, 99))]
    return out
if kind != "floor":
    h.grow_body(learn=kind != "weak", roam=kind in ("roam", "lead", "after", "state", "state2"), lead=kind in ("lead", "after", "state", "state2"), after=kind == "after", state=kind in ("state", "state2"), rhythm=kind == "state2")  # lead: roam, and the eye goes first (section 54)
    if os.environ.get("HUNT_NEED_BODY") == "1":  # (section 65) the need cell's two synapses onto the body's own bouts
        h.trunk["need_w"] = {"pace": 1.0, "stride": 1.0}
    if os.environ.get("HUNT_STATE3") == "1" and h.trunk.get("state") is not None:  # (section 97) the state cell from its source
        h.trunk["state"]["src"] = {"T": 0.0, "S": 0.0, "a": 0.56, "every_min": 6.5, "half": 0.58}
    if os.environ.get("HUNT_TOUCH") == "1":  # (section 102) the crossed path from the touch cells onto the side pair
        h.trunk["touch"] = 2.0
    if os.environ.get("HUNT_NEAR") == "1":  # (section 107) the near cells, and the stride read from them
        h.trunk["near"] = {"pref": 0.25 * np.sqrt(2.0) ** np.arange(9), "width": 3.0, "tau": 1.0, "share": 0.105, "a": np.zeros(9), "watch": None}
    if os.environ.get("HUNT_SIZE") == "1":  # (section 109) the size cells, and the stride read from them
        from organic.prey_room import PREY as _PREY
        h.trunk["size"] = {"r": 1.0 * np.sqrt(2.0) ** np.arange(8), "R": float(_PREY["radius"]), "share": 0.105}
        if os.environ.get("HUNT_SIZE_FINE") == "1":  # (section 120) fifteen sizes over the same range, a quarter of an octave apart
            h.trunk["size"]["r"] = 1.0 * 2.0 ** (np.arange(15) / 4.0)
        if os.environ.get("HUNT_SIZE_TILE") == "1":  # (section 111) the size cells tile the retina around the place
            h.trunk["size"]["tile"] = True
        if os.environ.get("HUNT_SIZE_NOSTRIDE") == "1":  # (section 119) the fixed stride beside the graded one: size read for the strike only
            h.trunk["size"]["no_stride"] = True
    if os.environ.get("HUNT_BINOC") == "1":  # (section 130) two eyes at the head's sides; 22 cells join them, each at one disparity (prey from 2 m to 0.25 m)
        h.trunk["binoc"] = {"half": 0.09, "alpha": 2.6 * 1.1 ** np.arange(22), "share": 0.105, "floor": 3.0}  # the floor: set once from 130's check (a prey's answer is 7 and more at its 10th centile; an answer with no prey at the place is under 3)
    if os.environ.get("HUNT_STRIKE") == "1":  # (section 117) a strike of the hunter's own: aim within 10 degrees, reach the body's largest advance plus contact
        h.trunk["strike"] = {"aim": 10.0, "zone": 0.3 + 0.25}  # (section 118) the largest advance plus the room's stand-off, where contact now is
        if os.environ.get("HUNT_STRIKE_LEARN") == "1":  # (section 122) which sizes call a strike is learned from the strikes' ends
            n_ = len(h.trunk["binoc"]["alpha"]) if h.trunk.get("binoc") is not None else len(h.trunk["size"]["r"])  # (section 130) with two eyes the binocular cells call it
            if os.environ.get("HUNT_STRIKE_PAIR") == "1" and h.trunk.get("binoc") is not None and h.trunk.get("size") is not None:
                # (section 139) cells for a size (the middle eye's eight, or none) and a disparity together: 9 x 22 synapses
                h.trunk["strike"]["pair"] = len(h.trunk["size"]["r"]) + 1
                n_ = n_ * h.trunk["strike"]["pair"]
            h.trunk["strike"].update({"w": np.full(n_, 0.5), "rate": 0.1, "floor": 0.05, "go": 0.3, "n": np.zeros(n_, int), "hit": np.zeros(n_), "try": None})
            if os.environ.get("HUNT_STRIKE_HOLD") == "1":  # (section 145) the strike's cells hold the approach back
                h.trunk["strike"]["hold"] = True
    if os.environ.get("HUNT_VERGE") == "1" and h.trunk.get("binoc") is not None and h.trunk.get("strike") is not None:
        # (2026-12-13; section 148) the eyes converge as a state: three cells (zero, near, far) at the vergence that makes
        # matching places of the two eyes meet at the strike's zone; the zero or the near cell's win calls the strike;
        # nothing is learned (the learned call over 22 cells is the comparison)
        v_ = float(np.degrees(np.arctan(h.trunk["binoc"]["half"] / h.trunk["strike"]["zone"])))
        h.trunk["binoc"].update({"verge": v_, "alpha": np.array([v_, v_ * 1.1, v_ / 1.1]), "verge_sizes": [5, 6, 7], "verge_floor": 0.48})  # the three largest size cells: a prey at 0.61 m and nearer
        h.trunk["strike"].update({"w": np.array([1.0, 1.0, 0.0]), "rate": 0.0, "floor": 0.0, "go": 0.3, "n": np.zeros(3, int), "hit": np.zeros(3), "try": None})
        h.trunk["strike"].pop("pair", None)
    if os.environ.get("HUNT_FACE"):  # (section 144) the body advances toward a place only within this many degrees of its midline (15: the J-turn's angle)
        h.trunk["face"] = float(os.environ["HUNT_FACE"])
    if os.environ.get("HUNT_OWN") == "1":  # (section 82) the body's own bouts from the larva's circuit
        h.trunk["gen"] = {"v": 0.0, "pair": [0.6, 0.0, 0.0, 0.0], "side": 1.0}


def exam(stage, clamp=None, senses=int(os.environ.get("HUNT_SENSES", 3))):  # HUNT_SENSES=2: both senses and ears off only
    for sense, kw in (("both senses", {}), ("ears off", {"hearing": False}), ("camera dark", {"vision": False}))[:senses]:
        c = {"looks": [0, 0], "stays": [0, 0], "steps": 0, "caught": 0, "silent": 0, "reach": 0.0, "bouts": 0, "travel": 0.0, "turned": 0.0, "bumps": 0, "dist": [], "dist_buzz": [], "gaze": 0, "talk": 0, "stop": 0, "sac": 0, "pred": [], "pred_neck": [], "calls": {}, "x": [0.0, 0], "still": [0, 0], "runs": []}
        for j in range(4):
            for start in (0.0, 180.0):
                hd = copy.deepcopy(h)
                hd.eye.vision, hd.eye.hearing = kw.get("vision", True), kw.get("hearing", True)
                if clamp is not None:
                    hd.hunger_clamp = clamp  # the need held for this examination
                hd.neck_yaw, hd.prev, hd.eye.sac_count = 0.0, None, 0
                own0_, tp0_, ts0_ = hd.trunk.get("own", 0), hd.trunk.get("tpairs", 0), hd.trunk.get("tsame", 0)
                room = G.Room(9_000 + 10 * seed + j)
                room.heading = start
                lastp, run = {}, 0
                on_prev, open_ = {}, []  # (section 72) looks on a prey beyond reach, each followed for five seconds
                stay_ = {}
                for _ in range(int(TEST_MIN * 60 / DT)):
                    y0 = room.heading + hd.neck_yaw
                    hd.step(room, learn=False)
                    c["steps"] += 1
                    Pk = room.people_from_head()
                    for i in range(room.n):
                        on_ = bool(room.gone[i] <= 0 and abs((Pk[i][0] - hd.eye.yaw + 180) % 360 - 180) <= hd.eye.fovea and abs(Pk[i][1] - hd.eye.pitch) <= hd.eye.fovea)
                        if on_ and not on_prev.get(i, False) and float(np.linalg.norm(np.array(room.pos[i][:2], float) - np.array(room.head[:2], float))) > 0.5:
                            open_.append([i, 0])
                        on_prev[i] = on_
                    for i in range(room.n):  # (section 79) stays of a prey within reach, and how they end
                        d3_ = float(np.linalg.norm(np.array([room.pos[i][0], room.pos[i][1], room.z[i]]) - room.head)) if room.gone[i] <= 0 else 999.0
                        if d3_ <= 0.5:
                            stay_[i] = True
                        elif stay_.pop(i, False):
                            c["stays"][0] += 1; c["stays"][1] += int(room.gone[i] > 0)
                    for L_ in list(open_):
                        L_[1] += 1
                        if room.gone[L_[0]] > 0:
                            c["looks"][0] += 1; c["looks"][1] += 1; open_.remove(L_)
                        elif L_[1] >= int(5.0 / DT):
                            c["looks"][0] += 1; open_.remove(L_)
                    # (section 64) a still prey at the gaze: is a place standing out? and how long the gaze stays on a prey
                    Pg = room.people_from_head()
                    offg = [(float(np.hypot((Pg[i][0] - hd.eye.yaw + 180) % 360 - 180, Pg[i][1] - hd.eye.pitch)), i) for i in range(room.n) if room.gone[i] <= 0]
                    og, ig = min(offg) if offg else (999.0, -1)
                    posg = np.array(room.pos[ig], float) if ig >= 0 else None
                    stillg = ig >= 0 and ig in lastp and float(np.linalg.norm(posg - lastp[ig])) <= 1e-4
                    lastp = {i: np.array(room.pos[i], float) for i in range(room.n) if room.gone[i] <= 0}
                    restg = float(np.linalg.norm(hd.eye.v)) < 5.0 and getattr(hd.eye, "sac_left", 0.0) <= 1e-9 and not getattr(room, "bout_on", False) and float(np.linalg.norm(hd.vn)) < 5.0
                    if og <= 10.0 and stillg and restg:
                        c["still"][0] += 1; c["still"][1] += getattr(hd.eye, "locus", None) is not None
                    if og <= 10.0:
                        run += 1
                    elif run:
                        c["runs"].append(run * DT); run = 0
                    turn = (room.heading + hd.neck_yaw - y0 + 180.0) % 360.0 - 180.0  # the head's turn in the room this step
                    if abs(turn) > 0.2:
                        c["pred"].append((turn, float(hd.re_n.s[0])))
                        if not (room.bout_on or abs(room.felt[0]) > 1e-9):  # the neck alone turned the head (2026-12-08: in a bout the
                            c["pred_neck"].append((turn, float(hd.re_n.s[0])))  # body began of itself the head is carried with no neck command, and the slope over all steps reads low: section 52, read so far)
                    d = [float(np.linalg.norm(np.array([room.pos[i][0], room.pos[i][1], room.z[i]]) - room.head)) for i in range(room.n) if room.gone[i] <= 0]
                    if d:
                        c["dist"].append(min(d))
                    P = room.people_from_head()
                    talk = [i for i in range(room.n) if P[i][2]]
                    if talk:
                        i = talk[0]
                        c["talk"] += 1
                        c["gaze"] += abs(P[i][0] - hd.eye.yaw) <= 15.0
                        c["dist_buzz"].append(float(np.linalg.norm(np.array([room.pos[i][0], room.pos[i][1], room.z[i]]) - room.head)))
                    c["stop"] += hd.trunk is not None and abs(hd.neck_yaw) >= hd.trunk["stop"] - 1e-6
                if run:
                    c["runs"].append(run * DT)
                c["caught"] += room.caught; c["silent"] += room.caught_silent; c["reach"] += room.prey_seconds
                c["bouts"] += room.bouts; c["travel"] += room.travel; c["turned"] += room.turned; c["bumps"] += room.bumps; c["strikes"] = c.get("strikes", 0) + getattr(room, "strikes", 0)
                c["sac"] += getattr(hd.eye, "sac_count", 0)
                c["ownb"] = c.get("ownb", 0) + hd.trunk.get("own", 0) - own0_
                c["tp"] = c.get("tp", 0) + hd.trunk.get("tpairs", 0) - tp0_; c["ts"] = c.get("ts", 0) + hd.trunk.get("tsame", 0) - ts0_
                if hd.trunk is not None and hd.trunk.get("state") is not None:  # the state cell's activity over this examination
                    c["x"][0] += hd.trunk["state"]["sum"] - h.trunk["state"]["sum"]; c["x"][1] += hd.trunk["state"]["n"] - h.trunk["state"]["n"]
                if hd.trunk is not None and "calls" in hd.trunk:  # called bouts by kind in this examination (and steps waited for the eye)
                    for q, v in hd.trunk["calls"].items():
                        c["calls"][q] = c["calls"].get(q, 0) + v - h.trunk["calls"].get(q, 0)
        mins = c["steps"] * DT / 60
        k = h.knowledge()
        out = {"adult": name, "world": WORLD, "prey": int(os.environ.get("PREY_N", 3)), "prey speed x": float(os.environ.get("PREY_SPEED", 1)), "kind": KIND, "stage": stage, "sense": sense, "caught_per_min": round(c["caught"] / mins, 2), "caught_silent_per_min": round(c["silent"] / mins, 2),
               "prey_in_reach": round(c["reach"] / (c["steps"] * DT), 3), "nearest_prey_m": round(float(np.mean(c["dist"])), 2) if c["dist"] else None,
               "buzzing_prey_m": round(float(np.mean(c["dist_buzz"])), 2) if c["dist_buzz"] else None, "gaze_on_buzzing": round(c["gaze"] / max(1, c["talk"]), 3),
               "bouts_per_min": round(c["bouts"] / mins, 1), "travel_m_per_min": round(c["travel"] / mins, 2), "body_turn_deg_per_min": round(c["turned"] / mins, 0),
               "bumps_per_min": round(c["bumps"] / mins, 1), "strikes_per_min": round(c.get("strikes", 0) / mins, 2), "caught_per_strike": (round(c["caught"] / c["strikes"], 3) if c.get("strikes") else None), "own_bouts_per_min": round(c.get("ownb", 0) / mins, 1),
               "touch_heading_away_2s_in_life (share, bumps)": ([round(h.trunk["touch_heading"][0] / h.trunk["touch_heading"][1], 3), h.trunk["touch_heading"][1]] if (h.trunk is not None and h.trunk.get("touch_heading") and h.trunk["touch_heading"][1]) else None), "escapes_in_life": (h.trunk.get("escapes", 0) if h.trunk is not None else None),  # (section 102)
               "touch_turns_away_in_life (share, bumps)": ([round(h.trunk["touch_turns"][0] / h.trunk["touch_turns"][1], 3), h.trunk["touch_turns"][1]] if (h.trunk is not None and h.trunk.get("touch_turns") and h.trunk["touch_turns"][1]) else None),  # (section 102)
               "own_turns_same_side (share, pairs)": [round(c.get("ts", 0) / c["tp"], 3) if c.get("tp") else None, c.get("tp", 0)], "neck_at_stop": round(c["stop"] / c["steps"], 3), "driven_saccades_per_s": round(c["sac"] / (c["steps"] * DT), 2),
               "body_gains (turn, advance)": [round(float(x), 3) for x in h.trunk["W"]] if h.trunk is not None else None, "body_lessons": h.trunk["lessons"] if h.trunk is not None else None, "own_bouts": h.trunk.get("own") if h.trunk is not None else None, "calls_in_exam": c["calls"] or None,
               "still_prey_at_gaze_marked": [round(c["still"][1] / c["still"][0], 3) if c["still"][0] else None, c["still"][0]],
               "stays_within_reach_ending_in_a_catch (share, stays)": [round(c["stays"][1] / c["stays"][0], 3) if c["stays"][0] else None, c["stays"][0]],
               "looked_prey_caught_in_5s (share, looks)": [round(c["looks"][1] / c["looks"][0], 3) if c["looks"][0] else None, c["looks"][0]],
               "gaze_on_prey_stretch_s (median, longest)": [round(float(np.median(c["runs"])), 2), round(float(max(c["runs"])), 2)] if c["runs"] else None,
               **({"store": round(h.store["E"], 3), "store_every_10_min": [x[0] for x in h.store["log"][9::10]], "eaten_in_life": int(h.store["eaten"]), "minutes_empty": round(h.store.get("empty_s", 0.0) / 60.0, 1),
                   "spent_on_bouts": round(h.store.get("spent_trunk", 0.0), 3), "need_held": clamp if clamp is not None else getattr(h, "hunger_clamp", None)} if getattr(h, "store", None) is not None else {}),
               "life_so_far": {k: round(v, 1) for k, v in LIFE.items()}, "strike_synapses": ([round(float(x), 2) for x in h.trunk["strike"]["w"]] if (h.trunk.get("strike") or {}).get("w") is not None else None), "strikes_by_cell (made, caught)": ([[int(a), int(c)] for a, c in zip(h.trunk["strike"]["n"], h.trunk["strike"]["hit"])] if (h.trunk.get("strike") or {}).get("w") is not None else None), "trust (sound, sight, base)": ([round(float(h.eye.trust[q]), 3) for q in ("s", "v", "base")] if getattr(h.eye, "trust", None) is not None else None), "trust_rest_min (sound, sight)": ([round(h.eye.trust.get(q, 0.0) / 60.0, 1) for q in ("rest_s", "rest_v")] if (getattr(h.eye, "trust", None) or {}).get("rest") else None), **_near_rows(),"eye_lead_weight": round(float(h.eye.lead), 2) if getattr(h.eye, "lead", None) is not None else None, "state_cell_mean": round(c["x"][0] / c["x"][1], 3) if c["x"][1] else None,
               **{q: k.get(q) for q in ("eye_map_slope_yaw", "eye_model_slope", "neck_gain_yaw")}, "reflex_slope": round(float(np.polyfit(np.array(c["pred"])[:, 0], np.array(c["pred"])[:, 1], 1)[0]), 2) if len(c["pred"]) > 30 else None,
               "reflex_slope_neck_alone": round(float(np.polyfit(np.array(c["pred_neck"])[:, 0], np.array(c["pred_neck"])[:, 1], 1)[0]), 2) if len(c["pred_neck"]) > 30 else None}
        print(json.dumps(out), flush=True)
        open(OUT, "a").write(json.dumps(out) + "\n")


exam("at once")
age = 0.0
for a in AGES:
    room = G.Room(seed + 800 + int(os.environ.get("HUNT_ROOM_SHIFT", 0)) + int(a))  # (section 99) HUNT_ROOM_SHIFT: other rooms of the same world
    hold_ = 0
    for _ in range(int((a - age) * 60 / DT)):
        h.step(room, learn=True)
        if h.trunk is not None:  # (section 107, for reading) the near readings and the strides asked, against the truth
            nr_ = h.trunk.get("near")
            for r_, b1_ in (nr_.pop("log", []) if nr_ is not None else []):
                t_ = _prey_at(room, b1_)
                if t_ is None:
                    NEARLOG["reads_off_prey"] += 1
                else:
                    NEARLOG["read"].append((r_, t_))
            for g_, br_, sr_ in h.trunk.pop("go_log", []):
                t_ = _prey_at(room, br_)
                if t_ is None:
                    NEARLOG["go_off_prey"] += 1
                else:
                    NEARLOG["go"].append((g_, t_))
                    if sr_ is not None and g_ > 0:  # (section 109) bouts toward a prey with a stride: was a size read?
                        NEARLOG.setdefault("size_read", [0, 0]); NEARLOG["size_read"][0] += int(sr_); NEARLOG["size_read"][1] += 1
        # (section 66) the eye held by a place inside its fixation zone with no prey within 10 degrees of the gaze
        lc_ = getattr(h.eye, "locus", None)
        if lc_ is not None and abs(lc_[0]) <= h.eye.fovea and abs(lc_[1]) <= h.eye.fovea:
            Pl_ = room.people_from_head()
            near_ = any(np.hypot((Pl_[i][0] - h.eye.yaw + 180) % 360 - 180, Pl_[i][1] - h.eye.pitch) <= 10.0 for i in range(room.n) if room.gone[i] <= 0)
            hold_ = 0 if near_ else hold_ + 1
        elif not getattr(room, "bout_on", False):
            hold_ = 0
        LIFE["longest_hold_on_nothing_s"] = max(LIFE["longest_hold_on_nothing_s"], hold_ * DT)
    LIFE["caught"] += room.caught; LIFE["travel_m"] += room.travel; LIFE["bouts"] += room.bouts; LIFE["bumps"] += room.bumps; LIFE["strikes"] += getattr(room, "strikes", 0); LIFE["flights"] += getattr(room, "flights", 0)
    age = a
    exam(f"after {a:g} min")
if os.environ.get("HUNT_STORE") == "1" and KIND in ("fed", "standard", "rests"):  # the need held high and low in the same adult (both senses)
    exam(f"after {age:g} min, need 0.9", clamp=0.9, senses=1)
    exam(f"after {age:g} min, need 0.1", clamp=0.1, senses=1)
if os.environ.get("HUNT_KEEP"):  # the adult kept for later readings (out/heads is not in git)
    pickle.dump(h, open(f"out/heads/hunt_{os.environ['HUNT_KEEP']}_{KIND}_{name}.pkl", "wb"))
print("DONE", flush=True)
