# The childhood's data: a child's days, not a syllabus (decision 37)

2026-11-30. Kris (docs/LIVE.md decision 37): *structure the training data by how a child is raised, not by what we want
kid-a live to do; the latter has to be a consequence of the former, since the training is organic.* This replaces the
syllabus of decisions 35 and 36 (single words, then captions, then dialogue), which was built backwards from the page.
The numbers come from docs/RESEARCH_CHILDHOOD_INPUT.md (section 8 is the synthesis; every number there is graded and
sourced); the partners from docs/RESEARCH_LLM_CAREGIVER.md; turn-taking from docs/RESEARCH_TURNS.md and
docs/RESEARCH_DIALOGUE_LEARNING.md. Rules: no dataset that needs a sign-up; non-commercial licences are fine; YouTube
with subtitles and podcasts are fine; synthetic voices for the partners are fine; everything stays on this machine.

## 1. The unit is a day, and a day is made of activities

A simulated day at a given age is generated from **activities** (play, meals, bath and dressing, outings, a book, songs,
screens, overheard adults, naps and the night), each with its own talk, its own voices and its own things in view. The
talk comes from the activity and from what the learner itself does; **nothing is scheduled as a lesson**, and no part of
the day is shaped by what the page should do. What it learns, and what it does on the page, are read afterwards.

### 1.1 The budget of a day, by age (RESEARCH_CHILDHOOD_INPUT.md 8.1–8.3)

| | 0–3 m | 3–6 m | 6–9 m | 9–12 m | 12–18 m | 18–24 m | 24–36 m |
|---|---|---|---|---|---|---|---|
| asleep / awake (h) | 14.5 / 9.5 | 13.5 / 10.5 | 13 / 11 | 12.7 / 11.3 | 12.6 / 11.4 | 12.6 / 11.4 | 12 / 12 |
| naps | 3–4 | 3 | 2 | 2 | 2 → 1 | 1 | 1 |
| adult speech heard | ~15,000 words (1.7–2.1 h) | 14,500 | 14,500 | 14,000 | 13,500 | 12,500 | 13,000 (1.4–1.8 h) |
| spoken **to** the child | 40–50% | 45–55% | 50–60% | 55–65% | 60–65% | 60–70% | 60–70% |
| overheard (adults to adults) | 50–60% | 45–55% | 40–50% | 35–45% | 35–40% | 30–40% | 30–40% |
| conversational turns | 270 | 300 | 320 | 340 | 400 | 440 | 530–550 |
| single-word utterances in talk to it | 7–15% | 7–15% | ~9% | ~9% | ~9% | falling | falling |
| questions | 30–40% | 25–35% | 25–35% | 30–40% | 33–50% | 30–50% | 30–40% |
| interjections, sound effects, routines | 25–35% | 25–30% | 20–30% | 15–25% | 12–15% | ~12% | ~10% |
| utterance length (words) | 3–4 | 3–4 | 3–4.5 | 3–4.5 | 3–4.5 | 3.5–5 | 4–5+ |
| faces in view | ~25% | ~20% | ~15% | ~8% | <8%, hands dominant | | |
| joint attention | none | none | ~2% | 2–4% | 4–11% | 11–27% | high |
| the named thing in view when a noun is said | | | ~50% | ~50% (transparent ~7%) | | 76%, large, held | |
| music | ~55 min | | | | 35–55 min | | |
| screens | none–little | 15–30 min | 30–40 | 30–45 | 40–50 | 45–60 | 1–2.5 h |
| books | minutes | ~10 min | ~13 | ~13 | 15–28 | 20–28 | ~30 |
| talk about absent things | none | none | none | rare | rare | some | growing |

Voices: one main voice gives 60–80% of the talk to the child (women 2–3 times men), one secondary adult, two to four
occasional voices a day. Speech-free stretches: 20–30% of the awake time, bursty. Activities (awake share, 6–12 m):
play ~48%, meals ~22%, outings ~12%, screens ~6%, bath and dressing ~3%, books ~2%. Naps come after the dense exchanges.

### 1.2 Compressed, honestly

A child hears about 1.7 hours of speech a day, ~14 million words by three years. The learner cannot live that on this
machine (the many-voice childhood lived 34 hours of speech in ~20 hours of computing). So the childhood is **sampled**:
each age band is lived as a number of whole simulated days, each day with the composition above, the long speech-free
stretches and the night shortened to markers (sleep is a time with no input, where consolidation can later act). The
first plan: 6, 6, 8, 8, 10, 10, 12 days for the seven bands (60 days, ~100 hours of speech, about 1/15 of a child's
three years). The share the learner gets of a child's input is written beside every result.

## 2. Where each part of a day comes from (RESEARCH_CHILDHOOD_INPUT.md 9.1)

