# LLM caregivers for the learner: what research says, what runs on this machine, and a first protocol

Literature and tools survey, 2026-11-30, written for Decision 36 in [LIVE.md](LIVE.md) ("raise it in conversation,
with dialogue at scale and live partners"). It builds on [RESEARCH_TURNS.md](RESEARCH_TURNS.md), which already
covers infant turn-taking and its numbers, and on [LEISURE.md](LEISURE.md), which describes the parent model that
already runs here. It does not repeat them.

The question: one or more small open-weight chat models act as caregivers. They talk to the learner continuously.
Their words reach it as synthetic speech in many voices (and perhaps as typed text), with a picture in view. They
read what it types and answer contingently, the way a parent does, at its level. Everything is measured: when the
learner waits for the end of a turn, when it starts in the middle, how its answers improve. The caregiver is on the
world's side. The learner never receives a transcript of what it hears.

## How to read this report

- **Marks on every reference** (list at the end):
  - **[full]**: the article body was read.
  - **[full\*]**: the body was read through a page-reading tool that returns extracts of a long HTML page; its
    numbers are quoted as the tool returned them and should be rechecked against the PDF before they go into code.
  - **[abstract]**: only the abstract (or the abstract as quoted on a listing page) was read.
  - **[card]**: a model card, README or licence page was opened.
  - **[listed]**: seen only in a search listing or cited by another paper. Never the source of a number here unless
    the sentence says so explicitly ("a search excerpt says ...").
- **Grades**: **(a)** well established, **(b)** a few studies, **(c)** a proposal or my own inference.
- Licences are quoted as the page states them, with the URL where they were read.
- Nothing was downloaded or installed. The only local facts used are read from this machine: the unit files of the two
  llama.cpp servers, `nvidia-smi` (7,695 of 8,192 MiB in use: the judge 5,242 MiB, the parent 2,406 MiB), `free -m`
  (about 3 GB available of 15 GB), `lscpu` (AMD Ryzen 7 5700G, 8 cores, 16 threads), the size of the parent's GGUF file
  (1.9 GB), and the cochlea's constants (16 kHz, one 64-band frame every 10 ms, `organic/cochlea.py`).

## Short answer

1. **Interaction with a teacher model helps a small learner most on the skill the feedback is about, and little on
   general benchmarks (b).** In the BabyLM 2025 interaction track (10 models, 4 teams) scores were "generally higher in
   the strict track" than in the interaction track despite the teacher. The gains that were found were functional:
   stories (1 M interactive words worth hundreds of millions of plain words on a storytelling judge), contingent
   dialogue turns, faster word acquisition when the teacher gives demonstrations as well as scoring trials (about
   seven times fewer steps to the same word-learning point early on, converging later). Preference-style learning from
   teacher demonstrations was stable; reinforcement from a scalar reward (PPO) improved the rewarded skill (stories,
   grammatical free generation) but was unstable in dialogue and rarely moved general benchmarks.
2. **The kind of caregiver feedback matters (b).** In the newest child-like reinforcement study, caregiver replies that
   reuse the child's structure (alignment, recasts) improved grammatical output most, clarification requests
   moderately, and "semantic contingency" and warmth not at all for grammar. Caregivers' communicative feedback is
   real and time-locked: a reply within 1 s of a child's utterance is the operational definition used in the corpus
   work, and it supports intelligible speech (b).
3. **LLMs do not talk like caregivers out of the box (b, two recent studies agree).** Compared with mothers answering
   the same 3-year-olds, an LLM's replies were twice as long (10.17 vs 5.50 tokens), less varied (fewer word types,
   lower type-token ratio), lacked the many one-word acknowledgements and labels, used more "you/me" and fewer
   "we/he/she/they", more "what/where/which" and fewer "how/who/when", more communication verbs and fewer
   motion/perception verbs (the ones tied to a shared scene). Another benchmark found LLMs over-aligned and less
   diverse at the dialogue level, and few-shot prompting fixed length and complexity but helped dialogue dynamics
   only moderately. LLM text carries no timing or prosody, and no disfluencies unless asked for: those must come from
   elsewhere.
4. **Several voices, one dominant (a for the input facts, b for the effect).** Infants hear about 6 people a day; in
   one large annotated set the top talker (usually the mother) produced about 64% of the tokens of five common nouns,
   which came from about 9 distinct talkers in all. Talker variability helps 14-month-olds learn similar-sounding words
   (18 talkers in the classic study), can hurt at 8 months, and nouns heard from more speakers are produced more.
5. **What to run here (c, from the tools section).**
   - **Caregiver model**: keep the GPU slot that already serves the parent; A/B the current Llama 3.2 3B against
     Qwen3.5-2B (Apache-2.0, sees images, non-thinking by default). Personas share one server; model families rotate
     across days rather than run at once (no VRAM or RAM for two).
   - **Voices on CPU**: Kokoro-82M (Apache-2.0, 28 English voices of uneven quality) for the household, Piper's
     LibriTTS-R voice (904 speakers in one small model) for a crowd of strangers, and Pocket TTS (weights CC-BY-4.0,
     cloning, 228 CC0 donated voices) as the next step. All three are faster than real time on CPU in published
     community benchmarks; none has caregiver-like prosody, and synthetic turn ends are weakly marked.
   - **Orchestration**: a small loop of our own on the brain's 10 ms clock, feeding the same entry points as the live
     page (16 kHz audio in 50 ms pieces, picture frames, keys out). The caregiver's timing is a designed, logged policy
     drawn from human numbers, not something the LLM knows.
6. **Honest limits (a that text has no timing; b for the synthetic-speech gap, from papers seen here only as listings
   or abstracts).** Synthetic speech is not real speech: recognisers trained only on synthetic speech lose
   accuracy on real people, and here the learner must understand Kris and strangers. LLM timing is not real timing.
   So real conversation audio and live sessions must stay in the mix, and every timing claim must be checked on
   real voices.

---

## 1. Raising language learners through interaction with a teacher

### 1.1 The BabyLM 2025 interaction track

**What it was.** The third BabyLM challenge (EMNLP 2025) added an interaction track "where student models are allowed
to learn from feedback from larger teacher models" (Charpentier et al. 2025, [full]). The call for papers describes it
as encouraging "interactive behavior, learning from a teacher, and adapting the teaching material to the student"
(BabyLM CfP 2025, [full\*]). Rules that matter here:

- An "external model" (the teacher) can be used in training, but its weights, hidden states or output distribution
  may not be exposed to the student. Natural-language or scalar feedback is fine. This is the same separation this
  project wants between the world and the learner.
- Every word the student sees *and* every token it generates counts toward its word budget (the call states 100 M
  words for this track; the findings also cap total exposure, repeats included, at 1 B words). Non-verbal cues from
  the teacher are allowed.
- Teachers had to come from a predetermined list on the BabyLM site (the list was not on the pages read).

**Baselines provided.** (1) *Communicative feedback*: a reward model (DeBERTa-v3-xsmall) trained on child–caregiver
conversations to predict caregiver feedback to an utterance; the pretrained student is fine-tuned on that reward with
PPO (CfP, [full\*]). (2) *Natural-language corrections*: a GPT-2 Small student completes half-documents, the teacher
Llama-3.1-8B-Instruct revises the completion "based on grammaticality, coherence, and relevance", and the student is
trained on the corrected text and then with SimPO (teacher text preferred over student text), 20 rounds (Findings,
[full]).

**Participation and outcome.** 10 models from 4 participants (Findings, Table 2, [full]). The figure caption says:
"Despite the greater flexibility and tailored supervision allowed in the interaction track, performance was generally
higher in the strict track." The single winner was a storytelling system trained with teacher feedback (Martins et
al. 2025). The organisers' summary of the interaction papers: structured interaction, "primarily implemented through
preference alignment (reinforcement-style scoring, or teacher demonstrations)", gave qualitative gains in
communicative and functional language use at a fraction of the token cost, while zero-shot grammar scores (BLiMP,
EWoK) mostly did not move (Findings, appendix D.5, [full]). Grade **(b)**.

**The individual systems.**

