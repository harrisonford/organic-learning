# Learning to converse: turn ends, answering, not interrupting, stopping, backchannels

Literature research, 2026-11-30. The question behind it: the learner already has a turn (the marmoset drive to
vocalise of Choi 2015, held down while a voice is heard, plus arousal raised by a heard voice; docs/LIVE.md
decision 24 and 35). It has been raised on single words and captions and answers by typing one word chosen as a
whole. It should now learn to *converse*: tell when a partner's turn is ending, answer then, not answer into the
partner's speech, stop when the partner takes the floor, and in time give backchannels. It should learn this
from a lot of dialogue and from live exchanges with a partner (possibly a language model speaking through
text-to-speech), and only with local learning rules.

The biology of infant, marmoset and songbird turn-taking (spontaneous rates, early overlap, drive plus
inhibition, Grijseels 2024, Elmlinger 2023, Chow 2015) is in docs/RESEARCH_TURNS.md and is not repeated here.
Where this report leans on it, it says "RESEARCH_TURNS".

## How to read this report

- Every reference at the end carries one of these marks:
  - **full text**: the article text was extracted (pdftotext, or pages read as images) and read here.
  - **full text, fetch**: read through the page-fetch tool, which returns a model's extract of the page, not the
    raw text. Numbers from these are as the extract gave them; recheck against the PDF before building them into
    code.
  - **abstract**: only the abstract (PubMed, arXiv or publisher page) was read.
  - **search snippet**: only seen through a search engine's summary of the abstract. Weakest; used for
    orientation and marked where used.
  - **listing only**: the reference is named by another paper that was read; its content comes from that paper,
    which is named.
- No number is given that was not read. "Not found" means it was not in what could be read.
- Grades for claims: **(a)** well established, **(b)** a few studies, **(c)** a proposal.
- Search queries named only topics and the authors of the papers searched for.

## Short answer

1. **Every working machine turn-taker is a predictor of the partner's near future.** The cleanest is Voice
   Activity Projection (VAP): from the raw sound of both speakers it predicts, every frame, who will be speaking in
   the next 0–200, 200–600, 600–1200 and 1200–2000 ms. Turn shifts, holds and backchannels are then read off the
   prediction without being trained as labels (Ekstedt & Skantze 2022a). The large full-duplex models (dGSLM,
   Moshi, SyncLLM) do the same thing implicitly by modelling both speakers' streams. This has a direct local-rule
   reading: temporal-difference prediction of a sensory signal at several horizons, which has run online on a robot
   at 10 Hz with linear features (Modayil, White & Sutton 2014), and which is the same algebra as the dopamine
   prediction-error account (Schultz 1997).
2. **Humans predict turn ends from words first and prosody second, plan their answer early, and launch it on a
   late cue.** Gaps cluster at 0–200 ms in ten languages (Stivers 2009) although naming a picture takes about
   600 ms. Planning starts about half a second after the answer can be known, up to seconds before the question
   ends (Bögels 2015); late turn-final cues only trigger the launch (Barthel 2017). Children keep longer gaps for
   years: median 867 ms at 1;8 and 523 ms at 3;5 with caregivers (Casillas 2016), and 0.8–1.8 s with other
   preschoolers (as cited there). They follow observed conversation with anticipatory gaze by about 2–3 years.
3. **Contingent partners matter.** Learning of vocal form, phonetics and words happens with a contingent partner
   and not with a yoked or recorded one (Goldstein & Schwade 2008; Kuhl 2003; Roseberry 2014), and the number of
   adult–child conversational turns, not adult words, tracks later language (Romeo 2018; Gilkerson 2018). The reward
   side is shown in songbirds (dopamine released in the pupil's premotor nucleus by a live tutor and not by
   playback, Tanaka 2018) and in school-age children's ventral striatum (Warnell 2018); in infants it is a proposal.
4. **The learning rule for "when to answer" exists in biology and has been tried in machines.** Three-factor rules:
   a Hebbian eligibility trace lasting about 1 s (striatum) to 5–10 s (cortex), turned into a weight change by a
   later neuromodulatory signal (Gerstner 2018). A machine precedent: a spoken agent that learned, online and in
   5 minutes of self-play, how long to wait after each prosodic ending, with a cost for waiting and a larger cost for
   overlap (Jonsdottir, Thórisson & Nivel 2008).
5. **Recommended order:** (1) a local multi-horizon predictor of the partner's voice activity, learned from
   overheard two-party audio; (2) feed that prediction into the existing drive as hold and go signals;
   (3) three-factor learning of those weights from the partner's contingent reply; (4) a fast stop path on partner
   onset, gated by the predictor; (5) backchannels last, because children add them late. Each has a cheap
   measurement against a human number (section 6).

---

## 1. Machine models of turn-taking and full-duplex dialogue

### 1.1 Predictive turn-taking models

**Continuous LSTM model (Skantze 2017, abstract).** Trained on human–human dialogue to predict upcoming speech
activity in a future window; applied without further training to turn-shift prediction in pauses, where it did
better than human observers, and to whether an onset will be a short backchannel or a longer utterance. The VAP
paper describes this prior work as 50 ms bins over 3 s, predicted independently per speaker.

**Voice Activity Projection (Ekstedt & Skantze 2022a, full text, fetch).**
- Target: the future voice activity of both speakers over 2 s, in 4 bins per speaker of 200, 400, 600 and 800 ms
  (that is 0–200, 200–600, 600–1200, 1200–2000 ms), each bin "active" if more than half its frames are voiced;
  8 bits, predicted jointly as one of 256 classes.
- Input: raw mono mix of both speakers through a pretrained CPC encoder at 100 frames/s, plus each speaker's
  current voice activity and a 5-number history of the activity ratio over the last 60 s.
- Predictor: causal transformer, 4 layers, hidden size 256.
- Data: Switchboard, 2,205 training dialogues, 135 test; hours not stated.
- Events read off the projection with no event labels in training: shift/hold in mutual silence (weighted F1
  .899, majority baseline .843; F1 of the shift class alone .510), shift prediction 500 ms before a shift (.733,
  baseline .333), backchannel prediction (.723, baseline .333). Joint modelling of both speakers helped most on
  backchannels.

**What VAP listens to (Ekstedt & Skantze 2022b, full text).** Models trained on Switchboard plus Fisher Part 1
(8,288 dialogues; about 1,000 hours according to Skantze & Irfan 2025) at predictor rates of 20, 50 and 100 Hz,
then tested on perturbed audio:
- Low-pass filtering at 400 Hz, which keeps only pitch and intensity contours and removes phonetic and lexical
  content, hurt most, bringing shift/hold close to baseline. Phonetic content is the main cue.
- Flattening intensity was the second most harmful; flattening pitch the least harmful on long natural
  conversation. "Intensity is at least as important as pitch."
