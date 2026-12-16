# The orienting room as a Gymnasium world, and a standard reinforcement-learning agent in it

Kris, 2026-12-14: "metamos gymnasium results a nuestro análisis". The paper of stage 1 compares the head with a
classical controller only. This file holds the comparison with the current paradigm for a body that learns to
act: a standard reinforcement-learning agent living in the same room with the same body and senses. Every step
is stated before it is read.

## 1. What is built (09:23, 2026-12-14; nothing run yet)

- `organic/gym_room.py`: `OrientRoomEnv`, a `gymnasium.Env` (Gymnasium 1.3.0) round the same room
  (organic/sim_room.py, the same seeds). *Actions* (three numbers from -1 to 1): the eye's velocity left and up
  (to 400 degrees a second, inside its orbit of 26 by 20 degrees) and the neck's pan (to 60 degrees a second):
  the head's own limits. *Observation* (344 numbers): the ears' level difference in 16 bands and the level; the
  light at the eye's 160 sites now and one step before; where the eye is in its orbit and the neck's direction;
  its last action. *Reward*: the examination's own measure at every step (1 while the gaze is within 15
  degrees of the target that is talking, else 0), or that less the gaze's angular error over 180 ("distance").
  A life has no episodes: it is cut every two minutes for the library's bookkeeping and never begun again.
- `experiments/gym_rl.py`: Stable-Baselines3 2.9.2, PPO or SAC, the library's own settings, a multilayer
  perceptron, on the processor. It lives, then takes **the head's own examination** (four rooms, two starts,
  two minutes each, nothing learned): both senses, ears off, camera dark, and dark with another room's ears.
- **What the agent is given that the head is not:** a reward at every step, made from knowing which target is
  talking and where it is (the head is never told either); gradient descent through a network of some 70,000
  to 100,000 weights (the head: 1,316 learned connections, local rules); its ears from its first step (the
  head lives its first half hour without them). **What it is not given that the head has:** the neck's tilt
  and the stabilising reflex (its body is a little simpler); the head's maps and their layout (it gets the
  same front ends, not the wiring).
- *Said plainly:* the settings are the library's and nothing is tuned, so a low score is a statement about a
  standard agent at this budget and not about what reinforcement learning can do with care; a high score is
  a statement about what the reward buys.

## 2. The check that the measure can see (stated 09:23, before it is run)

`out/tmp/gym_smoke.py`: Gymnasium's own check of the world; then two agents take the examination in the rooms
of life 110: one that acts at random, and one that is **told** the talking target's bearing and turns to it
(an oracle: the ceiling of this body under this measure). *Stated:* the random agent in the dark at the
control's level (under 0.15; the head's controls are 0.05 to 0.10); the oracle over 0.85 (it loses the steps
it takes to turn). If the oracle is under 0.6 the body or the measure is wrong and nothing is run before it is
mended. The steps a second are read from it, for the runs' length.

### The check's first run (read 13:28): Gymnasium's check failed on my reset, mended

The check stopped at its first step: Gymnasium's `check_env` resets the world twice with the same seed, takes the
same action and asks for the same observation, and mine differed. The cause is in the design of section 1: a
reset only cut the bookkeeping and the life went on, so the second reset found the head where the first had
left it. Gymnasium's rule is that a reset given a seed fixes all that follows. *The mend* (organic/gym_room.py):
a reset given a seed begins the life afresh (the first room, the head at its start, nothing seen before); a
reset without one, as after an episode is cut, carries the life on as before. The agent's life does not change
(its first reset is the only one with a seed). Nothing after the check was run, so no number is read. The check
again: `organic-gym-smoke2` (out/tmp/gym_smoke2.sh, log out/tmp/gym_smoke2.log), started by
`organic-gym-smoke2-go` when 2.7 GB are free beyond what the real-room life has still to grow. Section 2's
statements stand as written.

### The check, read (14:26; out/tmp/gym_smoke2.log)

- Gymnasium's `check_env`: **passes** (with its two warnings that the observation's bounds are infinite, which
  they are as declared; the values seen lie between -1.01 and 0.99).
