# organic-learning

A learner built the way a nervous system is built: units with local learning rules, no backpropagation, no labels,
no reward that names the ability. We raise its size and its body step by step along a ladder of species and ask
which abilities appear, at what size, and whether they hold outside the conditions they appeared in.

**New here, or an agent working for someone who is? Read [docs/START_HERE.md](docs/START_HERE.md) first.**

## Where it stands (2026-12-08)

| stage | what it is | state |
|---|---|---|
| 1 | A head that orients: a camera, two microphones, an eye that jumps inside the camera's frame, a slow neck. Born rough, it calibrates its eye and neck from its own movement, learns a reflex that holds its gaze, and lets what it sees teach its ears where sounds are. 244 units, 1,316 learned connections. | Results in; the paper is being hardened ([draft](docs/paper/DRAFT_EMERGENCE.md), [what may be claimed](docs/PUBLISH.md), [data](docs/PAPER_DATA_V2.md)). Simulation only. |
| 2a | The same head on a body that advances in bouts and hunts prey it sees and hears, living off what it catches. | In progress, one mechanism at a time ([record](docs/RESEARCH_LADDER_PREY.md), sections 47 on). |
| 2b | The robot that walks. | Not started. |

Earlier work in this repository (a first brain that answered questions about scenes, a page that listens and
speaks, a developing cortex) is kept for its history: [docs/HISTORY_FIRST_BRAIN.md](docs/HISTORY_FIRST_BRAIN.md),
[docs/INDEX.md](docs/INDEX.md).

## How we work

- **Organic first.** A mechanism goes in because an animal has it, with the animal and the source named; it stays
  in even when it does not raise a number. No formula written to get a behaviour.
- **Said before it is read.** Every experiment's statements are written and committed before its code runs, and
  are then read as written: held, failed, or withdrawn.
- **Given or learned.** Every part is said to be one or the other.
- **Side by side.** A seed names a life; it does not repeat one. Groups are compared when run together.

The full agreement, and how several people and their agents share one machine: [docs/TEAM.md](docs/TEAM.md).

## The map

| path | what is there |
|---|---|
| `organic/` | the learner: `orient.py` (the map and the eye), `gaze_head.py` (the head, the neck, the body), `sim_room.py`, `prey_room.py`, `hunt_room.py` (the simulated rooms) |
| `experiments/` | what is run: `orient_gaze.py` (a life of the head), `orient_hunt.py` (a life of the hunter), `health.py` (the machine and the lives) |
| `docs/LOOP.md` | the work loop's rules, queue and dated log: its last lines are where the work is now |
| `docs/PUBLISH.md` | what may be said, and what may not yet |
| `docs/RESEARCH_LADDER_PREY.md` | stage 2's record: literature, designs, statements, readings |
| `docs/paper/` | the paper of stage 1 |
| `docs/loops/` | where the neuroscience and robotics loops leave direction for the central loop |
| `out/` | results, kept heads, logs (not in git; on the shared machine only) |

## Running something

```
.venv/bin/python experiments/health.py                      # the machine, the lives, memory
.venv/bin/python experiments/orient_hunt.py prey3f_s6 6 lead   # an hour's life of a hunter (needs the kept heads in out/heads)
```
Long runs go in capped `systemd-run --user` units; the template and the rules of the shared machine are in
[docs/START_HERE.md](docs/START_HERE.md).