- On 9 short/long question pairs that share words up to a completion point ("are you a student / here at this
  university?"), made with 10 TTS voices, the model predicted a hold at the completion point of the long version
  and a shift in the short one; flattening pitch removed most of that distinction. Pitch matters where the words
  are ambiguous.
- Lowering the predictor rate from 100 to 20 Hz cost almost nothing.

**Text-only turn completion: TurnGPT (Ekstedt & Skantze 2020, full text, fetch).** GPT-2 base fine-tuned with a
speaker token at each turn start; the probability of the next speaker token is the turn-completion probability.
Balanced accuracy at turn ends on spoken dialogue (Switchboard, Map Task) 0.913 against 0.869 for an LSTM and
0.750 for a part-of-speech baseline. Removing all context before the current turn caused the largest drop; about
70% of attention falls on the current turn.

**Hand-built prosodic cues (older work).**
- Gravano & Hirschberg 2009 (full text), Columbia Games Corpus, 9 hours of task dialogue: seven cues precede
  turn switches more than holds: a final rise or fall instead of a plateau, faster speaking rate, lower intensity,
  lower pitch, longer inter-pausal unit, voice quality (more jitter, shimmer, noise), and textual completion. 98%
  of units without a boundary tone were followed by a hold; filled pauses ended 9.4% of units before holds and 1%
  before switches. The share of turn-taking attempts rose roughly linearly with the number of cues present (per
  speaker linear fits r² 0.82–0.97). The 2011 journal version adds six cues that precede backchannels (search
  snippet).
- Ward & Tsukahara 2000 (abstract): a region of low pitch late in an utterance cues backchannels in English and
  Japanese. The precise rule (a 110 ms low-pitch region) appears only in search snippets of earlier papers and was
  not read.

**Extensions of VAP (abstract or search snippet only).** A model trained on one of English, Mandarin and Japanese
predicts the others poorly; one model trained on all three does about as well as each monolingual one (Inoue
2024). VAP fine-tuned for frame-wise backchannel timing and type in Japanese (Inoue 2025). Adding facial action
units, head pose and gaze raised hold/shift accuracy in video calls from 79% to 84% (MM-VAP 2025, search
snippet). VAP was used to score TTS voices: commercial systems mostly produced the right cues but often ambiguous
ones, and systems produced strong turn-hold cues but weak turn-yield cues (Ekstedt 2023, abstract).

**VAP on a robot with people (Skantze & Irfan 2025, full text, fetch).** Furhat robot, 39 participants,
within-subject. The robot starts preparing an answer when TurnGPT exceeds 0.2, takes the turn when VAP's
probability that the user is done is above 0.5 both for 0–600 ms and for 600–2000 ms after at least 500 ms of
silence, and stops speaking when the user speaks and both fall below 0.4. Against a fixed ~1 s silence threshold:
median response time 1.5 s against 2.7 s, interruption rate 6.9% against 16.6%, felt interrupted less (median
rating 3 against 6), 27 of 39 preferred it. This is the plainest machine version of "plan early, launch on a
predicted go-signal, stop on a predicted floor claim".

### 1.2 Full-duplex spoken dialogue models

All of these model the partner's stream and their own at the same time; the turn decision is either a token in
the generated stream or a small classifier beside it. The 2026 survey by Lu et al. (full text, parts read) sorts
them by where the decision sits: an external module (VAD and end-of-turn classifier), a small predictor reading
the language model's hidden state, or the token stream itself.

| System | Mechanism for when to speak, yield, stop | Data | Turn-taking evaluation read here |
|---|---|---|---|
| dGSLM (Nguyen 2023, full text, fetch) | Two transformer towers, one per speaker, with cross-attention; textless (HuBERT units, 500 classes, 50 Hz); predicts next unit and its duration in both channels; turn-taking, overlap and laughter emerge | 2,000 h Fisher two-channel telephone speech | Per minute, best-rated variant (DLM-5) vs Fisher ground truth: IPUs 24.2 vs 21.6, pauses 5.4 vs 7.0, gaps 7.2 vs 7.5, overlaps 10.9 vs 6.5; a text cascade produces 0 overlaps. Naturalness MOS 3.70 (ground truth 4.23), meaningfulness 2.48 (4.21) |
| Moshi (Défossez 2024, full text, fetch) | Parallel token streams for itself and the user at 12.5 Hz (80 ms); "inner monologue" text tokens aligned before its own audio tokens; silence when the user talks emerges from the user stream, no VAD | ~7 M h audio pretraining; diarized post-training; 2,000 h Fisher for full duplex; >20 k h synthetic dialogues from LLM scripts asked for "some backchanneling" and "short turns", spoken by its own multi-stream TTS | Latency 160 ms theoretical, ~200 ms practice. Cumulated gap / overlap at temperature 0.8: 12.5 s / 1.2 s against ground truth 4.2 s / 3.3 s; at 1.0: 4.5 s / 4.1 s |
| SyncLLM (Veluri 2024, full text, fetch) | Llama3-8B with HuBERT tokens (25 Hz); time cut into 160–240 ms chunks, alternating its own chunk and the user's; to absorb network delay it first *predicts the user's next chunk* and replaces it with the real one when it arrives | 193 k h TTS dialogues from text, ~20 k h synthetic timing data without overlaps (which by design "cannot learn backchannels or overlaps"), ~1,927 h Fisher | Correlation of turn-taking event durations with ground truth 0.43 (dGSLM 0.33, resynthesis topline 0.79); meaningfulness MOS 3.74 (dGSLM 1.55), naturalness 3.90 (3.95); works to ~200 ms latency |
| LSLM, "listening while speaking" (Ma 2024, full text, fetch) | Speaking channel (token TTS) and listening channel (streaming SSL encoder) fused in the middle layers; an interrupt token (IRQ) ends its speech | 585 h LibriTTS; interruptions from Speech Commands words; MUSAN noise | IRQ placed 0.5 s after interruption onset in training; success = stop within 1 s; F1 98.0% (command word, clean), 95.5% (any word, clean), 85.2% (any word, noise) |
| Freeze-Omni (Wang 2024, full text, fetch) | Frozen text LLM; external VAD (Silero) starts chunked input (~160 ms); a classifier on the LLM's last layer outputs per chunk: keep listening / user turn over and interrupt / turn over, no interrupt | ~60 k multi-turn Q&A, questions synthesised by TTS | Statistical latency 745 ms mean; ~1.2 s in real use with network |
| Duplex models (Zhang 2024, abstract); OmniFlatten (Zhang 2024, abstract) | Time slices of query and response interleaved; or four streams flattened into one sequence with a silence token, trained half-duplex then full-duplex | not read | not read |
| MinMo (Chen 2025; described by Lu 2026, not opened) | One-layer transformer reading the LLM hidden state: when silent, "respond now" vs "keep waiting"; when speaking, barge-in vs backchannel | 4,000 h dialogue mix, real and simulated | ~600 ms theoretical, 800 ms practice (as reported by Lu 2026) |
| End-of-turn modules (Easy Turn, FastTurn 2026; described by Lu 2026) | Acoustic plus streaming-transcript classifier: complete / incomplete / backchannel / wait | Easy Turn releases a 1,145 h corpus | not read |

**Benchmarks.**
- Full-Duplex-Bench v1 (Lin 2025, full text): pause handling (does the model take over during a 0.4–1.0 s pause
  inside a turn; takeover rate, lower is better), backchannels (frequency and Jensen–Shannon divergence of their
  timing from 118 listeners' backchannel distribution, in 200 ms windows), smooth turn-taking (takeover rate and
  latency after turns with gaps under 0.4 s), user interruption (takeover rate, response quality, latency). Data:
  CANDOR (850 h two-channel), the In Conversation Corpus for backchannels, and GPT-4o dialogues spoken by ChatTTS
  for interruptions and pauses.

  | Model | Pause takeover (synthetic / CANDOR) | Backchannel takeover / per s / JSD | Turn takeover / latency | Interruption takeover / latency |
  |---|---|---|---|---|
  | dGSLM | 0.934 / 0.935 | 0.691 / 0.015 / 0.934 | 0.975 / 0.352 s | 0.917 / 2.531 s |
  | Moshi | 0.985 / 0.980 | 1.000 / 0.001 / 0.957 | 0.941 / 0.265 s | 1.000 / 0.257 s |
  | Freeze-Omni | 0.642 / 0.481 | 0.636 / 0.001 / 0.997 | 0.336 / 0.953 s | 0.867 / 1.409 s |
  | Gemini Live | 0.255 / 0.310 | 0.091 / 0.012 / 0.896 | 0.655 / 1.301 s | 0.891 / 1.183 s |

  Read plainly: the end-to-end models answer fast but cut into pauses almost every time and hardly backchannel;
  the model with an explicit turn-state module waits better but answers slowly. Later versions (described by Lu
  2026): v1.5 splits overlap into user interruption, user backchannel, talking to others and background speech and
  measures stop latency; v2 replaces the fixed test set with an automated examiner that converses with the model.
- Talking Turns (Arora 2025, full text, fetch, first part): a judge model trained on Switchboard predicts, every
  40 ms from 30 s of context, whether the next moment is continuation, backchannel, interruption, turn change or
  silence (ROC-AUC 92.0 in domain, 91.0 on Fisher). A user study (11 people, about 4 h with Moshi, 3.5 h with a
  cascade): Moshi's gaps take 11.8% of the time against 32.4% for the cascade, its overlap is "much lower than
  that seen in natural human dialogues"; the abstract's summary is that systems "can interrupt too aggressively and
  rarely backchannel".
- dGSLM, Moshi and SyncLLM compare the number and summed duration of IPUs, pauses, gaps and overlaps per minute
  with the corpus, plus human ratings of naturalness and meaningfulness.

**Learning turn-taking from interaction rather than corpora.**
- Jonsdottir, Thórisson & Nivel 2008 (full text). Two TTS agents talk; one learns. State: slope and level of its
  partner's pitch over the last 300 ms before a silence. Action: how long to wait before taking the turn, 10 ms
  doubling up to 2 s. Reward: minus the milliseconds waited, or −2000 if the wait led to overlap. Tabular one-step
  Q-learning, 10% exploration. The falling-low pitch state was learned in about 3 minutes; after 5 minutes
  overlaps fell below one per minute. Shortest successful gap 60 ms (humans in 8 recorded calls: 31 ms).
- Khouzaimi, Laroche & Lefèvre 2016 (search snippet): an incremental system's turn-taking policy learned by
  Fitted-Q from a user simulator, then tested live.
- Butko & Movellan 2010 (full text): a controller that chooses when to vocalise so as to maximise information about
  whether a partner is responsive produces "vocalise, then wait as if for an answer" without that being built in;
  its mean interval of 5.92 s matched the 5.83 s of a 10-month-old facing a contingent robot.
- 2026, abstracts only: reinforcement learning on top of Moshi-type models with separate rewards for turn
  initiation, backchannel and termination (DuplexPO), or for pause handling, turn-taking, backchannels and
  interruption (Multi-Faceted Interactivity Alignment). Two Moshi copies talking to each other synchronise their
  internal representations, and those states predict turn-taking ahead of time (arXiv 2605.20356).

**Spiking and neuromorphic.** One spiking model predicts turn-taking intention in a simulated surgical hand-over
task, from multimodal cues (Zhou & Wachs 2017, abstract; learning rule not stated there). The babbling model with
dopamine-modulated spike-timing plasticity is in RESEARCH_TURNS. Nothing was found that learns spoken turn-taking
with local rules. Grade (c) for the whole area.

### 1.3 What the machine work says, for this project

- Turn ends are predicted from the partner's sound (mostly phonetic and lexical content, then intensity and pitch)
  and from the voice-activity history of both speakers; a projection of future voice activity is enough to read
  shifts, holds and backchannels.
- Models trained only on synthetic, overlap-free dialogue do not learn overlaps or backchannels (SyncLLM stage 2 by
  design); the systems that answer fastest take over during pauses (Full-Duplex-Bench).
- TTS voices give weak turn-yield cues (Ekstedt 2023). A TTS partner teaches its own timing, not human timing.
- Data amounts: VAP thousands of dialogues (Switchboard and Fisher); dGSLM 2,000 h; full LLM-based systems
  hundreds of thousands of hours, mostly synthetic. The interaction-learning agent of 2008 needed minutes,
  because it learned one quantity per prosodic state.

---

## 2. Human mechanisms

### 2.1 The timing to be explained

- Ten languages, polar questions and their responses (Stivers 2009, full text, fetch): mean offset +208 ms,
  from +7 ms (Japanese) to +469 ms (Danish); median +100 ms; overall mode 0 ms, each language's mode between 0
  and +200 ms. Confirmations were 207 ms faster, non-answers 132 ms slower, a visible component (a nod) 87 ms
  faster, the questioner's gaze at the addressee 69 ms faster. Grade (a).
- Switchboard, 348 conversations, about 38 h (Levinson & Torreira 2015, full text, fetch): 30.1% of floor
  transfers are overlaps; overlaps between speakers have a modal duration of 96 ms, median 205 ms, 75% under
  374 ms. 77% of the time one speaker talks, 19.2% silence, 3.8% both. Mean IPU 1,680 ms, median 1,227 ms.
  Heldner & Edlund 2010 (as cited there): about 60% gaps and 40% overlaps; 51–55% of transitions within 200 ms,
  70–82% within 500 ms.
- Production is slower than the gap: about 600 ms to begin naming a picture, about 1,500 ms to plan a simple
  sentence (Indefrey & Levelt 2004; Griffin & Bock 2000; as cited by Levinson & Torreira 2015). So responders
  plan while still listening. Grade (a).
- A caution: segments in transcripts are not always turns; many are one or two words and replies often answer an
  earlier segment, so inter-segment gaps say less about planning than assumed (Corps, Knudsen & Meyer 2022,
  abstract). Grade (b).

### 2.2 How listeners predict the end

- **Words first.** Listeners pressing a button at the anticipated end of recorded turns did as well with pitch
  flattened, and much worse with words made unintelligible (de Ruiter, Mitterer & Enfield 2006, abstract;
  described the same way by Levinson & Torreira 2015 and Ekstedt & Skantze 2022b). Mean button press 168 ms from
  the end (as cited by Casillas & Frank 2013).
- **Prosody where words are ambiguous.** At points that are syntactically complete but not turn-final, listeners
  waited for an intonational phrase boundary; truncated stimuli without a boundary were answered about 400 ms after
  their end, with a boundary about 100 ms (Bögels & Torreira 2015, abstract; numbers as cited by Levinson &
  Torreira 2015). VAP behaves the same way (section 1.1). Grade (a) that both are used; (b) for their weights.
- **Early planning.** In a quiz with the answer available either about 2.4 s before the end of the question or
  only at its last word, answers came 640 ms against 950 ms after the question ended; EEG signatures of production
  planning began about 500 ms after the answer became retrievable (Bögels, Magyari & Levinson 2015, full text,
  fetch; 24 participants). Beta desynchronisation anticipating the turn end began as early as 1,250 ms before it
  (Magyari 2014, abstract).
- **Late launch on a go-signal.** An early lexical cue moved gaze to the target earlier and shortened gaps (90 ms
  longer without it); a late low boundary tone only shortened gaps (60 ms longer without it) and did not move gaze
  (Barthel, Meyer & Levinson 2017, full text, fetch; 35 participants; baseline gap 1,010 ms in this task). Planning
  and launching are separate. Grade (b).
- **Where in the brain.** Intracranial recordings in 8 patients: a planning network in caudal inferior frontal
  and caudal middle frontal cortex, separate from perception and production sites (20.3% of electrodes planning,
  15.3% production); answers with early vs late critical information came at 495 vs 782 ms (medians); in free
  conversation the same planning sites were active before the participant's own turn, and the network's cluster
  structure was nearly identical (5 of 200 electrodes changed cluster) (Castellucci 2022, full text). Grade (b).
- **Gaze and gesture.** Questioner gaze speeds answers (Stivers 2009). In face-to-face corpora, transitions seem
  inhibited when the speaker looks away or is mid-gesture at a possible completion (Kendrick, Holler & Levinson
  2023, search snippet; summaries disagree on the gaze part). Grade (b).

### 2.3 What children can do, by age

| Age | Ability | Source |
|---|---|---|
| 0–5 months | About a third of infant sounds overlap the mother's; replies 0.3–1 s after her offset | RESEARCH_TURNS |
| 2–5 months | Learns that its own sounds get answered | Elmlinger 2023 (abstract; RESEARCH_TURNS) |
| 6 months | Watching two adults talk, more gaze shifts between them, following the conversation, when they face each other than when back to back | Augusti 2010 (abstract) |
| 6–12 months | Gaze shifts between speakers mostly not anticipatory; predictive shifts develop gradually | Keitel 2013; Bakker 2011 (abstracts) |
| 10 months | With a robot that answers its sounds, 5 times more vocalisations than with a yoked robot; sounds followed by 5–7 s of silence "as if waiting" | Movellan & Watson, as described by Butko & Movellan 2010 (full text) |
| 1–2 years | Anticipatory gaze to the next speaker above chance in one study of 129 children aged 1–7 (Casillas & Frank 2013, full text); reliable only at 3 in another (Keitel 2013). Disagreement on the age of onset | |
| 2 years | Anticipatory gaze switches "by age two", improving to age six; more after questions; prosody alone does not raise them | Casillas & Frank 2017 (search snippet of abstract) |
| toddlers | Use both prosodic and lexico-syntactic cues; when the two conflict, weight words more, as adults do | Lammertink 2015 (abstract) |
| 3 years | Anticipate more with natural than flattened intonation; 1-year-olds show no such effect | Keitel & Daum 2015; Keitel 2013 (abstracts) |
| 1;8–3;5 | Median answer gap with caregivers 867 ms at 1;8, 523 ms at 3;5 (5 children; age trend not significant); children 625 ms against caregivers 371 ms overall; adult–adult American English median 0 ms. Simple answers fast early, complex answers slower | Casillas, Bobb & Clark 2016 (full text) |
| 3 and 5 years, with peers | Mean gaps 1.1–1.8 s at 3 years, 0.8–1.5 s at 5 years | Lieberman & Garvey 1977; Garvey & Berninger 1981, as cited by Casillas 2016 |
| 3–5 years | Shorter gaps when the question's ending is predictable, as in adults (106 children, 48 adults) | Lindsay, Gambi & Rabagliati 2019 (abstract) |
| 7.5–11.9 years | Backchannel frequency rises with age | Hess & Johnston 1988 (search snippet) |

Grades: children's gaps longer than adults' for years, (a). Anticipatory gaze from about 2–3 years, (a) for 3,
(b) for earlier. Late growth of backchannels, (b), one small classic study.

### 2.4 How infants and toddlers learn it from contingent partners

- **Contingency, not exposure, changes vocal form.** 9.5-month-olds whose mothers' speech was contingent on their
  babbling took over its phonological pattern; yoked infants did not (Goldstein & Schwade 2008, abstract). Speech-
  like sounds are answered more and an answered sound is followed by more speech-like sounds (Warlaumont 2014,
  13,836 h of recordings, abstract). Grade (a); see RESEARCH_TURNS for the earlier work.
- **Social gating of phonetic and word learning.** Nine-month-olds kept discriminating a Mandarin contrast after
  12 live sessions of 25 min (about 5 h; 65.7% against 56.7% for controls) and not after the same amount from video
  or audio (Kuhl 2003, full text, fetch). The proposal that the social brain gates speech learning
  (Kuhl 2007, abstract) is grade (c) as a mechanism. 24- to 30-month-olds learned new verbs from a live partner or
  a contingent video chat, not from yoked video (Roseberry 2014, abstract; 36 children). Grade (a) that contingency
  matters; which ingredient (timing, attention, joint reference) is (b).
- **Conversational turns predict language.** LENA counts a turn as an adult and a child utterance within 5 s of each
  other. At 4–6 years, turns (mean 181 in the peak hour) correlated with verbal score (r = .51) more than adult words
  (r = .36), and with left inferior frontal activation, which mediated 48% of the effect (Romeo 2018, full text,
  fetch; 36 children). Turns at 18–24 months explained 14–27% of variance in IQ and vocabulary 10 years later
  (Gilkerson 2018, abstract). Turns and vocabulary drive each other from 9 to 24 months (Donnelly & Kidd 2021,
  abstract). A randomised trial of parent coaching raised turns and language growth (Ferjan Ramírez 2020; Huber
  2023, abstracts). Correlation (a); causation (b), one trial line.
- **Timing is borrowed from the partner.** Infant reply latency tracks adult latency across studies, and infants
  pace their pauses to the mother's recent response latency (RESEARCH_TURNS: Nguyen 2022, Masataka 1993).
  Marmoset parents do not answer calls that interrupted them (Chow 2015). Grade (b).
- **The reward side.**
  - Songbirds: periaqueductal grey dopamine neurons in juvenile zebra finches respond to a live singing tutor;
    their dopamine release in the premotor nucleus HVC is needed for copying; playback from a speaker does not
    evoke it (Tanaka 2018, search snippet of abstract). Grade (b).
  - Children 8–12 years chatting in the scanner: ventral striatum responded more to a real peer than a computer,
    more to engaged ("me too") replies, more for social than non-social trials (Warnell 2018, search snippet).
    Adults: live face-to-face interaction engages ventral striatum among other regions (Redcay 2010, search
    snippet). Grade (b).
  - Dopamine neurons signal reward prediction errors (Schultz 1997, abstract). Grade (a).
  - That a contingent reply is a dopamine-like reward in human infants: not shown. Grade (c).

---

## 3. Biologically plausible learning for these abilities

### 3.1 Predicting the partner's voice: the biological reading of VAP

VAP is a supervised predictor whose teacher is the future itself: the target arrives 0.2–2 s later for free.
Three local ways to learn such a prediction:

- **Temporal-difference prediction of a sensory signal.** Each output unit predicts a discounted sum of a future
  signal, v ≈ Σ γᵏ r(t+k+1), and learns by Δw = α · δ · e, where e is an eligibility trace of its inputs and δ its
  own prediction error. Modayil, White & Sutton 2014 (full text, fetch) learned 2,160 such predictions of a robot's
  53 sensors at once, at four timescales (γ of 0, 0.8, 0.95, 0.9875 at 10 Hz, about 0.1, 0.5, 2 and 8 s), with linear
  TD(λ = 0.9) on 6,065 binary features (457 active), updated in 55 ms; most of the gain came within 30 minutes. Read
  with the taxonomy of Gerstner 2018, this is a three-factor rule with a neuron-specific third factor (my reading). The same
  algebra is the predictive-Hebbian account of dopamine (Montague 1996, abstract). Grade: TD in
  dopamine (a); TD for sensory prediction in cortex (c).
- **Dendritic prediction.** A synapse changes to make a dendritic potential predict somatic firing, which is driven
  by another input (Urbanczik 2014, abstract). With the soma driven by "partner voice now" and the dendrite
  by delayed input, the dendrite learns to predict partner voice. A related rule that matches dendrite to soma
  segments temporal sequences into chunks, unsupervised (Asabuki 2020, abstract): a candidate for turn
  units. Grade (c) for this use.
- **Recurrent learning with eligibility traces.** e-prop learns recurrent spiking networks online with local
  traces and a learning signal, approaching backpropagation through time (Bellec 2020, abstract). Predictive coding
  networks with local Hebbian rules approximate backpropagation (Whittington & Bogacz 2017, abstract). Grade (b) as
  machine results; (c) as brain mechanisms.

What the brain is known to do here: listeners' brains anticipate turn ends (Magyari 2014; Bögels 2015), a
planning network starts before one's own turn (Castellucci 2022), and children's gaze anticipates the next speaker
(section 2.3). That this prediction is learned by a TD-like rule is not shown. Grade (b) for the prediction, (c)
for the rule.

**Teaching signal without labels.** The target is whether the partner's voice is present. In overheard two-party
audio each speaker in turn plays "partner"; with a live partner the learner's own typed word makes no sound, so
everything heard is the partner (and the room). A voice-presence signal is needed as the target; for a learner
this is the same "another voice is heard" input that already drives the inhibition of the drive.

### 3.2 Learning when to answer from the partner's contingent reply

- **Rule.** Three-factor: pre and post activity set an eligibility trace; a later global signal (reward, surprise,
  novelty) converts it into a weight change (Frémaux 2016, abstract; Gerstner 2018, full text, fetch).
  Measured trace lengths, as reviewed by Gerstner 2018: striatum about 1 s with dopamine (Yagishita 2014: dopamine
  effective 0.3–2 s after input, abstract); layer 2/3 cortex, noradrenaline effective within 5 s but not 10 s for
  LTP, serotonin within 2.5 s for LTD (He 2015); hippocampus, dopamine within about 1 min; behavioural-timescale
  plasticity in CA1 about 2 s, driven by a plateau potential rather than a neuromodulator (Bittner 2017). Dopamine-
  modulated STDP solves the distal reward problem in simulation (Izhikevich 2007, abstract). Grade (a) that such
  traces exist; (b) for their exact windows.
- **Third factor for conversation.** The partner's reply arriving inside a window after the learner's word (1–3 s
  in caregiver studies, RESEARCH_TURNS), and no reply after the learner interrupted (Chow 2015 in marmosets).
  The eligible synapses are those active when the learner's word began: the state of the partner-voice predictor
  and the drive. Machine precedent with the same reward shape: Jonsdottir 2008 (section 1.2). Grade (b) in animals,
  (c) in human infants.
- **Alternative or complementary drive:** information gain about the partner's responsiveness (Butko & Movellan
  2010) produces waiting after one's own sound. Grade (c).

