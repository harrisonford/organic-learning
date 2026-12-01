# The bigger picture: how big, how long, how grown (decision 38)

2026-11-30 11:30. Kris (LIVE.md decision 38): *"even if it does not help at first we have to keep going, in case it
serves at large scale; that is the point: if it feels organic it is done even if performance does not go up. Look at
what this process implies for the structure: does it resemble the human brain? What if the sheer massiveness of the
human brain is simply not reproduced at this model's scope: how many connections and neurons does the brain have when
the baby stage starts? Maybe we have to find a way to reach a massive scale of neurons in training, and let them
connect and emerge slowly. Analyse our training dynamics, philosophy and architecture well: it sounds like we
sometimes lose the bigger picture."*

This is that analysis. The brain's numbers are in docs/RESEARCH_SCALE.md (sourced and graded); ours were counted
from the hosted brain's pickle (out/live_raised_many/brain_s0.pkl) and the eye's (out/bench/cortex_ph_d_s0.pkl).

## 1. How big our brain is, counted

| Part | Units | Synapses | Wiring | Learns during the life? |
|---|---|---|---|---|
| ear: cochlea | 64 channels | none (fixed filters) | | no |
| ear: first layer, relay | 128 + 1,024 | 8 k + 1.0 M | dense | the relay yes |
| ear: sound-pattern units (singles, pairs, triples) | 12,288 | 3.1 M (256 inputs each) | sparse, grown and pruned | yes |
| ear: sound kinds | 3,072 | (read from the units) | | yes |
| eye: parts, code units | 256 + 4,096 | 19 k + 16.8 M | dense relay | **no**: trained apart on photographs, then frozen; its codes are precomputed |
| sound kinds to sight (`kind_link`, `link_sum`) | | 12.6 M + 4.2 M | dense, all to all | yes |
| letters to sight | 2,048 | 8.4 M | dense, all to all | yes |
| word forms (sound, sight) | 971 | 7.0 M | dense, all to all | yes (frozen ear in the benches) |
| **total** | **about 25,000** | **about 54 million** | **92% dense all-to-all** | |

Two things stand out before any comparison:
- **Most of our synapses are the least brain-like part**: dense matrices that connect every unit of one part with
  every unit of another. A cortical neuron reaches a tiny fraction of the others; the connections are made where
  activity meets, and most possible ones never exist. Only the ear's pattern units (8% of the synapses) are wired
  the brain's way.
- **The sizes are set by hand** (capacity 4,096, 3,072 kinds, 2,048 letters, 256 inputs a unit) and the units
  fill up early: on 2026-11-28 all 2,048 sound units of the hosted brain were claimed within its first hundred
  captions and none was ever added or lost (LEDGER L579). "Growth" since then is turnover inside a full pool, not
  the overproduction and then pruning of development.

## 2. Against brains (docs/RESEARCH_SCALE.md; grades there)

| | Neurons | Synapses | What it does with sound and words |
|---|---|---|---|
| *C. elegans* | 302 | 7,000 | |
| **our brain** | **about 25,000 units** | **about 5.4 × 10^7** | types a stranger's single word back 0.35-0.44 of the time; a word inside a sentence 0.09 |
| fruit fly | 139,255 | 5.45 × 10^7 | learns odours and visual patterns |
| honeybee | about 960,000 | about 10^9 | visual categories, numbers |
| mouse | 71 million (cortex 14 million) | neocortex about 8 × 10^10 | learns consonant categories and generalises them to new speakers |
| zebra finch | 131 million (pallium 55 million) | | learns its tutor's song; sorts words by vowel across speakers |
| dog | cortex 430-630 million | | ordinary dogs do **not** learn two toy names in 3 months; rare "gifted" dogs learn up to 12 in a week |
| grey parrot | pallium 850 million | | about 50 object labels, colours, shapes, numbers |
| human newborn | **neocortex 20.7 billion: already the adult number** | not counted; about 0.5 × 10^14 estimated (about 2,500 a neuron) | prefers the mother's voice and the native melody, learned before birth |
| human at 2 years | the same neurons | about 2 × 10^14 estimated (about 10,000 a neuron): the peak | |
| human adult | 86 billion (cortex 16, cerebellum 69) | neocortex 1.5 × 10^14 (about 7,000 a neuron) | |

What this says:
- **In synapses we are a fruit fly; in units, a twentieth of one.** Every animal shown to sort speech sounds into
  categories has at least 10^7 neurons; every one shown to map words to things has 10^8-10^9 in the forebrain, and
  even then only rare individuals. We are three to five orders of magnitude under all of them.
- **A baby is not a small brain that grows neurons.** At birth the cortex has all its neurons and few synapses
  (about a third of the adult number); in the first two years synapses are made by use until they overshoot the adult
  number by about half, and are then pruned, the auditory cortex first (peak near 3 months), the prefrontal last
  (after 15 months). The baby stage is many neurons, sparsely connected, wiring themselves.
- **Neuron number goes with ability, but is not a law**: across birds and primates, more pallial or cortical neurons
  go with more flexible behaviour; pilot whales and elephants do not fit; insects do much with under a million
  neurons. A bracket, not a recipe.
- **For local learners, width helps with diminishing returns** (Coates et al. 2011; Illing et al. 2019: past about
  1,000 units, learned features barely beat fixed random ones; our L268 said the same of the eye), **depth helps only
  if each stage is wider than the one below** (SoftHebb, Journé et al. 2023), and **association memories store almost
  linearly more with more units if the codes are sparse**. No one has published a scaling law for learners with local
  rules only: our ladder would be among the first.
- **Growing from small to large has never been shown to end better than starting large**; what biology grows at the
  baby stage is connections, not neurons.

## 3. How long it has lived

