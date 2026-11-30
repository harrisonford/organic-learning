# Raising it in conversation: the plan (decision 36)

2026-11-30, from three surveys: docs/RESEARCH_DIALOGUE_DATA.md (what dialogue exists, licences, how much),
docs/RESEARCH_DIALOGUE_LEARNING.md (how turn-taking is learned, by machines and by children), and
docs/RESEARCH_LLM_CAREGIVER.md (language models as caregivers, the local stack). They build on docs/RESEARCH_TURNS.md
(the biology of vocal turns in infants, marmosets and songbirds). Kris's ask (LIVE.md decision 36): dialogue at scale,
live partners that raise it, training like use, everything measured.

## What the research says, in four sentences

1. **Every machine turn-taker that works predicts the partner's next second or two** (Voice Activity Projection
   predicts who will be speaking over the next 0–2 s and reads turn ends, holds and backchannels off it, with no
   labels; dGSLM, Moshi and SyncLLM do the same implicitly), and people do too: the usual gap is 0–200 ms, so the answer
   is planned before the other stops (Stivers 2009; Levinson 2016). Children are slow for years (median gap 867 ms at
   1;8, 523 ms at 3;5, with caregivers).
2. **Infants learn conversation from partners who answer them, not from recordings** (Goldstein & Schwade 2008; live
   tutor against playback in songbirds, where dopamine marks the live tutor), and conversational turns predict later
   language better than words heard (Romeo 2018; Gilkerson 2018). A toddler hears about 12,300 adult words and 270–550
   turns a day.
3. **"A lot" of dialogue is about 2,000 hours of real two-person talk** for the full-duplex models (Fisher), plus far
   more pretraining; about 8,500 h of real two-person dialogue can be obtained today, most of it on request or under
   non-commercial licences.
4. **Small chat models do not talk like caregivers** (replies twice as long, less tied to the scene), teachers help
   mostly the skill they give feedback on, and synthetic voices mark turn ends weakly: they can raise it only beside
   real conversation, never instead of it.

## Principles

- The learner stays local-rule only. Language models, text-to-speech, voice-activity detectors and diarizers are the
  world's side (as a parent and a room are): they never hand the learner a transcript, a label or a score.
- Real conversation is in the mix at every stage, from the start (infants have ~270 turns a day at two months).
- Each mechanism is biology's, with a machine model that shows it can work, and is measured against children's and
  adults' numbers. The numbers are observations, never the learning signal.
- The control for anything a partner does is the same partner **yoked** (its talk replayed whatever the learner does):
  if the learner improves with both, it was more speech, not conversation.

## The mechanisms, in the order to build them

| # | What | Biology | A machine model that does it | Cheap test, against |
|---|---|---|---|---|
| 1 | **Predict the partner's voice** at 0.2, 0.6 and 2 s ahead, by a local TD rule, from overheard two-person audio | predicting the end of a turn from words and prosody (Levinson 2016; Bögels); children's anticipatory looks to the next speaker from ~2–3 years | Voice Activity Projection (Ekstedt & Skantze 2022), self-supervised | at each silence, who speaks next (shift or hold) against the majority: VAP weighted F1 .899 vs .843 |
| 2 | **The prediction feeds the drive to call**: "partner goes on" adds to its inhibition (hold), "partner about to stop" adds to the drive (go); the word is chosen while listening, the drive launches it | early planning, late launch (Barthel 2017; Levinson 2016) | the two-model split of Skantze & Irfan 2025 | the gap from the partner's last sound to the first key: children 0.5–0.9 s; ours now 7–14 s after a word |
| 3 | **Learn when to answer from the partner's reply**: an eligibility trace of a few seconds on what led to typing, a third factor when the partner answers inside a window, none when it does not | contingent replies shape infant vocalising (Goldstein & Schwade 2008); the live-tutor dopamine signal in songbirds | turn-taking agents trained by reward from the partner (the 2008 agent: under one overlap a minute after 5 minutes) | contingent against yoked partner: overlaps fall and the gap drifts towards the partner's own only with the contingent one |
| 4 | **Stop fast when the partner starts**, unless the predictor says it is a short "mm" | the stopping network (right inferior frontal cortex, subthalamic nucleus) | "listening while speaking" models; Full-Duplex-Bench stop latency | onset to last key against human overlaps: median 205 ms |
| 5 | Backchannels, last | children add them into middle childhood | Full-Duplex-Bench backchannel timing | an observation, not a goal |

