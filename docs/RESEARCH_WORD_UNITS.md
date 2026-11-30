# Syllable and word units across voices: what cortex does, what models do, and why stacked Hebbian trace areas fail

Literature survey, 2026-11-30. The question behind it: the sound path of docs/SCALE.md section 9 feeds 64-band cochlea
frames (100 a second) of read captions by about 2,000 voices into a stack of sparse areas learning by competitive
Hebbian rules with one inhibitory unit and homeostasis. The first area (about 80 ms of frames) tells words apart across
voices as well as the cochlea's front and no better (ABX error 0.24, each word's activity averaged over its span,
inside its caption). The areas above it, which read leaky traces of the area below (time constants 60, 200, 600 ms,
each read now and one and two time constants back), come out at 0.37, 0.47 and 0.47 for the word and 0.34, 0.43–0.45
and 0.45–0.47 for the speaker (chance 0.5). 16,384 units an area equal 4,096. Now running: syllable-like stretches cut
at loudness troughs with areas for one, two and three stretches; adaptation; a joining area with the picture in view.

Related reports, not repeated here: docs/RESEARCH_VOICES.md (2026-11-29; talker normalisation, front ends, where
speaker information sits in self-supervised models, same-word pairs), docs/RESEARCH_SEQUENCES.md (order, statistical
learning, local sequence rules), docs/RESEARCH_CHILDHOOD_INPUT.md (the input a child gets; numbers taken from it are
marked "earlier report"), docs/RESEARCH_SCALE.md (width and depth for local learners).

## How to read this report

- Nothing was downloaded and run. Web pages, abstracts and PDFs were read; PDFs were converted to text and searched.
  All searches were generic searches about the science.
- Every reference carries a reading marker:
  - **full text**: the body was read (often only the relevant passages, found by searching the text).
  - **abstract**: only the abstract or a publisher's summary was read.
  - **secondary**: read only as described in another source that was read; that source is named.
  - **press release**: a university or news summary, not the paper.
  - **earlier report**: read for another report in this folder; carried over, not re-read today.
  - **listed only**: a classic named for orientation; never the only support for a number here.
- Every claim carries a grade:
  - **strong**: replicated by several groups or methods, or textbook consensus.
  - **moderate**: one or a few direct studies, small samples, or one method.
  - **weak**: one source read second-hand, an extrapolation, or my own arithmetic or inference (marked [I]).
- "ABX" below always means error (lower is better, chance 50% or 0.5). Phone ABX in the zero-resource literature is
  in percent on triphones; ours is on whole words in context, so the two scales are not comparable.

## Short answer

1. **Cortex does not build word units by leaky integration.** Auditory cortex integrates over windows of about
   50–400 ms that are fixed in clock time (stretching speech changed them by about 5%); beyond that, temporal context in
   higher regions is built and *forgotten* nonlinearly: a stack of linear leaky integrators cannot explain how fast
   higher regions drop old context, and the model that fits gates integration by local surprise. Within a word, cortex
   keeps at least three phonemes at once in a code that also says how long ago each began. (moderate)
2. **Syllable timing is supplied by a reset, not learned.** Theta activity is reset by acoustic edges and then follows
   the envelope; a posterior STG zone fires at onsets after silence. In models, resetting at syllable onsets is what
   makes recognition work (about 30% correct without the reset, up to 50% more with it). A fixed oscillator
   on the envelope finds syllable boundaries with F about 0.74 (±50 ms) in three languages; plain envelope minima, our
   cut, are a little worse (0.69 against 0.74 on Estonian). (moderate)
3. **Normalisation across voices is partial and relative.** STG responses to a vowel shift with the preceding voice as
   a contrast-enhancement (adaptation) model predicts, about 50 Hz of a 100 Hz difference; intonation is coded as
   speaker-relative pitch. Infants fail to match a word across a male and a female voice at 7.5 months and succeed at
   10.5 months, after roughly 500 hours of speech [I]. (strong for infants; moderate for cortex)
4. **Unsupervised word discovery from raw speech is still poor without help.** Zero-resource English word-token
   F-scores: classic term discovery 0.2–4%, the best speech-only systems 19–24%, a visually grounded model 24–27%, a
   text-based topline 52%. What made a level above the frame work, in every system: a segmentation step with a
   syllable or duration prior, matching whole segments across instances, a target that is not the next frame
   (prediction against same-speaker negatives, masked prediction of the model's own clusters, an utterance summary),
   or a second modality. (strong)
5. **Grounding is the strongest single ingredient for words.** With the picture as the target, word segments appear in
   a speech model's attention that masked prediction alone does not give (boundary F1 30.8 against 16.4 on
   SpokenCOCO); an infant-data model with objects in view found 72% single-word lexical items against 31% without
   vision. Most such models use backpropagation; the one early model without it still had a supervised phone front end.
   (moderate)
6. **Hebbian depth without a predictive term fails, in the same way ours does.** Removing the predictive term from a
   layer-local Hebbian–predictive rule drops linear readout from 63.2% to 27.0%, below the raw pixels (32%). A
   layer-local contrastive-predictive rule learns phones from 100 h of speech nearly as well as backpropagated CPC
   (61.7% against 64.3%; its one recurrent layer still used backpropagation through time, or e-prop at 3 points
   less). Slowness learning equals a supervised discriminant only when consecutive inputs mostly share a class, which
   in running speech is true of the voice and the sentence, not the word. (moderate)
7. **Our own numbers, by arithmetic [I]:** averaged over a 300 ms word, about 60% of area 2's input comes from the word,
   about 18% of area 3's and about 7% of area 4's; the rest is earlier words. A competitive code of that mixture is a
   pattern separator of recent history: new code for each sentence, so neither word nor voice. (weak, but it predicts
   the observed order 0.37 → 0.47 → 0.47)
8. **Data:** the ladder heard 2 hours; an infant hears about 500 hours by the age it generalises words across voices.
   A speech-only model trained on 128 hours of real child-directed audio was at chance on a lexical test; one trained
   on 1,000 hours of audiobooks was not. (moderate)
9. **Ranked (end of report):** (1) reset, not leak: integrate within a stretch by position since its onset; (2) the
   joining area as a teacher that feeds back to the sound areas; (3) talker-relative input by adaptation at every
   area; (4) local surprise as a third factor that both cuts the trace and gates learning; then lateral sequence
   learning among stretch units, slowness over repetitions instead of neighbours, a local predictive term, and
   decorrelation against frequent-pattern dominance.

---

## 0. What our numbers already say [I]

- **Context dilution.** A leaky trace with time constant τ, at time t after a word's onset, holds a share 1 − e^(−t/τ)
  of word material. Averaged over a word of length T it is 1 − (τ/T)(1 − e^(−T/τ)). With T = 0.3 s and equal weight on
  the three lags each area reads (now, τ and 2τ back), the share of the word in each area's input is about 0.60 (area 2,
  τ = 60 ms), 0.18 (area 3, 200 ms) and 0.07 (area 4, 600 ms). The lagged reads of areas 3 and 4 contain no word at
  all. This alone predicts the measured order (0.37, 0.47, 0.47), before any learning. (weak: my arithmetic; real words
  vary in length and the mixing compounds across areas)
- **Why not the voice either.** The front subtracts each band's running mean (2 s), which removes much of a talker's
  fixed spectral colour; what is left that is slow is the mixture of the last second's content. Homeostatic
  competition then spreads units evenly over such mixtures, which separates sentences rather than grouping either
  words or voices. (weak)