| | A child at 15 months | Our brain (the many-voice childhood, 11:08 today) |
|---|---|---|
| speech heard | about 6 million words, roughly 700-800 hours | about 13 hours lived (36,750 captions) |
| awake time | about 5,000 hours | about 13 hours |
| organs developing together | all, from before birth | the eye trained apart and frozen; the ear frozen when words are learned in the benches |
| nights | about 450, with sleep's replay and downscaling | none in the childhood (sleep was tried apart: L523, L549, L705-L708) |

So we are short twice over: about a million times in size (section 2) and fifty to a few hundred times in
experience.

## 4. Where the process is like a brain's, and where it is not

| Like a brain | Not like a brain |
|---|---|
| only local rules: Hebbian links, competition, homeostasis, a three-factor rule for the gaze; no backpropagation | about a million times smaller, and the senses 100 to 10,000 times narrower (64 cochlear channels; a 64-pixel eye) |
| a cochlea, an eye that jumps and holds, a gaze learned by reward, a vocal tract that babbles | most synapses in dense all-to-all matrices (section 1) |
| the ear's units wired by use: formed where activity meets, pruned when unused | sizes set by hand and full early; no overproduction by age, no area-by-area pruning |
| raised on a child's input (CHILDHOOD_DATA.md), a caregiver who answers | the organs trained apart, frozen, and joined; a brain's areas develop together, each at its own time |
| a drive and arousal choose when to speak | shallow: a sound reaches a word in four stages and one association step; between them there is no level for syllables or chunks |
| | no time before birth (spontaneous activity, the mother's voice through the womb); no nights |
| | letters with the talk to it (the typed voice): kept on purpose, written beside every result |

## 5. What we have been doing: honestly

Since 2026-11-28 most of the loop's work has been **exams and read-outs on one brain of fixed size**: typing exams in
several versions, three switches for how a word is held and chosen (form_mind, recog_tau, form_adapt), a timing
bench, and one number (a stranger's word typed back) moved from 0.35 to 0.44. Each step was organic in its rule, but
together they are the small-system tuning that rule 7 warns against by another road: making a fly-sized brain answer
like a child's by working on its read-out. Kris is right that the bigger picture slipped.

We **have** asked whether size helps, three times, and each time it bought nothing:
- an ear with four times the sound units (L569): 0.077 against 0.077-0.091;
- a link sixteen times wider, along a data curve up to 586,435 captions (L581): level at every size of life; "the
  gain is in how it learns, not in more of it or bigger" (L582: a second-order reader on the same units did gain);
- a chance-wired layer four times wider (L588): no rise.

But each of those made **one flat part wider, with the same rules, the same short life and the same shape**. That is
not how a brain is big. A brain is big in areas (many stages, each with its own job), sparse (each neuron touches a
few thousand of billions), overproduced and then pruned area by area as each one settles, and lived in for thousands
of hours. A wider Hebbian matrix learns the same first-order co-occurrences more finely; more units only help if
there are levels that can combine them, and a life long enough to fill them. So the three nulls say "not wider",
not "not bigger".

## 6. What scale would and would not fix

What a larger brain would add, if grown the brain's way:
- **room for many levels**: syllable-like and chunk-like stages between sound kinds and words, the missing piece
  behind "a known word inside a sentence" (VISION.md 07:13);
- **distributed codes with slow learning**: a small brain has to learn fast, by novelty, one unit a thing (our
  eye's and ear's assemblies); a big one can let each synapse change a little and many units share each thing;
- **mixed selectivity and redundancy**: many units with different mixtures of inputs, from which simple local
  read-outs can be learned (Rigotti et al. 2013; Litwin-Kumar et al. 2017 for the expansion layers of insects and the
  cerebellum).

What it would not fix by itself: the rules (L582 showed the learning rule matters more than width), the organs
frozen apart, the missing nights and the life's length.

## 7. The proposal: grow it big and slowly, the way a brain is grown

1. **A whole brain that develops at once, from before birth.** One life in which every area learns from the start,
   each with its own critical period (plasticity high while it changes, falling as it settles), sensory areas first,
   association areas later. No organ trained apart and frozen. A short time before birth: the cochlea's spontaneous
   activity and the main voice heard low-passed, as through the womb.
2. **Sparse everywhere, grown by use.** Every connection (also between sound, sight and letters) is made where
   activity meets and kept if used; the dense all-to-all matrices go. This is what lets a brain be big: memory
   follows the synapses that exist, not every pair that could.
3. **All the units from birth, few links, then overshoot and prune, area by area** (RESEARCH_SCALE.md 1.4, 5.4).
   Each area has its units from the start, each unit born with about a third of its adult links; links grow by use
   until they overshoot the adult number by about half, and are pruned as the unit settles, so an area that settles
   early (the sensory ones) peaks and prunes early. The overshoot follows each unit's own maturity, not a clock.
4. **Levels that grow on top of the settled ones.** When an area settles, a new one can grow above it, reading it
   sparsely: the "connect and emerge slowly" of Kris's message, decided by each area's own settling, not by our
   curriculum.
5. **Nights.** The childhood's sleep markers become real nights: replay and synaptic downscaling (docs/PRUNING.md).
   Sleep was null on its own (L523, L549); it stays, on biology's ground (rule 8), and is measured again at scale.
6. **Every organic mechanism stays in, even when null now** (Kris, this message; rule 8). Adaptation of a form that
   has just won (form_adapt), a ~0.3 s recognition window (recog_tau) and the words held in mind (form_mind) go on by
   default in the new childhood; the null but biological entries of LEDGER.md get a "measure again at scale" mark.
7. **The test of Kris's hypothesis: a ladder of sizes, lived the same childhood.** The same developing brain at three
   or four sizes (about 1/10, 1, 10 and, if it fits, 100 times today's synapses, all sparse), each through the same
   days, measured by the same child-like exams at the same simulated ages (looking while listening, words
   understood and typed against Wordbank, turn gaps), and each at two life lengths, because size only pays with
   data to fill it. If abilities climb with size, or appear only above some size, scale is the lever and we build
   for it; if the curves lie on each other, the rules are the limit and the work goes there. Either way it is
   measured, not assumed.

## 8. The machine

| Where | Plastic synapses it can hold (sparse, about 8 bytes each with the index) | Like |
|---|---|---|
| this machine's memory (14 GB, about 8 GB usable beside the rest) | about 10^9 | a honeybee |
| the RTX 3070 (8 GB), if the judge (5.2 GB) and the parent (2.4 GB) move off it | about 10^9, ten or more times faster per step | a honeybee |
| a rented 80 GB GPU | about 10^10 | part of a mouse's cortex |
| a newborn | about 10^14 or more | out of reach of anyone's plastic model |

The rungs up to about 10^9 fit this machine with sparse storage; the learner runs on the processor now (rule 8,
"its fine then use cpu"), and today's 5 x 10^7 synapses already run at about 1.6 times the clock. Going to the GPU
means moving the two chat models (the judge could go to OpenRouter within its budget; the parent to a smaller model
or the processor). Renting is Kris's decision.

## 9. Building it (from 11:30)

Kris's answer (11:25, LIVE.md decision 38): go on every point; squeeze this machine; he is looking into a machine that
can hold the model at scale; **a ladder that stays flat up to what fits does not rule out massiveness**: if nothing
changes at 1, 10, 100 or 1,000 times, the question stays open for the bigger machine, and is written so.

Order of work:
1. **The sparse developing area on the GPU** (organic/develop.py; done 11:30-11:50). GrownLayer's rule kept; the
   wiring stored as each unit's list of input lines; new links at the lines active now; born with a third of the adult
   links, a budget that falls from half again the adult number to the adult number as the unit settles; activity every
   10 ms, link changes summed over 100 ms; one CUDA kernel for the drive (cupy, in the project's environment). The
   judge's server was stopped to free the GPU (health.py treats it as on demand); 5.3 GB are the brain's.
2. **The sound path**: cochlea front (on and off lines a band, now and 20/40/80 ms before) and four stacked areas with
   time constants 20, 60, 200 and 600 ms, each reading the one below now and one and two of its time constants before;
   an area learns as fast as the one below has settled.
3. **The measure**: ABX across speakers on the strangers' cut words (experiments/develop_life.py): A and X the same
   word by two strangers, B another word by A's speaker; chance 0.5; asked of the front and of every area, at birth and
   along the life. No read-out is learned for it.
4. **The first ladder** (running from 11:50): four areas of 4,096 and of 16,384 units, two hours of speech each, seed
   0; then 1,024 and 65,536; then three seeds on the rungs that differ; then two life lengths.
5. Then: sight as areas of the same kind (from the eye's pixels, developed in the same life), letters, the areas that
   join them; the prenatal time; nights; the childhood's days (docs/CHILDHOOD_DATA.md) as the life.

How fast it runs (seed 0, 100 moments a second is the clock; four areas):

| Units an area | Synapses (after the first minute) | GPU | Processor (4 threads) |
|---|---|---|---|
| 1,024 (fan 64) | 0.3 million | 2.9 x the clock | 7.3 x |
| 4,096 (fan 128) | 2.1 million | 1.9 x | |
| 131,072 (fan 128) | 79 million (1.5 times today's whole brain) | 0.87 x | |

The small sizes are held back by the cost of launching work on the GPU, not by the synapses; 79 million synapses run
almost at the clock. Before the kernel (with the library's sparse product) the 131,072 path ran at 0.05 x.

Smoke (11:48, four areas of 1,024, 3 minutes of speech, 300 words, 2,000 triplets): ABX error front 0.32; areas at
birth 0.31, 0.36, 0.40, 0.39; after 3 minutes 0.29, 0.34, 0.37, 0.37. The first area learns to beat the front
quickly; the higher ones start worse than the front (a sparse code averaged over a short word) and are coming down.

Predictions for the first ladder, written before reading it (11:51): at two hours the first area beats the front by
0.03 or more at both sizes; the fourth area stays worse than the front at 4,096; the larger path is better than the
smaller one by 0.02 or more in at least one area. If none of the areas differs between sizes, that is the "flat" of
Kris's answer, not the end of the question.

**The first ladder at three quarters of an hour (12:31; seed 0; ABX error across strangers' voices, chance 0.5):**

| | front | area 1 (20 ms) | area 2 (60 ms) | area 3 (200 ms) | area 4 (600 ms) |
|---|---|---|---|---|---|
| 4,096 at birth | 0.346 | 0.289 | 0.316 | 0.364 | 0.396 |
| 4,096 after 0.75 h | 0.346 | **0.261** | 0.323 | 0.376 | 0.394 |
| 16,384 at birth | 0.346 | 0.282 | 0.304 | 0.333 | 0.367 |
| 16,384 after 0.75 h | 0.346 | **0.258** | 0.323 | 0.409 | 0.404 |

- **The first area learns** (0.29 → 0.26, both sizes): it tells words apart across voices better than the cochlea
  (0.35) and better than its own chance wiring.
- **The higher areas get worse as they learn**, and the larger path's more (area 3 at 16,384: 0.33 at birth, 0.41
  after). At birth the larger path is better in every area (a wider chance expansion separates more: Illing et al.
  2019); after learning it is no better.
- Predictions (11:51): the first area beats the front by 0.03 or more: **right** (0.08). The fourth area stays worse
  than the front at 4,096: **right**. The larger path better by 0.02 in some area: **wrong** after learning (right only
  at birth).
- **A reading, to be tested**: an area that reads a slow trace of the one below learns what stays the same over a
  few hundred milliseconds, and in speech what stays the same over an utterance is the voice, not the word (the
  slowness principle finds the speaker). If so, the higher areas tell voices apart better as they get worse at words.
  Infants show the same stage: at 7.5 months they fail to recognise a word said by a voice of the other sex, and at
  10.5 months they succeed (Houston & Jusczyk 2000). What would bring words across voices, in biology, is not the
  auditory hierarchy alone: the same thing named by many voices (the joining area), and the child's own saying of
  the word. Test: experiments/develop_exam.py adds a speaker ABX (two words by one stranger against a third by
  another) on the saved brains at two hours (queued: out/tmp/ladder_next.sh, then the 65,536 rung again, which ran out
  of memory in its exam at 3 GB; the exam's representations now stay on the GPU).

**The first ladder at two hours, examined again (13:14-13:31; experiments/develop_exam.py; seed 0; ABX error, chance
0.5).** The in-life checks emptied every trace before each word, a state the higher areas never live (their inputs
reach 0.6 and 1.2 s back). A word after 1.5 s of the room's quiet was tried and moved the front itself from 0.34 to 0.23
(the quiet moves the bands' running mean): the exam's own conditions were deciding the numbers. So one protocol is fixed
for the whole ladder from now on, the one that is how words come in the life: **the word inside its own caption**, the
caption's sound before it (up to 1.5 s) heard first, each area's activity summed over the word's moments.

| In context | word across voices: front | area 1 | area 2 | area 3 | area 4 | speaker: front | area 1 | area 2 | area 3 | area 4 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4,096 after 2 h | 0.238 | 0.240 | 0.373 | 0.470 | 0.466 | 0.347 | 0.304 | 0.338 | 0.445 | 0.469 |
| 16,384 after 2 h | 0.238 | 0.234 | 0.368 | 0.467 | 0.470 | 0.347 | 0.302 | 0.336 | 0.425 | 0.449 |

- **Inside a sentence, the first area is as good as the cochlea's front and no better; the higher areas are near chance
  for the word.** Over a word's moments they carry what came before it (their windows reach a second back), not the
  word.
- **They do not code the voice either** (speaker ABX 0.43-0.47): the reading of 12:35 (the slow areas learn the voice)
  is **wrong**.
- **Size makes no difference** after learning (16,384 against 4,096: 0.000 to 0.006 in every area).
- What this says about the design, not about size: stacking areas that read leaky traces of the one below, with the
  same competition, does not build units for syllables or words. The old ear did have such units, because it cut the
  sound into stretches at the troughs of its loudness and grew units for one, two and three stretches in a row. Cortex
  does something like it: its theta rhythm follows the syllables' loudness (Giraud & Poeppel 2012; Peelle & Davis
  2012). That, the joining area (the same thing named by many voices: running), and adaptation (running, 13:31) are the
  candidates, each after its organic check. In Kris's words, a flat ladder here does not close the question of size:
  these areas have nothing yet for size to multiply.

**Built 13:34: the stretch path** (organic/develop.py `StretchPath`; `PATHWAY=stretch` in experiments/develop_life.py).
Area 1 reads the front every moment; the sound is cut at the troughs of its loudness (the old ear's constants:
smoothed over 5 moments, the lowest within 5 either side, at least 5 moments long, not mostly quiet), which gives 4.0
stretches a second on captions (syllables come at about 4-5 a second); area 2 reads each stretch (area 1's activity
over its two halves), area 3 the last two stretches' area-2 activity, area 4 the last three; a pause breaks the run.
Predicted (13:35), in context at two hours: area 2 below the front (better than 0.24) or area 3 or 4 below area 1 if
runs of stretches carry the word; at or above 0.40 if they do not. Running: `organic-dev-stretch4096` (2 h, then its
exams in context and at birth), beside `organic-dev-adapt4096` (traces with adaptation), `organic-dev-join4k`
(joining area), `organic-dev-l65536` (the 65,536 rung again: its exam had asked the GPU for 1.6 GB at once; ABX is
now computed in parts).

**The stretch path at two hours, in context (14:30; seed 0; four areas of 4,096):** word across voices: front 0.217,
area 1 0.220, area 2 (one stretch) 0.459, area 3 (two) 0.489, area 4 (three) 0.491; speaker: 0.366, 0.319, 0.466,
0.489, 0.489. Prediction (13:35): **wrong**; the stretches' areas are at chance like the trace areas. The joining life
at one hour: looking while listening 0.518 (birth 0.508): nothing yet, and it reads the top trace area, which is at
chance (a fault of the design: the survey's second point).

**The survey** (docs/RESEARCH_WORD_UNITS.md, 14:25): the leaky traces mix in what came before (over a 300 ms word the
word supplies about 60% of area 2's input, 18% of area 3's, 7% of area 4's: the measured order); cortex resets its
theta at sound edges and keeps a few phonemes with how long ago each began; grounding in what is seen is what makes
word segments appear in speech models; adaptation; local surprise. But the stretch path already resets at each
stretch, and its areas are at chance too, so mixing is not the whole story. **A second reading (14:31), being tested:
the code is too sparse to carry likeness.** About three units in a thousand answer (the inhibitory unit's gain of
5,000, kept from the ear's bench); two voices saying one word bring different winners, which share nothing, so the
cosine of A and X is as low as of B and X. The cochlea's dense frames keep likeness. Test running: the same exams
read each area's drive before the competition (`DRIVE=1`): if the drive tells words apart and the answering units do
not, the competition throws away what the area learned.

**The drives (14:41-14:44; 800 words; DRIVE=1):** what each area's units are driven to before the competition.

| | front | area 1 | area 2 | area 3 | area 4 |
|---|---|---|---|---|---|
| stretch path, word across voices: drive (activity) | 0.228 | 0.345 (0.220) | **0.313 (0.459)** | 0.473 (0.489) | 0.485 (0.491) |
| trace path, word across voices: drive (activity) | 0.248 | 0.355 (0.240) | 0.344 (0.373) | 0.473 (0.470) | 0.478 (0.466) |

- In the stretch path, **area 2's drive tells words apart (0.31) and its answering units do not (0.46)**: the competition
  at three in a thousand throws away what the area learned. The 14:31 reading holds for area 2.
- Areas 3 and 4 are at chance in their drives too, in both designs: what reaches them carries no word, and they have
  learned none.
- Area 1 is the other way round (its few answering units carry more than its drive, whose likeness is mostly shared
  by all sounds).
- Started 14:45: `organic-dev-stretchg150`, the stretch path with the stretches' areas' inhibition at 150 (about 3%
  answering, measured 14:43; cortex answers a sound with a few percent of its neurons: Hromádka et al. 2008, Barth &
  Poulet 2012), area 1 as before; two hours; exams in context, activity and drive. Predicted (14:45): area 2's activity
  near its drive (0.33 or better); areas 3 and 4 under 0.45 if area 2's units now carry the word up; at chance if
  their own learning is the limit.

**The first joined life, stopped at 1.5 h (14:48)**: looking while listening 0.508 at birth, 0.526, 0.518, 0.503 at
0.5, 1 and 1.5 h: at chance throughout. It read the top trace area, which carries no word (drives at chance), so there
was nothing to bind; kept as the record of that design fault. **Built and started 14:48: `JoinedStretch`**
(organic/develop.py; experiments/develop_joined_stretch.py): the joining area reads, at each stretch, area 1 over the
halves of the last two stretches (the input that holds the word: area 1 is at the front's 0.22), with the picture in
view; the stretches' areas and the joining area at about 3% answering; four hours, a check every hour (looking while
listening and the joining area's ABX, words heard inside their captions). Predicted (14:48): looking while listening
above 0.55 by four hours if seeing the thing while its name is said binds them here; at chance if two stretches of
area 1 are still too far from a word for 4 hours of captions to bind.

**The trace path at birth, in context (15:19; the control for the two hours of learning):**

| word across voices (speaker) | front | area 1 | area 2 | area 3 | area 4 |
|---|---|---|---|---|---|
| 4,096 at birth | 0.231 (0.382) | 0.247 (0.343) | 0.350 (0.361) | 0.449 (0.381) | 0.476 (0.401) |
| 4,096 after 2 h | 0.238 (0.347) | 0.240 (0.304) | 0.373 (0.338) | 0.470 (0.445) | 0.466 (0.469) |
| 16,384 at birth | 0.231 (0.382) | 0.249 (0.339) | 0.340 (0.326) | 0.459 (0.328) | 0.477 (0.338) |
| 16,384 after 2 h | 0.238 (0.347) | 0.234 (0.302) | 0.368 (0.336) | 0.467 (0.425) | 0.470 (0.449) |

Two hours of learning moved area 1 by under 0.02 and made areas 2 and 3 slightly worse for words; at birth the chance
wiring of the higher areas keeps some of the voice (0.33-0.40), and learning loses it. So far the life adds next to
nothing to what the chance wiring gives: the first area's learning is the only gain, and a small one.

**15:51: the 3% stretch life, adaptation, and the 65,536 rung (in context; 1,500 words; ABX error; the front is 0.217
for these brains, the bands' mean as each life left it):**

| word across voices (speaker) | front | area 1 | area 2 | area 3 | area 4 |
|---|---|---|---|---|---|
| stretch path, 3% answering above area 1 | 0.217 (0.366) | 0.220 (0.315) | **0.332** (0.397) | 0.436 (0.434) | 0.446 (0.432) |
| its drives | | 0.323 | 0.302 | 0.450 | 0.459 |
| trace path with adaptation, 4,096 | 0.217 (0.366) | 0.218 (0.324) | 0.354 (0.346) | 0.484 (0.434) | 0.489 (0.448) |
| the same at birth | 0.231 (0.382) | 0.248 (0.345) | 0.350 (0.367) | 0.451 (0.384) | 0.483 (0.400) |
| trace path, 65,536 an area | 0.217 (0.366) | 0.216 (0.314) | 0.326 (0.313) | 0.482 (0.404) | 0.482 (0.412) |

- **More units answering carried area 2's learning up**: its answering units now tell words apart (0.33, from 0.46)
  about as well as its drive (0.30). Predictions (14:45): area 2 near its drive: **right**; areas 3 and 4 under 0.45:
  **right, barely** (0.436, 0.446). Still all of them worse than area 1 and the front.
- **Adaptation changed nothing** (area 1 at the front, areas 3-4 at chance). Kept on biology's ground (rule 8), measured
  again at scale and in long lives.
- **The 65,536 rung**: area 2 0.326 against 0.373 at 4,096 (the larger better by about 0.03 once the fronts are
  matched), areas 3-4 at chance. Larger areas keep more at area 2, as they did at birth.
- The stretch-joined life at one hour: looking while listening 0.525 (birth 0.506); the joining area's ABX 0.304
  (birth 0.271).
- **Started 15:51: `organic-dev-jlong`**, the stretch-joined brain for 24 hours of speech (about half a day of
  computing), a check every two hours: the first long life, the "emerge slowly" of Kris's message. Predicted: if time
  is what the joining and the runs of stretches lack, looking while listening rises above 0.55 and areas 3-4 below
  0.40 somewhere along the 24 hours; if both stay flat, the rule is the limit, not the time.

**16:22: what learning does, read across the day.** The 65,536 rung at birth: area 2 0.293 for words (after two hours:
0.326) and areas 3-4 0.28-0.30 for the voice (after: 0.40-0.41). The stretch-joined area: 0.271 at birth, 0.304 at
one hour, 0.336 at two (looking while listening 0.506, 0.525, 0.519). In every design so far **learning makes the
codes above area 1 worse than the chance wiring they are born with**, for the word and for the voice. Links do not
pile onto a few busy lines (the top 1% of input lines hold 2-5% of the links), so it is not rich-get-richer wiring.
The reading: a chance sparse wiring with competition keeps likeness the way a random hash does; learning by
competition with homeostasis turns each unit into a prototype of the inputs it wins and spreads the units over where
the inputs are most often, which in speech is voices and contexts, the variation that matters least for the word.
Learning alone, from sound alone, covers the input; it does not make the same word by two voices alike. What groups
them must come from something that goes with the word and not with the voice: the thing seen while it is named (the
joining area, which in two hours of captions has seen about sixty dogs, each photograph once), the child's own saying
of it, a word repeated by a caregiver. This is also the infants' order (talker generalisation late in the first year,
after months of hearing words with their things). The long life tests whether time gives the joining area its
binding; the learning rule's behaviour above area 1 is the open question for tomorrow (the survey's candidates:
prediction or surprise as a third factor, sequence learning within an area).

**17:26-17:29: the joining area binds nothing; the eye is not the limit.** The 4-hour stretch-joined life ended at
looking while listening 0.515 (0.506, 0.525, 0.519, 0.518, 0.515 hour by hour). Two checks:
- **Captions it lived, heard again with nothing in view** (experiments/develop_bind_probe.py): the sight its joining
  area brings to mind points to that caption's own photograph rather than another lived one's 0.489 of the time:
  chance. The binding itself does not form.
- **The frozen eye's ceiling**: a word bound perfectly to the mean sight of up to 200 photographs naming it gives
  looking while listening 0.71 over the 64 words (beach, grass, broccoli, carrot 0.90-0.93; umbrella, woman, street,
  chair, man, dog 0.37-0.58). The eye's codes carry enough; the joining is what fails.
- Why, by arithmetic: the joining area's input is the sound part and the picture part, each at unit length, and new
  links are drawn in proportion to activity; the picture's lines are dense (about 4,000 at a small value each, summed
  about 64) and the sound's sparse (about 200, summed about 14), so most links go to the picture, the units become
  picture units, and with nothing in view the sound reaches them too weakly to choose the right ones.
- **Probe running (`organic-dev-outstar`)**: each sound unit learns the mean of what is in view while it is active (an
  outstar, as the old brain's sound-to-sight link did, densely), grown by replaying the 3,361 lived captions through
  the saved sound path; then looking while listening from area 1 and area 2. Predicted (17:29): area 2 above 0.55 if
  co-occurrence alone binds stretches to things in four hours of captions; at chance if not.

**18:02: outstars from four hours of captions bind nothing either**: looking while listening from area 1's outstars
0.522, from area 2's 0.505 (1,200 strangers' words; the eye's ceiling 0.71). The long life at four hours: 0.522
(0.506, 0.533, 0.522). Two local ways of binding, the joining area and outstars, both at chance after four hours of
captions, where each word comes inside a sentence of ten with one photograph, about a hundred times for a common noun.
The old brain reached its words only after a diet of single words with their things (LIVE.md decision 35); the
childhood's naming moments (CHILDHOOD_DATA.md: about 9% of the talk to a child is single words, and at 12-18 months a
named thing is in view about half the time) are that diet. **Probe running (`organic-dev-outstarw`)**: the same outstars
grown from 15,000 single words cut from the raising speakers' captions, each heard alone with its photograph.
Predicted (18:02): area 1 or 2 above 0.55 if words heard alone with their things are what binding needs; at chance if
the sound codes themselves do not hold a word across voices well enough to bind.

**18:33: words heard alone with their things bind.** Outstars grown from 15,000 single words of the raising
speakers, each heard alone (0.3 s of quiet either side) with its caption's photograph, on the 4-hour stretch-joined
brain's sound path: looking while listening on strangers' words inside their own captions **0.574 from area 1, 0.570
from area 2** (1,200 words; chance 0.5, the standard error about 0.014; the eye's ceiling 0.71); best skis 0.93,
broccoli 0.81, sheep 0.80, sandwich 0.77; worst bench, dog, elephant, cake 0.33-0.35. From 3,361 captions (four hours,
about 33,000 words heard but each inside a sentence of ten with one photograph): 0.522 and 0.505. Prediction (18:02):
**right**. The same rule binds when the words come as a caregiver's naming does (alone, with the thing in view), and
not when they come inside sentences: what the childhood's days give (about 9% single words in the talk to a child; the
named thing in view about half the time at 12-18 months) is what binding needs, as infants show (words learned from
naming moments first). The long life at six hours: 0.525. Control running: the same probe on the brain at birth (is
the sound path's learning needed for it, or does its chance wiring do?).

**18:42: a control the 18:33 reading lacked.** A sight brought to mind that is much the same whatever is heard can
still favour the photographs that name things over the distractors (photographs of named things are alike), so
"looking while listening above 0.5" can be a bias, not a binding. Every looking-while-listening exam now gives, beside
each word's own result, the same with another word's brought-to-mind sight; the binding is the difference. A smoke of
the new life (two minutes, 200 words) showed why: area 1 0.580 against 0.510 with another word's sight. The 18:33
numbers (0.574, 0.570) are rerun with the control (`organic-dev-outstarc`: learned and birth sound paths, single
words; and captions), and stand unconfirmed until then.

**19:14: the binding holds with the control.** Outstars from 15,000 single words with their photographs, 1,200
strangers' words inside their captions: own sight **0.574** (area 1) and **0.570** (area 2); another word's sight
0.498 and 0.513. The difference, **+0.076 and +0.057**, is the binding (standard error of each about 0.014). The 18:33
reading stands: words heard alone with their things bind by co-occurrence; the long life on captions at eight hours is
still at 0.527 (its joining area). Birth and captions controls still running.

**19:47: the sound path's learning helps the binding.** The same outstar probe (15,000 single words with their
photographs) on the stretch path **at birth**: own sight 0.534 / 0.525 against another word's 0.491 / 0.505, a binding
of **+0.043 and +0.020**; on the path that had lived four hours of captions: **+0.076 and +0.057**. The chance wiring
binds a little; the path's own learning nearly doubles it at area 1 and nearly triples it at area 2. So learning above
the cochlea does something useful after all: not visible in ABX across voices, visible in what can be bound to things.
The named life at one hour (703 single words heard, 258 caregiver's turns, 596 captions): own 0.518 / 0.532 against
0.490 / 0.491 (+0.028, +0.041), rising. `organic-cds-synth` had been killed for memory at 2 GB after nine minutes
(258 turns); restarted at 3 GB.

**20:18: captions control and the named life at two hours.** Outstars from the 3,361 lived captions, with the control:
own sight 0.522 / 0.505 against another word's 0.512 / 0.535: **no binding** (+0.010, −0.030), as read at 18:02, now
with the control. The named life at two hours (1,407 single words, 258 caregiver's turns, 1,267 captions): own 0.545 /
0.535 against 0.508 / 0.513 (**+0.037, +0.022**; at one hour +0.028, +0.041): a binding of about +0.03 so far, under
the probe's +0.06 to +0.08 from 15,000 words (it has heard a tenth of them). Prediction of 19:16 (+0.05 within two
hours): **not yet**. The long life (captions only) at ten hours: 0.527 (no control in its exam).

**20:56: the named life's binding comes and goes.** Own sight against another word's, by the hour: +0.028 / +0.041,
+0.037 / +0.022, +0.024 / +0.040, then **+0.001 / −0.002 at four hours** (2,748 single words heard). Each check's
difference has a standard error of about 0.02, so one check proves little, but the fall at four hours fits a cause: the
outstars average what each sound unit was paired with over its whole life, while the sound units are still changing what
they stand for, so old pairings no longer match new codes (the probe that gave +0.06 to +0.08 grew its outstars on a
frozen sound path). The principle already used between areas, that an area learns as fast as what it reads has settled,
is now applied to the sight links: each pairing is weighted by the sound area's recent maturity
(`SightLinks.learn(plastic=)`). Started `organic-dev-namedg` (the same life with the gate, 2,000 exam words for less
noise). Predicted (20:56): with the gate, the binding stays at +0.04 or more from the third hour on; without it, it
wanders about zero to +0.04.

**22:29: the ungated named life ends with no binding**: at eight hours (5,394 single words, 5,416 captions, 258
caregiver's turns) own sight 0.512 / 0.512 against another word's 0.508 / 0.523 (+0.004, −0.011); hour by hour +0.03
to +0.04 for three hours, then about zero. The gated life at three hours: +0.030 / +0.017 (at two, +0.033 / +0.026).
Probe running (`organic-dev-outstarn`): fresh outstars from 15,000 single words on the ungated life's final sound path,
frozen. If they bind as on the 4-hour caption path (+0.06 to +0.08), the life's loss was its outstars averaging over
moving codes, not its sound path.

**23:31: the drift explanation confirmed.** Fresh outstars from 15,000 single words on the ungated named life's final
sound path, frozen: own sight **0.566 / 0.584** against another word's 0.502 / 0.491, a binding of **+0.064 and
+0.093** (area 2's the largest yet). The life's own outstars had fallen to zero on this same path. So the sound path
the life built is good for binding; what the life lost was its life-long averages over codes that kept moving. The gated
life (sight links weighted by the sound area's maturity) holds at about +0.03 (6 h: +0.033 / +0.029): it no longer
fades, but stays under what fresh pairings on the settled code give. Biology has a way to re-pair with the code as it is
now: nights, when the day's episodes are replayed through the present code (systems consolidation). Candidate for
tomorrow: a night after each few hours of life, replaying that stretch's word-and-thing episodes through the current
sound path into the sight links.

**00:31: the gated life at eight hours, and nights.** Gated named life, hour by hour (own sight minus another word's,
area 1 / area 2): 1 h +0.006 / +0.011, 2 h +0.033 / +0.026, 3 h +0.030 / +0.017, 4 h +0.028 / +0.029, 6 h +0.033 /
+0.029, 7 h +0.034 / +0.010, 8 h +0.034 / −0.003 (2,245 caregiver's turns, 5,445 single words, 4,738 captions). Area 1
holds about +0.03 to the end; area 2 fades in the last hours. Prediction of 20:56 (+0.04 or more from the third hour):
**wrong** in size, right that the gate stops the fall at area 1. **Started 00:32: `organic-dev-namedn`**, the same life
with a night every hour of life: the sight links scaled down by 0.82 (synapses about 18% smaller after sleep: de Vivo et
al. 2017) and the hour's episodes with a picture replayed through the sound path as it is then, their pairings added
again. Predicted (00:32): with nights the binding climbs towards what fresh pairings give on a settled path (+0.06 to
+0.09) and holds at both areas; if it stays at +0.03, the replayed hour is too little to outweigh the scaled-down
past.

**02:31: fresh pairings again, and the nights so far.** Fresh outstars from 15,000 single words on the gated life's
final path: +0.068 / +0.051 (on the ungated life's path +0.064 / +0.093; on the 4-hour caption path +0.076 / +0.057):
a settled path binds by about +0.05 to +0.09 whichever life made it. The nights life (gate, a night every hour), own
sight minus another word's: 1 h −0.008 / +0.028, 2 h +0.039 / +0.020, 3 h +0.053 / +0.011, 4 h −0.001 / −0.016. The
hourly numbers wander by ±0.03 in every life; with one other word drawn per item the control itself is noisy, so from
the next life on the control is the mean over five other words. So far no life holds the binding a fresh pairing on its
own path gives.

**03:30: nights do not help; a different suspect.** The nights life, own minus another word's: 5 h +0.010 / +0.019,
6 h +0.001 / −0.002. No life holds what a fresh pairing on its own path gives. What differs between the probe and a life
is not only the moving code: the probe paired sight with single words only, while a life pairs it with everything it
hears with a picture in view, and by time most of that is captions (about 4,700 of four seconds against 5,400 single
words of 0.4 s), in which the photograph goes with one word of ten. The probe from captions alone bound nothing. So the
captions may be drowning the naming moments. Probe running (`organic-dev-mixprobe`, the 4-hour caption path frozen):
outstars from 5,400 single words alone, and from the same 5,400 words mixed with 4,700 captions. If the mix falls to
about zero, the cause is what a life pairs, and the question becomes how a child's brain tells a naming moment (a thing
held or looked at together while it is named: joint attention) from talk overheard.

**04:27: the captions drown the naming moments (confirmed on a frozen path).** Outstars on the 4-hour caption path,
own sight minus the mean over another word's: from **5,400 single words alone +0.053 / +0.053**; from the **same
words mixed with 4,700 captions +0.033 / +0.003**. With a frozen path, the mix gives about what the lives gave
(+0.02 to +0.03); so the lives' weak binding is mostly what they pair (a photograph paired with every sound of a
ten-word sentence), less the moving code. How does a child's brain keep naming moments from being drowned? Talk to a
child about a thing is short and comes as the thing comes into view; a sentence overheard goes on for seconds about a
scene. Probe running (`organic-dev-normprobe`): **one view, one unit of plasticity**, shared by the sounds heard while it
lasts (each utterance's pairings normalised to sum to one), on the same mix and on the words alone. The biological
reading: the arrival of a new thing in view brings a burst of plasticity of fixed size (a neuromodulator released at a
salient onset), spent over what is heard while it lasts; a word alone takes it all, a word in a sentence a tenth.

**05:09: one view, one unit of plasticity.** On the frozen 4-hour caption path, the 5,400 words mixed with 4,700
captions, each utterance's pairings normalised to one unit: own sight minus another word's **+0.039 / +0.040**
(unnormalised +0.033 / +0.003; the words alone, unnormalised, +0.053 / +0.053). Normalising per view gives back most of
what the captions drowned, area 2 above all. The nights life ended at eight hours at +0.018 / +0.014. Next: a life with
per-view plasticity in its sight links (each picture's arrival a fixed burst shared by what is heard while it is in view),
gated by maturity, three seeds once one seed shows it.

**06:37: the per-view life at eight hours; three seeds started.** Own sight minus the mean over five other words', hour
by hour: +0.023 / +0.022, +0.024 / +0.029, +0.036 / +0.029, +0.024 / +0.020, …, 7 h +0.049 / +0.027, 8 h +0.023 /
+0.036 (7,748 caregiver's turns, 5,578 single words, 2,833 captions). Prediction of 05:11 (+0.04 or more from the second
hour): **wrong** (+0.02 to +0.05, about +0.03 on average, little above the gated life's). In a life the binding stays near
+0.03 whatever the design so far; on a settled path, fresh pairings from words alone give +0.05 to +0.09 and per-view
normalisation keeps +0.04 against captions. For the three seeds the claims need, `organic-dev-namedv-s1` and `-s2` run
(the frozen eye and the exam's photographs the same for every seed); then on each seed's final path the three probes
(words alone; mixed with captions; mixed, per view). `organic-cds-synth` finished: 21,895 caregiver's turns.

**08:23: three seeds of the per-view life.** Own sight minus the mean over five other words', at eight hours, area 1 /
area 2: seed 0 +0.023 / +0.036, seed 1 **+0.051 / +0.029**, seed 2 **+0.045 / +0.010**; along the way seed 1 +0.036 /
+0.027 (4 h), +0.040 / +0.032 (6 h), seed 2 +0.045 / +0.035, +0.046 / +0.020. **In every seed the life binds above the
control**, area 1 about +0.04 on average (+0.023 to +0.051), area 2 about +0.025: small, but there in all three. The
probes on the seeds' final paths are running (seed 0, words alone: +0.046 / +0.052).

**09:23: the seed probes so far, and the size ladder on what now works.** On each seed's final per-view path (own
sight minus the mean over another word's): seed 0, words alone +0.046 / +0.052, mixed with captions +0.009 / +0.010,
mixed per view +0.031 / +0.024; seed 1, words alone +0.033 / +0.019, mixed +0.024 / −0.003 (per view pending). The order
words alone > mixed per view > mixed holds. Now that something binds in a life, Kris's question of size can be asked of
it: **started `organic-dev-namedv16k`**, the per-view life with four areas of 16,384 units (four times the units, the
sight links four times larger), seed 0, eight hours. Predicted (09:24): if size helps binding, area 1's binding above
+0.05 by the end (the three 4,096 seeds: +0.023, +0.051, +0.045); if it is the same, the 4,096 areas are not what limits
it here (the ladder's flat reading is kept open for larger sizes, as Kris asked).

**10:59: the three-seed binding probes, complete** (on each seed's final per-view path; own sight minus the mean over
five other words', area 1 / area 2):

| seed | words alone | words mixed with captions | the mix, one unit per view |
|---|---|---|---|
| 0 | +0.046 / +0.052 | +0.009 / +0.010 | +0.031 / +0.024 |
| 1 | +0.033 / +0.019 | +0.024 / −0.003 | +0.014 / +0.017 |
| 2 | +0.045 / +0.048 | +0.022 / +0.015 | +0.027 / +0.024 |
| mean | **+0.041 / +0.040** | **+0.018 / +0.007** | **+0.024 / +0.022** |

Three seeds: words heard alone with their things bind best; captions mixed in drown it (area 2 to about zero); one unit
of plasticity per view gives back part of it, at area 2 in every seed (+0.024 against +0.010, +0.017 against −0.003,
+0.024 against +0.015), at area 1 in two of three. The 16,384 life (seed 0) at 6 and 8 h: +0.064 / +0.036 and +0.050 /
+0.029, against the three 4,096 seeds' +0.023 to +0.051 / +0.010 to +0.036 at 8 h: within their spread, perhaps a little
above at area 1; one seed, so no claim on size yet.
