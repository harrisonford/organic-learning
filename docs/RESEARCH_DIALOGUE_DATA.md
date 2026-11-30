# Spoken dialogue for the learner: what exists, how to get more from YouTube, and how much is "a lot"

Literature and data survey, 2026-11-30. The question behind it: the learner has heard about 45,000 single spoken words and is starting on about 20,000 spoken captions. It should now hear spoken conversation in comparable or larger amounts, so it can learn when a partner's turn ends, when to answer, when to stop, backchannels and overlaps. Which dialogue recordings exist, what may be used, how could YouTube add more, and how much conversation does a real child hear?

## How to read this report

- Nothing was downloaded. Only web pages, catalogue entries, dataset cards, repository READMEs and papers were read.
- Every reference at the end is marked:
  - **full text**: the article body was read (some only in part; the part is named).
  - **abstract**: only the abstract or arXiv landing page.
  - **landing page**: a dataset card, catalogue entry, repository README or licence document.
  - **listed only**: seen only in search-result summaries, not opened. Numbers from these are marked "(listed only)" where they appear and are never used to size anything.
- Pages were read through a fetch tool that returns extracts, not raw text. Licence quotes below are as that tool returned them. **Before relying on a licence, read the linked page yourself.** A number that was not in what could be read is written "not stated" or "not found".
- Grades: **(a)** well established, **(b)** a few studies, **(c)** a proposal or my own calculation.
- Calculations of mine are marked (c) and show their inputs.

## Short answer

1. **Real two-person recorded dialogue that can be obtained today adds up to roughly 8,500 hours** (Fisher 1,960; Seamless Interaction 4,000+; Open Yap 1K 1,000; CANDOR 850; otoSpeech 280; Switchboard 260; AMI and ICSI 170; CallHome 56). In 2024 the SyncLLM authors put "all major spoken dialogue datasets" at about 3k hours; three large releases since then roughly tripled that. (c, sum of the table below)
2. **Best first source: Open Yap 1K.** 1,000 hours of friends and family talking freely, one microphone track per speaker, word timings, free, and a data-use agreement that allows research and commercial training but forbids passing the audio on (landing page). Next: CHILDES caregiver-child audio (Brent, Providence, Thomas, about 800 hours together, non-commercial), CANDOR (850 hours of strangers on video calls, with faces), and a subset of Seamless Interaction (face-to-face, non-commercial). Fisher is the field's standard but costs an LDC fee, is research-only and is 8 kHz telephone audio.
3. **Read and acted dialogue sets (MultiDialog, DailyTalk) are no good for timing.** In MultiDialog the actors pressed a button to move to the next line (full text). DailyTalk is read from text dialogues by two speakers (full text).
4. **"Large" for full-duplex models means about 2,000 hours of real two-channel dialogue, almost always Fisher,** on top of very large pretraining (Moshi: 7 million hours of audio) and synthetic dialogue (SyncLLM: about 212k hours). dGSLM learned turn-taking from Fisher's 2,000 hours alone, with no text. (a for the Fisher fine-tuning pattern; full text for Moshi, SyncLLM and J-Moshi)
5. **A toddler hears about 12,000 adult words a day and has 300 to 550 conversational turns a day** (LENA counts over 12 hours, Gilkerson 2017). That is roughly 1.5 hours of dense conversation a day, about 550 hours a year, and about 100,000 to 200,000 turns a year. (Counts: b. Hours: c.)
6. **Turns predict later language better than words heard.** Turns at 18 to 24 months explained 14 to 27% of the variance in IQ and vocabulary ten years later after SES control, adult words much less (Gilkerson 2018). At 4 to 6 years only turns added unique variance to verbal scores (Romeo 2018). Child-directed speech predicted vocabulary at 24 months and overheard speech did not (Weisleder and Fernald 2013). In a randomized trial, coaching parents raised turns, and the coached infants had larger vocabularies at 18 months (Ferjan Ramírez 2020). Grade (b): mostly correlational, one RCT, and LENA's turn counts are the least accurate of its measures.
7. **YouTube can add thousands of hours, but with legal risk.** YouTube's Terms forbid downloading except "as expressly authorized by the Service" or with written permission. YODAS kept only Creative Commons videos. Podcast-style two-person talk is the most plentiful conversation there, but it has long turns and few backchannels. Parent-child home videos should not be mined (c). The open pipeline: Silero VAD (MIT), pyannote community-1 diarization (CC BY 4.0, gated), a two-speaker filter, and optionally a separator to get one track per speaker (DialogueSidon weights are CC BY-NC 4.0).
8. **Curriculum:** real infants hear turn-taking from two months on (Gilkerson 2017: 271 turns a day at 2 months). So two-party audio should run through every stage, not only come at the end. A suggested budget: about 100 h of caregiver-child audio alongside single words; 300 to 550 h at the phrase stage; 300 to 800 h with the captions; then 1,000 to 3,000 h of adult two-person dialogue. That is about one child-year of adult speech per stage, and at the end Fisher scale. (c)

---

## 1. Existing spoken-dialogue corpora

### 1.1 Facts

"2-ch" means each speaker has their own channel or file (who-spoke-when comes from the microphone, not from a recogniser). "Mixed" means one recording of everyone.