| Part of the day | Source | Notes |
|---|---|---|
| **Talk to the child, contingent** (play, meals, bath; the part the evidence says is causal) | the local chat model as a primary caregiver and a secondary one (organic/parent.py's server), speaking through Kokoro voices (one fixed main voice for the whole life, one secondary), answering what the learner types within 1–2 s | its utterances shaped by real child-directed speech: the CHILDES transcripts inside the BabyLM corpus (Hugging Face, ungated; CC BY-NC-SA at source) used as examples and as the statistics it is held to (length, single words ~9%, questions, frames, variation sets); slower speech (infant-directed rate); the things it talks about are the ones in view |
| what is in view during play and meals | COCO photographs chosen by activity (food at meals, toys, animals, balls and people at play; bathrooms; streets and parks on outings) and, for held objects, Toybox and CORe50 video (CC BY 4.0; objects held in hands) | a few objects dominate a day (the power law of household views); a named thing in view about half the time, held and large only sometimes |
| **Overheard adults** | podcasts with two or three hosts (public feeds), YouTube conversations, the Santa Barbara Corpus (CC BY-ND, open), AMI meetings (CC BY 4.0) | the learner hears the mix as a child in the room does; no letters for overheard talk (nobody types for it) |
| occasional voices, other people describing things | SpokenCOCO captions (on the machine; 1,165 raising voices), LibriSpeech (CC BY 4.0) | |
| **A book** | Global Storybooks (CC BY 4.0; an illustrated page and its read audio), African Storybook, YouTube read-alouds; later Localized Narratives (a description with the pointing trace) | the page in view while it is read; at 12+ months the caregiver adds a question or a name about the page |
| **Songs** | the Hilton et al. 2022 corpus (Zenodo, CC BY-NC-SA; infant-directed song and speech from 21 societies), YouTube nursery rhymes with subtitles, RAVDESS songs | ~55 minutes a day of music, much of it repeated |
| **Screens** | YouTube toddler programmes with subtitles (stage-1 videos are of this kind) | non-contingent, as for real children; ~6% of awake time, more after two |
| faces talking (dominant at 0–6 months) | RAVDESS, CREMA-D, GRID (open), YouTube presenters to camera | acted adults; there is no open face-to-face infant-directed video |
| household sounds | ESC-50, FSD50K | crying baby, doors, water, vacuum |
| isolated words | the caregivers' own single-word utterances (~9%); Speech Commands and the words cut from SpokenCOCO as occasional voices only, never as a list | |

**Letters.** A child hears no letters. The learner's voice is typed (decision 35), so its word forms are learned from
letters typed while words are said (organic/word_forms.py). The stand-in: the caregivers' talk to it comes with its
letters, as subtitles would (the screens' own subtitles likewise); overheard talk, songs and books do not. This is the
one part of the day that is not a child's, kept because the typed voice needs it, and written beside every result.

**Gaps with no open source** (RESEARCH_CHILDHOOD_INPUT.md 9.2): real all-day home audio; real infant-directed speech
in quantity; a human's contingent answer to the learner (only the chat model gives it); an infant's view of faces up
close and of held objects at the moment of naming; other children's voices. Each is named where it shapes a result.

## 3. How a childhood is read: as a child is

Never fed back into the days (RESEARCH_CHILDHOOD_INPUT.md 8.6):
- **Comprehension the way infants are tested**: two pictures, one spoken word, where its eye goes (looking while
  listening; Peekbank's 44 datasets give children's curves by age; Bergelson & Swingley: common nouns understood at
  6–9 months). The learner has an eye that looks: this exam needs no typing.
- **Vocabulary against children's norms**: which words it understands and which it types fittingly, against Wordbank's
  CDI curves at the same simulated age (Wordbank data is open; the CDI forms themselves are not republished).
- **Turn-taking against children's numbers**: gaps after the caregiver stops (children 0.9 s at 20 months, 0.5 s at
  3.5 years), overlaps, answers per minute.
- **The page's own exams** (Kris's voice, single words, his face) as observations, the same as before.

## 4. What this changes

- The queued full-cut-set childhood (out/tmp/childhood_full.sh) is replaced by this one; the many-voice childhood
  running now finishes as the old design's last reading.
- The data to fetch (each with a disk floor, converted to cochlea frames as it arrives, the raw deleted): BabyLM's
  CHILDES text; Global Storybooks; the Hilton corpus; podcasts (two- and three-host shows) and YouTube conversations
  and toddler programmes; Toybox; Santa Barbara; AMI (a part); ESC-50.
- To build: experiments/world/day.py (a day from activities, by age), experiments/childhood.py (a life of days on the
  clock: sound, frames, letters with talk to it, partner turns, sleep markers), the partner's child-directed constraints,
  the looking-while-listening exam.
- Turn-taking mechanisms (docs/DIALOGUE_PLAN.md) are built inside this childhood: the partner predictor learns from the
  overheard adults and the caregivers; the drive's learning from the caregiver's contingent replies.

## 5. Built

- **experiments/world/day.py** (2026-11-30 15:20): one day's plan for an age band from the table of 1.1 (the middle
  of each range): awake blocks of play, meals, outings, bath, a book, screens and adults talking nearby, with naps after
  the densest blocks and a night of ten hours; each block's words to the child and overheard, utterances, turns, quiet
  share, songs and what is in view. A 12-18-month day, seed 0: 11.4 hours awake in 33 blocks, two naps, 8,438 words to
  the child and 5,063 overheard, 397 turns (the table: 13,500 words, 60-65% to the child, 400 turns). Not yet: the
  screen's speech is counted with the talk to the child (it should be the programme's own, non-contingent); the living
  of a plan (experiments/childhood.py) is next.
- **experiments/world/cds_synth.py** (2026-11-30 18:36; running as `organic-cds-synth`, overnight): the talk to the child
  about pictures, as the childhood will have it, prepared ahead because the synthetic voice runs at about 0.7 times the
  clock on the processor. For 8,000 COCO photographs (none of the exams' 3,000), the local chat model as the main
  caregiver says an episode of three turns (a naming or a question while the child is quiet, an answer to a noun of the
  picture "said" by the child, one more); voices: af_heart 70%, am_adam 20%, others 10%; rate 0.9; heard through the
  page's ear front → ~/datasets/cds_synth/ (cochlea frames and index). The first 50 pictures named things that were not
  there about one turn in five ("is that a horse?" beside a bear): restarted with the picture's own words listed as the
  only things it may name; after that, mostly single names and short recasts of things in view ("bear", "a big bear.",
  "a clock!", "a sandwich!"). This is the material the binding result of docs/SCALE.md (18:33) says is needed.