### 3.3 Learning to stop one's own turn

- Stopping speech uses the same right inferior frontal and pre-SMA network as stopping a hand, and stop-signal
  times correlate between the two (Xue, Aron & Poldrack 2008, abstract). Unexpected events recruit this network and
  suppress motor output globally (Wessel & Aron 2013, 2017, abstracts). Halting a word is sensitive to the sound of
  the stop signal, not its meaning (Slevc & Ferreira 2006, abstract). No verified speech stop-signal latency in ms
  was found. Grade (a) for the stopping network.
- In mice learning action sequences, striatal and nigral neurons come to signal the start and the end of each
  sequence, this activity emerges with learning, and disrupting it impairs sequence learning (Jin & Costa 2010;
  Jin, Tecuapetla & Costa 2014, abstracts). Grade (b), mice.
- In conversation, between-speaker overlaps are short (Switchboard median 205 ms, section 2.1). Overlap resolution
  is described qualitatively by Schegloff 2000 (listing only). Marmosets can cut off a call after a sound at
  periodic points (RESEARCH_TURNS, Pomberger 2018).
- Machine counterparts: LSLM's interrupt token, Freeze-Omni's state classifier, the VAP stop rule of Skantze & Irfan
  2025, and Full-Duplex-Bench v1.5's stop latency.