| Paper | Teacher and feedback | Student | What worked | What did not | Measured by |
|---|---|---|---|---|---|
| Martins et al. 2025, "Once Upon a Time" [abstract] | Teacher rates student stories for readability, narrative coherence, creativity; rating is the reward | BabyLM-pretrained small LM | With 1 M words of interactive learning, storytelling improved about as much as with 410 M more words of next-word prediction (abstract, paraphrased) | Formal benchmarks unchanged (Findings D.5). Note: the Findings appendix restates the comparison as "100M tokens", not 410 M | Teacher-judged storytelling, entity tracking, BLiMP |
| Salhan et al. 2025, ContingentChat [full\*] | Llama-3.1-8B-Instruct writes a better alternative to the student's dialogue turn (the paper is inconsistent about the size); in a second experiment BlenderBot 3B candidates reranked by a CEFR-level regressor | OPT 125M trained on 100 M BabyLM words, post-trained on Switchboard sub-dialogues | Preference training on teacher rewrites (CPO better than ORPO) made turns more grammatical and cohesive; BabyLM average 30.9 vs 28.5 for the base model | Adaptive teacher decoding by level (A2 to C2, either order) gave limited, inconsistent gains; deeper contingency (pragmatic relevance) was rarely met in human judgements | Cohesion metrics (TAACO), BabyLM suite, binary human judgements on 10 dialogues |
| Padovani et al. 2025, "Dialogue is not enough" [abstract] | Child–caregiver dialogue pretraining, then PPO with a reward, or DPO on caregiver-preferred continuations | Small LM trained only on dialogue | DPO improved a dialogue-continuation benchmark | PPO had mixed to adversarial effects; standard benchmarks below baselines | Minimal-pair dialogue benchmark, BabyLM suite |

### 1.2 Communicative feedback in child language and its models

**The idea.** Nikolaus and Fourtassi's framework separates *communicative feedback* (signals about whether
communication worked: a timely reply, an acknowledgement, a clarification request such as "what?") from corrective
feedback on form (Nikolaus & Fourtassi 2023, [listed]; described in Nikolaus, Prévot & Fourtassi 2022, [full]).
Children could learn from it the way a learner learns from reinforcement, without anyone correcting their grammar.

**Corpus evidence (b).** In a large CHILDES study, a caregiver utterance following a child's within **1 second** was
counted as a time-contingent response (a 2 s threshold gave the same picture). Caregivers' responses and
clarification requests depended on whether the child's utterance was speech-like and intelligible, and children's
follow-ups after such feedback were more intelligible (Nikolaus, Prévot & Fourtassi 2022, [full]). The authors place
the mechanisms on a developmental ladder: timing first (non-speech to speech-like), clarification requests once the
child produces speech, corrective feedback last.

**Models trained on caregiver-like feedback (b).**