| Corpus | Hours | Conversations / speakers | Channels | Video | Transcripts, timing | Kind of talk |
|---|---|---|---|---|---|---|
| **Fisher English** Parts 1+2 (LDC2004S13, LDC2005S13) | 984 + 975 = about 1,960 | 11,699 calls of up to 10 min; LDC lists 6,813 female and 5,104 male for the whole collection | 2-ch, 8 kHz mu-law | no | sold separately (LDC2004T19, LDC2005T19) with "speaker turns and timestamps"; word level not stated | telephone, randomly paired strangers (Moshi paper) |
| **Switchboard-1 R2** (LDC97S62) | about 260 | about 2,400 calls; 543 speakers | 2-ch, 8 kHz | no | revised transcripts; "corrected word alignments are available at ISIP" | telephone, strangers |
| **CallHome American English** (LDC97S42) | about 56 | 120 calls of up to 30 min | 2-ch, 8 kHz | no | LDC97T14 (separate); TalkBank/CABank copy timestamped by turn | telephone, mostly family and close friends |
| **CANDOR** v1.1 | 850+ (paper), about 860 (v1.1 blog) | 1,656 conversations; 1,456 unique participants (paper) | per-speaker layout **not stated** in what was read | yes | re-transcribed with AWS Transcribe, confidence per word; word timings not confirmed; the paper's turn analyses use 10-ms speech-presence series | video calls between strangers, mean 31.3 min |
| **Open Yap 1K** | 1,000 | 1,602 conversations; 239 speakers | 2-ch: one mono track per speaker, 48 kHz 16-bit | no | per-speaker `words[]` with start and end | friends or family invited by the participant, no topic assigned, recorded remotely in an app that "works like a phone call", paid and consented |
| **otoSpeech full-duplex 280h** | about 280 raw (141 h cleaned version, listed only) | not stated | 2-ch stereo FLAC, 48 kHz, channel 0 = speaker A | no | not mentioned | two-party, topic prompts as guidance, not scripts |
| **Seamless Interaction** (Meta 2025) | 4,000+ | 4,000+ participants | per-participant denoised WAV, 48 kHz | yes, 1080p per participant | "Time-aligned speech transcription"; word level not stated | in person; "Naturalistic" (prompted, ordinary people) and "Improvised" (at least one professional actor) |
| **AMI** | 100 | meetings; count not stated on the page read | close-talking and far-field microphones | yes, individual and room cameras | orthographic; word timings not stated on the page read | design-team meetings, several people |
| **ICSI** | about 70 | not stated on the page read | close-talking, separate SPH files or one mixed WAV | no | orthographic, dialogue acts | research-group meetings |
| **Santa Barbara Corpus (SBCSAE)** | not stated (60 recordings; OpenSLR calls them about 20 min each, listed only) | about 249,000 words | mixed | no | timestamps per intonation unit | mostly face-to-face conversation, plus phone calls, card games, work talk, lectures, sermons |
| **Buckeye** | not stated on the home page (about 1 h per speaker, listed only) | 40 speakers | mixed (interview) | no | time-aligned word and phone labels | sociolinguistic interviews; interviewer channel not described |
| **MultiDialog** | 339.71 | 8,733 dialogues; 12 actors in 6 pairs | one WAV per utterance | yes (separate download) | per-utterance transcript | **acted from TopicalChat scripts; actors pressed a button to go to the next line** |
| **DailyTalk** | about 21.7 (78,026 s; the text says 20 h) | 2,541 dialogues; 2 speakers (1 male, 1 female) | not stated | no | yes | **read from DailyDialog** for TTS |
| **SpokenWOZ** | 249 | 5.7k dialogues | not read | no | yes | human-to-human, task-oriented |
| **ECOLANG adult-adult part** | not stated (about 20 h by adding up the table means: rough, unverified) | 31 dyads | lapel audio not released; audio from camera | yes | utterance-level, plus gesture and gaze | familiar adults, lab |
| **Spotify Podcast Dataset** | nearly 60,000 h, about 100k episodes (listed only) | | mixed | no | ASR | "no longer being maintained, and Spotify is no longer granting access to new users" (SPoRC paper) |
| **SPoRC** | 1.1M episode transcripts; speaker turns for 370K | | **no audio released**, only transcripts, prosodic features and turns (from pyannote) | no | ASR | podcasts; useful for statistics only |
| **J-CHAT** (Japanese) | 69,000 (v1); 76,000 later (listed only) | | diarized from mixed audio | no | ASR | YouTube and podcasts |
| **DuplexChat** | 282,634 English + 132,723 Japanese | 15.3M English dialogue clips | separated to per-speaker tracks by DialogueSidon | no | ASR for analysis | podcasts from PodcastIndex; **released as audio URLs plus segment times and rebuild code** |
| **HumDial** (ICASSP 2026 challenge) | not stated in the abstract | | "dual-channel" | | | real conversations with interruptions and overlap |

### 1.2 Licences and access (quoted as stated on the source)

| Corpus | Licence as stated | Where read | Commercial? | How to get it |
|---|---|---|---|---|
| Fisher, Switchboard, CallHome (LDC) | "LDC User Agreement for Non-Members" | catalog.ldc.upenn.edu/LDC2004S13, /LDC2005S13, /LDC97S62, /LDC97S42 | Non-members: "noncommercial linguistic research and education only" (ldc.upenn.edu/data-management/using/licensing) | buy from LDC; the fee is shown only after login (**not read**). Whether LDC licenses to a private individual is not stated on the page read. |
| CallHome English (TalkBank CABank copy) | page names no licence; TalkBank ground rules apply (below) | talkbank.org/ca/access/CallHome/eng.html | no | transcripts and media folder linked from the page |
| CANDOR v1.1 | "CANDOR Corpus License"; "The updated CANDOR Corpus License now allows research, development, and commercial use, free of charge." It "doesn't allow redistributing the data, identifying participants, building voiceprints or face prints, or making synthetic media that imitates a participant." | betterup.com/blog/candor-conversations-between-strangers | yes | application on the Hugging Face CANDOR collection (email, address, a few sentences on planned use). TalkBank copy needs BetterUp approval first. |
| Open Yap 1K | "OPEN YAP 1K DATA USE AGREEMENT" (Version 1): use "for commercial or research purposes"; may "train, fine-tune, adapt, evaluate, benchmark and test Models"; may not "publish, share, sublicense, sell, lend or otherwise make the Dataset" available; "Publishing Dataset audio, in any length or form, requires the Company's prior written consent"; "No fee is payable for the Dataset". The code repository itself is "Apache-2.0". | github.com/The-Agentic-Data-Co/open-yap-1k and its docs/data-use-agreement.txt | yes | request form at theagenticdatacompany.com/open-yap-1k; reviewed, then portal download. A Hugging Face mirror tagged cc-by-4.0 also appeared in search results (listed only); follow the official agreement. |
| otoSpeech 280h | "cc-by-4.0"; gated: agree not to identify speakers or reconstruct redacted content | huggingface.co/datasets/otoearth/otoSpeech-full-duplex-280h | yes | accept conditions on Hugging Face |
| Seamless Interaction | "The Seamless Interaction Dataset is licensed under CC-BY-NC 4.0 (Creative Commons Attribution-NonCommercial 4.0 International)" | huggingface.co/datasets/facebook/seamless-interaction; github.com/facebookresearch/seamless_interaction | no | Hugging Face WebDataset batches (about 50 GB each; whole set about 27 TB) or S3 samples |
| AMI | "Creative Commons Attribution 4.0 International Licence (CC BY 4.0)" | groups.inf.ed.ac.uk/ami/corpus/ | yes | free download |
| ICSI | "Creative Commons Attribution 4.0 International Licence (CC BY 4.0)" | groups.inf.ed.ac.uk/ami/icsi/ | yes | free download |
| SBCSAE | "Creative Commons Attribution-No Derivative Works 3.0 United States License" | linguistics.ucsb.edu/research/santa-barbara-corpus-spoken-american-english | yes, no derivatives | free (UCSB Box, TalkBank); LDC also sells it |
| Buckeye | "The corpus is FREE for noncommercial uses." Registration and agreeing to the terms required | buckeyecorpus.osu.edu | no | register on the site; one licence per lab (FAQ, listed only) |
| MultiDialog | "cc-by-nc-4.0" (licence field) | huggingface.co/datasets/IVLLab/MultiDialog | no | Hugging Face; video on Google Drive |
| DailyTalk | "freely available for academic use with CC-BY-SA 4.0 license" | arxiv.org/abs/2207.01063 | academic use stated | GitHub |
| SPoRC | paper says data and code are for non-commercial use; no licence name found | arxiv.org/html/2411.07892v2 | no | no audio |
| J-CHAT | CC-BY-NC 4.0, use limited to Japanese Copyright Act Article 30-4 purposes (listed only) | huggingface.co/datasets/sarulab-speech/J-CHAT (not opened) | no | gated |

