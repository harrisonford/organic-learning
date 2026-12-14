"""A standard reinforcement-learning agent lives in the orienting room and takes the head's examination
(2026-12-14; docs/RESEARCH_GYM.md: the design and what was stated before any run).

    .venv/bin/python experiments/gym_rl.py <ppo|sac> <measure|distance> <seed> <hours>
    .venv/bin/python experiments/gym_rl.py random 0 <seed> 0          # the agent that acts at random (the floor)

The agent: Stable-Baselines3's PPO or SAC with the library's own settings and a multilayer perceptron (nothing
tuned), on the head's senses' front ends (organic/gym_room.py). Its life: `hours` hours with eyes and ears in rooms
seed, seed + 1, ... (thirty minutes each), rewarded at every step. Its examination: the head's (four rooms, two
starts, two minutes, nothing learned), with both senses, with the ears off, in the dark, and in the dark with the
ears of another room. One row to out/bench/gym_rl.jsonl; the agent kept in out/heads/ (local, never in git).
"""
import json, os, sys, time

os.environ.setdefault("MUJOCO_GL", "egl"); os.environ.setdefault("SIM_HEADLIGHT", "0")
sys.path.insert(0, ".")
import numpy as np
import torch
from gymnasium.wrappers import TimeLimit

from organic.gym_room import OrientRoomEnv, examine, DT

algo, reward, seed, hours = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
OUT = os.environ.get("GYM_OUT", "out/bench/gym_rl.jsonl")
name = f"{algo}_{reward}_s{seed}_h{hours:g}"
torch.set_num_threads(2)
T0 = time.time()
say = lambda *a: print(f"[{time.time() - T0:6.0f}s]", *a, flush=True)
steps = int(hours * 3600 / DT)
row = {"agent": name, "algo": algo, "reward": reward, "seed": seed, "hours": hours, "steps": steps}

if algo == "random":
    rng = np.random.default_rng(seed)
    act = lambda obs: rng.uniform(-1, 1, 3).astype(np.float32)
else:
    from stable_baselines3 import PPO, SAC
    env = TimeLimit(OrientRoomEnv(seed=seed, rooms=[seed + k for k in range(max(2, int(np.ceil(hours * 2))))], minutes_per_room=30.0, reward=reward), max_episode_steps=2400)
    if algo == "ppo":
        model = PPO("MlpPolicy", env, seed=seed, device="cpu", verbose=0)
    elif algo == "sac":
        model = SAC("MlpPolicy", env, seed=seed, device="cpu", verbose=0, buffer_size=min(steps, 200_000))  # the library's 1,000,000 would take 2.7 GB of memory here
    else:
        raise SystemExit("ppo | sac | random")
    say("living", name, steps, "steps")
    model.learn(total_timesteps=steps)
    inner = env.unwrapped
    row["life"] = {"steps lived": inner.t, "share of talking steps on the target, whole life": round(inner.count["on"] / max(1, inner.count["talk"]), 3), "wall seconds": round(time.time() - T0)}
    say("lived", row["life"])
    os.makedirs("out/heads", exist_ok=True)
    model.save(f"out/heads/gym_{name}")
    act = lambda obs: model.predict(obs, deterministic=True)[0]

for label, kw in (("both senses", {}), ("ears off", {"hearing": False}), ("camera dark", {"vision": False}), ("control: camera dark, ears in another room", {"vision": False, "wrong_ears": True})):
    row[label] = examine(act, seed, **kw)
    say(label, row[label])
open(OUT, "a").write(json.dumps(row) + "\n")
say("DONE")
