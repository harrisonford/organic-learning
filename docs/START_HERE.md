# Start here

For a colleague joining the project, and for the agent working with them. Read this page, then
[TEAM.md](TEAM.md). Twenty minutes, and you can look at the model and say where to search next.

## 1. What this is, in ten lines

A head with a camera, two microphones, an eye and a neck is born rough and calibrates itself from its own
activity, with local learning rules and nothing that names the ability (stage 1, [ORIENTING.md](ORIENTING.md) and
the paper's [draft](paper/DRAFT_EMERGENCE.md)). The same head now stands on a body that advances in bouts and
hunts prey, living off what it catches (stage 2a, [RESEARCH_LADDER_PREY.md](RESEARCH_LADDER_PREY.md)). Every
mechanism is taken from an animal, with its source; every experiment's statements are written before it runs.
Where the work is this hour: the last entries of [LOOP.md](LOOP.md). What may be claimed: [PUBLISH.md](PUBLISH.md).

## 2. Getting onto the machine

Everyone works on one machine, over SSH, so that the computing is in one place and can later be moved to a
larger one without anyone changing how they work.

1. **Access comes from Kris**: he adds you to the private network the machine is on and gives you the host name
   and the account to use. Neither is written in this repository (it is public).
2. From your computer: `ssh <account>@<host>` (or `mosh` if your connection drops).
3. On the machine, run `herdr`. It attaches you to the workspace that is always running there: a terminal with
   tabs, one of them yours, where your agent runs and where the other people's agents can be seen and written to.
   (From your own computer, `herdr --remote <account>@<host>` does the same if you have herdr installed.)
4. In your tab, start your agent in your own copy of the repository (see 4), **with its own configuration
   directory and logged in with your own account**, so that it runs on your subscription and does not carry
   anyone else's memory or connected services:
   `CLAUDE_CONFIG_DIR=~/work/<your-handle>/.claude claude` (then `/login`), or
   `CODEX_HOME=~/work/<your-handle>/.codex codex` (then log in).

If any step fails, say so to Kris; do not change the machine's SSH, network or system packages.

## 3. First look (read-only, safe at any time)

```
cd ~/organic-learning
.venv/bin/python experiments/health.py            # services, lives, memory, disk
free -m                                           # keep 2 GB available: see the rules below
systemctl --user list-units 'organic-*' --no-legend | grep running    # what is running now
tail -n 40 docs/LOOP.md                            # what the central loop did last and what is next
```

Results are JSON lines in `out/bench/` (one row an examination); kept heads are pickles in `out/heads/`; the
readers and diagnostics of the day are in `out/tmp/` (not in git: ask the central loop for the one you need).

## 4. Your own copy, so that nobody edits under anybody else

The central loop works in `~/organic-learning`. **Do not edit that tree.** Make your own:

```
mkdir -p ~/work/<your-handle> && cd ~/work/<your-handle>
git clone https://github.com/harrisonford/organic-learning.git && cd organic-learning
git config user.name "<your-handle>" && git config user.email "<your-handle>@users.noreply.github.com"   # your commits under your handle
ln -s ~/organic-learning/.venv .venv              # the same Python
mkdir -p out/bench out/tmp && ln -s ~/organic-learning/out/heads out/heads   # the kept heads, to read, never to write
```

## 5. Probing the model

A probe is a short script that loads a kept head, runs it in a room for a few minutes with learning off and
prints what you asked. Start it capped, so that it dies before anyone's life does:

```
systemd-run --user --unit=organic-<your-handle>-<what> -p MemoryMax=2G -p OOMScoreAdjust=900 -p Nice=15 \
  -p WorkingDirectory=$PWD --setenv=OMP_NUM_THREADS=2 --setenv=OPENBLAS_NUM_THREADS=2 --setenv=MUJOCO_GL=egl \
  /bin/bash -c "$PWD/.venv/bin/python $PWD/<your_script.py> > $PWD/out/tmp/<what>.log 2>&1"
```

An hour's life of the hunter as it stands (since 2026-12-12: the strike world, two eyes, the strike's call
learned, and since section 146 the turn without advance beyond 15 degrees and the hold before the strike; about an hour and a half of wall time when the machine is busy; some 300 MB):

```
HUNT_STORE=1 HUNT_EYE_LEAD=1 HUNT_NEED_BODY=1 HUNT_MEM=1 HUNT_FLOOR=1 HUNT_FAR=1 HUNT_OWN=1 HUNT_STATE3=1 \
  HUNT_TOUCH=1 HUNT_SIZE=1 HUNT_SIZE_TILE=1 HUNT_BINOC=1 HUNT_STRIKE=1 HUNT_STRIKE_LEARN=1 PREY_RULE=strike \
  HUNT_FACE=15 HUNT_STRIKE_HOLD=1 PREY_N=1 PREY_SPEED=0.3 HUNT_LABEL=<your-label> HUNT_OUT=out/bench/<yours>.jsonl \
  .venv/bin/python experiments/orient_hunt.py prey3f_s6 6 state2
```

An hour's life of the stage-1 head as it stands (since 2026-12-13, Kris: the pain circuit stays on: the head feels
its neck's joint, `JOINT=1`, and learns from it how far the eye goes alone, `RANGE=1`; about an hour and a quarter
of wall time; some 300 MB):

```
SEED=<a seed never used> HEAD_CENTRED=1 JOINT=1 RANGE=1 KEEP=1 KEEP_NAME=<your-label>_s<seed> \
  .venv/bin/python experiments/orient_gaze.py > out/bench/orient_gaze_<your-label>_s<seed>.log 2>&1
```

Two eyes (`HUNT_BINOC=1`, sections 130 and 132) joined the standard on 2026-12-12. Options that are off unless
asked for, each with its section in RESEARCH_LADDER_PREY.md: `PREY_FLEE=1` (a prey that flees, 119, 132),
`PREY_SIZE=<x>` (123, 127), `PREY_DECOY=1` with `TRUST=over` (a buzz that lies and the worth of a sense, 121).

Before you run anything that is meant to show something: write down what you expect, where others can read it
(your loop's notes, see 6). That is the project's first rule.

## 6. Saying where to search

You do not have to run anything to steer. Each loop has a page that only it writes:

- neuroscience: [loops/neuroscience/INBOX.md](loops/neuroscience/INBOX.md)
- robotics: [loops/robotics/INBOX.md](loops/robotics/INBOX.md)

Write there what you think is wrong, missing or worth trying, with the animal or the paper behind it when there
is one. The central loop reads both pages at the start of every iteration, answers under your entry, and takes
what it can into its queue. How that works, and who decides what: [TEAM.md](TEAM.md).

## 7. Rules of the shared machine (the short form)

1. Keep 2 GB of memory available (`free -m`). Check before you start anything.
2. Long jobs only in capped `systemd-run --user` units named `organic-<your-handle>-...`.
3. Never stop a process by pattern (`pkill`, `killall`): only by its exact unit name, and only your own.
4. Never write under `~/organic-learning/out/` or edit `~/organic-learning`; never put a pickle in `/tmp`.
5. Do not install system packages, restart services or touch the network: ask Kris.
6. Nothing recorded from a camera or a microphone leaves the machine; no data sets that need a sign-up.
7. The repository is public: no people's names, no addresses, hosts or keys, nothing about funding.
