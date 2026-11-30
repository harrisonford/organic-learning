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

## 2. Against brains

(Filled from docs/RESEARCH_SCALE.md when it is in.)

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
3. **Overproduce, then prune, area by area.** Each area starts with more units and synapses than it will keep (the
   infant peak, about half again the adult number) and prunes as it settles; no hand-set capacity; the budget is an
   energy limit per area.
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