### 3.4 Backchannels

Humans place backchannels after low-pitch, lower-intensity stretches (Ward & Tsukahara 2000; Gravano & Hirschberg
2011) and children produce them more with age into middle childhood (Hess & Johnston 1988). A VAP-type predictor
already scores "a short burst from the listener soon" (backchannel prediction .723 against .333 baseline). A local
form would be the same projection plus a short act whose reward is that the partner keeps talking. Grade (c) as a
learned mechanism; children learn it late.

---

## 4. Mechanism by mechanism: biology and machine evidence

| Mechanism | Biology | Grade | Machine model that uses it |
|---|---|---|---|
| Predict the partner's turn end before it comes | Button-press, EEG, gaze in adults; gaze in children from ~2–3 y | (a) | VAP; Skantze 2017; TurnGPT (text); implicit in dGSLM, Moshi, SyncLLM (which predicts the user's next chunk) |
| Words weigh most, prosody disambiguates, intensity as much as pitch | de Ruiter 2006; Bögels & Torreira 2015; Gravano & Hirschberg | (a)/(b) | VAP perturbations (Ekstedt 2022b) show the same order |
| Plan early, launch on a late go-signal | Bögels 2015; Barthel 2017; Castellucci 2022 | (b) | Skantze & Irfan 2025 (TurnGPT starts preparation, VAP launches) |
| Inhibition by the heard voice, release after | Songbirds, marmosets, frogs (RESEARCH_TURNS) | (a) | Freeze-Omni waits for its state; end-to-end models handle it implicitly and take over in pauses |
| Learn the wait from contingent replies | Infants (Masataka; Elmlinger), marmosets (Chow 2015) | (b) | Jonsdottir 2008 (Q-learning on wait per prosodic state); Khouzaimi 2016; DuplexPO 2026 (not local) |
| Contingent partner needed for learning | Goldstein & Schwade 2008; Kuhl 2003; Roseberry 2014; Tanaka 2018 (birds) | (a) | Butko & Movellan 2010 (contingency detection) |
| Reward signal from social contingency | Songbird dopamine (Tanaka 2018); child ventral striatum (Warnell 2018) | (b); (c) in infants | none found in dialogue models |
| Eligibility traces bridging seconds | Yagishita 2014; He 2015; Bittner 2017 | (a) | e-prop (Bellec 2020); Izhikevich 2007 (simulation) |
| TD prediction of future signals with local updates | Dopamine prediction error (Schultz 1997) | (a) for reward; (c) for sensory signals | Nexting (Modayil 2014) |
| Stop own output on a floor claim | Fronto-basal-ganglia stopping network (Xue 2008; Wessel & Aron) | (a) | LSLM interrupt token; Freeze-Omni; Skantze & Irfan stop rule |
| Learned start/stop of sequences | Jin & Costa 2010, 2014 (mice) | (b) | none found |
| Backchannels | Prosodic cues (a); late development (b) | (b) | VAP zero-shot; Inoue 2025; MinMo predictor |

