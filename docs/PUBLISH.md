# Is there a paper here? (assessment, 2026-11-19)

Kris asked whether what exists is relevant enough to publish on arXiv or in a journal. This is my assessment after
two rounds of literature search (reports/Backprop free developmental learning survey.md; research_notes/Relatives
and publishability 2/: closest relatives read in full, exemplar papers and venues, the literature on judging
answers). It is a judgement, kept up to date by the loop (docs/LOOP.md).

## Short answer

Yes, there is a paper, and it is not ready. What exists today would be accepted as a poster or a two-page abstract
at a developmental or NeuroAI venue. For arXiv plus a journal (TMLR is the fit), three to five weeks of machine time
on controls are missing, most of all one controlled experiment on a public benchmark. Nothing found in either
search does what this brain does: name held-out real photographs with no backprop anywhere, each moment seen once.

## What is ours to claim (and how firm it is)

| result | number | firm? |
|---|---|---|
| Single pass, local rules, real photographs: held-out naming among 16–25 names | 0.52 (3 seeds), chance 0.05–0.09 | firm on our own pictures; no public benchmark yet |
| The same shape trained by backprop on the same moments | 0.39 after one pass, 0.50 after five | lightly tuned (one learning rate); must be tuned for one pass, and a replay version added |
| What the word cells could not use: decorrelation between cortex and word cells | 0.39 → 0.52 (3 seeds); a ridge on the same code 0.56 | firm; the decorrelation is computed in batch (a debt) |
| Fast and slow memory: naming a picture seen once | 0.9 with the episodic store, 0.1 without; another picture of the kind 0.0 | firm (3 seeds); expected by theory; needs the same store on raw and backprop features |
| One brain through babbling, echo, first words and two words | 3 of 3 seeds | weak as evidence: the stages are ours, the passes were made with a hand-wired drive and a judge that taught mistakes; three clean lives started 2026-11-19 |
| Honest negatives | old cortex's development worse than random filters; a second layer +0.01; dendritic branches; replay did not protect; no new-word bias; text answers no better than a parrot; preschool not passed | firm, and an asset |
| Method | a retention gate on a behaviour that was not a target; a model judge that taught the learner its mistakes; a world that silently reverted | worth a section: nobody reports these |

## Where it sits

- **Closest in spirit**: the assembly-calculus language models (Hebbian, no backprop; toy input, pre-formed
  "vision") and the Berlin brain-constrained Hebbian models (fast mapping after a babbling stage; six words as random
  patterns). Both are proofs of concept on made-up input. Ours is on real photographs and adult-written text.
- **The comparison a reviewer will reach for**: BabyCL (June 2026), the child's-view contrastive model trained in
  one chronological pass: 27.5 on a four-way choice (chance 25) naively, 43.4 with replay buffers holding 60% of the
  stream, 57.3 offline with 400 epochs. It says one-pass learning is hard for backprop, which is our niche.
- **The warning**: "Alignment Without Binding" (workshop, 2026): strictly local credit fitted image–caption pairs
  and barely transferred; a frozen random encoder did better. We need the random-filter row in every table.
- **What the field accepts** (twelve exemplars read): 3–5 seeds with spread, a same-shape backprop baseline, an
  ablation table, at least one public benchmark, stated failures. Small teams and single authors do get in (TMLR
  2026 has a single-author controlled delta-rule study). A small Hebbian forgetting paper from a university team
  was rejected by TMLR the same year.

## What the paper is

Not "an alternative to backprop" (the scaling evidence says no) and not "a model of the child" (our input is not a
child's). It is: **what each part buys in a learner that sees each moment once and uses only local rules**, in two
halves.

1. **A controlled core on a public benchmark.** One stream, one pass, accuracy against samples seen, five seeds:
   - the learning rule: ours, against online backprop of the same shape tuned for one pass, with and without replay;
   - the readout on the same features: word cells, nearest class mean, streaming discriminant analysis, ridge;
   - the features: developed filters, random filters, with and without decorrelation;
   - the episodic store: on and off, also on raw and on backprop features (does the dissociation need our cortex?).
2. **A staged life with the same parts**: three to five clean seeds through first words and two words, scored above
   the blind floor, with the observations (echo fading, yes bias, the new-word bias absent) and the failures
   (earlier stages lost at a stage change; text at the parrot's level; preschool).

## What is missing, in order

1. The public-benchmark experiment (CIFAR-10 and CIFAR-100 as one-pass streams; all offline; days, not weeks).
2. The backprop reference tuned for one pass (learning rate, batch size), and with replay at matched updates.
3. Gradient-free readouts on our features (nearest class mean, streaming discriminant analysis).
4. An ablation per organ in lives (relay, episodic store, looking, match neurons, growth, chooser).
5. The same lessons in shuffled order.
6. Five seeds for every headline number.
7. Forgetting reported the standard way (backward transfer), with a small-rehearsal baseline.
8. The decorrelation learned online by a local rule (or stated plainly as computed in batch).
9. A person's labels on the judge's audit set.

## Where and when

- **Now, as it stands**: nothing archival. A two-page CCN abstract (due 1 April 2027) or an ICLR 2027 workshop
  paper (lists out 29 November 2026, papers due about 1 February) would likely be accepted and are compatible with a
  later journal paper.
- **When 1–6 exist**: Zenodo snapshot of code and data; arXiv in cs.NE (a personal endorsement is the gate: write
  individually to a few authors of the papers we build on, with the draft and the code); TMLR (median about four
  months to publication; near even odds in my and the searcher's judgement).
- **Not compatible with TMLR**: ICDL full papers and CCN eight-page papers are archival. CogSci's six pages
  (due 1 February 2027) is a grey area.
- **Disclosure**: the paper needs a section saying that an AI assistant wrote the code and ran the experiments,
  what Kris decided and verified, and that every reference was opened by hand. arXiv's section chair has announced a
  one-year ban for hallucinated references; the notes mark which numbers were verified.

## My recommendation

Do the controlled core first (it is cheap and it decides whether the efficiency claim survives a tuned baseline),
keep the clean lives running beside it, and decide about venue when the table exists. If the tuned one-pass
backprop baseline catches the brain, the paper becomes the fast/slow dissociation plus the staged life and the
negatives, which is still a workshop paper and an honest preprint, not a journal paper.

## Update, 2026-11-20: what the first benchmark seed does to the claims

(CIFAR-10 as a one-pass stream, seed 0: docs/VISION.md, last section. One seed; the tuned backprop runs are not in.)

- **Gone as a claim: "our learner is the best without gradients".** On the same code streaming LDA and ridge are 2
  to 5 points above the word cells (0.74 against 0.69 after 50,000 pictures). The word cells are an online, local
  approximation of what those compute with a matrix inverse; that is the honest sentence.
- **Gone as a selling point: the cortex's development.** Random filters on the same decorrelated windows do as
  well (0.691 against 0.686). What matters in the visual path is the decorrelation (windows, and the relay: +10
  points for the word cells), not the Hebbian development of the kinds. The paper must say so and carry the
  random-filter row everywhere.
- **Standing, for now: single-pass efficiency against backprop of the same shape** (0.62 against 0.40–0.48 after
  10,000 pictures in the first three settings). It waits for the rest of the tuning grid and for replay.
- **Standing: the decorrelating relay** as the one architectural finding that transfers to a public set.
- **To be measured on the benchmark:** fast and slow memory with a class held back (`bench_newclass.py`).

So the paper's centre of gravity moves: from "a brain that learns without backprop" to **"what a single-pass
local learner needs: decorrelation at two places and a fast store beside slow weights; what it does not need:
developed filters; and what it still cannot do"**, with the staged life as the second half. It is a smaller claim
and a more defensible one.

## Update, 2026-11-20 (later): the aim is an arXiv preprint; and what the benchmark is for

Kris: "it could be just an arxiv publication right?" Yes. A preprint needs no reviewer; it needs (1) a personal
endorsement from an established arXiv author in the category (the one real gate for an unaffiliated first
submission), (2) to read as a finished research article (moderators decline drafts; versions are permanent),
(3) the AI-use statement, (4) every reference opened by hand. For it to be worth an endorser's name it should carry
three seeds on its headline numbers, the same-shape backprop reference with replay, the random-filter rows and the
negatives. That is what the running queue and the two-words lives produce; no further scale is needed.

Kris, the same day: "NEVER FORGET we dont want to hack performance for the sake of it we want to build slow organic
wins." For the paper this settles what the benchmark is: a ruler. Its numbers are reported as they fall; nothing
in the brain is changed to move them (no more filter kinds, no tuning to CIFAR). What the paper offers is how an
organic learner behaves and what each part does, measured honestly, not a score.

## Update, 2026-11-21: three seeds, and the control that moves the claim once more

- Three seeds hold (VISION.md): word cells through the relay 0.687 ± 0.005; one-pass backprop of the same shape
  0.616 ± 0.023 (0.688 with four replayed pictures per new one); random filters 0.693; streaming LDA 0.739.
- **A gradient softmax readout on the same relayed code does as well as the word cells** (0.70 against 0.69, two
  seeds so far). So the efficiency claim is not "a local rule beats backprop": it is **"fixed, decorrelated features
  read by one layer of local synapses learn more from one pass than the same shape trained end to end"**, and a
  delta rule on one layer is gradient descent on that layer. Written into the draft's abstract and first claim.
  This is a known direction (random features with a linear readout); what is ours is the measurement inside a
  developmental learner, the two places of decorrelation, the fast store beside it, and the staged life.
- The draft is docs/paper/DRAFT.md. Pending in it: the readout control's third seed, the ablation lives, the
  related-work section with every reference opened by hand.

## Update, 2026-11-23: where publishing stands

- **The paper**: docs/paper/DRAFT.md, second draft, rewritten for readers after three independent readings; title
  "Organic Learning: Small-Scale Architecture Experiments Without Backpropagation" (Kris's; the term defined in the
  introduction; the phrase is the title of US patent 10,846,592, to be cited). Built to PDF by docs/paper/build.py
  (15 pages, five figures, an appendix; 26 recent papers cited after the survey of 2026-11-23, docs/RESEARCH_RECENT.md). An explainer page for Kris: docs/paper/explainer.html.
- **What a hostile referee found and the logs confirmed** (VISION.md, 2026-11-23 18:00): both whitening steps are
  batch; like for like (no relay) backprop wins 0.616 to 0.591; streaming LDA needs no relay; the life repeats its
  lessons; one number was tuned. The draft says each. **The claim is now: a decorrelated code, and not the local
  rule or the developed filters, carries the single-pass advantage; shown with the controls that could have
  refuted it.**
- **Owed before sending** (docs/LOOP.md, queue D): backprop with the relay step (running); the local lateral
  network on the whole stream; all 10,000 test pictures; a life with no going back; three seeds of the answering
  times; a person's labels on 200 judgements; picture licences for the examples figure; every reference opened by
  hand (docs/paper/REFERENCES.md); the author line and the AI-use statement in Kris's words.
- **arXiv**: Kris's account needs an endorsement for cs.NE (docs/paper/ENDORSEMENT.md; the code is kept out of this
  public repository). A former coauthor with computer science papers on arXiv is the likeliest endorser. Licence:
  CC BY 4.0.
- **Zenodo**: Kris's account is linked to ORCID; a DOI is to be reserved in a draft record, nothing published until
  the paper is ready; then two linked records (the PDF; the code and logs from a GitHub release).

## Update, 2026-11-24: where publishing stands

- **The paper**: 16 pages. New since the last update: the like-for-like comparison with backpropagation is closed
  (with the relay step in front of both, backprop 0.688 ± 0.005 and the word cells 0.687 ± 0.005: level; a relay
  that tracks the stream and a wider search of its settings found nothing better); a subsection on looking one
  place at a time (three seeds: a learner that looks where the heard words pull answers as well as one handed
  every place at once); a fourth mistaken assumption (that reward could teach the eye what to trust; the
  shuffled control undid a result we had already written down). **Draft 7 (17 pages) sent to Kris by email on 2026-11-24 21:06**, with the section
  "Giving the cortex what a cortex has" (normalisation, blurred start and the sparse layer on three seeds; the
  drift stage on one, marked pending).
- **Owed for that section**: three seeds each of divisive normalisation, of a second stage that learns from the
  eye's drift, and of a blurred start (seed 0 of each is read, VISION.md 2026-11-24; seeds 1–2 running); each
  beside the same-shape backprop and the streaming baselines; then the sparse expansion (queue E 29f, running).
- **Still owed before sending** (unchanged): the local lateral network on the whole stream; all 10,000 test
  pictures; a life with no going back; three seeds of the answering times; a person's labels on 200 judgements;
  picture licences for the examples figure; every reference opened by hand (docs/paper/REFERENCES.md, six more
  rows since yesterday, none opened); the author line and the AI-use statement in Kris's words.
- **arXiv and Zenodo**: as on 2026-11-23; nothing uploaded.

## Update, 2026-11-25: where publishing stands

- **The paper**: the drift stage's row and paragraph are filled with three seeds (the rule gives back half of the
  tolerance a second stage loses and changes nothing on the stream); its pending mark is gone. Draft 7 is the
  last one sent; draft 8 goes when one of the two items below changes what the paper says.
- **Two items that may change the paper's words** (both running, VISION.md 2026-11-25):
  (1) *the relay by a local circuit* (a published interneuron rule): its resting point is as good as the batch
  relay with no hand-set constant; whether the online rule gets there in a stream is being read on three seeds.
  If it does, "two batch stand-ins" becomes one. (2) *the published soft winner-take-all rule, unchanged*: in its
  authors' measure in small it replicates (0.616 developed against 0.515 as born); its reading in our measure is
  running. **The paper's sentence "developed filters do no better than random" is about our hard rule and must
  say so**, whatever the stream shows; if the soft rule is ahead in our measure too, the section is rewritten.
- **References to add as unopened when cited**: Lipshutz, Pehlevan & Chklovskii 2022; Duong et al. 2023a, 2023b
  (the relay circuit); Journé et al. 2023 and Moraitis et al. 2022 (the soft rule); Tobler, Fiorillo & Schultz
  2005 and Louie & Glimcher (the reward's error against its usual size).
- **Still owed before sending**: as on 2026-11-24, less the drift stage's seeds.
- **arXiv and Zenodo**: as on 2026-11-23; nothing uploaded.

### Update, 2026-11-25 04:11
- **Draft 8 (18 pages) sent to Kris.** Both items of the last update changed the paper:
  (1) the soft rule on three seeds: the abstract has a sentence, and the section is now "Our Hebbian development
  did nothing for the learner" with the three seeds at 10,000 pictures; (2) the relay circuit on three seeds:
  the abstract's sentence on the batch steps and the section "The relay, learned locally: two attempts".
- **New pending mark:** the whole stream on the soft layer with backprop of that layer's shape
  (`organic-softbase1`, about eight hours). When it is in: the benchmark table gains the soft layer's rows, and
  the headline comparison (abstract, "The local learner beats one-pass backpropagation", "What we cannot claim")
  is rewritten on whichever layer is the paper's learner. **Until then the headline is on our cortex and says so.**
- **Reference added, unopened:** Lipshutz, Pehlevan & Chklovskii 2022 (title and venue to be checked on the
  page). Journé 2023, Moraitis 2022 and Duong 2023a/b were already in the list. Not yet cited, so not yet added:
  Tobler, Fiorillo & Schultz 2005; Louie & Glimcher.
- **A caution for the reader of the draft:** the circuit's numbers are from blocks of 50 pictures and a matrix
  solve for the settled activity; the paper says both.

### Update, 2026-11-25 10:50
- **In the draft since draft 8:** a paragraph on the soft rule taken apart on three seeds (the losers' unlearning
  does the work; the division by the layer's largest change is not local and neither local stand-in works). No
  new reference is cited by it. Draft 9 goes to Kris when the soft layer's whole-stream rows are in.
- **The pending mark stands** (seed 0 complete, seed 1 begun, about 16:00 for the rest). What seed 0 says, so that
  the rewrite is not a surprise: end-to-end backprop of the soft layer's shape 0.547 (0.597 with the fixed
  relay) against word cells + relay 0.729; **but a softmax readout trained by gradient on the frozen developed
  filters through the relay reaches 0.737, over the word cells**, as streaming LDA does (0.743). On our cortex
  that same row was level with the word cells (0.694 against 0.693). The headline has to be said as it is:
  local filters with any one-pass reader beat one-pass backprop of the same shape; our own reader is not the
  best of the readers.
- **Not in the paper, and not to be until they are more than one seed:** the BCM layer (independent cells end as
  ten filters; under the layer as born in the stream) and SAILnet (one filter on raw windows; 98 different
  filters of 256 on our cortex's windows, stream reading pending). If either enters the paper, its references
  are: Intrator & Cooper 1992 and Blais et al. 1998 (opened); Bienenstock, Cooper & Munro 1982 (reference
  verified, text not opened); the Plasticity simulator as software, with the date read; Zylberberg, Murphy &
  DeWeese 2011 (preprint opened, **journal pages to be compared**) and its code; Földiák 1990 (opened).
- **The photo world** stood still for a day (a free model withdrawn); mended (docs/WORLD.md). Nothing in the
  paper depends on it, but the lives of the next generation will start in a world whose photo questions are
  partly written by a different adult: one more reason for the frozen-world question put to Kris.
- **arXiv and Zenodo:** nothing uploaded.
- **2026-11-25 12:59: a caution on two of the paper's sentences, pending three seeds.** The benchmark shows the cortex
  CIFAR blown up from 32 to 64 pixels, and a 5 × 5 window of a blown-up picture holds 22 directions where a
  real picture's holds 47–48 (`experiments/upsample_probe.py`). On seed 0, at CIFAR's own size, our hard rule's
  development is worth three points (0.656 against 0.627), where the paper says it "did nothing". If seeds 1–2
  agree: (1) that section says the finding was on blown-up pictures and gives the native-size rows; (2) the
  sentence comparing our cortex (0.620) with the soft layer (0.689) says the two looked at different sizes,
  or gives our cortex's native-size number beside it; (3) the methods say plainly that the benchmark's
  pictures are enlarged to the eye's size. **A decision for Kris then:** whether the paper's benchmark stays
  "the learner as it lives" (64-pixel eye, CIFAR enlarged) or moves to the pictures' own size.

- **2026-11-25 14:55: the soft layer's table is in the draft** (new section "The same contest on the better layer",
  ten rows, three seeds each: word cells + relay 0.730 ± 0.004; backprop of the layer's shape 0.562 ± 0.013, with
  the relay 0.606 ± 0.008; gradient readout on the frozen soft filters + relay 0.739 ± 0.003). The old pending
  mark is gone; a new one names three rows still running (the layer as born on the whole stream; backprop
  started from the soft filters; the frozen readout without relay at the layer's own exponent). **The abstract
  and the title sentence are unchanged**: the caveat (the soft layer developed on 50,000 other unlabelled
  pictures) cannot be resolved before the row "backprop started from the soft filters" is in. Draft 9 goes to
  Kris when the as-born rows are in (this evening); the abstract is reworded after softbase2.
- **2026-11-25 15:55:** the Setup of Experiment 1 now states that the eye is 64 pixels across and CIFAR pictures are
  enlarged to it by bilinear interpolation (item 3 of the 12:59 caution; it was true whatever the native-size
  seeds say, and the draft had not said it).
- **2026-11-25 16:55: draft 9 sent to Kris** (20 pages): second benchmark table (soft layer; as-born rows in on three
  seeds: word cells + relay 0.630 ± 0.004, without 0.503 ± 0.010), the three-seed dissection, the eye's size in
  the Setup. Pending in it: backprop started from the soft filters; frozen readout at the layer's exponent
  (softbase2). Abstract to be reworded after softbase2 and the native-size control.
- **2026-11-25 18:55: the native-size control has three seeds and they agree** (development by our hard rule: +0.023
  for the word cells behind the relay, +0.034 for ridge, at CIFAR's own size, 10,000 pictures). The section
  "Our Hebbian development did nothing for the learner" is true only of enlarged pictures and will be reworded
  with both sizes side by side when the enlarged rows on the same 10,000 pictures are in (tonight). The
  abstract's "random filters do as well as the Hebbian filters we had carefully developed" needs the same
  qualification. Draft 9 (sent 16:55) still has the old wording; the email said so.
- **2026-11-25 21:35: the paper's section on our development now shows both sizes** (three seeds: enlarged −0.022 /
  +0.009, own size +0.023 / +0.034 for word cells / ridge behind the relay), the soft-layer comparison is
  corrected (0.689 against 0.649 at the same size) and the abstract's sentence is qualified. **Still to do,
  following Kris's rule 10 (real pictures of all kinds):** the photo stream becomes the vision evidence beside
  CIFAR-10 when its table and its backprop reference are in; the title of the section ("did nothing") and the
  list of mistaken assumptions (the enlargement is a fourth) are reworked then; the "658 near-copy pairs"
  sentence is checked against the 257–282 measured today. Draft 10 after that.
- **2026-11-26 01:40: the soft layer's section is complete** (14 rows on three seeds; backprop handed the developed
  filters 0.703 ± 0.004 against the word cells' 0.730 ± 0.004 and 0.739 with the filters frozen; the abstract
  says 73% / 56% / 70% and that most of the lead was bought with unlabelled pictures). Also in since draft 9:
  the two-size table, the SAILnet paragraph (three seeds), the Setup's sentence on the eye. **To come before
  draft 10:** a section for the photo stream (rule 10), with its backprop reference; then the title of "did
  nothing", the list of mistaken assumptions and the 658-pairs sentence are revisited together.
- **2026-11-26 09:15: a section on real photographs is in the draft** (33 words, COCO crops and Commons at the eye's
  size; three seeds of ours, one seed of backprop: word cells + relay 0.446 ± 0.006 against backprop + relay 0.462;
  level without the relay, 0.389 against 0.387; development helps ridge and streaming LDA by 2.5 points and the word
  cells by nothing). Pending in it: backprop's seeds 1–2 and its widened tuning. Draft 10 after those, with the
  development section's title and the list of mistaken assumptions revisited.
- **2026-11-26 19:20: the photo section has its explanation and most of its reference.** The nearest class mean
  (three seeds) loses two points from development where ridge and streaming LDA gain two: the developed filters'
  worth lies in the code's second moments, which a first-order one-pass reader cannot take (written into the
  section, with the two explanations ruled out: the relay's sample size and its floor). Backprop's widened tuning
  found nothing better; seed 1: 0.464 with the relay, 0.390 without (seed 0: 0.462 / 0.387); seed 2 running. The
  658-pairs sentence now names its threshold (0.8; the table counts 0.9). Draft 10 when backprop's seed 2 is in,
  with the "did nothing" section's title and the list of mistaken assumptions revisited.
- **Not for this paper** (a second paper, or a later version, if they hold): the two senses linked by Hebb's rule on
  Commons video (true sound 60–64% against another video's on three seeds; the claim that sight and hearing together
  name a video better than sight did not hold on the third seed), the ear that hears sound (111 word-like units on one seed since 2026-11-26 23:10, common words only), the stream brain with a vocal tract
  (babbling learns an auditory-motor map; heard vowels draw near imitations, three seeds) and the order-vs-shuffled
  video probe on CORe50 (done 2026-11-27: order teaches neither second stage anything, three seeds; the whole-frame
  code is ruled by the scene; an eye on the held object lifts the same object across sessions from 0.12 to 0.165 on
  three seeds, but the word cells do not take the gain where the ridge does. Found why on 2026-11-27, three
  seeds: not the photo section's first-order reader (the means take the gain), but the relay, which had been evened
  out on COCO; settled again on the videos' frames the cells' rule takes the gain in full, and a relay circuit that
  keeps learning along the stream gives half of it. This bears on the paper's relay paragraph: the batch relay is a
  stand-in that only holds in the world it was settled in; one sentence there, citing the control on the photo
  benchmark, when the next draft is made. Also not for this paper: the stream brain's eye with pursuit, 0.137
  against the whole frame's 0.118 on three seeds; read beside the whole view, that eye's fixation adds three points
  of naming with relay circuits and nothing batch, 0.387 / 0.386 / 0.394 against 0.357 / 0.352 / 0.361, said
  before it ran, 2026-11-27 15:19). **A negative to keep on record for that later paper** (2026-11-27 14:24–15:19,
  seed 0): the text-free ear's units do not find a caption's photograph (recall at chance); the eye's code and the
  Hebb link do from written words (R@10 0.11–0.15, a measure only); the ear holds the common words only, and two
  thirds of a word's trace is lost between voices. **And its other half** (16:41; **three readers agree, 17:33:** R@10 0.048 / 0.065 / 0.065, 72–92% of written words through the same link): an
  ear that grows up in one voice finds the photographs from its own sound kinds (R@10 0.048 against 0.067 from
  written words through the same Hebb link, shuffled 0.005) and hears rare words. If three readers agree, this is
  the opening result of the second paper (speech grounded in sight with no text and no backprop, starting as an
  infant does, in one voice), with the paradigm's visually grounded speech as its reference row. **Second-paper
  notes since (2026-11-27 18:30–21:04):** the lexicon does not carry to a voice never heard (R@10 0.033 / 0.013) and a
  new link does not mend it; two voices' kinds match as the same written word through sight 20–30% of the time
  (chance 2%); and **the ear learns in one pass** (kinds and link together, a caption and its photograph once):
  level with the two-stage ear at 5,000 captions or above (0.047 / 0.077 against 0.048 / 0.065) and 0.057 / 0.090
  at the end on two readers, control at chance; **third reader 0.095 (23:35): three readers 0.057 / 0.090 / 0.095.**
  With only the past (bands against the last 2 s of sound; the same organ runs on a 10 ms clock and gives the very
  same bags, `organic/hear_stream.py`) the second reader reaches 0.070 against 0.090 (23:41); **adapting within
  half a second: 0.046 / 0.089 / 0.089 on the three readers against 0.057 / 0.090 / 0.095 known whole (2026-11-28
  02:24).** The relay as a circuit: 0.082 against 0.090; **both at once, nothing in the ear fitted in a batch but
  the hearing cortex below: 0.079 (03:24, one reader). The circuit is at rest after three minutes of sound and
  follows a new voice within one, forgetting the last as fast (03:45). Born random with the brain inside the
  stream brain it ends where a finished relay ends (0.055 against 0.061, not told apart; 04:30). Two voices in
  one life (05:27, 06:30, 07:37; three pairs of readers, one seed each): with the circuit the second voice is
  learned about as well as alone (0.95, 0.73, 1.02 of alone; level by median rank in all three) and the first
  is mostly kept (1.00, 0.74, 0.94); with a relay fitted on the first voice the second ends at 0.41, 0.66,
  1.04 of alone: the fixed relay's harm goes with how unlike the voices are. The kinds divide between unlike
  voices (overlap of use 0.16, readers 1 and 2, fixed relay) and are shared and moved between like ones (0.48,
  readers 2 and 3, circuit). Needs seeds before it is a claim. The hearing cortex born with the life too
  (06:39, 07:51): 0.032 / 0.048 / 0.059 / 0.072 / 0.086 at 1,000 / 2,500 / 5,000 / 7,500 / the end against
  0.032 / 0.040 / 0.063 / 0.071 / 0.079 developed first, control 0.008: an ear with nothing prepared, each
  sentence heard once, ends level with the prepared ear (0.090). On the 10 ms clock inside the stream brain
  0.033 / 0.060 against 0.039 / 0.061 kept (08:58). Reader 1 is at 0.068 at 7,500 (0.055 prepared); readers 1
  and 3 to the end, and seeds, before this is a claim. If it holds on three readers this is the second paper's
  spine: nothing in the ear is fitted, staged or scheduled.** The link in a stream (traces of a second, what is in view):
  0.075, the caption bag's number; inside the stream brain 0.061 at 5,000 captions against 0.069. Typed letters,
  runs of 3 and 4 hashed, no words cut: 0.093 against 0.088 for written words; the one-voice ear is at that
  ceiling. A live page runs these organs on a camera and a microphone (docs/LIVE.md). Queue 29e ended: replay of
  rewarded moments, nothing on three seeds. Kris may present the work to neuroscientists in about two weeks; the artifact
  (https://claude.ai/artifact/NLZYiDC19SLy3UHpsvRHwL) carries the parts, their stand-ins and checked references.
- **2026-11-27 15:26: draft 11 emailed to Kris** (22 pages). One change: a paragraph at the end of "The relay,
  learned locally" (a batch relay fitted on photographs does not hold on CORe50's videos: 131–137 effective
  directions against 511–534 at home; the word cells miss a better code that ridge takes; fitted again the cells'
  rule takes the gain in full, the learning circuit half of it; the photo benchmark is the control; three seeds),
  a clause in Limits, and Lomonaco & Maltoni 2017 in REFERENCES.md (to open by hand). Pending marks unchanged.
- **2026-11-26 21:55: draft 10 emailed to Kris.** The photo section is complete on three seeds (backprop + relay 0.463
  ± 0.001 against the word cells' 0.446 ± 0.006; level without the relay, 0.392 against 0.389; the word cells ahead
  early), with the nearest-class-mean rows and the second-moment reading; the development section retitled "What our
  Hebbian development is worth" with both sizes; "What we got wrong" now has five assumptions (the enlargement added;
  the abstract had said three while the section listed four).
- **2026-11-28 10:08: draft 12 emailed to Kris** (12 pages, about 4,700 words, nine figures), rewritten to his brief
  of 09:44 (VISION.md 09:46): the words "organic learning" (the method: five commitments) and "organic
  intelligence" (the aim; "we have not built one"); "it was the code, not the rule" gone; one figure a claim;
  the real-time work in. **This makes one paper of what these notes called two**: seeing in one pass and who
  earned the win; an ear born with the life (three speakers, one seed each); a second voice; the 10 ms clock and
  the live page; the staged childhood as one section that says the real-time learner has no stages; six wrong
  assumptions (the sixth: that the ear had to be prepared). Draft 11 is kept whole as
  `docs/paper/SUPPLEMENT.md` (every table, control and setting) and the paper points to it. New figures:
  `experiments/paper_figures12.py` (fig_organism, fig_credit, fig_ear, fig_voices, fig_clock). **Pending in it:**
  seeds for the hearing and two-voice results. **To check by hand (REFERENCES.md, five new rows):** the SpokenCOCO
  paper and Harwath, Torralba & Glass 2016 (both from memory), Dean et al. 2005 and Rabinowitz et al. 2011
  (identifiers checked, text not opened), and the note that "organoid intelligence" is another field's name
  (from memory). The email said "four references from memory" and named three: three is right. **A caveat the
  draft states and that needs a check:** the visual cortex was developed without labels on COCO photographs
  that may include the hearing test's photographs. Kris's title is kept with the second word added; two others
  are in the note at the top of DRAFT.md. Nothing uploaded anywhere.
- **2026-11-28 12:29, for the next draft (13):** the born ear on reader 2 has three seeds, 0.086 / 0.091 / 0.077
  (mean 0.085; controls at chance): the abstract's "one seed so far" becomes "one seed for readers 1 and 3, three
  for reader 2", and fig_ear's lower panel can carry the seeds. Two voices with the hearing cortex born too (two
  pairs with reader 1): the same picture as with the prepared cortex (VISION.md 11:45, 12:29). The live page now
  hosts a raised brain (a childhood of one reader's captions on the clock; LIVE.md decision 22): the section "On
  the clock" should say so when the childhood has ended and its last reading is in. Sleep replay of every
  moment: nothing on three seeds (the section "What did nothing" already says replay did nothing, awake and
  asleep). The survey of turn-taking (docs/RESEARCH_TURNS.md) is not for this paper until a mouth with a drive
  has been measured.

- **2026-11-29 00:42, for the next draft (13), from the night of 28–29 November.** The paper must change in
  substance, not only in numbers, and the draft goes to Kris when these are in it:
  1. **A section "What it does when you use it"** before any claim about the ear: the page exam
     (`experiments/page_exam.py`; VISION.md 22:58, 23:07). Typed word 0.90, typed question 0.50, the raising
     voice's unheard captions 0.52, other voices' captions 0.21, a stranger's single word 0.18 (chance 0.15–0.17),
     no answer in words. Every retrieval number of the present draft belongs to the third of these and the draft
     must say so where it gives them. The household of thirty voices: 0.20 for everyone.
  2. **Where a stranger's word is lost** (VISION.md 22:53, 22:56, 23:25): in the cochlea's pattern 0.54 (0.75
     with gain control and five-band smoothing), in the ear's learned code 0.47, at the one-winner sound units
     0.19 (0.34 read as a set of a hundred). A figure: the five stages as bars.
  3. **The diet** (VISION.md 00:11, 00:38), if the three-seed speaker-disjoint run holds: six layer designs leave a
     stranger's single word at chance; a word said alone with its thing in view, about one caption in ten, takes
     it to 0.65 and strangers' captions from 0.20 to 0.41. This is the paper's most transferable finding so far
     and wants its own figure (the six designs flat, the diet's step) and the infant literature beside it
     (docs/RESEARCH_PAGE_GAP.md B: 9% isolated words; the references there are marked by how they were read and
     most are abstracts: every one to be opened before it is cited).
  4. **Structure that comes about by use** (VISION.md 19:49 to 22:04): the layer of chance-born units with
     homeostasis, links overproduced, pruned by relative use and turned over (0.077 against 0.089 over a life,
     three seeds; held on two other readers); the turnover that closes by itself, said as agreeing with biology
     in direction only (docs/RESEARCH_HOMEOSTASIS.md D). And the fault of 17:33–19:30 (an inhibition that never
     came to rest) belongs in the methods as what "print the residual before the score" came from.
  5. **Order** (VISION.md 22:30, 23:04): one-back Hebbian links between sound units place the next unit among the
     first ten of 1,024 for 22% of held-out steps against 1.6% for a control that ignores order.
  6. **The eye is a clock** (VISION.md 00:33): on filmed speakers the face is in the eye's window 0.74 of the
     time in stays of 0.45 s; the mend and its reading when it is in. Sound in step with sight as a pointer to
     the speaker: weak at this size (65% of clips), reported as that.
  7. Three surveys to cite from, each with its unverified list: RESEARCH_BIO_AI.md, RESEARCH_HOMEOSTASIS.md,
     RESEARCH_PAGE_GAP.md. Speech Commands (Warden 2018, CC BY 4.0) is used to examine only and must be named.
- **2026-11-29 03:16, draft 13 built and sent to Kris** (13 pages, ten figures): items 1 to 3 of the list above are in
  it as one section, "When a person uses it", with Figure 7 (`experiments/paper_figures13.py`); the abstract has a
  fourth result; Limits says the page failed the one person who has used it. **Still to write in** (items 4 to 7):
  the layer whose wiring comes about by use, the ordered links, the eye's exam and the hold, the three surveys'
  citations. Three references added to REFERENCES.md for the new section, none opened by hand. The childhood with
  the normalising front end is marked [pending] in the text.
- **2026-11-29 07:42, a correction draft 14 must carry.** Draft 13's section "When a person uses it" ends on the
  brain that "finds the teacher's word 64 times in 64, and loses nothing it could do before". True of that exam, and
  it leaves out what was found four hours later (VISION.md 07:15 to 07:42): that brain learned a name because its
  added units' links were empty; as it lives the same naming falls (0.69 after half an hour of speech heard; 0.34
  in a brain ten hours old), and a fast link beside the slow one is what restores it (0.92 to 0.97; a memory of
  minutes, faded to the slow link's level after about twenty). The section should end on that: two learning
  systems, the second not yet joined to the first by any consolidation. Kris was told in night report 4.
- **2026-11-29 09:49, draft 14 built and sent to Kris** (14 pages, ten figures): the correction of 07:42 is in ("When a
  person uses it" ends on the fading and the fast link); a new section "The parts, built to change and examined as
  used" (sound units by use, order, the eye's exam and code, the second layer on video); words out in "What did
  nothing"; two rows in the table of wrong assumptions. Two references added (McClelland et al. 1995; a spine
  turnover study to choose from the survey), none opened. Still to do: the three surveys' citations; a figure for
  the eye's code and for the fading, if Kris wants them.

- **2026-11-29 14:21, for draft 15** (not yet written in; draft 14 is the latest sent):
  1. **Voices** (VISION.md 12:06–12:42; docs/RESEARCH_VOICES.md): the cochlea keeps a stranger's word (0.75 nothing
     learned; 0.79 with cortical modulations); removing "the voice" hurts (the directions in which talkers
     differ carry the word too; the voice IS in the code, a speaker's other word twice chance among a clip's nearest
     tenth; the 12:38 reading "wrong neighbours are almost never the same speaker" withdrawn at 15:40); the loss is
     at one-winner sound units (0.19), graded frame units keep it
     (0.48 pooled) and still do not carry a stranger's single word to its photo without the diet (0.19; 0.62 with
     it). The section's claim: across voices the lever is what a word was met with, not the code.
  2. **Following a face** (VISION.md 12:55–): a still middle window beats the eye on "face in the window", so the
     headline is the window's middle on the face (hold 0.68, still middle 0.49); a tracker's template, pursued,
     drifts onto the ground (0.46–0.52); synchrony with the voice teaches a face-pointing look (0.51, against 0.03
     for its control) no better than motion on one face; two faces and one voice, where only synchrony can tell
     (0.61 over a second, motion 0.49): [the eye's draw from synchrony, pending].
  3. Two more surveys to cite from: RESEARCH_VOICES.md, RESEARCH_TRACKING.md; Stein and Meredith 1993, Dodd 1979,
     Kuhl and Meltzoff 1982, Lewkowicz 2010, Bolme et al. 2010 (MOSSE) to add to REFERENCES.md, none opened.
- **2026-11-29 15:45, draft 15 built** (15 pages, ten figures; sent to Kris): items 1 and 2 of 14:21 written in (a voices
  paragraph in "When a person uses it", with the correction of the same-speaker check; "Following a face" in "The
  parts"); the front-end childhood's result in place of its [pending]; two rows in the table (now ten); the abstract
  widened. Eleven references added to REFERENCES.md, all from memory, none opened. Still open: the three surveys of
  the 28th's citations; a figure for the eye or the voices if Kris wants one.


- **2026-11-30 05:35, for draft 16** (not yet written in; draft 15 is the latest sent): Kris's decision 35 (the most
  trained brain; its voice typed text; data by complexity from single words). For a section "Raised on many voices,
  answering in keys":
  1. The curriculum's data and its world-side tools (an aligner cutting single words from SpokenCOCO; captioned video;
     Localized Narratives fetched), kept on this machine, nothing published; the subtitles' sound tags ("[Music]") taken
     for words said alone, found by what the brain typed (VISION.md 04:47): a row for the table of wrong assumptions.
  2. The typed voice: the turn from the drive to call, the word chosen whole by what is in mind. A stranger's word alone
     typed back 0.34 (chance 0.02) on the brain at 10,000 single words; inside the stranger's sentence 0.06, as infants
     find a known word in a sentence months after they know it alone (Keren-Portnoy et al. 2019; Bortfeld et al. 2005).
     [Level 20,000 and the end, pending; words recognised as heard (cohort/TRACE), pending.]
  3. The answering gap: the marmoset drive answered a word in 25 s and a talking parent never; arousal raised by the
     voice (2 s) answers in under a second, at the price of more calls and overlap (VISION.md 03:22). Hilbrink et al.
     2015, Nguyen et al. 2022, Grijseels et al. 2024 to REFERENCES.md, none opened.