### 1.3 What each is good for

- **Natural timing, two channels, no recogniser needed:** Open Yap, Fisher, Switchboard, CallHome, otoSpeech, Seamless Interaction (per-participant files). Who-spoke-when follows from each channel's energy, so the learner's environment can know turn boundaries without any recogniser. (c)
- **Familiar partners vs strangers.** Open Yap (friends and family) and CallHome (family and friends) are closest to how a caregiver talks with a child. Fisher, Switchboard and CANDOR are strangers on an assigned or open topic. Which matters more for this learner is untested. (c)
- **Faces for the eye:** CANDOR, Seamless Interaction, AMI, MultiDialog, ECOLANG. Only CANDOR and Seamless are both natural and large.
- **Bandwidth:** Fisher, Switchboard and CallHome are 8 kHz telephone audio, so the cochlea's bands above 4 kHz would be empty. The single words and captions are presumably wideband, so this is a mismatch to check before mixing them. (c)
- **Measured turn-taking in CANDOR** (full text): gaps were 52.1% of transitions and overlaps 47.9%; median gap 380 ms, median overlap −410 ms, overall median 80 ms; 33.7% of turns drew at least one backchannel (65.5% of turns of five words or more); about 1,000 backchannel words per hour; "yeah" was nearly 40% of backchannels.

---

## 2. Caregiver-child conversation with audio

| Corpus | Children, ages | Size | Media | Notes | Read as |
|---|---|---|---|---|---|
| **Brent** (CHILDES Eng-NA) | 16 mother-child pairs with transcripts (17 recorded), 9 to 15 months | "about 100 hours of recordings"; about 14 sessions of 1.5 to 2 h; the middle 75 min of each transcribed | audio | "The mother and child were left alone during the recording session." "All of the transcripts are completely linked to the audio." | landing page |
| **Providence** (CHILDES/PhonBank) | 6 children, about 1 to 3 years (individual ranges 0;11 to 4;00), 1 h every 2 weeks | "364 hours of speech" | audio for all; video for 5 of 6 | spontaneous interaction with parents, usually mothers, at home; transcripts linked to media | landing page |
| **Thomas** (CHILDES Eng-UK) | 1 child, 2;0 to 4;11 | 379 audio sessions, "Most of the recordings are 60 minutes long" | audio (video not released) | dense corpus; transcripts linked to audio | landing page |
| **Playlogue** (2024) | preschool | "over 33 hours" | audio must be fetched from CHILDES; clip times provided | built from 3 play-based and 1 non-play CHILDES corpora; adult-child diarization RTTMs, word-level forced alignment (NeMo), 8,668 DPICS-coded utterances. The paper reports a 67.6% diarization error for a NeMo diarizer on adult-child speech (listed only). | landing page |
| **ECOLANG** caregiver-child part | 38 dyads, 36 to 52 months | not stated (about 22 h by adding up the table means: rough) | video from two cameras; audio from the speaker-view camera | homes; gesture and gaze annotation; user licence via UCL, "issued in batches every few weeks and remain active until the end of the calendar year" | full text |
| **HomeBank** | daylong child-centred recordings | not stated on the pages read | audio | "Access to most of the data in HomeBank is password protected and restricted to members of the HomeBank consortium group." Public parts appear to be mostly transcripts and short segments (VanDam corpora, listed only). | landing pages |
| **Bergelson et al. 2023** (1,001 children, 40,933 h) | 2 to 48 months, 12 countries | 40,933 h | audio | raw audio not shared because of consent (listed only); only tabular data and code | full text (partial) |
| **MERLIon CCS** | parent-child over Zoom, English-Mandarin | over 25 h English CDS | audio | | listed only |

Not used by this project: SAYCam and BabyView (head-camera infant data). They are named only because they are the best-known infant video sets.

### 2.1 Licences and access

- **TalkBank (CHILDES, CABank, PhonBank):** "the use of TalkBank data is governed by the Creative Commons CC BY-NC-SA 4.0 copyright license" (talkbank.org/0share/rules.html; the sentence opens "Except where otherwise indicated"). The same page says "This license precludes the incorporation of the data in commercial products", that registered companies may get access for developing algorithms but "the data themselves cannot be included in models", and that uploads to AI or web processing services are allowed only with non-storage enabled. "downloaded identificable data can only be stored on a local device for analysis and cannot be circulated further."
- **Access level for CHILDES media:** "CHILDES transcript and media data on this level are open to all, but users need to be signed in or registered" (talkbank.org/0share/access.html).
- **Citation:** each corpus page says any use "must be accompanied by at least one of the above references".
- **HomeBank:** its rules page says "The use of HomeBank data is governed by the Creative Commons CC BY-NC-SA 3.0 license" (talkbank.org/homebank/rules.html). The HomeBank home page links to a CC BY-NC-SA 4.0 badge, so the two pages disagree. Membership: email an application; "Members should ideally be the most senior-ranking researcher who will have access to the data"; "All HomeBank members must also have received some accepted form of Human Subjects training" (NIH, CITI or equivalent; talkbank.org/homebank/membership.html). A lone researcher outside a university may not qualify; the page does not say.
- **Playlogue:** licence field "cc-by-nc-sa-3.0"; gated: you must confirm you have read the CHILDES data-sharing rules (huggingface.co/datasets/playlogue/playlogue-v1).