---

## 5. Data and partners for this learner

- **Overheard two-party audio** is what VAP, dGSLM and Moshi learned timing from. Candidates named in the papers
  read: Switchboard and Fisher (two-channel telephone; licensed), CANDOR (850 h, two-channel video calls), the In
  Conversation Corpus (human backchannel timing for 28 min of stimuli), Easy Turn (1,145 h with
  complete/incomplete/backchannel/wait labels). Licences were not checked and nothing was downloaded.
- **A language-model partner through TTS** is how Full-Duplex-Bench builds interruption tests and how Moshi and
  SyncLLM made most of their data. Its limits, from the papers: TTS gives weak turn-yield cues (Ekstedt 2023);
  dialogues synthesised without overlap teach no overlaps or backchannels (Veluri 2024); the partner's own gap is
  whatever the pipeline produces. So the partner's reply latency and its overlaps should be drawn from human
  distributions: caregivers with toddlers median 371 ms (Casillas 2016); mothers to infants about 1 s
  (RESEARCH_TURNS); adults mode 0–200 ms with about 30% of transitions overlapping (section 2.1).
- **Contingency as an experimental variable.** The studies that show learning compare a contingent partner with a
  yoked one replaying the same responses (Goldstein & Schwade 2008; Movellan & Watson; Roseberry 2014). The
  partner should be able to run in both modes, and like a marmoset parent, decline to answer a word typed while it
  was still speaking (Chow 2015). The design choice is the partner's behaviour, not a score of the learner's
  timing.