- **2026-11-30 14:08, for draft 16 or a second paper** (Kris, decisions 37 and 38: one paper for now, maybe several
  later; keep every failure). A section "How big, how long, how grown" (docs/SCALE.md):
  1. The brain counted: about 25,000 units and 54 million synapses, a fruit fly's in synapses, 92% of them dense
     all-to-all; against a newborn's 20.7 billion neocortical neurons and about a third of the adult synapses
     (docs/RESEARCH_SCALE.md, graded). The three earlier "bigger" tests widened one flat part (L569, L581, L588).
  2. The developing brain (organic/develop.py): sparse grown areas on one GPU, born with a third of the adult links,
     overshooting and pruned by each unit's maturity, stacked by time constants; 79 million synapses at 0.87 times the
     clock. A size ladder with one fixed exam (ABX across strangers' voices, the word inside its caption).
  3. Its first result, a negative: the first area equals the cochlea's front; stacked trace-reading areas build no
     syllable or word units and code neither word nor voice; size changes nothing after learning (better only at
     birth). A row for the table of wrong assumptions: "the slow areas learn the voice" (12:35, wrong by 13:31); and
     one for method: the exam's own conditions moved the numbers by 0.1. [Stretch path, adaptation, joining area,
     65,536: pending.]
  4. Two papers read for Kris (docs/RESEARCH_TWO_PAPERS.md): MOP and the energy homeostasis line; the
     energy-gated plasticity rule of Jaras et al. 2025 as a candidate for the links' budget.
- **2026-11-30 21:28, the binding results, for the same section** (docs/SCALE.md 17:26-21:27):
  5. The eye is not the limit: a word bound perfectly to the mean sight of its photographs would look right 0.71 of the
     time with the frozen eye's codes.
  6. Two local ways of binding sound to sight, a joining area and outstars, bind nothing from four hours of captions
     (each word inside a sentence of ten, one photograph); a joining area fed both senses becomes a picture area (the
     dense picture lines take most new links): a row for the wrong assumptions.
  7. Words heard alone with their things bind: outstars from 15,000 single words with their photographs, +0.076 and
     +0.057 over the other-word control on strangers' words inside their captions; on the same path at birth +0.043 and
     +0.020 (the sound path's own learning helps); from captions +0.010 and −0.030. The childhood's naming moments are
     the input that binding needs, as in infants. A method row: looking while listening needs the other-word control (a
     sight that is the same for every word favours named photographs).
  8. In a life, the binding comes and goes (+0.03 to +0.04 for three hours, 0.00 at four, +0.02 at five) as the sound
     codes move under the outstars; the maturity gate on the association [pending].
- **2026-12-01 21:58, for the same section or a part on the page (docs/LIVE.md 11:04-21:17)**:
  9. The turn's rhythm learned from contingent replies: an offset unit's push on the drive, learned by a three-factor
     rule (a reply within 1.5 s of its last key against the base rate of voice onsets). With a contingent LLM caregiver
     the gap falls from about 1.8 s to about 1 s in 25 minutes; with a yoked replay of the same talk it does not (4 of 4
     pairs, both). It overshoots (0.1-0.4 s) and jumps into the caregiver's pauses (0.6 of its turns) until a learned
     end-or-pause predictor weighs the offset (0.10-0.13, two seeds). A covariance rule finds the contingency too (W
     30-100 times the yoked) and holds near half a second after three hours, but learns in hours, not minutes.
  10. The page-like exam (method row): the hosted brain heard as the page hears it (a room, a laptop microphone, noise)
     types strangers' words 0.12 against 0.22 clean, the raising voices' 0.13 against 0.33; the room is the cost; the
     recall a heard word calls up is three times chance for familiar voices and at chance for strangers or in a room.
     A delayed inhibition that takes the room's tail off the bands (as the cortex's: Ivanov et al. 2022) does not help
     even with the room given: a negative, and the reason the exams and the page disagreed.
  11. Its keys at the pace it met them: each word form keeps how long its keys took when it was met (in childhood, while
     the word was said), and types it in that time (0.4-0.7 s a word, not a fixed pace a key).

## Update, 2026-12-02: a new title and framing (Kris, after the first meeting with colleagues)
- **Title**: *Exploring Emergent Intelligence through Organic Learning*. The paper reports the first stages of emergent
  abilities: what emerges with no training signal for it, how it generalises and how it adapts. Movement (orienting)
  comes first as the next result (docs/EXPERIMENT_ORIENTING.md); the language results so far (hearing, binding,
  typing, turns) are the stage after it; world knowledge is beyond this paper.
