# organic-learning

A learner built the way a nervous system is built: units with local learning rules, no backpropagation, no labels,
no reward that names the ability. We raise its size and its body step by step along a ladder of species and ask
which abilities appear, at what size, and whether they hold outside the conditions they appeared in.

**New here, or an agent working for someone who is? Read [docs/START_HERE.md](docs/START_HERE.md) first.**

FlyWire · [Plasticity handoff and reproducible replay](docs/loops/plasticidad/INBOX.md) · [Published results](docs/loops/astra/RESULTADOS.md)

## Results

Everything below is simulation, read from lives that were stated before they were run. What may and may not be
claimed, entry by entry: [docs/PUBLISH.md](docs/PUBLISH.md). The numbers: [docs/PAPER_DATA_V2.md](docs/PAPER_DATA_V2.md).

### Stage 1 · A head that learns to find a voice

<p align="center"><img src="docs/media/stage1_voice_tracking.webp" width="800" alt="What the robot's camera sees, its cells beside it and the room from above: after one hour of life its gaze goes to whoever speaks"></p>

244 cells, 1,316 learned connections, no labels, no reward, no backpropagation. At birth the head cannot tell where
a voice comes from. After one hour of living with its eyes and ears, **in the dark it looks at the voice that is
speaking 38% of the time** (median of ten lives, 32 to 45%), against 7% when its ears hear another room. What it
sees taught its ears where sounds are. The film shows the head after its hour, with eyes and ears (ten lives: on
the speaker 13% of the time at birth, 41% after the hour): the main picture is what its camera sees, with its gaze
as the cream ring and the speaker in red; every point beside it is one cell with its recorded activity, the lines
are the connections it learned; the stretch shown is a good one
([film](docs/media/stage1_voice_tracking.mp4), [how it was made](docs/PUBLISH.md)).

### Sensory adaptability

<p align="center"><img src="docs/media/fig_adaptability.png" width="800" alt="Time looking at the voice before and after the left and right ears are swapped: this head falls to 3% and is back at 39% two hours later; the classical controller stays at 3%"></p>

**The hearing swap.** After its hour of life, the head's left and right ears are exchanged: every sound now seems
to come from the opposite side. At once it looks at the voice 3% of the time, less than with no cue at all,
because it turns the wrong way. Nothing is reset and nothing is told to it. It goes on living, its eyes keep
showing it where the voices really are, and its sound map is rewritten: half an hour later it is still wrong,
after an hour six lives of ten are back, and **after two hours all ten are back at 39%**, where they were before
the swap (38%). The classical controller (the direction of a sound computed from the cross-correlation of the two
ears) is a little better before the swap (45%) and stays at 3% after it for good: nothing in it learns.
Ten lives of the standard head; the controller's numbers were measured in the rooms of ten earlier lives.

### Convergence of behaviour with scale

<p align="center"><img src="docs/media/fig_scale.png" width="800" alt="Time looking at the voice in the dark against the number of units, from 64 to 6,004: the ability appears between 64 and 84 units and settles near 37 to 42%, under the classical controller's 46%"></p>

**The same rules at nine sizes, from 64 to 6,004 units.** With 64 units the head does not orient by ear (10%, the
level of no cue). With 84 it does (29%). From 108 units up the behaviour settles at one level, 33 to 37%, and
more units do not change it: a head seventy times larger converges on the same behaviour. The two largest
heads need a longer childhood to get there: after the same one hour they are at 14 and 15%; after 4.5 and 5 hours
of life they are at 43 and 42%. **The reference is the classical controller**, engineered for exactly this problem
and learning nothing: 46% in the same rooms. The head, given none of that engineering, reaches four fifths of
it or more, and unlike it can relearn (above). Ten lives a size, three for the two largest; at most sizes one life in
ten has a poor childhood and stays low (the small dots).

### Stage 2 · A hunter that learns when to strike

<p align="center"><img src="docs/media/stage2_hunt_behaviour.webp" width="800" alt="What the hunter's camera sees, its cells beside it and the room from above: after four hours of hunting it waits until the prey is in reach, then strikes"></p>

The same head on a body that advances in bouts, with two eyes, hunger and a strike. 458 cells. In its first hunt it
strikes from metres away and catches nothing. Over four hours of hunting, the synapses from its distance cells onto
its strike cell change: **strikes a minute fall from 6.6 to 1.8, the share of strikes that catch rises from 4% to
43%, prey caught a minute from 0.25 to 0.75** (ten hunters, medians, prey that flees). The film shows the hunter
with what those four hours taught its strike. In progress, one mechanism at a time ([film](docs/media/stage2_hunt_behaviour.mp4), [record](docs/RESEARCH_LADDER_PREY.md)).

### Also read, including what did not work

- **A map that grows.** A head born with 24 of its map's 160 sites, growing the rest by local rules of birth and
  death, is slower at first and two to four hours later orients by ear as its twin born whole does, with a
  quarter of the map (three lives; [record](docs/RESEARCH_NEUROGENESIS.md)).
- **The worm's wiring as a contrast.** The same head wired as the 280 mapped neurons of *C. elegans* orients by
  sight as any other wiring does, and does not learn to turn to a sound by which ear is louder: its wiring pools
  the two sides before they reach the head's muscles, as the animal, which steers by change in time, would have it
  ([record](docs/RESEARCH_CONNECTOME.md)).
- The stage-1 film draws the head by its own plan. The outline in the stage-2 film (the larval zebrafish) places
  our cells by function; it is not that animal's wiring.

## Where it stands (2026-12-13)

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
