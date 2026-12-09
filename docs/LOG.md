# Running log (scale-up phase)

Plan agreed 2026-10-17: free models act as adults in the brain's world
(write and check questions, grade, compare), never inside the brain; half of
the account's limits (<=10 req/min, <=500 req/day); Jev capped at $1.50;
everything detached and resumable; long lives.

## 2026-10-17

- **Adults** (`organic/adults.py`): rate-limited, cached OpenRouter client;
  per-purpose daily shares: photo annotation 340, text world 100, reserve 60.
  Nemotron 3.5 Super VL writes, Dots 3 Note checks (both free, see images).
  Inkling Small free is gated to agent apps (403), so it is not used. Jev is
  `typesafe/jev-router`: a router running on TypeSafe's system-one model that
  can pick paid models, so it is capped.
- **Pilot:** 4 COCO photos at the eye's resolution, 5 questions each: the two
  adults agreed on 19/20 answers.
- **Daemons running:** COCO photo annotation (~700 photos/day), text world
  (spoken Q&A for the ear, 50 pairs per request).
- **World** (`organic/world.py`): COCO val2017 photos at 64x64 with questions
  from human annotations (presence, counting, where, biggest thing), adult
  questions (agreed items only), reading (words drawn on photos), eyes-closed
  talk, and CIFAR-100 once downloaded. Stable photo-level test split;
  kind-balanced sampling; hidden deadlines per kind.
- **Sleep consolidation** (`Cortex.consolidate`): merges a new cluster into an
  existing one only if they stand for the same situation *and* expect the same
  outcome; retires long-idle, barely used clusters. Finding: new clusters'
  nearest neighbours have similar identities (median 0.90) but different
  expected outcomes (output similarity 0 in >90% of pairs), so growth is not
  duplication; merging is rare by design and retirement does most of the work.
- **Runs:** sleep-cleanup lives on the Yarbus task (design 2 + contrast reflex
  + adaptation, 80k moments, 2 seeds); photo-world lives (300k moments,
  2 seeds); counterpart benchmark scheduled for tomorrow's reserve.

### Photo world, first checkpoints (age 10,000-20,000 of 300,000)

Baseline = always giving the most common training answer for that kind.

| kind | brain | baseline | answer tick |
|---|---|---|---|
| reading (48 words) | 0.18 -> 0.39 | 0.02 | ~10-11 |
| presence | 0.61-0.66 | 0.61 | ~1.1 |
| where is the person | 0.38-0.52 | 0.49 | 3-4 |
| counting | 0.49-0.51 | 0.56 | 3-4 |
| identity ("biggest thing", 83 answers) | 0.20-0.23 | 0.32 | 7-8 |

Reading is clearly learned early; presence is answered almost instantly and
reading / identity late, matching their hidden deadlines. Other kinds are at or
below the majority baseline so far. Color, gist, activity and talk have too
few test items yet (3-5) to judge; they grow as the adults write more.

## 2026-10-18

### Sleep cleanup (design 2 + contrast reflex + adaptation + sleep, age 80,000)

| | color | shape | gaze -> asked side (shape) | clusters |
|---|---|---|---|---|
| without cleanup (seeds 0/1) | 0.78 / 0.83 | 0.68 / 0.62 | 0.82 / 0.90 | 17,930 / 16,266 |
| with cleanup, seed 1 (age 80k) | 0.78 | 0.61-0.64 | 0.88-0.89 | 15,202 |
| with cleanup, seed 0 (age 74k) | 0.78 | 0.54-0.68 | 0.62-0.86 | 17,634 |

Cleanup trims growth modestly (seed 1: -7%) without hurting accuracy; it
cannot stop growth, because new clusters are distinct memories, not copies.

### Counterpart benchmark (80 held-out items, 4 per request)

| model | presence | count | identity | where | reading | s / request |
|---|---|---|---|---|---|---|
| Nemotron 3.5 Super VL (free) | 0.94 | 0.69 | 0.31 | 0.00* | 1.00 | 17.1 |
| Dots 3 Note (free) | 0.94 | 0.06 | 0.31 | 0.00* | 1.00 | 16.2 |
| Jev router (paid flash models) | 0.81 | 0.38 | 0.25 | 0.00* | 1.00 | 5.1 |

*"where" scores 0 only because the models answer "left" and the expected
answer is "on the left" (exact matching); not a real failure. Jev routed to
DeepSeek / Gemini / GLM flash models and cost $0.035 for 20 requests.

### Photo world at age 100,000: not learned

| kind | seed 0 / 1 | baseline |
|---|---|---|
| presence | 0.51 / 0.52 | 0.61 |
| counting | 0.46 / 0.49 | 0.56 |
| identity | 0.21 / 0.19 | 0.32 |
| where | 0.47 / 0.42 | 0.49 |
| reading | 0.24 / 0.39 | 0.02 |