- Every claim keeps its control and three seeds; a scale-versus-capability chart across animals places the learner.
- **2026-12-03 00:06, the first result of the emergence paper (EXPERIMENT_ORIENTING.md)**: a head with an innate drive to
  look at what changes and a rough map calibrates its turns from its own movements (no reward), reaching a hand-written
  reflex's level; takes in hearing by co-occurrence with sight; orients to sound alone when the camera is cut (against two
  controls); and realigns swapped ears by sight within minutes (the barn owl's prism experiments). Synthetic world, three
  seeds; real rooms next.
- **2026-12-03 07:00, the orienting result after the night (EXPERIMENT_ORIENTING.md 01:41-06:57)**:
  1. *It carries to real rooms (STARSS23, 360-degree video and Ambisonic sound, unseen recordings, three seeds)*: the
     map calibrated by sight raises the time a speaker is in front of the head on all three seeds (0.08-0.16 at birth
     → 0.13-0.19; chance about 0.08).
  2. *It carries to another body*: a head raised 30 minutes in the synthetic world, put behind a laptop camera (another
     field of view, a frame 30 degrees across), keeps a speaking face in its window as well as the page's hand-built eye
     (0.80 / 0.81 / 0.81 against 0.82, three seeds; its typical clip 0.95-0.97 against 0.92). Two pieces of biology made
     the difference, each measured: babbling as turns and holds (spontaneous saccades and fixations; 0.62 → 0.69), and
     the colliculus's fixation zone, the fovea holding what it has been watching (0.69 → 0.80). The same hold made the
     synthetic world worse (a target that never stops flickering), a reminder that the body and the world decide.
  3. *Sound in a real room, found by measuring its anatomy*: the ears' cue is good (r 0.60-0.78 with the side), sight
     teaches the right place (same side 0.75-0.81), but the learned map was at chance; two mechanisms from biology did
     not help (the precedence effect; binding by audiovisual synchrony: negatives kept). The cause was the cells read
     against the last 5 s; against 50 s (08:00), **in the dark the head turns to who speaks twice as often as its
     control on all three seeds** (0.19 / 0.21 / 0.19 against 0.10 / 0.09 / 0.10), as often as with its eyes.
- **2026-12-03 12:08, what the body taught (real rooms)**: two bugs of the body, each found by reading the kept head,
  each mended by a piece of physiology, are part of the story: (a) a stop that teaches the map that a turn moves
  nothing, mended by proprioception (the map learns from the movement carried out); (b) a sound, which carries no height
  for two ears without pinnae, tilting the head through the map's rows, mended by letting a sound turn the neck only
  (the tilt from sight). With both, in the dark, the head brings the speaker into its fovea three to nine times as often
  as its control on all three seeds, and the tilt never sits at its stop. Method lesson: one pass of a chaotic
  sensorimotor loop through eight recordings varies by up to 0.2; tests start each recording from three directions.
- **2026-12-03 14:34, the whole head holds in real rooms on fresh lives (EXPERIMENT_ORIENTING.md)**: with synaptic
  scaling of the sound map (each site's incoming weights held to one norm, so the sites sight taught most do not win by
  size), in the dark the head brings the speaker in front above its control on all three seeds (1.4, 6 and 12 times) and
  both senses beat sight alone in azimuth and height on all three. In the synthetic world the same change lifts the
  senses joined beyond the lab's spread (turned to within 3 s 0.52-0.58 → 0.72-0.80), at a cost: swapped ears realign
  more slowly.
- **2026-12-03 17:32, stage 1 (a simulated room: MuJoCo eye, pyroomacoustics ears, real voices)**: the same head, no
  change, in a room where three people walk and talk in turns: after a life with eyes and ears it has the talker in
  front a third of the time (0.31-0.32, against 0.18-0.21 with eyes alone) and in the dark three to five times its
  control, on all three seeds; swapped ears turn it away at once and are realigned by sight within ten minutes on all
  three; a motor made half as strong is partly made up. The simulator is the bridge to the colleagues' pan-tilt neck.
- **2026-12-03 20:37, the body's signals (stage 1; docs/RESEARCH_BODY_SIGNALS.md, organic/body.py)**: a neck whose
  motors have metabolites, heat and motor-unit fatigue, felt through separate effort, fatigue, ache and hot channels
  (the fatigue channel neutral at birth), with an actor-critic whose TD error is the third factor: the head learns what
  fatigue means. It keeps itself fatigued a third to a fifth as often as an innate brake alone, at the same looking,
  on all three seeds; (withdrawn 20:50: the infusion comparison was against a newborn, not against the same head's own baseline; rerunning)
  cutting its afferents after learning makes it overreach and tire (as in Amann's blocks). Three negatives before
  this design are kept (a single slow pool; fast noise; a fixed discomfort weight at 4, 16 and 64).
- **2026-12-03 21:37, correction to the body item above**: the replayed-afferent and yoked controls match the learner,
  so the fatigue reduction is explained by the innate brake and vigor's time course; no evidence yet that the head
  learned what fatigue means. The body stands as a well-founded model (docs/RESEARCH_BODY_SIGNALS.md) and as an honest
  negative; the next test gives overuse real stakes.
- **2026-12-03 22:29, what teaches the ear (stage 1; the review's design)**: after the ears' wires are swapped,
  copies of one adult with sight and sound in step recover between 3 and 10 minutes (0.01-0.05 → 0.15-0.33), with
  sight 3 s behind sound do not by 10 minutes (0.03-0.07), and with plasticity frozen never (0.02-0.05 at 60
  minutes), on all three seeds; the recalibration is kept through half an hour in another room, and the original ears,
  given back, are first heard the wrong way and realigned in 10 minutes. The owl's prism result, as a learned and
  measured dependence on audiovisual concordance, with its developmental course read at fixed ages.
- **2026-12-03 22:44, caution (Kris)**: no claim on readaptation *times*. The paper may say that in-step copies were
  above out-of-step and frozen ones at exams fixed beforehand; the course to 6 hours, with regressions shown, is
  running, and simulated minutes are not developmental time.
- **2026-12-04 01:10, after the external review (docs/revisiones_externas/2026-12-03-orientacion.md)**, what stands
  and what fell (EXPERIMENT_ORIENTING.md 21:11 to 01:10):
  - *Stands*: the ears add to sight on one adult (age held equal); what teaches the swapped ears is the concordance
    of sight and sound (in step / 3 s out of step / frozen), and the in-step recalibration, once seen at the 10-minute
    exam, holds through six hours of exams while the out-of-step map comes and goes (no claim on times: Kris's
    caution); sound governs the turn when a still talker stands beside a silent walker (first turn to the talker's
    side 0.72-0.91, eyes alone at chance).
  - *Fell*: "the head learned what fatigue means" (replayed-afferent and yoked controls match the learner; the
    infusion lacked its own baseline); the simulator had been handing the head the difference between its own movement
    and the world's (with raw consecutive frames sight collapses).
  - *Rebuilt*: its own movement told from the world's by a learned forward model from the command's copy, predictive
    remapping and retinal slip as the teacher: the senses joined return to the gift's level within the run-to-run
    spread; sight alone about halfway; turning vision down during turns added nothing.
  - *Open*: fast acquisition (the talker is reached within the utterance in 0.17-0.44 of far onsets); a sound choosing
    among seen things; active against passive experience; transfer to held-out bodies with the rules fixed; occlusion.
- **2026-12-04 01:45, correction**: in the simulated room (stage 1) the motor map never calibrated (its patch match
  fails with that camera); stage 1's claims about the map adapting to a turned camera or a halved motor are withdrawn.
  The sound-map results (swapped ears, concordance, six hours) and the forward model's results stand. The
  active/passive pair was not a valid test as built. Fix under way: the map calibrated through the forward model.
- **2026-12-04 02:50, state of the claims with the honest eye** (consecutive frames, no gift): *seen directly in
  the structures*: the motor map learns the body (0.33 → about 1.0) and relearns a halved motor at every exam, 3/3;
  the forward model of its own movement (slope about 1). *Not holding*: the sound map after swapped ears comes back and
  is then lost again at some exam in every seed; the concordance result and the six-hour course were obtained with the
  gift and must be repeated before they are claimed.
- **2026-12-04 09:00, the honest eye made to work, and what it took** (EXPERIMENT_ORIENTING.md 04:23 to 08:58):
  - *Found by reading what teaches the sound map, moment by moment*: with consecutive frames the strongest site of
    sight lay on the talker's side 0.53-0.58 of teaching moments (0.70-0.83 with the room's gift), and giving the head
    the TRUE turn did no better (0.59-0.62): no better sense of its own movement would have mended it. Two faults of the
    set-up were found and removed on the way (the simulator's lamp rode on the camera; the head's motor noise shook it
    with no command), neither the cause. The cause: the head pursued without pause while anyone talked (at rest 5% of
    talk time), and an eye sees little through its own movement.
  - *Mended by biology, not by a sensor*: turns as saccades of the head (a command held, then rest, a latency before
    the next, nothing seen in movement drives or teaches). Three seeds: the teacher's locus on the talker's side
    0.77-0.79; the adults' sound maps alike (0.81-0.84 on the right side, where the pursuing honest eye gave 0.56-0.83);
    after swapped ears the map inverted, then on the right side on all three by the 60-minute exam and at every later
    exam (0.82-0.86 at 120), kept through 30 minutes in another room (0.83-0.85). Ablations: the old noise or the old
    lamp back change little; pursuing was the cause.
  - *Does not hold for this head*: "the original ears, given back, are realigned in 10 minutes" (still inverted at the
    10-minute exam; a longer course is owed). *Costs seen*: the motor map is learned later (0.44-0.49 at 30 minutes,
    0.82-0.95 at 60), and sight alone does not bring the talker to the front (the ears carry it).
  - *In real rooms (honest eye, pursuing head)*: the motor map 0.80-0.85 and the forward model 1.0 on three seeds, with
    no gift; speakers in the dark 0.13 / 0.16 / 0.38 against the control's 0.10 / 0.10 / 0.05. The saccadic head there
    is running.
  - *Active against passive* (film and sound 5 s late for the passive head, six pairs): only the head that moves itself
    learns its body and its ears; how the passive head fails is not yet a clean reading (its model and map ran away
    under the rule; bounded now, running again).
  - What may be said today: in simulation, on three seeds, a head calibrates its neck, its sense of its own movement
    and its ears by its own activity, with no gift from the room, and recalibrates its ears after they are swapped.
    Not yet: the same in real rooms, held-out bodies and rooms with the rules fixed, lives longer than two hours.
- **2026-12-04 10:20, a result withdrawn and one gained**:
  - *Withdrawn*: "only the head that moves itself learns its body and its ears". The passive head was given the active
    head's own film and sound, late; both heads answer the same events by the same rules, so its commands coincided
    with the film's turns, and with saccadic heads it learned almost as the active one. The pair is rebuilt (the passive
    head in another room, carried by the active head's movements) and running; nothing is claimed until it is read.
  - *Gained, in real rooms* (STARSS23, consecutive frames, no gift, three seeds): with turns as saccades a speaker is
    within 15 degrees of the front in the dark 0.28 / 0.30 / 0.21 of speech time against 0.13 / 0.10 / 0.06 for the
    control with another recording's sound (the pursuing head: above its control clearly on one seed of three); the
    motor map 0.81-0.84 and the forward model 0.97-1.01.
  - Kris (09:05): the head is to be a person's (an eye that saccades inside the camera's frame, a slow neck), the
    neck-only saccadic head a comparison. First version built and learning its parts (organic/gaze_head.py); its
    orienting is below the neck-only head's so far.
- **2026-12-04 11:30, active against passive, rebuilt and read** (the passive head in another room, carried by the
  active head's movements; three seeds): the passive head learns where sounds are as well as the active one (the sound
  map on the right side 0.83 / 0.69 / 0.83 against 0.84 / 0.74 / 0.83) and nothing of its body (motor map 0.24-0.32, as
  born; its model of its own movement wrong), and does not orient (0.08-0.12 in the dark against 0.22-0.30). A
  dissociation worth a figure: perceptual alignment of the senses without self-movement, sensorimotor calibration only
  with it. To do before it is claimed: the passive head's 20 minutes of acting (running), other rooms, longer lives.
- **2026-12-04 16:15, the person's head** (Kris, 09:05: an eye that saccades inside the camera's frame on a slow neck;
  organic/gaze_head.py; EXPERIMENT_ORIENTING.md 09:05 to 16:07). *Learned from its own activity, read directly, three
  seeds in the simulated room*: the eye's forward model (0.8-0.93 of its true turns) and motor map (0.8-1.0), a
  vestibulo-ocular reflex from nothing (0.68-0.92 of the true neck turn), the neck's gain, the sound's map (0.75-0.83
  on the talker's side). *Behaviour*: gaze on the talker 0.27-0.34 of talk time in the dark against 0.06-0.14 for the
  control (five lives of six above every life of the neck-only head). *A sense changed*: with the ears swapped the map
  inverts and the gaze avoids the talker; both are back at the adults' level on three lives of three by the 120-minute
  exam. *Real rooms*: the parts are learned alike on three lives and nothing runs away since the neck feels its stop;
  the ears are used well by two lives of three. *Given, to be said with it*: that the eye leads and the neck follows
  beyond the eye-only range, the reflex's path, saccades with a latency. *Costs of getting here, all in the record*:
  six faults of mine found by reading learned structures and lives step by step (the eye's model at the neck's pace,
  the reflex taught at the orbit's stop, eye-place cells learning a bias, the reflex taught through the eye's own
  saccades, a neck that did not feel its stop, a map of places for the neck).
- **2026-12-04 22:00, two things the person's head does not yet do, found by its own tests**: (1) *transfer to
  bodies never met, rules fixed* (six bodies, three lives each): absorbed on every life for a weaker eye, a sluggish
  neck and a narrower orbit; on two lives of three for a stronger neck; NOT for a weaker neck or a stronger eye, where
  the vestibulo-ocular reflex does not relearn (it stays at twice the true turn, or loses its sign) and ruins the
  eye's own learning. (2) *The sound map can settle inverted* and stay so: in real rooms (several lives) and in the
  first life in the Isaac Sim room (gaze on the talker 0.03 in the dark, under its control). Both go in the paper as
  found if they are not mended; neither is hidden by the lives that work. Also: the experiment now runs in Isaac Sim
  (the same room behind one interface; its Minimal renderer for an exact picture), at Kris's wish.
- **2026-12-05 01:35, a fault in the teacher, under every result so far**: the "motion detectors" that teach each
  head what its own movement does to its view answered on still pictures (three-point comparisons: the picture's
  unevenness read as slip, as much as a 0.6-degree turn gives). Found by keeping every step of one life that came
  apart and asking who taught the reflex; rebuilt as Hassenstein and Reichardt's mirrored correlator (exactly zero
  on a still picture). With two more faults of the reflex's teaching mended, the person's head's reflex holds at
  0.89-0.95 of the true turn in three lives (was 0.72 and wandering through zero), its neck's gain near 1, and it no
  longer lives a third of its time tilted to its stop. *For the paper*: (1) all the person's head's numbers are to be
  re-run and reported with the mended teacher; the neck-only head's too, or stated as obtained with the first
  detectors; (2) the episode itself belongs in the method section: a learned structure that "mostly works" hid a
  sensor that was not what its name said; reading it step by step, and measuring the sensor alone on known input,
  found it; (3) not mended and to be stated: no roll axis, so the reflex's teacher fails when the neck is tilted far.
- **2026-12-05 02:50, first lives with the mended teacher** (MuJoCo room, six seeds, 30 + 30 min): gaze on the
  talker in the dark 0.30-0.36 with the eye-centred sound map and 0.28-0.35 with the head-centred one, in five lives
  of six (controls 0.07-0.13); before the mend 0.16-0.36 and 0.09-0.34. The sixth life was trapped in its first
  minute in both (a reflex born at zero, an eye left at its orbit's corner, a neck that follows without end); the
  reflex is now born weak, as in animals, and that life lives. *For the paper*: the head-centred map "gained
  nothing" (2026-12-04) only because the reflex was broken: a negative result that was a fault elsewhere; say so.
  The trap is reported, with what was given to leave it (an inborn weak reflex) and what is still open (a neck
  movement has no end of its own).
- **2026-12-05 05:25, the trap was the design's, not one life's; a correction of 02:50, and a way of testing**:
  born with the weak reflex, the life trapped before lived and two others were lost instead. Read step by step, all
  three go the same way: the head looks up to its tilt's stop, and there the reflex is untaught within 20 seconds
  and the neck follows the eye without end. Two causes under it, measured in the room with the head held: (1) the
  neck's pan turns about the vertical, so the shift a turn gives the picture falls with the gaze's elevation (1.00
  of the turn level, 0.77 at the stop, 0.57 with the eye up as well), and one strength of reflex was asked to fit
  all; (2) the room's ceiling is plain, and what little can be seen there does not shift sideways, so the teacher
  reads "no shift". A real pan-tilt neck under a real ceiling has both. Mended, each after being read: the neck
  feels how far it has turned (a given sense, as a servo's angle or the neck's spindles), so a movement ends where
  planned and the neck's gain is taught by the turn felt (it settles at 1.03; it was 1.4-1.6, being 1/reflex); and
  the eye makes its spontaneous movements while the neck turns in both lives. Six standard lives of six then orient
  (dark 0.27-0.32, controls 0.07-0.12, with the felt turn alone; the lives with the free eye are running).
  *For the paper*: (a) 02:50's "an inborn weak reflex and that life lives" is withdrawn as a mend: it moved the
  trap to other lives; (b) the method: since a life's course is chaotic, a change is not judged by "that seed lived
  this time" but by putting every head into the state and reading what it does (experiments/orient_gaze_escape.py:
  2 of 6 heads leave the trap with the felt turn alone, 6 of 6 with the eye free); (c) an emergent reading worth a
  figure: given only that the reflex's weights may differ by the gaze's elevation (five sets born alike), the sets
  learn the pan-tilt geometry from slip alone looking level and down (0.45, 0.8, 1.1 at -60, -30, 0 degrees; the
  cosine gives 0.5, 0.87, 1.0; three lives) and nothing looking up at the plain ceiling; it makes the reflex twice
  as exact near level and changes nothing in how often the gaze is on the talker (0.29 and 0.29), so it is reported
  as a reading, not as an improvement; (d) limits to state: the reflex is still one strength by default and is
  pulled between poses (0.6-0.9 in the lives' own tests); under a plain ceiling it is lost and learned again; the
  teacher cannot tell "nothing to see" from "nothing moved".
- **2026-12-05 07:11, a seed is not a life** (method, for the paper): the same seed, code and settings give the same
  head at birth and different lives after (reflex 0.24 or 0.69 after the same 30 minutes; gaze on the talker in the
  dark 0.27 or 0.29). Traced: the GPU's renderer draws the same state differently on 0.7% of steps (a few pixels, one
  grey level, at a small moving shape), and a life amplifies it. *For the paper*: report lives, not seeds; state the
  number of lives and that runs are not bit-reproducible; judge a change over lives or from an imposed state; and
  the within-seed spread (the same seed run again) is a control to show beside the between-seed spread: so far they
  are about the same size, which says the spread between lives is mostly a life's own chance, not its room.
  Withdrawn: 03:50's "two runs of a seed are the same life until the ears open".
- **2026-12-05 10:40, the paper rebuilt around a ladder of species, and what the first rung now holds** (Kris,
  08:10 to 09:35: abilities emerging as the learner is scaled through species; say whether generalisable emergence
  occurs and at what size; compare with typical controllers; explain the units' dynamics in depth; a film; all of it
  where the team can comment). The working text is docs/paper/DRAFT_EMERGENCE.md, kept in step with a Google Doc
  the colleagues comment and edit (edited in place; the PDF is only its compiled form). What may be claimed, each
  with its control, on lives not seeds:
  1. *It emerges*: six lives of six orient to a talker in the dark (0.27-0.31 against 0.06-0.13); newborn 0.08-0.12.
  2. *A sense removed, changed, never had*: camera dark as good as both senses; ears swapped: away from the talker
     at once, back by the 120-minute exam on four lives of four (found back at 30, 60, 120, 120; ages of exams, no
     rate); raised blind: nothing learned (three of three); raised deaf: the body and no map of sound (three of
     three). Sight alone gives the body, hearing alone nothing, the two together orienting by ear.
  3. *A body never met*: five of six bodies absorbed on three lives of three each, the two that failed on
     2026-12-04 among them; the narrower orbit running.
  4. *Other worlds*: Isaac Sim three lives of three (0.29-0.35 against 0.06-0.13); recordings of real rooms two
     lives of two (0.32 / 0.11, 0.24 / 0.10), where the head of 2026-12-04 was above its control on none of three.
  5. *The size*: 64 units: no life orients (three); 84: one of three fully and two weakly; 108: three of three;
     244: six of six; 756 running. The ability comes in by degrees between 64 and 108 units. Not separated: the
     map's grain and the number of direction cells grow together in this sweep.
  6. *Against typical controllers in the same room and measure* (three seeds): oracle 0.66-0.67; cross-correlation
     plus a controller 0.38-0.49; a linear map and a small backprop network fitted with labels 0.38-0.46; this head
     0.27-0.31. With the ears swapped all the typical ones stay at 0.00-0.06. *To say plainly*: the head is worse
     than an engineered or supervised controller at the fixed task, and is the only one that needs neither the
     microphones' geometry nor labels and that recovers; the baselines were also given a calibrated body.
  7. *Beside the literature* (docs/RESEARCH_ORIENTING_BASELINES.md): closest is the owl model on a robot head of
     Rucci, Edelman & Wray 1999 (value-gated learning, static targets, shifted image); no report found of a robot
     readapting to swapped microphones. *A limit to state*: this head is far more plastic than animals (owls take
     weeks; people mostly do not adapt to swapped ears without training); rates here are set for an hour's life.
  Films for the team: MuJoCo (head's camera and the room from above) and Isaac Sim (the room from outside), seven
  scenes each; silent (the voices are not published).
- **2026-12-05 21:15, the day's additions to the orienting paper (docs/EXPERIMENT_ORIENTING.md 12:43-20:26;
  docs/RESEARCH_DEPTH.md)**. What may be said:
  1. *Size*: level from 108 to 6,004 units (0.26-0.31 on average at 108, 172, 244, 460, 756, 2,740, 6,004; three
     lives a size, six at 244). Varying the map's sites and the direction cells one at a time: neither alone sets
     the smallest size.
  2. *The life's course*: nine lives examined in the dark at ages fixed beforehand; above chance within 2-10
     minutes of hearing, at their level by 10-45 minutes, level to four hours (three lives). Not a rate.
  3. *The gap to the classical controller* (three adults): an ideal body under the head's hearing adds 0.08 on
     each; the classical hearing on the head's body adds 0.05, 0.13, 0.06. Both parts, neither the whole.
  4. *What is in the ears* (offline, ridge regression, a third held out; one adult's rooms): the talker's place read
     linearly from the level difference in 16 bands R² about 0.5-0.64; a place field straight ahead 0.00-0.12; from
     coincidence at delays in each band 0.64. **A measure of the input, not of the head.**
  5. *Depth* (docs/RESEARCH_DEPTH.md D5-D12): a measure of depth on the head's own wiring (newborn: no route from
     ear to muscle; adult: 3 synapses to the eye's motor, 4 to the neck's). A head born with a second, longer route
     (64 units between) keeps its behaviour on the direct one; pruning thins the longer route by 61-70% and does
     not remove it; after a lesion of the direct route the other does not take over in an hour; teaching the
     units between by the map's template (a two-compartment rule) does not change this; a bound on each site's
     synapses, shared by strength alone, lets the longer route crowd the direct one and lowers orienting.
     **To say plainly**: in this task nothing is gained by depth, and the input explains why (4).
  6. *Bodies*: ears half again as far apart: nothing to absorb (the head hears by level). One ear plugged by 10
     dB: not absorbed within an hour (0.14-0.18 from 0.08-0.09 at once; adults 0.29-0.30). A magnifying lens: no
     cost, and no test for this body (its eye is a window in the camera's frame).
  *Not to be said*: that the head "chose" its depth (it was given a scaffold and three rules of ours; the claim is
  what it did with them); that ears with timing help (the first three lives with the owl's code are at 0.28-0.30,
  no better than levels: under study); anything about the plugged ear's recovery before longer lives.
- **2026-12-06 00:54, the night's readings (docs/EXPERIMENT_ORIENTING.md 2026-12-06 00:32; docs/RESEARCH_DEPTH.md
  D16 read, D17).**
  1. *One ear plugged, to two hours*: 0.16, 0.19, 0.19 from 0.32 (at once 0.07-0.09): part of the way back, none
     back. **May be said** as it is, as a limit, beside the animals' way of recovering (by the cue the plug leaves
     alone: Keating et al. 2013; Kumpik et al. 2010). The same plug on heads whose ears also give timing is
     running; nothing about it until read.
  2. *An imperfect sense of the neck's turn*: noise as large as the turn costs a little (0.22-0.29); a constant
     misreading of 30-40% costs little or nothing (0.25-0.35). **May be said**: the read-out of the neck need not
     be calibrated.
  3. *The sound map's teacher*: three mends tried, none better than the plain teacher; a teacher by synchrony
     failed twice. **Not for the paper** beyond one line in the limits (the teacher points at the talker in about
     half its lessons).
  4. *Depth*: a job was found on this rung that one synapse cannot do (the sound's site on the eye's map depends
     on where the eye is in its orbit); offline, units between wired at random and read by the head's own rule
     carry it (0.70-0.74 against 0.63-0.65; the given remapping 0.69-0.79). Lives running. **Not to be said** until
     the lives are read: that the head uses a longer route. If they hold, the paper's sentence on depth changes
     from "nothing is gained by depth in this task" to "the longer route is kept in use where the body gives it
     work (an eye that moves in its orbit) and not where it does not", with the owl's fixed eye as the control.