- **Measured at the wrong moment for slow areas.** The exam averages each area over the word's span. In self-supervised
  models the frames near a word's centre carry word identity as well as the mean of all frames, and the second
  quarter alone can do better (Pasad et al. 2024, full text); for a slow area the word is best visible after its
  end. Reading areas 3–4 at word offset plus one time constant is a free check of how much is lost to timing rather
  than to learning. (weak)
- **The joining area reads the top sound area**, which is at chance for words, and it does not feed back (organic/
  develop.py `Joined`). As built, it can associate but cannot shape sound units (section 3.2.7). (strong as a reading
  of the code)

---

## 1. How auditory cortex builds syllable and word representations that hold across voices

### 1.1 The hierarchy

- **Ventral stream gradient.** A meta-analysis of more than 100 imaging experiments places short-timescale patterns
  (phonemes) in left mid-STG and word-level integration further anterior (DeWitt & Rauschecker 2012, abstract); later
  work localised an "auditory word form area" in left anterior STG with word-specific adaptation (secondary, same
  search). (moderate)
- **STS needs speech structure of about half a second.** In "speech quilts" (foreign speech cut into segments of 30–960
  ms and reordered), bilateral STS responses grew with segment length up to about 500 ms; primary auditory cortex did
  not, and quilts of other natural or synthetic sounds did not drive it (Overath et al. 2015, abstract; press
  release). (moderate)
- **Above the word, structure needs understanding.** With syllables at a fixed 4 Hz, MEG tracked phrases (2 Hz) and
  sentences (1 Hz) only in listeners who understood the language; the 4 Hz syllable response was there for everyone
  (Ding et al. 2016, abstract). (strong as a finding; its interpretation is debated)
- **Temporal receptive windows** lengthen up the hierarchy: early auditory cortex responds reliably to scrambled words,
  intermediate regions need intact sentences, parietal and frontal regions intact paragraphs (Lerner et al. 2011,
  abstract). (strong)

### 1.2 Phonetic features, sequences and probabilities in STG

- **Features, not phonemes.** Over 500 TIMIT sentences by 400 talkers, most speech-responsive STG sites in 6 patients
  were selective to groups of phonemes organised first by manner of articulation, then by place; the best window was
  50 ms centred 150 ms after phoneme onset; vowel F1 and F2 were coded jointly (Mesgarani et al. 2014, full text).
  The paper did not test generalisation across talkers explicitly; the feature map was obtained across hundreds of
  voices. (strong for features; not evidence on talker invariance)
- **Sequences.** MEG over 2 h of stories: the brain holds **at least the three most recent phonemes** at once; each
  phonetic feature is decodable from about 50 to 300 ms but any one spatial pattern lasts only about 80 ms, so the code
  moves and thereby encodes time since the phoneme's onset (r = 0.87 between decoded and true latency). Content is
  position-invariant; word-onset phonemes are decoded later and **sustained longer** than others; predictable phonemes
  appear earlier, and features are held longer when the set of candidate words is uncertain (Gwilliams et al. 2022,
  full text). (moderate)
- **Transition probabilities.** STG responses encode the probability of both preceding and upcoming speech sounds,
  first negatively then positively, and differently for words than non-words (Leonard et al. 2015, abstract). (moderate)

### 1.3 Speaker normalisation in cortex

- **Extrinsic normalisation.** Five patients heard a synthetic phrase in two "voices" differing by 100 Hz in F1, then a
  vowel continuum: in every patient, parabelt/STG responses to the same vowel shifted with the preceding voice, as a
  general **contrast-enhancement** model predicts. Only 9 of 406 temporal electrodes were strongly F1-tuned; the shift
  of the category boundary was about 50 Hz, i.e. partial ("rarely (if ever)" complete). The authors propose neuronal
  fatigue (adaptation) and inhibitory interactions between populations; frontal and sensorimotor sites showed no
  normalisation, so it is not top-down; primary cortex was not recorded (Sjerps et al. 2019, full text). (moderate)
- **Relative pitch.** Intonation sites in STG encode speaker-normalised relative pitch, not absolute pitch; other sites
  nearby code the speaker's absolute pitch (Tang et al. 2017, abstract; press release). (moderate)
- **What and who, apart.** fMRI patterns in auditory cortex identified which of 3 vowels and which of 3 speakers was
  heard, in partly separate regions; a follow-up put speakers in right mid-anterior STG/STS and vowels in bilateral
  mid-posterior STG/STS (Formisano et al. 2008, abstract; follow-up secondary). (moderate)
- Further mechanisms (modulation filtering, onset/peakRate channels, gain control, efferents) are in
  docs/RESEARCH_VOICES.md section 2.

### 1.4 Temporal integration windows: fixed in time, short, and nonlinear above

- Intracranial "temporal context invariance" measurements give integration windows of about **50–400 ms**; electrodes
  with windows under about 200 ms follow spectrotemporal modulation, longer ones follow sound category (speech, music)
  (Norman-Haignere et al. 2022, abstract). (moderate)
- **Time-yoked, not structure-yoked.** With speech stretched or compressed, windows changed by only about 5%, far less
  than the durations of phonemes and syllables, including in non-primary regions; a weak structure-yoked effect was
  significant (Norman-Haignere et al. 2025, abstract; press release). (moderate) For us: a fixed window of a few
  hundred ms per area is biological; what is not biological is reading a 0.6–1.2 s linear trace and calling it a word.
- **Constructing and forgetting context.** fMRI during a spoken story: sensory regions align to a new context fastest,
  higher regions take more than 10 s; but higher regions **forget** prior context fast, which "rules out" linear
  integrator models (a stacked leaky-integrator model was fitted and failed). The model that fits, a stack of small
  "autoencoders in time" with longer time constants higher up, mixes new input into context **gated by a locally
  computed surprise**, so context is dropped at event boundaries (Chien & Honey 2020, full text). Its units were
  trained by gradient descent; the gating idea is local. (moderate)

### 1.5 Theta–gamma coupling and syllable tracking

- **Principle.** Speech's syllabic rate (about 4–8 Hz) matches cortical theta; acoustic edges reset theta, which then
  tracks the envelope, while gamma samples phonemic detail within each theta cycle (Giraud & Poeppel 2012, abstract).
  The causal role of oscillations is contested (critiques cited there). (moderate)
- **A spiking model on real speech.** Theta and gamma networks with hand-set parameters, driven by 32 cochlear
  channels: theta bursts aligned with syllable boundaries of 4,620 TIMIT sentences better than the Mermelstein
  algorithm and stayed above chance at 2–3× compression; 10-way syllable classification from gamma spike patterns read
  within theta windows: 58% (chance 10%); **across speakers 24%**; removing the theta→gamma link removed the coupling
  and the decoding gain. No learning rule; the read-out was supervised (Hyafil et al. 2015, full text). (moderate)
- **Reset matters most.** A predictive-coding model with theta onsets and stored syllable templates (from labels, not
  learned): without resetting the syllable units at theta-signalled onsets, about 30% of 389 syllables were recognised;
  the reset raised performance "by up to 50%" (median 90.2% for the full model; 30 sentences, 3 speakers) (Hovsepyan
  et al. 2020, full text of preprint). (moderate)
- **Onset zone.** Posterior STG has a zone with strong transient responses at sentence and phrase onsets after
  silence, then quiet; anterior to it, sustained responses (Hamilton et al. 2018, secondary through two later papers).
  (moderate)

### 1.6 The infant timeline