- Liu, Schweitzer & Fourtassi 2026 [full\*]: a small GPT-2-style model (2 layers) pretrained on 0.1, 1 or 10 M
  words of child-directed CHILDES speech, then PPO against four reward models, each trained on CHILDES to predict a
  kind of caregiver response to a child utterance. Change in the probability that free generations are grammatical
  (at 1 M / 10 M words): structural alignment (the caregiver reuses the child's part-of-speech structure) +.077 /
  +.060; clarification requests +.050 / +.031; acknowledgements +.017 / +.017 (not significant); semantic contingency
  −.092 / −.061; affective warmth −.038 / −.031. None reliably improved minimal-pair benchmarks (Zorro, BLiMP).
  The authors warn that free-generation gains may not be general grammatical knowledge.
- Nikolaus & Fourtassi's own reinforcement study (Phil. Trans. R. Soc. B 2026 and an OSF preprint, [listed]):
  penalising utterances likely to draw a clarification request. As described second-hand, it made outputs more
  grammatical with mixed or no effect on BLiMP and Zorro.
- Stöpler et al. 2025 [abstract]: a speaker is rewarded when a listener model succeeds at a question-answering task.
  The reward carries an indirect signal of grammaticality, but training did not yet improve linguistic evaluations.
- A CogSci paper in which an LLM plays the parent, scores the intelligibility of a CHILDES-pretrained child agent, and
  the score drives PPO ([listed]; only search excerpts were seen, so no result is reported here).

**For this learner.** Feedback reaches it only as what it hears and sees. The useful kinds are the ones a caregiver
says out loud: taking up the child's word in a fuller sentence (alignment, recast, expansion), asking "what? the
ball?" when the word was not understood, and answering quickly. Grade (b) that these help grammar-like output in small
models; (c) that they help a word-level learner.

### 1.3 Learning from an LLM teacher by trials and demonstrations

Ma, Wang & Chai 2025 (NAACL, "Babysit a language model from scratch", [full\*]). A randomly initialised GPT-2 student
and a pretrained teacher both receive the first five tokens of a sentence; the student's continuation is a *trial*,
the teacher's a *demonstration*; both are scored by a reward that asks whether the text is what a learner of the
student's age should produce, and the student alternates three ordinary language-model updates with one PPO update.
Results (log10 training steps until a word is acquired, 0.5 cutoff, common words, BabyLM data): plain training 2.94,
trials and demonstrations 2.10, demonstrations only 2.60, trials only 2.90. That is roughly 7 times fewer steps (my
arithmetic, 10^0.84), with demonstrations carrying most of the effect. The advantage shrinks later and both converge
on the same final vocabulary and downstream scores. Words the teacher avoided were learned later; how often the
student practised a word in its own trials tracked how fast it learned it, most for function words and predicates,
least for concrete nouns (which, the authors suggest, need grounding). Limitations stated: one reward model, no
communicative feedback, the reward model is a strong 7B model. Grade **(b)**.

The natural-language-correction baseline of BabyLM (section 1.1) is the same idea with a chat teacher: the student
tries, the teacher shows a better version, the student learns from the pair.

**For this learner.** A caregiver who answers a typed word with the right word in a short sentence is giving a
demonstration right after a trial. The learner's own typing is practice. Both are already in the world's shape;
nothing needs a gradient. Grade (c).

### 1.4 Teachers that adapt to the learner's level

- **Real parents do it, word by word (b).** In a reference game with 41 parent–child pairs, parents gave more
  informative descriptions of animals they believed their child did not know, and updated those beliefs during the
  game (Leung, Tunkel & Yurovsky 2021, [listed]: read through the publisher's news release and search summaries,
  the PMC page did not open).
- **Machine teachers that adapt by level have so far added little (b).** ContingentChat's level-controlled teacher
  (CEFR A2 to C2) gave limited, inconsistent gains (Salhan et al. 2025). Ma et al.'s reward is conditioned on the
  student's age, which is a form of level adaptation, and worked, but it is a reward, not a teacher choosing easier
  words.
- **What adaptation is cheap here (c).** Give the caregiver a short list of the words the learner has typed
  acceptably and the words it has heard most, and ask it to build on them with one new word at a time. The adaptive
  part is in the prompt; it costs nothing and can be measured (how often the caregiver's utterances contain words the
  learner already uses).

### 1.5 Several caregivers and the effect of speaker diversity

**What infants hear (a for the descriptive numbers).**

- North American infants hear about 6 different people a day; French infants 2 to 21 talkers a week (Bergelson &
  Aslin 2017 and Bergmann & Cristia 2018, both [listed], as cited in Bulgarelli, Mielke & Bergelson 2021).
- In 44 infants (6 to 17 months, about 66 h of annotated audio each), each of five common nouns was said by about 5
  talkers (range 1 to 13), about 9 distinct talkers across the five, and the top talker produced about **64%** of
  the tokens (Bulgarelli, Mielke & Bergelson 2021, [full\*]).

**What variability does (b).**

- 14-month-olds learned a minimal pair (buk/puk) when the words came from 18 talkers but not from one (Rost &
  McMurray 2009, [listed]; described in Bulgarelli et al. 2021). Replicated in English and German (Quam et al. 2017,
  Höhle et al. 2020, both [listed]).
- It is not always good: variability correlated with the words (one word only from women) did not help; variability
  in a phonetically relevant cue (VOT) did not help; at 8 months talker variability made mispronunciations harder to
  notice; 14-month-olds struggled with dissimilar word pairs under variability (all as described in Bulgarelli et al.
  2021 or search summaries, [listed]). A 2024 study found speaker variability alone neither helped nor hurt
  cross-situational word learning in children, but speaker and exemplar variability together hurt ([listed]).
- In natural recordings of 8 families (9 h each), nouns a child heard from more speakers and in more places were
  produced more by the child, independently of how often they were heard (Goldenberg, Repetti & Sandhofer 2022,
  [full]).

**In machines (b).** Text-to-speech data helps speech recognisers, but systems trained only on synthetic speech still
lose accuracy on real speech (Rosenberg et al. 2019, [listed]; Hsu et al. 2023 needed real audio to build the
synthetic set, [listed]). A search excerpt of Yang et al. 2024 says that "a modest number of approximately 50 to 100
speakers is sufficient" and that text diversity matters more than speaker diversity; the abstract that was opened
does not contain those numbers, so they are not verified here ([abstract]).

**For this learner (c).** One dominant voice, a handful of regular voices, and a long tail of strangers, with
variability *not* tied to particular words. The household should share words (everyone names the ball), so that the
same word comes from many mouths.

### 1.6 Emergent communication with LLM partners

- Lazaridou, Potapenko & Tieleman 2020 [abstract]: a pretrained language model adapted with a communicative reward in
  self-play; reranking the language model's samples by the reward worked best with human partners, and the paper
  gives a taxonomy of "language drift" away from natural language.
- Wang et al. 2021 [abstract]: drift comes from a single listener being over-confident about novel sentences; training
  the speaker against a *population* of listeners (an ensemble) keeps the language natural and generalises to new
  listeners.
- Kouwenhoven et al. 2025 (IJCAI) [abstract]: in a referential game with human–human, LLM–LLM and human–LLM pairs, all
  pairs built working vocabularies; LLM-optimised languages differed subtly from human ones, and mixing humans and
  LLMs made the vocabularies more human-like.

**For this learner (b for the drift mechanism, c for the transfer).** A fixed LLM partner can come to understand the
learner's private forms ("mor" for "more") through its context window. That is good parenting, and it is also a
private protocol that strangers do not share. Strangers without history, several caregivers, and fresh contexts are
the population of listeners that keeps the learner's words public.

### 1.7 What this means here

| Finding | Grade | Use here |
|---|---|---|
| Teacher demonstrations after the learner's own try speed early word learning | (b) | The caregiver answers each typed word with the right word in a short sentence |
| Preference or demonstration signals are stable; scalar-reward PPO helps the rewarded skill but is often unstable and transfers little | (b) | No scalar reward to the learner; the caregiver's speech is the signal |
| Gains are on the trained skill, not on general benchmarks | (b) | Measure what the caregiver trains (answers in dialogue, timing), keep the existing exams as checks |
| Alignment/recasts and clarification requests help; warmth and topic relevance alone do not help grammar | (b) | Encourage recasts and "what? the ...?"; do not expect praise to teach |
| Replies within about 1 s are what counts as contingent in corpus work | (b) | The caregiver's response latency is drawn from human numbers ([RESEARCH_TURNS.md](RESEARCH_TURNS.md)) |
| Level-adaptive teachers added little in machines; parents adapt word by word | (b) | Cheap adaptation in the prompt; measured, not trusted |
| A population of listeners prevents drift | (b) | Several caregivers, strangers, fresh contexts |

---

## 2. Can LLMs produce child-directed speech like real caregivers?

### 2.1 The studies

**Werbach, Kandel, Heuser & Schuler 2026 (CogSci), "AI doesn't produce child-directed speech like caregivers do"
[full].** Five 3-year-olds from the Providence corpus (CHILDES); the model (named "ChatGPT-5 mini" in the paper) was
told it was the parent of a 3-year-old and answered each child utterance, at most 50 words, with batches of 50
utterances giving some context. Compared with the children's mothers:

| Measure | Mothers | LLM |
|---|---|---|
| Mean length of utterance (tokens) | 5.50, heavily skewed: many one-token replies (okay, yeah, oh, no; concrete nouns as labels), long tail | 10.17, roughly symmetric |
| Word types per child (mean, SD) | 2,389 (1,001) | 1,826 (336) |
| Standardised type-token ratio | 0.71 | 0.67 |
| Pronouns | more we, she, they, he, I | more you, me |
| Wh-words | more how, who, when | more what, where, which |
| Verbs | more motion (come, put, get, go), look/see, think/know | more communication (say, tell, ask, talk), hear/listen, mean/understand |

In one child's case, after 20,000 tokens the mother had used over 2,000 types and the LLM fewer than 1,000. Asking
the model to share its thoughts did not change the verb pattern. The authors suggest that permitting brief
acknowledgements could fix the length distribution, and that the missing shared scene explains the pronoun and verb
gaps. Grade **(b)**.

**Liu & Fourtassi 2025 (CogSci), "Benchmarking LLMs for mimicking child-caregiver language in interaction"
[full\*].** Llama 3 8B and GPT-4o, zero-shot and with three examples, on 40 CHILDES conversations (ages 2 to 5, about
6,600 child–caregiver pairs), single-turn (reply to a real child utterance) and multi-turn (an LLM child talks with an
LLM caregiver). Word level (concreteness, content-word density), utterance level (length, dependency depth) and
dialogue level (semantic alignment between turns, diversity). Both models showed **higher alignment and lower
diversity** than real caregivers. Few-shot prompting brought length and complexity close to CHILDES but helped the
dialogue level only moderately. A 400M
BlenderBot fine-tuned on CHILDES was erratic and repetitive in multi-turn use. In LLM–LLM multi-turn runs most
measures rose and diversity fell relative to single-turn tests, so single-turn tests did not predict extended
conversation; the authors note that two LLMs adapting to each other can amplify artifacts. Grade **(b)**.

**Räsänen & Kocharov 2025 (Behavior Research Methods) [full\*].** A pipeline that generates child-directed text with a
small GPT-2-style model trained on CHILDES and conditioned on the infant's age, then speaks it with FastPitch. Text
properties came within about 2% (dependency distance) to 25% (dependent-clause rate) of CHILDES, with a smaller
vocabulary. The speech side is the weak part: no TTS system capable of naturalistic child-directed speech was available; the
"CDS style" came from about 70 minutes of acted child- and animal-directed speech; Providence audio was too poor to
train on, and a reference-based system (XTTS) copied the poor recording quality. A speech learner trained on 100 h per
condition learned faster early with CDS prosody and content, but ended slightly better with neutral prosody and book
content. One voice only; the authors expect more speakers to do better. Grade **(b)**.

**Other relevant work.**

- Feng, Goodman & Frank 2024 (EMNLP) [abstract]: models trained on 29 M words of child-directed speech, on a
  GPT-4-written synthetic set of child-directed conversations (TinyDialogues), and on other corpora. Child-directed
  speech was not uniquely valuable; local discourse structure mattered, the developmental ordering did not.
- Haga et al. 2024 (BabyLM) [full\*]: GPT-4o-mini rewrote CHILDES sentences into *variation sets* (successive
  rephrasings of the same intent, a hallmark of child-directed speech); about 48% of the generated sets were
  questions. Mixing them in helped some benchmarks and not others, depending on order and epochs.
- Jo, Nguyen & Choi 2026 (ICML audio workshop) [abstract]: text-to-speech fine-tuned on child- versus adult-directed
  speech reproduced higher pitch and slower articulation for the child-directed register, but the pitch difference
  was attenuated and the rate difference exaggerated.

### 2.2 Known gaps

| Property of real caregiver speech | What LLMs do | Source | Grade |
|---|---|---|---|
| Short, skewed utterance lengths; many one-word acknowledgements and labels | Long, uniform replies | Werbach 2026 | (b) |
| Many word types; variable | Fewer types, more homogeneous | Werbach 2026; Liu & Fourtassi 2025 | (b) |
| Talk anchored in the shared scene (look, see, put, come; he/she/we) | Talk about the conversation itself (you, me, say, tell) | Werbach 2026 | (b) |
| Contingent but not mirror-like; diverse moves | Over-alignment with the child's last turn, low diversity | Liu & Fourtassi 2025 | (b) |
| Repetition with variation (variation sets) | Possible on request | Haga 2024 | (b) |
| Disfluencies, fillers, restarts, laughter | Absent unless asked for; small models rarely produce them naturally | not measured in the papers read | (c) |
| Timing: replies about 1 s after the child, pauses, overlap | Text has no timing at all | Nikolaus et al. 2022; RESEARCH_TURNS.md | (a) that timing is outside the text |
| Infant-directed prosody: higher, wider pitch, slower | Read-style TTS; fine-tuned TTS gets the direction but not the size | Räsänen & Kocharov 2025; Jo 2026 | (b) |
| Turn ends clearly marked in the voice | TTS marks turn-holding well, turn-yielding poorly | Ekstedt et al. 2023 | (b) |
| Knowledge of when to speak inside a turn | LLMs far below humans at predicting places to speak | Umair et al. 2024 | (b) |

### 2.3 What narrows the gaps

- **Few-shot examples from real caregivers** fix length and complexity (Liu & Fourtassi 2025, (b)). Use short real
  exchanges (CHILDES, or the dialogue corpora being surveyed in the sibling reports) as examples, rotated so that the
  model does not copy the same few.
- **Permit and ask for one-word turns** ("okay", "yeah", "oh!", a bare label) and draw a target length for each turn
  from a skewed distribution (c, proposed by Werbach 2026, not tested).
- **Give the caregiver the scene.** The pronoun and verb gaps come from the missing shared environment (Werbach 2026,
  their interpretation). Put the picture's caption and object labels (COCO captions, Localized Narratives) in the
  prompt, or, with Qwen3.5-2B, the picture itself (c).
- **Several personas and several model families** to break the homogeneity of one model (c; Werbach 2026 list it as
  their next step).
- **Variation sets and questions** by request, not by default (Haga 2024, (b) for the generation, mixed for the effect).
- **Sampling** with high temperature and a presence penalty (the Qwen3.5 card recommends temperature 1.0 and presence
  penalty 2.0 in non-thinking text mode), thinking off.
- **Fine-tuning** a small model on caregiver turns is possible, but the one tested fine-tuned model (BlenderBot 400M on
  CHILDES) was erratic in multi-turn use (Liu & Fourtassi 2025). Not first.
- **Disfluency, timing and prosody** cannot come from the text model. Timing comes from the orchestration (section
  3.3). Fillers can be asked for in the text ("um", "oh", restarts); prosody stays a known gap.

---

## 3. A practical stack for this machine

### 3.0 What the machine has

- GPU RTX 3070, 8 GB: the judge (4B, Q8, 5,242 MiB) and the parent (Llama 3.2 3B Q4_K_M, 2,406 MiB, `-c 2048
  -np 2 --cache-ram 0`, MemoryMax 3 G). About 0.5 GB left.
- CPU Ryzen 7 5700G, 8 cores / 16 threads, shared with the lives. RAM 15 GB, about 3 GB available; CLAUDE.md asks for
  at least 2 GB to stay free.
- The parent already answers in about 0.1 s per reply ([LEISURE.md](LEISURE.md), measured here).
- The learner hears 16 kHz audio as 64-band frames every 10 ms; the live page sends sound in 50 ms pieces
  ([LIVE.md](LIVE.md)).

### 3.1 Chat models

What a caregiver needs is modest: short, warm, concrete sentences about a picture and the child's last word, in
English (Spanish optional), with no reasoning. Every candidate below can do that; the differences are licence,
size, whether it can see the picture, and how caregiver-like its output is, which no benchmark measures and which
section 4 proposes to measure.

| Model | Size | Licence as stated (where read) | Sees images | Notes |
|---|---|---|---|---|
| Qwen3.5-2B (also 0.8B, 4B), Feb–Mar 2026 | 2B | "apache-2.0" ([card](https://huggingface.co/Qwen/Qwen3.5-2B)) | yes (image and video in) | Non-thinking by default; the card warns the 2B loops more in thinking mode. 201 languages listed. Recommended non-thinking text sampling: temperature 1.0, top_p 1.0, top_k 20, presence_penalty 2.0. Hybrid Gated DeltaNet architecture: llama.cpp support must be checked with the local build before relying on it; third-party Q4_K_M GGUFs list about 1.2–1.3 GB ([listed]) |
| Qwen3 1.7B (also 0.6B, 4B), 2025 | 1.7B | "apache-2.0" ([card](https://huggingface.co/Qwen/Qwen3-1.7B)) | no | Thinking on by default; `enable_thinking=False` turns it off. Non-thinking sampling: temperature 0.7, top_p 0.8, top_k 20 |
| Gemma 4 E2B-it (also E4B), Apr 2026 | 2.3B effective, 5.1B with embeddings | "Apache 2.0" ([card](https://huggingface.co/google/gemma-4-E2B-it)) | yes, and audio in | Larger in memory than its "effective" size suggests; audio input is not needed here (the caregiver reads keys) |
| Gemma 3 1B-it, 2025 | 1B | "gemma", access requires agreeing to "Google's usage license" ([card](https://huggingface.co/google/gemma-3-1b-it)) | no (1B is text only) | Superseded by Gemma 4 for this use |
| Llama 3.2 3B / 1B Instruct, Sep 2024 | 3B / 1.23B (the 1B card was read) | "Llama 3.2 Community License", "a custom, commercial license agreement"; "If you access or use Llama 3.2, you agree to this Acceptable Use Policy" ([card](https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct)) | no | **Already running as the parent.** Known habits here: long replies, praising babble as words ([LEISURE.md](LEISURE.md)) |
| Phi-4-mini-instruct, Feb 2025 | 3.8B | "The model is licensed under the MIT license." ([card](https://huggingface.co/microsoft/Phi-4-mini-instruct)) | no | Card: strongest in English; repetitive in very long conversations |
| SmolLM3-3B, 2025 | 3B | "apache-2.0" ([card](https://huggingface.co/HuggingFaceTB/SmolLM3-3B)) | no | Thinking on by default; `/no_think` in the system prompt turns it off |
| MiniCPM5-2B, Sep 2026 | 2.5B | Apache-2.0 per secondary sources ([listed]) | no | Top of one "tiny models" leaderboard ([listed]); card not verified |

**Speed.**

- On the GPU the parent answers in about 0.1 s (measured here). A 2B model would be at least as fast. A
  caregiver turn is 1 to 15 words, so generation time is negligible next to the speech itself.
- On CPU, one published llama-bench run on a 12-thread Ryzen AI HX 370 gave Qwen3 1.7B (Q8_0) 354 tokens/s prompt
  processing and 36.9 tokens/s generation, and Qwen3 0.6B (BF16) 878 and 55.5 ([community post](https://community.frame.work/t/framework-13-ryzen-ai-linux-distro-llm/69069?page=2), page opened).
  Generation is bound by memory bandwidth; the 5700G has dual-channel DDR4, slower than that laptop's memory, so
  expect perhaps half (c, my inference). Still under a second for a short turn, but it would take CPU and 1–2 GB of
  RAM from the lives. Measure with `llama-bench -ngl 0 -t 4` before deciding (not done here).
- Memory on the GPU: the parent's KV cache in f16 costs about 0.11 MB per token for Llama 3.2 3B (my arithmetic: 28
  layers × 8 KV heads × 128 dimensions × K and V × 2 bytes; the architecture figures are from memory, not re-read). A persona prompt with examples and history fits in the current 1,024
  tokens per slot only if kept short; `-c 4096 -np 2` would add about 0.23 GB, which the GPU barely has.

**Choice (c).** One caregiver model at a time in the GPU slot, two slots for two personas talking at once. Rotate
families across days by changing the unit's model (Llama 3.2 3B now, Qwen3.5-2B next), which gives the learner more
than one model's habits without the memory of two. Thinking off everywhere.

### 3.2 Text-to-speech on CPU with many voices

**Speed figures available.** No benchmark on this CPU exists; two published ones bracket it:

- A community benchmark on an Apple M4 (10 cores) CPU, warm runs, speed as multiples of real time and time to first
  audio ([tts-bench](https://5uck1ess.github.io/tts-bench/mac-default/speed.html), page opened; methodology not
  audited): Piper 32.1× (208 ms), Kokoro 10.0× (749 ms), KittenTTS Nano 0.1 8.1× (1.01 s), Pocket TTS 7.8× (44 ms),
  MeloTTS 6.5× (1.27 s), Supertonic 3 4.8×, StyleTTS 2 3.8× (2.21 s), NeuTTS Air 2.2×, XTTS-v2 1.4× (5.48 s),
  Chatterbox Turbo 1.1× (6.45 s), Chatterbox 0.37×, VibeVoice Realtime 0.5B 0.36×, Sesame CSM-1B 0.24×, F5-TTS v1
  0.09×.
- A benchmark on a 4-core Intel Xeon Platinum 8272CL at 2.6 GHz, CPU only, real-time factor (lower is faster)
  ([report](https://raw.githubusercontent.com/gauravvij/kokoro-tts-vs-supertonic-3-tts/main/results/benchmark_report.md),
  opened): Kokoro ONNX 0.64 (1.6× real time), Kokoro PyTorch 0.66, Pocket TTS 0.71, Supertonic 3 (2 steps) 0.12.
- My expectation for 4 threads of the 5700G: between these two, so Kokoro and Pocket TTS a few times faster than real
  time and Piper far faster (c). Models below 1× on the M4 (Chatterbox, VibeVoice, CSM, F5, XTTS at the margin) are
  out for CPU use here.

**Candidates.**

| System | Licence of code / weights / voices (as stated, URL) | Voices | Notes |
|---|---|---|---|
| **Kokoro-82M** v1.0 | Weights "apache-2.0", "This is an Apache-licensed model." Trained on "permissive/non-copyrighted audio" including public-domain and Apache/MIT audio and synthetic audio from closed providers ([card](https://huggingface.co/hexgrad/Kokoro-82M)) | 54 in 8 languages; English: 20 American (11 F, 9 M) and 8 British (4 F, 4 M); Spanish 3 ([VOICES.md](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md)) | Quality uneven: af_heart (A), af_bella (A−), af_nicole and bf_emma (B−) are the best; six more are C+; most male voices grade D or lower. The Python pipeline yields audio segment by segment (chunked streaming) |
| **Piper** (piper1-gpl) with the LibriTTS-R voice | Engine "GPL-3.0" ([repo](https://github.com/OHF-Voice/piper1-gpl)); Piper grants no licence over voices: rights depend on each voice's training data, and the `lessac` base voice's corpus "is licensed for research only" ([LICENSING.md](https://raw.githubusercontent.com/OHF-Voice/piper1-gpl/main/docs/LICENSING.md)). Voice repository tag "mit" ([piper-voices](https://huggingface.co/rhasspy/piper-voices)). LibriTTS-R voice: dataset CC BY 4.0, **fine-tuned from the lessac medium voice** ([MODEL_CARD](https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_US/libritts_r/medium/MODEL_CARD)) | `en_US-libritts_r-medium`: **904 speakers** in one model, 22.05 kHz; 35 languages in the repository | The cheapest way to many distinct voices. Research use is fine; the lessac chain blocks commercial use. Fastest in both benchmarks |
| **Pocket TTS** (Kyutai), Jan 2026 | Weights "cc-by-4.0", gated, prohibited uses include voice cloning without "explicit, lawful consent" ([card](https://huggingface.co/kyutai/pocket-tts)). Voice prompts: voice-donations CC0 (228 verified), VCTK CC BY 4.0, EARS CC BY-NC 4.0 (107 speakers), Expresso CC BY-NC 4.0 ([tts-voices](https://huggingface.co/kyutai/tts-voices)) | 26 built-in (21 English); zero-shot cloning from a WAV | About 100M parameters; README claims about 6× real time on 2 M4 cores and about 200 ms to the first chunk ([README](https://raw.githubusercontent.com/kyutai-labs/pocket-tts/main/README.md)); 0.71 RTF on the 4-core Xeon. The CC0 donated voices give hundreds of consented voices |
| MeloTTS | "MIT License, which means it is free for both commercial and non-commercial use." ([repo](https://github.com/myshell-ai/MeloTTS)) | English in 5 accents (US, UK, Indian, Australian, default) | Few English speakers; 6.5× on M4 |
| VITS on VCTK (via sherpa-onnx) | not checked | 109 speakers ([sherpa-onnx list](https://k2-fsa.github.io/sherpa/onnx/tts/pretrained_models/index.html)) | Older quality; VCTK is read speech by British-accent speakers |
| KittenTTS 0.8 / KittenTTS 2 | Code: "This project is licensed under the Apache License 2.0." "The models are licensed separately and their terms may differ"; KittenTTS 2 weights under the Stellon Labs Community License ([repo](https://github.com/KittenML/KittenTTS)) | 0.8: 8 voices; 2: 115 voices and cloning | Version 2's licence must be read before use |
| StyleTTS 2 | "Code: MIT License"; pretrained models: "you agree to inform the listeners that the speech samples are synthesized by the pre-trained models" and to "only use voices whose speakers grant the permission to have their voice cloned" ([repo](https://github.com/yl4579/StyleTTS2)) | LibriTTS multi-speaker model with reference audio | 3.8× on M4; inference depends on a GPL phonemiser |
| Chatterbox (Resemble) | Code MIT; "As of August 2026, Chatterbox is retired research and is no longer maintained" ([repo](https://github.com/resemble-ai/chatterbox)) | cloning only; Perth watermark on every output | Nano (110M) claimed "3x faster than realtime on 8 CPU cores"; the others are too slow on CPU |
| F5-TTS | "Our code is released under MIT License." "The pre-trained models are licensed under the CC-BY-NC license due to the training data Emilia." ([repo](https://github.com/SWivid/F5-TTS)) | cloning | 0.09× on M4 CPU: out |
| XTTS-v2 | "licensed under Coqui Public Model License" ([card](https://huggingface.co/coqui/XTTS-v2)) | cloning, 17 languages | 1.4× on M4 CPU; copies the quality of its reference (Räsänen & Kocharov 2025) |
| Supertonic 3, VibeVoice Realtime 0.5B | OpenRAIL-M and MIT respectively, per search results only ([listed]) | presets | Supertonic fastest in the Xeon benchmark; reports of the company winding down ([listed]); VibeVoice too slow on CPU |

**Prosody at the ends of turns (b).** None of these systems offers caregiver (infant-directed) prosody or an explicit
turn-final control. An automatic evaluation with a turn-taking model found that TTS trained on read or spontaneous
speech conveys turn-*holding* cues well and turn-*yielding* cues poorly (Ekstedt et al. 2023, [abstract]); a TTS
conditioned on turn finality can produce cues listeners perceive, depending on the speaker (O'Mahony, Lai & King 2023,
[listed]). Practical consequence: in synthetic speech, a falling sentence end followed by silence is the main cue that
a turn is over, and silence alone is ambiguous between a pause and a turn end. That ambiguity is useful if the
orchestrator controls it (section 3.3).

**Variation inside one voice (c).** Real speakers never say a word the same way twice; a deterministic TTS does.
Vary speaking rate per utterance (Kokoro and Piper expose a speed or length scale), Piper's sampling noise, Pocket TTS's
sampling, small pitch and tempo perturbations, and room acoustics and background noise after synthesis. Resample
everything to 16 kHz for the cochlea.

### 3.3 Orchestrating a simulated full-duplex conversation

**Shape.** No speech recogniser and no voice-activity detector on the learner's side are needed: the learner types,
and the caregiver reads keys. A small loop of our own is simpler than a voice-agent framework, and it can use the same
entry points as the live page so that training looks like use.

```
 scene (picture, caption, labels) ─────────────────────────────┐
                                                               ▼
 caregiver: LLM (GPU slot) → text → TTS (CPU) → 16 kHz audio ─▶ timing policy ─▶ 50 ms pieces ─▶ learner.hear()
     ▲                                                                                          learner.see(frame)
     └──── keys as they are typed, word boundaries, silence lengths ◀──────────── learner keys ◀─┘
 logger: every event with its time on the brain's clock (JSONL)
```

**Two clocks.**

- *Simulation*: the brain's 10 ms clock drives everything. The LLM and TTS compute **off the clock** (the world thinks
  while the brain's time is paused, or ahead of time while the learner is busy), and the caregiver's speech is placed
  on the clock where the timing policy says. Then machine latency never enters the timing statistics, and sessions
  can run as fast as the brain can.
- *Live*: wall clock, as on the page. The pipeline's own latency (about 0.1 s for the LLM, 0.05–0.75 s to first audio
  for the TTS candidates above) becomes part of the caregiver's latency. That is inside the human range of a
  caregiver's reply (adult latencies of 400–1,400 ms in the infant studies collected in RESEARCH_TURNS.md), so a lean
  live caregiver is possible.

**The caregiver's timing policy is designed, not learned (c), and must be logged as such.**

- Reply after the learner's word: when no key has come for a short time after the last key (or a word-ending key),
  wait a latency drawn from a skewed distribution with a median near 1 s (human adult-to-infant numbers in
  [RESEARCH_TURNS.md](RESEARCH_TURNS.md): infants about 1 s on average across studies, adult latencies 400–1,400 ms;
  1 s is also the contingency threshold of Nikolaus et al. 2022).
- Within a turn: split the text into units at punctuation; place pauses between them drawn so that some within-turn
  pauses are as long as some turn-final gaps. Then "silence means my turn" is wrong often enough that the learner must
  use more than silence. (Human data: gaps and overlaps are widely spread; about 40% of between-speaker intervals are
  overlaps and 55–59% are under 200 ms or overlapping, Heldner & Edlund 2010, [full]; the paper concludes that
  turn-taking timing "is less precise and more distributed than is often claimed".)
- When the learner types while the caregiver speaks: yield at the next word boundary with a persona-dependent
  probability, otherwise finish the unit; then answer what was typed.
- When the learner is silent: re-engage after a persona-dependent patience of a few seconds (repeat, rephrase, ask,
  point at something new in the picture).
- Backchannels ("mm", "yes!") at the end of a typed word, sometimes.

**What gets logged (one line per event, times in ms on the brain's clock).** Caregiver: session, persona, model,
voice, unit start and end (audio sample-exact), the text (never shown to the learner), the turn's end, the move the
LLM said it made, and its private judgement of whether it understood the child. Learner: each key with its time, each
committed word, gaze if available. Scene: picture changes. From these, offline:

- *Floor transfer offset* for each learner word: first-key time minus the end of the caregiver's last unit (negative
  is overlap). Separate distributions for (i) onsets during caregiver speech (interruptions), (ii) onsets in
  within-turn pauses (jumping in at a pause, the analogue of Full-Duplex-Bench's pause-handling take-over rate),
  (iii) onsets after a turn end (gaps), (iv) onsets with the caregiver silent for long (initiations).
- Response rate within 1, 2 and 5 s of a turn end; silence when spoken to.
- Overlap share over development, to be read against infants' (about a third of vocalisations overlapping at 3 to 5
  months, falling towards 20% by 18 months, Hilbrink 2015 in RESEARCH_TURNS.md).

**Tools worth knowing, not required.**

- Pipecat, "BSD-2-Clause license", a Python voice-agent framework listing Kokoro and Piper among its TTS services
  ([repo](https://github.com/pipecat-ai/pipecat)); useful only if a live caregiver must talk with a human on the
  page.
- Smart Turn, "BSD 2-clause license", an 8M-parameter end-of-turn classifier on up to 8 s of 16 kHz audio, "as
  little as 10ms on some CPUs" ([repo](https://github.com/pipecat-ai/smart-turn)). Use: an *auditor* that scores how
  turn-final each synthetic caregiver turn sounds and how turn-final Kris's turns sound on the page, so that synthetic
  and real turn ends can be compared. Never an input to the learner.
- Voice Activity Projection (Ekstedt & Skantze), the model used to score turn-taking cues in TTS ([listed]; licence
  not verified).
- Benchmarks whose metrics can be borrowed: Full-Duplex-Bench (pause handling, backchannels, smooth turn-taking,
  interruptions; Lin et al. 2025, [abstract]) and Talking Turns (audio foundation models predict turn-taking events
  poorly, especially backchannels and interruptions; Arora et al. 2025, [abstract]).

### 3.4 Honest risks

1. **Synthetic voices are not people (b).** Recognisers trained only on synthetic speech do worse on real speech
   (section 1.5). Here the learner may learn vocoder texture, read-style prosody, perfectly clean recordings and, if
   nothing is varied, identical tokens. It must still understand Kris, the page's microphone and strangers. Real
   conversation audio (the dialogue corpora and captioned video of Decision 36) and live sessions must stay in the mix,
   and the exams must be on real voices.
2. **LLM talk has no timing (a), so the caregiver's timing is ours.** Anything the learner learns about when to answer
   in simulation is learned from our timing policy. The policy is drawn from human numbers, but the comparison of the
   learner's timing with human norms is meaningful only on real-human sessions and real conversation audio.
3. **Turn ends in TTS are weakly marked (b).** If the learner learns "answer after silence", that may not transfer to
   people, whose turn ends carry prosodic and lexical cues. The within-turn pause design above guards against the
   simplest shortcut.
4. **The caregiver's language is not caregiver language (b).** Too long, too uniform, over-aligned, scene-blind,
   praising babble as words (seen here in LEISURE.md). Earlier measurement here showed that long parent replies cost
   the learner a little (LEISURE.md, three seeds, −0.018 held-out text). Measure the caregiver too (section 4.4).
5. **A private language (b).** The caregiver's context window lets it decode the learner's idiosyncratic forms;
   strangers will not. Fresh contexts and stranger caregivers are part of the design for this reason.
6. **Learner and caregiver can lock into a loop (b).** In LLM–LLM dialogue artifacts amplify over turns (Liu &
   Fourtassi 2025). Topic and scene changes, persona rotation and session limits break loops; watch for repeated
   exchanges in the logs.
7. **Resources (c).** CPU taken by TTS is CPU taken from the lives; cached audio fills the disk. Cap the cache and
   delete it with the session's run.
8. **Licences (a).** Fine for research as they stand. For any later commercial use, the chain matters: Llama 3.2 and
   Gemma 3 have their own terms; Piper's LibriTTS-R voice descends from a research-only corpus; F5-TTS, XTTS-v2,
   Expresso and EARS voices are non-commercial. Apache-2.0 models (Qwen3/3.5, Gemma 4, SmolLM3, Kokoro) and
   CC0/CC-BY voices are the clean path.

---

## 4. Recommendation

### 4.1 Models

- **Start with the parent that runs today** (Llama 3.2 3B on the GPU, :8791). No new memory, known speed.
- **A/B Qwen3.5-2B** in the same slot (Apache-2.0, smaller, can look at the picture, multilingual). Load it once with
  the local llama.cpp build to confirm support. Keep the one whose output is closer to caregiver norms on the caregiver
  measures below (not on "intelligence").
- **Rotate families over the life** rather than run two at once; later, Gemma 4 E2B or Phi-4-mini as a third
  voice-of-the-house if the measures say they talk differently.
- Thinking off, high temperature, presence penalty, a persona prompt with a few real caregiver exchanges.

### 4.2 Text-to-speech and voices

- **Household voices: Kokoro-82M on CPU**, using its better English voices (af_heart, af_bella, af_nicole, bf_emma
  and the C+ voices); 4 threads at most.
- **Strangers: Piper's LibriTTS-R voice** (904 speakers), research use.
- **Next: Pocket TTS** with the CC0 donated voices, once the first protocol runs; it gives many natural, consented
  voices at a cost close to Kokoro's.
- Vary rate, noise, room and level per utterance; resample to 16 kHz; split the voices into those used in training and
  a held-out set used only in exams.

### 4.3 How many caregivers and voices

- **Three personas at first**, all from the same model at a time:
  1. *Primary caregiver*: one fixed voice for the whole life, about 60% of what the learner hears from caregivers
     (the top talker's 64% share in Bulgarelli et al. 2021). Warm, labels and recasts, asks, repeats with variation.
  2. *Household* (3 to 6 fixed voices, about 30–35%): different habits (games, motion, "look!"), each its own voice,
     all sharing the household's words.
  3. *Strangers* (a different voice each session from the hundreds available, about 5–10%): no history, standard words
     only; they test whether the learner's words are public.
- Variability not tied to particular words (Quam et al. 2017): every persona names the same things.
- Over a life this is hundreds of voices, in the range where machine studies see the benefit of more speakers level
  off (a search excerpt says 50 to 100; not verified).

### 4.4 A first protocol

**Each caregiver turn.**

1. *Look*: the scene in view (caption and labels of the current picture, or the picture itself for a model that sees).
2. *Read*: the learner's last word as typed, with how it was timed ("typed while you were talking", "after 4 s of
   quiet", "nothing for 8 s"), the last few exchanges, and the short list of words it has used acceptably.
3. *Say*: one turn of 1 to about 8 words most of the time, sometimes a bare "oh!" or a label, sometimes two short
   sentences. If the child typed something: take it up (yes, a dog! the dog is running), or ask (what? the ball?) when
   it was not understood. If not: name or ask about something in the picture. Repeat with small changes now and then.
   No emojis, no stage directions (strip them before TTS).
4. *Judge privately*: did I understand the child's word (yes, partly, no)? Logged for measurement only, never sent to
   the learner.
5. *Speak*: TTS in the persona's voice, units and pauses placed by the timing policy (section 3.3), the audio fed in
   50 ms pieces exactly as the page does.
6. *Wait*: yield or finish when interrupted; re-engage after the persona's patience.

**A session.** About 5 minutes of brain time (Kris's first page session was about 12 minutes), one primary persona,
sometimes a second; a new picture every 30–90 s or when the caregiver says "look, what's this?"; sessions interleaved
with the existing curriculum and with real dialogue audio, never replacing them. Grade (c) for all these numbers: they
are starting values to be changed by what is measured.

**What is measured, in three groups.**

1. *The learner's timing*: floor transfer offsets split into interruptions, jumps into within-turn pauses, gaps after
   turn ends, and initiations; response rate within 1, 2 and 5 s; how these change over sessions.
2. *The learner's words*: acceptable answers judged leniently by the local judge (what a parent would accept);
   words used acceptably in more than one scene and with more than one voice; first time each word is typed in the
   right scene; the echo of the last word heard, recorded as an observation and not as a target.
3. *The caregiver*: length distribution and one-word share, type-token ratio, question share, recast/expansion share,
   pronoun and verb classes (Werbach 2026's measures), alignment with the child's last word (Liu & Fourtassi 2025),
   share of its private "understood" judgements. These keep the world honest and choose between models.

**Exams.** The existing 300-item tests and the page exam in Kris's voice, plus the same questions spoken by held-out
synthetic voices and by real held-out speakers. Three seeds for any claim (CLAUDE.md).

**Controls, one at a time, three seeds each.**

- *Yoked caregiver*: replay another session's caregiver audio regardless of what the learner types (the
  contingent-versus-yoked design of Goldstein et al. 2003, in RESEARCH_TURNS.md). Tests whether contingency, not just
  more speech, is what helps.
- *One voice versus many voices*: the effect of speaker diversity on real-voice exams.
- *Scene-blind versus scene-grounded caregiver*.
- *TTS caregivers versus TTS caregivers plus real dialogue audio*.

### 4.5 What to watch for

- Timing learned from silence only: the learner answering at every pause of a certain length, in synthetic and real
  speech alike.
- Synthetic-only gains: words answered for TTS voices but not for real people; gains for training voices but not for
  held-out voices.
- Caregiver drift: replies getting longer, more uniform or more aligned over a session; one-word share falling; the
  same exchange repeated.
- Private words: forms the primary caregiver "understands" that strangers and the judge do not.
- Cost: CPU time taken from the lives; disk used by cached audio.

### 4.6 Steps in order

1. Write the caregiver loop against `organic/live.py`'s entry points with the existing parent and Kokoro, a 2-minute
   smoke session, all events logged.
2. Run the caregiver measures on logged sessions (no learner change yet) to tune the persona prompt and compare
   Llama 3.2 3B with Qwen3.5-2B.
3. Measure TTS speed with 4 threads on this CPU; add Piper's LibriTTS-R strangers.
4. First lives with caregiver sessions mixed in; timing and word measures; the yoked control.
5. Pocket TTS with donated voices; Smart Turn as an auditor of synthetic versus real turn ends.

---

## References

### Interaction with teachers, communicative feedback

- BabyLM organisers (2025). BabyLM Turns 3: Call for papers for the 2025 BabyLM workshop. arXiv 2502.10645. https://arxiv.org/html/2502.10645v2 **[full\*]**
- Charpentier, L., et al. (2025). Findings of the Third BabyLM Challenge: Accelerating language modeling research with cognitively plausible data. Proceedings of the First BabyLM Workshop. https://aclanthology.org/2025.babylm-main.28 **[full]** (PDF text extracted and read)
- Martins, J. M., Bashir, A. H., Khalid, M. R., & Beinborn, L. (2025). Once upon a time: Interactive learning for storytelling with small language models. BabyLM Workshop. https://arxiv.org/abs/2509.15714 **[abstract]**
- Salhan, S., et al. (2025). Teacher demonstrations in a BabyLM's zone of proximal development for contingent multi-turn interaction. BabyLM Workshop. https://arxiv.org/html/2510.20411v1 **[full\*]** (first 100,000 characters)
- Padovani, F., Bunzeck, B., Ali, M., Momen, O., Bisazza, A., Buschmeier, H., & Zarrieß, S. (2025). Dialogue is not enough to make a communicative BabyLM (but neither is developmentally inspired reinforcement learning). BabyLM Workshop. https://arxiv.org/abs/2510.20358 **[abstract]**
- Ma, Z., Wang, Z., & Chai, J. (2025). Babysit a language model from scratch: Interactive language learning by trials and demonstrations. NAACL. https://arxiv.org/html/2405.13828v2 **[full\*]** (first 100,000 characters)
- Stöpler, L., Asadli, R., Nikolaus, M., Cotterell, R., & Warstadt, A. (2025). Towards developmentally plausible rewards: Communicative success as a learning signal for interactive language models. arXiv 2505.05970. **[abstract]**
- Liu, J., Schweitzer, M., & Fourtassi, A. (2026). Which forms of caregiver feedback support grammar learning? A reinforcement-learning study of child-like language models. arXiv 2609.08576. https://arxiv.org/html/2609.08576 **[full\*]**
- Nikolaus, M., Prévot, L., & Fourtassi, A. (2022). Communicative feedback as a mechanism supporting the production of intelligible speech in early childhood. Proceedings of CogSci 44. https://escholarship.org/uc/item/4rb5r3hq **[full]**
- Nikolaus, M., & Fourtassi, A. (2023). Communicative feedback in language acquisition. New Ideas in Psychology 68, 100985. **[listed]** (HAL page blocked automated access)
- Nikolaus, M., & Fourtassi, A. (2026). Modelling children's language learning via caregiver feedback in natural conversations. Phil. Trans. R. Soc. B 381; OSF preprint "Modeling children's grammar learning via caregiver feedback in natural conversations". **[listed]**
- CogSci paper on RLHF with simulated parent and child agents (an LLM parent scoring intelligibility). https://journalpub.escholarship.org/cognitivesciencesociety/article/49443/galley/37405/download **[listed]** (page returned empty; only search excerpts seen)
- Leung, A., Tunkel, A., & Yurovsky, D. (2021). Parents fine-tune their speech to children's vocabulary knowledge. Psychological Science. https://doi.org/10.1177/0956797621993104 **[listed]** (publisher news release and search summaries; PMC blocked)

### Several caregivers and speaker diversity

- Bulgarelli, F., Mielke, J., & Bergelson, E. (2021). Quantifying talker variability in North-American infants' daily input. Cognitive Science 46, e13075. https://pmc.ncbi.nlm.nih.gov/articles/PMC9940033 **[full\*]**
- Goldenberg, E. R., Repetti, R. L., & Sandhofer, C. M. (2022). Contextual variation in language input to children: A naturalistic approach. Developmental Psychology 58, 1051–1065. https://doi.org/10.1037/dev0001345 **[full]** (abstract and methods read)
- Rost, G. C., & McMurray, B. (2009). Speaker variability augments phonological processing in early word learning. Developmental Science. **[listed]** (as described in Bulgarelli et al. 2021)
- Quam, C., Knight, S., & Gerken, L. (2017); Höhle, B., et al. (2020); Bulgarelli, F., & Bergelson, E. (2023); Bergelson, E., & Aslin, R. (2017); Bergmann, C., & Cristia, A. (2018). **[listed]** (as cited in Bulgarelli et al. 2021 or in search summaries)
- The effects of speaker and exemplar variability in children's cross-situational word learning (2024). https://pubmed.ncbi.nlm.nih.gov/38228967/ **[listed]**
- Yang, G., et al. (2024). Enhancing low-resource ASR through versatile TTS: Bridging the data gap. arXiv 2410.16726. **[abstract]** (the 50–100 speaker figure seen only in a search excerpt)
- Rosenberg, A., et al. (2019). Speech recognition with augmented synthesized speech. arXiv 1909.11699. **[listed]**
- Hsu, P.-C., et al. (2023). Low-resource self-supervised learning with SSL-enhanced TTS. arXiv 2309.17020. **[listed]**

### Emergent communication

- Lazaridou, A., Potapenko, A., & Tieleman, O. (2020). Multi-agent communication meets natural language: Synergies between functional and structural language learning. ACL. https://arxiv.org/abs/2005.07064 **[abstract]**
- Wang, R. E., White, J., Mu, J., & Goodman, N. D. (2021). Calibrate your listeners! Robust communication-based training for pragmatic speakers. Findings of EMNLP. https://arxiv.org/abs/2110.05422 **[abstract]**
- Kouwenhoven, T., Peeperkorn, M., de Kleijn, R., & Verhoef, T. (2025). Shaping shared languages: Human and large language models' inductive biases in emergent communication. IJCAI. https://arxiv.org/abs/2503.04395 **[abstract]**
- Kouwenhoven, T., Peeperkorn, M., & Verhoef, T. (2024). Searching for structure: Investigating emergent communication with large language models. arXiv 2412.07646. **[listed]**

### LLMs and child-directed speech

- Werbach, E., Kandel, M., Heuser, A., & Schuler, K. (2026). AI doesn't produce child-directed speech like caregivers do. Proceedings of CogSci 48. https://escholarship.org/uc/item/4827m0wx **[full]**
- Liu, J., & Fourtassi, A. (2025). Benchmarking LLMs for mimicking child-caregiver language in interaction. Proceedings of CogSci 47. https://escholarship.org/uc/item/36c9w8qn ; https://arxiv.org/html/2412.09318v3 **[full\*]** (abstract from the proceedings PDF, body from the arXiv HTML)
- Räsänen, O., & Kocharov, D. (2025). A pipeline for stochastic and controlled generation of realistic language input for simulating infant language acquisition. Behavior Research Methods. https://pmc.ncbi.nlm.nih.gov/articles/PMC12411597/ **[full\*]** (first 100,000 characters)
- Feng, S. Y., Goodman, N. D., & Frank, M. C. (2024). Is child-directed speech effective training data for language models? EMNLP. https://arxiv.org/abs/2408.03617 **[abstract]**
- Haga, A., et al. (2024). BabyLM challenge: Exploring the effect of variation sets on language model training efficiency. CoNLL BabyLM. https://arxiv.org/html/2411.09587v2 **[full\*]**
- Jo, J., Nguyen, K., & Choi, S. (2026). Prosodic differences between child-directed and adult-directed speech in text-to-speech generation. ICML 2026 workshop on machine learning for audio. https://icml.cc/virtual/2026/77350 **[abstract]**

### Turn-taking, timing and evaluation

- Heldner, M., & Edlund, J. (2010). Pauses, gaps and overlaps in conversations. Journal of Phonetics 38, 555–568. **[full]**
- Umair, M., Sarathy, V., & de Ruiter, J. P. (2024). Large language models know what to say but not when to speak. Findings of EMNLP. https://arxiv.org/abs/2410.16044 **[abstract]** (as quoted on listing pages)
- Ekstedt, E., Wang, S., Székely, É., Gustafson, J., & Skantze, G. (2023). Automatic evaluation of turn-taking cues in conversational speech synthesis. Interspeech. https://arxiv.org/abs/2305.17971 **[abstract]**
- O'Mahony, J., Lai, C., & King, S. (2023). Synthesising turn-taking cues using natural conversational data. SSW. **[listed]**
- Lin, G.-T., et al. (2025). Full-Duplex-Bench: A benchmark to evaluate full-duplex spoken dialogue models on turn-taking capabilities. ASRU. https://arxiv.org/abs/2503.04721 **[abstract]**
- Arora, S., Lu, Z., Chiu, C.-C., Pang, R., & Watanabe, S. (2025). Talking turns: Benchmarking audio foundation models on turn-taking dynamics. ICLR. https://arxiv.org/abs/2503.01174 **[abstract]** (as quoted on listing pages)
- Ekstedt, E., & Skantze, G. Voice Activity Projection. https://github.com/ErikEkstedt/VoiceActivityProjection **[listed]**
- Infant and caregiver timing numbers: see the references of [RESEARCH_TURNS.md](RESEARCH_TURNS.md) (Hilbrink 2015, Gratier 2015, Nguyen et al. 2022, Goldstein et al. 2003 and others, each marked there).

### Model cards, READMEs, licence pages and benchmarks (all opened unless marked)

- Qwen3.5-2B https://huggingface.co/Qwen/Qwen3.5-2B ; Qwen3-1.7B https://huggingface.co/Qwen/Qwen3-1.7B ; Gemma 4 E2B-it https://huggingface.co/google/gemma-4-E2B-it ; Gemma 3 1B-it https://huggingface.co/google/gemma-3-1b-it ; Llama 3.2 1B Instruct https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct ; Phi-4-mini-instruct https://huggingface.co/microsoft/Phi-4-mini-instruct ; SmolLM3-3B https://huggingface.co/HuggingFaceTB/SmolLM3-3B **[card]**
- MiniCPM5-2B https://huggingface.co/openbmb/MiniCPM5-2B ; Artificial Analysis tiny open models https://artificialanalysis.ai/models/open-source/tiny **[listed]**
- Framework community llama-bench thread https://community.frame.work/t/framework-13-ryzen-ai-linux-distro-llm/69069?page=2 **[card]** (page opened)
- Kokoro-82M https://huggingface.co/hexgrad/Kokoro-82M and VOICES.md **[card]**
- piper1-gpl https://github.com/OHF-Voice/piper1-gpl and docs/LICENSING.md ; piper-voices https://huggingface.co/rhasspy/piper-voices ; LibriTTS-R voice MODEL_CARD **[card]**
- Pocket TTS https://raw.githubusercontent.com/kyutai-labs/pocket-tts/main/README.md and https://huggingface.co/kyutai/pocket-tts ; Kyutai voices https://huggingface.co/kyutai/tts-voices **[card]**
- MeloTTS https://github.com/myshell-ai/MeloTTS ; Chatterbox https://github.com/resemble-ai/chatterbox ; F5-TTS https://github.com/SWivid/F5-TTS ; XTTS-v2 https://huggingface.co/coqui/XTTS-v2 ; StyleTTS 2 https://github.com/yl4579/StyleTTS2 ; KittenTTS https://github.com/KittenML/KittenTTS **[card]**
- sherpa-onnx TTS model list https://k2-fsa.github.io/sherpa/onnx/tts/pretrained_models/index.html **[card]**
- Supertonic https://huggingface.co/Supertone/supertonic ; VibeVoice Realtime https://huggingface.co/microsoft/VibeVoice-Realtime-0.5B **[listed]**
- tts-bench, Apple M4 CPU speed table https://5uck1ess.github.io/tts-bench/mac-default/speed.html ; Kokoro vs Supertonic 3 CPU report https://raw.githubusercontent.com/gauravvij/kokoro-tts-vs-supertonic-3-tts/main/results/benchmark_report.md **[card]** (community benchmarks; methods not audited)
- Pipecat https://github.com/pipecat-ai/pipecat ; Smart Turn https://github.com/pipecat-ai/smart-turn **[card]**