- **2026-12-06 02:10, read (docs/EXPERIMENT_ORIENTING.md 2026-12-06 02:09; docs/RESEARCH_DEPTH.md D17, read).**
  1. *The plugged ear with cells of timing*: at once both kinds of head fall alike (0.08-0.11); heads whose ears
     also give timing are back to 0.26-0.29 by two hours (before: 0.22-0.31), heads with levels alone are at
     0.14-0.23 (before: 0.25-0.35). **May be said**, three lives a kind, head-centred map: with a cue the plug
     leaves alone the head comes back by itself, as animals do; without one it does not within two hours. **Not
     yet**: that it "reweights" the cues (the weights have not been read).
  2. *Depth, the eye's place*: the lives did not hold. With eye-place cells the head is worse in the dark
     (0.11-0.20 against 0.26-0.29) and its map goes with the eye instead of compensating; the cause is in the
     lessons of a life (the eye is where the talker is when a lesson falls), read offline one property at a
     time. **The paper's sentence on depth stays** "nothing is gained by depth in this task"; one more line
     may be added: a job that needs a longer route exists on this rung (the eye's place), units wired at
     random can learn it from lessons that cover the eye's places, and a life's lessons do not. **Not to be
     said**: that the head uses, keeps or chooses a longer route. Nine of the twelve lives announced at 00:54
     had died at birth (a fault in the scaffold with the owl's ears, mended); twelve corrected lives run.
- **2026-12-06 03:11, read (docs/RESEARCH_DEPTH.md D17 second set, D18).** The twelve corrected lives: no
  compensation for the eye's place with either kind of ear, as stated beforehand; the eye's place is closed on
  this rung. Seen on the way: in all twelve, cutting the route through the units between *raises* gaze in the
  dark (by 0.01-0.11); the head keeps a route that costs it. A cause is being tested (the two kinds of synapse
  onto a site were taught by two rules). **For the paper, nothing changes**; the sentence in the limits may
  say that the head, given a longer route, keeps it even when it costs, and that its pruning does not see cost.
  **Not to be said** until the lives of 03:10 are read: that one rule mends it, or that the head removes a route.
- **2026-12-06 04:09, read (docs/RESEARCH_DEPTH.md D18 read, D19).** One rule for every synapse onto a site did
  not take away the cost of the route through the units between (the cut still gains 0.04-0.17 in eleven lives
  of twelve). **May be said in the limits**: given a longer route on this rung, the head does not use it, a
  life's lessons cannot teach it the one job found for it, and it is the worse for having it; its pruning (by
  weight) does not see that. **Not to be said**: why (under study), or that any rule of ours removes a route.
- **2026-12-06 04:36, read (docs/RESEARCH_DEPTH.md D19, read).** The longer route's cost is graded with its
  weight (dark 0.30 with it out, 0.25 as grown, 0.22 doubled; six adults) and is the same or less with the
  units shuffled: it is noise in proportion to its weight; its own synapses read the sound's place at chance.
  **May be said in the limits**, with D12: on this rung there is nothing for a second route to add, and a
  head that weighs converging routes by the size of their synapses pays for carrying one. **Not to be said**:
  that a rule of ours finds a route unnecessary (three forms tried offline, none does).
- **2026-12-06 05:40, read (docs/EXPERIMENT_ORIENTING.md 2026-12-06 05:40).**
  1. *The plugged ear, by kind of cell*: the map's weight on the cells of level falls from 0.56-0.60 to
     0.09-0.20 in two hours while the coincidence cells read as before; the level synapses are rewritten in
     part in two lives of three. **May be said** (three lives, head-centred map): the head comes back from a
     plug as animals do, by moving its weight to the cue the plug leaves alone, and nothing was added for it.
     Six lives now show the recovery (0.26-0.30 at two hours).
  2. *The body's part of the gap to the classical controller*: it is the price of moving the eye by saccades
     (0.2 s of latency, one answer held for half a second), not the reflex or the neck. **The paper's sentence
     must change** where it says the head loses "in its reflex and its neck's following": a reflex at half
     strength costs nothing in the same test. **To say**: an eye that moves as an animal's pays about 0.08
     against an eye that is steered at every step.
  3. *Seeds*: the same seed run again gives another adult (differences up to 0.12 in one life). **To say in
     the methods**: lives are compared as groups; a seed is a name.
  4. *A build-up during the saccade's latency*: built as an option, being read on kept adults. Nothing to say yet.
- **2026-12-06 06:03, read (docs/EXPERIMENT_ORIENTING.md 2026-12-06 06:03).** Letting the map's activity gather
  over the saccade's latency raises the three standard adults in the dark from 0.29, 0.30, 0.29 to 0.30, 0.34,
  0.36 with nothing learned again, controls unchanged. **Not for the paper yet**: lives raised with it and
  fresh lives beside them are running; if they hold, the paper's standard head changes (every number in it
  would have to be run again with the new head, or the build-up reported as one more result beside the
  standard head: Kris's call).
- **2026-12-06 06:47, read (docs/EXPERIMENT_ORIENTING.md 2026-12-06 06:47).** Lives raised with the build-up
  over the saccade's latency: the standard life 0.32, 0.36, 0.36 in the dark against 0.31, 0.33, 0.29 run
  beside it; the owl's ears with the head-centred map 0.18 (its map of sound not learned), 0.44, 0.40.
  **May be said, with care**: letting activity gather over the latency raises orienting by about 0.04 (three
  adults, three lives); it is our reading of the colliculus's build-up, not a finding of the literature.
  **Not to be said yet**: that the head reaches the classical controller (two lives of three did, one lost its
  map; six more lives running).


- **2026-12-06 06:59, Kris's decision and the joint (docs/EXPERIMENT_ORIENTING.md 2026-12-06 06:59;
  docs/PAPER_DATA_V2.md).** The head with the build-up is the paper's standard head; all numbers are run again
  on it (the list is PAPER_DATA_V2.md). Until a set is run again the Doc keeps the first draft's number; the Doc
  is changed set by set, each with its date. The paper is the Google Doc and its PDF; no draft by mail.
  *The joint*: the head's neck travels a third further than the classical controller's and is fatigued a
  quarter to a third of the time against a tenth, for less time on the talker. **May be said as a limit**: the
  head pays more at its joint than an engineered controller, and feels none of it.
- **2026-12-06 08:41 (docs/EXPERIMENT_ORIENTING.md 2026-12-06 08:41).** With a person's ears (levels alone),
  the build-up and the sound's map kept in the head's coordinates, three lives are at 0.37, 0.44, 0.39 in the
  dark: the classical controller's level (0.38-0.49). **May be said once the swap is run on it and Kris has
  chosen the standard**, and only with what is given: that map's shift by the eye's place is laid out, not
  learned. **Not to be said**: that the head equals an engineered controller without that sentence beside it;
  anything from the owl's ears.
- **2026-12-06 10:33 (docs/EXPERIMENT_ORIENTING.md 2026-12-06 10:33; docs/RESEARCH_VALUE_AND_COST.md 6.7).**
  1. *The swap on the comparison head* (build-up, map where the eye looks): four lives of four back by 120
     minutes (0.32-0.35), as in the first draft. The standard head's swap is running.
  2. *The plug with a person's ears*: with mammalian timing beside levels the head is back within ten minutes
     (0.27-0.34 of 0.35-0.38) and the map's weight moves off the cells of level; with levels alone 0.22-0.26 at
     two hours. **May be said** (three lives a kind; the comparison head): no owl's ears are needed.
  3. *The joint*: a head that learns its eye's range from its neck's afferents ends with a neck that is almost
     never fatigued (0.00-0.02 against 0.07-0.21 with the range fixed; the classical controller 0.03-0.11) and
     no loss of gaze. **May be said with its limits**: one rule of two inborn costs; the range ran to the end of
     the orbit, so it is a drift to a stop and not yet a balance; three lives.