Consequences for this project (c):
1. CHILDES audio fits "local only, research use, nothing published".
2. A brain trained on TalkBank data is a non-commercial artefact. If the learner is ever used inside a commercial product, TalkBank's "cannot be included in models" sentence applies. The same holds for Seamless Interaction, DiariZen weights and any other NC source.
3. Transcripts from these corpora must not be sent to an external language-model API for grading unless the service is set not to store them (TalkBank). Open Yap forbids making the dataset available to third parties. The safest reading is: no transcript text from any licensed corpus goes to an outside API.

### 2.2 What the caregiver-child audio is like

These are single-microphone home recordings, mixed, with child voices that diarizers handle badly (Playlogue: 67.6% error, listed only). For this learner that matters less, because the learner hears the mix anyway. Only the environment needs to know who spoke when, and CHILDES transcripts already give turn times by speaker (linked transcripts). These times come from human transcribers, not a recogniser, and stay on the environment's side. (c)

---

## 3. YouTube as a source

### 3.1 Which videos give real turn-taking

| Kind | Turn-taking | Problems | Verdict |
|---|---|---|---|
| **Two-person podcasts (audio or video)** | real, but long turns. DuplexChat measured English podcast dialogue at 6.2 turn exchanges per minute, mean turn 7.9 s, 3.1 backchannels per minute, 10% simultaneous speech, 48% of transitions overlapping (full text) | edited; hosts hold back backchannels; music beds and ads | the most plentiful real conversation; fine for the adult-dialogue stage (b for the numbers, c for the verdict) |
| **Interviews (talk shows, long-form journalism)** | question then answer; asymmetric | editing removes pauses; interviewer backchannels often cut | usable for "answer after a question" (c) |
| **Video-call or sit-down conversations between friends** | closest to CANDOR and Open Yap | rarer; hard to find by search | good where it exists (c) |
| **Street interviews** | very short exchanges | heavy cutting, so gaps are edited; wind and traffic | poor for timing (c) |
| **Panels, debates, news** | several speakers, much overlap | 3 or more voices; VoxConverse-style material | later stage, for multi-party (c) |
| **Children's shows (cartoons, puppets)** | scripted; timing set by the editor | feedback such as backchannels is "markedly less frequent in subtitles than in spontaneous dialogues" (Pilán 2023, abstract, on scripted film and TV dialogue) | good for content and grounding, weak for timing. A small model learned visual word meaning from about 10 h of Peppa Pig dialogue (Nikolaus 2022, full text; the authors bought the DVDs) (b) |
| **Parent-child vlogs** | real child-directed talk | identifiable children, unverifiable consent | **do not mine** (c, ethics) |
| **Language-learning dialogues** | scripted, slow | like DailyTalk | content only (c) |

No published dataset of parent-child conversation built from YouTube was found. A search turned up only a list of 1,074 videos that US parents said their children watched (OSF project, listed only).

### 3.2 How published sets were mined

| Set | Discovery | Filtering and separation | What was released | Read as |
|---|---|---|---|---|
| **YODAS** (YouTube, 500k+ h, 100+ languages) | keywords from multilingual Wikipedia dumps through YouTube search with its filters, plus crawling each found channel ("videos hosted within the same channel typically share similar licensing and subtitle characteristics") | "the video content must be accompanied by a Creative Commons license"; manual subset 86,400 h, automatic-caption subset 335,845 h, unlabeled 144,174 h; subtitle language heuristic; CTC alignment score filter. No diarization or turns. | audio and subtitles; YODAS2 is long-form per video; licence field "cc-by-3.0" | full text; landing page |
| **DuplexChat** (podcasts) | PodcastIndex RSS feeds by language tag; music categories removed; episodes over 3 h dropped | pyannote/speaker-diarization-community-1; exactly two active speakers; split at silences of 5 s or more; clips under 10 s dropped; clips where one speaker has over 80% dropped as monologues; episodes with fewer than 4 clips dropped; DialogueSidon separation and restoration; Silero VAD and Parakeet ASR for analysis | URLs and segment times only, plus code; opt-out for rights holders | full text |
| **ETD** (end-of-turn detector) | yt-dlp with broad queries such as "english conversation podcast", up to 1,000 results per query | "kept only two-speaker conversations after diarization (monologues and multi-party discussions were filtered out)" | 133.56 h YouTube + 32.21 h Buckeye | full text (part) |
| **J-CHAT** (Japanese) | podcasts via PodcastIndex; YouTube via random Wikipedia titles, about 180k h before filtering | language ID, dialogue segment extraction, diarization, Demucs denoising, ASR | gated, CC-BY-NC 4.0 | listed only |
| **Emilia** (101k h, 6 languages) | in-the-wild speech | pyannote/speaker-diarization-3.1 and music separation; cut into single-speaker segments | pipeline open-sourced | listed only |
| **Moshi** pretraining (7M h) | "public" audio, not named | Whisper transcripts; PyAnnote used to split a main speaker from the rest for simulated two-stream training | not released | full text (part) |
| **Sesame CSM** | "a large dataset of publicly available audio, which we transcribe, diarize, and segment" | about one million hours after filtering | not released | landing page |
| **SPoRC** | public podcast RSS feeds, May to June 2020 | pyannote speaker turns | no audio | full text |
| **VoxConverse** | YouTube | active speaker detection plus speaker verification, then human correction | over 50 h; "The audio files are currently not available on this website" | landing page |

The common recipe is: find candidates by search or feed, drop music, diarize, keep exactly two speakers with balanced talk, cut at long silences, and optionally separate into per-speaker tracks. (b: several independent pipelines do the same)

### 3.3 Terms and law

- YouTube's Terms (English version, "Effective as of December 15, 2023", youtube.com/static?template=terms&hl=en&gl=US), Permissions and Restrictions: you may not "access, reproduce, download, distribute, transmit, broadcast, display, sell, license, alter, modify or otherwise use any part of the Service or any Content except: (a) as expressly authorized by the Service; or (b) with prior written permission from YouTube and, if applicable, the respective rights holders"; nor "access the Service using any automated means (such as robots, botnets or scrapers) except (a) in the case of public search engines, in accordance with YouTube's robots.txt file; or (b) with YouTube's prior written permission".
- YODAS limited itself to Creative Commons videos. J-CHAT limited use to the purposes allowed by Japan's copyright law (Article 30-4, listed only). DuplexChat released only URLs and offered an opt-out.
- Whether local, never-published research use of CC-licensed YouTube audio is allowed where the owner lives is a legal question this report cannot answer. Keeping to the Creative Commons filter, never redistributing, and keeping a list of sources for takedown is the minimum. (c)

### 3.4 Open tools for the data-preparation side