| Age | Finding | Source (marker) | Grade |
|---|---|---|---|
| Newborn, asleep | ERPs mark word onsets in a syllable stream whose only cue is transitional probability (TP); a later study found word-rate entrainment after 2 min but memory only for the first syllable | Teinonen et al. 2009 (abstract); Fló et al. 2022 (abstract) | moderate |
| 6 months | own name or "Mommy" anchors segmentation of the next word | Bortfeld et al. 2005 (abstract) | moderate |
| 6–9 months | look at the named picture for common nouns | Bergelson & Swingley 2012 (earlier report) | strong |
| 7.5 months | recognise words familiarised in isolation inside fluent passages; not at 6 months | Jusczyk & Aslin 1995 (secondary) | strong |
| 7.5 → 10.5 months | at 7.5 months, recognition fails when familiarisation and test talkers differ in sex (works within sex); succeeds at 10.5 months | Houston & Jusczyk 2000 (abstract) | strong |
| 8 months | segment trisyllabic nonsense words by TP (1.0 inside, 0.33 across) after **2 minutes** | Saffran, Aslin & Newport 1996 (abstract) | strong (frequency confound debated) |
| 8–10 months | in natural Italian, learning only when target words were also heard **in isolation** | Lew-Williams, Pelucchi & Saffran 2011 (abstract) | moderate |
| 12–14 months | learn 6 word–object pairs from individually ambiguous scenes (cross-situational) | Smith & Yu 2008 (abstract) | moderate |
| 14 months | fail to learn two similar-sounding words from one talker; succeed with several talkers (not with variability on the contrastive cue itself) | Rost & McMurray 2009 (secondary, later replications) | moderate |

### 1.7 What this says for a learner

- Word units across voices come **late and with help**: segmentation by statistics and isolated words first (7–8
  months), voice-general word forms around 10 months, meaning by cross-situational co-occurrence from about 12 months.
  (strong)
- The cortex supplies **timing** (resets at edges, short fixed windows, onset zones) and **relative codes** (contrast
  enhancement, relative pitch); it does not build word units by stacking ever slower linear traces. (moderate)

---

## 2. Models that learn syllable or word units from raw speech without labels

### 2.1 Without backpropagation (local, signal-processing or competitive), and one near-local rule

| Model | What it learns or finds | Numbers | Ingredient that made a level above the frame work | Source (marker) | Grade |
|---|---|---|---|---|---|
| Envelope-minima cut ("EnvMin"; our trough cut) | syllable-like boundaries | Estonian syllable boundary F1 69 (P 67, R 71) | the sonority envelope, a fixed rule | Peng et al. 2023 Table 2 (full text) | moderate |
| Oscillator syllabification | syllable-like chunks from 20 band envelopes driving a damped oscillator (f0 8 Hz, Q 0.8) | boundary F ≥ 0.74 in English, Finnish, Estonian (±50 ms), 0.71 on infant-directed Brent; per-language tuning only 0.74 → 0.76; on Brent IDS words: boundary F 0.70, whole words F 0.51 (against 0.66/0.29 for a phone-based SRN segmenter on canonical phones); random 0.52 | rhythmic entrainment to sonority; content words in IDS stand out rhythmically | Räsänen, Doyle & Frank 2018 (full text) | moderate |
| SylSeg | word candidates = recurring sequences of clustered syllable-like units | ES-KMeans paper: boundary F 55.2, token F 12.4 (English ZR15) | syllable presegmentation limits where words can start; clustering per speaker (as a later paper describes it) | Räsänen et al. 2015 (abstract); Kamper et al. 2017 (full text) | moderate |
| Segmental DTW term discovery | recurring fragments (words, phrases) by aligning stretches of audio, grouped as a graph | single-talker lectures: clusters match relevant words; ZR17 baseline (successor): token F 0.2%, NED 30, coverage 4.1% | matching whole stretches across instances; high precision, tiny coverage | Park & Glass 2008 (abstract); Dunbar et al. 2017 (full text) | strong |
| ES-KMeans | segment embeddings (10 equally spaced MFCC frames) clustered by k-means, boundaries chosen among syllable-cut candidates | English ZR15: boundary F 62.2, token F 18.1, purity 42.8; ZR17 English token F 19.2 (Peng et al. 2023) | k-means is hard competitive learning; fixed-length whole-segment code; syllable candidates; words ≥ 200 ms, ≤ 6 syllables | Kamper, Livescu & Goldwater 2017 (full text) | moderate |
| CLAPP (layer-local; its one recurrent layer used backpropagation through time, or e-prop) | phone-level codes by local contrastive prediction; update = broadcast factor × dendritic prediction × pre/post activity | LibriSpeech 100 h, 41-phone linear readout: 61.7% vs backpropagated CPC 64.3%, MFCC 39.7%, random 27.7%; layer-locality cost 1.1 points; e-prop instead of BPTT cost 3.1 | a prediction target per layer and one global third factor | Illing et al. 2021 (full text) | moderate |
| STDP in recurrent WTA circuits | assemblies and state trajectories for input sequences | 2 spoken digits, 1 speaker (TI46): separable assemblies after 100 s; no cross-speaker test | **recurrent** excitatory STDP plus short-term depression and stochastic winners; input STDP alone was not essential | Klampfl & Maass 2013 (full text) | moderate |
| STDP in WTA with lateral excitation | online approximation to hidden Markov model learning; replays learned sequences | artificial grammar; no speech | lateral excitatory STDP between competing units | Kappel, Nessler & Maass 2014 (abstract) | moderate |
| HTM sequence memory; spiking version | variable-order sequences, predictions by dendritic segments | prediction benchmarks comparable to LSTM; no speech benchmark by its authors; hardware papers report small TIMIT tasks | prediction by lateral (distal) synapses that depolarise expected cells | Cui, Ahmad & Hawkins 2016 (abstract); Bouhadjar et al. 2022 (abstract) | weak for speech |
| SFA read-outs | discriminate spoken digits without a teacher | SFA ≈ Fisher discriminant **if** a stimulus is more often followed by one of the same class | the slowness objective plus class persistence in the stream | Klampfl & Maass 2010 (abstract) | moderate |
| CELL (multimodal) | word–shape pairs from infant-directed play | 72% of lexical items single words vs 31% acoustic-only; correct segmentation 28% vs 7%; 57% word + right referent | **cross-modal mutual information** selects lexical items; front end was a backprop phone recogniser trained on labels | Roy & Pentland 2002 (abstract); Roy 2003 (full text) | moderate |

### 2.2 With backpropagation (yardsticks)