- **2026-12-06 11:34 (docs/EXPERIMENT_ORIENTING.md 2026-12-06 11:34; docs/RESEARCH_VALUE_AND_COST.md 6.12).**
  1. *The standard head*: seven lives of seven at 0.37-0.44 in the dark (mean 0.40; controls 0.09-0.14); with
     the ears swapped four of four are back at the 120-minute examination (0.30-0.41), later than the head
     with nothing given about the eye's place. **May be said**, with the given remapping named. **Not to be
     said**: "equal to the classical controller" before the two are examined in the same rooms (the external
     review's point); a rate of readaptation.
  2. *The measure* counts azimuth only: a gaze "on the talker" may be on the chest (6.10). **To say in the
     methods**, and the gaze's height to be reported from now on.
  3. *The learned range under heavier necks*: less fatigue than the fixed range at every load, no change with
     time (the range is at its stop). **May be said** only as: a wider range spares the neck; not as
     regulation.
  4. *Faces*: an inborn answer to face-like patterns brings the eye onto faces and holds it there, and time
     on the talker does not rise. **Not for this paper**: it belongs to a later rung.
  5. *The ladder* is reordered (prey and hunger first: docs/RESEARCH_LADDER_PREY.md). The paper's frame and
     its first rung's name change with it; nothing in the Doc is changed until the prey world's first lives.
- **2026-12-06 14:08 (docs/RESEARCH_LADDER_PREY.md sections 12-16).**
  1. *The measure hides the gaze's height.* The standard head, on the talker's bearing 0.37-0.44 of the time,
     is 21 to 50 degrees off the talker's face in height (three adults). **The paper must say "turns toward"
     and not "brings its gaze to"**, give the height error beside every bearing, and name it as a limit: the
     head has nothing that aims in height. Two inborn reflexes tried for it did not mend it (one lowered the
     bearing).
  2. *Prey* (the ladder's first rung as reordered): the standard head hunts by ear (about one prey a minute
     against 0.1-0.3 for newborns and controls; half the prey buzzing), is frantic and starves when every prey
     buzzes, and with a store of energy feeds itself in the first room. Sight adds little, for four reasons
     read step by step (section 13). **Not for the Doc yet**: the paper's frame changes with the ladder and is
     rewritten once the first rung's sets are run in the prey world.
  3. *Hunger*: a need cell with four given synapses; with it the eye's range ends inside the orbit; hungry
     against fed copies give a hint on the range and nothing else, because of item 1. **Nothing to claim.**
- **2026-12-06 14:42 (docs/RESEARCH_LADDER_PREY.md section 17).** Two inborn reflexes bring the gaze near
  level: the height error among people falls from 21-50 degrees to 8-14 with the bearing unchanged; among
  prey under 9 degrees with more caught. They are part of the standard head from 14:41. **For the paper**:
  the table of what is given gains two lines (the head rights itself; a saccade with no reason to go up or
  down goes to the orbit's middle); "brings its gaze to" may stand once lives raised with them are read, with
  the height error beside the bearing; and the sentence that the head has no aim in height at a thing stays.
- **2026-12-06 16:17 (docs/RESEARCH_LADDER_PREY.md sections 18-20).**
  1. *The reflexes of posture cost no bearing*: paired lives among people, 0.40 with them and 0.41 without in
     the dark; the height error 10-12 degrees with them and 9-39 without. **The standard head has them; the
     paper's sets are run on it (docs/PAPER_DATA_V2.md), and "brings its gaze to" may stand with the height
     error beside each bearing.** One life of six with them reads 0.28: to be reported with the others.
  2. *Among prey*: the head raised with its reflexes catches 1.3-1.6 prey a minute with both senses; GCC-PHAT
     with a level gaze 0.75-1.25 in the same rooms (a better pointer, no better hunter); a perfect bearing
     1.25; a perfect bearing and height 1.9. In the dark the head and GCC are level. A hunter by ear empties
     the room of the prey it can hear. **A row for the prey table; not for the Doc before the frame is
     rewritten.**
  3. *Hunger*: fed copies end with a wider eye's range than hungry ones in six of six; hungry necks travel
     more (a hint, being read again). **Nothing to claim yet.**
- **2026-12-06 16:31 (docs/RESEARCH_LADDER_PREY.md section 21).** Sight is what catches the prey that make no
  sound (0.5-0.7 a minute against 0.25 in the dark and for GCC-PHAT; three of three); hunger narrows the
  eye's range (nine of nine, by about a degree) and a hungry head with both senses catches at least as many
  (six of six); that hungry necks travel more did not repeat. **For the prey table: silent prey caught, by
  sense. Hunger: a modest sentence at most.**
- **2026-12-06 17:42 (docs/RESEARCH_LADDER_PREY.md sections 23-24).** A learned lead of sight-called saccades
  is not shown (it settles at one or two steps; no gain in prey caught; off). Saccades called by sight are
  few and misaimed: within 5 degrees of a prey in four of ten. **Nothing for the paper; a limit to state if
  the prey rung is written: this head hunts by ear and sight adds a third of a prey a minute.**
- **2026-12-06 18:11 (docs/RESEARCH_LADDER_PREY.md section 25).** *The eye's sites read one point each.*
  Found by a controlled examination (one prey on a scripted path): a prey moving at ordinary speeds was seen
  on four or five steps in ten and a half-second bout called a saccade one time in ten. With each site
  reading its field at 3 x 3 points pooled by the largest (the retina's rectified subunits) the same prey is
  seen on most steps and the gaze is on it when it rests. **Paired lives are running; if they hold, this is
  a correction to the eye itself and every set of the paper is run on it. The Doc is not touched until then.**
- **2026-12-06 19:00 (docs/RESEARCH_LADDER_PREY.md section 26; docs/PAPER_DATA_V2.md).** Receptive fields hold
  in paired lives and are the standard eye: among prey 1.85 caught a minute against 1.21 (silent 0.81
  against 0.48; sight alone 1.29 against 0.94), among people the bearing unchanged (0.37 against 0.36 in the
  dark). **Every number in the Doc is from the eye that read points and from the head without the reflexes
  of posture. The Doc is rewritten only from sets run again on the standard head of 18:59; the first two
  sets are running.** To say in the paper, plainly: the first eye's sites read one point each; found by a
  controlled examination; what changed and what did not.
- **2026-12-06 19:53 (docs/RESEARCH_LADDER_PREY.md sections 27-29).** *Anticipation.* The map reads a moving
  prey's drift (0.8-1.0 of its true speed), and a head that has learned a lead of four steps of it lands
  4.7 degrees from a prey crossing at 40 degrees a second where its copy lands 11.2 behind (within 5 degrees
  in 0.72 of saccades against none). One adult of three so far; the lesson was unsteady and is mended; other
  adults and lives from birth are running. **A candidate result for the prey rung (an ability that is
  learned, measured by where the gaze lands), not yet shown on three.** The earlier "not shown" (17:42)
  rested on prey caught and on landings read at the wrong moment: withdrawn.
- **2026-12-06 20:41 (docs/RESEARCH_LADDER_PREY.md section 28; docs/PAPER_DATA_V2.md).**
  1. *Anticipation is learned.* Nine heads with the lead all land nearer a fast prey than their pairs
     without (2.7-10.4 degrees against 10.0-11.2), in proportion to the weight each has learned (0.4 to 4.1
     steps); four of nine land within 5 degrees in more than half their saccades, none of the nine without.
     Not yet reliable between lives; the weight to four hours of life is running. **May be said as: the
     ability appears with experience and is graded; not as: the head anticipates.** Prey caught do not
     follow it (the room's rule cannot see it): say so.
  2. *The first two sets on the standard head of 18:59*: the standard life among people, seven lives, 0.38
     in the dark (0.33-0.44), control 0.05-0.10, height error 9-13 degrees; the ears swapped, back in four
     of four by 120 minutes (0.38-0.41), none by 30. **These two may replace the Doc's numbers for the
     standard life and the swap; the Doc is edited when the remaining sets of the abstract are in.**
- **2026-12-06 22:17 (docs/RESEARCH_LADDER_PREY.md sections 32-34).** *What counts as hunting.* Three rules of
  the room (hold a second; strike as the saccade lands; touch) on the same eight heads: the rule changes the
  head's behaviour through the room (half the saccades and a quieter room where landing is enough);
  anticipation pays under the strike rule with fast prey (three pairs of four, a fifth more caught) and not
  with slow prey nor under hold; the literature gives four families of hunters, not one answer, with the
  archerfish's predictive saccade without pursuit nearest this head (section 32a). **A first reading (one
  examination a head). If the lives hold it, this is the prey rung's figure: the gaze a head ends with
  depends on its prey and on the rule of its world.** Kris's question; his to frame.
- **2026-12-06 23:20 (docs/RESEARCH_LADDER_PREY.md section 34).** *The lead a head learns goes with its prey.*
  The same three heads, the same lesson, the same hour: 1.0-2.2 steps among slow prey, 3.7-3.9 among prey
  three times faster; the gaze then lands 3.3-4.2 degrees from a prey crossing at 40 degrees a second against
  6.8-7.8 (within 5 degrees in 0.60-0.85 of saccades against none), and misses slow prey more (0.47-0.55
  against 0.84-0.95). **The clearest statement of the prey rung so far: anticipation is learned from the
  prey, and it is a specialisation. Three heads; whole lives under two rules and two speeds are running
  (section 35). Not for the Doc until those are read.**
- **2026-12-07 00:30 (docs/RESEARCH_LADDER_PREY.md section 35 read, 33a).** *Twelve whole lives under two
  rules of catching and two prey speeds, with a store* (three a cell; four of five statements written
  beforehand hold, one half). The lead learned follows the prey's speed in every life (1.1-2.5 steps among
  slow, 4.5-5.2 among fast) and the adult then lands 2.4-3.6 degrees from a fast prey against 5.5-8.0, and
  worse on a slow one: the specialisation of section 34 in whole lives. The same fast prey starves the
  head that must hold (store empty at the end in three of three, the most saccades, twice the neck travel,
  fatigued a seventh of the time, the narrowest eye range) and feeds the head that strikes (store full,
  6.6 caught a minute). **May be said: what a life leaves in the head (how far ahead it aims, how far the
  eye reaches alone, how much it moves) follows the prey and the room's rule together; anticipation is
  learned wherever prey are fast and pays only where the gaze must arrive.** *To be said with it*: three
  lives a cell, one hour, one pair of speeds; under strike the control is high (0.6-1.9 a minute by
  chance), so strike counts are read above it and the dark's count among fast prey is not above it; hunger
  and prey speed are not separated in the hold-fast head. Fast prey are struck more because more saccades
  are made, not better ones (33a; from rates). *The life's curve on the standard head* is read
  (docs/PAPER_DATA_V2.md): 0.31 by 5 minutes, about 0.42 from 30 minutes on, three lives.
- **2026-12-07 02:32 (docs/RESEARCH_LADDER_PREY.md sections 36-37).** *Hunger, on whole lives and on copies.*
  Lives fed and unfed in the same world (the hold rule, fast prey; three each) and twelve pairs of copies of
  one adult, hungry and fed. **May be said: hunger narrows how far the eye goes alone** (fed lives 24
  degrees in three of three against 20.7-22.1; the fed copy wider in nine pairs of twelve, equal in one,
  narrower in two by 0.2 degrees). **Not to be said: that a hungry head is more restless** (more saccades in
  nine pairs of twelve, short of the mark set beforehand; in whole lives the fed lie inside the unfed's
  spread). Fed and unfed lives eat the same number of prey.
- **2026-12-07 03:19 (docs/PAPER_DATA_V2.md, the standard head).** *One ear plugged, to two hours* (three lives
  with levels alone, three with the mammal's timing cells, side by side). At once both fall to the control's
  level (0.07-0.13). With timing cells the bearing is back in three of three (0.23-0.40 after 10 minutes,
  0.37-0.45 after 120, against 0.37-0.48 before) and the map's weight moves off the cells of level (0.63 to
  0.21); with levels alone it is back in one of three by 120 minutes. **May be said: a head with two cues
  relearns on the one the plug left whole, in minutes; a head with levels alone mostly does not in two
  hours.** *Not yet*: the timing cells silenced with a matched control (external review); my statement that
  the loss at once would be smaller with timing cells failed. *The trapping state*: on the standard head
  every one of six leaves the stop in 1.6 seconds: **the way out is now a given reflex of posture and the
  paper must say so**; the earlier numbers are a head without it.
- **2026-12-07 04:41 (docs/PAPER_DATA_V2.md, the standard head).** *Ten bodies never met* (three lives, each
  body to 60 minutes, bearing in the dark, 0.35-0.46 before). **May be said: nine of ten changes of body are
  absorbed**: a weaker eye and a weaker neck cost at once (0.32 and 0.34 against 0.41) and are back by 10
  minutes in three of three; a stronger eye or neck, a sluggish or heavier neck, wider ears and a lens cost
  nothing measurable; a narrower orbit stays 0.02-0.04 under. The one not absorbed in an hour is an ear
  plugged when the ears have levels alone (0.08 at once, 0.18, 0.18, 0.41 after 60 minutes), and with timing
  cells it is (the entry above). *Limits*: three lives, the simulated room, changes of ours.
- **2026-12-07 05:44 (docs/PAPER_DATA_V2.md, the standard head).** *The smallest sizes* (three lives each, bearing in
  the dark / control). 64 units: 0.07-0.13 / 0.08-0.14, at its control; 84 units: 0.28, 0.29, 0.42 / 0.07-0.10;
  108 units: 0.36-0.41 / 0.08-0.10, the level of the 244-unit head (0.38). **May be said: on this head the
  ability comes in between 64 and 84 units** (the earlier head: between 64 and 108, one life of three at 84),
  and what the 64-unit head lacks is on the side of hearing: it learns its eye's map but its sound map barely
  follows the sound's place and it hardly turns to a sound. The statements for 64 and 108 held; none was made
  for 84 before reading it. *Not yet*: sizes above 108 and the side sizes (statements written, running).
  *Limits*: three lives a size, one exam each, one room.
- **2026-12-07 06:36 (docs/PAPER_DATA_V2.md, the standard head).** *Sizes, continued* (three lives each, dark /
  control). 172 units: 0.34, 0.40, 0.43 / 0.08-0.11, the level of 244 (statement held). *One part grown alone*:
  a 4 x 2 map with 16 direction cells (76 units) stays at its control, exactly where the 64-unit head is (my
  statement that it would rise failed); an 8 x 5 map with 4 cells (96 units) is in between (0.16, 0.07, 0.29).
  **May be said: the two parts fail differently: the coarse map does not turn to a sound, whatever its ears;
  the head with few direction cells turns as often as the large ones but lands by luck of the life.** *To be
  said with it*: a site of the 4 x 2 map (about 28 degrees) is wider than the measure's 15-degree window, so
  that map could hardly pass on this measure. *The other renderer*: first life of three 0.37 in the dark
  against 0.10; *real rooms*: first life 0.37 against 0.09. Nothing said of either until the three are read.
- **2026-12-07 07:32 (docs/PAPER_DATA_V2.md, the standard head).** *Sizes, third reading* (three lives each, dark /
  control). 460 units: 0.40, 0.40, 0.45 / 0.08-0.10; 6 x 4 map with 16 cells (92 units): 0.34, 0.24, 0.37 /
  0.07-0.09; 8 x 5 map with 8 cells (100 units): 0.29, 0.33, 0.38 / 0.08-0.10. The three statements held.
  **The picture so far, by units**: 64 and 76 at their control; 96 by life; 84 to 100 at 0.32-0.33; 108 to
  460 at 0.38-0.42. **May be said: the ability comes in between 64 and 84 units and is whole by 108; above
  that, to 460, size adds nothing in this room.** *Not yet*: 756, 2,740 (running), 6,004.
  *Real rooms*: two lives of three read, 0.37 in the dark against 0.09 and 0.11: the statement made before
  (above the control in at least two of three) holds already; the third is running.
- **2026-12-07 08:26 (docs/PAPER_DATA_V2.md, the standard head).** *Real rooms, three lives read* (bearing in the
  dark / the control with ears from another recording): 0.37 / 0.09, 0.37 / 0.11, 0.16 / 0.09. **May be said:
  raised on recordings of real rooms the head orients to a voice in the dark in three lives of three, two by
  more than three times their control and one weakly.** *To be said with it*: in the weak life the head with
  both senses is under the same life raised by sight alone (0.16 against 0.21). Forty recordings to live,
  eight to test, one data set.
  *The gap to a typical controller* (four kept adults, dark): the head 0.40 on average, the controller 0.45: a
  gap of 0.06 (-0.02 to 0.13) against 0.14 on the earlier head. **May be said: the gap has halved, and the
  classical hearing put on the head's own body does no better than the head's learned hearing.** *Not to be
  said*: that the gap is made of a hearing part and a body part: on this head neither part put in alone helps,
  and the reading of the head's hearing on an ideal body rests on a read-out of mine (the map's peak).
  *Sizes*: 756 units 0.37, 0.37, 0.47 / 0.07-0.10: flat from 108 to 756. 2,740 and 6,004 running.
- **2026-12-07 09:37 (docs/PAPER_DATA_V2.md, the standard head).** *2,740 units do not orient in the hour*:
  bearing in the dark 0.12, 0.14, 0.16 against controls of 0.09 (756 units: 0.37, 0.37, 0.47; the earlier head
  at 2,740: 0.31-0.32). My statement (level with the smaller heads) failed. Beside it: the eye's map is half
  calibrated at the end of the hour (0.49-0.51 of the turn; 0.71-0.74 at 756, 0.91-0.98 at 244), the sound's
  map read directly points to the right side (0.73, 0.77), the head makes as many saccades to sound. **May be
  said: on this head the ability comes in between 64 and 84 units, is whole by 108 and flat to 756.** *Not to
  be said*: "size adds nothing up to 6,004 units" (that was the earlier head); nor why the largest fail (body
  or hearing: the gap experiment on the three kept adults is running, with its statement); nor that a larger
  head is worse (its life was the same hour, with sixteen times the sites to teach).
  *The plug with one set of cells silenced, first two stages* (three adults raised with timing cells, dark).
  Before the plug either set alone orients (timing silenced 0.35, 0.39, 0.46; level silenced 0.25, 0.28, 0.37;
  whole 0.37, 0.39, 0.48): statement 1 held, three of three. At once after the plug: whole 0.10, 0.09, 0.07;
  level silenced 0.26, 0.28, 0.35, what the same copies read before the plug. **May be said: the plug breaks
  the cells of level only; the timing cells still point right at once, and the whole head does not follow
  them.** *Not yet*: that adapting is leaning off the plugged code (the 60-minute stage is being lived; a
  random half silenced is the control there).
  *The paper's draft* (docs/paper/DRAFT_EMERGENCE.md) is rewritten on the standard head's numbers, with what
  is given said plainly (the remapping of sound by the eye's place, the reflexes of posture, the build-up) and
  [running] marks for the sets not read; the Doc is not changed until those are read, and its frame (prey
  first) is still to be written.
- **2026-12-07 10:16 (docs/PAPER_DATA_V2.md, the standard head).** *At 2,740 units the body is not the limit;
  the sound's map is.* The classical hearing driving these heads' own learned bodies reads 0.32, 0.32, 0.42 in
  the dark; their own hearing 0.12-0.16 (control 0.09-0.12). The statement held, three of three. **May be
  said: the large head learns its body well enough in the hour and does not finish its map of sound.** *Not
  to be said*: that more life would finish it (running, with a statement that it will not in two more hours,
  held weakly); that size harms (same childhood, more to teach).
  *The plug with one set of cells silenced, whole.* After 60 minutes with the plug: whole 0.34, 0.40, 0.44;
  timing silenced 0.24, 0.24, 0.40; level silenced 0.26, 0.34, 0.39; a random half 0.29, 0.33, 0.40. Statement
  2 (timing costs more than a random half, three of three) failed as stated: two of three, the third equal.
  Statement 3 held. **May be said: before the plug either code alone orients; the plug breaks the level code
  only; after an hour the map's weight is on timing (0.72-0.86) and either code alone orients again: the head
  both leans on the cue left whole and is taught the plugged one anew.** *Not to be said*: that the timing
  cells are necessary after adapting (silenced, the head stays at 0.24-0.40); why the level cells are taught
  again faster here than in lives with levels alone (one of three in two hours there).
- **2026-12-07 10:49 (docs/PAPER_DATA_V2.md, the standard head).** *The reflex by elevation*: three lives with
  the reflex in five sets by the gaze's elevation, three without, side by side. The sets come to 0.40-0.48 at
  60 degrees down, 0.85-0.93 at 30 down, 0.99-1.12 level, 0.77-0.93 at 30 up, 0.38-0.44 at 60 up; the cosine
  gives 0.50, 0.87, 1.00, 0.87, 0.50. **May be said: the head learns the geometry of its own neck, the cosine
  of the gaze's elevation, on both sides, three lives of three** (the earlier head learned the lower half
  only; I had stated the upper sets would stay near nil). *To be said with it*: it does not raise the bearing
  (0.40, 0.41, 0.25 with the sets; 0.45, 0.39, 0.39 without), so the option stays off. *Not to be said*: that
  it costs bearing (one life of three; my statement of "within 0.05" failed by 0.009).
  *The renderer*, two lives of three: 0.37 / 0.10, 0.40 / 0.11.
  *Literature read through a search agent* (docs/RESEARCH_DEPTH.md D20; docs/RESEARCH_LADDER_PREY.md 38):
  nothing from it is in the paper until each source is opened.
- **2026-12-07 13:37 (docs/RESEARCH_LADDER_PREY.md 38 read, two adults of three).** A hunter raised among prey of
  which half buzz, put among prey whose buzz comes from elsewhere: 0.50-0.81 caught a minute with both senses
  against 1.25-1.62 with its ears off, at once and still after an hour. **May be said (two adults; the third
  running): the standard head cannot weigh a sense down; a sound that misleads costs it over half its catch
  and an hour does not teach it otherwise.** With silent prey it hunts by sight at once, as well as with its
  ears off. *Not to be said*: that it "adapts" to silent prey (nothing changes in it; sight simply calls the
  saccades); anything from the half-width prey (they were no harder to see); that the map is erased by
  misleading pairings (it was not, in the one adult read). A reading moves by about half a prey a minute by
  itself.
- **2026-12-07 15:49 (docs/RESEARCH_LADDER_PREY.md 38 read, 40 read, 41, 42).** *The head cannot weigh a sense
  down*: three adults of three follow a misleading sound for the whole hour (0.44-0.81 caught a minute
  against 1.12-1.62 with ears off). *A first rule for the worth of a sense* (taught by what is seen where a
  saccade lands) saves it from the liar and costs it 0.4-0.6 a minute among honest prey: **nothing to claim
  from it; it is a negative with its reason (the judge was sight itself).** A second rule (the judge is the
  prey eaten) and a floor on sight's own noise are built with statements and running. *At dusk the standard
  head catches more with its camera dark than with poor sight*: **may be said as a limit**: a noisy sense
  drowns a good one in this map's competition. *Not to be said*: that the head "adapts to its prey"; that
  trust "works" (one version failed its second statement; the other is not read).
- **2026-12-07 18:04 (docs/PAPER_DATA_V2.md; docs/RESEARCH_LADDER_PREY.md 43).** *6,004 units*: 0.14, 0.15, 0.17 in
  the dark against 0.08-0.11: at the control, as 2,740. **May be said: on the standard head the ability comes
  in between 64 and 84 units, is whole from 108 to 756, and the two largest heads (2,740 and 6,004 units) do
  not finish it in the same hour of life.** With it: the 2,740-unit adults living on read 0.49, 0.33, 0.44
  after an hour more (the two-hour reading is running): the hour is what is short. *Not to be said*: "size
  adds nothing to 6,004"; "a larger head is worse".
  *The swap with rooms counterbalanced, three adults of four*: back by 120 minutes in nine runs of nine,
  whatever the order of rooms or one room alone; wires put back, the gaze goes the other way at once and
  still 30 minutes later, nine of nine. **May be said: the readaptation does not depend on the order of the
  rooms lived in, and the old map is not kept** (the fourth adult is running).
  *The worth of a sense*: three versions in a day, none yet meeting both its statements; nothing to claim.
- **2026-12-07 18:30 (docs/PAPER_DATA_V2.md).** *Another renderer, three lives of three*: in the dark 0.37 / 0.10,
  0.40 / 0.11, 0.47 / 0.09. **May be said: raised in the same room drawn by a second renderer the head
  orients to a voice in the dark on three lives of three, at the level of the first renderer.** The paper's
  sets on the standard head are now whole except the fourth adult of the counterbalanced swap and the
  two-hour reading of the large head living on; docs/paper/DRAFT_EMERGENCE.md holds them, and the Doc is
  changed from it today (the frame, prey first, still to be written).
- **2026-12-07 20:11 (docs/PAPER_DATA_V2.md, reaction times; the sizes).** *How fast the head reacts* (four adults,
  camera dark): the first saccade to a new voice at a median of 0.15 s (the saccade's own latency); the gaze
  on the speaker at a median of 1.05-1.25 s when it arrives; 0.39-0.57 of the talkers to reach are reached
  within two seconds (the control 0.06-0.13). **May be said: it begins to turn within a fifth of a second
  and is on the speaker in about a second, for four to six talkers in ten before they stop.** My statement
  of the first saccade's time was too slow. *Not to be said*: how this compares with the classical
  controller (not run) or with an animal (simulated steps of 50 ms are not an animal's time).
  *The 2,740-unit head with more life*: 0.37, 0.44, 0.47 after two hours more against 0.08-0.11: **may be
  said: the largest head read so far needs about three hours of life where the small ones need one, and
  then is level with them.** 6,004 units living on is running.
- **2026-12-07 20:45 (docs/PAPER_DATA_V2.md reaction row; docs/RESEARCH_LADDER_PREY.md "42 and 43 read").**
  *Against the classical controller, in time*: it moves first (0.05-0.10 s against 0.15), arrives no sooner
  (0.95-1.20 s against 1.05-1.25) and reaches no more talkers within two seconds (0.35-0.43 against
  0.39-0.57). **May be said: the head is as quick to a new voice as a classical controller with an ideal
  body; the controller's advantage is in staying on the talker.** I had stated the controller would reach
  more within two seconds; it did in one room of four.
  *A floor on sight's own noise*: its three statements hold; an option, off in the standard head; **may be
  said as a mechanism that keeps a noisy sight from drowning hearing, with no cost read in full light or
  among people.** *The worth of a sense*: three rules, none meeting its statements; **a limit: the head does
  not weigh its senses**; the rules are kept as options.
- **2026-12-07 21:59 (docs/PAPER_DATA_V2.md: the swap counterbalanced; pain).** *The swap, four adults in three orders
  of rooms*: all four statements hold (twelve runs of twelve back by 120 minutes; the order does not set the
  pace; wires put back: the other way at once and thirty minutes later). **May be said as written in the
  draft.** *Pain on the standard head*: with the range where the neck begins to follow learned from the
  joint's fatigue, the neck is fatigued 0.015 of the time against 0.13 with the range fixed, for the same
  bearing (0.39 against 0.41). **May be said: a felt joint teaches the head to spare its neck at no cost in
  orienting.** *With it*: the range runs to the end of what it is allowed.
- **2026-12-08 00:43 (docs/RESEARCH_LADDER_PREY.md, "44 read so far"; docs/RESEARCH_DEPTH.md D20-D21).** *The worth of
  a sense with a long examination*: the first statement fails (among decoys the option frees one adult of
  three), the third holds (no cost among honest prey). **Not to be said**: that the head learns how much a
  sense is worth. **May be said**: a rule that judges a sense by any prey eaten soon after its call rates a
  lying sound almost as an honest one (0.10-0.15 against 0.11-0.22), and why. The draft's sentence ("none yet
  frees the head from the liar within the hour") stands. *References of the knobs section*: fourteen sources
  opened by a search agent, the wording corrected to what each says (graded signals "in the neurons recorded";
  139,255 neurons and about 8,400 types; "wired apparently at random", not "not learned"; "J-turn" is not
  Budick & O'Malley's word). *Depth*: the paper's paragraph rests on the head of draft 1 until D21 is read.
- **2026-12-08 01:46 (docs/RESEARCH_LADDER_PREY.md: "44 read", "46 read so far", 47).** *The worth of a sense*: all
  three statements read with the long examination (1 fails, 2 fails, 3 holds). **Not to be said**: that the
  head weighs its senses. The draft says so and gives the reason (the judge rates a liar almost as an honest
  sound). *The gate on the teacher*: statements 1 and 3 hold so far (the eye's model 0.92 and 0.92 after an hour
  of dusk against 0.69 to 0.80 without; among people 0.40 against 0.37 in the dark); statement 2 not read.
  **Not in the draft until statement 2 is read.** *Stage 2a's world* (a body that advances in bouts, reach of
  half a metre) is built and checked; no head has lived in it: **nothing to say yet**. *The Doc* holds the
  knobs section's references (39 entries, one a paragraph) and the corrected wording; images and captions
  untouched; the rendered pages were not looked at.
- **2026-12-08 03:06 (prey record "46 read", 49; RESEARCH_DEPTH "D21, read so far"; PAPER_DATA_V2).** *The gate on
  the teacher*: all three statements hold (the second in two of three). **May be said** as in the draft's new
  sentence: gated by the picture's quality, the eye's model is kept through an hour of dusk (0.92, 0.91, 0.92
  against 0.69, 0.75, 0.80) at no cost among people. **With it**: one adult of three does not hunt as before
  when put back, and there the loss is on the hearing side, which the gate does not guard. *Depth on the
  standard head*: the route costs (0.33 against 0.40) and is thinned; **new: the route alone carries the
  sound's place at twice the control**. The draft's paragraph still gives the earlier head's numbers: **to be
  rewritten when the scaling is read, not before**. *6,004 units, two hours into the ears' life*: 0.07, 0.08,
  0.45; no statement for this age; **nothing to say until 120 and 240 minutes more**. *Stage 2a*: the first
  world was unfit (my fault in setting it: prey flew where no floor-bound body's eye could hold them, and went
  where the body could not); mended once before any life in it; **nothing about hunting with a body may be
  said yet**. The gains of the body's commands are learned in minutes (0.99 to 1.04), which may be said only
  as a check that the lesson works.
- **2026-12-08 04:45 (prey record 51, 52; RESEARCH_DEPTH "D21, read").** *Depth on the standard head*: read whole and
  in the draft and the Doc. **May be said as written there** (a second route is a poorer copy and costs; it is
  thinned; alone it orients at twice the control). *Stage 2a, the first hunting lives*: of five statements two
  fail (the floor is not low; the given parts do not beat it at once), one half holds (gains learned in
  minutes; the catch not raised by them), two hold (nearer the buzzing prey in the dark; nothing unlearned).
  **May be said**: a body under the head learns its two commands in minutes and approaches what the head
  perceives. **Not to be said**: that the head hunts better with a body. In this room it catches what a
  standing head catches, and with sight alone a tenth of it, because it ends at the floor's edge looking out.
  **Not yet**: that it catches twice as much in the dark (seen in three of three, not stated beforehand; it
  is statement 1 of the second set). Nothing of stage 2a goes in the paper of stage 1 beyond "Next".
- **2026-12-08 06:24 (prey record "52, read so far"; the draft's section 1).** *The paper's frame* is rewritten in
  the draft and the Doc: the ladder begins with prey and need; this head was raised among people and only looks;
  going to the prey is the next rung. **May be said as written there.** *Stage 2a, second set*: read at once and
  at ten minutes only; **nothing may be said** before the 60-minute readings (the six statements are for that
  age). Three checks of the measures: the roaming body's low "reflex slope" was the measure (the head carried in
  the body's own bouts with no neck command), not a loss (0.95 at once and 0.88 after ten minutes with the neck
  alone turning, as in the other bodies); against three fast prey a prey is within reach as often as chance
  puts it there (0.17 to 0.20), and it is then beside or behind the gaze (median 31 to 88 degrees); with
  hearing a place stands out on the map 0.36 to 0.82 of the time and no prey is within 10 degrees of it three
  times in four (whether by the window's edge or by a sound placed wrongly is being measured). **Not to be
  said**: that the body approaches fast prey.
- **2026-12-08 06:45 (prey record 53).** *Stage 2a, the second set, read whole*: all six statements hold. **May be
  said** (three hunters, an hour, sixteen-minute examinations): where prey is sparse and slow a head that stands
  catches next to nothing (0.00, 0.19, 0.06 a minute) and a body that goes and searches catches 0.69 to 0.94; with
  sight alone it is the searching that does it (0.25 to 0.50 against 0.00 to 0.12 without). Where prey is dense
  and as fast as the body, going is worth nothing with both senses, and something in the dark (0.44, 0.69, 0.75
  against 0.25, 0.44, 0.69). **To be said with it**: the first room favoured a hunter that waits; statement 4
  held by one prey; the catch rule is a strike on a look within half a metre. **Not to be said**: that the body
  pursues. Measured (expectations written before reading): a sound is placed on the prey's side (0.9 of the
  steps on a body), yet the buzzing prey is a median 60 to 88 degrees aside of the gaze when it calls, two
  seconds do not bring the gaze to it, and the body is no nearer after them (0.08 m at most). **Owed**: the
  reflex with the neck alone at 60 minutes for the two bodies. Nothing of stage 2a goes in the paper of stage 1
  beyond "Next".
- **2026-12-08 08:40 (prey record "54 read"; PAPER_DATA_V2, the sizes).** *Stage 2a, the third set*: of five
  statements four hold and one fails. **May be said** (three hunters, an hour, lives side by side): when the body
  waits for the eye and goes where the gaze rests, the gaze is on the calling prey about twice as much of the
  time and, with one slow prey and both senses, the catch about doubles (1.00, 1.44, 1.31 a minute against 0.44,
  0.50, 0.75); no body unlearns the reflex or the eye's model (the reflex with the neck alone 0.85 to 0.97 at an
  hour in fifteen lives). **To be said with it**: in the dark it does not catch more (statement 3 fails): by
  ear the body that waits does not close in, and the plain body does as well or better there. **Not yet**: the
  doubling with three fast prey and with the ears off (three of three, not stated beforehand). The bout that
  carries the head is ours, not what an animal with a neck does (54's literature). *6,004 units living on*: after
  120 minutes more two of three are still under 0.30 in the dark (0.10, 0.17, 0.46): its statement (1) holds;
  (2) is for 240 minutes more. Nothing of stage 2a goes in the paper of stage 1 beyond "Next".
- **2026-12-08 11:43 (prey record 55 read, 56, 57).** *Kris's direction of this morning*: giving up a prey has to be
  organic, no formula for the behaviour; the option `stay` was one and is out, its statements withdrawn unread.
  *The fourth set, what stood of it*: **may be said now, on two sets of lives** (three hunters each, an hour,
  side by side): with sight, a body that waits for the eye and goes where the gaze rests catches more than one
  that goes at the first sign (one slow prey, both senses: six pairs of six; ears off: five of six and six of
  six; three fast prey, both senses: five of six). **To be said with it**: by ear alone it is no better and
  perhaps worse, in both sets; letting the body follow the eye's saccade (`after`) does not mend that
  (statement 1 of 55 fails) and is kept off. Nothing is unlearned in any of these bodies. *The state cell*
  (57): running, read at ten minutes only; **nothing may be said**. Nothing of stage 2a goes in the paper of
  stage 1 beyond "Next".
- **2026-12-08 12:59 (prey record "57 read", 59).** *The state cell, first build* (one cell excited by the map,
  falling by itself in two minutes, one synapse onto the stride of the body's own bouts): of six statements
  four hold (1, 3, 5, 6) and two fail (2, 4). **May be said**: such a cell holds a state that follows what the animal meets
  (its activity higher among three prey than one, lower in the dark), keeps the body nearer its prey by ear
  (by 0.09 to 0.18 m), and nothing is unlearned. **Must be said with it**: it does not raise the catch by ear,
  and in the light the catch falls (one of three in each room within the margin). **Not to be said**: that
  staying near pays. The cause read so far: as built the state did not hold the body's own turns, which take
  the gaze off a prey one to three times a minute; its second synapse (onto the rhythm of those bouts) is
  built and running with six statements. The two numbers of the cell were set once and have not been moved.
- **2026-12-08 13:59 (prey record "58 read").** *The eye's lead of a saccade in the hunting rooms* (from the list of
  mechanisms kept): **may be said**: it is learned in a hunting life (its weight 1.3 to 1.7 after an hour among
  three fast prey) and does not pay there: fewer prey with both senses in three of three with fast prey and in
  two of three with one slow prey. It paid among prey three times faster looked at from afar (sections 33, 34);
  the two readings stand side by side and the mechanism is kept, off.
- **2026-12-08 15:05 (prey record "59 read").** *The state cell with both synapses*: of six statements three hold
  (4, 5, 6) and three fail (1 in the room of one prey, 2, 3). **May be said**: a cell that holds the body's own
  movement down for minutes after a prey is perceived costs nothing among many prey and by ear, and costs
  where one prey has to be found again by sight (0.31 to 0.62 a minute against 0.56 to 1.06 with the ears off):
  in these rooms a body held still does not search. **The cell is kept, off**, as written beforehand; the body
  keeps `roam`'s two seconds, which are a given of mine and are said to be. **Not to be said**: that this hunter
  gives up a prey by a circuit. It does not yet: it stops pursuing when nothing stands out (as the larva does
  when its prey is taken away), and what it does next is still set by a timer.
- **2026-12-08 16:24 (prey record 62; "60 read", one slow prey).** *Kris's second direction of the day*: the real
  mechanism is implemented even where a rule of mine does better; the hunter of stage 2a now carries the state
  cell in place of the timer, the store and need cell, and the eye's lead, and the timer body is only a
  reference beside it. *The hunter with a store* (read on the timer body, one slow prey, three hunters, an
  hour): **may be said**: with living costing 0.6 prey a minute, the head that stands is empty within half an
  hour (5 to 11 prey in the hour) and the body that goes is never empty (65 to 69 prey; its store 0.80 to
  0.98). **Must be said with it**: the need cell as wired to the eye does not reach the body: fed, it does not
  rest (the same metres with the need cut), and hungry it catches one prey more in sixteen minutes, which is
  nothing. The costs were set once and not moved.
- **2026-12-08 19:17 (prey record "62 read", "64 read"; PAPER_DATA_V2 "More lives").** *The hunter as it stands*
  (the state cell in the timer's place, store and need cell, the eye's lead): **may be said**: it lives off what
  it catches in both rooms (never empty; 43 to 54 prey an hour with one slow prey, 78 to 86 with three), eating
  two thirds and nine tenths of what the reference with the timer eats. *The eye's sustained channel as first
  built*: **must be said as a fault of the design, not of the idea**: a still prey is marked (0.92 to 1.00 of the
  steps against 0.04), and the hunter starves (one or two prey in the hour, empty three quarters of it): the
  cell was a detector of dark spots speaking to the whole map, without the frog's condition that the thing
  arrive by movement. Being corrected to a latch at the fovea; nothing may be said for the channel yet. *Paper
  of stage 1*: six more standard lives with the swap and twelve size lives are running, their statements in
  PAPER_DATA_V2; nothing new may be said until they are read.
- **2026-12-09 00:06 (PAPER_DATA_V2 "More lives"; prey record "66 read").** *Paper of stage 1, on ten lives*: **may
  be said**: gaze on the talker in the dark 0.35 to 0.44 (mean 0.39; controls 0.11 or under) in ten lives of
  ten; with the ears swapped 0.01 to 0.03 at once and 0.36 to 0.42 two hours later in nine of nine read (the
  tenth to come); by size 0.10 at 64 units (none of ten above twice its control), 0.29 at 84 (nine of ten), 0.33
  at 108 (ten of ten), 0.39 at 244. **No longer to be said**: that the ability is whole by 108 units. **Not yet**:
  anything about 172, 460 and 756 units beyond their three lives (seven more of each are running). *The latch at
  the fovea*: **nothing may be said for it**: the still prey is marked and the hunter starves (the latch sets
  itself; nothing ends a look). The sustained channel is not in the hunter that other things are read on until a
  build of it lives.
- **2026-12-09 01:25 (PAPER_DATA_V2, the end).** *Paper of stage 1*: **may be said**: with the ears swapped the gaze
  is back at 0.36 to 0.42 two hours later in ten lives of ten; 172 units stand at 0.35 on ten lives (nine of
  ten above twice their control); **the 6,004-unit head, five hours into its life, orients as the standard head
  does after one (0.36, 0.44, 0.47 in the dark; controls 0.09 to 0.10), its eye's map at 0.65 to 0.70 and
  rising.** **To be said with it**: the mark set beforehand for its eye's map (0.70) was reached in one life of
  three; one life (seed 33) is low at every size it was run at and has not yet been run on the standard head.
  **Not yet**: 460 and 756 units on ten lives.
- **2026-12-09 03:17 (PAPER_DATA_V2, the end; the draft rewritten; prey record "67 read").** *Paper of stage 1, as the
  draft now says it*: gaze on the talker in the dark 0.38 on average over twenty-three lives, twenty-two of them
  between 0.33 and 0.45, against 0.08; one life at 0.14 is a poor childhood (its ears' room taught badly) and is
  at 0.38 after an hour more of life; the swap back at 0.36 to 0.42 in ten lives of ten; **the size curve on the
  same ten lives: 0.10, 0.29, 0.33, 0.35, 0.36, 0.37, 0.37 at 64, 84, 108, 172, 244, 460, 756 units**; the
  6,004-unit head at 0.36 to 0.47 after four hours more. **Withdrawn**: "whole by 108 units" (it was written on
  three lives). **Still on three lives and said so**: 2,740 and 6,004 units, the four side sizes, the bodies, the
  raised-blind and raised-deaf lives, the real rooms, the second renderer. *Stage 2a*: the sustained cells that
  mark and hold nothing are in the hunter (it lives, its eye is free, a still prey is marked); **not to be said**:
  that it eats more for it.
- **2026-12-09 04:51 (PAPER_DATA_V2, the end; prey record "68 read").** *Paper of stage 1*: **may be said**: in the
  examination rooms of ten of the head's lives the classical controller (cross-correlation, the microphones'
  geometry and a perfect body given) has the talker in its gaze 0.45 of the talk time, a network with labels
  0.43, a linear map with labels 0.41, this head 0.39, an oracle 0.67; the classical one is above the head in nine
  of the ten rooms, by 0.06 on average; with the ears swapped all three stay at 0.07 or under and the head is back
  at 0.36 to 0.42 in two hours. **Withdrawn**: "0.45 against 0.40" as a pairing on four adults (the sentence now
  stands on ten). *Stage 2a*: **may be said**: the hunter as it stands lives among three fast prey as among one
  slow one (no hunter of twelve ever empty), and there its need makes the body rest when fed and go when hungry.
  **Not to be said**: that the marking cells or the two parts together make it eat more (three hunters, seen
  after the fact); **to be said with it**: one hunter of three was once held 13 s by a place with no prey.
- **2026-12-09 05:36 (PAPER_DATA_V2, the end).** *Paper of stage 1*: **may be said**: the controllers' order holds on
  ten further sets of rooms (classical 0.46, network 0.41, linear 0.39, head 0.36, or 0.39 without the poor
  childhood); in the poor childhood's own examination rooms the controllers read as elsewhere (0.41, 0.34, 0.34),
  so the low 0.14 is the head's and not the rooms'. *Stage 2a* (prey record 70, 71): **may be said**: the hunter
  as it stands catches a prey it has just looked at no more often than a body standing still would find it
  within reach, and a body that walked to where the prey was would be within reach in four looks of five
  (computed, an upper bound). **Not yet**: anything for a mechanism that keeps the place (not built; its design
  is the eye's map's memory response, from the colliculus literature).
- **2026-12-09 07:05 (prey record "72 read", 73, 74).** *Stage 2a*: **may be said**: the eye's map has a memory
  response (cells charged by seen change, a second long, handed on by the eye's and the head's own movement); the
  hunter lives with it in both rooms with what it learned intact. **Not to be said**: that it makes the hunter
  catch or eat more among three fast prey (it does not: one of three); with one slow prey a prey looked at is
  caught more often (0.45 to 0.49 against 0.31 to 0.39 of looks), seen after the fact on three hunters.
  **To be said with any hunter so far**: its fixation pool could hold the gaze with nothing in it (holds of up
  to 20 s facing nothing); the floor that ends this was built on 2026-12-06 and wrongly left off for the catch;
  it is on from here (lives running). **Open**: the marking of still things has no animal found behind it (a
  frog does not go to a still thing by sight).
- **2026-12-09 08:26 (prey record "74 read", 75 to 77).** *Stage 2a*: **may be said**: with the floor under the
  fixation pool no hunter of twelve is held more than 2.5 s by a place with no prey (10 to 20 s without);
  the hunter's body follows a look through (five or six bouts, 0.7 to 0.8 m nearer) and **the catch is lost at
  arm's length to prey that stand beside it outside the eye's 60 by 40 degree field**; without the cells that
  mark still things the hunter eats no less in either room. **Not to be said**: anything between kinds in the
  room with one slow prey on three lives (the same kind run twice differs as much as kinds do; the room is at
  the edge of a living); that the memory cells raise the catch after a look there (withdrawn, it was one run).
  **Open, Kris's to say**: the marking cells; the camera's field of view and a periphery; the floor in the
  stage-1 head.
- **2026-12-09 10:44 (PAPER_DATA_V2, the end).** *Paper of stage 1*: **may be said**: a floor under the fixation
  pool's hold (needed among prey, where the pool could hold the gaze with nothing in it) leaves the stage-1
  numbers as they are: in the dark 0.39 on ten lives with it against 0.38 on five beside and 0.39 on the
  paper's ten; the control, both senses, the reflex and the eye's map alike. **Not run with it**: the swap.
  **Withdrawn**: that the poor childhood's room taught its ears badly (the same seed and rooms gave 0.32 the
  second time; another head learned in that room at 0.40).
- **2026-12-09 11:34 (prey record 78 to 80 and the checks).** *Stage 2a, the periphery*: **nothing may be said for
  it yet.** A first build of wide cells around the eye's map was run in six lives with a failed check of its
  build let pass (my error); three of its calls in four answered no prey (what the hunter's own movements leave
  over in the picture); what "79 read" said of a periphery's effect on the hunt is withdrawn. A mend failed its
  check and was not run. **May be said**: what a periphery inside this camera's frame could see (a moving prey
  in half to two thirds of the stays lost at arm's length, for a third to half a second).
- **2026-12-09 14:59 (prey record "79 read on the build of 11:49").** *Stage 2a, the periphery*: **may be said**:
  twelve wide cells around the eye's map (seen change; a cell's strongest subunit less the strongest change
  outside its field; they excite the map's edge sites) make the hunter among three fast prey eat a third more
  in its hour (median 107.5 prey against 73; six of six above six of six side by side; p = 0.005), finding more
  prey to go to (more looks at the same rate of catching after one; by sight alone 1.68 a minute against 0.99),
  with nothing unlearned and no hold on nothing. **To be said with it**: the build's own check failed by its
  letter on two of three criteria and the lives were run at Kris's word; the first build's lives are withdrawn;
  one room, six lives a kind. **Not yet**: the room with one slow prey; the robot's own camera.
- **2026-12-09 16:07 (Kris: "hazte las referencias no más", "decláralo tú").** *Paper of stage 1*: **every reference
  checked against its source** by the assistant's search agents (35 listed and 5 more; record and links in
  docs/paper/REFERENCES_CHECKED.md): one wrong paper (Sperry 1943 is a newt; the frog is 1944), sixteen sentences
  or table cells reworded to what the sources say, five entries added, four sources not openable and cited for
  their standard reading. The rule "every reference opened by a person" (above, several times) is dropped. The
  statement on the use of AI is written (the assistant's part stated plainly); the author line is "Kristofher
  Muñoz" with his ORCID, put in at build time and in the Doc only. Left before Codex's review: none.
- **2026-12-09 16:24 (prey record "82 read").** *Stage 2a*: the body's own bouts now come from the larva's circuit (a
  drive cell rising to threshold with noise; a side pair that tires; the larva's mix of turns and forward bouts).
  **May be said**: it is built as stated (waits of 1.2 s with a coefficient of variation of 0.5 at full drive; the
  side held some 9.5 s; own turns go to the pair's side) and the hunter lives with it, nothing unlearned. **Not to
  be said**: that it changes what the hunter eats among three fast prey (it does not: 97 against 99), or that
  own turns persist in this hunter (its own bouts are too rare, 10 to 30 s apart, for the side's persistence to
  show).

- **2026-12-09 17:58 (prey record "83 read").** *Stage 2a, where prey are scarce*: **may be said**: the hunter as it
  stands (with the far cells and the larva's own-bout circuit) lives in the room with one slow prey (ten lives:
  the store above half at the hour in all ten, never empty, nothing unlearned), and **with the larva's
  own-bout circuit it eats a fifth less than with the old rule** (median 46 against 59 in the hour; lower for
  each of the three adults, the copies crossing once; rank test p = 0.0004), the two alike in two-minute
  examinations from the room's middle. **To be said with it**: ten lives a kind are copies of three adults;
  the circuit stays (a real mechanism, built right). **Not yet**: why (section 84 reads it).
- **2026-12-09 20:32 (prey records "86 read", "88 read").** *Stage 2a*: **the loss of a fifth above is withdrawn
  as a property of the larva's own-bout circuit**: on ten adults, one copy each, paired, `now` ate less for five of
  ten (p = 0.41; median ratio 1.00); hunt22's loss belonged to its three adults and their rooms. **May be said**:
  the circuit changes nothing measurable in what the hunter eats, with three fast prey or one slow; it turns the
  body less (by a fifth to a quarter in searches) and finds a silent prey no later. **May be said**: a silent,
  slow prey that starts behind the hunter is not looked at within four minutes in some four trials in ten, and in
  those the prey almost never came into the camera's frame: the search fails at bringing it into view, not at
  seeing it. **To be said with it**: one room; examination trials begin with the state cell as after a catch.
- **2026-12-09 21:31 (prey records 87 to 95).** *Stage 2a, the search*: **may be said**: where prey are scarce, what
  the hunter eats is set by its search for silent prey; through such a search a "state cell" (built from the
  larva's persistent raphe group) is kept in its local state by false places on the eye's map, about one every
  three seconds, most of them held by the map's memory cells and charged by the slip a slowly turning head leaves
  at single strong edges (read step by step on ten adults). Two mends taken from the sources were built and put
  down by their own checks (the memory spent at its saccade: check unreadable; an object-motion surround: false
  places down by a quarter, not half). **Not to be said**: that either mend helps the hunter (no life ran on them).
- **2026-12-09 23:54 (prey records 96 to 98, "97 read").** *Stage 2a, the state cell from its source*: **may be
  said**: the hunter's state cell, first built as excited by whatever stands out on its eye's map, was rebuilt
  from the larva's exploitation state as its source describes it (Marques et al. 2020: discrete triggers,
  spontaneous at random and weakly a catch; a trigger signal falling in some 46 s; a state that integrates it and
  runs down linearly over minutes; the form and three constants the source's, three numbers mine and stated
  before any run); with it, on ten adults in the room with one slow prey, the hunter ate more (nine of ten adults,
  one the same; median 58.5 against 52.5 prey an hour; p = 0.004), nothing unlearned; in four-minute searches
  for a silent prey its state cell was half as active and its body moved four times as often, and it found the
  prey a little more often (65 trials of 200 with no look against 89), not shown sooner (p = 0.053). **To be said
  with it**: one world, one pair of rooms per adult; read again in other rooms and with three fast prey (99).
- **2026-12-10 01:26 (prey record 99 (a), "99 read").** *Stage 2a, the state cell from its source, other rooms*:
  **the 23:54 entry's "the hunter ate more" is withdrawn as a finding**: read again on the same ten adults in
  rooms of the same world they had not lived in, the hunter with the rebuilt cell ate more for seven, the same
  for one, less for two (median 54.5 against 47.5 an hour), short of the mark stated before the run (one-sided
  p = 0.080); by that statement the first gain belongs to its rooms. Also missed at 23:54: in the short
  examinations (two minutes, learning off) the rebuilt cell catches fewer a minute, in one sense of each room
  set (eight of ten adults less; p = 0.021 and 0.035, two-sided). **May be said**: the cell was rebuilt from its
  source and the hunter keeps living with it (store, nothing unlearned, no long holds on nothing, in both room
  sets). **Not to be said**: that the rebuilt cell makes the hunter eat more. (The 23:54 p was two-sided.)
- **2026-12-10 03:07 (prey record 99 (b)).** *Stage 2a, the state cell from its source, three fast prey*: **may
  be said**: with the state cell rebuilt from the larva's exploitation state the hunter eats as much as before
  among three fast prey (median 96.5 against 97.0 an hour, ten adults; the mark stated before, nine tenths, met)
  and keeps living (store, nothing unlearned, no long holds on nothing). Over section 99: it costs the hunter
  nothing measured in two worlds and three room sets. **Not to be said**: that it makes the hunter eat more.
- **2026-12-10 05:52 (prey record 100, "100 read").** *Stage 2a, the examinations*: the lean of the two-minute
  examinations against the rebuilt state cell (01:26 entry) is **withdrawn**: its sign changes from room set to
  room set, and in ten-minute examinations (eighty minutes a hunter) the two cells catch alike (p = 0.92). In a
  third room set the rebuilt cell's hunter ate more again (eight of ten adults; p = 0.004); by the statement made
  before that run it does not restore the claim. **May be said**: over three room sets of the one-slow-prey world
  the hour's eating went the same way each time (nine, seven and eight adults of ten more), at the stated mark in
  two; the kept hunters, examined in fresh rooms, catch alike. **Not to be said**: that the rebuilt cell makes the
  hunter eat more.
- **2026-12-10 07:26 (prey record 102, "102 read").** *Stage 2a, the turn after a touch, from its sources*: the
  floor's edge is felt as a touch with a side (two touch cells, a side each), and a one-sided touch is followed at
  once by a full turn away from the touched side (the crossed escape of every animal read in section 101; given:
  the crossing and that it comes at once). **May be said**: with it the body turns away from the edge it touched in
  nearly every case (the heading two seconds on, 328 of 330, against 247 of 774 without it, where the body goes
  back toward the edge more often than not), runs into the edge a third as often (3.2 against 9.0 steps stopped a
  minute; ten adults of ten fewer, p = 0.002), and keeps living (store, nothing unlearned, no long holds on
  nothing). The first build, the touch put onto the cells that hold the side of the body's turns, failed its check
  (0.57) and was mended to the source before any life ran; say so with it. **Not to be said**: that it eats more
  or less (56.5 against 59 an hour, p = 0.41). One world (one slow prey), one room set; three fast prey next.
- **2026-12-10 09:16 (prey record 103, "103 read").** *The escape from a touch, three fast prey*: **may be said**,
  over two worlds (one slow prey; three fast prey), ten adults each, an hour: the hunter with the escape keeps living,
  turns away from the edge it touched in nearly every case (328 of 330; 144 of 144), and runs into the edge some
  60 % less often (3.2 against 9.0, 1.4 against 3.5 steps stopped a minute; ten adults of ten fewer in each world);
  it eats the same (p = 0.41, 0.36). **Not to be said**: that it eats more.
- **2026-12-10 10:56 (prey records 104 to 109).** *Stage 2a, how far the body goes a bout*: the sources give the
  larva's advance as its own command, graded by the prey's distance near it (a tenth of the distance a bout:
  Bolton et al. 2019). The hunter has one eye. **May be said**: (1) the parallax of its own forward advance cannot
  tell the distance of a prey it heads toward (two thirds of its strides go within 10 degrees of the prey, where the
  shift is below the eye's map's error); a build that read it was checked and not run (a distance read in 6 of
  321 readings); say so with the next point. (2) Cells that read a dark spot's size at the place, with what each
  size means for the world's prey given (as the larva's prey cells are tuned at birth), give a stride that follows
  the prey's distance (rank correlation 0.48 to 0.62 in each of ten adults, an hour, one slow prey), and the hunter
  keeps living with it. (3) **It eats less**: 53.5 against 60 an hour (nine of ten adults less; p = 0.004), 38 bouts
  a catch against 27: in this world nothing punishes a long stride. **Not to be said**: that grading the stride
  helps the hunter; that the head learned the distance (it is given). The mechanism stays (it is the source's).
- **2026-12-10 12:45 (prey records 110, 111).** *Stage 2a, the stride*: 109's size cells read a prey off the spot's
  centre at a bout's asking and so too near (a prey at 0.79 m read as 0.30 to 0.43 m); cells that tile the retina
  (each size's best-centred cell near the place) read it right. **May be said**: with them the stride follows the
  prey's distance more closely in ten adults of ten (rank correlation 0.75 to 0.90 against 0.47 to 0.62), the hunter
  keeps living, and it eats as with 109's reading (54 against 55.5, p = 0.96). **Still to be said with it**: the
  hunter with a graded stride eats less than with the fixed one (109). **Not to be said**: that the size cells were
  learned (given), or that a hunter learned what a size means (a rule tried offline did not learn: 110).
- **2026-12-11 03:40 (prey record 114, "114 read").** *Stage 2a, does hunting appear with size*: the hunter as it
  stands at four sizes of stage 1's curve, ten adults a size raised anew with the same code and childhood, an hour's
  hunt with one slow prey. **May be said**: with 64 units the hunter starves (21.5 prey an hour, no store left in ten
  of ten, its body calibrated as well as any); with 108 it lives (52; ten of ten); with 244, 58; with 756, 63.5.
  64 eats less than 244 in ten seeds of ten (stated before); 108 less than 244 (eight of ten; p = 0.008) and 756 more
  (nine of ten; p = 0.010), read with no direction stated. Hunting appears between 64 and 108 units, as orienting by
  ear did, and unlike it goes on rising with size to 756 in the same hour. **To be said with it**: one world, one
  hour; 84 and 172 units not run; the 756-unit eye's map is not whole in its hour (0.66).
- **2026-12-11 04:28 (prey record 115, "115 read"; Kris: let it adapt for 240 minutes at least).** *A sound that lies*:
  ten adults lived four hours among prey whose buzz comes from somewhere else. **May be said**: the head as it is goes
  on following the lying sound (freed in one adult of ten at one hour and at four, though its catch with both senses
  rises from 0.44 to 1.25 a minute); with a learned worth for each sense, taught by prey eaten soon after a saccade
  that sense called (`TRUST=over`), it is freed in four adults of ten at one hour and **eight of ten at four hours**,
  sound weighed under sight and not shut off; put back among honest prey both catch as before on the medians.
  **To be said with it**: examinations of eight minutes; one adult with the rule was misled by honest sound when put
  back; the rule starts in an adult, not from birth; not yet in the hunter with a body. This replaces the paper's
  sentence that none of three rules frees the head within the hour (true of the hour; say the four hours with it).
- **2026-12-11 06:22 (prey records 116, 117, "117 read").** *Stage 2a, a strike of the hunter's own*: in a world
  where only a strike's contact catches, the hunter with an innate strike (gaze on a prey straight ahead, read within
  0.45 m by its size cells; one fast bout) strikes 2.7 times a minute and **catches with 0.23 of strikes** (the larva:
  about half); it eats two thirds of what the hunter of the present world eats (37.5 against 56.5 an hour; ten of ten
  less) and **does not keep its store** (above 0.3 at the hour in two adults of ten). **May be said**: exactly that;
  nothing learned before is lost. **Not to be said**: that the hunter can live by striking. Why it misses is not read
  yet.
- **2026-12-11 10:41 (prey records 114 with its knee, 118).** *Stage 2a.* **The size curve whole** (six sizes, ten adults
  each, raised anew): prey eaten in the hour 21.5, 49, 52, 56, 58, 63.5 at 64, 84, 108, 172, 244, 756 units; 64 units
  starve (ten of ten), 84 live (ten of ten; more than 64 in ten seeds of ten); **hunting appears between 64 and 84
  units, where orienting by ear appeared in stage 1**, and goes on rising slowly to 756. Figure:
  docs/figs/fig_hunt_size.png. **A strike of the hunter's own**: in a world where only the hunter's strike catches
  (contact on the floor within the room's stand-off; the first such world was wrong and is withdrawn with its
  finding that the hunter starves), the hunter strikes 1.4 times a minute, 0.69 of strikes catch, it keeps its store
  (ten of ten) and eats as much as under the room's rule (56 against 57; p = 0.40). **To be said with it**: the
  strike is given, not learned; one world, one hour.
- **2026-12-11 11:36 (prey records 119, 120).** *Stage 2a, a prey that flees an approach* (copepod-like: it senses the
  closing speed over the cube of the distance, the threshold set in each animal's own units; it darts 1 to 4.6 m
  away). **May be said**: the hunter as it stands starves among such prey (0 to 1 caught in ten minutes, three
  adults; with a fixed or a graded stride alike), and why: its last approach before the strike alerts the prey by
  millimetres, because one camera reads a prey's distance to a factor of 1.4 and no finer (a sheet of size cells
  twice as fine reads worse, not better, at this eye's grain). **Not to be said**: that the larva's graded stride lets
  this hunter pass under a fleeing prey's threshold (the numbers say it would with the distance known exactly; this
  hunter does not know it so). No hour lives were run in this world.
- **2026-12-11 17:29 (prey record 121).** *Stage 2a, the worth of a sense in the hunter with a body.* **May be said**:
  among prey whose buzz lies, the hunter with the rule for a sense's worth (taught by the need met) ate more than the
  same hunter without it in ten adults of ten over four hours (median 181 prey against 122; p = 0.002), and the
  lying sound, which costs nearly half the catch at first, costs nothing by four hours. **With its limits**: the
  hunter without the rule also mends with time (19 prey in the first hour, 41 an hour in the last two); with the
  rule it still eats a fifth less than among honest prey (45 an hour against 56) and its store runs low (median 0.37,
  empty a median 12 minutes of 240). **Not to be said**: that the rule makes the hunter whole among decoys.
- **2026-12-11 18:31 (prey record 122).** *Stage 2a, the strike's call learned.* **May be said**: which sizes call a
  strike need not be given; a hunter born with every size cell as likely as not to call one finds within the hour,
  from its own strikes' ends, which sizes catch (the share of strikes that catch by cell: 0.01 to 0.09 for the five
  smallest, 0.39, 0.81, 0.64 for the three largest), and eats as much as the hunter that was told (median 57 prey an
  hour against 56; ten adults). **With its cost**: twice the strikes (0.34 catch against 0.69). **Not to be said**:
  that the marks stated for the synapses were met (five adults of ten; the marks were too tight and are recorded as
  failed), or that the learned call is the hunter's standard (it is not yet).
- **2026-12-11 20:39 (prey record 124).** *Stage 2a, why a lying sound keeps half of sight's say.* **May be said**:
  among prey whose buzz lies, what a call by sound earns is sight's meals and nothing else (every one of 21 such
  calls that ended in a meal had a call by sight before the meal; 209 calls that landed on the decoy with no call
  by sight after them ended in none; three adults, 20 minutes). That alone would leave the sound a fifth of
  sight's say or less; the rest of the half seen at four hours comes from the rule's own drift back, which was
  built to act at every step and not only while a sense rests (the rule replayed over the recorded calls gives
  the lives' worths to 0.002). **Not to be said**: that the mend (section 125) works; it is not read yet. Section
  121's result (the rule frees the hunter, ten of ten) was obtained with the drift as built and stands as that.
- **2026-12-11 21:35 (prey record 125).** *Stage 2a, the drift gated by a sense's waiting calls.* **Not to be said**:
  that it mends the lying sound's half say. Its build check failed one statement of two (the sound has no call
  waiting half the time), the rule would leave the sound at 0.36 to 0.41 of sight's say, and no long lives were
  run. **May be said**: the half say is the balance of two numbers set by hand (the lesson's rate and the drift's
  time), which are now being set from what is known of extinction and recovery in animals.