| Tool | Does | Licence as stated (where read) |
|---|---|---|
| pyannote.audio | diarization library | "MIT license" (github.com/pyannote/pyannote-audio) |
| pyannote/speaker-diarization-community-1 | diarization pipeline, runs offline | "cc-by-4.0"; gated: share Hugging Face information (huggingface.co/pyannote/speaker-diarization-community-1) |
| pyannote/speaker-diarization-3.1 | older pipeline | "mit"; gated, and requires accepting pyannote/segmentation-3.0 conditions |
| pyannote precision-2 | premium hosted pipeline | commercial service on pyannoteAI servers (not local) |
| DiariZen (BUT) | diarization on WavLM + pyannote | code "MIT"; "The pre-trained model weights are released under the CC BY-NC 4.0 license" (github.com/BUTSpeechFIT/DiariZen) |
| NVIDIA diar_sortformer_4spk-v1 | end-to-end diarization, up to 4 speakers, offline | "CC-BY-NC-4.0"; trained on about 2,030 h of real conversation including Fisher, plus about 5,150 h of simulated mixtures |
| Silero VAD | voice activity | "MIT license" (repository sidebar; a badge on the same page says CC BY-NC 4.0, so check the LICENSE file) |
| DialogueSidon | separates and restores mono two-speaker dialogue into per-speaker tracks | code MIT; DialogueSidon weights "CC BY-NC 4.0" (github.com/sarulab-speech/Sidon) |
| Kezek (2026) | splits mono two-person recordings into per-speaker tracks; keeps short replies (retention 0.83 vs 0.69 for pyannote+DialogueSidon on Open Yap; 0.80 vs 0.71 on CallHome) | "permissive licences" for code and weights (abstract; not checked) |
| TalkNet-ASD | which face on screen is speaking | "MIT license" (repository) |
| Light-ASD | same, lighter | "MIT license" (repository) |

Diarization error (DER, %, no collar, from the pyannote card): community-1 scores 26.7 on CALLHOME part 2, 11.2 on VoxConverse, 17.0 on AMI headset mix and 22.8 on MSDWild; precision-2 scores 16.6, 8.5, 12.9 and 17.3 on the same. DiariZen-Large reports 9.1 to 9.2 on VoxConverse. Sortformer reports 6.49 on CALLHOME 2-speaker, **with a 0.25 s collar**, so it is not comparable.

### 3.5 A pipeline that keeps the learner clean (c)

1. Find candidates: YouTube search with the Creative Commons filter and channel crawling (as in YODAS), or podcast RSS feeds (as in DuplexChat). Log every source URL for takedown.
2. Fetch audio and, where useful, low-resolution video. Convert to cochlea frames and 64×64 frames as each file arrives, then delete the raw file (see storage below).
3. Silero VAD, then pyannote community-1. Keep spans with exactly two speakers, each with at least 20% of the speech. Cut at silences of 5 s or more, as DuplexChat does.
4. Optional: separate into per-speaker tracks (DialogueSidon is non-commercial; Kezek claims permissive licences). Only the environment uses the tracks, to know who spoke when and to grade the learner's timing.
5. Optional, for video: TalkNet or Light-ASD to know which face is talking, so the eye can be pointed at the speaker.
6. The learner gets the mixed sound (as a child hears it) and the picture, and nothing else. Speaker labels, VAD output and any ASR transcript stay with the environment and the evaluation.

**Storage** (c): 1 hour of one track as 64 bands × 100 rows per second × float16 is about 46 MB. Raw 48 kHz 16-bit audio is about 345 MB per track-hour, so Open Yap's 1,000 h × 2 tracks is about 690 GB raw against about 92 GB as cochlea frames. If the learner hears the mix, storing only the mixed cochlea frames (46 MB/h) plus each speaker's 10-ms energy flags (a few kB per hour) is enough: 3,000 h is about 140 GB. The disk had about 237 GB free on 2026-11-30. Any downloader needs a disk floor and must delete raw files as it goes.

---

## 4. How much dialogue the spoken-dialogue models used

| Model | Real two-channel dialogue | Other speech or dialogue | Read as |
|---|---|---|---|
| **dGSLM** (2022) | "2,000 hours of two-channel raw conversational audio (Fisher dataset)", no text | none | abstract |
| **Moshi** (2024) | Fisher: "2000 hours of phone conversations between randomly paired participants", 10k steps at 40 min of audio per batch | 7M hours of mostly English audio (pretraining); the same audio split by PyAnnote into a main speaker and the rest (100k steps); "more than 20k hours of synthetic speech data" (instruction tuning); text model on 2.1T tokens | full text (first 40%) |
| **SyncLLM** (2024) | 1,927 h of Fisher | about 193k h synthetic turn-based dialogue (Bark TTS) and about 20k h synthetic full-duplex; "212k hours of synthetic spoken dialogue data" in total. The authors note that combining all major spoken dialogue datasets gives only "∼3k hours". | full text |
| **J-Moshi** (2025, Japanese) | 344 h of stereo dialogue (Japanese CallHome 16, CSJ 12, travel agency 115, in-house casual 148, consultation 53) | J-CHAT train split of about 60,000 h; 602 h of synthetic stereo dialogue | full text |
| **PersonaPlex** (NVIDIA, 2026) | "7,303 real conversations (1217 hours) from the Fisher English corpus" | 410 h synthetic assistant and 1,840 h synthetic customer-service conversations; built on Moshi (7B) | landing page |
| **MinMo** | "4000 h (3000 h real, 1000 h simulated)" for duplex | | through a 2026 survey (full text, part); the MinMo paper was not opened |
| **VAP** turn-taking predictor (2022) | Switchboard, 2,205 training dialogues, **mixed to a single channel** | CPC speech encoder | full text |
| **ETD** end-of-turn detector (2025) | 166 h (YouTube 134 h + Buckeye 32 h) | synthetic speech | full text (part) |
| **Sesame CSM** | | about 1M h of diarized public audio | landing page |

What this means here (c):
- For real recorded dialogue, "large" is about 1,000 to 2,000 hours. Every English full-duplex model in the table used Fisher for that, and none had much more real two-channel data. (a)
- These models also bring millions of hours of pretraining and tens to hundreds of thousands of hours of synthetic dialogue, so their totals are not a target for a small learner without backpropagation. The 2,000 h of Fisher is the comparable number: dGSLM learned turn-taking from it alone.
- A turn-taking predictor (VAP) was trained on about 2,200 Switchboard dialogues (roughly 260 h for the whole corpus).

---

## 5. How much conversation infants and toddlers hear

### 5.1 Numbers