| Model | What it learns | Numbers | Ingredient | Source (marker) | Grade |
|---|---|---|---|---|---|
| CPC | frame codes by predicting future latents against negatives | ZR2021 phone ABX across speakers (dev-clean): MFCC 20.94, CPC-small 8.17, CPC-big 4.18 | prediction 10–120 ms ahead; **negatives from the same speaker** (other speakers' negatives cost 7 points of phone accuracy: docs/RESEARCH_VOICES.md) | Nguyen et al. 2020 (full text); CPC paper listed only | strong |
| HuBERT | masked prediction of its own k-means clusters | phone ABX across 3.83 (clean) / 5.63 (other), the best in the challenge review | iterated self-generated discrete targets; word identity peaks in middle layers | Dunbar, Hamilakis & Dupoux 2022 (full text); Pasad et al. 2024 (full text) | strong |
| wav2vec 2.0 | contrastive masked prediction of quantised latents | phone classification and word information in middle layers | as above | listed only; Pasad et al. 2024 | strong |
| Prominence segmentation | boundaries at peaks of frame-to-frame dissimilarity in HuBERT layer 9, then k-means | ZR17 token F 24.0 English | a good frame code makes word edges visible as change peaks | Malan, van Niekerk & Kamper 2025 (full text in part) | moderate |
| DPDP | dynamic programming over discovered phone units with a duration penalty | Buckeye boundary F1 36.4, token F1 25.0; ZR17 English token F 19.2 | prior for longer units | Kamper 2023 (abstract); numbers from Peng & Harwath 2022 | moderate |
| VG-HuBERT | speech and image in a shared space (contrastive) | word segments in attention; Buckeye boundary F1 34.1, token F1 24.1; ZR17 English token F 26.6 (best of six in Peng et al. 2023; 24.0 as reported by Malan et al. 2025); on SpokenCOCO boundary F1 30.8 against **16.4 for HuBERT alone** | **visual grounding** | Peng & Harwath 2022 (full text); Peng et al. 2023 (full text) | moderate |
| VG-HuBERT, syllables | syllables by min-cut on its features | SpokenCOCO syllable boundary F1 60.3 vs oscillator 57.6, HuBERT 45.1; Estonian zero-shot 79 vs oscillator 74 | grounding; the oscillator, with no learning, is close behind | Peng et al. 2023 (full text) | moderate |
| SD-HuBERT | sentence-level self-distillation | LibriSpeech syllable boundary F1 67 vs HuBERT 35, VG-HuBERT 64 | an **utterance-level** target | Cho et al. 2023 (full text) | moderate |
| Visually grounded on infant-scale input | phones, words, meanings | after 1,049 h audio only: phone ABX 7.1%, word form test 60.1% (chance 1.1%), meaning at chance; with naming events matched to infant statistics: meaning 57.8% (8 mo), 72.8% (12 mo) | auditory learning first, then grounding | Khorrami & Räsänen 2024 (full text) | moderate |

### 2.3 Zero-resource challenge results in one place

- **Phone ABX.** ZR2017 (average of English, French, Mandarin, across speakers, 10 s per speaker): MFCC 23.4,
  supervised topline 7.2, the entry the organisers name the unsupervised winner 9.3 (one other entry 8.6) (Dunbar et
  al. 2017, full text). LibriSpeech (ZR2021): MFCC 20.94
  across speakers, CPC-big 4.18; HuBERT 3.83 (Nguyen et al. 2020; Dunbar et al. 2022). Clustering a good code costs
  across-speaker accuracy (CPC-big 4.18 → 8.26 with 50 k-means units). (strong)
- **Term discovery and segmentation, ZR2017** (average of three languages): baseline token F 0.2%, NED 30%, coverage
  4.1%; a full-coverage system (Kamper) token F 6.7%, boundary F 44.4%, NED 76%; topline (text segmenter) token F 52.2%
  (Dunbar et al. 2017). English token F, later systems: PDTW 4.1, ES-KMeans 19.2, DPDP 19.2, DP-Parse 21.9, VG-HuBERT
  26.6 (Peng et al. 2023 Table 3); prominence + clustering 24.0, with VG-HuBERT listed at 24.0 and DPDP at 19.6 in the
  same table (Malan et al. 2025). (strong)
- **Lessons stated by the organisers:** a trade-off between finding many words and finding them accurately; "the gap
  between the best speech based models and the text-based ones is still large"; "syllables have been underutilized";
  feeding better frame units into a generic matcher "can actually make matching quality worse" (Dunbar et al. 2022,
  full text). (strong)
- **Spot-the-word (lexical) after phone units + language model:** 75.6% (chance 50) against 92–98% for toplines
  (Nguyen et al. 2020). (strong)

### 2.4 What made levels above the frame work

1. **A cut with a prior about size**: syllable presegmentation (SylSeg, ES-KMeans), a minimum word length, a duration
   penalty (DPDP). (strong)
2. **Matching whole segments across instances**: DTW pairs, k-means on fixed-length segment codes, clustering of
   recurring unit sequences. (strong)
3. **A target that is not the frame itself**: future prediction against same-speaker negatives (CPC), masked
   prediction of self-made clusters (HuBERT), an utterance summary (SD-HuBERT). (strong)
4. **A second modality**, which beats all speech-only systems on English word segmentation and turns a phone code into
   word segments (VG-HuBERT; CELL). (moderate)
- None of the systems got words by stacking slower and slower frame-level layers alone. (moderate)

---

## 3. Why a stack of competitive Hebbian areas reading leaky traces may fail, and the local mechanisms that fix it

### 3.1 Known failure modes

- **F1. Traces mix context.** Section 0's arithmetic; cortex uses short fixed windows and nonlinear, surprise-gated
  context that is dropped at boundaries; linear integrators do not fit the data (Chien & Honey 2020; Norman-Haignere
  et al. 2022, 2025). In a model, resetting at syllable onsets raised recognition from about 30% by up to 50%
  (Hovsepyan et al. 2020). (moderate)
- **F2. No predictive or contrastive signal.** In a layer-local rule with Hebbian, predictive and decorrelation terms,
  dropping the predictive term gave 27.0% linear readout on STL-10, **below raw pixels (32%)**, against 63.2% for the
  full rule; dropping the Hebbian or the decorrelation term collapsed the code to about 1 dimension (Halvagal & Zenke
  2023, full text of preprint). Wide stacks of soft winner-take-all Hebbian layers gain from depth only if each layer
  widens; fully connected stacking lost accuracy (Journé et al. 2023, earlier report). Above about 1,000 units, learned
  local features beat fixed random ones only marginally (Illing et al. 2019, earlier report). Our ladder (higher areas
  worse after learning than at birth, size irrelevant) fits this pattern. (moderate)
- **F3. Slowness finds whatever persists.** Unsupervised slow features approach a supervised discriminant only when
  consecutive stimuli usually share a class (Klampfl & Maass 2010). Temporal trace learning fails when views of
  different objects are interleaved, where learning from spatial similarity still works (Perry, Rolls & Stringer 2006,
  secondary). In running speech consecutive syllables mostly belong to different words. (moderate)
- **F4. Frequent patterns take the units.** An optimal quantiser places prototypes with density proportional to
  p(x)^(d/(d+2)), nearly proportional to p(x) in high dimension (Cottrell, Fort & Pagès 1998, secondary through a
  search summary of the paper); online competitive learning is a quantiser of this kind [I]. Speech is Zipfian, so
  pauses, common function words and frequent syllables claim most units; homeostasis evens unit use, not the coverage
  of rare content words.
  (weak for the speech consequence [I]; strong for the quantiser law)
- **F5. No top-down information.** A Bayesian learner given feedback from a developing lexicon learns phonetic
  categories better, most when sounds occur in distinct word contexts (Feldman et al. 2013, abstract). In speech models,
  words appear with grounding but not with masked prediction alone (Peng & Harwath 2022). Top-down clustering helps
  segmentation in some conditions but a bottom-up method often does as well (Malan et al. 2025). (moderate)
- **F6. Too little speech.** See section 4.1. (moderate)

### 3.2 Local mechanisms known to fix them

**3.2.1 Trace rules and slow feature analysis.** The trace rule is Hebbian with a running average of postsynaptic
activity in place of its present value, so units come to respond to inputs that follow each other; it was shown for
shift invariance (Földiák 1991, abstract). Slow feature analysis is its exact form and gives complex-cell properties on
image sequences (Wiskott & Sejnowski 2002, abstract; Berkes & Wiskott, secondary). In speech, slowness has been used
for source separation and to discard fast variation; I found **no study showing that SFA recovers phonemes or words
from running speech**; what is slow in speech over hundreds of ms is the talker, the channel and the sentence [I]. The
trace rule works for words only if the stream is arranged so that consecutive samples share the word: repetitions,
isolated words, the same word by several voices in a row. (moderate for the rule; weak for speech)

**3.2.2 Predictive coding with local errors.** Hierarchical predictive coding networks learn with local Hebbian
updates on prediction-error units and, for some parameters, reproduce backpropagation's weight changes (Whittington &
Bogacz 2017, abstract). Local predictive learning in each layer (LPL: Halvagal & Zenke 2023; CLAPP: Illing et al.
2021) is the strongest evidence that local rules can build useful deep codes, and CLAPP has speech numbers (section
2.2). In cortex, surprise-gated context integration fits higher-region data (Chien & Honey 2020) and predictable
phonemes are processed earlier (Gwilliams et al. 2022). (moderate)