---

## 6. Recommendation: what to build first, and how to measure it

All of these keep the learner local: Hebbian or TD-like updates with traces and a global or neuron-specific third
factor. Measurements are observations read against human numbers, not targets to optimise.

### 1. A multi-horizon predictor of the partner's voice (biological VAP)

**Build.** A few output units, each predicting "another voice is present" at a horizon, learned by linear TD(λ)
on what the ear already computes (cochlea frames and the learner's sound units) plus a short history of who spoke.
At 100 frames/s, γ = 1 − 0.01/τ: τ = 0.2 s gives γ = 0.95, 0.6 s gives 0.983, 2 s gives 0.995 (horizons from VAP's
bins). Learned by overhearing two-party audio, each channel in turn as "partner". For typed dialogue the same units
can be fed by the letters (TurnGPT shows lexical completion alone carries most of it), but the spoken case comes
first because a TTS partner's turn ends are heard, not typed.

**Cheap test.** On held-out two-party audio, at each mutual silence after one speaker, read who the predictor
expects next (shift or hold) against the majority class; VAP reached weighted F1 .899 against .843 (shift class
.510). Second, the short/long pairs of Bögels & Torreira, made with the local TTS as Ekstedt 2022b did (9 pairs,
10 voices): at the shared completion point the "partner done" prediction should be higher for the short version.
Third, as in the children's gaze studies, does the prediction that the other speaker will start rise before the
current speaker stops, more after questions? Children do this from about 2–3 years. A check that costs nothing: do
64 cochlea bands carry intensity and pitch movement well enough (VAP found intensity at least as useful as pitch)?

**Wrong shortcut.** A silence timer; an energy-based end-of-turn rule; a pitch-fall rule written by hand.

### 2. The prediction feeds the drive as hold and go

**Build.** In the Choi drive (D′ = α|D| − A + noise; A′ = −bA + I), the heard voice I already inhibits. Add two
learned inputs: the predicted "partner continues" adds to the inhibition (hold), the predicted "partner about to
stop" adds to the drive (go-signal). The word to type is already chosen while listening (the mind trace), which is
the early-planning half; the drive crossing threshold is the launch. This is Barthel 2017's split, and what
Skantze & Irfan 2025 built with two models.

**Cheap test.** Gap from the partner's voice offset to the learner's first key, on questions spoken by the TTS
partner, as a distribution with its median and the share of onsets during the partner's voice. Against: children
with caregivers, median 867 ms at 1;8 and 523 ms at 3;5 (Casillas 2016); infants about 1 s (RESEARCH_TURNS);
adults mode 0–200 ms (Stivers 2009). The present typed voice waits a median of 17 s (docs/LIVE.md, decision 35),
so the first reading is mainly about the order of magnitude. An early learner that overlaps sometimes is faithful
(a third of infant sounds overlap, RESEARCH_TURNS).

**Wrong shortcut.** A fixed delay after detected offset; zero overlap by construction.

### 3. Three-factor learning from the partner's contingent reply

**Build.** When the learner starts a word, the synapses that were active (predictor units onto the drive, and the
drive's own gains) get an eligibility trace decaying over a few seconds (biology: about 1 s in striatum, 5–10 s in
cortex). A global signal arrives when the partner's voice begins inside a reply window after the word; nothing
arrives if the partner does not answer. The partner, not the learner's code, decides whether to answer: contingent,
yoked, or declining to answer a word typed into its speech.

**Cheap test.** Run the same number of exchanges with a contingent and a yoked partner. Read: the share of the
learner's onsets that fall inside the partner's voice (should fall with the contingent partner only), the drift of
its median gap toward the partner's own latency (Masataka 1993; Nguyen 2022 in RESEARCH_TURNS), and the still-face
burst when a responsive partner goes silent (RESEARCH_TURNS). Machine yardstick: the 2008 agent reached fewer than
one overlap a minute after 5 minutes. Biological yardstick: learning appears only with the contingent partner
(Goldstein & Schwade 2008; Roseberry 2014; Kuhl 2003).

**Wrong shortcut.** A reward computed from the learner's gap or overlap; that is scoring timing and optimising the
score.

### 4. A fast stop on the partner's onset, gated by the predictor

**Build.** Partner-voice onset suppresses the typing output globally and at once (the stopping network), unless the
predictor says the partner's voice will be short (a backchannel or noise). The gate's weight can learn by the rule
of mechanism 3: stopping when the partner went on to take the floor is followed by the partner's turn; not stopping
when it was a short "mm" lets the exchange go on.

**Cheap test.** Insert partner onsets while the learner types: time from onset to the last key, and the share of
short interjections the learner wrongly stops for. Against: human between-speaker overlaps, median 205 ms, 75% under
374 ms (Switchboard). Machine comparison: Full-Duplex-Bench v1.5 stop latency; LSLM stops within 1 s with recall 95.8% (any
word, clean).

**Wrong shortcut.** "Any sound stops the mouth", which is what barge-in by VAD does and why such systems yield to
backchannels.

### 5. Backchannels, later

**Build.** Only after 1–4. A short act during the partner's turn whose third factor is that the partner keeps
talking.

**Cheap test.** Backchannel rate and timing against the human listeners' distribution used by Full-Duplex-Bench
(Jensen–Shannon divergence over 200 ms windows). Children add backchannels into middle childhood (Hess & Johnston
1988), so a learner at a toddler's stage that does not backchannel is faithful; this is an observation, not a goal.

### What not to start with

- Reward from a timing score, a hand-written prosodic rule, or a VAD that mutes the output: all hand-wired.
- Training only on synthetic dialogues without overlaps: they teach neither overlaps nor backchannels.
- Full-duplex language models as the learner's core: they are backpropagation-trained and do not apply; they are
  useful as the partner and as measuring sticks.

---

## References

Marks: **full text**, **full text, fetch**, **abstract**, **search snippet**, **listing only** (see "How to read").

### Machine models, benchmarks and surveys

- Arora et al. (2025). Talking Turns: benchmarking audio foundation models on turn-taking dynamics. ICLR 2025. arXiv:2503.01174. Full text, fetch (first 100,000 characters).
- Butko NJ, Movellan JR (2010). Detecting contingencies: an infomax approach. Neural Networks 23:973–984. doi:10.1016/j.neunet.2010.09.001. Full text.
- Chen et al. (2025). MinMo. Listing only (described by Lu et al. 2026).
- Chen Y, Yu H (2025). From turn-taking to synchronous dialogue: a survey of full-duplex spoken language models. arXiv:2509.14515. Search snippet.
- Défossez et al. (2024). Moshi: a speech-text foundation model for real-time dialogue. arXiv:2410.00037. Full text, fetch.
- DuplexAct (2026). How interactive are frontier full-duplex spoken language models? arXiv:2610.17738. Abstract.
- DuplexPO (2026). Decoupling conversational dynamics in full-duplex spoken models through reinforcement learning. NeurIPS 2026 poster page. Abstract.
- Ekstedt E, Skantze G (2020). TurnGPT: a transformer-based language model for predicting turn-taking in spoken dialog. Findings of EMNLP 2020. arXiv:2010.10874. Full text, fetch.
- Ekstedt E, Skantze G (2022a). Voice Activity Projection: self-supervised learning of turn-taking events. Interspeech 2022:5190–5194. doi:10.21437/Interspeech.2022-10955. arXiv:2205.09812. Full text, fetch.
- Ekstedt E, Skantze G (2022b). How much does prosody help turn-taking? Investigations using voice activity projection models. SIGDIAL 2022. arXiv:2209.05161. Full text.
- Ekstedt E, Wang S, Székely É, Gustafson J, Skantze G (2023). Automatic evaluation of turn-taking cues in conversational speech synthesis. Interspeech 2023:5481–5485. Abstract.
- Gravano A, Hirschberg J (2009). Turn-yielding cues in task-oriented dialogue. SIGDIAL 2009, W09-3936. Full text.
- Gravano A, Hirschberg J (2011). Turn-taking cues in task-oriented dialogue. Computer Speech & Language 25(3):601–634. Search snippet.
- Inoue K, Jiang B, Ekstedt E, Kawahara T, Skantze G (2024). Multilingual turn-taking prediction using voice activity projection. LREC-COLING 2024:11873–11883. arXiv:2403.06487. Search snippet.
- Inoue K, et al. (2025). Yeah, Un, Oh: continuous and real-time backchannel prediction with fine-tuning of voice activity projection. NAACL 2025. arXiv:2410.15929. Search snippet.
- Jonsdottir GR, Thórisson KR, Nivel E (2008). Learning smooth, human-like turntaking in realtime dialogue. IVA 2008, LNCS. Full text.
- Khouzaimi H, Laroche R, Lefèvre F (2016). Reinforcement learning for turn-taking management in incremental spoken dialogue systems. IJCAI 2016. Search snippet.
- Lin G-T, Lian J, Li T, Wang Q, Anumanchipalli G, Liu AH, Lee H-y (2025). Full-Duplex-Bench: a benchmark to evaluate full-duplex spoken dialogue models on turn-taking capabilities. ASRU 2025. arXiv:2503.04721v3. Full text.
- Lu J, et al. (2026). A survey of full-duplex spoken dialogue systems: architectural hierarchy, interaction ontology, and decision state machine. arXiv:2606.19453. Full text (sections 1, 3, 4 and 8 read).
- Ma et al. (2024). Language model can listen while speaking (LSLM). arXiv:2408.02622. Full text, fetch.
- MM-VAP (2025). Visual cues enhance predictive turn-taking for two-party human interaction. arXiv:2505.21043. Search snippet.
- Multi-Faceted Interactivity Alignment in Full-Duplex Speech Models (2026). arXiv:2606.11167. Abstract.
- Nguyen et al. (2023). Generative spoken dialogue language modeling (dGSLM). TACL. arXiv:2203.16502. Full text, fetch.
- Skantze G (2017). Towards a general, continuous model of turn-taking in spoken dialogue using LSTM recurrent neural networks. SIGDIAL 2017:220–230. doi:10.18653/v1/W17-5527. Abstract.
- Skantze G (2021). Turn-taking in conversational systems and human-robot interaction: a review. Computer Speech & Language 67:101178. doi:10.1016/j.csl.2020.101178. Listing only.
- Skantze G, Irfan B (2025). Applying general turn-taking models to conversational human-robot interaction. arXiv:2501.08946. Full text, fetch.
- Synchronization and turn-taking in full-duplex speech dialogue models (2026). arXiv:2605.20356. Abstract.
- Veluri et al. (2024). Beyond turn-based interfaces: synchronous LLMs as full-duplex dialogue agents (SyncLLM). EMNLP 2024. arXiv:2409.15594. Full text, fetch.
- Wang et al. (2024). Freeze-Omni. arXiv:2411.00774. Full text, fetch.
- Ward N, Tsukahara W (2000). Prosodic features which cue back-channel responses in English and Japanese. Journal of Pragmatics 32:1177–1207. Abstract.
- Zhang et al. (2024). OmniFlatten. arXiv:2410.17799. Abstract.
- Zhang et al. (2024). Beyond the turn-based game: enabling real-time conversations with duplex models. arXiv:2406.15718. Abstract.
- Zhou T, Wachs JP (2017). Early turn-taking prediction with spiking neural networks for human robot collaboration. arXiv:1709.09276. Abstract.

### Human turn-taking: adults

- Barthel M, Meyer AS, Levinson SC (2017). Next speakers plan their turn early and speak after turn-final "go-signals". Front Psychol 8:393. PMC5387091. Full text, fetch.
- Bögels S, Magyari L, Levinson SC (2015). Neural signatures of response planning occur midway through an incoming question in conversation. Sci Rep 5:12881. PMC4525376. Full text, fetch.
- Bögels S, Torreira F (2015). Listeners use intonational phrase boundaries to project turn ends in spoken interaction. J Phonetics 52:46–57. doi:10.1016/j.wocn.2015.04.004. Search snippet (numbers via Levinson & Torreira 2015).
- Castellucci GA, Kovach CK, Howard MA, Greenlee JDW, Long MA (2022). A speech planning network for interactive language use. Nature 602(7895). doi:10.1038/s41586-021-04270-z. Full text.
- Corps RE, Knudsen B, Meyer AS (2022). Overrated gaps: inter-speaker gaps provide limited information about the timing of turns in conversation. Cognition 223:105037. Abstract.
- de Ruiter JP, Mitterer H, Enfield NJ (2006). Projecting the end of a speaker's turn: a cognitive cornerstone of conversation. Language 82(3):515–535. Search snippet (also described by Levinson & Torreira 2015 and Ekstedt & Skantze 2022b).
- Griffin ZM, Bock K (2000); Indefrey P, Levelt WJM (2004); Heldner M, Edlund J (2010). Listing only (numbers via Levinson & Torreira 2015).
- Kendrick KH, Holler J, Levinson SC (2023). Turn-taking in human face-to-face interaction is multimodal. Phil Trans R Soc B. doi:10.1098/rstb.2021.0473. Search snippet.
- Levinson SC (2016). Turn-taking in human communication: origins and implications for language processing. Trends Cogn Sci 20(1):6–14. doi:10.1016/j.tics.2015.10.010. Abstract.
- Levinson SC, Torreira F (2015). Timing in turn-taking and its implications for processing models of language. Front Psychol. PMC4464110. Full text, fetch (first 100,000 characters).
- Magyari L, Bastiaansen MCM, de Ruiter JP, Levinson SC (2014). Early anticipation lies behind the speed of response in conversation. J Cogn Neurosci 26(11):2530–2539. Abstract.
- Schegloff EA (2000). Overlapping talk and the organization of turn-taking for conversation. Language in Society 29(1):1–63. Listing only.
- Stivers T, et al. (2009). Universals and cultural variation in turn-taking in conversation. PNAS 106(26):10587–10592. PMC2705608. Full text, fetch.

### Human turn-taking: children and learning from partners

- Augusti EM, Melinder A, Gredebäck G (2010). Look who's talking: pre-verbal infants' perception of face-to-face and back-to-back social interactions. Front Psychol 1:161. Abstract.
- Bakker M, Kochukhova O, von Hofsten C (2011). Development of social perception: a conversation study of 6-, 12- and 36-month-old children. Infant Behav Dev 34(2):363–370. Abstract.
- Casillas M, Bobb SC, Clark EV (2016). Turn-taking, timing, and planning in early language acquisition. J Child Lang. doi:10.1017/S0305000915000689. Full text (pages 2, 11 and 15 read as images; the PDF's digits do not extract as text).
- Casillas M, Frank MC (2013). The development of predictive processes in children's discourse understanding. Proc CogSci 35. Full text.
- Casillas M, Frank MC (2017). The development of children's ability to track and predict turn structure in conversation. J Mem Lang 92:234–253. Search snippet.
- Donnelly S, Kidd E (2021). The longitudinal relationship between conversational turn-taking and vocabulary growth in early language development. Child Dev. Abstract.
- Elmlinger SL, et al. (2023). Learning how to learn from social feedback: the origins of early vocal development. Dev Sci 26(2). Abstract.
- Ferjan Ramírez N, et al. (2020). Parent coaching increases conversational turns and advances infant language development. PNAS 117(7):3484–3491. Abstract.
- Garvey C, Berninger G (1981); Lieberman A, Garvey C (1977). Listing only (numbers via Casillas, Bobb & Clark 2016).
- Gilkerson J, et al. (2018). Language experience in the second year of life and language outcomes in late childhood. Pediatrics 142(4):e20174276. Abstract.
- Goldstein MH, Schwade JA (2008). Social feedback to infants' babbling facilitates rapid phonological learning. Psychol Sci. Abstract.
- Hess LJ, Johnston JR (1988). Acquisition of back channel listener responses to adequate messages. Discourse Processes. Search snippet.
- Hirsh-Pasek K, et al. (2015). The contribution of early communication quality to low-income children's language success. Psychol Sci 26(7):1071–1083. Abstract.
- Huber E, et al. (2023). Parent coaching from 6 to 18 months improves child language outcomes through 30 months of age. Dev Sci 26(6):e13391. Abstract.
- Keitel A, Daum MM (2015). The use of intonation for turn anticipation in observed conversations without visual signals as source of information. Front Psychol 6:108. Abstract.
- Keitel A, Prinz W, Friederici AD, von Hofsten C, Daum MM (2013). Perception of conversations: the importance of semantics and intonation in children's development. J Exp Child Psychol 116(2):264–277. Abstract.
- Kuhl PK (2007). Is speech learning "gated" by the social brain? Dev Sci. Abstract.
- Kuhl PK, et al. (2003). Foreign-language experience in infancy: effects of short-term exposure and social interaction on phonetic learning. PNAS. PMC166444. Full text, fetch.
- Lammertink I, Casillas M, Benders T, Post B, Fikkert P (2015). Dutch and English toddlers' use of linguistic cues in predicting upcoming turn transitions. Front Psychol 6:495. Abstract.
- Lammertink I, Rowland C, Casillas M (2026). Who's next? Turn anticipation in Dutch preschoolers with and without developmental language disorder. J Speech Lang Hear Res 69(4):1728–1745. Abstract.
- Lindsay L, Gambi C, Rabagliati H (2019). Preschoolers optimize the timing of their conversational turns through flexible coordination of language comprehension and production. Psychol Sci 30(4):504–515. Abstract.
- Movellan JR, Watson JS (1987, 2002). Listing only (described by Butko & Movellan 2010).
- Redcay E, et al. (2010). Live face-to-face interaction during fMRI. NeuroImage. Search snippet.
- Romeo RR, et al. (2018). Beyond the 30-million-word gap: children's conversational exposure is associated with language-related brain function. Psychol Sci. PMC5945324. Full text, fetch.
- Roseberry S, et al. (2014). Skype me! Socially contingent interactions help toddlers learn language. Child Dev. PMC3962808. Abstract.
- Tanaka M, Sun F, Li Y, Mooney R (2018). A mesocortical dopamine circuit enables the cultural transmission of vocal behaviour. Nature 563:117–120. Search snippet.
- Thorgrímsson G, Fawcett C, Liszkowski U (2015). 1- and 2-year-olds' expectations about third-party communicative actions. Infant Behav Dev 39:53–66. Search snippet (not used for a claim; sources disagree on the age).
- Warlaumont AS, et al. (2014). A social feedback loop for speech development and its reduction in autism. Psychol Sci 25(7):1314–1324. Abstract.
- Warnell KR, Sadikova E, Redcay E (2018). Let's chat: developmental neural bases of social motivation during real-time peer interaction. Dev Sci. Search snippet.

### Learning rules and motor control

- Asabuki T, et al. (2020). Somatodendritic consistency check for temporal feature segmentation. Nat Commun. PMC7096495. Abstract.
- Bellec G, et al. (2020). A solution to the learning dilemma for recurrent networks of spiking neurons. Nat Commun. PMC7367848. Abstract.
- Bittner KC, et al. (2017). Behavioral time scale synaptic plasticity underlies CA1 place fields. Science. Abstract (windows via Gerstner 2018).
- Frémaux N, et al. (2016). Neuromodulated spike-timing-dependent plasticity, and theory of three-factor learning rules. Front Neural Circuits. PMC4717313. Abstract.
- Gerstner W, et al. (2018). Eligibility traces and plasticity on behavioral time scales: experimental support of neoHebbian three-factor learning rules. Front Neural Circuits. doi:10.3389/fncir.2018.00053. Full text, fetch (first 100,000 characters; equations not in the extract).
- He K, et al. (2015). Distinct eligibility traces for LTP and LTD in cortical synapses. Neuron. PMC4660261. Abstract (windows via Gerstner 2018).
- Izhikevich EM (2007). Solving the distal reward problem through linkage of STDP and dopamine signaling. Cereb Cortex. Abstract.
- Jin X, Costa RM (2010). Start/stop signals emerge in nigrostriatal circuits during sequence learning. Nature 466:457–462. Abstract.
- Jin X, Tecuapetla F, Costa RM (2014). Basal ganglia subcircuits distinctively encode the parsing and concatenation of action sequences. Nat Neurosci 17(3):423–430. Abstract.
- Modayil J, White A, Sutton RS (2014). Multi-timescale nexting in a reinforcement learning robot. Adaptive Behavior. doi:10.1177/1059712313511648. arXiv:1112.1133. Full text, fetch (arXiv version).
- Montague PR, et al. (1996). A framework for mesencephalic dopamine systems based on predictive Hebbian learning. J Neurosci. PMC6578666. Abstract.
- Schultz W, Dayan P, et al. (1997). A neural substrate of prediction and reward. Science. Abstract.
- Slevc LR, Ferreira VS (2006). Halting in single word production: a test of the perceptual loop theory of speech monitoring. J Mem Lang 54(4):515–540. Abstract.
- Urbanczik R, et al. (2014). Learning by the dendritic prediction of somatic spiking. Neuron. Abstract.
- Wessel JR, Aron AR (2013). Unexpected events induce motor slowing via a brain mechanism for action-stopping with global suppressive effects. J Neurosci 33(47):18481–18491. Abstract.
- Wessel JR, Aron AR (2017). On the globality of motor suppression: unexpected events and their influence on behavior and cognition. Neuron 93(2):259–280. Abstract.
- Whittington JCR, Bogacz R (2017). An approximation of the error backpropagation algorithm in a predictive coding network with local Hebbian synaptic plasticity. Neural Comput. PMC5467749. Abstract.
- Xue G, Aron AR, Poldrack RA (2008). Common neural substrates for inhibition of spoken and manual responses. Cereb Cortex 18(8):1923–1932. Abstract.
- Yagishita S, et al. (2014). A critical time window for dopamine actions on the structural plasticity of dendritic spines. Science. PMC4225776. Abstract.

### Leaned on from docs/RESEARCH_TURNS.md (not reopened here)

Choi, Takahashi & Ghazanfar 2015; Chow, Mitchell & Miller 2015; Grijseels, Fairbank & Miller 2024; Masataka 1993;
Nguyen et al. 2022; Hilbrink et al. 2015; Elmlinger et al. 2023; Pomberger et al. 2018; Warlaumont & Finnegan
2016. Their status marks are in that file.