| Measure | Value | Source |
|---|---|---|
| Adult words around the child, 12-h day, all ages | "approximately 12,300 adult words over the course of a 12-hr day", SD 4,575 to nearly 7,000 | Gilkerson 2017 (329 children, 2 to 48 months, 3,213 recordings) |
| By month, adult words / child vocalisations / conversational turns per 12-h day | 2 months: 15,439 / 776 / **271**; 12 months: 14,136 / 1,245 / **341**; 24 months: 12,977 / 2,197 / **547**; 36 months: 12,990 / 2,401 / **533**; 48 months: 12,128 / 2,071 / **449** | Gilkerson 2017, Table 2 |
| Growth | turns grew about 17.2 per month up to 26 months, then flattened; adult words "age independent after early infancy" | Gilkerson 2017 |
| 18 to 24 months | turns 440 per day (SD 221, range 59 to 967); adult words 11,768 (SD 4,159, range 3,372 to 21,069) | Gilkerson 2018 (n = 44 in that group) |
| 4.5 to 6.8 years, busiest hour of a weekend day | adult words 4,260 per hour (range 1,953 to 6,991); turns **181 per hour** (range 86 to 330) | Romeo 2018 (n = 36) |
| Child-directed words per day, low-income Spanish-speaking families, 19 months | from 670 to more than 12,000 (18-fold); all adult words from under 2,000 to almost 29,000 per 10-h day | Weisleder and Fernald 2013 (n = 29) |
| Tseltal Mayan village, 0;2 to 3;0 | speech directed to the child 3.63 min per hour (range 0.83 to 6.55); speech to others 21.05 min per hour; in turn-taking clips 13.28 min per hour directed | Casillas 2020 (n = 10) |
| Children's words of input, bounds | soft upper bound about 10^6 words per month; language-poor settings about 10^5 per month; by age 5 about 6×10^7 (upper) or 6×10^6 (lower) | Frank 2023 |
| 1,001 children, 6 continents | "For every 100 adult vocalizations per hour, children produced 27 more vocalizations"; maternal education not a significant predictor | Bergelson 2023 |
| Hart and Risley 1995 | 616 / 1,251 / 2,153 words per hour (welfare / working-class / professional) | **listed only**, not used |

**Accuracy of the turn counts.** Across earlier validation studies, LENA's turn count correlated with human counts at a mean r = .36 (6 studies), against .79 for adult words and .77 for child vocalisations. In Cristia 2021's own five corpora the clip-level correlation for turns was .573, and "LENA® tends to underestimate turn counts" (Cristia 2021, full text). So the turn numbers above are rough and probably low. (a for "LENA turn counts are the least reliable LENA measure")

### 5.2 Turns, not only words, predict language