**3.2.3 Anti-Hebbian decorrelation.** Hebbian feedforward units with anti-Hebbian lateral connections (two units
active together become more mutually inhibitory) learn sparse codes with reduced dependencies (Földiák 1990, abstract).
In LPL, removing decorrelation collapses the code (Halvagal & Zenke 2023). Our single inhibitory unit gives competition
but not pairwise decorrelation; it cannot stop many units from coding the same frequent pattern. (moderate)

**3.2.4 Feedback alignment within an area.** Errors sent back through fixed random weights let forward weights align
and learn nearly as backpropagation on small tasks (Lillicrap et al. 2016, abstract); it scales poorly to large
vision tasks (Bartunov et al. 2018, earlier report). It needs an error to send, so it only helps together with a
local target (3.2.2). No speech result was found. (weak for us)

**3.2.5 Three-factor rules with novelty or surprise.** Coincident pre- and postsynaptic activity sets an eligibility
trace; the weight changes only if a third signal (reward, surprise, novelty; noradrenaline, acetylcholine, dopamine)
arrives while it lasts; evidence for traces lasting seconds now exists in striatum, cortex and hippocampus (Gerstner et
al. 2018, abstract). Auditory cortex itself computes a novelty signal: stimulus-specific adaptation responds more to
rare than common sounds, with time scales from hundreds of ms to tens of seconds (Ulanovsky et al. 2003, 2004,
abstracts). Transitional probability is the infant's boundary cue (Saffran et al. 1996) and is present in STG responses
(Leonard et al. 2015): a local surprise signal can both cut the context (F1) and gate learning to chunks. (moderate)

**3.2.6 Sequence learning by STDP.** Recurrent excitatory STDP in winner-take-all circuits builds assemblies and
trajectories for input sequences, including spoken digits of one speaker, but only with short-term depression and
stochastic winners (Klampfl & Maass 2013, full text); with lateral excitation it approximates HMM learning (Kappel et
al. 2014); spiking HTM adds dendritic predictions, structural plasticity and homeostasis (Bouhadjar et al. 2022).
These give the "chunk" level: units or assemblies for recurring sequences of lower units. None was shown to generalise
words across many talkers. (moderate)

**3.2.7 Cross-modal binding as the teacher.** Infants learn word–object pairs across individually ambiguous scenes at
12–14 months (Smith & Yu 2008). CELL, using co-occurrence of speech segments and object shapes with a short-term
recurrence filter and a mutual-information criterion, found 2.3 times more single-word lexical items than the same
system without vision (Roy 2003). Visually grounded speech models make phones, syllables and words emerge as
side-products (Khorrami & Räsänen 2021, abstract; Peng & Harwath 2022; Peng et al. 2023). In all these the second
modality **acts on the speech side**: by selection (CELL) or by gradient into the speech encoder (VG models). A
joining area that only reads the sound code changes nothing below it. Locally, the same role can be played by
feedback from joining units to sound units: a bias in the competition, or the third factor of 3.2.5, so that tokens
of one word by different voices, met with the same picture, are pulled to the same sound units [I]. Lexical feedback
helps sound categories in theory (Feldman et al. 2013). (moderate for the evidence; weak for the local form)

---

## 4. Infant-scale evidence: how much speech, and which input makes word units possible

### 4.1 Amount

- Children hear about 12,000–15,000 adult words in a 12-hour day, about 1.5–2 h of adult speech audio (earlier report,
  LENA norms). By 10.5 months, when words generalise across talker sex (Houston & Jusczyk 2000), that is roughly
  **500 h**; by 12 months 550–730 h (weak: my arithmetic on those norms).
- **Speech-only models at that scale.** A CPC + k-means + LSTM model trained on 128 h of child-directed Providence
  audio scored 56.8/47.1 on a lexical spot-the-word test (chance 50) and was at chance on syntax; on 1,024 h of
  child-centred long-form recordings it was at chance on both; on 1,024 h of audiobooks it improved strongly. An LSTM
  on phoneme transcripts needed at least 16 h (about 150,000 words) to rise above chance, then gained logarithmically
  (Lavechin et al. 2023, full text). (moderate)
