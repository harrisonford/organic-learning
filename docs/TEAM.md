# How the team works

Written 2026-12-08, when the repository was opened to colleagues. Proposed by the central loop from what Kris
asked for; **Kris confirms or changes it**, and changes are made here.

## One machine, several loops

Everyone works on the same machine over SSH. A *loop* is a person and their agent working on a line of the
project, self-paced, leaving a dated record.

| loop | what it holds | writes in |
|---|---|---|
| **central** (Kris) | the learner's code, the experiments, the paper; it takes what the other loops say and unifies it | everything not listed below; its log is [LOOP.md](LOOP.md) |
| **neuroscience** | whether a mechanism is the animal's: which cells, which dynamics, which experiment would tell; what the literature has that we lack or have wrong | [loops/neuroscience/](loops/neuroscience/) |
| **robotics** | the body and the real robot: what the simulated head and hunter assume that a robot cannot give, sensors, motors, timing, the walking body of stage 2b | [loops/robotics/](loops/robotics/) |

The other loops guide from time to time; they do not have to run anything. When they do run probes, they do it
from their own copy of the repository ([START_HERE.md](START_HERE.md), section 4).

For the FlyWire loops, Astra, Claude (plasticidad) and Fable 5.2 (fable) check the [shared PR queue](loops/REVISION.md) at the start of every iteration. Record the review against the exact commit before relying on a result.

## How direction reaches the central loop

Each loop has an `INBOX.md` that only it writes. An entry is dated and says: what was looked at, what is wrong,
missing or worth trying, on what grounds (the animal, the paper, the measurement), and how sure. The central
loop, at the start of every iteration:

1. pulls the repository and reads both inboxes;
2. answers under each new entry, in the same file, in a block marked `> central, <date>:` (the one thing it writes
   there): taken into the queue (and where), not taken (and why), or a question back;
3. when the entry led to an experiment, links the section of the record where its statements and its reading are.

Disagreement is kept, not smoothed: if the neuroscience loop says a mechanism is not the animal's and the central
loop keeps it, both statements stay on the page. Kris decides what is not settled between loops.

## Who may change what

- **Only the central loop edits** `organic/`, `experiments/`, `docs/paper/`, `docs/LOOP.md`, `docs/PUBLISH.md` and
  the records (`docs/RESEARCH_*.md`, `docs/PAPER_DATA_V2.md`) on `main`.
- **Each loop edits its own folder** under `docs/loops/` and pushes it to `main` directly (pull with rebase first).
- **Anything else** (a probe worth keeping, a fix, a change to the learner) goes on a branch
  `loop/<loop>/<what>` and is said in the inbox; the central loop merges it or says why not.
- Scripts and results of your own probes live in your own copy (`out/` is not in git).

## The agreement on method (it binds every loop)

1. **Organic first.** A mechanism goes in because an animal has it; the animal and the source are named. A
   formula, a timer or a threshold written to get a behaviour is not a mechanism. When a real mechanism replaces
   such a rule it goes in and stays, even where the rule did better: what it lacks is read as a finding.
2. **Statements before runs.** What is expected is written and committed before the code that would show it
   runs; it is then read as written. A check on one animal before the lives is allowed and is recorded; numbers
   are not moved after it.
3. **Given or learned.** Every part is said to be one or the other; world and rule parameters are set once.
4. **Side by side.** Groups are compared when run together; three lives at least; trajectories at ages fixed
   beforehand, never rates.
5. **Sources.** A citation says how it was read: opened by a search agent ([V]: it read the sentence; [V*]:
   relayed by a reading tool) or a snippet ([S]). Before a paper goes out, every reference is checked against
   its source by the assistant and the record kept (docs/paper/REFERENCES_CHECKED.md); Kris dropped on
   2026-12-09 the earlier rule that a person open each one.
6. **What may be claimed** is kept in [PUBLISH.md](PUBLISH.md) and nowhere else.
7. **Privacy.** The repository is public. No names of people (use the loop's name or a handle), no hosts,
   addresses or keys, nothing about funding or companies' plans, no voices or camera pictures.

## The machine

- 16 cores, about 15 GB of memory, one GPU. A life of the hunter takes about 300 MB and an hour or two.
- Keep 2 GB available. Before starting anything: `free -m`. If you would take the machine under that, wait or
  ask in the workspace's shared tab.
- Units are named `organic-<loop or handle>-<what>`; you stop only your own, by exact name.
- The central loop may ask you to wait when it has a set of lives side by side that must not be disturbed, and
  it will say until when.
- If the machine is moved to a larger one, this page and START_HERE are what change; the way of working does not.
