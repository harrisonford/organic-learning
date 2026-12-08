# Map of the repository's documents (2026-12-02; the entry points updated 2026-12-08)

**Joining the project: [START_HERE.md](START_HERE.md), then [TEAM.md](TEAM.md).** Where the work is now: the end of
[LOOP.md](LOOP.md). Stage 1 (the head that orients): [ORIENTING.md](ORIENTING.md), [paper/DRAFT_EMERGENCE.md](paper/DRAFT_EMERGENCE.md),
[PAPER_DATA_V2.md](PAPER_DATA_V2.md), [PUBLISH.md](PUBLISH.md). Stage 2 (the hunter): [RESEARCH_LADDER_PREY.md](RESEARCH_LADDER_PREY.md).
The other loops' direction: [loops/](loops/). What follows is the map as it was on 2026-12-02, kept for the earlier work.

**Start here.** Then [ARCHITECTURE.md](ARCHITECTURE.md) (what the neurons are, what each part does, where the code is),
[ROADMAP.md](ROADMAP.md) (status, what is measured, what comes next) and
[EXPERIMENT_ORIENTING.md](EXPERIMENT_ORIENTING.md) (the next experiment: orienting that emerges, then a body).

**The current experiment in one page: [ORIENTING.md](ORIENTING.md)** (the head, how it is simulated, what stands and
what does not, how to run it).

## What the project is
Organic learning: a learner built only from mechanisms brains are known to use, with local learning rules, learning in
one pass from what it lives through, with no backpropagation. Two brains: the **page's brain** (kid-a live: camera,
microphone, keyboard; about 25,000 units, 54 million synapses) and the **developing brain** (organic/develop.py: sparse
areas grown and pruned on the GPU, up to 262,144 units). The working title of the paper: *Exploring Emergent
Intelligence through Organic Learning* (its first stages of emergent abilities).

## The logbooks (everything tried, in order)
| file | what it holds |
|---|---|
| [LOOP.md](LOOP.md) | the work loop: state, rules, queue, and a dated line for every iteration (since 2026-11-18) |
| [LEDGER.md](LEDGER.md) | one row per experiment: question, setup, result, verdict, where written (L1 to L7xx) |
| [LIVE.md](LIVE.md) | the page (kid-a live): Kris's decisions and feedback, every change hosted and why, its measurements |
| [SCALE.md](SCALE.md) | the developing brain: size, binding, stacked areas (2026-11-30 on) |
| [VISION.md](VISION.md) | the long lab log of the lives, the ear, the eye, childhoods (to 2026-11-30) |
| [LOG.md](LOG.md), [HISTORY.md](HISTORY.md), [ORGAN_LOG.md](ORGAN_LOG.md) | earlier phases (October-November 2026) |
| [STATUS.md](STATUS.md), [REVIEW_2026-11-10.md](REVIEW_2026-11-10.md), [SNAPSHOT_2026-11-17.md](SNAPSHOT_2026-11-17.md) | where it stood at those dates |

## Every work read
[paper/BIBLIOGRAPHY.md](paper/BIBLIOGRAPHY.md): every work cited in the repository, one row each, with how it was read
(full text, abstract, listed, from memory) and where it is cited; [paper/bibliography.bib](paper/bibliography.bib).

## The surveys (docs/RESEARCH_*.md), by subject
- **Senses**: VISION, CORTEX, EYE_DEPTH, GAZE, TRACKING, VISION_VIDEO (seeing); VOICES, WORD_UNITS, PAGE_GAP (hearing
  across voices); ATTENTION_CHANNELS (which channel carries the message; noise; answering in a second).
- **Speaking and conversation**: SPEAKING, OWN_VOICE, KEYS (typing key by key), SEQUENCES, TWO_WORDS, TURNS,
  DIALOGUE_LEARNING, DIALOGUE_DATA, LLM_CAREGIVER.
- **Memory and inner activity**: MEMORY, RECALL, REPLAY, INNER_THOUGHT.
- **Structure and scale**: STRUCTURE, HOMEOSTASIS, SCALE.
- **Raising**: CHILDHOOD_INPUT (how a child is raised, as data).
- **The field**: BIO_AI, RECENT, ARCH, TWO_PAPERS (the colleagues' papers).

## Plans and designs
[DIALOGUE_PLAN.md](DIALOGUE_PLAN.md), [CHILDHOOD_DATA.md](CHILDHOOD_DATA.md), [CURRICULUM.md](CURRICULUM.md),
[DESIGN.md](DESIGN.md) (an earlier brain), [AREAS.md](AREAS.md), [GROWTH.md](GROWTH.md), [PRUNING.md](PRUNING.md),
[PLASTICITY.md](PLASTICITY.md), [FLY.md](FLY.md) (lessons from the fly's connectome), [CRAFT.md](CRAFT.md) (how the
work is done).

## The paper
[paper/](paper/): the draft (DRAFT.md; the PDF and .tex are built locally, not in git), its checklist of references,
figures; [PUBLISH.md](PUBLISH.md): what can be claimed, and every result queued for it.

## Code
organic/ (the brains), experiments/ (every probe and exam, each with its question in its docstring), kid-a/ (the page,
a separate repository).