- **With the scene.** After 1,049 h of audio, a grounded model needed only 2–89 word–referent co-occurrences per word
  (8 months' worth at infant naming rates, 50% of namings with the object visible) for word meaning to rise above
  chance (Khorrami & Räsänen 2024). A contrastive model trained on about 61 h of one child's head-camera video with
  transcribed speech (text, not audio) learned many word–referent mappings (Vong et al. 2024, abstract; press release).
  (moderate)
- **The lab contrast:** 2 minutes suffice for TP segmentation of four nonsense words with perfect internal TP
  (Saffran et al. 1996), but not for natural Italian without isolated words (Lew-Williams et al. 2011). (strong)
- Our ladder: 2 h of read captions by about 2,000 voices, i.e. about 0.4% of the infant's hours at 10.5 months, and
  far more voices: infants hear about 5 talkers per common noun, the top talker giving about 64% of tokens
  (Bulgarelli et al. 2021, earlier report). (weak [I])

### 4.2 Isolated words

- About 9% of mothers' utterances to infants are isolated words (7–15% across studies); a child hears about 63 distinct
  isolated word types in the samples; the frequency of hearing a word **in isolation** predicted later production
  while total frequency did not (Brent & Siskind 2001, earlier report; the prediction result is disputed). (moderate)
- Isolated words were necessary for 8–10-month-olds to learn word statistics from natural foreign speech (Lew-Williams
  et al. 2011); familiar words (own name) anchor segmentation at 6 months (Bortfeld et al. 2005); a word familiarised
  in isolation is found in passages at 7.5 months (Jusczyk & Aslin 1995). (moderate)
- Read captions contain almost no isolated words [I].

### 4.3 Infant-directed speech

- Infants segmented a statistically defined stream after infant-directed intonation but not adult-directed
  (Thiessen, Hill & Saffran 2005, abstract); the proposed mechanism is attention. (moderate)
- In a naturalistic corpus, child-directed speech gave segmentation algorithms only a median 3% token-F advantage
  (−2 to +8%), under 1% when matched for utterance and word counts: the gain is mostly short utterances, whose edges are
  word edges (Cristia et al. 2019, full text). (moderate)
- In infant-directed speech, content words are rhythmically more prominent: an oscillator segmenter extracted their
  syllables more accurately than those of function words (Räsänen et al. 2018). (moderate)

### 4.4 Words with their referents in view

- At 6 months the referent of a concrete noun is present and attended in about half the utterances naming it, and more
  co-presence goes with more words understood (r = .39) (Bergelson & Aslin 2017, earlier report). At 7–11 months a
  named object was present 74% of the time when named; learned words were those whose objects were held, large and
  central at the moment of naming (Clerkin & Smith 2022; Suanda et al. 2019; earlier report). (moderate)
- The word–referent link is learned by co-occurrence across scenes (Smith & Yu 2008) and is what grounded models use
  (section 2.1). (moderate)

### 4.5 Talker variability

- Before about 10 months infants store words with the voice (Houston & Jusczyk 2000; their 2003 memory study:
  recognition a day later only for the original talker at 7.5 months, abstract). At 14 months several talkers help
  learn similar words (Rost & McMurray 2009). The natural diet is few voices, one dominant, with variation added
  gradually [I from the above]. (moderate)

---

## Ranked for this learner

Expected effects are my predictions [I], stated so they can be checked; all measured as word ABX across strangers'
voices, the word inside its caption (develop_exam.py, MODE=context), front 0.238, area 1 0.234–0.240.

**1. Reset, not leak: integrate within a stretch by position since its onset, and forget at the edge.**
Ground: theta reset at edges (Giraud & Poeppel 2012), the posterior STG onset zone (Hamilton et al. 2018), a phoneme
code that says time since onset and holds about three at once (Gwilliams et al. 2022), surprise-gated context that is
dropped at boundaries (Chien & Honey 2020), a reset worth up to 50% more syllables recognised (Hovsepyan et al.
2020); every word-discovery system that works has a cut with a size prior (section 2.4).
Expected: the one-stretch area at or below the front (0.20–0.24); the two- and three-stretch areas below area 1 only
for frequent words, and only with item 2, 4 or 5.
Cheap test: on the running stretch path, compare (a) stretch codes built from area 1 by position within the stretch
(first and second half: the current design) with (b) the old leaky trace sampled at the stretch's end, on the same
saved area 1; and swap the trough cut for an 8 Hz damped oscillator on the band envelopes (Räsänen et al. 2018: F
0.74 against 0.69 for minima); score boundary F against word and syllable edges (±50 ms) before any learning.

**2. The joining area as a teacher of the sound areas, not only a reader.**
Ground: cross-situational word learning at 12–14 months (Smith & Yu 2008); objects in view during naming predict
words known (Bergelson & Aslin 2017); grounding makes word segments that masked prediction does not (30.8 against 16.4
boundary F1; Peng & Harwath 2022); CELL 72% against 31% (Roy 2003); lexical feedback improves sound categories
(Feldman et al. 2013).
Expected: for picturable nouns (the COCO object names) ABX below the front (perhaps 0.15–0.20) after a few hours;
function words unchanged.
Cheap test: let the joining area read area 1 or the stretch areas instead of the top area (which is at chance), and
feed its activity back to the stretch area as a small bias in the competition (or as the third factor of item 4).
Split the ABX by COCO nouns against all other words; the split alone, on the brains already saved, tells whether any
word class is already better.

**3. Talker-relative input: adaptation at every area's input.**
Ground: contrast-enhancement normalisation in parabelt cortex, proposed to arise from fatigue and inhibition (Sjerps et
al. 2019); stimulus-specific adaptation from hundreds of ms to tens of seconds (Ulanovsky et al. 2003, 2004); relative
pitch (Tang et al. 2017); within-speaker contrast in CPC (docs/RESEARCH_VOICES.md).
Expected: area 1's speaker ABX rises from 0.30 toward the front's 0.35 or above while its word ABX falls by 0.01–0.03;
no help for the higher areas by itself.
Cheap test: `organic-dev-adapt4096` is running; read area 1's word and speaker ABX together, at birth and at 2 h. The
sign of the speaker change is the test of the mechanism.

**4. Local surprise as a third factor: it cuts the trace and gates learning.**
Ground: three-factor rules with novelty or surprise (Gerstner et al. 2018); STG encodes transition probabilities
(Leonard et al. 2015); newborns and 8-month-olds segment by transitional probability (Teinonen et al. 2009; Saffran et
al. 1996); surprise-gated context fits cortex (Chien & Honey 2020).
Expected: boundaries placed by surprise beat the trough cut at word edges (not at syllable edges); combined with item
1, the two- and three-stretch areas learn chunks that recur across voices; ABX gain 0 to 0.04 for frequent words.
Cheap test, nothing learned in the areas: learn a Hebbian transition matrix between area 1's winners (or the stretch
area's) over the 2 h, compute each moment's surprise (−log of the predicted probability of the next winner) on held-out
speakers, and compare its peaks with word boundaries (boundary F, ±50 ms) against the trough cut.

**5. Lateral sequence learning among stretch units: chunks from recurring runs.**
Ground: STDP in WTA circuits approximates HMM learning (Kappel et al. 2014); recurrent STDP with depression forms
assemblies for spoken items (Klampfl & Maass 2013); recurring syllable-class sequences as word candidates (SylSeg); the
infant's TP segmentation.
Expected: units for frequent two- and three-stretch runs, i.e. frequent words and phrases; across voices only if area 1
and the stretch area are voice-general first (item 3).
Cheap test: count recurring winner sequences of the stretch area that occur by five or more different speakers, and
their purity against the word transcript (a NED-like measure); no new learning needed.

**6. Slowness over the right pairs: trace learning across repetitions, not neighbours.**
Ground: the trace rule and SFA (Földiák 1991; Wiskott & Sejnowski 2002) find what persists (Klampfl & Maass 2010);
interleaving breaks trace learning (Perry et al. 2006); isolated and repeated words in infant input (Brent & Siskind
2001; Lew-Williams et al. 2011); talker variability after a talker-specific start (Houston & Jusczyk 2000; Rost &
McMurray 2009).
Expected: if consecutive stretches share the word (the same picture's five captions by different speakers in a row,
or isolated words repeated), a trace that spans utterances but resets inside them pulls tokens of one word by several
voices together: a few hundredths on repeated words.
Cheap test: reorder the diet so the five captions of each picture follow each other, against a shuffled order, same
2 h; or cut isolated words from captions and present each a few times by different voices.

**7. A local predictive term in each area.**
Ground: LPL (63.2% against 27.0% without the predictive term; Halvagal & Zenke 2023); CLAPP on speech (61.7% phones
against 64.3% for backpropagated CPC; Illing et al. 2021); local predictive coding (Whittington & Bogacz 2017).
Expected: the higher areas stop falling below their own birth value; the largest long-run effect of all, but the most
work and not certain with a single inhibitory unit.
Cheap test: in the stretch area, a dendritic prediction of the next stretch's area-1 code learned by a local delta rule;
use its error as item 4's third factor first, as a learning term only if that helps. Contrast within a speaker's own
utterance, never across speakers (docs/RESEARCH_VOICES.md, CPC negatives).

**8. Decorrelation and frequency control in the competition.**
Ground: anti-Hebbian lateral decorrelation (Földiák 1990); code collapse without decorrelation (Halvagal & Zenke 2023);
quantisers spend units in proportion to input frequency (Cottrell et al. 1998).
Expected: small (0.01–0.02) but cheap; mainly fewer units on pauses and the commonest words.
Cheap test: on saved brains, the share of units whose best words are pauses or the 20 most frequent words, unit-usage
entropy, and ABX split into frequent and rare words.

**Two checks that are not mechanisms.** Read the slow areas at word offset plus one time constant, and at the word's
centre, beside the span average (section 0). And keep the amount in view: 2 h is about 0.4% of an infant's hearing at
the age of voice-general words, so a null at 2 h is weak evidence against any mechanism above.

---

## Not verified, left out, or uncertain

- PMC pages refused automated reading several times; Norman-Haignere et al. 2022 and 2025, Hamilton et al. 2018,
  Giraud & Poeppel 2012, Tang et al. 2017 and Houston & Jusczyk 2000 were read only as abstracts or through other
  papers.
- The EnvMin and oscillator figures for English IDS in Räsänen et al. 2018 sit in tables that did not convert to text;
  only the averages quoted in its text and the Estonian table reproduced by Peng et al. 2023 are used.
- No study was found that applies SFA or trace learning to running speech and reports phone or word discrimination;
  the claim that slowness in speech favours voice and sentence is my inference.
- No speech benchmark of HTM by its authors was found; the TIMIT figures in hardware papers were not checked.
- The local forms proposed for items 2, 4 and 7 have no published speech result I could find; they are designs, not
  findings.
- Not read: Rao & Ballard 1999, Elman 1990, DeSieno 1988, the CPC, wav2vec 2.0 and HuBERT papers themselves (their
  numbers are from the challenge papers), the ACORNS NMF models (Driesen, ten Bosch & Van hamme 2009, listed only),
  Faraji et al. 2014 and the surprise-gated spiking model found in a search (page blocked), Johnson et al. 2014 on
  utterance edges, the Dupoux 2018 roadmap's input estimate (not in the abstract).
- The context-dilution percentages assume a 300 ms word and equal weight of three lags; the real trace weighting in
  organic/develop.py was not re-derived.

## References

- Bartunov S, et al. (2018). Assessing the scalability of biologically-motivated deep learning algorithms and
  architectures. NeurIPS. **earlier report** (docs/RESEARCH_SCALE.md)
- Bergelson E, Aslin RN (2017). Nature and origins of the lexicon in 6-mo-olds. PNAS 114. **earlier report**
  (docs/RESEARCH_CHILDHOOD_INPUT.md)
- Bergelson E, Swingley D (2012). At 6–9 months, human infants know the meanings of many common nouns. PNAS 109.
  **earlier report**
- Bortfeld H, Morgan JL, Golinkoff RM, Rathbun K (2005). Mommy and me: familiar names help launch babies into
  speech-stream segmentation. Psychol Sci 16:298–304. **abstract**
- Bouhadjar Y, Wouters DJ, Diesmann M, Tetzlaff T (2022). Sequence learning, prediction, and replay in networks of
  spiking neurons. PLoS Comput Biol 18:e1010233. **abstract**
- Brent MR, Siskind JM (2001). The role of exposure to isolated words in early vocabulary development. Cognition
  81:B33–B44. **earlier report**
- Bulgarelli F, Mielke J, Bergelson E (2021). Quantifying talker variability in North-American infants' daily input.
  Cogn Sci 46:e13075. **earlier report**
- Chien HYS, Honey CJ (2020). Constructing and forgetting temporal context in the human cerebral cortex. Neuron 106.
  **full text** (model and forgetting sections)
- Cho CJ, Mohamed A, Li SW, Black AW, Anumanchipalli GK (2023; ICASSP 2024). SD-HuBERT: sentence-level
  self-distillation induces syllabic organization in HuBERT. arXiv 2310.10803. **full text** (Table 1)
- Clerkin EM, Smith LB (2022). Real-world statistics at two timescales and a mechanism for infant learning of object
  names. PNAS 119. **earlier report**
- Cottrell M, Fort JC, Pagès G (1998). Theoretical aspects of the SOM algorithm. Neurocomputing 21; arXiv 0704.1696.
  **secondary** (search summary of the paper)
- Cristia A, Dupoux E, Bernstein Ratner N, Soderstrom M (2019). Segmentability differences between child-directed and
  adult-directed speech: a systematic test with an ecologically valid corpus. Open Mind 3. **full text**
- Cui Y, Ahmad S, Hawkins J (2016). Continuous online sequence learning with an unsupervised neural network model.
  Neural Comput 28:2474–2504. **abstract**
- DeWitt I, Rauschecker JP (2012). Phoneme and word recognition in the auditory ventral stream. PNAS 109. **abstract**
- Ding N, Melloni L, Zhang H, Tian X, Poeppel D (2016). Cortical tracking of hierarchical linguistic structures in
  connected speech. Nat Neurosci 19:158–164. **abstract**
- Dunbar E, Cao XN, Benjumea J, Karadayi J, Bernard M, Besacier L, Anguera X, Dupoux E (2017). The Zero Resource
  Speech Challenge 2017. ASRU; arXiv 1712.04313. **full text** (Tables 2–3)
- Dunbar E, Hamilakis N, Dupoux E (2022). Self-supervised language learning from raw audio: lessons from the Zero
  Resource Speech Challenge. IEEE J Sel Top Signal Process 16:1211–1226. **full text** (most of it)
- Feldman NH, Griffiths TL, Goldwater S, Morgan JL (2013). A role for the developing lexicon in phonetic category
  acquisition. Psychol Rev 120:751–778. **abstract**
- Fló A, et al. (2022). Sleeping neonates track transitional probabilities in speech but only retain the first
  syllable of words. Sci Rep 12. **abstract** (search summary)
- Földiák P (1990). Forming sparse representations by local anti-Hebbian learning. Biol Cybern 64:165–170.
  **abstract**
- Földiák P (1991). Learning invariance from transformation sequences. Neural Comput 3:194–200. **abstract**
- Formisano E, De Martino F, Bonte M, Goebel R (2008). "Who" is saying "what"? Brain-based decoding of human voice and
  speech. Science 322. **abstract**; **press release**
- Gerstner W, Lehmann M, Liakoni V, Corneil D, Brea J (2018). Eligibility traces and plasticity on behavioral time
  scales: experimental support of neoHebbian three-factor learning rules. Front Neural Circuits 12:53. **abstract**
- Giraud AL, Poeppel D (2012). Cortical oscillations and speech processing: emerging computational principles and
  operations. Nat Neurosci 15:511–517. **abstract** (with later papers describing it)
- Gwilliams L, King JR, Marantz A, Poeppel D (2022). Neural dynamics of phoneme sequences reveal position-invariant
  code for content and order. Nat Commun 13:6606. **full text** (first 100,000 characters)
- Halvagal MS, Zenke F (2023). The combination of Hebbian and predictive plasticity learns invariant object
  representations in deep sensory networks. Nat Neurosci 26:1906–1915. **full text** (bioRxiv v3, first half)
- Hamilton LS, Edwards E, Chang EF (2018). A spatial map of onset and sustained responses to speech in the human
  superior temporal gyrus. Curr Biol 28. **secondary** (later papers citing it)
- Houston DM, Jusczyk PW (2000). The role of talker-specific information in word segmentation by infants. J Exp
  Psychol Hum Percept Perform 26. **abstract**; Houston DM, Jusczyk PW (2003). Infants' long-term memory for the sound
  patterns of words and voices. J Exp Psychol Hum Percept Perform 29. **abstract**
- Hovsepyan S, Olasagasti I, Giraud AL (2020). Combining predictive coding and neural oscillations enables online
  syllable recognition in natural speech. Nat Commun 11. **full text** (bioRxiv preprint, first part)
- Hyafil A, Fontolan L, Kabdebon C, Gutkin B, Giraud AL (2015). Speech encoding by coupled cortical theta and gamma
  oscillations. eLife 4:e06213. **full text** (first half)
- Illing B, Gerstner W, Brea J (2019). Biologically plausible deep learning — but how far can we go with shallow
  networks? Neural Netw 118. **earlier report**
- Illing B, Ventura J, Bellec G, Gerstner W (2021). Local plasticity rules can learn deep representations using
  self-supervised contrastive predictions. NeurIPS; arXiv 2010.08262. **full text** (audio section)
- Journé A, Rodriguez HG, Guo Q, Moraitis T (2023). Hebbian deep learning without feedback. ICLR. **earlier report**
- Jusczyk PW, Aslin RN (1995). Infants' detection of the sound patterns of words in fluent speech. Cogn Psychol 29.
  **secondary** (later papers)
- Kamper H (2023). Word segmentation on discovered phone units with dynamic programming and self-supervised scoring.
  IEEE/ACM TASLP; arXiv 2202.11929. **abstract**
- Kamper H, Elsner M, Jansen A, Goldwater S (2015). Unsupervised neural network based feature extraction using weak
  top-down constraints. ICASSP. **secondary** (search summary; see docs/RESEARCH_VOICES.md)
- Kamper H, Livescu K, Goldwater S (2017). An embedded segmental K-means model for unsupervised segmentation and
  clustering of speech. ASRU; arXiv 1703.08135. **full text**
- Kappel D, Nessler B, Maass W (2014). STDP installs in winner-take-all circuits an online approximation to hidden
  Markov model learning. PLoS Comput Biol 10:e1003511. **abstract**
- Khorrami K, Räsänen O (2021). Can phones, syllables, and words emerge as side-products of cross-situational
  audiovisual learning? A computational investigation. Lang Dev Res 1; arXiv 2109.14200. **abstract**
- Khorrami K, Räsänen O (2024). A model of early word acquisition based on realistic-scale audiovisual naming events.
  arXiv 2406.05259. **full text** (first 100,000 characters)
- Klampfl S, Maass W (2010). A theoretical basis for emergent pattern discrimination in neural systems through slow
  feature extraction. Neural Comput 22:2979–3035. **abstract**
- Klampfl S, Maass W (2013). Emergence of dynamic memory traces in cortical microcircuit models through STDP. J
  Neurosci 33. **full text** (first 100,000 characters)
- Lavechin M, et al. (2023). BabySLM: language-acquisition-friendly benchmark of self-supervised spoken language
  models. Interspeech; arXiv 2306.01506. **full text**
- Leonard MK, Bouchard KE, Tang C, Chang EF (2015). Dynamic encoding of speech sequence probability in human temporal
  cortex. J Neurosci 35:7203–7214. **abstract**
- Lerner Y, Honey CJ, Silbert LJ, Hasson U (2011). Topographic mapping of a hierarchy of temporal receptive windows
  using a narrated story. J Neurosci 31. **abstract**
- Lew-Williams C, Pelucchi B, Saffran JR (2011). Isolated words enhance statistical language learning in infancy. Dev
  Sci 14. **abstract**
- Lillicrap TP, Cownden D, Tweed DB, Akerman CJ (2016). Random synaptic feedback weights support error backpropagation
  for deep learning. Nat Commun 7:13276. **abstract**
- Malan S, van Niekerk B, Kamper H (2025). Should top-down clustering affect boundaries in unsupervised word
  discovery? arXiv 2507.19204. **full text** (in part)
- Mesgarani N, Cheung C, Johnson K, Chang EF (2014). Phonetic feature encoding in human superior temporal gyrus.
  Science 343:1006–1010. **full text** (author manuscript)
- Nguyen TA, de Seyssel M, Rozé P, Rivière M, Kharitonov E, Baevski A, Dunbar E, Dupoux E (2020). The Zero Resource
  Speech Benchmark 2021: metrics and baselines for unsupervised spoken language modeling. arXiv 2011.11588. **full
  text** (Tables 4–5)
- Norman-Haignere SV, et al. (2022). Multiscale temporal integration organizes hierarchical computation in human
  auditory cortex. Nat Hum Behav 6. **abstract**
- Norman-Haignere SV, et al. (2025). Temporal integration in human auditory cortex is predominantly yoked to absolute
  time, not structure duration. Nat Neurosci 28:2356–2365. **abstract**; **press release**
- Overath T, McDermott JH, Zarate JM, Poeppel D (2015). The cortical analysis of speech-specific temporal structure
  revealed by responses to sound quilts. Nat Neurosci 18. **abstract**; **press release**
- Park AS, Glass JR (2008). Unsupervised pattern discovery in speech. IEEE Trans Audio Speech Lang Process 16.
  **abstract**
- Pasad A, Chien CM, Settle S, Livescu K (2024). What do self-supervised speech models know about words? TACL; arXiv
  2307.00162. **full text** (sections 3 and 5)
- Peng P, Harwath D (2022). Word discovery in visually grounded, self-supervised speech models. Interspeech; arXiv
  2203.15081. **full text**
- Peng P, Li SW, Räsänen O, Mohamed A, Harwath D (2023). Syllable discovery and cross-lingual generalization in a
  visually grounded, self-supervised speech model. Interspeech; arXiv 2305.11435. **full text**
- Perry G, Rolls ET, Stringer SM (2006). Spatial vs temporal continuity in view invariant visual object recognition
  learning. Vision Res 46. **secondary** (search summary)
- Räsänen O, Doyle G, Frank MC (2015). Unsupervised word discovery from speech using automatic segmentation into
  syllable-like units. Interspeech. **abstract**
- Räsänen O, Doyle G, Frank MC (2018). Pre-linguistic segmentation of speech into syllable-like units. Cognition
  171:130–150. **full text**
- Rost GC, McMurray B (2009). Speaker variability augments phonological processing in early word learning. Dev Sci
  12:339–349. **secondary** (later replications)
- Roy D (2003). Grounded spoken language acquisition: experiments in word learning. IEEE Trans Multimedia 5(2).
  **full text**; Roy DK, Pentland AP (2002). Learning words from sights and sounds: a computational model. Cogn Sci
  26. **abstract**
- Saffran JR, Aslin RN, Newport EL (1996). Statistical learning by 8-month-old infants. Science 274:1926–1928.
  **abstract**
- Sjerps MJ, Fox NP, Johnson K, Chang EF (2019). Speaker-normalized sound representations in the human auditory
  cortex. Nat Commun 10:2465. **full text** (first 100,000 characters)
- Smith L, Yu C (2008). Infants rapidly learn word-referent mappings via cross-situational statistics. Cognition
  106:1558–1568. **abstract**
- Suanda SH, Barnhart M, Smith LB, Yu C (2019). The signal in the noise: the visual ecology of parents' object naming.
  Infancy 24:455. **earlier report**
- Tang C, Hamilton LS, Chang EF (2017). Intonational speech prosody encoding in the human auditory cortex. Science
  357:797–801. **abstract**; **press release**
- Teinonen T, Fellman V, Näätänen R, Alku P, Huotilainen M (2009). Statistical language learning in neonates revealed
  by event-related brain potentials. BMC Neurosci 10:21. **abstract**
- Thiessen ED, Hill EA, Saffran JR (2005). Infant-directed speech facilitates word segmentation. Infancy 7:53–71.
  **abstract**
- Ulanovsky N, Las L, Nelken I (2003). Processing of low-probability sounds by cortical neurons. Nat Neurosci
  6:391–398. **abstract**; Ulanovsky N, Las L, Farkas D, Nelken I (2004). Multiple time scales of adaptation in
  auditory cortex neurons. J Neurosci 24:10440–10453. **abstract**
- Vong WK, Wang W, Orhan AE, Lake BM (2024). Grounded language acquisition through the eyes and ears of a single child.
  Science 383:504–511. **abstract**; **press release**
- Whittington JCR, Bogacz R (2017). An approximation of the error backpropagation algorithm in a predictive coding
  network with local Hebbian synaptic plasticity. Neural Comput 29:1229–1262. **abstract**
- Wiskott L, Sejnowski TJ (2002). Slow feature analysis: unsupervised learning of invariances. Neural Comput
  14:715–770. **abstract**
- Listed only (methods named, numbers not taken from them): van den Oord A, Li Y, Vinyals O (2018), CPC, arXiv
  1807.03748; Baevski A, et al. (2020), wav2vec 2.0, NeurIPS; Hsu WN, et al. (2021), HuBERT, IEEE/ACM TASLP; Jansen A,
  Van Durme B (2011), efficient spoken term discovery, ASRU (via Dunbar et al. 2017); Mermelstein P (1975), automatic
  segmentation of speech into syllabic units, JASA (via Räsänen et al. 2018); Rytting CA, Brew C, Fosler-Lussier E
  (2010) (via Räsänen et al. 2018).