- **2026-12-11 22:25 (prey record 123).** *Stage 2a, a prey of another size.* **May be said**: told nothing of reach,
  the hunter finds which sizes catch in the world it lives in; with a prey two thirds the size its strike call
  sits one size cell lower than with the standard prey, within the hour, in ten adults of ten, and over four hours
  it eats a little more than the hunter with the given call (median 201 prey against 194.5; more in seven of ten,
  the same in two; p = 0.016). **With its cost**: half again as many strikes (0.44 catch against 0.68). **Not to be
  said**: that the given call fails with a smaller prey (it loses little: 48 prey an hour against 56 in the
  standard world), or that the learned call is the hunter's standard (decided after the larger prey, section 127).
- **2026-12-12 01:23 (prey records 128 to 131).** *Stage 2a, two eyes.* **May be said**: at this camera's grain the
  difference between two views 18 cm apart tells a prey's distance between 0.3 and 0.8 m within a factor of 1.06
  (the size of its image: 1.2), measured in a diagnostic and again inside the hunter (three adults, some 200 bouts
  each time); the mechanism is the larva's (it strikes when the prey is on a zone of both retinae; with one lens it
  strikes from too far: Bianco et al. 2011, Gebhardt et al. 2019, Mearns et al. 2020). In the fleeing world, in a
  short check, half of the strikes then catch against a quarter (19 prey in 39 strikes against 14 in 57; three
  adults, sixteen minutes each). **With its limits**: when the map's place is off the prey and beside dark
  furniture the cells read a false near thing (4 bouts in 100 after a floor set once); the eyes do not turn
  inward; the prey still gets away at nine approaches in ten, at the hunter's last approach bout (126 flights of
  145). **Not to be said**: that the hunter lives among prey that flee (four-hour lives are running, section 132).