Diagnosis (nearest-neighbour probe on the eye's output): for real photos the
parts-code eye carries no usable information for presence, identity or where
(probe at or below baseline); only reading (0.32). The eye organ, built for
coloured shapes on black, is the bottleneck: the brain cannot learn what the
eye does not deliver.

Same probe on the retina eye with its developed V1 (stored as `retina-eye-v1`):

| question | baseline | 1 fixation | 3 fixations |
|---|---|---|---|
| is there a person? | 0.57 | 0.57 | 0.57 |
| reading | 0.02 | 0.36 | 0.36 |
| biggest thing | 0.26 | 0.14 | 0.14 |
| where is the person | 0.44 | 0.35 | 0.34 |

No better. For real photos, no raw retina-like code (with or without V1)
makes these questions separable by similarity. In animals that job belongs to
a deep, wide visual cortex grown during development (V1 -> V2 -> V4 -> IT; the
fly's 77,000-neuron optic lobes); this brain has nothing between the organ and
the orchestrator. Proposed: let such a hierarchy self-organize on natural
photos with the same growth and Hebbian rules.

## 2026-10-19: visual cortex

`organic/visual_cortex.py`: three retinotopic layers (V1 -> V2 -> V4/IT-like)
learning with the same competitive Hebbian rule as V1 and the parts bank, on
contrast-normalized windows, sparse and max-pooled; developed layer by layer on
unlabeled training photos (`experiments/develop_cortex.py`).

Nearest-neighbour probe on held-out photos (baseline = most common answer):

| question | baseline | eye alone | small cortex L1 / L2 / L3 | big cortex L1 / L2 / L3 |
|---|---|---|---|---|
| CIFAR-100 identity | 0.01 | 0.07 | 0.08 / 0.09 / 0.10 | 0.11 / 0.10 / 0.08 |
| is there a person? | 0.57 | 0.55-0.58 | 0.60 / 0.55 / 0.58 | 0.60 / 0.54 / 0.59 |
| biggest thing | 0.32 | 0.12-0.14 | 0.25 / 0.27 / 0.28 | 0.22 / 0.24 / 0.26 |
| where is the person | 0.40 | 0.40-0.45 | 0.27 / 0.34 / 0.35 | 0.30 / 0.32 / 0.39 |
| reading | 0.04 | 0.32 | 0.09 / 0.07 / 0.08 | 0.07 / 0.05 / 0.07 |

(small: 64/128/256 kinds, 6,000 samples per layer; big: 128/256/512 kinds, 30,000)

- The cortex adds real but modest information about *what* is in a photo
  (identity 0.10 vs 0.07 for the eye alone, 10x chance), and in the small
  cortex deeper layers do better.
- Size of a fixed cortex is not the lever (big = small).
- Pooling loses letter detail, so reading stays with the eye's fovea; the
  orchestrator receives both.

Wired into the loop brain: layers 2 and 3, pooled over the whole view (384
numbers), arrive at ticks 2 and 3. Very long lives started: seed 0 to
1,000,000 moments, seed 1 to 500,000, resumable, memory logged.

## 2026-10-21: long lives finished; one fixed test set for all brains

Lives finished: cortex seed 0 at 1,000,000 moments (~43 h), seed 1 at 500,000.
Size at the end: seed 0 has 57,038 clusters (456,304 neurons), ~1.19 billion
numbers (identities 100M, input synapses 803M, output synapses 284M); seed 1
~0.76 billion. Organs + cortex: ~0.37M. Only a handful of clusters respond per
tick, and most numbers are stored situation prototypes, so the count is not
comparable to a 1B-parameter language model's shared features.

All saved brains on one fixed held-out set (`experiments/compare_brains.py`,
up to 200 per kind; baseline = most common training answer):

| kind | baseline | no cortex, 300k (2 seeds) | cortex, 1M / 500k |
|---|---|---|---|
| talk | 0.09 | 0.27-0.29 | 0.55 |
| color | 0.13 | 0.36 | 0.41-0.42 |
| identity | 0.04 | 0.09 | 0.10-0.14 |
| gist | 0.92 | 0.65-0.67 | 0.79-0.82 |
| counting | 0.41 | 0.31-0.34 (tick ~6.6) | 0.35-0.39 (tick ~3.5) |
| where | 0.41 | 0.62-0.65 | 0.57-0.59 |
| reading | 0.01 | 0.23-0.36 | 0.20-0.21 |
| activity | 0.19 | 0.29-0.31 | 0.27-0.29 |
| presence | 0.90 | 0.80-0.81 | 0.79-0.82 |

Cortex brains do better on "what" (color, identity, gist) and count faster;
slightly worse on reading and where (pooling blurs position and letters). The
talk gain is mostly data: spoken questions grew while these lives ran. The two
groups also differ in life length and world size, so this is not a clean
cortex-only comparison. Presence, gist and counting stay below the majority
baseline. Most progress happens in the first 50-100k moments; later growth
(to ~1.2 billion numbers) mostly adds memory, not skill.

## 2026-10-21 (evening): richer world, controlled cortex comparison

**World enriched** (details in [WORLD.md](WORLD.md)):
- VQA v2: 21k human Q&A on our 5,000 photos.
- COCO train2017: 118k photos as 64x64 thumbnails, with 1.08M annotation and VQA items.
- Text kinds with their own hidden deadlines: chat (2 ticks), talk (3), reason (none), story (none).
- New text sources: DailyDialog (8.9k replies), CommonsenseQA + ARC-Easy + WinoGrande (45k), bAbI (8k stories).
- Text daemon v2: four formats, judge check instead of exact match, de-duplication, re-judging of old rejected pairs.
- Budget moved to text: 240 text / 200 photos / 60 reserve per day.

The full world is now 1.17M lived items (was ~150k).

**Controlled comparison:** fresh lives in one frozen world (`data/world_ctl`), identical except for the visual cortex, two seeds each, all stopped at 100k moments, 60 test items per kind.

| kind | cortex (s0, s1) | no cortex (s0, s1) |
|---|---|---|
| identity | **0.21** (0.22, 0.20) | 0.14 (0.15, 0.13) |
| gist | **0.80** (0.78, 0.82) | 0.70 (0.77, 0.63) |
| story | 0.44 (0.48, 0.40) | 0.39 (0.43, 0.35) |
| count | 0.38 | 0.35 |
| talk | 0.35 | 0.34 |
| yesno | 0.39 | 0.38 |
| activity | 0.25 | 0.23 |
| color | 0.28 | 0.32 |
| text (reading) | 0.13 (0.12, 0.15) | 0.24 (0.08, 0.40) |
| presence | 0.78 | **0.88** (0.87, 0.90) |
| where | 0.49 | **0.60** (0.60, 0.60) |
| ask | 0.02 | 0.05 |
| chat / reason | 0.00 | 0.00 (only 20 / 43 items in this frozen world) |

Standard error per cell is about 0.06. Results:
- Consistent across seeds: the cortex helps identity (+0.07) and gist (+0.10), and hurts where (-0.11) and presence (-0.10).
- The cortex code is pooled over the whole view, so "where" information is lost there. That fits the earlier long-life result, now without the life-length confound.
- Reading is noisy across seeds.

**Growth:** in the richer world a life has 28-33k clusters and 6.6-9.4 GB at 100k moments. Earlier it was 17k clusters at 100k. More kinds of task make the structure grow faster.

Lives had to run one at a time, because two together exhausted the 14 GB machine. `world_life.py` now stops cleanly when `MAX_GB` is exceeded.

**Running:** `out/full_s0` is one life in the full 1.17M-item world (cortex, seed 0, world refreshed every 10k), capped at 11 GB.

## 2026-10-22: a replay bug in long lives

The first full-world life (`out/full_s0_replayed.*`) reached reward 0.91 by 170k moments. Then reward fell to 0.62 within 30k moments, while clusters jumped from 18k to 25k and memory from 6.9 to 11.9 GB, which stopped the life.

**Cause:** a bug in `world_life.py`. Every 10k moments the world is rebuilt to pick up new adult questions. The rebuild also re-created the moment generator with the same seed. So whenever the data files had not changed (the daemons sleep once their daily budget is spent), the brain relived **the same 10,000 moments** again and again. The high reward was memorizing a loop. The drop came at midnight, when the text daemon resumed and the sequence changed.

**Affected:** every refreshing life:
- `world_s0`/`world_s1` (300k);
- `cortex_s0`/`cortex_s1` (1M / 500k);
- `full_s0_replayed`.

Conclusions drawn from them are unreliable, especially "most learning happens in the first 50-100k moments" and the long-life plateaus. **Not affected:** the controlled comparison (`ctl_*`), which used a frozen world with no rebuilds.

**Fix:** the moment generator is carried across rebuilds. `full_s0` was restarted from scratch.

Also: free-model replies sometimes carry an error body without `choices`. These are now retried instead of failing the batch (31 failures on 10-21/22). The text daemon made only ~15 successful batches in its first day (~260 new items), because of those failures. Judge acceptance by format: fact 114/129, story 60/60, chat 35/39, logic 29/29.

## 2026-10-22: memory-budget pruning

Long lives now run under a hard budget: 24,000 clusters and 4,096 answers. When a budget is reached, the least used and least heard 10% are pruned. Full rationale, costs and how to undo it: [PRUNING.md](PRUNING.md).

Also fixed: sleep ran before this moment's patience and command credit, which then went to shifted cluster indices. Sleep and pruning now run at the end of a moment.

`full_s0` was restarted with the budget. The previous unbudgeted run is kept as `full_s0_nobudget`; it had reached 10k moments.

## 2026-10-22 (night): richer adults, services, language review

- **Text daemon v3:**
  - 11 formats: fact, why, define, wordplay, chat, dialogue, logic, analogy, order, story, mind.
  - ~90 knowledge domains, 23 everyday situations, 15 people asking.
  - All four free models take turns writing; a different one judges.
  - A batch whose judging failed is kept and judged later (no wasted writer requests).
  - The adults client reports what error replies say.
- **Photo daemon v2:** each batch focuses on two of 14 angles (people, scene, materials, humour and danger, what happens next, everyday sense, animals, food...). The other model judges the writer's answers (as in text). After the 5,000 val photos it continues into the 118k train thumbnails.
- **Reboot:** the machine rebooted on 10-22 (~22:07); all processes ended. The full life resumed from its 330k save. A resumed life now draws moments from an rng seeded by its age, so it does not relive its first moments.
- **Systemd user services** (`experiments/systemd/`, installed in `~/.config/systemd/user`; lingering is on): `organic-text`, `organic-photo` (restart always) and `organic-life` (`experiments/life_service.sh`, resumes the current life from its last save). Reboots no longer stop the project.
- **Language pathway review:** [LANGUAGE_BIOLOGY.md](LANGUAGE_BIOLOGY.md).
  - The answer is in the question for 100% of reason items and 52% of story items.
  - 39% of chat replies were never heard as an answer.
  - The missing pieces are biological routes, not data: hearing-to-saying (dorsal stream, built by babbling), composed speech, listening over time with episodic binding, and cross-situational word grounding.
  - No architecture change yet.

## 2026-10-23: monitoring

`experiments/monitor.py` runs every 6 hours (systemd timer `organic-monitor`). It writes `out/monitor/report.md` and appends to `out/monitor/history.jsonl`. The report covers:
- world size per kind, with the majority-answer baseline;
- text formats;
- the daemons' daily yield;
- the life per kind: accuracy vs baseline, trend, ticks;
- the ear: units, mean unit length, how probe sentences are cut.

Life records now also carry, per kind:
- `modal`: the share of the most common reply (collapse onto one answer);
- `copied`: whether the reply is a word heard in the question;
- `producible`: whether the right answer exists as an output neuron right now.

The report raises flags that point at the gaps in [LANGUAGE_BIOLOGY.md](LANGUAGE_BIOLOGY.md).

Brain saves are now atomic (written to a temporary file, then renamed), so a restart during a save cannot corrupt the life.

## 2026-10-23 (afternoon): monitor findings at 610k moments

- **Word units have emerged in the ear without being taught.** "what | color is | the | ball?" and "mary | went | to | the | kitchen. | where is | mary?". The ear has 108k units, mean 5 bytes. Common pairs ("color is", "where is", "there a") are heard as one unit.
- **Collapse onto common answers:**
  - count: 53% "zero";
  - identity: 53% "person";
  - yesno: 55% "yes";
  - gist: 78% "yes";
  - "ask" (open questions): 45% "yes".
  The brain falls back on frequent replies.
- **Copying:**
  - story: 38% of replies are a word heard in the story, and accuracy is 0.38 (+0.20 over majority, the best kind).
  - reason: the answer is in the question for 99% of items, but only 18% of replies repeat a heard word, and accuracy is 0.04.
  Story's "copies" are words it also learned as answers ("kitchen"). This is not a hearing-to-saying route.
- **Producible:** only 50% of chat answers exist as output neurons (whole-answer output). It is 70% for talk and open questions, 80% for reason.
- **Photo kinds keep drifting down** under the budget: where 0.23 (-0.11 over the last 6 records), color 0.12, count 0.26. Reward is 0.19.
- **Text daemon:** xing4.0 dropped (0 usable batches in a day). The day had 31 good text batches and 27 failures.

## 2026-10-23: how the ear cuts speech at 670k moments (`experiments/ear_breaks.py`)

Units come only from the ear's own next-byte surprise (no tokenizer, no spaces rule).

#### photo questions
`what  | color is  | the  | bus?`
`how many  | people are  | in the  | picture | ?`
`is  | the  | man  | holding |   | an umbrella | ?`
`what  | is  | the  | woman  | doing?`

#### everyday chat
`thank you |   | very  | much!`
`good |   | morning | ,  | how a | re  | you | ?`
`see you |   | tomorrow |   | at  | school | .`
`i'm  | sorry | ,  | i  | didn't  | hear  | you.`

#### stories (bAbI)
`Mary  | moved to  | the  | bathroom | .⏎ | John  | went  | to  | the  | hallway | .⏎ | Wh | ere is  | Mary?`
`Daniel  | picked  | up  | the  | football | .⏎ | Daniel  | went  | to  | the  | kitchen.⏎ | Wh | ere is  | the  | football | ?`

#### reasoning
`the  | trophy  | doesn't  | fit in the  | suitcase |  because  | the  | ...  | is  | too  | big.  | trophy  | or  | suitcase | ?`
`what  | is  | 7 pl | us  | 5?`
`hot  | is  | to cold |   | as  | up is  | to what?`

#### never heard like this
`the  | purple e | lephant |   | sang |  qu | iet | ly  | un | der |  the  | bridge | .`
`astronauts |  eat |   | de | hydrate | d  | strawberries.`
`my  | gra | ndmother's  | bicycle  | is  | old | er than  | me.`

#### made-up words
`the  | blo | rp | y  | zi | ndl | e flomped |   | the  | gax | .`
`glim | merwi | ck  | and  | snor | fl | e went  | to  | thar | n.`

#### other languages / symbols
`¿ | dó | nde  | está |  la |  biblio | te | ca | ?`
`je  | ne sais pas.`
`3.14159 is  | pi, |  2+2 | =4`
`🙂 hello  | 🙂`

#### Word boundaries
66% of the ear's breaks fall at a word start; 77% of word starts are breaks.

#### Most common multi-word chunks
`there a ` (62,325), `how many ` (48,106), `where is ` (45,665), `color is ` (37,716), `people are ` (32,521), `in the ` (23,505), `sport is ` (21,339), `on the ` (14,204), `travelled to ` (13,306), `back to ` (13,026), `journeyed to ` (12,978), `moved to ` (11,490), `ere is ` (9,862), `do you` (8,044), `color are ` (7,824), `to the ` (6,658), `north of ` (5,614), `south of ` (5,596), `east of ` (5,589), `garden is ` (4,804), `How do ` (4,456), `where do` (4,370), `ved to ` (3,766), `are the ` (3,751), `bigger than ` (3,583)

#### Most common word pieces (no space inside)
`you` (24,094), `pla` (18,374), `Wh` (17,988), `out` (6,028), `ha` (5,979), `like` (5,739), `right` (5,669), `do` (5,631), `te` (5,558), `la` (5,062), `me` (5,021), `ho` (5,014), `train` (4,841), `er` (4,688), `re` (4,541), `mo` (4,437), `After` (4,312), `li` (4,121), `shirt` (3,997), `sign` (3,975), `photo` (3,968), `make` (3,718), `look` (3,713), `ta` (3,704), `want` (3,704)

#### Longest units heard at least 20 times
`chest fits inside the `, `are there motorcycles?`, `box fits inside the `, `are there skateboard`, `please think it over`, `apple to John.⏎John `, `er fits inside the `, `are there giraffes?`, `are there vegetable`, `are there surfboard`, `s fits inside the `, `are there windows?`, `are there computer`, `are there stripes?`, `are there carrots?`

111,654 units, 670,000 utterances heard.


## 2026-10-25: curriculum design, habituation test, profiling

- **Life `full_s0` finished** at 1M moments. Final per-kind results are in `out/monitor/report.md`; the best kinds were story (+0.19 over the majority answer), reason, reading, activity and open questions (each about +0.05).
- **Curriculum design:** [CURRICULUM.md](CURRICULUM.md).
  - Stages from babbling to 4th grade, each gated by mastery of its own items plus retention of earlier stages.
  - Spaced review: 70% current stage, 30% earlier.
  - Leniency that shrinks stage by stage.
  - A stop verdict when a stage cannot be passed.
  - The language proposals are re-ordered by the stage that needs them.
  - Curriculum daemon started (`organic-curriculum`, `data/world/curriculum.jsonl`): items per stage and subject, each with 2-4 acceptable answers, judged for correctness and fit to the stage.
  - Budget: text world 140, curriculum 100, photos 200, reserve 60.
- **Habituation test running** (`experiments/habituation_pipeline.sh`): two fresh 100k lives in the frozen world, the ear's fixed habituation rule on vs off. The question is whether the orchestrator's own input adaptation (each input neuron subtracts its slow average) does the job without the rule.
- **Profile** (2k clusters, 41 ms per moment):
  - cluster affinity 12%;
  - visual cortex 16%;
  - per-call numpy overhead on small arrays (mean, norm, reduce) about 30%;
  - recomputing the list of word outputs each moment 5%.
  At 23k clusters a moment took ~120 ms, dominated by streaming the cluster identities (23k x 1,760 floats, 160 MB) through affinity several times per moment, which is memory-bandwidth bound.

## 2026-10-25: habituation is not needed as a rule

A controlled pair (`out/hab_on_s0`, `out/hab_off_s0`): fresh lives in the frozen world, seed 0, 100k moments, identical except for the ear's fixed habituation rule.
- Same reward (0.63 / 0.63) and the same number of clusters (31,685 / 31,808).
- The same segmentation.
- Per kind within noise: off was +0.10 on yes/no, +0.07 on story and reading, -0.05 on color and talk.

The orchestrator's own input adaptation (each input neuron subtracts its slow average) does what the rule did. **The rule is now off by default** (`Ear.habituation = False`), so habituation comes from structure.

**Baseline curriculum life started** (`out/cur_s0`, via the `organic-life` service): today's brain through the stages, to get its verdict.

## 2026-10-26: first curriculum verdict, and the speaking brain

**Baseline curriculum life (`out/cur_s0`, today's whole-answer brain, cortex on):** *stops at W1 (first words): score 0.19 < 0.5 after 300,000 moments.*
- Stage B (echo) passed in the first 5k moments.
- W1 hovered at 0.17-0.21 for 300k moments. W1 is mostly naming what is in a photo (CIFAR-100, COCO's biggest object), which this eye-plus-cortex cannot do at 64x64.
- Stage B dropped from 0.83 to about 0.65 after promotion (at the edge of the 80% retention mark).

The verdict is honest and points at vision, not language, as the first wall.

**Speaking brain (`organic/speech.py`):**
- Stage B, first words only: 86% exact echo. Motor chunks formed ("thank you", "all gone"). Slips are rare and toddler-like.
- Copy route: nonword repetition rose from ~0 to 0.40 sound similarity. As a fixed route it caused echolalia; as a learned choice ("copy" vs "own words", credited by outcome) the brain learned to use its own words when the vocabulary was small (copy 5-14%).
- With a wide echo vocabulary (4,099 words from the text world), it learned to copy most of the time (71-88%). Nonwords are partly repeated ("tam!", "pug!", "sorn!"; sound 0.27). Exact echo is 0.31-0.35 and lenient 0.69: it repeats too much ("say sorn!", "juice, juice", with punctuation) because it cannot yet choose *which* heard unit to repeat or where to stop.
- Imitating every new word byte by byte grows clusters fast (19k clusters at 8k moments).

Next for speech:
- choosing which heard unit to repeat (an auditory attention shift, learned like gaze);
- stopping at the end of that unit.
Both are learned choices, not rules.

## 2026-10-26: kid-a, first release (L0, echo, like a 12-month-old)

- **New repo [kid-a](https://github.com/harrisonford/kid-a):** serves the brain, frozen, at every curriculum stage it has passed.
  - Svelte 5 chat app with images and a gaze overlay; history stays in the browser.
  - Standard-library Python API.
  - Runs at `the machine's private address, port 8787` on Tailscale only (`kid-a` user service).
- **Training (`out/kid_s0`, `organic-life` service):** the speaking brain through the curriculum, cumulatively from stage B. Every promotion writes a candidate to `out/levels/`. The `kid-a-release` timer releases it as the next level.
- **L0 "echo":** passed stage B at 5,000 moments, with 0.94 lenient and 0.87 exact on held-out echo items. From the API:
  - "say blick" -> "blick", "say elephant" -> "elephant";
  - "banana!" -> "bananm", "say tomato" -> "toma";
  - "what is your name?" -> "remember".
- Curriculum change: first-words naming is limited to toddler nouns (dog, cat, car, cup, banana...); the rest of CIFAR and COCO naming moved to later stages.

## 2026-10-26 (evening): first words hit the vision wall; picture-book W1 and spatial cortex input

`kid_s0` (speaking brain, cortex pooled to one summary per layer) passed B (L0 released) and then stayed at W1 0.11-0.20 for 45k moments.

A nearest-neighbour probe (`experiments/w1_vision_probe.py`) gives roughly the ceiling of prototype clusters:

| naming task | 1x1, layers 2-3 (as used) | 2x2, layers 1-3 | 4x4, layers 1-3 |
|---|---|---|---|
| 34 toddler nouns (CIFAR) | 0.15 | 0.23 | 0.29 |
| ~11 picture-book nouns (CIFAR) | 0.35 | 0.43 | 0.54 |
| biggest thing in a COCO scene | 0.11-0.21 | 0.10 | 0.18 |

So the brain sat at the ceiling of its own visual features. Changes:

- **W1 is picture-book naming** of single objects (25 nouns; CIFAR). The other toddler nouns move to preschool. Naming the biggest thing in a busy scene moves to kindergarten: it is scene understanding, not a first-words skill.
- **The cortex reaches the orchestrator with coarse spatial layout:** 2x2 regions per layer, all three layers. Layer 1 arrives at tick 2, layer 2 at tick 3, layer 3 at tick 4. Options `cortex_grid` / `cortex_layers`; old brains keep 1x1 / layers 2-3. 4x4 would not fit in memory.
- **A fresh cumulative life `kid_s1`** (budget 30k clusters) replaces `kid_s0`. L0 stays the one released from `kid_s0`; the next levels come from `kid_s1`.

First sign in the new brain: asked "what is this?", it echoes "this?" (echolalia). The learned copy-or-own-words choice should outgrow it.

## 2026-10-27: a trace-rule IT layer does not help (negative result)

`experiments/trace_it_probe.py` tested an IT layer on top of the visual cortex:
- 600 competitive units, 20 active, reading the layer 2+3 code with a 2x2 layout;
- developed on 6,000 unlabeled CIFAR photos, each seen as 4 views (shift, flip, slight zoom);
- with the Foldiak/VisNet trace rule vs the same rule without the trace.

Nearest-neighbour probe on picture-book naming (16 CIFAR classes, majority 0.07):
- layer 2+3 code (as used now): **0.378**
- IT with trace: 0.170
- IT without trace: 0.195

The sparse competitive layer loses more than the trace gains. Not pursued for now.

Meanwhile `kid_s1` sits at W1 0.24-0.36 (pass 0.5) at 125k moments.

## 2026-10-27: `kid_s2`, a 4x4 visual layout

`kid_s1` (2x2 layout) stayed at W1 0.16-0.36 for 135k moments, and was stopped (files kept).

The kid-a server now unloads its model after 5 idle minutes, which frees almost all RAM for training. `kid_s2`:
- the cortex reaches the orchestrator with a 4x4 layout from all three layers (probe ceiling on picture books: 0.54, vs 0.43 at 2x2);
- cluster budget 22k (each cluster is ~4x wider);
- 4 math threads.

L0 stays the kid_s0 release; L1 and beyond will come from `kid_s2`. The curriculum writer's focus has raised W1 text items from 25 to 166.

## 2026-10-28: the OOM loop was pruning, not growth

`kid_s2` was killed by the kernel every ~25-30 minutes for a day and a half. A diagnostic resume showed steady memory (8.1 GB) during learning. The kill came when the cluster count reached its budget and pruning compacted the arrays with `a[: len(keep)] = a[keep]`. That expression makes a full temporary copy of the input weights, about 6 GB with the 4x4 view, and pushed the process past 14 GB.

Compaction (`Cortex._compact`, used by pruning, sleep consolidation and `sleep`) now copies in blocks of 1,024 clusters, in place. The motor-unit cap from the day before (900) stays as a guard, but it was not the cause.

## 2026-10-28: babbling that sounds like the language heard, and a babbling stage

- **Babbling is guided by the ear's statistics.** Each gesture is chosen by how speech-like it would sound after what has just come out, judged by the ear's own model of heard speech. Silence ends a babble where the ear expects a pause. With nothing heard yet, babble is random (`']:#znxbd'`). After hearing 10k utterances it reads like `' is this'`, `' a books'`, `'en you w'`. Sound-likeness to heard speech: 0.00 at first, then 0.26 (the old babble was 0.03).
- **New first stage BB (babbling, 6-10 months),** before echo. The brain hears the speech around it and babbles back. It passes when its babble's sound-likeness to heard speech reaches 0.22. A fresh test brain passed BB at 1,000 moments (0.25) and echo at 2,000; its babble kept improving afterwards (0.37 at 3,000).
- **`SpeakingBrain.babble_when_silent`:** off in training. A served level babbles when it has nothing to say.
- Release candidate for a babbler level: `out/levels/babbler_BB.*`, waiting for the level numbering decision.

## 2026-10-29: babbling learned organically (covert imitation), no fixed limits

The user's points on the first babbler:
1. The drive toward expected sounds must be learned.
2. No looking up a gesture's bytes in the ear's statistics.
3. No fixed limits.
4. No reward.

Babbling is now:
- **Covert imitation (`SpeakingBrain.mirror`).** Hearing someone speak activates, through the *learned* sound map, the gestures that would make those sounds. This is the same route as copying; nothing is said aloud. Consecutive gestures strengthen their link (Hebbian counts, `Mouth.habits`), and so does the last gesture's link to silence. With an empty sound map nothing resonates and a random gesture is linked: the habits start as noise.
- **Babbling is spontaneous replay of those habits.** One pseudo-count per gesture keeps every gesture possible. There is no temperature and no target. A babble ends when its habits lead to silence. A guard of 200 gestures only prevents runaway loops.
- **The sound map is taught by babbling itself** (self-hearing). So the order is the infant's: babble, hear yourself, map sounds to gestures, mirror others through the map, babble more like them.
- **Results** (fresh brain, hearing everyday speech, 2 babbles per utterance):
  - sound likeness: 0.12 after 300 utterances, 0.17 at 1k, 0.21 at 3k and at 6k;
  - median babble length fell from 25 to 14 on its own (ending habits strengthen);
  - examples: `d|%tis b-TlSg tin.6hak(...` early, then "what at cloe? is ik", "sou p?", "lis dowhens?", "whis mat athavere y?";
  - it picks up the melody of what it hears, such as question endings.
  This is a little below the earlier, partly designed version (0.26), which is the honest price. Mirroring costs 0.5 ms per utterance.
- **No reward anywhere in babbling**, as decided.

## 2026-10-29: L1 is the organic babbler

The training loop's babbling stage was not calling covert imitation at first, so the babble stayed pure noise (0.01). Fixed. A fresh life then reached sound likeness 0.17-0.20 for 15k moments, just under the old pass mark (0.22, set with the earlier, partly designed babbler). The user accepted this as good enough: babbling pass mark 0.17. Released as **L1** (kid-a) at 15k moments, 0.196.

Talking to it: "hello baby!" -> "s!he t", "look at the doggy" -> "his whifo s?", "who is that?" -> "s thes, s?". Some babbles run on with noise ("chony bers is tocuis&FpBOn sumong t...").

## 2026-11-03: kid_s3 stops at first words; why the text half fails

**Verdict:** `kid_s3` (one lineage; L1 and L2 released from it) stops at W1 with 0.40 after 300k moments. Picture naming ends at 0.42, near the visual probe ceiling. Echo holds (0.92 first words, 0.67 wide vocabulary); babbling holds (0.23).

**Diagnosis of the W1 text items** (103 held-out items, 0.34):
- **It is not missing data.** 95% of the right answers were heard as answers in training, and 93% of what it says is a learned answer word. It answers in the right *kind* of word but the wrong one: "what sound does a lion make?" -> "oink", "make an owl sound" -> "grunt", "what's orange and yummy?" -> "cookie", "who's baba?" -> "mama".
- **Items whose key word is the answer work:** "touch your knee" -> "knee", "show me your thumb" -> "thumb". Copying is 12%.
- **The pattern:** questions that share a frame ("what sound does a ... make?") and differ in one word are confused. The question code is an echo plus a summary of all units, so the shared frame dominates and the one informative word ("lion") is drowned out.
- The fixed habituation rule (off since 10-25) used to make frequent units quieter. Its downstream replacement, input adaptation, removes the *average* input, not the frame inside each question.

## 2026-11-04: synaptic fatigue (option B) tested offline: it does not help (negative result)

- **Babbling is no longer a stage later levels must retain** (it is meant to fade as words come).
- **Option B, synaptic fatigue in the ear:** every auditory neuron has its own drain (0-0.5) and recovery time (log-uniform 0.002-0.05). It is implemented as `Ear.enable_fatigue`, off by default, and tested on `kid_s3`'s ear after hearing 20k curriculum utterances (`experiments/fatigue_probe.py`).
  - Finding the same word in another frame ("what noise does the X make?" vs "what sound does a X make?"): 0.81 without fatigue, 0.79 with it (chance 0.06). The content word does reach the ear's code.
  - **The real problem is a competition:**
    - same word, other frame: similarity 0.46;
    - other word, same frame: 0.78.
    - The word beats the frame in only **5%** of cases (2% with fatigue).
    - The fixed per-unit habituation rule gets 18% (0.44 vs 0.71).
- **Why fatigue fails:** frame and content words share auditory neurons (shared byte n-grams), and fatigue scales a neuron the same way in both questions. So same-frame questions stay alike.
- Something that removes the *expected* part (option C, prediction-error coding) would be needed. Not built; the decision is the user's.

## 2026-11-04 — Option C, prediction-error hearing: built, negative as it stands

The user accepted first-words confusions as age-appropriate (W1 pass mark 0.5 -> 0.4)
and asked for C only if nothing in it is a fixed rule. Built in `organic/ear.py`
(`enable_prediction`, off by default): the auditory cortex predicts the next unit's
sound from what it just heard (last unit, or a fading trace) with a local delta rule,
normalized by input strength, and passes on only the error. Nothing marks which words
matter. Probe: `experiments/prediction_probe.py` (kid_s3's ear, 20k utterances of the
curriculum, same frame-vs-word test as the fatigue probe).

| hearing | cross-frame match | same word, other frame | other word, same frame | word wins | residual |
|---|---|---|---|---|---|
| now | 0.79 | 0.46 | 0.67 | 0.11 | 1 |
| C, last unit, 20k heard | 0.83 | 0.40 | 0.61 | 0.14 | 0.86 |
| C, fading trace 0.5, 20k heard | 0.83 | 0.41 | 0.64 | 0.11 | 0.88 |

(First attempt without normalization: the delta rule oscillated, residual ~1.0, see the
chat log; fixed.) Why it fails: the ear's own segmentation (already surprise-based,
Saffran-style) fuses frame and content into one unit: "lion make", "where is you",
"nee?". Frequent frames become chunks, as in toddlers ("whatsthat"). A predictor over
units cannot cancel the frame without cancelling the word glued to it, so only ~12% of
the sound is predictable at unit level. If C is revisited it belongs below the units,
in the byte-level surprise that makes the segmentation, not on top of it.

**Correction (same day):** the C probe above used the ear of L1 (frozen at age 5k, 5,000
utterances heard), not kid_s3's current ear. It will be rerun on the real ear
(`out/kid_s3.ear.pkl`, now saved at every checkpoint). The segmentation diagnosis
(frames fused, rare words fragmented) is measured properly in docs/EAR_SEGMENTATION.md.

## 2026-11-05 — Cluster size (neurons per cluster): 4 / 8 / 16 at equal neurons

`experiments/cluster_size_pipeline.sh`: the same seed, world, eye, ear and curriculum, a
total of 16,000 neurons (clusters × size), MAX_GB 2.4, a 100k stage budget.

| neurons/cluster | clusters | B (echo) | W1 passed at | W1 best | after W1 | verdict |
|---|---|---|---|---|---|---|
| 4 | 3,870 | 0.87 at 10k | 15k (5k there) | 0.42 | W1 fell to 0.21; W2 0.32 | stops at W2 |
| 8 (as in every life so far) | 1,917 | 0.92 at 10k | 50k (40k there) | 0.42 | W1 fell to 0.18; W2 0.41 | stops at W2 |
| 16 | 962 | 0.96 at 10k | never | 0.24 | – | stops at W1 |

**Reading:** 16 is clearly worse (fewer, bigger clusters cannot tell pictures apart
well enough). 8 vs 4 is not separable at this size: both passed W1 once with 0.42 and
fell back to ~0.2 after moving on, and 4 "passed" after only 5k moments at the stage,
which is gate noise (scores move about ±0.08 between checkpoints). Two things the test
exposed, for the user to decide: (1) a pass on one checkpoint can be luck, so the gate
could require it on two checkpoints in a row; (2) small brains forget the previous stage
when they move on, despite the 30% review (kid_s3, ten times bigger, keeps W1 at
0.35–0.42). Cluster size stays 8. Heterogeneous newborn sizes with selection by pruning
remain an idea for later, once the world is richer.

## 2026-11-06 — The wider world exposes frame-bound naming; overheard speech negative at life level

**kid_s3 in the wider world** (restarted at 415k with naming phrasings, Commons photos and
Wikidata facts; 24 checkpoints to age 535k, all at W2):

| | before (300k–415k, every picture asked "what is this?") | after (420k–535k, 56 phrasings, plus Commons) |
|---|---|---|
| W1 overall | 0.35–0.42 | 0.16–0.28 (mean 0.23) |
| W1 CIFAR naming | ~0.4 | 0.07–0.28 (mean 0.19) |
| W1 Commons naming | – | 0.01–0.28 (mean 0.15) |
| W1 adult items | – | 0.20–0.48 (mean 0.35) |
| W2 | 0.29–0.39 | 0.24–0.45 (mean 0.33) |
| B (echo) | 0.75–0.83 | 0.70–0.85 |

The same CIFAR pictures, asked in other words, are named half as often. **Its first words
were bound to one frame**: what it learned was "the sound 'what is this?' + this picture
→ this word", not "a naming question → name what I see". This is the frame dominance
measured in the ear (the same word in another frame codes less alike than another word in
the same frame), now seen in behaviour. L3 "first words" (passed at 0.41 on the
single-frame test) is weaker than its card says; noted on the card at the next release.
kid_s3 cannot promote now: W1 must hold 80% of its pass score (0.33) and is at ~0.23.

**Overheard speech, controlled** (`experiments/overheard_pipeline.sh`: 8 neurons, 2,000
clusters, seed 0, the new world, BB → W1, 100k budget):

| | W1 mean (20 checkpoints) | last 10 | CIFAR | Commons | adult items | B |
|---|---|---|---|---|---|---|
| OVERHEARD=0 | 0.14 | 0.15 | 0.07 | 0.10 | **0.26** | 0.90 |
| OVERHEARD=3 | 0.11 | 0.10 | 0.07 | 0.13 | **0.13** | 0.89 |

Both stop at W1 (the cluster-size run with the same brain passed the old single-frame
W1 at 0.42). Overheard speech segments better (ear probe: whole words 0.36 → 0.52) but
does not learn better here; on the adult items it learns worse. One seed each, so this is
weak evidence, but it is not a win. A plausible reason: the ear's units keep shifting
while the cortex is learning on top of them (the ear hears 4 sentences per moment), so
the cortex keeps chasing a moving code. Not given to kid_s3.

**Reading:** the richer world did its job: it showed that what looked like naming was
partly frame memorisation. The question is now an architecture one, asked by the data:
how does a naming request in any wording come to mean "name what you see"? Children solve
it because the frames are many and the thing is what stays constant; the brain's question
code is dominated by the frame. Candidates, all already in the ear plan or near it: frame
analysis (step 5), competing units (step 4), and an ear that settles (a developmental
critical period: its statistics consolidate in sleep and change less with age, so the
cortex learns on a stable code).

## 2026-11-10 — After the review: the ruler, word cells, observation, two vision negatives, three lives

Kris approved every proposal of [REVIEW_2026-11-10.md](REVIEW_2026-11-10.md) ("i like them all, work long
in all of them"). Details: [AREAS.md](AREAS.md) (words, observation), [VISION.md](VISION.md).

**The ruler.** Stage tests have 300 held-out items (`TEST_N`, was 60: sampling error 0.03 instead of
0.06), the standard error is recorded with each score, the wording test uses 100 pictures, offline
probes report 3 seeds. `experiments/health.py` runs every hour (`organic-health.timer`) and before
any status report: daemons active and not restart-looping, data files growing, every life listed in
`out/monitor/lives.json` either running with a fresh checkpoint or stopped with a verdict, memory, disk.

**The world.** Naming questions are worded afresh at every lived moment (one fixed wording per picture
made a wording's own words cues for "its" pictures). Observation moments (`OBSERVE`, 66 phrasings
written by the adults): an adult names what is in a picture, unasked.

**Word cells replace the hub** (`organic/words.py`): the ear's own units as cells, a content
dendrite (picture, heard cues, baseline) and a context dendrite (the echo of the exchange) each
learning to predict the cell's firing, lateral company links, recall by coincidence of the two.
Offline, 3 seeds: first-words pictures 0.39–0.44 against the hub's 0.29; mixed with two words 0.36–0.42
against 0.11 (hub) and 0.23 (hub + kinds); two words 0.51 against 0.36–0.43. Found on the way: the
"vision ceiling" of 0.4 was partly the exemplar readout (a slow local delta rule reads 0.55 from the
same code).

**Vision, two negatives.** The two-part rule (predict + own variance + decorrelate) on the eye's own
views did not help naming, neither in the cortex's filters (0.41 → 0.33) nor as a layer above the
cortex (0.39 → 0.41, readout unchanged).

**Three lives from babbling** (`experiments/words_pipeline.sh`, as systemd units `organic-words-s{0,1,2}`:
8 neurons, 2,000 clusters, word cells, 1 unasked comment and 1 overheard sentence per moment, the judge
on, 300-item tests):

| seed | babbling passed | echo passed | first words passed | at first words: pictures (CIFAR / Commons) | same answer ×3 |
|---|---|---|---|---|---|
| 0 | 5,000 (0.20) | 10,000 (0.95) | 15,000 (0.44 ± 0.03) | 0.48 / 0.50 | 0.50 |
| 1 | 5,000 (0.23) | 10,000 (0.96) | 15,000 (0.45 ± 0.03) | 0.45 / 0.58 | 0.55 |
| 2 | 5,000 (0.22) | 10,000 (0.96) | 15,000 (0.47 ± 0.03) | 0.45 / 0.59 | 0.67 |

Every stage so far was passed at its first checkpoint, in all three seeds. For scale: the hub life
passed first words after 50,000 moments at that stage (one seed, 60-item test, 0.36–0.40), the same
brain without a hub never did, and kid_s3 (ten times the clusters) took 345,000 moments in all.
They are now at two words (0.34–0.39 after 5–10 thousand moments; pass mark 0.5), where first words
slip to 0.35–0.41 and the same-answer rate to 0.25–0.41: what is said in a life goes through the
orchestrator's motor routes, not the word cells alone.

**Curiosity instead of gates, offline, preliminary** (`experiments/curiosity_probe.py`; one seed; the first
runs were cut at 15,000 moments when memory ran out, 30,000-moment runs are in `out/curiosity_*_30k.log`).
The world offers four moments of any kind (first words to kindergarten) and the word cells attend to the
one with the most learning progress (two traces, fast and slow, predict the brain's own surprise from the
echo of the utterance; where the fast one is lower, surprise is falling).

| at 15,000 attended moments | first words | two words | preschool | kindergarten | attention (W1 / W2 / P / K) |
|---|---|---|---|---|---|
| curious | 0.23 | 0.47 | 0.09 | 0.12 | 0.17/0.47/0.19/0.18 → 0.23/0.40/0.19/0.17 → 0.24/0.34/0.23/0.20 |
| uniform (no preference) | 0.20 | 0.47 | 0.09 | 0.11 | 0.25 each |
| staged schedule (first words, then two words) | 0.46 | 0.08 → 0.49 at 20,000 | 0.01 | 0.01 | by schedule |

So far: attention does go first to what is learnable fastest (yes/no and counting: 47% of attention in the
first 5,000 moments, falling as they saturate, first words rising), but it is a tilt, not an order of stages,
and it learns no better than attending at random. The staged schedule is far ahead on first words (0.46
against 0.23): half of an unstaged world is preschool and kindergarten talk that the word cells cannot use
yet and that fills them with units (2,500 cells against 280). Not a result to build on yet; the gates stay.

**One life was killed for lack of memory** (seed 0, at 15:00, while four probes ran beside the three lives)
and resumed from its checkpoint at 25,000. Seeds 1 and 2 were restarted at 30,000 to pick up the judge fix
(docs/JUDGING.md). At 30,000: two words 0.41–0.42, first words back to 0.40–0.43.

## 2026-11-11: the lives stop at two words; why L3 answers text with the last word

**Lives (word cells, 3 seeds).** All three stopped at two words after 100,000 moments there: 0.41, 0.41, 0.43
against 0.5 (first words held at 0.41–0.43, echo fell to 0.68–0.91, preschool 0.02–0.06). Offline the word cells
alone reach 0.50–0.51 on the same stage (third seed in, docs/AREAS.md); in a life, with the routes around them,
0.41–0.43.

**Kris tried L3 with text** and got the last word back every time. Diagnosis in docs/CONVERSATION.md
(`experiments/echo_diagnosis.py`). In short: at L3 the copy route speaks in 73–97% of text utterances; the world
had taught exactly that (echo: reply = last word, always; first-words text lessons: 35%); half of the habit is a
recency weight of 0.75 per word that I hand-set in milestone 3 (now `SpeakingBrain.recency`, unchanged, to be
replaced), which was worth +0.11 on first-words text items when the stage was passed; a parrot of the last word
scores 0.33 / 0.43 on first- / two-words text tests. The same brain at 115,000 answers 76–86% from its word cells
and says the last word as often as the lessons do. But with the eyes closed the word cells are no better than the
parrot: text is the weak side of the design (a heard word means only itself; no message; three routes chosen by a
confidence that does not tell right from wrong; no conversation before the two-words gate).

**Proposals** (same file): A the world (parrot baseline beside every text score, lessons rebalanced, greetings and
turn-taking from first words), B heard words bring back what was seen with them (word cells' visual synapses
working downwards; coincidence in visual neurons for "is there a…"), C one stream instead of three routes and no
hand-set recency, D inner states so that there is something to say. Nothing built yet: waiting for Kris.

**Housekeeping.** The offline queue of 11-10 was killed at 15:59 by its memory cap (two probes in one 3.6 GB unit):
curiosity ended at 20,000 moments (curious 0.23 / 0.45, uniform 0.23 / 0.47; conclusion unchanged), the third seed
of the mixed table was rerun today. health.py watches lives, not probes: a probe's death went unreported.
The preview (kid-a, port 8788) now also has L4 "two words (still learning)": the 115,000-moment brain, marked as
not passed.
