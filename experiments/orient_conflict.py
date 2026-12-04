"""Which cue governs the turn: what sounds or what moves? (2026-12-04 00:45; the external review; organic/sim_room.py
scene "conflict".)

Two people: one stands still and talks, without nodding; the other walks about in silence; they change roles every 45
s. The head is raised as always (30 minutes with eyes, 30 with eyes and ears, in the ordinary rooms where talkers nod
and everyone walks), with its eye fed consecutive frames and the learned cancellation of its own movement (or the
room's gift, GIFT=1). Then it is examined in conflict rooms it never lived in, learning off, with both senses, with
eyes only, and in the dark. Read, while someone talks: the share of time the talker is within +-15 degrees, and the
walker; after each utterance's onset, whether the first turn goes toward the talker's side, its latency, and the time
until the talker is in front (within the utterance); and how long a stay with the talker in front lasts.

    SEED=0 python experiments/orient_conflict.py
"""
import copy, json, os, sys, time
import numpy as np
os.environ.setdefault("MUJOCO_GL", "egl")
sys.path.insert(0, os.getcwd())
from organic.orient import Reafference  # noqa: E402
from organic.sim_room import SimRoom, DT  # noqa: E402
import experiments.orient_sim as OS  # noqa: E402

E = os.environ.get
SEED, GIFT = int(E("SEED", 0)), E("GIFT", "0") == "1"
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731


def exam(h, **kw):
    R = {"talk": 0, "talker": 0, "walker": 0, "first": [], "lat": [], "acq": [], "stays": []}
    S = {"was": -1, "t": 0.0, "side": 0.0, "first": None, "acq": None, "stay": 0}

    def hook(hd, room):
        ppl = room.people_from_head()
        tk = room.talking_now
        if tk >= 0:
            az_t, az_w = ppl[tk][0], ppl[1 - tk][0]
            if S["was"] < 0:  # an utterance begins
                S.update(t=0.0, side=np.sign(az_t), first=None, acq=None, far=abs(az_t) > 30)
            S["t"] += DT
            R["talk"] += 1
            on = abs(az_t) <= hd.fovea
            R["talker"] += on
            R["walker"] += abs(az_w) <= hd.fovea
            if S["first"] is None and abs(hd.v[0]) > 10:
                S["first"] = (float(np.sign(hd.v[0]) == S["side"]), S["t"])
            if on and S["acq"] is None:
                S["acq"] = S["t"]
            if on:
                S["stay"] += 1
            elif S["stay"]:
                R["stays"].append(S["stay"] * DT)
                S["stay"] = 0
        elif S["was"] >= 0:  # it ended
            if S.get("far"):
                if S["first"] is not None:
                    R["first"].append(S["first"][0])
                    R["lat"].append(S["first"][1])
                R["acq"].append(S["acq"] if S["acq"] is not None else np.nan)
            if S["stay"]:
                R["stays"].append(S["stay"] * DT)
                S["stay"] = 0
        S["was"] = tk

    for k in range(4):
        for y0 in (0.0, 120.0, 240.0):
            hd = copy.deepcopy(h)
            hd.yaw, hd.pitch, hd.v = y0, 0.0, np.zeros(2, np.float32)
            S.update(was=-1, stay=0)
            st = {"steps": 0, "stop": 0, "any": 0, "talk": 0, "on": 0, "on2": 0, "hook": hook}
            OS.live(hd, SimRoom(seed=30_000 + 100 * SEED + k, scene="conflict", nod=False), 3.0, learn=False, stats=st, **kw)
    acq = np.array(R["acq"], float)
    return {"talker_in_front": round(R["talker"] / max(1, R["talk"]), 3), "walker_in_front": round(R["walker"] / max(1, R["talk"]), 3),
            "utterances_begun_far": len(acq), "first_turn_toward_talker": round(float(np.mean(R["first"])), 2) if R["first"] else None,
            "first_turn_latency_s": round(float(np.median(R["lat"])), 2) if R["lat"] else None,
            "talker_reached_within_utterance": round(float(np.mean(~np.isnan(acq))), 2) if len(acq) else None,
            "time_to_reach_s": round(float(np.nanmedian(acq)), 2) if np.any(~np.isnan(acq)) else None,
            "stay_with_talker_s": round(float(np.median(R["stays"])), 2) if R["stays"] else None}


if __name__ == "__main__":
    h = OS.make_head()
    h.reaff = None if GIFT else Reafference()
    OS.live(h, SimRoom(seed=SEED), 30, learn=True, hearing=False)
    OS.live(h, SimRoom(seed=SEED + 1), 30, learn=True)
    res = {"seed": SEED, "gift": GIFT}
    for name, kw in (("both senses", {}), ("eyes only", {"hearing": False}), ("camera dark", {"vision": False})):
        res[name] = exam(h, **kw)
        say(name, res[name])
    open("out/bench/orient_conflict.jsonl", "a").write(json.dumps(res) + "\n")
    say("DONE")