- **2026-12-12 01:39 (prey record 127, and the three sizes).** *Stage 2a, the strike's call follows the prey.* **May
  be said**: with prey of three sizes (two thirds, the standard, half again) the hunter born knowing nothing of
  reach ends with its strike called by the size cells that catch for that prey (4 to 8 degrees; 8 and 11.3; 11.3),
  in ten adults of ten each time, within the first hour, and eats as much as the hunter told its reach (201
  against 194.5; 57 against 56 an hour; 201 against 198.5). The learned call is now the hunter's standard. **With
  its cost**: more strikes (0.34 to 0.44 catch against 0.45 to 0.69). **Not to be said**: that it eats more (it did
  in seven adults of ten with the smaller prey, five of ten with the larger; the statement for the larger failed).
- **2026-12-12 07:20 (prey record 132).** *Stage 2a, the prey that flees, four hours.* **May be said**: where the
  prey takes flight from a fast approach, the hunter with two eyes eats half again what the one-eyed hunter eats
  (median 174 prey in four hours against 117; ten adults of ten, p = 0.002) and its store is empty a quarter of an
  hour instead of an hour and a half; with the strike's call learned over the binocular cells it eats 181.5 (more
  than with the given call in seven adults of ten, p = 0.08), is empty nine minutes, and its call ends on the
  cells for 0.47 to 0.57 m in ten adults of ten (0.81 of the strikes from the 0.52 m cell catch; 9 of 3,185 from
  beyond 0.63 m). That is four fifths of what it eats where nothing flees. Two eyes are now in the hunter's
  standard. **With its limits**: the prey still gets away five times for each time it is eaten; the chase costs
  two and a half times the standard world's travel and four to five times its bumps, and the store ends under 0.3
  in six adults of ten (section 83's marks for "lives" fail in every kind); the learned call makes twice the
  strikes (0.29 catch against 0.50). **Not to be said**: that two eyes help in the standard world over hours
  (section 133 is running); that the hunter has learned to approach slowly (the stride near the prey is a given
  share of the distance read).
- **2026-12-12 08:00 (docs/PAPER_DATA_V2.md, the real rooms on ten lives).** **May be said**: raised in recordings
  of real rooms, the head orients to a voice with the camera dark above its control in ten lives of ten and above
  twice its control in eight (0.15 to 0.45, mean 0.33, against 0.04 to 0.14; the statement made before the seven
  new lives holds). **With its limits**: two lives of ten are weak (0.16 and 0.15), one of them barely above its
  control; why is being looked at (the head or the eight recordings it is examined in: a diagnostic is running);
  recordings, not a robot. **Not to be said**: that the weak lives are explained.
- **2026-12-12 10:25 (docs/PAPER_DATA_V2.md, what a weak real-room life is).** **May be said**: the two weak lives
  of ten are weak heads, not hard examinations: lived again (to the third digit) and examined in other lives'
  test recordings they stay at 0.07 to 0.23, while two strong heads score 0.34 and 0.42 in one weak life's
  recordings and 0.21 in the other's. **Corrected in the paper**: it had said the third life's eight recordings
  were the hard ones of the set; they are not. **With its limits**: why the two heads learned poorly is not known
  (not the mix of recording sites in their forty); one of the two test sets is also harder; four adults.
  **Not to be said**: that a weak life recovers by living longer (not run).
- **2026-12-12 12:52 (prey records 134 to 140).** *Stage 2a, why the prey still gets away, and a mechanism that
  learned well and brought nothing.* **May be said**: with the strike's call learned over cells for a size and a
  disparity together (9 x 22 synapses, nothing given about the prey's size or the reach), the hunter ends, in ten
  adults of ten, striking where a spot is near by its two eyes and as large as a prey is there, and those strikes
  catch nine times in ten (5.7 degrees at 0.52 m: 505 of 551). **And it eats no more** (median 179.5 prey in four
  hours against 181.5; more in the last two hours in five adults of ten): the statement failed and the option is
  off. **Also may be said**: where the prey flees, a third of the flights begin with the prey already within
  reach; half of the two eyes' near reads are false (the gaze at the foot of dark chequered furniture, not on
  the prey). **Mine, wrong and recorded**: three statements about what tells a false near read (one hill; cells fed
  by size cells; the size inside that row) failed before the middle eye's size read was found; a wrong name
  (two size cells for three) set right. **Not to be said**: that pair cells help the hunter; that the remaining
  loss is understood (the turn that also advances near the prey is a guess from one diagnostic).
- **2026-12-12 12:57 (prey record 133).** *Stage 2a, two eyes in the standard world.* **May be said**: where
  nothing flees, the hunter with two eyes eats exactly what the one-eyed hunter eats (median 205.5 prey in four
  hours each; ten adults, five and five), with no adult empty for more than five minutes; so two eyes cost
  nothing there and are worth half again the prey where it flees (132). **Not to be said**: that two eyes help in
  the standard world (I expected a little, and there is none).
- **2026-12-12 13:09 (docs/PAPER_DATA_V2.md, a weak head that lives on).** **May be said**: forty more recordings
  did not mend the two weak real-room heads (0.149 to 0.157 and 0.162 to 0.204; a strong head 0.446 to 0.473).
  **With its limits**: one of them rises a little at each examination (0.16, 0.18, 0.20) and was not followed
  further. **Not to be said**: that a weak real-room life recovers with time, as the simulated room's did.
- **2026-12-12 17:37 (prey record 141).** *Stage 2a, the standard hunter among prey whose buzz lies.* **May be
  said**: with the rule for a sense's worth the standard hunter (two eyes, the learned call) eats 183 prey in
  four hours among decoys against 124 without it (ten adults of ten, p = 0.002), as the hunter of 121 did (180.5
  against 126); its store is empty a median four minutes of the 240. The standard's numbers in its four worlds:
  205.5 where the buzz is honest and nothing flees, 181.5 where the prey flees, 183 among decoys with the rule.
  **With its limits**: the rule is an option, not in the standard set; at four hours the lying sound still costs
  a tenth of the catch (0.64 a minute against 0.70 with ears off) and keeps a third of the say; the hunter with no
  rule mends only by the third hour. **Not to be said**: that two eyes or the learned call help against a lying
  buzz (they do not change the prey).

- **2026-12-12 23:36: section 146 read (the turn without advance and the hold before the strike, four hours, ten
  adults, both worlds).** **To be said**: where the prey flees, a hunter that turns toward a prey off its
  midline without advancing and holds before its strike eats the same or a little more (187 prey in four
  hours against 181.5; more in seven adults of ten, p = 0.09) with 44 % fewer flights for each prey eaten (3.1
  against 5.5, lower in ten of ten), 27 % less travel, fewer bumps, and a store above 0.3 at four hours in
  eight adults of ten against four (empty one minute against nine). Where nothing flees it costs nothing
  (202.5 against 205.5). The turn alone lies between. **With its limits**: two of my statements failed at their
  marks (flights under *half* in three adults of ten, stated eight; more prey over the last two hours in six
  of ten, stated seven); the share of strikes that catch is unchanged over four hours (0.29), so the 48-minute
  checks' 0.37 is not to be quoted. **Decided**: both join the standard set as real mechanisms from their
  source, by the standing rule and not by the statements. The standard's numbers: 202.5 (honest buzz, nothing
  flees), 187 (the prey flees); 183 among decoys was measured on the standard of before.

- **2026-12-13 00:31: the web films (out/web_videos/; experiments/web_capture.py, web_render.py) and the numbers
  they rest on.** *Stage 1, the pain circuit on* (ten lives of the standard head with its joint felt and its
  range learned, `RANGE=1`, logs out/bench/orient_gaze_pain4_learned_s70..79.log, read today): camera dark,
  gaze within 15 degrees of the sounding voice **0.34 to 0.44 of the time it sounds (median 0.38) against 0.07
  to 0.12** with the ears of another room; the range the eye covers alone ends at 20 to 24 degrees; the neck
  fatigued 0.00 to 0.11 of the time. At birth the direction cells' synapses onto the map are all zero (the
  code), and in the film's run the newborn makes no eye movement called by sound. **May be said**: a head born
  unable to tell where a voice comes from finds it in the dark after one hour of life. **With its limits**: it
  is on the voice a third to nearly a half of the time, not always; the film shows its best fifteen seconds in
  one room (0.98) of two minutes in which it scored 0.30, and says so in its .txt. *Stage 2, what four hours
  teach the strike* (section 146's lives, kind flee_hold, ten adults, the two-minute exams at the start and
  after 240 minutes, medians): **strikes a minute 6.6 then 1.8; strikes that catch 0.04 then 0.43; prey a
  minute 0.25 then 0.75**; the strike's synapses from 0.5 on all 22 distance cells to the floor (0.05) on the
  far cells and 0.4 to 0.8 on the cells for 0.57 m and nearer. **May be said**: at the start of its four hours
  the hunter strikes from too far; after them it strikes when the prey is in reach. **With its limits**: the
  film's second hunter is the hour-old kept hunter carrying only the strike's synapses of its four-hour life;
  the exams are two minutes each. **Not to be said**: that either head is the animal's wiring (the outlines of
  the worm and of the larva place our units by function); that the hunter always catches (in the 240 seconds
  recorded the learned hunter caught three prey, the young one one).

- **2026-12-13 03:02: the worm-wired head, version (a), twelve lives read** (docs/RESEARCH_CONNECTOME.md section 7;
  the adult hermaphrodite's 280 neurons as mapped by Cook et al. 2019, signs after Fenyves et al. 2020, where
  the eye's map stands; only the read-out learns). **To be said**: a head wired as the worm learns to orient to
  a voice in the dark by a local lesson on its read-out (0.16 to 0.28 against controls 0.06 to 0.10), at about
  half the level of the hand-laid head (0.41 to 0.42); the same cells rewired keeping their numbers of
  connections, and a random graph of the same size, learn as much. **With its limits**: three lives a wiring;
  only the read-out learns; six sectors of sight and two sides of hearing against the baseline's 160 sites and
  32 direction cells; no head sweeps. **Not to be said**: that the worm's wiring helps (it does not show here),
  nor that it hinders (it is not below its controls).

- **2026-12-13 03:40: a map that grows by local rules (docs/RESEARCH_NEUROGENESIS.md section 8; three lives and
  their three twins born whole).** **To be said**: a head born with the middle 24 of its map's 160 sites, with
  progenitors at the map's rim that commit where something happens that no grown site answers, newborn cells
  that take their inputs only together with active grown neighbours, and death of cells not used within a
  window, grows the same map in every life: the patch and the band at the eye's level where sound calls, 44
  grown sites; elsewhere cells are born and die in balance (some 85 an hour). After its first hour it orients
  far worse than its twin (dark 0.11 to 0.24 against 0.30 to 0.40); two to four hours later it orients by ear
  as its twin does (0.45, 0.35, 0.40 against 0.47, 0.37, 0.41), with a quarter of the map. No cell is born
  with eyes alone in the first half hour: births begin when sound moves the eye. **With its limits**: three
  lives; the long life's exams are in the dark (the exam with the camera is running); the rules' numbers and
  the day's length (300 s) are ours; one world. **Not to be said**: that growing is better than being born
  whole (it is slower to the same level), nor anything about the camera at these ages yet.

- **2026-12-13 07:33: the standard stage-1 head with the pain circuit on, ten lives with the swap
  (docs/PAPER_DATA_V2.md, "Read 2026-12-13 07:33"; `std5_s110..119`, `JOINT=1 RANGE=1`).** **To be said**: the
  head that feels its joint and learns the range where its neck follows orients by ear as the fixed-range head
  does: camera dark 0.32 to 0.45 in ten lives of ten (median 0.38; controls 0.05 to 0.10); with the ears
  swapped it is at 0.02 to 0.05 at once, still there at 30 minutes, back in six of ten at 60 minutes and in ten
  of ten at 120 (0.37 to 0.45, median 0.39); the sound map's agreement with the eye turns from 0.60 to 0.81 to
  -0.40 to -0.67 and back to 0.57 to 0.80. **With its limits**: the range ends at the end of the orbit's free
  travel (23.7 to 24.0 degrees) in every life, a drift to a stop and not a balance; the neck is fatigued up to a
  tenth of the time (under a twentieth in five of ten; stated six, failed by one life): "almost never
  fatigued" is **not to be said** on ten lives (it was said on three). The sizes on this head are stated and
  queued (three lives a size); the real rooms and the second renderer are still on the fixed-range head, so
  the paper's text keeps the fixed-range head as its standard until those are run.

- **2026-12-13 08:36: the worm-wired head with the lesson only on the worm's own synapses onto its head muscles
  (docs/RESEARCH_CONNECTOME.md, "The four wirings again, read"; twelve lives; corrects the entry of 03:02,
  whose lives had a read-out free to take from any cell).** **To be said**: wired as the worm and with its
  command leaving only by the 82 cells that reach a head muscle, the head orients by its nose's sectors with
  the camera as any other wiring does, and **does not learn to turn toward a sound by which ear is louder**
  (dark 0.09, 0.09, 0.09 at controls of 0.09): in the worm's wiring the two sides of the amphid senses reach
  those cells as one pattern (alike to 0.98; rewired and random graphs 0.83 to 0.93, and those score by ear
  in the lives where the two ears end with opposite turns). The worm itself does not steer by comparing its
  two sides but by change in time. **With its limits**: three lives a wiring; only the read-out learns; the
  mapping of sound onto amphid cells by side is ours. **Not to be said**: that the worm's wiring is worse than
  a random one in general (it was asked a question its animal does not answer that way), nor the first twelve
  lives' "learns to orient in the dark at half the baseline" as a property of the worm's wiring (that was the
  free read-out).

- **2026-12-13 10:37: the README's results (Kris: the films with English words and the charts, direct titles; the
  web pages follow it).** README.md now opens with: the stage-1 film and "in the dark it looks at the voice 38%
  of the time (median of ten lives, 32 to 45%) against 7%" (the ten `std5` lives); **"Sensory adaptability"**
  (docs/media/fig_adaptability.png: the hearing swap on those ten lives, 38%, 3% at once, six of ten back at an
  hour, ten of ten at two hours at 39%; the classical controller 45% then 3%, measured in the rooms of the ten
  earlier standard lives and said so); **"Convergence of behaviour with scale"** (docs/media/fig_scale.png: ten
  lives a size from 64 to 756 units on the fixed-range head, means 10, 29, 33, 35, 36, 37, 37%; the two largest
  on three lives, 14 and 15% after the same hour and 43 and 42% after 4.5 and 5 hours; the classical controller
  46% in the same rooms as the reference); the stage-2 film with the exams' medians (6.6 to 1.8 strikes a
  minute, 4% to 43% that catch, 0.25 to 0.75 prey a minute); the growing map and the worm contrast in a line
  each, the worm's as what did not work. Charts drawn by docs/media/fig_readme.py from numbers written in it
  with their entries. **Limits kept in the README's text**: simulation; chosen stretches; three lives where
  three; the outlines are not the animals' wiring. **A correction made with it**: the swap's median at 120
  minutes is 0.39 (0.3945), written 0.40 this morning.

