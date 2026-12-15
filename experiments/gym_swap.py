"""The ears swapped on a standard agent that learned to orient (2026-12-15; docs/RESEARCH_GYM.md section 4, stated
before any run). The head's own experiment (paper, "A sense changed"): copies of the adult live on with the ears'
wires exchanged and are examined in the dark at fixed ages; the head has no reward and is back in 120 minutes.

    .venv/bin/python experiments/gym_swap.py <agent, e.g. ppo_measure_s110_h1> <keep|none>

The kept agent (out/heads/gym_<agent>.zip) is examined with its ears swapped, frozen (age 0), then lives on 120
minutes with the ears swapped in rooms it never lived in (seed + 2 to seed + 5, thirty minutes each), learning as
it learned before: with its own reward ("keep") or with the reward taken away ("none": 0 on every step). At 10, 30,
60 and 120 minutes the head's examination with the ears swapped (camera dark, and its control). One row to
out/bench/gym_swap.jsonl. Nothing is saved of the agent after the swap.
"""
import json, os, sys, time

os.environ.setdefault("MUJOCO_GL", "egl"); os.environ.setdefault("SIM_HEADLIGHT", "0")
sys.path.insert(0, ".")
import torch
from gymnasium.wrappers import TimeLimit
from stable_baselines3 import PPO

from organic.gym_room import OrientRoomEnv, examine, DT

agent, kind = sys.argv[1], sys.argv[2]
MIN = [float(m) for m in os.environ.get("AGES", "10,30,60,120").split(",")]
OUT = os.environ.get("GYM_OUT", "out/bench/gym_swap.jsonl")
EXAM_MIN = float(os.environ.get("EXAM_MIN", 2.0))  # the head's examination: two minutes a room and start (less only for a smoke)
algo, reward, s, _ = agent.split("_")
seed = int(s[1:])
torch.set_num_threads(2)
T0 = time.time()
say = lambda *a: print(f"[{time.time() - T0:6.0f}s]", *a, flush=True)
row = {"agent": agent, "reward in the swapped life": reward if kind == "keep" else "none", "ages_min": MIN}
env = TimeLimit(OrientRoomEnv(seed=seed + 2, rooms=[seed + 2 + k for k in range(max(4, int(MIN[-1] // 30) + 1))], minutes_per_room=30.0,
                              reward=reward if kind == "keep" else "none", swap_ears=True), max_episode_steps=2400)
model = PPO.load(f"out/heads/gym_{agent}", env=env, device="cpu")
act = lambda obs: model.predict(obs, deterministic=True)[0]
exam = lambda: {"camera dark": examine(act, seed, vision=False, swap=True, minutes=EXAM_MIN), "control": examine(act, seed, vision=False, wrong_ears=True, swap=True, minutes=EXAM_MIN)}
row["immediately (frozen)"] = exam(); say("immediately", row["immediately (frozen)"])
lived = 0.0
for m in MIN:
    model.learn(total_timesteps=int((m - lived) * 60 / DT), reset_num_timesteps=False)
    lived = m
    inner = env.unwrapped
    row[f"{m:g} min"] = {**exam(), "steps lived": inner.t, "on the talker in the swapped life so far": round(inner.count["on"] / max(1, inner.count["talk"]), 3)}
    say(f"{m:g} min", row[f"{m:g} min"])
row["wall seconds"] = round(time.time() - T0)
open(OUT, "a").write(json.dumps(row) + "\n")
say("DONE")