- **Romeo 2018** (36 children, 4 to 6 years): turns correlated with verbal scores at r = .51, adult words at .36. After parental education and income, only turns added unique variance (partial r = .43), about 1 verbal-score point per 11 more turns per hour. Turns mediated 16% of the education effect, and left inferior frontal (Broca's area) activation mediated part of the turns-to-verbal link. The authors state "causation cannot be implied". (b)
- **Gilkerson 2018** (146 children followed up at 9 to 14 years): turns at 18 to 24 months explained "14–27% of the variance" in IQ, verbal comprehension and vocabulary after SES control. Adult words lost most of their predictive power after SES control. No relation in the 2 to 17 and 25+ month groups. Three authors work for the LENA Foundation. (b)
- **Donnelly and Kidd 2021** (122 children, 9 to 24 months): "a bidirectional relationship between conversational turns and vocabulary growth", controlling for the words heard. (b, abstract)
- **Ferjan Ramírez 2020**: a randomized trial (48 coached, 23 control families). Coaching increased turns (group × time p = .014), and coached children produced more words at 18 months (d = 0.78 observed, d = 0.53 parent-reported). The change in turns correlated with the change in child vocalisations at r = .79. No formal mediation test was run. (b; the only causal design here)
- **Weisleder and Fernald 2013**: child-directed speech correlated with 24-month vocabulary at r = 0.57; overheard speech at r = .25 (not significant). (b)
- **Against a simple reading:** Tseltal children hear very little directed speech (3.63 min per hour) yet show no obvious delay in reaching speech milestones (Casillas 2020). Overheard and multi-party speech carries information too. (b)

Overall: interactive, contingent talk with the child predicts language outcomes better than the amount of speech in the room. That is a few studies, mostly correlational, plus one randomized trial. (b)

### 5.3 Converting to hours and turns (c)

- CANDOR has more than 7 million words in 850+ hours of two-person conversation, about 8,200 words per hour. A toddler's 12,300 adult words a day is therefore about **1.5 hours of dense conversation a day**, about **45 hours a month** and about **550 hours a year**. Per year that is about 4.5 million words, inside Frank's range of 1.2 to 12 million.
- Turns: 270 to 550 a day is about **100,000 to 200,000 adult-child turns a year** (LENA count, probably low).
- English podcast dialogue has about 6.2 turn exchanges per minute, about 370 per hour (DuplexChat). One hour of adult dialogue holds about as many exchanges as a toddler's LENA-counted day. 1,000 hours is roughly 2 to 3 toddler-years of turns.
- The learner's current data, estimated: 45,000 single words at about 0.6 to 1 s each is roughly 8 to 12 hours of speech; 20,000 captions at about 3 to 5 s each is roughly 17 to 28 hours. Neither is measured here; check against the actual files. Even 100 hours of dialogue would already be several times more speech than both together.

---

## 6. Recommendation

### 6.1 Ranked shortlist

The constraints: one local machine, nothing from the data ever published, research use allowed.

| Rank | Source | Why | Licence fit | Cost and effort |
|---|---|---|---|---|
| 1 | **Open Yap 1K** (1,000 h) | natural talk between people who know each other; one track per speaker, so turns come from the microphones, not a recogniser; word timings for grading only | research and commercial training allowed; no passing on, no publishing audio | free; request form and review. It is a 2026 release from a company, so read its provenance document first. About 690 GB raw at 48 kHz, so convert as it arrives. |
| 2 | **CHILDES caregiver-child audio**: Brent (about 100 h, 9 to 15 months), Providence (364 h, 1 to 3 years, video for 5 children), Thomas (379 sessions, 2 to 5 years); Playlogue's annotations as a check | the only consented, freely available caregiver-child talk at this scale; matches the stages before adult dialogue | CC BY-NC-SA 4.0; non-commercial; no upload to storing AI services | free; TalkBank sign-in; cite each corpus |
| 3 | **CANDOR v1.1** (850 h) | natural conversation between strangers with faces, for the eye | research and commercial use allowed; no redistribution, no voiceprints or face prints, no imitation | free; application. Check the per-speaker channel layout after access. Clarify with the licensor that a learner recognising voices is not "building voiceprints". |
| 4 | **Seamless Interaction**, a subset (for example 5 to 10 batches of about 50 GB) | face to face, per-participant audio and video, many speakers | CC BY-NC 4.0 | free; download and convert one batch at a time; skip "Improvised" sessions if only natural talk is wanted |
| 5 | **Fisher English** (1,960 h) | the standard; makes results comparable with dGSLM, Moshi and SyncLLM | LDC non-member: noncommercial research and education only | LDC fee (not read); 8 kHz telephone band, a mismatch with wideband words |
| 6 | **otoSpeech 280h** | two-channel, natural pace, topic prompts | CC BY 4.0, gated, no identifying speakers | free |
| 7 | **AMI + ICSI** (170 h) | meetings with 3 or more people, for overlap and multi-party later | CC BY 4.0 | free |
| 8 | **YouTube CC-BY podcasts and conversations** through the pipeline in 3.5 | to go beyond about 4,000 h | Terms of Service risk; Creative Commons filter; never redistribute | weeks of compute for diarization and conversion |

Do not use for timing: MultiDialog and DailyTalk (scripted and read). Not available: Spotify Podcasts. No audio: SPoRC. Later or small: CallHome (TalkBank), SBCSAE (natural but mixed and small), Buckeye (interviews), ECOLANG (needs a user licence), HomeBank (needs consortium membership with human-subjects training).

### 6.2 Curriculum (c)

Two principles from section 5:
- **Turn structure from the start.** Infants have about 270 turns a day at two months (Gilkerson 2017), and alternating turns build up before words (see RESEARCH_TURNS.md). So the stage order (single words, then phrases, sentences, dialogue) should govern how complex an answer is asked of the learner. It should not govern whether the learner hears two people at all. Keep a two-party thread in every stage, for example 30 to 50% of listening time. The rest stays on the stage's lessons, with the 70/30 review rule of CURRICULUM.md.
- **Budget per stage of about one child-period of adult speech.** About 45 h a month (5.3).

| Stage | Human reference | What an infant hears in that window (c) | Proposed for the learner | Sources |
|---|---|---|---|---|
| 1 single words | 12 to 18 months | about 270 h of adult speech; about 60,000 to 80,000 turns (about 340 to 440 a day) | the 45,000 words as now, plus **about 100 h** of caregiver-child audio as the two-party thread | Brent (all of it), early Providence sessions |
| 2 phrases | 18 to 30 months | about 550 h; about 160,000 to 200,000 turns (440 to 550 a day) | **300 to 550 h** of caregiver-child audio | Providence, Thomas |
| 3 sentences | 30 to 48 months | about 800 h; about 250,000 to 290,000 turns (450 to 530 a day) | the 20,000 captions, plus **300 to 800 h** of mixed child-adult and familiar adult-adult talk | rest of Providence and Thomas, Playlogue (33 h), the first 300 to 500 h of Open Yap |
| 4 dialogue | 4 years onward | about 550 h a year | **1,000 to 3,000 h** of adult two-person dialogue; YouTube only past that and only if the learner still gains | Open Yap (rest), CANDOR, Seamless subset, Fisher if bought, otoSpeech |

Why these sizes:
- Each stage gets roughly the adult speech a child hears in the same window, and the learner's speech is denser (no silent hours).
- The dialogue stage ends at Fisher scale (about 2,000 h), the real-dialogue amount the full-duplex models used. Section 4 gives no reason to expect a gain from going far beyond that with real data alone.
- With 30 to 50% two-party listening in stages 1 to 3, the learner meets about 100,000 to 300,000 turns before stage 4. That is the same order as a toddler's year (5.3).

What to measure when moving between stages (c, and an observation rather than a gate, as RESEARCH_TURNS.md and the project's notes ask): does the learner's typing start fall in the pauses after a partner's turn, or during the turn? How long after the turn ends? Does it hold back while the partner is still talking? Compare with human gaps: CANDOR median gap 380 ms, overall median transition 80 ms.

### 6.3 Open questions

- Fisher's price for a non-member, and whether LDC licenses to a private individual (not on the pages read).
- CANDOR's channel layout (per speaker or mixed) and whether the v1.1 transcripts have word times.
- Whether Seamless Interaction transcripts are word-level, and how many hours are "Naturalistic" versus "Improvised".
- Whether Open Yap's reviewers accept an independent researcher, and whether the cc-by-4.0 mirror seen in search is authorised.
- The legal status of local research use of CC-licensed YouTube audio where the owner lives.

---

## References

Datasets, catalogues and licences
- LDC catalogue: Fisher English Training Speech Part 1 (LDC2004S13), Part 2 (LDC2005S13), Part 1 Transcripts (LDC2004T19); Switchboard-1 Release 2 (LDC97S62); CALLHOME American English Speech (LDC97S42). catalog.ldc.upenn.edu. **landing page**
- LDC licensing page, ldc.upenn.edu/data-management/using/licensing. **landing page**
- TalkBank CABank CallHome English, talkbank.org/ca/access/CallHome/eng.html. **landing page**
- CANDOR: BetterUp blog "CANDOR: conversations between strangers", betterup.com/blog/candor-conversations-between-strangers. **landing page**. TalkBank CANDOR page, talkbank.org/ca/access/CANDOR.html. **landing page**
- Reece, A. et al. (2023). The CANDOR corpus: insights from a large multimodal dataset of naturalistic conversation. Science Advances. PMC10065445. **full text** (first 58% of the page)
- Open Yap 1K: github.com/The-Agentic-Data-Co/open-yap-1k with docs/data-use-agreement.txt, docs/access.md, docs/schema.md, docs/provenance.md. **landing page**
- otoSpeech full-duplex 280h, huggingface.co/datasets/otoearth/otoSpeech-full-duplex-280h. **landing page**
- Seamless Interaction: huggingface.co/datasets/facebook/seamless-interaction and github.com/facebookresearch/seamless_interaction. **landing page**. Paper arXiv 2506.22554. **abstract**
- AMI corpus, groups.inf.ed.ac.uk/ami/corpus/; ICSI corpus, groups.inf.ed.ac.uk/ami/icsi/. **landing page**
- Santa Barbara Corpus, linguistics.ucsb.edu/research/santa-barbara-corpus-spoken-american-english. **landing page**. OpenSLR 155. **listed only**
- Buckeye corpus, buckeyecorpus.osu.edu. **landing page**. FAQ. **listed only**
- MultiDialog: huggingface.co/datasets/IVLLab/MultiDialog. **landing page**. Park et al. (2024) Let's Go Real Talk, arXiv 2406.07867. **full text**
- DailyTalk: Lee et al. (2023), arXiv 2207.01063. **abstract** and **full text** (ar5iv)
- Litterer et al. (2024). Mapping the podcast ecosystem with SPoRC, arXiv 2411.07892. **full text** (first 78%)
- Clifton et al. (2020). 100,000 Podcasts (Spotify), COLING. **listed only**
- SpokenWOZ, arXiv 2305.13040. **abstract**
- HumDial challenge study, arXiv 2604.21406. **abstract**
- J-CHAT, arXiv 2407.15828 and Hugging Face page. **listed only**
- DuplexChat, arXiv 2607.04941. **full text**
- Kezek, arXiv 2611.16933. **abstract**
- ConversationalVoice, arXiv 2609.08147. **abstract** (not used for claims)
- OleSpeech-IV, arXiv 2509.04702. **abstract** (not used for claims)
- ECOLANG: Gu et al. (2025), Scientific Data, PMC11739475. **full text** (first 93%)
- MERLIon CCS, arXiv 2305.18881. **listed only**

Caregiver-child corpora and rules
- CHILDES Brent, talkbank.org/childes/access/Eng-NA/Brent.html. **landing page**
- PhonBank/CHILDES Providence, talkbank.org/phon/access/Eng-NA/Providence.html. **landing page**
- CHILDES Thomas, talkbank.org/childes/access/Eng-UK/Thomas.html. **landing page**
- TalkBank ground rules, talkbank.org/0share/rules.html; access levels, talkbank.org/0share/access.html. **landing page**
- HomeBank rules, talkbank.org/homebank/rules.html; home, talkbank.org/homebank/; membership, talkbank.org/homebank/membership.html. **landing page**. VanDam public corpora. **listed only**
- Playlogue dataset card, huggingface.co/datasets/playlogue/playlogue-v1. **landing page**. Kalanadhabhatta et al. (2024), Playlogue, Proc. ACM IMWUT 8(4). **listed only**

YouTube and tools
- YouTube Terms of Service, youtube.com/static?template=terms&hl=en&gl=US. **landing page**
- Li et al. (2023). YODAS, arXiv 2406.00899. **full text**. YODAS2 card, huggingface.co/datasets/espnet/yodas2. **landing page**
- He et al. (2024). Emilia, arXiv 2407.05361. **listed only**
- Speculative end-turn detector (ETD), arXiv 2503.23439. **full text** (data section)
- VoxConverse, robots.ox.ac.uk/~vgg/data/voxconverse/. **landing page**
- Nikolaus, Alishahi and Chrupała (2022). Learning English with Peppa Pig. TACL. arXiv 2202.12917. **full text**
- Pilán et al. (2023). Conversational feedback in scripted versus spontaneous dialogues, arXiv 2309.15656. **abstract**
- OSF project on YouTube videos watched by children. **listed only**
- pyannote-audio repository; pyannote/speaker-diarization-community-1 and -3.1 model cards. **landing page**
- DiariZen repository; NVIDIA diar_sortformer_4spk-v1 card; Silero VAD repository; Sidon/DialogueSidon repository; TalkNet-ASD repository; Light-ASD repository. **landing page**
- Nakata et al. (2026). DialogueSidon, arXiv 2604.09344. **listed only**

Spoken-dialogue models
- Nguyen et al. (2023). Generative spoken dialogue language modeling (dGSLM), arXiv 2203.16502. **abstract**
- Défossez et al. (2024). Moshi, arXiv 2410.00037. **full text** (first 41%)
- Veluri et al. (2024). SyncLLM, arXiv 2409.15594. **full text**
- Ohashi et al. (2025). Towards a Japanese full-duplex spoken dialogue system (J-Moshi), arXiv 2506.02979. **full text**
- NVIDIA PersonaPlex project page, research.nvidia.com/labs/adlr/personaplex. **landing page**. arXiv 2602.06053. **listed only**
- OmniFlatten, arXiv 2410.17799. **abstract** (no data numbers in it)
- Ekstedt and Skantze (2022). Voice Activity Projection, arXiv 2205.09812. **full text**
- Sesame, "Crossing the uncanny valley of voice". **landing page**
- Survey of full-duplex spoken dialogue systems (2026), arXiv 2606.19453. **full text** (first 42%; MinMo numbers come from here)

Infant language environment
- Gilkerson, J. et al. (2017). Mapping the early language environment using all-day recordings and automated analysis. AJSLP 26(2). PMC6195063. **full text** (first 75%)
- Gilkerson, J. et al. (2018). Language experience in the second year of life and language outcomes in late childhood. Pediatrics. PMC6192025. **full text**
- Romeo, R. R. et al. (2018). Beyond the 30-million-word gap. Psychological Science 29(5). PMC5945324. **full text**
- Weisleder, A. and Fernald, A. (2013). Talking to children matters. Psychological Science 24(11). PMC5510534. **full text**
- Bergelson, E. et al. (2023). Everyday language input and production in 1,001 children from six continents. PNAS 120(52). PMC10756310. **full text** (first 56%)
- Casillas, M., Brown, P. and Levinson, S. C. (2020). Early language experience in a Tseltal Mayan village. Child Development 91(5). **full text** (PDF)
- Frank, M. C. (2023). Bridging the data gap between children and large language models. Trends in Cognitive Sciences 27(11). **full text**
- Cristia, A. et al. (2021). A thorough evaluation of the Language Environment Analysis (LENA) system. Behavior Research Methods 53. PMC7855224. **full text** (first 81%)
- Cristia, A., Bulgarelli, F. and Bergelson, E. (2020). Accuracy of the LENA system: a systematic review. JSLHR. **listed only**; its pooled correlations were read as cited in Cristia 2021
- Donnelly, S. and Kidd, E. (2021). The longitudinal relationship between conversational turn-taking and vocabulary growth. Child Development 92(2). **abstract**
- Ferjan Ramírez, N., Lytle, S. R. and Kuhl, P. K. (2020). Parent coaching increases conversational turns and advances infant language development. PNAS 117(7). PMC7035517. **full text**
- Hart, B. and Risley, T. R. (1995). Meaningful Differences. **listed only**
- Sperry, D. E., Sperry, L. L. and Miller, P. J. (2019). Reexamining the verbal environments of children from different socioeconomic backgrounds. Child Development. **listed only**