- 2026-12-13 11:48 **The worm contrast's fair trial, first check** (docs/RESEARCH_CONNECTOME.md, "The worm's cue in
  the hunter's world"; nothing built, no life run): in the hunting room's echoes loudness at the two ears
  together rises as the head nears a buzzing prey (2 m to 0.5 m: 7 dB with the prey at the side, 4 dB facing
  it; over a bout's 0.3 m in 13 of 13), two distinct cases. **To be said with it**: a turn of 60 degrees
  changes loudness more than a bout's advance and makes it loudest with the prey at the side; a prey is heard
  24% of the time. **Not to be said**: anything of the worm's wiring in stage 2; no design is written yet.
- 2026-12-13 13:10 **The web films, second version** (Kris watched the first and asked for them again: the robot's
  camera as the main picture, the brain beside it with cells that light and learned connections as lines and
  nothing travelling along them, the room from above below with one line of words, no count of cells;
  experiments/web_capture.py, web_render.py; out/web_videos/v2/README.txt says second by second what is
  seen). *Stage 1 is now filmed with eyes and ears* (with the camera dark its picture would be black): the
  born and the adult head of the standard life 110 (pain on) in room 9002, the same seconds of the same
  room. **What backs its two lines** ("Born: it does not know who is speaking"; "It turns to look at
  whoever speaks"): the ten std5 lives examined with both senses, gaze on the sounding voice 0.09 to 0.17
  at birth (median 0.13) and 0.29 to 0.47 after the hour (median 0.41) (out/bench/orient_gaze_std5_s11*.log,
  rows "born" and "lived with eyes and ears, tested with both"); the direction cells have no synapse onto
  the map at birth. **To be said with it** (it is in the README.txt): the stretch is chosen (adult 0.86 in
  the fifteen seconds shown, 0.48 over the minute recorded; the newborn 0.00 there because the voice is
  behind it, 0.13 over ten lives by the movement it sees); the camera's picture is drawn four times finer
  than the eye gets it; the outlines are not the animals' wiring. Stage 2's lines and their backing are as
  on 2026-12-13 00:20; its runs were recorded again with the camera and repeat the earlier ones (the room's
  record equal, cells within 0.001). **Not to be said**: that the newborn never looks at a talker; that the
  film shows the dark exam.
- 2026-12-13 15:30 **The web films, third version: no sentences** (Kris: take the phrases off the web films too; the
  sixteen units beside the worm's outline are not to be called "not in the worm": now "eye model and
  reflex"). The films carry no statement any more, only the parts' names; what was a line on the picture is
  now only in out/web_videos/v3/README.txt, for whoever writes the page's text, with the same backing as the
  entry above. `WEB_WORDS=1` draws the lines again.
- 2026-12-13 17:01 **The web films, fourth version: one stretch each, the trained model at work** (Kris: no need to
  show how badly it does unborn and then how well after x time; one film that shows it working is enough).
  16.2 s each: stage 1 is the adult of life 110 with eyes and ears in room 9002 (on the speaker 0.86 of the
  fifteen seconds shown, 0.48 of the minute recorded); stage 2 is the hunter with the strike's synapses of
  its four-hour life, closing from 1.6 m to 0.53 m and catching with its one strike (one of its three
  catches in four minutes recorded). No sentence on the picture. **To be said beside them** (it is in
  out/web_videos/v3/README.txt and in the repo's README): the stretches are chosen; the numbers of the ten
  lives; the camera's picture is drawn finer than the eye gets it; the outlines are not the animals' wiring.
  **Not to be said**: that the films show learning; they show its result.
- 2026-12-13 18:36 **Scope, from Kris: paper 1 is stage 1 with its sim-to-sim and the pain circuit; stage 2 is a second
  paper.** Nothing of stage 2 goes into paper 1 beyond a line of future work.
- 2026-12-13 18:36 **The worm's wiring and climbing a gradient: what may be said** (docs/RESEARCH_CONNECTOME.md section
  10; nothing lived). Read from the map alone, with one predicted sign for each connection and rate cells
  silent at rest: the worm's cell of rise (ASEL) and its cell of fall (ASER) reach the same partners with the
  same signs; driving one or the other gives the same balance of backward and forward command cells (0.003
  apart). **Can be said**: our reading of the map does not carry the worm's run-and-turn; the sources place
  that in the sensors' own answers, in resting activity and in receptors of opposite sign at one synapse
  (Suzuki et al. 2008; Ji et al. 2021; Kunitomo et al. 2013; Hiroki et al. 2022). **Not to be said**: that the
  worm's wiring cannot climb a gradient (the animal does), or that the connectome is useless for it; the
  limit is of a model with one sign a connection. No trial in the hunter's world was run.
- 2026-12-13 18:36 **Sim-to-sim: nothing to be said yet.** The check in MuJoCo gives each life's own numbers in the
  dark (20 rows of 20) and in 15 of 20 rows with the camera on (the rest within 0.015); the cause of those
  five is being found; Isaac's side has not run. The earlier line stands alone for now: three lives *lived*
  in the room Isaac draws scored as lives in MuJoCo's (2026-12-07).
- 2026-12-13 19:29 **Stage 2, converged eyes (section 148 of docs/RESEARCH_LADDER_PREY.md): read whole, both worlds, ten
  adults each, four hours.** Can be said: a hunter whose eyes converge on a small thing at its gaze and that
  strikes on one coincidence (three cells; nothing learned in the call) eats within three in a hundred of the
  hunter that learned the call over twenty-two disparity cells (184.5 against 187 where the prey flees, 195.5
  against 202.5 where it stands), with under half the strikes (283 against 631; 254 against 525) and about
  twice the share of them catching (0.65 against 0.29; 0.77 against 0.39). **Not to be said**: that it hunts
  better (it eats a little less in nine adults of ten where the prey stands); that it starts faster (first
  hour 42 against 44.5 and 55 against 55); anything about strike distances (not in the rows). It is now the
  stage-2 standard by the rule that the animal's mechanism stays on. **The stage-2 film and the README line
  "what four hours taught its strike" are of the comparison row (the learned call)**: to be said so wherever
  they are shown, until a film of the standard exists. For the second paper, not paper 1.
- 2026-12-13 21:58 **The stage-1 web film, fifth version: the head's own plan, no worm's outline** (Kris: the stage-1
  head is not a C. elegans and the worm's wiring is not its case, so its film does not borrow the worm's
  layout). The same recorded stretch (adult 110, room 9002, seconds 38.5 to 53.5), the same camera and room
  panels; only the brain panel is redrawn (experiments/web_render.py `head_layout`): ears, sound direction
  cells, the eye's map as its own grid (each site at its place in the eye's window), motors, the eye's model
  and the reflex. **A fault of versions two to four, mended:** their learned lines ran from the direction
  cells to the first thirty sites as placed round the worm's ring, while those connections end on thirty
  columns of the sound's place from the head (which the map reads through the eye's place); the lines now end
  on a row standing for those columns, above the map. The columns' activity is not recorded and they are not
  drawn as points (said in the films' README.txt). **Can be said** as before (the numbers did not change).
  **Not to be said** of stage 1 any more: any parallel of its layout with the worm's nervous system. The
  worm stays where it is a result: the wiring contrast (README, paper section 6). Stage 2's outline of the
  larva is unchanged (a parallel by function, said so).
- 2026-12-14 02:07 **The sizes on the pain-on head (docs/PAPER_DATA_V2.md, "The sizes on the pain-on head, read"): eighteen
  lives, three a size.** Can be said: on the head that feels its neck and learns its range the size curve is
  the fixed-range head's: at its control with 64 units, learning from 84 (three of three above twice their
  control), means 0.26, 0.33, 0.36, 0.37, 0.38 at 84, 108, 172, 460, 756 units, each within 0.03 of the
  fixed-range mean; stated before the runs. **Not to be said:** that the range is learned at every size (four
  lives of fifteen ended at 14 to 20 degrees; none at 64 units); any difference between the two heads (three
  lives a size show nothing under about 0.10); anything of 2,740 units and above on this head. The README's
  size chart is still the fixed-range head's ten lives a size and says so in its source's comment.
- 2026-12-14 14:27 **The growing head, the standard of stage 1 (docs/RESEARCH_NEUROGENESIS.md sections 10 and "Section 10
  whole"): ten lives and their ten twins born whole, all to 240 minutes more.** Can be said: a head born with
  24 of its eye's 160 sites (15 %), which grows the rest by local rules from the sources (a progenitor commits by
  the activity at its place, a newborn takes its inputs one by one and dies if unused within its window),
  orients by ear after its first hour under its twin (median 0.24 against 0.38 in the dark) and at 240 minutes
  more level with it (median 0.401 against 0.406; every pair within 0.035; ten of ten at 0.33 or more); about
  an hour after its first it is where its twin was after its own; 431 to 494 sites are born in five hours and
  eight in ten die; the range of the eye is learned in the hour after (15 to 23-24 degrees). Stated before the
  lives. **Not to be said:** that growing helps (no gain is shown; the cost at +240 is under what two draws of a
  seed differ by on this machine); anything about sight from these lives (the camera examination is not whole);
  that the map grows as an animal's does (section 11.G: cells are made by activity, as in the tadpole and not
  shown in the fish; far more die than any animal figure found; nothing builds the map where the senses are
  quiet). These are rules 1; the standard is now rules 2, whose first three lives grow 79 to 125 sites whole
  (rules 1: 44 to 50) and orient as these do: **not to be said until ten are whole.** Twin pairs on this machine
  are two draws, not replays (RESEARCH_NEUROGENESIS, "Two lives that should be one"): the claims stand on medians.
- 2026-12-14 21:07 **The growing head: D fails at the day at half (RESEARCH_NEUROGENESIS, "D read for the day at half").**
  With the progenitors' memory, the hold and the window at half (`SHEET_DAY=150`, rules 2), births nearly stop
  once the band is whole and two of three heads stop using their map (dark 0.136 and 0.112 at +240, at their
  controls' level; twins 0.381, 0.428). By the rule set before, the growing map is a knob said with rigour, not
  a strong point. **Not to be said:** that the result does not hang on the day's length. Can be said, with the
  numbers: at the standard day the growing head is level with its twin at +240 (ten of ten); at half the day
  two of three are not. The day at double is read at +240.
- 2026-12-14 22:11 **The head of 10,548 units after the hour (RESEARCH_NEUROGENESIS section 7, statement 1 fails).** Born
  whole, after the standard hour: dark 0.171, 0.314, 0.191 against controls 0.118, 0.095, 0.102; one of three
  orients. Stated: all three at their control, as the 2,740 and 6,004-unit heads were. In the paper's size table
  with a sentence. **Not to be said:** that the largest head is better than the 6,004 one (three lives, one
  examination each), or anything of what it learns living on (some 20 days of machine to 960 minutes more).
  Can be said: the size ladder's "larger is worse with the same childhood" holds at 2,740 and 6,004 and not
  beyond them. D: the half day ends at one of three; the day at double's first head holds and grows all 160 sites.
- 2026-12-14 23:09 **The growing head: section 11 decided, "a knob said with rigour" (RESEARCH_NEUROGENESIS, "C and D read whole").**
  On rules 2, three lives each: with no death the map fills (160 of 160) and the head orients as the standard
  (within 0.04); with births dealt out at random the band fills more slowly at the hour (4 to 6 new sites against
  8 to 10) but the head is not behind at +60 (one of three under by 0.05) and is level at +240; at twice the day
  all three are level and the whole map grows. Can be said: in this room the head orients as well whether its
  cells are born where something happens or anywhere, and whether the unused die; the rules and the day decide
  how much of the map grows; at half the day two of three stop using their map. **Not to be said:** that birth
  where activity is, or death, helps the head orient; that the growing map saves sites (at +240 the standard
  rules keep 118 to 148 of 160 living).
- 2026-12-15 00:11 **Gymnasium: statement 1 fails (RESEARCH_GYM, "Runs three to five").** Five PPO runs of six whole:
  the standard agent, rewarded at every step, orients by ear in the same hour at the head's level (dark 0.32 to
  0.47; the head 0.36 to 0.45 on the same seeds), not by sight. Can be said: a standard rewarded agent reaches the
  head's level in an hour, **given a reward the head never has**. **Not to be said:** that the head learns faster
  or better than a standard agent. SAC and the ten-hour runs to come. Camera examination of the growing head:
  (a) and (b) hold at ten.
- 2026-12-15 04:17 **SAC's six whole (RESEARCH_GYM): none orients by ear in the hour** (dark 0.07 to 0.21, controls 0.08
  to 0.13); PPO six of six. Can be said: with the examination's own measure as reward, one standard algorithm
  (PPO) reaches the head's level in the hour and another (SAC, library settings) does not. **Not to be said:** that
  rewarded agents fail at this task, or that SAC cannot learn it (no settings were tuned and the ten-hour runs
  are PPO's, by the rule set before).
- 2026-12-15 04:17 **Fineness at 6,004 units (RESEARCH_NEUROGENESIS, section 7 statement 3 and the rooms' control).**
  Grown, the large head rests on a talker 6.5 and 7.4 degrees off with three to four saccades, as the standard
  head in the same rooms (3.4 to 7.2, 3.5 to 6). **Not to be said:** that more cells make the gaze finer or
  smoother, or that the large head reaches the talker more often (0.74, 0.73 against at most 0.69 in the same
  rooms, two heads, few rests); the motors as the cause is expected, not tested.
- 2026-12-15 04:17 **Real rooms on the head that learns its range, ten of ten (PAPER_DATA_V2).** Mean dark 0.334 (as
  before, 0.33); seven of ten above twice their control; two do not orient (seeds 6 and 8, strong before), seed 2
  (weak before) is strong. **Not to be said:** that the real-room ability is in every life, or that a weak life is
  explained by its recordings or its site mix.
- 2026-12-15 05:26 **The camera on rules 2 at +240 (RESEARCH_NEUROGENESIS): (a), (b), (c) hold.** Both senses level with the
  twins born whole (median 0.406 against 0.404; eight pairs within 0.02); by sight alone median 0.146 (twins 0.154,
  rules 1 0.128). In the draft's birth-and-death paragraph. **Not to be said:** that the larger whole map makes the
  head see better (0.02 on average, sight alone low for every head here).
- 2026-12-15 05:26 **Gymnasium in the draft (section 3, after the controllers' table):** PPO six of six orient by ear in the
  hour, SAC none of six; the agents are given a reward at every step, the head none. **Not to be said:** that the head
  learns faster or better than a standard agent. The swap with and without reward and the ten-hour runs are running
  now (`organic-gym-go5`: they use the wait while Isaac lacks 0.2 GB; Isaac still goes first when the 6,004-unit
  heads end).
- 2026-12-15 11:30 **Gymnasium section 4, the ears swapped on the six PPO agents (RESEARCH_GYM): 1 and 2 hold, 3 fails.**
  Frozen they look away (six of six); without reward they stay away for two hours (six of six, 0.01 to 0.04); with
  their reward they are still far from orienting at two hours (six of six under 0.30: 0.02 to 0.11). In the draft's
  Gymnasium paragraph. **Not to be said:** that the agent cannot re-map (section 5, twelve hours with the reward, is
  queued), or that the head's rule is better than PPO in general (library settings, untuned).
- 2026-12-15 11:30 **Fineness at 6,004 units on three grown heads (RESEARCH_NEUROGENESIS):** statement 3 holds on three of
  three at +240 of the second life (error at rest 4.7 to 9.5 degrees, four to six saccades); within 15 degrees level
  with the best standard adult in two rooms, ahead in one. In the size section.
- 2026-12-15 16:03 **Kris: paper 1 closes with the 10,548-unit heads at +240** (some five days at the hour's pace, about
  2026-12-20). Then every result is in: Isaac (ten adults, about 01:00 tonight), Gymnasium (ten-hour runs today, the
  twelve-hour swap with reward tonight), the 10,548-unit heads at +240. Then the Google Doc in one pass and Kris told.
- 2026-12-15 16:52 **Gymnasium's ten-hour runs (RESEARCH_GYM section 3): statement 3 holds.** In the dark PPO is where it
  was after one hour (median 0.41); with both senses it climbs to 0.35 to 0.57, above the head's lives of these seeds
  (0.37 to 0.46). In the draft. **Not to be said:** that the head is better than PPO; to be said: what each is given
  (ten hours and a reward at every step against one hour and none).
- 2026-12-15 17:17 **Paper 1's remaining results, re-timed.** Isaac: five adults (Kris), whole about 18:30 today.
  Gymnasium section 5 (twelve hours with the reward, six runs): tonight. The 10,548-unit heads reached +60 at 12:00
  (dark 0.387, 0.114, 0.322); +240 about 2026-12-17 morning. Then the Google Doc in one pass the same day.
- 2026-12-15 18:24 **Sim-to-sim read on five adults (RESEARCH_SIM2SIM section 2): all four statements hold, five of five.**
  Raised in MuJoCo, examined in Isaac Sim: both senses at most 0.018 from MuJoCo (0.37 to 0.46), ears off at most
  0.046, dark and control equal. In the draft. **Not to be said:** that the body transfers between physics engines
  (neither moves the neck), or that sight transfers strongly (sight alone is low in this room for every head).
- 2026-12-15 20:24 **The 10,548-unit heads at +120:** dark 0.408, 0.474 and 0.170 (two of three orient). +240 is now about
  **2026-12-16 07:00** (the last hour took 6.3 h of the machine). Paper 1's results then all in; the Doc that day.
- 2026-12-15 21:24 **Gymnasium section 5 (RESEARCH_GYM): the rewarded agents with swapped ears over twelve hours.** None at
  0.30 by four hours (statement 2 holds); three of six by twelve (statement 1, four of six, fails); two partly; one
  never. In the draft. **To be said:** half re-map within twelve hours with a reward at every step; the head does in
  two hours with none, ten of ten. **Not to be said:** that PPO cannot re-map.
- 2026-12-16 05:03 **The 10,548-unit heads at +240 (RESEARCH_NEUROGENESIS section 7): all three orient** (dark 0.41, 0.38,
  0.47; controls 0.08 to 0.09; both senses 0.38 to 0.48); grown, not finer (error at rest 6.7 and 8.8 degrees, three
  to five saccades). In the draft's size section. **Every result of paper 1 is in.** Next: the Google Doc in one pass
  (out/tmp/docv2/gen3.py, after checking the Doc still equals draft 3), then Kris told.
- 2026-12-16 05:07 **The paper's Google Doc holds draft 4** (every paper-1 result): checked first that the Doc still equalled
  draft 3 (git a701b85; no edit, suggestion or comment from anyone since), then out/tmp/docv2/gen3.py in four batches
  (the birth-and-death paragraph, the pain-on sizes' table and paragraph, the size section to 10,548 units at +240,
  Gymnasium, sim-to-sim, real rooms on the pain-on head, the generalisation table's rows, two limits); a fifth read
  finds nothing left to change. The file renamed to "borrador 4" with Kris's present title (the link is the same).
  Not done: the new table's rendered layout not looked at; the PDF in the folder is still draft 2's (no PDF until
  the colleagues' round). Kris told: all results in, the Doc ready for his review.
- 2026-12-26 10:20 **Paper 1 is uploaded (Kris: "el paper 1 ya fue subido").** He did not say where; to be noted
  here when he does. Nothing more is owed on it. Since draft 4 he edited the Doc himself (docs/LOOP.md, 12-16 to
  12-19). Results read after it (the 10,548-neuron heads at +480: 0.431, 0.404, 0.489) are for a later update or
  the second paper.