- The world alone takes **61 steps a second** (a life of one hour, 72,000 steps, some twenty minutes before the
  agent's own learning; one examination, 19,200 steps, some five minutes).
- *The random agent in the dark:* **0.068** (stated: under 0.15). **Holds.**
- *The oracle in the dark:* **0.743** (stated: over 0.85). **Fails**, and is over the floor of 0.6 below which
  the body or the measure would be wrong. Where it loses (read from the oracle's own rule, not measured): it
  turns the neck only when the voice is more than 15 degrees off and at 60 degrees a second, so a voice behind
  takes it up to three seconds, and every change of talker costs that again. The ceiling of this body under
  this measure is about 0.74, not 0.85. The head's adults in the dark (0.33 to 0.46) stand at 45 to 62 % of it.
So the runs go ahead as stated.

*Order on the machine, changed (14:26):* section 3 put the runs after the neurogenesis lives that wait; those are
seventeen, started ten minutes apart only as lives end, which would hold these back for many hours. The runs
start instead whenever the room is 4.2 GB, which is beyond the 3.4 GB at which the neurogenesis launcher starts
its lives, so they take only memory it cannot use (out/tmp/gym_go.sh, `organic-gym-go`). First two tiny lives
(PPO and SAC, 36 s of life and the whole examination; rows out/tmp/gym_try.jsonl, not read as results), to see
the script end to end; the twelve start only if both end. Logs out/bench/gym_rl_<algo>_<reward>_s<seed>_h<hours>.log.

*The two tries, whole (14:58; out/bench/gym_rl_<ppo|sac>_measure_s97_h0.01.log; not results).* Both end with DONE,
the row written and the agent kept: the script works end to end. Their pace on the machine as it is (thirty
units, Nice 15, two threads): **PPO lives some 41 steps a second** (a one-hour life in about half an hour);
**SAC some 4** (a gradient step for every step lived: a one-hour life in five to six hours, a ten-hour life
in over two days). The examination, four ways, takes some 25 minutes for either. So the twelve one-hour runs
are whole in about a day; whether a ten-hour SAC is run is decided by section 3's rule (the two best kinds)
and, if it is, it is waited for (the project's rule: patience over stopping lives). The twelve began at 14:55.

## 3. The runs (stated 09:23, before any)

*First, the same hour* (72,000 steps; rooms seed and seed + 1, as the head's two half hours): PPO and SAC,
each with the two rewards, seeds 110, 111, 112 (the exam rooms of the head's lives 110 to 112, whose scores
in the dark are 0.364, 0.374, 0.447 and controls 0.05 to 0.10): twelve runs.
*Then ten hours* (720,000 steps, twenty rooms): the two best of those four kinds by their mean in the dark,
three seeds each: six runs. (Choosing the best by the examination favours the agent, and is said.)
*Stated:*
1. *PPO with the same hour* is at its control's level in the dark (under 0.15) in at least five runs of six:
   it learns from whole batches and an hour is thirty-five of them.
2. *SAC with the same hour:* I do not know. It reuses every step many times and the task is simple once the
   reward names the answer; held at even that it is over 0.30 in the dark in at least two seeds of three with
   one of the two rewards. Read.
3. *With ten hours* at least one kind is at 0.30 or more in the dark in two seeds of three, and none is over
   the oracle.
4. *The control* (dark, another room's ears) is at or under 0.15 for every agent (it cannot orient to a voice
   it does not hear).
*What each outcome would let the paper say.* If the agents match or pass the head: that a rewarded agent
reaches the head's level in N hours **given a reward the head never has**, and the comparison is what is
given, not the score. If they do not at these budgets: that the head learns in an hour, unrewarded, what a
standard rewarded agent does not at one or ten hours. Either way the next step is the one the head is built
for and is stated then: **the ears swapped, with the reward taken away** (an agent that no longer learns
cannot re-map; one that still learns needs the reward that the swap leaves it without, unless someone goes on
telling it where the voice is).

Order on the machine: after the lives of the neurogenesis study that are waiting (docs/LOOP.md); each run in
its own capped unit, started by a launcher at its bound.

### The first run whole (16:11; `ppo_measure_s110_h1`; out/bench/gym_rl.jsonl, its log beside)

| examination (life 110's rooms) | PPO, the measure as reward, one hour | the head born whole, unrewarded, after its hour (`std5_s110`) |
|---|---|---|
| both senses | 0.409 | 0.392 |
| ears off (sight alone) | 0.084 | 0.151 |
| camera dark | **0.431** | 0.364 |
| control: dark, another room's ears | 0.090 | 0.063 |
| the neck's travel in the dark, degrees a minute | 1,727 (the random agent: 1,790) | 774 (read 17:1x, see below) |

During its life it was on the talker on 0.198 of the talking steps; it lived 73,759 steps in 30 minutes of wall
time. **Statement 1 (PPO with the same hour under 0.15 in the dark in five of six) is going against me on its
first run**: the agent orients by ear (0.431 against its control's 0.090; without ears 0.084), above the head's
0.364 on the same seed (the growing head, now the standard, is at 0.312 after its hour and 0.381
at 240 minutes more on rules 2). Read at six runs, as stated. With the ears off the agent is at a random agent's level (0.084) where the head
is at 0.151: in its hour the agent learned to orient by ear and not by sight. *What is already visible and must be read with it:* the
agent keeps its neck moving nearly as much as one that acts at random (1,727 degrees a minute, about half its
top speed all the time); its reward has nothing about movement, and the head's examination does not score it.
To set the two side by side the head's neck travel is measured the same way on its kept adults (the
examination's counter, run on the head; stated when the twelve are whole, before it is read).

### The second run whole (17:18; `ppo_distance_s110_h1`)

| examination (life 110's rooms) | PPO, the measure as reward | PPO, the distance as reward | the head, after its hour (`std5_s110`) |
|---|---|---|---|
| both senses | 0.409 | 0.357 | 0.392 |
| ears off (sight alone) | 0.084 | 0.077 | 0.151 |
| camera dark | 0.431 | **0.323** | 0.364 |
| control: dark, another room's ears | 0.090 | 0.075 | 0.063 |
| the neck's travel in the dark, degrees a minute | 1,727 | 1,499 | 774 |

During its life it was on the talker on 0.177 of the talking steps. Two of six PPO runs: both orient by ear
in their hour (0.431 and 0.323, controls 0.090 and 0.075), both are at a random agent's level with the ears
off. Statement 1 has failed twice of six; it is read at six.

*The neck's travel, how it was read and what it is not.* The head's examination already counts it (the pan
motor's meter, `JOINT=1`: the pan's speed times the step, summed over each two-minute examination and put
per minute, then the mean of the eight; experiments/orient_gaze.py), which is the quantity the agents'
examination counts (organic/gym_room.py `examine`: the pan's change at each step). I learned that only at
17:09, reading a growing head's camera examination (682 degrees a minute in the dark, head 116), before I had
stated anything; so the comparison is **a description, not a test**. Read from the head's own log, life 110 born
whole after its hour: 774 in the dark, 773 in the control, 806 with both senses, **167 with the ears off**;
the agents: 1,727 and 1,499 in the dark, **1,955 and over with the ears off**. The head moves its neck about
half as much for a like score, and with nothing heard it hardly moves it; the agents keep moving whether they
hear or not. Nothing in either is rewarded or punished for moving (the head feels its neck's effort through
the pain circuit; the agents feel nothing of it). When the twelve are whole the same three rows are set out for
all ten twins and all twelve agents.

*Order changed (18:15).* PPO's four remaining runs go first and SAC's six after (`organic-gym-go2`, out/tmp/gym_go2.sh), so that PPO's six are whole in hours and not after a day of SAC; the runs are unchanged.

### Runs three to five whole (00:1x, 2026-12-15): statement 1 fails

| run | both senses | ears off | camera dark | control | neck's travel in the dark / ears off, degrees a minute | on the talker in its life |
|---|---|---|---|---|---|---|
| ppo_measure_s110 | 0.409 | 0.084 | 0.431 | 0.090 | 1,727 / 1,553 | 0.198 |
| ppo_distance_s110 | 0.357 | 0.077 | 0.323 | 0.075 | 1,499 / 1,955 | 0.177 |
| ppo_measure_s111 | 0.331 | 0.075 | 0.416 | 0.096 | 1,089 / 83 | 0.195 |
| ppo_distance_s111 | 0.295 | 0.107 | 0.402 | 0.086 | 1,577 / 88 | 0.226 |
| ppo_measure_s112 | 0.290 | 0.093 | **0.467** | 0.087 | 1,756 / 74 | 0.210 |
| the head after its hour, s110 / s111 / s112 (born whole) | 0.392 / . / . | 0.151 / . / . | 0.364 / 0.374 / 0.447 | 0.05 to 0.10 | 774 / 167 (s110) | |

**Statement 1 (PPO with the same hour at its control's level in the dark in five runs of six) fails**: none of
five is under 0.15 (0.323 to 0.467), whatever the sixth gives. Statement 4 (every control at or under 0.15)
holds so far (0.075 to 0.096). Plainly: **a standard PPO agent, rewarded at every step, orients by ear in the
same hour as the head, at the head's level** (dark 0.32 to 0.47; the head's three lives of these seeds 0.36 to
0.45), and like the head of these seeds it does not orient by sight alone (0.075 to 0.107, a random agent's
level; the head 0.15 on s110). Read on the way, not stated: in three of five runs sight lowers the score
(both senses under the dark by 0.08 to 0.18; the head is level in both), and the agents of seeds 111 and 112
keep their neck almost still when they hear nothing (74 to 88 degrees a minute; seed 110's two did not). By
what was set before (section 3), the paper says what the agent is given: a reward the head never has. The
sixth PPO run (distance, s112) and the six SAC runs are running.

### PPO's six whole (01:12, 2026-12-15)

The sixth, `ppo_distance_s112`: both senses 0.397, ears off 0.090, **dark 0.376**, control 0.087; neck 1,668 in
the dark, 71 with the ears off; on the talker in its life 0.236. **PPO with the same hour, six runs:** dark 0.323
to 0.467 (median 0.409; the head's three lives of these seeds 0.364, 0.374, 0.447 born whole, and the growing
standard 0.312, 0.230, 0.342 after its hour), ears off 0.075 to 0.107, controls 0.075 to 0.096. *Statement 1*
(under 0.15 in five of six): **fails, none of six**. *Statement 4* (controls at or under 0.15): holds for PPO's
six. By reward: measure 0.431, 0.416, 0.467; distance 0.323, 0.402, 0.376 (the measure as reward is the
better of the two on all three seeds). SAC's six are running (started 23:36 to 00:26; 5 to 6 h each).

### SAC's first whole (03:14, 2026-12-15; `sac_measure_s110_h1`)

Both senses 0.193, ears off 0.119, **dark 0.090**, control 0.081; neck in the dark 1,596 degrees a minute; on the
talker in its life 0.14 (PPO's same seed: 0.198); 72,031 steps in 3.1 h of the machine. SAC with the measure as
reward has not learned to orient by ear in an hour on this seed. Statement 2 (over 0.30 in the dark in two seeds
of three with one reward) is read at six. Statement 4 holds for this run.

### SAC's six whole; the twelve read (04:17, 2026-12-15)

| agent (one hour) | both senses | ears off | camera dark | control | neck in the dark, deg/min | on the talker in its life |
|---|---|---|---|---|---|---|
| SAC, measure, s110 / s111 / s112 | 0.193 / 0.124 / 0.124 | 0.119 / 0.121 / 0.077 | 0.090 / 0.118 / 0.211 | 0.081 / 0.121 / 0.089 | 1,596 / 711 / 1,708 | 0.14 / 0.13 / 0.12 |
| SAC, distance, s110 / s111 / s112 | 0.223 / 0.243 / 0.222 | 0.108 / 0.131 / 0.079 | 0.074 / 0.094 / 0.137 | 0.101 / 0.131 / 0.077 | 1,279 / 1,534 / 1,673 | 0.17 / 0.20 / 0.27 |
| PPO, measure (for comparison) | 0.409 / 0.331 / 0.290 | 0.084 / 0.075 / 0.093 | 0.431 / 0.416 / 0.467 | 0.090 / 0.096 / 0.087 | 1,727 / 1,089 / 1,756 | 0.20 / 0.20 / 0.21 |
| PPO, distance | 0.357 / 0.295 / 0.397 | 0.077 / 0.107 / 0.090 | 0.323 / 0.402 / 0.376 | 0.075 / 0.086 / 0.087 | 1,499 / 1,577 / 1,668 | 0.18 / 0.23 / 0.24 |

**Statement 2** (SAC over 0.30 in the dark in two seeds of three with one reward): **fails, none of six** (0.07 to
0.21; the best, measure s112, 0.211 against its control 0.089, is the only SAC run above twice its control).
**Statement 4** (every control at or under 0.15): **holds for all twelve** (0.075 to 0.131). *Read beside*: SAC with
the distance as reward scores higher with both senses (0.22 to 0.24) than with either alone (0.08 to 0.14): it
uses the two together and neither alone. Each SAC hour took 3.1 h of the machine (PPO 0.4 to 0.6 h).
**Section 3's ten-hour runs, by its rule**: the two best kinds by their mean in the dark are PPO with the measure
(0.438) and PPO with the distance (0.367): six runs, seeds 110 to 112 (`organic-gym-go3`, out/tmp/gym_go3.sh). They
wait for the Isaac examination of the sim-to-sim study, which has waited since 2026-12-13 for memory and now goes
first (paper 1's scope); some 7.5 h of the machine each. Statement 3 is read on them. **For the paper now**: a
standard agent given the examination's own measure as reward learns to orient by ear in the same hour in six of
six runs with PPO and none of six with SAC; the head does it with no reward.

## 4. The ears swapped, with and without the reward (stated 04:22, 2026-12-15, before any run)

Section 3 said the next step either way is the one the head is built for. The head (paper, "A sense changed"):
copies of the adult live on with the ears' wires exchanged, examined in the dark at fixed ages; immediately they
look away (0.01 to 0.03), at 60 minutes 0.02 to 0.36, at 120 minutes all ten are back (0.36 to 0.42), with no
reward. *The agents*: the six one-hour PPO agents (both rewards, seeds 110 to 112; SAC's six did not orient, so
there is nothing to swap). Each is examined with its ears swapped, frozen; then a copy lives on 120 minutes with the
ears swapped in rooms it never lived in (seed + 2 to seed + 5), learning as it learned before, **(i) with its own
reward kept** and **(ii) with the reward taken away** (0 on every step; `reward="none"` in organic/gym_room.py, a
new option that changes nothing else); examined with the ears swapped in the dark (and the control) at 10, 30, 60
and 120 minutes (experiments/gym_swap.py, rows out/bench/gym_swap.jsonl; PPO learns in whole batches of 2,048
steps, so an age is reached to the next batch, under two minutes more, and the steps lived are written). A smoke of
one agent (one minute of life, short examinations) ran whole: frozen with the ears swapped it scored 0.0 in the
dark against its control's 0.116 (it looks away).
*Stated:*
1. Frozen with the ears swapped, every agent is under its control in the dark (six of six), as the head is.
2. **With the reward taken away**, at 120 minutes under 0.15 in the dark in at least five of six: it has nothing
   to learn the new ears from (PPO normalises its advantages, so with no reward its updates follow the errors of
   its own value estimate, which carry no news of where the voice is).
3. **With the reward kept**, at 120 minutes 0.30 or more in the dark in at least four of six (held at two to one:
   it learned from nothing in 60 minutes, but undoing a confident mirrored policy may be slower than learning one).
4. Read: the ages 10, 30, 60; the neck's travel.
*What each outcome lets the paper say*: if 2 and 3 hold, a standard agent re-maps swapped ears only while it is
told where the voice is, and the head does it with nobody telling it. If 2 fails (it re-maps without reward), the
agent has found its way back by something I did not foresee, and that is looked into before anything is said.
*Order on the machine*: after the Isaac examination (which waits for memory and goes first), before the ten-hour
runs: `organic-gym-go4` (out/tmp/gym_go4.sh) replaces `organic-gym-go3`, which had started nothing.

*Order changed (05:26, 2026-12-15).* The Isaac examination waits for 9.0 GB available and the machine has 8.8 with the
three 6,004-unit heads living on (their +240 is hours to a day away; they are not stopped). So the swap runs and then
the ten-hour runs start now, in the wait: `organic-gym-go5` (out/tmp/gym_go5.sh) replaces `organic-gym-go4`
(stopped by name; it had started nothing). A gym run starts only while all three 6,004-unit heads live (or after
Isaac has started), never while Isaac runs, at 4.2 GB available, at most four at once (the load stays under the
machine's 16 cores), ten minutes apart. The first, `organic-gym-swap-measure-s110-none`, started 05:24.

*A fault in the launcher, mended (06:28).* go5's check of the 6,004-unit heads looped over a variable named `s`, which a
bash function shares with its caller, so after its first start every start took seed 32: three starts failed at once
(no agent of seed 32; nothing ran, no rows; their units cleared and logs removed). Two started right
(`measure-s110-none`, `measure-s111-none`) and run on. `organic-gym-go6` (out/tmp/gym_go6.sh, the helpers with
local names, checked by a dry run of its unit names) starts the other ten swap runs and then the six ten-hour runs,
under go5's rules; the first, `measure-s110-keep`, at 06:26.
*On the way (not read):* `ppo_measure_s110` with the reward taken away, in the dark with the ears swapped: frozen
0.007 (control 0.090), at 10 minutes 0.009, 30 minutes 0.012, 60 minutes 0.005; its neck's travel rises from 1,761 to
2,330 degrees a minute. `ppo_measure_s111`, no reward: frozen 0.016 (control 0.096), 10 minutes 0.025.

*Two swap runs whole, the reward taken away (07:28; out/bench/gym_swap.jsonl; read at twelve).* In the dark with the
ears swapped (control in brackets):

| agent, no reward | frozen | 10 min | 30 min | 60 min | 120 min | on the talker in its swapped life |
|---|---|---|---|---|---|---|
| ppo_measure_s110 | 0.007 (0.090) | 0.009 | 0.012 | 0.005 | **0.006** (0.088) | 0.019 |
| ppo_measure_s111 | 0.016 (0.096) | 0.025 | 0.026 | 0.034 | **0.044** (0.123) | 0.051 |

Both under their control at every age; s111 creeps up (0.016 to 0.044) without reaching its control. Neck in the
dark 1,761 to 2,330 (s110) and 1,066 to 1,305 (s111) degrees a minute. On the way, the reward kept:
`ppo_measure_s110` at 60 minutes 0.006 (frozen 0.007), `ppo_distance_s110` at 30 minutes 0.009: no sign yet of
re-mapping with the reward either.

*Five swap runs whole (08:29).* With the reward kept: `ppo_measure_s110` at 120 minutes 0.021 (control 0.090),
`ppo_distance_s110` **0.107** (control 0.076; 0.008 at 60). With none: `ppo_distance_s110` 0.006 (0.088). On the
way, the reward kept: `ppo_measure_s111` 0.016, 0.023, 0.048, **0.094** at 0, 10, 30, 60 minutes. Read at twelve.

## 5. How long a rewarded agent needs to re-map (stated 08:29, 2026-12-15, before any run)

*Why.* Section 4's agents with the reward kept are still far from orienting at 120 minutes on the runs seen so far
(0.02 and 0.11 whole; one at 0.09 by 60), where the head is back in all ten lives with no reward. Section 4 measures
only to 120 minutes, so it cannot say how long the agent needs. *What is run:* the six PPO agents, ears swapped,
**the reward kept**, living 720 minutes in rooms they never lived in (seed + 2 onward, thirty minutes each, as in
section 4), examined in the dark with the ears swapped (and the control) frozen and at 240, 480 and 720 minutes
(the same experiments/gym_swap.py, `AGES=240,480,720`, rows out/bench/gym_swap_long.jsonl; a fresh copy of each
agent, not section 4's, which is not kept). Started by `organic-gym-go7` (out/tmp/gym_go7.sh, dry-run of its unit
names) after section 3's ten-hour runs have started, under the same rules (Isaac first; four at once). *Stated
(written after seeing three of section 4's six reward-kept runs to 60 or 120 minutes, said so):*
1. At 720 minutes at least four of six are at 0.30 or more in the dark: with the reward the agent re-maps, given time.
2. At 240 minutes at most two of six are at 0.30 or more: it takes the rewarded agent more than twice the head's
   unrewarded 120 minutes.
*What the paper may say from it:* how long a standard agent, told at every step whether it looks at the talker,
needs to re-map swapped ears, beside the head's 120 minutes with nobody telling it. Not that one learning rule is
better: the agent's network, its exploration and its budget are the library's, not tuned.

### Section 4 read whole (11:29, 2026-12-15; out/bench/gym_swap.jsonl)

In the dark with the ears swapped, frozen / 10 / 30 / 60 / 120 minutes (control at 120 in brackets):

| agent | reward taken away | reward kept |
|---|---|---|
| PPO measure s110 | 0.007 / 0.009 / 0.012 / 0.005 / **0.006** (0.088) | 0.007 / 0.005 / 0.001 / 0.006 / **0.021** (0.090) |
| PPO measure s111 | 0.016 / 0.025 / 0.026 / 0.034 / **0.044** (0.123) | 0.016 / 0.023 / 0.048 / 0.094 / **0.109** (0.118) |
| PPO measure s112 | 0.001 / 0.011 / 0.011 / 0.012 / **0.011** (0.067) | 0.001 / 0.001 / 0.005 / 0.014 / **0.015** (0.091) |
| PPO distance s110 | 0.004 / 0.003 / 0.003 / 0.008 / **0.006** (0.088) | 0.004 / 0.010 / 0.009 / 0.008 / **0.107** (0.076) |
| PPO distance s111 | 0.003 / 0.006 / 0.003 / 0.003 / **0.006** (0.059) | 0.003 / 0.007 / 0.009 / 0.012 / **0.040** (0.077) |
| PPO distance s112 | 0.006 / 0.003 / 0.003 / 0.008 / **0.014** (0.107) | 0.006 / 0.004 / 0.005 / 0.004 / **0.017** (0.060) |

1. Frozen, every agent under its control (six of six; 0.001 to 0.016 against 0.075 to 0.096): **holds**, as the head.
2. Reward taken away, under 0.15 at 120 minutes in at least five of six: **holds, six of six** (0.006 to 0.044, every
   one under its control at every age).
3. Reward kept, 0.30 or more at 120 minutes in at least four of six: **fails, none of six** (0.015 to 0.109; one,
   distance s110, above its control). I had held it at two to one.
4. Read: with the reward kept, most of the climb comes between 60 and 120 minutes where it comes at all (s110
   distance 0.008 to 0.107; s111 measure 0.094 to 0.109 after a start at 30). On the talker in the swapped life 0.02
   to 0.07 a step. The neck's travel in the dark rises without reward in six of six (1,134 to 1,761 frozen, 1,305 to
   2,671 at 120); with it, it falls in three of six (to 751 to 1,166) and rises or stays in three (1,699 to 2,110). Each run took 65 to 90 minutes of the machine.
*What the paper may say* (by what was set before): with the ears swapped a standard agent looks away as the head
does; without its reward it stays away for two hours (six of six); with its reward it is still far from orienting
after two hours (six of six), where the head is back in all ten lives with no reward. How long the agent needs with
its reward is section 5's question (720 minutes, queued). Not to be said: that the agent cannot re-map.

*Two ten-hour runs whole, on the way (11:51; read at six).* `ppo_measure_s110_h10`: both senses 0.351, ears off 0.087,
dark **0.343** (its one-hour run 0.431), control 0.081; on the talker in its life 0.37. `ppo_distance_s110_h10`: both
senses **0.573**, ears off 0.070, dark **0.285** (one hour 0.323), control 0.083; on the talker in its life 0.40. Ten
hours took 98 minutes of the machine each. The other four wait for the Isaac examination, which started 11:31.

*Order changed again (12:52).* Isaac runs some nine hours at 6.1 GB of its 7.5 GB cap, with 4.6 GB available and half
the cores idle, so the gym runs left go beside it: `organic-gym-go8` (out/tmp/gym_go8.sh, dry-run of its unit names)
replaces go6 and go7 (stopped by name; nothing started since 09:52). While Isaac runs, a gym run starts only at
4.0 GB available and with fewer than two going (Isaac at its cap would still leave 2 GB); after it, at 4.2 GB and
fewer than four. The four ten-hour runs left first (the first, measure s111, at 12:52), then section 5's six.

### Section 3's ten-hour runs read whole (16:52, 2026-12-15; out/bench/gym_rl.jsonl)

| agent (ten hours) | both senses | ears off | camera dark | control | neck in the dark / ears off, deg/min | on the talker in its life | the same kind after one hour: dark / both |
|---|---|---|---|---|---|---|---|
| PPO measure s110 | 0.351 | 0.087 | **0.343** | 0.081 | 2,258 / 2,619 | 0.37 | 0.431 / 0.409 |
| PPO measure s111 | 0.509 | 0.120 | **0.433** | 0.078 | 2,880 / 251 | 0.39 | 0.416 / 0.331 |
| PPO measure s112 | 0.483 | 0.095 | **0.408** | 0.063 | 2,611 / 1,144 | 0.41 | 0.467 / 0.290 |
| PPO distance s110 | 0.573 | 0.070 | **0.285** | 0.083 | 3,161 / 225 | 0.40 | 0.323 / 0.357 |
| PPO distance s111 | 0.519 | 0.078 | **0.415** | 0.088 | 2,893 / 664 | 0.43 | 0.402 / 0.295 |
| PPO distance s112 | 0.547 | 0.087 | **0.483** | 0.069 | 2,865 / 1,679 | 0.44 | 0.376 / 0.397 |

**Statement 3** (with ten hours at least one kind at 0.30 or more in the dark in two seeds of three, none over the
oracle): **holds** (the measure in three of three, the distance in two; the best row, 0.573 with both senses, is
under the oracle's lowest room, 0.58). Statement 4 holds on all six (controls 0.063 to 0.088).
*Read beside:* in the dark ten hours change little (median 0.41 after one hour and after ten); **with both senses
they climb** (0.29 to 0.41 after one hour, 0.35 to 0.57 after ten; above the dark in six of six): given ten hours and
a reward at every step the agents learn to use sight with hearing, where the head born whole with these seeds scores
0.37, 0.41 and 0.46 with both senses after its hour. By sight alone they stay at a random agent's level (0.07 to
0.12). Their neck travels more in the dark than after one hour (2,258 to 3,161 degrees a minute, against 1,089 to
1,756; the head of seed 110: 774). Each ten hours took 93 to 99 minutes of the machine.
*For the paper:* PPO given a reward at every step for ten hours is level with the head in the dark and above it with
both senses (0.48 to 0.57 in five runs of six against the head's 0.37 to 0.46); the head has one hour and no reward.

*Section 5 on the way (19:24; read at six).* Whole: `ppo_distance_s110` frozen 0.004, 240 min 0.177, 480 min 0.213, 720
min **0.191** (control 0.079); `ppo_measure_s110` 0.007, 0.017, 0.063, **0.186** (control 0.100). Both above twice
their control at 720 minutes, neither at 0.30. Living: measure s111 at 240 minutes 0.238, distance s111 0.102.
Each run takes about 2 h 15 min of the machine; the last four end about 21:00 to 21:30.
*Section 5 on the way (20:24):* at 480 minutes distance s111 **0.398**, measure s111 0.259, measure s112 0.025; distance
s112 0.032 at 240.

### Section 5 read whole (21:24, 2026-12-15; out/bench/gym_swap_long.jsonl)

In the dark with the ears swapped, the reward kept (control in brackets):

| agent | frozen | 240 min | 480 min | 720 min | on the talker in its swapped life |
|---|---|---|---|---|---|
| PPO measure s110 | 0.007 | 0.017 | 0.063 | **0.186** (0.100) | 0.23 |
| PPO measure s111 | 0.016 | 0.238 | 0.259 | **0.337** (0.094) | 0.22 |
| PPO measure s112 | 0.001 | 0.020 | 0.025 | **0.015** (0.089) | 0.06 |
| PPO distance s110 | 0.004 | 0.177 | 0.213 | **0.191** (0.079) | 0.27 |
| PPO distance s111 | 0.003 | 0.102 | 0.398 | **0.454** (0.110) | 0.27 |
| PPO distance s112 | 0.006 | 0.032 | 0.385 | **0.342** (0.133) | 0.19 |

1. At 720 minutes at least four of six at 0.30 or more: **fails, three of six** (0.337, 0.454, 0.342); two more above
   twice their control (0.186, 0.191); one never re-maps (measure s112: 0.015, under its control, on the talker
   0.06 of its life).
2. At 240 minutes at most two of six at 0.30 or more: **holds, none** (0.017 to 0.238).
*So:* told at every step whether it looks at the talker, a standard agent re-maps swapped ears in half the runs
within twelve hours (two of them between four and eight hours), partly in two, not at all in one. The head, told
nothing, is back in two hours in ten lives of ten. Each run took 2.1 to 2.3 h of the machine.

### The neck's travel, the head's ten adults beside the agents (22:24; a description, as section 3 said; read from the
ten born-whole lives' own logs, out/bench/orient_gaze_std5_s110..119.log, the examination's `neck_travel_deg_min`)

| examination | the head's ten adults (std5), deg/min: min / median / max | PPO, one hour (six) | PPO, ten hours (six) |
|---|---|---|---|
| both senses | 732 / 751 / 809 | (not kept per row here) | (in the rows above) |
| camera dark | 665 / 712 / 777 | 1,089 to 1,756 | 2,258 to 3,161 |
| ears off | 165 / 195 / 203 | 74 to 1,955 | 225 to 2,619 |
| control (another room's ears) | 627 / 710 / 783 | | |
| ears swapped, at once / after 120 minutes | 659 to 766 / 653 to 769 | | |

The head moves its neck about half as much as a one-hour agent in the dark and a quarter as much as a ten-hour one,
and with nothing heard it hardly moves it in every life; the agents do so in some runs and not others. The head feels
its neck's effort (the pain circuit); the agents feel nothing of it. In the draft's Gymnasium paragraph.