Not to do: a silence timer, an energy or pitch-fall rule written by hand, a voice detector that mutes the output, a
reward computed from the learner's own gap: each is a hand-wired answer to what should be learned. Full-duplex models
(Moshi, dGSLM) are backpropagation-trained: partners and yardsticks here, never the learner's core.

The word side goes with them: more than one word a turn needs the typing to continue while the drive holds and stop by
mechanism 4; finding a known word inside a sentence is the open problem of VISION.md 07:13 (the forms' links), measured
on every stage.

## The data, by stage

Two-person audio runs through every stage; the curriculum's hours follow the infant numbers (survey 1, section 6.2):

| Stage | What | Hours | Source |
|---|---|---|---|
| single words (now) | caregiver–child conversation beside the words | ~100 | CHILDES Brent (9–15 months) and Providence |
| phrases | caregiver–child and household talk | 300–550 | CHILDES, live partner sessions |
| sentences | with the captions | 300–800 | CHILDES, podcasts, partners |
| dialogue | adult two-person talk | 1,000–3,000 | Open Yap 1K, CANDOR, Seamless Interaction, podcasts, Creative Commons video |

Stored as cochlea frames as each file arrives (46 MB an hour), the raw deleted, with a disk floor (237 GB free now).
On the world's side, voice activity and diarization (pyannote community-1, CC-BY-4.0) say who spoke when, for the
predictor's teaching of "the other voice" and for measuring; the learner hears the mix, as a child does.

## The partners

- The parent that runs (Llama 3.2 3B on the GPU), A/B against a 2B model that can see the picture; rotate families.
- Voices on the CPU: Kokoro-82M (Apache-2.0, ~28 English voices) for the household, Piper's LibriTTS-R (904 speakers,
  research use) for strangers; held-out voices for exams only.
- Three personas: a primary caregiver (~60% of the talk, one voice for the whole life), 3–6 household voices, a
  stranger each session (Bulgarelli 2021: the top talker gives ~64% of words).
- Sessions of about 5 minutes on the brain's clock through the page's own entry points (organic/live.py), a picture
  in view; the partner reads what it types and answers (recasts and expansions first), its reply delays drawn from
  human distributions; the yoked replay as the control; the partner's own talk measured (length, one-word share,
  recasts) so the world stays honest.

## Order of work

1. **Now, needing no one's sign-up**: the partner loop with the local parent and Kokoro (pip in the project's
   environment), a 2-minute smoke on the level-20,000 brain, everything logged; the learner's present timing measured
   in it (it will be slow: 7–14 s). Podcasts by their public feeds as the first real two-person audio, only after Kris
   says yes (below).
2. Mechanism 1 (the partner predictor) on the first two-person audio, its shift/hold test.
3. Mechanisms 2 and 3 with the partner, contingent against yoked, three seeds.
4. Dialogue in the full-cut-set childhood's curriculum, every stage.

## For Kris to decide

1. **Sign-ups only he can make** (each a few minutes; nothing is done in his name): TalkBank registration (CHILDES
   audio), the Open Yap 1K request (a data-use agreement), CANDOR's licence. Seamless Interaction is on Hugging Face.
2. **Non-commercial licences**: CHILDES ("cannot be included in models" of a company), Seamless Interaction, some
   diarization weights. A brain raised on them is a non-commercial artefact. Use them, or keep the brain clear of them?
3. **YouTube**: its Terms forbid downloading without permission (this applies to the stage-1 videos already fetched).
   The published datasets keep to Creative Commons videos or to podcasts' public feeds. Which way from now on?
4. **Synthetic voices as the partners' voices** (world side, not its mouth): yes, with real conversation always in
   the mix?

## The partner's talk measured (2026-11-30 16:55; experiments/partner_prompt_lab.py)

World side only. On 30 pictures, three cases (the child's word in the picture, not in it, nothing), against the
youngest part of AO-CHILDES (3.4 words an utterance, about a quarter single words and a quarter questions by sentence):

| instructions | words a turn | single | questions | child's word taken up when in the picture |
|---|---|---|---|---|
| 09:53 (the first session's) | 2.7 | 0.28 | 0.00 | 0.52 |
| twelve real examples in the instructions | 3.2 | 0.05 | 0.91 | 0.05 (it copied the examples' questions) |
| the child's word as the message answered, four real examples (new2) | 3.1 | 0.01 | 0.16 | 0.81 |
| the same without literal phrases to copy (new3, now in partner_session.py) | 2.7 | 0.14 | 0.10 | **0.86** |

Faults that remain with the 3B model: it takes up the child's word also when it is not in the picture (a false recast),
and asks too few questions. A larger partner model is the obvious next step when the GPU allows.
