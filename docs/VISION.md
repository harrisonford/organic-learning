# Vision: the two-part rule on the eye's own views, and what actually helped (2026-11-10)

Step 3 of [REVIEW_2026-11-10.md](REVIEW_2026-11-10.md). The claim to test: Hebbian learning alone
gives no invariance and prediction alone collapses, but a layer-local rule with both (Halvagar &
Zenke 2023) should learn invariant objects from the sequences of views the eye already makes (the
whole picture, closer around a gaze point, closer still, another point), and so lift first-words
naming above the 0.42 that nearest-picture matching gets from the current visual code.

**Result: it did not, in two formulations. What lifted naming was not in the eyes at all but in how
they are read (docs/AREAS.md): 0.42 → 0.55 from the same code.**

## Attempt 1: the cortex's own filters learn (`Layer.predictive`, `experiments/lpl_vision_probe.py`)

Every layer of the visual cortex at once; each kind of neuron changes its synapses to answer the new
view as it answered the last (predict), away from its own mean in units of its own variability
(Hebbian), and away from the kinds it co-varies with (decorrelate).

| after 8,000 pictures (5 views each); start 0.406 | naming (nearest picture, 780 held out, ±0.018) |
|---|---|
| predict + Hebbian + decorrelate, from random filters | 0.335 |
| the same, from the developed cortex (start 0.386) | 0.329 |
| Hebbian + decorrelate only | 0.347 |
| predict only | 0.256 (at 5,000) |

All arms fell and were stopped. The kinds' responses were 0.6–0.9 correlated from the start and
stayed so: the response of a kind to a view is dominated by the view's overall contrast, which all
kinds share, so the "what was I doing a moment ago" signal was mostly contrast. Prediction alone
collapsed fastest, as the paper says it should. The published results also use on the order of
10⁷ views; a life here has 10⁴–10⁵.

## Attempt 2: one layer above the cortex learns (`experiments/slow_views_probe.py`)

The cortex stays as it is; 512 neurons on top of its code (random synapses at first) learn with the
same three terms from the same views. Cheap enough to run to convergence.

| first-words naming on whole pictures (780 held out, ±0.018) | nearest picture | linear readout | two views of one picture alike |
|---|---|---|---|
| the cortex code itself (7,168 neurons) | 0.386 | 0.509 | 0.38 |
| 512 random neurons on top | 0.388 | 0.463 | 0.38 |
| predict + Hebbian + decorrelate, 6 passes | 0.410 | 0.456 | 0.14 |
| Hebbian + decorrelate only, 6 passes | 0.405 | 0.459 | 0.14 |
| predict only, 3 passes | 0.400 | 0.459 | 0.36 |

The predictive term adds nothing over the other two.

The layer decorrelates (its neurons end 0.04 correlated) but two views of one picture become *less*
alike, and naming does not move. Views of one picture already share most of the cortex's features;
what separates a dog from a cat across different pictures is not something successive views of one
picture can teach.

## What helped: reading the eyes with a slow, error-driven pathway

| reading the same visual code | first-words pictures named right |
|---|---|
| nearest remembered picture (what the clusters and the hub do), 9,000 remembered | 0.43 |
| the hub's visual cells with a life's budget | 0.28–0.29 |
| each word cell's dendrite learning which visual neurons predict its firing, 9,000 moments | 0.47–0.50 |
| the same after a life's worth (27,000–90,000 moments) | 0.54–0.56 |

So the review's reading "first words are capped by the eyes at ~0.4" is corrected: the code holds
at least 0.55, and the cap was the exemplar readout.

Each visual neuron passing on its deviation from its own average (a set-point) is part of that
pathway: it lifts the delta rule from 0.42 to 0.48 at 9,000 moments, and does little for
nearest-picture matching (0.39 → 0.38 developed, 0.41 → 0.44 random filters).

## Where this leaves vision

- The developed cortex is still no better than random filters for nearest-picture naming (0.39 vs
  0.41–0.42), and learning from views did not change that.
- The information that tells categories apart comes from the word, not from the views. The organic
  next step is the word cells' own error reaching back into the cortex (which features, when present,
  made a word's prediction come true): labels shaping perception (Lupyan 2012; Waxman & Markow 1995).
  Not built yet.
- The view sequences may matter for what they were not tested on here: recognising a thing from a
  part of it (a glance at a corner of the picture). Not measured.

## 2026-11-15: where the eyes stand (proposal 3 of CONVERSATION.md)

Kris asked to go ahead with "the word cells' error reaching back into the visual cortex". Before building it, what
any readout could get from the visual code was measured with reference learners fitted in a batch (not brains).

**Naming** (8,242 pictures seen, 300 held out, 23 names):

| reading the whole-view code (7,168 neurons) | named right |
|---|---|
| nearest remembered picture | 0.33 |
| 5–20 nearest, weighted | 0.36–0.37 |
| linear readout (ridge) | 0.47–0.49 |
| kernel readout (the best of several) | 0.55 |
| the word cells, online, one pass | 0.46–0.51 |
| layer 0 alone / layer 1 alone / layer 2 alone, linear | 0.42 / 0.40 / 0.37 |

The word cells already read nearly all that a linear readout can, and the best nonlinear one adds 0.05. The deeper
the layer of the developed cortex, the less it tells names apart: layer 2 (4,096 neurons) is the worst of the three.

**The two-words photo questions** (the stage at which all six lives stopped; pass mark 0.5 on the stage's mean):

| | always the commonest answer | the question's words only | + sight (best of added, kernel, conjunctions) | the word cells |
|---|---|---|---|---|
| is there a …? (COCO) | 0.62 | 0.67 | 0.68 | 0.63 |
| how many …? (COCO) | 0.55 | 0.55 | 0.58 | 0.59 |
| what colour …? (VQA) | 0.22 | 0.35 | 0.40 | 0.20 |
| yes/no (VQA) | 0.52 | 0.52 | 0.53 | 0.47–0.55 |

No readout gets more than a few points from the picture. The stage asks what a 64×64 whole view does not show
(how many people, a small umbrella, the colour of the bus). The wall at two words is here: the mean of the best
references over the stage is about 0.52, the pass mark 0.5.

**Picture-book scenes instead** (`organic/scenes.py`, explored, not in the curriculum): a page with up to four of
the first-words pictures, a quarter of the view each; "how many dogs are there?", "is there a dog?"; test pages
made of pictures never seen.

| | always the commonest answer | sight only | question × sight conjunctions |
|---|---|---|---|
| how many (one, two, three) | 0.37 | 0.46 | 0.50 |
| is there (yes, no) | 0.53 | 0.66 | 0.67 |

Better than photographs relative to the base rate (+0.13 and +0.15 against +0.03 and +0.06), still far from
answerable: a thing at a quarter of the view is recognised worse than the 0.5 it gets when it fills the view.

**Reading.** The limit is what the cortex computes from the pixels, not how it is read. A layer added on top and
taught by the word cells' error can at most reach the kernel readout (0.55 for naming), because it sees the same
code. Going further needs one of:

1. the cortex's own filters taught by the words (a local rule into the convolutional layers; both attempts so
   far were unsupervised and negative, a taught one has not been tried),
2. looking: the brain already has an eye that fixates and zooms, but the word cells get only the whole view; a
   thing looked at fills the view and is named at 0.5 instead of being a quarter of it,
3. far more to see (the cortex developed on a few tens of thousands of pictures).

Not built today. Which of these to try is the next decision; (2) uses what exists and is the one I would start with.

## 2026-11-16: the data question, looking, and the words teaching the cortex

Kris: do options 1 (looking) and 2 (the cortex taught by the words); check every step against how living beings work
and ask first whether it is a matter of more or better experience or of more layers.

**How much is there to see, and does more help?** The whole database is 202,000 lessons with 58,000 different
pictures and 1.97 million overheard sentences. First words had 10,300 pictures of 23 names (7,200 of them CIFAR's
32×32). With these, naming by a reference readout rises steeply with the pictures seen: 0.33 after 500, 0.42 after
2,000, 0.47 after 4,000, 0.55 after 8,000.

So a bigger picture book was made (`experiments/world/coco_crops.py`): 95,249 things cut out of the COCO training
photographs at their own resolution, 35 names (19 of the picture book's). On those (real things in real scenes,
harder than CIFAR), with the cortex as it is, a linear readout names 0.21 after 1,000 pictures, 0.30 after 8,000,
0.33 after 32,000 and 0.36 after 90,000: about +0.02 per doubling at the end. **More pictures help, and through
this cortex they stop helping soon.** The cortex is what has to get better.

**What the cortex is.** Three layers, developed once on 4,000 pictures per layer by competitive Hebbian learning,
never changed since. A neuron of the top layer sees a patch of 17 of the picture's 64 pixels: no neuron sees a
whole thing, and what tells names apart is the bag of local features in each sixteenth of the view.

`experiments/cortex_teach_probe.py`; a reference readout is fitted afresh on each cortex's code (6,000 pictures),
tested on 1,500 things from photographs never used and on the CIFAR and Commons test pictures:

| the cortex | COCO things named (35 names) | layer 1 / 2 / 3 alone | CIFAR + Commons (22 names) |
|---|---|---|---|
| as every life has had it | 0.278 | 0.237 / 0.233 / 0.218 | 0.487 |
| developed afresh, by its own rule, on 40,000 pictures per layer (ten times more) | 0.297 | 0.264 / 0.229 / 0.235 | 0.483 |
| taught by the words, top layer only | 0.275 | 0.237 / 0.233 / 0.203 | 0.474 |
| taught by the words, all layers | 0.296 | **0.277** / 0.077 / 0.038 | 0.470 |

"Taught by the words": 30,000 pictures are named; every visual neuron that talks to a word cell hears back from
it through its own feedback synapse. A neuron whose activity spoke for the word that was then heard moves its
synapses toward the window it was responding to; one that spoke for another word moves away (feedback-gated
plasticity: Roelfsema & van Ooyen 2005; Roelfsema & Holtmaat 2018). The error goes back one synapse, into every
layer directly; nothing is passed from layer to layer. It is the nearest this project has come to learning by
gradient: for those direct connections it is the gradient, carried by a feedback synapse instead of computed.

What happened: a first run moved nothing (the feedback was too faint to matter; each layer now hears it relative
to its usual size). Then: **the first layer gets better when taught (0.237 → 0.277 alone), the layers above are
ruined** (their input changes under them while they change too), and the top layer taught alone gets a little
worse. More to see by the cortex's own rule gives +0.02. Running now: only the first layer taught, then the layers
above developing afresh on what it sends (the order in which cortex matures: Huttenlocher & Dabholkar 1997).

**Looking.** A reference test with picture-book pages (four pictures, a quarter of the view each): the same naming
readout, applied to the whole view or to four looks, each quarter filling the view:

| | commonest answer | the whole view | four looks |
|---|---|---|---|
| is there a …? | 0.53 | 0.56 | 0.74 |
| how many …? | 0.37 | 0.40 | 0.55 |

A thing looked at is named 0.41 of the time (0.48 when it is the whole picture). Looking is worth building: the
brain has an eye that fixates and zooms, and the word cells have only ever had the whole view. The design, not
built yet: at each fixation the word cells get the cortex's code of what the eye is looking at; each cell keeps
its strongest drive over the looks of a moment; and what a cell learns from is the look that drove it most when
its word was heard (a word said over a page of several things is about one of them: cross-situational learning,
Yu & Smith 2007).

### Only the first layer taught (2026-11-16, afternoon)

| the cortex | COCO things named | layer 1 / 2 / 3 alone | CIFAR + Commons |
|---|---|---|---|
| as every life has had it | 0.278 | 0.237 / 0.233 / 0.218 | 0.487 |
| first layer taught by the words (30,000 named pictures) | 0.300 | 0.285 / 0.272 / 0.219 | 0.506 |
| the same, then layers 2 and 3 developed afresh on what it sends | 0.309 | 0.285 / 0.241 / 0.230 | 0.493 |
| layers 1 and 2 taught (a quarter of the rate) | 0.230 | 0.299 / 0.115 / 0.115 | 0.366 |

Teaching the first layer is a clean, small gain: that layer's own code names more (+0.05), the untaught layer
above it does too (+0.04, it simply gets better input), and it carries over to pictures of another kind that it
was never taught on (+0.02 on CIFAR and Commons). Letting the layers above start afresh adds nothing. Teaching the
second layer ruins it, at either rate tried. Why the first layer can be taught and the second cannot is not
understood; the second layer's neurons are sparse (the 12 strongest of 128 per position) and their windows are
576 numbers wide, so a neuron is seldom the one that hears back, and what it hears is about a sixteenth of the view.

One seed, one rate, 30,000 pictures. Still running: a slower rate with redevelopment, two more layers on top
(neurons that see 25 and 33 of the 64 pixels), and the looking probe's second arm (its first: the whole view names
a thing on a page 0.21 of the time, 0.09 with another thing beside it, against 0.40 for single pictures).

## Results of 2026-11-17 (the probes killed on 11-16, run again)

**Looking** (`experiments/look_probe.py`, seed 0; seeds 1 and 2 running). Pictures never seen:

| the word cells get | single pictures named | a thing on a page | a thing on a page, another beside it |
|---|---|---|---|
| the whole view only (every life so far) | 0.403 | 0.213 | 0.093 |
| the whole view and the four fixations | 0.337 | 0.360 | 0.280 |

With fixations a thing among others is named three times as often, and a thing on a page nearly as often as a
picture of it alone. Single pictures lose 0.07: a quarter of a single picture is a worse view of it than the whole,
and the cell takes whichever view drives it most. The eye here fixates the four quarters by rule; in a brain the
gaze has to find where to look.

**The first layer taught more slowly** (`cortex_teach_probe.py`, layers [0], rate 0.005, 30,000 named pictures, seed 0):

| cortex | COCO things named | layer 1 / 2 / 3 alone | CIFAR + Commons |
|---|---|---|---|
| as it is | 0.278 | 0.237 / 0.233 / 0.218 | 0.487 |
| first layer taught, rate 0.02 (11-16) | 0.300 | 0.285 / 0.272 / 0.219 | 0.506 |
| first layer taught, rate 0.005 | 0.321 | 0.311 / 0.261 / 0.219 | 0.498 |
| the same, layers above developed afresh | 0.327 | 0.311 / 0.247 / 0.234 | 0.512 |

Slower is better: the first layer alone goes from 0.237 to 0.311 and the whole code from 0.278 to 0.321. On pictures
of another kind (never used in the teaching) the gain is small, +0.01 to +0.025. One seed.

**Two more layers**: killed twice by memory in the measurement (a 15,360-dimension code's covariance takes 4 GB).
The readout is now solved over the pictures when the code is wider than the pictures are many (the same answer);
running again.

**A fourth layer of the same kind** (512 kinds, 2026-11-17): held-out COCO things 0.273 with four layers against
0.278 with three; the layers alone 0.239 / 0.239 / 0.228 / 0.193; CIFAR + Commons 0.463 against 0.487. More layers of
this kind add nothing, each a little worse than the one below. Stopped before the fifth. This is what the
literature reports for stacks of hard winner-take-all layers (docs/RESEARCH_VISION.md): the answer to "more layers?"
is not with this rule.

## Looking with the real word cells, the reflex gaze and match neurons (2026-11-17, `experiments/look2_probe.py`, seed 0)

6,000 lived moments (half single pictures, the rest pages: a thing named, "is there a…?", "how many…?"), pages with
3-pixel margins, pictures never seen at test. `organic/gaze.py` is the reflex gaze (centre-surround against the
scene's commonest colour); match neurons are in `organic/words.py`.

| the word cells get | single pictures | a thing on a page | with another beside it | either of the two | is there (base 0.52) | how many (base 0.35) |
|---|---|---|---|---|---|---|
| the whole view | 0.400 | 0.083 | 0.053 | 0.120 | 0.630 | 0.367 |
| the whole view, match neurons | 0.397 | 0.090 | 0.063 | 0.120 | 0.640 | 0.383 |
| + the four quarters (by rule) | 0.297 | 0.163 | 0.110 | 0.240 | 0.607 | 0.320 |
| + the four quarters, match neurons | 0.297 | 0.180 | 0.143 | 0.283 | 0.683 | 0.380 |
| + what the reflex gaze fixates | 0.327 | 0.250 | 0.160 | 0.347 | 0.590 | 0.350 |
| + the reflex gaze, match neurons | 0.320 | 0.243 | 0.160 | 0.347 | 0.660 | 0.370 |

- Looking triples the naming of a thing on a page (0.08 → 0.25) and costs single pictures 0.07–0.10, as in the
  first probe. The reflex gaze is better than the four quarters by rule (it does not look at empty quarters).
- The match neurons add 0.05–0.07 to "is there" and nothing to counting. With ideal eyes (a toy world where every
  thing is recognised) the same mechanism gives 1.00 and 0.89: **the mechanism works and the eyes do not carry it.**
  A thing on a page is recognised a quarter of the time, so "is the asked thing among what I fixated" is mostly noise.
- Put together as a two-words stage (name 0.25, is there 0.66, how many 0.37, text about 0.33) this is about 0.40
  against a pass mark of 0.5, while first words would lose 0.08. **A life with these eyes would not pass; I did not
  start one.** The code stays (`SpeakingBrain(looking, match)`, world 4) for when the cortex is better.
- What limits everything here is the cortex's code, and the same afternoon showed that the cortex's own
  development is the fault (next section).

## The cortex's own development is the fault (2026-11-17, `experiments/cortex2_probe.py`, first layer, seed 0)

After the survey (docs/RESEARCH_VISION.md). The same linear reference as always; every row is one layer of 5×5
windows read as a 4×4 grid summary. COCO things are 35 names, held-out photographs; CIFAR + Commons 22 names.

| first layer | code | COCO things | CIFAR + Commons |
|---|---|---|---|
| as it is in the living cortex (64 kinds, raw drive × contrast, strongest 8 kept, strongest in each region) | 1,024 | 0.250 | 0.441 |
| the same filters, graded response (drive above the average of all kinds at that place) | 1,024 | 0.250 | 0.434 |
| … and the region's average instead of its strongest | 1,024 | 0.283 | 0.432 |
| **filters never developed** (random), graded response | 1,024 | 0.276 | 0.484 |
| windows decorrelated (whitened), developed, graded | 1,024 | 0.287 | 0.486 |
| … region's average | 1,024 | 0.325 | 0.507 |
| 256 kinds, graded, no decorrelation | 4,096 | 0.290 | 0.497 |
| decorrelated, 256 kinds, graded | 4,096 | 0.320 | 0.537 |
| … region's average | 4,096 | 0.365 | 0.534 |
| … region's average, **filters never developed** | 4,096 | 0.351 | 0.534 |
| … region's average, response not scaled by the window's contrast | 4,096 | 0.395 | 0.532 |
| … region's average, response squared | 4,096 | 0.308 | 0.477 |
| … region's average over a 6×6 grid | 9,216 | 0.331 | 0.513 |
| a centre-surround retina (each point minus its surround) in place of the whitening, 256 kinds, average | 4,096 | 0.292 | 0.469 |
| decorrelated, 256 kinds, developed with graded competition (my version of SoftHebb) | 4,096 | 0.245 | 0.358 |

For comparison, the whole living cortex (three layers, 7,168 numbers): 0.278 and 0.487.

What it says:

- **The developed filters of the living cortex are worse than filters that were never developed** (0.250 / 0.441
  against 0.276 / 0.484). Hard winner-take-all on raw windows makes the first layer worse than chance wiring. The
  literature reports exactly this (Journé et al. 2023).
- What helps, each by itself and together: decorrelating the windows (+0.03 / +0.04), more kinds (+0.04 / +0.05),
  the region's average instead of its strongest (+0.04 on COCO things), not scaling by contrast (+0.03 on COCO
  things). Together: 0.250 → 0.395 and 0.441 → 0.532, with one layer.
- With decorrelated windows, development adds little over random filters (+0.014 / 0). Most of what a first layer
  gives is in the decorrelation, the graded response and the number of kinds; what its filters are matters little.
  This is also known (Coates et al. 2011; Saxe et al. 2011 on random filters).
- A simple centre-surround retina is not enough to stand in for the whitening; my version of graded competition is
  worse than the cortex's own rule; a finer grid and a steeper response are worse.
- One seed. Whether the word cells (not a linear reference) gain as much, and whether a second layer adds anything
  now, are the next two measurements (`experiments/words_on_cortex.py`, `experiments/cortex3_probe.py`).

**The word cells on the living cortex** (the baseline for that; 8,000 naming moments of world 3's first words, each
picture once, three seeds): held-out naming 0.385, 0.392, 0.383; by source CIFAR 0.38, Commons 0.49, COCO things 0.29.

## The word cells could not use a better code; a relay that decorrelates it lets them (2026-11-17)

`experiments/words_on_cortex.py`: the real word cells live 8,000 naming moments of world 3's first words (CIFAR,
Commons, COCO things; each picture once) and name held-out pictures; mean of the three sources. The new cortex is
`organic/cortex2.py` with one layer (256 kinds, decorrelated windows, graded response, averaged summary, not scaled
by contrast; a linear reference on it: 0.383 COCO things, 0.545 CIFAR + Commons).

| | old cortex | new cortex (one layer) |
|---|---|---|
| a linear readout (ridge) fitted on the very pictures the word cells lived, seed 0 | 0.495 | 0.560 |
| the word cells as they are (three seeds) | 0.385 0.392 0.383 | 0.398 0.402 0.408 |
| … the code decorrelated on its way to them, seed 0 | 0.425 | 0.505 |
| … and every correction at full size (three seeds for the new cortex) | 0.463 | 0.533 0.508 0.508 |

Other arms on the new cortex, seed 0: three passes over the same moments 0.428; corrections twice as large 0.393,
four times diverges; the correction not shared with the cues 0.420; full-size corrections without decorrelation
0.388. Decorrelation strength (how much of the largest variance is added to every direction first), with full-size
corrections: 0.002 → 0.510, 0.0005 → 0.533, 0.0001 → 0.523, 0.00002 → 0.513.

- **With the word cells as they were, a better cortex was worth +0.016.** The linear reference had risen by 0.07–0.10
  and the word cells did not follow: they, and not the eyes, were the limit. All the vision work of the last weeks
  was read through this.
- **Why.** A delta rule that sees each moment once learns along the few strongest directions of a correlated input
  and hardly along the fine ones that tell a cat from a dog. It is not the number of looks (three passes: +0.03) and
  not the size of the step (larger: nothing, then divergence). It is the shape of the input.
- **The remedy is a decorrelating stage between the cortex and the word cells** (`cortex2.Relay`): +0.11 with the new
  cortex. In a brain this is lateral inhibition between the neurons that carry the summary (anti-Hebbian learning,
  Földiák 1990); here it is computed at once from the summaries of 6,000 lived pictures, when the cortex is made.
  That is a debt: it should be learned by a local rule, and during life.
- **Full-size corrections** (+0.03, only with the decorrelated code): the content dendrite's plasticity was "the
  cell's own recent error" times the error of the moment, which counts the error twice; the error of the moment
  already makes a cell that is right stop changing. `Words.plastic_by_error = False`. Checked on text lessons
  before any life (below).
- Together: **0.387 → 0.516 held-out naming (three seeds), with one cortex layer, the same pictures, the same
  number of moments.** Offline; a life is the test.

`data/visual_cortex2.pkl` is that cortex with its relay (`experiments/make_cortex2.py`).

**Full-size corrections and text** (`experiments/imagery_probe.py` with FULL=1; the offline mixed life of first words
and two words, old cortex, first ear, one pass, three seeds; means):

| | pictures named | same answer ×3 | first-words text | text beyond the parrot | two words |
|---|---|---|---|---|---|
| plasticity by the cell's own error (as it was) | 0.471 | 0.719 | 0.280 | 0.248 | 0.430 |
| every correction at full size | 0.476 | 0.794 | 0.368 | 0.330 | 0.432 |

Text beyond the parrot rises by 0.08 in each of the three seeds (0.246 → 0.319, 0.225 → 0.328, 0.272 → 0.343), as much
as the new ear gave; pictures on the old code and two words do not move. So the change that was found for pictures is
at least as much a change for words heard: the cells were learning three times too slowly from every moment.

**The finished cortex through the brain's own path** (`data/visual_cortex2.pkl`, relay inside, three seeds): held-out
naming 0.527 0.508 0.508 with full-size corrections, 0.492 0.498 0.503 without.

**A second layer** (`experiments/cortex3_probe.py`; 256 kinds in 16 groups, each listening to 32 of the first layer's
kinds; linear reference, COCO things / CIFAR + Commons):

| | layer 1 | layer 2 alone | both | time to code a picture |
|---|---|---|---|---|
| response scaled by contrast | 0.361 / 0.540 | 0.333 / 0.523 | 0.365 / 0.546 | 96 ms |
| not scaled | 0.383 / 0.545 | 0.373 / 0.540 | 0.392 / 0.543 | 93 ms (one layer: 26 ms) |

With local fan-in and a graded response the second layer no longer loses what the first had (the old second layer
did), but it adds 0.01 at most and costs three times the time. One layer goes into the lives. Depth that adds
something needs a reason to differ from the layer below; the literature's candidate is learning to predict the next
view of the same thing (docs/RESEARCH_VISION.md, 6).

**Lives.** `eyes2_s0..2` started 2026-11-17 16:42: world 3, born with `data/visual_cortex2.pkl` (one layer + relay),
full-size corrections, otherwise as `world3_s*` / `world3b_s*`, whose checkpoints up to 45–50,000 moments are the
baseline.

## Wide pages and a gaze that goes to what stands apart (2026-11-17, `experiments/look2_probe.py`, new eyes, seeds 0 and 1)

A truer fovea. The page is twice as large as the view (128 pixels, a thing on it 52). The eye sees it whole only
coarsely (the view's 64 pixels) and in full detail what it fixates: a window of half the page, which then looks as
the thing looks alone. And the reflex gaze goes only to what stands apart, its surround at most half as busy as
itself (`organic/gaze.py`, `apart`): on a single picture it then fixates nothing 87% of the time. New cortex with
relay, full-size corrections, 6,000 lived moments.

| the word cells get | single pictures | a thing on a page | with another beside it | either of the two | is there (base 0.52) | how many (base 0.35) |
|---|---|---|---|---|---|---|
| the whole view, seed 0 / 1 | 0.540 / 0.587 | 0.053 / 0.077 | 0.060 / 0.073 | 0.150 / 0.153 | 0.607 / 0.653 | 0.423 / 0.443 |
| + what the gaze fixates, match neurons | 0.520 / 0.587 | 0.467 / 0.530 | 0.347 / 0.307 | 0.620 / 0.637 | 0.747 / 0.727 | 0.420 / 0.477 |
| … the match neurons counting all-or-none bursts | 0.520 / 0.583 | 0.470 / 0.527 | 0.357 / 0.310 | 0.633 / 0.643 | 0.733 / 0.743 | 0.413 / 0.467 |

- A fixated thing on a page is named nearly as well as a thing alone (0.47–0.53 against 0.54–0.59), and looking no
  longer costs single pictures. With the earlier small pages and a gaze that fixated parts of single things the
  same eyes gave 0.32 and cost single pictures 0.14.
- "Is there a…?" 0.73–0.75. Counting stays near the base rate, with graded or all-or-none matching alike: an exact
  count needs every fixation's match to be right. And a two-year-old does not count (docs/RESEARCH_TWO_WORDS.md):
  **"how many?" leaves the two-words stage** and is asked in preschool, with the photo questions.
- In the brain: `SpeakingBrain._glimpse` takes a scene larger than the view; world 4's pages are 128 pixels; the
  two-words stage of world 4 is now a thing on a page named, "is there a…?", and the two-words text lessons.

## The new eyes in lives: first words in a third of the time (2026-11-17, evening; lives eyes2_s0..2)

World 3, born with `data/visual_cortex2.pkl` (one layer + relay) and full-size corrections; otherwise as the six
baseline lives (world3_s0..2, world3b_s0..2). First-words test, 300 held-out items; "beyond" is the score on the
items a last-word parrot gets wrong (the pass mark is 0.4, with the echo stage held at 80% of its passing score).

| moments in first words | baseline: beyond the parrot (six lives) | eyes2: beyond the parrot | eyes2 by source: CIFAR / COCO things / Commons / text |
|---|---|---|---|
| 5,000 | 0.30 0.34 0.36 0.31 0.32 0.38 (mean 0.34) | 0.38 0.41 0.40 | 0.34 0.55 0.35 / 0.33 0.30 0.39 / 0.73 0.62 0.67 / 0.20 0.17 0.20 |
| 10,000 | 0.34 0.38 0.36 0.37 0.34 0.39 (mean 0.36) | 0.42 – 0.45 | 0.47 – 0.47 / 0.32 – 0.35 / 0.65 – 0.68 / 0.27 – 0.27 |

Baseline by source at 5,000: CIFAR 0.41, COCO things 0.21, Commons 0.58, text 0.23.

- **eyes2_s1 passed first words at 20,000 moments of life, 5,000 moments after entering the stage.** The baseline
  lives passed at 60,000–85,000. The other two are above the mark (0.42, 0.45) at 20,000 and wait only for the echo
  stage to recover (0.49 and 0.45 against the 0.68 they must hold), the dip every life has had.
- The gain in the life is on photographs (COCO things +0.13, Commons +0.09) and the test as a whole (+0.06 at 5,000,
  +0.07 at 10,000). CIFAR, low at the first checkpoint (60 pictures a life), is level or above at the next.
- Offline the same change was worth +0.13 in naming. In the life the first-words test is also text and routines,
  which the eyes do not touch; the picture sources alone are up by about 0.08.
- eyes2_s1 then lived 5,000 moments of world 3's two words (the photo questions) and reached 0.40 there, where the
  old lives ended after 100,000 moments. At 25,000 it was moved to world 4 with eyes that look, match neurons, the
  episodic store and the intake limit (the same brain, resumed).

## 2026-11-18: the rebuilt two-words stage is passed once; the old one holds the new brains too

Overnight (the loop was silent; the lives ran alone):

| life | first words passed at | two words lived | two words (beyond the parrot; pass 0.5) |
|---|---|---|---|
| eyes2_s1 | 20,000 | world 4 (picture-book pages; looking, match neurons, episodic store) | **0.50 at 55,000: PROMOTED** (35,000 in the stage) |
| eyes2_s2 | 40,000 | world 3 (old stage: photo questions, counting) | 0.43 after 100,000: stops |
| eyes2_s0 | 110,000 | world 3 | 0.40 after 95,000 (stopped for memory) |

- s1 by source at its pass: text 0.46, a thing on a page named 0.41, "is there a …?" 0.70. First words 0.46 and
  echo 0.71 held. It is the first two-words pass of any life, and it is at the mark, on one checkpoint, one seed.
- It is not a like-for-like win over the old lives: the stage itself was rebuilt (counting and the photo questions
  moved to preschool). What it shows is that the program as rebuilt can be lived through by this brain.
- The new eyes and word cells alone do not pass the old stage: 0.40–0.43, where the old brains had 0.38–0.43.
- After promotion s1 lost what it had passed: in preschool page naming fell 0.41 → 0.2 and first words to 0.35
  within 30,000 moments. The stage's mix changed and the word cells' weights went with it (erasure, as measured
  for the COCO names on 2026-11-17).
- Seeds 0 and 2 were started into the rebuilt stage from their frozen first-words levels on 2026-11-18 11:56
  (`eyes2w_s0`, `eyes2w_s2`): the three-seed answer.

### What chance is beside each score (2026-11-18; the survey's first missing control)

| test | different answers | uniform chance | always the commonest lived answer | the brain (eyes2 lives) |
|---|---|---|---|---|
| first words: CIFAR names | 16 | 0.06 | 0.05 | about 0.47 |
| first words: Commons names | 16 | 0.06 | 0.07 | about 0.7 |
| first words: COCO names | 20 | 0.05 | 0.09 | 0.33–0.39 |
| two words: a thing on a page named | 25 | 0.04 | 0.05 | 0.41 (seed 1 at its pass) |
| two words: "is there a …?" | 2 | 0.50 | 0.52 | 0.70 (seed 1 at its pass) |
| preschool: "how many …?" | 3 | 0.33 | 0.36 | 0.3–0.35 |

- Naming is 5 to 10 times chance. "Is there a …?" is 0.70 against a floor of 0.52: above chance, not by much.
- **A caveat on the two-words pass.** The stage's score is the mean of three sources, and one of them is a yes/no
  question whose floor is 0.52. A learner at chance on it, with seed 1's other two scores (0.46, 0.41), would score
  0.46; seed 1 scored 0.52. So about a third of the distance to the pass mark that the rebuilt stage removed is the
  yes/no floor, not learning. The pass mark was set (0.5) when the stage had no such source. To be decided with
  Kris: score "is there" above its floor ((score − 0.5) / 0.5), or leave it and say so. Left as it is for now; the
  per-source scores are in every record.
- The 300-item first-words test holds 248 items (60 for each of four sources, 8 social routines): a per-source
  score has a standard error of about 0.06, the stage score about 0.03.

## 2026-11-18: a new word, a named thing and an unnamed thing (the new-word bias: absent; a candidate gives a weak one)

Children from about 17 months take a new word for the thing that has no name yet (mutual exclusivity). The survey
of 2026-11-18 rates it the most telling behaviour test for a grounded associative learner: text-only models trained
by gradient show the opposite. Nothing in this brain was built for it. `experiments/newword_probe.py`: the word
cells as in the world 4 lives (new cortex and relay, wide pages, gaze, match neurons, full-size corrections; no fast
store) live 6,000 moments with 19 kinds named and 4 kinds never shown; then 60 trials from the same grown cells: a
page with a thing of a known kind and a thing of an unseen kind, a made-up word said of it once as a name is. Read:
is the new word's cell then driven more by the unnamed thing than by the named one, each seen alone (chance 0.5)?

| | seed 0 | seed 1 | seed 2 | mean |
|---|---|---|---|---|
| the brain as it is: drawn to the unnamed thing | 0.50 | 0.55 | 0.48 | 0.51 |
| ... control, two unnamed things | 0.58 | 0.57 | 0.48 | 0.54 |
| candidate ("unclaimed"): drawn to the unnamed thing | 0.68 | 0.65 | 0.63 | **0.66** |
| ... control, two unnamed things | 0.55 | 0.55 | 0.50 | 0.53 |
| ... candidate, other pictures of the two kinds | 0.50 | 0.60 | 0.52 | 0.54 |
| says the new word of the unnamed thing afterwards | 0.00 | 0.00 | 0.00 | 0.00 |

- **As it is, the brain has no new-word bias** (0.51; my prediction before the run). The reason is in one line of
  the word cells: a cell that fires with no view driving it yet learns from the average of the views. Nothing sends
  the new word to the view the other cells do not claim.
- **The candidate**: such a cell takes each view as far as no cell is driven by it yet (`Words.unclaimed`, a probe's
  switch). Then the bias is there, weakly: 0.66 over 180 trials (standard error 0.035) against 0.53 for two unnamed
  things. It does not reach other pictures of the kind (0.54), and held-out naming of the known kinds is unchanged
  (0.577, 0.573, 0.626 in both).
- **Not adopted.** It was written to produce this behaviour, which is what the project's first rule warns against,
  and the effect is small. It stays as a switch. What it shows is where the bias would have to come from: from
  competition between word cells for a view, which the delta rule alone does not have.
- **The larger fact under both this and fast mapping** (2026-11-17): one hearing moves the slow synapses very
  little (the new cell's drive after it: 0.03, where a known name's is 0.5–1), and the new word is never said. The
  fast store answers only when the same whole view returns. A fast store keyed by the fixated thing, not the whole
  view, is the open design: it would give fast mapping of a thing on a page, and a place for the bias to act.
- Honest limits: 4 unseen kinds a seed; made-up words pass through an ear that never heard them; the measure is
  the cell's drive, the brain's stand-in for where an infant looks.

## 2026-11-18 (evening): the rebuilt two-words stage on three seeds

Each brain entered the picture-book stage (world 4: looking, match neurons, episodic store) after passing first
words. Seed 1 lived 5,000 moments of the old stage first; seeds 0 and 2 were continued from their frozen
first-words levels (`eyes2w_s0`, `eyes2w_s2`).

| seed | two words, beyond the parrot (pass 0.5) | text | a thing on a page named | "is there a …?" | first words held | echo held | outcome |
|---|---|---|---|---|---|---|---|
| 1 | 0.50 at 35,000 moments in the stage | 0.46 | 0.41 | 0.70 | yes | yes | **PROMOTED** (2026-11-18 00:14) |
| 2 | 0.56 at 40,000 | 0.48 | 0.45 | 0.79 | yes | yes | **PROMOTED** (2026-11-18 17:29) |
| 0 | 0.50–0.51 at 55,000–60,000 | 0.41 | 0.35–0.37 | 0.72–0.76 | yes (0.50) | no (0.42–0.62; needs 0.67) | at the mark, held back by the echo; 40,000 moments of its budget left |

- **All three seeds reach the pass mark of the rebuilt stage; two are promoted.** The old stage held every brain,
  old or new, at 0.38–0.43.
- The caveat of the chance table stands: "is there a …?" has a floor of 0.52. With that source at its floor the
  three would score about 0.46, 0.48 and 0.43. Page naming (chance 0.04) and text carry the rest.
- Seed 0 shows the echo dip once more: its echo wanders between 0.42 and 0.69 while everything else holds. The
  novelty drive did not settle it. This is now the most frequent reason a brain waits at a stage it has passed.
- Seed 2 crossed slowly: 0.49 at 5,000 moments, 0.46–0.49 for 25,000 more, then 0.56, 0.52, 0.56.
- **Read again with the echo observed, not held (Kris's correction, 2026-11-18, docs/CRAFT.md): all three seeds
  pass the rebuilt stage.** Seed 1 at 35,000 moments in the stage (0.50), seed 2 at 30,000 (0.56), seed 0 at 45,000
  (0.52, first words 0.52). Seed 0 was relaunched under the new rule at 20:19 and is promoted at the next
  checkpoint at which it is at the mark again.

## 2026-11-18 (evening): a backprop reference of the same shape

`experiments/backprop_reference.py` (numpy; gradients checked against finite differences): the same decorrelated
windows in, 256 filters, the same response and regional average, a linear readout to the names, trained end to end
by backprop (softmax, Adam 0.001, batches of 8) on the very 8,000 naming moments a seed's word cells lived in
`words_on_cortex.py`. Held-out naming, mean of CIFAR, Commons and COCO things, three seeds:

| | after 1 pass (the brain's exposure) | 2 passes | 5 passes |
|---|---|---|---|
| backprop, filters and readout | 0.390 (0.368, 0.368, 0.433) | 0.448 | 0.504 |
| the cortex's own filters kept, readout by gradient | 0.390 | 0.421 | 0.470 |
| random filters kept, readout by gradient | 0.269 | 0.350 | 0.389 |
| **the brain: cortex, relay, word cells, each moment once** | **0.516** (0.533, 0.508, 0.508) | – | – |
| ridge on the brain's code, the same moments (batch) | 0.56 | | |

- **At the same exposure the brain names more than backprop of the same shape (0.52 against 0.39); backprop needs
  five passes over the same moments to come level (0.50).** This is the niche the survey said local learners have:
  learning from each moment once.
- The cortex's developed filters are worth as much as backprop's after one pass (0.390 both) and clearly more than
  random filters (0.269): with the new cortex, development is no longer worse than no development.
- Honest limits. One learning rate and one optimiser were tried for the reference, so it is lightly tuned. The
  brain had seen unlabelled pictures before (its cortex developed on them, its relay settled on 6,000 of them); the
  reference starts from random filters but shares the decorrelated windows. A deeper backprop network with
  augmentation would do better than this one; the comparison is of the same shape, not of the best that backprop can do.

## 2026-11-20: a public benchmark as a one-pass stream (first seed)

The paper's controlled core (docs/PUBLISH.md). A cortex develops without labels on CIFAR-100's pictures; then every
labelled CIFAR-10 training picture is seen once, in a random order; 2,000 held-out test pictures are named at
points of the stream (`experiments/bench_codes.py`, `bench_stream.py`, `bench_backprop.py`). Seed 0; more seeds and
the tuned backprop runs are to come, so this is a first reading, not a result.

| learner on the cortex's code | after 1,000 | 5,000 | 10,000 | 50,000 pictures |
|---|---|---|---|---|
| streaming LDA + relay | 0.424 | 0.619 | 0.670 | **0.741** |
| ridge on all seen so far + relay | 0.469 | 0.622 | 0.659 | 0.736 |
| streaming LDA | 0.486 | 0.623 | 0.664 | 0.722 |
| ridge on all seen so far | 0.484 | 0.607 | 0.650 | 0.709 |
| **word cells + relay (the brain's path)** | 0.491 | 0.599 | 0.623 | **0.686** |
| word cells, no relay | 0.337 | 0.486 | 0.500 | 0.581 |
| nearest class mean + relay | 0.485 | 0.549 | 0.559 | 0.567 |
| nearest class mean | 0.306 | 0.317 | 0.312 | 0.312 |
| the same on a never-developed cortex (random filters): word cells + relay | 0.502 | 0.606 | 0.636 | **0.691** |
| ... streaming LDA | 0.471 | 0.635 | 0.660 | 0.720 |
| ... nearest class mean + relay | 0.498 | 0.573 | 0.582 | 0.598 |
| backprop of the same shape, random start, rate 0.0003, one picture a step (tuning, first 10,000 only) | 0.263 | 0.427 | 0.479 | – |
| ... 8 a step / 32 a step | 0.296 / 0.242 | 0.395 / 0.348 | 0.446 / 0.397 | – |

What it says so far:
- **The word cells are not the best learner without gradients on this code.** Streaming LDA and ridge, which keep
  the pictures' second moments and invert a 4,096 x 4,096 matrix, are 2 to 5 points above them from 5,000 pictures
  on (their shrinkage was picked on the test pictures: generous to them). In the first 1,000 pictures the word
  cells are level with the best.
- **The relay is worth 10 points to the word cells** (0.581 → 0.686) and 25 to nearest class mean. The decorrelation
  finding of 2026-11-17 holds on a public set.
- **The cortex's development buys nothing here.** Random filters on the same decorrelated windows do as well
  (0.691 against 0.686). On the lives' own pictures a gradient readout preferred the developed filters (0.39
  against 0.27 after one pass, 2026-11-18, without the relay); through the relay, on CIFAR-10, the difference is
  gone. This is the literature's warning (random whitened patches are hard to beat) arriving on our own table.
- **Backprop of the same shape is well behind at equal exposure in the first three settings tried** (0.40–0.48
  after 10,000 pictures against 0.62). Six more settings are running; the claim waits for them and for replay.
- The "seen once, twenty pictures later" column of the first run is not reported: with the classes long known it
  is not fast mapping. `experiments/bench_newclass.py` (a class held back, then shown 1, 5, 20 times) replaces it.

### The benchmark's first seed, finished (2026-11-20, morning)

- **Backprop of the same shape, nine settings, first 10,000 pictures:** 0.397 to 0.527; best at the edge of the grid
  (rate 0.003, 32 pictures a step), so the grid was widened (running). At the same point: word cells + relay 0.623,
  streaming LDA 0.664. Not yet the tuned number.
- **Random filters, all learners after 50,000 pictures:** word cells + relay 0.691, streaming LDA 0.720 (with the
  relay 0.719), ridge + relay 0.719, nearest class mean + relay 0.598. Developed filters: 0.686, 0.722 (0.741),
  0.736, 0.567. Development is worth at most two points to the readouts that invert a matrix, nothing to the word
  cells.
- **A new class shown once, five times, twenty times** (`bench_newclass.py`; five classes held back in turn; 5,000
  pictures of the other nine first; 20 other pictures after each showing):

  | learner | the pictures shown are named with the new name (1x / 5x / 20x) | 200 other pictures of the new class | old classes still right |
  |---|---|---|---|
  | word cells | 0.00 / 0.00 / 0.08 | 0.00 / 0.00 / 0.00 | 0.61–0.62 |
  | word cells + episodic store | 1.00 / 1.00 / 1.00 | 0.00 / 0.00 / 0.00 | 0.62–0.63 |
  | nearest class mean | 1.00 / 1.00 / 0.97 | 0.00 / 0.01 / 0.08 | 0.56 |
  | linear discriminant analysis from the sums | 1.00 / 1.00 / 1.00 | 0.00 / 0.00 / 0.00 | 0.59 |

  The fast/slow finding of the lives holds on the public set: the word cells alone do not have a picture they saw
  once (0.00), with the store they have it (1.00), and the old classes are untouched. Two honest additions: the
  other learners have the shown picture too, by construction (they add it to sums at full weight; it is the word
  cells that are slow, by design); and **nobody reaches the kind**: twenty pictures of a new class give 0.08 at
  best. One-shot learning here is memory of a picture, not of a category, for every learner tried.

## 2026-11-20 (night): the benchmark on three seeds (cortex, stream order and learners all reseeded)

`out/bench/queue2.sh` ran unattended from 07:00 to 21:00 (logs: `out/bench/backprop_tune_s0.log`,
`backprop_full.log`, `stream_seeds.log`, `newclass_seeds.log`). CIFAR-10, every training picture once; 2,000 held-out
pictures named. Mean of three seeds ± their spread, where three were run; one seed otherwise (marked 1).

| learner (developed cortex unless said) | after 500 | 5,000 | 50,000 pictures |
|---|---|---|---|
| streaming LDA + relay | 0.375 ± 0.021 | 0.620 ± 0.002 | **0.739 ± 0.001** |
| ridge on everything seen + relay | 0.395 ± 0.010 | 0.620 ± 0.003 | 0.735 ± 0.001 |
| streaming LDA + relay, random filters | 0.397 | 0.599 | 0.719 ± 0.004 |
| **word cells + relay, random filters** | 0.388 ± 0.034 | 0.602 ± 0.003 | **0.693 ± 0.002** |
| **word cells + relay** | 0.398 ± 0.027 | 0.595 ± 0.005 | **0.687 ± 0.005** |
| backprop, same shape, 4 earlier pictures lived again per new one (1) | 0.355 | 0.550 | 0.688 |
| backprop, same shape, 1 lived again per new one | 0.277 ± 0.012 | 0.490 ± 0.020 | 0.661 ± 0.011 |
| backprop, same shape, start from the developed filters (1) | 0.297 | 0.481 | 0.629 |
| **backprop, same shape, one pass** | 0.242 ± 0.005 | 0.466 ± 0.008 | **0.616 ± 0.023** |
| word cells, no relay | 0.312 ± 0.014 | 0.486 ± 0.014 | 0.591 ± 0.007 |
| nearest class mean + relay | 0.426 ± 0.005 | 0.548 ± 0.004 | 0.569 ± 0.002 |
| backprop readout on the developed filters, kept (1) | 0.296 | 0.476 | 0.550 |

Backprop: softmax, Adam, 0.003 at 32 pictures a step, the best of 14 settings on the first 10,000 pictures of seed 0
(0.40–0.53 there; the wider grid found nothing better than the first grid's edge). It learns its 256 filters from
random ones and has no relay.

What three seeds say:
- **The word cells through the relay are 7 points above one-pass backprop of the same shape at the end, 13 at 5,000
  pictures, 16 at 500.** The spread between seeds is small (0.005 against 0.023), so this is not noise.
- **Backprop needs each picture about five times to draw level** (0.688 with four lived again per new one, one seed).
- **Without the relay the word cells are not ahead** (0.591 against 0.616: within backprop's spread). The lead is the
  relay's: a fixed, decorrelated code read by a local delta rule, against filters learned by gradient in one pass.
  Whether a *gradient* readout on the same relayed code does as well as the word cells is the control now running
  (`experiments/bench_readout.py`); if it does, the sentence is "decorrelated fixed features are what makes one pass
  enough", and the word cells are one way to read them, not a better one.
- **Development buys nothing, on three seeds** (random filters 0.693 ± 0.002, developed 0.687 ± 0.005; for streaming
  LDA development is worth two points). Backprop started from the developed filters ends where it ends from random
  ones (0.629, 0.627).
- **The readouts that keep the second moments stay 5 points above the word cells** (0.739, 0.735).
- **A new class** (`newclass_seeds.log`, seeds 1 and 2 as seed 0): word cells name the shown pictures 0.00 / 0.00 /
  0.05–0.08 after 1 / 5 / 20 showings; with the episodic store 1.00 / 0.96–1.00 / 0.99–1.00; other pictures of the
  new class 0.00 for both; nearest class mean reaches 0.08 of the kind after 20 showings, LDA 0.00. Old classes
  untouched everywhere. The fast/slow dissociation holds on three seeds; nobody reaches the kind.

## 2026-11-20 (night): how far two words goes with nothing artificial (lives cleanw_s0..2)

From the clean lives' first-words levels, held in two words (PASS_ABOVE=0.99) for the stage's budget. No novelty
drive, no replay, the strict judge, the adult always recasts. `above` = judged answers on the questions a parrot
cannot answer, above the best blind strategy, at each 300-item test.

| age (moments) | seed 0: first words / two words | seed 1 | seed 2 |
|---|---|---|---|
| 20,000–25,000 (entering) | 0.28 / 0.19 | 0.36 / 0.15 | 0.40 / 0.23 |
| 35,000 | 0.34 / 0.31 | 0.38 / 0.22 | 0.37 / 0.40 |
| 50,000 | 0.38 / 0.37 | 0.44 / 0.36 | 0.43 / 0.36 |
| 65,000 | 0.39 / 0.35 | 0.43 / 0.36 | 0.44 / 0.38 |
| 80,000 | 0.43 / 0.41 | 0.47 / 0.32 | 0.47 / 0.38 |
| 95,000 | 0.40 / 0.41 | 0.44 / 0.33 | 0.45 / 0.41 |

- **Two words rises for 20,000–30,000 moments in the stage and then flattens**: seed 2 from 35,000 (0.36–0.41),
  seed 1 from 50,000 (0.30–0.36), seed 0 creeps up to the end (0.37 at 45,000, 0.41 at 80,000). By source at the
  end: a thing on a page 0.33–0.39, the adults' two-word lessons 0.30–0.35, "is there a …?" 0.27–0.58 (the widest
  spread between seeds; seed 1's sits at 0.27–0.42).
- **First words keeps rising while two words is lived** (0.28 → 0.43, 0.36 → 0.44, 0.40 → 0.45): with 30% of the
  moments going back to earlier stages, nothing is lost and something is gained. The loss seen in preschool is not
  what a stage change must cost.
- Observed, not asked: the yes bias stays slightly negative (−0.04, −0.17, −0.10: "no" a little more often than
  right); the question's last word is said back in 0.07–0.10 of answers throughout; the store holds 55% talk.
- **For the mark (Kris's to set):** at 0.25 the lives left after 10,000–15,000 moments, when the stage had only
  begun. At 0.35 all three seeds would pass after 20,000–30,000 moments in the stage, near where each flattens
  (0.31–0.41). A different rule in the spirit of "observed, not targets": leave a stage when its curve has stopped
  rising, wherever that is. Both are proposals; nothing is changed.

## 2026-11-20 (night): what the cortex's development did to its kinds (`experiments/cortex_dev_probe.py`)

The benchmark's question, taken as a question about the mechanism and not about the number: winner-take-all Hebbian
development buys nothing over never developing. Before any why, what did it do? The benchmark's cortices, three
seeds, on windows of 200 unlabelled pictures and the summaries of 5,000 benchmark pictures (nothing changed):

| | developed (seeds 0 / 1 / 2) | never developed |
|---|---|---|
| a kind's likeness to where it was born (cosine) | 0.24 / 0.23 / 0.24 | 1 |
| how heavy-tailed a kind's drive is (excess kurtosis) | 0.91 / 0.95 / 0.94 | −0.21 / −0.20 / −0.19 |
| how evenly the kinds share being strongest (1 = even) | 0.994 | 0.91 |
| likeness between two kinds: mean of \|cosine\| | 0.21 | 0.09 |
| … the most alike 1% of pairs | **0.89** | 0.29 |
| directions that carry the summary's variance (of 4,096) | 10.7 / 10.6 / 11.2 | 10.9 / 12.0 / 12.7 |

- **Development is real**: every kind moved far from its start, the kinds answer more rarely and more strongly
  (they have found features in the decorrelated windows), and all are used evenly (the conscience works).
- **And it made copies.** 658 pairs of kinds are alike above a cosine of 0.8 (the most alike 1%, about 330 pairs,
  above 0.89), where no pair of random kinds is (their most alike 1%: 0.29). Winner-take-all with a conscience sends the kinds to where the windows are dense, and
  nothing keeps two kinds from settling on the same feature. 256 kinds in a 75-dimensional window space: random
  kinds cover it evenly; developed kinds gain selectivity and lose coverage. The summary ends up no richer (the same
  eleven or so strong directions).
- **What is missing is known in cortex**: neurons with like tuning inhibit each other, and that inhibition is
  itself learned (anti-Hebbian lateral connections: Földiák 1990). Hebbian feedforward learning with anti-Hebbian
  lateral learning gives kinds that are selective *and* different. Our layer has the first half and a conscience.
- **It is the same missing mechanism as the relay's.** The relay removes the summary's correlations and is computed
  in batch before the life (the paper's stated debt; queue item 9). Lateral anti-Hebbian learning among the kinds
  would be one local rule for both: no copies during development, and a decorrelated code afterwards.

**Proposal (not built; the organic check written first).** (1) Organic? Yes: learned lateral inhibition between
neurons of like tuning is among the best-established circuits in sensory cortex, it is local (two neurons that fire
together come to inhibit each other), and it sets no behaviour. (2) Is it data, training or size? None: it is a
missing local rule, and it would *remove* a hand-computed part. (3) The motive is not a number: the benchmark may
not move at all (random kinds already cover the space, and the batch relay already decorrelates). What it would
give is a cortex whose every step is learned online by local rules, and an answer to whether development has a role
once the kinds are kept apart. To be tried as a probe on the benchmark's codes first, measured by the table above
(copies gone? selectivity kept?) before any accuracy is read.

### First try of learned lateral inhibition: it does not work in this form (`experiments/lateral_probe.py`, seed 0)

Three local rules on the benchmark cortex's decorrelated windows, kinds born random: an active kind moves towards the
window in proportion to its activity; two kinds active together more than by chance come to inhibit each other; a
kind active too often raises its threshold (to be active for a tenth of the windows). Read by the table above, not
by accuracy:

| | born | winner-take-all + conscience | lateral, inhibition as fast as the pull (2,000 pictures) | lateral, inhibition 20x faster (16,000) |
|---|---|---|---|---|
| selectivity (kurtosis of the drive) | −0.21 | 0.91 | 0.47 | 0.41 |
| pairs of kinds alike above 0.8 | 0 | 658 | 2,453 | 1,377 |
| responses alike, top 1% of pairs | 0.41 | 0.86 | 0.96 | 0.90 |

**Worse on both counts**, and the reason is visible in the run: the inhibition never settles (mean 0.8 → 1.7 → 3.1 →
5.0 over the run, largest 180), thresholds climb to half the largest possible drive, and the kinds' settled
activities stay alike (0.90). My rule lets inhibition grow for as long as two kinds are ever active together, with
nothing that brings it back, and the activity under such inhibition does not settle (it swings). So the kinds all
learn from the same windows before they are kept apart. This is a fault of my formulation, not evidence against the
mechanism: the published networks of this kind have a decay in both sets of synapses and activity that provably
settles (Földiák 1990; Zylberberg et al. 2011; the similarity-matching networks of Pehlevan & Chklovskii). **Next:
read those rules in the papers themselves and build the probe on one of them, unchanged.** No codes were made and no
accuracy was read.

## 2026-11-21: is the lead the word cells' or the code's? A gradient readout on the same code (`bench_readout.py`)

The control a reader will ask for after the three-seed table. The code is kept exactly as the word cells get it; only
a readout to the ten classes is learned by the gradient of a softmax, each picture once, in the stream's order.
Seventeen settings learn side by side (plain steps at five rates; Adam at four rates and 1, 8 or 32 pictures a step);
reported: the setting best after 10,000 pictures. Seeds 0 and 1 (seed 2 and the random filters still running).

| after 50,000 pictures (5,000 in brackets) | seed 0 | seed 1 |
|---|---|---|
| word cells through the relay | 0.686 (0.599) | 0.693 (0.588) |
| gradient readout through the relay, plain steps | 0.696 (0.594) | 0.702 (0.591) |
| gradient readout through the relay, Adam | 0.689 (0.610) | 0.704 (0.594) |
| word cells, no relay | 0.581 (0.486) | 0.598 (0.468) |
| gradient readout, no relay, plain steps | 0.558 (0.448) | 0.568 (0.418) |
| gradient readout, no relay, Adam | 0.567 (0.406) | 0.582 (0.446) |

- **The lead is the code's.** A gradient readout on the relayed code does as well as the word cells, a point better
  at the end. So what puts both 7 to 8 points above end-to-end backprop in one pass is not the word cells' rule: it
  is that the features are fixed and decorrelated, and only a single layer of synapses has to learn.
- **This is as it should be, and the paper must say it plainly.** A delta rule on one layer of synapses is gradient
  descent on that layer; "no backpropagation" means no error is sent back through layers, not that the last layer
  learns by some other principle. The word cells are a local, online reader of the code, level with the gradient
  reader, a point or two ahead of it without the relay, and they do more than classify (order, cues, replies).
- **What stands as the finding:** fixed features with decorrelation at two places, read by one layer of local
  synapses, learn faster from a single pass than the same shape trained end to end; backprop needs about five
  times the exposure to draw level. And the relay is worth 10–13 points to any online reader, gradient or not.

## 2026-11-21 (morning): three things that ran overnight

**1. The readout control, all three seeds, and on random filters** (`out/bench/readout_*.log`). Gradient softmax
readout through the relay, the setting best after 10,000 pictures: plain steps 0.696 / 0.702 / 0.685 (mean 0.694),
Adam 0.689 / 0.704 / 0.683; word cells 0.686 / 0.693 / 0.682 (0.687). On random filters: 0.703 / 0.702 / 0.702
against the word cells' 0.693. Without the relay the gradient readout is at 0.56–0.58 on developed filters and
unsteady on random ones (0.46–0.59), the word cells at 0.58–0.60. The reading of 2026-11-21 stands on three seeds:
the lead over end-to-end backprop is the code's.

**2. Lateral inhibition on the published rules, full run** (`out/bench/lateral_s0.log`, 16,000 pictures, seed 0):

| | born | winner-take-all + conscience | Hebbian/anti-Hebbian network |
|---|---|---|---|
| selectivity (kurtosis of the drive) | −0.21 | 0.91 | 0.31 |
| pairs of kinds alike above 0.8 | 0 | 658 | 1,204 |
| the layer's usual responses alike, top 1% | 0.41 | 0.86 | 0.87 |
| activities settled under the learned inhibition alike, top 1% | – | – | **0.40** |

The network is stable (inhibition mean 0.08, largest 1.3, every kind active 14% of the time, none silent), and it
does what it is derived to do: the *activities* are kept apart. It does not move the *filters* apart; they are more
alike than winner-take-all's, and it is the inhibition that separates what they say. So my question was put wrongly:
"copies" among filters are not a fault if the circuit that reads them has learned inhibition. The thing to measure
is the code made of the settled activities, which this probe has not made (heavier: every window settles). Not
done yet; no accuracy read.

**3. A life with a never-developed cortex** (ablation arm 1: `ablrand_s0..2`, three seeds from birth, at 45,000
moments of 50,000; control: the clean lives then `cleanw_s0..2` at the same age). Score above the blind floor:

| at 45,000 moments | never-developed cortex (seeds 0 / 1 / 2) | control |
|---|---|---|
| first words passed at | 15,000 / 15,000 / 15,000 | 15,000 / 20,000 / 15,000 |
| first words | 0.38 / 0.39 / 0.41 | 0.38 / 0.42 / 0.45 |
| two words, all | 0.12 / 0.10 / 0.10 | 0.37 / 0.31 / 0.38 |
| … naming a thing on a page | 0.02 / 0.00 / 0.10 | 0.37 / 0.25 / 0.37 |
| … "is there a …?" | 0.15 / 0.09 / 0.00 | 0.45 / 0.30 / 0.48 |
| … the adults' two-word lessons (text) | 0.20 / 0.19 / 0.21 | 0.28 / 0.37 / 0.29 |

- **Single pictures are named as well without development** (as on the benchmark), and first words is passed as
  early.
- **A thing on a page is not named without it** (0.00–0.10 against 0.25–0.37), on all three seeds. So development
  does buy something, and the benchmark could not show it: a benchmark picture is one thing filling the view; a
  page is several things, and the brain must look at one of them. Which step fails without developed kinds (where
  the gaze goes, or what a small fixated thing looks like to the word cells) is not known yet: `look2_probe.py` on
  the two cortices will say. The lives end at 50,000; then the next arm (no relay) starts by itself.
- At the end (50,000 moments): first words 0.41 / 0.41 / 0.41, pages 0.20 / 0.19 / 0.16; the control at 50,000:
  0.38 / 0.44 / 0.43 and 0.37 / 0.36 / 0.36.

## 2026-11-23: what each part buys in a life (five ablation arms, three seeds each, 50,000 moments)

`out/tmp/ablation_queue.sh`, finished 2026-11-22 10:28. Each arm: the clean lives' launch line with one part taken
away, from birth, kept in the pages stage (W2, until now called "two words") to 50,000 moments. Control: the clean
lives, then `cleanw`, at the same age. Score above the blind floor, seeds 0 / 1 / 2 (mean).

| | first words | pages, all | naming a thing on a page | "is there a …?" | the adults' short lessons |
|---|---|---|---|---|---|
| **control** | 0.38 / 0.44 / 0.43 (0.42) | 0.37 / 0.36 / 0.36 (0.36) | 0.31 / 0.39 / 0.37 (0.36) | 0.52 / 0.36 / 0.45 (0.44) | 0.30 / 0.32 / 0.26 (0.29) |
| never-developed cortex | 0.41 / 0.41 / 0.41 (0.41) | 0.20 / 0.19 / 0.16 (0.18) | 0.07 / 0.02 / 0.03 (0.04) | 0.30 / 0.27 / 0.24 (0.27) | 0.24 / 0.27 / 0.20 (0.24) |
| no relay | 0.35 / 0.36 / 0.34 (0.35) | 0.23 / 0.26 / 0.32 (0.27) | 0.21 / 0.19 / 0.19 (0.19) | 0.27 / 0.36 / 0.58 (0.40) | 0.21 / 0.24 / 0.21 (0.22) |
| no episodic store | 0.41 / 0.44 / 0.47 (0.44) | 0.37 / 0.34 / 0.41 (0.37) | 0.50 / 0.40 / 0.45 (0.45) | 0.39 / 0.39 / 0.55 (0.44) | 0.21 / 0.24 / 0.24 (0.23) |
| no looking | 0.45 / 0.42 / 0.41 (0.42) | 0.19 / 0.23 / 0.20 (0.21) | 0.03 / 0.01 / 0.02 (0.02) | 0.27 / 0.42 / 0.39 (0.36) | 0.26 / 0.25 / 0.19 (0.23) |
| no match neurons | 0.41 / 0.42 / 0.43 (0.42) | 0.26 / 0.37 / 0.25 (0.30) | 0.36 / 0.31 / 0.32 (0.33) | 0.15 / 0.49 / 0.24 (0.29) | 0.28 / 0.31 / 0.20 (0.26) |

First words was passed (old mark, 0.25) at 15,000 moments by every arm, except two seeds without the relay (20,000),
like one control seed.

- **The relay** is the only part whose absence costs first words (0.35 against 0.42, all three seeds), and it halves
  naming on a page (0.19 against 0.36). As on the benchmark.
- **Looking** is what naming a thing on a page is made of (0.02 without it) and costs single pictures nothing.
- **The cortex's development**: nothing for single pictures, everything for a thing on a page (0.04, the level of a
  brain that does not look), and "is there a …?" falls to 0.27. See below.
- **Match neurons**: "is there a …?" falls on two of three seeds (0.15, 0.24 against 0.49 on the third); naming is
  untouched. A weak result: the spread between seeds is as large as the effect.
- **The episodic store buys nothing that these tests ask for**, and naming a thing on a page is *higher* without it
  on all three seeds (0.45 against 0.36). Its job, a name heard once, is not in any stage's test (it is measured
  apart: 0.9 against 0.1). A store that holds 55% leisure talk and answers by likeness of whole views may be
  getting in the way on pages. To be looked at before anything is claimed.

### Why is a thing on a page not named with never-developed kinds? Not answered yet

- The gaze is not the reason: it works from colour (`organic/gaze.py`) and does not use the kinds.
- In the probe (`look2_probe.py`, wide pages, 6,000 moments lived half single pictures and half pages, seeds 0 / 1)
  never-developed kinds do nearly as well: single pictures 0.530 / 0.563 (developed 0.520 / 0.587), a fixated thing
  on a page **0.370 / 0.450** (developed 0.467 / 0.530), "is there" 0.733 / 0.737 (0.747 / 0.727).
- In the life the same cortex gives 0.04 where developed kinds give 0.36, and its answers look like those of a brain
  that does not look: wrong names and run-together ones ("elephantbirdbanana"). So the probe does not reproduce the
  life. What differs: in the life the pages come after first words, the pages are the world's, and the store, the
  chooser and the mouth are there. **Next: on the saved brains (out/ablrand_s0.pkl, out/cleanw_s0.pkl), view by
  view on the test pages: what does the word cells' drive say for the whole page, and for each fixation?**

## 2026-11-23: the lateral network's settled activities as the code (seed 0, 10,000 pictures)

`out/bench/stream_settled_s0.log`. The Hebbian/anti-Hebbian network (Pehlevan & Chklovskii's rules) developed on
unlabelled pictures; the summary is made of its settled activities.

| after 10,000 pictures (5,000) | settled activities | winner-take-all kinds, usual response |
|---|---|---|
| word cells, no relay | **0.595** (0.578) | 0.500 (0.486) |
| word cells + batch relay | **0.670** (0.629) | 0.623 (0.599) |
| nearest class mean, no relay / + relay | 0.364 / 0.593 | 0.312 / 0.559 |
| streaming LDA, no relay / + relay | 0.668 / 0.662 | 0.664 / 0.670 |

- **Learned lateral inhibition does part of the relay's work, by a local rule, online**: without any relay the word
  cells gain 9.5 points on its code (0.500 → 0.595); the batch relay is worth 12 on the old code. A relay on top
  still adds 7.5 (0.670, above every word-cell number at 10,000 pictures so far).
- Streaming LDA is unmoved (0.66–0.67 either way): the code holds no more than before; it is better conditioned for
  a learner that sees each picture once. That is the same thing the relay does.
- One seed, a short stream, read once. Not a claim yet; and by rule 7 the number is not the point: the point is that
  the one part computed in batch has a local, learned form that goes most of the way. Next: three seeds on the whole
  stream; lateral inhibition among the 4,096 summary neurons (what the relay itself is) by the same rule.

## 2026-11-23 (afternoon): it is the store's key that fails on pages (`experiments/page_views_probe.py`)

Two things in the ablation table had no explanation: a never-developed cortex names single pictures and not a thing
on a page; and naming on a page is higher without the episodic store. Saved brains, 100 held-out pages each, nothing
learning. Share of pages named right:

| brain (seed) | the brain as it lives | the same, its store silent | some fixation alone | the coarse whole page alone |
|---|---|---|---|---|
| control (0 / 1 / 2; age 115,000–120,000) | 0.36 / 0.45 / 0.41 | **0.48 / 0.49 / 0.50** | 0.54 / 0.52 / 0.48 | 0.08 / 0.11 / 0.10 |
| never-developed cortex (0 / 1 / 2; 50,000) | 0.15 / 0.07 / 0.12 | **0.43 / 0.33 / 0.44** | 0.46 / 0.39 / 0.44 | 0.02 / 0.05 / 0.03 |
| no relay (0) | 0.27 | 0.38 | 0.39 | 0.10 |
| no match neurons (0) | 0.38 | 0.45 | 0.53 | 0.08 |
| no store (0) | 0.52 | – | 0.51 | 0.08 |

- **Every brain names the fixated thing alone about as well as it can name at all** (developed 0.48–0.54,
  never-developed 0.39–0.46). The never-developed cortex is not blind to a thing on a page.
- **With the store silent every brain with a store names more pages**: the control +0.04 to +0.12, the
  never-developed cortex +0.26 to +0.32. Its "failure" on pages was the store's.
- **Why:** the store is written and read under the whole view only (`organic/words.py`: `x[0]`). A page is seen
  whole only coarsely, and coarse pages look alike: 6–8% of pairs of test pages are alike enough for the store to
  answer (likeness in the top 5% of pairs: 0.84; with never-developed kinds up to 0.999), where no two single
  pictures are (top 5%: 0.05–0.07). So on a page the store gives back the name heard on another page, at full
  strength, against the fixation's right one. When the brain is wrong although a fixation alone is right, what it
  says is most often the whole page's answer.
- So, corrected: **development of the kinds is worth 0.05–0.10 on a fixated thing, not everything**; and **the
  store, as keyed, costs naming on a page in every brain that has it.** The ablation table stands as measured; its
  reading changes.

**Proposal: the store keeps a moment under what the eye was on** (queue item 10, now with a measured reason).
Organic check, written before building: (1) Organic? In primates the hippocampus is tied to where the eyes are:
cells that answer to the place looked at rather than the place stood in, and more fixations at study go with more
hippocampal activity and better memory [check: Rolls's spatial view cells; Liu, Shen, Olsen & Ryan 2017]. A moment
kept under the fixated window is closer to that than a moment kept under a blurred whole scene. It wires no
behaviour: the store still only says "a moment like this one came with these words". (2) Data, training or size?
None; a key. (3) The motive is not a score: the store's own job (a name heard once) cannot work on a page as it is,
and it harms what the slow cells know. Rule: a moment is kept under the windows the eye fixated, or under the whole
view when it fixated nothing; it is compared with what the eye is on now, likewise. To be tried first on the saved
brains (their stores hold each moment's fixations since 2026-11-18), nothing learning: pages as above, single
pictures, and the name-heard-once test.

### The store keyed by what the eye is on, on the saved brains (`out/tmp/page_views3.log`)

Same brains, same 100 pages and 180 single pictures, nothing learning; only how the store compares moments.

| share named right | pages: store as it is | store silent | store keyed by what the eye is on | single pictures: as it is / silent / keyed |
|---|---|---|---|---|
| control, seed 0 | 0.36 | 0.49 | 0.49 | 0.56 / 0.55 / 0.56 |
| control, seed 1 | 0.45 | 0.49 | 0.49 | 0.55 / 0.55 / 0.55 |
| control, seed 2 | 0.41 | 0.50 | 0.50 | 0.59 / 0.58 / 0.59 |
| never-developed cortex, seed 0 | 0.15 | 0.43 | 0.43 | 0.53 / 0.52 / 0.53 |

Keyed by what the eye is on, the store no longer harms pages (it reads exactly as a silent store there: the test
pictures were never seen, so no stored moment is like a fixated one, which is right) and single pictures are as
before. Whether it then does its own job on a page (a name heard once) is `experiments/fastmap_page_probe.py`,
running on three seeds.

### A name heard once for a thing on a page (`experiments/fastmap_page_probe.py`, three seeds)

The word cells live 6,000 naming moments (single pictures and pages, looking as the brain does). Then 75 kinds of
things never named: a picture of the kind is on a page and its name is heard once. Said again when asked (at once;
after 20 ordinary moments in brackets), seeds 0 / 1 / 2:

| | the very page | the picture on another page, another place | the picture alone, filling the view | another picture of the kind |
|---|---|---|---|---|
| word cells alone | 0.00 / 0.01 / 0.00 | 0.00 / 0.00 / 0.01 | 0.00 | 0.00 |
| + store keyed by the whole view | 0.81 / 0.88 / 0.88 (0.79 / 0.85 / 0.83) | 0.13 / 0.11 / 0.15 (0.12 / 0.11 / 0.15) | 0.00 | 0.00 |
| + store keyed by what the eye is on | 0.77 / 0.84 / 0.92 (0.76 / 0.81 / 0.85) | **0.85 / 0.92 / 0.91** (0.85 / 0.89 / 0.87) | 0.00 / 0.01 / 0.00 | 0.00 |

Held-out first words before and after the 75 new names: single pictures unchanged for all (0.62 → 0.61, 0.54 →
0.54, 0.61 → 0.62); on a page the keyed store reads as the cells alone (0.60 → 0.59, 0.54 → 0.59, 0.59 → 0.55), the
whole-view store a little lower before (0.53, 0.55, 0.57).

- **Keyed by what the eye is on, the name goes with the thing**: the same picture on another page, in another place,
  is named 0.85–0.92 of the time; keyed by the whole view, 0.11–0.15 (the store remembered the page, not the thing).
- **It still does not reach the picture filling the view (0.00), nor the kind (0.00).** The fixated window is the
  thing with the page's margin around it, at another size than the picture alone; the store compares steeply and
  finds no likeness. It is a memory of what was fixated, as it was fixated. Stated as a limit, not hidden.
- Nothing is lost on the names already known.

So the proposal holds on both counts measured: it takes the store's harm away on pages (saved brains, above) and it
lets the store do its own job there. **Not adopted in lives yet: it changes the brain, and that is Kris's word.**

## 2026-11-23 (evening): the lateral network's code on a second seed

`out/bench/lateral_settled_s1.log`, `stream_settled_s1.log`, `stream_developed10k_s1.log` (seed 2 is being coded).
The network itself comes out the same on seeds 1 and 2 as on seed 0: stable (inhibition mean 0.08–0.09, max 1.1–1.2),
no kind silent, filters more alike than the winner-take-all ones (962–1,108 pairs above 0.8; 649 for seed 2's
winner-take-all kinds) and settled activities apart (top 1% alike 0.40).

| after 10,000 pictures | seed 0: settled / usual | seed 1: settled / usual |
|---|---|---|
| word cells, no relay | 0.595 / 0.500 | 0.619 / 0.532 |
| word cells + batch relay | 0.670 / 0.623 | 0.651 / 0.632 |
| nearest class mean, no relay / + relay | 0.364, 0.593 / 0.312, 0.559 | 0.372, 0.595 / not run |
| streaming LDA, no relay / + relay | 0.668, 0.662 / 0.664, 0.670 | 0.666, 0.655 / not run |

- **Reproduced on seed 1: without any relay the word cells gain 9 points on the settled code** (0.532 → 0.619;
  seed 0: 0.500 → 0.595). The local, learned inhibition closes most of the gap the batch relay closes (to 0.632).
- With the batch relay on top the gain is smaller and less even (+4.7 on seed 0, +1.9 on seed 1): once the summary
  is decorrelated in batch, there is less left for the inhibition among kinds to do.
- Streaming LDA again unmoved (0.66–0.67): the code holds no more; it is better conditioned for a learner that sees
  each picture once.
- Still 10,000 pictures. Seed 2, then the reading on three seeds. The paper's figure of the ablation arms
  (`docs/paper/fig_ablation.pdf`) was drawn from the lives' logs today; it shows the seeds, and with them how weak
  the match-neuron row is (0.15 / 0.24 / 0.49) beside the rows for looking and the relay.

## 2026-11-23 (evening): what preschool is made of (`experiments/preschool_sources.py`; queue item 8)

No brain and no judge: the stage's held-out items, and what blind children get by the letter-level grade
(out/tmp/preschool_sources.log; kindergarten in kinder_sources.log). Preschool has **15 sources that take turns**, so
each gets one moment in fifteen whatever its size, and the 300-item test asks **20 of each**.

| source | to live | different answers (test) | commonest answer | best blind child |
|---|---|---|---|---|
| coco:count ("how many people are there?") | 4,204 | 4 | "zero" 0.57 | 0.57 |
| coco:presence ("is there a giraffe?") | 11,468 | 2 | "no" 0.60 | 0.60 |
| coco:where ("where is the person?") | 1,049 | 3 | "in the middle" 0.56 | 0.56 |
| vqa:yesno | 8,944 | 2 | even | 0.50 |
| page:count | 20,000 | 3 | "one" 0.35 | 0.35 |
| vqa:count | 2,483 | 35 | "2" 0.27 | 0.27 |
| vqa:color | 1,897 | 14 | "white" 0.21 | 0.21 |
| coco:name, cifar:name (new names) | 39,870, 8,069 | 15, 18 | 0.11, 0.07 | 0.11, 0.07 |
| text:mind, text:story, the adults' lessons | 863, 878, 1,519 | 90, 96, 145 | 0.02–0.06 | 0.06, 0.02, 0.14 (last word) |
| text:dialogue | 812 | 86 | 0.03 | 0.50 (the last word said back) |
| text:chat | 2,816 | 228 | "yes please" 0.03 | 0.25 |
| dailydialog | 11,464 | 1,028 of 1,255 | "thank you" 0.01 | 0.04 |

Faults, all of them in the world and none in the brain:

1. **One question, two ways of answering.** "how many giraffes are there?" is answered "2" in one source and "how
   many bears are there?" "one" in two others. An adult says a number; digits belong to reading.
2. **Three sources we build are lopsided by how we build them**, not by how the world is: "how many people are
   there?" is asked mostly of photographs with nobody in them ("zero" 0.57; and who asks that of an empty room?),
   "is there a …?" is "no" six times in ten, "where is the …?" is "in the middle" more than half the time. A blind
   child gets 0.56–0.60. The score above the floor already takes the floor away, but its chance error is divided by
   what is left above the floor, so these sources say little with 20 items.
3. **Three sources have no answer to judge against.** A reply in a conversation ("right, congratulations." → "thank
   you"; 1,028 different replies among 1,255) is not right or wrong by an answer key; the judge, strict on meaning,
   can only refuse nearly everything. This is talk: to be lived and listened to, like leisure talk, not tested.
4. **Twenty items a source** is too few to read a source by.
5. Kindergarten has one of the same kind: "what is the biggest thing?" is "person" a third of the time.

**Built the same evening as world 5** (`organic/curriculum.py`, a block on `world >= 5`; world 4 stays exactly as it
is, three lives are in it: `experiments/world_hash.py 4` gives the same fingerprint of lived items, held-out items
and preschool's test before and after):

- a number is said as a word in every source ("how many giraffes are there?" → "two"; the few answers above ten
  are left out);
- the three sources made from annotations are drawn evenly over their answers, on the lived and the held-out side
  alike (the commoner answers thinned, always the same items): "how many people" 0.25 each of zero to three (804
  to live), "is there a …?" 0.50 (8,858), "where is the person?" 0.33 (798);
- conversation (`TALK`: dailydialog, text:chat, text:dialogue) is lived as before, and its held-out items are kept
  apart (`Curriculum.talk`), not in the test. What a brain says back in a conversation is to be read, not marked;
- so the test asks 12 sources, 25 items each at 300. Still few for one source: a life can ask more (`TEST_N`).

Left as the photographs are: "what colour" (white 0.21), the VQA counts (two 0.30), kindergarten's "biggest thing"
("person" 0.34). These are how the pictures are, not how we asked.

Check against the rules: nothing here touches the brain or is chosen to move a number; it is the ruler and the
lessons (training program before architecture). The plateau lives will enter world 4's preschool as it is, which is
an observation worth having beside the rebuilt one. **New lives: `WORLD=5`.**

## 2026-11-23 (18:00): the lateral network's code, three seeds

`out/bench/stream_settled_s{0,1,2}.log`, `stream_developed10k_s{1,2}.log`, 10,000 pictures.

| word cells after 10,000 pictures | seed 0 | seed 1 | seed 2 | mean |
|---|---|---|---|---|
| usual code, no relay | 0.500 | 0.532 | 0.508 | 0.513 |
| **settled activities of the lateral network, no relay** | 0.595 | 0.619 | 0.602 | **0.605** |
| usual code + batch relay | 0.623 | 0.632 | 0.627 | 0.627 |
| settled activities + batch relay | 0.670 | 0.651 | 0.648 | 0.656 |

- **Three seeds: the published Hebbian/anti-Hebbian network, by local rules and online, gives the word cells 9.2
  points without any relay (+9.5, +8.7, +9.4), four fifths of the 11.4 the batch relay gives.** The batch relay on
  top adds another 5.
- Streaming LDA: 0.664–0.668 on the settled code without a relay (0.664 on the usual code, seed 0), and *lower*
  with the relay on the settled code (0.635–0.662). The code holds no more than before; it is better conditioned.
- Still a fifth of the stream; the windows' own whitening is still computed in batch. Next: the whole stream
  (about six hours a seed to code), and the same rule among the 4,096 numbers of the summary, where the relay sits.

## 2026-11-23 (18:00): the paper rewritten; what a referee found

Kris on the first PDF: the title is dull, the writing cold and clipped ("slop, AI-ish"), it must be fun to read.
Three independent readers were brought in (a survey of how well-known papers in the field are written; a hostile
referee with access to the notebook and the logs; a cold reader marking sentences). The draft was rewritten whole
(docs/paper/DRAFT.md; working title "It Was the Code, Not the Rule").

The referee's points, each checked against the logs before it was accepted. **All held:**

1. **Two parts are computed in batch, not one**: the windows' whitening as well as the relay (`organic/cortex2.py`,
   both `eigh`). "Local rules only" was false as written. A centre-surround retina in place of the windows'
   whitening had cost 0.065 of the linear reference (2026-11-17 table).
2. **Like for like, backpropagation wins**: without the relay the word cells reach 0.591 and one-pass
   backpropagation 0.616. The lead is a whitening step the reference was not given. **Owed: an end-to-end reference
   with a whitening layer before its readout.**
3. **Streaming LDA does not need the relay** (0.722 without, 0.741 with, seed 0), and **development is worth two
   points to it** (0.739 against 0.719 with never-developed filters, three seeds): "development buys nothing" was
   true of our reader only.
4. **The store's 1.00 on a picture shown once is true by construction**, and "nobody reaches the kind" may be an
   artefact of 20 pictures against 550 in 4,096 dimensions. Claimed more modestly now.
5. **The life is not "each moment once"**: the world draws from finite pools with replacement. Owed: how often a
   picture comes again.
6. **"First words improves while pages is lived"** is at least partly continued training (30% of moments go back).
   Owed: a life with no going back.
7. **One number was tuned** (the relay's shrinkage, four values on held-out naming), beside "nothing was tuned".
8. The test uses 2,000 of the 10,000 test pictures (chance error 0.010): differences under 0.02 are not read.
9. Missing for a reader: a drawing of the learner, the rules as equations, a table of settings, compute, curves of
   a life, the judge's instruction, examples.

Kris, on the second PDF's way: a part that *shows* what was built (babbling, a timeline of a life, its size,
pictures with its answers) and how long it takes to answer quick and slow questions. Probe:
`experiments/showcase_probe.py` (a saved learner asked item by item; ticks of looking before it speaks, ticks of
speaking, eye moves; its size organ by organ).

## 2026-11-23 (19:20): how often a thing comes again in a life; the like-for-like reference, first reading

**Recurrence** (the lives' own counts of lessons lived by source, beside the number of different items the world
holds; `plat_s0` to 45,000 moments, 35,000 of them in first words):

| first words source | lessons lived | different items | each met on average |
|---|---|---|---|
| CIFAR names | 6,043 | 7,206 | 0.84 times |
| COCO cut-outs | 5,915 | 50,655 | 0.12 |
| Commons photographs | 5,887 | 3,102 | 1.9 |
| the adults' spoken lessons | 6,026 | 1,076 | 5.6 |
| social routines | 5,896 | 90 | 66 |

In the pages stage held for 95,000 moments (`cleanw_s0`): a page 1.1 times, a spoken lesson 10 times. So for
photographs a life is close to one pass, and for the spoken lessons it is not: the sources take turns whatever
their size, and the small ones come round. The paper says so now. It also bears on text being the weak part
(0.11–0.33 above the floor): that is after five to ten meetings, not one.

**Backprop with the relay step, tuning so far** (seed 0, the first 10,000 pictures, 1,000 test pictures;
`out/bench/backprop_relay_tune_s0.log`): relay fixed, rate 0.001: **0.597**; rate 0.003: 0.572. The reference
without a relay had 0.40–0.53 in its tuning and 0.523 at 10,000 in its full run; the word cells with the relay have
0.623 there. If this holds on three seeds and the whole stream, most of the lead over end-to-end backprop was the
relay it had not been given, as the referee said. Four tuning runs and the six full runs are still to come.

### 2026-11-23 20:20: no pass mark, 45,000 moments of first words and still rising; backprop's tuning grid widened

**Lives `plat_s0..2`** (`GATE=plateau`): first words, above the blind floor, test by test from 15,000 lived:

| seed | 15k | 20k | 25k | 30k | 35k | 40k | 45k | 50k | 55k |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.33 | 0.35 | 0.36 | 0.41 | 0.41 | 0.43 | 0.44 | 0.47 | 0.49 |
| 1 | 0.32 | 0.33 | 0.38 | 0.39 | 0.44 | 0.46 | 0.40 | 0.46 | |
| 2 | 0.41 | 0.41 | 0.43 | 0.43 | 0.44 | 0.49 | 0.47 | 0.50 | |

The rule asks whether the mean of the last three tests is above the mean of the three before by more than the
chance error of that difference (0.030 here). It still is, by 0.049 / 0.038 / 0.052, so none has left the stage.
The earlier lives left it at 0.27–0.29 after 5,000–10,000 moments, on our mark. What this says so far: the stage
had nearly twice as much to give as the mark took; and the rise is slow (about one point per 5,000 moments), close
to the rule's own resolution, so a life may leave on a chance dip (seed 1's 0.40 at 45,000 nearly did it one test
later: margin 0.038 against 0.030). Not changed: the rule is what Kris asked for and it is running; the margin is
recorded with each test for the reading.

**Backprop with the relay, tuning** (seed 0, first 10,000 pictures, 1,000 test pictures, so ±0.015):

| relay | rate 0.001 | 0.003 | 0.01 |
|---|---|---|---|
| fixed | 0.597 | 0.572 | 0.527 |
| settled again every 5,000 | 0.602 | 0.564 | (running) |

Fixed and tracked do not differ. The best rate is the lowest on the grid, and the first reference had been tuned
over batch size as well. A reference whose best setting sits on the edge of its grid is not yet tuned, so
`out/bench/backprop_relay_queue2.sh` adds rates 0.0003 and 0.0001 and batch 8 after the first queue, and runs a
winner on three seeds. The paper keeps its pending mark and says the search is being widened.

**The drawing of the learner** (referee: the paper had no picture of what was built): `fig_architecture` in
`experiments/paper_figures.py`. One box a part, filled by how the part comes to be what it is: learned online by a
local rule (visual cortex, ear, word cells, store, mouth), computed in batch before learning (the two whitening
steps), learned from reward (the gating policy), a fixed reflex (where the eye goes). The two batch boxes are the
ones the paper's result rests on, and the drawing shows that at a glance.

### 2026-11-23 21:08: the first stage left with no pass mark; the word cells' step, never stated before

`plat_s1` left first words at 55,000 lived: the mean of its last three tests (0.40, 0.46, 0.49 → 0.45) was above
the three before (0.39, 0.44, 0.46 → 0.43) by 0.025, and the chance error of that difference is 0.030. Its newest test was its highest, and the low test at 45,000 is what closed the gap: a leave
on one noisy test, as feared. The rule was not changed. What it shows about the rule: with 300 questions and
three tests a side it cannot tell a rise slower than about 0.03 per 15,000 moments from none, and late first
words rises at about that pace. More tests a side (PLATEAU_SPAN) or a slope over the whole stage would see
finer; that is a choice for the next lives, with Kris.

**The word cells' step.** Writing the paper's table of settings: the step of each synapse is not one number. It
is the cell's error times the input, divided by (1 + u/5), u the running sum of that input's squared activity
(`maturation = 5` in organic/words.py), and the correction is shared among the kinds of input active in the
moment. A synapse that has carried much signal moves little: consolidation with use, local, and the same idea as
AdaGrad's per-coordinate step. The paper described a plain delta rule; it now says this. It matters for the
paper's account: a per-input step evens out inputs of different *size* on its own, so what the relay adds is the
removal of their *correlations*; and the "gradient readout does as well" control (Adam) had a per-coordinate step
too, so that comparison was like for like in this respect.

### 2026-11-23 21:45: a learned gaze and a cortex from biology: the organic checks (Kris's directions, rule 8)

Three surveys: docs/RESEARCH_GAZE.md, docs/RESEARCH_CORTEX.md, docs/RESEARCH_RECENT.md. What follows is the plan
they lead to. Every item names the biology it rests on; none is there because it scores. Each is built as a
probe, measured (also by what it does to the code: sparseness, near copies, selectivity, how many looks an
answer takes), taken out again, and adopted on its biological ground whatever the number (rule 8).

**What "looking" is today.** One glimpse hands the word cells the whole view and up to four fixated windows at
once; each cell takes the view that drives it most; match neurons count in how many views the heard word's cells
are driven. No order, no cost, no choice. Nothing to learn.

**The learned gaze, in the order of how well each part is established:**
1. *Looking becomes serial* (wiring; a priority map and winner-take-all: Bisley & Goldberg 2010). One fixation a
   tick. Before a place is fixated it is seen only as the coarse whole view shows it (the periphery); the fovea's
   detail comes with the fixation. A look costs a tick, as waiting does now, so how many looks an answer takes
   is something the learner pays for and can learn about. The reflex (organic/gaze.py) stays as the salience
   term: it is the newborn's gaze.
2. *The heard word biases the map* (Tanenhaus et al. 1995; Bergelson & Swingley 2012; Bichot et al. 2015;
   McMurray et al. 2012). No new rule: the cells of the words just heard are already driven by what is seen
   (their own delta rule). Their drive from the coarse view of each candidate place is added to its salience.
   The eye then goes first where the named thing probably is. Organic check: this is the template account, and
   the learning is the word cells' own; what is wired is only that the drive reaches the map.
3. *Value opens the gate* (Kawagoe et al. 1998; Kim & Hikosaka 2013; Yagishita et al. 2014). A three-factor
   rule: a trace on the synapses from what was seen at a place (coarse) and what was heard to the choice of that
   place; the moment's reward prediction error (r − V, the signal the gating policy already has) turns traces
   into changes. A fast and a slow memory of value, as in the caudate's head and tail.
4. *Staying and letting go* (Hanes & Schall 1996; Johnson, Posner & Rothbart 1991). The learner already speaks
   when its confidence passes a learned patience; with serial looking the same rise to a threshold decides
   between another look and an answer. Inhibition of return is in the reflex already.
5. Later, and marked as less established as a learning signal: the information a look gave (Horan et al. 2019)
   as part of the reward.
What emerges and is only observed (never a target): the order of looks, how many looks by kind of question, the
time to the named thing by age (children: 984 → 769 ms from 15 to 25 months).
First probe (`experiments/look3_probe.py`, to write): on pages, with a saved learner, nothing learning except
the gaze: how many looks until the named thing is fixated under the reflex alone, with the word's bias, with
value; naming when only the first k looks are had.

**The cortex against biology** (docs/RESEARCH_CORTEX.md, table C). In the order of how well established and how
far off we are:
1. *Divisive normalisation* in place of "response above the mean, rectified" (Carandini & Heeger 2012; Burg et
   al. 2021): R = Dⁿ / (σⁿ + pool), n about 2, the pool over similar filters and the near surround. Ours is
   subtractive and far too dense (about half the units on; V1: 0.5% strongly, lifetime sparseness 0.4–0.9).
2. *Complex cells and stages* in place of one 4×4 average (Rust et al. 2005; Serre et al. 2007): squared
   responses summed over about twice the field within a feature, then stages that each about double the field.
3. *Several patch sizes at each place* (De Valois et al. 1982).
4. *A retina* in place of exact batch whitening of patches (Pitkow & Meister 2012; Mante et al. 2005):
   centre-surround ON and OFF and colour-opponent channels, local gain control, a threshold. This also takes
   away one of the paper's two batch stand-ins. (Tried on 2026-11-17 as a bare centre-surround without gain
   control or threshold: 0.469 against 0.537 for whitening. Under rule 8 the number does not decide; the
   faithful version is owed.)
5. *Soft competition in development* (queue E 27) and *the relay by interneuron gains* (queue E 28).
6. *Filters before experience*: the same rule first run on wave-like spontaneous patterns (Albert, Schnabel &
   Field 2008; Espinosa & Stryker 2012), then on pictures.
7. *No shared weights* (Pogodin et al. 2021): the largest change in cost; last.
Width: V1 is 25 to 356 times its input, so 256 filters are not too many; more is a question of the machine, not
of biology, and is not sought for a score (rule 7).

**Order of work.** The gaze first (Kris named it first, and it needs no new cortex). Then the cortex items one
at a time, each as a probe on 10,000 pictures beside the present cortex. Memory decides when: 2.3 GB are free
beside three lives and the backprop queue, so small probes only until a queue ends.

### 2026-11-23 22:29: the heard word leads the eye (look3_probe.py, seeds 0 and 1; seed 2 running)

Word cells raised as the learner is now (the whole view and every fixated place at once; 6,000 moments of single
pictures, pages, "is there a …?", "how many …?"). Then nothing learns, the looks are taken one at a time, and the
same candidate places are ordered three ways. Held-out pages where one candidate place holds the named thing and
another does not (111 of 300 "is there" pages), "is there a …?":

| order of looks | named thing in the fovea on the first look (s0 / s1) | mean look | right with one look only |
|---|---|---|---|
| reflex (strongest contrast first; today) | 0.46 / 0.46 | 1.73 / 1.73 | 0.600 / 0.610 |
| the heard word's pull on the periphery | 0.82 / 0.85 | 1.23 / 1.19 | 0.671 / 0.700 |
| random | 0.38 / 0.41 | 1.78 / 1.78 | 0.571 / 0.595 |

(with all looks: 0.710 / 0.743; the commonest answer 0.52.) "How many …?", seed 0: first look 0.92 against 0.57.
So the word cells' own visual synapses, read on a blurred view of each place before the eye moves, already know
where the named thing probably is. No new learning rule was needed for that: it is the template account, and the
learner had the template all along without using it to move its eye. The reflex is no better than chance at
finding what was asked for, as it should be: it knows nothing of the question.
What this does not show yet: that the answer gets better. With one look the word's order answers 7–9 points
better than the reflex's; with all looks the orders are the same by construction (the same views). The gain of a
serial, word-led gaze is in looks saved, which matters only once a look costs time.

**What the learner's code has, read for the next step.** There are two eyes in `organic/speech.py`. The old one
(`self.eye`, a grid of targets at three levels of detail) is moved tick by tick by the gating policy, which
chooses among eye commands with the contrast reflex as a bias and is credited by reward (`_choose`, `_credit`):
a learned gaze of the kind the survey describes, feeding the gating policy only. The new one (`_glimpse`, 2026-11-17)
hands the word cells the whole view and up to four fixated windows before the first tick: no order, no cost. The
word cells are the part that names things, and they are served by the eye that does not learn. The step is to
join them: the places the word cells get become the places the eye commands choose among, one a tick, with the
reflex and the heard word's pull as the biases and reward as the teacher. When to stop looking is the second
question (a rise to a threshold): the extended probe reads how sure the word cells are look by look
(`organic-look3b`).

### 2026-11-23 23:45: the gaze read-outs on three seeds, and the serial gaze in the learner (behind a switch)

**The read-outs** (look3_probe.py, seeds 0 / 1 / 2; "is there a …?", 111 of 300 held-out pages where one candidate
place holds the named thing and another does not):

| order of looks | named thing in the fovea on the first look | right with one look only |
|---|---|---|
| reflex (today) | 0.46 / 0.46 / 0.46 | 0.600 / 0.610 / 0.629 |
| the heard word's pull | 0.82 / 0.85 / 0.81 | 0.671 / 0.700 / 0.714 |
| random | 0.38 / 0.41 / 0.38 | 0.571 / 0.595 / 0.571 |

With all looks 0.710 / 0.743 / 0.793 in every order (the same views). "How many …?": first look 0.92 / 0.90 / 0.91
against 0.57, and no gain in the answer from any order, as it must be: to count, every place has to be seen.

**When to stop looking is the weak part.** How sure the word cells are, look by look (the reflex's order):
- it rises with the look that brings the named thing into the fovea: 0.388 → 0.434, 0.374 → 0.434, 0.421 → 0.464
  ("how many": 0.308 → 0.322, 0.325 → 0.331, 0.307 → 0.332);
- it separates right answers from wrong ones only a little: 0.443 against 0.390, 0.447 / 0.390, 0.475 / 0.439
  ("how many": 0.338 / 0.328, 0.352 / 0.345, 0.354 / 0.347);
- a rule "another look until sure enough" stops after nearly the same number of looks in every order (word against
  reflex: 1.19 against 1.23, 1.29 / 1.32, 1.22 / 1.22 at the middle level) with a little more right at the low
  level (0.667 / 0.643, 0.740 / 0.727, 0.743 / 0.697).
So the word cells know *where* far better than they know *whether they have seen enough*. The step 4 of the plan
(staying as a rise to a threshold on the word cells' sureness) has little to stand on in what the word cells now
carry. Not built. What decides between another look and an answer stays what it is: the gating policy's own
patience, taught by reward and the cost of time.

**The serial gaze, as built** (`organic/speech.py`, `gaze = "serial"`; life env `GAZE=serial`; off by default):
- `_glimpse` codes the whole view and finds the candidate places (organic/gaze.py, as before), and codes each as
  the periphery has it (the whole view's own coarseness, that place enlarged). The word cells get the whole view.
- Each tick's eye command is the gating policy's, as it always was for the old eye. The map it chooses on gets,
  at the target of each candidate place: half its standing-out (the reflex), plus the heard words' pull (the drive
  of the heard words' cells from the place's coarse view, the probe's measure), or −1 where the eye has been
  (inhibition of return). When the eye lands on a candidate place the word cells get the fovea's view of it and
  recall again.
- The eye commands are credited as before: an eligibility on the active clusters, fading back from the reward,
  times the reward's error against that command's own running value. That is a three-factor rule already; the
  plan's step 3 was half there. Not there: a fast and a slow memory of value.
- When an utterance is heard while looking (the adult's reply, an unasked comment, what is said back in leisure
  talk), the eye goes once more, to the place its words pull most, before the word cells learn. This one is a
  reflex, not a choice (no vote of the gating policy, nothing credited).
Organic check. What is wired: that the word cells' drive reaches the eye's map (the template account: Bichot et
al. 2015; a heard word draws the eye: Tanenhaus et al. 1995, Bergelson & Swingley 2012), inhibition of return
(in the reflex already), that the fovea's view arrives when the eye lands. What is learned: where to look and
whether to look again, by the gating policy from reward; what a word's thing looks like, by the word cells.
Nothing says "look at the named thing".
Two choices that are stand-ins, written down as such:
1. *The periphery is the coarse page with the place enlarged.* A real periphery does not enlarge; a real template
   acts on features wherever they are. Our word cells' synapses are tied to position in the view, so the place
   has to fill the view to be compared. A cortex with position-tolerant stages (queue E 24, complex cells) would
   make this unnecessary.
2. *The fovea hands the word cells a view only at places that stand apart.* A real fovea always delivers. On
   2026-11-17 handing the word cells parts of a single thing cost its naming, and the `apart` rule came from
   that; the serial gaze keeps it so that this step changes one thing. Owed: the fovea always delivering.
What the learner may lose: today it gets every candidate place for nothing. With the serial gaze a look costs
ticks, the old eye takes three ticks at a place before the next command, and an answer given before the first
command has seen the page only coarsely. Whether the patience learns to wait for a look is the question.

Checked: with the switch off, a learner of 300 moments says and does exactly the same before and after the change
(one digest over all answers, ticks, rewards and eye paths).
**Running** (`experiments/gaze_life_probe.py`, unit `organic-gaze1`): a small learner raised twice a seed on the
same moments, both ways. Read: looks before answering, the first look on the named thing, grades on pages, ticks.
A small learner from a late start is not a life; the same from a grown learner's checkpoint is owed when memory
allows, then lives.

### 2026-11-24 00:58: the serial gaze as first built is never used; the question must draw the eye too

`experiments/gaze_life_probe.py`, seed 0 (out/tmp/gaze1.log): a small learner (1,000 clusters, an ear that has
heard speech; 2,000 moments of first words, then pages) raised twice on the same moments. Held-out, nothing learning:

| moments lived | pages, all at once | pages, serial | "is there" right, all at once | serial | looks before answering (serial) | eye moves (both) |
|---|---|---|---|---|---|---|
| 3,000 | 0.30 | 0.31 | 0.45 | 0.47 | 0.03 | 0.04–0.08 |
| 4,000 | 0.45 | 0.35 | 0.59 | 0.56 | 0.01 | 0.00–0.01 |
| 5,000 | 0.58 | 0.29 | 0.67 | 0.59 | 0.02 | 0.02–0.06 |
| 6,000 | 0.56 | 0.44 | 0.67 | 0.55 | 0.01 | 0.07–0.08 |

One seed of a small learner, so only the plain facts are read:
1. **The learner stops moving its eye once it answers.** In both arms the eye commands fall from two a moment
   at 1,000 moments to none by 3,000. This is the old eye too: where looks are free (all at once) a command only
   costs time, and the gating policy learns that. A gaze learned from reward and a cost of time alone learns
   not to look.
2. **With the serial gaze it answers before its first eye command.** The old eye spends three ticks at a place
   before a command can be given, and the answer begins at about the third tick. So the word cells answer from
   the coarse page and the pages fall behind (0.44 against 0.56). What kept the word cells learning the pages at
   all is the look the adult's reply draws (0.95 a page).
3. Nothing ties the decision to speak to what a look would bring: the gating policy's patience is on its own
   motor confidence, and how sure the word cells are is a weak signal (the read-out above).
What was wrong in the build, on its own ground and not by the number: the reply drew the eye by reflex and the
question did not. That is not what is known. A heard word draws the eye to what it names within about 200 ms,
before any answer and without being asked to (Tanenhaus et al. 1995; in infants Bergelson & Swingley 2012), and
a speaker fixates a thing close to a second before naming it (Griffin & Bock 2000). The first look after a
question is the reflex's, led by the question's words; what can be learned is what follows it.
**Changed** (`look_on_question`, on with the serial gaze): on hearing the question the eye goes once to the
candidate place that stands out and that the question's words pull most, before anything is said; it takes one
tick. The eye commands after it stay the gating policy's. Also: the serial gaze starts again at each new moment
(a scene asked about twice kept its looks).
Organic check: is this the designer saying "look at the named thing"? The reflex is "the eye goes where the
heard words' cells are driven"; where that is, the word cells have learned. Before they know a word the look
goes to what stands out, as a newborn's. Rule 7: the change is not made to raise the pages' grade; the grade is
read, and the arm without it is kept as `serial_noq`.
Queued: `organic-gaze2` (first a check that the default path still gives the same digest as before the serial
gaze existed; then the serial arm again, seed 0 → out/tmp/gaze2.log).

### 2026-11-24 10:34: the eye's map without a hand-set weight; the question's look, second reading

**The serial gaze with the question drawing the eye** (gaze2, seed 0; small learner; held-out, nothing learning):
looks before answering 0.87–0.93 a page; pages 0.33 / 0.39 / 0.55 / 0.50 at 3,000–6,000 moments (all at once 0.30
/ 0.45 / 0.58 / 0.56; without the question's look 0.31 / 0.35 / 0.29 / 0.44); "is there" 0.62 at 6,000 (0.67;
0.55). But the first look was on the named thing on only 0.46–0.51 of the pages where it matters: the reflex's level.
**Why** (out/tmp/pull_size.py on the read-out's word cells, three seeds): the pull is 0.06 at the named place and
0.02 at the others, and half the standing-out varies by 0.19 across a page. "0.5 × standing-out + pull" was my
number, set without measuring either term; it drowned the word (first look on the named thing 0.50–0.53; by pull
alone 0.81–0.85; standing-out × pull 0.79–0.82; each scaled to its largest on the page and added 0.79–0.83).
Kris: "why fixed, research a better solution". The survey is in docs/RESEARCH_GAZE.md (second part).
**As built now** (`organic/speech.py`, `_priority`, `_eligible`, `_credit_map`):
- Within each source the places compete: a place's value is its share of the source's whole activity over the
  candidate places (divisive normalisation across alternatives: Louie et al. 2011 in LIP; Mysore & Knudsen 2011 and
  Banerjee et al. 2026 in the colliculus and tectum). This takes the raw sizes out.
- The map is the sources' weighted average (Ipata et al. 2009; Wolfe 2021), the weights non-negative on a fixed total.
- The weights are learned from reward (Chelazzi et al. 2014; Hikosaka et al. 2014), by the rule the eye commands
  already learn by: for each look taken before the answer, an eligibility (how much more than the other places
  still unseen the source favoured the place looked at) times the reward's error against the usual reward of such
  moments; the same two rates as `_credit` (0.1 and 0.02), no new number.
- The learner is born with the reflex alone (weights 1 and 0): a three-month-old's looking follows salience
  (Frank, Vul & Johnson 2009). Whether and when the words' pull takes over is observed, never a target; infants
  show word-driven looks from six months.
Organic check: nothing says how much the word counts. If going where the words pull earns more than usual, the
pull's weight grows; if the word cells know nothing yet, it has nothing to grow on. What is ours and not a
finding: two scalar weights for the balance. What is left out: the time course (fast looks follow salience, later
ones the goal), which a tick does not resolve.
Caution written before the reading: the teaching signal is small. In the read-out an answer after one look was
7–9 points better when the look was the word's, on a third of the pages. The weight may move slowly or not at all
in 4,000 moments of a small learner; a life is the test.
Default path checked again (digest c52819a8c3a93a7b as before). **Running: `organic-gaze3`** (serial, seed 0 →
out/tmp/gaze3.log; it prints the map's two weights at each test).

**Architecture ideas from 2023–2026 work**: docs/RESEARCH_ARCH.md (second survey); queue E 29.

### 2026-11-24 11:16: the word's weight in the eye's map grows from reward (gaze3, seed 0); divisive normalisation on the stream

**The map's weights, learned** (`experiments/gaze_life_probe.py`, serial arm, seed 0; small learner; out/tmp/gaze3.log).
Held-out, nothing learning; "first look" on the 37 "is there" pages where one candidate place holds the named
thing and another does not:

| moments lived | weight of what stands out | weight of the words' pull | first look on the named thing | pages | "is there" right |
|---|---|---|---|---|---|
| 1,000 | 1.00 | 0.00 | 0.49 | 0.04 | 0.00 |
| 2,000 (pages begin) | 0.99 | 0.01 | 0.51 | 0.11 | 0.01 |
| 3,000 | 0.85 | 0.15 | 0.41 | 0.36 | 0.51 |
| 4,000 | 0.54 | 0.46 | 0.62 | 0.45 | 0.61 |
| 5,000 | 0.42 | 0.58 | 0.65 | 0.57 | 0.68 |
| 6,000 | 0.25 | 0.75 | 0.65 | 0.53 | 0.66 |

The same seed's other arms at 3,000–6,000, pages: all at once 0.30 / 0.45 / 0.58 / 0.56; serial with my fixed half
0.33 / 0.39 / 0.55 / 0.50; serial without the question's look 0.31 / 0.35 / 0.29 / 0.44. "Is there": all at once
0.45 / 0.59 / 0.67 / 0.67.
What this says, on one seed of a small learner:
1. **The shift from looking at what stands out to looking at what was named came by itself**, from reward, in
   about 3,000 moments of pages. Nothing set how much the word counts. An infant's looking makes the same shift
   between three and nine months; ours is only observed, and the likeness is not evidence of the same mechanism.
2. The first look goes to the named thing on 0.65 of the pages, up from the reflex's 0.49, and still under the
   0.82 of the read-out with grown word cells: this learner's word cells are young (first words 0.30).
3. **With one look before it answers (0.87 a page) the serial learner is level with the learner that is handed
   every place for nothing** (pages 0.53 against 0.56, "is there" 0.66 against 0.67; one seed, 100 items: not
   told apart). It pays about one tick more a moment.
4. The caution I wrote beforehand was wrong in its size: the weight moved fast. Why it can: when the reflex's
   choice happens to be the place the words favoured, the answer is better than usual, and when it is not,
   worse; both push the words' weight up. A drift from the rule itself would favour the reflex (its eligibility
   is always positive while reward is still rising), so the rise is not such a drift. **The control is running**
   (`serial_shuf`: the pull shuffled over the places; its weight should stay near nothing).
Running: `organic-gaze4` (the control on seed 0; seeds 1 and 2, all at once and serial).

**Divisive normalisation, the stream** (10,000 pictures, seed 0; out/bench/stream_{norm0,divnorm,divnorm_s}10k_s0.log):

| after 10,000 pictures | response as now | divisive, pool at the place | pool also over the surround |
|---|---|---|---|
| word cells with the relay | 0.613 | 0.624 | 0.610 |
| word cells without | 0.502 | 0.519 | 0.506 |
| ridge with the relay (reference) | 0.659 | 0.654 | 0.637 |
| ridge without | 0.646 | 0.638 | 0.634 |

Level, within what one seed and 2,000 test pictures can tell (about ±0.011). The code itself changed as cortex's
does: sparser (0.83 against 0.71 over the kinds at a place; 3.9% of kinds above half the strongest against 8.5%)
and a response that grows with contrast and saturates, where ours did not depend on contrast at all. The surround
pool is the weaker of the two here and no sparser over kinds. Under rule 8 the divisive response is the one to
carry forward, on its ground; the surround waits for three seeds. Seeds 1 and 2 are queued behind the gaze runs.

### 2026-11-24 11:28: a second stage that learns from the eye's drift (queue E 29a): the organic check and the probe

**What is established.** Complex cells answer to their feature over a range of positions; simple cells do not.
The account with the most support for how that tolerance is acquired is temporal: what the eye sees a moment
later is nearly always the same thing slightly moved, and a cell that has just fired is still marked when the
next view comes, so it learns that view as well (Földiák 1991; Wallis & Rolls 1997). The monkey experiments that
swap one object for another during a saccade change what IT cells treat as the same thing, in the direction
this predicts (Li & DiCarlo 2008). Halvagal & Zenke 2023 give a modern local rule built around the same term
and show that without it a stack of local layers learns nothing useful. The source of the small movements is the
eye itself: within a fixation it drifts by about a receptive field (Rucci & Poletti 2015).
**What we have.** Stills, and a fixed 4 × 4 average as the only tolerance to position. No cell has learned what
goes together across a small movement.
**The probe** (`experiments/cortex_trace_probe.py`). The first stage stays (developed filters, pooled 2 × 2). A
second stage, the one of 2026-11-17 (256 kinds in 16 groups of 16, each listening to 32 kinds of the first over
3 × 3 places), develops by the first stage's own rule on fixations of four views, the picture sliding a pixel at
a time. Two arms on exactly the same views: *plain* (only the winner of a view learns it) and *trace* (a cell
that won an earlier view at that place learns the present one too, in proportion to a trace that keeps 0.7 a
view). Read: how alike a cell's answers are to a picture and to it two pixels aside; sparseness; then the stream
on the second stage's summary beside the first stage's (0.613 on these pictures).
**What is wired and what is learned.** Wired: that a cell's having fired lingers (a trace), and that the eye
drifts. Learned: which first-stage cells a second-stage cell pools. Nothing names a feature or a tolerance.
**Stand-ins, written down.** The trace's persistence (0.7 a view) is borrowed from the persistence the eye's own
memory of what it saw has in the learner (`seen = 0.7 * seen`); it is a time constant, and I have not derived it
from a tick's length. The drift is a random walk of one pixel a view, kept within three pixels. The second
stage's summary alone goes on to the relay (both stages together make a code twice as wide; later).
Noted for the whitening item (queue E 26): the same drift is, with the retina's transient response, a known
source of spatial whitening (Rucci & Victor 2015; not yet read by us), a local alternative to our batch step.

### 2026-11-24 12:28: the control fails the first rule for the map's weights; the rule corrected

**The control** (`serial_shuf`, seed 0, out/tmp/gaze4_shuf.log): the words' pull shuffled over the candidate
places, so that it says nothing about where the named thing is.

| moments lived | weight of the pull, real | weight of the pull, shuffled | first look on the named thing, real | shuffled |
|---|---|---|---|---|
| 3,000 | 0.15 | 0.00 | 0.41 | 0.49 |
| 4,000 | 0.46 | 0.22 | 0.62 | 0.35 |
| 5,000 | 0.58 | 0.35 | 0.65 | 0.49 |
| 6,000 | 0.75 | 0.53 | 0.65 | 0.35 |

**A source that says nothing gained more than half the map's weight.** So the rise of the real pull's weight was
not, as I wrote at 11:16, the reward teaching the eye to trust the word: at most the part by which the real arm
is ahead (0.75 against 0.53) is that, and one seed cannot say. What I claimed there ("the shift came by itself,
from reward"; "a drift from the rule would favour the reflex") is withdrawn. The second seed of the real arm
(0.25 / 0.54 / 0.67 at 3,000–5,000) repeats the rise and repeats nothing more.
**What was wrong with the rule** (a mistake of mine in the rule, found by its control):
1. The place of highest priority was always taken, and a source's eligibility was "how much more than the other
   places it favoured the place taken". For the place that wins the map that is positive more often than not
   for any source with weight: the choice selects for it. With reward still rising (its error positive on
   average while the learner improves), every source with weight is pushed up.
2. A weight at nothing cannot go below it, so noise alone lifts it; and the pull's shares of a page are more
   extreme than the reflex's (0.77 against 0.23; the reflex about 0.6 against 0.4), so its steps are larger.
3. The rate (0.1, the eye commands') is far too fast for a signal this weak: by my estimate the noise alone
   moves a weight by several tenths in 4,000 moments.
**Corrected** (`organic/speech.py`, `_led_look`, `_credit_map`, `gaze_rate`):
- While living, the question's look is drawn among the places by their priority (the learner's own exploration
  and its temperature, as its eye commands are drawn); tested, it takes the highest.
- A source's eligibility is how much more it favoured the place taken than it favoured the places on average
  under that draw. For a source that says nothing this is nothing on average, whatever the reward does. (The
  textbook form of a three-factor rule; AuGMEnT's tags are of this kind: Rombouts et al. 2015.)
- Only the question's look teaches the weights; the eye commands have their own credit.
- The rate is that of a stable value, a hundredth of the eye commands' (0.001): values that move the eye by
  reflex are learned slowly and kept (Kim & Hikosaka 2013). At this rate my estimate is a rise of about 0.02 in
  10,000 moments of pages for a real pull and a wander of about 0.01 for a shuffled one: the small learner may
  show little, and a life would show it late. That is what a weak teaching signal means.
Running: `organic-gaze5` (real and shuffled at the slow rate, 12,000 moments, weights printed to three places);
after the drift probe, the same pair at the eye commands' rate (`organic-rest1`), to see what the correction of
the eligibility alone does. The seeds 1 and 2 of the first rule were stopped; seed 1's all-at-once arm stands
(pages 0.51, "is there" 0.74 at 6,000).
What stays true from 11:16: with the question's look the serial learner looks before it answers and is near the
learner that gets every place for nothing. What moved the first look to the named thing was a weight that the
rule inflated; whether reward alone can do it is open.

### 2026-11-24 14:30: reward does not teach the balance; the balance by its time course

**The corrected rule at the slow rate, with its control** (gaze5_slow.log, seed 0, 12,000 moments):

| moments lived | the pull's weight, real | shuffled | first look on the named thing, real | shuffled |
|---|---|---|---|---|
| 4,000 | 0.000 | 0.001 | 0.49 | 0.49 |
| 8,000 | 0.005 | 0.002 | 0.49 | 0.49 |
| 12,000 | 0.010 | 0.006 | 0.51 | 0.51 |

The real pull's weight is not told apart from that of a pull that says nothing. What both show is a weight that
cannot go below nothing being lifted by noise. So: **at a rate a stable value could have, reward does not teach
the eye to trust the word within 10,000 moments of pages**; at the eye commands' rate the first rule inflated the
weight and a clean one would let it wander (that pair still runs, `organic-rest1`, for the record). The teaching
signal is too weak for this: where the first look lands changes the answer on few pages and by little. A
negative result, and it stays in the record with its control.
**What I had passed over.** The survey gave three grounded ways to set the balance. I built the one it marked as
our own reading (two learned weights) and left out the one with the plainest evidence, because "a tick does
not resolve it". That was the wrong call: what stands out moves the eye only in the first quarter of a second
after a scene appears, and later looks follow what is sought (van Zoest, Donk & Theeuwes 2004; Donk & van Zoest
2008; Siebold et al. 2011; Schütz et al. 2012). A look drawn by a heard word comes after the word, long after.
**As built now** (`gaze_balance = "time"`, the default of the serial gaze; "learned" kept for its controls): what
stands out counts as a transient that fades from the moment the scene appeared, exp(−t / 100 ms); the heard
words' pull counts as it is; each source's places still compete among themselves. A tick is taken as 200 ms
(the learner hears and says one unit a tick; people say four or five syllables a second). Nothing about the
balance is learned and nothing is set by a weight of mine: after a question of three units what stands out
counts 0.002 of itself. Before the word cells know a word their pull is nothing and the reflex decides, as in
a newborn; as they come to know it, the look follows it. What moves with age is the word cells' knowledge.
**Stand-ins:** the two times (200 ms a tick, 100 ms for the transient) are taken from the reports above as the
survey gave them and are not derived in the learner; no one has opened those papers yet. With a noisy young
pull the first look is led by noise rather than by what stands out; the read-out's 0.82 needs grown word cells.
Default path unchanged (digest c52819a8c3a93a7b). Running: `organic-gaze6` (serial, seed 0 → out/tmp/gaze6.log).

### 2026-11-24 15:18: the balance by its time course, first reading (gaze6, seed 0)

| moments lived | first words | first look on the named thing | pages | "is there" right | looks before answering |
|---|---|---|---|---|---|
| 1,000 | 0.10 | 0.51 | 0.04 | 0.00 | 1.22 |
| 2,000 (pages begin) | 0.17 | 0.57 | 0.03 | 0.00 | 1.24 |
| 3,000 | 0.22 | 0.62 | 0.32 | 0.45 | 0.89 |
| 4,000 | 0.28 | 0.59 | 0.45 | 0.54 | 0.89 |
| 5,000 | 0.24 | 0.65 | 0.51 | 0.50 | 0.87 |
| 6,000 | 0.27 | 0.70 | 0.50 | 0.68 | 0.86 |

All at once, same seed, at 3,000–6,000: pages 0.30 / 0.45 / 0.58 / 0.56, "is there" 0.45 / 0.59 / 0.67 / 0.67.
The first look goes to the named thing more often as the word cells come to know the words (0.51 → 0.70; the
reflex 0.49; the read-out with grown word cells 0.82), with nothing learned about the balance and no weight set.
With that one look the serial learner is near the learner that is handed every place (pages 0.50 against 0.56,
"is there" 0.68 against 0.67), on one seed. Seeds 1 and 2 are queued (`organic-rest1`, after the drift probe).
The learned-weights pair at the eye commands' rate is not run: the question it would answer is settled by the
slow pair and the first rule's control, and the machine's hours go to the cortex.
**The drift probe, first arm** (trace_probe.log, seed 0): answers to a picture and to it two pixels aside are
alike 0.847 in the first stage (after its 2 × 2 pooling) and 0.799 in a second stage developed without a trace
(sparser: 0.818 against 0.687). The trace arm is developing.

### 2026-11-24 16:18: the second stage and the trace, read (drift probe, seed 0)

| | first stage alone (as now) | second stage, plain | second stage, trace |
|---|---|---|---|
| answers to a picture and to it two pixels aside, alike | 0.847 | 0.799 | 0.826 |
| sparseness over the kinds at a place | 0.687 | 0.818 | 0.814 |
| stream, 10,000 pictures: word cells with the relay | 0.613 | 0.646 | 0.631 |
| word cells without the relay | 0.502 | 0.513 | 0.509 |
| ridge with the relay (reference) | 0.659 | 0.655 | 0.640 |
| ridge without | 0.646 | 0.638 | 0.630 |

One seed; the stream's chance error is about ±0.011.
1. **The trace does what it is for**: cells that keep a trace of having fired answer more alike when the picture
   slides (0.826 against 0.799 for the same stage without it), with the same sparseness.
2. **It does not reach the tolerance the fixed 2 × 2 average already gives the first stage** (0.847). A second
   stage looks at 3 × 3 places of the first, so it is more particular about position than what it is built on;
   the trace wins back a little over half of that.
3. **On the stream the second stage helps the word cells (0.646 and 0.631 against 0.613) and not the ridge.** The
   trace arm is the lower of the two second stages by about 0.015 for both learners: single centred pictures do
   not ask for tolerance to position, and tolerance is paid for in detail. Where tolerance should pay is where
   the eye lands a little off a thing, on pages; that is not measured here.
4. The second stage's gain for the word cells is larger than the +0.01 measured on 2026-11-17 for the same layer;
   then it was added beside the first stage's summary, here it replaces it.
Under rule 8 the trace is carried forward on its ground (the established account of how tolerance is acquired),
with its cost on this benchmark stated. Seeds 1 and 2 are queued (`organic-trace2`, after `organic-rest1`).
Owed before anything is adopted in a learner: three seeds; the tolerance read on pages with the serial gaze.

### 2026-11-24 16:48: a blurred start (queue E 29b): the organic check and the probe

**What is established.** Before the eyes open the retina drives the cortex with its own waves; a newborn resolves
about a fortieth of an adult's detail and little colour; acuity rises over months, about evenly in the logarithm.
Models: V1-like filters from spontaneous patterns alone (Albert, Schnabel & Field 2008); a start without fine
detail gives more reliance on shape and more robustness when pictures are degraded (Vogelsang et al. 2018; Lu et
al. 2025; Ligeralde et al. 2023). **What we have:** filters that develop on sharp, coloured pictures from the
first step.
**The probe** (`experiments/cortex_diet_probe.py`): the same rule, steps, first weights and window decorrelation
as the present cortex of the seed; only what is seen while developing differs: an eighth of the steps on waves
(blobs of slow noise with soft edges, no colour), then pictures whose blur falls evenly in the logarithm from a
fortieth of full detail to none, colour coming in with the detail. Read: the filters' spatial frequencies and
how much of their pattern is colour; the stream with sharp test pictures; and for both cortices the stream with
the test pictures blurred a little (one pixel), which is where the literature says a blurred start should show.
**Wired / learned.** Wired: that the eye matures (a schedule on what reaches the cortex). Learned: the filters,
by the rule they had. **Stand-ins:** the share of steps on waves and the fit of the whole schedule to 16,000
steps are mine; the order (waves, coarse, fine) is what is established. The window decorrelation is the present
one (settled on sharp pictures), so that this changes one thing; a retina that matures with the eye is item 4.
Running: `organic-diet1` (seed 0), beside the gaze seeds (memory checked: 3.7 GB free, the probe takes about 1.2).

### 2026-11-24 17:31: the serial gaze on three seeds; the blurred start on one

**The serial gaze, balance by its time course, against all at once** (small learner, 6,000 moments, seeds 0 / 1 / 2;
100 held-out items each):

| at 6,000 moments | all at once (the lives' looking) | serial |
|---|---|---|
| pages | 0.56 / 0.51 / 0.59 (mean 0.55) | 0.50 / 0.61 / 0.59 (mean 0.57) |
| "is there" right | 0.67 / 0.74 / 0.69 (mean 0.70) | 0.68 / 0.73 / 0.72 (mean 0.71) |
| views of places the word cells get | every candidate, for nothing | 0.86 / 0.88 / 0.88 looks before answering |
| first look on the named thing (where it matters) | – | 0.70 / 0.70 / 0.68 (the reflex: 0.49) |

**Level on three seeds.** A learner that looks at one place, the one the heard words pull, answers as well as one
that is handed every place at once. The first look goes to the named thing more often as the word cells learn
(0.51–0.62 at 3,000 moments, 0.68–0.70 at 6,000). Nothing was learned about where to look except what words'
things look like, and no weight was set. What it costs: about one tick more a moment.
Not shown: a grown learner (the read-out promises 0.82 first looks); counting, where every place must be seen and
the eye commands would have to learn to go on looking (they die out here, as before).
**A blurred start, seed 0** (diet_probe.log; stream at 10,000 pictures):

| | present cortex (sharp from the first step) | blurred start |
|---|---|---|
| filters' mean spatial frequency (cycles a pixel) | 0.296 | 0.278 |
| share of the filters' pattern that is colour | 0.560 | 0.612 |
| word cells with the relay, sharp test | 0.613 | 0.616 |
| ridge with the relay, sharp test | 0.659 | 0.663 |
| word cells with the relay, test blurred by a pixel | 0.588 | 0.585 |
| ridge with the relay, test blurred | 0.619 | 0.625 |

Nothing moved: the filters end a little coarser and more coloured, and the stream is level with sharp and with
blurred test pictures. The robustness the literature reports for a blurred start is not there in one layer of
5 × 5 filters that go on learning through the sharp end of the schedule: by the end they have relearned the sharp
world. The reports are for deep networks, where early coarse learning shapes later stages. Kept as measured; the
schedule costs nothing and is the eye's own, so it stays for the next cortex (rule 8), where a second stage
gives it something to shape. Seeds 1 and 2 running (`organic-diet2`).


### 2026-11-24 18:45: a sparse expansion before the cells that associate (queue E 29f): the organic check and the probe
**What biology has.** In front of the cells that learn associations three structures put a wide layer that is
sparsely active: the fly's mushroom body (about 50 glomeruli onto about 2,000 Kenyon cells; each cell has about
7 claws on glomeruli picked at random, with no structure anyone has found; 5–10% of the cells answer an odour,
held there by one inhibitory neuron that all of them drive and that inhibits all of them), the cerebellum's
granule layer (4 dendrites a cell, the most numerous neurons of the brain) and the dentate gyrus in front of CA3
(several times its input's cells, 2–5% active). Litwin-Kumar et al. 2017 show the small number of inputs a cell
is close to the best for telling patterns apart. The wiring is not learned in the fly; the surveys of 2025
(RESEARCH_ARCH.md, 6) say the layers are plastic in mammals.
**Organic check.** No rule of behaviour and nothing designed for a task: random wiring and one inhibitory loop,
each with numbers taken from the structures themselves (inputs a cell 7, share active 5%, 4 to 10 times more
cells than inputs; the fly's ratio of 40 is beyond this machine for a first reading). The honest limit of the
ground: these layers stand in front of *associative memories* (odour to value, the hippocampus's store), so
the ground is strongest for the store's key and weaker for the word cells, which stand in for cortex. Both are
read. A second limit: the relay's numbers are signed, a firing rate is not; the cells here sum signed inputs
(a stand-in for on and off channels).
**What is read, in this order** (`experiments/expand_probe.py`; codes of the present cortex, 10,000 pictures):
1. the code itself: how alike two different pictures look, two of one class against two of different classes,
   how many directions the code uses;
2. the stream: word cells, and a ridge on everything seen (in its dual form; the code is too wide for the
   other); a picture seen once and asked about twenty later;
3. controls: as many cells as inputs (sparseness with no expansion), and the same wiring with no inhibition
   (expansion with no sparseness: a linear map);
4. one more wiring with 100 inputs a cell (the dentate gyrus's cells have thousands), seed 0.
Smoke test on 1,000 pictures (says little): word cells 0.474 on the relay's code, 0.363 with as many sparse
cells, 0.386 with four times as many, 0.470 with no inhibition; the ridge 0.470, 0.361, 0.414, 0.434. So at
1,000 pictures the sparse layer loses more than its width gives back. The full reading is queued
(`organic-expand1`, three seeds).

### 2026-11-24 19:33: divisive normalisation and the blurred start on three seeds; the sparse layer's first two
All on the stream at 10,000 pictures, 2,000 test pictures, seeds 0 / 1 / 2 (mean); the logs are
out/bench/stream_{norm0,divnorm,divnorm_s,diet,dietb,norm0b}10k_s{0,1,2}.log, norm_probe*.log, diet_probe*.log.

**Divisive normalisation** (queue E 24, item 1):

| | the response as now | divided by the pool at the place | pool over the surround too |
|---|---|---|---|
| sparse over kinds at a place | 0.712 / 0.711 / 0.710 | 0.827 / 0.825 / 0.826 | the same |
| kinds above half the strongest | 8.5% / 8.6% / 8.5% | 3.9% / 4.0% / 3.9% | the same |
| sparse over places for a kind | 0.719 / 0.721 / 0.717 | 0.873 / 0.868 / 0.868 | 0.896 / 0.892 / 0.891 |
| response at a quarter, at half the contrast (of full) | 1.00, 1.00 | 0.13–0.28, 0.41–0.64 | 0.14–0.24, 0.45–0.60 |
| word cells with the relay | 0.613 / 0.616 / 0.631 (0.620) | 0.624 / 0.636 / 0.631 (0.630) | 0.610 / 0.618 / 0.614 (0.614) |
| word cells, no relay | 0.502 / 0.522 / 0.524 (0.516) | 0.519 / 0.529 / 0.532 (0.527) | 0.506 / 0.518 / 0.518 (0.514) |
| ridge with the relay | 0.659 / 0.662 / 0.672 (0.664) | 0.654 / 0.647 / 0.648 (0.650) | 0.637 / 0.642 / 0.637 (0.639) |
| ridge, no relay | 0.646 / 0.644 / 0.655 (0.648) | 0.638 / 0.637 / 0.636 (0.637) | 0.634 / 0.628 / 0.629 (0.630) |

What it does to the code is the same on every seed and is what the physiology says: far fewer kinds answer at
a place (sparseness 0.71 → 0.83), and the response grows with contrast and saturates where the present one does
not know contrast at all. On the stream it is small both ways: the word cells gain 0.010 (0.011 without the
relay; below the 0.02 we read as a difference, though in the same direction on five of six comparisons) and the
ridge loses 0.011–0.014 on all three seeds. So the division helps the reader that sees each picture once a
little and costs the reader that inverts a covariance a little: it throws away some of what a second-order
reader could use and conditions the rest. The pool over the surround does nothing for either and costs the
ridge more. **Adopted for the next cortex on its ground (the pool at the place); the surround pool is not.**

**A blurred start** (queue E 29b):

| | sharp from the first step | blurred start |
|---|---|---|
| filters' mean spatial frequency (cycles a pixel) | 0.296 / 0.297 / 0.295 | 0.278 / 0.281 / 0.275 |
| share of the filters' pattern that is colour | 0.560 / 0.558 / 0.556 | 0.612 / 0.593 / 0.614 |
| word cells with the relay, sharp test | 0.613 / 0.616 / 0.631 (0.620) | 0.616 / 0.618 / 0.626 (0.620) |
| ridge with the relay, sharp test | 0.659 / 0.662 / 0.672 (0.664) | 0.663 / 0.661 / 0.654 (0.659) |
| word cells with the relay, test blurred by a pixel | 0.588 / 0.573 / 0.589 (0.583) | 0.585 / 0.574 / 0.582 (0.580) |
| ridge with the relay, test blurred | 0.619 / 0.627 / 0.623 (0.623) | 0.625 / 0.615 / 0.624 (0.621) |

**Nothing moved, on three seeds.** The filters end a little coarser and more coloured, every time, and no
reading of the stream changes, with sharp or with blurred test pictures. The reading of 17:31 stands: one layer
of small filters that goes on learning through the sharp end of the schedule has relearned the sharp world by
the end. The schedule stays for a cortex with a second stage (rule 8), with no gain claimed.

**The sparse layer, seeds 0 and 1** (expand_probe_s{0,1}.log; seed 2 and the wiring with 100 inputs running):

| at 10,000 pictures | the relay's code | as many sparse cells | 4 × | 10 × | 4 ×, no inhibition |
|---|---|---|---|---|---|
| two different pictures alike (mean, unsigned) | 0.035 | 0.018 | 0.014 | 0.013 | 0.039 |
| two of one class alike / of different classes | +0.012 / −0.002 | +0.006 / −0.001 | +0.006 / −0.001 | +0.006 / −0.001 | +0.014 / −0.002 |
| directions the code uses | 375 / 380 | 857 / 838 | 1,021 / 1,038 | 1,072 / 1,089 | 321 |
| word cells name a new picture | 0.613 / 0.616 | 0.522 / 0.501 | 0.569 / 0.561 | 0.576 / 0.570 | 0.605 |
| ridge on everything seen | 0.659 / 0.662 | 0.516 / 0.498 | 0.573 / 0.558 | 0.600 | 0.658 |
| a picture seen once, asked 20 later | 0.890 / 0.860 | 0.887 / 0.857 | 0.943 / 0.923 | 0.953 / 0.957 | 0.913 |

The probe's own relay rows repeat the stream's (0.613, 0.616; ridge 0.659, 0.662), so the two are one test.
What the sparse layer does is what it is said to do in the hippocampus and the mushroom body, and it is the
opposite of what a namer of new pictures needs: two pictures look less alike (0.035 → 0.013) and the code uses
three times the directions, and the likeness of two pictures of one class is halved with it. Naming new
pictures falls (0.61 → 0.57 at ten times the cells; 0.51 with no expansion) and the memory of one picture seen
once rises (0.88 → 0.95). The control with no inhibition changes nothing either way, as a linear map should.
So the ground was read right in the check above: **this layer belongs in front of the store, as its key, and
not in front of the word cells.** Next for it: the store keyed by the sparse code against the store as it is
(the held-out-class test and "seen once, 20 later" with the store), after seed 2.

### 2026-11-24 19:36: the sparse layer as the store's key: a first test that is too easy
`experiments/expand_store_probe.py` (out/bench/expand_store_probe.log; three seeds, no learner): 1,000 test
pictures stored; asked with the same pictures blurred by a pixel and with 1,000 never stored. The question
behind it: the store's steepness (exp(12 × (likeness − 1)), set by hand) is what makes it a memory of moments;
the dentate gyrus is said to do that by its wiring. Would a sparse key need no exponential?

| key and answer | blurred picture finds its own moment | its own moment answers | strongest answer to a picture never stored |
|---|---|---|---|
| relay's code, exponential (the store as it is) | 1.000 | 0.71 | 0.000 |
| relay's code, the likeness itself | 1.000 | 0.97 | 0.24 |
| 4 × sparse cells, the likeness itself | 1.000 | 0.92 | 0.17 |
| 4 × sparse cells, exponential | 1.000 | 0.45 | 0.000 |

(The same on the three seeds to the second decimal.) **The test tells nothing apart**: a picture blurred by a
pixel is 0.97 like itself on the relay's code and no other picture comes near, so every key is perfect. What
it does show: the sparse layer by itself is not steep enough to stand in for the exponential (a picture never
stored still draws 0.17 of a wrong reply, against 0.24 on the relay's code), and it costs some of the match to
a changed view (0.92 against 0.97). So the hand-set steepness stays for now, named as such. A test that could
tell the keys apart needs stored moments that are alike and must not be confused: pages of one scene with
different things asked about, in a learner. Owed, with the other gaze work on pages.

### 2026-11-24 20:08: the sparse layer on three seeds; a hundred inputs a cell changes the reading (one seed)
expand_probe_s{0,1,2}.log (7 inputs a cell), seeds 0 / 1 / 2 (mean), 10,000 pictures:

| | the relay's code | as many sparse cells | 4 × | 10 × | 4 ×, no inhibition |
|---|---|---|---|---|---|
| word cells name a new picture | 0.613 / 0.616 / 0.631 (0.620) | 0.522 / 0.501 / 0.504 (0.509) | 0.569 / 0.561 / 0.568 (0.566) | 0.576 / 0.570 / 0.587 (0.578) | 0.605 / 0.612 / 0.622 (0.613) |
| ridge on everything seen | 0.659 / 0.662 / 0.672 (0.664) | 0.516 / 0.498 / 0.487 (0.500) | 0.573 / 0.558 / 0.568 (0.566) | 0.600 / 0.606 / 0.611 (0.606) | 0.658 / 0.664 / 0.664 (0.662) |
| a picture seen once, asked 20 later | 0.890 / 0.860 / 0.797 (0.849) | 0.887 / 0.857 / 0.843 (0.862) | 0.943 / 0.923 / 0.927 (0.931) | 0.953 / 0.957 / 0.947 (0.952) | 0.913 / 0.883 / 0.853 (0.883) |

Three seeds agree with the two: with seven inputs a cell, naming falls by 0.04 at ten times the cells and the
memory of one picture rises by 0.10.
**A hundred inputs a cell, seed 0** (expand_probe_fan100_s0.log; planned as the second wiring in the check):

| seed 0 | the relay's code | 4 ×, 7 inputs | 4 ×, 100 inputs | 10 ×, 7 inputs | 10 ×, 100 inputs |
|---|---|---|---|---|---|
| two different pictures alike | 0.035 | 0.014 | 0.010 | 0.013 | 0.008 |
| directions used | 375 | 1,021 | 1,480 | 1,072 | 1,574 |
| word cells name a new picture | 0.613 | 0.569 | 0.590 | 0.576 | 0.612 |
| after 500 pictures | 0.344 | 0.232 | 0.190 | 0.233 | 0.185 |
| a picture seen once, asked 20 later | 0.890 | 0.943 | 0.967 | 0.953 | 0.983 |

With a hundred inputs a cell the layer separates pictures more (0.008 alike) and still names new ones as well
as the relay's code at ten times the cells (0.612 against 0.613), with the memory of one picture at 0.98. So
the cost on naming belonged to the thin wiring, not to the sparse layer. In proportion a hundred of 4,096 (2.4%)
is the nearer to biology: a Kenyon cell takes 7 of about 50 channels (14%), a dentate granule cell thousands
of its input's cells. The reading of 19:33 ("not in front of the word cells") is therefore taken back to
"undecided": one seed. The price that remains is a slow start (0.19 against 0.34 after 500 pictures).
Queued: seeds 1 and 2 of this wiring (`organic-expand2`). Not done, on purpose: a search over the number of
inputs; if the two seeds agree, one more wiring at the fly's proportion (14%) would say whether the trend goes
on, and that is all.

### 2026-11-24 20:13: the reward's error against its own usual size (queue E 29d): the organic check and the probe
**What 29d said, and what of it was already settled.** "Surprise sets how much is learned": three things in the
survey. (1) A step scaled by the cell's own error: the word cells had it (`plastic_by_error`) and it was taken
out on 2026-11-17 because it counts the error twice and cost 0.03; a broadcast surprise multiplying every step
would be the same thing a third time. Not built. (2) A step that shrinks as evidence gathers (precision): the
word cells' synapses have it (each synapse's step falls with its use). (3) An error taken against the spread
of its context. **That one the gating policy lacks**: its error is the reward minus the command's value, in
the reward's own units, times a rate of 0.1 that I set; so the size of a reward, which the world's designer
chose, sets how fast the policy learns.
**What biology has.** Dopamine neurons do not code a reward's error in absolute units: their response to a
given error scales with the spread of the rewards the animal has come to expect, so that the neuron's range
covers the range of outcomes (Tobler, Fiorillo & Schultz 2005, adaptive coding; among the best replicated
findings about these cells). The form the cortex uses for the same job is divisive normalisation, which is
also how value is coded in parietal cortex (Louie & Glimcher). [Both references to be opened by hand.]
**The mechanism** (`organic/loop2.py _credit`, behind `reward_spread`; None by default, the default path's
digest unchanged, c52819a8c3a93a7b; life env `RPE=normalised`): each command keeps the usual size of its own
error (a running average of the unsigned error, at the rate its value already learns), and the policy takes
the error divided by that usual size plus the error's own size. It lies between −1 and 1 whatever the reward's
scale; an error of the usual size counts a half. Nothing of mine sets the scale, and a world that pays twice
as much teaches exactly as before (true by construction, so not tested).
**Organic check.** No rule of behaviour; one local quantity per command, learned; a canonical form. What is
still a number of mine: the rate 0.1 (now in units that mean something: a share of the usual error) and the
averaging rate 0.02 (the value's own).
**The probe** (`organic-rpe1`: the small learner of the gaze probes, 6,000 moments, three seeds, arm
"all+rpe"), **with its control from the start**: in the smoke test the normalised errors are about twice the
size of the raw ones (0.42 against 0.22), so the policy's step is about doubled; an arm with the raw error and
a step larger by exactly the factor measured in the first arm ("all+gain") tells the normalisation from a
larger step. Baseline: the "all" arm of the gaze probes (same seeds and moments). Read: grades, ticks before
answering, eye moves, patience. Expectation, stated before: little moves at this age; the ground is the
mechanism, and what is watched is whether anything breaks.

### 2026-11-24 21:05: the sparse layer with a hundred inputs a cell, three seeds
expand_probe_fan100_s{0,1,2}.log; 10,000 pictures; seeds 0 / 1 / 2 (mean):

| | the relay's code | 4 × the cells | 10 × the cells | 4 ×, no inhibition |
|---|---|---|---|---|
| two different pictures alike | 0.035 | 0.010 | 0.008 | 0.139 |
| directions used | 375 / 380 / 383 | 1,480 / 1,489 / 1,489 | 1,574 / 1,580 / 1,585 | 28 |
| word cells name a new picture | 0.613 / 0.616 / 0.631 (0.620) | 0.590 / 0.580 / 0.602 (0.591) | 0.612 / 0.603 / 0.612 (0.609) | 0.602 / 0.599 / – |
| after 500 pictures | 0.344 / 0.398 / 0.434 (0.392) | 0.190 / 0.266 / 0.326 (0.261) | 0.185 / 0.273 / 0.331 (0.263) | 0.258 / 0.360 / – |
| ridge on everything seen | 0.659 / 0.662 / 0.672 (0.664) | 0.569 / 0.571 / 0.567 (0.569) | 0.617 / 0.618 / 0.612 (0.616) | 0.656 / 0.657 / – |
| a picture seen once, asked 20 later | 0.890 / 0.860 / 0.797 (0.849) | 0.967 / 0.970 / 0.957 (0.965) | 0.983 / 0.980 / 0.963 (0.975) | 0.897 / 0.873 / – |

Seed 0's reading holds on three: at ten times the cells the word cells name new pictures at 0.609 against
0.620 (not a difference we read; down on two seeds, level on one) and the memory of one picture is 0.975
against 0.849. What it costs: a slow start (0.26 against 0.39 after 500 pictures) and what a second-order
reader could have used (the ridge 0.616 against 0.664). With no inhibition and a hundred inputs of one sign
the cells all carry the inputs' common sum (28 directions): the inhibition is what makes the layer a code.
**Decision.** Not put in front of the word cells: in a life a word is heard a few times, which is the stream's
first 500 pictures and not its 10,000th, and the layer is slowest exactly there; and the learner already has a
memory of single moments (the store). Not adopted as the store's key either until a test can tell keys apart
(pages of one scene, in a learner). Kept as measured: the mechanism does what biology says it does (a memory
of moments out of slow cells), and the cost of a thin wiring is known. No further wirings are tried (that
would be a search).

### 2026-11-24 22:13: the drift stage on a second seed; the reward's error, first seed; the reward lives at 65,000
**The drift stage, seed 1** (trace_probe_s1.log, stream_l2{plain,trace}10k_s1.log; 10,000 pictures). A picture and
itself two pixels aside are answered 0.849 alike by the first stage, 0.811 by a second stage developed plainly,
0.837 by one developed with the trace (seed 0: 0.847 / 0.799 / 0.826): the trace again gives back most of what a
plain second stage loses, and no more than the first stage already had. On the stream the two second stages do
not differ: word cells with the relay 0.624 plain, 0.626 trace (seed 0: 0.646, 0.631); ridge with the relay 0.635
and 0.639 (seed 0: 0.655, 0.640). Seed 0's lower trace arm was one seed's noise. Seed 2 is developing.
**The reward's error against its usual size, seed 0** (rpe_s0.log, rpe_gain_s0.log; 6,000 moments). The raw
errors grow as the learner starts to earn (0.22 at 1,000 moments, 0.37 at 6,000); the normalised ones stay near
0.41–0.46 throughout, as the form says they must. So the step it gives is 1.9 times the raw one early and 1.3
times late: a rate that is largest while little is known and falls by itself. The fixed-gain control used the
mean factor, 1.59. At 6,000 moments: first words 0.31 (baseline 0.35), pages 0.61 (0.56), "is there" on a page
0.70 (0.67), ticks 5.0 (5.1), patience 0.524; the control at 5,000: 0.23, 0.42, 0.68. One seed: nothing to read
but that nothing broke. Seeds 1 and 2 run.
**The reward lives (lenient all life) at 65,000 moments**, beside the plateau lives at the same age, above blind
answering (the records' `above`): first words 0.46 / 0.49 / 0.46 against 0.53 / 0.46 / 0.48. Seeds 0 and 2 left
first words at 55,000 lived (45,000 there; the plateau lives: 70,000 / 45,000 / 50,000 there) and are in pages
at 0.27 / 0.24 after 10,000 moments there (the plateau lives after 10,000 there: 0.32 / 0.26 / 0.27). Seed 1 is still in
first words (0.49). **No difference so far from a kinder reward.**

### 2026-11-24 22:13: what comes back in sleep is marked at the moment (queue E 29e): the organic check and the test
**Where this stands.** Replay from the fast store was built on 2026-11-18 and did not protect the earlier
stages in a life (docs/RESEARCH_MEMORY.md): the store was more than half leisure talk, the store's surprise
read 0.83–0.87 for every moment so that "the more strongly held, the more often" chose nothing, and the earlier
stages were about 3% of what came back. The lives since then run without it.
**What biology has.** The hippocampus does not replay a day evenly. While the animal pauses at a reward, sharp
wave ripples replay the path just taken, and their number follows the size of the reward (Singer & Frank 2009;
Ambrose, Pfeiffer & Foster 2016). Those awake ripples select what sleep replays: trials followed by them come
back in the night's sleep, trials without them do not (Yang et al. 2024). Against a simple reading: replay also
favours what was experienced less (Gupta et al. 2010; Carey, Tanaka & van der Meer 2019), and in people rest
replays the weakly learned (Schapiro et al. 2018). So "reward at the moment marks it for sleep" is established;
"only the rewarded returns" is the strong form of it. [All to be opened by hand.]
**The mechanism** (`organic/episodes.py`: `tag`, `rewarded`; one line in `organic/speech.py`; life env
`REPLAY_TAG=reward`; None by default, the default path's digest unchanged, c52819a8c3a93a7b). A stored moment
keeps the reward that came with it (the reward the gating policy already gets for that answer; nothing below
zero). At rest a moment comes back in proportion to how strongly it is held times that reward. The moment's
strength, its fading and what leaves a full store are as they were.
**Organic check.** No rule about kinds of moment: leisure talk, comments and overheard speech are never graded,
so no reward comes at them and they do not return, which is what removes the talk from sleep. No new number.
The reward is one the learner already receives. What stays set by hand is the old debt (the store's size, how
long a moment lasts, 0.3 returns for every lived moment). Not taken from the survey: recent and old memories
in separate blocks of sleep (Chang et al. 2025); one thing at a time.
**What it would choose, read from the records before anything is run** (the plateau lives in preschool; a
stage's mean reward taken as its judged grade): of the store's 2,000 moments 1,091 are talk. Among the lessons
kept, first words and pages are 0.08 and 0.15 by count; weighted by reward they would be 0.11–0.18 and
0.21–0.29, preschool 0.54–0.60 (a fifth of preschool's answers are right without looking, so its moments are
marked too). Earlier stages would be about four parts in ten of what returns, against about one in ten when it
was tried. With 0.3 returns a lived moment that is about 0.12 more practice of the earlier stages on top of the
0.30 the world's mix already gives.
**Stated before the test:** a small effect at most. The delta rule learns nothing from a moment it still
answers; a marked moment teaches only once the cells have drifted from it. And the rule rehearses what was got
right and never what was got wrong, the opposite of Schapiro's finding; if earlier stages are held but the new
stage slows, that is the cost to look for.
**The test** (`organic-tag1`, out/tmp/tag_queue.sh; the lesson of 2026-11-18 was a test with nothing to lose in
its control). Where the loss is real: preschool. Each arm is a life continued from a plateau life's level as it
left pages (out/levels/plat_s*_W2.pkl), 20,000 moments of preschool, the plateau lives' launch line with one
thing changed: `tagn` nothing (the same life lived again from its level: how far two lives from one level
differ; the plateau life itself is a second sample), `tagr` replay with the mark, `tagb` replay as built. Read:
first words and pages above blind answering over the four tests, preschool itself, and the record of whose
moments came back. In the plateau lives first words fell by 0.05 / 0.00 / 0.09 and pages by 0.06 / 0.08 / 0.08
within 10,000 moments. One life at a time and only with 5.7 GB available, so it waits behind the reward lives;
about four hours an arm, nine arms.
**Smoke test** (a small brain, 400 moments; out/tmp/smoke_tag.py): 97 of 480 stored moments marked, all of them
lessons, none of the comments; 50 asked back, 50 came, every one marked.

### 2026-11-24 23:11: the relay by a local rule, learned as the pictures come (queue E 26 and 28): the organic check and the probe
**What is owed.** The relay between the cortex and the word cells is the paper's main finding and it is a batch
stand-in: one matrix computed at once from 6,000 summaries, with a constant of mine (`shrink`, 0.0005 of the
largest variance in the benchmark's cortex) that keeps the weak directions from being blown up. The lateral
network among a place's kinds (2026-11-23) did four fifths of the relay's work by local rules, but one stage
earlier and on a fifth of the stream. The relay's own place, among the summary's 4,096 numbers, has not been
tried.
**What biology and the literature have** (the equations read in the papers tonight, not recalled). Whitening
by inhibitory interneurons: principal cells excite interneurons, which inhibit them back; the synapse between
a principal cell and an interneuron grows with the product of their activities and decays (Lipshutz, Pehlevan
& Chklovskii 2022, Algorithm 2: z = Wᵀy; y settles at x − Wz; W += η(yzᵀ − W); with as many interneurons as
principal cells it converges to the symmetric whitening the relay computes). With the principal cells' own
leak (Duong, Simoncelli, Chklovskii & Lipshutz 2023, equation 6) the settled state is y = (I + WWᵀ)⁻¹x. The
gain-only circuit of Duong et al. 2023a (queue 28 as first written) needs N(N+1)/2 interneurons for N cells:
8.4 million here. Not built; the synaptic form is the one that fits the relay's size.
**Where the hand-set constant goes.** Inhibition can only take away (WWᵀ is never negative) and the leak is 1,
so a direction whose variance is under 1 cannot be raised: it is passed as it is; every direction above is
brought down to 1. With each cell's input scaled so that the cells' variance is 1 on average (a running
average, no constant), that floor sits at the mean variance. **Measured on the benchmark's summaries (seed 0):
the mean variance is 0.00094 of the largest; my `shrink` was 0.0005.** The circuit's floor falls within a
factor of two of the constant I had tuned by hand; 183 directions stand above it (241 above the batch floor).
The constant is not needed: the leak and the direction of inhibition do its work.
**Organic check.** Published rules, unchanged; every change depends on the two cells at a synapse's ends; no
constant of mine but the papers' rate (0.001 a picture). The authors' own caveats hold here too: the two
directions of an interneuron's connection are taken as equal (weight transport), and the weights are not
sign-constrained. Departures of the probe, said in its header: a block of 50 pictures settles with the
synapses as they were when the block began, the settled state is computed in closed form, and each cell's
average and scale are running averages over all it has seen.
**The probe** (`experiments/relay_local_probe.py`; `organic-relay1` behind the drift probe: a smoke test on
1,000 pictures, then seed 0 on 10,000). Arms: the batch relay; *settled*, where the circuit's rule comes to
rest, computed at once (does the new floor cost anything?); *developed*, the circuit after one sight of the
stream's pictures without their names, then held still (the stream's own pictures, since the pictures the
batch relay was settled on were not kept as codes: said here, to be replaced); *plastic*, the circuit learning
from nothing along the stream while the word cells learn from what it sends. Read first on the code (two
pictures alike, directions used, pairs of cells that still go together), then the word cells.
**Stated before:** settled should be near the batch relay (0.620); developed a little under it (one pass, the
weak directions slow); plastic lower still at the start and unknown at the end: the word cells' early
associations were made in a code that has since moved.
**The reward's error, seed 1** (rpe_s1.log; gain for its control 1.70): first words 0.28 (baseline 0.25), pages
0.50 (0.51), "is there" 0.71 (0.74) at 6,000 moments. Two seeds: as the baseline. Noted to watch: with either
larger step (normalised, or the fixed gain) the eye moves on "is there" pages fall to 0.00 at the end, where
the baselines have 0.07–0.08.


### 2026-11-25 00:10: the drift stage on three seeds; the reward's error on three seeds; the reward lives at 75,000
**The drift stage, three seeds** (trace_probe.log, trace_probe_s{1,2}.log, stream_l2{plain,trace}10k_s{0,1,2}.log;
10,000 pictures; seeds 0 / 1 / 2, mean ± sd):

| | one stage (norm0) | a second stage, plain | a second stage, with the trace |
|---|---|---|---|
| a picture and itself two pixels aside, alike | 0.847 / 0.849 / 0.849 (0.848) | 0.799 / 0.811 / 0.804 (0.805) | 0.826 / 0.837 / 0.825 (0.829) |
| word cells + relay | 0.613 / 0.616 / 0.631 (0.620 ± 0.010) | 0.646 / 0.624 / 0.644 (0.638 ± 0.012) | 0.631 / 0.626 / 0.646 (0.634 ± 0.010) |
| word cells, no relay | 0.502 / 0.522 / 0.524 | 0.513 / 0.519 / 0.551 | 0.509 / 0.523 / 0.554 |
| ridge + relay | 0.659 / 0.662 / 0.672 (0.664 ± 0.007) | 0.655 / 0.635 / 0.645 (0.645 ± 0.010) | 0.640 / 0.639 / 0.652 (0.644 ± 0.007) |
| ridge, no relay | 0.646 / 0.644 / 0.655 | 0.638 / 0.620 / 0.643 | 0.630 / 0.626 / 0.638 |
| a picture seen once, asked 20 later (cells + relay) | 0.890 / 0.860 / 0.797 | 0.887 / 0.860 / 0.850 | 0.890 / 0.873 / 0.830 |

What holds on every seed: (1) a second stage developed plainly is less tolerant of a two-pixel shift than the
first stage was (0.805 against 0.848), and the trace gives back about half of that (0.829), never more than the
first stage had; (2) the trace changes nothing on the stream (word cells 0.634 against 0.638, ridge 0.644
against 0.645); seed 0's point and a half for the plain stage was one seed's noise; (3) a second stage of
either kind gives the word cells one to three points on every seed (+0.033 / +0.008 / +0.013 plain,
+0.018 / +0.010 / +0.015 trace: under the 0.02 we read as a difference, but of one sign six times in six) and
costs the ridge about two (−0.004 / −0.027 / −0.027 and −0.019 / −0.023 / −0.020).
**Decision.** The trace rule is kept as the rule of any second stage: its ground is the eye's own drift and a
well-established learning rule, it does to the code what it should, and it costs nothing on the stream. No
gain is claimed for it. The second stage itself is not put into the lives' cortex on this evidence: what it
gives the word cells is small and what it costs a second-order reader is as large; it waits for 29c (critical
periods in sequence) and for a test where views differ by more than two pixels (the serial gaze's successive
looks), which is where tolerance should matter. The paper's row and paragraph are filled with the three seeds.

**The reward's error against its usual size, three seeds, with the control** (rpe_s{0,1,2}.log,
rpe_gain_s{0,1,2}.log; baselines: the "all" arms of gaze1.log, gaze4.log, gaze4_s2all.log; 6,000 moments; seeds
0 / 1 / 2):

| at 6,000 moments | baseline | error against its usual size | raw error, step larger by the same factor |
|---|---|---|---|
| first words | 0.35 / 0.25 / 0.34 | 0.31 / 0.28 / 0.33 | 0.31 / 0.32 / 0.27 |
| pages | 0.56 / 0.51 / 0.59 | 0.61 / 0.50 / 0.60 | 0.57 / 0.57 / 0.60 |
| "is there" on a page | 0.67 / 0.74 / 0.69 | 0.70 / 0.71 / 0.69 | 0.71 / 0.71 / 0.68 |
| the eye moves on such a page | 0.08 / 0.07 / 0.07 | 0.00 / 0.00 / 0.02 | 0.00 / 0.01 / 0.02 |
| ticks before answering, living | 5.1 / 5.0 / 5.0 | 5.0 / 4.9 / 5.3 | 4.9 / 5.0 / 5.0 |

(the factor: 1.59 / 1.70 / 1.62.) Grades as the baseline on three seeds, as stated before the probe. The raw
error grows on every seed as the learner starts to earn (to 0.37 / 0.33 / 0.35 at 6,000) while the normalised
one stays at 0.45–0.46: the step is largest when little is known and falls by itself. One thing does move, on
every seed and in the control too: the eye stops moving on "is there" pages (0.07–0.08 → 0.00–0.02) with the
share right unchanged. It is the larger step that does it, not the normalisation: the policy learns sooner that
a move there costs time and pays nothing.
**Decision (rule 8).** Adaptive coding of the reward's error is among the best established facts about dopamine
cells, it takes a number of the world's designer (the size of a reward) out of the learner's rate, and nothing
breaks: **adopted for lives born from now on** (`-E RPE=normalised`). The lives running and the ramp lives
queued behind them stay as they are (they are one comparison). To be watched in the first life that has both
this and the serial gaze: whether the eye, which the same policy moves, is taught to stay still too soon.

**The reward lives (lenient all life) at 75,000 moments.** All three are now in pages (seed 1 left first words at
70,000 lived, 60,000 there). Above blind answering, by time in pages: after 10,000 there 0.27 / – / 0.24, after
20,000 there 0.28 / – / 0.29; seed 1 has 0.18 after its first 5,000. The plateau lives at the same times in
pages: 0.32 / 0.26 / 0.27 and 0.30 / 0.29 / 0.33. First words at 75,000: 0.45 / 0.48 / 0.49. **Still no
difference from a kinder reward**, in the time a stage takes or in where it levels off.

**The relay by a local rule, first numbers** (relay_local_smoke.log, relay_local_s0.log; seed 0). The circuit's
resting point, computed at once, against the batch relay: two pictures alike 0.038 against 0.035, directions
used 316 against 350, pairs of cells that go together 0.027 against 0.024; word cells 0.609 against 0.613 at
10,000 (0.305 against 0.344 at 500), a picture seen once 0.883 against 0.890. **The floor at the mean variance,
which nobody set, costs nothing we can read against the hand-set one.** The circuit after only 1,000 pictures
(smoke test): directions used 201–207, pairs that go together 0.060–0.064; word cells at 1,000 pictures 0.440
held still and 0.444 learning along (the batch relay: 0.473). The arms on 10,000 pictures are running.
**The flaw named last night is being mended:** `experiments/bench_dev_codes.py` codes, with the same cortex, the
very 6,000 unlabelled pictures the batch relay was settled on and 14,000 more of the same kind
(out/bench/cifar100_norm0_s{seed}_dev.npy), so that the resting point and the developed circuit can be given
the relay's own pictures and never the stream's.

### 2026-11-25 00:25: the published soft winner-take-all rule, unchanged (queue E 27): the organic check and the probe
**Why.** The paper says that filters developed without labels do no better than filters never developed. Our
development is a *hard* winner-take-all with a conscience. Journé, Garcia Rodriguez, Guo & Moraitis (ICLR 2023)
report for one convolutional layer under a trained linear classifier: hard winner-take-all 62.7, random weights
63.9, their soft rule 71.1. If that holds in our measure, our sentence is about one rule and must say so; and
my soft attempt of 2026-11-17 ("my version", worse than the hard rule) proves nothing about theirs.
**The rule, read tonight from the paper and from the authors' code** (the two differ in places that matter, so
the code decides): the drive of a kind at a place is u = w · x on the standardised window, weights neither
normalised nor biased; the kinds at a place compete by a softmax of the drives (inverse temperature 1); the kind
with the largest drive changes by +y (x − u w), every other kind by −y (x − u w); the changes of a batch of 10
pictures are summed, **divided by the largest absolute change in the whole layer** (in the code, not in the
paper), and applied at 0.08 × |length of the neuron's weights − 1|^0.5; the weights are born with length about
25 and learning dies away by itself as each neuron's length comes to 1; every picture is seen once. The
response sent on is (u − the kinds' mean at the place)+ raised to 0.7, averaged over 4 × 4 at stride 2. Each
colour is standardised first (batch norm with no learned weights). No whitening of windows anywhere.
**Organic check.** What is local: each change needs the window, the neuron's own activity and drive and its
own weights; the rate needs the neuron's own weight length; the competition is the canonical one (divisive,
among neighbours at a place); a cell that is driven but not the strongest unlearns, which is the sign rule of
BCM in other clothes. What is not: the division of every change by the largest in the layer is a number no
synapse has; the weights are shared over places (as ours are); the batch statistics of the standardiser. No
number in it is mine. It is built as published **to be measured**, not adopted: if it earns a place, the
non-local division is the first thing to replace.
**The probe** (`experiments/softhebb_probe.py`, `organic-sh1`, seed 0 first). The layer as published at
32 × 32, developed on the 50,000 unlabelled pictures (CIFAR-100's: the stream's own are never seen before the
stream; the authors develop on CIFAR-10's), with 256 kinds as our cortex has and with 96 as published. Arms:
developed and as born (their "random weights"). Read first on the code, then as every code of ours is read:
the map summarised in 4 × 4 regions, the relay settled on 6,000 unlabelled pictures, the stream of 10,000
pictures with the word cells and the ridge. **The control that it is their rule and not again mine:** their
finding in their own measure, in small: a ridge on the layer's whole map (24,576 numbers a picture, as their
classifier reads it) from 5,000 labelled pictures, developed against as born.
Smoke test (2,000 unlabelled pictures only, seed 9; not a result): the weights' lengths fall as published
(25 → 6 on average, the first neurons at 1), no two kinds alike above 0.9, the whole-map ridge 0.529 developed
against 0.517 as born.
**Stated before:** in their measure in small the developed layer will be ahead by a few points (less than their
seven: 5,000 labelled pictures, a ridge). In ours I expect less than 0.02 between developed and as born once
the relay has decorrelated the summary, because on 2026-11-17 most of what a first layer gave was in the
decorrelation, the graded response and the number of kinds; and both under our cortex (0.620 word cells, 0.664
ridge), whose windows are decorrelated before the filters see them. If the developed layer is clearly ahead in
our measure too, the paper's sentence is rewritten and the rule is tried on our decorrelated windows next.

### 2026-11-25 00:26: the relay circuit at the papers' rate does not come to rest at this size; why, and the check
**What came back** (relay_local_s0.log; seed 0; the first run, developed on the stream's own pictures without
names). The circuit after 10,000 pictures, held still: two pictures alike 0.055, directions used 170, pairs of
cells that go together 0.078; word cells 0.584 at 10,000 pictures and 0.860 for a picture seen once. Its own
resting point computed at once: 0.038, 316, 0.027; 0.609 and 0.883. The batch relay: 0.035, 350, 0.024; 0.613
and 0.890. And after only 1,000 pictures (the smoke test) the circuit had 207 directions and 0.060: **it is
further from its resting point after ten times the pictures.** So the rule's resting point is as good as the
batch relay, and the rule as I ran it does not get there.
**Why (worked out, then checked small).** One picture changes the synapses by rate × (y zᵀ − W): along the
picture's own activity the synapses are multiplied by 1 + rate × |y|². The papers' rate, 0.001, is for
circuits of tens of cells, where |y|² is tens and the step is a few hundredths. With 4,096 cells |y|² is in
the hundreds, so one picture moves the synapses along itself by tens of per cent: not a slow rule any more.
`experiments/relay_small_check.py` (256 made-up cells, variances falling as in the summary): with
rate × |y|² = 0.08 the circuit comes to its resting point (variance 1.0 along every direction above the floor,
the input's own under it, by 5,000 pictures); with rate × |y|² = 1 the strongest directions stay at 2.5 to 4
times the floor and never settle; with 4 they wander.
**Next** (`organic-relay2`, `experiments/relay_local_spectrum.py`): the same reading at full size, direction by
direction, at the papers' rate and at a tenth of it, with |y|² printed. If it confirms, the rate is stated as
what it is, a share by which one picture may move a synapse along itself (rate × |y|², the papers' regime:
a few hundredths), so that it means the same at any size; then the arms again on three seeds, developed on the
relay's own unlabelled pictures (seed 0's are coded and match the relay's average to 2e-7).
**A fault of mine, said:** I took "the papers' rate" as if a rate had no units. The first run's word-cell
numbers for the circuit (0.584) are a run at the wrong step and are not the circuit's result.

### 2026-11-25 01:14: the relay circuit read direction by direction; the soft rule in its authors' measure
**The relay circuit at full size** (relay_spectrum_r1e-3_s0.log, relay_spectrum_r1e-4_s0.log; seed 0; the batch
relay's own unlabelled pictures, read on 1,000 test pictures along the eigen-directions of the input). The
input's variance, in the circuit's units, along directions 1 / 3 / 10 / 30 / 100 / 183 / 300 / 1,000 / 3,000:
1,020 / 367 / 69 / 21 / 3.4 / 1.05 / 0.31 / 0.016 / 0.0003. The resting point brings the first six to 1 and
leaves the last three.

| the output's variance there | 1 | 3 | 10 | 30 | 100 | 183 | 300 | 1,000 | 3,000 | \|y\|² |
|---|---|---|---|---|---|---|---|---|---|---|
| resting point | 1 | 1 | 1 | 1 | 1 | 1 | 0.31 | 0.016 | 0.0003 | |
| rate 0.001, after 2,000 pictures | 1.15 | 1.05 | 1.32 | 1.12 | 1.18 | 0.90 | 0.35 | 0.023 | 0.0015 | 356 |
| rate 0.001, after 20,000 | 1.36 | 1.22 | 1.40 | 1.13 | 1.18 | 1.05 | 0.42 | 0.026 | 0.0015 | 383 |
| rate 0.0001, after 2,000 | 1.81 | 1.72 | 2.33 | 2.26 | 1.29 | 0.48 | 0.15 | 0.018 | 0.0084 | 358 |
| rate 0.0001, after 6,000 | 1.12 | 0.95 | 1.24 | 1.20 | 1.08 | 0.55 | 0.18 | 0.015 | 0.0035 | 279 |
| rate 0.0001, after 20,000 | 1.06 | 0.90 | 1.13 | 0.99 | 0.98 | 0.74 | 0.26 | 0.019 | 0.0014 | 306 |

As worked out: at the papers' rate one picture's step is 0.38 (rate × |y|²) and the circuit stops moving after
2,000 pictures with the strong directions 10–40% above the floor, wandering, and the weakest raised five times
by what leaks into them. At a tenth of the rate the step is 0.03 and the circuit goes on approaching its
resting point for all 20,000 pictures: the strong directions within 13% of the floor, the ones near the floor
still held down by synapses the circuit was born with (they fade at the rule's own slow pace), the weakest
still falling. **The rule comes to rest when its step is in the papers' regime; it is slow near the floor.**
**Decided.** The rule stays the papers', unchanged; the rate is 0.0001, said for what it is (a step of 0.03 a
picture at this size). I did not add a mechanism that scales the rate by the population's activity: that
would be mine. The arms run again on three seeds at this rate, developed on the batch relay's own unlabelled
pictures (`organic-relay3` → relay_local_r1e-4_s{0,1,2}.log): the batch relay, the resting point, developed on
the relay's 6,000 pictures, on 20,000, learning from nothing along the stream, and developed on 6,000 then
learning on. **Stated before:** developed on 20,000 within 0.01 of the resting point; on 6,000 a little under;
from nothing along the stream clearly under at the start (the first thousand pictures are coded by a circuit
far from rest) and under at the end; developed-then-learning-on between the two developed arms.
The first run's last arm, for the record (rate 0.001, learning from nothing along the stream): 0.587 at 10,000
pictures, 181 directions; a run at the wrong step, as its developed arm.

**The published soft rule, seed 0, on the code and in its authors' measure** (softhebb_probe_s0.log; 50,000
unlabelled pictures seen once).

| | 256 kinds, developed | 256, as born | 96, developed | 96, as born |
|---|---|---|---|---|
| two pictures' summaries alike | 0.150 | 0.293 | 0.216 | 0.298 |
| directions the summary uses | 27 | 8 | 14 | 8 |
| the same through the relay | 0.025, 577 | 0.045, 236 | 0.035, 361 | 0.048, 213 |
| a ridge on the whole map, 5,000 labelled pictures | | | **0.616** | **0.515** |

**The control passes: it is their rule.** In their measure in small the developed layer is ten points above the
layer as born (they report seven with ten times the labels and a trained classifier). My statement before the
run ("a few points, less than their seven") was too low. And the code itself is different in kind from
anything our hard rule gave: the summaries of two pictures are half as alike and use three times the
directions before any relay, and after the relay more than twice the directions. Noted against the paper's
words: after 50,000 pictures the kinds' weight lengths are at 1.0 for the first and 6.8 on average (4.3 with
96 kinds), not all at 1; and in the last batch one kind is the strongest at a third of all places.
The reading in our measure (the stream; word cells and ridge) is running (`organic-sh2`; the first queue
stopped there on a fault of mine in how the file was written).

### 2026-11-25 02:19: the published soft rule in our measure, seed 0: my expectation was wrong; the relay circuit at the right step, seed 0
**The soft rule on the stream** (stream_{sh,shr,sh96,shr96}10k_s0.log; 10,000 pictures; seed 0). Beside our
cortex on the same seed and stream (norm0: hard winner-take-all on decorrelated windows, 256 kinds).

| after 10,000 pictures | soft rule, 256 kinds | the same layer as born | soft rule, 96 kinds | as born, 96 | our cortex |
|---|---|---|---|---|---|
| word cells + relay | **0.689** | 0.549 | 0.662 | 0.544 | 0.613 |
| word cells, no relay | 0.579 | 0.411 | 0.590 | 0.412 | 0.502 |
| ridge + relay | 0.700 | 0.603 | 0.666 | 0.579 | 0.659 |
| ridge, no relay | 0.689 | 0.597 | 0.669 | 0.565 | 0.646 |
| word cells + relay after 1,000 pictures | 0.531 | 0.421 | 0.532 | 0.413 | 0.473 |
| a picture seen once, asked 20 later | 0.903 | 0.843 | 0.830 | 0.790 | 0.890 |

**I said before the run: under 0.02 between developed and as born, and both under our cortex. It is 0.14 between
them, and the developed layer is 0.076 above our cortex for the word cells and 0.041 for the ridge.** One seed;
seeds 1 and 2 are running (`organic-sh4`). What it already says, if they agree:
- "Filters developed without labels do no better than filters never developed" is a finding about **our hard
  rule**, as Journé et al. found for theirs. A soft competition in which the losers unlearn develops filters
  that are worth fourteen points to the word cells. The paper's sentence and section must change.
- At 10,000 pictures the word cells on this layer are where they were at 50,000 on ours (0.687), above the
  streaming discriminant with the relay (0.672) and one-pass backprop of the same shape (0.510; 0.604 with the
  relay), all on our cortex's code: to be compared again like for like, each on this code.
- The relay still matters on it (0.579 → 0.689 for the word cells) and hardly for the ridge (0.689 → 0.700),
  as before.
- The layer as born is worse than our never-developed filters (0.549 against about 0.64): with no
  decorrelation of the windows, random filters see mostly the windows' common brightness. The rule finds its
  way out of that by itself.
**What is not known yet, and the order:** (1) seeds; (2) which part of the rule does it, and above all whether
it survives without its one non-local step (the division by the largest change in the layer); (3) the rule in
our cortex's place (the eye's 64 × 64 pictures, decorrelated windows). Nothing is adopted before (2).

**The relay circuit at a step of 0.03, seed 0** (relay_local_r1e-4_s0.log; all arms on the batch relay's own
unlabelled pictures; 10,000 pictures of the stream).

| | two pictures alike | directions | pairs of cells together | word cells at 1,000 | at 10,000 | seen once |
|---|---|---|---|---|---|---|
| the batch relay | 0.035 | 350 | 0.024 | 0.473 | 0.613 | 0.890 |
| the circuit's resting point | 0.040 | 289 | 0.031 | 0.469 | 0.608 | 0.883 |
| developed on the relay's 6,000 pictures, held still | 0.045 | 236 | 0.041 | 0.470 | 0.600 | 0.883 |
| developed on 20,000, held still | 0.040 | 282 | 0.031 | 0.468 | 0.601 | 0.880 |
| from nothing, learning along the stream | 0.040 | 285 | 0.030 | 0.441 | 0.603 | 0.890 |
| developed on 6,000, then learning on | 0.039 | 302 | 0.028 | 0.476 | **0.613** | 0.887 |

At the right step the circuit does the relay's work: every arm is within 0.013 of the batch relay, and the arm
a brain would have (developed before the lessons, never held still) equals it on this seed. Against what I
stated: developed on 20,000 is within 0.01 of the resting point (yes); from nothing it is under at the start
(0.441 against 0.473 at 1,000) and 0.010 under at the end (yes, barely); developed-then-learning-on is not
between the developed arms but above both. **The word cells are not hurt by a code that keeps moving slowly
under them.** Seeds 1 and 2 are running.

**The reward lives at 85,000 moments:** pages above blind answering 0.31 / 0.23 / 0.31 (after 30,000 / 15,000 /
30,000 moments there; the plateau lives after as long: 0.33 / 0.28 / 0.35). First words 0.45 / 0.46 / 0.46.
Nothing new.

### 2026-11-25 02:23: which part of the soft rule does the work: the check and the probe
Three arms on seed 0, 256 kinds, each the published layer with one part taken out and nothing tuned
(`DISSECT=1` in experiments/softhebb_probe.py; `organic-sh5`, behind the seeds):
- **hard**: only the strongest kind learns, by 1 (the authors' own hard baseline in their pipeline). If it is
  near the layer as born, as they report, the soft layer's gain is not the pipeline's.
- **no unlearning**: the soft competition, the losers learning with the winner's sign. Is it the softness or
  the unlearning?
- **no layer-wide division**: the one step no synapse could take. Every change of a batch is divided by the
  largest change in the layer, which is the same as one rate shared by all synapses that moves with time. In
  this arm it is held at its median over the published run. If the layer develops as well, the division was
  only a rate and the rule is local as it stands; if the weights run away or the code is worse, the moving
  rate is doing work and needs a counterpart in biology (a broadcast gain on plasticity) before anything is
  adopted. Not tuned: one value, from the published run itself.
**Stated before:** hard near as born; no unlearning clearly worse than published (kinds pile onto the same
windows); the constant factor: I do not know. The weights are born long (25) and the first changes are a
hundred times the later ones, so a constant may be too large at the start; a smoke test showed the factor
between 9e-7 and 1e-4 within the first 1,500 pictures.

### 2026-11-25 03:27: the soft rule on seed 1; the relay circuit on seed 1; the references for the soft layer
**The published soft rule, seed 1** (softhebb_probe_s1.log, stream_{sh,shr,sh96,shr96}10k_s1.log; 10,000
pictures of the stream; seed 0 beside it).

| | word cells + relay | word cells | ridge + relay | ridge | seen once |
|---|---|---|---|---|---|
| 256 kinds developed, seed 0 / seed 1 | 0.689 / 0.684 | 0.579 / 0.591 | 0.700 / 0.700 | 0.689 / 0.697 | 0.903 / 0.890 |
| the same layer as born | 0.549 / 0.546 | 0.411 / 0.412 | 0.603 / 0.607 | 0.597 / 0.597 | 0.843 / 0.817 |
| 96 kinds developed | 0.662 / 0.655 | 0.590 / 0.597 | 0.666 / 0.664 | 0.669 / 0.662 | 0.830 / 0.843 |
| 96 kinds as born | 0.544 / 0.537 | 0.412 / 0.414 | 0.579 / 0.567 | 0.565 / 0.557 | 0.790 / 0.727 |

Their measure in small on seed 1 (a ridge on the whole map, 96 kinds, 5,000 pictures): 0.613 developed against
0.515 as born (seed 0: 0.616 / 0.515). The code: two summaries alike 0.151 developed against 0.289 as born,
directions 27 against 8, through the relay 576 against 240. The weights after 50,000 pictures are 1.00 / 6.92 /
14.03 long (least, mean, most): as on seed 0, most kinds have not come to length 1. Seed 1 says what seed 0
said, to the second decimal. Seed 2 is in its streams.

**The relay circuit at a step of 0.03, seed 1** (relay_local_r1e-4_s1.log; word cells at 10,000 pictures; seed 0
beside it): the batch relay 0.613 / 0.616; the circuit's resting point 0.608 / 0.601; developed on the relay's
6,000 pictures and held 0.600 / 0.590; developed on 20,000 and held 0.601 / 0.598; from nothing along the
stream 0.603 / 0.606; developed on 6,000 and then learning on 0.613 / 0.608. On seed 1 the arm a brain would
have is 0.008 under the batch relay, not equal to it; every arm is within 0.026. Seed 2 so far: batch 0.631,
resting point 0.618, developed on 6,000 and held 0.615. The reading waits for seed 2.

**The reward lives at 90,000 moments** (seed 0 at 85,000): pages above blind answering 0.31 / 0.27 / 0.33, first
words 0.45 / 0.47 / 0.46. Nothing new.

**The references for the soft layer** (written now, so that they are ready when seed 2 is in; `organic-softbase1`,
out/tmp/soft_baselines_queue.sh, behind the probes that are running):
- `experiments/bench_soft_codes.py`: the layers the probe kept code the whole CIFAR-10 stream (50,000 pictures,
  the 10,000 test pictures), because the paper's headline is read there and the probe kept 10,000 only. Nothing
  is developed again.
- `experiments/bench_backprop_soft.py`: backprop of the soft layer's shape, as `bench_backprop.py` is of our
  cortex's: the same standardised colours, 5 × 5 windows, 256 filters, the same response, the same two averages,
  unit length, a linear readout; Adam, one pass. Filters born random (unit length) or the soft rule's, frozen or
  not; with and without the fixed relay. Backprop is given the response's power as a choice (0.7, the layer's
  own, or 1, the usual rectifier), and rate × batch × power are tuned on the first 10,000 pictures of seed 0 as
  the first reference was. **Checked before any run:** its way in with the developed filters gives the probe's
  own codes (largest difference 6e-5 on 200 pictures, which is the codes' half precision); its way back against
  small changes in double precision agrees to six decimals at power 1 and within 0.5% at power 0.7 (where the
  slope at zero is infinite and is taken at no less than 0.001 above zero). The way back through the relay is
  checked as the queue's first step (backprop_soft_check.log).
- Then, for each seed on the whole stream: word cells, ridge and streaming LDA on the developed layer's code,
  with and without the relay; backprop at its best settings; and the same readouts on the layer as born.
**What these can change in the paper.** If the three seeds agree, the sentence "random filters do as well as
the filters we developed" becomes a statement about our hard rule, and the comparison with backprop has to be
made on the better layer. I do not know which way that comparison goes: the soft layer gives the word cells
0.07 more than our cortex does, but backprop of the soft layer's shape may gain as much or more from the same
way in (raw colours and a softer response in place of our decorrelated windows).

### 2026-11-25 04:11: three seeds: the soft rule develops filters that help; the relay circuit does the relay's work
**The published soft rule, three seeds** (softhebb_probe_s{0,1,2}.log, stream_{sh,shr,sh96,shr96}10k_s{0,1,2}.log;
10,000 pictures of the stream; mean ± spread over seeds; our cortex is the norm0 code of the same seeds).

| | word cells + relay | word cells | ridge + relay | ridge |
|---|---|---|---|---|
| soft rule, 256 kinds developed | **0.689 ± 0.005** (0.689 / 0.684 / 0.693) | 0.591 ± 0.013 | 0.700 ± 0.001 | 0.693 ± 0.004 |
| the same layer as born | 0.548 ± 0.002 (0.549 / 0.546 / 0.549) | 0.419 ± 0.013 | 0.605 ± 0.002 | 0.598 ± 0.001 |
| soft rule, 96 kinds developed | 0.659 ± 0.004 | 0.598 ± 0.009 | 0.667 ± 0.003 | 0.668 ± 0.006 |
| 96 kinds as born | 0.539 ± 0.004 | 0.421 ± 0.013 | 0.570 ± 0.008 | 0.561 ± 0.004 |
| our cortex (hard rule, decorrelated windows) | 0.620 ± 0.010 | 0.516 ± 0.012 | 0.664 ± 0.007 | 0.648 ± 0.006 |

Their measure in small (a ridge on the whole map, 96 kinds, 5,000 pictures): 0.616 / 0.613 / 0.613 developed
against 0.515 / 0.515 / 0.521 as born.
- **Development by the soft rule is worth 0.14 to the word cells and 0.10 to ridge, on every seed.** "Developed
  filters do no better than random" is a finding about our hard rule, not about Hebbian development. My stated
  expectation (under 0.02 in our measure) was wrong on all three.
- The soft layer is 0.07 above our cortex for the word cells and 0.04 for ridge, with raw standardised colours
  in and no decorrelation of the windows. With 96 kinds it is still 0.04 above our 256.
- The relay still earns its place on the better layer for the word cells (0.591 → 0.689) and hardly matters to
  ridge (0.693 → 0.700).
- Not known yet: the whole stream, and backprop of this layer's shape (`organic-softbase1`).
**Decision:** nothing is adopted before the dissection says which part does the work and whether the layer-wide
division is needed. The paper says what is measured: the abstract and the section (now "Our Hebbian development
did nothing for the learner") carry the three seeds; the headline comparison stays on our cortex until the
like-for-like numbers on the soft layer are in. Draft 8 sent to Kris.

**The dissection, first arm (seed 0, softhebb_dissect_s0.log):** with the competition made hard (only the
strongest kind learns), two kinds' weights are alike 0.402 on average and 916 pairs are above 0.9 (published
soft rule: 0.09 and 2–4 pairs); the summary uses 7 directions (27), 144 through the relay (577). All weights
come to length 1 within 10,000 pictures. The hard rule in their pipeline fails the way ours failed in our
pipeline (658 near-copy pairs among our developed filters): kinds pile onto the same windows. The streams and
the other two arms are running.

**The relay circuit at a step of 0.03, three seeds** (relay_local_r1e-4_s{0,1,2}.log; word cells).

| | at 1,000 pictures | at 10,000 | seen once, 20 later |
|---|---|---|---|
| the batch relay | 0.473 / 0.463 / 0.508 | 0.613 / 0.616 / 0.631 (0.620 ± 0.010) | 0.890 / 0.860 / 0.797 |
| the circuit's resting point | 0.469 / 0.464 / 0.505 | 0.608 / 0.601 / 0.618 (0.609 ± 0.009) | 0.883 / 0.860 / 0.780 |
| developed on the relay's 6,000 pictures, held | 0.470 / 0.457 / 0.498 | 0.600 / 0.590 / 0.615 (0.602 ± 0.013) | 0.883 / 0.853 / 0.777 |
| developed on 20,000, held | 0.468 / 0.465 / 0.503 | 0.601 / 0.598 / 0.622 (0.607 ± 0.013) | 0.880 / 0.853 / 0.783 |
| from nothing, learning along the stream | 0.441 / 0.443 / 0.476 | 0.603 / 0.606 / 0.616 (0.608 ± 0.007) | 0.890 / 0.837 / 0.783 |
| developed on 6,000, then learning on | 0.476 / 0.459 / 0.506 | 0.613 / 0.608 / 0.621 (0.614 ± 0.007) | 0.887 / 0.853 / 0.770 |

- Every arm of the circuit is under the batch relay on every seed but one (seed 0, developed then learning on:
  equal). The arm a brain would have is 0.000 / 0.008 / 0.010 under: 0.006 on average, inside the spread
  between seeds (0.010) but always on the same side. The resting point itself is 0.011 under, so most of what
  is lost is the resting point's (it leaves 3,900 directions alone that the batch relay also flattens), not the
  learning's.
- From nothing, the circuit costs 0.02–0.03 at 1,000 pictures and 0.012 at 10,000: a relay can be learned along
  the lessons, but one that developed before them is better early. That is the order a brain has.
- A picture seen once is named 20 later as often (0.84 against 0.85 on average; 0.027 under on seed 2).
**Decision (rule 8: biology decides, and the score is reported).** The circuit is the relay's biological form:
interneurons, a local rule, no eigendecomposition, no constant set by hand. It costs 0.006 ± 0.005 on the
benchmark. It is taken as the relay for the next lives **if a life-scale test shows it does no harm there**,
which is not known: in a life the store's keys and the word cells' inputs are in the relay's code and that code
would keep moving for 100,000 moments, not 10,000. The work, in order: the circuit in `organic/cortex2.py`
behind a switch that leaves today's lives untouched (the digest must stay c52819a8c3a93a7b); a probe on a grown
learner's level (as the gaze probes); then lives. The paper has the three seeds in "The relay, learned locally:
two attempts" with three cautions (a fifth of the stream; the settled activity by a matrix solve, not by running
the dynamics; the rate lowered tenfold and why).

### 2026-11-25 04:20: the relay circuit in the cortex's code, behind nothing that changes today's lives
- **`organic.cortex2.RelayCircuit`**: the circuit of experiments/relay_local_probe.py as a class that stands
  where `Relay` stands (called with a summary, returns the code at unit length). It learns from the views it
  carries, once every 50 views, as in the probe; its rate is the probe's (1e-4, for 4,096 cells: the rate has
  units, and the docstring says so). No new mechanism.
- **A relay that learns does not learn from a test.** One hook in `organic/speech.py` (where the look fetches
  the relay): if the relay has a `plastic` flag it is set to the brain's own `learning` flag, the one that
  already stops the eye's adaptation during a test. The batch relay has no such flag, so nothing changes for
  it. This follows the code's existing convention (an instrument does not change what it measures); a brain's
  interneurons would not know a test from a lesson, and the views of a test carry no names, so either choice
  is defensible. I chose the one that keeps measures clean.
- **`experiments/make_cortex2_circuit.py`**: a life's cortex with the circuit in the batch relay's place,
  developed before any lesson on the very 6,000 pictures of the lived side the batch relay was settled on (the
  same draw), then saved as data/visual_cortex2_circuit.pkl (git-ignored). A life takes it with
  `CORTEX=data/visual_cortex2_circuit.pkl`; nothing else changes. Running now (`organic-mkcircuit1`).
- **The default path is unchanged, checked side by side:** the committed code and the edited code give the same
  digest of 150 moments (2baf9589ac5900bc) when run at the same time with the same data.
- **What the check showed about itself.** The digest written down on 2026-11-24 (c52819a8c3a93a7b) is no longer
  what either code gives. The likely reason, not verified: the world's files (data/world/text_qa.jsonl and
  curriculum.jsonl, last written tonight) grow while the daemons run, and a world is read as it is when a life
  starts. So (1) a digest is only good against another run at the same time: the check from now on is the
  committed code (`git archive HEAD organic` into out/tmp/, with data/ linked beside it) against the working
  code; (2) **each generation of lives starts in a slightly larger world than the last** (the plateau lives,
  the reward lives, the ramp lives at 09:00). The comparisons between generations in JUDGING.md carry that
  caution; how much the world grew between them is not measured yet. A frozen copy exists for controlled lives
  (`WORLD_DIR`, data/world_ctl) and was not used for these. Put to Kris in LOOP.md.
- **Not done:** the life-scale test. Three lives fill the memory until the ramp lives end; the circuit's first
  life-scale reading waits for a slot (a probe on a grown learner's level, as the gaze probes, needs 5 GB).

### 2026-11-25 05:07: the dissection of the soft rule (seed 0); its organic check part by part; the circuit for a life
**The dissection** (softhebb_dissect_s0.log, stream_{shh,shp}10k_s0.log; 256 kinds, 50,000 unlabelled pictures,
one part taken out at a time, nothing tuned; 10,000 pictures of the stream).

| | near-copy pairs of kinds (of 32,640) | directions, summary / through relay | word cells + relay | ridge + relay |
|---|---|---|---|---|
| published (soft, losers unlearn) | 2 | 27 / 577 | **0.689** | 0.700 |
| the layer as born | – | 8 / 236 | 0.549 | 0.603 |
| hard: only the strongest kind learns | 916 | 7 / 144 | 0.512 | 0.577 |
| soft, no unlearning (losers learn with the winner's sign) | 19,031 | 6 / 81 | 0.444 | 0.508 |
| no layer-wide division (factor held at its median, 0.00086) | the weights ran away | | | |

Against what I stated: hard near as born (it is under: 0.512 against 0.549); no unlearning clearly worse than
published (yes, and worse than hard); the constant factor: I did not know, and it diverged.
- **The unlearning does the work.** Take it away and development is worse than no development: the kinds pile
  onto the same windows (916 near copies when hard, 19,031 of 32,640 pairs when soft without unlearning). This
  is the failure our own hard rule had (658 near-copy pairs), and our conscience term did not prevent it.
  Softness alone does not help; softness is what gives the losers something to unlearn by.
- **The division by the largest change in the layer is not only a rate.** Held at its median the weights
  diverge. But that test is blunt: the factor is 1e-5 in the first 100 batches and 1.3e-3 in the last, so the
  median is eighty times too large at the start (as I wrote beforehand it might be). What the test shows is
  that the published rule needs a step that follows the size of the changes, not that the step has to be
  shared by the layer.
**The rule's parts against the organic philosophy** (what a cell could do; one seed, so this guides the next
probe and adopts nothing).
| part | in a brain | verdict |
|---|---|---|
| each colour standardised by running averages | adaptation in the retina | local |
| a soft competition among the kinds at a place | lateral inhibition, divisive normalisation | local, canonical |
| the winner strengthens, active losers weaken | plasticity whose sign depends on how strongly the cell fired (weak firing depresses, strong firing potentiates: Bienenstock, Cooper & Munro 1982; Artola, Bröcher & Singer 1990) | local; **to be read in the papers, cited from memory here** |
| the decay in proportion to the cell's own response | Oja's term, synaptic scaling | local |
| a rate that falls as the cell's weights near length 1 | a cell knows its own total synaptic weight | local to the cell |
| every change divided by the largest change in the layer | no cell has this number | **not local** |
| one filter for all places | none (ours shares them too) | a shortcut, as in our cortex |
**The next arms** (`organic-sh6`, out/tmp/softhebb_dissect2_queue.sh → softhebb_dissect2_s0.log,
stream_{sho,she}10k_s0.log), both without tuning:
- **own**: each kind divides by the largest change among its own synapses. A quantity one cell has, in the
  layer-wide one's place; the largest change of any synapse of a cell is then its rate, as in the published
  rule it is for the one cell with the largest change.
- **early**: the factor held at its early value (the median of the first 100 batches, about 1e-5), where a
  constant is safe.
**Stated before:** own: I do not know. Every kind then moves at its full rate where in the published rule most
move far slower than the fastest, so it may be too fast; my guess is within 0.03 of the published 0.689.
early: stable, and too slow to finish in 50,000 pictures; between as born and developed (0.60–0.65).
If own holds, the rule is local as a cell could run it and goes to its test in our cortex's place.

**The relay circuit for a life** (out/tmp/make_circuit.log): developed on the 6,000 pictures of the lived side
the batch relay was settled on (401 s); the average it keeps equals the batch relay's (6.5e-8). On 500 further
pictures: two views alike 0.221 with no relay, 0.031 through the batch relay, 0.040 through the circuit;
directions used 13 / 271 / 208. The same picture as on the benchmark's developed arm (350 against 236):
the circuit after 6,000 pictures has not flattened as many directions as the batch relay; on the benchmark it
closed most of that while learning on. Saved as data/visual_cortex2_circuit.pkl; waits for a life.

**The reward lives at 95,000 moments.** Seeds 0 and 2 have left pages for preschool (seed 1 is still in
pages: 0.29 above blind answering). In preschool: 0.04 / 0.01; pages now 0.23 / 0.18 and first words 0.41 /
0.37, both under where they were at 90,000 (pages 0.31 / 0.33, first words 0.45 / 0.46). Earlier stages give way
when a new one starts, as in the plateau lives.

### 2026-11-25 05:09: what the sources say about the soft rule's unlearning (read tonight, not recalled)
- **Its authors do not ground it in biology.** Journé et al. (arXiv 2209.11883, section 3, read in the ar5iv
  rendering as far as the start of section 4): they "introduce a new, simple form of anti-Hebbian plasticity
  for soft WTA networks, that simply negates SoftHebb's weight update ... in all neurons except the maximally
  activated one", and give earlier machine-learning work as the reason (Krotov & Hopfield 2019; Grinberg et
  al. 2019). The biology they cite is for the competition (Douglas et al. 1989; Douglas & Martin 2004), not
  for the unlearning. The rate that falls as a kind's weights near length 1 is theirs too, given for
  robustness and speed. **The division by the largest change in the layer is not in the text that was read**
  (it is in their code); the appendix was not read word for word.
- **Bienenstock, Cooper & Munro (1982)**, *Journal of Neuroscience* 2(1), 32–48, doi
  10.1523/JNEUROSCI.02-01-00032.1982 (reference and statement read on the encyclopedia page, not in the paper):
  a cell in a high-activity state potentiates its active synapses and in a lower-activity state depresses
  them, and the threshold between the two slides with the cell's own average activity.
- **Artola, Bröcher & Singer (1990)** could not be opened tonight (the record's page did not load). It stays
  cited from memory and unverified, and goes into no document for readers until it is read.
- **What follows for the organic check.** "Active losers weaken" has a biological form, but not the published
  one. In the published rule a kind's sign depends on whether it is the strongest at that place: a fact about
  the others. In the biological form the sign depends on the cell's own activity after the competition
  against its own sliding threshold: a fact the cell has. With a sharp competition the two agree (the winner
  is high, the rest low). **A third arm is therefore owed after own/early: the sign by the cell's own activity
  against its own running threshold** (the form in Bienenstock et al., to be taken from the paper itself, not
  designed here). If it develops the layer as the published rule does, every part of the rule is something a
  cell could do.

### 2026-11-25 06:03: the layer-wide division cannot simply be made a cell's own; what the BCM papers give
**The dissection's second step, seed 0** (softhebb_dissect2_s0.log, stream_{sho,she}10k_s0.log; all rows seed 0).

| | weight lengths (least / mean / most) | near-copy pairs | directions, summary / relay | word cells + relay | ridge + relay |
|---|---|---|---|---|---|
| published (division by the largest change in the layer) | 1.00 / 6.76 / 12.19 | 2 | 27 / 577 | **0.689** | 0.700 |
| the layer as born | 25 | – | 8 / 236 | 0.549 | 0.603 |
| own: each kind divides by its own largest change | 1.00 / 21,520 / 90,157 | 31,376 | 6 / 29 | 0.222 | 0.352 |
| early: the factor held at 1.06e-5 | 2.09 / 8.65 / 15.37 | 0 | 9 / 296 | 0.561 | 0.605 |
| the factor held at its median (0.00086) | ran away | | | | |

Against what I stated: own "within 0.03 of 0.689, but I do not know": wrong, it destroys the layer. early
"stable and too slow, 0.60–0.65": stable and slower than that (0.561, hardly above the layer as born).
- **Why own fails** (my reading, not tested further): at a place most kinds are losers with a share near zero,
  so their changes are tiny. Dividing each kind's changes by its own largest makes every kind move at full
  rate whatever it had to learn; the difference in size between the winner's change and the losers' is the
  rule's information, and a division made cell by cell erases it.
- **So the published layer is not local as it stands, and the two obvious local stand-ins do not work.** The
  step has to follow the size of the changes (which falls a hundredfold as the weights shorten from 25 towards
  1) and has to be the same for all kinds. This is not in the paper's text as far as it was read; it is in the
  code. If the dissection holds on seeds 1 and 2 (`organic-sh7`, all five arms, about 3.5 hours) the paper
  should say so in one sentence.
- **No third stand-in of mine.** A step shared by the layer that follows the changes' size could be imagined
  (a broadcast signal), and I could design one; that would be hand-design. The question goes to biology instead.
**What the BCM papers give** (read in the paper: Blais, Intrator, Shouval & Cooper 1998, *Neural Computation* 10,
1797–1813; the 1982 and 1994 papers could not be opened tonight, the server asks for a browser check).
- Their words for the family: modification functions "characterized by a negative region for small
  postsynaptic depolarization, a positive region for large postsynaptic depolarization, and a threshold that
  moves and switches between the Hebbian and anti-Hebbian regions."
- The quadratic form (from Intrator & Cooper 1992, as given in their equations 3.11–3.12): with c the cell's
  rectified activity, the change of a synapse is c (c − θ) σ′ times its input, θ = E[c²], the averages kept as
  running averages with a time constant. "Unlike the measures [kurtosis, skewness], the QBCM rule does not
  require any additional stabilization."
- They study one cell on purpose ("we eliminate possible network-lateral interaction effects"); many cells need
  lateral inhibition, which that paper does not give. The network form is in Intrator & Cooper 1992 (not opened).
- **What this means for us.** The rule that biology has for "active losers weaken" carries its own stability
  (the sliding threshold) and needs neither weights born long, nor a rate tied to their length, nor a
  division by anything shared. That is the candidate: cells with the quadratic BCM rule and lateral
  inhibition, in the soft layer's pipeline (same way in, same response and averages out), so that only the
  rule differs. **Not built tonight:** the network form with inhibition has to be read first (Intrator &
  Cooper 1992; Castellani et al. 1999), and its constants (the threshold's time constant, the inhibition's
  strength, the rate) taken from there. Building from the one-cell paper plus my own inhibition would be a
  design of mine.
**Backprop of the soft layer's shape, first numbers** (backprop_soft_tune_s0.log; seed 0, first 10,000 pictures of
the whole stream, 1,000 test pictures; not yet like for like with the table above, which has batch 1 and 2,000):
without the relay the best of 12 settings is 0.477 (the usual rectifier, rate 0.001, 8 pictures a step); the
layer's own power 0.7 gives at most 0.446. The way back through the relay is exact at power 1 (six decimals;
run tonight as `organic-bpcheck2`) and within 3% at power 0.7 but for one tiny weight (the guard at zero). The
relay arms and the whole stream are running.

### 2026-11-25 06:07: the BCM network form, read in the paper
Intrator & Cooper (1992), *Neural Networks* 5, 3–17 (the authors' copy, read tonight; equation numbers theirs).
- **One cell** (their 4.1–4.2): activity c = σ(x·m), σ a smooth sigmoid; threshold θ = E[c²] (in the 1982
  form it was a power of the average activity; they give the difference: "The original BCM form requires that
  a history of activity ... be stored and then via a non-linear process produce the modification threshold.
  The present form ... requires that the non-linear process occur first"; "Either form seems consistent with
  presently available experimental results"); change of the synapses: μ φ(c, θ) σ′ x with φ(c, θ) = c(c − θ)
  (equation 5). The threshold "will always move itself to a position such that the distribution will never be
  concentrated at only one of its sides": that is the rule's own stability. The rate "has to decay in time".
- **Many cells, inhibition fed forward** (4.3): c̃_k = σ(c_k − η Σ_{l≠k} c_l), θ̃_k = E[c̃_k²], and
  ṁ_k = μ { E[φ(c̃_k, θ̃_k) σ′(c̃_k) x] − η Σ_{j≠k} E[φ(c̃_j, θ̃_j) σ′(c̃_j) x] } (equation 11).
- **Many cells, lateral inhibition** (2.3, 4.5; Scofield & Cooper 1985, Cooper & Scofield 1988): c = M d + L c,
  that is c = (I − L)⁻¹ M d; the fed-forward form is its first-order approximation and "generates the same
  synaptic modification equations ... within a scaling factor" in the mean-field approximation.
- **What the paper does not give:** numbers. No strength of inhibition, no rate, no time constant for the
  threshold's average, no particular sigmoid.
**The organic check for a BCM layer, as far as tonight's reading goes.**
- The rule on a cell's own inhibited activity (the first term of equation 11) is local: the cell's activity,
  its own running average, its input.
- **The second term of equation 11 is not obviously local**: a cell's synapses change by the *modification
  signals* of the other cells (their φ σ′), carried with the inhibition's weight. It comes from descending one
  objective for the whole network. Whether the lateral network of Cooper & Scofield has it has to be read
  there (1988, *PNAS*; not opened). Two arms follow from the reading, not from me: with the term (the
  objective's rule) and without (each cell by itself).
- **The constants have to come from a source** (Law & Cooper 1994 or the 2004 book's simulations, or the
  authors' published simulator and its defaults), read, not chosen by me. If none can be opened, the arm is
  run at the values of whatever published simulation can be read and that is said; no search over them.
- The way in and out stays the soft layer's (standardised colours, 5 × 5 windows, the same response and
  averages), so that only the rule differs from the published soft rule and from the layer as born.
**Stated before anything is built:** I do not know whether BCM cells with inhibition develop 256 different
filters on raw standardised windows; the natural-image work reads oriented fields from whitened or
centre-surround input, one cell at a time. If the first reading shows near copies (the hard rule's failure),
the inhibition is not doing the unlearning's work and the arm is reported as it is.

### 2026-11-25 07:30: BCM's numbers found in its authors' simulator; the first arm, and what I expect of it
**Where the numbers are.** The papers read so far give none (Intrator & Cooper 1992; Blais et al. 1998; and,
opened this morning, Blais, Intrator, Shouval & Cooper 1997, *NIPS* 10, 423–429, "Receptive Field Formation in
Natural Scene Environments: Comparison of Single Cell Learning Rules": the same rules, 13 × 13 round patches
from 12 natural images after a centre-surround filter or whitening, and no rate or time constant). They are
in the authors' simulator (B. Blais, *Plasticity*, a public repository; `plasticity/train.pyx`,
`plasticity/utils.py` and `run_sim.py` read in the source this morning, not run):
- **The rule in code:** `phi = eta*y*(y-th)`; `w += phi*x`; then `th += (y*y-th)/tau`. The derivative of the
  sigmoid is off by default. Weight decay is zero by default: the rule has no other stabiliser.
- **Its defaults:** `eta = 8e-6`, `tau = 1000`, weights born uniform in [−0.05, 0.05], thresholds born uniform
  in [0.01, 0.02], the sigmoid `tanh(u)` below zero and `50 tanh(u/50)` above, 500 × 500 presentations, one
  cell.
- **Between cells:** nothing by default. Two lateral forms exist. One takes a matrix that the user supplies
  (no default). One is a uniform strength that learns (`y_i = σ(σ(w_i·x) + L_i ȳ)`, `L_i += eta*(−phi_i ȳ − L_i)`
  with ȳ the cells' mean activity); `phi` already carries `eta`, so at the defaults that strength sits near
  `eta` times a product of activities, about 1e-5: no interaction to speak of.
- A search result names a table of a later paper of the group with a rate of 1e-6, a first threshold of 0.7
  and a memory constant of 300–1000; the page asks for a browser check and was **not opened**, so those
  numbers are not used.
- **Not opened:** Udeigwe, Munro & Ermentrout 2017 (*J. Math. Neurosci.*; when the threshold's time scale keeps
  the rule stable): the publisher redirects to a login. Law & Cooper 1994 and Cooper & Scofield 1988 as before.

**So the inhibition between BCM cells still has no published number that I can read**, and equation 11's
strength η stays unknown. What can be built with nothing of mine in the rule is the simulator's default: **a
layer of BCM cells that do not interact**, which differ only by how they were born.

**Organic check.** Local in every part: a cell's activity, its own running average of its squared activity,
its input. No normalisation, no step shared by the layer, no winner chosen by anyone. The biology is among the
best supported we have (the sliding threshold: Kirkwood, Rioult & Bear 1996 is the usual citation; **not
opened by me**, so it is not cited for readers yet). What is ours is the input (the soft layer's standardised
5 × 5 colour windows where theirs is a 13 × 13 centre-surround patch); the 1997 paper says of this rule that
it "produce[s] oriented RFs even when the data is not whitened". The rate's units: both inputs have unit
variance at each point and the cell's own threshold sets the scale of its activity, so the rate is taken as
it stands; whether 250,000 presentations are enough on our input is read from how far the weights still turn.

**Stated before it is run** (`experiments/bcm_probe.py`, seed 0): the cells will be stable (lengths bounded,
no run-away) because that is what the rule's threshold is for. Shown the same windows with nothing between
them, most cells will end as copies of a few filters: **I expect fewer than 40 different filters among 256**
(grouping at 0.9) and, in the stream, word cells + relay **at or under the layer as born (0.549), between 0.45
and 0.55**, the hard rule's kind of failure. If so, the reading says what inhibition would have to do and
that its strength is the missing number. If instead the cells stay different on their own, that is news and
the arm goes to three seeds.

### 2026-11-25 07:40: independent BCM cells, seed 0: stable, slow, and most of them the same two filters
`experiments/bcm_probe.py` (the single window checked against the soft layer's: equal). Logs:
`out/bench/bcm_develop_s0.log`, `bcm_develop_2500000_s0.log`.
- **At the simulator's 250,000 presentations the layer has hardly begun.** Weight lengths 0.202 / 0.289 /
  0.725 (least, mean, most; born near 0.25), one cell of 256 longer than twice its birth, 256 different
  filters, and the turning between readings still growing (0.043 since 100,000). The simulator's number is for
  one cell on its own input; on ours it is not enough, so the same run was read on to 2,500,000 (nothing else
  changed; said in the file).
- **At 2,500,000 presentations:** lengths 0.218 / 1.867 / 8.935, thresholds up to 13.5, largest activity 42.7
  (the sigmoid's top is 50): **stable, as I said**. 90 cells have developed; the others still sit near birth.
  Near copies: 43 pairs above 0.9 at 500,000, 900 at 1,000,000, **2,034 at 2,500,000; 134 different filters of
  256 and falling**; the weights still turn (0.186 since 1,000,000).
- **What the developed cells are** (`docs/img/bcm_filters_2500000_s0.png`, sorted by length): of the 90 developed cells 55 are one
  colour-opponent blob (red and blue against green in the middle of the window), 24 its opposite (green
  against red and blue), **two are an oriented grey bar**, and the other nine fall in six small groups
  (grouping at 0.9, signed). So the rule does find what the
  retina's cells find in colour, and nearly every cell finds the same thing.
- **Against what I said:** the direction is as stated (copies of a few filters; fewer than 40 different ones
  is where it is heading, not yet where it is: 134 at 2,500,000, with the developed 90 in nine groups, 79 of them in two).
  The stream reading is owed (`organic-bcm3`, behind the dissection: the layer at 250,000, 2,500,000 and
  10,000,000 presentations and as born); `organic-bcm4` reads the development on to 10,000,000.
- **What it says about the missing part:** with nothing between the cells, what decides a cell's filter is the
  input's strongest non-Gaussian direction, the same for all. Inhibition between the cells (or the soft rule's
  unlearning by the losers, which is inhibition's effect written into the rule) is what has to make them
  different, and its strength is the number no source I could open gives. Two honest ways on, neither a
  constant of mine: (a) an inhibition whose strength is learned by a published local rule (the anti-Hebbian
  lateral weights of Földiák 1990, and of the similarity-matching circuits already read for the relay:
  Pehlevan & Chklovskii), with BCM on the feed-forward synapses; (b) the centre-surround or decorrelated input
  the BCM work used, which removes the direction all cells now share. Each needs its reading first (Földiák
  1990 has **not been opened**). Nothing built until then.

### 2026-11-25 07:20: an inhibition that learns its own strength, read in the paper (Földiák 1990)
Földiák (1990), "Forming sparse representations by local anti-Hebbian learning", *Biological Cybernetics* 64,
165–170 (a scanned copy with a text layer, read this morning; symbols as printed, where the scan allows).
- **The network:** n units over m inputs; feed-forward weights q, feedback weights w between the units,
  a threshold t for each unit. The output settles by dy*/dt = f(Σ_j q_ij x_j + Σ_j w_ij y*_j − t_i) − y*_i with
  f(u) = 1 / (1 + exp(−λu)), then is rounded to 0 or 1. Feed-forward weights born random (uniform on [0, 1],
  unit length), feedback weights born at 0.
- **Three rules, each with terms of the two cells a connection joins only** ("all the information necessary
  for the modification is available locally at the site of the connection"):
  anti-Hebbian between units Δw_ij = −α (y_i y_j − p²), kept at or under zero and zero for i = j;
  Hebbian into a unit Δq_ij = β y_i (x_j − q_ij); threshold Δt_i = γ (y_i − p).
- **Its numbers:** lines on an 8 × 8 grid, 16 units: α = 0.1, β = γ = 0.02, λ = 10, p = 1/8, thresholds settled
  first (100 cycles at γ = 0.1 with α = β = 0); letters: α = 0.01, β = 0.001, γ = 0.01, λ = 10, p = 0.1, 8,000
  presentations.
- **For us:** the strength of inhibition is not a number here, it is learned (two units that fire together
  more than chance come to inhibit each other), which is what the BCM layer lacks. What is set by hand is p,
  the share of presentations a unit should fire at; the units are binary and the inputs are made-up patterns.
- **What follows, and what does not.** Putting BCM's feed-forward rule under Földiák's feedback rule would be
  a combination of mine: not built. The published line that carries this network to natural images is, as I
  remember it and **have not opened**, Falconbridge, Stamps & Badcock (2006, *Neural Computation*) and
  Zylberberg, Murphy & DeWeese (2011, *PLoS Computational Biology*; open access): complete layers with these
  three local rules and their own constants, on whitened image patches. **Next: open the 2011 paper, read its
  rules and numbers, write the organic check; if it stands, that layer, unchanged, is the next arm in the soft
  layer's place** (its own input as one arm, the soft layer's windows as the other).

### 2026-11-25 08:31: BCM at 10,000,000 presentations; dissection seed 1; a published layer with learned inhibition (SAILnet)
**The BCM layer read on** (`out/bench/bcm_develop_10000000_s0.log`): at 5,000,000 presentations 19 different
filters of 256 (8,970 near-copy pairs), **at 10,000,000 ten different filters (14,345 pairs)**: what I
stated (fewer than 40). **A correction to "stable, as I said":** the weights' lengths go on growing (mean 1.87
at 2,500,000, 3.45 at 5,000,000, 8.82 at 10,000,000; longest 30.6) and the largest activity has reached the
sigmoid's top (49.07 of 50). Nothing ran away to infinity, but I have not seen the lengths level off, so
"stable" is not shown on our input; what bounds the cells here may be the sigmoid and not the threshold. The
stream reading comes with `organic-bcm3`.

**The dissection, seed 1** (logs `softhebb_dissect_s1.log`, `stream_sh{h,p,e,o}10k_s1.log`; word cells + relay /
ridge + relay at 10,000 pictures; published 0.684 / 0.700, as born 0.546 / 0.607): hard 0.496 / 0.567 (930
near-copy pairs); no unlearning 0.423 / 0.495 (19,033 pairs); the factor at its median (0.00085): ran away; each
kind's own division 0.256 / 0.359 (weights 72,000 long); **the factor at its early value (1.49e-5): 0.600 /
0.620**, where seed 0 (1.06e-5) gave 0.561 / 0.605. Same picture as seed 0 in every arm; the early-value arm
gets further on this seed, with a step 40% larger. That a fixed step somewhere between "early" and "median"
might do is a thought I am not following: it would be a search for a constant.

**A published layer whose inhibition learns its strength.** Zylberberg, Murphy & DeWeese (2011), "A Sparse
Coding Model with Synaptically Local Plasticity and Spiking Neurons Can Account for the Diverse Shapes of V1
Simple Cell Receptive Fields", *PLoS Computational Biology* 7(10): e1002250 (the preprint's text read this
morning, arXiv 1109.2239v1; **the journal's own pages still to be compared**), and the authors' published code
(a public repository: `init.m`, `SAILnet.m`, `activities.m`, read, not run).
- **Cells:** leaky integrate-and-fire. For 50 steps a cell's potential follows u ← 0.9 u + 0.1 (Q x − W a),
  a the cells that fired on the step before; a cell fires when u reaches its threshold θ and starts again
  from 0; its answer to an image is its count of spikes n.
- **Three rules** (the paper's equation 1; Földiák's, with counts): between cells ΔW_im = α (n_i n_m − p²), no
  self-connection, never below zero; into a cell ΔQ_ik = β n_i (x_k − n_i Q_ik) (Oja's form of Hebb's rule);
  threshold Δθ_i = γ (n_i − p). "each of our learning rules is 'synaptically' local: the information required
  ... is merely the activity of the pre- and post-synaptic units."
- **Numbers.** Code: Q born Gaussian with each cell's weights at unit length, W born 0, θ born 2, α = 1,
  β = 0.01, γ = 0.1, p = 0.05 spikes an image, batches of 100 patches (the batch's average change), 25,000
  batches. Paper: θ born 5; "we start the training with large values for the learning rates, and these are
  eventually reduced. For the last 10⁴ batches ... (α, β, γ) = (0.1, 0.001, 0.01)"; about 10⁷ presentations to
  settle. Input: 16 × 16 patches of whitened natural images, each patch at zero mean and unit deviation; 256
  cells in the code, 1,536 in the paper.
- **What the authors call unrealistic themselves:** the cells inhibit each other directly (no interneurons),
  learning in batches, continuous inputs, inference and learning in turns.

**Organic check.** Every change uses the two cells a connection joins, or the cell's own count: local, with
no step shared by the layer, no normalisation by anyone, and the strength of inhibition learned (two cells
that fire together more than chance come to inhibit each other): the part the BCM layer lacked. Spiking cells
are closer to biology than anything else in our cortex. **What is set by hand is p**, a cell's target rate;
it is a set point each cell keeps for itself (the well-known homeostasis of firing rate), not a weight that
balances two mechanisms, and it is the authors' number. The batch is an average of local changes. Direct
inhibition between excitatory cells is not Dale's law; the authors' later work is said to give it
interneurons (King, Zylberberg & DeWeese 2013: **not opened**). It passes for an arm.

**The arm** (`experiments/sailnet_probe.py`): the code's layer unchanged, 256 cells; 25,000 batches at the
code's rates, then 10,000 at the paper's last rates (both published; nothing else). **Ours, and said:** the
input is the soft layer's (5 × 5 colour windows, each colour standardised; not whitened, not brought to unit
deviation patch by patch), and the first reading takes only the learned feed-forward weights Q through the
soft layer's own response (as every arm of the dissection was read); the layer's own answer, spike counts
under inhibition, would be a second and much dearer reading.

**Stated before it is run:** the cells will stay different (fewer than 10 near-copy pairs above 0.9 among
256), because that is what the learned inhibition is for. In the stream, word cells + relay at 10,000
pictures: **over the layer as born (0.549) and under the published soft rule (0.689); my guess 0.58 to 0.66.**
What could make it fail: the weights were learned for spiking cells under inhibition and are read here
without either; and raw colour windows may give mostly colour blobs.

### 2026-11-25 09:18: SAILnet on the soft layer's raw windows: one filter. My expectation was wrong; the reason is the input
`out/bench/sail_develop_s0.log` (seed 0; 25,000 batches at the code's rates, 10,000 at the paper's last):
- **All 256 cells end as the same filter** (two cells' weights alike 0.997; every one of the 32,640 pairs
  above 0.9). I had said fewer than 10 pairs. The collapse is there after 1,000 batches (7 different filters)
  and never undone.
- The layer never reaches its own targets: a cell fires 0.068 times an image (target 0.05), two cells fire to
  the same image 0.034 (target 0.0025, fourteen times over); inhibition has grown to 1,300 on average and
  thresholds to 140 (born at 2) and both were still rising when the rates were lowered.
- **Why (read from the numbers, not yet tested):** the rule's constants are in the units of its input, a
  whitened patch with its mean removed and at unit deviation, where a cell's drive is about ±1 and a
  threshold of 2 is rarely crossed. The soft layer's window keeps its mean and its correlations: one direction
  (brightness) carries most of the variance, the drive along it is in the tens, every cell fires many times to
  the same windows, and Oja's term with squared counts pulls all of them onto that direction faster than
  inhibition, capped at stopping a cell, can part them. I named this risk beforehand as "ours, and said" and
  still guessed 0.58–0.66; the stream reading (`organic-sail2`) will give the number, and it will be one
  filter's worth.
- **A lesson already on the list, met again:** a published rule's numbers hold for its input. The soft rule
  brings its own input normalisation; this one expects the retina's (centre-surround, contrast) to be done.

**The arm that follows: the same layer in our cortex's place.** Our cortex's first layer already gives its
filters the published kind of input: each 5 × 5 colour window with its mean removed, decorrelated (the settled
Z), at unit length (`Layer2._drive`). So: SAILnet, unchanged, develops 256 cells on those windows (times
√75, so that a component has unit deviation as in the code: a change of units, said), taken as our own
development takes them (windows of 64 × 64 unlabelled CIFAR-100 pictures with contrast above 0.3 of the
picture's largest); its Q then stands where our hard rule's filters stand, and the benchmark's own pipeline
codes the pictures (`experiments/sailnet_cortex_probe.py`; variants `sailc` as developed, `sailcu` the same
at unit length as every filter of our cortex is). Beside it, already measured: our cortex with filters as born
or developed by our hard rule, word cells + relay 0.620 ± 0.010 at 10,000 pictures (seed 0: 0.613).
**Stated before it is run:** on this input the layer will hold its targets (rate within a fifth of 0.05, the
pair rate within a factor of two of 0.0025) and its cells will stay different (fewer than 10 pairs above
0.9). In the stream: **over our cortex's 0.613 on seed 0, my guess 0.63 to 0.67**; under the soft rule in its
own pipeline (0.689). If the cells stay different and the stream does not move, then different filters are
not what our cortex lacks, and that is worth as much.

### 2026-11-25 10:03: the dissection on three seeds; SAILnet in our cortex's place after 25,000 batches; the soft layer's references, seed 0
**The dissection, three seeds** (word cells + relay / ridge + relay at 10,000 pictures; logs
`softhebb_dissect_s{0,1,2}.log`, `softhebb_dissect2_s0.log`, `stream_sh{h,p,e,o}10k_s*.log`):
| the rule | word cells + relay | ridge + relay | near-copy pairs (of 32,640) |
|---|---|---|---|
| published | 0.689 ± 0.005 | 0.700 ± 0.001 | 2 (seed 0) |
| layer as born | 0.548 ± 0.002 | 0.605 ± 0.002 | 0 |
| hard: only the winner learns | 0.502 ± 0.009 | 0.571 ± 0.005 | 916 / 930 / 903 |
| soft, losers learn with the winner's sign | 0.433 ± 0.011 | 0.499 ± 0.008 | 19,031 / 19,033 / 19,610 |
| the layer-wide factor held at its early value (1.06e-5 / 1.49e-5 / 1.16e-5) | 0.578 ± 0.020 | 0.616 ± 0.009 | 0 |
| the factor held at its median | weights not finite, all three seeds | | |
| each kind divides by its own largest change | 0.238 ± 0.017 | 0.352 / 0.359 / (running) | 31,376 / 31,376 / 20,262 |
Every arm says on three seeds what it said on one. In the paper as a paragraph (the own-division weights are
hundreds of times their birth length on average, 11,305 to 21,520 against 25: I first wrote "ten-thousand-fold"
and took it out before it left this machine).

**SAILnet in our cortex's place, seed 0, after the 25,000 batches at the code's rates**
(`out/bench/sailc_develop_s0.log`; the last 10,000 batches run):
- **It holds its targets, as stated:** a cell fires 0.049 times an image (target 0.05), two cells to the same
  image 0.0047 (target 0.0025; within the factor of two I allowed, at its edge).
- **It does not keep its cells different, against what I stated:** 5,797 near-copy pairs, **92 different
  filters among 256** (1,367 pairs after 1,000 batches, 3,997 after 5,000, 5,010 after 10,000: slowing).
  Inhibition goes on growing (87 on average, the strongest 1,739).
- **A reading I had not thought of beforehand:** a 5 × 5 colour window with its mean removed has 74
  dimensions. 256 cells are three and a half cells to a dimension, and the layer has made about one filter per
  dimension and a quarter more, the rest copies that take turns (the inhibition between two copies makes them
  fire to different images, which is all the rule asks: uncorrelated counts, not different weights). The
  paper's layers are 1 to 6 cells per dimension on 256-dimensional patches, where there is far more to tell
  apart. Whether this is the reason is a guess until tested; the test that needs no constant of mine is the
  same layer with as many cells as it can use, or on our second layer's larger input. First the stream
  reading (`organic-sailc2`).

**The soft layer's references, seed 0, whole stream** (`stream_shfull_s0.log`, `backprop_soft_full.log`; 50,000
pictures once, 2,000 tests): word cells + relay 0.729 (no relay 0.675); ridge + relay 0.740 (0.745 without);
streaming LDA + relay 0.743 (0.741). Backprop of the layer's shape, tuned on the first 10,000 as the first
reference was (24 settings): filters learned from random, no relay 0.547; with the fixed relay 0.597; the
developed filters kept and only a softmax readout learned by gradient, no relay 0.623; with relay: running.
The same order as on our cortex (local readers on local filters over one-pass backprop), with a wider gap.
Seeds 1 and 2 follow; nothing in the paper's table until they are in.

### 2026-11-25 10:50: the BCM layer in the stream (first readings); a gradient readout on the soft layer's frozen filters
- **BCM, seed 0, word cells + relay / ridge + relay at 10,000 pictures** (`stream_bcm*10k_s0.log`): after the
  simulator's 250,000 presentations **0.443 / 0.506**; after 2,500,000 **0.371** (ridge running); 10,000,000 and
  the layer as born still to come. Under the range I gave (0.45 to 0.55). Even the first reading, where one
  cell of 256 had developed and all filters still counted as different, is ten points under the soft layer as
  born (0.549): through the relay its code uses 77 directions where the same cells as born use 254
  (`bcm_code_s0.log`). A few long filters and a common drift are enough to spend the code on a few directions.
- **SAILnet in our cortex's place, final** (35,000 batches): rates on target (0.049), 98 different filters of
  256, 5,592 near-copy pairs. Stream reading queued.
- **The soft layer's last reference on seed 0:** the developed filters frozen, a softmax readout trained by
  gradient through the fixed relay: **0.737 at 50,000**, over the word cells + relay (0.729) and level with
  streaming LDA (0.743). A softmax readout's gradient is a delta rule on one layer of synapses, so this is not
  backprop through anything; it says our reader leaves about a point on the table on this code, where on our
  cortex the two were level. Seed 1 of the whole stream: word cells + relay 0.734 (no relay 0.671).
- **A caution on one row:** the frozen-filters run without the relay (0.623) used the response tuned for
  backprop without relay (the plain rectifier, power 1), not the layer's own (power 0.7); the run with the
  relay used 0.7. So 0.623 is not the soft code read by a gradient readout, and only the relay row (0.737) is
  like for like with the word cells.


### 2026-11-25 11:42: the BCM layer and SAILnet on raw windows in the stream, seed 0
Word cells + relay / ridge + relay at 10,000 pictures (`stream_{bcm,bcm_2500000,bcm_10000000,bcmr,sail,sailr}10k_s0.log`):
| layer (the soft layer's pipeline) | word cells + relay | ridge + relay |
|---|---|---|
| BCM cells as born | 0.566 | 0.611 |
| BCM after 250,000 presentations (the simulator's number) | 0.443 | 0.506 |
| BCM after 2,500,000 | 0.371 | 0.468 |
| BCM after 10,000,000 (ten different filters) | 0.471 | 0.537 |
| SAILnet's cells as born | 0.551 | 0.620 |
| SAILnet developed on raw windows (one filter) | 0.213 | 0.351 |
| for comparison: the soft layer as born / published rule | 0.549 / 0.689 | 0.603 / 0.700 |
- **BCM:** every state is under its own birth (0.566). I had said "at or under the layer as born, 0.45 to
  0.55": right in direction; the two earlier states are lower than my range. The layer is worst in the
  middle of its development (2,500,000: 90 cells developed, 79 of them two blobs) and recovers a little when
  all cells have settled into ten filters, since ten different filters is more than two.
- **SAILnet on raw windows:** one filter's worth, as the weights said.
- **Both controls agree with the soft layer as born** (0.566 and 0.551 against 0.549): random filters of any
  birth give about 0.55 in this pipeline, so each arm's loss is its rule's.
**Where queue E 27 stands.** Three published local rules have now been put where the soft rule stands: BCM
without interaction (copies), SAILnet on raw windows (one filter), and SAILnet on our cortex's windows (98
filters; stream pending). The only rule that has made filters worth having is still the one with a non-local
step.

### 2026-11-25 12:15: SAILnet in our cortex's place, in the stream; what its filters show; and a fault in our benchmark's input
**The stream** (`stream_sailc10k_s0.log`; seed 0, 10,000 pictures): Q as developed, word cells + relay **0.484**,
ridge + relay 0.571, against our cortex's 0.613 and 0.659 on the same seed. I had said 0.63 to 0.67: wrong, by
fifteen points. (The same Q at unit length, `sailcu`, is in the stream now.)
**What the filters are** (`docs/img/sailc_filters_s0.png`, sorted by length; lengths 0.99 to 6.69):
- 107 of the 256 cells are one filter, and they are the long ones. Further groups of 14, 13, 6 and 5; 75 cells
  are alone. All the filters together span 3 directions by the participation measure (as born: 58).
- **The short filters are oriented edges, bars and gratings, grey and colour-opponent**: what the paper shows
  and what V1's simple cells look like. So the rule does on our input what it is published to do, for about a
  third of the cells.
- The long filter answers above 0.5 to 16% of the benchmark's windows and to 3.7% of the windows of COCO
  photographs at the same size. That sent me to look at the windows themselves.

**The fault: the benchmark's pictures are blown up, and a 5 × 5 window of a blown-up picture is nearly empty.**
The benchmark shows CIFAR's 32 × 32 pictures to the cortex at 64 × 64 (bilinear), as the lives' world shows
CIFAR, because the learner's eye is 64 × 64. Measured this noon (`experiments/upsample_probe.py`; 600 pictures
each, windows as the cortex's development takes them, mean removed, unit length):
| pictures | directions holding 99% of the windows' variance | directions above the decorrelation's floor (a thousandth of the largest) | participation after the cortex's decorrelation |
|---|---|---|---|
| CIFAR blown up to 64 (the benchmark; CIFAR in the lives) | 14 | 22 of 75 | 19 |
| CIFAR at its own 32 | 33 | 47 of 75 | 33 |
| COCO photographs brought down to 64 (most of the lives' pictures) | 34 | 48 of 75 | 35 |
A 5 × 5 window at 64 sees two and a half of CIFAR's own pixels across; blown up, it holds less than half of
what a window of a real picture holds. **Every filter rule we tried on the benchmark in our cortex's place,
our hard rule included, had 22 directions to tell 256 filters apart with.** That does not excuse the hard rule
(its near copies are its own) and it does not touch the lives' COCO pictures, but it bears on three things
the paper says: (1) "developed filters do no better than random" on our cortex was measured on windows with
little in them; (2) our cortex's 0.620 against the soft layer's 0.689 compares a cortex looking at blown-up
pictures with a layer looking at the pictures themselves; (3) SAILnet's collapse onto one filter here may be
the input's and not the rule's.
**The control, with nothing new in it** (`experiments/cortex_native_probe.py`): the benchmark's own cortex,
code and stream, the pictures at their own 32 × 32 (decorrelation settled on them, the relay too); filters as
born (`nat_r`) and developed by our hard rule (`nat_d`); seed 0, then three seeds if it moves.
**Stated before it is run:** as born, word cells + relay at 10,000 pictures **over 0.613, my guess 0.64 to
0.68** (twice the directions in a window; but a coarser map, 14 × 14 after pooling where the blown-up picture
gives 30 × 30, which may cost some of it back). Developed against as born: **within 0.01 either way**, since
the hard rule's failure is its near copies. If the developed filters now do better than random, the paper's
sentence about our development was about the blown-up input and has to say so.

### 2026-11-25 12:58: the benchmark's cortex on CIFAR at its own size, seed 0: the hard rule's development helps there
`out/bench/native_code_s0.log`, `stream_{nat_r,nat_d}10k_s0.log` (word cells + relay / ridge + relay at 10,000):
| our cortex, seed 0 | word cells + relay | ridge + relay | near-copy pairs among the filters |
|---|---|---|---|
| blown up to 64 (the benchmark), developed by our hard rule (`norm0`) | 0.613 | 0.659 | 658 |
| at 32, filters as born | 0.627 | 0.633 | 0 |
| **at 32, developed by our hard rule** | **0.656** | **0.667** | 100 (194 different filters) |
| SAILnet's filters at unit length, blown up (`sailcu`) | 0.588 | 0.635 | 5,592 |
- **As born:** 0.627 against 0.613. I had said 0.64 to 0.68: less than I thought (the coarser map takes back
  most of what the fuller windows give; ridge is even lower at 32, 0.633 against 0.659).
- **Developed against as born: +0.029 for the word cells, +0.034 for ridge.** I had said within 0.01. On
  pictures at their own size our hard rule makes a sixth of the near copies it made on blown-up ones (100
  pairs against 658) and its filters are worth three points. **One seed.** If seeds 1 and 2 agree
  (`organic-native2`), the paper's "our Hebbian development did nothing for the learner" was a finding about
  blown-up pictures, and has to be said so; the hard rule would still be seven points under the published
  soft rule's gain (0.548 → 0.689 in its pipeline), but not nothing.
- `sailcu`: SAILnet's filters at unit length give 0.588 on the blown-up benchmark, under our cortex's 0.613;
  with a hundred cells alike it could hardly do otherwise. Its test on real-sized pictures is the one that
  counts now, after the three seeds of the control.
- **A hole in this table, seen after writing it:** there is no reading of the blown-up cortex *as born* on
  these same 10,000 pictures (0.613 is the developed one; the whole-stream runs, on other pictures, gave
  0.636 as born and 0.623 developed at 10,000). So "as born 0.627 against 0.613" compared unlike things, and
  the clean rows are owed: the same script with the pictures blown up (`SIZE=64`, variants `big_r`, `big_d`),
  three seeds, queued with seeds 1 and 2 of the native size (`organic-native4`, each step only when 3.3 GB
  are free). What stands from seed 0 without that hole: at native size, developed beats as born by 0.029
  (same script, same pictures, same seed).


### 2026-11-25 13:52: the soft layer on the whole stream, three seeds of the local readers; the replay test's first reading
**The soft layer, 50,000 pictures once** (`stream_shfull_s{0,1,2}.log`; mean ± deviation over three seeds):
| reader on the soft layer's code | 500 | 5,000 | 10,000 | 50,000 |
|---|---|---|---|---|
| word cells + relay | 0.416 ± 0.055 | 0.654 ± 0.010 | 0.687 ± 0.011 | 0.730 ± 0.004 |
| word cells, no relay | 0.384 ± 0.041 | 0.574 ± 0.003 | 0.602 ± 0.014 | 0.671 ± 0.005 |
| ridge + relay | 0.456 ± 0.005 | 0.663 ± 0.006 | 0.699 ± 0.007 | 0.744 ± 0.006 |
| ridge, no relay | 0.471 ± 0.001 | 0.662 ± 0.005 | 0.691 ± 0.002 | 0.744 ± 0.003 |
| streaming LDA + relay | 0.439 ± 0.014 | 0.617 ± 0.008 | 0.681 ± 0.006 | 0.748 ± 0.005 |
| streaming LDA, no relay | 0.455 ± 0.013 | 0.666 ± 0.006 | 0.700 ± 0.004 | 0.747 ± 0.006 |
| backprop of the layer's shape, filters from random, no relay (three seeds) | 0.271 ± 0.007 | 0.419 ± 0.026 | 0.479 ± 0.008 | 0.562 ± 0.013 |
| the same with the fixed relay (seeds 0, 1) | 0.309 | 0.479 | 0.524 | 0.604 |
| soft filters frozen, gradient softmax readout, relay (seeds 0, 1) | 0.431 | 0.635 | 0.673 | 0.737 |
- The word cells on the soft layer end at 0.730 where they end at 0.687 on our cortex; the relay is worth six
  points to them here (0.671 without) and nothing to ridge or streaming LDA, as on our cortex.
- **What this comparison is and is not.** Backprop learns its filters from the stream's 50,000 labelled
  pictures, once; the soft layer developed its filters beforehand on 50,000 other pictures without labels.
  The local learner has seen twice the pictures. That is the setting the paper states (development on
  unlabelled pictures, then the stream), but it has to be said beside the number. The row that tells the two
  apart is backprop *started from* the developed soft filters, which the first queue did not have:
  **`organic-softbase2`** (out/tmp/soft_baselines2_queue.sh → backprop_soft_full2.log; behind softbase1 and
  native4, memory-gated; about six hours): filters developed then learned on, with and without the relay,
  and the frozen filters without relay at the layer's own response (the first queue's row used power 1).
**The replay test's first arm, first checkpoint** (`tagn_s1`: the plateau life of seed 1 lived again from its
level at 90,000 with nothing changed): at 95,000, first words 0.45, pages 0.25, preschool 0.01; the plateau
life itself at that age: 0.40, 0.18, 0.02. Continuing from a level works with today's code, and **two lives
from one level differ by 0.05 to 0.07 after 5,000 moments**: that is the size an arm of this test has to beat.

### 2026-11-25 14:55, the soft layer's references, all three seeds

`out/bench/backprop_soft_full.log` is complete (softbase1's backprop part). Right on the 2,000 test pictures,
mean ± deviation over the three seeds:

| reference, on the soft layer's shape | 500 | 5,000 | 10,000 | 50,000 |
|---|---|---|---|---|
| backprop, filters from random, no relay (power 1, rate 0.001, batch 8) | 0.271 ± 0.007 | 0.419 ± 0.026 | 0.479 ± 0.008 | 0.562 ± 0.013 |
| backprop, filters from random, fixed relay (power 0.7, rate 0.001, batch 32) | 0.304 ± 0.009 | 0.475 ± 0.007 | 0.518 ± 0.011 | 0.606 ± 0.008 |
| soft filters frozen, gradient readout, no relay (power 1: not the layer's own) | 0.292 ± 0.036 | 0.478 ± 0.045 | 0.553 ± 0.012 | 0.619 ± 0.016 |
| soft filters frozen, gradient readout, fixed relay | 0.432 ± 0.001 | 0.635 ± 0.001 | 0.673 ± 0.005 | 0.739 ± 0.003 |

(The two-seed numbers of the last entry, 0.604 and 0.737, become 0.606 and 0.739.) The tuning on the first
10,000 pictures of seed 0 covered twelve settings for each kind of relay: 0.380–0.477 without, 0.446–0.528 with.
The best rate (0.001) is the middle of the three; batch 8 is the smaller of the two tried, without the relay.

- **The reader.** Gradient readout on the frozen soft filters behind the relay: 0.739 ± 0.003; word cells there:
  0.730 ± 0.004. Under the 0.02 we interpret. The same finding as on our cortex (0.694 against 0.687): the
  local reader equals the gradient reader on the same code.
- **Backprop of this shape is below backprop of ours** (0.562 against 0.616 on the whole stream). The soft
  layer's shape has no whitening of the window before the filters; ours has. It fits what the paper says about
  one-pass learning and correlated input; it was not run as a test of it (the two shapes differ in more).
- **In the paper** (docs/paper/DRAFT.md, new section "The same contest on the better layer"): the table of ten
  rows on three seeds, the caveat about the 50,000 unlabelled pictures in the text beside the number, and one
  pending mark naming the three rows still running (the layer as born on the whole stream: softbase1's last
  part, first seed at 0.609 after 20,000; backprop started from the soft filters and the frozen readout at
  power 0.7: softbase2). The abstract is not changed until those rows are in: its headline stays the one on
  our cortex.

**tagn_s1 at 100,000:** first words 0.42, pages 0.23, preschool 0.00 (plat_s1 at that age: 0.46, 0.23, 0.01).
The two lives from one level cross each other from one test to the next; the 0.05–0.07 of the first reading
is the noise of a single test and not a drift apart.

**Not opened:** King, Zylberberg & DeWeese (2013, J. Neurosci. 33:5475), the interneuron form of SAILnet: the
journal refuses automated readers and there is no preprint. It stays on the list for Kris's hand or a library.

### 2026-11-25 16:55, the soft layer as born, on the whole stream

`out/bench/stream_shrfull_s{0,1,2}.log` (softbase1's last part; the word cells' rows on three seeds, the
second-order readers' on two so far, seed 2 running):

| on the layer as born | 500 | 5,000 | 10,000 | 50,000 |
|---|---|---|---|---|
| word cells + relay | 0.354 ± 0.020 | 0.530 ± 0.006 | 0.565 ± 0.011 | 0.630 ± 0.004 (0.633, 0.626, 0.631) |
| word cells, no relay | 0.270 ± 0.009 | 0.386 ± 0.015 | 0.424 ± 0.003 | 0.503 ± 0.010 (0.493, 0.503, 0.513) |
| ridge + relay / ridge (seeds 0, 1) | | | | 0.661 / 0.641 |
| streaming LDA + relay / without (seeds 0, 1) | | | | 0.662 / 0.655 |

- **The like-for-like contest on this layer is the one as born** (no pictures seen by anybody but the relay's
  6,000, which backprop's relay has too). With the relay: word cells 0.630 against backprop 0.606 ± 0.008, two
  points, the edge of what we interpret. Without: 0.503 against 0.562, backprop ahead by six. The order flips
  with the relay, as on our cortex (0.687 / 0.591 against 0.688 / 0.616).
- **Development by the soft rule** is worth 0.100 to the word cells with the relay (0.630 → 0.730) and 0.168
  without (0.503 → 0.671); to ridge about 0.08–0.10. Paid for in 50,000 unlabelled pictures.
- In the paper: two rows added to the second table and a paragraph; the pending mark now names only softbase2's
  rows. **Draft 9 sent to Kris 16:55** (20 pages).

### 2026-11-25 17:45, softbase1 ended; the replay test's first arm ended

**The layer as born, second-order readers, three seeds** (stream_shrfull_s*.log, complete): ridge + relay
0.666 ± 0.008, ridge 0.646 ± 0.007; streaming LDA + relay 0.663 ± 0.003, without 0.657 ± 0.003 (developed:
0.744 / 0.744 / 0.748 / 0.747). The soft rule's development is worth about 0.08 to them (0.10 to the word cells).
On the as-born layer the relay is worth 0.02 to ridge and nothing we interpret to streaming LDA. One sentence
added to the paper's section; no new rows.

**The replay test's first arm, whole** (`tagn_s1`: seed 1's plateau life lived again from its level at 90,000,
nothing changed, to 110,000), beside the plateau life at the same ages (first words / pages / preschool):

| age | tagn_s1 | plat_s1 |
|---|---|---|
| 95,000 | 0.45 / 0.25 / 0.01 | 0.40 / 0.18 / 0.02 |
| 100,000 | 0.42 / 0.23 / 0.00 | 0.46 / 0.23 / 0.01 |
| 105,000 | 0.40 / 0.19 / 0.02 | 0.42 / 0.25 / 0.00 |
| 110,000 | 0.35 / 0.20 / 0.03 | 0.37 / 0.19 / 0.02 |
| mean | 0.405 / 0.218 / 0.015 | 0.413 / 0.213 / 0.013 |

Two lives from one level, same code: at one test they differ by up to 0.07, over the four tests their means
agree to 0.01. **So an arm of the replay test is read on its mean over the four tests,** and with one pair as
the only measure of the noise, a difference under about 0.03 on that mean says nothing. (The babbling stage's
number jumps between 0.03 and 0.41 from test to test in both lives: not a measure to read here.)

### 2026-11-25 18:50, the native-size control on three seeds; SAILnet at native size, said before it runs

**Our cortex on CIFAR at its own size (32), three seeds** (`native_code_s{0,1,2}.log`,
`stream_{nat_r,nat_d}10k_s*.log`; 10,000 pictures, 2,000 tests):

| our cortex at 32 | word cells + relay | word cells | ridge + relay | ridge | near-copy pairs / different filters |
|---|---|---|---|---|---|
| as born (`nat_r`) | 0.626 ± 0.002 | 0.556 ± 0.005 | 0.632 ± 0.003 | 0.633 ± 0.006 | 0 / 256 |
| developed by our hard rule (`nat_d`) | 0.649 ± 0.008 | 0.580 ± 0.021 | 0.666 ± 0.001 | 0.657 ± 0.002 | 100, 111, 96 / 194, 195, 194 |
| developed minus born, by seed | +0.029, +0.013, +0.028 | +0.007, +0.026, +0.039 | +0.034, +0.038, +0.031 | +0.016, +0.031, +0.026 | |

- **Three seeds agree: at the pictures' own size our development helps.** Every one of the twelve differences is
  positive. For ridge behind the relay it is 0.034 and the same on every seed; for the word cells behind the
  relay 0.023, with one seed at 0.013 (the sampling error of one number is 0.010). I had said "within 0.01".
- The paper's sentence "our Hebbian development did nothing for the learner" was measured on pictures blown up to
  twice their size. Whether it still holds there on these same 10,000 pictures is the three `big_r` / `big_d`
  steps now running (about 21:15); the section is reworded when they are in, with both sizes side by side.
- Beside the soft layer at the same size and the same 10,000 pictures (word cells + relay): ours as born 0.626,
  ours developed 0.649, soft as born 0.548, soft developed 0.689. Our cortex is born better (it decorrelates
  each window before the filters; the soft layer does not) and develops less (0.023 against 0.141).
- A question this opens for the lives, not answered: their cortex (`data/visual_cortex2.pkl`) developed on the
  world's pictures at 64, some of them CIFAR-100 blown up and some photographs with real detail at that size.

**SAILnet in our cortex's place, at native size** (the same published layer and numbers as 09:45; only the
pictures at 32 and the base `cortex_nat_r_s0.pkl`; `SIZE=32`, names `sailn` / `sailnu`). The organic check is
the one of 08:40: Földiák's three local rules on spiking cells, every constant the authors', inhibition that
learns its own strength; nothing of ours but the input's units (× √75, said). On blown-up pictures it reached
its rates but ended with 98 different filters of 256 and read 0.484 / 0.588 (as developed / at unit length)
against the hard rule's 0.613. A window at native size holds 47 directions where the blown-up one holds 22.
**Said before:** more different filters than 98 (I expect 150–220); `sailnu` between 0.62 and 0.65, that is
at the level of the layer as born (0.626) and not above our hard rule (0.649). I have been wrong on five of
five such statements in this thread; it is said so that it can be wrong again.

### 2026-11-25 19:50, SAILnet at native size, seed 0: a fully local rule that develops filters worth having

`sailn_develop_s0.log`, `sailn_code_s0.log`, `stream_{sailn,sailnu}10k_s0.log` (10,000 pictures, 2,000 tests;
seed 0; the same base cortex as `nat_r`, only the 256 filters differ):

| our cortex at 32, seed 0 | word cells + relay | word cells | ridge + relay | ridge | near-copy pairs / different filters |
|---|---|---|---|---|---|
| as born (`nat_r`) | 0.627 | 0.551 | 0.633 | 0.639 | 0 / 256 |
| our hard rule (`nat_d`) | 0.656 | 0.558 | 0.667 | 0.655 | 100 / 194 |
| SAILnet, as developed (`sailn`) | 0.633 | 0.522 | 0.658 | 0.642 | 258 / 197 |
| SAILnet, filters at unit length (`sailnu`) | 0.641 | 0.550 | 0.661 | 0.647 | the same |

- **The layer does what its paper says, on this input.** Every cell fires at its target (0.027 / 0.050 / 0.085
  spikes an image: least, mean, most), two cells fire together less often than chance would have it (0.0016
  against the target 0.0025), thresholds and inhibition settle (unchanged between 25,000 and 35,000 batches),
  weights stay near unit length (0.63–1.97). **197 different filters of 256**, where the same layer on pictures
  blown up to 64 ended with 98. On the input the rule was written for, with nothing else changed, the collapse
  is gone.
- **In the stream:** behind the relay, ridge reads 0.661 from these filters, 0.633 from the filters as born and
  0.667 from our hard rule's; the word cells 0.641, 0.627 and 0.656. So on one seed SAILnet's filters are worth
  about what our hard rule's are to ridge (a difference of 0.006), and they sit between born and hard rule for
  the word cells, with both gaps (0.014, 0.015) under what we interpret. Seeds 1 and 2 are running
  (`organic-sailn2`).
- **What I said before:** 150–220 different filters (197), `sailnu` between 0.62 and 0.65 (0.641), not above
  the hard rule (it is not). The first of six such statements in this thread to hold.
- **What this is, if the seeds agree:** every step of this layer is local (a cell's own rate, its own input,
  the firing of the two cells an inhibitory weight joins), nothing is divided by a number from elsewhere in
  the layer, and its constants are its authors'. It would be the fully local filter rule that queue E 27 asked
  for, at our hard rule's level, not at the soft rule's (0.689 on its own pipeline). The hard rule's conscience
  (a count of wins kept per kind) is local too; what SAILnet adds is that the competition itself is learned
  inhibition between cells and not a maximum taken over the layer by nobody.
- **Not read yet:** the layer's own answer (spike counts under its inhibition) in place of our response; here
  only its feed-forward weights stand in our cortex.

**The filters** (`experiments/filters_picture.py`, new: each filter as the raw 5 × 5 colour window it prefers,
W @ Z): docs/img/sailn_filters_s0.png, nat_d_filters_s0.png, nat_r_filters_s0.png. Both developed layers are
oriented black-and-white edges and bars at many angles and colour-opponent edges (blue/orange, green/magenta);
SAILnet's forty or so longest filters are the least clean (mixed colour blobs).

**The enlarged like-for-like rows, seed 0** (`big_r`, `big_d`; the same script at `SIZE=64`): as born 0.631 /
0.647 (word cells + relay / ridge + relay), developed 0.617 / 0.659; 277 near-copy pairs, 167 different
filters. On enlarged pictures development moves the word cells by −0.014 and ridge by +0.012: the paper's
"did nothing", on these 10,000 pictures. Seeds 1–2 running.

### 2026-11-25 20:30, real photographs as the stream (Kris: "should use all type of pictures")

**Kris, 20:20:** "should use all type of pictures honestly why only cifar those pictures are shit we should have
also wiki pics etc". He is right, and today's measurements say why: CIFAR's pictures are 32 pixels, the eye is
64, and an enlarged picture has half the detail a real one has in every window. Our development looked useless
and a published local rule collapsed on that input; both work on pictures at their real size.

**What is on disk, real at 64 pixels:** 95,249 objects cut from COCO photographs, each named with one of 35
words; 3,482 Wikimedia Commons photographs named with one of 16 words; 118,287 whole COCO photographs with no
labels. No download was needed.

**The photo stream** (`experiments/bench_photos.py`; decisions, each said):
- *Classes:* the 33 words with at least 1,000 COCO crops (mouse and sports ball fall out; so does rabbit, which
  only Commons has, 73 pictures). A word's Commons pictures are added to it.
- *Held out:* a twentieth of the COCO photographs with every crop cut from them, and a twentieth of the Commons
  pictures: 4,884 tests (170 from Commons). No photograph gives crops to both sides.
- *Stream:* 50,000 of the remaining 93,000, drawn once (1,747 from Commons), the size of CIFAR-10's, each seen
  once in an order set by the seed. Words are as common as they are in the pool (the commonest is 5.1% of the
  tests, so always saying it would be right 5.1% of the time).
- *Development:* the cortex develops, and the relay settles, on the unlabelled whole photographs, minus the
  2,812 held-out ones (115,475). Whole scenes and cut-out objects are not the same statistics; it is what a
  learner that looks around before it is taught would have.
- *Readers and references:* the same as on CIFAR (`SET=photos` in bench_stream.py, default unchanged). 4,000 of
  the tests are read at each point (sampling error about 0.008). Backprop of the same shape on this stream is
  the next piece (bench_backprop.py needs the same switch); until it has run this is not yet a comparison
  with the current paradigm, only our learner on better pictures.
- *Not in it yet:* CIFAR-100's pictures as the lives see them, a per-source reading (Commons alone is 170
  tests), other sources. Commons is 3.5% of what we have; more Wikimedia pictures would need a slow, polite
  download and are worth it if the first numbers are.

**Said before it runs (seed 0):** a window of a COCO picture at 64 holds 48 directions, as CIFAR at 32 does, so
I expect our development to help here as it does there: developed above born by 0.02–0.04 for ridge behind the
relay and 0.01–0.03 for the word cells. Level: cut-out objects in 33 classes are harder than CIFAR's ten; I
expect the word cells behind the relay between 0.30 and 0.40 after 50,000, ridge a few points above.

### 2026-11-25 21:35, both sizes on the same 10,000 pictures, three seeds (native4 ended)

`big_code_s{0,1,2}.log`, `stream_{big_r,big_d}10k_s*.log` beside the native rows of 18:50 (word cells + relay /
ridge + relay after 10,000 pictures; ± over three seeds):

| our cortex | as born | developed by our hard rule | developed minus born, by seed | near-copy pairs / different filters |
|---|---|---|---|---|
| CIFAR enlarged to 64 | 0.643 ± 0.010 / 0.656 ± 0.008 | 0.621 ± 0.005 / 0.665 ± 0.007 | −0.014, −0.032, −0.019 / +0.012, +0.001, +0.014 | 277, 282, 257 / 167, 172, 173 |
| CIFAR at its own 32 | 0.626 ± 0.002 / 0.632 ± 0.003 | 0.649 ± 0.008 / 0.666 ± 0.001 | +0.029, +0.013, +0.028 / +0.034, +0.038, +0.031 | 100, 111, 96 / 194, 195, 194 |

- **On enlarged pictures development costs the word cells two points** (negative on every seed) and gives ridge
  one; at the pictures' own size it gives two and three. The paper's "did nothing" was kind to the enlarged
  case at this point of the stream (at 50,000 the paper's table has 0.687 against 0.693).
- As born, the enlarged picture is the better input for the word cells (0.643 against 0.626): there are four
  times the windows to average over. Developed, the picture at its own size is better (0.649 against 0.621).
- **Into the paper:** a paragraph and this table in "Our Hebbian development did nothing for the learner"; the
  comparison with the soft layer corrected (0.689 against our 0.649 at the same size, not 0.620); the abstract's
  sentence qualified. 21 pages. Not sent: draft 10 goes when the photo stream has numbers.
- **Not explained:** the paper says 658 near-copy pairs among the benchmark cortex's developed filters; the same
  rule through `cortex_native_probe.py` at 64 ends with 257–282. Same accuracy (0.620 / 0.621), different count:
  the two developments are not the same run (pictures drawn, how long). To look at before the 658 stays in the
  paper.

**SAILnet at native size, seeds 1 and 2 so far:** different filters 201 and 192 (seed 0: 197); word cells +
relay as developed 0.633, 0.625, 0.645 (0.634 ± 0.010); at unit length 0.641, 0.636, seed 2 running. Against
as born on the same seeds, ridge + relay at unit length: +0.028, +0.024; against our hard rule: −0.006, −0.014.

**The photo stream, first log** (`photos_code_ph_r_s0.log`): the cortex as born coded 50,000 + 4,884 photographs
in 35 minutes; its code reads same class +0.0854, different −0.0006 (the as-born cortex on CIFAR at 32: +0.0747
/ −0.0075). `ph_d` is being coded; the streams follow; `organic-softbase2` started at 21:04 when native4 ended.

### 2026-11-25 22:35, SAILnet at native size on three seeds; softbase2's first seed; the photo stream's first rows

**SAILnet in our cortex's place, CIFAR at 32, three seeds** (`stream_{sailn,sailnu}10k_s{0,1,2}.log`; 10,000
pictures; word cells + relay / ridge + relay):

| filters | seed 0 | seed 1 | seed 2 | mean |
|---|---|---|---|---|
| as born (`nat_r`) | 0.627 / 0.633 | 0.627 / 0.628 | 0.624 / 0.634 | 0.626 ± 0.002 / 0.632 ± 0.003 |
| our hard rule (`nat_d`) | 0.656 / 0.667 | 0.640 / 0.666 | 0.652 / 0.665 | 0.649 ± 0.008 / 0.666 ± 0.001 |
| SAILnet at unit length (`sailnu`) | 0.641 / 0.661 | 0.636 / 0.652 | 0.651 / 0.658 | 0.643 ± 0.008 / 0.657 ± 0.005 |
| SAILnet as developed (`sailn`) | 0.633 / 0.658 | 0.625 / 0.647 | 0.645 / — | 0.634 ± 0.010 / — |

Different filters of 256: 197, 201, 192. Against as born, by seed: word cells +0.014, +0.009, +0.027; ridge
+0.028, +0.024, +0.024. Against our hard rule: word cells −0.015, −0.004, −0.001; ridge −0.006, −0.014, −0.007.
**Three seeds agree: a fully local published rule develops filters worth about what our hard rule's are**
(ridge clearly above as born on every seed; under the hard rule by less than we interpret). Queue E 27's
question, "a fully local filter rule", has an answer at the hard rule's level and none at the soft rule's.
Into the paper (a paragraph after the dissection). Still not read: the layer's own spikes as the response.

**softbase2, seed 0** (`backprop_soft_full2.log`; the soft layer's shape, whole stream):

| backprop on the soft shape, seed 0 | 10,000 | 50,000 | beside it (seed 0) |
|---|---|---|---|
| started from the developed soft filters, fixed relay | 0.616 | 0.701 | from random 0.597; filters frozen 0.737; word cells 0.729 |
| started from the developed soft filters, no relay (power 1) | 0.541 | 0.606 | from random 0.547; frozen (power 1) 0.623; word cells 0.675 |
| soft filters frozen, no relay, power 0.7 | 0.511 | 0.616 | at power 1: 0.623 |

One seed, so only as a first look: (1) most of backprop's gap was the filters, that is the unlabelled
pictures: started from the soft filters it goes from 0.597 to 0.701; (2) letting one-pass backprop change
those filters is worse than freezing them (0.701 against 0.737); (3) the word cells (0.729) stay above backprop
started from the same filters; (4) the frozen readout without the relay is the same at the layer's own
exponent (0.616) as at 1 (0.623). Seeds 1 and 2 follow (about 90 minutes a seed).

**The photo stream, seed 0, filters as born** (`stream_photos_ph_r_s0.log`; 33 words, 4,000 tests; the
commonest word is 5.1%): word cells + relay 0.179 / 0.359 / 0.391 / 0.439 after 500 / 5,000 / 10,000 / 50,000;
without the relay 0.134 / 0.272 / 0.308 / 0.379. A picture seen once is named right twenty pictures later
0.893 of the time behind the relay. Backprop of the same shape, first tuning run (rate 0.001, batch 8, no
relay): 0.301 at 10,000. What I said: word cells between 0.30 and 0.40 after 50,000; it is 0.439 as born.

### 2026-11-25 23:35, the photo stream, seed 0: as born whole, developed for the word cells

`stream_photos_ph_r_s0.log` (complete), `stream_photos_ph_d_s0.log` (word cells done, the rest running); 33
words, 4,000 held-out photographs, after 10,000 / 50,000 pictures seen once:

| photo stream, seed 0 | as born (`ph_r`) | developed by our hard rule (`ph_d`) |
|---|---|---|
| word cells + relay | 0.391 / 0.439 | 0.381 / 0.443 |
| word cells, no relay | 0.308 / 0.379 | 0.306 / 0.369 |
| ridge + relay | 0.412 / 0.459 | running |
| ridge | 0.407 / 0.452 | |
| streaming LDA + relay | 0.395 / 0.476 | |
| streaming LDA | 0.419 / 0.475 | |

- **What I said before it ran was wrong for the word cells:** developed above born by 0.01–0.03; it is +0.004
  after 50,000 and −0.010 after 10,000, on one seed. On real photographs at the eye's size our development
  gives the word cells nothing, as on enlarged CIFAR and unlike CIFAR at 32 (+0.023 at 10,000). So "the
  enlargement hid the development's worth" does not carry over as a general statement: the gain at CIFAR's own
  size may belong to CIFAR at 32 and not to "pictures with real detail". Ridge's rows and two more seeds
  before anything is concluded; the paper's new paragraph says only what was measured on CIFAR, and stays.
- Checked, because it would have explained it: the COCO crops are not enlarged (an outline of at least 80
  pixels on its shorter side, the square around it cut at the photograph's resolution and reduced to 64;
  `experiments/world/coco_crops.py`). The developed filters here: 177 different of 256, 180 near-copy pairs
  (CIFAR at 32: 194 and about 100; CIFAR enlarged: about 170 and 270). They develop on whole photographs and
  read cut-out things; that difference is in the design and is a candidate, not a finding.
- The relay is worth six points to the word cells here (0.439 against 0.379), one to ridge, nothing to streaming
  LDA: the same order as on CIFAR. A picture seen once is named right twenty pictures later 0.893 of the time
  (0.843 on the developed filters).
- **Backprop of the same shape, tuning so far** (first 10,000, no relay, batch 8): 0.301 / 0.231 / 0.302 at rates
  0.001 / 0.0003 / 0.003; the word cells without the relay are at 0.308 there, with it at 0.391.

**softbase2, seed 1** (soft shape, whole stream): backprop started from the soft filters with the relay 0.708
(seed 0: 0.701), without relay 0.615 (0.606); frozen without relay at power 0.7: 0.583 (0.616). Two seeds agree
on the first look of 22:35: started from the soft filters backprop ends 0.70, under the same filters frozen
(0.737) and under the word cells (0.729, 0.734).

**Ramp lives at 50,000:** still in first words (0.43 / 0.48 / 0.49; pages 0.15 / 0.13 / 0.13).
`organic-commons`: 1,432 photographs in its first hour.

### 2026-11-26 00:40, the photo stream, seed 0, whole; SAILnet on real photographs, said before it runs

`stream_photos_ph_d_s0.log` is complete. After 50,000 photographs seen once (33 words; 4,000 tests):

| photo stream, seed 0 | as born | developed by our hard rule | difference |
|---|---|---|---|
| word cells + relay | 0.439 | 0.443 | +0.004 |
| word cells, no relay | 0.379 | 0.369 | −0.010 |
| ridge + relay | 0.459 | 0.482 | +0.023 |
| ridge | 0.452 | 0.462 | +0.010 |
| streaming LDA + relay | 0.476 | 0.499 | +0.023 |
| streaming LDA | 0.475 | 0.495 | +0.020 |

- **The entry of 23:35 was half the picture.** On real photographs development is worth two points to the readers
  that keep second moments and nothing to the word cells. That is what the paper's first table already shows on
  enlarged CIFAR (streaming LDA 0.739 against 0.719 with random filters; the word cells 0.687 against 0.693),
  and it is what I had said for ridge here (+0.02–0.04; +0.023) and not for the word cells (+0.01–0.03; +0.004).
  One seed. CIFAR at 32 remains the one place where the word cells gained too.
- So across three kinds of picture the developed filters hold something a first-order reader does not get
  out. What that is (the near copies make the code's directions unequal again after the relay? the gain sits
  in directions with little variance?) is a question about our reader, and a better one than "which size".
- Seeds 1 and 2 queued (`organic-photos2`).

**SAILnet on real photographs** (`organic-sailp1`: `SET=photos` in sailnet_cortex_probe.py, checked against the
kept codes: the as-born cortex's code of a stream picture is reproduced exactly; the layer develops on the
unlabelled photographs, 64 pixels, nothing enlarged; base `cortex_ph_r_s0.pkl`; `sailp` / `sailpu`). **Said
before:** it keeps its filters apart as on CIFAR at 32 (at least 180 different of 256; on enlarged CIFAR 98);
at unit length ridge and streaming LDA behind the relay read about 0.02 above as born (0.459, 0.476), the
word cells within 0.01 of as born (0.439).

**The photo daemon is back** (00:02 new day; `inclusionai/ling-3.2-flash:free` in the withdrawn adult's place):
20 questions written, 15 judged right, 13 requests; two batches got no reply after retries. The health alert
for it is gone.

### 2026-11-26 01:35, softbase2 complete: backprop handed the soft filters; SAILnet's filters on photographs

**`backprop_soft_full2.log`, three seeds** (the soft layer's shape, whole stream; 500 / 5,000 / 10,000 / 50,000):

| reference | 500 | 5,000 | 10,000 | 50,000 |
|---|---|---|---|---|
| backprop started from the soft filters, fixed relay | 0.276 ± 0.013 | 0.544 ± 0.003 | 0.609 ± 0.007 | 0.703 ± 0.004 (0.701, 0.708, 0.701) |
| backprop started from the soft filters, no relay (power 1) | 0.297 ± 0.045 | 0.471 ± 0.049 | 0.551 ± 0.009 | 0.620 ± 0.017 (0.606, 0.615, 0.638) |
| soft filters frozen, gradient readout, no relay, power 0.7 | 0.270 ± 0.026 | 0.429 ± 0.057 | 0.525 ± 0.016 | 0.607 ± 0.021 (0.616, 0.583, 0.621) |

- **Better filters or more pictures: mostly the filters.** From a random start backprop behind the relay ends at
  0.606; handed the soft filters, at 0.703. The word cells on those filters: 0.730 ± 0.004, ahead on every seed
  (0.729 / 0.701, 0.734 / 0.708, 0.727 / 0.701), by 0.027.
- **One pass of backprop through good filters makes them worse than leaving them:** 0.703 against 0.739 ± 0.003
  with the filters frozen and only the readout trained. Without the relay: 0.620 learned on, 0.607 frozen
  (power 0.7), the word cells 0.671.
- Not done for this row: its settings are those tuned from a random start; its relay is settled on the soft
  filters and not again as they move.
- **Into the paper:** the second table is complete (14 rows, no pending mark), the reading rewritten around the
  two rows that separate filters from pictures, the abstract has the sentence (73% / 56% / 70%). 21 pages.

**SAILnet on real photographs, its development** (`sailp_develop_s0.log`): rates on target (0.030 / 0.050 /
0.091), two cells together 0.0021 (target 0.0025), **145 different filters of 256** (1,712 near-copy pairs),
weights 0.65–5.68 long. I had said at least 180. Between CIFAR at 32 (197) and enlarged CIFAR (98); the
"directions in a window" count (48 for these photographs, as for CIFAR at 32) does not predict it. The codes
and streams follow.

**Backprop on the photo stream, tuning** (first 10,000 of seed 0; no relay): batch 8: 0.301 / 0.231 / 0.302 at
rates 0.001 / 0.0003 / 0.003; batch 32: 0.267 / 0.165 / 0.316. Fixed relay, first run (0.001, batch 8): 0.403.
The word cells at that point: 0.308 without the relay, 0.391 with it. Five runs to go.

### 2026-11-26 08:00, the photo stream on three seeds; SAILnet on photographs; a hypothesis about the word cells

(The loop was idle from 02:28 to 07:37: the session's model allowance ran out; Kris switched the model and the loop
went on. Every queue ran meanwhile.)

**The photo stream, three seeds** (`stream_photos_{ph_r,ph_d}_s{0,1,2}.log`; streaming LDA on the developed code has
two seeds, the third running; 33 words; 4,000 held-out photographs; after 50,000):

| photo stream | as born | developed by our hard rule | developed minus born, by seed |
|---|---|---|---|
| word cells + relay | 0.446 ± 0.006 | 0.445 ± 0.002 | +0.004, −0.004, −0.004 |
| word cells, no relay | 0.389 ± 0.009 | 0.373 ± 0.004 | −0.010, −0.020, −0.017 |
| ridge + relay | 0.461 ± 0.004 | 0.486 ± 0.003 | +0.023, +0.029, +0.022 |
| ridge, no relay | 0.457 ± 0.006 | 0.467 ± 0.004 | +0.010, +0.013, +0.006 |
| streaming LDA + relay | 0.476 ± 0.007 | 0.501 (0.499, 0.503) | +0.023, +0.034 |
| streaming LDA, no relay | 0.476 ± 0.005 | 0.497 (0.495, 0.499) | +0.020, +0.027 |

Three seeds agree with seed 0: on real photographs development is worth 2.5 points to ridge and streaming LDA behind
the relay and nothing to the word cells (without the relay it costs them 1.6). A photograph seen once is named
right twenty pictures later 0.89–0.93 of the time on the filters as born, 0.84–0.89 on the developed ones.

**Backprop of the same shape on photographs, seed 0** (`backprop_photos_full.log`): without the relay, at the best
of twelve settings on the first 10,000 (rate 0.003, batch 32: 0.316 there), 0.387 after 50,000; the word cells
without the relay 0.389 ± 0.009, with it 0.446 ± 0.006. Level, like for like without the relay; with the relay
the run is in work. **The best setting was the largest rate and the largest batch of the search, an edge**, so
the search goes on past it (`organic-photos-bp2`: rate 0.01 / batch 128 without the relay, batch 128 with it),
as the CIFAR reference's search went on past its smallest rate; the whole stream is run again if a wider setting wins.

**SAILnet on photographs, seed 0** (`sailp_code_s0.log`, `stream_photos_{sailp,sailpu}_s0.log`): 145 different
filters of 256. At unit length, after 50,000: word cells + relay 0.427, without 0.350; ridge + relay 0.474;
streaming LDA + relay 0.498 (as born on that seed 0.439 / 0.379 / 0.459 / 0.476; our hard rule 0.443 / 0.369 /
0.482 / 0.499). What I said: at least 180 different filters (wrong: 145); ridge and streaming LDA about 0.02
above as born (+0.015, +0.022: held); word cells within 0.01 of as born (−0.012: just outside). As developed (not
at unit length) it is worse everywhere (0.386 word cells + relay). The same pattern as our rule's: development
helps the second-order readers and not ours.

**A hypothesis, from five codes** (developed minus born, behind the relay; and how many directions the developed
code spreads over after the relay, the participation ratio read on 1,500 test pictures):

| code | directions after the relay, as born → developed | word cells + relay | ridge + relay |
|---|---|---|---|
| CIFAR at 32, our hard rule | ~790 → ~535 | +0.023 | +0.034 |
| CIFAR at 32, SAILnet at unit length | ~790 → ~497 | +0.017 | +0.025 |
| photographs, our hard rule | ~603 → ~393 | −0.001 | +0.025 |
| CIFAR enlarged, our hard rule | ~575 → ~354 | −0.022 | +0.009 |
| photographs, SAILnet at unit length (one seed) | 585 → 307 | −0.012 | +0.015 |

Ridge gains every time. The word cells gain only where the developed code still spreads over about 500 directions
after the relay, and the order of the five follows the count but for one pair. This is what the paper's account
of the relay predicts for a one-pass first-order reader: it learns along the strong directions and hardly along
the weak, and a developed code (its near copies) puts its variance into fewer directions than the relay, settled
on 6,000 pictures for 4,096 numbers, takes back out. It is a reading of five points, not a finding. **The test,
queued** (`organic-relaymore1`, `experiments/relay_more_probe.py`): the same codes of seed 0 with the relay settled
on 20,000 unlabelled photographs in place of 6,000, for the developed and the as-born cortex; nothing else changes.
**Said before:** if the hypothesis holds, the developed code spreads over clearly more directions after the new
relay and the word cells gain from development (developed above born by 0.01 or more); if neither moves, the
relay's estimate is not the reason and the next candidate is the reader itself (a first-order rule seeing each
picture once).

**The photo daemon** wasted most of its day: since midnight 6 batches written and 27 failed ("no reply after
retries", with no reason given), and since every attempt counts against the allowance, the day's share was gone at
04:02. Which adult fails, and why, was not in the log: `organic/adults.py` now says the model and the reason (the
HTTP code, or a timeout and after how long) in the failure, and annotate.py names the writer and the checker. A
logging change only; the photo daemon restarted (it sleeps until midnight); the text and curriculum daemons pick it
up when they next restart. Tonight's log will say which adult to look at.

**Ramp lives at 80,000** (first words / pages): 0.42 / 0.30, 0.35 / 0.25, 0.41 / 0.28. Reward lives at that age
0.45 / 0.33, 0.49 / 0.20, 0.48 / 0.28; plateau lives 0.53 / 0.14, 0.47 / 0.32, 0.49 / 0.33. No visible effect so
far; read whole at 120,000. `organic-commons`: 11,807 photographs in nine hours.

### 2026-11-26 09:10, backprop on photographs; the relay's sample size ruled out; the relay's floor as the next candidate

**Backprop of the same shape on photographs, seed 0** (`backprop_photos_full.log`): with the fixed relay (rate 0.001,
batch 32, the best of six with the relay on the first 10,000) **0.462** after 50,000 (0.146 / 0.344 / 0.395 at
500 / 5,000 / 10,000). The word cells behind the relay, filters as born: 0.446 ± 0.006 (seed 0: 0.439); ridge +
relay 0.461. So on photographs backprop with the relay is ahead of the word cells by two points at the end (one
seed) and behind early (500: 0.146 against 0.170; 5,000: 0.344 against 0.363). Without the relay the two are level
(0.387 against 0.389). The widened search (`organic-photos-bp2`): rate 0.01 / batch 32 → 0.262, rate 0.003 / batch
128 → 0.221 (both under the chosen 0.316); three runs to go.

**The photo stream is complete on three seeds** (seed 2's streaming LDA in): developed, streaming LDA + relay 0.499
± 0.004, without 0.495 ± 0.005.

**The relay on 20,000 photographs in place of 6,000** (`relay_more_ph_d_s0.log`, `stream_photos_ph_dm20k_s0.log`):
the developed code spreads over 396 directions after it (386 with 6,000), and the word cells read 0.441 (0.443
with the relay of 6,000). **What I said: if neither moves, the relay's estimate is not the reason. Neither moved.**
The number of pictures the relay settles on is ruled out.

**The spectrum of the codes themselves** (`experiments/spectrum_probe.py`, `spectrum_s0.log`; 4,000 codes of each,
seed 0). The relay levels a direction only if its variance is not far below 0.0005 of the largest; the
participation ratio of the levelled spectrum says over how many directions the code is spread once the relay has
done what it can:

| code | spread after the relay, as born → developed | directions above the relay's floor | word cells + relay, developed minus born |
|---|---|---|---|
| CIFAR at 32 | 1,597 → 917 | 594 → 423 | +0.023 |
| photographs | 1,103 → 593 | 360 → 280 | −0.001 |
| CIFAR enlarged to 64 | 933 → 518 | 323 → 238 | −0.022 |

Development roughly halves the spread in all three (×0.57, ×0.54, ×0.56): the developed filters put more of the
code's variance into its largest directions (the top ten hold 0.50 against 0.46, 0.58 against 0.57, 0.62 against
0.59). The word cells gain from development where the developed code still spreads over about 900 directions, and
not where it spreads over 500–600. Three points, one seed: a reading. Its mechanism is the relay's floor, which is
set relative to the largest variance: a developed code, whose largest direction is larger, has more of its
directions left under the floor. **The test, queued** (`organic-relayshrink1`): the same relay with a floor five
times lower (0.0001), for the developed and the as-born photo cortex. **Said before:** if the floor is what hides
the development from the word cells, the developed photo code spreads over clearly more directions with it and the
word cells gain from development (developed above born by 0.01 or more); ridge should change little. If the word
cells still gain nothing, the floor is not the reason and the reader itself is (the delta rule's step on
thousands of nearly equal directions). Either way this is a diagnosis, not a setting to adopt: the floor is a
hand-set constant, and if it matters, the answer is a relay that sets its own (the local circuit of queue E 28),
not a better number.

### 2026-11-26 09:55, a cochlea; the relay's sample size ruled out on both codes; the floor's prediction

**A cochlea** (queue E 32; `organic/cochlea.py`, a new organ not used by any life yet). The organic check: before any
learning, the inner ear splits sound by frequency along the basilar membrane, with bands that widen with frequency
(equivalent rectangular bandwidths, Glasberg & Moore 1990) and a compressive loudness (outer hair cells; Stevens'
exponent). So: 64 bands evenly spaced on the ERB-rate scale from 80 Hz to 7,600 Hz, a frame every 10 ms from 25 ms
of sound, each band's energy to the power 0.3. A fixed front end, as the retina's whitening is. Checked: tones of
200 / 1,000 / 4,000 Hz land in the bands centred at 187 / 1,014 / 4,081 Hz; silence gives 0.
**The videos' sound** (`experiments/world/video_audio.py`, service `organic-video-audio`): the same 120 seconds of
each kept Commons video, through the cochlea, ten sound frames under every picture frame →
`~/datasets/commons_video/audio_64.f16` and `audio.jsonl` (videos without sound marked). Of the first five raw
files, three had a sound track. This is the data for the first test of senses teaching each other.

**The relay on 20,000 pictures, the as-born code too:** 597 directions after it (585 with 6,000), word cells 0.439
(0.439). Sample size ruled out on both codes.

**The relay's floor, predicted by the spectrum before the run** (`spectrum_shrink1e-4_s0.log`): with the floor at
0.0001 of the largest variance, the developed photo code spreads over 1,000 directions after the relay (593 at the
benchmark's 0.0005), more than the developed CIFAR-at-32 code does at 0.0005 (917), where the word cells gained.
So if the reading of 09:10 is right, `organic-relayshrink1` should show the word cells gaining from development on
photographs.

**Backprop's widened search on photographs** (5 of 6 runs): every wider setting is worse than the chosen ones
(no relay: 0.262, 0.221, 0.204 against 0.316; relay, batch 128: 0.379 against 0.406). The chosen settings stand.

### 2026-11-26 11:10, the relay's floor (first half); two senses teaching each other, said before it runs

**The relay's floor, the developed photo code** (`organic-relayshrink1`, seed 0; relay settled on 20,000 photographs
at 0.0001 of the largest variance instead of 0.0005): the code spreads over 572 directions after it (386 at the
benchmark's relay; the spectrum had predicted about 1,000, so the levelled spectrum overstates the spread of the
codes themselves). Word cells + relay **0.452** against 0.443 (0.441 with 20,000 at the old floor); ridge + relay
0.481 against 0.482. So the word cells move by about a point and ridge does not move. Whether that makes a gain
from development waits for the as-born half (ph_rz1, running): as born at the old floor, word cells 0.439. One seed.
**The relay on 20,000 pictures, as born:** ridge + relay 0.460 against 0.459. Nothing moves, on both codes.
**Backprop's widened search on photographs, complete:** the last run (relay, rate 0.003, batch 128: 0.401) is also
below the chosen one (0.406). The chosen settings stand; seeds 1 and 2 at them are queued (`organic-photos-bp3`).

**Two senses teaching each other: the first probe** (queue E 32; `experiments/av_probe.py`). Kris's hypothesis is
that streams interconnected make a more reliable brain. Before any brain hears real sound, the question this can
answer on its own: does what the eye sees in a video carry what the ear hears at that moment, on videos never seen,
and can the senses learn that from each other by the local rules the brain already has?

The organic check. (1) Multisensory association is learned from what occurs together: neurons of the superior
colliculus in cats reared in the dark, or with sight and sound paired at random, do not come to integrate the two,
and come to integrate whatever pairing they were reared with (Wallace & Stein 2007; Xu et al. 2012; to verify).
(2) The two senses can be each other's teacher without labels: de Sa (1994), "learning classification with
unlabeled data", let each modality's units label the other's. (3) The hearing uses the eye's own rule:
winner-take-all Hebbian learning with a conscience on windows of the cochlea's output read as a picture (80 ms ×
8 bands), with its decorrelation; efficient codes of natural sounds give filters like the auditory system's (Smith
& Lewicki 2006; Carlson, Ming & DeWeese 2012). (4) The association is Hebb's rule (the running mean of the product
of the two codes) and the word cells' delta rule; after the relays decorrelate both codes, Hebb's rule comes close
to regression, which is one more reason the relay is there. Least squares on everything at once is the
reference. What the paradigm does here is learn both encoders by backprop on "do these belong together"
(Arandjelović & Zisserman 2017, "Look, Listen and Learn"); that reference is for later.

The material: 597 of the first 768 Commons videos have sound; titles naming an animation, a render, a time-lapse,
a game, an interview or a lecture are left out (47 of 1,356 kept videos have such titles; a rough count, the
deep categories hold more talking heads). A fifth of the videos is held out whole. One frame every two seconds and
the second of sound around it.

**What I expect, before it runs.** Which sound (the true second against another held-out video's, chance 0.5),
from sight: Hebb about 0.70 (0.62–0.80), the delta rule within 0.03 of Hebb, least squares at most 0.05 above.
When (the same video's sound 5 s or more away, chance 0.5): about 0.55; Commons sound is mostly steady within a
video (music, wind, an engine). Developed hearing above hearing as born by 0.02 or more; the cochlea's band means
alone below both. What (the word a video was fetched under, nearest class mean, balanced): sight above hearing;
sight and hearing together above sight by a point or more; the sound that sight predicts below sight. If "which
sound" sits near 0.5, Commons videos are the wrong material (music laid over pictures) and CORe50 has no sound:
then the next material is filmed sound with its picture, not a different rule.

### 2026-11-26 11:40, the relay's floor is not why the word cells miss development's worth

`organic-relayshrink1` complete (seed 0; relay settled on 20,000 photographs; photo stream, 50,000 pictures seen once,
4,000 tests):

| photo code, seed 0 | directions after the relay | word cells + relay | ridge + relay | seen once, 20 later |
|---|---|---|---|---|
| as born, floor 0.0005 (the benchmark) | 585 | 0.439 | 0.459 | 0.893 |
| developed, floor 0.0005 | 386 | 0.443 | 0.482 | 0.843 |
| as born, floor 0.0001 | 816 | 0.448 | 0.460 | 0.917 |
| developed, floor 0.0001 | 572 | 0.452 | 0.481 | 0.863 |

A lower floor lifts the word cells by about a point on both codes alike, and ridge not at all; the gain from
development stays where it was for both readers (word cells +0.004, ridge +0.021). **What I said before was wrong:**
I expected the word cells to gain a point or more from development once the developed code spread like CIFAR's
did. It now spreads over more directions (572) than the as-born code did at the old floor (585), and the word cells
still take nothing from development. So the spread after the relay is not the reason; the reading of 08:00 and 09:10
(the word cells gain only where the developed code stays spread) fits five codes and fails the sixth. One seed, but
the difference it was looking for is not there.

What is left is the reader. Ridge and streaming LDA gain two points from development on photographs and the word
cells gain nothing; on CIFAR at its own size all three gained. Ridge and LDA use the second moments of the code;
the word cells learn by the delta rule with a step that shrinks with use. The clean next step costs nothing new:
the nearest class mean through the relay (Hebbian running means of each word's code, no error, no second moments),
on both codes and three seeds (`organic-ncm1`, queued after the census). If it gains from development like ridge,
the delta rule's step is why the word cells do not; if it gains nothing too, what development adds on photographs
lives in the code's covariance, which only readers with second moments use.

A side reading worth keeping: the lower floor is better for the word cells on both codes (+0.009) and for how well
they keep a picture seen once (0.917 against 0.893 as born). The floor is a hand-set constant; a relay that sets its
own floor (the local circuit of queue E 28) is where that point belongs, not a new number.

### 2026-11-26 12:50, an ear that hears sound: the plan (Kris: no transcription, the ear develops its own cortex)

Kris, 12:50: "for audio what i want is not to transcribe to text then work on text similar to how words are just
bytes audio can be fed in the ear develop it's own cortex with interconnectivity and just work". The organic check
is easy here: it is how hearing works and how infants come to words. The cochlea splits sound by frequency before
any learning (organic/cochlea.py); auditory cortex develops its receptive fields from the sounds an animal grows up
with (rat pups reared with one tone over-represent it in A1: Zhang, Bao & Merzenich 2001, to verify); infants find
word forms in continuous speech by its statistics (Saffran, Aslin & Newport 1996) and come to their language's sound
categories by the distribution of what they hear (Maye, Werker & Gerken 2002, to verify). Nothing in that chain is
text. The same three steps, with rules the brain already has:

1. **Hearing cortex**: the eye's layer on the cochlea's output read as a picture (80 ms × 8 bands windows,
   decorrelated, winner-take-all Hebbian with a conscience), developed on unlabelled speech; then its own relay.
   Running already on Commons video sound (`experiments/av_probe.py`).
2. **Units from sound**: the byte ear's principle on the hearing cortex's stream: a predictor of the next 10 ms from
   the last few (a delta rule); a unit starts where its error jumps; each stretch's code goes to the unit that
   matches it, or makes a new unit when none matches well enough (as the gate's clusters are born). The ear's
   lexicon grows by use.
3. **Grounding**: the units heard in a spoken caption are the word cells' cues and the picture is their content, as
   today; the store and the gate unchanged.

Material: SpokenCOCO (people reading the COCO captions aloud; CC BY-SA; fetching, docs/WORLD.md), heard with the COCO
photographs we hold. The captions' text is used only to measure: which sound unit comes with which word, and how
well a caption is found from its picture and back. The paradigm's answer to the same question is visually grounded
speech learned by backpropagation (Harwath, Torralba & Glass 2016; Harwath et al. 2018: retrieval of the right
spoken caption among 1,000 for a picture), our reference row.

**What I expect, before building:** units found in sound will mostly be syllable-sized pieces, not words; a few
frequent words ("a", "of", "the", and object words said often, "dog", "pizza") will each have a unit that comes with
them in most captions that contain them; picture-to-caption retrieval by local rules will sit well under backprop's
numbers. The point is that the ear gets there without ever being given a letter.

### 2026-11-26 13:20, the reader's verdict, first seed; real video for the eye, said before it runs

**Nearest class mean through the relay on the photo stream, seed 0** (`organic-ncm1`): as born 0.419, developed
**0.401**. Development costs the purest Hebbian reader two points, while ridge and streaming LDA gain two (0.459 →
0.482, 0.476 → 0.499) and the word cells sit between (0.439 → 0.443). Of the two readings I wrote at 11:40 this is
the second: what development adds on photographs is not in the words' mean codes (those come closer together)
but in the code's second moments, which only readers that use them can take. The word cells' delta rule uses them
partly (a delta rule tends to least squares, slowly, one picture at a time), which fits their place between. Seeds 1
and 2 running. What follows if they agree: the reader, not the cortex and not the relay, is where the photo stream's
missing two points are; the candidates are a delta rule that keeps its step longer on the faint directions, or a
local reader of second moments (the streaming discriminant's form, as dendritic or interneuron circuits), each to
pass its organic check first.

**Real video for the eye: CORe50 in order against shuffled** (queue E 31 (b); `experiments/core50_trace_probe.py`).
CORe50 is downloaded (5.9 GB, CC BY 4.0) and being turned into 64 × 64 frames in order
(`experiments/world/core50_frames.py`). The probe is the one written into the queue on 2026-11-26 08:05: the same
frames developed in their order and shuffled, time the only difference. The first stage is the photo cortex as it
is; a second stage (the one of 2026-11-24's drift probe) develops on 4,000 fixations of four frames 100 ms apart from
the eight training sessions, in three arms: in order with the trace, shuffled with the trace, in order without it.
Read on the three held-out sessions (other backgrounds, other light): the nearest frame from another session, is it
the same object (chance 0.02) and the same kind (0.10); and the stream of 10 kinds (word cells, ridge, through
relays settled on COCO, never on CORe50).
**What I expect.** Same object elsewhere: the trace in order above the same stage without it by 0.02 or more, and
above the shuffled trace by more (the shuffled trace binds unrelated frames, so it should be the worst of the
three); the first stage alone between. The stream of kinds: within 0.01 for all; the drift probe's cost of the trace
(0.015 on stills) should not appear on video, where tolerance is what the test asks for. If the order makes no
difference, the trace at this level (3 × 3 places of the first stage) is too local for what video teaches, and the
next place for it is a stage that sees the whole view (as IT does).

### 2026-11-26 14:45, an ear that hears sound: the first design failed its smoke test; three levels instead

Smoke test of `experiments/sound_units_probe.py` as first written (600 SpokenCOCO recordings): units cut at peaks
of a next-frame predictor's error came 1.9 to a syllable (the "largest within 50 ms" rule fires at the window's own
pace, not the speech's), and a lexicon that founds a new unit below a vigilance filled its 2,000 places within 480
utterances at every vigilance tried (0.65, 0.75, 0.85): every stretch was new, nothing recurred. Two of my own
choices, two failures; rewritten closer to biology and to the byte ear, each level the rule one level down:
- **syllables by rhythm**: auditory cortex follows the slow loudness rhythm of speech, 4 to 8 a second (Giraud &
  Poeppel 2012, to verify); a stretch ends at a trough of the loudness and at silence;
- **syllable kinds by the eye's own rule**: 512 kinds, winner-take-all with a conscience, the step falling with a
  kind's wins (no vigilance);
- **words by the byte ear's rule**: counts of which kind follows the last one or two; a word starts where the next
  kind's uncertainty jumps up, and at silence (Saffran, Aslin & Newport 1996).
Smoke test of the new design (600 recordings, 64 kinds): **0.89 stretches a syllable**, words found 0.63 a written
word, two stretches long on average: the scales are right; too few held-out utterances to read word-likeness.
Running: the whole validation part (25,035 recordings: 20,028 to learn from, 5,007 held out; 512 kinds) →
out/bench/sound_units_val_s0.log. What I expect is as written at 12:50: syllable-sized kinds, some of them coming
with one frequent word ("a", "of", and object words said often); word-like words found well above the shuffled
count but most found "words" not words.

### 2026-11-26 15:45, the stream brain runs; two senses on 1,399 videos (seed 0, which sound)

**Kris, 15:15: "every neuron ticks and send info ... stream in stream out"** (docs/ASYNC.md). The first stream brain
(`organic/stream.py`): a 10 ms clock; populations that follow their input with their own time constants and pass on
only what changed; outputs as races to a threshold (the strongest drive crosses in about 1 / rate seconds, the rate
taken from what the act is known to do; noise lets a weaker one win). The eye: nine places of the current frame,
their centre-surround salience as drive, inhibition of return fading over a second, 30 ms blind in a saccade, the
fixated half of the frame through the photo cortex. Hearing: the cochlea's rows every 10 ms through the eye's own
layer developed on other videos' sound. A babbling mouth (habits, nothing linking it to the ear yet). One plastic
link: sight and sound by Hebb's rule while both stream.
**First run** (`experiments/stream_probe.py`, 3 Commons videos, 85 simulated seconds): 3.31 saccades a second,
fixations median 290 ms (quartiles 250–340; people's are about 200–400 and more skewed); 0.54 of saccades away from
the 50 ms after a new frame (chance 0.50: the eye moves by its own race, not on the world's clock); 2.21 sounds a
second, 0.53 of them while the world was loud (chance 0.50: the mouth ignores the world, as built); CPU 6.5 s a
simulated second on a crowded machine, most of it the sight–sound link updated every 10 ms. The rhythm's mean is
set (the fixation rate); its spread and its independence from the frames are the mechanics. Nothing learned yet but
the link. Next for it: the link updated at its own pace (cheaper), sound and sight driving the eye's race (a sound
pulls the eye: the audio-visual orienting of the colliculus), the mouth linked to the ear (babbling heard), then the
word cells as a population.

**Two senses, seed 0, which sound** (`experiments/av_probe.py`; 1,399 videos with sound, a fifth held out whole;
42,938 moments): the true second against another video's (chance 0.5):

| hearing | sight → sound: Hebb / delta / least squares | sound → sight: Hebb / delta / least squares |
|---|---|---|
| as born (random kinds) | 0.611 / 0.530 / 0.586 | 0.626 / 0.534 / 0.600 |
| developed (the eye's rule on sound) | 0.622 / 0.527 / 0.584 | 0.631 / 0.532 / 0.619 |
| the cochlea's band means alone | 0.600 / 0.527 / 0.579 | 0.607 / 0.534 / 0.591 |

Against the same video 5 s away: 0.50–0.51 everywhere (chance). **What I said before: Hebb about 0.70; delta within
0.03 of Hebb; least squares at most 0.05 above; developed above born by 0.02.** Measured: Hebb 0.61–0.63, below; the
delta rule far under Hebb (0.53: a step that falls with use, on 34,000 moments of two 4,096- and 1,024-number codes,
hardly moves); least squares *under* Hebb (the relays decorrelate both codes, so Hebb is already close to regression,
and regression overfits); developed hearing one point above born, born one point above the cochlea alone. So: sight and
sound on Commons video share something real but small, Hebb's rule finds it best, and the hearing's development adds
a little. One seed; seeds 1–2 queued; the word test of this seed still running.

### 2026-11-26 16:30, the ear that hears sound, first reading: the right scale, nothing recurs

`experiments/sound_units_probe.py` on SpokenCOCO's validation part (20,028 recordings heard, 5,007 held out, 1,793
speakers; 512 syllable kinds): **0.90 stretches a syllable**, words found 0.65 a written word, two stretches long on
average; but **18,877 different "words" in 5,007 utterances**: nearly every one found once. No syllable kind and no
word found comes with one written word in half its utterances (0 word-like, shuffled 0). What I said at 12:50:
syllable-sized pieces, yes; a few frequent words with their own unit, no.
**Why, as far as I can tell:** the same syllable said by different people lands in different kinds, so sequences of
kinds hardly ever repeat, and the byte ear's rule needs repetition. Two changes, each on biological ground:
1. **The ear adapts to the speaker.** Listeners hear a vowel relative to the voice it comes in (Ladefoged & Broadbent
   1957, to verify); auditory neurons adapt their range to the recent statistics of the sound (Dean, Harper & McAlpine
   2005, to verify). Each band of the cochlea is taken relative to its own running level over the utterance (its mean
   and spread), before the hearing cortex.
2. **Words by the eye's rule, not by exact sequences.** Kinds of two- and three-stretch windows (the codes of
   neighbouring syllables side by side), winner-take-all with a conscience, as the syllable kinds are; a word is a
   kind of such windows. Repetition is then likeness, not identity.
And a softer reading beside the strict one: for each kind, the written word it lifts most (how much more often that
word is in its utterances than in all), against the same with the kinds shuffled.

**Two senses, seed 0, the word test** (`av_probe_s0_what.log`, from the cached codes after the OOM): videos fetched
under 15 words, 114 held-out videos (cat 47, tree 12, dog 10, train 10, the others 1–7), 2,281 moments; the word by
the nearest class mean, balanced over words (chance 0.067): **sight 0.239; hearing developed 0.201, as born 0.191, the
cochlea alone 0.164; sight and hearing together 0.264; the sound that sight predicts 0.164.** What I said before:
sight above hearing (yes), both together above sight by a point or more (yes, 2.5), the sound sight predicts below
sight (yes). The order developed > as born > cochlea holds here too. The first hint in this project for Kris's view
that interconnected streams make a more reliable brain: two senses name a video better than either. One seed and few
videos a word; seeds 1 and 2 running (`organic-av2`).

**The reader's verdict, three seeds** (`organic-ncm1` complete): nearest class mean through the relay on the photo
stream, as born 0.419 / 0.422 / 0.421 (0.421 ± 0.002), developed 0.401 / 0.401 / 0.407 (0.403 ± 0.003). Development
costs the purest first-order reader two points on every seed, where ridge and LDA gain two and the word cells
nothing. Written into the paper's photo section with the two explanations ruled out (the relay's sample; its floor).
What follows for the learner (not done yet; each needs its organic check): a reader of second moments that is local,
or a delta rule that keeps learning along the faint directions longer.

### 2026-11-26 17:05, the stream brain babbles with a vocal tract and begins to imitate

`organic/vocal.py`: a source-filter vocal tract (glottal pulses at the voice's pitch; F1, F2 and a fixed F3 as
two-pole resonators in cascade, as in Klatt's 1980 synthesizer, much simplified; the lips' radiation). Checked: /i/
above /u/ at 2,265 Hz, /u/ above /i/ at 790–841 Hz (their second formants), 0.4 ms a vowel. In the stream brain
(`organic/stream.py`, switches `tract`, `habit_step`): each of 32 motor units is a gesture, a random place in the vowel
space; when the mouth's race fires, the gesture's sound joins what the ear hears; Hebb's rule keeps, for each gesture,
the mean hearing code while it sounded (the auditory–motor map; DIVA: Guenther, Ghosh & Tourville 2006); what is heard
drives the gestures whose learned sound matches it above the average gesture (covert imitation). Hearing: the eye's
rule on speech (SpokenCOCO), 8 band stretches. `experiments/babble_probe.py`, 300 s of babbling in silence (about two a
second, all 32 gestures heard), then 64 vowels at random places of the vowel space:

| | same voice (280 Hz, the child's) | another voice (140 Hz, an adult's) |
|---|---|---|
| the map, given a vowel at each gesture's place: picks that gesture | 29 of 32 (rank 1.1) | 13 of 32 (rank 2.4: its neighbours) |
| the next sound made, among the three gestures nearest the heard vowel | **0.22** (imitation off 0.06; chance 0.09) | **0.22** (off 0.06) |
| its rank among 32 by nearness | 14.1 (off 16.7; chance 16.5) | 11.7 (off 16.7) |

Two failures on the way, both mine: habit that grows with every gesture made let 14 of 32 gestures take all the
babbling (so the map covered half the space); and imitation taken relative to the best match alone was flat, since
every gesture's learned sound is much alike: taken above the average gesture (the filters' own response) it works.
**Reading:** babbling teaches the mouth what its gestures sound like, well within its own voice and partly across
another; a heard vowel triples the chance that the next sound is a near imitation. The bottleneck is now the race:
the imitation drive lasts as long as the hearing population's 50 ms, and a gesture already half-way to threshold
often wins first. Next: the drive from a slower trace of what was heard (echoic memory lasts seconds; the copy route
of organic/speech.py does this for text), and habits that come from what is heard (covert imitation), not from the
mouth's own repetition. One seed.

**Imitation, three seeds, and the echo** (`out/bench/babble_seeds.log` and the seed-0 runs above; 64 heard vowels a
seed and voice, both voices pooled):

| | imitation on | off |
|---|---|---|
| plain (the 50 ms hearing population): mean rank of the next sound among 32 (chance 16.5) | **13.1** | 16.3 |
| plain: the next sound among the three nearest gestures (chance 0.09) | **0.18** | 0.09 |
| with an echo (the last whole stretch heard, fading over 1 s): mean rank | 14.4 | 16.9 |
| with the echo: among the three nearest | 0.14 | 0.05 |

The map, every seed: 27–30 of 32 gestures recognised by their sound in the child's own voice, 10–13 in an adult's
(their picks at rank 2.4–3.3: neighbours). **Imitation is real on every seed and in both voices** (the next sound
three ranks nearer the heard vowel, twice as often among the three nearest), and smaller than seed 0 alone said (0.22
was the lucky end). **The echo adds nothing.** Two echoes tried: a fading average (the old sound mixes with the new:
imitation at chance) and the last whole stretch (as good as the plain version or a little worse). The echo stays
behind its switch, off. What limits imitation is then not how long the heard sound lasts; the next guesses are the
race (a gesture already half-way to threshold wins first) and the map across voices (the adult's vowels land on
neighbours). Habits from what is heard (`heard_habit`) are built and not yet tried.

**Two senses, seed 1** (`av_probe_s1.log`; another fifth of the videos held out, another hearing development): the
true sound against another video's, Hebb, sight → sound / sound → sight: as born 0.602 / 0.606, developed 0.607 /
0.608, the cochlea alone 0.582 / 0.582 (seed 0: 0.611 / 0.626, 0.622 / 0.631, 0.600 / 0.607); the same video 5 s away
at chance again. The word test (19 words, 128 held-out videos, chance 0.053): sight 0.186, hearing developed 0.136, as
born 0.117, cochlea 0.101, **sight and hearing together 0.206**, the sound sight predicts 0.155. **Two seeds now:**
both senses together name a video better than sight alone (+0.025, +0.020), and on both the hearing's own development
is worth something (word test +0.010, +0.019 over hearing as born; which sound +0.011, +0.004). Seed 2 running.

### 2026-11-26 20:45, babbling drifts toward the language heard (stream brain; exploratory, three seeds)

Infants' babbling comes to resemble the sounds of the language around them before they speak (de Boysson-Bardies
and colleagues, 1980s; to verify). `experiments/babble_drift_probe.py`: the stream brain with its vocal tract babbles
for 600 s while an adult (140 Hz) says vowels of one small language about every 1.5 s; habits grow only from what is
heard (`heard_habit` 0.01: a heard sound strengthens the habits of the gestures whose learned sound matches it), not
from the mouth's own repetition. Two languages of three vowels ("i a u", "e o y"), a brain on each, and one in
silence; measured in the last 200 s: the babbled gestures' mean distance (log formants) to each language's nearest
vowel. **No prediction was written before the first run: this is exploratory.**

| raised on (seeds 0 / 1 / 2) | to "i a u" | to "e o y" |
|---|---|---|
| silence (habits stay flat: top gesture 0.031 = 1/32) | 0.301 / 0.378 / 0.371 | 0.291 / 0.282 / 0.257 |
| "i a u" | **0.301 / 0.315 / 0.341** | 0.281 / 0.286 / 0.263 |
| "e o y" | 0.317 / 0.426 / 0.386 | **0.250 / 0.188 / 0.213** |

Each brain babbles nearer its own language than the other brain does on every seed (6 of 6); against silence the
drift is −0.060 toward "e o y" and −0.031 toward "i a u" (whose vowels sit at the corners of the vowel space, where
few of the 32 random gestures lie). Two leaks of mine on the way, both of the same kind: the habits fed on the
mouth's own voice (while the hearing population still held its tail), so the silent brain drifted at random too;
fixed by taking habits only while sound comes in from the world and not within 100 ms of one's own gesture (the
suppression of one's own voice). The 32 gestures are random places in the vowel space; nothing about vowels was
given but the tract's physics.

### 2026-11-26 21:55, two senses on three seeds: a correction

Seed 2 (`av_probe_s2.log`; 17 words, 125 held-out videos, chance 0.059): sight 0.254, hearing developed 0.114, as
born 0.115, cochlea 0.109, **sight and hearing together 0.218**, the sound sight predicts 0.200. **Together is under
sight alone on this seed.** Over three seeds the difference is +0.025, +0.020, −0.036: no gain established. I wrote at
19:52 and told Kris that both senses together name a video better than either, "two seeds now"; that was early, and
it does not hold. What holds on all three seeds:

| (Hebb, seeds 0 / 1 / 2) | sight → sound | sound → sight |
|---|---|---|
| hearing as born | 0.611 / 0.602 / 0.619 | 0.626 / 0.606 / 0.642 |
| hearing developed | 0.622 / 0.607 / 0.629 | 0.631 / 0.608 / 0.639 |
| the cochlea alone | 0.600 / 0.582 / 0.610 | 0.607 / 0.582 / 0.618 |

Sight and sound on Commons video share something real (0.60–0.64 against 0.5, the same video 5 s away at chance);
any hearing cortex beats the cochlea's band means (+0.009 to +0.024), and its development adds about a point on
sight → sound (+0.011, +0.005, +0.010) and nothing clear the other way. The word test is too thin to carry claims:
one word (cat) holds a third to a half of the held-out videos and most words have one to six. Joining the two codes
side by side for a nearest class mean is also the crudest of combinations; a learner that weighs each sense by how
much it carries is the fair test, with more videos a word (the Commons fetcher keeps adding them).

### 2026-11-26 22:25, real video for the eye, seed 0: time teaches this second stage nothing

`experiments/core50_trace_probe.py`, seed 0 (`out/bench/core50_trace_s0.log`); CORe50's three held-out sessions (other
backgrounds and light), the nearest frame from another session:

| code | same object (chance 0.02) | same kind (chance 0.10) |
|---|---|---|
| the first stage alone (the photo cortex) | 0.117 | 0.226 |
| second stage, frames in their order, with the trace | 0.116 | 0.203 |
| second stage, the same frames shuffled, with the trace | 0.119 | 0.210 |
| second stage, in order, no trace | 0.113 | 0.205 |

**What I said before (13:20): the trace in order above the stage without it by 0.02 or more, and above the shuffled
trace by more. Wrong:** the three arms are level (0.113–0.119) and none is above the first stage alone. Real time,
with objects turning in the hand, teaches this second stage nothing it does not learn from the same frames in any
order. The reading written before the run applies: a stage that looks at 3 × 3 places of the first is too local
for what video teaches (a turning object changes the whole view, not a 3 × 3 patch of it); the place for the trace
is a stage that sees the whole view, as inferotemporal cortex does (Li & DiCarlo 2008 changed IT cells by swapping
objects across saccades; Wallis & Rolls 1997 put the trace at the top of the hierarchy). Next for E 31: the trace in
a whole-view stage (on the relay's code: a population that sees the whole picture, learning by the same rule with
the trace), in order against shuffled. Seeds 1–2 of this probe and its streams are queued as they were. One seed.

**The trace in a whole-view stage, first try** (`experiments/core50_it_probe.py`, three seeds; 256 cells on the first
stage's relayed whole-view code of every tenth frame, half a second apart, one pass over 12,000 frames): same object
from another session 0.033–0.041 in every arm (order 0.035 / 0.033 / 0.041, shuffled 0.039 / 0.038 / 0.038, plain
0.034 / 0.034 / 0.033), same kind 0.134–0.146, against **0.117 and 0.226 for the code it reads**. The stage as built
throws away most of what it is given (256 winner-take-all cells, about 47 frames each, one pass), so the comparison
of orders says nothing either way: this is an inconclusive build, not a finding about time. What a fair test needs:
a stage that keeps what it reads (graded answers of many more cells, or the trace on top of the full code, e.g. as a
learned slow projection), and measures first what the trace is for (the same cells answering across a video's
frames), then whether that carries to another session. Left in the queue (E 31); the 3 × 3 second stage's seeds 1–2
and the streams keep running.

### 2026-11-26 23:10, the ear that hears sound finds word-like units (second reading)

`experiments/sound_units_probe.py`, SpokenCOCO's validation part (20,028 recordings heard, 5,007 held out, 1,793
speakers), with the three changes of 16:30: the ear adapted to each voice (each band relative to its level and
spread over the utterance), 8 band stretches instead of 4, and words as kinds of two- and three-syllable windows by
the eye's rule (1,024 kinds each). The transcripts are read only here, to measure. Held out, nothing learning:

| level | kinds heard in 20+ utterances | word-like (shuffled) | lift of the best word, median (shuffled) |
|---|---|---|---|
| syllable kinds (512) | 512 | 8 (0) | 4.48 (3.73) |
| words by the byte ear's rule | 353 | 5 (0) | 2.38 (2.09) |
| two-syllable kinds | 1,006 | **50 (0)** | 3.73 (2.83) |
| three-syllable kinds | 993 | **61 (0)** | 3.13 (2.53) |

Word-like: the kind's commonest written word is in half its utterances or more, where that word is in a fifth or
fewer. The strongest: "group" 0.94 of the kind's utterances (in 4% of all), "woman" 0.94, "people" 0.92, "person"
0.88, "next" 0.89, "sitting" 0.88, "table" 0.86, "street" 0.83, "top" 0.78. By lift, rarer words: a three-syllable
kind with "motorcycles" in 31% of its utterances (81 times its share), "computer" in 75% (48 times), "skateboard" 56%,
"walking" 64%, "laptop" 48%; two-syllable kinds with "hydrant", "giraffe", "umbrella", "airplane", "keyboard".
**From 0 word-like units in the first reading to 111**, with no text anywhere in the ear: a cochlea, the eye's own
rule on its output, adaptation to the voice, and the eye's rule again on neighbouring syllables. What I said at 12:50
("syllable-sized pieces; a few frequent words with a unit that comes with them in most captions that contain them"):
the units' utterances mostly contain their word (measured), how many of a word's utterances contain its unit is not
measured yet. Caveats: one seed; speakers are shared between the heard and the held-out utterances (a voice-kind
would show here only if it followed one word, which the 20-utterance floor makes unlikely: about three held-out
utterances a speaker); the measure is at the utterance, not where in the utterance the word is.
Next: SpokenCOCO's training part through the cochlea (running, about an hour; every training image is among our COCO
thumbnails) → do these sound units go with what the pictures show (the word cells with sound units as cues and the
photo cortex as content), against the paradigm's visually grounded speech.

**CORe50 seed 0, the stream of 10 kinds** (12,000 training frames seen once; 4,500 frames of the held-out sessions;
chance 0.10): word cells + relay / ridge + relay: first stage 0.363 / 0.373, second stage in order with the trace
0.374 / 0.383, shuffled 0.371 / 0.376, in order without it 0.365 / 0.374. The order is a point above shuffled for both
readers, inside a seed's noise; the same verdict as the nearest-frame reading. Seeds 1–2 queued.

**CORe50 seed 1** (`core50_trace_s1.log`): same object from another session: first stage 0.120, in order with the trace
0.109, shuffled 0.102, in order without it 0.106 (same kind 0.231 / 0.202 / 0.189 / 0.201). Two seeds agree: no arm of
the 3 × 3 second stage is above the first stage, and the order adds a point at most (0.109 against 0.102 here,
0.116 against 0.119 on seed 0). Seed 2 and the streams follow in the queue.

### 2026-11-27 02:25, the trace on top of the whole code (slow directions), said before it runs

The whole-view stage of 22:25 threw away what it read, so it could not test time. `experiments/core50_slow_probe.py`
keeps it: 256 linear cells read the first stage's relayed code (whitened by the relay) and learn by Hebb's rule on a
trace of their own answer (Földiák 1991), against what the cells together already give back (Oja's 1989 subspace
rule: dW = rate · trace · (x − Wᵀy)ᵀ, local to each cell but for the shared feedback). On whitened input, Hebb on a
trace finds the directions that change slowly (slow feature analysis, Wiskott & Sejnowski 2002; its derivation from
spike-timing plasticity, Sprekeler, Michaelis & Wiskott 2007; to verify); shuffled frames have nothing slow in them.
Three arms on the same frames, one pass (order, shuffled, no trace). Measured first what the trace is for (how alike a
frame's answer is to the next frame of its video, 5 s later, the same object elsewhere, another object of its kind,
another kind), then the nearest frame from another session.
**What I say before it runs:** in order the cells' answers are more alike across a video's frames than shuffled (by
construction if anything is learned at all); the test is the same object in another session: in order above shuffled
by 0.01 or more on two of three seeds. Whether 256 slow directions beat the 4,096 they read (0.117): I guess not.
Risk: 12,000 frames for 4,096 inputs is thin, and with one pass the cells may barely move (measured: how like their
start they still are).

**First reading (seeds 0 and 1, `out/bench/core50_slow_s012.log`; seed 2 running).** The slow stage learns (its cells
end 0.33–0.70 like their random start, kept apart: overlap 0.005) and in order its answers are a little more alike
across a video's frames than shuffled (0.5 s apart 0.623 / 0.618 against 0.615 / 0.609), but nothing carries to
another session: same object elsewhere, in order 0.103 / 0.100, shuffled 0.098 / 0.100, no trace 0.104 / 0.105,
against 0.117 / 0.120 for the code read. The prediction (order above shuffled by 0.01 on two seeds) fails on both.
A relay adapted to CORe50's own training frames (seed 0) makes everything worse (code 0.072; arms 0.064–0.072).
**What the measure of alikeness shows, and it is the finding:** in the first stage's code **another kind of object
filmed in the same session is more alike (0.151 / 0.147) than the same object filmed in another session (0.033 /
0.030).** The scene (background, light, the operator's hand) rules the whole-view code; within a video it never
changes, so the slowest thing in every video is the scene, and a slowness rule (any trace) raises exactly that
(same session, other kind: 0.177 in order, 0.172 shuffled, 0.157 without the trace). This is a blind spot of
learning from time with a still camera and a whole-frame eye, not of the trace: a child's eyes fixate the thing in the
hand, and the fovea gives it most of the cortex.

### 2026-11-27 02:55, the eye on the thing (CORe50 through a fixation), said before it runs

`experiments/core50_fovea_probe.py`: the same cortex (the photo benchmark's, unchanged) reads the fixated half of each
frame enlarged to fill the view (as the stream brain's eye does), with a relay settled on COCO thumbnails seen the
same way: the middle place (the object is held before the camera: a stand-in for pursuit), the place that stands out
most (the reflex's own pick), and the whole frame and the salient fixation side by side. **What I say before:** the
middle fixation lowers the scene's share (another kind in the same session less alike than now, relative to the same
object elsewhere) and lifts the same object from another session above the whole frame's 0.117 by 0.02 or more; the
salient pick less surely (it may land on clutter or the hand); the two side by side at least as good as the better.
If the middle fixation helps, the slow stage is tried again on it (CODE=centre).

**Seed 0** (`out/bench/core50_fovea_s0.log`; the slow stage on three seeds: `core50_slow_s012.log`):

| code (seed 0) | same object elsewhere (chance 0.02) | same kind (0.10) | alike: next frame | same object, other session | other kind, same session (the scene) |
|---|---|---|---|---|---|
| the whole frame | 0.117 | 0.226 | 0.563 | 0.033 | 0.158 |
| **the middle fixation** | **0.164** | **0.283** | 0.319 | 0.031 | **0.054** |
| the reflex's pick (stands out most) | 0.075 | 0.171 | 0.232 | 0.019 | 0.065 |
| whole and reflex's pick side by side | 0.102 | 0.204 | 0.397 | 0.026 | 0.112 |

**The eye on the thing: +0.047** on the same object from another session (0.164 against 0.117), the scene's share down
by two thirds (another kind in the same session 0.054 against 0.158). Prediction (+0.02 or more): held, one seed. The
reflex's pick does worse than the whole frame: in a still, centre-surround contrast lands on clutter, edges and the
hand, and jumps from frame to frame (next frame 0.232); the side-by-side code with it is worse than the whole frame
alone (prediction "at least as good as the better": failed). The middle is a stand-in for an eye that follows the
held object; the organic version is an eye drawn by what moves (the held object turns, the scene stays): `VIEWS=moving`
(the place that changed most in the last 100 ms), running on seed 0.
**The slow stage, three seeds, the whole frame** (the prediction of 02:25 fails): same object elsewhere in order
0.103 / 0.100 / 0.107, shuffled 0.098 / 0.100 / 0.099, no trace 0.104 / 0.105 / 0.107, the code read 0.117 / 0.120 /
0.118; order above shuffled by 0.005 / 0.000 / 0.008, never the 0.01 said, and level with no trace at all. **On the
middle fixation's code** (seed 0): in order 0.137, shuffled 0.130, no trace 0.137, the code read 0.164. With the scene
gone the trace still adds nothing the same cells learn without it, and 256 slow directions keep less than the 4,096
they read. The finding of the night is the fixation, not the trace. Queued (`organic-fovea-q`): the fixations of seeds
1 and 2, the stream of 10 kinds on them (word cells and ridge), the slow stage on the middle fixation, seeds 1–2.

**The eye drawn by what moves, seed 0** (`core50_fovea_moving_s0.log`): same object elsewhere **0.093** (same kind
0.194), its next frame alike 0.158 (it jumps: the operator's hand moves as much as the object), side by side with the
whole frame 0.107. Better than the salient pick (0.075), worse than the whole frame (0.117), far under the middle
(0.164). **So the night's result splits in two.** An eye on the held thing makes recognition across scenes much
better (one seed so far; seeds 1–2 queued); neither reflex we have finds the thing (contrast lands on clutter, motion on
the hand, both jump every frame). What the middle stands for, honestly: CORe50's frames are cropped to 128 × 128
around the object, so the middle is where the dataset's crop puts it, not where an eye of ours went. A child's eyes get
there by holding the thing before them (in toddlers' head-camera views held objects fill the middle: Yu & Smith 2012;
to verify) and by pursuit, which keeps a fixation on a moving thing and does not jump to every change; a learned value
of places (queue E 23) is the other road. Next for the eye (E 34): a fixation that persists and follows (pursuit),
measured by how often it lands on the dataset's middle, before any reading of recognition.

**Seed 1 agrees** (`core50_fovea_s1.log`): the middle fixation 0.164 against the whole frame's 0.120 (+0.044; seed 0
+0.047), the scene's share again down by two thirds (0.051 against 0.153); the salient pick 0.077; **the whole frame
beside the middle fixation adds nothing** (0.162): the periphery's code carries the scene, not the thing.

**Where an eye that follows lands** (`experiments/core50_pursuit_probe.py`, held-out sessions, all 44,972 frames at 20 a
second; measured before any code is read: how far the fixated half is from the middle, where the crop put the object):

| eye | within 8 px of the middle | mean distance | moves a frame |
|---|---|---|---|
| jumps to the place that changed most | 0.26 | 13.8 px | 9.1 px |
| pursuit (follows the motion in its own field, τ 100 ms) | 0.34 | 10.9 px | 1.5 px |
| jumps, motion against the view's own flow | 0.29 | 13.1 px | 10.5 px |
| **pursuit, motion against the view's own flow** | **0.45** | 8.8 px | 1.6 px |

Why plain motion misleads: the camera is hand-held, so the whole background moves (38% of all change falls in the
middle quarter of the frame, against 25% by area; the whole-frame centre of change is within 8 px of the frame's centre
59% of the time). Taking out the view's own flow (the best whole-pixel shift between frames, the job of the optokinetic
system and MST; to verify) and following instead of jumping brings the eye near the thing in 45% of frames. The
catch-up saccade (when the eye's own half moves less than the average place for 300 ms) never fired. **Reading:** the
eye on the thing is worth +0.045 on recognition across scenes (two seeds); reflexes alone (contrast, motion, motion
against flow, pursuit) get the eye there at best half the time. The other half is for a gaze that learns where looking
pays (queue E 23: a learned value of places), which is also the stream brain's road. Not pursued further tonight.

**Seed 2 agrees: three seeds now** (`core50_fovea_s2.log`): the middle fixation 0.168 against the whole frame's 0.118
(+0.050; seeds 0 and 1 +0.047, +0.044), the scene's share down by two thirds again (0.051 against 0.150), the salient
pick 0.077 (0.075, 0.077, 0.077), the whole frame beside the middle 0.162 (adds nothing, three seeds).

### 2026-11-27 04:48, what the middle fixation is worth to the word cells (stream of 10 kinds, first two seeds)

`bench_stream.py SET=core50` on the fixated codes, beside the whole frame's of 2026-11-26 (12,000 training frames seen
once, 4,500 tests from the held-out sessions, 10 kinds, chance 0.10; `stream_core50_c50{first,centre,salient}_s*.log`):

| code | word cells + relay, after 10,000 (s0 / s1) | ridge + relay (s0 / s1) | seen once, named 20 later (s0 / s1) |
|---|---|---|---|
| the whole frame | 0.363 / 0.347 | 0.373 / 0.368 | 0.897 / 0.900 |
| the middle fixation | 0.348 / 0.332 | **0.398 / 0.396** | 0.827 / 0.837 |
| the reflex's pick | 0.212 / … | 0.234 / … | 0.773 / … |

**Not what the nearest frame said.** The middle fixation lifts the linear readout of kinds by +0.025 / +0.028 (the
ridge, the reference), but the word cells name kinds *worse* on it (−0.015 on both seeds), and a frame seen once is
remembered less well 20 frames later (0.83 against 0.90). Why is not known yet. (A first reading, that the cells follow the last frames and neighbouring frames of a video are more alike on the whole frame, is wrong: the stream is shuffled, bench_stream.py permutes the training frames.) Two readings left, told apart by a cheap check: if nearest class mean (running means, no gradient, no covariance) also gains on the fixation, the word cells' delta rule (one full-size correction a frame) is what fails to take the gain; if it loses too, the gain needs a readout that weighs directions by how much they vary within a kind (the ridge does, means alone do not). Queued: `ARMS=ncm+relay` on the whole frame and the middle fixation, seeds 0–1 (`stream_core50_ncm_*`). Seed 2 and the reflex's pick on seeds 1–2 are running (`organic-fovea-q`).

**References of tonight's CORe50 entries, found on Crossref (2026-11-27 04:56; that they exist and where, not their
content: what I say they show is from memory until Kris or I read them):** Yu & Smith 2012, Embodied attention and word
learning by toddlers, Cognition, 10.1016/j.cognition.2012.06.016 (held objects fill the toddler's view); Lisberger 2010,
Visual guidance of smooth-pursuit eye movements: sensation, action, and what happens in between, Neuron,
10.1016/j.neuron.2010.03.027 (pursuit driven by image motion near the fovea); Wiskott & Sejnowski 2002, Slow feature
analysis: unsupervised learning of invariances, Neural Computation, 10.1162/089976602317318938; Sprekeler, Michaelis &
Wiskott 2007, Slowness: an objective for spike-timing-dependent plasticity?, PLoS Computational Biology,
10.1371/journal.pcbi.0030112 (Hebb on a trace of whitened input as slow feature analysis).

### 2026-11-27 04:57, the stream brain's eye drawn by motion and following it (two reflexes), said before it runs

Kris asked (2026-11-26) how fixations move and whether they move at all. In the stream brain (`organic/stream.py`)
the eye jumps three or four times a second among nine places, drawn only by how much a place stands out from its
surround, and stays still between jumps. Tonight's probes on CORe50 said what that costs: contrast alone lands on
clutter (0.075 on the same object elsewhere, against the whole frame's 0.117 and an eye on the held thing's 0.164),
and an eye that follows motion against the view's own flow is near the thing in 45% of frames against 26% for
jumps. **Two reflexes move into the stream brain, behind switches (default unchanged, checked by digest):**
- `motion_drive`: what moves draws the saccade too. The superior colliculus's map of where to look takes in motion
  and onsets as well as contrast (a priority map: Fecteau & Munoz 2006; to verify). The two sources are each taken
  relative to their own strongest and then added, the convention of the mouth's drives (no weight between them).
  Motion is the change against the view's own flow (the best whole-pixel shift of the frame before, within 3 px:
  the self-motion the optokinetic system and MST discount; to verify).
- `pursuit_tau`: between saccades the eye drifts toward the centre of that motion within its own field (the fixated
  half and a quarter around it), with time constant 100 ms, every 10 ms step; the view is coded again when the eye
  has moved 2 px. Pursuit is driven by image motion on and near the fovea (Lisberger 2010) and develops in the
  first months of life (to verify). A saccade puts the eye on a place; pursuit holds it there if the thing moves.
Nothing here is learned: both are reflexes, given as the retina is. **Measured** on CORe50's held-out sessions (all
frames at 20 a second, the brain's clock at 10 ms, three seeds of cortex and noise): where the eye is at each
coded frame (within 8 px of the middle, where the crop puts the object) and the code of what it is on, read as
before (the same object in another session, chance 0.02; the same relay for every eye). **What I say before:**
today's eye near the salient pick (0.07–0.08); with both reflexes above today's eye by 0.02 or more and within 8 px
of the middle in at least 35% of frames; reaching the whole frame's 0.117 I give even odds; the middle's 0.164 not.

### 2026-11-27 06:03, CORe50 on three seeds: what time teaches, and who takes the fixation's gain

**Time, three seeds, both second stages** (the same object from another session; the code each reads beside it):

| second stage | seed 0 | seed 1 | seed 2 | the code it reads |
|---|---|---|---|---|
| 3 × 3 winner-take-all, trace, in order | 0.116 | 0.109 | 0.113 | whole frame 0.117 / 0.120 / 0.118 |
| same, shuffled | 0.119 | 0.102 | 0.099 | |
| same, no trace | 0.113 | 0.106 | 0.102 | |
| slow directions on the middle fixation, in order | 0.137 | 0.142 | 0.138 | middle 0.164 / 0.164 / 0.168 |
| same, shuffled | 0.130 | 0.136 | 0.131 | |
| same, no trace | 0.137 | 0.138 | 0.143 | |

On the middle fixation the order beats shuffled frames on every seed, by the same small step (+0.007, +0.006, +0.007),
but **not plain Hebb with no trace at all** (0.000, +0.004, −0.005): what is consistent is that a trace over shuffled
frames *hurts* (it mixes frames of unrelated objects into one answer), not that the order helps. The trace does what
it is for inside a video: frames 5 s apart answer more alike in order (0.152 / 0.151 against no trace's 0.131 / 0.129,
seeds 1–2), so the cells do become slow, but that slowness does not reach the same object in another scene. Every
second stage keeps less than the code it reads. **Reading on three seeds:** with these rules and 12,000 frames, time
in video teaches slowness within a video and no recognition across scenes; the scene was the first reason (whole
frame), and with the scene gone (middle fixation) the trace still adds nothing a plain Hebbian stage does not.
What is left untried: many more frames (CORe50 has 120,000 for training at 20 a second; these were every tenth),
and the trace inside the cortex's own filters (Halvagal & Zenke 2023's rule, queue C 29a), not on top of them.

**Who takes the fixation's gain** (10 kinds; after 10,000 frames; seeds 0 / 1 / 2):

| reader | whole frame | middle fixation | the reflex's pick |
|---|---|---|---|
| word cells + relay | 0.363 / 0.347 / 0.349 | 0.348 / 0.332 / 0.344 | 0.212 / 0.204 / 0.217 |
| ridge + relay | 0.373 / 0.368 / 0.370 | 0.398 / 0.396 / 0.406 | 0.234 / 0.250 / 0.252 |
| nearest class mean + relay | 0.250 / 0.240 | 0.272 / 0.266 | |
| streaming LDA + relay | 0.383 / 0.372 | 0.406 / 0.400 | |
| word cells: seen once, named 20 later | 0.897 / 0.900 / 0.887 | 0.827 / 0.837 / 0.823 | 0.773 / 0.787 / 0.770 |

**Seed 0's answer to the check of 04:48: the means take the gain too** (nearest class mean +0.022, streaming LDA
+0.023, ridge +0.025), so it is not that the gain lies in second moments a first-order reader cannot use (the photo
section's story is not this one). **The word cells alone do not take it** (−0.015, −0.015, −0.005 on three seeds),
and their memory of a frame seen once falls on the fixated code on every seed (0.83 against 0.89–0.90). The word
cells learn by the delta rule with a full-size correction at each frame: strong recency, which is what gives them
their one-shot memory; a reader that leans on the last frames is hurt more when frames of the same kind differ
more from one another (the fixation's next frame is 0.32 alike against the whole frame's 0.56: the object turns and
fills the view), where running means average the turning away. To be checked, not believed: the cells with a
smaller correction (the plasticity-by-error switch they have) on both codes; seed 1 of the means is running.
**Queued 06:03 (`organic-cells-err`):** the word cells as they are in the lives (each correction scaled by the cell's
own recent error, `CELLS_PLASTIC=error`; the benchmark has used full-size corrections since 2026-11-19) on both codes,
seeds 0–1. What I say before: if recency is why the cells miss the gain, the scaled cells lose less on the fixation
than the full-size ones (or gain), and remember a frame seen once less well on both codes.

### 2026-11-27 07:11, the word cells with corrections scaled by their own error; the stream brain's eye, first seed

**The check of 06:03 answered on two seeds: recency at this scale is not why the cells miss the fixation's gain.**
The word cells as they are in the lives (each correction scaled by the cell's own recent error, `CELLS_PLASTIC=error`)
against the benchmark's full-size corrections, CORe50's 10 kinds after 10,000 frames (seeds 0 / 1):

| word cells + relay | whole frame | middle fixation | the fixation's change | seen once, 20 later: whole / middle |
|---|---|---|---|---|
| full-size corrections (the benchmark) | 0.363 / 0.347 | 0.348 / 0.332 | −0.015 / −0.015 | 0.897 / 0.900, 0.827 / 0.837 |
| scaled by the cell's own error (the lives) | 0.353 / 0.338 | 0.337 / 0.326 | −0.016 / −0.012 | 0.763 / 0.753, 0.687 / 0.670 |

Half of what I said came true: the scaled cells remember a frame seen once much less well (−0.13 to −0.17 on both
codes), so the switch does take away recency; but they lose as much on the fixation as before (−0.016 and −0.012
against −0.015 and −0.015), and a point overall. So the reason is elsewhere. The seed-1 means agree with seed 0's
(nearest class mean 0.240 → 0.266, streaming LDA 0.372 → 0.400; table of 06:03 filled in), so on two seeds every
reader but the word cells takes the gain. What the cells have that the means do not: the delta rule's
error-driven correction, and naming by the ear's units (a kind's name is said unit by unit and must come out whole).
**Next (a diagnostic, not a learner of the brain):** `delta+relay` in `bench_stream.py`, the cells' content rule
without the words (the same visual neurons, one cell for each kind, the same consolidation by use, answering with
the cell driven most), and how often the word cells say no kind's name at all. If the delta reader takes the gain,
the loss is in naming by units; if it loses as the cells do, it is the error-driven rule on this code.

**The stream brain's eye with its two reflexes, seed 0** (`core50_stream_eye.log`; said at 04:57 before it ran):

| eye | saccades a second | from the middle (px) | within 8 px | same object elsewhere | next coded frame (0.5 s) alike |
|---|---|---|---|---|---|
| today's (salience) | 3.1 | 14.9 | 0.21 | 0.071 | 0.105 |
| motion draws saccades | 3.0 | 14.5 | 0.23 | 0.082 | 0.076 |
| pursuit between saccades | 3.1 | 10.4 | 0.34 | 0.123 | 0.151 |
| both | 3.0 | 10.4 | 0.34 | **0.140** | 0.138 |
| the middle always (reference) | | 0 | 1.00 | 0.168 | 0.310 |

Against what I said: today's eye 0.071 (said 0.07–0.08); both reflexes +0.069 over it (said +0.02 or more), within
8 px of the middle in 34% of frames (said at least 35%: just short); above the whole frame's 0.117 (I gave even
odds) and below the middle's 0.168 (said not reached). Seed 1 so far agrees (today 0.080, motion 0.089). What does
the work is pursuit: motion alone moves the saccades little (within 8 px 0.21 → 0.23); following the moving thing
between saccades keeps the eye on it (frames 0.5 s apart answer more alike, 0.151 against 0.105) and doubles what is
recognised in another room. Both reflexes are old and well described (smooth pursuit, Lisberger 2010; saccades drawn
by motion), nothing in them knows CORe50 or where its crop puts the object; the reference arm does. The middle here
reads 0.168 rather than the fovea probe's 0.164 because every arm uses the relay settled through the salient pick.
One seed: the probe was killed for memory at 07:00 in seed 1's pursuit arm (each video's brain and the probe's stub
pointed at each other and were not freed; now freed at once, results unchanged); seeds 1–2 run in
`organic-stream-eye2`. Caveat for the reading: CORe50's objects are held by a hand that moves, so the thing that
moves is the held thing here; in a scene where the background moves the reflex would follow that.

**The time-variant streams, seed 2** (10 kinds, the 3 × 3 second stage; word cells / ridge): in order 0.373 / 0.389,
shuffled 0.370 / 0.389, no trace 0.374 / (running). Three seeds of the cells: order − shuffled +0.003, +0.001,
+0.003; order − no trace +0.009, −0.009, −0.001. The verdict of 06:03 stands.

### 2026-11-27 08:28, why the word cells miss the fixation's gain: the relay was evened out in another world

Three diagnostics on CORe50's stream of 10 kinds (10,000 frames, seeds 0 / 1 / 2), none of them a learner of the brain:

**1. A delta reader** (`delta+relay` in bench_stream.py: the word cells' content rule without the words: the same
visual neurons, one cell for each kind, the same consolidation by use, the cell driven most answers). It behaves as the
cells do, so naming by the ear's units is not the reason:

| reader | whole frame | middle fixation | change | seen once, 20 later |
|---|---|---|---|---|
| delta | 0.360 / 0.348 / 0.359 | 0.348 / 0.336 / 0.347 | −0.012 / −0.012 / −0.012 | 0.890 / 0.907 / 0.893 (whole) |
| word cells (06:03) | 0.363 / 0.347 / 0.349 | 0.348 / 0.332 / 0.344 | −0.015 / −0.015 / −0.005 | 0.897 / 0.900 / 0.887 (whole) |

**2. The visual neurons' second normalisation** (`core50_reader_norm_check.py`, `core50_reader_norm.log`): ridge on
the relayed code repeats the benchmark (0.373 / 0.368 / 0.370 whole, 0.398 / 0.396 / 0.406 middle), and ridge on what
the cells' visual neurons pass on (centred, at unit length again) gives the same to the third decimal: after centring,
frames differ in length by 1%. Not the reason.

**3. How even the code is in this world** (`core50_spectrum_check.py`, `core50_spectrum.log`). The relay evens out
the code's directions so that a delta rule seeing each moment once learns along the fine ones too (the reason it was
made, 2026-11-17); for CORe50 it was settled on COCO thumbnails. On CORe50's frames the relayed code is far from even
(participation ratio 131–137 of 4,096 on the whole frame, 282–291 on the middle fixation). Settled once more on the
stream's own 10,000 frames (no labels):

| | whole frame | middle fixation |
|---|---|---|
| delta, relay settled on COCO | 0.360 / 0.348 / 0.359 | 0.348 / 0.336 / 0.347 |
| delta, evened again on CORe50 | 0.356 / 0.364 / 0.360 | **0.398 / 0.400 / 0.409** |
| ridge, relay settled on COCO | 0.373 / 0.368 / 0.370 | 0.398 / 0.396 / 0.406 |
| ridge, evened again | 0.355 / 0.358 / 0.345 | 0.402 / 0.400 / 0.409 |

**On three seeds: with the code evened out in the world it reads, the word cells' rule takes the middle fixation's
gain in full** (+0.042, +0.036, +0.049 over the whole frame, against −0.012 before) and reaches ridge's level; on the
whole frame evening again changes nothing (what tells the kinds apart there lies along strong directions: the
scenes). So the cells did not miss the gain for anything in themselves; the relay had been evened out on another
world's pictures, and what tells held objects apart lies along directions that COCO's thumbnails leave weak.
This is the 2026-11-17 finding again, in a new world: a delta rule needs its input evened out *where it is*.

**Said before it runs (08:28): the relay as a brain would have it.** A brain has no second batch; its relay is a
circuit of interneurons that keeps learning while it is used (RelayCircuit, Lipshutz, Pehlevan & Chklovskii 2022; on
CIFAR it matched the batch relay, 2026-11-25). `experiments/core50_relay_learns_probe.py`: the circuit born random on
top of the relay settled on COCO, learning along the stream (its published rule, our step 1e-4, a change every 50
views, no labels), the delta reader learning from what it sends at each moment. The circuit only brings the
directions that vary more than average down to the average; it does not raise the weak ones. **What I say:** on
the middle fixation the delta reader with the circuit rises above the relay alone on all three seeds, to between
0.36 and 0.39 (short of the batch's 0.40, since the weak directions stay weak), and above the whole frame with the
circuit; on the whole frame the circuit changes it by less than 0.015. If the middle fixation does not rise, the
circuit's partial evening is not enough, and the next question is a rule that also raises the weak directions.

### 2026-11-27 08:29, the stream brain's eye on three seeds

`core50_stream_eye.log`, all arms (the same object from another session, chance 0.02; seeds 0 / 1 / 2):

| eye | within 8 px of the middle | same object elsewhere | next coded frame (0.5 s) alike |
|---|---|---|---|
| today's (salience) | 0.21 / 0.21 / 0.22 | 0.071 / 0.080 / 0.075 | 0.105 / 0.102 / 0.098 |
| motion draws saccades | 0.23 / 0.23 / 0.22 | 0.082 / 0.089 / 0.084 | 0.076 / 0.075 / 0.075 |
| pursuit between saccades | 0.34 / 0.34 / 0.36 | 0.123 / 0.126 / 0.125 | 0.151 / 0.149 / 0.147 |
| both | 0.34 / 0.34 / 0.34 | **0.140 / 0.126 / 0.145** | 0.138 / 0.136 / 0.137 |
| the middle always (reference) | 1 | 0.168 / 0.171 / 0.170 | 0.310 / 0.309 / 0.309 |
| (the whole frame, fovea probe) | | 0.117 / 0.120 / 0.118 | |

Against 04:57 on three seeds: today's eye in 0.07–0.08 (yes, all three); both reflexes +0.069, +0.046, +0.070 over it
(said +0.02 or more: yes); within 8 px of the middle 34% on every seed (said at least 35%: no, by a point); above the
whole frame on every seed (I gave even odds; seed 1 by 0.006 only); the middle not reached (yes). Pursuit is what
works (+0.050 on average); motion drawing the saccades adds +0.010 alone and +0.012 on top of pursuit, not on seed 1.
The eye still makes three saccades a second with pursuit; it follows the moving thing between them. **Adopted?** Not
yet into the lives: the stream brain is not the lives' brain. The reflexes stay behind their switches
(`motion_drive`, `pursuit_tau`; the default eye unchanged, by digest) until the stream brain names what it sees.

**09:22, two notes on the entry of 08:28.** (1) The word cells say one of the ten names every time (no kind's name
in 0.000 of 4,500 answers on both codes, seed 0; the rerun repeats 0.363 and 0.348 exactly): nothing is lost in
saying the name. (2) A caveat I did not write: the relay "evened again" was settled on the same 10,000 frames the
reader then learns from (without their labels), and the evenness I gave for it (2,265–2,493) is measured on those
frames, so it flatters; the accuracies are on the held-out sessions and stand. The honest form of the test is the
one now running: a circuit that learns along the stream sees each frame once, as the reader does. It is slower than
I thought (about an hour for a code and seed; the probe prints only at the end of each); seeds 1 and 2 were started
beside seed 0 at 09:22 (`organic-relaylearn-s1`, `-s2` → core50_relay_learns_s{1,2}.log).
References for it, found on Crossref at 09:24 (content from memory, to be opened before use): Benucci, Saleem &
Carandini 2013, "Adaptation maintains population homeostasis in primary visual cortex", Nature Neuroscience 16(6),
724–729, doi:10.1038/nn.3382 (as I remember it: shown a biased set of orientations, cat V1 adapts so that the
population's responses stay equal and decorrelated: the cortex evens itself out in the world it is shown); Sharpee et
al. 2006, "Adaptive filtering enhances information transmission in visual cortex", Nature 439, 936–942,
doi:10.1038/nature04519 (V1 filters change with the statistics of the stimulus set, over minutes).

### 2026-11-27 10:11, the control for "another world": evening again at home does not help

`core50_spectrum_check.py` with `SET=photos VARIANTS=ph_d` (`photos_spectrum.log`): the photo benchmark (33 kinds,
COCO and Commons photographs), whose relay was settled on COCO thumbnails, the first 10,000 pictures of its stream,
seeds 0 / 1 / 2:

| | at home (photos) | CORe50 whole frame | CORe50 middle fixation |
|---|---|---|---|
| how even the relayed code is (participation ratio of 4,096) | 511 / 528 / 534 | 131 / 136 / 137 | 282 / 290 / 291 |
| delta, the relay as settled | 0.386 / 0.395 / 0.391 | 0.360 / 0.348 / 0.359 | 0.348 / 0.336 / 0.347 |
| delta, evened again on the stream's own pictures | 0.379 / 0.380 / 0.373 | 0.356 / 0.364 / 0.360 | 0.398 / 0.400 / 0.409 |
| ridge, as settled → evened again | 0.407 → 0.374, 0.418 → 0.387, 0.411 → 0.373 | 0.373 → 0.355 … | 0.398 → 0.402 … |

At home the relayed code is two to four times as even as on CORe50, and evening it again on 10,000 pictures of the
stream costs the delta reader a little on every seed (−0.007, −0.015, −0.018) and the ridge more: a second evening
on few pictures adds noise where the first already did the work. So the gain on the middle fixation (+0.050 to
+0.064) is not something a second evening gives everywhere; it appears where the relay reads a world it was not
settled in. (Not explained: why the whole frame, the least even of the three, gains nothing. My reading that what
tells kinds apart there lies along strong directions is a guess, not measured.)
The relay circuit learning along CORe50's stream, first line (seed 0, whole frame): relay alone 0.360, with the
circuit 0.357 (said: a change under 0.015); the circuit helps early (0.270 against 0.252 at 1,000 frames). The
middle fixation is still running.

### 2026-11-27 10:49, the relay circuit on seed 0; the lives' own relay on each source they name, said before it runs

**The relay circuit learning along CORe50's stream, seed 0** (`core50_relay_learns.log`; delta on the relay alone /
with the circuit, after 1,000, 5,000, 10,000 frames): whole frame 0.252 / 0.270, 0.338 / 0.342, 0.360 / 0.357;
**middle fixation 0.251 / 0.260, 0.328 / 0.342, 0.348 / 0.371**. Against 08:28: the middle fixation rises to within
0.36–0.39 (0.371: yes) and above the whole frame with the circuit (0.357: yes); the whole frame changes by under
0.015 (−0.003; seeds 1 and 2: +0.004, +0.002: yes). The circuit's gain on the middle fixation grows along the
stream (+0.009, +0.014, +0.023): it is still learning at 10,000 frames, and it gives a little under half of what
the batch gives (+0.050). Seeds 1 and 2 of the middle fixation are running (the first unit was stopped after seed 0;
`organic-relaylearn-s1`, `-s2`).

**The same question in the lives** (`experiments/relay_by_source_probe.py`). The lives' cortex has one batch relay
(shrink 0.0005), settled once, and at first words they name pictures from three sources: COCO crops, CIFAR pictures
enlarged from 32 pixels, Commons photographs. For each: how even the relayed code is on 3,000 of its pictures; the
delta reader and a ridge after one pass over its lived pictures (held-out pictures of the source); and both with
the relay settled again on the source's own lived pictures where there are enough. **What I say:** the code is least
even on CIFAR (enlarged small pictures are the furthest from what the relay was settled on) and the delta reader
trails the ridge most there; settled again, the delta reader gains 0.02 or more on CIFAR and nothing on COCO crops
(±0.01). Commons has too few pictures (3,102 for 4,096 directions) to settle a relay on. If the three sources are
equally even and nothing gains, the lives' relay is at home in all of them and CORe50's lesson does not reach them.

### 2026-11-27 11:20, the lives' relay is at home in all three sources: what I said was mostly wrong

`relay_by_source.log` (the lives' cortex and world 4; one random order; held-out pictures of each source):

| source | lived / held-out pictures | relayed code's participation ratio on 3,000 (of 4,096) | delta | ridge | settled again: delta, ridge |
|---|---|---|---|---|---|
| COCO crops | 10,000 / 2,000 | 470 | 0.461 | 0.479 | 0.423, 0.428 |
| CIFAR (enlarged) | 7,206 / 794 | 399 | 0.630 | 0.671 | 0.630, 0.622 |
| Commons | 3,101 / 380 | 436 | 0.676 | 0.721 | (too few pictures) |

Against 10:49: CIFAR is the least even (yes, but by little: 399 against 436 and 470; CORe50 under its relay was
131–291); the delta reader trails the ridge most on CIFAR (no: 0.041 there, 0.045 on Commons, 0.018 on COCO crops,
and on the two small sources part of that gap is the number of pictures); settled again the delta reader gains
0.02 or more on CIFAR (**no: 0.000**) and nothing on COCO crops (**it loses 0.038**). The outcome I named as the
other one: the lives' relay is at home in the pictures they name, and CORe50's lesson does not reach them. A relay
settled a second time on a few thousand pictures costs more than it gives, as on the photo benchmark. Caveats: one
order; 7,206 pictures for 4,096 directions is thin for settling a relay (the ridge fell 0.05 with it), so this
does not rule out a gain from a relay that has seen far more of CIFAR; pages, the stage where the lives stop, are
not measured here (a page is four pictures in one view: another kind of picture again). Nothing changes in the
lives for this.

### 2026-11-27 11:21, naming from the stream brain's own eye, said before it runs

Two results of today meet here: the stream brain's eye with its two reflexes lands on the held thing often enough
to recognise it across rooms better than the whole frame (08:29), and the word cells' rule takes a fixation's gain
only when the relay is evened out on what that eye sees (08:28). So far the naming test used an eye that knew where
CORe50's crop puts the object. Now the eye is the brain's own: `core50_stream_eye_probe.py` with `SAVE=both`
watches the 400 training videos too (a new brain a video, as on the held-out ones), the frames the benchmark codes
are coded where the eye is, and the codes are kept as `VARIANT=c50eyeboth` (the relay settled on COCO through the
reflex's pick, as in that probe). Then the stream of 10 kinds (10,000 frames, shuffled as before): word cells,
ridge; and the delta reader with the relay as settled and settled again on the stream's frames
(`out/tmp/eye_naming_queue.sh` → core50_stream_eye_save.log, core50_spectrum_eye.log,
stream_core50_c50eyeboth_s{0,1,2}.log).
**What I say.** For reference, whole frame / middle: ridge 0.37 / 0.40; word cells 0.35–0.36 / 0.33–0.35; delta
settled again 0.36 / 0.40. The eye's code recognised across rooms at 0.137, between the whole frame's 0.118 and the
middle's 0.170, about a third of the way. So: ridge on the eye's code 0.375–0.39 (above the whole frame on all
three seeds, below the middle); the word cells with the relay as settled at or under the whole frame's (0.36 or
less: the same miss); the delta reader settled again 0.37–0.39, above the whole frame's on all three seeds. One
thing could turn it the other way: the eye is elsewhere than on the object in two frames of three, and those frames
(a fixated corner of the room, enlarged) may teach the readers less than the whole frame does; if the ridge is
under 0.37, that is what happened.

### 2026-11-27 11:53, the relay circuit learning along the stream, three seeds: what I said held

`core50_relay_learns{,_s1,_s2}.log` (the delta reader after 10,000 frames; seeds 0 / 1 / 2):

| | whole frame | middle fixation |
|---|---|---|
| the relay settled on COCO, alone | 0.360 / 0.348 / 0.359 | 0.348 / 0.336 / 0.347 |
| with the circuit learning along the stream | 0.357 / 0.352 / 0.361 | **0.371 / 0.370 / 0.372** |
| (the relay settled again in one batch, 08:28) | 0.356 / 0.364 / 0.360 | 0.398 / 0.400 / 0.409 |

Against 08:28, on three seeds: the middle fixation rises to within 0.36–0.39 (yes, all three: +0.023, +0.034,
+0.025); it is above the whole frame with the circuit (yes: +0.014, +0.018, +0.011); the whole frame changes by
under 0.015 (yes: −0.003, +0.004, +0.002). The circuit gives about half of what the batch gives, with each frame
seen once and nothing but its published local rule, and its gain was still growing at the end of the stream
(seed 0: +0.009, +0.014, +0.023 at 1,000, 5,000, 10,000 frames; seed 1: +0.010, +0.029, +0.034; seed 2: −0.008,
+0.022, +0.025). **With a relay that keeps learning, the fixation's gain reaches the word cells' rule: the
sign of the fixation's effect turns from −0.012 to +0.011–0.018.** What is not done: the word cells themselves
(the delta reader stands for them; it followed them within 0.004 on every code so far), more frames (CORe50 has
ten times these), and the circuit in place of the batch relay and not on top of it. The refactored eye probe
repeats seed 0's 0.140 exactly; the eye on the training videos is within 8 px of the middle in 38% of frames.

### 2026-11-27 12:41, naming from the stream brain's own fixations alone: worse than the whole frame (what I said was wrong); the fixation beside the whole view, said before it runs

`core50_spectrum_eye.log`, `stream_core50_c50eyeboth_s*.log` (10 kinds after 10,000 frames; seeds 0 / 1 / 2;
the eye with both reflexes, within 8 px of the middle in 38% of the training frames and 34% of the held-out ones):

| reader | whole frame | the eye's own fixations | middle fixation |
|---|---|---|---|
| ridge | 0.373 / 0.368 / 0.370 | **0.318 / 0.333 / 0.338** | 0.398 / 0.396 / 0.406 |
| delta, relay as settled | 0.360 / 0.348 / 0.359 | 0.289 / 0.293 / 0.296 | 0.348 / 0.336 / 0.347 |
| delta, relay settled again | 0.356 / 0.364 / 0.360 | 0.320 / 0.328 / 0.339 | 0.398 / 0.400 / 0.409 |
| word cells | 0.363 / 0.347 / 0.349 | 0.287 / 0.286 / 0.292 | 0.348 / 0.332 / 0.344 |

Against 11:21: I said the ridge on the eye's code would be above the whole frame (0.375–0.39). It is 0.03–0.05
*below* it on every seed. The outcome I named as the one thing that could turn it happened: in two frames of
three the eye is on something else (the hand, the room), and that frame, a corner of the scene enlarged, says less
about the kind than the whole frame does. The parts I had right are the small ones: the word cells miss as before
(under the ridge by 0.03–0.05), and settling the relay again lifts the delta reader to the ridge's level here too
(+0.031, +0.035, +0.043): the relay finding repeats on a third code.
Why the nearest-frame measure said otherwise (0.137 against the whole frame's 0.118): it asks whether a frame has
*one* near neighbour of the same object in another room, and the third of frames with the eye on the object find
one; naming asks every held-out frame, and averages over the two thirds where the eye was elsewhere. Both are
true; I read the first as a promise about the second.
**Said before it runs (`experiments/core50_views_together_check.py`):** an eye does not lose the whole view when
it fixates; the periphery stays and the fovea adds (in the lives the word cells already get the whole view and the
fixations). The readers get both codes side by side at each frame. **What I say:** whole + eye is at least the
whole frame for the ridge (it holds the whole frame) and gains little: +0.00 to +0.015; whole + middle gains about
what the middle alone did, to 0.40–0.42; for the delta reader with the relays as settled, whole + eye is within
0.01 of the whole frame, and with each part settled again 0.36–0.375. If whole + eye is *under* the whole frame
for the ridge, the eye's wandering code is noise that even a ridge pays for, and the fixations should be weighted
by something the brain has (where motion was, how surprised the cells are) before they are worth reading.

### 2026-11-27 13:18, the fixation beside the whole view: the brain's own eye adds, on three seeds

`core50_views_together.log` (10 kinds after 10,000 frames; seeds 0 / 1 / 2):

| reader | whole frame | whole + the eye's fixation | whole + middle fixation |
|---|---|---|---|
| ridge, relays as settled | 0.373 / 0.368 / 0.370 | 0.392 / 0.387 / 0.396 | 0.399 / 0.406 / 0.409 |
| delta, relays as settled | 0.360 / 0.348 / 0.359 | 0.368 / 0.375 / 0.366 | 0.381 / 0.372 / 0.375 |
| delta, each relay settled again | 0.356 / 0.364 / 0.360 | **0.404 / 0.404 / 0.414** | 0.421 / 0.425 / 0.432 |
| ridge, each relay settled again | 0.355 / 0.358 / 0.345 | 0.379 / 0.393 / 0.384 | 0.403 / 0.407 / 0.414 |

Against 12:41: whole + eye is at least the whole frame for the ridge (yes), gaining +0.00 to +0.015 (**no: more,
+0.019, +0.019, +0.026**); whole + middle to 0.40–0.42 (0.399, 0.406, 0.409: yes, at its lower edge); the delta
reader with the relays as settled within 0.01 of the whole frame (+0.008, +0.027, +0.007: two seeds of three); with
each part settled again 0.36–0.375 (**no: 0.404–0.414**, +0.040 to +0.054 over the whole frame). I was too low on
every count: the eye's wandering code, worse than the whole frame when read alone, adds to it when read beside it.
- **The stream brain's own eye, which follows what moves and knows nothing of the dataset, is worth +0.02 to the
  ridge and +0.04–0.05 to the word cells' rule once the relays are at home**, about two thirds of what an eye
  placed on the object by the dataset's crop gives (+0.065 to +0.072).
- With the relays settled again the delta reader is *above* the ridge on both pairs (0.40–0.43 against 0.38–0.41):
  the best naming on this stream so far, by the one-pass rule.
- What is still a stand-in in the bold row: the second settling is a batch on the stream's own frames (no labels);
  the delta reader stands for the word cells; the two codes are side by side for one reader, where the lives' word
  cells take, each for itself, the view that drives it most.
**Said before it runs (13:18): the same with nothing batch.** `core50_relay_learns_probe.py` with
`VIEWS=c50first+c50eyeboth`: a relay circuit for each code, learning along the stream, the delta reader learning
from the pair. On the middle fixation alone the circuit gave half of the batch's gain (11:53). **What I say:**
whole + eye with the circuits reaches 0.38–0.395 on all three seeds (the relays alone: 0.366–0.375), above the
whole frame with its circuit (0.352–0.361) by 0.02 or more.

### 2026-11-27 14:24, the ear's units against the photographs: chance, or almost (seed 0); why, said before it runs

`experiments/grounded_speech_probe.py`, seed 0 (`out/bench/grounded_s0.log`; the second run, six hours): the ear
developed on 20,000 spoken captions, 20,000 more heard each with its photograph (the bag of two- and three-syllable
kinds against the photo cortex's relayed code, Hebb's rule), then 1,000 photographs never seen with one caption each
never heard. No text anywhere.

| | photograph → its caption, R@1 / R@5 / R@10 | caption → its photograph | median rank (of 1,000) |
|---|---|---|---|
| own captions | 0.001 / 0.005 / 0.014 | 0.001 / 0.004 / 0.014 | 452 / 454 |
| captions shuffled among the photographs | 0.001 / 0.003 / 0.008 | 0.000 / 0.005 / 0.010 | 502 / 504 |
| chance | 0.001 / 0.005 / 0.010 | | 500 |

**A trace and no more.** The median rank moves from 500 to 452 both ways (the shuffled control stays at 502), so the
link holds something real; recall is at chance. What I said on 11-26 12:50 ("picture-to-caption retrieval by local
rules will sit well under backprop's numbers") was true and far too kind: this is not under the paradigm's numbers,
it is next to nothing. One seed; the two other seeds wait until the reason is known (each is six hours).

**Three things could be the limit**, and the run cannot tell them apart: (1) the cue: the ear's kinds (111 of 2,048
were word-like on 11-26; a caption's bag has 20 kinds, most of them not words); (2) the content: the photo cortex's
code of a whole 64 × 64 scene, which the caption describes by a few objects in it; (3) the link: Hebb's rule from
bags that were centred but never decorrelated (the sight side goes through its relay; I wrote on 11-26 09:55 that
Hebb comes close to ridge once both codes are decorrelated, and then built the link with one side only).
`experiments/grounded_diag_check.py` reads the run's bags back and fills a grid on the same captions and photographs:
the cue is the ear's bags or, as a measure only, the captions' written words as a bag (what an ear with perfect
words would give; nothing of it enters any brain); the link is Hebb as run, Hebb after a relay on the bags too, or
ridge (the reference, its regulariser chosen on the test pairs).

**What I say before it runs** (R@10, photograph → caption): written words with Hebb as run 0.02–0.05; with the bags
relayed 0.05–0.10, close to ridge (0.06–0.12); the ear's bags relayed or by ridge 0.012–0.025. So: the link gains
from a relay on both sides, the whole-scene code caps even perfect words near 0.1, and the ear's units are the
largest limit (sound well under words on every link). If words with ridge are also near chance, the content is the
limit and the next step is on the sight side (the fixation, 13:18), not the ear.

### 2026-11-27 14:31, the grid: the ear's units are the whole limit (seed 0)

`out/bench/grounded_diag_s0.log` (the same 20,000 + 1,000 captions and photographs; R@1 / R@5 / R@10 and the median
rank of 1,000; chance 0.001 / 0.005 / 0.010 and 500):

| cue | link | photograph → caption | caption → photograph | median rank |
|---|---|---|---|---|
| the ear's bags | Hebb as run | 0.001 / 0.005 / 0.014 | 0.001 / 0.004 / 0.014 | 452 / 454 |
| the ear's bags | Hebb, bags relayed | 0.001 / 0.005 / 0.008 | 0.001 / 0.004 / 0.009 | 478 / 480 |
| the ear's bags | ridge | 0.001 / 0.006 / 0.011 | 0.000 / 0.006 / 0.013 | 458 / 462 |
| written words (a measure only) | Hebb as run | 0.015 / 0.070 / 0.108 | 0.014 / 0.039 / 0.069 | 203 / 216 |
| written words | Hebb, bags relayed | 0.030 / 0.081 / 0.121 | 0.029 / 0.078 / 0.123 | 131 / 133 |
| written words | ridge | 0.026 / 0.090 / 0.152 | 0.021 / 0.084 / 0.141 | 90 / 102 |
| written words | Hebb, relayed, captions shuffled | 0.000 / 0.002 / 0.010 | 0.002 / 0.002 / 0.008 | 478 / 476 |

**Read.** With the captions' written words in the ear's place, the same photo code and the same Hebb link find the
caption at R@10 0.11, 0.12 with the word bags relayed too, against 0.15 for the best linear map: the sight side and
the local link are not what fails (a relay on both sides brings Hebb to four fifths of ridge and evens the two
directions out). With the ear's own bags no link finds anything, ridge included: **the ear's units are the limit,
all of it.** What I said: the ear as the largest limit, yes; the numbers for written words were too low on every
link (said 0.02–0.05, 0.05–0.10, 0.06–0.12; got 0.108, 0.121, 0.152), so I underrated our eye's code of a whole
scene and Hebb's rule; a relay on the ear's bags did nothing because there is nothing there to even out.
Caveats: one seed; ridge's regulariser is chosen on the test pairs (generous to it); written words are an ear no
one has, the paradigm's reference stays the spoken one.

**Next, said before it runs:** how much of the captions' words the ear's bags carry with the eye left out (ridge
from the sound bag to the bag of written words, a measure only). I say: the caption's own words among 1,000 at
R@10 0.03–0.08, and the words heard best are the frequent ones, most of them without a picture ("a", "of", "on",
"with"), with a few content words ("people", "sitting") among them.

**14:33, the ear's bags do carry words** (same log): from the sound bag alone a ridge finds the caption's own
written words among 1,000 at R@1 0.08–0.09, R@10 0.24–0.25 (median rank 86–88); of the 43 words in 30 or more test
captions, 20 are heard with a correlation above 0.3, and the best are content words: people 0.70, next 0.62, person
0.59, street 0.58, table 0.54, sitting 0.54, standing 0.53, baseball 0.52, group 0.51, small 0.49, woman 0.45,
holding 0.44, man 0.41, tennis 0.36. What I said (R@10 0.03–0.08, mostly words without a picture) was wrong twice:
the ear hears three times more than that, and what it hears best are things and what they do. So the words are in
the bags, the pictures follow from words, and yet the bags do not find the pictures.
**Said before the last measure:** (a) the bags' words sent on to the photographs (sound → predicted words by ridge
→ the link learned from true written words; a measure only, text is in both steps) reach R@10 0.02–0.04, median
rank near 350: above chance but far under true words, because (b) the frequent words the ear hears well do not
tell photographs apart: written words cut down to those 43 give R@10 under 0.04 by ridge.

### 2026-11-27 14:36, the ear hears the common words; the photographs are found by the rare ones (seed 0)

`out/bench/grounded_diag_sight_s0.log` (`PART=sight`; measures only, text in every step):

| cue for the photograph (ridge) | photograph → caption R@1 / R@5 / R@10 | median rank |
|---|---|---|
| written words, all 2,061 | 0.026 / 0.090 / 0.152 | 90 |
| the ear's bag → the words it predicts → the same map | 0.006 / 0.025 / 0.036 | 340 |
| the ear's bag, straight to the photograph (14:31) | 0.001 / 0.006 / 0.011 | 458 |
| written words, only the 43 said in 30+ of the 1,000 test captions | 0.008 / 0.027 / 0.047 | 295 |
| written words, only the 20 the ear hears best | 0.011 / 0.024 / 0.049 | 305 |
| written words, all but those 43 | 0.030 / 0.097 / 0.150 | 92 |

How well the ear's bag gives a word, by how often the word is said (correlation of predicted and true presence):

| the word is in … of the 1,000 test captions | words | median | above 0.3 | heard best |
|---|---|---|---|---|
| 30 or more | 43 | 0.29 | 20 | people 0.70, next, person, street, table, sitting, standing, baseball |
| 15–29 | 58 | 0.12 | 8 | top 0.58, walking, water, kitchen, bat, ball, couple, beach |
| 8–14 | 108 | 0.09 | 7 | pizza 0.54, background, grassy, computer, motorcycle, skateboard |
| 4–7 | 191 | 0.04 | 2 | racket 0.41, racquet 0.39 |

**Read.** What I said held this time: the bags' words sent on reach R@10 0.036 and a median rank of 340 (said
0.02–0.04, near 350), and the 43 common words alone give 0.047 (said under 0.04: a little more). The whole of the
retrieval is in the other words (0.150 without the 43, 0.152 with them). So the failure has a shape: **the ear has
units for the words said most, and a photograph is told from the others by the words said seldom** ("pizza",
"racket", "giraffe"), which the ear hears less the rarer they are (median 0.29 → 0.12 → 0.09 → 0.04). Where it does
hear a rare word (pizza 0.54, racket 0.41), it hears it as well as a common one: the ear's way works, its lexicon is
short. Two things follow from how the ear is built (`sound_units_probe.py`, second reading): 1,024 two-syllable and
1,024 three-syllable kinds for every stretch of running speech, most of them straddling two words, founded on the
first 1,024 stretches heard and then moved by a winner-take-all rule with a conscience that shares the wins
evenly: common stretches get the kinds, rare words share theirs. And a second, smaller thing: what the bags do
carry reaches the photographs through the words (0.036) and not straight (0.011): 20,000 pairs are too few for a
link from 2,048 noisy kinds to 4,096 directions; with cleaner kinds this should close by itself, to be measured.
**Not concluded:** that hearing more alone would do it; that the link is fine for sound (it is fine for words).
One seed; seeds 1–2 of this design are not worth six hours each: the design changes first.
**Next (queue E 32b):** a lexicon that grows by use: a kind is founded when a stretch is unlike every kind the ear
has (the word cells' own way of recruiting, with the match it asks set from what the ear's own kinds give, no
constant by hand), no cap of 1,024, more captions heard, and the ear's code made faster first (0.5 s a caption
now). Measured first without the eye and cheaply (the reading by how often a word is said, above), then against
the photographs. Literature to check before building: how infants come to word forms (transitional probabilities
between syllables, Saffran, Aslin & Newport 1996; words heard alone, Brent & Siskind 2001; to verify both).

### 2026-11-27 14:49, how a learner comes to a rare word form: what is known, and what our captions offer

**Literature** (a search by an agent with generic queries; every DOI below checked against its registry record,
abstracts read where marked in the agent's report; Kris opens each by hand before any of it is cited in a paper).
(1) Frequent sound sequences are stored first by infants too, words or not: 11-month-olds prefer frequent
two-syllable sequences and do not tell frequent non-words from frequent words (Ngon et al. 2013,
doi:10.1111/j.1467-7687.2012.01189.x). Our ear's fault is the infant's first state, not a bug of the rule.
(2) Transitional probabilities between syllables (Saffran, Aslin & Newport 1996, doi:10.1126/science.274.5294.1926)
hold in the laboratory but are fragile: infants fail when word lengths vary (Johnson & Tyler 2010,
doi:10.1111/j.1467-7687.2009.00886.x). The other account is chunking: attention-sized chunks kept if they recur,
lost otherwise, no statistics computed (PARSER: Perruchet & Vinter 1998, doi:10.1006/jmla.1998.2576; adults lose
the parts as the whole strengthens: Giroux & Rey 2009, doi:10.1111/j.1551-6709.2009.01012.x). (3) What brings a
word heard a few times: words said alone and **said again in close succession** (Brent & Siskind 2001,
doi:10.1016/S0010-0277(01)00122-6; two-year-olds learn a label when it is repeated across successive sentences:
Schwab & Lew-Williams 2016, doi:10.1037/dev0000125); utterance edges, which give one boundary for nothing (Seidl &
Johnson 2006, doi:10.1111/j.1467-7687.2006.00534.x); known frequent words that mark off what stands beside them
(Bortfeld et al. 2005, doi:10.1111/j.0956-7976.2005.01531.x); and a fast store beside the slow one: a new form is
held at once by the hippocampus and enters the cortical lexicon slowly, with sleep (Davis & Gaskell 2009,
doi:10.1098/rstb.2009.0111; adult evidence; contested in part: Kapnoula et al. 2015,
doi:10.1016/j.cognition.2014.09.007). (4) Voices: 64% of the tokens of an infant's frequent words come from one
talker (Bulgarelli, Mielke & Bergelson 2022, doi:10.1111/cogs.13075); at 7.5 months a form does not carry from a
man's voice to a woman's, at 10.5 months it does (Houston & Jusczyk 2000, doi:10.1037/0096-1523.26.5.1570).
Our ear hears 2,353 readers, never one twice in a row: harder than an infant's world. (5) That seeing the thing
helps find the word form in the speech is weakly supported in infants (adults: Cunillera et al. 2010,
doi:10.1080/17470210902888809; 8-month-olds not: Thiessen 2010, doi:10.1111/j.1551-6709.2010.01118.x).

**What our captions offer** (a count on the written captions of 40,000 photographs, a measure only): each
photograph has five captions by five readers, and a word said in one is said again in another of the same
photograph far above what unrelated captions would give, the rare ones too:

| the word is in … of all captions | words | said again for the same photograph (median) | if captions were unrelated |
|---|---|---|---|
| 3% or more | 41 | 0.64 | 0.19 |
| 1.5–3% | 57 | 0.71 | 0.08 |
| 0.8–1.5% | 92 | 0.64 | 0.04 |
| 0.4–0.8% | 148 | 0.58 | 0.02 |
| 0.1–0.4% | 500 | 0.36 | 0.007 |
| 0.02–0.1% | 1,291 | 0.26 | 0.002 |

("pizza" 0.98, "hydrant" 0.98, "scissors" 0.96, "panda" 0.96.) So the run of 14:24 threw away the one thing the
literature says brings rare words: it heard 20,000 captions of 20,000 different photographs in a random order,
nothing said twice within hours. A scene that is talked about for a while (its five captions in a row, the
photograph in view) is the close-succession repetition, here across voices.

**The design this points to (not built yet):** a fast store beside the slow kinds, as the lives already have for
sight: the stretches of the last captions are kept as they were heard; a stretch that is matched by one heard a
moment ago better than by anything the lexicon holds founds a kind from the two (chunks kept if they recur, lost
otherwise), and the kinds consolidate with use as now. No count of kinds set by hand. **Before building, the
premise on the sound side, said before it runs** (`experiments/ear_again_check.py`): for a two- or three-syllable
stretch of one caption, the best match among the stretches of another caption of the same photograph (another
voice) against the best matches in nine captions of other photographs: the same photograph's caption holds the
best match more often than one time in ten. I say 0.14–0.20 (chance 0.10), higher (0.25 or more) for captions that
share two or more written content words with it and at chance for those that share none. If it is at 0.10–0.12
overall, the stretch code does not carry a word across voices and the fast store has nothing to find: then the
code (voice, where a stretch is cut) comes first.

### 2026-11-27 14:57, a stretch is barely found again in another voice (seed 0, 600 photographs)

`out/bench/ear_again_s0.log`: for each window of one caption, how often the other caption of the same photograph
(another reader) holds the best match among ten captions (chance 0.100):

| window | windows | best match is in the same photograph's caption | no content word shared / one / two or more | best match, median (same / other) |
|---|---|---|---|---|
| one stretch | 8,055 | 0.130 | 0.118 / 0.126 / 0.144 | 0.108 / 0.102 |
| two stretches | 6,567 | 0.141 | 0.134 / 0.126 / 0.163 | 0.076 / 0.070 |
| three stretches | 5,497 | 0.133 | 0.120 / 0.129 / 0.148 | 0.060 / 0.056 |

**Read.** Above chance, and thin. What I said: 0.14–0.20 overall (got 0.13–0.14, the bottom of it or under), 0.25
or more where two content words are shared (got 0.15–0.16: wrong), chance where none is shared (got 0.12–0.13:
wrong; such captions still share the commonest words, "a", "man", "on", which I had left out of the count). If the
code carried a word across voices, captions that share two content words would have about a third of their
windows found again; they have a sixth. And the matches themselves are small (0.06–0.11 between codes at unit
length; the same photograph's best is a hundredth above another's): two readers saying the same word give
stretch codes that are nearly unrelated. By the rule I set at 14:49 this sits between its two cases, nearer the
second: **the stretch code across voices comes before a fast store**; a store that asks "was this heard a moment
ago?" would get one right answer in eight tries. The lexicon's kinds got their common words by averaging over
hundreds of voices, which a rare word never gets. One seed, one ear.
**This check is now the ear's quick measure** (four minutes, no text needed for its main number, no kinds): a
change to the stretch code is read here first.
**Said before the next three runs** (one thing changed each: no relay on the frame code; 4 band stretches instead
of 8; one mean code a stretch instead of its two halves): none reaches 0.20 on two-stretch windows; without the
relay 0.12–0.14 (everything more alike, no better told apart), 4 bands 0.14–0.16, one mean 0.14–0.15. If I am
right the loss is where these do not reach (how a voice shifts the spectrum; where a stretch is cut), and that is
next, from what is known of how hearing takes the voice out.

**14:58, is it the voice? said before it runs** (`MODE=voice`, after the three variants): 300 anchor captions; for
each, a caption by the same reader about another photograph that shares two or more written content words with it
(chosen by the text: a measure only), and one by another reader that shares as many; each against five captions
that share none (by the same reader; by five other readers), chance 0.167. I say: the same reader 0.28–0.38 on
two-stretch windows, another reader 0.19–0.22: most of what is lost is lost between voices. If the same reader is
near 0.2 too, the loss is in the stretch itself (where it is cut, how a word changes with its neighbours) and the
voice is not the first thing to mend.

**15:10, the three variants** (`ear_again_{norelay,bands4,onemean}_s0.log`; best match in the same photograph's
caption, windows of one / two / three stretches; two-stretch windows where two or more content words are shared):

| the stretch code | 1 / 2 / 3 stretches | two or more shared (2 stretches) |
|---|---|---|
| as it is (relay, 8 bands, two halves) | 0.130 / 0.141 / 0.133 | 0.163 |
| no relay on the frame code | 0.138 / 0.152 / 0.143 | 0.176 |
| 4 band stretches | 0.130 / 0.144 / 0.138 | 0.171 |
| one mean code a stretch | 0.130 / 0.135 / 0.123 | 0.152 |

As said, none reaches 0.20 and none changes the picture (no relay 0.152, said 0.12–0.14: a little above; 4 bands
0.144, said 0.14–0.16; one mean 0.135, said 0.14–0.15: a little under). Two small things: the ear's relay does not
help a stretch be found again (without it a point more on every window: evening the frame code out does nothing
for telling a word across voices, unlike for the eye); the two halves are worth a point. One seed: differences of
a point are not findings. The loss is elsewhere; the voice measure runs.

### 2026-11-27 15:19, it is mostly the voice (seed 0); and the top reader has ten hours of speech

`out/bench/ear_again_voice_s0.log` (300 anchor captions; the captions that share content words share 2.3 on
average; the sharing caption holds a window's best match of six captions, chance 0.167):

| window | the same reader, another photograph | another reader |
|---|---|---|
| one stretch | 0.303 | 0.212 |
| two stretches | 0.335 | 0.229 |
| three stretches | 0.340 | 0.218 |

**Read.** What I said held (the same reader 0.28–0.38: 0.335; another reader 0.19–0.22: 0.229, a little above).
Above chance, a stretch is found again +0.17 in the same voice and +0.06 in another: **two thirds of what the
stretch code carries of a word is lost between two voices.** The rest of the loss is within a voice (a third of
the windows found again where two words in ten are shared: the cut of the stretches, a word's neighbours): not
measured apart yet. One seed.
**What biology does about the voice** (14:49's literature): it does not start by solving it. An infant's frequent
words come 64% from one talker, and at 7.5 months a form learned in one voice is not known in a voice of the other
sex; that comes at 10.5 months. Our ear was given 2,352 readers from its first caption, never the same one twice
in a row. SpokenCOCO has the other world too (a count): the reader with most captions read 11,054 of them (9.9
hours of speech, 10,670 photographs), the next two about 10,000 each; half of all captions are by 100 readers.
**Next, said before it runs: an ear that grows up in one voice** (`READER=top` in
`experiments/grounded_speech_probe.py`: the top reader's captions only; the ear develops on 4,670 of them, 5,000
more are heard each with its photograph, 1,000 test pairs; everything else as the run of 14:24, the lexicon still
1,024 + 1,024 kinds). Read by the diagnostic of 14:36 (how well a word is heard by how often it is said), beside
the many-voices run cut down to the same 5,000 captions for its ridge (a fair row, to be made from its saved
bags). I say: in one voice the rarer words are heard about twice as well (words in 15–29 of the 1,000 test
captions: median 0.12 → 0.22–0.30; in 8–14: 0.09 → 0.15–0.22; the commonest about the same, 0.29 → 0.30–0.40),
and the photographs are found a little (R@10 0.02–0.04 from the bags, against 0.011–0.014). If the rare words are
no better in one voice, the lexicon's size and rule are the limit before the voice, and the fast store comes
first after all.

### 2026-11-27 15:19, the fixation beside the whole view with nothing batch: what I said held (three seeds)

`out/bench/core50_relay_learns_eye_s{0,1,2}.log` (CORe50's stream of 10 kinds, 10,000 frames, one pass; the whole
frame and the stream brain's own fixation side by side, each code through its relay as settled on COCO and then
through a relay circuit that keeps learning along the video, Lipshutz, Pehlevan & Chklovskii's local rule; the
delta reader learns from the pair as it comes; circuits held still for each reading):

| frames seen | relays alone (seeds 0 / 1 / 2) | with the circuits learning |
|---|---|---|
| 1,000 | 0.253 / 0.268 / 0.266 | 0.269 / 0.293 / 0.281 |
| 5,000 | 0.346 / 0.336 / 0.342 | 0.371 / 0.356 / 0.362 |
| 10,000 | 0.368 / 0.375 / 0.366 | **0.387 / 0.386 / 0.394** |

**Read.** Said at 13:18: 0.38–0.395 on all three seeds, and 0.02 or more above the whole frame with its own
circuit (0.357 / 0.352 / 0.361, 11:53): got 0.387 / 0.386 / 0.394, above it by 0.030 / 0.034 / 0.033. Both held.
So with nothing computed in a batch and nothing told about the dataset (an eye that follows what moves, relays
that learn while used, a reader with the word cells' rule), the brain's own fixation is worth three points of
naming beside the whole view, on every seed and at every point of the stream. The batch version (each relay
settled again on the stream's frames) had 0.404 / 0.404 / 0.414: the circuits are at half of that gain after
10,000 frames, as they were for one code (11:53), and the gap to the relays alone is still there at 10,000.
Still a stand-in: the delta reader for the word cells, the two codes side by side for one reader (in the lives a
word cell picks the view that drives it most); 10,000 frames of ten kinds of object held in a hand.

**15:28, is the voice a shift along the bands? said before it runs** (`MODE=voice SHIFTS=-3,...,3 PHOTOS=120`): a
longer or shorter vocal tract moves the formants together, on the cochlea's scale a shift of a few bands (about
three between a man and a woman, by my arithmetic on our 64 bands). For the other reader's caption, and equally
for each of the five that share nothing, the bands are moved by the shift (−3 to +3) that makes its windows match
the anchor's best; then scored as before. I say it helps little: another reader 0.229 → 0.23–0.25. A voice
differs from another in more than a shift (pitch, tilt, rate, how a sound is made), and the hearing layer already
averages over neighbouring bands. If it reaches 0.28 or more, a code that tolerates the shift is the route to
other voices; if not, the brain's other ways are (the literature check on talkers is running).

### 2026-11-27 15:38, how brains deal with another voice: what is known

A second search by an agent (generic queries; DOIs checked against the registry; where it read the abstract and
where it reports from memory is in its report, kept in this session; Kris opens each by hand before any is cited
in a paper). Four routes, and what each needs:
1. **The input adapted to the talker** (context): a vowel is heard against the long-term spectrum of the second or
   two before it (Ladefoged & Broadbent 1957, doi:10.1121/1.1908694; also for non-speech: Stilp et al. 2010,
   doi:10.3758/APP.72.2.470); in human auditory cortex (parabelt, superior temporal gyrus) a vowel's first formant
   is coded relative to the talker's range (Sjerps, Fox, Johnson & Chang 2019, doi:10.1038/s41467-019-10365-z).
   It needs no learning and it is partial. Our ear's band-by-band adaptation over the utterance is roughly this.
2. **A code that tolerates the shift** (vocal-tract length as a shift on the log-frequency axis): vowels stay
   recognisable far outside human sizes (Smith et al. 2005, doi:10.1121/1.1828637); the size is represented beside
   the message in thalamus and non-primary cortex, not thrown away (von Kriegstein et al. 2007,
   doi:10.1016/j.cub.2007.05.061); six-month-olds carry a vowel from a man's voice to a woman's and a child's at
   once (Kuhl 1979, doi:10.1121/1.383639). No direct neural evidence of a shift-invariant code was found.
3. **Many tokens kept with their voices** (exemplars): a word repeated in the same voice is recognised better at
   every lag (Palmeri, Goldinger & Pisoni 1993, doi:10.1037/0278-7393.19.2.309; Goldinger 1998,
   doi:10.1037/0033-295X.105.2.251); knowing a voice helps with new words in it (Nygaard & Pisoni 1998,
   doi:10.3758/BF03206860). In infants the variety must come while the form is learned: varied tokens give forms
   that carry over, uniform ones do not (Singh 2008, doi:10.1016/j.cognition.2007.05.002); eight alternating voices
   allow segmentation and transfer to a new voice, two do not (Graf Estes & Lew-Williams 2015,
   doi:10.1037/a0039725); many talkers let 14-month-olds learn similar-sounding words (Rost & McMurray 2009,
   doi:10.1111/j.1467-7687.2008.00786.x). Contested at the edges: with fluent parental speech 7.5-month-olds do
   carry a word from mother to father (van Heugten & Johnson 2012, doi:10.1044/1092-4388(2011/10-0347)), and
   talker variety hurt 8-month-olds' linking of word and object (Bulgarelli & Bergelson 2022,
   doi:10.1111/infa.12452).
4. **The lexicon teaching the ear** (a known word with an odd sound retunes the sound: Norris, McQueen & Cutler
   2003, doi:10.1016/S0010-0285(03)00006-9): needs a lexicon; seen from 18–20 months.
The agent's reading, and mine: no study sets the four against each other; the first *learned* route in development
is the third: several tokens of one form from differing voices, **plus a cue that they are the same form** (a
shared referent, a repetition). Not found: any account built on the same word repeated across talkers in close
succession, though that is what an infant's talk about one thing offers, and what our five captions of one
photograph are. So the two halves of today meet: the photograph in view is the cue that the next reader's stretch
may be the same form, and the form that results has several voices in it from its first day. What stands in the
way was measured at 14:57: across voices the best match is right one time in eight to ten, too thin to found
kinds on. One voice first (running), or a code that tolerates the shift (being measured), may thicken it.

**15:41, the voice is not a shift of the bands** (`ear_again_shift_s0.log`, 120 anchors, chance 0.167; windows of
one / two / three stretches): the same reader 0.334 / 0.372 / 0.397; another reader 0.208 / 0.238 / 0.229; another
reader with its bands moved to fit 0.218 / 0.218 / 0.217. Moving the bands gains nothing (the captions that share
nothing gain as much from their own best shift). I said "little, 0.23–0.25": it is none, 0.218. So a
shift-tolerant code is not where the two thirds are, at least not on top of this hearing layer; the second route
of 15:38 is set aside, not refuted (the shift was applied to the cochlea's bands after the ear's adaptation, one
shift a caption, 120 anchors, one seed). What remains for other voices is the third route, tokens from several
voices held together by what they are said about, and it needs matches less thin than today's. The one-voice
run will say what a lexicon is worth when the voice is taken out of the question.

### 2026-11-27 16:41, an ear that grows up in one voice hears the rare words and finds the photographs (one reader)

`out/bench/grounded_onevoice_s0.log`, `grounded_diag_onevoice_s0.log` (the reader with most captions: the ear
develops on 4,670 of hers or his, 5,000 more heard each with its photograph, 1,000 test pairs never heard or seen;
the same ear, the same 1,024 + 1,024 kinds, no text) beside `grounded_diag_sub5000_s0.log` (the many-voices run of
14:24 with its link cut to 5,000 captions: the fair row; its ear had heard 20,000 captions, four times more).

| | many voices (2,352 readers) | one voice |
|---|---|---|
| **photograph → its caption among 1,000, from the ear's bags, Hebb** R@1 / R@5 / R@10 | 0.000 / 0.005 / 0.015 | **0.009 / 0.029 / 0.048** |
| caption → its photograph | 0.002 / 0.005 / 0.013 | 0.011 / 0.029 / 0.053 |
| median rank (chance 500) | 492 | **318** |
| the same with captions shuffled, R@10 | 0.015 | 0.005 |
| from the ear's bags by ridge, R@10 | 0.017 | 0.049 |
| written words in the ear's place (a measure only): Hebb / Hebb relayed / ridge, R@10 | 0.065 / 0.071 / 0.097 | 0.067 / 0.077 / 0.099 |
| the caption's own written words among 1,000 from its bag (ridge; a measure): R@1 / R@10, median rank | 0.057 / 0.170, 158 | **0.366 / 0.641, 3** |
| words heard, correlation median: said in 30+ / 15–29 / 8–14 / 4–7 of the 1,000 test captions | 0.20 / 0.07 / 0.05 / 0.03 | **0.49 / 0.42 / 0.22 / 0.10** |
| … words heard above 0.3 in those bands | 14 / 5 / 2 / 0 | 26 / 39 / 46 / 28 |

In one voice the best-heard words are no longer only the common ones: "fire" 0.90, "baseball" 0.87, "laptop" 0.84,
"pizza" 0.83, "kitchen", "bathroom", "motorcycle" 0.83, "hydrant" 0.91, "computer" 0.81, "frisbee" 0.73,
"vegetables" 0.81.

**Read.** What I said at 15:19 was right in direction and too low nearly everywhere: rarer words "about twice as
well" (15–29: said 0.22–0.30, got 0.42, six times the fair row; 8–14: said 0.15–0.22, got 0.22; commonest: said
0.30–0.40, got 0.49), photographs "a little, R@10 0.02–0.04" (got 0.048 / 0.053, shuffled 0.005). **With the voice
taken out of the question, the same text-free ear with the same short lexicon finds a caption's photograph five
times above chance by Hebb's rule alone, 70% of what the written words give through the same link (0.048 against
0.067), and gives back a caption's own words at rank 3 of 1,000.** So the lexicon's size and rule were not the
first limit: the voice was. The 14:36 reading ("the ear's lexicon is short") was true of an ear fed 2,352 voices;
most of that shortness was kinds spent on, and blurred by, voices. This is how an infant's ear starts (most words
from one talker, 14:49).
**Caveats.** One reader, one seed: the second and third readers by captions read are running (`organic-onevoice-
top2`, `-top3`), three readers being the three seeds here. The test captions are in the same voice as the ones
learned from (that is the claim: within a voice; nothing is said yet about a new voice). The reader's recordings
may share a room and a microphone, which a many-voices ear cannot use; the shuffled row (0.005) shows the link is
about the captions, not the recording. A relay on the bags hurts here (0.022 against 0.048): 5,000 bags are too
few to even 2,048 directions out, not a finding about relays.
**What follows, to be said before each is run:** (1) three readers; (2) how far a one-voice lexicon carries to a
voice never heard (a reader's ear, another reader's test captions: I expect little, as at 7.5 months); (3) the
second voice: a lexicon grown in one voice that then hears others say the same things about the same photographs
(the third route of 15:38, with the photograph as the cue that the forms are the same); (4) the fast store for
rare forms within the voice.

**16:45, how far a one-voice ear carries to a voice it never heard, said before it runs** (`OTHER=top2` in the
grounding probe: the top reader's ear and link as they are, nothing learning, and 1,000 captions by the second
reader about photographs the link never saw; the same retrieval, and the caption's written words from its bag as a
measure). I say: next to nothing for the photographs (R@10 0.010–0.02, median rank 440–500, against 0.048 and 318
in its own voice), and the caption's own words at a median rank of 100–250 (3 in its own voice), the commonest
words still heard a little (correlation median 0.10–0.20 for words in 30+ test captions). That would be the infant
at 7.5 months, and the measure of what the second voice has to add. The run hears the top reader again (the ear
was not kept at 15:23; it is kept from now on) and must first repeat 0.048 / 0.053: a check that the run repeats.

### 2026-11-27 17:33, the one-voice ear on three readers: it holds

`out/bench/grounded_onevoice{,_top2,_top3}_s0.log` and their diagnostics (the three readers with most captions,
each an ear of its own grown in that voice alone: the ear develops on 4,670 / 4,046 / 3,158 captions, the Hebb link
on 5,000 caption-photograph pairs, 1,000 test pairs never heard or seen; no text; readers 1 / 2 / 3):

| | reader 1 | reader 2 | reader 3 | many voices, same 5,000 pairs |
|---|---|---|---|---|
| photograph → its caption, R@10 (chance 0.010) | 0.048 | 0.065 | 0.065 | 0.015 |
| caption → its photograph, R@10 | 0.053 | 0.064 | 0.062 | 0.013 |
| median rank (chance 500) | 318 | 240 | 250 | 492 |
| captions shuffled, R@10 | 0.005 | 0.007 | 0.012 | 0.015 |
| written words through the same Hebb link, R@10 (a measure only) | 0.067 | 0.071 | 0.076 | 0.065 |
| written words by ridge, R@10 | 0.099 | 0.106 | 0.108 | 0.097 |
| the caption's own written words from its bag: R@1, median rank of 1,000 | 0.37, 3 | 0.57, 1 | 0.55, 1 | 0.06, 158 |
| words heard (correlation median), said in 30+ / 15–29 / 8–14 / 4–7 of 1,000 test captions | 0.49 / 0.42 / 0.22 / 0.10 | 0.68 / 0.58 / 0.42 / 0.21 | 0.62 / 0.61 / 0.45 / 0.21 | 0.20 / 0.07 / 0.05 / 0.03 |

**Read.** Three readers, three ears, the same answer: grown in one voice, the ear's own sound kinds find a
caption's photograph five to six times above chance by Hebb's rule (shuffled: chance), at 72% / 92% / 86% of what
the written words give through the same link, and give back the caption's own words at rank 1 to 3 of 1,000. The
first reader was the weakest of the three. The readers' ears heard fewer captions than the many-voices ear
(3,158–4,670 against 20,000), and the lexicon is the same 1,024 + 1,024 kinds: **for an ear with no text, one
voice with four thousand captions is worth far more than two thousand voices with twenty thousand.** That is the
order an infant gets (14:49, 15:38), found here by measuring why a run failed, not built in.
**What is claimed:** within a voice, on photographs and captions never met. **What is not:** anything about a
voice not heard (running: `organic-othervoice`); that this matches the paradigm's numbers (visually grounded speech
by backprop is far above on its own benchmarks, with networks trained on all the pairs and all the voices; our
ceiling here is the eye's 64 × 64 code, 0.10 by ridge even from written words); more than one seed of the ear's
own randomness for each reader (the readers are the three samples).

**17:34, how the one-voice link grows with the pairs heard, said before it runs** (the three readers' saved bags,
the link learned from the first 1,000 and 2,500 of the 5,000 pairs; `SUB=` in the diagnostic; seconds each): I say
the ear's bags by Hebb reach R@10 0.02–0.03 at 1,000 pairs and 0.035–0.05 at 2,500, still rising at 5,000 with
written words rising beside them at about the same ratio: the link is short of pairs, not at a ceiling of the
ear's.

**17:36, the curve** (`out/bench/grounded_onevoice_curve_s0.log`; photograph → caption R@10 from the link's first
1,000 / 2,500 / 5,000 pairs; readers 1 / 2 / 3):

| cue, Hebb link | 1,000 pairs | 2,500 | 5,000 |
|---|---|---|---|
| the ear's bags | 0.029 / 0.037 / 0.037 | 0.036 / 0.049 / 0.050 | 0.048 / 0.065 / 0.065 |
| written words (a measure only) | 0.038 / 0.038 / 0.039 | 0.053 / 0.056 / 0.047 | 0.067 / 0.071 / 0.076 |
| the ear's bags, median rank | 422 / 352 / 354 | 362 / 304 / 306 | 318 / 240 / 250 |

As said (0.02–0.03 at 1,000: got 0.029–0.037, the top of it or above; 0.035–0.05 at 2,500: got 0.036–0.050): the
link is still rising at 5,000 pairs on every reader, and the ear's bags stay beside the written words all the
way (equal to them at 1,000 pairs on two readers). The one-voice ear is short of pairs, not at its ceiling; a
reader has at most 10,670 photographs, so twice this is the most this data can give in one voice.

**17:38, is the lexicon bound to its voice, or only the link? said before it runs** (`OTHER=top2 OTHER_LINK=2500`,
after the other-voice run): the first reader's ear as it is (its kinds never heard the second reader), and the Hebb
link learned again from 1,000 and 2,500 of the second reader's captions with their photographs, heard through
that ear; tested on the second reader's 1,000 held-out pairs. Beside it stands the second reader's own ear with a
link of as many pairs (17:36's curve: 0.037 at 1,000, 0.049 at 2,500). I say: about half of that (R@10 0.02–0.03
at 2,500 pairs, median rank 380–430): the first reader's kinds cut the second reader's speech up consistently
enough for a link to find something, but they were shaped on another voice's stretches and blur this one's. If it
comes near the own ear's 0.049, the kinds are sound categories any voice can use and only the link is bound to a
voice; then a second voice costs a few thousand pairs and no new lexicon.

### 2026-11-27 18:30, a one-voice ear in a voice it never heard: almost nothing, and a new link does not mend it

`out/bench/grounded_othervoice_top_top{2,3}_s0.log`, `grounded_otherlink_top_top2_s0.log`. The run repeats (the
first reader heard again: 0.048 / 0.053, median rank 318, the same lines as at 16:41). The first reader's ear and
link, nothing learning, on 1,000 captions of another reader about photographs the link never saw:

| | its own voice | the second reader | the third reader |
|---|---|---|---|
| photograph → its caption, R@10; median rank | 0.048; 318 | 0.033; 440 | 0.013; 480 |
| the caption's own written words from its bag: R@10; median rank | 0.626; 5 | 0.084; 300 | 0.060; 334 |
| words heard (correlation median), said in 30+ / 15–29 / 8–14 test captions | 0.49 / 0.42 / 0.22 | 0.08 / 0.09 / 0.04 | 0.06 / 0.04 / 0.02 |

And the link learned again in the second reader's voice through the first reader's ear: R@10 0.012 (median rank
494) from 1,000 pairs, 0.013 (470) from 2,500; added to the first voice's link 0.015 and 0.017 (446, 448). The
second reader's own ear has 0.037 and 0.049 from as many pairs.

**Read.** What I said at 16:45 (photographs R@10 0.010–0.02, rank 440–500; the caption's words at rank 100–250;
common words still heard at 0.10–0.20): the photographs about so (one reader above, 0.033), the words worse than I
said (rank 300 and 334; common words at 0.06–0.08). What I said at 17:38 (a link learned again gets about half of
the other reader's own ear) was wrong: it gets nothing, less than the old link applied as it is. **The lexicon is
bound to its voice, not only the link**: the first reader's kinds do not cut another reader's speech into the
same pieces twice. (Why a link learned from clean bags and applied to noisy ones beats a link learned from the
noisy ones: the first is noise once, the second noise twice.) This is the infant at 7.5 months, and stronger: no
transfer between two of our readers at all (whether they differ in sex is not known to us; the dataset's reader
labels are only codes).
**Next, said before it runs: is the other voice lost in the ear's relay?** This morning the eye's relay, settled
in one world, left another world's code uneven and the word cells blind to it (08:28). The ear's relay was settled
on the first reader's frames. `OTHER_RELAY=own`: the same ear and kinds, but the second reader's frames go through
a relay settled on that reader's own frames (no labels; the batch stand-in for a population that adapts to the
talker: the first route of 15:38, and Duong et al.'s fast gains). I say: the second reader's code is less even
through the first reader's relay (participation ratio at most two thirds of the first reader's own), and with its
own relay the first reader's kinds hear the second reader's words about twice as well (0.08 → 0.15–0.25 for the
commonest; the caption's words at rank 80–200), the photographs a little better (R@10 0.035–0.05). Two symmetric
whitenings need not land on the same axes, so it may also do nothing: then the voice is not a matter of the
code's second-order statistics, and the kinds themselves must take the new voice in.

**18:34, the other voice through a relay settled on its own frames** (`grounded_otherrelay_top_top{2,3}_s0.log`;
the first reader's kinds and link as they are; second / third reader):

| | the first reader's relay | the other reader's own relay | (its own voice) |
|---|---|---|---|
| the frame code's participation ratio (of 1,024) | 314 / 264 | 630 / 570 | 643–645 |
| the caption's own written words: R@10; median rank | 0.084; 300 / 0.060; 334 | 0.163; 169 / 0.101; 240 | 0.626; 5 |
| words heard, said in 30+ test captions | 0.08 / 0.06 | 0.13 / 0.11 | 0.49 |
| photograph → its caption: R@10; median rank | 0.033; 440 / 0.013; 480 | 0.026; 398 / 0.012; 470 | 0.048; 318 |

**Read.** The first part of what I said held: another voice's frames are half as even through a relay settled on
the first voice (participation ratio 314 and 264 against 643), the same thing the eye's relay did to video this
morning, and a relay settled on the talker's own frames puts that right (630, 570). What it buys is real and
small: the caption's words about twice as findable (R@10 0.084 → 0.163, 0.060 → 0.101; I said the commonest words
heard at 0.15–0.25, got 0.13 and 0.11), the photographs not at all (I said 0.035–0.05). So adapting to the talker
(the first route of 15:38) is worth having and is not the answer: after it, a voice never heard still gives a
quarter of the words at best and none of the pictures. The kinds are the first reader's. Two readers, one ear.
(The other voice does not collapse onto a few kinds: its 20 most used kinds take 9% of its stretches, against 3%
in the ear's own voice.)
**What that leaves, said before it is measured:** the third route, forms from several voices held together by
what they are said about. Each reader's own ear already has a link to the same sight. So two ears that never
heard each other might be matched kind for kind through sight: a kind of the first reader and a kind of the
second that go with the same photographs are the same word. `experiments/voices_through_sight_check.py` (the two
readers' saved bags and photograph codes; the written words only to score): for each word-like kind of the first
reader (its commonest written word in half its captions or more), the second reader's kind whose sight side
(the Hebb link's row) is most like its own: does it carry the same written word? I say: for 10–20% of them
(by chance about 1%), the concrete ones ("pizza", "train", "giraffe"); sight at 64 pixels is a weak go-between
and most kinds have some sixty photographs each.

### 2026-11-27 18:37, two voices' kinds are the same words through sight (three readers, six directions)

`out/bench/voices_through_sight_*_s0.log`. Three ears that each grew up in one voice and never heard each other;
each has its Hebb link to the photographs it was shown (the links of two readers share about 170 photographs of
5,000). A kind's sight side is its row of the link. For each word-like kind of one reader (374 / 597 / 594 of
2,048 kinds, 82 / 121 / 131 different written words), the other reader's kind whose sight side is most like it:

| from → to | any kind of the other reader: same written word (chance) | in the five most alike | among the other's word-like kinds: same word (chance) | in the five most alike |
|---|---|---|---|---|
| reader 1 → 2 | 0.235 (0.017) | 0.465 | 0.262 (0.021) | 0.537 |
| reader 1 → 3 | 0.262 (0.016) | 0.508 | 0.302 (0.020) | 0.521 |
| reader 2 → 3 | 0.238 (0.015) | 0.414 | 0.265 (0.017) | 0.471 |
| reader 2 → 1 | 0.233 (0.019) | 0.414 | 0.238 (0.021) | 0.429 |
| reader 3 → 1 | 0.204 (0.019) | 0.411 | 0.237 (0.020) | 0.421 |
| reader 3 → 2 | 0.219 (0.017) | 0.379 | 0.241 (0.018) | 0.418 |

Matched words: "baseball", "bathroom", "beach", "building", "cat", "clock", "computer", "elephant", "motorcycle",
"pizza", "skateboard", "snow", "street", "tennis", "train", and also "sitting", "holding", "walking", "white".
**Read.** I said 10–20% (chance about 1%): it is 20–30% on every pair and direction, twelve to fifteen times
chance, and the right word is among the five most alike for about half. **No sound passes between the two ears
here**: the kinds of one voice hear nothing in the other (18:30); what joins them is that both go with the same
kind of photograph. This is the third route of 15:38 in its plainest form, the referent as the cue that two forms
are one word, and it is also what the lives' word cells are built as: a cell with content from sight and cues from
whatever was heard with it. A word cell would take cues from kinds of several voices and be one word.
**Limits.** The words are scored by text; a quarter matched is a hint, not a lexicon; sight at 64 pixels joins
"cat" and "pizza" and cannot join "of" or "next"; the kinds' labels are their commonest word, and a kind may hold
more. Also seen: an ear in one voice has 374–597 word-like kinds of 2,048, where the many-voices ear of 11-26
had 111 (another count, on other captions: an indication only).

### 2026-11-27 18:40, the one-voice ear in one pass, said before it runs

So far the one-voice ear grew in two stages (the kinds on some captions; then, kinds held still, the link on
others). `experiments/grounded_online_probe.py` lets a reader's captions come once, each with its photograph: the
caption's stretches go to the kinds as they are and move them, and the bag so made is tied to the photograph by
Hebb's rule at once. Only the hearing cortex below the kinds is developed first (on the first 1,000 captions'
sound). About 9,670 captions a reader instead of 4,670 + 5,000; read at 1,000, 2,500, 5,000, 7,500 and the end on
1,000 held-out pairs; a control link (each bag tied to another photograph) beside it. This is the form a live ear
would have (docs/ASYNC.md).
**What I say:** early bags are made by kinds that are still moving, so at as many pairs the one-pass ear is under
the two-stage one (at 5,000: R@10 0.035–0.045 for the first reader against 0.048; 0.045–0.06 for the other two
against 0.065), and by the end, with twice the pairs, it is level with it or above (0.05–0.07 and 0.065–0.085),
the control at chance. If it ends well under the two-stage ear, moving kinds spoil the link and the link needs to
forget (a decay), or the kinds need to settle before pairs count.

### 2026-11-27 19:42 — Before the ear goes on the clock: what it knows ahead of time (said before measuring)

The one-pass ear still knows each caption whole before hearing it, in two places: every band of the cochlea is set
against the caption's own mean and spread, and a stretch is "quiet" under a tenth of the caption's loudest moment.
(The cuts at troughs need 50 ms of what follows and a stretch's code needs its end: a delay, not foresight. The
relay is settled in one batch and the hearing cortex develops on the first captions: separate steps, the relay
circuit exists.) A live ear has only the past. `experiments/ear_causal_check.py` plays one reader's captions as one
stream and does both steps from what was heard so far: a running mean and spread a band and a running loudest
moment, fading with one time constant. No cortex, seconds. Read at 0.5, 2, 8 and 32 s, to see how much the choice
matters, not to pick the best score: adaptation to the level of sound is measured in the midbrain and cortex from
a few hundred milliseconds to seconds (Dean, Harper & McAlpine 2005, doi 10.1038/nn1541; Dean, Robinson, Harper &
McAlpine 2008, doi 10.1523/jneurosci.0470-08.2008; Rabinowitz, Willmore, Schnupp & King 2011, doi
10.1016/j.neuron.2011.04.030: all three found in Crossref 19:53, the time constants still to be read in the papers), and
a listener sets a voice's vowels against the sentence before (Ladefoged & Broadbent 1957), which is seconds.
**What I say:** a caption lasts 4.3 s, so fading over 2–8 s gives the cortex nearly the same bands (correlation
above 0.9) and 80–90% of the same cuts within 30 ms; at 0.5 s the ear adapts within a syllable and both fall
clearly (correlation under 0.8); at 32 s it is as good as 8 s within one voice (it would be slow to follow a new
voice, not measured here). The first seconds of the stream are off and are left out (five captions).

### 2026-11-27 19:52 — The ear from the past alone: the cuts were already live, the bands nearly (check read; a run said before it starts)

`experiments/ear_causal_check.py`, the first reader, 300 captions as one stream of 16 minutes, measured after the
first five (out/bench/ear_causal_top_s0.log):

| fading over | the bands, correlation with the whole-caption ear (median; a tenth of the captions under) | its cuts found within 30 ms | the same stretch kept |
|---|---|---|---|
| 0.5 s | 0.907 (0.838) | 0.972 | 0.997 |
| 2 s | 0.945 (0.913) | 0.977 | 0.998 |
| 8 s | 0.941 (0.895) | 0.981 | 0.997 |
| 32 s | 0.932 (0.874) | 0.985 | 0.995 |

**Against what I said.** The bands: above 0.9 at 2–8 s, held (0.94); the fall at 0.5 s, wrong (0.91, not under
0.8); 32 s as good as 8 s, about right. The cuts: I said 80–90% and got 97–98%, and for a reason I had not seen:
**the quiet rule hardly ever acts on these recordings.** Read speech has no pauses that fall to a tenth of the
loudest moment after the cochlea's compression: 0.2% of frames are "quiet", 22 of 866 pieces are dropped for it in
60 captions. The stretches are cut at the troughs of loudness, which need 50 ms of what follows and nothing more,
so the cutting was live all along. What this check cannot say: a microphone in a room has real silences and a
noise floor, where the quiet rule and its reference will matter; that is for the live page's own sound, not
SpokenCOCO.

So one thing is left between the one-pass ear and a live one at this level: the bands set against the sound so far
(0.94 like the whole-caption bands, not the same). Whether the kinds and the link can live on them is a question
for the retrieval test, not for a correlation. `LIVE=2` in `experiments/grounded_online_probe.py` (seconds; off by
default, and with it off the probe gives the same lines as before, checked on a small run): the life's captions
are one stream in the order heard, every band against a running mean and spread fading over 2 s, the quiet rule
against the loudest moment so far; a test caption is heard by an ear that has just heard the first 1,000
captions. 2 s because it is inside the range measured for adaptation to sound level and nearest the whole-caption
bands; not picked by a retrieval score. Queued for the second reader behind its whole-caption run
(`organic-online-live`, out/bench/grounded_online_top2_live2_s0.log).
**What I say:** the kinds are founded and moved on these bands from the start, so they need the bands to be
steady for a word said twice, not equal to the old ones. A word's bands now depend on the two seconds before it
instead of on its whole caption: no worse a reference. The live ear ends within a fifth of the same reader's
whole-caption one-pass ear at every checkpoint, and the words heard by how often they are said within 0.05. If it
loses half, a word's bands move too much with what came just before, and a slower fading (8 s and more) is next.

### 2026-11-27 21:04 — The one-voice ear in one pass, two readers: level with the two-stage ear or above (I had said under)

`experiments/grounded_online_probe.py`, the first and second readers (out/bench/grounded_online_{top,top2}_s0.log;
the third is running and ends about 23:25). One life each: a caption and its photograph once, the kinds moving and
the link growing together; read on the same 1,000 held-out pairs as the two-stage ear. Photograph → its caption
in the first ten of 1,000 (median rank of the right caption):

| captions heard | first reader | second reader | two-stage ear at as many pairs (three readers, VISION.md 17:36) |
|---|---|---|---|
| 1,000 | 0.025 (418) | 0.022 (406) | 0.029–0.037 |
| 2,500 | 0.034 (428) | 0.042 (324) | 0.036–0.050 |
| 5,000 | 0.047 (342) | 0.077 (280) | 0.048 (318) and 0.065 (240) for these two readers |
| 7,500 | 0.055 (325) | 0.083 (238) | not run |
| all (9,670 / 8,927) | **0.057 (294)** | **0.090 (216)** | not run |
| the bags tied to other photographs | 0.012 (478) | 0.007 (476) | 0.005, 0.007 (shuffled) |

A measure only, the caption's own written words from its bag, median rank among 1,000: 3 and 1 (two-stage: 3 and
1); words heard by how often they are said (30+ / 15–29 / 8–14 / 4–7 of the test captions): 0.53 / 0.50 / 0.30 /
0.12 and 0.70 / 0.61 / 0.47 / 0.27 (two-stage: 0.49 / 0.42 / 0.22 / 0.10 and 0.68 / 0.58 / 0.42 / 0.21).

**Against what I said (18:40).** Under the two-stage ear at as many pairs: so at 1,000 and 2,500 (a little), **not
at 5,000**, where the first reader is level (0.047 against 0.048; I had said 0.035–0.045) and the second above
(0.077 against 0.065; I had said 0.045–0.06). By the end level or above: held for the first (0.057 in the
0.05–0.07 I gave), above my range for the second (0.090 against 0.065–0.085). The control at chance: held. So the
worry was wrong: kinds that still move do not spoil the link. Why, as far as these runs show: all the kinds are
founded within the first 1,000 captions and then only drift, each step smaller as a kind wins more (its step is
1 / (1 + wins / 5)), so a bag made at caption 2,000 still means nearly the same at caption 9,000; and in one pass
the kinds are shaped by the very captions the link is tied on, 5,000 of them instead of 4,000 others. The rarer
words gain most (0.30 against 0.22, 0.47 against 0.42 in the third band), which is where the photographs are told
apart (14:36).
**Limits.** Two readers, one seed, one order of the life; the two-stage rows at 7,500 and the end do not exist,
so "above" at the end is partly more pairs, not the single pass. The hearing cortex and its relay are still
developed first, on the first 1,000 captions' sound, and each caption is still known whole when its bands are set
(the live-bands run for the second reader is on, 19:52). Still rising at the end for both readers.

### 2026-11-27 21:06 — The ear's relay as a circuit that learns along the life (said before it runs)

Second piece on the ear's way onto the clock (docs/ASYNC.md): the hearing relay is still a matrix settled in one
batch from the first captions. `RELAY=circuit` in the one-pass probe puts the relay circuit in its place
(interneurons with a local rule, Lipshutz, Pehlevan & Chklovskii 2022; `organic/cortex2.py`, the same class the
eye uses, its rate 1e-4 unchanged; its synapses change once a caption, about 330 frames, instead of once every
50 views: with blocks of 50 a caption took 2 s, the settled state being worked out anew for each block, and a small
run gave the same evenness either way). Born random, it
learns from the first 1,000 captions' frames before the life (as the hearing cortex under it develops there) and
goes on learning from every caption of the life; held still for the test captions. With it off the probe is as
before (checked on a small run). A line at the end of every run now says how evenly the relay's code uses its
directions on held-out sound (the batch relays: 570–643 of 1,024, 18:34).
What is new against the eye's case (CORe50, 11:53, 15:19): under the relay sit the kinds, founded in the first
1,000 captions and then moving by smaller and smaller steps. If the circuit keeps turning its code, old kinds
point where no stretch falls any more. The circuit sees far more views here (330 frames a caption, three million
in a life, against 10,000 frames on CORe50), so most of its settling should be over in the first thousand
captions.
**What I say:** the circuit's code is a little less even than the batch relay's (450–600 of 1,024); the second
reader ends at 0.070–0.090 against 0.090 with the batch relay (within a fifth, likelier under than over), and
under by more at 1,000 and 2,500 captions, while the kinds chase a relay that is still settling. If it ends under
0.06, the kinds do not follow the circuit, and either the circuit must slow as it settles or the kinds must keep
larger steps for as long as the relay moves.

### 2026-11-27 22:26 — The ear on the clock is the probe's ear (checked: the very same bags)

`organic/hear_stream.py` (`StreamEar`): the text-free ear with only the past, a row of the cochlea every 10 ms.
Bands against the sound so far (fading over 2 s), the hearing cortex's answer to the last 80 ms, the relay, cuts at
the troughs of loudness (known 50 ms after) and where quiet begins or ends, stretches of two halves, kinds of two
and three stretches in a row, founded and moved as they are heard. A kind is known about 70 ms after its last
stretch ends. `pause()` closes an utterance as the probe closes a caption.
**Checked before anything is claimed for it** (`experiments/hear_stream_check.py`; the second reader's first 40
captions, 148 s of sound, the kept ear's cortex and relay, kinds starting empty and learning): heard whole as the
probe hears with `LIVE=2`, and row by row through `StreamEar` with a pause after each caption, **40 of 40 captions
give the very same bag** (25.3 kinds a caption), the same 529 + 484 kinds founded, the kinds equal to 2e-6. It
takes 0.38 ms for 10 ms of sound. So the retrieval run with `LIVE=2` that is on (second reader, ends about 23:25)
is this organ's result too, as long as utterances are told apart by pauses; no separate run is owed for the ear
itself. Its checkpoints so far: 0.021 at 1,000 captions (whole-caption bands 0.022) and 0.033 at 2,500 (0.042).
What a stream still lacks is on the other side of the ear: there is no "caption" and no "its photograph". The bag
must become a trace of the kinds heard in the last seconds and sight what the eye holds then; that link is the
next thing to measure (on kept bags, in seconds, before it goes into the live brain).
A mistake of mine, 22:24: I first wrote this organ to `organic/ear.py`, which is the lives' byte ear. Restored
from git within a minute; no life or service loaded the file in between (the running life had it in memory, the
release timers had run at 22:20; health all good after).

### 2026-11-27 22:28 — The link in a stream: traces of kinds and what is in view (said before it runs)

The ear on the clock gives kinds one at a time; the link so far ties a whole caption's bag to its photograph. In a
stream each kind heard leaves a trace that fades, and Hebb's rule ties the traces to what is in view while both
last. `experiments/grounded_link_check.py`: the kept live-bands ear of the second reader (when its run ends) hears
its life's captions again on the clock, kinds held, which gives every kind and its moment; the life is then one
stream, caption after caption with 0 or 1 s between, each photograph in view from its caption's first sound to
the next caption's; the link is what Hebb's rule sums: for each photograph, the time each kind's trace spent in
view with it, its own caption's and what still fades from the captions before. Traces fading over 0.5, 1, 2, 4,
8 s; entered as the probe enters a bag (less the running mean, at unit length) or as they are. Read on the 1,000
held-out pairs, beside the caption-bag link. Seconds once the captions are heard (about half an hour).
What differs from a bag: a kind heard late in a caption has little time with its photograph before the next one
comes, and with long traces the last caption's kinds are tied to this photograph too (the photographs are in
random order, so that is noise, not a false rule).
**What I say:** with the probe's setting of the row, traces of 0.5–2 s give 85–100% of the caption-bag link (the
bag's count becomes a weight by time in view, most of it kept); at 4–8 s with no pause, 60–80% (a third to a half
of a row is the captions before). A second of pause helps the short traces a little (late kinds get their time)
and matters little for the long. Entered as they are (no mean taken, no length set), half or less, for bags and
traces alike: the common kinds swamp the rest; if so, the stream brain's link needs each kind's trace taken
against its own running level, which a synapse can do (a presynaptic threshold), and the length set by the
population (divisive normalisation).

### 2026-11-27 23:35 — The one-voice ear in one pass, three readers: 0.057 / 0.090 / 0.095

The third reader ended (out/bench/grounded_online_top3_s0.log): photograph → its caption in the first ten of 1,000
held out, 0.025 at 1,000 captions, 0.046 at 2,500, 0.073 at 5,000 (the two-stage ear with 5,000 pairs: 0.065),
0.095 at 7,500 and **0.095 at the end** (8,058 captions; median rank 212), the control link 0.006 (rank 498). The
caption's own written words from its bag: rank 1; words heard by how often they are said 0.66 / 0.67 / 0.52 / 0.24
(two-stage: 0.62 / 0.61 / 0.45 / 0.21). So on three readers of one seed each:

| | first | second | third |
|---|---|---|---|
| two-stage ear, 5,000 pairs | 0.048 | 0.065 | 0.065 |
| one pass, at 5,000 captions | 0.047 | 0.077 | 0.073 |
| one pass, at the end (9,670 / 8,927 / 8,058) | 0.057 | 0.090 | 0.095 |
| control at the end | 0.012 | 0.007 | 0.006 |

What I said at 18:40 for the third reader (as for the second): 0.045–0.06 at 5,000, wrong (0.073); 0.065–0.085 by
the end, wrong (0.095), both too low. The claim that holds on three readers: **one pass, kinds and link learning
together, is no worse than two stages at as many pairs and goes on rising with more.** The curve flattens for
the third reader between 7,500 and the end (0.095 both), not for the second. The first reader stays the weakest
by every measure, as in the two-stage runs.

### 2026-11-27 23:41 — The ear with only the past (second reader): 0.070 against 0.090; about a fifth is lost

`LIVE=2` (out/bench/grounded_online_top2_live2_s0.log), the same reader, order and test as the whole-caption run;
by 22:26 this is also the on-clock organ's result (`organic/hear_stream.py`, the very same bags):

| captions heard | bands against the sound so far (2 s) | each caption known whole | lost |
|---|---|---|---|
| 1,000 | 0.021 | 0.022 | 5% |
| 2,500 | 0.033 | 0.042 | 21% |
| 5,000 | 0.056 | 0.077 | 27% |
| 7,500 | 0.065 | 0.083 | 22% |
| all 8,927 | **0.070** (rank 236) | 0.090 (rank 216) | 22% |
| control | 0.005 (rank 516) | 0.007 | |

The caption's own written words from its bag: rank 1 for both (R@1 0.51 against 0.55); words heard by how often
they are said 0.69 / 0.57 / 0.43 / 0.22 against 0.70 / 0.61 / 0.47 / 0.27.
**Against what I said (19:52):** "within a fifth at every checkpoint": missed, narrowly, at three of five (21–27%);
the words heard within 0.05: held. Not the half that would have called for another design: the live ear finds
the photographs seven times above chance and is above the two-stage whole-caption ear (0.065).
**What the fifth may be, not yet shown.** The captions are separate recordings. Known whole, each is set against
its own level; with only the past, the first seconds of every caption are set against the recording before it.
A real stream has no such joins, so some of the loss may belong to the benchmark and not to the ear. Two runs can
tell, now that a run takes much less (the probe matched every kind at double precision, 65 ms a kind; fixed
23:41, checked against the old path on a small run): fading over 0.5 s (the ear is over a join six times sooner)
and over 30 s (the voice's own long average, steady but slow at a join).
**What I say:** if joins are the cost, 0.5 s does better than 2 s (0.075–0.09) and 30 s worse (under 0.065). If
instead a word needs a steady reference, 30 s does better and 0.5 s worse. If both end within 0.01 of 0.070, the
fifth is neither, and the live ear is simply this good.

### 2026-11-28 00:36 — Three results on the ear's way onto the clock (second reader; each said before)

**1. Fading over half a second gives back what two seconds lost: 0.089 against 0.090.** `LIVE=0.5`
(out/bench/grounded_online_top2_live0.5_s0.log): 0.025 / 0.042 / 0.069 / 0.079 / **0.089** at 1,000 / 2,500 / 5,000 /
7,500 / all captions (rank 222), against 0.021 / 0.033 / 0.056 / 0.065 / 0.070 with 2 s and 0.022 / 0.042 / 0.077 /
0.083 / 0.090 with each caption known whole. Control 0.014 (rank 526). Words heard 0.70 / 0.62 / 0.44 / 0.25 (whole:
0.70 / 0.61 / 0.47 / 0.27). This is the outcome I gave for "the joins between recordings are the cost" (0.075–0.09);
the other half of that test, 30 s (under 0.065 if joins are the cost), is running. If it holds, the ear with only
the past loses nothing here, and what it needs is to adapt fast.

**2. The relay as a circuit learning along the life: 0.082 against 0.090** (`RELAY=circuit`,
out/bench/grounded_online_top2_circuit_s0.log): 0.027 / 0.039 / 0.060 / 0.077 / **0.082** (rank 243), control 0.008,
words heard 0.67 / 0.57 / 0.47 / 0.25. Against what I said (21:06): the end within 0.070–0.090, held (nine tenths
of the batch relay); "under by more early, while the kinds chase a relay still settling", wrong: level at 1,000
and 2,500 (0.027 / 0.039 against 0.022 / 0.042) and behind in the middle; the code "a little less even, 450–600 of
1,024", wrong: **225**, a third of the batch relay's 602. So after three million frames the circuit has evened
its code far less than the batch relay and the ear loses only a tenth: the kinds need less evenness than the batch
relay gives, or what the circuit evens first is what matters. Its rate was the eye's, unchanged; whether it is
still settling at the end was not measured (no evenness along the way: to add).

**3. The link in a stream works with traces of about a second** (`experiments/grounded_link_check.py`,
out/bench/grounded_link_top2_live2_s0.log; the kept `LIVE=2` ear hearing its life again on the clock, kinds
held; 8,927 photographs in view one after another, 1,000 pairs held out). Photograph → its caption in the first
ten (median rank):

| what Hebb's rule ties to the photograph in view | set as the probe sets a bag | as it is |
|---|---|---|
| the caption's bag | 0.075 (230) | 0.070 (232) |
| traces fading over 0.5 s, captions back to back | 0.075 (281) | 0.068 (286) |
| 1 s | 0.075 (295) | 0.060 (316) |
| 2 s | 0.062 (325) | 0.052 (348) |
| 4 s | 0.043 (360) | 0.029 (372) |
| 8 s | 0.026 (394) | 0.015 (397) |
| 0.5 s, a second of pause between captions | 0.077 (230) | 0.068 (240) |
| 1 s | 0.077 (242) | 0.074 (260) |
| 2 s | 0.075 (268) | 0.066 (288) |
| 4 s | 0.070 (299) | 0.050 (325) |
| 8 s | 0.050 (334) | 0.027 (352) |

(The bag with kinds held gives 0.075 where the life as heard gave 0.070: as in the two-stage runs.)
Against what I said (22:28): traces of 0.5–2 s give 85–100% of the bag's link: held in the first ten (100%, 100%,
83%), though the median rank is worse without a pause (281–325 against 230); 4–8 s without a pause 60–80%: worse
(57% and 35%); a pause "matters little for the long traces": wrong, it is what saves them (0.043 → 0.070 at 4 s);
"as they are, half or less": wrong, nine tenths for short traces. **So the stream brain's link can be Hebb's rule
between a kind's trace of about a second and what the eye holds, with no caption and no bookkeeping**; taking
each kind against its running level and setting the length adds a tenth. Long traces tie a word to what is seen
after it; pauses protect against that, as they would in speech to a child.

### 2026-11-28 00:38 — The kinds' ear and its link inside the stream brain (said before it runs)

`organic/stream.py` now has the organ behind a switch (`give_ear`; off, the brain is as before: events, link,
sight and habits the same on a small run): the ear on the clock, each kind heard leaving a trace that fades over
a second, and every 50 ms Hebb's rule between the sounding kinds' traces and the sight population (a sum, with no
mean taken as it learns). `recall` reads it: what the eye held with the kinds now sounding, less what it held
with kinds on the whole. Its own voice, and what is under the room's level, are quiet to this ear.
`experiments/stream_kinds_probe.py` drives exactly that code with the second reader's captions, 10 ms at a time,
the sight population holding a caption's photograph from its first sound until 0.3 s after its last, kinds
starting empty; bands fading over 0.5 s (the ear's cortex and relay from that run). Read on the same 1,000
held-out pairs at 2,500 and 5,000 captions.
**What I say:** the bag-and-photograph link of the same ear gave 0.042 and 0.069 at those points; this link takes
no mean while learning and weighs a kind by its time in view, which cost about a tenth to a fifth on kept bags
(00:36). So 0.032–0.040 at 2,500 and 0.052–0.064 at 5,000, chance 0.010. Under 0.03 at 5,000 would mean the way
`recall` takes out the common view is not the probe's way and has to be.

### 2026-11-28 01:27 — Two more, each as said: the ear must adapt fast, and the organ in the brain does what the kept bags did

**The fading time, second half** (`LIVE=30`, out/bench/grounded_online_top2_live30_s0.log): 0.021 / 0.033 / 0.046 /
0.052 / **0.063** (rank 290), control 0.009; the caption's own words at rank 3 (rank 1 for every other version),
words heard 0.61 / 0.49 / 0.34 / 0.13. The second reader, in order of how fast the ear adapts:

| each band against | at the end | words heard, rarest band |
|---|---|---|
| the last 0.5 s | 0.089 | 0.25 |
| the last 2 s | 0.070 | 0.22 |
| the last 30 s | 0.063 | 0.13 |
| the caption, known whole | 0.090 | 0.27 |

Both halves of what I said at 23:41 for "the joins between recordings are the cost" came out (0.5 s inside
0.075–0.09; 30 s under 0.065). What it shows is narrower than what it suggests: an ear that adapts within half a
second loses nothing against one that knows the caption whole, on recordings that each have their own level.
Whether fast adaptation matters as much in one unbroken recording is not shown by this; a microphone that is
moved, a head that turns, a second speaker are joins too. The first and third readers at 0.5 s are running
(`organic-online-live-r1`, `-r3`), for the claim on three.

**The organ inside the stream brain** (`experiments/stream_kinds_probe.py`, out/bench/stream_kinds_top2_s0.log;
`give_ear`'s own code driven 10 ms at a time, kinds starting empty, traces of a second, the photograph in view
until 0.3 s after its caption): 0.039 at 2,500 captions (rank 369) and **0.061 at 5,000** (rank 306); every test
caption called something up. I had said 0.032–0.040 and 0.052–0.064: held. The same ear with a bag tied to its
photograph and the mean taken as it learns: 0.042 and 0.069. So what is on the live page is, on the benchmark,
nine tenths of the probe's link. Not measured: the brain's own eye in place of the photograph's code (a fixation
is half the picture), a room, a voice the relay was not fitted to.

### 2026-11-28 01:28 — Typed letters as a third stream (said before measuring)

Kris wants text streamed to the live brain too, and the page says honestly that no organ reads it. The lives'
ear already has a code for letters with no tokenizer: each byte, and each short run of bytes, excites its own
fixed set of neurons (organic/ear.py, after the hashed n-grams of the Byte Latent Transformer). In a stream that
is all a letter organ needs: each letter typed excites the units of the runs that end with it, each unit leaves a
trace, and Hebb's rule ties the traces to what the eye holds, as for the sound kinds. No words are cut.
Measured first where it costs seconds (`experiments/letters_link_check.py`): the second reader's captions as
written, runs of 2, 3 and 4 letters (spaces included) each hashed to one of 2,048 units, a caption's units tied
to its photograph's code in one pass (the probe's link, and plain), read on the same 1,000 held-out pairs.
Beside it the caption's written words (one unit a word): the eye's ceiling with this link.
**What I say:** written words give about 0.07 (the diagnostic of 17:33 gave 0.071 with 5,000 pairs; here 8,927).
Runs of letters share units by collision and the common runs ("th", "ing", " a ") are everywhere, so with the
mean taken they give two thirds of the words' number (0.04–0.055); runs of 4 do best, runs of 2 worst (under
0.03); plain, without the mean, half of that.

### 2026-11-28 01:29 — Runs of letters do as well as written words (I had said two thirds)

`experiments/letters_link_check.py`, out/bench/letters_link_top2_s0.log; the second reader's 8,927 captions as
written, one pass, 1,000 pairs held out; photograph → its caption in the first ten (median rank):

| a caption's units | the mean taken | plain |
|---|---|---|
| one unit a written word (4,780 words) | 0.088 (233) | 0.065 (292) |
| runs of 2 letters, hashed to 2,048 units | 0.064 (217) | 0.058 (292) |
| runs of 3 | 0.087 (162) | 0.083 (214) |
| runs of 4 | 0.101 (156) | 0.083 (180) |
| runs of 3 and 4 | 0.093 (149) | 0.085 (204) |
| runs of 2, 3 and 4 | 0.100 (166) | 0.079 (236) |

What I said: two thirds of the words' number with the mean taken, runs of 4 best and 2 worst, plain half of that.
The order held; the sizes did not: runs of 3 and 4 letters **match or pass whole words** (the median rank is much
better, 149–166 against 233), and plain Hebb keeps nine tenths. A run is shared by a word's forms ("skate",
"skateboard", "skating"), which a unit a word cannot do; collisions in 2,048 units cost little.
Two things follow. A letters organ for the stream brain needs no word cutting: runs of 3 and 4 letters ending at
each letter typed, traces, Hebb to what the eye holds (built next, for the live page). And **the one-voice ear is
at the eye's ceiling**: from sound alone it reaches 0.089–0.090 on this reader, where written words through the
same link reach 0.088. On these photographs at this eye's size, more is to be had from sight, not from hearing.

### 2026-11-28 02:24 — The ear with only the past on three readers; replay of rewarded moments on three seeds

**Bands fading over half a second, three readers** (out/bench/grounded_online_top{,2,3}_live0.5_s0.log;
photograph → its caption in the first ten of 1,000 held out, at the end of the life):

| | first | second | third |
|---|---|---|---|
| each caption known whole | 0.057 | 0.090 | 0.095 |
| only the past (0.5 s) | 0.046 | 0.089 | 0.089 |
| kept | 81% | 99% | 94% |
| control (only the past) | 0.009 | 0.014 | 0.010 |

The caption's own words: rank 3 / 1 / 1 either way; words heard 0.53 / 0.47 / 0.28 / 0.13, 0.70 / 0.62 / 0.44 / 0.25,
0.69 / 0.65 / 0.51 / 0.25 (known whole: 0.53 / 0.50 / 0.30 / 0.12, 0.70 / 0.61 / 0.47 / 0.27, 0.66 / 0.67 / 0.52 / 0.24).
"Loses nothing" (01:27) was the second reader; on three it keeps four fifths to all, and the first reader, the
weakest by every measure all along, is the one that loses. The claim that holds on three readers of one seed
each: **an ear that knows nothing of an utterance before it hears it, adapting within half a second, finds the
photographs five to nine times above chance, at 81–99% of the ear that knows each caption whole.**

**Replay in sleep of the moments at which reward came (queue 29e), three seeds ended** (tagr against tagn, the same
life from the same level with nothing changed; one test each at the end):

| seed (last age) | echo | first words | two words | pages |
|---|---|---|---|---|
| 1 (110,000) | 0.41 / 0.40 | 0.48 / 0.46 | 0.48 / 0.40 | 0.15 / 0.18 |
| 2 (120,000) | 0.42 / 0.52 | 0.49 / 0.46 | 0.50 / 0.49 | 0.18 / 0.18 |
| 0 (130,000) | 0.60 / 0.51 | 0.47 / 0.47 | 0.48 / 0.48 | 0.24 / 0.19 |

(replay of rewarded moments / nothing changed.) No direction on any stage: echo −0.10 to +0.09, first words 0 to
+0.03, two words 0 to +0.08, pages −0.03 to +0.05. The question was whether sleep protects the earlier stages
when only rewarded moments come back: on three seeds it does not, and it does not harm. The third arm (replay as
built on 2026-11-18, every moment) is running (tagb_s1 since about 02:20).

### 2026-11-28 02:26 — Every piece live at once (said before it runs)

Second reader, one pass: bands fading over 0.5 s **and** the relay a circuit learning along the life
(`LIVE=0.5 RELAY=circuit`), kinds and link as before. Nothing in this ear is fitted in a batch or known ahead
except the hearing cortex under it, developed on the first 1,000 captions. The circuit's evenness is now printed
at every checkpoint, to see whether it is still settling at the end (225 of 1,024 at the end of the first run).
**What I say:** each piece alone cost 1% (0.089) and 9% (0.082) against 0.090; together 0.074–0.084. The circuit's
evenness still rises between 5,000 captions and the end (so it had not settled), from about 150 to 225.

### 2026-11-28 03:24 — Every piece live at once: 0.079, as said; the circuit was not still settling (I was wrong)

`organic-online-all-live` (second reader, bands fading over 0.5 s, the relay a circuit; 35 minutes):

| captions heard | 1,000 | 2,500 | 5,000 | 7,500 | 8,927 (end) | control |
|---|---|---|---|---|---|---|
| photograph → caption, R@10 | 0.032 | 0.040 | 0.063 | 0.071 | **0.079** | 0.008 |
| caption → photograph, R@10 | 0.034 | 0.044 | 0.060 | 0.082 | 0.088 | 0.012 |
| circuit's evenness (of 1,024) | 224 | 223 | 222 | 224 | 224 | |

Beside it at the end: each caption known whole and the relay fitted in a batch 0.090; only the past 0.089; the
circuit alone 0.082. **Said 0.074–0.084: held** (0.079; the two costs add, 1% and 9% gave 12%). **Said the
evenness would still rise from about 150 to 225 after 5,000 captions: wrong.** It is flat from the first
checkpoint. (The circuit hears the first 1,000 captions once before the life begins, as the batch relay is fitted
on them, so the first checkpoint is its 2,000th caption.) The circuit's 225 against the batch relay's 602 is
therefore where this rule comes to rest on this sound, not a circuit caught on its way. One reader, one seed.

So an ear in which nothing is fitted in a batch and nothing of a caption is known before it is heard, except the
hearing cortex below (developed on the first 1,000 captions), keeps 88% of what the same ear gets with each caption known whole and a batch relay (0.079 of 0.090), on the one
reader where it was tried.

### 2026-11-28 03:24 — How much sound does the circuit need, and what when the voice changes (said before it runs)

docs/LIVE.md decision 14 says the circuit "needs hours of sound to settle"; the flat line above says I did not
know that. `experiments/relay_circuit_settle_check.py`: the circuit born random hears the second reader's
captions in order (bands fading over 0.5 s, the kept ear's hearing cortex); its evenness on that reader's last
200 captions after 0, 5, 10, 25, ... 2,000; then the same circuit hears the first reader for 1,000 captions,
evenness on both voices along the way; beside them a circuit that heard only the first reader, and the batch
relay on both voices.

Seen on a ten-caption trial before saying anything: born 26 (the cortex's frames themselves: 27), 102 after 5
captions (18 s of sound), 134 after 10. **What I say:** within a tenth of its resting value by 100 captions
(about six minutes of sound) and flat from 250. On the change of voice: the circuit settled on the second reader
gives the first reader 80–90% of what that reader's own circuit gives, and is level with it within 100 captions
of the new voice; it then keeps at least 90% on the voice it left. If so, the page's relay can be a circuit born
with the brain that follows whoever speaks, and decision 14's reason falls.

### 2026-11-28 03:45 — The circuit rests after three minutes of sound and follows a new voice within one

`experiments/relay_circuit_settle_check.py` → `out/bench/relay_circuit_settle_top2_top.log` (18 minutes).
Evenness (participation ratio of 1,024) on each reader's last 200 captions, never heard by the circuit:

| the circuit has heard | sound | on reader 2 | on reader 1 |
|---|---|---|---|
| nothing (born random) | 0 s | 27 | 28 |
| 5 captions of reader 2 | 18 s | 109 | 105 |
| 10 | 36 s | 145 | 130 |
| 25 | 90 s | 198 | 174 |
| 50 | 3 min | 225 | 189 |
| 100 | 6 min | 225 | 194 |
| 250 – 2,000 | 15 min – 2 h | 229–230 | 194–195 |
| then 5 captions of reader 1 | 17 s | 214 | 223 |
| 10 | 33 s | 203 | 233 |
| 25 | 81 s | 186 | 241 |
| 50 – 1,000 | 2.5 – 52 min | 175–179 | 239–245 |
| only reader 1, 1,000 captions | 52 min | | 246 |

The hearing cortex's frames before any relay: 28 / 29. The relay fitted in a batch on reader 2: 625 on reader 2,
424 on reader 1.

**Against what I said.** Within a tenth of rest by 100 captions and flat from 250: held, and faster (at rest
after 50 captions, three minutes). On another voice it gives 80–90% of that voice's own circuit: held at the
bottom (194 of 246, 79%). Level with it within 100 captions: held, within 10 to 25 (half a minute to a minute
and a half). **It keeps at least 90% on the voice it left: wrong**, 76% (175 of 229), lost within the same minute.
The circuit holds one voice at a time: it follows the speaker and forgets the last one as fast.

What follows. (1) docs/LIVE.md decision 14's reason ("needs hours of sound to settle") was a guess and is
wrong: three minutes. (2) The batch relay carries a voice it was not fitted on at 68% of its own (424 of 625);
the circuit at 79%, and then follows. (3) What I do not know: the sound kinds are founded on the relay's code.
A circuit that moves under them (in its first minutes, and at every change of speaker) may leave them standing
on a code that is gone. The benchmark has one voice, so it can test the first and not the second.

### 2026-11-28 03:45 — The circuit learning on the clock, kept and newborn (said before they run)

`organic/hear_stream.py`: a relay that is a circuit now goes on learning in the stream ear (`relay_learns`):
an utterance's frames are coded with the synapses as they were when it began, and at its end every synapse
changes by them, as in the one-pass probe. The settled state is kept as one matrix between changes (a 10 ms
row through the circuit: 0.06 ms; working out a change: about 0.1 s, which `relay_later` does beside the clock,
for the page). Off unless asked; with it off and a batch relay nothing is changed.

Two runs of `experiments/stream_kinds_probe.py` (the organ inside the stream brain; reader 2; read at 2,500 and
5,000 captions): **A, `RELAY=learns`**, the circuit kept from the all-live probe (it has heard this reader)
going on learning; **B, `RELAY=born`**, a circuit born random with the brain's first caption. Beside them: the
same organ with the batch relay, 0.039 and 0.061; the all-live probe with caption bags, 0.040 and 0.063.
**What I say:** A 0.034–0.040 and 0.052–0.062. B within a tenth of A (0.031–0.040 and 0.048–0.062): nearly all
2,048 kinds are founded in the first hundred captions, on a code that is still spreading, but a kind moves
toward what wins it, so they should follow. If B falls well under A, the kinds do not follow a moving relay and
the page's circuit must be born before the kinds are.

### 2026-11-28 04:30 — The circuit learning on the clock, kept and newborn: read

`out/bench/stream_kinds_top2_relay_learns_s0.log`, `..._relay_born_s0.log` (40 minutes each). The organ inside
the stream brain, reader 2, photograph → its caption in the first ten of 1,000 held out:

| relay | at 2,500 captions | at 5,000 |
|---|---|---|
| fitted in a batch (00:38's run) | 0.039 | 0.061 |
| A: circuit kept from the all-live probe, learning on | 0.031 | 0.061 |
| B: circuit born random with the first caption | 0.031 | 0.055 |

**Against what I said.** A 0.034–0.040 and 0.052–0.062: the first is under my range (0.031), the second inside.
B within a tenth of A: the same at 2,500 and a tenth under at 5,000 (0.055 against 0.061), inside the range I
gave. With 1,000 test pairs one number here is known to about ±0.008, so A, B and the batch relay are not told
apart at 5,000, and at 2,500 both circuits are a little under the batch relay. One reader, one seed.

What it says: the sound kinds do follow a relay that is born with them. Nearly all 2,048 are founded in the
first hundred captions, while the circuit's code goes from an evenness of 27 to 225, and the ear ends where the
ear with a finished relay ends. So nothing has to be fitted before the life except the hearing cortex under the
relay. **Decision (mine): the page's relay becomes a circuit born with the brain**, learning from the frames the
ear holds to be sound, its changes worked out beside the clock. What is still not measured: a change of speaker
in the middle of a life (the circuit follows within a minute; whether the kinds founded in the first voice
serve the second is the next run).

### 2026-11-28 04:34 — The circuit is on the page; two voices in one life (said before it runs)

**On the page** (`organic/live.py`): the live ear's relay is a circuit born random with the brain, learning from
the frames the ear holds to be sound (`relay_learns="sound"`), a change every 3.3 s of sound worked out beside
the clock. Page test in headless Chromium with 100 s of recorded speech as the microphone: 593 kinds founded,
the relay learned from 96 s of sound, a step 4.0 ms, no sound lost, no errors. The brain is newborn again.

**Two voices.** `experiments/stream_kinds_probe.py` with `THEN`: the organ inside the stream brain hears the
second reader's 2,500 captions with their photographs, then the first reader's 2,500 (other photographs, none
seen before); both readers' 1,000 held-out pairs are read at the change and at the end. Three runs: the relay a
circuit born with the brain (what the page has now); the relay fitted in a batch on the first voice heard and
then fixed (what the page had); and the later voice alone from birth, same captions and tests (`FIRST_HEARD=0`).
This is the page's case: whoever speaks to it after the first speaker.

**What I say.** The voice heard first, at the change: 0.031 (run B's number, the same captions). The later voice
before any of it is heard: chance to twice chance (0.010–0.020); a voice never heard is not understood (2026-11-27).
The later voice at the end: within a fifth of what it reaches alone, a little under it (0.8–1.0 of it) with the
circuit; with the fixed relay of the other voice lower (0.6–0.9). The first voice at the end, 2,500 captions of
another voice later: under half of 0.031 with the circuit (which has left it; the kinds have moved), more kept
with the fixed relay (half to four fifths). If the later voice learns as well as alone, a page that many people
speak to works one speaker at a time; what it would not do is hold two.

### 2026-11-28 05:27 — Two voices in one life: the circuit lets the second voice in and the first is not lost

`out/bench/two_voices_top2_top_{born,alone,batch}_s0.log`. The organ inside the stream brain; reader 2 for 2,500
captions, then reader 1 for 2,500; photograph → its caption in the first ten of 1,000 held out (chance 0.010; one
number known to about ±0.006 here):

| | relay a circuit born with the brain | relay fitted on the first voice, fixed |
|---|---|---|
| first voice, at the change | 0.031 | 0.039 |
| later voice, before any of it is heard | 0.019 | 0.011 |
| later voice, at the end | **0.037** | **0.016** |
| first voice, at the end | **0.031** | 0.039 |
| later voice alone from birth (circuit), same captions and tests | 0.039 | |

Median ranks (of 1,000; 500 is chance): the later voice at the end 358 with the circuit, 456 with the fixed relay,
361 alone; the first voice 374 → 392 with the circuit, 369 → 408 with the fixed relay.

**Against what I said.** First voice at the change 0.031: as said. Later voice before it is heard, chance to
twice chance: held (0.019 and 0.011). Later voice at the end with the circuit, 0.8–1.0 of alone: held (0.95).
With the fixed relay 0.6–0.9 of alone: **wrong, 0.4**; through the first voice's relay the second voice hardly
gets in. First voice at the end with the circuit, under half: **wrong, all of it** (0.031 → 0.031; its median rank
slips from 374 to 392). With the fixed relay half to four fifths: wrong the same way, all of it.

What it says, on one pair of readers and one seed: the ear with the circuit learns a second speaker as well as
if it had been born to that speaker, and what it tied for the first speaker is still found. I had read the
circuit's evenness (76% kept on the voice it left) as "it holds one voice at a time"; the ear as a whole does
not behave that way. I do not know why the first voice survives: the link is a sum, so its pairings are still
there, and the kinds may have divided between the voices rather than moved; not looked at yet. The fixed relay is
the batch ear's case, and it says why the 2026-11-27 ears were bound to a voice: not only the kinds, the relay.

For the page: decision 17 (the circuit) is the difference between a second speaker being learned and not.

**tagb_s1 ended at 110,000** (replay of every moment in sleep; lists put right, tagb_s2 running): echo 0.60,
first words 0.42, two words 0.39, pages 0.17, against the life with nothing changed 0.40 / 0.46 / 0.40 / 0.18.
One seed; echo has ranged 0.40–0.60 across these lives, so nothing is read until seeds 2 and 0 end.

### 2026-11-28 05:27 — Two voices again, two more pairs (said before they run)

A claim needs more than one pair. The same three runs for **reader 1 then reader 2** (the order turned round)
and **reader 2 then reader 3**; the hearing cortex is the first reader's in each. **What I say:** the pattern
repeats in both: with the circuit the later voice ends at 0.8–1.1 of what it reaches alone and the first voice
keeps at least four fifths of what it had at the change; with the fixed relay the later voice ends under 0.6 of
alone and the first voice is kept. Reader 1 is the weak reader (about 0.02–0.03 at 2,500 captions), so where it
is the first voice the ratios will be loose.

### 2026-11-28 05:30 — Why is the first voice not lost? A readout of the kinds (said before it runs)

`experiments/stream_kinds_probe.py` now prints, at the end of a two-voice life: for every kind, the share of
its wins that came in the second voice; how far each kind has moved since the change (cosine with itself);
and how much the two voices' held-out captions use the same kinds (overlap of the two use distributions: 1 the
same kinds as often, 0 none shared). A measure only. Queued behind the running pairs: reader 2 then reader 1
again, with the circuit and with the fixed relay (`organic-two-voices-kinds`).

**What I say.** With the circuit the kinds divide: the two voices' held-out captions mostly use different
kinds (overlap under 0.5), and the kinds are of two sorts, moved and not (lower quartile of the cosine under
0.7, upper quartile over 0.95). With the fixed relay the second voice falls on the first voice's kinds
(overlap over 0.6): its sounds are not told apart from the first voice's, which would be why it ties to little.
I hold this loosely; I have not seen these numbers for any ear.

### 2026-11-28 06:30 — Two voices, the second pair (reader 1 then reader 2): the pattern repeats only in part

The order turned round: reader 1 for 2,500 captions, then reader 2 for 2,500. Photograph → its caption in the
first ten of 1,000 (chance 0.010; one number is known to about ±0.006), and the median rank of the right
caption (chance 500; known to about ±12):

| | circuit born with the brain | relay fitted on the first voice, fixed |
|---|---|---|
| first voice, at the change | 0.031 (rank 396) | 0.026 (356) |
| later voice, before it is heard | 0.013 (470) | 0.012 (458) |
| later voice, at the end | 0.030 (346) | 0.027 (385) |
| first voice, at the end | 0.023 (426) | 0.015 (419) |

The later voice alone from birth: 0.041 (376).

**Against what I said (05:27).** Circuit, later voice at 0.8–1.1 of alone: 0.73, **just under** (by median rank
it is ahead of alone, 346 against 376). Circuit, first voice keeps at least four fifths: 0.74, **just under**.
Fixed relay, later voice under 0.6 of alone: **wrong**, 0.66, and not told apart from the circuit's (0.027 and
0.030). Fixed relay, first voice kept: **wrong**, it keeps 0.58. So in this pair the fixed relay does not shut
the second voice out, and the first voice is partly lost with either relay.

**The two pairs side by side** (first pair: 05:27). Ratios of numbers this small are loose (each ratio known to
about ±0.2), so the median ranks are the steadier reading:

| | pair 2→1 | pair 1→2 |
|---|---|---|
| circuit: later voice / alone | 0.95 (rank 358 / 361) | 0.73 (346 / 376) |
| fixed: later voice / alone | 0.41 (456 / 361) | 0.66 (385 / 376) |
| circuit: first voice kept | 1.00 (374 → 392) | 0.74 (396 → 426) |
| fixed: first voice kept | 1.00 (369 → 408) | 0.58 (356 → 419) |

What holds in both pairs: with the circuit the later voice's median rank is level with or ahead of the voice
alone; the first voice's median rank slips with either relay (18 and 30 places with the circuit, 39 and 63
with the fixed relay). What does not hold in both: that the fixed relay shuts a second voice out (true of the
relay fitted on reader 2 meeting reader 1, not of the relay fitted on reader 1 meeting reader 2), and that the
first voice is kept whole. **What I wrote at 05:27 ("the ear with the circuit learns a second speaker as well
as if born to it and the first is still found") was one pair; it is now "about as well, and the first is found
somewhat less well".** The fixed relay's harm depends on which voice it was fitted to. The third pair (reader
2 then 3) is running.

**The kinds, with the fixed relay, this pair** (the readout of 05:30 was already in the probe when this run
began): the two voices' held-out captions use nearly different kinds (**overlap 0.16**; I had said over 0.6
for a fixed relay: **wrong**). Three kinds in ten are won nine tenths in the first voice and have not moved
since the change (upper quartile of a kind against itself: 0.99); the rest moved towards the second voice
(median cosine 0.53) and are won six times in ten in it; no kind is won nine tenths in the second voice. Half
of each voice's use is carried by 202 and 323 of the 2,048 kinds. So the kinds divide between the voices even
when the relay does not change: the division is the kinds' own doing (their competition), not the relay's.
The first voice's loss (0.026 → 0.015) goes with seven kinds in ten having been pulled towards the second
voice. The same readout for the pair 2→1 with both relays is queued.

### 2026-11-28 06:39 — The hearing cortex born with the life (said before it runs)

**What is still fitted beforehand.** Since 04:34 the page's ear has a relay born with the brain, but the hearing
cortex under it (128 kinds of 8 × 8 windows on the cochlea) is still developed before the life: its windows'
correlations removed by a matrix worked out from 800 clips, then 16,000 rounds of learning on the first 1,000
captions with a rate falling on a schedule that knows how long it will go on. On the page that cortex is a
SpokenCOCO reader's; whoever speaks to it is heard through another person's cortex.

**The organic check.** A hearing cortex is tuned by the sound an animal hears early in life, and that tuning
then slows (the critical period of the rat's primary auditory cortex; Zhang, Bao & Merzenich 2001; de
Villers-Sidani et al. 2007: from memory, not opened again today). Nothing here is new machinery: the circuit of
interneurons the relay already uses (on a window's 64 values, at the published rate for tens of cells, 1e-3),
and for the kinds the rule they already have (winner-take-all with a conscience), with each kind's rate falling
with its own wins as the sound kinds above it do, in place of the schedule. One window a frame at a place
chosen by chance; the kinds learn only from windows with contrast (over 0.3 of the strongest lately, the
existing gate, kept running as the ear's loudest moment is). No new constant.

**The switch.** `LAYER=born` in `experiments/grounded_online_probe.py` (the default path gives the very same
lines on a small run, checked). With `RELAY=circuit` the relay too hears nothing before the life. A caption is
answered by the cortex as it was when the caption began, then the cortex learns from it. The probe prints how
far the cortex's kinds moved between readings, to see whether it comes to rest by itself.

**The run.** Reader 2, bands fading over 0.5 s, relay a circuit, cortex born: every piece of the ear learning
from the first caption on, nothing heard twice. Beside the same with the cortex developed first (03:24):
0.032 / 0.040 / 0.063 / 0.071 / 0.079 at 1,000 / 2,500 / 5,000 / 7,500 / the end.

**What I say.** It costs something early and little late: **0.018–0.030 at 1,000, 0.060–0.078 at the end**,
the control at chance. The cortex's kinds come to rest by themselves (median cosine with the last reading at
least 0.99 from 2,500 on). What could make it worse than that: the circuit only brings the strong directions
of a window down to the average (the batch matrix evens all of them), and the kinds found on windows less
evened may be more alike; I have no number for that, so the lower end is a guess.

### 2026-11-28 07:37 — Two voices, the third pair (reader 2 then reader 3): three pairs side by side

Reader 2 for 2,500 captions, then reader 3 for 2,500. Photograph → its caption in the first ten of 1,000
(chance 0.010, ±0.006), the median rank in brackets:

| | circuit born with the brain | relay fitted on the first voice, fixed |
|---|---|---|
| first voice, at the change | 0.031 (374) | 0.039 (369) |
| later voice, before it is heard | 0.018 (430) | 0.035 (420) |
| later voice, at the end | 0.046 (347) | 0.047 (344) |
| first voice, at the end | 0.029 (367) | 0.038 (360) |

The later voice alone from birth: 0.045 (330).

**Against what I said (05:27).** Circuit, later voice at 0.8–1.1 of alone: **held** (1.02). Circuit, first
voice keeps at least four fifths: **held** (0.94; its median rank does not slip). Fixed relay, later voice
under 0.6 of alone: **wrong**, 1.04: reader 3 is learned through reader 2's relay as well as alone. Fixed
relay, first voice kept: **held** (0.038 against 0.039; read at 07:40).

**Three pairs:**

| | 2→1 | 1→2 | 2→3 |
|---|---|---|---|
| circuit: later voice / alone | 0.95 (rank 358 / 361) | 0.73 (346 / 376) | 1.02 (347 / 330) |
| circuit: first voice kept | 1.00 (374 → 392) | 0.74 (396 → 426) | 0.94 (374 → 367) |
| fixed: later voice / alone | 0.41 (456 / 361) | 0.66 (385 / 376) | 1.04 (344 / 330) |
| fixed: first voice kept | 1.00 (369 → 408) | 0.58 (356 → 419) | 0.97 (369 → 360) |

What I can say on three pairs, one seed each: **an ear whose relay is a circuit learning with it learns a
second speaker about as well as if born to that speaker (0.73–1.02 of alone, level by median rank), and what
it tied for the first speaker is mostly still found (0.74–1.00).** A relay fitted to the first voice and
fixed does anything from shutting the second voice out (reader 2's relay, reader 1's voice) to nothing at all
(reader 2's relay, reader 3's voice): its harm goes with how unlike the two voices are. Readers 2 and 3 are
alike to this ear: before any of reader 3 is heard, reader 2's ear already finds some of reader 3's
photographs (0.018 and 0.035 against 0.011–0.019 for the pairs with reader 1).

**The kinds, with the circuit, this pair** (said at 05:30 for another pair: "the kinds divide, overlap under
0.5; two sorts, moved and not"). Overlap of the two voices' held-out use **0.48**; a kind's share of wins in
the second voice 0.41 / 0.48 / 0.53 (quartiles): nearly every kind is won by both voices; a kind against
itself at the change 0.73 / 0.77 / 0.83: all moved a little, none stayed, none left. So for two voices that
are alike the kinds are **shared and moved**, not divided: the "two sorts" I said is wrong for this pair. For
readers 1 and 2 with a fixed relay (06:30) they divided (overlap 0.16, three in ten unmoved). Whether kinds
divide or are shared goes with how unlike the voices are; the readout for the pair 2→1 with both relays is
running.

### 2026-11-28 07:40 — The born hearing cortex on the clock (built; said before its run)

The one-pass run of 06:39 is at 5,000 captions: **0.032 / 0.048 / 0.059** at 1,000 / 2,500 / 5,000 against
0.032 / 0.040 / 0.063 with the cortex developed first (the end is not in yet, so the full reading waits). The
cortex's kinds are at rest by themselves: against the last reading, median cosine 1.00 and lowest tenth 0.99 at
2,500, 1.00 at 5,000. The early cost I said (0.018–0.030 at 1,000) is not there.

On that showing the organ is built for the 10 ms clock, behind a switch: `HearingLayer` in
`organic/hear_stream.py` (the layer with its circuit and its kinds' own rule) and `layer_learns` on the stream
ear (off, every frame, or only frames the ear holds to be sound; the picks of an utterance are learned from at
its end, as the relay's). A dead microphone's windows (all alike) teach the circuit nothing. The default path
is the very same: 40 of 40 captions the same bag as the probe's (`experiments/hear_stream_check.py`). A row
through an ear with both circuits learning takes 1.6 ms beside three probes.

**The run.** `experiments/stream_kinds_probe.py` with `RELAY=born LAYER=born`: the stream brain's ear with
nothing kept from before, reader 2, read at 2,500 and 5,000 captions. Beside the relay born alone (04:30):
0.031 / 0.055, and the batch ear 0.039 / 0.061.

**What I say.** Not told apart from the relay born alone: **0.028–0.045 at 2,500 and 0.048–0.062 at 5,000.**

### 2026-11-28 07:51 — The hearing cortex born with the life, read: no cost (one reader, one seed)

Reader 2, each caption heard once with its photograph, nothing heard before the life; every piece of the ear
(hearing cortex, its circuit, the relay's circuit, the sound kinds, the link) learning from the first caption.
Photograph → its caption in the first ten of 1,000 (chance 0.010; ±0.008 at these levels):

| captions heard | 1,000 | 2,500 | 5,000 | 7,500 | 8,927 (the end) |
|---|---|---|---|---|---|
| **all born with the life** | 0.032 | 0.048 | 0.059 | 0.072 | **0.086** (median rank 219) |
| cortex developed first, relay a circuit (03:24) | 0.032 | 0.040 | 0.063 | 0.071 | 0.079 (236) |
| cortex and relay fitted first, each caption known whole (11-27) | | | | | 0.090 |

The relay's evenness 189–204 of 1,024 (222–225 above a developed cortex). The control (bags tied to other
photographs; added 07:54 when the run ended): 0.008, chance. The caption's own written words from its bag, a
measure only: 0.824 in the first ten (0.817 with the cortex developed first).

**Against what I said (06:39).** 0.018–0.030 at 1,000: **too low** (0.032). 0.060–0.078 at the end: **too
low** (0.086). The cortex's kinds come to rest by themselves: **held** (median cosine with the last reading
1.00 from 2,500 on, lowest tenth 0.99 then 1.00; every kind in use, 14,600–17,400 wins each). I expected a
cost and there is none that 1,000 test pairs can show; the born cortex is not told apart from the developed
one at any reading, and nothing says it is better either (0.086 against 0.079 is one ±0.008 apart).

What that means: on this reader an ear with nothing prepared, hearing each sentence once, ends level with the
ear whose cortex was developed on 1,000 captions and whose relay was a matrix worked out from them (0.086 /
0.079 / 0.090). The schedule, the 16,000 rounds and the batch decorrelation bought nothing that the circuit and
a rate falling with each kind's own wins do not give. One reader, one seed: readers 1 and 3 are started
(`organic-online-layer-born-r13`). **What I say for them:** reader 1 0.038–0.054 (0.046 with only the past and
fitted pieces), reader 3 0.076–0.094 (0.089).

**Added 07:52, the kinds for the pair 2→3 with the fixed relay:** overlap of the two voices' use 0.35 (0.48 with
the circuit); one kind in six is won nine tenths in the first voice (one in twenty-five with the circuit); a
kind against itself at the change 0.58 / 0.66 / 0.84 (0.73 / 0.77 / 0.83). With the relay fixed the kinds move
further and divide more than with a relay that follows the voice, and the scores are the same (0.047 / 0.038
against 0.046 / 0.029): for like voices either way of sharing the kinds works.

### 2026-11-28 08:58 — The whole ear born: on the clock as predicted; on the page; reader 1 so far; two more readouts

**The stream brain with nothing of the ear kept from before** (`RELAY=born LAYER=born`, reader 2; said at
07:40: 0.028–0.045 and 0.048–0.062): **0.033 at 2,500 and 0.060 at 5,000** (median rank 358 and 300). Both
**held**. Beside the relay born alone 0.031 / 0.055 (rank 374 / 328) and the ear kept from a finished life 0.039
/ 0.061 (306 at 5,000). The ear on the 10 ms clock, every piece of it learning from the first frame, ends where
the prepared ear ends.

**Decision (mine): the page's ear is born whole** (`organic/live.py`; docs/LIVE.md decision 18). A newborn live
brain now gets a `HearingLayer` and a relay circuit, both learning from the frames the ear holds to be sound;
`out/live/ear_born.pkl` (a SpokenCOCO reader's cortex) is no longer read. The page shows how much sound the
hearing cortex has learned from. Tested with the recorded speech as the microphone and typing: 594 sound kinds
founded in 112 s, cortex and relay each learned from 96 s of sound, no sound lost, no console errors, recall
answering. A 10 ms step took 9.8 ms in that test, with the machine's load at 16–17 (three probes and a life):
a row through the ear costs the same with the born cortex as with the kept one (1.2–1.8 ms either way, measured
side by side under that load), so the step time is the machine, not the organ (3.9 ms idle, about 8 ms beside
three probes, measured at 02:26). The brain is newborn again. What this is not yet: tested with a real
microphone and room; the gate "frames the ear holds to be sound" was not in the probes (clean speech, 99% of
frames).

**Reader 1 with everything born, so far** (the run ends about 09:10): 0.023 / 0.042 / 0.052 / 0.068 at 1,000 /
2,500 / 5,000 / 7,500 (median rank 440 / 363 / 296 / 269), against 0.025 / 0.034 / 0.047 / 0.055 with fitted
pieces and each caption known whole and 0.018 / 0.032 / 0.035 / 0.051 with fitted pieces and only the past. I
said 0.038–0.054 at the end; it is over that before the end.

**The kinds for the pair 2→1 with the circuit** (said at 05:30: divided, overlap under 0.5, two sorts): overlap
of the two voices' use **0.44**; a kind's share of wins in the second voice 0.43 / 0.49 / 0.54; one kind in
fifty stays the first voice's; a kind against itself at the change 0.69 / 0.75 / 0.80. **Not two sorts**: with
the circuit nearly every kind is won by both voices and all have moved a little, for unlike voices (2 and 1)
as for like ones (2 and 3: 0.48). What I wrote at 07:37 ("kinds divide between unlike voices") was the fixed
relay's case (1→2: 0.16). The picture now: a relay that follows the voice lets the kinds be shared; through a
relay fixed to another voice the new voice lands elsewhere and takes kinds for itself. The fixed relay's
readout for 2→1 is still running.

**Replay of every moment in sleep, seed 2** (`tagb_s2` ended at 120,000; lists put right, tagb_s0 running): echo
0.41, first words 0.47, two words 0.46, pages 0.19, against the life with nothing changed 0.52 / 0.46 / 0.49 /
0.18. With seed 1 (0.60 / 0.42 / 0.39 / 0.17 against 0.40 / 0.46 / 0.40 / 0.18): nothing in either direction
on two seeds; the third is running.

**Next, said before it runs: two voices with the cortex born too.** The born cortex's kinds slow with their own
wins (after 2,500 captions about 4,500 wins each, a rate near 0.001), so at the change of voice the cortex is
nearly still and only its circuit and the relay follow. Runs: 2→1 and 1→2 with everything born, and each later
voice alone with everything born. **What I say:** as with the kept cortex: the later voice ends at 0.75–1.1 of
alone, the first voice keeps at least 0.7 of what it had at the change; the cortex's kinds hardly move after
the change (median cosine with themselves at least 0.98).

### 2026-11-28 09:46 — The ear born whole on three readers; the fixed relay's kinds; Kris's directions for the paper

**Three readers, everything born with the life, each caption heard once** (photograph → its caption in the
first ten of 1,000; chance 0.010; ±0.008):

| | reader 1 | reader 2 | reader 3 |
|---|---|---|---|
| **all born, only the past** | **0.060** (median rank 248) | **0.086** (219) | **0.095** (222) |
| prepared cortex and relay, only the past (02:24) | 0.046 (286) | 0.089 | 0.089 (219) |
| prepared cortex and relay, each caption known whole (11-27) | 0.057 (294) | 0.090 | 0.095 (212) |
| control (bags tied to other photographs) | 0.009 | 0.008 | 0.014 |

**Against what I said (07:51):** reader 1 0.038–0.054: **too low** (0.060; it was 0.068 at 7,500). Reader 3
0.076–0.094: **just over** (0.095). On three readers the ear with nothing prepared is level with the prepared
ear or ahead of it (reader 1: 0.060 against 0.046 with only the past; 14 thousandths is under two of these
±0.008, so "level" is what I can say). The hearing cortex's kinds came to rest by themselves in all three
(cosine with the last reading 1.00 from 2,500 captions). The caption's own written words from its bag, a
measure only: 0.74 / 0.82 / 0.85 in the first ten. One seed each: seeds 1 and 2 are the next runs.

**The kinds for the pair 2→1 with the fixed relay** (said at 05:30: overlap over 0.6): **0.12**, wrong. One
kind in four stays the first voice's and has not moved (upper quartile of the cosine 0.96); the others moved
towards the second voice (median 0.59). With the circuit on the same pair: overlap 0.44, one kind in fifty the
first voice's alone. So for both pairs with reader 1: a relay fixed to another voice makes the new voice take
kinds for itself (0.12, 0.16); a relay that follows the voice lets the kinds be shared (0.44).

**A unit of mine failed and is started again** (09:46): `organic-two-voices-allborn` could not find its ear
file (a variable lost in the unit's command). Nothing was lost but 45 minutes.

**Kris, 09:44** (his words, for the draft): "for draft purposes i think i should use organic intelligence and
organic learning as words"; the line "it was the code, not the rule" "is not hitting for me"; "make the paper
as visual as possible and concise"; "a lot of things have changed given the real time nature of the model".
Done at once: the line is out of the abstract, the section title and the notes. The rewrite (visual, concise,
both words, the real-time work in) is at the head of the queue.

**Seeds 1 and 2 of the born ear, reader 2, started 09:48** (`organic-online-layer-born-seeds`; a seed changes the
visual cortex, the ear's birth and which 1,000 captions are held out). **What I say:** both end between 0.075
and 0.097, controls at chance.

### 2026-11-28 11:13 — A childhood for the live page's brain (Kris's direction; said before it runs)

**Kris, 11:08**, after learning that the page hosted a newborn: "i thought the model we hosted was already
trained ... i want that best model to host it and use it on this app so it's not a new born really what i want,
i want the trained model even if its bad but as you just saw getting a feel of how the model works is great at
finding improvements"; and on the babble that never stops: "we research on how attention or just resting
communication dynamic is learned on the brain we include on the architecture (remember organic over
performance)".

**What "the trained model" can mean here, plainly.** The brains that have had a childhood are the lives' (the
staged world; kid-a's levels): they take a picture and a typed line and answer in letters, one moment at a
time. The page's brain is another body: an eye, an ear and a mouth on a 10 ms clock. No such brain has lived
longer than a test. So the trained model for the page has to be raised: the page's own brain, built by the
page's own code, given a childhood before it is hosted.

**The childhood** (`experiments/live_childhood.py`): reader 2's 8,927 spoken captions (9.2 hours of speech),
each once, on the clock, the photograph it describes held in the eye's view, the caption's letters arriving as
it is spoken (as subtitles would), half a second of silence between. Everything in the brain runs as on the
page: the ear born whole and learning only from what it holds to be sound, the room's level, the babbling
mouth (its own voice kept out of the word-learning ear), the two Hebbian links (sound to sight, letters to
sight). Kept at 1,000 / 2,500 / 5,000 / 7,500 captions and the end: levels of one brain, in order. The
photographs seen are kept beside it so the page can show which one a sound or a typed word calls up.
A trial of 40 captions runs at about 1.2 s a caption: about three hours for the whole.

**What differs from the page:** the photograph is given to the eye whole (it is 64 pixels, the eye's own
window; a camera frame is 128 and the eye moves over it); the silence is true silence.

**What I say** (read on 1,000 photographs never seen, captions never heard). From the sound at the end:
**0.045–0.075** in the first ten (the one-pass ear reaches 0.086 with clean caption ends and no mouth; inside
the stream brain it was 0.060 at 5,000). From typed letters at the end: **0.07–0.10** (0.093 for letter runs
in the offline measure). And what it will not do: understand Kris's voice (a voice never heard finds 1–3.5%),
or wait before it babbles.

### 2026-11-28 11:19 — How a brain comes to wait and answer: the survey is in, and the organic check

Kris (10:50): the page's brain "doesnt shut up"; "we need to research how human brains grasp this communication
dynamic". The survey is `docs/RESEARCH_TURNS.md` (an agent's, about 150 references, each marked as read in
full, abstract only, or listing only; seven read through a page-fetch tool are to be checked against their
PDFs before a number of theirs is used: Choi 2015 first).

**What it found, in five lines.**
1. **Our mouth has no counterpart in biology.** It makes two gestures a second for ever (`babble_rate`). An
   awake infant alone makes about 4 speech-like sounds a minute and vocalises 5–7% of the time (Oller 2019;
   Iyer 2016), in bouts that follow arousal; a marmoset alone calls about every 10 s (Borjon 2016). Ours is
   about thirty times an infant's rate. The fault is not that it does not wait. It is that it has no drive:
   only a clock.
2. **A voice does not silence a young infant.** In the first five months a third of an infant's sounds overlap
   the mother's, and her voice makes a sound from the infant more likely, not less (Anderson 1977; Hilbrink
   2015; Dominguez 2016). Taking turns comes gradually over months. So a baby that talks over you is faithful;
   one that never does is not.
3. **The best-established mechanism** for "stop while the other calls, answer after" is two things together: a
   drive to vocalise that builds up and is spent by vocalising, and inhibition of that drive (or of the
   premotor stage) by a heard voice, released when it ends. Causal in zebra finches (Benichov & Vallentin 2020:
   block the inhibition and replies come sooner and overlap), recorded in wrens, behavioural in marmosets (92%
   of calls placed in silent gaps, Roy 2011), old knowledge in frogs and insects. Published as equations (Choi,
   Takahashi & Ghazanfar 2015). That marmosets are *coupled oscillators* is contested (not replicated in 42
   animals, Grijseels 2024); suppression while the other calls, a rise for a few seconds after, and a
   refractory 2.2 s after one's own call are agreed by both sides.
4. **One's own voice is told from another's by a prediction, not a flag** (auditory cortex is suppressed from
   before one's own sound: Eliades & Wang 2003). Infant marmosets at first treat a parent's call as their own
   and stop doing so at about day 17 (Takahashi 2016, one study).
5. **Waiting is partly learned from being answered.** Infants come to expect a reply between 2 and 5 months and
   vocalise more for a while when it fails (Goldstein 2009; Elmlinger 2023). Whether replies speed up
   turn-taking is disputed.

**The organic check, part by part.**
- *A drive in place of the clock* (the survey's mechanism 1): well established (the gate in the midbrain,
  activity ramping to a threshold before a call, call rate following arousal). **Goes in.** The mouth's
  fixed-rate source is the thing to replace: a drive that integrates the brain's own arousal and noise, opens
  the mouth for one utterance at a threshold, is spent by it, and rests after (the refractory period). What
  arousal is in this brain has to be something it already has (things happening: a sound the ear holds to be
  the world's, something moving in view), not a new clock.
- *A heard voice holds the drive down, then lets it go* (mechanism 2): well established where it can be
  tested. **Goes in**, as a leaky trace of the world's sound subtracted from the drive's growth; the same sound
  raises arousal more slowly, which is what the infant and meerkat data need. What must then be *seen* and not
  built: fewer onsets while a voice sounds, a burst after it ends, some overlap left.
- *A prediction of one's own voice* (mechanism 3): exists, well established. **What the brain has now is the
  wrong shortcut by the survey's own list**: the mouth's sound is kept out of the word-learning ear by knowing
  it is its own (and the loudspeaker's echo is outside even that, which is very likely what filled Kris's
  session). The organic form is at hand: babbling already learns what each gesture sounds like (the
  auditory-motor map); that prediction, taken from what is heard, is the corollary discharge, and it would also
  take out the echo. **Goes in after the drive**, measured on the echo.
- *Being answered teaches waiting* (mechanism 4): the expectation is established, its effect on timing less so.
  **Later**, and only with a partner that answers: the lives' adults, or Kris.
- *An oscillator with a phase rule* (mechanism 5): **not to be added**; whatever rhythm there is must fall out
  of the first two.
- **Not a rule "be silent while there is sound", no voice detector that mutes the mouth, no fixed reply delay,
  no rate set to 4 a minute by hand.** The survey lists these as the wrong shortcuts and I agree.

**Before anything is built:** (a) the mouth as it is, measured the way infants are (sounds a minute alone, share
of time vocalising, share of onsets inside a partner's voice against a shuffled control, gaps from the partner's
end to its onset): the baseline, which needs no new mechanism; (b) Choi 2015's equations and constants read
from the PDF; (c) then the drive behind a switch in `organic/stream.py`, said before it runs, measured by the
same observations (they are observations, never targets). The brain being raised now has the old mouth; the
next one is raised with the new one.

### 2026-11-28 11:45 — A raised brain is on the page (level 1); a seed; two voices with the cortex born; replay, three seeds

**The childhood's first level is hosted** (LIVE.md decision 22). After 1,000 captions (1.17 hours lived, on the
clock, babbling 8,397 times meanwhile; its ear held 0.79 of the speech's rows to be sound): typed letters find
an unseen photograph's caption in the first ten of 1,000 at **0.037** (median rank 355); the sound at 0.047 in
the first ten of 300 (chance 0.033; median rank 133 of 300). Both small, as a level this early should be; the
end is what I said numbers for. It runs at 1.6 s a caption beside two probes, so the whole takes about four
hours, not three.

**What typing a word does on the page, measured before telling Kris** (a measure only: the captions' text is
used to check): for twelve words typed alone (pizza, dog, train, horse, banana, cat, bus, kitchen, giraffe,
tennis, snow, beach), 55 of the 60 photographs it calls up first (five each) have that word in their caption,
where 1–5% of its photographs do; the best one stands 4.0–7.3 spreads above the rest. This is **memory of its
own childhood** (photographs it saw while those letters arrived), not naming of something new: on photographs
never seen the same level scores the 0.037 above. On the page the letters' tile shows the photograph (checked
in the headless test: pizza, giraffe, train, kitchen each bring up one).

**Two faults of the page found by that test and mended:** the picture beside a typed line belonged to the line
before it (a recall arrives while the next word is typed); and the last letters of a word were never answered
(a recall asked for within half a second of the last one was dropped). Letters and sound now have a tile each,
so a sound no longer wipes what a word called up.

**Seed 1 of the born ear, reader 2: 0.091** (0.024 / 0.050 / 0.066 / 0.078 along the life; control 0.016). I
said 0.075–0.097: **held**. Seed 0 was 0.086. Seed 2 is at 0.071 at 7,500 and ends within minutes.

**Two voices with the hearing cortex born too, the pair 2→1** (said at 08:58: later voice 0.75–1.1 of alone,
first voice keeps at least 0.7, cortex hardly moves): first voice 0.033 at the change and **0.034** at the end
(kept, **held**); later voice 0.013 before it is heard, **0.035** at the end against 0.031 alone (1.13: **just
over** what I said); the cortex's kinds against themselves at the change: median 0.99, lowest tenth 0.98
(**held**); the two voices share the sound kinds as before (overlap 0.45). So a cortex that has slowed serves a
second voice as well as a prepared one did. The pair 1→2 is running.

**Replay of every moment in sleep, the third seed** (`tagb_s0` ended at 130,000; lists put right; no life is
running now). Against the life with nothing changed, seeds 0 / 1 / 2: first words 0.44 / 0.42 / 0.47 against
0.47 / 0.46 / 0.46; two words 0.46 / 0.39 / 0.46 against 0.48 / 0.40 / 0.49; pages 0.21 / 0.17 / 0.19 against
0.19 / 0.18 / 0.18; echo 0.69 / 0.60 / 0.41 against 0.51 / 0.40 / 0.52. **Nothing on three seeds**, as with the
replay of rewarded moments: sleep replay of either kind neither protects a stage nor harms one here.

### 2026-11-28 12:29 — Level 2 hosted; seeds; the pair 1→2 with the cortex born; the mouth's baseline (said before it runs)

**The childhood's level 2 is on the page** (2,500 captions, 2.92 hours lived, 21,198 babbles; hosted 12:28, the
page test passes). Typed letters find an unseen photograph's caption in the first ten of 1,000 at **0.057**
(0.037 at level 1; median rank 263); the sound at 0.093 in the first ten of 300 (0.047; chance 0.033). In the
test "sound lost" read 6.9 s: at start a raised brain has its childhood's photographs to make ready while sound
is already arriving; to watch as the childhood grows.

**The born ear on reader 2, three seeds: 0.086 / 0.091 / 0.077** (controls 0.008 / 0.016 / 0.007): mean 0.085. I
said 0.075–0.097 for the two new ones: **held**. The same reader with everything prepared and each caption
known whole (seed 0): 0.090.

**Two voices with the cortex born, the pair 1→2:** first voice 0.034 at the change, **0.025** at the end
(0.74 kept; median rank 344 → 415; I said at least 0.7: **held**, barely); later voice 0.024 before it is
heard, **0.042** at the end against 0.026 alone (1.6 by the ratio, which I had said would be 0.75–1.1: **out**;
by median rank the other way, 384 against 362 alone: the ratio of two numbers this small says little); the
cortex's kinds hardly moved (0.99, lowest tenth 0.98: **held**). Both pairs with reader 1 now agree with the
kept-cortex runs: the second voice is learned about as well as alone, the first is kept in one order (2→1)
and loses a quarter in the other (1→2).

**The mouth's baseline, before any drive is built** (`experiments/mouth_turns_check.py`: the observations the
survey lists, on the level-2 brain; observations, never targets). **What I say:** alone it makes about 120
sounds a minute and vocalises about 40% of the time, as regular as a clock allows (spread over mean under
0.6), with no silence longer than three seconds. Spoken to, its sounds fall inside the voice exactly as often
as the voice sounds (within three points of the voice's share of the time, and of the turned control), at the
same rate inside the voice and in the gaps, and the first sound after the voice ends comes at a median of
0.2–0.4 s because one was coming anyway. An infant: about 4 a minute, 5–7% of the time, in bouts.

### 2026-11-28 12:40 — The mouth as it is, measured; and a published drive in its place (said before its run)

**The baseline, read** (`out/bench/mouth_turns_level2500_s0.log`; everything I said held, as it should for a
clock): alone, **124.5 sounds a minute, vocalising 42% of the time**, one sound every 0.48 s as regular as a
metronome (spread over mean 0.12), the longest silence in ten minutes 0.7 s, one bout of 1,245 sounds. Spoken
to (150 captions never heard, 3 s between): 123.2 a minute; **55% of its sounds start while the voice sounds,
and the voice sounds 56% of the time** (the turned control: 56%); 122.0 a minute inside the voice and 124.8 in
the gaps; the first sound after the voice ends at a median of 0.22 s, because one was coming anyway. An infant
alone: about 4 a minute, 5–7% of the time, in bouts.

**The model, checked at its source.** Choi, Takahashi & Ghazanfar 2015 (read in full on PubMed Central by a
second agent, which could quote only short passages): a drive D, an auditory trace A, a motor output M;
D′ = α|D| − A + noise; A′ = −bA + I while a call is heard; when D reaches T a call lasts 1.5 s and D returns
to 0; α = 0.0003, T = 1,000, b = 0.001, noise of spread 0.5, I = 0.0002 for a loud call and 0.0001 for a soft
one, step 0.01. The paper says its figure's time is in seconds and does not give the constants' unit, how the
noise is scaled, or what A does when the call ends. **My readings, each tried:** taken per second the model
never calls in an hour; taken per millisecond it calls every 18.6 s (10–90%: 13.7–33.4 s) with the noise
scaled by the root of the step, every 22.9 s without. So the constants are per millisecond (my inference), the
noise scaled as the method named in the paper does, and A fades by its own equation after the voice. With
those: constantly spoken to (3.7 s of voice, 3 s of gap) the model **never calls**; with one 3 s call every
20 s it calls 7 times an hour, never inside the call, 6.4 s after its end. The animals: a call about every
10 s alone, replies 3.1–4.4 s after a call. So as published it is slower and more easily silenced than the
animal it describes, and it has nothing that makes a voice *elicit* a sound, which is what a young infant's
does (the survey's point 2). It is the published form of "a drive, spent by calling, held down by a voice",
and that is what goes in first, unchanged.

**In the brain** (`voice_drive` in `organic/stream.py`, off unless given; the default path is untouched): the
mouth's race, which chooses the gesture, runs only while the mouth is open for a call. I is 0.0002 times how
far the world's sound stands between the room's level and the loudest lately (the paper has two levels, loud
and soft at half), and nothing when the ear holds the moment to be quiet. A trial of three minutes alone: the
mouth opened 7 times, three sounds each.

**What I say for the full observation** (the same script, `DRIVE=choi`, on the level-2 brain). Alone, ten
minutes: the mouth opens **2–4 times a minute**, 2–3 sounds each, so **6–12 sounds a minute and 2–4% of the
time**; spread over mean of the intervals above 1.5 (bouts); a longest silence of 30–60 s. Spoken to with 3 s
gaps: **under 2 sounds a minute**, none or nearly none starting inside the voice. Spoken to with 20 s gaps
(a second run): 1–3 openings a minute, **under a tenth of them inside the voice**, the first sound after the
voice ends at a median of 5–12 s. What it will *not* show, and an infant does: more sound when spoken to than
alone, and overlap. That gap is the next piece (a voice raising arousal), not a tuning of this one.

### 2026-11-28 12:54 — The drive, read (one prediction wrong); level 3 hosted with it; Kris's next questions

**The published drive in the brain, read** (`out/bench/mouth_turns_level2500_choi_s0.log`, `..._gap20_s0.log`).
Alone, ten minutes: the mouth opened **26 times, 2.6 a minute** (I said 2–4), a median of 20.2 s apart, three
sounds each: **7.9 sounds a minute, vocalising 3% of the time** (said 6–12 and 2–4%), in 26 bouts, spread
over mean 1.60 (said over 1.5), the longest silence 60.6 s (said 30–60: a hair over). The clock it replaces:
124.5 a minute, 42% of the time. An infant alone: about 4 a minute, 5–7%. Spoken to with 3 s between
captions: **not one sound in 17 minutes** (said under 2 a minute: held).
**Spoken to with 20 s between: wrong.** I said under a tenth of the openings would fall inside the voice.
**41% did, and the voice sounds 16% of the time**: 13.1 sounds a minute while the voice sounds against 3.5 in
the gaps, and the first sound after a voice ends at a median of 23.5 s (said 5–12). The reason, as far as I
can see it: the drive's own period is about 20 s and the captions came every 23.7 s; the inhibition my mapping
gives is weak (I rises with how far the sound stands above the room, and is nothing between syllables), enough
to hold a low drive down but only to slow a drive that is already high, so the two rhythms lock with the call
landing on the voice. With the paper's own input (0.0002 for the whole of a call) my stand-alone run put no
call inside. So what a heard voice does here depends on a mapping the paper does not give, and the result is
the mapping's as much as the model's. **Not settled; the mapping is the next thing to look at, not to tune
until the number looks right.**

**Hosted since 12:53: the childhood's level 3 with this drive on** (5,000 captions, 5.8 hours lived; typed
letters find an unseen photograph's caption at **0.075** in the first ten of 1,000, the sound at 0.100 in the
first ten of 300). LIVE.md decision 24. Kris asked for a brain that is not babbling without end to test, and a
drive that is published and unchanged is the honest thing to put there, with what is known of it said.

**Kris, 12:46** (after testing level 2): the eye should be "a blob like UX", the saccade lines fewer and
fading faster (done: a soft blob breathing a little, a trail of at most four lines gone within a second);
"people do hear themselves when talking it should eventually recognize its own voice when talking (no
headphones on me) how does that work in the human brain? research it too" (a second survey is running →
docs/RESEARCH_OWN_VOICE.md); and whether a lightweight open-weight talking model would be better, "although
thats not good right because sounds should come straight from mouth eventually no?". **My answer to the last,
given to him:** he is right. A trained speech model would make the page *sound* like speech without the brain
having learned to speak: the behaviour would be installed, not grown, and what he would hear would say nothing
about the brain. What can be borrowed is a body: the cochlea is one, the vocal tract is one. A better vocal
tract (consonants, a jaw, voicing that can stop) is anatomy and may be taken from published articulatory
synthesis; what the mouth does with it has to be the brain's.

### 2026-11-28 13:26 — The staged lives' old brains, counted and cleaned; the own-voice survey is in

**Kris, 13:21:** "what do you mean old brains of ended staged lives how many are we keeping and why?" Counted:
the final brain and ear of **65 ended lives** (24 arms, mostly three seeds each; 130 files, 90 GB) and **153
stage checkpoints** of them (a copy each time a life passed a stage; 115 GB): **205 GB**, not the 160 I had
been writing. Why they were there: each life saves itself at its end and at every stage, and I had been
treating their removal as his to decide, though his standing rule (2026-11-27) already says old brains nothing
uses may go once checked. Nothing in the paper needs them: every figure and table is made from the lives'
logs, which are kept. **Deleted at 13:25: 112 final files and 144 checkpoints, 167.2 GB** (list:
`out/monitor/deleted_2026-11-28.txt`; the disk went from 70% to 52% full). Checked first: no process had one
open; kid-a serves its own copies. **Kept (45 GB):** kid_s3, conv_s0 and edge_s0 (the lineages kid-a serves or
its preview service names: final brains and checkpoints, so those lives can be continued), cleanw ×3 (the
paper's whole learner, for the questions the paper still marks pending on saved learners) and tagn ×3 (the
newest unchanged lives). All logs, scores and the 153 level cards stay.

**Health at 13:25 raised one alert:** the photo world's writer (`organic-photo`) has written no new question
for 31 hours. No life is running, so nothing waits on it; to be looked at next.

**The own-voice survey is in** (`docs/RESEARCH_OWN_VOICE.md`, an agent's; about 170 references marked by how
far each was read; numbers to be rechecked against the PDFs before any goes into code). In short: a brain does
not label a sound as its own. Its vocal motor system inhibits its hearing from before the sound starts (about
200 ms before in marmoset cortex, where most neurons are suppressed), with two parts: a gate timed to the act,
and a learned prediction of what the voice will sound like. The suppression is not deafness: what does not
match the prediction gets through, more strongly, and drives correction. The prediction is learned, by an
anti-Hebbian rule on the copies of the motor command where the rule is known (electric fish; the mammalian
auditory brainstem). "Mine" is not a stored fact but a condition: my mouth is active and what I hear matches.
Recognising a recording of oneself is a different and weaker ability. The wrong shortcuts it names are the
ones we have or might reach for: a flag, muting the microphone, an engineered echo canceller. The organic
check and a plan are the next entry.

### 2026-11-28 13:36 — The childhood has ended; its last reading; the grown brain is on the page

The page's brain has lived its childhood: 8,927 captions, 10.37 hours on its clock (2 h 21 min of computing),
76,196 babbles, its ear holding 0.80 of the speech's rows to be sound. Read on 1,000 photographs never seen,
captions never heard, nothing learning:

| captions lived | 1,000 | 2,500 | 5,000 | 7,500 | 8,927 |
|---|---|---|---|---|---|
| typed letters, first ten of 1,000 | 0.037 | 0.057 | 0.075 | 0.086 | **0.094** (median rank 178) |
| the sound, first ten of 300 (chance 0.033) | 0.047 | 0.093 | 0.100 | 0.140 | |
| the sound, first ten of 1,000 | | | | | **0.076** (median rank 242) |

**Against what I said (11:13).** The sound at the end, 0.045–0.075: **0.076, a hair over.** Typed letters at the
end, 0.07–0.10: **held** (0.094; the offline measure of letter runs gave 0.093). So the page's own brain, with
its mouth babbling throughout, its ear deciding for itself what is sound and no caption ends told to it, hears
nearly as well as the one-pass probe's ear (0.086 on this reader) and reads letters as well as the offline
measure. One life, one seed.

Hosted at 13:36 with the drive on (the page test passes: a step 3.4 ms on a machine with nothing else running);
level 4 deleted. This is the brain the page keeps until a better one is raised.

### 2026-11-28 13:50 — Kris tests the grown brain; a household of voices (said before it runs)

**Kris, 13:44, after testing the grown brain** (his words, shortened): typed words find images "really well";
"the ear is not really recognizing as well as the text", he said PIZZA, DOG, HORSE and "the text works instant
but not the ear"; "i just see the ear go through a lot of random images"; the mouth is "still just babbles
vocal ... we need to research further and improve on it"; asked "can you say horse, can you say mom it doesnt
do it i thought it was smarter"; the blob should be smaller and smoother; the babble map "would be better to
just show what it's trying to say"; "i dont even understand vocals its trying to say"; "so for now our brain
just evokes images?"

**What is true, said to him plainly.** Yes: this brain's only understanding is association. Letters and
sounds are tied to what the eye held with them, and the tile shows the stored picture (a childhood
photograph, or a camera view of the last ten minutes) that best matches; it makes no picture and no sentence.
It has never been taught to turn a sound or a word into its own mouth's gestures, so it cannot say "horse";
and its mouth can only make vowels. Three reasons his voice finds little, in the order I think they weigh:
(1) it grew up on one reader, and a voice never heard finds 1–3.5%; (2) **a word said alone can fire no sound
unit**: the units are runs of two and three syllable-long stretches, so "dog" and "horse" (one stretch, as a rule) fire
nothing and "pizza" one unit at best; I had not seen this until he tried it; (3) a room and a laptop
microphone against clean recordings.

**Done on the page at once:** the ear's tile keeps the view that stood out and lets a new one in only if it
stands out as much (it was changing twice a second, mostly on chance); the eye is drawn smaller and glides; the
mouth's map is replaced by what it says, as the vowels nearest to its sounds.

**Research started** (an agent → docs/RESEARCH_SPEAKING.md): how infants get from babble to words, and which
vocal tract can be borrowed as a body.

**A household of voices** (`READER=house` in `experiments/live_childhood.py`). The same childhood, but among
thirty readers (those ranked 4th to 33rd by how much they read), 300 captions of each, in turns of twenty: 9,000
captions, no photograph twice. Read at the end on photographs never seen: 1,000 captions in the household's
voices, and 1,000 in thirty voices never heard. Thirty and three hundred are mine (a household is a handful
of voices, a corpus is thousands; thirty is what gives each voice 300 captions in a childhood of this length).
**What I say:** from the sound, the household's voices at **0.02–0.05** in the first ten of 1,000 (the one
reader's brain: 0.076 on its reader), and voices never heard **within 0.01 of that** (0.015–0.045): the gap
between heard and unheard voices, which was the whole of the score for a one-voice brain, mostly closes, at a
lower level. Typed letters about as before (0.08–0.10). The earlier many-voice ear (11-27, fitted pieces) was
at chance; if this one is too, then following the voice (the circuits) is not enough and the one-stretch
units and a voice's own space are the next things to look at.

### 2026-11-28 13:55 — Kris asks for more data and a bigger brain: what we hold, how big it is, and a first test of size

**Kris, 13:54:** "we need to take more audio and video for training dataset then, what if we used youtube api
... many have captions too we can slowly build a dataset also how big is our structure and making it bigger
could it improve also?"

**How big the hosted brain is** (counted from its file): about **50 million numbers**. A third is the eye's
relay (4,096 × 4,096, computed in a batch); the two links to sight are 8.4 million each (2,048 sound units and
2,048 letter units onto the eye's 4,096 numbers); the sound units themselves 10.5 million; the ear's relay 1
million. In cells: 256 visual filters, 128 hearing detectors, 2,048 sound units, 2,048 letter units, 32 mouth
gestures. (A staged life's brain is about 257 million.)

**How much it has lived, against what we hold:** its childhood was 9.2 hours of one reader. SpokenCOCO as we
hold it is **711 hours, 592,187 captions, 2,352 speakers**; the Commons collection is 16,674 freely licensed
videos with their sound, still growing. The grown brain has heard 1.3% of the speech on the disk. So more
experience does not need a new source yet.

**YouTube, as I see it** (said to him): the official API gives search and metadata, not the video or its
sound, and its captions call serves only a video's owner; fetching the media means a downloader, which
YouTube's terms forbid, and most videos are all rights reserved. For a public project with a paper that is a
risk I would not take quietly: his call. What gives the same thing with clear terms (each licence to be read
before any download, as our rule says; these are from memory): Common Voice (thousands of speakers, Spanish
too, public domain, with text and no pictures: for an ear that takes to any voice), Localized Narratives
(people describing photographs aloud, COCO's among them), Places Audio (spoken captions like SpokenCOCO's),
and what we already fetch from Commons.

**Would bigger help? What our own numbers say.** The ear is at a ceiling that is not its own: written words
through the same eye and link reach 8.8–9.4%, the ear 7.6–9.5%. So what limits the photograph test is the
eye's code (one layer, 256 filters, 64 pixels), and size should be tried there first; a second layer did
nothing in the lives, and the published soft competition gave four to seven points on CIFAR, so a better eye
is more likely to be a better rule and more pixels than more of the same. Whether the ear is short of *units*
can be tested today.

**A first test of size, said before it runs:** the born ear on reader 2 with **four times the sound units**
(4,096 of each sort in place of 1,024; `K23=4096` in the one-pass probe), beside 0.086 / 0.091 / 0.077 on three
seeds at 1,024. **What I say: no gain beyond the seeds' spread, 0.075–0.095**, because the eye's ceiling is
where it already is; if it comes out over 0.10 I am wrong about the ceiling and the ear was short of units.

### 2026-11-28 14:18 — From babble to words: the third survey, the organic check, and the path

Kris (13:44): the mouth is "still just babbles", "i dont even understand vocals", "can you say horse, can you
say mom it doesnt do it ... we need to keep improving it". The survey is `docs/RESEARCH_SPEAKING.md` (an
agent's; references marked by how far each was read; its unverified items are listed at its end and nothing
of theirs goes into code unchecked). With `docs/RESEARCH_OWN_VOICE.md` it gives one picture.

**What they say, together.**
- **Infants do not get to words through vowels.** They get there through a rhythmic opening and closing of
  the mouth on top of voicing: canonical babbling ("bababa"), from about 7 months, about three cycles a second.
  Our mouth cannot close. That, before anything in the brain, is why it can only make vowels.
- **That step needs hearing oneself.** Deaf infants reach canonical babbling late or not at all, and soon
  after an implant is switched on. Our word-learning ear is kept from the mouth's sound by a flag. So the
  flag is not only the wrong shortcut for telling voices apart; it removes the teacher.
- **How a brain hears itself:** the motor act quiets hearing from before the sound and predicts what will be
  heard; what does not match gets through more strongly and drives correction. The prediction is learned, by
  an anti-Hebbian rule on copies of the motor command where the rule is known. Not deafness, not a label.
- **Imitation at first is mostly the adult's.** The mother matches 41–57% of the infant's sounds; the infant's
  own imitation of vowels at 3–5 months is a shift in what it produces, not a copy on demand. A prompt reply
  makes babble more syllabic within ten minutes; the same replies at unrelated times do not.
- **First words are made of syllables the child already babbles.** So "mama" is a fair first target and
  "horse" is not (its hiss comes late in children too).
- **Our vowels are hard to tell apart for known reasons:** each is one fixed pair of formants with no movement,
  at a pitch so high that the formants are sampled sparsely; at an infant's pitch only /i a u/ are safe.
- **No published model reaches understandable words by local rules alone.** Hebbian models stop at vowels;
  the ones that reach words use a designed reward and a teaching caregiver, or a trained recogniser. So this
  is the frontier, and I should not promise Kris words soon.

**The organic check, and the order** (the survey's eight steps, as I take them; body may be borrowed, brain
learns by local rules, each step measured by the observation used on infants, never tuned to it):
0. **A voice whose vowels can be heard** (body; a repair): formants that move into and out of a vowel, a
   breathy source with drifting pitch, one consistent tract length. Not to be done by lowering the pitch to an
   adult's.
1. **A tract that can close, and a jaw** (body): a tube model at an infant's 7–8 cm with a jaw or lip opening
   that reaches zero, a tongue, a velum. Designs to borrow: the Pink Trombone tract (MIT licence) or gnuspeech's
   tube model (GPL-3, with a 7.5 cm voice). One more thing for the mouth to babble with, treated like the rest.
   Not a list of syllables, not a "ba" gesture, not a table from phoneme to formant.
2. **Hearing itself makes babble syllabic** (brain): the ear hears the mouth (the flag goes; the gate and the
   learned prediction from the own-voice survey take its place), and a gesture followed by strong activity in
   its own ear is strengthened. Should emerge: "bababa"; and with the ear cut off, it must *not*.
3. **A map from sound back to gesture**, for syllables: the map babbling already learns, extended from a point
   to a short path and learned backwards too (Hebbian, one loop delay apart).
4. **Crossing from a person's voice to its own:** when a person answers its sound with theirs, the two are
   active together and ordinary association ties them. Needs a person who answers.
5. **The reply shapes the form** (the turn-taking mechanism's reward applied to the gesture before the reply).
6. **Drift** toward the speech it hears: nothing new, should fall out of 4.
7. **A heard word evokes a rough sequence:** gestures made in a row become linked in order; the ear's trace
   holds a word's syllables together for a moment and each evokes its gesture. "Say mama" answered by two
   closed-then-open syllables would be success here; "horse" answered by a vowel is the correct result.
And beside 7, the piece I had sketched for typed words: letters and sound units are heard together in a
childhood with subtitles, so a Hebbian link between them would let a typed word sound inside and reach the
mouth by the same road. To be checked against reading research before it is built.

**What I will not do:** a speech model; a designer's table from word to gestures; a reward for matching a
word; adult recordings replayed.

**What comes first:** steps 0 and 1 are body and can start now (`organic/vocal.py` is 43 lines of formant
filters; a tube tract is a few hundred). Step 2 is the first that touches the brain and waits for both the
tube and the own-voice gate. I will build the tube as a probe, check its vowels and closures by their spectra
(I cannot hear it; Kris can), and say what I expect before the brain is given it.

### 2026-11-28 14:50 — A mouth that can close: the tube tract as a body (steps 0 and 1), checked by what I can measure

`organic/vocal_tube.py` (`TubeTract`; inner loop in C, `organic/_tube.c`, compiled once with the system's
compiler): ten sections of tube, 7.3 cm from glottis to lips, a nose of six sections behind a soft palate, waves
scattered wherever the width changes. The design is the Pink Trombone's tract (MIT licence) shortened to an
infant's length and written anew. Four things a muscle sets: where the tongue's hump is, how high, how far the
lips are open, how far the soft palate. The voice: a glottal pulse at 400 Hz, irregular and drifting, with
breath; it dies away when no air can leave (mouth and nose both shut) and returns when a way opens (the two
times, 70 and 30 ms, are mine: to be checked). The old tract and everything that uses it are untouched; no brain
has this body yet.

**Moved by hand** (`experiments/tube_tract_check.py`; a body's test, not behaviour):
- **The physics is right where it can be checked exactly:** a tube of one width resonates at 1,200 / 3,600 /
  6,000 Hz, which is what a 7.3 cm tube closed at one end must do.
- **Three vowels with different resonances** (a click through each shape): tongue low and mouth open 1,520 /
  3,990 Hz; tongue high and front 490 / 6,130; tongue high and back with the lips nearly shut 660 / 1,990. As a
  400 Hz voice the three differ in which harmonics stand up (the fourth for the first, the fundamental alone
  for the second, the first two and the fifth for the third). Whether a person tells them apart I cannot say.
- **Closing the lips bends the sound on the way:** on the open vowel the first resonance falls 1,520 → 1,230 →
  760 → 350 Hz as the lips go from open to nearly shut, and the second 3,990 → 3,280. Nobody wrote that down;
  it is what the tube does. It is the cue a listener uses for "b".
- **Shut is silent, and the nose hums:** lips shut, nose shut: nothing comes out; with the soft palate open,
  a hum 8 dB under the vowel, resonating at 510 Hz.
- **A narrow place hisses:** breath through nearly shut lips is 7 dB louder than through an open mouth.
- **Fast enough:** 200 ms of sound takes 11 ms to make (the old tract far less; a gesture's sound is made in
  one go, so a step of the clock in which a gesture starts will run late by a step: to be spread over steps
  when the brain gets this body).
- **Not right yet, or not known:** shut lips are perfectly silent (a real voiced closure still sounds faintly
  through the cheeks); the first 20 ms after release are 9 dB louder than the vowel, which may be the low first
  resonance passing over the voice's pitch, or a pop; the tongue cannot close the tube (only the lips can), so
  "d" and "g" are not in this body yet.

Four sounds were sent to Kris to hear (three vowels on the new tract, the same on the old, lips cycling three
times a second on the open vowel, and the same with the nose open): he is the ear for this step.

**What I say before the brain gets it** (step 2, not built): given this body with the lips as one more thing to
babble with and nothing else changed, babble will have closures at chance, ill-timed with the voice (the
survey's "marginal babbling"), and no rhythm; rhythm and timing should come only when the ear hears the mouth
and what makes a strong sound is strengthened. If plain babbling on this body already gave "bababa", that
would be my shape of the gestures doing it, and I would have to look for where I had built it in.

### 2026-11-28 15:34 — The hosted brain is given the mouth that can close (Kris asked to hear it on the page)

Kris, 15:25: "is it deployed the mouth? so i can check it on the kid a live". It was not. Now it is (LIVE.md
decision 26): `give_tube` in `organic/stream.py` gives a brain the tube tract; its 32 motor units become shapes
scattered at random through what the muscles can do (tongue place and height anywhere, lips from pressed shut
to wide so that about one unit in five shuts the mouth, soft palate shut for half: these ranges are mine), and
the mouth's habits and its map from gesture to sound begin again, because what the old gestures sounded like is
no use to a new mouth. Nothing else in the brain is touched; the brain does not yet hear its own mouth with its
word-learning ear, and nothing rewards a closure. This is step 1 only.

Tried offline first, ninety seconds alone with the drive on: 12 sounds in four calls, one with the lips shut;
a step 0.74 ms; the map from gesture to sound started (6 gestures). Six of this brain's 32 units shut the lips.
On the page (headless test, a minute and fifty seconds): no errors; the line of what it says now shows a
closure as "b", or "m" with the nose open, for the eye only.

**What I said before** (14:50) stands as the prediction for what Kris will hear: closures at chance, ill-timed
with the voice, no rhythm; mostly vowels still, some of them cut short or muffled by a mouth half shut, now
and then a "ba"-like or "ma"-like release. If it already sounds like "bababa", I built it in.

### 2026-11-28 15:44 — Kris, after hearing the new mouth: the voice, the pictures, faces, and vision from video

**Kris, 15:40** (shortened, his words): the voice is "too robotic can we find a better voice for it, or you
think we should try to simulate the voice biologically i dont know if its too big of a scope"; "i'm not
conviced on the pictures type of saving memories we are doing is memory really work like that?"; the blob
"still too big could be smoother"; "its really bad at following faces like humans do vision needs work"; "hows
it going getting videos for dataset?"; and the turn: "even though cifar images is nice, that's not how humans
live usually videos are dynamic ... images are basically static videos for our brain no? and that's why
there's optical illusions ... back to the drawing board we should research further and improve".

**Two runs read meanwhile.**
- **Four times the sound units: 0.077** (0.023 / 0.046 / 0.064 / 0.071 along the life; control 0.010), beside
  0.086 / 0.091 / 0.077 on three seeds with 1,024 of each sort. I said no gain (0.075–0.095): **held**. The ear
  is not short of units; a bigger ear buys nothing on this test.
- **The household of thirty voices, so far: at chance from the sound.** In the first ten of 300 (chance 0.033):
  0.053 / 0.037 / 0.017 for the household's voices and 0.053 / 0.040 / 0.033 for voices never heard, at 1,000 /
  2,500 / 5,000 captions, median rank 148–150 and 131–136 of 300. Typed letters in the same brain: 0.047 / 0.067
  / 0.093. I said 0.02–0.05 of 1,000 at the end; it is heading for chance, as the many-voice ear of 11-27 was.
  The end comes about 17:10. If it stays there: an ear that follows a voice with its circuits is not enough to
  put thirty voices' sounds on the same units; the one-reader result does not grow into many voices by more
  hearing alone.

**What I told him, in substance.**
- *The voice.* Keep it a body the brain drives; make the body better. What makes it robotic is mostly mine and
  cheap to mend: a glottal pulse that is a bare cosine, ten lossless sections, every gesture a 200 ms step with
  a stop between, no loss in the walls. A trained voice model would sound human whatever the brain did, which
  is exactly what would stop us hearing the brain. Not a large scope: the source and the losses are a few
  days of small steps, each checked by his ear.
- *The pictures.* The brain keeps no pictures. What it keeps is the link: for each sound unit and each letter
  unit, the running average of what the eye's code was with it. The pictures are the page's way of showing a
  person what such an averaged code is like, by finding the stored view nearest to it: a way of reading the
  brain, not its memory. He is right that it misleads: a crisp photograph says "it remembers this photograph",
  and an average of many views is not that. And what the brain itself lacks is real: nothing in the page's
  brain remembers one moment (the staged lives had a store for that), and nothing rebuilds a scene from part of
  it. A survey of how recall works is running (docs/RESEARCH_MEMORY.md).
- *Faces and video.* He is right, and our own measurement says so: on video of held objects, real order
  taught this cortex nothing that shuffled frames did not, so it is a cortex for stills. Newborns turn to
  face-like patterns from birth by a route under the cortex; pursuit comes in over the first months; a
  stabilised image fades, so seeing is of change. Vision is to be rebuilt around a stream, from what is
  established: a survey is running (docs/RESEARCH_VISION_VIDEO.md). The benchmark on stills stays as the
  literature's row, as he ruled before.
- *Video in hand:* 17,752 freely licensed Commons videos with their sound, 543 hours whole, of which the first
  two minutes of each are kept at the eye's size (9.4 million frames, 260 hours at ten a second); mostly
  vehicles, animals, nature, people. And CORe50's handheld objects. None of it is from an infant's point of
  view; the survey is asked what exists there.

**Done on the page:** the eye's mark a third of its size and eased with a little weight of its own.

### 2026-11-28 15:53 — Is it converging, or would more data, more time, a bigger brain keep helping? (said before the run)

**Kris, 15:48:** "an important question also is if training is converging to these values of performance or
greatly increasing dataset and time of training would keep increasing performance same with model size".

**What the curves we have already say.**
- *One plastic layer on a fixed code slows down by itself.* CIFAR seen once: 39.8% after 500 pictures, 59.5%
  after 5,000, 68.7% after 50,000: twenty points for the first tenfold, nine for the second. The streaming
  discriminant the same (37.5 / 62.0 / 73.9). Halving per tenfold points at a ceiling a few points higher, set
  by the eye's code and not by how much is seen.
- *The staged lives have stopped:* first words flat near 0.46 from 50,000 moments on, pages near 0.4, the stage
  after at nothing. More moments of the same did not move them.
- *The ear on one reader was still rising when its reader ran out* (3.2 / 4.8 / 5.9 / 7.2 / 8.6% at 1,000 to
  8,927 captions), and so were typed letters in the childhood (3.7 / 5.7 / 7.5 / 8.6 / 9.4%). Not converged
  inside the data they had; no one reader has more.
- *Size, where tried:* four times the sound units, no gain (today); a second visual layer, +0.01 (the lives).
  Published work says more filters in one layer do help on stills, up to thousands. Not tried by us at scale.
- *And one thing no amount of data mended:* thirty voices (at chance so far).
The structural reason I expect a ceiling: in this brain experience improves the *reading* of a code (the
links), and the codes themselves stop improving once developed. A system that keeps getting better with data
has features that keep getting better. Ours does not have that yet; it is what learning from video is for.

**The measurement** (`experiments/scale_probe.py`): the one part that can be given far more than it has had.
Typed letters tied to sight, as on the page, on every caption COCO's training photographs have: about 117,000
photographs never seen before one after another (the page's brain has had 8,927), then their other captions (up
to 590,000 captions in all: more telling, nothing new to see); read along the way on 1,000 photographs never
seen; three sizes of link (2,048 units as on the page, 8,192, 32,768); and beside it a second-order reader
(ridge) on the same units and code, to say whether the Hebbian link or the code is what limits. A trial on
3,000 photographs: 7.7% at 3,000, 9.3% after their other captions.

**What I say.** With 2,048 units: **11–15% at 100,000 photographs** (9.3–9.4% at 9,000 is known), each
doubling worth less than the one before and under one point by the end: still rising, clearly slowing. More
captions of the same photographs: one to two points more and then flat. **A bigger link helps only when there
is much data:** 32,768 units level with 2,048 up to 10,000 photographs and 2–6 points ahead at 100,000. The
second-order reader ahead of the Hebbian link at 100,000 by 5 points or more (as on every benchmark so far).
If instead the 2,048-unit curve is flat from 20,000 on, the page's brain is already near what its eye allows;
if it is still gaining two points a doubling at 100,000, I am wrong about the ceiling and data is the lever.

### 2026-11-28 16:19 — A voice on one breath; and a fault in the tube that could have poisoned the hosted brain

**Why it sounds robotic, the part that is the body's.** On the page each gesture is its own 200 ms sound with
nothing between: inside a call, 65% of the time is silence, every sound starts and stops at full strength and
at one pitch. No throat does that: an utterance is one breath, the voice goes on while the mouth moves, and
pitch and loudness follow the pressure of the lungs. `TubeTract.voice` (in `organic/vocal_tube.py`) is that:
the next stretch of one breath; the four muscles each a mass on a spring drawn to its target as fast as it can
without swinging past (the fastest rhythm it could keep set at five cycles a second: mine, to be checked); the
breath's pressure coming up in about 50 ms and dying in about 80, the pitch at 80–100% and the loudness
following it. The same eighteen random shapes both ways (`experiments/tube_voice_check.py`): silent 10 ms
frames inside a call 0.65 as now, 0.01 on one breath; the pitch along a call 390 → 364 → 262 Hz as the breath
runs out. Four sounds sent to Kris; the brain does not use `voice` yet (its mouth is still a sound a gesture;
the mouth's step in `organic/stream.py` has to be rebuilt to make sound as time passes, and the map from
gesture to sound with it).

**A fault of mine, found by that test.** The hiss at a narrow place was scaled by the wave at that place, which
includes the hiss itself: it fed on itself, and with some shapes the tube's numbers grew without bound and
became not-a-number. Twelve of eighteen random shapes did it in the longer sounds; in the 200 ms sounds the page
uses I did not see it, but the hosted brain ran that code from 15:34 to 16:19, and a sound that is not a number
would go into the mouth's own hearing and its map. **Mended:** the hiss follows the air the glottis lets
through; no wave may pass a bound; 1,200 random shapes through both ways of sounding give no bad number and
none clipped. The hosted brain was started again from the clean grown brain on the mended tube (16:19). What I
should have done: run the thousand random shapes before the body went on the page, not after.

### 2026-11-28 16:24 — Two surveys in: how recall works, and vision from video. The organic checks, and what changes

**How recall works** (`docs/RESEARCH_RECALL.md`; an agent's, 298 references marked by how far each was read).
Kris asked "is memory really work like that?" **No.** A cue brings back a pattern of activity in the cortex
that perceived the thing, weaker and coarser and meaning before detail, rebuilt each time; it is not a kept
picture found by search. Two learners do it: a fast one (hippocampus) that writes one episode under a sparse
key and completes it from a part, and a slow one (cortex) that learns kinds. **Our Hebbian link is the slow
half and only that:** a prototype per word, which is faithful as far as it goes (a word brings up a kind, in
adults and infants) and holds no moment at all. **The picture search is the page's instrument** (the same
kind of decoding researchers use on brains: "nearest of the supplied set"), and it misled in the ways he
felt: one sharp photograph for a blurred code; a gallery the page holds and the brain does not; never able to
show that nothing comes back.
- **Done on the page (decision 27):** what a word or a sound brings up is shown as a blend of the six kept
  views nearest to the code, blurred where they differ as the code is, and blank when nothing stands out.
- **Organic check for a real memory of moments** (not built; the survey's order): a sparse separated key before
  anything is tied (well established); one exposure writing an index that completes from a part and brings the
  eye's code back; replay at rest; detail lost before gist; a novelty gate. The staged lives' episode store
  (`organic/episodes.py`) is the index in slot form with hand-set size and steepness, and returns reply units,
  not the eye's code: it is the thing to rebuild when this is taken up, not to move over as it is.

**Vision from video** (`docs/RESEARCH_VISION_VIDEO.md`; 255 references). What bears on Kris's points:
- **Why real order taught our cortex nothing** has an animal answer: rats reared on frame-shuffled films keep
  their simple cells and lose complex cells (55% → 39%). A one-layer cortex of patch filters is the
  simple-cell stage, which does not care about order. Time builds *tolerance* in a stage above (a monkey's
  object cells shift with what follows what; chicks build view tolerance from a slow turn and not a fast one),
  and *direction selectivity*, which in ferret and cat needs hours of seeing motion and fails under strobe
  rearing. We have neither stage.
- **Faces:** newborns follow a face-like pattern within minutes of birth, and most of that is explained by
  general biases (top-heavy, dark-on-light, moving, seen through low acuity); a face-specific preference
  appears at about three months; an inborn face template is still a proposal, and the route under the cortex
  is weaker than I said to Kris an hour ago (silencing the thalamic relay abolishes the colliculus's face
  response in monkeys). So: **no face detector, no template.** The general biases go into the eye's priority
  map and whether it follows a face is then an observation.
- **Our eye moves like an adult's, not an infant's:** infants at ten weeks make about 1.6 saccades a second
  (ours 3.5), hold fixation "stickily" until about four months, and pursue smoothly under 15% of the time at
  birth, with a gain of 0.5 at two months and 0.8 by six. Pursuit is a reflex that nulls the slip of the image
  and needs direction-selective units to tell it which way.
- **Seeing is of change:** a stabilised image fades in seconds; the eye's own drift carries fine detail.
- **Order of building, by evidence:** a transient channel with adaptation; fixational drift; the priority map's
  additions (transients, low acuity, the upper field, sticky hold); direction selectivity learned from a
  lagged input, with shuffled frames as the control; pursuit that waits for it; a pooling stage with a trace
  rule (the rules here are computational only); blurry-first input.
- **Material:** infant head-camera corpora need an institutional agreement, and one of them restricts use by
  AI agents: not for us as things stand. Free: what we fetch from Commons, CORe50, and two others to look at
  (their licences to be read first).

**What I take from both, for the order of work** (Kris's direction of 15:40): (1) the mouth speaks on one
breath, when his ear has judged the sounds; (2) vision: the first probe is direction selectivity learned from
Commons video with shuffled frames as the control, because it is the cleanest test of "does time teach this
eye anything now", and pursuit and following faces wait on it; with it the eye's priority map gets the
infant's numbers and biases; (3) memory of moments after those. Each said before it runs.

### 2026-11-28 16:39 — The brain speaks on one breath (hosted); an infant's eye rate; a map on the page; Kris's next questions

**Kris, 16:27** (shortened): he will test the new voice once it is on the page; "if performance doesnt
improve are we generating more clusters? and then pruning? i has to be a slow process probably neurons form
conections slow in human brains correct? ... it feels like we're just embedding images and concepts we wont
push to talking and typing sentences if we keep like this nor words, we need to research further, also i know
they mapped fruit fly brain ... could give hints on how structure leanrs things i feel like memory allocation
dynamics in our brain need work too"; the blended recall "more gibberish and you know what maybe that's fine
it feels more real"; "eye movements still dont feel correct"; and he asked for "a representation of the brain
architecture below the images ... just to have a grasp of what's going on with that brain".

**Done, and hosted at 16:38** (LIVE.md decisions 29–31):
- *The mouth speaks on one breath* (`breath_voice` in `organic/stream.py`, the mouth's step for a tube): while
  the mouth is open for a call the voice goes on, made 50 ms at a time as the clock runs; a gesture only says
  where the muscles are to go, and still counts as "being said" for 200 ms for the map from gesture to sound;
  the lungs run down along the call (by three tenths: mine); when the call ends the voice dies away. Offline,
  three minutes alone: 9 calls, 27 gestures, 16.2 s of sound in 324 pieces with no gap inside a call, every
  number a number, a step 1.3 ms on average (22 ms at worst), the map learned for 13 gestures. On the page
  (headless, a silent microphone): 18 gestures in two minutes, shown as "aui uao mau uaa aui"; no errors. I
  cannot hear it.
- *The eye jumps at an infant's rate:* 1.6 a second in place of 3.5 (ten-week-old infants watching video:
  Gharib & Thompson 2022, as read in the vision survey; a few labs, small samples). Measured on the page: 176
  jumps in 110 s. This is the rate only; the holding of fixation, pursuit and what draws the eye are the work
  ahead.
- *A map of the brain on the page:* ten parts and what leads to what (eye → sight, ear → hearing → sounds,
  keys → letters, all three to the ties; hearing holds down the urge; urge → mouth), each lit when it is used.

**His questions, as I answered them** (from what I know; two surveys are running to check it:
docs/RESEARCH_STRUCTURE.md and docs/RESEARCH_SEQUENCES.md).
- *More clusters, then pruning?* Not in this brain: its structure is fixed at birth. All 2,048 sound units are
  claimed within the first minute or two of sound and are never added to or taken away; the eye has its 256
  filters before the life begins. Nothing grows when learning stalls and nothing unused is removed. Brains do
  both: far more synapses than are kept are made in infancy and pruned over years, and in an adult learning a
  skill new contacts appear within hours and a minority of them last. That is a real gap, not a detail.
- *Slow?* The strength of an existing contact changes in seconds to minutes; a new contact takes hours to form
  and days to weeks to become lasting; the large rewiring of childhood takes years. Ours is all of the first
  kind.
- *Only embedding?* Yes: this brain ties things together and nothing in it orders or produces. That is why it
  cannot say or type a word, let alone two. No model I know of gets to sentences by local rules alone.
- *The fly:* the best mapped learning circuit there is. Its mushroom body is a wide sparse layer with learning
  only at its output, switched on by reward and punishment cells: the same shape the recall survey asks for as
  a "sparse separated key". We hold a copy of the fly wiring data already (fetched earlier for another
  question).

### 2026-11-28 16:52 — "Follow the philosophy": a structure fixed at birth is the wrong brain. And the scaling curve, read

**Kris, 16:50**, to my saying that nothing in the page's brain grows or is pruned: "worrying follow the
philosphy please, ok same with slow connections improve please, we need to improve to be more than just a
embedding with extra steps research deeply to improve ok keep working on it".

He is right, and this is my departure, not a gap I inherited. This project began as a brain whose structure
grows (clusters that grow by their affinity to the problem; watching the structure evolve). The staged lives'
brain still had some of that: word cells came into being when a unit was first heard in a reply, the ear's
units formed by use. When I built the real-time brain I took the short road for every organ: a fixed number
of units, all claimed at once, read through dense links. I did not flag it, and should have.

**How fixed it is, measured on the hosted brain** (10.4 hours lived):
- All 2,048 sound units are claimed within the first hundred captions of a life of 8,927 (the first
  stretches of sound each found one) and none is ever added or lost.
- Every unit is used about equally: 75 to 157 wins each, the median 109; half of all wins are carried by 956
  units, which is as even as it can be. The rule that keeps every unit in use (a handicap for a unit that wins
  often) leaves no unit idle and none for something new. The brain raised among thirty voices looks the same
  (85 to 133 wins): thirty voices had to share units that one voice had already filled.
- The link from sound to sight is 8.4 million synapses and every one of them is non-zero. Nothing is ever
  absent, so nothing can form, and nothing is removed.
- The eye's 256 filters and the ear's 128 detectors are a number I chose.
So "an embedding with extra steps" is a fair description of what is there: a fixed table of units and a dense
linear map.

**What changes** (queue item 0 from now): growth and pruning are part of the design of every organ, from
biology. Research first, as he says: the survey on structure is running (docs/RESEARCH_STRUCTURE.md: synapse
formation and pruning and their time scales, what recruits new units, how a memory is allotted, the fruit
fly's mapped learning circuit), and the one on sequences (docs/RESEARCH_SEQUENCES.md). Then the organic check,
and a first probe where it is easiest to see: sound units that are recruited when something new is heard and
not all at once, synapses that start absent, form slowly where two sides are active together and are removed
when unused, in a life with a second voice, where the fixed brain is known to fail. Said before it runs.

**The scaling curve, read** (`out/bench/scale_letters_s0.log`; said at 15:53). Typed letters to sight, Hebbian
link, photographs never seen before one after another; the right caption in the first ten of 1,000:

| photographs seen | 1,000 | 2,000 | 5,000 | 10,000 | 20,000 | 50,000 | 100,000 | 117,287 |
|---|---|---|---|---|---|---|---|---|
| link of 2,048 units (the page's) | 0.050 | 0.063 | 0.094 | 0.107 | 0.124 | 0.137 | 0.153 | 0.148 |
| link of 32,768 units | 0.052 | 0.065 | 0.099 | 0.103 | 0.127 | 0.142 | 0.148 | 0.153 |
| a second-order reader, 2,048 units | 0.035 | 0.057 | 0.080 | 0.127 | 0.151 | 0.187 | 0.216 | 0.218 |

With one more caption of each photograph (234,574 captions): 0.151 / 0.162 / 0.230. The rest is still running.
- **More experience keeps helping, slowly:** I said 11–15% at 100,000: **15.3%, at the top.** From 10,000 on each
  doubling is worth about a point to a point and a half (I said under one by the end): about four and a half
  points for ten times the photographs. Not converged; nowhere near worth ten times the life.
- **A bigger link does nothing:** I said 2–6 points ahead at 100,000 with sixteen times the units: **wrong,
  level at every size of life.** With the four-times-larger ear of this afternoon that is twice today that
  more units of the same kind bought nothing.
- **The reader is what limits, more than the eye:** the second-order reader on the same 2,048 units and the same
  code is behind the Hebbian link up to 5,000 photographs and ahead from 10,000, by 6.5 points at 100,000 (I
  said 5 or more), and its curve is steeper. So the answer to "would more data keep increasing performance" is:
  for this brain a little, for a better learner on the same senses a good deal more. The gain is in how it
  learns, not in more of it or bigger.

### 2026-11-28 17:03 — Kris hears the one-breath voice: static, no words, eyes not on things. What was mended, and what he is owed

**Kris, 16:56** (shortened): "the model is not responding words to me still babbling it has a lot of static the
voice and a bit more when finishes talking ... i thought the model was able to talk back words at least why
havent we achieved that do we need to feed it more conversations between two people? fixations are not focusing
on things correctly either the only thing that works and feels hacky is typing a single word and showing me the
picture ... it may very well be that we are missing a ton of human features and brain scale architecture even if
numbers tell us numbers dont do it ... initial size numbers should not deter us from trying with bigger
architectures of course constrained to hardware".

**The static was mine, four faults in the body, measured and mended** (`organic/vocal_tube.py`, `_tube.c`):
(1) the glottal flow had a corner at the moment of closure, so every cycle struck the tube like a click and the
high resonances rang (jumps of half the full scale from one sample to the next); now it eases in and out;
(2) the pitch trembled inside each cycle (my "jitter" was applied sample by sample); now it wanders a little
from cycle to cycle; (3) the breath's hiss did not die with the breath (it stayed at three tenths), which is
the "bit more when it finishes"; now breath and voice die together: 300–400 ms after a call the tract is at
−75 dB where it was at −49; (4) each 50 ms piece was taken down to 16 kHz by itself, so every join clicked,
twenty times a second; now one unbroken filter. And the open end now turns back less of the high notes, as a
mouth does (how much: mine, to be judged by ear). After: the part of the sound above 4 kHz is 22 dB under the
whole; the voice stands 11 dB over what is not voice (a rough measure, by how well the sound repeats at its
pitch); 600 random shapes give no bad number and none clipped. Hosted 17:01. Whether it is still "static" to
an ear I cannot tell.

**Why it does not answer in words** (said to him plainly). Nothing in the real-time brain has ever been able to:
it ties sounds and letters to sight and that is all. The brains of this project that answered in words are the
staged lives' (in letters, about 0.46 above blind answering at first words), and they did it with one thing the
real-time brain lacks: cells that learn, from what an adult says next, which unit comes next, given what is in
view and what was just heard. More conversations would not help it now: there is nothing in it that could use
them. They will matter when it has that, and again when being answered is what teaches it to wait.
**Proposed, pending the sequences survey:** bring that mechanism onto the clock for letters first (predict the
next letter from what the eye holds and the letters just before; then let it type what it predicts), because
letters need no mouth; speech follows the speaking path. Flagged as he asked: as the lives had it this is one
dense layer of fixed size, so it is to be designed with growth from the start (the lives' word cells did come
into being one at a time) and not copied over.

**The eyes:** not mended. The rate is an infant's now; what draws the eye is still colour contrast and motion
over nine places. The vision survey's order stands (what a newborn's eye is drawn by; pursuit after direction
selectivity).

**Size:** he is right that today's numbers do not settle it. What they tested is more units of the same flat
kind read the same way (four times the sound units; sixteen times the link). They say nothing about depth, a
structure that grows, or a better rule at size. The machine: eight cores, 15 GB, and an 8 GB graphics card that
at present only serves the staged world's judge and could carry large matrices without any backpropagation.
Bigger is to be tried when the structure can grow, within that.

**Two runs.** The household of thirty voices at 7,500 captions: 0.040 and 0.030 in the first ten of 300 from
the sound (chance 0.033); its last reading is being made. The scaling run with the photographs' other captions:
flat (0.148 / 0.162 / 0.235 for the page's link, the sixteen-times link, the second-order reader at 351,861
captions).

### 2026-11-28 17:10 — How a brain's structure grows: the survey, the organic check, and a first probe (said before it runs)

`docs/RESEARCH_STRUCTURE.md` (an agent's; 417 references marked by how far each was read; its candidate forms
are proposals, the numbers are the papers').

**What it says to Kris's questions.**
- *"Are we generating more clusters, and then pruning?"* A brain does not add units when learning stalls.
  Cortex's neurons are there at birth. What is overproduced and pruned is **connections**: synapse density
  peaks at about three months in auditory cortex and after fifteen months in prefrontal, about half again above
  the adult's, and pruning runs for years (into the third decade in prefrontal cortex). New neurons are a
  steady trickle in a few places (the hippocampus's dentate gyrus, high in infancy), kept if used; nothing shows
  them being made because performance stalled.
- *"Neurons form connections slowly, correct?"* Half right. A new contact grows in seconds and is a working
  synapse within a day or so; learning a skill adds a tenth more contacts within an hour. **The slow part is
  selection:** three quarters of the new ones are gone in two weeks, and very few last. Fast to form, slow to
  keep.
- *What makes one form or go:* forming follows novelty, a broadcast signal within a second or two of the
  coincidence, and sleep; removal follows disuse *relative to the neighbours on the same cell*. No global
  threshold, and no sign that a performance error triggers growth.
- *Which cells get a memory:* the most excitable at that moment, and they stay excitable for hours, so events
  close in time share cells; inhibition keeps the number of cells constant. **Claiming every unit by a single
  winner in the first minutes, and forcing equal use with a counter, has no counterpart.** That is what the
  page's brain does.
- *The fly's mapped learning circuit:* about 2,000 cells in a wide layer, each reading 6–7 of about 150 inputs
  chosen mostly by chance and wired without experience; one inhibitory cell holds 5–10% of them active; the
  only fast learning is at their outputs, and only when a teaching cell (reward, punishment, or novelty itself)
  fires within about a second. Our sound layer has the fly's count (16 to 1 against 13 to 1) and none of its
  design: ours reads everything, learns its inputs as prototypes at once, lets exactly one unit answer (one in
  2,048, a hundred times sparser than the fly's), and its links change with no signal saying when.
- *Why thirty voices failed, by this:* learning by competition with nothing to gate it is known to be unstable
  when the input keeps changing, and infants themselves begin tied to a talker, with many talkers *hurting*
  word-to-thing learning at 7–9 months. So "works at once for thirty voices" is more than an infant does.

**The organic check** (the survey's ten mechanisms, as I take them; all are connections' or cells' own
affairs, none is a schedule or a score):
1. more links than will be kept, pruned by use relative to a cell's other links (well established);
2. one inhibitory unit holding a set of cells active, not one winner (well established);
3. links that form fast and survive only if used again (well established);
4. change gated by a novelty signal the brain computes itself, over a trace of a second or two (well established);
5. a plastic period that closes by what has been learned, not by the clock (well established);
6. allotment by excitability, in place of a counter that forces equal use (established in rodents);
7. selection in sleep; 8. links on several time scales; 9. a trickle of young units; 10. recruiting on mismatch,
   which should fall out of 2, 4 and 6.
**All ten go into the design of the sound layer and then of every organ.** The order: 2 first (it replaces the
single winner, and everything else stands on a set of active cells), then 3 and 1 (links that form and are
pruned), 4 (novelty), 6 (excitability), then the rest.

**The first probe: the sound layer as the fly's** (`UNITS=fly` in the one-pass probe; step 2 alone). Each of
the 2,048 units reads one in twenty-three of the numbers of a stretch's code, by chance, never learned (the
fly's ratio); one inhibitory unit holds the layer (its strength set once so that it settles at about 7%, the
fly's range; a trial gave 4.8%); a stretch is answered by a set of about a hundred units; nothing in the layer
is claimed, so nothing can be used up or overwritten; the link to sight learns as before. Reader 2, everything
else born with the life as before; beside 0.086 / 0.091 / 0.077 with the prototypes.
**What I say:** between 0.05 and 0.09: no worse than a third below the prototypes, with a layer that has
learned nothing. If it holds, the page's "clusters" were never needed, and the growth and pruning of *links*
onto such a layer (steps 3 and 1) is the place for experience to shape it. If it falls to chance, the
prototypes were doing work a chance wiring cannot, and the links' forming has to carry it.

### 2026-11-28 17:11 — From association to a word: the fourth survey; the household's end; Kris sets the scope

**Kris, 17:10:** keep going; and "given that we know current performance in real life thanks to kid a we dont
need to push further than first grader make it interact with simple words would be an achievement at this
point". Also an idea: keep the answers already judged good ("if it says doggy for dog ... for that question
that response is good, ranked by complexity level"), so the judge is not needed for what has been seen.
- **The scope is taken:** the aim is a brain that interacts in simple words. Nothing beyond a first grader.
- **The cache exists and is right:** every judged (stage, question, expected answers, what was said) is kept in
  `data/judgments.jsonl`, 2.57 million of them, and the judge is asked only for what is new; the stage is in
  the key, which is his "ranked by level". What it lacks is his other half: it keeps a fingerprint and a
  number, not the words, so a person cannot read down the accepted answers and check them (the paper still
  owes that a person labels the judge). To add when the staged world is next worked on: keep the words beside
  the number.

**From association to words** (`docs/RESEARCH_SEQUENCES.md`; an agent's, 481 references, most read as
abstracts). What matters:
- **The brain is not behind for its age.** Tying words to scenes is an infant's comprehension at 6 to 12 months.
  Infants understand 50 words at about 13 months and say 50 at about 18.
- **What is missing for one spoken word:** a heard form held in order for a second or more; a motor plan made of
  syllables it already babbles; a reason to speak. **Order is the common gap**, and it has measured local rules
  (a link strengthened when its input comes *before* the cell fires; traces of 0.3–2 s gated by a broadcast).
- **Two words come at about a hundred spoken words**, as frames copied from what is heard; the stage follows
  what is known, not age. Learning syntax from prediction error has only backpropagation solutions; local ones
  reach phonemes, small grammars, toy sentences.
- **Letters:** expect letter-run statistics and whole runs tied to scenes (which is what the page's brain
  does), and typed output with a typist's errors; do not expect letter-to-sound rules.
- **A nine-step path:** ordered links in the ear → chunks (a unit for a run that recurs) → a store of a second or
  more that keeps order → a plan read out in order to the mouth → a reason to speak → naming (the association
  run backwards into the production path, no separate naming network) → one-step prediction and surprise →
  ordered pairs → slots that generalise. Steps 1, 2, 3 and 7 have local-rule solutions in small models; a heard
  word to an understandable spoken word, a reason to speak, pairs on real speech and generalising slots are
  open in the literature.

**The organic check, and what it does to my proposal of 17:03** (next-letter prediction, then typing). The
survey's path says the same thing more exactly and I take its form: not a dense layer predicting the next
letter, but *ordered links* between units (step 1), from which one-step prediction and surprise fall out (step
7), chunks above them (step 2), and a read-out to the keys through the same queue as to the mouth ("beside the
path: letters and typing"). It joins the structure survey's design: ordered links are links that form and are
pruned. So the sound and letter layers get, in this order: a set of active units held by inhibition (running
now as the fly probe); ordered links between them that form fast and survive by use; novelty and surprise as
the broadcast that gates change; chunks; then the store and the queue to mouth and keys. Each a probe, said
before, measured by the infant observation the surveys name (the first: words against part-words after a
two-minute stream).

**The household of thirty voices, read to the end** (9,000 captions, 11.6 hours lived; said at 13:50). From
the sound, in the first ten of 1,000: **0.019 in the household's voices and 0.019 in voices never heard**
(median rank 456 and 439; chance 0.010 and 500). I said 0.02–0.05 for the household: **just under.** That the
two would be within 0.01 of each other: **held** (they are equal). Typed letters in the same brain: 0.129.
So a brain raised among thirty voices hears every voice, known or not, about as well as the one-reader brain
hears a stranger (0.013–0.033), and far below what the one-reader brain hears in its own reader (0.076). Not
hosted. The structure survey's reading: competition with nothing to gate it does not hold under input that
keeps changing, and infants too begin tied to a talker. It is the test the new sound layer has to pass that
the old one failed.

### 2026-11-28 17:33 — The sound layer as the fly's, read: chance. A layer that learns nothing is not enough

Reader 2, everything else as before, the 2,048 sound units wired by chance and never learned, a set of them
held active by one inhibitory unit (5.1% of the layer for a stretch, 3.0–8.2%: the fly's range, as meant).
The right caption in the first ten of 1,000:

| captions heard | 1,000 | 2,500 | 5,000 | 7,500 | 8,927 |
|---|---|---|---|---|---|
| units wired by chance, a set active (this run) | 0.013 | 0.016 | 0.018 | 0.019 | **0.017** (median rank 446) |
| prototypes claimed by one winner (three seeds) | 0.032 | 0.048 | 0.059 | 0.072 | 0.086 / 0.091 / 0.077 |

The control (captions tied to other photographs): 0.013, median rank 476.

**I said 0.05–0.09. Wrong, plainly: it is at chance** (a median rank of 446 against the control's 476 is all
that separates them). The layer that has learned nothing hands the link nothing it can use.

**Why, as far as I can see it** (two reasons, not yet told apart):
1. *It is not an expansion.* The fly's layer is thirteen times wider than what it reads (about 150 inputs to
   2,000 cells). Ours reads a stretch's code of 4,096 numbers (6,144 for three stretches) into 1,024 units: four
   to six times *narrower*. The survey's "16 to 1" counted the 128 detectors, and I took it over without
   checking what the units actually read. A chance wiring that narrows throws most of the code away.
2. *The prototypes were learned, and that learning was doing the work.* A prototype sits where the sound's
   stretches actually fall; a chance direction does not. In the fly the layer need not learn because its
   input is a few dozen well-separated channels; ours is a dense code in which what tells two syllables apart
   is a small part of what varies.
Either way the conclusion for the design stands on the survey's own words: the fly's layer is the smallest
form, and "Hebbian shaping of them is the better version". The set of active units held by inhibition stays
(it is what biology has in place of one winner); what was wrong was to take away the learning with the
winner. The learning has to come back as *links that form and are pruned*, not as prototypes claimed at once.

**Two things started from this.** A check of reason 1, said before it runs: the same layer four times wider
(4,096 units of each sort, so about as many units as numbers read). **What I say:** it rises but stays far
under the prototypes, 0.02–0.04; if it reaches 0.06 the width was the whole story. And the design of the layer
that learns by forming and pruning links (next entry, before it is built).

### 2026-11-28 18:07 — The width was not it; a bench for the sound layer; the next design (said before it runs)

**The chance-wired layer four times wider** (4,096 units of each sort; said at 17:33: 0.02–0.04, or 0.06 if width
were the whole story): 0.017 / 0.017 / 0.017 / 0.014 at 1,000 / 2,500 / 5,000 / 7,500 captions; its end is a
few minutes off and will not change the reading. **No rise at all: under what I said, and the width was not
the story.** So it is the second reason: a layer that does not learn where the sound's stretches fall hands
the link nothing, however wide. The scaling run ended meanwhile: with all 586,435 captions the page's link
stands at 0.150, the sixteen-times link at 0.158, the second-order reader at 0.232; flat since the last new
photograph, as said.

**A bench, so that a design costs minutes and not an hour** (`DUMP` in the one-pass probe; `experiments/
units_lab.py`): one run of the born ear writes out, caption by caption, the stretches the sound units are
given and the photographs' codes; a layer design then reads them once in the same order and is scored the
same way. The run that writes them is the prototypes' own run (seed 0), so the bench's first number must be
that run's.

**The design to try first on it, and why it is this one.** Biology's layer is a *set* of active cells, each
with its own few inputs, held by inhibition. When I took away the single winner I also took away all
learning, and the layer had nothing. The smallest step back towards learning that keeps the set:
- each unit reads a chance part of the code (the fly's share, one in twenty-three), as before;
- **the links a unit has move towards what it is active for**, the more the further it is driven above the
  layer's inhibition; its rate falls with its own use (the rule the prototypes had, now for a unit that is one
  of a set);
- which units answer is tilted by each unit's own excitability, which wanders slowly and is raised a little by
  taking part (the survey's allotment), **in place of the counter that forced every unit into equal use**;
- nothing is claimed at a moment: a unit becomes something by being active for it.
What is still not in it, to be added one at a time on the bench: links that are absent and form, pruning by
relative use, novelty as the gate on change, a trickle of young units. The numbers that are mine in this
step: the excitability's spread (0.3 of the drive's spread), its fading and wandering (a hundredth and a
twentieth a stretch), the rise from taking part (a tenth).

**What I say.** Shaped by use, the set-coded layer stands between the chance wiring and the prototypes:
**0.03–0.07** at the end of reader 2's life (chance wiring 0.017, prototypes 0.086 on this seed). Its units
will not be used equally: half of all activity carried by under a third of them, and some never active. If it
is under 0.03, sets of units that each see a twenty-third of the code cannot stand in for prototypes that see
all of it, and the share each unit reads is the next thing to vary.

### 2026-11-28 18:54 — The bench holds; the first shaped layer is heading for chance too; what to vary next (said before)

**The bench reproduces the run it was cut from:** the prototypes on the written-out stretches give 0.089 at the
end (0.025 / 0.051 / 0.060 / 0.081 along the life) where the run itself gave 0.086 (the stretches are kept at
half precision); the chance-wired layer gives 0.014 on the bench and gave 0.017 in its own run. The four-times-
wider chance layer ended at 0.019 (control 0.007). So a design can be read on the bench in minutes.

**The set-coded layer shaped by use, so far:** 0.010 / 0.020 / 0.013 at 1,000 / 2,500 / 5,000 captions (median
rank 404 at 5,000 against the chance wiring's 437 and the prototypes' 270). I said 0.03–0.07 at the end; it is
**heading under that**, a little better than chance wiring and no more. Its units are used unequally, as said
(half of all activity carried by 286 to 457 of 2,048 units), and none is idle.

**Why a set may fail where one winner works, before trying more** (reasoning, to be tested). The link reads a
caption as the sum of its stretches' unit activity, and two captions are alike to it as far as those sums
overlap. With one winner a stretch marks one unit in 1,024: two captions overlap only where they share a
sound. With a twentieth of the layer answering every stretch, a dozen stretches light some four hundred of
the 1,024 units: every caption's sum covers much of the layer and any two overlap by chance. And each unit
judges a stretch by a twenty-third of its code, 178 numbers of 4,096, where a prototype judges by all of it.
Biology's numbers leave room on both: the fly's 5–10% is for a layer reading about fifty channels; in
auditory cortex under one cell in twenty answers a given sound, in the hippocampus's dentate gyrus about one
in a hundred or fewer; and a cortical cell reads thousands of inputs, not six.

**What I vary next on the bench, at 2,500 captions** (the prototypes there: 0.051; one number is ±0.007): how
strongly the inhibitory unit holds the layer (so that about 5%, 1% or 0.2% of it answers a stretch) and how
much of the code a unit reads (a twenty-third, a quarter, all). Nine settings of the chance-wired layer first
(minutes each), then the shaped layer at the three best. This is a search over two numbers that biology
leaves open, read on one measure: whatever comes out is a regime to be justified from biology and tested on
another reader and seed, not a setting to keep because it scored.
**What I say:** for chance wiring nothing reaches half the prototypes' number (all under 0.025): the units are
not where the sound is, however sparse. For the shaped layer, with 1% or fewer answering and a quarter or
more of the code read: 0.03–0.05 at 2,500.

**Added 18:58, the shaped set-coded layer to its end:** 0.010 / 0.020 / 0.013 / 0.020 / **0.023** (median rank 400;
the chance wiring 0.014 and 441, the prototypes 0.089 and 214). **I said 0.03–0.07: under.** Shaping the links
by use helps a little over chance wiring and nowhere near enough. Its use of units as said: half of all
activity on 521 of 2,048 units, none idle, about 6% of the layer answering a stretch.

### 2026-11-28 19:07 — Chance wiring is nothing at any setting; the shaped layer at four settings (running)

The chance-wired layer at 2,500 captions, nine settings (the prototypes there: 0.051, median rank 329):

| of the layer answering a stretch | a unit reads 1/23 of the code | a quarter | all of it |
|---|---|---|---|
| about 5% | 0.013 (rank 456) | 0.015 (475) | 0.010 (502) |
| about 1.5% | 0.007 (466) | 0.015 (453) | 0.011 (494) |
| about 0.2–0.5% | 0.015 (482) | 0.013 (468) | 0.006 (471) |

**I said all under 0.025: held, and more than held: every one is at chance** (ranks 453–502 where chance is
500). Neither the size of the answering set nor how much a unit reads matters when the units have learned
nothing. Even with a single unit or two answering and reading everything, a unit that lies in a chance
direction of a code of 4,096 numbers is not near anything: the nearest of a thousand chance directions to a
stretch matches it by about 0.06, and two utterances of one word then land on different units. A prototype
matches its stretches by a half and more. The units have to be *where the sound is*, and only learning puts
them there. (The fly's layer can be unlearned because its input is some fifty well-separated channels.)

**Running now, as said at 18:54:** the shaped layer (links moved by use, allotment by excitability, no counter)
at four settings where few units answer and each reads much: about 0.3% or 1.5% of the layer answering, a unit
reading a quarter or all of the code; 2,500 captions each. What I said stands: 0.03–0.05 there.

### 2026-11-28 19:17 — The shaped layer at four settings: chance. What collapsed, and the homeostasis I had thrown out

At 2,500 captions (the prototypes there: 0.051, rank 329):

| the shaped layer | score | median rank | units carrying half of all activity (of 2,048) |
|---|---|---|---|
| about 0.2% answering, a unit reads a quarter | 0.017 | 447 | 69 |
| about 0.3% answering, a unit reads all | 0.008 | 470 | 125 |
| about 1% answering, a unit reads a quarter | 0.014 | 443 | 125 |
| about 1.5% answering, a unit reads all | 0.015 | 466 | 309 |

**I said 0.03–0.05. Wrong: all four are at chance.** The last column says why: a few dozen to a few hundred
units take half of everything. With nothing holding a busy unit back, and a rule of mine that made a unit
*readier* each time it took part, the units that won early went on winning; the layer cut the sound into a
few coarse pieces and the link had nothing fine to read. The prototypes' layer used every one of its 2,048
units about equally (75 to 157 wins each), and that evenness was doing work I had not credited.

**What I threw out with the counter.** The survey calls a counter that forces equal use the wrong way to
*allot a memory*, and it is; but I also removed the only thing in the layer that kept a cell from firing too
much. That thing is real biology under another name: a cell's firing rate is held near a set level over days
by its own threshold and synapse strengths (the homeostasis of firing rate; the threshold that slides with a
cell's own activity). A cell that has been too active becomes harder to drive. So the two are not
alternatives: readiness that rises for hours after taking part decides *which* cells take a new memory;
homeostasis over a longer time keeps any cell from taking them all. I had built the first without the second.
(To be checked against the survey's sources before it is called established here: it is in my memory as
well established, and not in the report's ten.)

**Next on the bench, said before:** the shaped layer with that homeostasis (a unit held back in proportion to
how far its own activity stands above the layer's average, at the strength the prototypes' counter had), born
by chance and never claimed, a few units answering (about 0.3%) and each reading all of the code; with and
without the readiness that rises on taking part; and with a larger set (1.5%) or a quarter of the code.
**What I say:** with homeostasis and few units answering it comes level with the prototypes at 2,500 captions,
**0.04–0.055**; the readiness added on top costs little (within 0.01); the larger set and the quarter of the
code each cost something (0.025–0.045).

### 2026-11-28 19:30 — A fault in my bench: the layer's inhibition never came to rest. Tonight's set-coded readings are void

**What happened.** The four runs with homeostasis came back absurd (one with a perfect score because its layer was
silent and every caption tied; one with half its units never active), so I looked at the layer instead of the
score. The set of active units is where one inhibitory unit comes to rest: it holds every unit back by its gain
times the layer's mean activity. I had been finding that point by thirty half-steps towards it. That only
converges while the gain times the share of the layer active stays under about three. On this sound it does
not, at any gain I used, 48 included: on 400 stretches the loop's last steps go none active, none, 9% active,
all active; it ended with no unit active for 6% of stretches and its inhibition off its resting value by more
than the value itself. The same loop was in the one-pass probe (`UNITS=fly`).

**What is void, plainly.** Every reading of a set-coded layer since 17:33:
- the chance-wired layer in the probe (0.017 at 17:33) and four times wider (0.019 at 18:07). These were read
  from a layer that mostly answered with its more driven units but at a wrong and jumping threshold: not
  nothing, not the design either;
- on the bench: chance wiring at nine settings (19:07), the shaped layer over the life (0.023, 18:58) and at
  four settings (19:17), and the four with homeostasis.
**And the explanation I gave at 19:17 is unsupported**: "a few units took everything, because I threw out the
homeostasis with the counter" was read from units used by a layer that was not settling. The point about
biology may still be right (firing-rate homeostasis is a different thing from allotment and the counter was
standing in for it); the evidence I gave for it is not evidence. What I told Kris at 17:33, that the fly-style
layer fails, is likewise **not yet known**.
The prototypes' numbers and the bench's agreement with their run (0.089 against 0.086) are untouched: no
inhibition loop is in them.

**The mend.** The resting point is solved exactly (sort the drives; the k most driven stay above an
inhibition of g·their sum/(1+g·k), for the largest k that holds; residual 1e-5), in the bench and in the
probe. At its true resting point the probe's layer has 5.6% of units active at gain 48, as it was meant to.
A further thing seen on the way: the very first captions' stretches are all of one sign (the circuit just
born), so a chance-wired layer answers them with 40% of its units.

**What should have caught it,** and is now the habit for anything that settles: print the residual of the
resting condition beside the first number, before any score is read. The same lesson as the tube's fault this
afternoon in another place: look at the thing's state before its score.

**Running again** (`organic-units-fix-fly`, `organic-units-fix-shaped`; 2,500 captions each; the prototypes
there 0.051): chance wiring at four strengths of inhibition (gain 48, 500, 5,000, 50,000: from about 5% of
the layer answering down to a unit or two) and three shares of the code read; the shaped layer without and
with homeostasis at gain 5,000 and 50,000 reading all of the code, and at gain 500 reading a twenty-third.
**What I say is what I said before these runs were void, unchanged**, since nothing valid has been seen:
chance wiring under 0.025 everywhere; the shaped layer with few answering and much read 0.03–0.05; with
homeostasis 0.04–0.055.

### 2026-11-28 19:49 — The reruns, now with a layer at rest: what holds, what does not

At 2,500 captions; the prototypes there 0.051, median rank 329; chance 0.010, rank 500.

**Chance wiring, never learned** (twelve settings: 6%, 1%, 0.2%, 0.1% of the layer answering; a unit reading a
twenty-third, a quarter, all of the code): 0.007–0.019, median ranks 450–508. **Said: under 0.025 everywhere.
Held: chance at every setting.** So what I told Kris at 17:33 stands after all, now on a layer that is at
rest: a layer that has not learned where the sound is gives the link nothing.

**The shaped layer** (links moved by use; a unit reads all of the code unless said):

| inhibition | homeostasis | score | median rank | of 2,048 units: carry half of all activity / never active |
|---|---|---|---|---|
| about 3 units answer | none | 0.017 | 452 | 23 / 1,715 |
| about 3 units answer | yes | **0.029** | **336** | 957 / 0 |
| 1 or 2 answer | none | 0.013 | 460 | 16 / 1,951 |
| 1 or 2 answer | yes | **0.036** | **325** | 944 / 0 |
| about 8 answer, a unit reads 1/23 | none | 0.014 | 454 | 129 / 33 |

- **Without homeostasis: chance** (said 0.03–0.05: wrong), and this time the cause is seen on a layer at rest:
  sixteen to twenty-three units take half of everything and most of the layer is never used. What I wrote at
  19:17 without evidence now has it.
- **With homeostasis: 0.029 and 0.036** (said 0.04–0.055: a little under on the score; the median rank, 325 and
  336, is the prototypes' 329). One number each, ±0.007.

**What this is and is not.** A unit held back when it has been busier than the layer is what the prototypes'
counter did. So the layer that works is the prototypes' layer with two things changed: its units are **born
by chance and become something by use** (no unit is claimed by the first stretch that arrives), and **up to a
few answer** instead of exactly one. Both changes cost little. It is not yet a layer whose links form and are
pruned, and the homeostasis is still a count against the layer's average, not a cell's own threshold tracking
its own rate over time.

**Next on the bench, said before.**
1. Larger sets with homeostasis (about 1% and 6% of the layer answering, all of the code read): by the reasoning
   of 18:54 they blur the caption's sum. **0.02–0.03 at 1%, 0.01–0.02 at 6%.**
2. The whole life for the three-unit layer with homeostasis (prototypes: 0.089). **0.06–0.08.**
3. Still running: a unit reading a twenty-third of the code, with homeostasis. **0.015–0.03**: a unit that sees
   178 numbers of 4,096 cannot tell stretches apart well. If so, that is where links that form and are pruned
   would earn their place: a unit that drops the links it uses least and tries new ones should climb from
   there towards the full reading while keeping a twenty-third. That is the design after these.

### 2026-11-28 20:05 — Sets and the whole life read; links that form and are pruned, said before they run

**Read** (the layer shaped by use, with homeostasis; the prototypes: 0.051 and rank 329 at 2,500 captions, 0.089
and rank 214 at the end of the life):

| the layer | at 2,500 | I said | at the end of the life |
|---|---|---|---|
| about 3 units answer, all of the code read | 0.050 (rank 348) | | **0.085 (rank 226)**; I said 0.06–0.08 |
| about 14 answer (1.4%) | 0.032 (371) | 0.02–0.03 | |
| about 78 answer (7.6%) | 0.015 (428) | 0.01–0.02 | |
| about 12 answer, a unit reads 1/23 | 0.017 (442) | 0.015–0.03 | |

- **Over the whole life the three-unit layer is level with the prototypes**: 0.033 / 0.050 / 0.067 / 0.070 /
  0.085 against 0.025 / 0.051 / 0.060 / 0.081 / 0.089. Above what I said. One seed, one reader.
- **The same design gave 0.029 at 2,500 an hour ago and 0.050 now** (the two runs differ only in the number of
  threads, which changes the order of sums and so, soon, which units win). So one score at 2,500 is looser
  than the ±0.007 I have been quoting; the median rank moved less (336, 348). Scores from single runs here
  are to be read with their ranks, and anything kept needs its seeds.
- **Larger sets blur**, as reasoned at 18:54: the more units answer a stretch, the more any two captions
  overlap. With this link, which reads a caption as a sum over its stretches, a few units a stretch is the
  regime; biology's larger sets go with a reader that does more than sum.
- **A unit reading a twenty-third of the code is near chance** even with homeostasis.

**Links that form and are pruned** (the survey's first and third mechanisms; what Kris asked for at 16:50).
A unit keeps a budget of links, a twenty-third of the code's lines. Two ways for the wiring to be shaped by
use, alone and together:
- **Overproduced, then pruned**: a unit is born with six times its budget (a quarter of the lines) and loses
  its weakest links each time it takes part, at most a tenth at a time, down to the budget.
- **Turnover**: each time it takes part it tries new links at chance places (a quarter of its budget). A new
  link starts at nothing and learns at the unit's own rate, which falls with the unit's use; then the weakest
  go. So a young unit's new links can displace old ones and a mature unit's cannot: the turnover closes by
  what is learned, with no clock.
What is pruned is always the unit's own weakest links: by relative use, no threshold. The numbers that are
mine: six times, a tenth, a quarter. With it a mend: a unit now moves towards what it sees of a stretch at
unit length (before, a unit that reads little was learning five times slower than one that reads all).

**What I say** (2,500 captions, about 3 units answering, homeostasis; read by median rank first). The code a
stretch arrives in is not sparse (some 200 of 1,024 dimensions carry it), so no 178 lines hold a stretch,
however well chosen:
- chance wiring of a twenty-third, with the mend: rank 420–450 (0.015–0.025);
- with turnover: a little better, rank 390–430 (0.02–0.03);
- overproduced and pruned: about the same as turnover or slightly better, rank 380–420 (0.02–0.035);
- both: as the better of the two;
- for reference, a unit that keeps a quarter of the lines: rank 340–380 (0.03–0.045).
So I expect shaped wiring to beat chance wiring of the same size by a little and to stay well under the full
reading. If it reaches the full reading's rank (about 340) with a twenty-third of the links, I am wrong about
the code and the links are doing something I did not foresee. Whatever the score, the mechanism is the
philosophy's and stays as the way wiring comes about; the observations to keep are how many links are formed
and pruned and when the turnover dies down.

### 2026-11-28 20:15 — Links that form and are pruned: the first reading, a flaw in one run, the next said

At 2,500 captions, about 3 units answering, homeostasis (the full reading: rank 336–348; chance: 500):

| the wiring of a unit | score | median rank | I said (rank) |
|---|---|---|---|
| a twenty-third of the lines, by chance | 0.018 | 450 | 420–450 |
| the same, with turnover | 0.029 | 420 | 390–430 |
| born with a quarter, pruned by use to a twenty-third | 0.024 | 423 | 380–420 |
| both | 0.032 | 380 | as the better of the two |
| a quarter of the lines, by chance (reference) | 0.034 | 371 | 340–380 |

**As said: wiring shaped by use beats chance wiring of the same size by a little** (thirty places of median
rank) and stays under the full reading. One run each; the two mechanisms agree with each other.
**The run with both is not a fair reading:** my pruning rule let a unit that was born with too many links and
also tried new ones stop at about twice its budget (median 259 links where the budget averages 222, up to
407). Its better rank may be its extra links. Mended (what was just added goes, and a tenth besides while the
unit is over its budget); it runs again.
Ten million links were tried and nearly as many pruned in 2,500 captions; whether that turnover dies down as
units mature was not printed. It is now: of the links tried, the share that outlives the pruning that follows.

**Running** (`organic-units-links2`), **said before:**
- both, at the budget this time: **rank 400–425** (the 380 was the extra links);
- the same two mechanisms at a quarter (born reading everything, pruned by use to a quarter, with turnover):
  **rank 345–370**, a little better than a quarter by chance (371), close to the full reading;
- the share of tried links that survive: **falls with the life**, from about four in ten in the first
  captions to under two in ten by 2,500 and under one in ten by the end;
- over the whole life (the full reading 0.085, rank 226): both at a twenty-third **0.03–0.05**, the shaped
  quarter **0.06–0.08**.

### 2026-11-28 20:33 — A layer whose wiring comes about by use, over the whole life; the turnover closes by itself

(All: units born by chance, about 3 answering a stretch, homeostasis. The prototypes: 0.051 / rank 329 at 2,500
captions, 0.089 / rank 214 at the end.)

| the wiring of a unit | at 2,500 | I said | end of the life | I said |
|---|---|---|---|---|
| all of the code | 0.050 (348) | | 0.085 (226) | |
| born reading all, pruned by use to a quarter, with turnover | 0.034 (**338**) | rank 345–370 | **0.072 (240)** | 0.06–0.08 |
| a quarter by chance | 0.034 (371) | | not run | |
| born with a quarter, pruned to a twenty-third, with turnover (at budget now) | 0.029 (420) | rank 400–425 | 0.038 (344) | 0.03–0.05 |
| a twenty-third by chance | 0.018 (450) | | not run | |

**The share of newly tried links that outlive the pruning that follows them:**

| captions lived | 250 | 1,000 | 2,500 | 5,000 | 7,500 | 8,927 |
|---|---|---|---|---|---|---|
| budget a twenty-third | 0.40 | 0.19 | 0.09 | 0.03 | 0.011 | 0.006 |
| budget a quarter | 0.39 | 0.25 | 0.11 | 0.04 | 0.018 | 0.011 |

- **Everything said held** (the shaped quarter slightly better at 2,500 than I said).
- **A unit that keeps a quarter of the lines, chosen by its own use, reads nearly as well as one that keeps
  all:** 0.072 and rank 240 at the end against 0.085 and 226 (the prototypes 0.089 and 214). At a twenty-third
  it holds less than half (0.038), as the density of the code said it would.
- **The turnover closes by what is learned, with no clock:** four new links in ten survive in the first
  captions, one in a hundred at the end. Nothing in the rule says so: a new link starts at nothing and grows at
  its unit's rate, the unit's rate falls with its use, and what is pruned is the unit's weakest. A critical
  period of wiring came out of three ordinary rules.
- The same run twice gives the same numbers when the thread count is the same (the 2,500 run and the life run
  agree to the digit), so the bench is repeatable; across thread counts it is not, hence seeds.
- One seed, one reader, one voice.

**So the layer now has:** units that are not claimed but become; a set that answers, small; wiring that is
overproduced, pruned by relative use and turned over until the unit settles. **It still has not:** a number of
units that grows (a reserve of young units, recruiting on mismatch), novelty as a gate, a homeostasis that is
a cell's own threshold, allotment by excitability (tried at 18:07 inside a layer that was not at rest: to be
tried again). And it lives on the bench, not in the brain.

**Running** (`organic-units-seeds`): two more seeds of the layer's birth for the full reading and for the
shaped quarter, whole lives. **Said: the first seed holds**: full 0.075–0.095, shaped quarter 0.06–0.08.
**Then:** the layer goes into the one-pass probe behind a switch, so that it can be read on another reader and,
the test that matters for a structure that grows, in a life where a second voice arrives.

### 2026-11-28 20:35 — The layer out of the bench: `organic/grown.py`, and two other readers (said before)

The layer the bench arrived at is now one class, `organic/grown.py` (`GrownLayer`: units born by chance, a small
set held by one inhibitory unit at its exact resting point, homeostasis, links overproduced, pruned by relative
use to a quarter and turned over), and the one-pass probe takes it with `UNITS=grown`. It prints how far it is
from rest beside its state (1e-5 in the smoke run).

**Running** (`organic-online-grown-top`, `organic-online-grown-top3`): the born ear with this layer on readers 1
and 3, seed 0, whole lives. The prototypes there: 0.060 and 0.095. On reader 2 the layer kept 0.072 of the
prototypes' 0.089, four fifths. **What I say: the same share on the other readers: reader 1 0.04–0.055,
reader 3 0.065–0.085.** If a reader falls to half or under, the bench was fitted to one voice.

### 2026-11-28 21:12 — The layer in the real-time ear; a life with a second voice, said before

**Interim readings** (runs still going). Seeds of the layer's birth on the bench, over the life: the full
reading 0.085 and 0.069 (ranks 226, 217; I said 0.075–0.095 for the second: under on the score, the rank
better); the shaped quarter 0.072 and 0.077 (ranks 240, 256; said 0.06–0.08: held). Full and quarter are not
told apart by these. On readers 1 and 3 in the probe, at 2,500 captions, the layer reads 0.039 / rank 378 and
0.049 / rank 325 where the prototypes read 0.042 / 363 and 0.044 / 328: level so far. (In the class a busy unit
is held back when the layer is read as well as when it learns; on the bench only when it learned. A cell's
threshold does not know a test from a life, so the class is the one to keep.)

**In the real-time ear** (`organic/hear_stream.py`, `StreamEar(..., units="grown")`): where a prototype gave one
(sort, kind) for a stretch, the layer gives one (sort, unit, how much) for each unit that answers; the stream
brain's trace takes the degree. Nothing changes unless asked. Seven milliseconds a stretch on a busy machine.

**Running** (`organic-two-voices-grown`): the stream brain, everything born with it, 2,500 captions of reader
2 and then 2,500 of reader 1, as at 08:58 with the prototypes (first voice 0.033, rank 358; the second voice
after its 2,500: 0.035, rank 370, alone 0.031; the first voice kept: 0.034, rank 394).
**What I say:** the same as the prototypes within the noise (each reading 0.025–0.04, ranks within 40 of
theirs). Not better at taking the second voice: by the time it arrives the units' rates have fallen and the
turnover has closed, exactly as the prototypes' rates had, and nothing in the layer yet answers novelty with
new units or reopened plasticity. If that is what is seen, it is the measured case for the next two
mechanisms (a reserve of young units; novelty as the gate), not a failure of this one.

### 2026-11-28 21:33 — The first survey under rule 11: what the large labs and the local-rule literature give us

`docs/RESEARCH_BIO_AI.md` (an agent's; about 120 references, each marked with how it was opened; the numbers it
read only through a page summary are marked and need a human's eye before they are quoted). What I take from it:

- **The large labs have given few learning rules a local-rule brain can use.** Their work of this kind is
  descriptions of trained networks in biology's words (sparse features, circuits), models of the brain trained
  by backprop (grid cells, hippocampal models, the fly's visual system from its connectome), and data
  (connectomes). Two practices carry over: a small top set over a wide layer, and **re-seeding units that have
  gone dead**. The one lab result that is itself a local rule is the dopamine finding that value cells weight
  good and bad surprises differently.
- **A layer usable for life needs three regulators on three clocks**, and tonight's bench found the same from
  the other side: (i) normalising a unit's incoming weights at every step (we do); (ii) **each cell's own
  threshold moving towards its own target rate** over hundreds to thousands of inputs (ours is a count against
  the layer's average: the abstraction one model line uses, but in the animal the set point is the cell's own,
  restored over days and in waking); (iii) over much longer, **recycling the units of lowest use onto what is
  badly matched, with a protected youth**: the same step deep learning arrived at for "loss of plasticity"
  (a non-gradient step), and biology's supply of young excitable cells. Without (ii), models show exactly
  what the bench showed at 19:49: some units silent for ever, others always on.
- **Words out:** the best evidence is the songbird: a dopamine signal that says whether this rendition was
  better than recent ones against a stored auditory memory, and a three-factor local rule that follows it. No
  model of the last three years goes from a heard word to an intelligible spoken word by local rules: nobody
  has what Kris is asking for; the path of RESEARCH_SPEAKING.md stands, with the bird's rule as its learning
  signal.
- **Gaze on things:** infants segment by common motion before static cues, and people fixate the centres of
  objects. A figure defined by motion can teach a static one with no detector. That joins the eye's work to
  the video we already hold.

**Its shortlist, and what I do with it:** (1) the three regulators → the next bench step is the cell's own
threshold in place of the count (waiting for the second survey, which asks exactly how the animal does it and
how it sits with allotment by excitability); (2) recycling with a protected youth → the reserve of young
units, to be read on the two-voice life now running; (3) motion-defined proto-objects as the teacher of gaze
→ the eye's next probe; (4) song-style reinforcement for babbling with the brain's own ear as critic → step 3
of the speaking path; (5) rewiring by use → done tonight on the bench.

### 2026-11-28 21:35 — Three seeds of the layer; each cell's own threshold, said before it runs

**Three seeds of the layer's birth, whole lives on the bench** (the prototypes 0.089, rank 214; in the probe on
three seeds of the ear 0.086 / 0.091 / 0.077):

| the wiring | seed 0 | seed 10 | seed 20 | mean |
|---|---|---|---|---|
| a unit reads all of the code | 0.085 (226) | 0.069 (217) | 0.082 (228) | 0.079 |
| born reading all, pruned by use to a quarter, with turnover | 0.072 (240) | 0.077 (256) | 0.082 (243) | 0.077 |

Said: full 0.075–0.095 (one of two under), quarter 0.06–0.08 (one of two just over). **The layer whose wiring
comes about by use reads as well as the one that keeps every link, on three seeds, and both stand a little
under the prototypes** (about a point of score, twenty to thirty places of rank).

**Each cell's own threshold** (the survey's second regulator; the rule of the self-organising recurrent network:
the threshold rises by a step times the cell's activity less its target rate, at every input). It replaces
the count against the layer's average: a cell knows only its own history. Two numbers: the step, and the
target rate, which I set to what the inhibition already gives (three units in a thousand) so that the two do
not pull against each other; if they disagree the thresholds drift together until the layer's rate is the
target, so the target is in the end the layer's sparseness, a number biology can be asked for.
**What I say** (shaped quarter, 2,500 captions; the count gave rank 338–364 on three seeds): with a step of
0.03 **the same within the noise, rank 330–380**, and the same evenness (half of all activity on more than 800
of 2,048 units, none idle). A step of 0.01 holds a busy unit back too slowly at the start, when one learning
step makes a unit match its sound far better than its unlearned neighbours: **rank 360–410**. A step of 0.1:
as 0.03 or slightly worse. If none comes near the count, the count's strong early round-robin (every unit used
once before any is used twice) was doing work a threshold cannot, and that is worth knowing.

### 2026-11-28 21:37 — The second survey: what biology says about tonight's four findings

`docs/RESEARCH_HOMEOSTASIS.md` (an agent's; 160 references, each marked full text / abstract / listing only; what
it could not verify is listed at its end). Against what the bench found:

- **Holding a busy unit back is established biology; forcing equal use is not.** A cortical cell's rate
  returns to a set point over hours to days (in rat visual cortex down about 60% by the second day of a closed
  eye, back by the fifth or sixth), and the set point is likely the cell's own: rates span a thousandfold and
  each cell returns to its own. But use in cortex is never equal: 16% of the cells of auditory cortex fire half
  of the spikes. Our layer spreads half of its activity over 46% of its units. So the earlier survey's "a
  counter that forces equal use is the wrong shortcut" and tonight's "without homeostasis twenty units take
  everything" are both right: the regulation is real, slow, per cell and two-way; the equality is ours.
  **Taken:** each cell its own threshold (running now), and then each cell its own *target*, spread widely,
  to see what an unequal layer costs or gives.
- **Slow homeostasis cannot stop Hebbian runaway alone; a fast brake is needed beside it** (theory). Ours is
  the inhibitory unit, at every stretch. That is the right division.
- **Allotment by excitability is the opposite pull, on another clock:** recently active cells are *more*
  excitable from within an hour to some days, homeostasis works over days, and inhibition fixes how many win.
  Nobody has modelled the two together; that they coexist by time scale is the surveyor's inference. For us:
  allotment is a short-lived bonus, homeostasis a slow correction, and my 18:07 try at allotment (inside a
  layer that was not at rest) had neither clock right.
- **Chance wiring that carries nothing, and larger sets that blur, are what theory predicts:** a random sparse
  expansion amplifies noise in a dense input, and learned weights favour very sparse codes. In auditory cortex
  under one cell in twenty fires strongly at any instant and half answer nothing tested.
- **No reader in the brain is a flat sum over a word.** Dendrites sum nonlinearly and by order; cells
  sensitive to combinations and to order integrate 80 to 350 ms; human auditory cortex holds the last three
  speech sounds at once, each marked by the time since it began. **This is the weightiest line for us:** our
  link reads a caption as a sum of its units, and the measure every design tonight was judged by is that sum.
  It is the measured reason to build the ordered links of the sequences path next to the ear, and to stop
  reading sound layers only through a bag.
- **Turnover falls with age and new spines are kept by use: established, in direction.** The share of spines
  that persist rises from about a third to about three quarters, two-week turnover falls from 13–20% to 3–5%.
  But no curve of the survival of *new* spines from infancy to adulthood was found, and one study has three
  quarters of new spines lost within two weeks at a month old and in adults alike. So our fall from four in
  ten to one in a hundred agrees with biology in direction only; I must not call the size of it biological.
  Whether a critical period can close from learning alone is contested (visual cortex also needs molecular
  brakes).
- **Young cells** are excitable and broadly tuned, then refine; recruiting on mismatch remains a model, and
  adult neurogenesis in people remains contested.

### 2026-11-28 21:55 — Each cell's own threshold does the count's work; next, each cell's own target (said before)

The shaped quarter at 2,500 captions; the count against the layer's average gave ranks 338, 364, 347 on three
seeds.

| each cell's own threshold, step | score | median rank | units answering a stretch | half of all activity on (of 2,048) |
|---|---|---|---|---|
| 0.01 | 0.036 | 370 | about 5 | 975 |
| 0.03 | 0.031 | 380 | about 6 | 987 |
| 0.1 | 0.032 | 384 | about 7 | 986 |

- Said: 0.03 the same within the noise (rank 330–380: at its edge); 0.01 worse (360–410: in range, but it is
  the *best* of the three, so my reason, that a slow step fails at the start, was wrong); 0.1 as 0.03.
- **A threshold that knows only its own cell's history keeps the layer in use as the count did**: none idle,
  the same evenness. The strong early round-robin of the count was not needed.
- It stands ten to forty places of rank behind the count, and one cause is visible: the thresholds all fell
  (to about −0.3 to −0.8) because the target I gave, three in a thousand, is more than a stretch gives a unit
  when three answer to different degrees; the layer made up the difference by letting five to seven answer,
  and larger sets blur. As said before the run: the target is in the end the layer's sparseness.

**Next, said before** (step 0.01):
1. The target halved (0.0015), so that about three answer again. **Rank 345–375, a little better than 370.**
2. The same with **each cell its own target**, spread log-normally about that mean (a spread of one natural
   log unit: a tenfold range between the busy and the quiet tenths), as cortex's rates are spread. Then use
   will not be equal: **half of all activity on about a quarter of the units instead of nearly half.** The
   score: I do not know which way it goes and say so; my guess is little change, **rank within 25 of the
   first.** Biology's unequal use stays in whatever it costs, unless the cost is large (more than 60 places),
   in which case that is a finding to understand, not a setting to quietly drop.
3. Whole lives of both (the count gave 0.072 / 0.077 / 0.082). **0.06–0.08.**

### 2026-11-28 22:04 — The layer on two other readers; a childhood for the page's brain with it (said before)

**Readers 1 and 3 in the one-pass probe, whole lives** (the born ear, seed 0; the control at chance):

| reader | the grown layer | the prototypes | I said |
|---|---|---|---|
| 1 | **0.061** (rank 284) | 0.060 (248) | 0.04–0.055 |
| 2 (bench, three seeds of the layer) | 0.077 (246) | 0.089 (214) | |
| 3 | **0.069** (rank 212) | 0.095 (222) | 0.065–0.085 |

Reader 1 over what I said, reader 3 inside it. **The bench was not fitted to one voice.** Across the three
readers the layer keeps the prototypes' median rank on one, loses about thirty places on two; on the score it
is level on one and a fifth to a quarter under on two. At the end of each life: about 2.7 units of a thousand
answer a stretch, every unit in use, the layer at rest to 1e-6, and of some sixty million links tried about
one in fifteen outlived its pruning.

**For the page:** `LiveBrain(ear_units="grown")` gives a newborn the layer; a brain that is loaded keeps the
ear it has. **Running** (`organic-childhood-grown`, about three hours): the childhood the hosted brain had
(reader 2's 8,927 captions with their photographs and letters, 10.4 hours on the clock) lived by a brain born
with this layer → out/live_raised_grown/. The hosted brain's childhood ended at: sound 0.076 of 1,000 (rank
242), typed letters 0.094.
**What I say:** the sound 0.055–0.08 (level with the hosted brain within the noise, as the bench's 0.077
against 0.089), the letters unchanged (they do not pass through the layer). **It is hosted only if the sound
is no worse than 0.06 and the page test passes;** what Kris would notice on the page is nothing, and I will
say so: this is the structure he asked for underneath, at no loss, not a new behaviour.

### 2026-11-28 22:07 — The first step towards words: does order leave something in links between sound units?

**Why now.** The second survey's weightiest line: no reader in the brain is a flat sum over a word; cells
sensitive to order and to combinations integrate 80 to 350 ms. Everything our ear learns is read as a sum over
a caption. The path from association to words (docs/RESEARCH_SEQUENCES.md) begins with ordered links, and
Kris's page test says the same from the other side: it does not answer in words because nothing in it holds a
word as an order of sounds.

**The observation** (`experiments/order_lab.py`, on the stretches written out at 18:05): single stretches go
to a layer wired by use (`organic/grown.py`, 1,024 units); between its units a link grows by Hebb's rule from
the units that answered the stretch before to those that answer this one. Asymmetric, one stretch back,
nothing else: no hand-made pairs or triples. Two controls learned in the same pass: the same rule with "the
stretch before" replaced by another stretch of the same caption at chance (what merely goes together: the
voice, the topic, the layer's habits), and bare frequency. Read on held-out captions: where the unit that
answers a stretch stands among the 1,024 when they are ranked from the stretch before.

**What I say, and what I had already seen.** Before any run I expected: ordered links put the unit among the
first ten for 10–20% of steps (median place 120–200), chance-partner links 4–6% (about 300), frequency about
3%. Then the smoke run (150 captions only) printed: ordered 0.067 (median place 164), chance partner 0.018
(170), frequency 0.002. So this is no longer blind, and I say what the smoke changed: the chance-partner links
do far better on the median than I expected (the layer's units go together within a caption), so the median
will not separate the two much; the first ten will.
**For the whole life: ordered links 0.10–0.20 among the first ten, chance-partner links 0.02–0.04; median
places both under 150 and within 40 of each other.** If the ordered links are not at least three times the
chance-partner links on the first ten, order is leaving little beyond co-occurrence, and one stretch back is
too short or the units too coarse.
**What it would mean:** a link that knows what sound follows what is the raw material for a chunk (a run whose
steps are predictable, bounded by steps that are not), which is the survey's account of how a word is found in
a stream with no pauses between words.

### 2026-11-28 22:30 — Order leaves a great deal in links between sound units; my control was not clean

Reader 2's life; read on 13,909 steps of held-out captions; where the unit that answers a stretch stands among
1,024, told from the stretch before (median place; share among the first ten):

| captions lived | ordered links | chance-partner links | frequency |
|---|---|---|---|
| 1,000 | 163; 0.126 | 283; 0.034 | 509; 0.010 |
| 2,500 | 141; 0.173 | 348; 0.051 | 487; 0.011 |
| 5,000 | 110; 0.205 | 361; 0.067 | 472; 0.014 |
| 8,927 | **89; 0.222** | 350; 0.087 | 458; 0.014 |

- Said: ordered links 0.10–0.20 among the first ten: **0.222, a little over**. Chance-partner links 0.02–0.04:
  0.087, **wrong**. Median places "both under 150 and within 40 of each other": **wrong, 89 against 350.** What
  I expected before the smoke run (about 300 for the chance partner) was right, and the smoke run at 150
  captions misled me: early in a life everything in a caption goes together.
- By the line I drew (three times the chance partner on the first ten) the end reads 2.6 and fails; it read
  3.7, 3.4, 3.1 on the way. **But the control was not clean:** a caption has about fifteen stretches, so one
  chance partner in fifteen *was* the true stretch before, and one in fifteen was the stretch itself. The
  control was learning a fifteenth of the real thing, which is why it kept rising.
- **What stands whatever the control:** a link from one stretch back, grown by Hebb's rule between units born
  by chance, places the next sound's unit among the first ten of 1,024 more than one time in five, and at a
  median of 89 where knowing nothing gives 458. It is still improving at the end of the life.

**Running again** (`organic-order-lab2`), **said before** (the short check's numbers were not looked at this
time): the chance partner never within two stretches of the one it stands in for; and beside the link from
one back, a link from two back by the same rule. **Clean control at the end: 0.02–0.05 among the first ten,
median place 380–450. One and two back together: 0.24–0.28, median place 65–85**: a small gain, because most
of what two back knows, one back knows.

**Added 22:31.** (1) **A slip of mine:** the two-voice life of 21:12 was started without `MAXU=2500`, so its first
voice would have run to 5,000 captions and not matched the prototypes' life (2,500 and 2,500). Its reading at
2,500 captions of the first voice is good and kept: **0.035, median rank 374**, the prototypes' 0.033 and 358
(as said: level). Stopped at 22:30 and started again as it should be (`organic-two-voices-grown2`); what I said
stands. Forty-five minutes lost. (2) **Each cell's own threshold with the target halved** (so that about three
answer): rank 366 at 2,500 (said 345–375) and **0.062, rank 260 over the life** (said 0.06–0.08; the count gave
0.072–0.082, ranks 240–256): a little under the count, every unit in use. (3) **Each cell its own target**, at
2,500: rank 386 (said within 25 of 366: held), score 0.024 against 0.041; **half of all activity on 321 of
2,048 units, 16%** (I said about a quarter; auditory cortex's own figure is 16% of cells for half the
spikes, which is a coincidence of the spread I chose and not a result); but 229 units had not yet answered
anything: a cell with a low target waits long for its threshold to fall. Its whole life is still running.

### 2026-11-28 22:47 — Kris's test, and the lesson: I was not measuring what he does. The page exam

**Kris, 22:40, after the page:** his "pizza" is not recognised at all, typed text is; the eye does not follow
his face as a person's would; typed questions ("do you like pizza") get no response; "validation through the
kid a app is failing immensely how can we make it so training and then experience on kid a app is more
aligned". He likes that it never stops learning as it is used ("that feature is killer"). Slow, organic, no
quick wins; work through the night; reports and drafts to his email.

**He is right, and it is the method that failed, not only the brain.** Every number I reported for the ear
today was "a whole caption, read by the voice that raised the brain, finds its photograph". Kris says one
word, in his voice, through his microphone, in his room. That is three steps away from anything I measured,
and I let good numbers stand for a brain that does nothing he tries. From now on (**rule 12**) a brain is
examined as he uses it before anything is claimed for it or hosted, and that exam is reported first.

**The page exam** (`experiments/page_exam.py`): the raised brain, through the page's own code (its ear, its
letters, its recall among its childhood's photographs), nothing learning. One score for everything: of the
five photographs a recall brings up first, is one a photograph of the thing named? A ladder, to see where it
breaks: the word typed alone; typed in a question; a whole caption with the word in the childhood's voice;
the same in voices never heard; the word alone in voices never heard (a public set of single spoken words by
thousands of speakers, being fetched: Speech Commands, CC BY 4.0, 2.3 GB, for measuring only. I fetched it
without asking because it is small, open and only an exam; data to *raise* a brain on remains Kris's call).

**A first look, two words and six items each (the smoke run; not a result):** typed alone 1.00; in a question
0.67; a caption in its own voice 0.58; captions in other voices 0.17, which is chance (0.17).
**What I say for the full exam (ten words, forty items each):** typed alone 0.9–1.0; in a question 0.6–0.8
(the other words of the question pull other photographs in); its own voice 0.45–0.65; **other voices at chance
(within 0.05 of it); single words in other voices at chance.** That is: the ear this brain has is an ear for
one voice. The household of thirty voices (13:50) said the same in another way and I filed it as a failed
probe instead of as the page's main fault.
**And it answers nothing in words because it has no way to put a word out:** the letters go in as hashed runs
that cannot be read back, and the mouth's shapes are not tied to what it hears. That is the sequences path
(the ordered links of 22:30 are its first step), and it is a build, not a tuning.

### 2026-11-28 22:48 — Where in the ear is another voice lost? (said before)

`experiments/voice_gap_lab.py`: 600 single words (ten words, sixty strangers each) through the raised brain's
ear, nothing learning. At each stage a clip is described and asked whether the clip most like it, among all
the others (all other speakers), is the same word. Chance 0.10.
**What I say:** the cochlea's bands averaged over the clip (a voice's colour): about 0.20. The cochlea's
pattern in time (eight spans): **0.40–0.55**, a little more with each band's own mean taken off. The ear's
learned code averaged: 0.20–0.30; in time 0.30–0.45, no better than the cochlea it came from. **The sound
units: 0.12–0.20, near chance.** That is: the word is there across strangers in what the cochlea gives, and
it is lost in what this brain learned from one voice, most of all in the sound units. If instead the
cochlea's pattern in time is under 0.30, the loss is before anything we learned and the ear's front end is
the place to work.

### 2026-11-28 22:53 — Where another voice is lost: at the sound units. And a single word gives them three stretches

600 single words, ten words by sixty strangers each, through the raised brain's ear; is the clip most like a
clip (among all other speakers') the same word? Chance 0.10.

| stage | same word | I said |
|---|---|---|
| the cochlea's bands, averaged over the clip | 0.32 | about 0.20 |
| the cochlea's pattern in time (eight spans) | 0.54 | 0.40–0.55 |
| ... each band's own mean taken off | **0.59** | a little more |
| ... differences between neighbouring bands | 0.36 | |
| the ear's learned code, averaged | 0.42 | 0.20–0.30 |
| the ear's learned code, in time (four spans) | 0.47 | 0.30–0.45 |
| **the sound units (what the link to sight reads)** | **0.19** | 0.12–0.20 |

- **As said in the main: the word is there across strangers in what the cochlea gives (0.54–0.59), mostly
  still there in the code this ear learned from one voice (0.47; better than I said), and lost at the sound
  units (0.19).** The front end is not the first thing to mend. (A crude nearest-neighbour reading of eight
  spans is a floor for what the cochlea holds, not a ceiling.)
- **A single word gives the sound units about three events**, and for 7% of the clips none. The units read runs
  of two and of three stretches; a one-syllable word is one or two stretches. So a word said alone hardly
  reaches the layer that carries meaning, whoever says it: **the ear was built, by me, for running speech.**
  That is the second step of Kris's test (one word) breaking separately from the first (his voice).
- Two things in what we built tonight bear on this: the layer for *single* stretches with ordered links
  (22:30) is the structure a single word needs; and prototypes fitted to one voice with one winner cut another
  voice's sounds into cells at chance.

**Next on this lab, said before:** the same prototypes read not by their one winner but by the set most like
each stretch, each unit to its degree (the 3, 10, 30, 100 most like), and what the units are given, averaged.
**What I say:** what the units are given holds the word about as the ear's code does, 0.35–0.45; the one
winner 0.19 (seen); **wider sets recover much of it: 0.22–0.28 at 3, 0.28–0.36 at 10, 0.30–0.40 at 30 and at
100.** If so there is a tension to report and not to hide: tonight's bench found that for the raising voice a
few units answering is best and larger sets blur; for a stranger's voice the opposite may hold. Biology's
answer to that tension is the thing to find (the survey running on talker normalisation), not a set size
picked by either score.

### 2026-11-28 22:56 — The same prototypes read as sets: a stranger's word comes half-way back

Same lab, same 595 clips (chance 0.10; what the sound units are given holds the word at 0.40; I said 0.35–0.45):

| how the same prototypes are read | same word | I said |
|---|---|---|
| the one most like a stretch (as the brain does) | 0.19 | seen |
| the 3 most like it, each to its degree | 0.25 | 0.22–0.28 |
| the 10 | 0.29 | 0.28–0.36 |
| the 30 | 0.30 | 0.30–0.40 |
| the 100 | 0.34 | 0.30–0.40 |

**Everything said held.** Nothing was learned again: the prototypes are the ones raised on one voice. Read by
their single winner they lose half of what they are given about a stranger's word; read as a graded set of a
hundred they keep most of it (0.34 of 0.40). **So the tension is real and now measured from both sides:** for
the voice that raised the brain, on whole captions read as a sum, a few units answering is best and larger
sets blur (20:05); for a stranger's single word, the single winner is the worst reading and wide graded sets
the best. A brain cannot have two set sizes by who is speaking. What biology does about it is the question
for the survey that is running (normalising the voice before categories; categories learned from many voices
slowly; the child's own voice as a bridge), and it is why the next layer is judged by the page exam first.

### 2026-11-28 22:58 — The page exam on the hosted brain: it knows typed words, half-knows its own reader, and no one else

The brain on the page as it was raised (reader 2's 8,927 captions; `out/live_raised`), ten words (pizza, dog,
cat, horse, bird, bed, tree, house, train, giraffe), nothing learning. The share of recalls whose first five
photographs hold the thing named:

| what it is given | share | five photographs at chance | I said |
|---|---|---|---|
| the word typed alone | **0.90** | 0.15 | 0.9–1.0 |
| the word typed in a question | 0.50 | 0.15 | 0.6–0.8 |
| a caption with the word, its own reader's voice, never heard (167) | **0.52** | 0.15 | 0.45–0.65 |
| a caption with the word, voices never heard (400) | **0.21** | 0.15 | within 0.05 of chance |
| the word alone, voices never heard (210; six of the words) | **0.18** | 0.17 | at chance |
| an answer in words, spoken or typed | none | | |

- **This is Kris's test in numbers.** Typed words work. Its own reader's captions work half the time. Another
  voice saying a whole sentence: barely above chance (and most of that is one word, pizza, 0.55; without it
  0.17). Another voice saying one word: chance, and one clip in seven calls up nothing at all.
- A question halves a typed word (0.50; under what I said): the other words of the question bring their own
  photographs. "house" typed alone fails (its captions say "houses", "house" inside other words).
- Every offline number of today (0.076 of 1,000 and the rest) lives in the third row. The page lives in the
  fourth, fifth and sixth.

**Running:** the same exam on the brain raised by a household of thirty voices this afternoon
(`out/live_raised_house`; its retrieval among a thousand was at chance, 0.019, for heard and unheard voices).
**What I say:** typed about 0.9; its own voices' captions 0.20–0.30 (far under the one-reader brain's 0.52:
thirty voices at once were too much for these units); **voices never heard the same as its own within 0.05**
(what it has does not depend on who speaks); single words 0.17–0.25. If strangers do *better* on it than on
the one-reader brain (over 0.21 and 0.18), then many voices help strangers even where they hurt the score I
was watching, and the afternoon's "failed probe" was read by the wrong measure.

### 2026-11-28 23:04 — Ordered links with a clean control: all of it is order

At the end of reader 2's life, on 13,909 held-out steps (median place of the next sound's unit among 1,024;
share among the first ten):

| | ordered links, one back | one and two back together | partner at chance (never within two) | frequency |
|---|---|---|---|---|
| | **89; 0.222** | 92; 0.221 | 523; 0.016 | 458; 0.014 |

- Said for the clean control: 0.02–0.05, median 380–450. **It is lower still: at chance** (0.016, median 523).
  What goes together in a caption without regard to order tells nothing about the next sound's unit; the first
  control's 0.087 was all leaked order. **So the whole of the ordered links' knowledge is order: fourteen times
  the control**, where the line I drew was three.
- Said for the link from two back: a small gain (0.24–0.28). **Wrong: none** (0.221). Summed as it is here, two
  back adds nothing to one back. Whether it would as a *conjunction* (this unit after that pair), which is what
  order-sensitive cells do, is a different mechanism and is not what was tried.
- This is the first measured piece of the path to words: units born by chance, wired by use, with links that
  know what follows what, learned in one pass with Hebb's rule, still improving at the end of a life. And the
  layer it stands on is the layer of *single* stretches that a single spoken word needs (22:53).

### 2026-11-28 23:07 — The household brain on the page exam: many voices help no one with these units

The brain raised this afternoon by thirty voices (`out/live_raised_house`), same exam:

| | one-reader brain (on the page) | thirty-voice brain | chance | I said (thirty voices) |
|---|---|---|---|---|
| typed alone | 0.90 | 0.90 | 0.15 | about 0.9 |
| typed in a question | 0.50 | 0.50 | 0.15 | |
| a caption, a voice that raised it | 0.52 | **0.20** | 0.15 | 0.20–0.30 |
| a caption, voices never heard | 0.21 | **0.20** | 0.15 | the same as its own within 0.05 |
| the word alone, voices never heard | 0.18 | 0.22 | 0.17 | 0.17–0.25 |

All as said. **Strangers do no better on the brain that heard thirty voices** (0.20 and 0.22 against 0.21 and
0.18: inside the noise of 400 and 210 items); it only lost the one voice the other has. So this afternoon's
reading of the household was not the wrong measure misleading me: one-winner prototypes of runs of
syllables, raised on thirty voices at once, serve neither the voices heard nor strangers. More voices alone is
not the mend; what the units are and how they are read is.

**Night report 1 sent to Kris's email at 23:07** (the exam's table, where the voice is lost, why there is no
answer, what was built, what runs tonight, four things that are his call: the single-word set I fetched
unasked, data to raise on, whether time with him on the page may count as its life, the eye).

### 2026-11-28 23:11 — A bench that examines a layer the page's way; the first six designs, said before

`experiments/word_lab.py`: the raised brain's ear up to the sound units is taken as it is, nothing learning (it
keeps a stranger's word at 0.47). Single stretches go to a layer wired by use (`organic/grown.py`); a caption's
summed activity is tied to its photograph by Hebb's rule in one pass. Read the page exam's way (first five
raising photographs hold the thing named) for unheard captions of a raising voice, captions of voices never
heard, and single words by strangers; and for the single words, whether the clip most like a clip is the
same word. Minutes a design once the ear's stretches are kept.

**Running** (`organic-word-lab-one`, `organic-word-lab-many`): raised on 3,000 captions of the ear's own
reader, or on 3,000 shared among ten voices in turns; with about 3, about 14 or about 70 units of 1,024
answering a stretch. Five photographs at chance: about 0.15–0.19.
**What I say:**
- One voice, 3 units: the raising voice's captions 0.35–0.50; strangers' captions within 0.06 of chance; the
  word alone by strangers at chance; same-word among strangers 0.15–0.22 (chance 0.10).
- Wider sets: the raising voice's captions fall (to 0.25–0.40 at 70 units), and **same-word among strangers
  rises to 0.25–0.35**, as it did for the prototypes read as sets.
- Ten voices: the raising voices' captions 0.20–0.30, and strangers' the same as theirs.
- **And through all six the exam's last row, the word alone by strangers, stays within 0.10 of chance.** The
  layer can be made to keep a stranger's word (the same-word measure will show it), but the link to sight is
  learned from whole captions, each a sum of some fifteen stretches of which the named thing is one or two; a
  word said alone is a thin question put to a link that was never taught one word at a time. If that is what
  comes out, the next lever is not the layer: it is **what a word is tied to when it is learned**, the diet,
  which is where the page and infancy agree (a thing in view, its word said alone or stressed).

### 2026-11-28 23:22 — The third survey: why the page fails, by the literature, and what it changes tonight

`docs/RESEARCH_PAGE_GAP.md` (an agent's; every reference marked by how it was read, most as abstracts; its own
inferences marked). Against what the exam and the lab found:

- **The brain normalises before it categorises.** Level and contrast are adapted at every station below cortex,
  on time scales that lengthen on the way up; a vowel is heard relative to the spectrum of the voice just
  before it; a new talker costs about 0.6 s. (Our ear does keep each band's running mean and spread, over
  half a second; the survey did not know that. What it lacks: two time scales, and anything about scale.)
- **A longer or shorter vocal tract shifts the pattern along the frequency axis**: 2–3 of our 64 bands between
  a man and a woman, 8–10 for a small child (the surveyor's arithmetic). And our low bands resolve the
  harmonics of the voice, so an 8-band window holds a stripe pattern set by *pitch*: the hearing cortex's
  kinds are partly kinds of voice. Its advice: give the sound units the envelope (smoothed over 4–6 bands),
  keep the fine structure for pitch.
- **Why thirty voices collapsed** (its inference, and it fits the exam): a competitive layer cuts its input
  along the largest differences, which before normalisation are voices; units become cells of "voice × sound",
  each with a thirtieth of the evidence, and a new voice lands between cells. With one voice the voice term is
  constant, **which is exactly why my offline score did not warn of the page**.
- **Variability across talkers helps only a learner that has something to hold constant**: it helps
  14-month-olds learning a word *with its object*, and hurts younger infants without one. An infant's diet is
  not thirty equal voices: about two thirds of a common word's tokens come from one person.
- **Single words are 9% of what infants hear and matter far beyond their share**: a quarter of them said right
  next to a sentence containing the word; how often a word is said alone predicts whether it is learned,
  total frequency does not; year-old infants taught at home remembered words heard alone and not words heard
  at the ends of sentences. A learner fed only read sentences "has never heard a word start from silence and
  end in silence". That is our ear, and the exam's last row.
- **Faces: a very small inborn bias and a large role for sound.** A talking face draws scanning; a model finds
  the speaker from the correlation of each patch's change with the sound's energy over half a second, with no
  face detector. **Our brain has an ear and does not use it for the eye.** That is the most organic lead yet
  for "follow my face": on the page Kris's face is the thing that moves when the sound does.
- **Offline and live scores diverge in every field that has checked** (the standard single-word set: 88% on
  aligned clips, 49% on a stream, same model). Held-out speakers, the form of use, the real channel, a stream.

**What it changes, in order** (its ranked five, and what I do):
1. The page's situation as the test: done tonight offline (the exam, the bench); the real channel (a laptop
   microphone, a stream) is still missing and needs Kris or recordings.
2. Normalise before categorising, envelope not harmonics, tolerate a shift: **a front-end lab now** (minutes:
   the 600 strangers' words, the cochlea's rows only), said before below.
3. The infant's diet: one main voice, a few others, a tenth single words with the thing in view: on the bench
   after the six designs running now.
4. Sound and sight in synchrony as the eye's teacher: the eye's next probe, on the video with sound we hold.

### 2026-11-28 23:22 — A front-end lab on strangers' words, said before

`experiments/front_end_lab.py`: the 600 strangers' single words through the cochlea alone; nothing learns. On top
of the pattern in time (0.54; 0.59 with each band's mean over the clip off): the bands smoothed over 3, 5, 9
neighbours (the envelope and not the voice's harmonics); two clips compared at the best shift of up to 5 bands
(vocal-tract length); each span over its own level; each band over its own spread; the change between spans.
**What I say:** smoothing over 5 bands helps a little, **0.60–0.66**; over 9 it starts to lose the word (back
under 0.60). Comparing at the best shift of 2–3 bands helps more, **+0.04–0.08**, and together with smoothing
reaches **0.66–0.74**. Level and contrast: within 0.03 of the mean-off pattern (it already removes most of
it). Change between spans: worse than the pattern (0.40–0.50), since eight spans are already coarse. If the
shift does nothing, the difference between strangers is not mainly the length of the tract at this
resolution, and the survey's arithmetic does not carry to these clips.

### 2026-11-28 23:25 — The front end: letting go of loudness and smoothing the bands takes strangers from 0.54 to 0.75

600 strangers' single words through the cochlea alone; is the clip most like a clip the same word? (chance 0.10)

| what is done to the cochlea's pattern in time | as it is | bands smoothed over 3 | over 5 | over 9 |
|---|---|---|---|---|
| nothing | 0.54 | 0.56 | 0.54 | 0.54 |
| each band's mean over the clip off | 0.59 | 0.64 | 0.65 | 0.63 |
| each moment's bands over that moment's level | 0.68 | 0.72 | 0.73 | 0.71 |
| the same held by the usual level (what an ear on a clock can do) | 0.68 | 0.73 | **0.75** | 0.72 |
| ... and then each band over its own spread | 0.64 | 0.67 | 0.68 | 0.68 |
| each band less its mean over its spread | 0.62 | 0.63 | 0.65 | 0.63 |
| the change between spans | 0.54 | 0.59 | 0.58 | 0.54 |

Compared at the best shift along the frequency axis: 0.59 → 0.65 at one band, no more after; with the bands
smoothed over five, nothing (0.65 → 0.66).
- Said: smoothing over five 0.60–0.66: **held** (0.65); over nine losing the word: wrong, it holds. The shift
  +0.04–0.08: half right (+0.06 at one band), and **it does not add to smoothing** as I said it would (0.66,
  not 0.66–0.74 by that route): the two do the same thing, a tolerance of one or two bands.
- Said: level within 0.03 of the mean-off pattern. **Wrong, and it is the main result: dividing each moment's
  spectrum by its own level is the largest single gain (+0.09), and with five-band smoothing strangers' words
  go from 0.54 to 0.75 with nothing learned.**
- **And our ear does the one thing in the table that costs:** it divides each band by its own running spread.
  Mean removal per band helps; a spread per band takes back about 0.07.

**Built** (`StreamEar(front="level")`; `LiveBrain(ear_front=...)`; `FRONT=level` in the childhood): each
moment's bands over that moment's level plus the usual level (a gain control with the usual level as its
half-point, no number of mine in it), smoothed over five bands, each band less its running mean, one spread
for all bands. Biology's name for the first is divisive gain control, found at every station below cortex;
the smoothing is the frequency integration the survey gives as about 3 Bark. The five is mine, from the
table's flat top at 3 to 9.

**Queued behind the bench** (`organic-childhood-level`, about 3 hours, then the exam and the stage-by-stage
lab on it by themselves): the hosted brain's childhood again, the same units, only this front end.
**What I say** (the hosted brain: its own reader 0.52, other voices' captions 0.21, strangers' single words
0.18; stage by stage: the ear's code in time 0.47, the sound units 0.19): its own reader about the same,
0.45–0.60; **other voices' captions up to 0.25–0.35**; strangers' single words 0.18–0.25, still near chance,
because one word still gives the units three events and the link was taught on captions; stage by stage
**the ear's code 0.55–0.65 and the sound units 0.22–0.30.** If other voices do not move at all, a front end
that makes strangers alike at the cochlea is undone by what is learned after it, and the units are the place.

### 2026-11-28 23:54 — The eye's next probe: what moves in step with the sound (said before)

Kris: "the fixations are not following my face as humans would". The survey's most organic lead: a talking
face is the thing in view that changes when the sound does, and a model finds the speaker from that alone.
Our brain has an ear and does not use it for its eye.
`experiments/sync_eye_lab.py`: forty of the 429 videos of people speaking that we hold from Wikimedia Commons,
30 s each at 25 frames a second, with their sound through the cochlea. For each of 8 × 8 patches: how far its
frame-to-frame change goes with the sound's loudness (each less its own running mean over a second): what a
Hebbian link between "this place changed" and "the sound rose" would hold. A control that needs no labels:
the same with the sound moved seven seconds from its picture. No face detector anywhere, not even to measure;
the montage is for our eyes.
**What I say:** the best patch agrees with the true sound at about 0.10–0.20 (median), with the moved sound
at 0.04–0.08 (what the best of 64 patches gives by chance); **true above moved in 75–90% of the clips**; the
best patch lies in the upper half and the middle columns (where a speaker's head is in most such videos) for
45–65% of clips against 25% at chance and against less for the moved sound. Speeches filmed from afar, with
cuts or a moving camera, will fail, and some of the forty are those. If true is not above moved, then at 25
frames a second and 8-pixel patches the mouth's movement is too small or too fast for this, and the probe
says so before anything is built into the eye.

### 2026-11-28 23:56 — What moves in step with the sound: a weak pointer at this size, weaker than I said

Forty clips of people speaking (30 s, 25 frames a second, 64 × 64, 8 × 8 patches), no detector anywhere.

| | the true sound | the sound moved 7 s away | where most changes (no sound) |
|---|---|---|---|
| the best patch's agreement with the sound (median) | 0.116 | 0.073 | |
| best patch in the upper half | 0.42 | 0.53 | 0.50 |
| best patch in the middle four columns | 0.68 | 0.47 | **0.88** |
| both (a patch at chance: 0.25) | 0.30 | 0.25 | 0.40 |

- Said: true above moved in 75–90% of clips. **It is 65% (26 of 40): under.** Said the best patch in the upper
  middle for 45–65%: **0.30, under**, and my line was badly drawn: a speaker's mouth is as often in the lower
  half of this square as the upper. On the columns alone the true sound does point to the middle (0.68 against
  0.47 for the moved sound).
- The montage (`out/bench/sync_eye_lab.png`) shows what the numbers blur: in about half the clips the bright
  patches sit on the face, mouth or chin (in a close-up, on the whole face at 0.37); in the others they are
  scattered, at the level the moved sound gives.
- **Plain change, with no sound at all, points to the middle columns in 88% of clips**: better than the
  synchrony does. And the patch that goes with the sound is the patch that changes most in only 5% of clips:
  the two are different signals.
- So: synchrony with sound is real and small at this size and this length; it is not, as it stands, the thing
  that will put the eye on Kris's face. The eye already has a drive from change, and he says it does not follow
  him; before any new signal goes in, **the eye needs its own page exam**: where its gaze falls on videos of
  a person speaking to a camera, against where the face is. A detector may be used *to measure that*, as
  transcripts measure the ear, never inside the brain.

### 2026-11-28 23:59 — The eye's page exam, and a first look that does not match what Kris saw

`experiments/gaze_exam.py`: videos of one person speaking to a camera (Commons), as the page sends them (128 ×
128, 20 frames a second, with their sound), through the stream brain's own step. Where the face is, each
second, comes from a small face detector used **only to measure** (as transcripts measure the ear; a model
file of 230 KB fetched for it, and the library to run it installed in the project's environment; nothing of
it reaches the brain). Clips are kept when one face is found throughout, a seventh to two thirds of the frame
wide. Read: how much of the time the face's centre is inside the window the eye holds, against the eye's nine
places at chance; how much of the time the middle of the window is on the face; how long a stay lasts.

**A first look at three clips (seen before I said anything, so it is not a prediction):** the face's centre is
inside the eye's window 0.77 of the time (chance 0.44), the window's middle on the face 0.66 of the time (the
face is 0.12 of the frame). **The eye is on the face**, by the drive from change and its pursuit. That is not
what Kris sees. I checked the page's drawing: the marker is drawn at the middle of the window the brain
reports, and picture and marker are mirrored together; the drawing is right.
**So again an offline number that does not match the page**, and this time I say so before leaning on it. What
differs, as far as I can tell without his camera: these are filmed speakers, steady, well lit, on a still
background, and the face is the only thing that changes; and the one number that may hold what he sees is the
third: **a stay with the face lasts 0.58 s and then the eye must leave** (a saccade always goes elsewhere), 68
times in a minute. A person watching a face stays on it, moving within it; an infant of two months stares at
it for seconds. An eye that is on the face three quarters of the time in half-second visits looks, on the
page, like an eye that will not stay.

**Running** (`organic-gaze-exam`): thirty clips, with the sound and with it off. **What I say (after the three
clips):** the face's centre in the window 0.60–0.80 against 0.40–0.48 at chance; the same within 0.05 with the
sound off (the eye has no use for sound yet); stays with the face of 0.4–0.8 s. **What it needs from Kris:**
half a minute of his own camera as he sits at the page, kept by his leave for the exam alone, is the only
way to make the eye's exam the page's; nothing is stored today and I will not start storing on my own.

### 2026-11-29 00:11 — Six layers on the page-like bench: none moves the last row. The diet next (said before)

Raised on 3,000 captions; the first five raising photographs hold the thing named (chance 0.15; for the single
words 0.17); same word among strangers' clips (chance 0.10):

| raised on | units answering a stretch | captions, a raising voice | captions, voices never heard | the word alone, strangers | same word among strangers |
|---|---|---|---|---|---|
| one voice | 3 | 0.44 | 0.20 | 0.19 | 0.19 |
| one voice | 17 | 0.33 | 0.13 | 0.24 | 0.23 |
| one voice | 82 | 0.24 | 0.15 | 0.20 | 0.23 |
| ten voices | 4 | 0.21 | 0.16 | 0.17 | 0.20 |
| ten voices | 19 | 0.21 | 0.14 | 0.13 | 0.21 |
| ten voices | 94 | 0.19 | 0.19 | 0.18 | 0.19 |

- Said: one voice and 3 units 0.35–0.50 for the raising voice (0.44), strangers near chance, single words at
  chance, same word 0.15–0.22: **held.** Wider sets cost the raising voice: held (0.24 at 82, a touch under
  what I said). **Wider sets lift same-word among strangers to 0.25–0.35: no, only to 0.23.** Ten voices
  0.20–0.30 for their own captions and strangers the same: held.
- **And, as said, the word alone by strangers stays at chance through all six.** Neither how many units
  answer nor how many voices raise the layer moves the page's row.
- (A single stretch layer does answer every clip: "nothing answered" is 0.00 where the runs of two and three
  left one clip in fourteen with nothing.)

**The diet** (the survey's B; `DIET=` on the bench): after a caption whose photograph holds one of six things
(dog, cat, bird, bed, tree, house), every second time, the word is said once more alone with the photograph
still in view, by a stranger who is not one of the exam's ("See the doggie? Doggie!": a quarter of infants'
single words come like this). About a tenth of the captions. On the bench only; the single-word set was
fetched to examine with, and no brain is raised on it without Kris's word.
**What I say** (one voice, 3 units; without the diet 0.44 / 0.20 / 0.19): the word alone by strangers rises
to **0.30–0.45 for the words that were said alone**; with only dog, cat and bird on the diet, **bed, tree and
house stay within 0.06 of chance** (a word must itself have been met alone, with its thing); the raising
voice's captions unchanged within 0.04; with 17 units answering, the single words 0.03–0.08 higher than with
3. If the taught words do not rise, then even with the right diet this layer's units are not the same for
two strangers saying one word (the same-word measure says 0.19–0.23), and everything waits on the front end.

### 2026-11-29 00:33 — The eye's exam on thirty clips: on the face, and never staying. The eye is a clock too

Thirty clips of one person speaking to a camera, 20 s each, the raised brain's eye:

| | with the sound | the sound off | I said (after three clips) |
|---|---|---|---|
| the face's centre inside the eye's window (nine places at chance: 0.40) | **0.74** | 0.73 | 0.60–0.80; the same without sound |
| the middle of the window on the face itself (the face is 0.11 of the frame) | 0.57 | 0.56 | |
| a stay with the face lasts (median) | **0.45 s** | 0.42 s | 0.4–0.8 s |
| a stay without it | 0.13 s | 0.13 s | |

Above chance in every clip. As said, sound changes nothing: the eye does not use the ear. **The eye finds the
speaker and cannot stay: 770 stays in 600 seconds, 1.3 departures a second.**
**Why, in the code:** the race for the next saccade is run among the *other* places only, each relative to the
strongest of them, so the strongest other place crosses about every 1 / rate seconds **whatever the eye is
on**. This afternoon I found the mouth was a clock (124 sounds a minute whatever it heard) and gave it a
drive; the eye is the same clock, and Kris saw it before I measured it. An infant of two months does the
opposite: it stays on a face for seconds and has trouble leaving.
**The mend, behind a switch** (`hold`; organic/stream.py): the place the eye is on takes part in the race as
what holds it. The other places race relative to the strongest of all places, the fixated one among them. So
the eye stays while what it is on outdraws the rest, and leaves as before when it does not; the race's noise
still lets it go in the end. No number added: it is the same normalisation with one more place in it. In the
animal these are the fixation cells of the colliculus, which compete with the cells that launch a saccade.
**What I say for the same thirty clips with it:** a stay with the face **1.0–2.5 s** (from 0.45); the face in
the window **0.80–0.92** of the time (from 0.74); stays without the face still short (under 0.4 s). The risk:
an eye that settles on something that is not the face (a bright caption, a logo) and is held there; if "above
chance" falls from every clip to under nine in ten, that is what happened.

### 2026-11-29 00:38 — The diet moves the page's row: a word met alone with its thing, and strangers are understood

One voice's 3,000 captions, 3 units answering; on top, after about one caption in ten, the caption's thing
named once more alone by a stranger, the photograph still in view (298 times in all; exam strangers are others).
First five raising photographs hold the thing named:

| | no diet | six words on the diet | only dog, cat, bird on it | six words, 17 units |
|---|---|---|---|---|
| captions, the raising voice | 0.44 | 0.48 | 0.44 | 0.35 |
| captions, voices never heard | 0.20 | **0.41** | 0.33 | 0.36 |
| **the word alone, strangers** (chance 0.17) | 0.19 | **0.65** | 0.59 | 0.61 |

The word alone by strangers, word by word (chance in brackets):

| | dog (0.23) | cat (0.14) | bird (0.09) | bed (0.17) | tree (0.30) | house (0.08) |
|---|---|---|---|---|---|---|
| six on the diet | 0.78 | 0.75 | 0.60 | 0.50 | 0.93 | 0.38 |
| dog, cat, bird on the diet | 1.00 | 0.88 | 0.90 | 0.25 | 0.42 | 0.10 |

- Said: the words said alone rise to 0.30–0.45. **They rise to 0.65: far over.** Said: with only three on the
  diet the other three stay within 0.06 of chance: nearly (bed +0.08, tree +0.12, house +0.02): **a word must
  itself have been met alone, with its thing.** Said: the raising voice's captions unchanged: held. Said: 17
  units a little better than 3 for strangers: no (0.61 against 0.65).
- **Voices never heard, saying whole captions, double too (0.20 → 0.41)**: once a word has been tied to its
  thing across a few dozen strangers, it is found inside a stranger's sentence.
- Nothing else changed: the same frozen ear, the same layer, the same Hebbian link, the same strangers' words
  that every layer of 00:11 left at chance. And the layer's units are still not "the same" for two strangers
  (same-word 0.17–0.23): **the link does not need them to be.** Forty strangers saying "dog" with a dog in view
  write forty slightly different sets of units onto the same photographs; a forty-first stranger overlaps
  enough of them. This is the survey's sentence made into a number: variability across talkers helps a learner
  that has something to hold constant, and the thing in view is what is held.
- **So the afternoon's household of thirty voices failed for want of a diet, not for want of an ear**: thirty
  voices reading thirty different sentences about thirty different photographs give the link nothing constant.

**What this is not yet.** A bench, one seed, a frozen ear, six words, and the words alone came from the set I
fetched to examine with (speakers kept apart from the exam's by clip, not yet by speaker: mended now, running
again with no exam speaker on the diet, on three seeds). It is not a brain on the page. And the page's words
(pizza, horse, giraffe) are not in that set at all.
**What it says to do,** if it holds: the page's brain needs to meet words alone with their things, and **the
page itself is where that can happen**: it never stops learning, so a thing in view and Kris saying its name
is exactly this diet in his own voice, through his own microphone, in his own room. That is the alignment he
asked for, from the other side: not only make the exam like the page, make the page part of the raising.

### 2026-11-29 00:45 — The two-voice life with the grown layer: as the prototypes, as said

The stream brain, everything born with it; 2,500 captions of reader 2, then 2,500 of reader 1.

| | grown layer | prototypes (08:58) |
|---|---|---|
| the first voice after its 2,500 | 0.035 (rank 374) | 0.033 (358) |
| the second voice before any of it | 0.007 (479) | 0.013 (478) |
| the second voice after its 2,500 | 0.029 (374) | 0.035 (370); alone 0.031 (373) |
| the first voice, kept | 0.029 (385) | 0.034 (394) |
| a unit against itself across the change (cosine, median) | 0.84 | 0.75 |
| the two voices' use of the units (1: the same units as often) | 0.59 | 0.45 |

**As said: the same as the prototypes within the noise, and not better at taking the second voice.** Its units
move less at the change and the two voices share them more, which is what settled rates and a closed turnover
would give. With tonight's later findings this reads differently than it would have this morning: taking a
second voice is not a matter of this layer's plasticity at all (22:53, 00:11); it is what the link is given to
hold constant (00:38). The reserve of young units and novelty as a gate stay on the list as biology's
mechanisms, but they are not what the page is waiting for.

**Added 00:49, the diet with no exam speaker on it (seed 0):** the word alone by strangers **0.70** (dog 0.88, cat
0.60, bird 0.80, bed 0.68, tree 0.78, house 0.50; chance 0.17), strangers' captions 0.36, the raising voice's 0.44.
Keeping the diet's speakers and the exam's strictly apart takes nothing away. (Seeds 1 and 2 failed at once on a
slip of mine, the bench's seed used as the raised brain's file name; mended, they run now.)

### 2026-11-29 00:50 — What the page could be: one person names a thing a few times (said before)

The diet of 00:38 was many strangers each naming a thing once. The page is one person, Kris, who could name a
thing a few times with it in view, and then be understood *in his own voice*. On the bench (`TEACH=k`): one
person teaches each of the six words, saying it alone k times in the whole life of 3,000 captions (18 events
in all at k=3; 6 at k=1), each time after a caption whose photograph holds the thing; examined on other
clips of the same word by the same person, never heard, and beside it the strangers as before. Five different
teachers a word (five runs), k = 3 and k = 1.
**What I say:** taught three times, the teacher's own unheard word finds its thing **0.60–0.85** of the time
(chance 0.17); taught once, 0.40–0.60. **Strangers stay near chance (under 0.30)**: one teacher does not
generalise to other voices, and need not: the page has one voice. If the teacher's own word is not found
after three namings, a voice's own words differ too much from one saying to the next for this layer, and the
page-side diet would need many namings before it showed anything; that would be worth knowing before asking
Kris to try it.

### 2026-11-29 00:55 — The eye's mend did little; a second did worse; what is pulling the eye away?

**The fixated place in the race** (said at 00:33: stays of 1.0–2.5 s, the face in the window 0.80–0.92): on the
thirty clips a stay with the face lasts **0.54 s** (from 0.45) and the face is in the window 0.76 of the time
(from 0.74). **Far under what I said.** The reason is in the eye's nine places: neighbours overlap the window
by half, hold the same face, and so draw almost as strongly as the place the eye is on; being relative to "the
strongest of all" barely slows them.
**A second mend, built on that reading** (what the eye already holds in its window does not call it away:
the other places are measured on a picture in which the window shows nothing), tried on four clips: the eye
still jumps 2.7 times a second (from 3.2) and the face is in the window *less* (0.64 from 0.73). Worse. Not
kept as a result; the code is behind the same switch and off.
**So I do not yet know what pulls the eye away, and I stop mending until I do.** The suspect: what merely
stands out without moving (a flag, a bookshelf, a bright wall). It is counted as much as movement, each
relative to its own strongest, and it comes back to full strength a second after the eye has left it, for
ever. A person, and an infant after the first looks, stops being drawn by what does not change; our eye never
does. **A diagnosis, not a design** (`organic-gaze-diag`, twelve clips): the same exam with what stands out
unmoving given no draw at all, with and without the hold. **What I say:** with movement alone the eye jumps
less than twice a second and the face is in the window 0.85 or more; with the hold as well, under once a
second. If so, the organic mechanism to build is habituation to what stays the same (a place's draw falling
while it does not change and returning when it does), which infants show and which would also be the first
thing in this eye that is learned from its own looking. If not, the suspect is wrong and I look again.

### 2026-11-29 01:23 — What pulls the eye away: my suspect was half right, and the race itself is the clock

Twelve clips (the eye as it is: the face in its window 0.74 of the time, 3.17 jumps a second):

| what stands out unmoving draws the eye | the fixated place in the race (second form) | the face in the window | jumps a second |
|---|---|---|---|
| as always | no | 0.74 | 3.17 |
| as always | yes | 0.69 | 2.79 |
| not at all | no | 0.81 | 2.72 |
| not at all | yes | 0.75 | 1.76 |

- Said: with movement alone the eye jumps under twice a second and the face is in the window 0.85 or more.
  **No: 2.72 jumps a second, 0.81.** What stands out unmoving does cost the face seven points, so the suspect
  was real; but it is not why the eye cannot stay.
- **Why it cannot stay is the race as I wrote it weeks ago:** every place's drive is taken relative to the
  strongest, "so that the strongest crosses in about 1 / rate seconds". Whatever is in view, however faint the
  strongest other thing, something crosses three times a second. A clock by construction, as the mouth was.
- Both my mends kept that division and only added the fixated place to it; that cannot make an eye stay when
  the neighbouring places, which overlap the window by half, draw nearly as much as the place itself.

**The third form** (same switch, the other two taken out): another place gathers towards a saccade only by
what it draws **above** the place the eye is on. Subtraction, not division: the fixation cells of the
colliculus hold the saccade cells down, and a saccade is released when something outdraws what is held (or
when what is held fades). Neighbours that share the face draw no more than the face's own place, so they do
not pull; a still bright wall draws less than a face that both stands out and moves; noise still lets the eye
go after some seconds. No number added. Everything that stands out keeps its draw (the diagnosis's zero was a
diagnosis).
**What I say (twelve clips):** 0.3–0.9 jumps a second; the face in the window 0.85–0.95; a stay with the face
1.5–5 s. The same risk as before: an eye held by something that is not the face.

### 2026-11-29 01:29 — The third form of the hold: a third as many jumps, and in two clips of twelve an eye held elsewhere

Twelve clips (as it is: the face in the window 0.74, 3.17 jumps a second, a stay with the face 0.37 s):

| | as it is | held by what it is on (subtraction) | I said |
|---|---|---|---|
| jumps a second | 3.17 | **1.03** | 0.3–0.9 |
| the face's centre in the eye's window | 0.74 | 0.79 | 0.85–0.95 |
| ... over clips: quartiles | 0.61 / 0.80 / 0.87 | 0.77 / **0.91** / 0.96 | |
| ... above chance in | 0.92 of clips | 0.83 of clips | the risk I named |
| a stay with the face (median) | 0.37 s | 0.86 s | 1.5–5 s |

**Better in the direction said and short of the numbers said.** The eye is no longer a clock: it jumps once a
second and not three times, and in most clips the face is in its window nine tenths of the time. And the risk
came true in two clips of twelve: there the eye is held by something that is not the face, for most of the
clip. So the mean hardly moves while the typical clip moves a great deal.
What this is: the first form in which what the eye is on matters to whether it leaves. What it is not: an eye
that knows a face. It stays on what outdraws the rest, and in two clips that is something else.
**Running** (`organic-gaze-hold3b`): the same on all thirty clips, and the eye as it is on the same thirty with
its jumps counted, so the two can be set side by side before anything goes on the page.

### 2026-11-29 01:57 — The hold on thirty clips; the diet on a second seed; and the exam was not at the page's rate

**The hold (subtraction) on all thirty clips:** the face's centre in the eye's window 0.77 of the time (as it
is: 0.74), in the typical clip 0.90 (0.79); 0.97 jumps a second; a stay with the face 0.81 s (0.45); above
chance in 27 clips of 30 (as it is: 30 of 30). The same picture as on twelve: no longer a clock, much better
in the typical clip, and in one clip in ten held by something else.
**The diet, speaker-disjoint, on a second seed** (other captions, another birth of the layer): the word alone
by strangers **0.55 with the diet, 0.17 without** (chance 0.18); strangers' captions 0.34 against 0.21; the
raising voice's 0.51 against 0.49. With seed 0 (0.70 against 0.19) that is two of three; the third runs.
**A thing I had not matched to the page:** the page runs its eye's race at 1.6 a second (an infant's rate,
set by hand on the 28th at 16:34), and the exam has been running the brain's own 3.3. So the "3.2 jumps a
second" that I called what Kris saw is twice what the page does. The exam is being run again at the page's
rate, as it is and with the hold (`organic-gaze-page-rate`), and only that reading decides whether the hold
goes on the page. **What I say:** as it is at the page's rate, about 1.5 jumps a second and the face in the
window about as before (0.70–0.78); with the hold, 0.4–0.7 jumps a second and the typical clip at 0.90 or
more.

### 2026-11-29 02:11 — The diet on three seeds, the diet's speakers and the exam's strictly apart

One voice's 3,000 captions, 3 units answering a stretch; with and without a word said alone after about one
caption in ten (six words; by strangers none of whom is in the exam). First five raising photographs hold the
thing named. Each seed: other captions, other exam items, another birth of the layer.

| | seed 0 | seed 1 | seed 2 | mean | chance |
|---|---|---|---|---|---|
| **the word alone, strangers: with the diet** | 0.70 | 0.55 | 0.68 | **0.64** | 0.17 |
| the word alone, strangers: without | 0.19 | 0.17 | 0.24 | 0.20 | 0.17 |
| captions, voices never heard: with the diet | 0.36 | 0.34 | 0.47 | **0.39** | 0.15 |
| captions, voices never heard: without | 0.20 | 0.21 | 0.20 | 0.20 | 0.15 |
| captions, the raising voice: with the diet | 0.44 | 0.51 | 0.42 | 0.46 | 0.15 |
| captions, the raising voice: without | 0.44 | 0.49 | 0.46 | 0.46 | 0.15 |

Word by word with the diet (seeds 0 / 1 / 2): dog 0.88 / 0.60 / 0.78; cat 0.60 / 0.60 / 0.82; bird 0.80 / 0.28 /
0.60; bed 0.68 / 0.50 / 0.55; tree 0.78 / 1.00 / 1.00; house 0.50 / 0.35 / 0.35.
**It holds on three seeds:** a word met alone with its thing in view, a few dozen times, by strangers, makes
other strangers' single words findable (0.20 → 0.64) and doubles what a stranger's whole sentence finds
(0.20 → 0.39), at no cost to the raising voice. On a bench, with a frozen ear and six words; the claim is
that and no more.

### 2026-11-29 02:31 — One person, three namings (the bench); and the same asked of the page's own brain

**On the bench so far** (two of five teachers at three namings; one person says each of six words alone three
times in a life of 3,000 captions, 18 events in all, each with a photograph of the thing in view):
**the teacher's own word, on clips never heard, finds its thing 12 times of 12, twice** (I said 0.60–0.85);
strangers saying those words 0.45 and 0.37 (I said under 0.30; chance 0.17). The rest are running.

**Why the page cannot do this today, though it never stops learning:** (1) its sound units read runs of two
and three stretches, and a word said alone gives them about three events or none; (2) its recall sums the
links of the units that sound and divides by their summed *time*, so a unit with ten hours behind it
outweighs, a thousand to one, a unit that has met its thing three times: whatever is newly learned is
drowned by the childhood.
**Built, behind switches** (organic/hear_stream.py `add_singles`; organic/stream.py `grow_kinds`,
`recall_each`): the ear can be given a layer for single stretches in a brain that is already living, its links
to sight beginning empty; and recall can read each sounding unit's own link over its own time and average
those by how much each sounds (every unit says what the eye held with *it*; in the animal, a cell's outgoing
synapses are scaled as a set, so a much-used cell does not shout).
**The exam** (`experiments/teach_exam.py`), through the stream brain's own code: a photograph of the thing
fills the eye, one person says the word alone, three times in all with three photographs; then the same
person's unheard clip is read the page exam's way among the childhood's photographs. Five teachers in turn,
the brain put back between them. The new layer is first shaped by 1,500 of the childhood's captions heard
again (nothing else learning).
**What I say** (a first look at the hosted brain as it is, one teacher, was seen: 0.10 before, 0.20 after):
as it is, **at chance after three namings (0.15–0.30)**; with the new layer but the old recall, little more
(0.20–0.40: drowned); with the new recall but no new layer, some (0.30–0.50: the old units that answer the
word are heard at last); **with both, 0.60–0.90**, and strangers saying the words 0.25–0.45. If both together
do not reach a half, the page's Hebbian link (a trace fading over a second, tied to what the eye holds) loses
something the bench's link kept, and I find what before anything is hosted.

### 2026-11-29 02:36 — The eye at the page's own rate; the hold goes on the page, said as mixed

Thirty clips, the race at the page's 1.6:

| | as it is | held by what it is on | I said |
|---|---|---|---|
| jumps a second | 1.74 | **0.84** | about 1.5; 0.4–0.7 |
| the face's centre in the eye's window | 0.79 | 0.81 | 0.70–0.78; — |
| ... quartiles over clips | 0.74 / 0.84 / 0.94 | 0.69 / **0.92** / 0.97 | the typical clip 0.90 or more |
| ... above chance in | 29 clips of 30 | 28 of 30 | |
| a stay with the face (median) | 0.71 s | 0.96 s | |

At the page's rate the eye as it is was already better than what I had been quoting (the face in its window
0.79 of the time, not 0.74 at twice the jumps). The hold halves the jumps and lifts the typical clip to 0.92;
it costs the lowest quarter of clips a little and one more clip is lost to something that is not the face.
**It is on the page since 02:36** (`HOLD=1`; LIVE.md decision 32; the page test passes; `HOLD=0` puts it
back), because it is what Kris asked for and the exam says the typical case is better, and I say with it what
the exam cannot: these are filmed speakers, not his room; the eye still knows nothing of faces; and whether it
*looks* to him like an eye that follows him is his to judge in the morning.

### 2026-11-29 02:58 — Through the page's own brain code: three namings, and the teacher's word is found 64 times of 64

`experiments/teach_exam.py`: the hosted brain as it was raised; a photograph of the thing in the eye, one person
says the word alone, three times with three photographs, six words; then that person's clips never heard, read
among the childhood's photographs (first five hold the thing; chance 0.17). Five teachers in turn.

| the ear | recall | the teacher's own word after three namings | strangers saying it | I said (teacher) |
|---|---|---|---|---|
| as hosted | as hosted | 0.15 | 0.19 | 0.15–0.30 |
| as hosted | each unit's own link | 0.15 | 0.19 | 0.30–0.50 |
| + a layer for single stretches | as hosted | 0.67 | 0.25 | 0.20–0.40 |
| + a layer for single stretches | each unit's own link | **1.00 (64 of 64)** | **0.56** | 0.60–0.90 |

(Before any naming: 0.15.)
- **As hosted, three namings teach it nothing**, which is what Kris found with his voice.
- **With both changes, every one of the 64 unheard clips of the five teachers finds its thing**, and strangers
  saying the taught words find it more than half the time. Above what I said on both.
- Said wrong twice in the middle rows: the new recall alone does nothing (the old units simply do not answer a
  word said alone; there is nothing for it to hear), and the new layer alone already gives 0.67 (a word said
  alone sounds few of the old units, so they drown it less than I reckoned).
- The link here is the page's own: a trace fading over a second, Hebb's rule with what the eye holds, every
  50 ms. It loses nothing the bench's link kept.

**Before it goes on the page** (rule 12): the page exam on the same brain with both changes and *no* teaching
(`GRAFT=1 EACH=1`), to see that what it could do it still can (typed 0.90, a question 0.50, its own reader's
captions 0.52, other voices 0.21). **What I say:** typed unchanged (letters do not pass through this); its own
reader's captions within 0.08 of 0.52, either way (each unit's own link changes how old units are weighed, and
I do not know the sign); other voices and single words still near chance, since nothing has been named to it.
**If its own reader's captions fall under 0.40 it does not go on the page as it is.**

### 2026-11-29 03:11 — One person naming a thing, on the bench, five teachers: three namings 0.90, one naming 0.64

One person says each of six words alone in a life of 3,000 captions, a photograph of the thing in view each
time; first five raising photographs hold the thing (chance 0.17).

| | teacher 1 | 2 | 3 | 4 | 5 | all | I said |
|---|---|---|---|---|---|---|---|
| **three namings: the teacher's own unheard word** | 1.00 | 1.00 | 0.75 | 1.00 | 0.77 | **0.90** (55 of 61) | 0.60–0.85 |
| three namings: strangers saying it | 0.45 | 0.37 | 0.41 | 0.38 | 0.45 | 0.41 | under 0.30 |
| **one naming: the teacher's own unheard word** | 0.77 | 0.85 | 0.54 | 0.62 | 0.43 | **0.64** (44 of 69) | 0.40–0.60 |
| one naming: strangers saying it | 0.28 | 0.53 | 0.36 | 0.28 | 0.38 | 0.37 | under 0.30 |

Over what I said throughout, and wrong about strangers: a single person's few namings already carry some way
to other voices. **A thing named once is found again two times in three; named three times, nine in ten.**
That is the learning rate a person at the page would feel.

### 2026-11-29 03:13 — The changed brain passes the page exam and is on the page: a thing can be named to it

**The page exam on the raised brain with both changes and no naming:** typed 0.90 (0.90), in a question 0.50
(0.50), its own reader's captions **0.56** (0.52), other voices' captions 0.20 (0.21), strangers' single words
0.18 (0.18). As said: what it could do it still can; its own reader a little better.
**On the page since 03:12** (LIVE.md decision 33; the page test passes: a sound calls up a view, 6 ms a step,
no errors): the living hosted brain's ear was given the layer for single stretches, and recall reads each
unit's own link. The brain as it was is kept beside it until Kris has tried.
**What is claimed and what is not.** Claimed, from the exams: through this brain's own link, one person naming
a thing three times with the thing in view is found again in that person's voice. Not claimed: that it will
work for Kris. His microphone, his room, his voice at the page's sound level, a thing held to a camera where
the exam filled the eye with a photograph: none of that has been examined, and it cannot be without him. If
it fails for him, that failure is the next exam's specification.

### 2026-11-29 03:32 — Naming as it would be at the page: a picture held up in front of a talking person

The teaching exam of 02:58 filled the eye with a photograph of the thing. At the page the thing is held up to a
camera in front of a person who moves and talks, and the brain's own eye decides where to look. `SCENE=1` in
`experiments/teach_exam.py`: the picture of the thing is a quarter of the frame, trembling a little, over
frames of filmed speakers; the brain lives each naming through its whole step (its eye with the hold at the
page's rate, the cortex answering for the window the eye is on, the mouth with its drive); what it ties the
word to is whatever its eye was on. Read as before, among the childhood's photographs.
**A first look at one teacher was seen before I said anything:** the eye's window was mostly on the picture
0.85 of the time while it was named, and the teacher's unheard word found its thing 12 times of 13 (0.92);
strangers 0.59.
**For all five teachers I say (knowing that): the teacher's own word 0.80–0.95, the eye on the picture
0.75–0.90.** What this still is not: a bright photograph a quarter of the frame wide draws this eye strongly; a
cup in a hand is smaller and duller, and a person's own room is not a filmed speaker's. It narrows what could
go wrong for Kris; it does not replace his try.

**Added 03:44, the page-like naming, five teachers:** the eye's window was mostly on the held-up picture
0.85 of the time; **the teacher's own unheard word finds its thing 0.83 of the time (55 of 66; before any
naming 0.16; chance 0.17)**; strangers saying the words 0.44. Said 0.80–0.95: held, at the low end. Against the
photograph filling the eye (1.00): a held-up picture in a busy view, with the brain's own eye free, costs about
a naming in six. The page's brain, as it now is, learns a name from three namings in a scene like the page's.

### 2026-11-29 04:03 — The childhood with the grown layer: no worse, and held back from the page for a reason

The hosted brain's childhood (reader 2's 8,927 captions, 10.4 hours on the clock) lived by a brain born with the
layer whose wiring comes about by use (`out/live_raised_grown`):

| | grown layer | the hosted brain's childhood | I said |
|---|---|---|---|
| the sound, of 1,000 (median rank) | **0.070** (267) | 0.076 (242) | 0.055–0.08 |
| typed letters, of 1,000 | 0.094 | 0.094 | unchanged |
| page exam: typed / in a question | 0.90 / 0.50 | 0.90 / 0.50 | |
| page exam: its own reader's captions | 0.48 | 0.52 | |
| page exam: other voices' captions / strangers' single words | 0.18 / 0.17 | 0.21 / 0.18 | |

As said: level within the noise, the letters untouched. It meets the line I drew for hosting (no worse than
0.06). **I do not host it tonight**, and not for its numbers: at 03:12 the page's living brain was given the
means to be named things, which is what Kris will try, and to put another brain under him now would change
two things at once and throw away what the page's brain has lived. The grown layer's place is in the next
brain that is raised, together with what the night found (units for single stretches from birth, recall by
each unit's own link, the front end if its childhood bears it out), and that brain goes through all three
exams first.

### 2026-11-29 04:04 — A word out: what it would take, set down for Kris before anything is built

Kris's third finding has had no work tonight: "do you like pizza" gets nothing back. It gets nothing because the
brain has no way out for a word. This is a proposal to be read, not a build; by his rule of the 28th (16:50)
a design of this kind is flagged first.

**What there is to stand on, all measured:**
- a word in (typed, or now named by a person) brings up what the eye held with it (0.90 typed; named, 0.83);
- links between sound units that know what follows what, learned in one pass (the next unit among the first
  ten of 1,024 for 22% of steps; all of it order, 23:04);
- a mouth that is a tube with a drive to call, whose shapes are not yet tied to what the ear hears
  (docs/RESEARCH_SPEAKING.md step 2), and keys that go in as runs of letters that cannot be read back.

**The shortest organic way to a first word out is through the keys, not the mouth,** because a key is already
its own unit: there are twenty-seven of them and no inverse problem. What would be added, each piece with a
biology it copies and each small:
1. **Keys as an organ that can act.** One unit a key, raced like the eye's places and the mouth's gestures, with
   a drive of its own (it types when something outdraws silence, as the eye now stays when nothing does).
2. **The keys' own ordered links**, the rule measured last night on sound units: from the key just felt to the
   key that follows, learned from every line it has read (its childhood's captions arrived as typed letters).
   Alone this babbles letter strings in the manner of what it has read (canonical babbling, in letters).
3. **Sight to keys.** The link that exists runs from letters to what the eye holds; the same Hebbian events also
   write the other direction (what the eye holds, to the keys felt with it). A recall, or a thing in view, then
   biases the race: with a pizza in mind, p-i-z-z-a outdraws other strings.
4. **A reason to type and a reason to stop:** the drive of piece 1 rising when it has been addressed (letters or
   a voice just ended: the turn-taking survey), and falling as it types.
What it would look like on the page: Kris types "pizza?" or says a name he has taught, the thing comes to
mind, and a short string comes back that is, on a good day, "pizza".

**What I am unsure of, and why I do not just build it:** piece 3 with piece 2 is a letter chain steered by a
picture, which is close to the "embedding with extra steps" he does not want if it is all there is; the survey's
path has chunks and a short ordered store between links and production, and skipping them may give strings
that look like words by accident. A bench can say, in an evening, how often such a chain steered by sight
produces the right word for a thing it has read about (a number with a chance level), before anything is put
on the page. **Proposed next step, on his word:** that bench, with the prediction said first.

### 2026-11-29 04:06 — A word out through the keys: the bench, said before it runs

The proposal of 04:04 said a bench could tell in an evening what its pieces give. It is cheap enough to run
tonight as an observation (nothing of it goes into the brain or onto the page without Kris's word).
`experiments/keys_lab.py`: the hosted brain's childhood read once as typed letters with each photograph in
view. Two Hebbian links, nothing else: from the run of letters just felt to the key that follows; and between
a run of letters and what the eye held, read towards the keys. To type, a race among 27 keys, each driven by
what order says follows and by how well the run it would complete goes with what is in mind, each relative
to its own strongest and added. A space ends the word.
**What I say.** With nothing in mind it types a commonest word ("a"). With a photograph never seen in mind:
**the thing's name 5–15% of the time; a word of that photograph's captions (the commonest thirty aside)
15–30%; a real word 60–80%.** Sight alone, without order: the name under 5%, a real word 20–40% (strings that
fit the picture and are not words). A word typed in and typed back out of what it brings to mind: the same
word for 3 to 5 of the ten. If the name comes out for more than a quarter of unseen photographs I have
underrated what a letters-and-sight link holds; if a real word comes out less than half the time, order one
to three keys back is not enough to hold a word together and the survey's chunks are needed first.

### 2026-11-29 04:07 — A word out through the keys: it types real words, and mostly the word "a"

The childhood read once (8,927 captions as typed letters, each with its photograph); 242 photographs never
seen, each of one of ten things, put in mind one at a time; one word typed by the race.

| | typed | I said |
|---|---|---|
| nothing in mind | "a" | a commonest word |
| a photograph in mind: the thing's name | **0.04** | 0.05–0.15 |
| ... a word of that photograph's captions (the commonest thirty aside) | 0.10 | 0.15–0.30 |
| ... a real word | **0.84** | 0.60–0.80 |
| sight alone, no order: the name / a real word | 0.06 / 0.24 | under 0.05 / 0.20–0.40 |
| a word typed in and typed back out of what it brings to mind | 4 of 10 (dog, horse, bird, train) | 3 to 5 |

What it types for pizzas never seen: "a" 9 times, **"pizza" 6**, "plate" 2, "on" 2, "vegetable" once. For
giraffes: "a", "group", "zebra", "graffe". For dogs: "a" 13 times of 30.
- **Order one to three keys back holds a word together** (0.84 real words; better than I said), and by itself
  it holds the *commonest* word together best: every caption begins with "a", so "a" and then a space
  outdraws everything, and what is in mind only sometimes wins the first key.
- **Under what I said on naming** (0.04, and no better than sight alone). Where it does name (pizza, six times)
  the picture is distinctive and the word's first runs are rare elsewhere.
- **So the survey's order of steps is not to be skipped.** In its account what is in mind does not compete with
  order key by key; it *chooses a chunk* (a word as one unit), and order then only plays that chunk out
  (competitive queuing). A chain steered by sight at every key is the "embedding with extra steps" Kris
  suspected such a thing would be, and the bench shows it failing in just that way: fluent, and saying "a".
- For the typed-in word coming back out (4 of 10) the same reading holds: the word's own runs bring its
  picture to mind, and the picture brings back those runs when they are rare enough.

**Kept as an observation; nothing built on it.** What it changes in the proposal of 04:04: between piece 2
(order) and piece 3 (sight) there has to be a piece that makes a word one thing that can be chosen: a unit for
a run of keys between spaces, formed by use, which sight can excite as a whole and which then plays its keys
out. In typed text the space is given; in sound it is not, and there the same piece is the segmentation
question the ordered links of 22:30 were the first step towards. That is the next bench, on Kris's word.

### 2026-11-29 04:54 — The childhood with the normalising front end: a little better everywhere, not the leap

The hosted brain's childhood again, the same units, only the ear's front end changed (`FRONT=level`):

| | front end normalising | the hosted brain's childhood | I said |
|---|---|---|---|
| the sound, of 1,000 (median rank) | 0.066 (258) | 0.076 (242) | |
| page exam: its own reader's captions | **0.59** | 0.52 | 0.45–0.60 |
| page exam: other voices' captions | 0.23 | 0.21 | 0.25–0.35 |
| page exam: strangers' single words | 0.21 | 0.18 | 0.18–0.25 |
| strangers' same word: the ear's code in time | **0.53** | 0.47 | 0.55–0.65 |
| ... what the sound units are given / the units, one winner | 0.43 / 0.22 | 0.40 / 0.19 | — / 0.22–0.30 |

- Three of five as said, two just under. **A gain at every stage and in every row of the exam but one, and all
  of them small.** At the cochlea this front end took strangers from 0.54 to 0.75; after the hearing cortex and
  relay have learned on top of it, 0.53 is left. Most of what it gives is spent again by what is learned after
  it, as I said it might be.
- So the front end is worth having (its own reader's captions 0.59, the best reading yet) and is not the
  answer to strangers; the diet is (00:38), and naming is the page's form of it.

**One more childhood, running** (`organic-childhood-all`, about four hours, its exams by themselves): a brain
born with everything the night found at once: the normalising front end; the sound units for runs wired by use
(`UNITS=grown`); a layer for single stretches from birth; recall by each unit's own link.
**What I say:** the sound of 1,000 at 0.055–0.08; the page exam's own-reader row 0.50–0.62, strangers 0.18–0.26
(no diet in this childhood: nothing is named to it); and the two teaching exams, which are what matter for
the page: **a photograph filling the eye, three namings: 0.85–1.00; a picture held up in a scene: 0.70–0.90.**
If it teaches as well as the grafted brain and reads its own voice better, it is the candidate for the page
after Kris has tried what is there.

### 2026-11-29 07:15 — The brain born with everything: it reads strangers best, and cannot be taught a name. Why, and what follows

`out/live_raised_all`: the normalising front end, sound units for runs wired by use, a layer for single stretches
from birth, recall by each unit's own link; the hosted brain's childhood.

| | born with everything | the hosted brain as raised | I said |
|---|---|---|---|
| the sound, of 1,000 (median rank) | 0.054 (268) | 0.076 (242) | 0.055–0.08 |
| page exam: its own reader's captions | 0.56 | 0.52 | 0.50–0.62 |
| page exam: other voices' captions | **0.26** | 0.21 | 0.18–0.26 |
| page exam: strangers' single words (chance 0.17) | **0.28** | 0.18 | 0.18–0.26 |
| **taught: a photograph filling the eye, three namings** | **0.34** (before: 0.23) | grafted: 1.00 | 0.85–1.00 |
| **taught: a picture held up in a scene** | **0.30** (before: 0.18) | grafted: 0.83 | 0.70–0.90 |

- The best reading of strangers yet with nothing named to it (0.26 and 0.28): single stretches tied to sight
  through a whole childhood do carry something to other voices.
- **And it cannot be taught: 0.34 and 0.30 where I said 0.85 and 0.70. Wrong by a wide margin, and the most
  useful wrong of the night.** The grafted brain learned a name in three namings *because its new units' links
  were empty*: a unit's own link, over its own time, was the thing and nothing else. In a brain whose single
  units have lived ten hours, each unit's own link is an average over thousands of moments, and three namings
  move it by a thousandth. I mended the drowning *across* units at 02:58 and left it standing *inside* each
  unit.
- **This reaches the brain on the page.** Its grafted links are empty today, so naming will work at first; as
  it lives (whatever is heard while whatever is seen) they fill, and what is named later will be drowned the
  same way. A brain that never stops learning, as built, learns less and less from each new thing. That is
  the opposite of what Kris called the killer feature.

**What biology has for this, and it is among the best established things in the surveys:** two learning
systems, one that takes a thing in at once and is written over, one that gathers slowly for ever (the
hippocampus and the cortex; children's fast mapping of a word from one hearing).
**Built, behind a switch** (`fast_link`, organic/stream.py): beside each unit's slow link a fast one, which
moves towards what the eye holds now by the same weight the slow link grows by, taken as a share: a unit that
sounds for its second of trace writes about two thirds of the present sight over what its fast link held.
No rate of its own. Recall adds the two readings, each at unit length. What is new overwrites what was; what
is old stays in the slow link.
**Running** (`organic-teach-fast`), **said before:**
1. the brain born with everything, with the fast link: three namings **0.85–1.00** (from 0.34);
2. the grafted brain after it has *lived* 500 more captions before anything is named, no fast link: **it falls
   from 1.00 to 0.40–0.70** (the fading I have just claimed for the page);
3. the same with the fast link: **0.85–1.00**;
4. the brain born with everything, fast link, a picture held up in a scene: **0.65–0.85**.
If 2 does not fall, my account of why the combined brain cannot be taught is wrong and I look again before
touching the page.

### 2026-11-29 07:26 — The fast link: all four as said. And the question it raises at once

Three namings, the teacher's own unheard word (chance 0.17):

| the brain | fast link | found | I said |
|---|---|---|---|
| born with everything (a photograph filling the eye) | no | 0.34 | |
| born with everything | **yes** | **0.97** | 0.85–1.00 |
| grafted, after living 500 more captions first | no | **0.69** | 0.40–0.70 |
| grafted, after living 500 more captions first | **yes** | **0.92** | 0.85–1.00 |
| born with everything, a picture held up in a scene | yes | 0.77 | 0.65–0.85 |

- **The account holds.** A brain that has lived can no longer be taught through its slow links (0.34), and the
  page's grafted brain would already be at 0.69 after half an hour of speech heard; with a fast link beside
  the slow one both are taught again (0.97, 0.92). Strangers saying the taught words: 0.45–0.54.
- **But these exams name a thing and ask at once.** A fast link that is written over each time its unit sounds
  is written over by everything said afterwards: with a thousand units and three answering each stretch, a
  unit sounds about once in every minute and a half of speech. What is named at breakfast would be gone by
  the second cup of coffee.

**So before it goes anywhere: the same exam with a life between the naming and the question** (`AFTER=n`: n
more captions with other photographs lived in between; grafted brain, lived 500 first, fast link on).
**What I say:** after 50 captions in between, **0.50–0.75**; after 300, **0.25–0.50**, back towards what the
slow link alone still holds. If that is what comes out, the fast link as built is half the animal's answer:
it takes a thing in at once, and it lacks what keeps one memory from being written over by the next (in the
hippocampus, a key that is sparse and separate for each moment, and replay that hands the memory to the slow
system). The recall survey has that as "a memory of moments"; it was on the list and I had put it off.

### 2026-11-29 07:42 — Is what was named still there after more life? Longer than I said, and then it fades

The grafted brain, lived 500 captions first; three namings; then more captions with other photographs lived
before the teacher's unheard word is asked (chance 0.17):

| captions lived between the naming and the question | fast link | slow link only | I said (fast) |
|---|---|---|---|
| none | 0.92 | 0.69 | |
| 50 (three or four minutes of speech) | **0.94** | | 0.50–0.75 |
| 300 (about twenty minutes) | **0.66** | 0.61 | 0.25–0.50 |

- **Wrong on the pessimistic side, twice.** After a few minutes of other speech the name is as findable as at
  once (0.94); my reckoning that every unit is written over every minute and a half ignored that the units for
  runs of two and three are far more particular to a word than that. After twenty minutes the fast link has
  faded to what the slow link holds by then (0.66 against 0.61).
- So the fast link is a memory of minutes; what is left after it is whatever the slow link has gathered. From
  three namings that is about 0.6 in a young layer and about 0.3 in a brain ten hours old. That is a fair
  picture of a word heard three times: caught at once, held a while, kept only if it is met again. The diet
  (a word met some dozens of times with its thing) is what makes it stay, and the bench showed that at 00:38.
- **What is still missing, said plainly:** nothing hands what the fast link holds over to the slow one (replay,
  consolidation), and the fast link's key is the sound units themselves, shared by all speech, not a key
  separate for each moment. Both are on the list (docs/RESEARCH_RECALL.md) and neither is built.

**For the page:** the fast link is ready behind a switch (`FAST=1` in the service; LIVE.md decision 34) and
**left off**. Kris's first namings fall where the grafted links are still empty and it works without it; and
the fast link also changes what a sound brings up on the page (what the eye held the last times it was heard),
which I cannot judge for him. It should go on once he has tried naming as it is, and before the page's brain
has lived much: after about half an hour of speech heard, naming without it is at 0.69 and falling.

### 2026-11-29 08:03 — The eye gets used to what does not change (said before)

Queue item 4, and the first thing in this eye that would come from its own looking. The diagnosis of 01:23: what
merely stands out without moving costs the face seven points, and comes back to full strength a second after
the eye leaves it, for ever. An infant stops being drawn by what stays the same and is drawn again when it
changes (habituation and its release). Behind a switch (`habituate`, organic/stream.py): each of the nine
places has a measure of how used the eye is to it, rising towards 1 over some seconds while nothing changes
there and cut back at once by change there; only what stands out *unmoving* is weighed by it; movement draws
as ever. One number is mine, the seconds: 5 (infants' looking falls off over seconds to tens of seconds).
A weakness I can see before running it: "change there" is taken, like everything in this eye, relative to
the strongest change in view, so in a scene where nothing really moves the least still place never becomes
familiar. That is the same fault the race had and it will want the same kind of mend.
**The eye's exam at the page's rate, thirty clips** (as it is: the face in the window 0.79, typical clip 0.84,
1.74 jumps a second, 29 of 30 above chance; with the hold: 0.81, 0.92, 0.84 jumps, 28 of 30).
**What I say:** the hold with habituation: **0.83–0.90, typical clip 0.92 or more, 29 or 30 of 30 above
chance**, 0.5–0.8 jumps a second (the clips where the eye was held elsewhere are, I think, held by something
bright and still that also flickers a little; if it is instead something that truly moves, a caption
scrolling, habituation will not free the eye and the count stays at 28). Habituation without the hold: 0.80–
0.86 with the jumps still at about 1.7.

### 2026-11-29 08:11 — Habituation with the hold: the face in the eye's window 0.89 of the time, every clip above chance

Thirty clips at the page's rate:

| | the face in the window | quartiles over clips | above chance | jumps a second | a stay with the face |
|---|---|---|---|---|---|
| the hold, with habituation to what does not change | **0.89** | 0.87 / 0.93 / 0.97 | **30 of 30** | 0.86 | 1.19 s |
| habituation alone | 0.86 | 0.83 / 0.89 / 0.94 | 30 of 30 | 1.71 | 0.94 s |
| (earlier, other conditions: the hold alone) | 0.81 | 0.69 / 0.92 / 0.97 | 28 of 30 | 0.84 | 0.96 s |
| (earlier: as it is) | 0.79 | 0.74 / 0.84 / 0.94 | 29 of 30 | 1.74 | 0.71 s |

- Said for the hold with habituation: 0.83–0.90, the typical clip 0.92 or more, 29 or 30 of 30, 0.5–0.8 jumps:
  **held** (the jumps a little over). Said for habituation alone: 0.80–0.86 with the jumps unchanged: held.
- **The clips where the eye was held by something else are gone, and the weakest quarter of clips rises from
  0.69 to 0.87.** What held the eye there was something still, which is what I guessed and could not know.
- **A caution before this is believed:** the thirty clips of this run are not quite the thirty of the earlier
  runs (the face is 0.13 of the frame here, 0.10–0.11 there): last night, under load, some clips were dropped
  when decoding ran out of time, and others took their place. The two rows marked "earlier" are being run
  again now on an idle machine, so that all four rows are the same clips. Until then the comparison is loose.

### 2026-11-29 08:20 — On the same clips habituation adds nothing; the gain I reported at 08:11 was the clips

All four on an idle machine, the same thirty clips (the face 0.13 of the frame), the page's rate:

| | the face in the window | quartiles over clips | above chance | jumps a second | a stay with the face |
|---|---|---|---|---|---|
| as it is | 0.86 | 0.83 / 0.89 / 0.92 | 30 of 30 | 1.78 | 0.85 s |
| habituation alone | 0.86 | 0.83 / 0.89 / 0.94 | 30 of 30 | 1.71 | 0.94 s |
| the hold alone | **0.89** | 0.89 / 0.94 / 0.96 | 30 of 30 | **0.80** | 1.24 s |
| the hold with habituation | 0.89 | 0.87 / 0.93 / 0.97 | 30 of 30 | 0.86 | 1.19 s |

- **Habituation does nothing here** (0.86 and 0.86; 0.89 and 0.89). What I reported forty minutes ago as its
  gain, the lost clips recovered and the weakest quarter lifted from 0.69 to 0.87, was the difference between
  two sets of clips. I had flagged the comparison as loose; it was worse than loose, it was wrong, and my
  sentence "what held the eye there was something still, which is what I guessed" was a story fitted to it.
- **What does hold on the same clips: the hold.** Half the jumps (0.80 from 1.78), the face in the window 0.89
  from 0.86, the weakest quarter 0.89 from 0.83, a stay half again as long. That is the change that is on the
  page, and on this set it costs no clip.
- The numbers I gave for the hold in the night (0.79 → 0.81, two clips lost) were on a different thirty, read
  on a loaded machine. Which thirty is "right" is not a question; **an exam whose items change between runs is
  not an exam.** Mended: the clips are written down the first time (`out/bench/gaze_exam_clips_n30_s0.json`,
  from this idle run's selection when it is next made) and used ever after; a run that cannot read them all
  says so.
- **Habituation is not adopted.** It stays behind its switch, off, with this record. The mechanism is the
  infant's and may matter in a room with a bright window behind a person; these filmed speakers do not show it.

### 2026-11-29 08:46 — Why the eye's clips kept changing: the video collection grows under the exam

The run that wrote the list down (the hold, an idle machine) read 0.82 and 28 clips of 30 above chance, where the
"same" run twenty-five minutes before read 0.89 and 30 of 30. Three runs, three sets of clips (the face 0.13,
0.12 and 0.10 of the frame). **It was never the load.** The exam drew its thirty by a fixed shuffle of the
videos of people speaking that we hold, and the Commons video daemon adds to that collection all day: a longer
list shuffles differently, and every run since midnight has been on its own thirty. I blamed slow decoding at
08:11 without checking, which is the second time this morning I fitted a story to the eye's numbers.
**So no two of the eye's readings so far are comparable except those taken within the same few minutes**, and
not even all of those. What stands from the night is only what was true in every set: the hold halves the
jumps (1.7–1.8 → 0.8–1.0 a second in every run), and the face is in the eye's window most of the time either
way. Whether the hold costs or gains clips, and what habituation does, is not known.
**Now:** the list is written (`out/bench/gaze_exam_clips_n30_s0.json`, thirty videos, since 08:24) and the exam
keeps to it. The four readings (as it is, the hold, habituation, both) are being taken on that list, one
after another (`organic-gaze-fixed`). **What I say, modestly:** the hold: the jumps halved, the face in the
window within 0.04 of "as it is" either way; habituation: within 0.03 of without it. Those four are the first
I will treat as the eye's exam.

### 2026-11-29 09:08 — The eye's exam on its written list: the first readings that can be compared

Thirty clips, the same thirty for all four (out/bench/gaze_exam_clips_n30_s0.json), the page's rate:

| | the face in the window | quartiles over clips | above chance | jumps a second | a stay with the face |
|---|---|---|---|---|---|
| as it is | 0.78 | 0.67 / 0.87 / 0.90 | 29 of 30 | 1.75 | 0.70 s |
| the hold (on the page) | **0.82** | 0.76 / **0.92** / 0.94 | 28 of 30 | **0.84** | **1.15 s** |
| habituation alone | 0.79 | 0.69 / 0.87 / 0.93 | 28 of 30 | 1.72 | 0.75 s |
| the hold with habituation | 0.81 | 0.77 / 0.92 / 0.94 | 28 of 30 | 0.86 | 1.10 s |

Said (08:46): the hold halves the jumps and moves the face within 0.04 either way; habituation within 0.03. Held.
- **The hold, read fairly at last:** half the jumps, a stay with the face two thirds longer, the typical clip
  0.87 → 0.92 and the weakest quarter 0.67 → 0.76; one clip of thirty more where the eye is held by something
  else. A modest gain, and the one Kris will see is the slower, longer looking.
- **Habituation to what does not change: nothing**, with or without the hold. Off, not adopted.
- These four replace every reading of the eye's exam taken before 08:24 (each was on its own thirty clips,
  because the collection grows under the exam: 08:46).

### 2026-11-29 09:10 — A word out as one unit (said before it runs)

Kris, about 09:05, the model now Opus 5.5: "puedes seguir mejorando" (you can keep improving). I take it as the
go for benches, which change nothing in the brain or on the page; what goes on the page still waits for his try.
`experiments/chunk_lab.py`, after keys_lab (04:07: a chain of keys steered by sight types "a"): a run of keys
between spaces becomes a unit the second time it is met (formed by use), with its keys in order as its own; each
chunk's link to what the eye held, by Hebb's rule, read as each unit's own link (the brain's `recall_each`). What
is in mind excites the chunks; the most excited plays out its keys. Read on the 242 photographs never seen of
keys_lab, and on typed questions ("do you like pizza", "where is the dog", "can you say bird", "is that a tree"),
where what comes to mind is what the question's letter runs bring up, as the brain's letters do.
**What I say:**
- the thing's name for a photograph never seen: **0.10–0.25** (from 0.04), with rare chunks (met two or three
  times, their links one or two photographs) taking many answers: allowing only chunks used five or twenty times
  raises it to **0.20–0.35**;
- a word of that photograph's captions (the commonest thirty aside): 0.35–0.55;
- **a typed question answered with the thing it asks about: 0.70–0.95**, the question's other words almost
  never (their links are near the mean, which is subtracted);
- if the name is not above 0.10 even among well-used chunks, sight does not single out a word among four
  thousand and the step to words needs more than one link (the survey's short ordered store, or naming as the
  diet: words met with their things), and I say that.

**Added 09:12, the first run, and a fault of mine in it.** Unseen photographs: the thing's name 0.03 (chunks used
five times or more 0.05, twenty 0.07); a word of its captions 0.05–0.16. Typed questions: the thing asked about
**0.25**, and **"a" or "the" 0.40**. All far under what I said. Two causes, seen in the links:
- *My fault:* each chunk's own average was set to unit length. "a" (used 14,933 times) has an average 0.013 from
  the mean of all sight; at unit length that remainder points anywhere at full strength, and the question's own
  "the" and "a" runs, averaged over the same photographs, point the same way, so they answered themselves.
  The brain does not do this (its recall takes averages and sums as they are). Also, I took off a *running* mean
  as the links grew, which leaves early photographs leaning one way in every common word.
- *The eye's limit, which is real:* averaged over its 284 photographs, "dog" stands 0.070 from the mean, where 284
  photographs at chance would stand about 0.059 from it: **the dog photographs are hardly more alike in the eye's
  code than any photographs are.** Pizza and giraffe stand about twice chance. A typed word can still find its
  photographs (the average points the right way, and among 8,927 photographs the nearest five are often right),
  but one photograph does not single out one word among 2,545. Naming from sight waits on the eye.
**Run again** with the brain's own readings (raw sums, the mean of all sight taken off when read): each chunk's own
average; its sum; and its sum over the square root of its uses (a match weighed against the noise of so many
uses). **What I say:** unseen photographs, the name under 0.12 whichever reading (the eye's limit); **typed
questions answered with the thing: own average 0.30–0.60** (rare chunks, their links one or two photographs, are
loud), **sum 0.40–0.80** (frequent words that lean one way are loud), **sum over the root of uses 0.60–0.90.**

**Added 09:14, the three readings** (the same links; `out/bench/chunk_lab_readings_s0.log`):

| reading of each chunk's link | unseen photograph: its name / a word of its captions | typed question: the thing / a word of the question | I said (question) |
|---|---|---|---|
| own average (the brain's `recall_each`) | 0.00 / 0.00 | 0.00 / 0.00 | 0.30–0.60 |
| sum (the brain's first recall) | 0.05 / 0.08 | 0.05 / **0.45** ("the", "a") | 0.40–0.80 |
| sum over the root of uses | **0.12 / 0.22** | **0.40** / 0.25 | 0.60–0.90 |

- Wrong on all three questions' rows. Own average: words met two or three times, their links one photograph each,
  answer everything ("shuttle", "banks"). Sum: the commonest words answer everything. Weighed against the noise
  of their uses: pizza, cat, train, giraffe and bed are answered with themselves in three questions of four, and
  "where is the ..." is answered "the" every time.
- The photograph's name, 0.12, is over the "under 0.12" I gave for the eye's limit only by its edge.
- **"the" answers because the question's "the" brought it to mind.** What a question brings to mind is every run of
  its letters weighed by how often each run has been met, and a function word's runs have been met thousands
  of times. In a child what stands out in "where is the dog" is "dog": the unexpected part. The ordered links
  of 22:30 are a measure of the expected (the sequences survey's step 7: prediction and surprise).
**Tried next, said before:** each key of the question brings its runs to mind in proportion to how unexpected
that key was after the keys before it (`SURPRISE=1`; by order links among keys learned from the same childhood).
**The thing asked about 0.55–0.85; a word of the question under 0.10** (sum over the root of uses).

**Added 09:13, surprise:** no change (the thing asked about 0.40; a word of the question 0.25). "Where is the dog" is
still answered "the": the "t" after "is " is unexpected enough to bring "the" to mind, and then what decides is
the last line of the 09:12 run: **in the eye's code the photographs whose captions say "the" are more alike
(1.73 times chance) than the photographs of dogs are (1.15), of birds (1.24), of houses (1.00: no more than any
photographs)**. Pizza (2.12), trains (1.98) and giraffes (1.58), things of one colour and texture, stand out most.
That is an eye that codes colour and texture and hardly what a thing is, and no reading of the link can name
from it what it does not hold.
**What the two benches say about words out, together:** a word must be one unit, chosen whole (the chain of keys
typed "a"); the unit must be read against the noise of its uses (its own average lets rare words shout, its sum
lets common ones); and then what limits naming is the eye. A typed question is answered with its thing four
times in ten, and never for "where is the ...". **Not built into anything; the words-out bench stops here until
the eye is better**, and the eye goes up the queue: a measure first (how far the eye's code tells things apart
beyond colour and texture), then the video work the queue has had since the 27th.

### 2026-11-29 09:14 — How far the eye tells things apart beyond colour and texture (said before)

`experiments/eye_lab.py`: 6,000 photographs of the childhood at the eye's 64 pixels; for twenty things named in
captions, among each photograph's ten nearest in a code, the share that are of the same thing, over chance
("lift"; 1 = the code does not put them together). The eye's code against the pixels themselves, the pixels at
8 × 8 (where the colours are), and a colour histogram (colours only).
**What I say:** the eye's lift a little over the pixels' and the 8 × 8 pixels' (median **1.3–2.0** against 1.2–1.7),
highest for things of one colour and setting (pizza, giraffe, train, elephant, sheep: 2–5), lowest for dogs,
cats, men, women, tables (1.0–1.5); the colour histogram close behind the eye. If the eye is no better than the
8 × 8 pixels, the prepared cortex adds nothing a child's first look at colour would not, and the eye's work
should start from what tells things apart in moving pictures (the queue's video item), not from tuning this
cortex.

**Added 09:16, the whole photographs** (median lift over twenty things; `out/bench/eye_lab_s0.log`): the eye's code
**2.19**, the pixels 1.70, the pixels at 8 × 8 1.70, a colour histogram 1.60 (I said the eye 1.3–2.0, the pixels
1.2–1.7, the histogram close behind: the eye a little over). The eye does add something, and only for things
that come with their own setting: pizza 6.6, elephants 6.5, aeroplanes 6.2, sheep 4.7, trains and giraffes 3.8.
**For dogs 1.1 (the pixels 1.4), houses 0.8, men 1.2, women 1.3: nothing.** The eye's code of a whole photograph
is a code of the scene; a dog is a small thing in any scene.
**But the eye does not see whole photographs when it lives; it looks at a thing.** On the page the thing held up
was in the eye's window 0.85 of the time. So the same measure on things as the eye has them when it looks at
them (COCO's outlined things cut out, 64 × 64; `CROPS=1`), twenty things, 6,000 crops.
**What I say:** everything higher, and the eye's margin over the pixels wider: **the eye's median 2.5–4.0, the
pixels 1.8–2.5; dogs 1.5–2.5, cats 2–3.** If dogs stay near 1 even when the eye is on the dog, the cortex does not
tell a dog from a cat or a chair at all, and the eye must learn what things are from how they move and change
(the video work), not only where to look.

**Added 09:16, the things as the eye has them when it looks at them** (6,000 COCO crops of twenty things;
`out/bench/eye_lab_crops_s0.log`): median lift **the eye 3.22**, the pixels 2.16, the pixels at 8 × 8 2.11, colour
alone 2.01. Said: the eye 2.5–4.0, the pixels 1.8–2.5, dogs 1.5–2.5, cats 2–3: all held (dogs at the low end).
- **Where the eye looks matters**: on the thing, half again the lift it has on the whole photograph (3.22 against
  2.19), and its margin over the pixels widens (1.5 times them, against 1.3). The childhood gave the eye whole
  photographs; the page gives it a thing held up. That alone says the page is the better diet for the eye.
- **What the eye still does not tell apart is what has a shape and no colour of its own**: dogs 1.6, chairs 1.9,
  cats 2.1, couches 2.2; against zebras 14.2, aeroplanes 12.7, sheep 8.2, pizza 7.4, buses 6.9. Stripes, sky,
  wool, a round red thing: colour and texture. A dog is a shape that bends; this cortex was developed on still
  photographs by a local rule that finds what co-occurs within a patch, and a dog's parts co-occur with nothing
  in particular.
- **What biology and the video survey give for that:** a thing is what stays the same while it moves. Units that
  learn with a trace of their own recent activity (Földiák 1991; slowness, temporal contiguity) come to answer the
  same thing across its turns and bends, which is what a dog needs and what a still photograph cannot teach.
  This is the queue's video item for the eye, now with a measure to judge it by (the crops' lift, dogs and cats
  first), and it is the next build.

### 2026-11-29 09:19 — A second layer for the eye that learns from video with a trace (said before)

The eye's code is one layer of 256 filters on 5 × 5 windows of pixels. That a single layer of local filters codes
colour and texture is what it is; a second layer developed on still photographs added almost nothing on the
17th, and the note then was that depth needs a reason to differ. `experiments/eye_depth_probe.py` gives it one:
the second layer (256 kinds in 16 groups, each listening to 32 of the first layer's, 3 × 3 windows) develops on
clips of video in order (Commons, 10 frames a second, 40-frame clips, 16,000 frames), and a kind that has been
answering in the last frames is readier to answer now (a trace of its own wins, fading by 0.8 a frame, added to
its drive in spreads of the drive): the kind that took a thing in one frame tends to take it in the next, as
it turns and bends, and learns that view too (Földiák 1991; Wallis & Rolls 1997). Controls: the same layer
developed on still photographs; on the same video in order without the trace; with the trace on the frames
shuffled. The first layer is the eye's own and unchanged. Measured by the crops' lift.
It is a probe of a mechanism with the fixed layer we have; if it earns its place, the organ is to be built to
grow, as the ear's units were last night (flagged, per Kris's rule of the 28th, 16:50).
**What I say:** the photos and order-without-trace layers within 0.3 of the first layer's median lift and no
better on dogs and cats (about 1.5 and 2); **with the trace, dogs and cats up by at least 0.3 each over order
without it**, and the shuffled control no better than order. If the trace does not lift dogs and cats, time
in this form teaches the eye's filters no more than it taught a layer on top of them on the 27th, and the next
thing to try is the predictive rule (Halvagal & Zenke 2023) the queue has had since then.

### 2026-11-29 09:44 — Time teaches the second layer nothing; it cannot see a dog to begin with

The crops' lift (6,000 crops of twenty things; the first layer alone, as computed in this probe: median 3.20,
dogs 1.45, cats 1.36):

| the second layer developed on | second layer alone: median / dog / cat | both layers: median / dog / cat |
|---|---|---|
| still photographs | 3.35 / 1.40 / 1.57 | **3.48** / 1.46 / 1.48 |
| video in order, no trace | 3.27 / 1.39 / 1.51 | 3.38 / 1.39 / 1.49 |
| **video in order, with the trace** | 3.38 / 1.39 / 1.58 | 3.39 / 1.38 / 1.52 |
| video shuffled, with the trace | 3.34 / 1.44 / 1.60 | 3.45 / 1.46 / 1.51 |

- Said: the trace lifts dogs and cats by at least 0.3 over order without it. **Wrong: dogs 1.39 and 1.39, cats
  1.58 and 1.51.** No variant moves dogs at all; a second layer adds about 0.2–0.3 to the median whatever it
  learned from, still photographs a hair the best.
- **Why, I think, and it is structural:** a second-layer unit looks at 3 × 3 places of the first layer's map,
  which is about 8 × 8 pixels of the 64. A dog is the whole crop. No rule, with a trace or without, can teach a
  unit the shape of something it never sees whole; and the grid code that follows only lays out sixteen patches
  of texture. In the animal, what a cell sees grows stage by stage along the way from V1 to the temporal lobe
  (about 1° to 10–20°), and invariance learned from time (the trace's whole claim) is learned *at the stages
  that see the whole thing* (VisNet's fourth layer, not its second).
- So the eye's next step is not a rule but a shape: stages whose windows grow until one covers the thing, each
  developed as the first was, and the trace tried at the stage that sees the whole crop. That is a build of the
  eye's architecture, flagged here before it is made (Kris, 28th, 16:50), and it waits behind what the page needs.

### 2026-11-29 10:14 — The survey on the eye's depth (docs/RESEARCH_EYE_DEPTH.md), and what I take from it

An agent's survey, rule 11; most sources opened, about seventeen through search summaries only (listed there).
- The ventral stream has four stages after V1 before what a thing is can be read out easily, each seeing about
  twice as far as the last; **texture comes first and shape two stages later** (63% of V2 cells prefer natural
  texture to matched noise against 15% in V1). A one-stage code of colour and texture is what a V1 stage gives.
- **Every local-rule stack that recognises whole objects ends in a stage whose view covers the object** (SoftHebb,
  VisNet's fourth layer, HMAX, an STDP network, hierarchical slow features), and temporal learning acts at the
  upper, pooling stages, never the first.
- A correction to my reading of 09:44: the second layer saw 10 × 10 pixels, about the share of the image that a
  bag of 33-pixel patches uses on ImageNet with success; so the window was not the only limit: one stage of
  templates inside it is too little processing. In a local stack the two come together: each stage adds a
  nonlinearity and doubles the view.
- **Its proposal, which I take as the next probe:** the eye's own first layer; then three stages of 512, 1,024 and
  2,048 kinds on 3 × 3 windows with overlapping 3 × 3 pooling by 2 between them (views of 5, 11, 23 and 47 pixels,
  a global pool over the rest: V1 : V2 : V4 : IT); soft winner-take-all Hebbian learning (SoftHebb's rule) at stages
  2–4, each developed on stills and frozen before the next; time only at the top. Controls: the same stack with
  random weights; the time stage on shuffled frames.
- **Flagged (Kris, 28th, 16:50):** fixed widths and pooling, a probe of what depth buys; the organ that follows is
  to grow its units and form its fan-in by co-activity.

### 2026-11-29 10:15 — The four-stage eye, depth alone first (said before)

`experiments/eye_stack_probe.py`, the survey's stack: S1 the eye's own; S2 512, S3 1,024, S4 2,048 kinds on 3 × 3
windows, max pooling 3 × 3 by 2 between (views 5, 11, 23, 47 pixels); each group of 32 kinds hears channels chosen
by correlation; windows standardised channel by channel and set to unit length. Developed stage after stage
(5,000 glances each, 64 windows a glance), each frozen before the next, by SoftHebb's rule (a softmax over a
group's kinds; the winner Hebbian, the others anti-Hebbian) with the conscience the first layer has. The glances:
half a held-out COCO photograph enlarged, as the brain's eye has it when it looks somewhere. Arm `random`: the
same stack at chance, nothing developed. Measured by the crops' lift per stage and all together.
**What I say** (the survey's figures, which I adopt; this run's S1 baseline about 3.2, dogs 1.45–1.6, cats 1.4–2.1):
developed, the median **3.5–4.2** with all stages, **dogs 1.6–2.0, cats 1.6–2.2**, the first gain on dogs and cats at
S3; random, within 0.3 of developed on the median. If dogs stay under 1.6 developed, more stages are not the lever
and the eye's diet is (looking at whole things, gaze on them; and time at the top, which is the next arm).

### 2026-11-29 10:39 — Depth lifts dogs and cats; what was learned in the stages adds nothing over chance weights

The crops' lift (6,000 crops of twenty things):

| | median | dog | cat | chair | couch |
|---|---|---|---|---|---|
| S1, the eye's own | 3.20 | 1.45 | 1.36 | 1.61 | 1.66 |
| developed: S2 / S3 / S4 | 3.40 / **4.39** / 4.10 | 1.34 / 1.74 / **1.81** | 1.58 / **2.09** / 1.99 | 1.92 / 2.02 / 2.02 | 1.56 / 1.60 / 1.46 |
| developed: all four | 4.24 | 1.80 | 1.82 | 1.99 | 1.85 |
| **at chance**: S2 / S3 / S4 | 4.24 / 4.29 / 4.03 | 1.52 / 1.74 / **1.96** | 1.92 / 1.87 / 1.93 | 2.03 / 1.72 / 1.69 | 1.68 / 1.51 / 1.65 |
| at chance: all four | 4.19 | 1.81 | 1.78 | 1.80 | 1.79 |

- Said: developed 3.5–4.2 (4.24), dogs 1.6–2.0 (1.80), cats 1.6–2.2 (1.82–2.09), the first gain at S3 (yes),
  chance within 0.3 of developed (4.19 against 4.24): **all held.**
- **Depth with growing views lifts the median by a third and dogs and cats by a quarter to a half.** The stage
  that sees about a head (S3, 23 pixels) is where cats first separate, as the infant work says.
- **But the same stack with its weights at chance does as well**, at every stage. What lifted dogs is the shape
  of the stack (rectification, pooling, standardisation, views that grow), not what soft competition learned in it
  from 5,000 glances. This is the old finding that random features in a good architecture are strong (Jarrett et
  al. 2009; Saxe et al. 2011, in the survey), and it means **nothing in stages 2–4 has yet been learned that a
  thing needs**. A learning rule earns its place only when it beats this chance stack.
- What has not been tried, and is where the survey says learning should matter: **time at the top** (a thing turning
  in front of the eye, learned at S4 and above with the latent predictive rule), and **looking at whole things**
  during development (the glances were half photographs anywhere).

### 2026-11-29 10:41 — Time at the top of the four-stage eye (said before)

`experiments/eye_time_probe.py`: the developed four-stage eye's top code (S3 as 2 × 2, S4 whole), whitened to its
512 strongest directions on CORe50's training sessions; above it 256 cells learn by Hebb's rule on a trace of their
own answer with the subspace rule's decay (the slow stage of the 27th, now on the deep stack's top): videos of
objects turned in the hand, frames in order; controls shuffled and without the trace. Measured on the held-out
sessions (another room and light): the nearest frame from another session is the same object (chance 0.02) or the
same kind (0.10); and the COCO crops' lift, to see whether anything learned from turning objects carries.
On the 27th, on the one-stage eye: the code itself 0.117 (same object, whole frame); the slow stage in order
0.116, shuffled 0.119, without the trace 0.113: time taught nothing.
**What I say:** the deep top code itself finds the same object in another session **0.15–0.25** and the same kind
0.25–0.40 (depth helped the crops; it should help here); the slow stage in order **above shuffled and plain by
0.02–0.05** on the same object (now the cells see the whole object, so what is slow is the object, not texture);
on the crops, the slow stage within 0.2 of the top code (objects turned in the hand are not dogs).

### 2026-11-29 11:08 — Time at the top: order beats its controls on every seed, and still keeps less than it reads

CORe50's held-out sessions (another room and light); the nearest frame from another session (chance: same object
0.02, same kind 0.10); and the COCO crops' lift through the same stage.

| | same object | same kind | crops: median / dog / cat |
|---|---|---|---|
| (the 27th) the one-stage eye's code, whole frame | 0.117 | | |
| the four-stage eye's top code | **0.137** | 0.272 | 4.33 / 1.78 / 2.03 |
| ... whitened to 512 directions | 0.143 | 0.255 | 3.99 / 1.88 / 2.51 |
| a slow stage on it, **in order** (seeds 0 / 1 / 2) | **0.135 / 0.137 / 0.135** | 0.247 / 0.250 / 0.237 | 3.90 / 3.75 / 3.89 median |
| shuffled | 0.115 / 0.108 / 0.104 | 0.217 / 0.228 / 0.221 | 3.81 / 3.58 / 3.63 |
| no trace | 0.111 / 0.105 / 0.097 | 0.230 / 0.216 / 0.205 | 3.56 / 3.61 / 3.73 |

- Said: the deep top code 0.15–0.25 for the same object (**0.137: under**), 0.25–0.40 for the same kind (0.272:
  held). The order above shuffled and plain by 0.02–0.05 (**+0.020 to +0.038, every seed: held**). On the crops
  within 0.2 of the code (held, mostly).
- **For the first time time does something here**: on the 27th, on the one-stage eye, order was no better than
  no trace; now, on the deep stack's top, order beats both controls on three seeds, by a fifth to a third.
  What is slow at the top of a deep stack is more the object than it was at the bottom.
- **And, as on the 27th, the slow stage keeps less than it reads** (0.135 against the whitened code's 0.143).
  256 cells finding slow directions throw away what is not slow, and some of what tells one object from
  another is not slow. The deep stack itself is worth more than anything learned on it so far (0.137 → the
  stage's 0.135; the crops' median 4.33 → 3.9).
- What I take: depth is the eye's gain today; time, learned at the top, does what biology says it should do
  *relative to its controls* and does not yet add to what depth gives. Neither is in the brain. Putting the
  deep stack into the brain would change the sight code every link is tied to, so it waits for the next brain
  that is raised, and for Kris.

### 2026-11-29 11:08 — Does the deeper eye help a word come out? (said before)

`experiments/chunk_lab.py` with `CODE=deep`: the same benches as 09:10–09:13 (a word chosen whole by what is in
mind; read against the noise of its uses), with what the eye holds being the four-stage eye's code (S1 4 × 4,
S3 2 × 2, S4 whole, through a decorrelation settled on the childhood's photographs) in place of the one-stage
eye's. With the one-stage eye: an unseen photograph named 0.12, a word of its captions 0.22; a typed question
answered with its thing 0.40; dog photographs 1.15 times as alike as chance photographs.
**What I say:** the unseen photograph's name **0.15–0.25** and a word of its captions 0.28–0.40; dogs 1.3–1.6 times
chance; the typed question about the same (0.35–0.50: that path runs through the letters' link, where the eye's
code matters less). If the name stays near 0.12, a deeper eye that sorts crops better does not yet sort the
childhood's whole photographs by what is in them, and the eye's diet (looking at things) matters more than its
depth.

**Added 11:26, the words-out bench with the four-stage eye's code** (`out/bench/chunk_lab_deep_s0.log`, codes kept in
out/bench/chunk_lab_deep_codes.npz): an unseen photograph's name **0.14** (chunks used twenty times or more: **0.17**;
the one-stage eye 0.12 and 0.13); a word of its captions 0.24 and 0.28 (0.22 and 0.27); a typed question answered
with its thing 0.42 (0.40), with a word of the question 0.40 (0.25). Said: the name 0.15–0.25, a caption word
0.28–0.40, the question 0.35–0.50: **at the low edge, or just under.** The deeper eye that sorts crops of things a
third better sorts the childhood's *whole* photographs only a little better by what is in them. As I said it
might: what the eye was given matters more than its depth. The childhood gave it whole photographs (by my design:
live_childhood.py hands the eye the photograph whole, "as bookkeeping", where on the page it looks at a part).

### 2026-11-29 11:26 — The eye's diet: tie words to what the eye looks at, not to the whole photograph (said before)

`SIGHT=look` in `experiments/chunk_lab.py`: while a caption is heard the eye holds what it *looks at*: the two of its
nine places (windows of half the view, the brain's own `places`) that stand out most, each enlarged to 64 pixels
and coded by the one-stage eye, their codes averaged as the trace of two fixations would hold them. The same for
a photograph never seen. Nothing else changes (one-stage eye, the same link, the same reading).
**What I say:** an unseen photograph's name **0.15–0.25** (whole: 0.12), a word of its captions 0.25–0.35 (0.22); the
typed question about the same (0.40). If it is no better than whole photographs, the places that stand out are
not where the named things are (a bright sky, a white plate), and what the eye should look at is a question for
the gaze, not for the diet.

**Added 11:31, the diet of looking: worse, and why.** Tying words to the two places that stand out most: an unseen
photograph's name **0.07** (whole photographs 0.12), a word of its captions 0.17 (0.22), the typed question 0.35
(0.40). Said 0.15–0.25: **wrong.** And the check I named: of the eye's two most salient places, **0.23** hold at
least half of an outlined dog, cat, pizza, horse, bird, bed, train or giraffe; two places at chance hold one
**0.21** of the time (480 photographs). **The eye's sense of what stands out (contrast against the surround) does
not find the things captions name.** Looking at the wrong quarter of a photograph is worse than taking it whole.
On the page the eye stays on what moves (the hold, the drive from change), and that found the held-up picture
0.85 of the time; in a still photograph nothing moves, and contrast is all it has.
So the eye's diet cannot be mended by where it looks until it has something better to look for. That is
another place where the infant studies point at motion as the teacher (a thing is what moves together), and at
faces, and at what a carer points to or holds up; the still photographs of the childhood have none of these.
**What follows for raising the next brain** (written here for when Kris decides): its childhood should not be
still photographs with captions read over them; it should be video in which things move and are named, or the
page itself.

### 2026-11-29 11:32 — Motion as the teacher of where to look (said before)

`experiments/gaze_learn_lab.py`: in 20,000 pairs of frames of Commons video, the eye's own first-layer code of
each of its nine places is tied by Hebb's rule to how much moves there against the frame (the brain's own
`motion`, which discounts the camera's). A place whose look goes with movement comes to draw the eye; nothing is
named and nothing detects. Then on still COCO photographs: do the two places this priority ranks highest hold
half of an outlined dog, cat, pizza, horse, bird, bed, train or giraffe? (The eye's contrast: 0.23; chance 0.21.)
**What I say:** **0.25–0.32**: things that move in video (animals, people, vehicles) have a look that the priority
learns, but at 64 pixels with a code of colour and texture it will learn mostly "not sky, not wall" and lift little.
If it is under 0.24, the one-stage eye's code of a place cannot carry what makes a thing move, and the deeper eye
(S3 sees a head) should be its input.

**Added 11:37, motion as the teacher, seed 0:** the two places the learned priority ranks highest hold the named
thing **0.289** of the time (contrast 0.230, chance 0.214; 480 photographs, 19,727 pairs of frames). Said 0.25–0.32:
held. Before believing it, two controls and two seeds more, said before they run: (1) the same rule with each
frame's movement paired with another frame's places (shuffled): **at chance, 0.20–0.23**; (2) where things are in
COCO photographs regardless of what they look like (each place alone, and the middle place with the one under it):
the middle pair **0.26–0.30**, which would mean the priority learned little beyond "look at the middle, low", the
place where things are in both videos and photographs; then the gain is a position, and I say so. Seeds 1 and 2:
0.27–0.31.

**Added 11:46, the controls: it learned a position, not a thing.** Seeds 1 and 2: 0.285 and 0.289 (said 0.27–0.31).
But **the middle place with the one under it, chosen without looking at anything, holds the thing 0.295** of the
time (the middle place alone 0.33; the best two fixed places 0.303), at or above the learned priority; and **with
movement paired to the wrong frame's places, the rule still reaches 0.271** (said 0.20–0.23: wrong). So what the
priority learned is mostly where things are in a picture (the middle, low: in video and photographs alike things
are framed there) and what a framed thing's place looks like on average, not what moving things look like. The
honest gain of motion over its shuffled control is 0.015, inside the noise of 480 photographs.
**And the eye's contrast (0.23) is worse than looking at the middle (0.33).** A plain centre bias, which infants
have, would put the eye on the named thing more often than anything the eye does today. That is worth knowing
before any of this goes on the page: there the hold and the drive from motion already do the work.

### 2026-11-29 12:06 — Kris: better at other voices, from untried biology and the state of the art. A first lab (said before)

**Kris, about 12:00:** "tenemos que mejorar la capacidad de reconocer distintas voces, deep research y probar
biological mechanisms que no hemos probado; quizás papers del SOTA de voice recognition pueden darnos biological
hints que funcionan; lo mismo con el ojo y su seguimiento". Two surveys started (RESEARCH_VOICES.md,
RESEARCH_TRACKING.md). Meanwhile mechanisms I know and have not tried, on the front-end lab (600 strangers' single
words; the nearest other speaker's clip is the same word; chance 0.10; the pattern in time 0.54; the best so far,
each moment over its level and five-band smoothing, 0.75):
`experiments/front_end_lab2.py`: **adaptation** (per-channel energy normalisation, the machine version of the
auditory nerve's and brainstem's adaptation: each band over a running average of itself, 400 or 100 ms);
**onset and offset channels**; **spectro-temporal modulations** (the cortical model's rates and scales: the 2D
spectrum's magnitude, which ignores where in time and frequency a pattern sits); **the talker's long-term
spectrum taken off**, learned from his other words (extrinsic normalisation); **elastic time** (aligning a slower
word to a faster one).
**What I say:** adaptation alone 0.60–0.70, with smoothing 0.70–0.78 (about the best so far: it does by
adaptation what level division did); onsets alone 0.45–0.55, beside the best +0.00–0.03; modulations alone
**0.35–0.50** (they discard the order of sounds, and these words differ by order as much as by content) and beside
the best +0.00–0.04; the talker's spectrum off 0.60–0.68 (better than the clip's own mean, 0.59, by being
steadier) and with the best 0.74–0.78; elastic time on the best **0.76–0.84**, the largest gain, since eight equal
spans make a slow "seven" and a fast one misalign.

**Added 12:08, the lab** (595 strangers' single words; same word among the nearest other speaker's clip; chance 0.10):

| what is done to the cochlea's output | same word | I said |
|---|---|---|
| the pattern in time | 0.56 | (0.54 before) |
| each moment over its level, five-band smoothing (the best so far) | 0.75 | |
| adaptation (PCEN), 400 ms / smoothed / 100 ms smoothed | 0.54 / 0.57 / 0.61 | 0.60–0.70; 0.70–0.78 |
| onsets and offsets alone / beside the best | 0.53 / 0.76 | 0.45–0.55 / +0.00–0.03 |
| modulations alone / of the best / **beside the best** | 0.44 / 0.60 / **0.79** | 0.35–0.50 / — / +0.00–0.04 |
| the talker's spectrum off / with the best | 0.62 / 0.75 | 0.60–0.68 / 0.74–0.78 |
| elastic time, on the best (200 words asked) | 0.78 | 0.76–0.84 |

- **Adaptation as the machines do it (PCEN) is worse than dividing each moment by its own level** (0.61 at best
  against 0.75): wrong by a wide margin; a running average per band over hundreds of milliseconds removes the
  formants' slow shape along with the voice. The brain's fast, divisive gain across bands is what works here.
- **Cortical modulations add the most** (0.75 → 0.79, at the top of what I said), the talker's spectrum nothing
  once each moment is divided by its level, onsets +0.01, elastic time +0.03 on a subset.
- So the cochlea and a front end can hand on a stranger's word at about 0.75–0.79 with nothing learned; the loss
  is after (the ear's learned code 0.47–0.53, the units 0.19–0.22). What the learned stages do with many voices
  is the question, and the diet the answer seen so far.

**Added 12:09, the brain raised on thirty voices, stage by stage** (the same 595 words): the cochlea in time 0.54,
the ear's learned code 0.44 averaged and **0.50 in time** (the one-reader brain 0.47), what the units are given 0.44
(0.40), the units read as a set of a hundred 0.36 (0.34), **the units, one winner, 0.20** (0.19). Raising the ear on
thirty voices instead of one changes nothing that matters at any stage: the learned code keeps most of what its
input gives either way, and the units lose it either way. The loss is in how a stretch becomes a unit (one
winner, fitted to the stretches it met), not in which voices it met. What has carried a word across strangers
so far is only what the word was met *with* (the diet).

### 2026-11-29 12:38 — The voices survey, and its cheap tests on strangers' single words (said before)

`docs/RESEARCH_VOICES.md` (an agent's; the predictions in it are its own, made before any test). Its main reading
agrees with the lab: the cochlea is no longer where strangers are lost (0.75 with nothing learned); the learned
code drops to about 0.5 and the units to about 0.2. Machine speech shows the same: hard clusters of a good code add
60–100% to the error across speakers, more clusters more. Its ten, of which four are cheap here
(`experiments/voices_lab.py`; anything learned is learned from the collection's other 25 words by speakers never
asked):
- **log** in place of the cochlea's 0.3 power, so a band's fixed colouring is something to subtract: **±0.03**;
- **graded units**: prototypes by competitive learning on frames, each frame a soft set over them, pooled in
  spans (in place of one winner per stretch; one winner per frame beside it): **graded 0.55–0.72, one winner a
  frame 0.30–0.45** (the survey: 0.6–0.75);
- **the talker space**: directions of the training speakers' average frames, taken out (adaptation to the
  variation between voices met so far): **+0.00–0.04**;
- **what differs between voices of one word**, from pairs of the same word by two voices (the referent says they
  are one word), taken out: **+0.03–0.08**, the largest of the four (the survey: error 28 → 18 in engineering);
- and the check: of the wrong nearest clips, how many are the same speaker (voice still in the code).

**Added 12:40, the voices lab** (`out/bench/voices_lab.log`, `voices_lab_graded_spans.log`; 596 strangers' words):

| | same word | I said |
|---|---|---|
| the best front, eight spans | 0.76 | |
| log in place of the power law | 0.68 | ±0.03: wrong |
| the talker space taken out (3 / 8 / 16 directions) | 0.70 / 0.51 / 0.30 | +0.00–0.04: wrong |
| what differs between voices of one word taken out (8 / 32 / 96) | 0.73 / 0.59 / 0.29 | +0.03–0.08: wrong |
| **graded units over frames** (64 or 256 prototypes), eight spans | **0.61–0.62** | 0.55–0.72 |
| one winner a frame | 0.52–0.55 | 0.30–0.45: better |
| graded units, **pooled with no order** (as the brain's traces sum) | **0.48–0.49** | |
| one winner a frame, pooled with no order | 0.35–0.39 | |
| the front itself pooled with no order | 0.39 | |
| (the brain's units today: one winner per run of stretches, no order) | (0.19–0.22) | |

- **Taking voice directions out hurts**, and the check says why: **of the wrong nearest clips, almost none are the
  same speaker** (0.00–0.03). At the front end the code is not carrying the voice; its errors are words that sound
  alike across people, and directions learned from voices are directions words also use.
  **[Withdrawn 15:40: the check could not show this; the voice is in the code (VISION.md 15:40).]**
- **What carries a stranger's word is the grain of the units**: graded units at each 10 ms frame, summed over a
  word with no order at all, keep it **0.48** of the time, two and a half times the brain's units today (one
  winner per run of two or three syllable-sized stretches, 0.19). The survey's second mechanism holds.
**Next, said before:** the same frame units in the page-like bench (`experiments/word_lab.py`, `UNITS=frames`): a
layer of graded units over each 10 ms frame of the front end, learned by competitive learning as the captions are
heard, each utterance a sum of soft answers, the same Hebbian link to sight. **What I say:** the raising voice's
captions about as now (0.40–0.50); strangers' captions **0.25–0.35** (now 0.20); **strangers' single words with no
diet 0.25–0.40** (now 0.19, chance 0.17); with the diet above the stretch units' 0.64.

**Added 12:42, graded frame units in the page-like bench** (`out/bench/word_lab_frames_{one,diet6}.log`; one voice's
3,000 captions; first five raising photographs hold the thing named):

| | stretch units (the night's, seed 0) | **frame units**, 256 graded |
|---|---|---|
| captions, the raising voice | 0.44 | 0.32 |
| captions, voices never heard | 0.20 | 0.22 |
| the word alone, strangers (chance 0.17) | 0.19 | 0.19 |
| same word among strangers' clips (chance 0.10) | 0.19 | **0.44** |
| with the diet: captions, raising / strangers | 0.44 / 0.36 | 0.38 / 0.25 |
| **with the diet: the word alone, strangers** | **0.70** | **0.62** |

- Said: the raising voice 0.40–0.50 (**0.32, wrong**), strangers' captions 0.25–0.35 (0.22, under), strangers' single
  words with no diet 0.25–0.40 (**0.19, wrong**), with the diet above 0.64 (0.62, under).
- **Frame units make two strangers' words alike (0.44 against 0.19) and that does not reach the photographs.** The
  link is taught whole captions, each a sum over fifteen words; a single word's sum overlaps a caption's only a
  little whichever units make it. Captions themselves come out worse with frame units (a sum of soft answers over
  three hundred frames is less particular than a few runs of syllables).
- **So on the page's own exam, once more, what carries a stranger's word to its thing is what the word was met
  with: alone, with the thing in view.** The grain of the units is not the lever; I keep the stretch units and the
  night's single-stretch layer, and the frame units stay a bench result.

### 2026-11-29 12:55 — The tracking survey; the still middle as a baseline; a template of what the eye holds (said before)

`docs/RESEARCH_TRACKING.md` (an agent's; about 35 sources opened in full by its sub-agents, the rest abstracts or
summaries, listed). **Its main finding: nothing in the eye is about the thing it is on.** Every tracker that works,
and every account of primate pursuit, has three things the eye lacks: a template of the target learned from it, a
velocity that outlives the motion signal, and a check after each jump. Its first advice, no mechanism: score a
still eye on the middle window. Done, on the written list of thirty clips: **a still middle window has the face's
centre inside it 0.84 of the time, more than the eye (0.82)**; so "face in the window" cannot see following. The
measure that can: **the window's middle on the face: the eye with the hold 0.68, a still middle 0.49.** That is
the headline from now on.
**Built, behind a switch** (`template`, organic/stream.py): a template of what the eye holds (the window at a
quarter size, zero-mean, unit length), learned while it holds it (an eighth a frame; a slow copy at a hundredth),
only while the match stands out (peak-to-sidelobe ratio over 3; MOSSE's rule read as a Hebbian one); pursuit goes
to where the template is found within six cells, in place of drifting towards any motion; a saccade starts a new
template; and while the held thing is found with confidence it keeps a draw of its own in the race even when it
stands still. Numbers from the survey (MOSSE's 0.125), the 6 cells and the 3 mine.
**What I say** (the survey's figures, which I adopt): the window's middle on the face **0.73–0.83** (from 0.68), a
stay with the face **1.5–2.5 s** (from 1.15), jumps 0.5–0.75 a second (from 0.84), no more clips lost.

**Added 13:03, the template: worse.** The window's middle on the face **0.46** with the hold (0.68 without the
template), 0.45 without the hold; the face in the window 0.65 (0.82); stays with the face 0.66 s (1.15). Said
0.73–0.83 and 1.5–2.5 s: **wrong, the other way.** The reason is in what the template was of: the eye's window is
half the frame, the face a tenth of it, so the template was mostly background, and pursuit of the template
followed the background off the talking face, where pursuit of motion had stayed on it. A tracker's template is of
its target, and the eye has no target smaller than its window. A fovea is: **tried next, said before** (`TEMPLATE=
fovea`): the template of the middle of the window (half its side, at twice the resolution), searched within eight
cells. **The window's middle on the face 0.65–0.78; if under 0.68, a template of what is merely in the middle of
the gaze is not enough either, and the eye first needs to know a thing from its ground (the survey's 6, a learned
kind of thing worth staying on).**

**Added 13:13, the template's parts, apart** (thirty clips; the hold alone: the window's middle on the face 0.68, the
face in the window 0.82, 0.84 jumps a second, stays 1.15 s):

| | middle on the face | face in the window | jumps a second | a stay with the face |
|---|---|---|---|---|
| the hold alone | **0.68** | 0.82 | 0.84 | 1.15 s |
| + a template of the window, pursued | 0.46 | 0.65 | 0.79 | 0.66 s |
| + a template of the fovea, pursued | 0.52 | 0.70 | 0.80 | 0.82 s |
| + a template of the fovea that only holds (pursuit by motion) | 0.68 | 0.81 | 0.78 | 0.94 s |

- Said for the fovea: 0.65–0.78: **wrong (0.52).** **Pursuing a template is what hurts**, of the window or of the
  fovea: a template learned of whatever is in the middle of the gaze drifts onto the ground, while pursuing what
  moves stays on a talking face, which is the thing that moves. As a hold only it changes nothing.
- So the survey's first mechanism, as built here, does not help this eye; what it lacks is not a memory of what it
  is on but a sense of what is a thing against its ground. A template is only as good as its target, and this eye
  has no target. Not adopted; the switches stay off. The survey's sixth (a learned kind of thing worth staying on,
  taught by the ear's synchrony and the eye's own stays) is where that lives, and a still talker's face is where the
  eye's motion anchor fails.

**13:14, a small correction the survey found (its second, last clause), said before:** the hold is taken from the
grid place the eye last jumped to, though pursuit may have carried the eye most of the way to another; now from
the place nearest to where the eye is (`HOLD_HERE=1`). **What I say:** small: the window's middle on the face
0.68–0.72, jumps within 0.1 of 0.84.
**Added 13:17:** the window's middle on the face 0.68, jumps 0.78, the face in the window 0.81: **as said, small:
no change.** (Stays with the face read 0.91–1.15 s across runs of the same eye on the same clips: the eye's cortex
answers beside the clock in its own thread, so runs differ a little; the middle on the face does not move.) Kept
behind its switch, off.

### 2026-11-29 14:04 — What is worth looking at, learned from what changes with the voice (said before)

The tracking survey's sixth, in its simplest form, offline first (`experiments/sync_prior_lab.py`): in sixty videos
of people speaking that are *not* the exam's, five moments a second, each of the eye's nine places' look (its
first-layer code over the window) is tied by Hebb's rule to how much that place changes in step with the sound
over the surrounding second, against the frame's other places. No detector, nothing named; a priority over
looks, not positions (the 11:46 lesson: motion alone learned a position). Read on the exam's thirty clips: of the
place each way picks, is its middle on the face; beside it the middle place, chance, the most changed place, the
most contrasting place, and a control learned with another video's sound.
**What I say:** the learned priority's pick has its middle on the face **0.50–0.62** (the middle place about 0.49;
the most changed 0.40–0.55; contrast 0.25–0.40), the control near the middle place or under. If the learned pick
is no better than the middle place, synchrony at this size teaches the eye no look worth staying on, as the 23:56
probe suggested for patches.

**Added 14:12, the synchrony-taught priority** (2,865 moments of the exam's thirty clips; of the place each way picks,
its middle on the face / its window holding the face's centre):

| | middle on the face | window holds the face |
|---|---|---|
| **learned from synchrony with the voice** | **0.51** | 0.62 |
| learned with another video's sound (control) | 0.03 | 0.16 |
| the middle place | 0.49 | 0.83 |
| the place most changed | 0.53 | 0.68 |
| the place that stands out most (contrast) | 0.17 | 0.37 |
| a place at chance | 0.22 | 0.40 |

- Said 0.50–0.62: at the low edge. **What synchrony teaches is real**: the same rule with the wrong video's sound
  learns a look that points *away* from faces (0.03, under chance), the true sound one that points at them (0.51).
  It is a look and not a position: it was learned on other videos and other framings.
- **And it is no better than what the eye already has** on talking heads: the place most changed (0.53), and the
  middle (0.49). On these clips the face is the thing that moves and is in the middle; synchrony would earn its
  keep where those two fail (a still listener, a busy room, a face off centre), which this exam does not hold.
- Kept as a measured mechanism, not put in the eye: it costs a cortex pass per frame and on this exam adds
  nothing over motion. The exam needs clips where the face is not the obvious thing; Kris's own camera is the
  first such clip and waits on his word.

### 2026-11-29 14:13 — Two faces, one voice (said before)

The exam where synchrony is the only way (`experiments/two_faces_lab.py`): the middle halves of two of the exam's
clips side by side, the sound of only one. Both faces move; one moves with the sound. People and infants look to
the face that goes with the voice (intermodal matching; Dodd 1979, Kuhl and Meltzoff 1982, Lewkowicz 2010). Which
half does each way pick, over half a second, one second, two: the half that changed more (motion), the half whose
change goes most with the sound's loudness (synchrony, a Hebbian link's content), and synchrony with the other
clip's sound (the control).
**What I say:** motion 0.50 ± 0.03 (it cannot know); synchrony over one second **0.60–0.70**, rising with the
span (two seconds 0.65–0.80); the control at or under 0.5 (it should pick the *other* face as often as synchrony
picks the right one: 0.30–0.40). If synchrony over a second is under 0.58, a whole-half change signal is too
coarse at the page's size (as the 23:56 probe found for patches), and the eye would need the mouth, not the face.

**Added 14:19, two faces, one voice:** synchrony picks the speaking face **0.57 / 0.61 / 0.64** over half a second /
one / two; motion 0.49; the control (the other clip's sound) 0.43 / 0.38 / 0.34, the mirror of synchrony, as it
must be. Said 0.60–0.70 for a second (**right, at the low edge**), 0.65–0.80 for two (0.64, just under), motion and
control right. **So a whole face's change, at the page's size, does carry which face is speaking**, weakly; a
second is enough for most of it.
**Built, behind a switch** (`sync_drive`, organic/stream.py `_sync_update`): each new frame, each of the nine
places' change and the sound's loudness since the frame before; a running correlation of the two per place over
`sync_tau` (1 s); its positive part draws the eye beside what stands out and what moves (and so also holds it,
through the hold). Biology: the colliculus's multisensory cells, strongest for sight and sound together in time
(Stein and Meredith 1993); infants look to the face that moves with the voice. The 1 s from the lab; the weight
(1, then 3) mine. And the exam's two-faces mode (`TWO=1`): the middle halves of two clips of the written list side
by side, the first's sound, the speaking face left and right in turn.
**What I say** (thirty pairs, the page's rate, the hold): without synchrony the window's middle on the speaking
face and on the silent one about equal (each 0.25–0.35); with `SYNC=1` the speaking face **0.05–0.15 above** the
silent one, the eye in the speaking face's half 0.55–0.65; `SYNC=3` more (0.60–0.70) unless the noisy draw makes
the eye wander (jumps up by more than half). On the one-face exam `SYNC=1` changes little (0.66–0.72).

**Added 14:36, the eye's draw from synchrony on two faces** (thirty pairs, the page's rate, the hold):

| | middle on the speaking face | on the silent face | in the speaking face's half | jumps a second |
|---|---|---|---|---|
| no synchrony | 0.28 | 0.26 | 0.50 | 0.89 |
| `SYNC=1` | 0.29 | 0.24 | 0.52 | 1.03 |
| `SYNC=3` | 0.27 | 0.24 | 0.52 | 0.98 |
| one face, `SYNC=1` | 0.65 (0.68 without) | | | 0.98 (0.84) |

- Said: the speaking face 0.05–0.15 above the silent one and the half 0.55–0.65: **wrong** (0.03–0.05 above; the
  half 0.52); `SYNC=3` no more than 1; on one face a little worse (0.65 against 0.68) and jumpier.
- **The draw itself is right; the eye does not use it.** Read alone on the same clips (out/tmp/sync_diag.py), the
  speaking face's column draws more than the silent one's in 0.67 of frames (τ 1 s; 0.72 at 2 or 4 s), by 0.10
  on a scale where motion and contrast each reach 1. Tripling it changed nothing, so it is not the weight. Next,
  where the eye's time goes (the column of each face, or straddling both), with no synchrony and with a draw ten
  times as strong, as a diagnosis only.

**Added 14:54, where the synchrony goes.** On the thirty pairs with a draw ten times as strong (a diagnosis):
saccades land on the speaking face's column 0.41, the middle 0.27, the silent face's 0.33 (the draw's gap inside
the eye 0.074, the bare rule's: the draw is computed right; checked on one pair, 0.221 in both); **but the eye's
time is 0.34 / 0.36 / 0.30**: after landing, pursuit carries it into the middle, straddling both faces. Pursuit
goes to the centre of all the motion in the window *and a quarter of its side around it*, and the margin holds the
other face's motion. So the eye chooses the speaker and then slides off it; a tracker without a target (the survey's
second: pursuit must follow the target, not any motion).
**Mend, behind a switch** (`pursuit_fovea`): pursuit driven by the motion near the middle of the gaze, weighed by a
Gaussian about the window's middle (σ a quarter of the side), as pursuit in the animal follows the slip on and near
the fovea and the selected one of two moving things (Lisberger and Westbrook 1985; Recanzone and Wurtz 1999). σ mine.
**What I say:** on two faces with `SYNC=1`, straddling 0.36 → 0.20–0.28, the speaking face's column 0.38–0.45
against the silent's 0.30–0.35, the middle on the speaking face 0.05–0.10 above the silent one; without synchrony
the two faces still about equal. On one face, the middle on the face 0.68 → 0.68–0.75.

**Added 15:07, pursuit by the fovea** (thirty pairs / clips; columns: the speaking face's, straddling, the silent's):

| | columns | middle on speaking / silent | one face: middle on the face |
|---|---|---|---|
| the hold (pursuit by all motion in the window and a margin) | 0.34 / 0.33 / 0.33 | 0.28 / 0.26 | 0.68 |
| + synchrony | 0.34 / 0.36 / 0.30 | 0.29 / 0.24 | 0.65 |
| pursuit by the fovea | 0.39 / 0.22 / 0.39 | 0.30 / 0.30 | 0.64 |
| pursuit by the fovea + synchrony | **0.41 / 0.24 / 0.35** | 0.30 / 0.27 | 0.62 |

- Said: straddling 0.20–0.28 (**right**, 0.22–0.24), the speaking face's column 0.38–0.45 against 0.30–0.35 (**right**,
  0.41 against 0.35), the middle on the speaker 0.05–0.10 above the silent (0.03, **under**), one face 0.68–0.75
  (**wrong**, 0.64).
- Pursuit by the fovea does what it was for (the eye no longer slides into the middle) and costs the one face
  four points: by the fovea, pursuit follows what is in the middle of the gaze, and on one face that is often a
  cheek or a collar; the wider field found the face's motion as a whole. The speaker's share of the two faces'
  time is 0.54 (0.41 of 0.76); infants matching a voice to one of two faces give the matching one about 0.6–0.7 of
  their looking (Kuhl and Meltzoff 1982; Patterson and Werker 1999; figures as I remember them, unchecked).
- **What still keeps the eye from staying with the speaker: inhibition of return.** The place just left is shut
  fully and opens over a second, so after a stay on the speaker the eye is pushed to the other face and kept from
  coming back. In free viewing returns are common (about 2.7 times chance; the survey's fourth). **Built** (`IOR`,
  how fully the place left is shut; 1 as always). **What I say**, at 0.3, with synchrony: the speaking face's column
  0.45–0.55 against the silent's 0.25–0.32 with the fovea (0.40–0.48 against 0.28–0.33 without), the middle on the
  speaker 0.05–0.10 above the silent; without synchrony the faces about equal; one face 0.66–0.72, jumps about
  the same.

**Added 15:24, inhibition of return weakened (0.3):** two faces with synchrony and the fovea 0.39 / 0.25 / 0.36 (0.41 /
0.24 / 0.35 at full strength); without the fovea 0.34 / 0.35 / 0.31; without synchrony 0.39 / 0.22 / 0.39; one face
0.62 with the fovea, 0.66 without. Said: the speaker's column 0.45–0.55: **wrong, no change.** It was not the
inhibition that kept the eye from the speaker.
- **Where the afternoon leaves the eye on two faces:** the speaker gets 0.52–0.54 of the faces' time with synchrony
  (0.50 without), the saccades 0.54 of the landings on faces; the draw tells the speaker in 0.67–0.72 of frames by a
  margin small beside what motion and contrast give, and nothing in the eye adds it up over time. A person's
  preference comes from *seconds* of agreement; this eye weighs each moment afresh. Two ways that are biology's
  and not yet tried: a draw that accumulates (the colliculus's build-up activity over hundreds of milliseconds), or
  synchrony that is *learned into* a look (14:12: a learned face-pointing look, but on one face no better than
  motion). Not adopted: synchrony, pursuit by the fovea and the weaker inhibition stay behind their switches, off;
  on one face none beats the hold alone (0.68), and a two-face page is not what Kris uses.

### 2026-11-29 15:25 — A priority map with memory (said before)

The eye weighs each moment afresh: a talking face loses its draw in every pause, and the voice's agreement is not
added up. **Built, behind a switch** (`prio_tau`): each place's draw is the leaky integral of what drew it over the
last `prio_tau` seconds; the race and the hold run on that held map. Biology: the colliculus's build-up cells and the
priority maps of LIP and FEF, which hold and accumulate (Munoz and Wurtz 1995; Bisley and Goldberg 2010). The time
constants (0.5 s and 1.5 s) mine.
**What I say:** one face, the window's middle on the face 0.68 → **0.70–0.76** at 1.5 s (0.69–0.72 at 0.5 s), a stay
with the face 1.15 → 1.4–2.0 s, jumps down by 0.1–0.3 a second. Two faces with synchrony at 1.5 s: the speaker's
column **0.40–0.48** against the silent's 0.28–0.33 (its share of the faces' time 0.54 → 0.58–0.63). If one face
falls under 0.66, a held map keeps the eye on what it has *left* (the inhibition no longer cuts the draw at once)
and the jumps go back and forth.

**Added 15:38, the held priority map: worse.** One face, the window's middle on the face 0.65 at 1.5 s, 0.64 at 0.5 s
(0.68 without); jumps 1.10–1.12 a second (0.84); a stay with the face 0.75–0.85 s (1.15). Two faces with synchrony
0.34 / 0.35 / 0.31, without 0.32 / 0.35 / 0.32: nothing. Said 0.70–0.76 and longer stays: **wrong**, and the way I
named in case: a held map keeps the draw of the place just left (the inhibition cuts its input, not its memory),
so the race sends the eye back and forth. A held map would need a held inhibition with it; that is one more knob on
a mechanism that has not earned the first. Not adopted; the switch stays off.
- The afternoon's count on the eye: a template (pursued or holding), the hold where the eye is, a look learned from
  synchrony, a draw from synchrony, pursuit by the fovea, a weaker inhibition of return, a held priority map. **None
  beats the hold alone on one face (0.68).** Synchrony is real (it points at faces against its control; it picks
  the speaker of two in 0.61–0.72 of moments) and small in what the eye does with it (0.52–0.54 of face time). The
  exam that would show what the page lacks for Kris is a recording of his own camera, which waits on his word.

### 2026-11-29 15:40 — A correction: the voice IS in the code (the 12:06–12:38 check was uninformative)

At 12:38 I wrote that when a stranger's nearest clip is the wrong word it is almost never the same speaker (0.00–
0.03), and read it as "the code does not carry the voice; what confuses strangers is words that sound alike". I
put that in the report to Kris and in memoize. **The check could not show it.** Of the 600 test clips only 22% have
any clip of another word by the same speaker, and if the speaker did not matter the same speaker would be 0.05% of
wrong neighbours; 0.00 is what chance gives too, and 0.03 (graded units, log front) is sixty times chance.
**Done properly** (`experiments/voice_rank_check.py`): for each clip with another word by the same speaker, where
that clip ranks among all clips of other words (0 the nearest; 0.5 if the voice were not in the code):

| | mean rank | among the nearest tenth (chance 0.10) |
|---|---|---|
| the cochlea's pattern | 0.42 | 0.23 |
| the best front end (level, smoothing) | 0.45 | 0.18 |
| graded frame units on it | 0.38 | 0.27 |

- **The voice is in the code**, modestly: a speaker's other word is twice as likely as chance to be among a clip's
  nearest tenth. The best front end holds the least of it, which is part of why it is the best; graded units
  bring more of it back.
- What stands: removing the directions in which talkers differ hurts (measured, 0.76 → 0.70 … 0.30). The reason
  is not that the voice is absent; it is that those directions carry the word too, so taking them out takes the
  word with them. The 12:38 reading ("words that sound alike, not voices") is withdrawn; both are there.
- The lesson for checks: a rate is only evidence beside the rate chance gives on the same sample.

**15:44, said before: talker-relative normalisation before the units** (the voices survey's first, part iii, which
the corrected check makes worth trying again): each frame less its talker's mean frame, taken from 1–6 of that
talker's *other* words, in place of one mean for everyone; the units learned the same way on the pool. Read for
graded units and for one winner a frame. **What I say:** the same word 0.62 → **0.64–0.70** for graded units, one
winner a frame 0.52 → 0.56–0.65; the same speaker's other word's rank 0.38 → 0.42–0.48 (less voice). If the units'
same word does not rise, the voice in the code is not what stands between strangers' words at the units.
**Added 15:42:** graded units 0.62 → **0.61**, one winner a frame 0.52 → **0.53**; the same speaker's other word's rank
0.378 → 0.358 (graded), 0.441 → 0.416 (one winner): **wrong on every count**: no gain, and a little more of the
voice, not less (what is left of a talker after his average spectrum is taken off is how he moves through a word,
and that the units keep). With the front end's version (12:06: 0.75 → 0.75) the survey's first mechanism is now
tried at both places it named; it gives nothing here, and by the survey's own reading the voice in the code is not
what stands between strangers' words. What does stand between them is still the one I keep finding: what a word
was met with.

### 2026-11-29 16:33 — Localized Narratives, read before asking again (a correction to two reports)

Read on the project's page (google.github.io/localized-narratives; nothing downloaded): **the CC BY 4.0 licence
covers "the annotations"; the page states no licence for the voice recordings.** I wrote "CC BY 4.0" to Kris twice
today as if it covered the audio; it does not say so. What it holds for COCO: 142,845 narratives (train 134,272, val
8,573; 5k images narrated five times); each record has the written caption, `timed_caption` (a word or a few words
with start and end times in the recording; the page does not say how they were aligned to the audio), the mouse
`traces` (points with times: where the speaker pointed while speaking), and one OGG per narrative fetched by its own
path (no bulk audio download). What it would give the brain is not single words but speech *with pointing*: at
each word, where in the photograph the speaker's hand was, which is joint attention, a well-established predictor
of what infants learn from what they hear. Whether the audio may be used at all is the first question, and it is
Kris's (and perhaps the authors'); until then nothing is fetched.

### 2026-11-29 16:34 — Sleep that hands the fast link to the slow one (said before)

The fast link keeps a name for minutes and nothing hands it on (draft 15: "a memory of minutes"; after 300 captions
of other speech, three namings are found 0.66 of the time with the fast link, 0.61 with the slow link alone).
**Built** (`consolidate`, organic/stream.py; `SLEEP=n` in teach_exam.py): each unit's fast link carries a tag, how
much it was written since the last sleep; in sleep, each tagged unit's fast moment is replayed `n` times into its
slow link (as if lived again with the tag's weight), and the tags clear. Biology: replay of recent experience in
sleep and slow cortical uptake (Wilson and McNaughton 1994; complementary learning systems), what is replayed
being what recent use tagged (synaptic tagging and capture, Frey and Morris 1997). The number of replays mine.
The exam: the same as at 07:26 (500 captions lived first, three namings of six words by five teachers, then 300
more captions of other speech), with one sleep between the namings and the 300.
**What I say:** with 10 replays, the teacher's word after the 300 captions **0.72–0.85** (from 0.66 with the fast
link, 0.61 slow alone); with 30 replays 0.78–0.90; strangers saying the word after the namings as before (0.25)
or a little up. If 10 replays give under 0.70, a unit's slow link has lived too long for one night of replay to move
it, and the slow system needs a measure of how new a thing is (the survey's reserve of young units).

**Added 16:48, sleep:** the teacher's word after 300 captions of other speech **0.86** with 10 replays, **0.89** with 30
(0.66 with the fast link and no sleep, 0.61 slow alone); strangers saying the word after the namings **0.41 / 0.38**
(0.25). Said 0.72–0.85 and 0.78–0.90: right (10 just above); strangers "as before or a little up": **wrong, much up.**
One draw of teachers (seed 7), so not a claim yet. Two things to know before it is: (1) the same on two more draws
of teachers and photographs, with their no-sleep controls; (2) **what sleep costs**: in a life, everything heard
since the last sleep is tagged, not only namings; replayed ten times, the last stretch of life outweighs the rest.
Tried as a second sleep after the 300 captions (they are replayed too). **What I say:** on the two new draws, sleep
0.80–0.90 against no sleep 0.60–0.72; with the second sleep the teacher's word **0.70–0.82** (the 300 captions'
moments, replayed, overwrite part of what the first sleep gave). If it falls under 0.66, replay of whatever was
heard is interference, and what is tagged must be what mattered (a word met with its thing in view), not all use.

**Added 17:12, sleep on three draws, and its cost** (three namings of six words by five teachers, then 300 captions of
other speech; the teacher's own word, never heard / strangers saying it):

| draw of teachers | no sleep (fast link) | **one sleep, 10 replays** |
|---|---|---|
| 7 | 0.66 / 0.25 | **0.86** / 0.41 |
| 8 | 0.57 / 0.21 | **0.89** / 0.34 |
| 9 | 0.76 / 0.24 | **0.97** / 0.37 |
| mean | 0.66 / 0.23 | **0.91 / 0.37** |
| draw 7, a second sleep after the 300 captions | | 0.70 / 0.22 |

- Said for the new draws: sleep 0.80–0.90 against 0.60–0.72: right for 8, over for 9 (both arms higher on that
  draw). **On three draws, one sleep between naming and the rest of life keeps what was named (0.91 against 0.66)
  and carries it to strangers' voices (0.37 against 0.23).**
- **And the cost is as said:** a second sleep that replays the 300 captions too takes the teacher's word to 0.70
  and strangers to 0.22, nearly back to no sleep (said 0.70–0.82: the low edge). Replaying *whatever* was heard
  since the last sleep favours the last stretch of life over everything, the naming included. So sleep as built
  helps only when what is tagged is what mattered. What decides that in the animal (novelty, reward, repetition,
  how weakly a thing was learned) is the next question, and a survey is the next step, before any rule of mine.
- Not on the page: the page's sleep stops the clock; giving it replay waits on what is tagged, and on Kris.

### 2026-11-29 17:35 — What sleep should replay: the replay survey, and tags by surprise (said before)

`docs/RESEARCH_REPLAY.md` (an agent's; sources and what was read in full listed). **No brain is known to replay
everything since the last sleep evenly.** What is replayed: what was novel (a familiar experience hardly at all;
reactivation after a novel one lasts hours), what was little learned (in people, cueing in sleep helps the poorly
remembered and not the near-perfect), what was already replayed in waking pauses, a change in reward; and a night
replays each trace with a small chance (the 1995 model: about 1.5 reinstatements of a fresh item against 50 old
ones a day). Tags last about an hour to three. Its first advice: tags by surprise, under a fixed budget, with two
controls (the same budget shared evenly; a tag by recency only).
**Built** (`tag_mode`, `consolidate(budget=)`): "surprise" tags a unit by how far the moment is from what its slow
link expects (one less their cosine); "surprise_freq" divides that by the square root of how long the unit has
sounded in its life. How much a sleep replays is set by how much was lived since the last one (10 replays of it),
shared out by the tags; `BUDGET=1` makes every sleep replay as much as the first (a sleep of fixed length). The
square root mine.
**The case** is the one that failed at 17:12: namings, a sleep, 300 captions, a second sleep, then the exam (draw 7:
0.70 with tags of all use; 0.86 with the first sleep alone; 0.66 with none).
**What I say:** the budget shared evenly (the control) 0.75–0.82; surprise without budget 0.72–0.80; **surprise with
the budget 0.80–0.88; surprise over familiarity with the budget 0.82–0.90**, without it 0.75–0.85; the first sleep
alone with surprise tags 0.84–0.90. If the even budget does as well as surprise, the loss at 17:12 was the amount of
replay, not what was replayed.

**Added 18:04, what sleep replays** (draw 7; namings, a sleep, 300 captions, a second sleep; the teacher's word /
strangers):

| the second sleep | budget: as much as the first sleep (716) | no budget: 10 × what was lived (117,899) |
|---|---|---|
| tags of all use | **0.88** / 0.38 | 0.70 / 0.22 (17:12) |
| tags by surprise | 0.89 / 0.38 | 0.66 / 0.22 |
| tags by surprise over familiarity | 0.89 / 0.38 | 0.72 / 0.23 |
| (no second sleep, surprise tags) | 0.89 / 0.38 | |

- Said: the even budget 0.75–0.82 (**wrong: 0.88**), surprise with budget 0.80–0.88 (0.89), over familiarity 0.82–0.90
  (right), surprise without budget 0.72–0.80 (**0.66, wrong**), the first sleep alone 0.84–0.90 (right).
- **By the survey's own control, the loss at 17:12 was the amount of replay, not what was replayed.** A sleep of fixed
  length (here as long as the first) spread over the 300 captions' 2,981 units gives each almost nothing, and the
  name survives; ten replays of everything lived since the last sleep rewrites the slow links with the last stretch.
  It is what the survey's numbers say of the animal: a night replays each trace with a small chance.
- **Surprise does not tell a naming from a caption here**: its tags are 0.88 of the plain ones for both (63/72 for the
  namings, 10,357/11,790 for the captions); over familiarity, the namings 0.21 and the captions 0.16. So selection
  has not been tested by this case: the namings were alone in the first sleep. The case where it must work is one
  sleep after namings *and* 300 captions (a person names a thing and talks on before the brain rests), with a fixed
  budget. **Next, said before:** that case, with tags of all use, by surprise over familiarity, and by **agreement**
  (the survey's second: what was already reactivated awake is replayed in sleep; here, a unit is tagged by how far the
  moment agrees with what its fast link already held, so a pairing that comes again is tagged and a one-off is
  not). With a budget of 716: all **0.66–0.72**, surprise over familiarity 0.67–0.74, **agreement 0.72–0.85**.

**Added 18:22, one sleep after namings and 300 captions** (budget 716): the teacher's word **0.62** with tags of all use,
by surprise over familiarity, and by agreement alike (no sleep 0.66). Said 0.66–0.72, 0.67–0.74, 0.72–0.85: **all
wrong.** No tag can save what is no longer there: by the time of that sleep, each unit's fast link holds the last
caption it sounded in, not the naming; the naming's moment was overwritten before it could be replayed. So the
sleep must come before the fast link is written over, which is what biology says of rest: memory gains from quiet
rest right after learning, before other things are learned (awake rest consolidation, an established finding the
replay survey points to). On the page that is every pause after the person names something.
**Next, said before: rests in a life.** The later life with a rest after every 10 captions (each replaying with the
fixed budget, 716, shared by all use since the last rest), a rest right after the namings, and a reading measure of
what the brain knew before (150 of its own childhood's captions, the rank of each one's photograph among the 8,927;
before the namings and at the end). Against no rests (0.66; reading as it is), and against rests without a budget
(10 × what was lived). **What I say:** with the budget, the teacher's word **0.75–0.85** and reading unchanged (within
0.01 of rank); without the budget, the word 0.60–0.70 and reading **worse** (the last 300 captions outweigh the
childhood's).

**Added 18:40, rests in a life** (draw 7; a rest right after the namings and one after every 10 later captions; all
three with the reading measure, so comparable among themselves):

| | the teacher's word / strangers | reading its childhood's captions: photo's rank (0 best, chance 0.5) / among first 50 |
|---|---|---|
| before the namings | 0.12 / — | 0.178 / 0.12 |
| no rests | 0.58 / 0.24 | 0.114 / 0.13 |
| **rests, fixed budget (716 each)** | **0.88 / 0.38** | 0.147 / 0.09 |
| rests, 10 × what was lived | 0.78 / 0.32 | 0.229 / 0.05 |

- Said: with the budget 0.75–0.85 (0.88, over) and reading unchanged (**wrong**: rank 0.147 against no rests' 0.114);
  without the budget 0.60–0.70 (**wrong**, 0.78) and reading worse (right, 0.229).
- **Rests with a fixed budget keep a name through a life (0.88 against 0.58) and cost some of what the brain knew**
  (its own captions' photographs found less well than with no rests, though still better than before the 300
  captions). Without the budget the cost is large and the name is kept less. Replay that is only of the recent
  favours the recent; in the animal, consolidation interleaves the old with the new (the survey's fourth), and this
  replay has nothing old in it.
- The no-rest arm reads 0.58 here and 0.66 at 16:48 on the same draw: the reading pass itself (150 captions heard
  through the ear, whose units keep learning) shifts the brain a little. Comparisons are within this table.
- **Next, said before: the trade-off,** rests less often (every 50 captions, budget 716) and the same rests with a
  smaller budget (every 10, budget 240). **What I say:** every 50: the word 0.82–0.90, reading 0.115–0.130; budget 240:
  the word 0.70–0.82, reading 0.115–0.130.

**Added 18:51, the trade-off** (draw 7, with the reading measure; no rests: the word 0.58, reading 0.114 / 0.13):

| rests | the word / strangers | reading: rank / among first 50 | replay of the later life, against what it lived |
|---|---|---|---|
| every 10, budget 716 | 0.88 / 0.38 | 0.147 / 0.09 | 1.8 × |
| **every 50, budget 716** | **0.88 / 0.40** | **0.120 / 0.12** | 0.36 × |
| every 10, budget 240 | 0.84 / 0.35 | 0.124 / 0.12 | 0.6 × |
| every 10, 10 × what was lived | 0.78 / 0.32 | 0.229 / 0.05 | 10 × |

- Said: every 50, the word 0.82–0.90 and reading 0.115–0.130 (**right, both**); budget 240, 0.70–0.82 (0.84, over) and
  reading 0.115–0.130 (right).
- **What sets the cost is how much of the recent life is replayed against how much was lived**: at a third to a half
  of it, reading is within 0.01 of no rests, and the name is still kept (0.84–0.88 against 0.58). The naming's own
  rest is what keeps the name; the later rests only need to be small. In the animal's numbers a fresh item gets
  about 1.5 reinstatements a day against 50 for old ones: replay of the new is a small share of a night.
- One draw. **Next: draws 8 and 9** for no rests and rests every 50 with budget 716, said before: the word 0.80–0.95
  against 0.55–0.75, reading within 0.015 of no rests on both.

**Added 22:04, rests on three draws** (rests every 50 captions, budget 716, a rest right after the namings; with reading):

| draw | no rests: word / strangers / reading rank | **rests: word / strangers / reading rank** |
|---|---|---|
| 7 | 0.58 / 0.24 / 0.114 | **0.88 / 0.40 / 0.120** |
| 8 | 0.52 / 0.22 / 0.115 | **0.87 / 0.32 / 0.125** |
| 9 | 0.73 / 0.23 / 0.114 | **0.97 / 0.38 / 0.123** |
| mean | 0.61 / 0.23 / 0.114 | **0.91 / 0.37 / 0.123** |

- Said: 0.80–0.95 against 0.55–0.75, reading within 0.015: **right on every draw.** **Rests that replay what was just
  learned, with a fixed small budget, keep a name through a life (0.91 against 0.61, three draws) and carry it to
  strangers' voices (0.37 against 0.23), at a cost to what the brain knew of 0.009 in rank** (its childhood's captions'
  photographs, against 0.5 for chance). The first organic mechanism of the day that does what it was built for on
  three draws. The budget (716 a rest, about ninety seconds of speech's worth) and the rest's spacing are mine.

### 2026-11-29 22:22 — The data for the most trained brain (decision 35), being prepared

- **Localized Narratives**: the five COCO annotation files fetched (142,845 narratives by **108 voices**, 951 hours of
  timed speech, each word with its time and the speaker's mouse trace); the audio, one OGG per narrative, fetching
  politely in `organic-fetch-ln-audio` (12 at once, a 60 GB disk floor; about a day at two a second;
  experiments/world/fetch_ln_audio.py).
- **Single words cut from SpokenCOCO** (`organic-cut-words`, experiments/world/cut_words.py): SpokenCOCO is already on
  disk whole (617,222 spoken captions by **2,352 voices**, 741 hours; the hosted brain was raised on 1.4% of it, one
  voice). For 64 words of things COCO shows ("pizza" is said by 1,450 voices), one caption per speaker, up to 600
  raising speakers and 60 strangers a word (a tenth of all speakers, 235, kept apart for exams), each aligned to its
  transcript by torchaudio's MMS forced aligner (a CTC model, used only to find where the word is; the brain never
  sees text from it) and the word cut with 40 ms either side: 41,629 words from 38,965 captions, each with the
  photograph its caption describes. About four hours.
- A word cut from a sentence is not a word said alone (its edges run into its neighbours, its pitch is a
  sentence's); whether it teaches as Speech Commands' words did on the bench is the first thing to examine,
  before any brain is raised on it.

**Added 23:09, the data, running.** (1) **Single words from SpokenCOCO**: the cutter first hung (a pool forked after
torch had started its threads), then was killed twice for memory (the whole corpus listed in memory; a pool reading the
archive ahead without bound; three aligners loading at once, each holding its weights twice); mended (the corpus read
as a stream, batches of 48, workers spawned and loading one at a time); now about 1.4 words a second, so about eight
hours for the 41,629. (2) **Localized Narratives' audio**: 15,600 of 142,845 in the first half hour, about five hours
in all. (3) **Captioned YouTube, stage 1** (experiments/world/fetch_youtube.py, `organic-fetch-youtube`): videos that
show a thing and say its name (first words, object names, animals, food, vehicles; twenty searches of twelve), 360p,
English subtitles (automatic ones time each word), one at a time with pauses; later stages listed, fetched only when
asked. (4) The bench takes cut words now (`DIET_SRC=cut`, `CUT_EXAM=pizza,...` in experiments/word_lab.py): the first
reading, when the cutter is done, is whether a cut word teaches as a word said alone does.

### 2026-11-29 23:57 — Do words cut from sentences teach as words said alone do? (said before)

The bench of 00:38 (`word_lab.py`: one raising voice's 3,000 captions; the page exam's reading; seed 0), its diet
from two sources: Speech Commands' words said alone (as at 00:38) and words cut out of SpokenCOCO captions by other
raising speakers (`DIET_SRC=cut`; about 65 voices a word so far, the cutter still running). Examined on both kinds
of strangers: Speech Commands' (said alone) and SpokenCOCO's speakers kept apart (cut words, `CUT_EXAM`; about ten a
word so far, so per word only a hint). Words: dog, cat, bird, bed, tree; the cut diet also has pizza (Speech
Commands has none).
**What I say:** strangers' words said alone: Speech Commands' diet 0.65–0.72 (as at 00:38), the cut diet **0.45–0.65**
(a cut word's edges run into its neighbours; fewer voices). Strangers' cut words: Speech Commands' diet 0.25–0.40,
the cut diet **0.45–0.70** (like with like). Pizza by strangers: without it in the diet near chance, with it
**0.50–0.80**.

**Added 00:30, cut words on the bench** (one draw each; the first try crashed after its first half, a loop variable of
mine shadowing the cache's key, and its rerun drew a different life because the pool had grown; both halves given):

| | diet of words said alone (Speech Commands, 5 words) | **diet of words cut from captions (5 + pizza)** |
|---|---|---|
| strangers' words said alone, the 5 words (first try / rerun) | 0.64 / 0.58 | 0.65 / 0.58 |
| strangers' cut words, the 5 words (rerun; 5–13 a word) | 0.50 | **0.79** |
| strangers' "pizza", cut (11–12) | 0.17 (chance 0.12; not in that diet) | **0.91** |
| captions, the raising voice / voices never heard | 0.48 / 0.37 | 0.44 / 0.32 |

- Said: words said alone with the cut diet 0.45–0.65 (right), with Speech Commands 0.65–0.72 (0.58–0.64: under on the
  rerun); strangers' cut words 0.45–0.70 with the cut diet (**0.79, over**) and 0.25–0.40 with Speech Commands' (0.50,
  over); pizza 0.50–0.80 (**0.91, over**).
- **A word cut out of a sentence teaches as well as a word said alone, on strangers who say it alone; and it teaches
  far better for strangers whose word was in a sentence, which is how people speak.** Pizza, said by strangers the
  brain never heard, finds pizza 91% of the time (eleven clips). The per-word numbers move by up to 0.3 between two
  draws of the same bench: the claim waits for the cutter to finish (60 strangers a word) and three seeds.
- So the most trained brain's first stage can be cut words: every thing COCO shows, hundreds of voices each.

### 2026-11-30 00:38 — The curriculum childhood, built and smoke-tested

`READER=many` in experiments/live_childhood.py (LIVE.md decision 35): every SpokenCOCO speaker but the 235 kept apart
as strangers (the same as the cutter's); first the words cut from the raising speakers' captions, each heard alone
with its caption's photograph (`WORDS_FIRST`; its letters typed as it is said, as captions' letters are); then
`CAPTIONS` captions in turns of `BLOCK` a voice, no photograph twice; among them the diet, one caption in
`DIET_EVERY` whose photograph holds a cut word followed by that word said alone by another raising voice, the
photograph still in view. Read at each level on photographs never seen, in raising voices and strangers' voices.
A tiny life (40 words, 40 captions) ran through to its levels. The corpus is held with only the fields used (344 MB
for 592,187 captions). The eye's codes of every COCO train2017 photograph are being worked out once
(`organic-eye-codes`, experiments/world/eye_codes.py, about an hour; 0.034 s each outside a life) and the childhood
reads them from there. **The first raising waits for the cutter** (about 07:00): the words of 36,000 or so raising
speakers' captions, then 20,000 captions of about a thousand voices: about thirteen hours of life.

### 2026-11-30 01:14 — What it would type: word forms, first reading (a small life)

**Built** (organic/word_forms.py; `FORMS=1` in the childhood): the brain's voice as typing (decision 35). A run of keys
between spaces becomes a form the second time it is met; each form keeps a trace for two seconds once typed to it,
and by Hebb's rule a link to what the eye holds and to which sound units sound; to type, the form whose own links
best match what is in mind (the sound units' trace, what the eye holds), each less its running mean. Grown by use,
the least used given up over a cap. No recogniser and no text for the sound: the link from sounds to a form is an
association like any other, learned from letters typed while a word is spoken (subtitles) or a thing is shown.
**A small life** (1,500 cut words, then 300 captions of many voices; 332 forms, 64 of them the cut words): a
stranger's cut word heard (300, speakers never heard) chooses the word itself **0.13** first (chance among the
forms about 0.003, among the 64 words 0.02); a photograph never seen chooses a word of its caption 0.02–0.03 (the
eye, as before, hardly tells things apart). What it typed most: "brown", "enjoying", "stuffed", "watching": forms
met a few times in captions, whose links are a few moments and noisy, won too often. Read again
(out/tmp/forms_variants.py): only forms used above four times the median, 0.23 first and 0.37 among five; a form's
match weighed by how ripe it is (1 − exp(−use / 4 × the median use)), 0.23 / 0.37–0.38. **Adopted, the ripeness** (a
scale that is the brain's own); the 4 is mine. A word form becomes strong by repetition; one met twice should not
outshout one met forty times.

### 2026-11-30 02:16 — The most trained brain so far: its childhood, said before

`organic-childhood-many` (starts by itself when the cutter and the video-word extractor are done, about 06:00–07:00;
about fifteen hours; out/live_raised_many/): **first** every word cut from the raising speakers' captions (about
37,000, hundreds of voices a word) and the words of the stage-1 videos (the words said alone and the names of things
wherever said, each with its frame), mixed at chance, each heard alone with its photograph or frame while its letters
are typed; **then** 20,000 captions of about a thousand voices (twenty each in turn), one caption in ten whose
photograph holds a cut word followed by that word said alone by another voice. The candidate brain's parts: the
normalising front end, grown sound units, the single-stretch layer, and word forms (what it would type). The 235
strangers are never heard.
**What I say, at the end:**
- what it would type: a stranger's cut word heard chooses the word itself **0.35–0.55** (the small life of 1,500 words:
  0.23); a photograph never seen chooses a word of its caption 0.05–0.15;
- reading captions among 1,000 (R@10): raising voices 0.03–0.06, strangers 0.03–0.06 (many voices make the two alike;
  the hosted brain read its one reader at 0.054–0.076);
- the page exam afterwards: strangers' single words (Speech Commands) 0.35–0.60 (the hosted brain 0.18–0.28),
  strangers' cut words 0.55–0.80, "pizza" by strangers 0.60–0.90.
If what it types from a stranger's word is under 0.30, the word forms' links are drowned by the captions' (each form's
link is mostly sentences it was typed in), and the forms need what the diet gave the sight links: to be met alone.

### 2026-11-30 03:13 — The childhood started early, with a third of the cut words

The cutter was killed for memory at 02:50 and the childhood, waiting for the cutter's unit to stop, took that as its end:
it lives 12,556 cut words of the raising voices (about 200 voices a word, a third of the plan), all 32,604 video words
and the 20,000 captions. I keep it: it tells whether the curriculum works hours sooner, and voices a word are still many.
**The predictions of 02:16 stand as written**; with a third of the cut words I expect the strangers' numbers toward their
low ends (typed word 0.35–0.45, the page's cut words 0.55–0.65). A childhood on the whole cut set follows when the cutter
ends (restarted with two workers). The queue's wait was wrong (a failed unit is not active): the next waits for the
cutter's "done" line.

### 2026-11-30 03:19 — The typed voice, and what I say it will type

On the page the brain answers by keys (LIVE.md decision 35): when its turn comes it types the word form that what it
heard in the last seconds and what it sees bring up most. Built (organic/stream.py `type_voice`), examined by
experiments/typing_exam.py on the page's own path (the word through the ear at the clock's pace, then the room's quiet
until the turn). On the childhood's brain when it reaches 20,000 captions and at its end, **said before**:
- a stranger's cut word with nothing in view: the word typed is the word heard **0.30–0.50** (a little under the forms
  exam's, since by the turn the word has faded against what the ear's pause units add);
- with the word's photograph in view: **0.40–0.65** (the sight's link to the form adds the thing);
- the turn about 15–20 s after the word, from rest (the smoke: 17 s); with no turn within 60 s in under one trial in five.
If the word is right with the photograph but not without it, the forms are tied to what is seen more than to what is
heard, and the diet of words met alone has to reach the forms' sound links too.

### 2026-11-30 03:22 — The turn: a voice should bring the answer on, not only hold it down

The typed voice answers in the turns of the drive to call (decision 24: Choi, Takahashi and Ghazanfar's marmoset model,
a heard voice only inhibits). The drive alone, simulated (scratch: drive_sim.py, drive_r.py): in silence 2.6 calls a
minute (infants alone about 4); after a word, the first call **25 s** later (quartiles 16–32); with a parent talking
1.5 s in every 5 (twelve a minute), **no call at all in ten minutes**. Infants of 3 to 5 months answer within about a
second of the mother stopping (medians 0.3–0.9 s at 3 months, Hilbrink, Gattis and Levinson 2015; about 1 s across 26
studies, Nguyen et al. 2022) and a third of their sounds overlap hers; docs/RESEARCH_TURNS.md had said what is missing
(candidate 2: a voice "both holds the drive down now and raises it for the seconds after"). Added, behind a switch
(`voice_drive["R"]`): arousal raised by the heard voice, fading over 2 s (the marmosets' raised window, Grijseels et al.
2024), feeding the drive. Of gains 25–4,000 and fades 1–8 s, c = 500 with 2 s answers the talking parent in 0.84 s
(median) with 0.44 of its calls overlapping, 14 a minute with the parent, 3.0 alone (more than infants with a parent:
their rate hardly changes with infant-directed talk, Oller 2019, Iyer 2016; the gain that answers within a second is
also the one that calls too much: a trade I leave as found). Weaker gains answer at chance in the pause.
**On the typing exam** (20 strangers' cut words, the childhood's brain at about 4,500 captions, 365 forms; each word
after a random 3–30 s of quiet): the word typed is the word heard **0.20** either way (chance 0.06; 4 of 20); the turn
13.7 s after the word without arousal, **8.2 s** with it. A single word of half a second raises arousal little: the
answer comes within a second after talk, not after one word from silence.

### 2026-11-30 04:30 — A word known alone, inside a stranger's sentence

The curriculum gives single words first and sentences after. Infants recognise a familiar word inside a sentence
later than alone: from about 12 months (Journal of Child Language, "When do infants begin recognizing familiar words in
sentences?"); 12-month-olds taught words in isolation recognised them, taught them only sentence-final did not
(Keren-Portnoy et al. 2019); and a word known alone helps find the word next to it (Bortfeld et al. 2005, 6 months).
The typing exam has a second form for it (experiments/typing_exam.py SENTENCE=1): the stranger's whole caption that
the cut word was cut from, then the quiet until the turn. Scored strictly (the word typed is the cut word) and
leniently (it is any word of the sentence). **Said before**, with arousal on (the turn soon after the sentence, while
it is in mind):
- at level 20,000 (single words only so far): strict **0.05–0.15**, lenient **0.15–0.30**, well under the word alone;
- at the childhood's end (20,000 captions after): strict **0.15–0.30**, lenient **0.30–0.50**.
If the sentence is as good as the word alone already at 20,000, the sound units do not need the sentence's training to
find a word in it, and the diet of words alone matters less than I think. If it does not rise after the captions, the
captions are not teaching what the single words taught (each caption's photograph is linked to every word in it).

### 2026-11-30 04:47 — Typed: a word alone 0.34, the same word in a sentence 0.06; and "music" was never a word

The typing exam (100 strangers' cut words, the same 100 for every brain from now on) on the many-voice childhood's brain
at about 10,000 things heard (all single words so far; 636 forms), nothing in view:
- **the word alone**: typed back **0.35** with arousal, **0.34** without (chance about 0.02); the turn 6.8 s after the word
  with arousal, 13.7 s without; none missed in 60 s. Already in the range said for level 20,000 (0.30–0.50).
- **the same word inside the stranger's whole caption**: **0.06 / 0.05** (a word of the sentence at all: 0.07 / 0.06). Under
  the 04:30 range for the lenient score (0.15–0.30): a word known alone is hardly found inside a sentence yet, as in
  infants before about 12 months. With arousal the turn began while the sentence was still being said in 53 of 100
  (21 without): on the page it would type over a long sentence half the time (the drive's simulation: 0.44).
- **What it typed to sentences**: bicycle, motorcycle, refrigerator, laptop, laughter, airplane, music. Not the words in
  them. **A flaw of the data, found here**: the videos' automatic subtitles mark sounds as "[Music]", "[Applause]",
  "[Laughter]", "[Foreign]", and the word cutter took them for words said alone: 3,412 of the 10,115 "said alone" (music
  2,999). The brain was taught that music is called "music" (not wrong in itself, a sound named on a screen), but a third
  of its single words from video were not speech, and "music" became a form many voices reach. Future childhoods drop
  them (experiments/live_childhood.py TAGS=0, the default; the life running keeps them). So the full-cut-set childhood
  differs from the running one in the cut words **and** in these tags: if it types better, both may be why.

### 2026-11-30 05:31 — Words recognised as they are heard

Why a word known alone is lost in a sentence (04:47): the turn's choice reads everything heard in the last seconds at
once (`mind_trace`, the sound units' firings over 8 s), and the sentence's other words dilute the one known; the forms
whose links are broad (video words cut from running speech: motorcycle, bicycle, refrigerator) match a mixture best.
People recognise spoken words as they come, the candidates competing moment by moment (the cohort, Marslen-Wilson 1987;
TRACE, McClelland and Elman 1986; the eyes go to the named thing within 200–400 ms of the word's start, Allopenna,
Magnuson and Tanenhaus 1998), and short-term memory holds what was recognised. Built behind a switch
(organic/stream.py `_hold_forms`, `form_mind`): every 100 ms with a sound in the short trace, the forms compete for what
sounds now; the one that stands out wins the moment and is held by how far it stood out, fading over 8 s; at the turn
the word held most is typed. **Said before** (level 20,000, arousal on, against the same exam as built):
- a word in a stranger's sentence: strict **0.10–0.25** (from about 0.06), any word of the sentence **0.20–0.40**;
- the word alone: within ±0.05 of as built (a word alone is one moment's competition either way).
If the sentence does not rise, the forms' sound links themselves do not pick a word out of running speech (they were
made from words alone), and the sentences of the childhood's second half are what must teach it.
**Smoke and diagnostic, 05:43** (the latest brain, ~15,500–16,000 heard, arousal on; not yet the fair comparison, which
is at level 20,000): words held as heard type the word in a stranger's sentence **0.05 and 0.07** in two runs (any word
of it 0.07, 0.10), the word alone 0.38: no gain. The diagnostic says where it is lost: the word heard **won any moment of
its sentence in 0.22** of them, and when it did it ranked second (median) among the ~7 words held. So mostly the
forms' sound links do not answer to the word inside running speech at all, and where they do, a broad form (bicycle,
laptop, motorcycle: the video words cut from running speech, which match many moments) holds more. The 05:31 "if not"
reading stands so far: links made from words alone do not pick a word out of a sentence; the caption half of the
childhood is what may teach it. Two things to try after the level-20,000 reading, both biology's: short adaptation of
a form that has just won (a recognised word's unit is less excitable for a moment, so one broad form cannot hold every
moment), and its long counterpart, each form's own threshold rising with how often it wins (homeostasis, as the
sound units have).

### 2026-11-30 06:20 — The window a moment reads, and a word that has just won tiring

Two more, both behind switches (organic/stream.py `recog_tau`, `form_adapt`; organic/word_forms.py `choose(damp=)`):
- **a short window**: a moment's competition reads the sound units' firings over 0.3 s, not the 1 s trace that ties
  sound to sight (which in running speech spans about three words). Auditory cortex integrates over 50–400 ms, longer
  away from the primary field (Norman-Haignere et al. 2022); a syllable's 150–300 ms (Poeppel 2003).
- **adaptation**: a form that has just won is less excitable for about a second (its score lowered by its fatigue times
  the scores' spread; each win adds 1), so one broad form cannot win every moment.
A smoke of 6 sentences on the latest brain, both on, was seen before this was written: the word heard won a moment in
5 of 6 (0.22 without), typed 2 of 6. **Said before** for the level-20,000 brain (100 sentences, arousal on):
- window alone: won a moment **0.40–0.70**; the word typed **0.08–0.20**;
- adaptation alone: won **0.30–0.50**; typed **0.06–0.12**;
- both: won **0.60–0.90**; typed **0.10–0.25** (any word of the sentence 0.20–0.40);
- the word alone with both: within ±0.05 of as built.
If the moment is won but the word is not typed, what is held is not what is typed: the holding (stand-out times
0.1 s, fading over 8 s) favours forms that win many weak moments over one that wins a few strong ones.

### 2026-11-30 07:02 — Level 20,000 (all the cut words, 7,444 video words; nothing but single words yet)

The many-voice childhood's brain at 20,000 things heard (7.1 hours old, 820 word forms). Against what was said before
(03:19 and 04:30):
- **A stranger's word alone, typed back**: 0.35 (arousal off) / **0.39** (on); said 0.30–0.50, **in**. Run twice (the
  sentence unit read it again): the same numbers to the trial (the exam is deterministic for a brain and a seed).
- **With its photograph in view** (87 of the 100 have the photograph's code): 0.38 / **0.43**; said 0.40–0.65, at the
  floor. The photograph adds 0.03–0.04: the forms are tied to what is heard far more than to what is seen.
- **The turn**: 13.2 s after the word from rest (said 15–20 s; a little sooner), 7.0 s with arousal; never none in 60 s.
- **The word inside the stranger's sentence**, as built: **0.09** strict, 0.11 any word of it (arousal on); 0.04 / 0.07
  off. Said 0.05–0.15 strict, **in**; 0.15–0.30 lenient, **under**. From about 0.06 at 10,000.
- The childhood's own forms exam (the shortcut, no drive, 300 strangers' words): **0.29** (said 0.35–0.55 for the
  whole cut set; this life has a third: under the range); a photograph never seen → a word of its caption 0.07.
- Captions and photographs (typed letters among 1,000: R@10 0.043; sound among 300: R@10 0.040, chance 0.033): nothing
  yet, as expected before any caption has been heard.
"music" is still the word most typed after silence with arousal off (7 of 100): the tags this life keeps (04:47).

### 2026-11-30 07:13 — None of the three moves the word in a sentence: the links are the limit

The level-20,000 brain, the same 100 strangers' sentences, arousal on. Strict (the cut word typed) / any word of the
sentence / the word heard won some moment / its rank among the words held when the sentence ended:

| | strict | any word | won a moment | rank |
|---|---|---|---|---|
| as built (the turn reads all heard over 8 s) | 0.09 | 0.11 | — | — |
| held as heard (05:31) | 0.09 | 0.12 | 0.27 | 3 of 7 |
| held, a 0.3 s window | 0.10 | 0.14 | 0.34 | 2 of 11 |
| held, adaptation 1 s | 0.10 | 0.13 | 0.37 | 3 of 14 |
| held, both | 0.07 | 0.11 | 0.42 | 5 of 17 |

Against what was said (05:31, 06:20): held as heard 0.10–0.25 strict, **under**; the window won 0.40–0.70, **under**
(0.34), typed 0.08–0.20, **in** at its floor; adaptation won 0.30–0.50 and typed 0.06–0.12, **in**; both won 0.60–0.90
and typed 0.10–0.25, **both under** (the smoke's 5 of 6 was luck). The word alone is unharmed (as built 0.39; held 0.41;
held with both 0.38). Every difference is within one standard error (about 0.03 at n = 100).
**Reading**: how the moments are read and held is not what loses the word. The window and adaptation let the word win
more moments (0.27 → 0.42), but other forms win more still, so it is not the one held most: in running speech the forms'
sound links answer to many things that are not their word. The links were made from words alone (and from video words
cut from running speech, the broad ones). So the lever is how the links are made, and the childhood's caption half is the
test of the design as it stands. **A worry for that half, from reading the code**: in a caption the letters come spread
over the sound (as subtitles would), a form is met when its letters end, and its links then take what sounds over the
next ~2 s (the form's trace) through the 1 s sound trace: the word itself fading and the two or three words after it.
Links made in sentences will be broader still. None of the three is adopted; the switches stay off.

### 2026-11-30 07:17 — When a form's links are made: a bench, said before

A form is met when its letters end, and Hebb's rule then ties it to what sounds over its trace of 2 s (as built). After a
word alone that is the word fading, half a second of quiet and the start of the next thing heard; in a caption, the two
or three words after it. With a trace of 0.3 s the form takes what is in the sound trace when it is met (the last
second: the word) and little after, as an eligibility trace with a plateau would (behavioural-timescale plasticity
reaches seconds back from the plateau more than forward: Bittner et al. 2017). experiments/forms_timing_bench.py: on
the level-20,000 brain (its ear and links as they are, nothing else learning), fresh forms hear 6,000 cut words of the
raising voices, then 2,000 of their captions, as the childhood gives them; the typing exam (the same 100 strangers'
words; arousal on) after each stage. Trace 2.0 (as built) against 0.3. **Said before:**
- after the words: trace 0.3 types the word alone **0.05–0.15 better** than 2.0 (2.0 near the life's 0.39, a little under
  with fewer words); the sentence **+0.02–0.08**;
- after the captions: with 2.0 the word alone **falls 0.05–0.10** (links broadened by the words after) and the sentence
  stays near 0.09; with 0.3 the word alone holds and the sentence **rises to 0.12–0.20**.
If 0.3 is no better after the words alone, the quiet after a word already kept the links clean and the next thing heard
did not matter; if it is no better after the captions, the timing is not why the sentence is lost.

### 2026-11-30 08:43 — A first session with a partner, said before

docs/DIALOGUE_PLAN.md, step 1: experiments/partner_session.py. The local 3B chat model as a parent looking at a
photograph with the child (told its caption), its turns of 1–6 words spoken by Kokoro-82M (voice af_heart) and heard
through the page's ear at the clock's pace; the brain (level 20,000, arousal on, nothing learning) takes its turns as on
the page and types; the partner answers a typed word after a caregiver's delay (median 0.8 s) or says something new
after 4–9 s of nothing. Two minutes of brain time, to see it run and read where the brain is. **Said before**:
- its turns come **2–6 s** after the partner stops (median); **0.2–0.5** of them begin while the partner speaks
  (infants: about a third overlap in the first months; children with caregivers 0.5–0.9 s);
- the words it types are a word of the picture's caption **0.05–0.15** of the time and a word of the partner's last
  turn **0.10–0.30** (the word just heard is what is in mind: an echo, an observation, not a target);
- a synthetic voice is a voice it has never heard: its words may come out worse than for the strangers' cut words.

### 2026-11-30 09:53 — The forms' timing bench: timing hardly matters; captions bring "on", "of", "and"

experiments/forms_timing_bench.py (VISION.md 07:17, said before): fresh word forms on the level-20,000 brain (its ear
and links frozen), 6,000 cut words of the raising voices, then 2,000 of their captions; the typing exam after each
(the same 100 strangers' words, arousal on). Strict / any word of the sentence:

| | after the words: alone | in a sentence | after the captions: alone | in a sentence | forms |
|---|---|---|---|---|---|
| trace 2.0 s (as built) | 0.44 | 0.12 / 0.12 | 0.31 | 0.00 / 0.24 | 64 → 1,089 |
| trace 0.3 s | 0.44 | 0.14 / 0.15 | 0.35 | 0.00 / 0.28 | 64 → 1,089 |
| the life's own forms (level 20,000) | 0.39 | 0.09 / 0.11 | | | 820 |

Against what was said: 0.3 better on the word alone by 0.05–0.15, **no** (equal); on the sentence +0.02–0.08, at the
floor (+0.02, within noise); after the captions 2.0 falls 0.05–0.10, **a little more** (0.13); 0.3 holds, **no** (falls
0.09); the sentence rises to 0.12–0.20 with 0.3, **no** (0.00 strict). **Readings:**
1. When a form's links are made matters little here: 0.3 s is ahead by 0.02–0.04 everywhere, inside the noise.
2. **Forms made from the cut words alone beat the life's forms** (0.44 against 0.39 alone; 0.12–0.14 against 0.09 in a
   sentence) though they met only 6,000 words: the life's forms also met 32,604 video words (the sound tags among them,
   04:47) and these did not help.
3. **The captions teach the small words**: after 2,000 captions the word typed for a stranger's sentence is "on", "of",
   "and", "in", "with", "the", "sitting" (strictly 0.00; "any word of the sentence" 0.24–0.28 only because those words are
   in every sentence), and the word alone falls by 0.09–0.13. The forms do recognise what is in the sentence; what they
   recognise is what is said most. Children say such words late although they hear them most: how early a word is said
   follows how concrete it is more than how frequent (age of acquisition norms, e.g. Braginsky et al. on Wordbank). A
   form that stands for nothing seen (its link to sight no different from the mean) is heard but not said. A cheap
   check first: the forms' sight-link spread for "on", "of", "the" against "dog", "pizza".
This matters for the childhood of decision 37: child-directed speech is full of small words, and the typed voice would
say them.
**The check, 09:53** (scratch sight_spread.py on the bench's captions brain, trace 0.3): each form's link to sight, less
the mean, as a share of the mean's size. Small words: on 1.44, of 1.52, in 1.57, with 1.74, the 1.88, and 1.96 (each met
470–700 times); things: dog 3.35, cat 3.93, train 4.44, bed 4.43, pizza 5.59, zebra 6.65 (100–160 times); median 2.4
against 4.8. But a link averaged over more meetings is flatter by itself, and corrected for how often each was met
(times the square root of its use) the two overlap (on 38, dog 41, train 56, his 41). **Not decided**: a fair measure
of a form's grounding needs the link's reliability across its meetings, not its size. Kept as the candidate.
**The first session, read (09:54; out/bench/partner_smoke_l20000.jsonl).** Two minutes, 18 turns of the parent, 11 of
the brain (5.5 a minute; 3 begun while the parent spoke, 0.27); the brain's turn came **6.2 s** after the parent
stopped (median of 8; 1 in 8 within 1 s): said 2–6 s, **just over**; a word of the picture's caption **0.09** (said
0.05–0.15, in), a word of the parent's last turn **0.09** (said 0.10–0.30, just under). The one exchange that worked:
the parent "big building has a clock", the brain "clock" 8 s later, the parent "it has a bell". The rest: teddy, pizza,
umbrella, yellow to a clock tower and a pair of scissors. The parent stays on the picture and is short (2–8 words), but
it seldom takes up what the brain typed (to "teddy": "big tower has a clock"): its prompt must make the recast the rule
when the word is possible. The loop runs end to end on the page's own path.
