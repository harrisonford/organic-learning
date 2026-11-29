# Tolerance to who is speaking: what machine speech and biology do that we have not tried (literature survey, 2026-11-29)

Asked for after the page exam and the front-end lab of 2026-11-28/29. The measure everything here is aimed at:
single spoken words by 600 strangers (Speech Commands, ten words, sixty speakers each); is the nearest clip by
another speaker the same word (chance 0.10)? Measured so far: the cochlea's pattern in time (8 equal spans of 64
bands) 0.54; each band's mean over the clip removed 0.59; each moment's spectrum over its own level plus smoothing
over 5 bands 0.75 (nothing learned); comparing at the best shift of 1–5 bands along frequency, nothing beyond the
smoothing; the learned code 0.47–0.53; the winner-take-all sound units 0.19–0.22. The raised brain: its own reader
0.52, strangers' sentences 0.21, strangers' single words at chance; a diet of single words said with the thing in
view by many strangers lifts strangers' single words to 0.64.

Made by a search agent with generic queries only (paper titles, authors, topics; nothing from this machine). Not
yet read by a person.

**How to read it.** Same conventions as RESEARCH_PAGE_GAP.md.
- Strength of each answer: **established** (replicated, in reviews), **likely** (a few consistent studies, or solid
  engineering practice without direct biology), **contested** (studies disagree, or a proposal).
- **[I]** marks my inference from the literature to this learner; "my arithmetic" marks a number I computed;
  "predicted" marks a direction I expect on the measure, said before any run.
- Every reference at the end says how it was opened this session: **full text** (and what I checked in it),
  **abstract** (Europe PMC, arXiv or Crossref record with abstract), **listing** (bibliographic record only),
  **search summary** (only a search engine's summary), or **memory** (not opened). A number in the text comes from
  a full text or an abstract unless it says "from memory".
- It adds to RESEARCH_PAGE_GAP.md sections A–C and RESEARCH_OWN_VOICE.md and does not repeat them. Already there and
  not repeated: what differs between talkers (pitch, tract length, the rest) and the 80/90% formant split; where in
  the pathway normalisation happens; Ladefoged–Broadbent, Sjerps et al., Watkins & Makin, Stilp as findings; talker
  adaptation in about 0.6 s; infant development across voices; why variability helps a learner with something held
  constant (Rost & McMurray, Apfelbaum & McMurray); the thirty-voices collapse; and the six mechanisms C1–C6 (per-band
  gain and contrast adaptation; contrast with what came before; relative coding across frequency; tolerance to a
  tonotopic shift; the trace rule; a teacher from the other sense). Where this report touches one of those it says
  what is new: a concrete algorithm, a number from machine speech, or a test the lab has not run.

## Short answer

1. **The front end is no longer where strangers are lost; the learned stages are.** The cochlea alone, normalised,
   gives 0.75; the learned code reading it gives 0.47–0.53 and the units 0.19–0.22. Machine speech finds the same
   order of losses and has numbers for it: hard clustering of even a good self-supervised code raises the
   across-speaker discrimination error by 60–100% (4.18 → 8.26), and more clusters cost across speakers most (14.2%
   error at 50 units, 27.2% at 2,000). The two cheapest remedies there are also biological in spirit: **normalise
   per talker before you discretise** (per-utterance standardisation lowers the clustered across-speaker error from
   8.26 to 6.56 while barely changing the continuous code) and **keep the code graded** (Gaussian posteriorgrams
   took multi-speaker word clusters from 9% to 79% purity on 580 TIMIT talkers).
2. **Self-supervised speech models do not discard the speaker by themselves.** CPC classifies 251 speakers at 97.4%
   from the same code that gives 64.6% phones; HuBERT reaches 81.4% speaker identification. Speaker information is
   strongest in the lower layers (WavLM's weight analysis), phonetic information peaks in the middle (wav2vec 2.0
   base, layers 6–7), and in CPC and APC it lies in a subspace nearly orthogonal to the phonetic one, which can be
   projected out using only per-speaker means and works on unseen speakers. The removal that works best was learned
   from *pairs that share content across voices*: same-word pairs found by time warping halve the across-speaker
   error over MFCCs (28.1 → 17.9 English), and voice-converted copies of the same utterance (ContentVec) cut speaker
   identification by about a third.
3. **What the contrast is taken against decides what is learned.** In CPC, drawing the "wrong" examples only from
   other speakers' utterances costs 7 points of phone accuracy (57.3 against 64.6–65.5) [I: the code can then win
   by telling voices apart]. A competitive learner whose units compete across thirty voices is in that position
   (RESEARCH_PAGE_GAP A7). Competition and learning should run on the talker-relative signal.
4. **Biology offers four untried front-end mechanisms with good evidence:** spectro-temporal modulation filtering
   (speech is intelligible from modulations below about 4 cycles/kHz and 1–7 Hz, while the 3–7 cycles/kHz band
   carries female pitch and gender, so a modulation low-pass removes voice and keeps words); onset, offset and
   envelope-landmark channels (a cortical zone marks local maxima of the envelope's rate of rise, which cue syllable
   nuclei); per-band automatic gain control on several time scales (PCEN cut false rejections by about 14 points
   absolute in far-field keyword spotting); and time-warp tolerance (rate normalisation is a robust perceptual fact;
   its oscillatory mechanism is contested). The medial olivocochlear efferents and formant-ratio codes are weaker
   or contested leads.
5. **A first-order point about this cochlea [my arithmetic].** Its loudness is energy to the power 0.3, not a
   logarithm, so a microphone's or a talker's fixed spectral colouring stays a *multiplicative* factor per band;
   subtracting a band's mean does not remove it, dividing by it or subtracting in the log domain does. Its 5-band
   smoothing is 110 Hz wide at 200 Hz and 800 Hz wide at 3 kHz: too narrow to remove the harmonics of high voices
   at low frequencies, wider than needed above 2 kHz.
6. **The ranked ten (section 3):** talker-relative normalisation from the talker's other speech, at every learned
   stage; graded units after normalisation; same-referent pairs that teach what to ignore; projecting out a learned
   talker subspace; time-warp tolerance; spectro-temporal modulation filters with phase-free pooling; onset and
   peakRate channels; synthetic or mirrored second voices as pairs; multi-time-scale gain control; relative codes and
   a per-talker warp on a logarithmic axis. Nine of them can be tested on the front-end lab in minutes with nothing
   learned or with a few hundred lines of local learning, on speakers and words disjoint from the 600 test clips.

---

## 0. What the numbers already say, read against the literature [I]

- **Where the 0.75 is lost.** The learned cortex and relay were raised on one voice and read a front end that kept
  the voice. The childhood with the normalising front end moved its own reader from 0.52 to 0.59 and strangers by
  0.02–0.03 only: a front end that makes strangers alike is largely undone by what is learned after it. This is the
  SSL finding in small: normalisation and pairing matter most *before and at* the discrete stage.
- **Why one winner per stretch is the floor.** A ten-word set with one or two stretches per word gives one or two
  symbols per clip; a symbol carries at most log2(K) bits and none of the graded similarity that nearest-neighbour
  matching uses. ZeroSpeech's own numbers (section 1.1) put a cost of 60–100% on discretising a code that was already
  speaker-tolerant.
- **A diagnostic not yet run: speaker attraction.** The lab draws one clip per speaker and word, and speakers recur
  across words. Count, among the errors, how often the nearest clip is *the same speaker saying another word*. That
  share is a direct reading of residual voice in the code, and every mechanism below should lower it. A cleaner
  version: a set of speakers who said all ten words; report within-speaker and across-speaker same-word rates side by
  side (the ABX convention).
- **Held-out words for anything learned.** Every transform estimated from data (sections 3.3, 3.4) must be estimated
  on speakers *and* words outside the 600 clips (Speech Commands has 35 words; the other 25 and their speakers are
  free), or a gain may be the transform memorising the ten words.

---

## 1. State of the art in machine speech, and what has a biological counterpart

### 1.1 Self-supervised speech models: where speaker information goes

**Answer.** They keep the speaker. Speaker identity is linearly decodable from their codes at near-supervised level;
it lives mostly in the lower layers and in a low-dimensional subspace; phonetic information peaks in middle layers.
Discretising their codes costs most across speakers. **Established** (several models, several groups).

- *CPC* (van den Oord, Li & Vinyals 2018, full text): an encoder predicts the code 10–200 ms ahead by telling the true
  future from sampled others. On 251 LibriSpeech speakers a linear readout gives 64.6% phones (MFCC 39.7, supervised
  74.6) and 97.4% speaker identity (MFCC 17.6, supervised 98.5). "CPCs capture both speaker identity and speech
  contents." Ablation of where the wrong examples come from (phone accuracy): mixed speakers 64.6, same speaker 65.5,
  mixed speakers excluding the current utterance 57.3, same speaker excluding it 64.6, current utterance only 65.2.
  [I] When the alternatives can only come from other voices, voice identity solves the task and the code spends
  itself on it.
- *wav2vec 2.0* (Baevski et al. 2020, abstract): masked contrastive learning; 10 minutes of labels after 53k hours of
  unlabelled speech give 4.8/8.2 word error. Layer analysis (Pasad, Chou & Livescu 2021, full text): the transformer
  layers behave like an autoencoder (they move away from the input and the deepest come back toward it); the
  hierarchy runs acoustic → phonetic → word identity → meaning; phonetic information is "most salient around layer
  6–7" in the base model; fine-tuning changes the top layers most.
- *HuBERT* (Hsu et al. 2021, full text): predicts, at masked frames only, the cluster labels of an earlier model,
  starting from k-means on MFCCs. Cluster quality as phone-normalised mutual information: MFCC k-means 0.25 (100
  clusters) to 0.29 (500); layer 6 of the first HuBERT iteration 0.56–0.68. Phone purity of MFCC clusters only 0.34.
  Predicting only masked frames is what makes poor targets usable: with MFCC clusters as targets, word error 17.9%
  when the loss is on masked frames and 96.4% when it is on unmasked frames.
- *data2vec* (Baevski et al. 2022, abstract): a student predicts the teacher's contextual representations of the
  whole input from a masked view. Same family; nothing specific about speakers in what I read.
- *WavLM* (Chen et al. 2022, full text): HuBERT plus simulated noisy and overlapped input (a second utterance from
  the batch mixed into less than half of the primary one), predicting the main speaker's content. Weight analysis on
  the SUPERB tasks: "the bottom layers contribute more to speaker-related tasks ... for ASR, phoneme recognition ...
  the top layers are more important"; in the large models the middle layers carry most of the speaker tasks.
- *How much speaker remains:* HuBERT "can achieve a speaker identification accuracy of up to 81.4% on the SUPERB
  benchmark" (as stated in Qian et al. 2022, full text).
- *ABX across and within speakers* (Nguyen et al. 2020, full text, LibriSpeech dev-clean / dev-other):

  | code | within | across |
  |---|---|---|
  | MFCC | 10.95 / 13.55 | 20.94 / 29.4 |
  | CPC-small | 6.24 / 8.48 | 8.17 / 13.55 |
  | CPC-small + k-means 50 (one-hot) | 10.26 / 14.24 | 14.17 / 21.26 |
  | CPC-big | 3.41 / 4.85 | 4.18 / 7.64 |
  | CPC-big + k-means 50 | 6.38 / 10.22 | 8.26 / 14.86 |

  Clustering "yields an increase in error of between 60–100%". Number of units (CPC-small, dev-clean, within /
  across): 20 → 11.3 / 14.5; 50 → 10.3 / 14.2; 200 → 12.5 / 16.8; 500 → 13.4 / 19.9; 2,000 → 17.0 / 27.2. The
  across/within ratio grows from 1.4 to 1.6 with more units (my arithmetic).

**Biological counterpart.** The layer order matches the cortical one in two large comparisons: wav2vec 2.0 trained on
600 hours aligns with the speech hierarchy in fMRI of 412 listeners (Millet et al. 2022, abstract); deeper layers of
self-supervised models predict higher-order auditory cortex and align with phonemic and syllabic structure, from the
auditory nerve up (Li et al. 2023, abstract). Primary cortex mixes pitch, timbre and location (Bizley et al. 2009, in
RESEARCH_PAGE_GAP) as the lower layers mix speaker and content. The brain, like these models, keeps the voice; it
does not seem to destroy it but to represent it separately (Formisano et al. 2008, in RESEARCH_PAGE_GAP; separate
voice-selective regions, Belin et al. 2000, from memory). **Likely.**

**For a local-rule system [I].** None of these models is tolerant to the speaker without help; the help that worked
is in 1.2 and 1.6. The transferable lessons are small: compete and contrast within a voice (CPC ablation); predict
the hidden from its context (HuBERT's masked frames) rather than the visible; and keep the discrete stage late,
graded and small.

### 1.2 Removing the speaker without labels: standardisation and the speaker subspace

**Answer.** Per-utterance (or per-speaker) mean and variance normalisation removes most *linearly* decodable speaker
information and helps clustered codes most. Projecting out the directions in which speakers' means differ does a
little better and generalises to unseen speakers. **Likely** (two groups, consistent).

- *Standardisation* (van Niekerk, Nortje, Baas & Kamper 2021, full text): "subtracting the mean and scaling to unit
  variance" over an utterance or a speaker's utterances. Linear speaker identification 93.4% → 14.8%, gender 96.7%
  → 55.3%, phones 75.7% → 77.0%. A non-linear probe still finds the speaker at 89.0%. ABX across speakers on the
  continuous code 4.18 → 4.12 (small); on the k-means-50 units 8.26 → 6.56 and 14.86 → 12.79 ("more than 13%
  relative"). Cluster quality (dev-clean) homogeneity 0.477 → 0.517.
- *Speaker subspace* (Liu, Tang & Goldwater 2023, full text): average each speaker's frames, run principal component
  analysis over the speaker means, project every frame orthogonally to the top directions, z′ = z − Σ(zᵀv)v. Speaker
  labels are needed only to find the subspace. Unseen speakers (subspace from train-clean-100: 57 directions for
  CPC-big at 98% of the variance, 36 for CPC-small at 95%), across-speaker ABX original / utterance-centred /
  collapsed: CPC-big 4.11 / 4.03 / 3.80; CPC-small 8.10 / 7.26 / 6.91; APC 9.83 / 9.01 / 9.24 (the one exception).
  "Collapsing too many directions causes overfitting." A follow-up finds the speaker and phonetic subspaces nearly
  orthogonal in all six models tested (Mohamed et al. 2024, search summary).
- *Instance normalisation* in voice conversion: normalising each channel over time without learned affine parameters
  separates content from speaker well enough to convert to speakers never seen in training (Chou, Yeh & Lee 2019,
  abstract).

**Biological counterpart.** Adaptation to the mean and variance of recent input at every station (Dean, Harper &
McAlpine 2005; Willmore & King 2023: both in RESEARCH_PAGE_GAP), and extrinsic, talker-relative normalisation in
perception and in human cortex (same). That a *subspace* is learned and subtracted has no direct evidence. Mean
subtraction is **established** biology; the subspace is a **proposal**.

### 1.3 Front ends: automatic gain control, mean normalisation, temporal filtering

- *PCEN, per-channel energy normalisation* (Wang et al. 2017, full text). For filterbank energy E(t,f):
  M(t,f) = (1 − s)·M(t−1,f) + s·E(t,f); PCEN(t,f) = (E/(ε + M)^α + δ)^r − δ^r, with s = 0.025 (a 40-frame time
  constant at 10 ms), α = 0.98, δ = 2, r = 0.5, ε = 10⁻⁶. The first factor is a feed-forward AGC per channel that
  "emphasizes changes relative to recent spectral history and adapts to channel effects including loudness"; the
  offset δ gives a flat start like spectral subtraction. On re-recorded far-field keyword spotting at 0.1 false
  alarms per hour, false rejections fall "by about 14% absolute over log-mel with multi-loudness training"; RASTA was
  tried and "inferior (not shown)". Trained with four smoothers (s = 0.015, 0.02, 0.04, 0.08), the learned weights
  went mostly to the slowest and the fastest, and two fixed smoothers did about as well as the fully trained version.
  A later analysis says PCEN Gaussianises magnitudes and decorrelates frequency bands in natural recordings
  (Lostanlen et al. 2019, search summary).
- *Cepstral mean and variance normalisation*: per-segment normalisation of cepstral features for noise and channel
  robustness (Viikki & Laurila 1998, listing; the procedure from memory). In the log or cepstral domain a fixed
  channel is an added constant, which is why mean subtraction removes it there. *Per-talker z-scoring of formants*
  (Lobanov 1971, listing) is the phonetics twin and was among the best procedures in Adank et al. 2004 (in
  RESEARCH_PAGE_GAP).
- *RASTA* (Hermansky & Morgan 1994, listing; content from memory): a band-pass filter on each channel's log
  trajectory over time, passing roughly 1–12 Hz, which removes slow channel colouring and fast jitter. Hermansky's
  argument for building recognisers on human temporal processing (Hermansky 1998, listing) is the same idea.

**Biological counterpart.** Gain control at every station with time constants that lengthen upward (in
RESEARCH_PAGE_GAP A2); contrast gain control in ferret cortex "over timescales of ∼100 ms", mainly from contrast near
each neuron's preferred frequency (Rabinowitz et al. 2011, abstract); a cochlear model with a coupled AGC is the
engineering form closest to the ear (Lyon 2011, abstract). **Established** biology; PCEN's benefit is **established**
for far-field keyword spotting, untested here.

### 1.4 Warping and augmentation

- *Vocal-tract length normalisation*: one warp factor per talker (Lee & Rose 1998, in RESEARCH_PAGE_GAP; 20%
  relative); a parametric version from the talker's median third formant (Eide & Gish 1996, memory). In ZeroSpeech
  2017 an unsupervised linear VTLN on MFCCs was worth about 0.8 points of across-speaker error (12.5 → 11.7; Dunbar
  et al. 2017, full text, section 1.6).
- *Perturbation as augmentation*: random warp 0.9–1.1 per utterance (VTLP; Jaitly & Hinton 2013, in
  RESEARCH_PAGE_GAP); speed perturbation by 0.9, 1.0 and 1.1, which changes rate, pitch and formants together, gave
  4.3% average relative improvement on four tasks (Ko et al. 2015, search summary).
- *ContentVec* (Qian et al. 2022, full text): a HuBERT whose student sees two transformed copies of each utterance and
  must give the same code for both, with wrong examples drawn from other frames *of the same utterance*. The
  transform: all formants scaled by ρ1, F0 by ρ2, both from U[1, 1.4] and inverted with probability 0.5, then a random
  equaliser for the channel. Also, the predictor is given a speaker embedding "so that the students do not have to
  carry the speaker information themselves". Speaker identification falls by up to 36% relative to the iterated
  HuBERT, with content tasks kept or improved.
- *SpecAugment* (Park et al. 2019, abstract): time warping, masking of frequency channels and of time steps;
  LibriSpeech test-other 6.8% without a language model (prior hybrid best 7.5%). A regulariser for backprop training;
  not about speakers in particular.

**Biological counterpart.** Listeners generalise across tract lengths far outside experience (Smith et al. 2005, in
RESEARCH_PAGE_GAP); a scale transform is proposed and **contested**. Augmentation has no direct biological
counterpart; the nearest natural source of "the same word in a different vocal tract within seconds" is the
infant's own imitation and the caregiver's imitation of the infant (section 2.10). SpecAugment: none known.

### 1.5 Speaker spaces as something to subtract

- *i-vectors and x-vectors* (Dehak et al. 2011; Snyder et al. 2018; both memory): a fixed-length vector per
  utterance that summarises the talker and channel, from a factor model of GMM statistics or a network's pooled
  hidden layer. Appended to a recogniser's input per speaker, i-vectors gave about 10% relative improvement (Saon et
  al. 2013, as reported second-hand in a search snippet; not opened).
- *Nuisance attribute projection and within-class covariance normalisation* (Solomonoff, Campbell & Boardman 2005;
  Hatch, Kajarekar & Stolcke 2006; both memory): in speaker recognition, estimate the directions in which the *same
  speaker* varies across sessions and channels and project or whiten them away. Read in reverse for words, this is
  section 3.3: estimate the directions in which the same word varies across speakers and remove them.
- *LHUC* (Swietojanski, Li & Renals 2016, abstract): one learned amplitude per hidden unit per speaker, adapted
  without labels; 5–23% relative error reduction on four benchmarks with 270 test speakers.
- *Adversarial speaker removal* (Meng et al. 2018, abstract): a speaker classifier on the code, its gradient reversed;
  4.99% relative improvement on CHiME-3. Needs gradients through the encoder.

**Biological counterpart.** A model of "who is talking now" that conditions the interpretation (Kleinschmidt & Jaeger
2015, in RESEARCH_PAGE_GAP): **likely** as a computational account. A per-unit gain set per talker is what
homeostatic or neuromodulatory gain could do [I, no direct evidence found]. Adversarial removal has no biological
counterpart; its local stand-in is decorrelating the code from a slow talker signal (section 3.4).

### 1.6 Keyword spotting at small scale, templates, and pairs of the same word

- *The supervised ceiling on this very dataset*: 98.0% (v1) and 98.7% (v2) top-1 on Speech Commands with a small
  convolutional network (Kim et al. 2021, abstract; that this is the usual 12-class task is from memory). Backprop on tens of thousands of labelled clips;
  test speakers unseen (by the dataset's design, from memory).
- *Templates and dynamic time warping*: the speaker-independent isolated-word recognisers of the 1970s matched a word
  against several templates per word clustered from many talkers, with dynamic time warping (Sakoe & Chiba 1978,
  listing of the reprint; Rabiner, Levinson, Rosenberg & Wilpon 1979, listing of the reprint). A companion paper
  reported 95–98% on a 54-word vocabulary across many talkers (Rabiner & Wilpon 1979, search summary; the scanned PDF
  could not be read). Our measure is a 1-nearest-neighbour template matcher with 59 templates per word and no time
  warping.
- *Gaussian posteriorgrams*: each frame coded by its posterior over the components of a GMM trained on many talkers,
  then segmental DTW (Zhang & Glass 2009, full text in part: 50 components on TIMIT). On 580 TIMIT talkers, word-like
  clusters found by matching: MFCC 11 clusters at 9.1% purity; posteriorgrams 264 clusters at 79.3% purity covering
  408 speakers, no gender bias (Zhang & Glass 2010, full text).
- *ZeroSpeech 2017, unsupervised subword codes* (Dunbar et al. 2017, full text; development languages, across-speaker
  ABX at 1 s / 10 s / 2 min of each talker's speech per test file): MFCC 23.3 / 23.4 / 23.3; supervised topline 9.6 /
  7.2 / 6.9; best submission (Heck et al.: Dirichlet-process GMM posteriorgrams on features transformed to be
  "talker invariant", including unsupervised fMLLR, no backprop) 10.8 / 9.3 / 9.0; Chen et al. without and with VTLN
  12.5 and 11.7 at 2 min. [I] The gain from 1 s to 2 min is what a per-talker adaptation can use: 1.8 points for the
  best system, nothing for raw MFCCs.
- *Same-word pairs as a teacher*: pairs of word tokens found by DTW, aligned frame by frame, used to pull aligned
  frames together and push different words apart. Across-speaker ABX English 28.1 (MFCC) → 17.9, Xitsonga 33.8 →
  16.6; adding speaker identity did not help further (Thiollière et al. 2015, full text). Correspondence autoencoder
  (reconstruct the aligned frame of the *other* token): multi-speaker same/different average precision MFCC 0.214;
  partitioned GMM (components grouped so that aligned frames of same-word pairs fall in the same group; Jansen,
  Thomas & Hermansky 2013, as tabulated in Kamper et al.) 0.286; correspondence autoencoder 0.469 with gold pairs and
  0.34 with discovered ones; a supervised network on 10 hours 0.439; only about 3% of the pairs were same-speaker
  (Kamper, Elsner, Jansen & Goldwater 2015, full text).

**Biological counterpart.** Same-word pairs from different voices are the "something held constant" of
RESEARCH_PAGE_GAP A6: infants separate speech sounds that go with distinct objects (Yeung & Werker 2009) and learn
similar words only with many voices and an object (Rost & McMurray 2009), both in RESEARCH_PAGE_GAP. The partitioned
GMM is the closest engineering result to a local rule: no gradient, only co-activation of units in aligned pairs.
**Likely.**

### 1.7 Summary table

| technique | what it does | best number found | biological counterpart | strength of the counterpart |
|---|---|---|---|---|
| self-supervised layers | lower layers speaker, middle phonetic | speaker ID 97.4% (CPC), 81.4% (HuBERT) | A1 mixed, STG phonetic | likely |
| hard clustering | one symbol per frame | +60–100% ABX error | categories are graded in use | likely |
| standardisation per utterance/talker | removes linear speaker code | clustered across ABX 8.26 → 6.56 | mean/variance adaptation; extrinsic normalisation | established |
| speaker subspace projection | removes speaker directions | CPC-small across 8.10 → 6.91, unseen speakers | none direct | proposal |
| PCEN | per-band AGC + root compression | −14 points false rejection, far field | gain control at every station | established |
| CMVN / RASTA | log-domain mean removal; 1–12 Hz band-pass | standard | modulation tuning, adaptation | established |
| VTLN / VTLP / speed | warp per talker / augment | 20% relative (VTLN); 4.3% (speed) | scale normalisation | contested |
| ContentVec transforms | same content, other voice, must match | speaker ID −36% relative | caregiver mirroring, own imitation | contested |
| i/x-vector, LHUC | talker state conditions the model | 5–23% relative (LHUC) | talker model; gain modulation | likely / proposal |
| adversarial removal | gradient reversal | 4.99% relative | none | none |
| SpecAugment | masks, warps | 6.8% test-other | none known | none |
| templates + DTW | time-aligned matching | 95–98% (54 words, search summary) | rate normalisation | established (perception) |
| posteriorgrams | graded unit code | purity 9% → 79% | graded categories | likely |
| same-word pairs | learn what to ignore | across ABX 28.1 → 17.9 | object as constant | likely |

---

## 2. Biology not yet tried by this system

### 2.1 Spectro-temporal modulation filtering in auditory cortex

**Answer.** Cortical neurons are tuned to combinations of temporal modulation (rate, Hz) and spectral modulation
(scale, cycles per octave or per kHz): their spectro-temporal receptive fields (STRFs) are localised ripple
detectors. Speech's words live in low spectral and low-to-mid temporal modulations; the voice's pitch lives in a
spectral band that can be removed without losing the words. **Established.**

- *The model.* A cochlear stage followed by a bank of filters along the tonotopic axis, each tuned with Q about 1 to
  a rate and a scale (Chi, Ru & Shamma 2005; I saw only search summaries and could not open the paper; the typical
  ranges, rates about 2–32 Hz and scales about 0.25–8 cycles/octave, are **from memory**).
- *Which modulations carry the words* (Elliott & Theunissen 2009, full text): filtering the modulation spectrum of 100
  sentences in noise, the intelligibility transfer function is "bandpass in temporal modulations and low-pass in
  spectral modulations"; comprehension drops below about 4 cycles/kHz and 12 Hz, further at 6 Hz; the region below
  3.75 cycles/kHz and 7.75 Hz alone gives about 75% word recognition; the most important temporal modulations are
  about 1–7 Hz, and below 1 cycle/kHz spectrally. **Which carry the voice:** "removing spectral modulations between 3
  and 7 cycles/kHz significantly increases gender misidentifications" (female heard as male; gender identification
  fell to about 79%).
- *Speech-wide*: the envelope's modulation spectrum peaks at about 5 Hz, consistently across 9 languages (Ding et al.
  2017, abstract).
- *Human cortex*: posterior superior temporal gyrus prefers fast changes with little spectral modulation, anterior
  prefers slower changes with more spectral modulation (Hullett et al. 2016, abstract; full text blocked).
- *Engineering*: a 41-filter Gabor bank on the log-mel spectrogram (temporal modulation up to 25 Hz, spectral up to
  0.25 cycles per channel on 23 channels), with mean and variance normalisation, gave 28% and 16% relative
  improvement over baselines without cepstral mean subtraction and 14% when concatenated with MFCCs in a strong
  system; "temporal MF up to 25 Hz and spectral MF up to 0.25 cycles/channel are beneficial"; the highest-modulation
  filters and the coarsest purely spectral filter (the spectral colour over about 300 ms) *hurt* (Schädler, Meyer &
  Kollmeier 2012, full text).

**What is new for this system [I, my arithmetic].** The lab's 5-band smoothing is a crude spectral-modulation
low-pass with a first null at 0.2 cycles/band, which is 9 cycles/kHz at 200 Hz, 3.2 at 1 kHz, 1.3 at 3 kHz. So it
passes the harmonics of women's and children's voices (3.3–5 cycles/kHz) below about 700 Hz and removes more than
the speech-relevant region above 2 kHz. A Hz-constant low-pass (about 4 cycles/kHz, i.e. a kernel of about 250 Hz:
11 bands at 200 Hz, 4 at 1 kHz, 2 at 2 kHz, 1 above 4 kHz) is the Elliott–Theunissen cut. And the lab has never
filtered in *time*: the 8-span pattern keeps everything from 0 Hz (the clip's spectral colour) up to the span rate.
A quadrature pair of filters with the magnitude kept (the "complex cell" step) gives tolerance to shifts smaller
than half a period in time and frequency, which the explicit shift search did not.

### 2.2 Onsets, offsets and envelope landmarks

**Answer.** Onsets and offsets are coded by separate pathways from the brainstem up, and human cortex has a zone that
marks syllables by the steepest rise of the envelope. **Established** for existence; their use for talker tolerance
is my inference.

- Octopus cells in the cochlear nucleus need many auditory-nerve fibres, from about a third of the tonotopic array,
  to fire within about 1 ms: they detect synchronous broadband onsets (Oertel et al. 2000, abstract).
- Offset responses use mechanisms and pathways different from onsets and are "likely essential for processing
  temporally discontinuous sounds, such as speech" (Kopp-Scheinpflug, Sinclair & Linden 2018, abstract).
- In human superior temporal gyrus a caudal zone detects acoustic onsets and decodes sentence and phrase boundaries,
  a rostral zone gives sustained responses (Hamilton, Edwards & Chang 2018, abstract).
- A middle-STG zone detects "local maxima in the envelope rate of change" (peakRate): their timing cues syllable
  nuclei, their slope cues stress; steeper slopes give larger responses, i.e. the cortex codes *change* in amplitude
  rather than amplitude (Oganian & Chang 2019, abstract).

**For talker tolerance [I].** A rise in the log envelope of one band, log e(t) − log e(t − τ), is unchanged by any
fixed per-band gain: the talker's average spectrum and the microphone cancel exactly. The lab's "change between
spans" lost because it was computed on power-law values and on eight coarse spans, and used alone; as channels next
to the sustained pattern, at 10–30 ms resolution, it has not been tried. peakRate also gives a better anchor for the
syllable-sized stretches than loudness dips: a dip depends on the noise floor and on the talker's level, a maximum of
the rate of rise does not.

### 2.3 Temporal fine structure and pitch, and removing pitch

**Answer.** Words survive on the envelope of a few broad bands; pitch and location need the fine structure. So a
representation can drop most of the voice's pitch and keep the words. **Established.**

- Speech is recognised "nearly perfectly" from three bands of noise modulated by the speech envelope (Shannon et al.
  1995, abstract).
- In chimaeras (envelope of one sound on the fine structure of another), "the envelope is most important for speech
  reception", the fine structure for pitch and location (Smith, Delgutte & Oxenham 2002, abstract; that envelope
  dominates from about 4–8 bands upward is from memory).
- The gender cue sits in the 3–7 cycles/kHz spectral modulations (2.1).

**For this cochlea [my arithmetic].** With 25 ms windows and triangle filters about two bands wide, harmonics 200 Hz
apart are resolved up to about 2 kHz (filter width about 220 Hz there) and harmonics 100 Hz apart up to about 1 kHz.
The harmonic stripes are therefore a low-frequency problem, which is where the 5-band smoothing is narrowest (2.1).
Removing pitch has three cheap forms: Hz-constant smoothing; cepstral liftering (log, discrete cosine transform along
bands, keep the first 10–13 coefficients, which is what MFCCs do); and a pitch-synchronous envelope (more work).

### 2.4 Contrast gain control and adaptation on several time scales

**Answer.** Neurons rescale their gain to the contrast of recent input over about 100 ms, mostly from their own
frequency region; adaptation runs at several time scales at once, from hundreds of milliseconds to tens of seconds;
single cortical neurons adapt in a way that tracks the time scale of the change, which is well described as
fractional differentiation. **Established.**

- Ferret cortex: gain rises at low contrast and falls at high contrast, "over timescales of ∼100 ms", less effective at
  low mean levels, mainly from contrast near the preferred frequency (Rabinowitz et al. 2011, abstract). Median time
  constants 28 / 79 / 175 ms in midbrain / thalamus / cortex (Lohse et al. 2020, in RESEARCH_PAGE_GAP).
- Cat A1: stimulus-specific adaptation "from hundreds of milliseconds to tens of seconds", absent in the thalamus
  (Ulanovsky, Las, Farkas & Nelken 2004, abstract).
- Rat cortex: adaptation time scale tracks the stimulus's, fit by a fractional derivative, implemented by "a few
  properly balanced" known mechanisms (Lundstrom et al. 2008, abstract).

**What is new for this system [I].** RESEARCH_PAGE_GAP C1 proposed one slow mean and one faster spread per band, and
the lab found that dividing each band by its own spread costs about 0.07. PCEN is a different operation: division by
a *smoothed level* raised to α < 1 (not by a spread), followed by a root with an offset that floors small values. A
sum of two or three smoothers (about 120 ms and 670 ms at 10 ms frames, the two PCEN kept) approximates the
multi-time-scale and fractional behaviour with three state variables per band.

### 2.5 The medial olivocochlear efferent system

**Answer.** Brainstem neurons turn down the gain of the cochlear amplifier, most for low-level sounds and for mid to
high frequencies; this can reduce the masking of transients by steady noise. Whether it helps speech in noise in
people is **contested**.

- MOC activation "inhibits basilar membrane responses to low-level sounds" and is thought to lessen the masking of
  transients by noise (Guinan 2006, abstract); many but not all studies link stronger MOC effects to better
  speech-in-noise detection, and attention modulates them (Guinan 2018, abstract). Anti-masking "arises by
  counteracting excitatory masking": it does not lower masked thresholds but can improve detection of small
  increments above threshold (Liberman & Guinan 1998, abstract). In cats, efferent stimulation restores the dynamic
  range of fibres masked by noise (Kawase, Delgutte & Liberman 1993, memory).
- In 18 adults, MOC strength did not predict speech-in-noise unmasking (Smith & Cone 2021, abstract). The reflex is
  engaged by natural and vocoded speech but not by speech in background noise, and a model suggests it is gated to
  enhance the envelope (Hernández-Pérez et al. 2021, abstract).
- No dB values or time constants were in the abstracts I read.

**For this system [I].** It is a gain control driven by the long-term level per band, i.e. a noise-dependent version
of 2.4. It bears on noise and on the microphone more than on who speaks. Ranked outside the ten.

### 2.6 Context effects: extrinsic normalisation and compensation for coarticulation

RESEARCH_PAGE_GAP A1, A4 and C2 have Ladefoged–Broadbent, the 0.6 s talker adaptation and the cortical contrast
effect. New here:

- *Compensation for coarticulation is general auditory contrast.* An ambiguous /da/–/ga/ is heard more often as /ga/
  after /al/ than after /ar/ (Mann 1980, as described in the abstract of Lotto & Kluender 1998). The shift survives a
  change of talker between context and target, appears after non-speech sine-wave glides and even after a constant
  tone at the third formant's offset frequency (Lotto & Kluender 1998, abstract), and Japanese quail show it (Lotto,
  Kluender & Holt 1997, abstract). **Established**: a spectral contrast with the immediately preceding 100–300 ms, by
  general auditory processes.
- *What the lab can test that it has not.* Speech Commands clips are one word long, so there is no carrier phrase;
  but most speakers said several words. The talker's other words are an extrinsic reference that Ladefoged and
  Broadbent's listeners had and the lab's per-clip normalisation lacks (section 3.1).

### 2.7 Formant-ratio and other relative codes

**Answer.** A vowel's identity is carried by its formants' positions relative to each other and to a reference;
whether the brain uses ratios within the sound, or a talker reference, is **contested** (RESEARCH_PAGE_GAP A1).
New here: an auditory-perceptual space built on log formant ratios and a sensory reference segregates American English
vowels with 93% accuracy (Miller 1989, abstract). Ratios are shift-invariant on a log-frequency axis. [I] On the
cochlea's ERB axis a change of tract length is *not* a rigid shift: a 1.18 scale moves a 300 Hz formant by 2.0 bands
and a 2,500 Hz formant by 3.1; a 1.4 scale by 4.1 and 6.3 bands (my arithmetic). The lab's pairwise shift was a rigid
shift on the ERB axis; a per-talker warp on a log axis is untested.

### 2.8 Categorical perception, perceptual magnets, and graded codes

**Answer.** Perception is warped toward category centres (discrimination is poorer near a good exemplar), yet the
code that reaches word recognition is graded within categories. **Established** for both, **contested** as to the
magnet's mechanism.

- Adults and 6-month-olds generalise more around a good /i/ than around a poor one; monkeys do not (Kuhl 1991,
  abstract). A self-organising map whose cells' preferred stimuli are distributed non-uniformly by experience,
  read out as a population vector, reproduces the effect (Guenther & Gjaja 1996, abstract). The effect is what optimal
  inference of the intended sound in noise predicts: percepts shrink toward the category mean, more so in noise
  (Feldman, Griffiths & Morgan 2009, abstract).
- Within-category differences in voice onset time change looks to competitor words gradually as the boundary
  approaches (McMurray, Tanenhaus & Aslin 2002, abstract): word recognition receives graded, not all-or-none,
  category evidence.

**For this system [I].** A winner-take-all unit is the all-or-none limit of a magnet. The biology says: warp, but
pass on a graded population activity. The engineering says the same with numbers (1.1, 1.6). The sound units should
emit a graded vector over prototypes and the word stage should match vectors.

### 2.9 Speaking-rate normalisation and theta-band syllable tracking

**Answer.** Listeners interpret durations relative to the surrounding rate, enough to make words appear or vanish;
cortical rhythms in the theta range follow the syllable rate and keep their rhythm briefly after a change.
**Established** as perception, **contested** as to whether oscillations are the mechanism.

- Slowing the context makes a function word disappear ("leisure or time" heard as "leisure time"); speeding it makes
  one appear (Dilley & Pitt 2010, abstract).
- Entrainment to the preceding rate persists for several cycles after the rate changes and predicts the perceived
  vowel length and thereby which word is heard (Kösem et al. 2018, abstract).
- Theta, beta and gamma oscillations that stay phase-locked to the input rhythm keep speech intelligible; threefold
  compressed speech (above 50% word error) is largely restored by inserting silences, which the cascaded-oscillator
  model explains (Ghitza 2011, abstract). A spiking model in which theta "can flexibly track the syllabic rhythm" and
  organises gamma neurons' phoneme-level responses into a code for syllable identity (Hyafil et al. 2015, abstract;
  the full-text numbers could not be loaded). Review: Giraud & Poeppel 2012, abstract.

**For this system [I].** Eight equal spans over the loud part is a linear time warp of the whole word; it cannot
align a word whose two syllables are lengthened unequally. Dynamic time warping is the engineering ceiling of
time-warp tolerance; syllable-anchored sampling (spans placed relative to theta-band envelope peaks or peakRate
events) is the organic form.

### 2.10 The infant's own voice, mirroring caregivers, infant-directed vowels

RESEARCH_PAGE_GAP A7 (point 5) and RESEARCH_OWN_VOICE cover imitation with a half-length tract and self-hearing. New:

- *Caregivers mirror the infant.* The correspondence between an infant's sounds and an adult's may be learned not by
  the infant imitating but by the caregiver reformulating the infant's sounds in an adult voice, which gives the
  infant pairs "same sound, two vocal tracts" tied to its own gesture (Messum & Howard 2015, search summary; their
  agent model is described there). **Contested** (a proposal with a model).
- *Infants listen to infant voices.* 4- to 6-month-olds prefer vowels with infant vocal properties, possibly because of
  the high pitch and their emerging production (Masapollo, Polka & Ménard 2016, abstract).
- *Infant-directed vowels.* Mothers in three countries produce "acoustically more extreme vowels" to infants,
  stretching the vowel space (Kuhl et al. 1997, abstract); a model learns vowel categories better from such speech (de
  Boer & Kuhl 2003, listing; claim from memory). But interior vowels and voicing in infant-directed speech are also
  *more variable*, which may offset the benefit, and the changes are largely explained by its slower rate (McMurray et
  al. 2013, abstract); and across a large corpus the contrasts are slightly less clear (Martin et al. 2015, in
  RESEARCH_PAGE_GAP). **Contested.** For this system it is a diet question (slower, longer words), already covered.

### 2.11 Learning across talkers through a shared referent

Covered as finding (RESEARCH_PAGE_GAP A6) and as mechanism (C6), and tried as a diet (0.64). New here only the two
facts that make it concrete: infants learn word–referent links from statistics across individually ambiguous scenes
at 12 and 14 months (Smith & Yu 2008, abstract); segmentation and meaning can be learned jointly from continuous
speech and referents by one statistical learner (Räsänen & Rasilo 2015, abstract). And the engineering in 1.6, which
shows how much pairs can do and gives local forms (the partitioned GMM). In visually grounded speech models
form-related information first rises and then plateaus or falls across layers while meaning rises (Chrupała,
Gelderloos & Alishahi 2017, abstract; speaker identity not stated in the abstract).

---

## 3. The ten most promising untried mechanisms, ranked

Ranked by expected effect on the strangers' single-word measure, times the strength of the evidence, times how
little it costs to build and test. Each test runs on the front-end lab's 600 clips, with any learned quantity
estimated only on Speech Commands speakers *and* words outside the test set. "Predicted" ranges are mine, said before
any run. Each test should also report the speaker-attraction share (section 0).

### 1. Talker-relative normalisation from the talker's other speech, at every learned stage

- **What to build.** (a) *Cochlea.* Work in the log domain: y(t,b) = log(E(t,b) + ε), or equivalently divide the
  power-law values. A talker reference r_s(b) = mean (or median) of y over the loud frames of that talker's *other*
  clips (words not among the ten). Input to everything after: y(t,b) − r_s(b), then the existing level step,
  smoothing and spans. Variants: clip-own mean (as now), talker mean, both. (b) *Learned code and units.* The same on
  the code vector z: z − m_s (optionally ÷ σ_s, but see the lab's spread result), applied *before* the units compete
  and before they learn. (c) *Streaming form for the ear.* r(b) ← r(b) + (y(t,b) − r(b))·Δt/τ on loud frames only,
  τ = 2–5 s; reset, or shorten τ to about 0.5 s, when the slow spectrum jumps (a change of talker). The same
  integrator on the code.
- **Biology.** Extrinsic, talker-relative normalisation in perception and cortex; adaptation to the mean at every
  station (RESEARCH_PAGE_GAP A1, A2, A4). **Established.**
- **Machine evidence.** Standardisation per utterance or speaker lowers the clustered across-speaker error 8.26 →
  6.56, the continuous only 4.18 → 4.12 (1.2); ZeroSpeech's best system gains 1.8 points from 1 s to 2 min of the
  same talker (1.6). **Established** engineering.
- **Why it was not covered by what was tried.** The lab normalised each clip by itself; a one-word clip's own mean
  contains the word. RESEARCH_PAGE_GAP C1 proposed the running mean; on one-second clips it never had more than the
  word to work with. And on power-law values a band's subtraction leaves a multiplicative colouring (Short answer 5).
- **Cheap test.** (i) No learning: clip-own vs talker-mean (from other words) vs both, in log and in power-law
  domains, each with the 0.75 front end on top. (ii) Learned code: the same normalisation of the code read by the lab.
  (iii) Units: normalise the code before the winner is chosen, using the talker's other clips.
  **Predicted:** (i) +0.01 to +0.05 over 0.75; (ii) +0.05 to +0.10 over 0.47–0.53; (iii) the largest relative gain,
  units from 0.19–0.22 to 0.25–0.35, and the speaker-attraction share falls at every stage. If (i) gains nothing, the
  remaining difference between strangers is not a fixed spectral colouring.

### 2. Graded units, after normalisation, few prototypes, matched in time

- **What to build.** Prototypes w_k, K = 16–200, learned by online competitive learning on normalised frames or 8-row
  windows from many talkers: k* = argmax cos(x, w_k), Δw_k* = η(x − w_k*), η = 0.01–0.05, with a usage term so no unit
  dies (each unit's win rate pulled toward 1/K by a per-unit threshold, as the cortex's homeostasis already does). The
  code passed on is graded: p_k(t) = exp(β·cos(x(t), w_k)) / Σ_j exp(β·cos(x(t), w_j)), β = 10–30, or the top 5 kept
  and renormalised. A clip is its posteriorgram, pooled into 8 spans (8 × K) or matched by DTW with local distance
  −log(p·q). Learning of the prototypes stays winner-take-all; only the *read-out* is graded.
- **Biology.** Perceptual warping toward category centres with graded within-category evidence at the word stage
  (Kuhl 1991; Guenther & Gjaja 1996; Feldman et al. 2009; McMurray et al. 2002). **Established** that the code
  reaching words is graded; **contested** how the warping arises.
- **Machine evidence.** Hard clustering +60–100% error; error grows with K (14.2% at 50 units, 27.2% at 2,000
  across speakers); posteriorgrams 9% → 79% purity across 580 talkers; normalisation before clustering helps most
  (1.1, 1.2, 1.6). **Established.**
- **Cheap test.** Sweep K ∈ {16, 50, 200, 1000} and β; compare one winner per stretch (now), one winner per frame,
  graded per frame; with and without mechanism 1 before the units. Prototypes learned on speakers and words outside
  the test. **Predicted:** one winner per stretch about 0.2; one winner per frame 0.35–0.5; graded per frame
  0.6–0.75; K = 50 better than K = 1000 across speakers; mechanism 1 adds more to the units than to the continuous
  code. If graded per frame stays below 0.4, the prototypes themselves (not the read-out) are voice-bound and
  mechanisms 3–4 come first.

### 3. Same-referent pairs teach what to ignore (C6 made concrete)

- **What to build.** For pairs (a, b) of stretches tied to the same seen thing in different voices, aligned (equal
  spans, or the DTW path of mechanism 5), the difference d = x_a − x_b. Two local forms:
  (a) *Nuisance directions.* A running covariance C_w ← C_w + η(d dᵀ − C_w) of same-referent differences beside the
  covariance C_t of all stretches; remove the m directions with the largest ratio of within-referent to total
  variance (generalised eigenvectors of C_w against C_t, m = 2–20), or whiten by (C_w + λI)^−1/2. As a network:
  lateral anti-Hebbian weights trained on d (ΔW = −η·d dᵀ off the diagonal, the decorrelation rule of Földiák 1990,
  from memory) applied to x.
  (b) *Partitioned units* (the local twin of the partitioned GMM): count n_ij, how often unit i in voice A is aligned
  with unit j in voice B for the same referent; link units with high n_ij / √(n_i n_j) into groups (or let a pooling
  unit learn by Hebb from units co-active across the pair); read out group activity.
- **Biology.** Objects teach the ear which differences matter (Yeung & Werker 2009); variability helps only with a
  referent (Rost & McMurray 2009; Apfelbaum & McMurray 2011), all in RESEARCH_PAGE_GAP. **Likely.**
- **Machine evidence.** Same-word pairs: across ABX 28.1 → 17.9 and 33.8 → 16.6; partitioned GMM +34% relative
  average precision over MFCC, the correspondence autoencoder +119% with gold pairs (1.6). **Established.**
- **Cheap test.** Speech Commands words as stand-ins for the seen thing: learn (a) and (b) on the 25 words outside the
  test and their speakers; apply to the ten words by the 600 strangers. Control: pairs of different words (shuffled).
  **Predicted:** (a) +0.03 to +0.10 over 0.75 on the *held-out* words and a lower speaker-attraction share; the
  shuffled control gains nothing; (b) lifts the units more than any change of the prototypes alone. A gain that
  appears only when the test words are among the training words means it learned words, not voices. With the brain:
  the diet's pairs (one word, many strangers, the thing in view) are exactly these pairs.

### 4. Project out a learned talker subspace ("a negative image of the talker")

- **What to build.** The slow talker state m(t) of mechanism 1(c) (a leaky integrator, τ 2–5 s) is sampled at each
  change of talker; a small population of k "talker units" learns the principal directions of these samples by
  Sanger's or Oja's rule (Δu_j = η·y_j·(m − Σ_{i≤j} y_i u_i), y_j = u_jᵀ m); every frame's code is then passed on as
  x − Σ_j (u_jᵀ x) u_j. k chosen to cover 95–98% of the between-talker variance and swept 2–30. Regression variant
  (closer to RESEARCH_OWN_VOICE's negative image and to ContentVec's speaker conditioning): learn W by
  ΔW = η·(x − W m) mᵀ and pass on x − W m; the code then carries only what the talker state cannot predict.
- **Biology.** Adaptation to the talker's mean is established; voice identity represented separately from content is
  likely (Formisano et al. 2008; Belin et al. 2000, memory); a learned subspace that is subtracted is a **proposal**.
- **Machine evidence.** Unseen speakers: CPC-small across 8.10 → 6.91, CPC-big 4.11 → 3.80, with too many directions
  overfitting (1.2). **Likely.**
- **Cheap test.** Subspace from per-speaker means of other words' clips (speakers outside the test); applied to the
  cochlea pattern, the learned code and the units' input. **Predicted:** on the 0.75 front end +0.00 to +0.03
  beyond mechanism 1; on the learned code +0.03 to +0.08 beyond mechanism 1; a curve over k with a peak. If it adds
  nothing to mechanism 1, the talker's effect here is a mean shift, not a set of directions.

### 5. Time-warp tolerance: DTW as the yardstick, syllable-anchored sampling as the organic form

- **What to build.** (a) DTW between clips on the 0.75 front end at 20 ms rows (pairs of rows averaged), local
  distance 1 − cos, a Sakoe–Chiba band of ±25% of the length, cost normalised by path length; nearest neighbour by
  DTW cost. (b) Syllable-anchored: broadband envelope e(t) = Σ_b x(t,b), band-passed 2–8 Hz; nuclei at its peaks,
  boundaries at peakRate events or at the troughs between nuclei; each syllable resampled into 4 spans; a word is
  the sequence of its syllables (compared slot by slot, or by DTW over syllables).
- **Biology.** Rate normalisation (Dilley & Pitt 2010; Kösem et al. 2018): **established**; theta tracking as the
  mechanism (Ghitza 2011; Hyafil et al. 2015; Giraud & Poeppel 2012): **contested**.
- **Machine evidence.** DTW template matching was the basis of speaker-independent isolated-word recognition (1.6).
  **Established.**
- **Cheap test.** (a) and (b) against 8 and 16 equal spans. **Predicted:** (a) +0.02 to +0.06, most for the two-
  syllable words ("happy", "seven"); (b) between equal spans and DTW. If DTW gains nothing, timing is not where
  strangers differ in these words and 5 drops below 6 and 7.

### 6. Spectro-temporal modulation filters with phase-free pooling, and a Hz-constant pitch cut

- **What to build.** On the level-normalised log cochleagram X(t,b), complex 2D Gabor filters
  g(t,b) = exp(−t²/2σ_t² − b²/2σ_b²)·exp(i2π(ω_t t + ω_b b)), one cycle under the envelope (Q ≈ 1): ω_t ∈ {0, 2.5,
  4.4, 7.7, 13.5, 23.6 Hz}; ω_b ∈ {0, ±0.025, ±0.05, ±0.1 cycles/band} (my conversion of the Gabor bank's 0.03–0.25
  cycles per mel channel to this cochlea's 0.46-ERB bands, about 0.1 cycles/band at the top). Keep |X ∗ g| (the
  quadrature pair's magnitude), subsample every 3–4 bands, normalise each feature's mean and variance over the clip,
  drop the purely spectral filter of lowest modulation (spectral colour), then 8 spans. The cheap sub-variant: replace
  the 5-band boxcar by a kernel of about 250 Hz at every frequency (11 bands at 200 Hz, 7 at 500 Hz, 4 at 1 kHz, 2 at
  2 kHz, 1 above 4 kHz), or by cepstral liftering (keep 10–13 coefficients).
- **Biology.** STRF tuning and the intelligibility and gender bands (2.1). **Established.**
- **Machine evidence.** Gabor bank 14–28% relative improvement in robust recognition (2.1). **Likely** for our measure.
- **Local learning variant and diagnostic.** The cortex already learns 8-row windows. Compute each learned kind's 2D
  modulation spectrum: the share of its energy at 3–7 cycles/kHz (pitch) against below 4 cycles/kHz and 1–16 Hz
  (words). Kinds that put their energy into harmonic stripes are voice detectors. This costs nothing and says where
  the learned code's 0.47–0.53 is lost.
- **Predicted.** Gabor magnitudes 0.74–0.80; the Hz-constant cut +0.00 to +0.03, all of it from women's and
  children's clips; the learned kinds show a large share in the pitch band [I].

### 7. Onset, offset and peakRate channels

- **What to build.** ŷ(t,b) = log band energy smoothed over 20 ms; On(t,b) = [ŷ(t,b) − ŷ(t−2,b)]₊, Off(t,b) =
  [ŷ(t−2,b) − ŷ(t,b)]₊; a pooled onset O(t) = Σ over a third of the bands (the octopus-cell span), sliding;
  peakRate events = local maxima of d/dt of the broadband log envelope low-passed at 10 Hz, above a threshold set
  relative to the clip's own maximum. Uses: (a) On and Off appended (weight 0.3–1) to the 8-span sustained pattern;
  (b) the clip's start anchored at the first peakRate instead of the 30% loudness threshold; (c) the brain's stretches
  cut from one peakRate to the next instead of at loudness dips.
- **Biology.** **Established** (2.2). That onsets carry talker-tolerant information is my inference (a fixed per-band
  gain cancels in the log difference).
- **Cheap test.** (a)–(b) on the lab; (c) on the word bench with the existing units. **Predicted:** (a) +0.00 to
  +0.03; (b) +0.00 to +0.02, more under added noise; (c) more consistent stretch counts across voices (fewer
  stretches per word for long, loud talkers) [I].

### 8. Second voices made or mirrored: the same word in another vocal tract, as a pair

- **What to build.** From the raising voice alone: for each word, a transformed copy with all filter edges of the
  cochlea multiplied by ρ1 (ρ1 from U[1, 1.4], inverted with probability 0.5: man to child and back) and a random
  smooth equaliser (±6 dB over 3–5 control points); pitch is changed together with rate by resampling the waveform
  (speed 0.9–1.1) when no vocoder is used. Present the original and the copy within 1–2 s with the thing in view, so
  that mechanism 3 (pairs) or the trace rule (C5) binds them. The organic source of the same pairs is the page:
  the brain says a word and the person says it back, or the person names and the brain repeats (2.10).
- **Biology.** Caregiver mirroring (Messum & Howard 2015) and infant imitation with a short tract (in
  RESEARCH_PAGE_GAP): **contested** as the route to normalisation. Synthetic warps have no biological counterpart.
- **Machine evidence.** ContentVec: −36% relative speaker identification with content kept; VTLP and speed
  perturbation small but consistent gains (1.4). **Likely.**
- **Cheap test.** Without learning: does the warp family cover strangers (is a stranger's clip nearer to some warp of
  the raising voice's same word than to its unwarped form)? With learning: mechanism 3(a) trained on warp pairs of
  the raising voice only, tested on strangers; control with the same number of unwarped repeats. **Predicted:** +0.02
  to +0.06 on strangers, concentrated on the opposite sex; no gain for accents.

### 9. Per-band gain control on two or three time scales (PCEN-like)

- **What to build.** On band energies E(t,b) before the 0.3 power: M_k(t,b) = (1 − s_k)M_k(t−1,b) + s_k E(t,b) with
  s_1 = 0.015 and s_2 = 0.08 (about 670 ms and 120 ms at 10 ms rows), M = ½(M_1 + M_2); P = (E/(ε + M)^α + δ)^r − δ^r
  with α = 0.98, δ = 2, r = 0.5 (Wang et al. 2017). δ is scale-dependent: scale E so that the median speech-band
  energy is about 1–10. Optionally let neighbouring bands share M (smoothing M over 3 bands), as a cochlear AGC is
  coupled across place (Lyon 2011).
- **Biology.** **Established** (2.4).
- **Machine evidence.** **Established** for far-field keyword spotting (1.3).
- **Cheap test.** PCEN against power-law + level on clean clips; then with Speech Commands' background noise at 10 dB
  SNR and random equalisation. **Predicted:** clean −0.02 to +0.03 (the level step already removes most of what it
  removes); noisy or equalised +0.03 to +0.10. Its value is the page's microphone and room more than strangers.

### 10. Relative codes and a per-talker warp on a logarithmic axis

- **What to build.** (a) A shift-invariant spectral shape: per frame, resample the smoothed spectrum onto a log-
  frequency axis (48 points, 100–6,000 Hz), take the magnitude of its discrete Fourier transform along frequency,
  keep coefficients 1–12 (a formant-pattern code without absolute position). (b) A per-talker warp: on the log axis,
  find the shift that best aligns the talker's mean spectrum (from other words) with the population mean, apply it to
  the talker's clips (Eide & Gish style, without labels). (c) An F0-indexed shift: shift = c·log(f0_s / f0_pop),
  c ≈ 0.3–0.5 [I: formant scale and F0 co-vary across sexes but only partly].
- **Biology.** Formant-ratio sensitivity and ratio-based spaces (Miller 1989; Monahan & Idsardi 2010 in
  RESEARCH_PAGE_GAP): **contested**; extrinsic procedures beat intrinsic ones (Adank et al. 2004).
- **Cheap test.** (a) alone and appended; (b) and (c) before the 0.75 front end. **Predicted:** (a) alone 0.50–0.65
  (worse), appended +0.00 to +0.02; (b) +0.00 to +0.03; (c) about 0. Last because the pairwise ERB shift already said
  that tract length is not the main difference at this resolution.

### Looked at and not ranked

- *Medial olivocochlear efferents* (2.5): contested for speech; a noise-dependent gain control; belongs with 9.
- *Masked prediction of hidden stretches from context* (HuBERT): the strongest self-supervised recipe, but it keeps
  the speaker (81.4%) and needs a deep stack; the brain's ordered links between sound units are its nearest relative.
- *Overlap and noise mixing* (WavLM): for diarisation and noise, not for strangers' words.
- *SpecAugment-style masking during Hebbian learning*: regularisation; no biological counterpart and no speaker
  argument.
- *Adversarial speaker removal*: needs gradients; its local stand-in is mechanism 4.
- *Infant-directed vowels*: contested; a diet question already covered.

---

## Gaps and things not verified

- **Could not open:** Chi, Ru & Shamma 2005 (repository PDF returned 404; the rate and scale ranges in 2.1 are from
  memory); the full text of Hullett et al. 2016 (PMC returned a browser check, the publisher 403; abstract only);
  Hyafil et al. 2015 (the eLife page failed; abstract only, no numbers); Rabiner et al. 1979 and the companion paper
  (scanned PDF without a text layer; the 95–98% figure is a search summary); Heck et al. 2017 and Chen et al. 2015
  themselves (their numbers are from the ZeroSpeech 2017 full text); Lostanlen et al. 2019, Ko et al. 2015, Messum &
  Howard 2015, Mohamed et al. 2024 (search summaries only).
- **From memory, not opened:** the i-vector, x-vector, NAP and WCCN papers; Saon et al. 2013's 10% (second-hand
  snippet); Eide & Gish 1996; Belin et al. 2000; Kawase et al. 1993; Földiák's decorrelation rule; the RASTA pass-band
  and CMVN procedure details; that envelope dominates speech from about 4–8 chimaera bands; de Boer & Kuhl 2003's
  claim; that Speech Commands' test speakers are disjoint from training and how many clips each speaker gave (it
  matters for mechanism 1: speakers with only one or two clips have no reference).
- **Numbers not found:** MOC gain in dB and time constants; the human-cortex STRF best-modulation ranges; the size of
  the theta model's decoding advantage.
- **My inferences, not findings:** the reading of the CPC negative-sampling ablation (1.1); that the learned stages,
  not the cochlea, lose the strangers (section 0); the power-law point and all band arithmetic; that onsets are
  talker-tolerant because a fixed gain cancels; every "predicted" range in section 3; the conversion of Gabor
  parameters to this cochlea.
- **Machine-speech results leaned on that are single-group:** Liu et al. 2023 (subspace); van Niekerk et al. 2021
  (standardisation before clustering); Zhang & Glass 2010 (posteriorgram purity on TIMIT); Thiollière et al. 2015.
- **Backprop systems** (CPC, wav2vec 2.0, HuBERT, data2vec, WavLM, ContentVec, SpecAugment, LHUC, adversarial
  training, ABnet, the correspondence autoencoder, BC-ResNet) are cited for what they show about where speaker
  information goes or what pairs can do, never as something to build.
- Privacy: every query was generic (titles, authors, topics); nothing from this machine was sent. Fetched pages and
  PDFs were read as data; PDFs were converted to text with a system tool and nothing downloaded was run.

---

## References

Status in brackets: **full text** (with what was checked), **abstract**, **listing**, **search summary**, **memory**.
References already listed in RESEARCH_PAGE_GAP.md (Adank 2004, Apfelbaum & McMurray 2011, Bizley 2009, Dean 2005,
Formisano 2008, Jaitly & Hinton 2013, Kleinschmidt & Jaeger 2015, Lee & Rose 1998, Lohse 2020, Martin 2015, Monahan &
Idsardi 2010, Rost & McMurray 2009, Smith et al. 2005, Willmore & King 2023, Yeung & Werker 2009, Dunbar et al. 2017)
are not repeated except where something new was checked this session.

### 1. Machine speech

- Baevski A, Zhou H, Mohamed A, Auli M (2020). wav2vec 2.0: a framework for self-supervised learning of speech representations. *NeurIPS 2020* (venue from memory). arXiv:2006.11477 — **abstract** (10 min labels, 53k h, 4.8/8.2)
- Baevski A, Hsu W-N, Xu Q, Babu A, Gu J, Auli M (2022). data2vec: a general framework for self-supervised learning in speech, vision and language. arXiv:2202.03555 (*ICML 2022*, venue from memory) — **abstract**
- Chen S, Wang C, et al., Wei F (2022). WavLM: large-scale self-supervised pre-training for full stack speech processing. *IEEE J Sel Top Signal Process* 16:1505–1518 (volume from memory). arXiv:2110.13900 — **full text** (weight-analysis paragraphs for Base and Large; noisy/overlapped simulation procedure)
- Chou J-C, Yeh C-C, Lee H-Y (2019). One-shot voice conversion by separating speaker and content representations with instance normalization. *Proc Interspeech 2019*. arXiv:1904.05742 — **abstract**
- Dehak N, Kenny PJ, Dehak R, Dumouchel P, Ouellet P (2011). Front-end factor analysis for speaker verification. *IEEE Trans Audio Speech Lang Process* 19:788–798. doi:10.1109/TASL.2010.2064307 — **memory**
- Dunbar E, et al. (2017). The Zero Resource Speech Challenge 2017. arXiv:1712.04313 — **full text** this session via ar5iv (track 1 table: MFCC, topline, Heck et al., Chen et al. C1/C2 at 1 s / 10 s / 2 min; the description of Heck's and Chen's transforms); also in RESEARCH_PAGE_GAP
- Eide E, Gish H (1996). A parametric approach to vocal tract length normalization. *Proc ICASSP 1996*. doi:10.1109/ICASSP.1996.541103 (DOI from memory) — **memory**
- Hatch AO, Kajarekar S, Stolcke A (2006). Within-class covariance normalization for SVM-based speaker recognition. *Proc Interspeech 2006* — **memory**
- Heck M, Sakti S, Nakamura S (2017). Feature optimized DPGMM clustering for unsupervised subword modeling: a contribution to ZeroSpeech 2017. *Proc IEEE ASRU 2017*, 740–746. doi:10.1109/ASRU.2017.8269011 — **search summary** (numbers from Dunbar et al. 2017)
- Chen H, Leung C-C, Xie L, Ma B, Li H (2015). Parallel inference of Dirichlet process Gaussian mixture models for unsupervised acoustic modeling: a feasibility study. *Proc Interspeech 2015*, 3189–3193. doi:10.21437/Interspeech.2015-642 — **search summary**
- Hermansky H, Morgan N (1994). RASTA processing of speech. *IEEE Trans Speech Audio Process* 2:578–589. doi:10.1109/89.326616 — **listing** (content from memory)
- Hermansky H (1998). Should recognizers have ears? *Speech Commun* 25:3–27. doi:10.1016/S0167-6393(98)00027-2 — **listing**
- Hsu W-N, Bolte B, Tsai Y-HH, Lakhotia K, Salakhutdinov R, Mohamed A (2021). HuBERT: self-supervised speech representation learning by masked prediction of hidden units. *IEEE/ACM Trans Audio Speech Lang Process* 29:3451–3460 (from memory). arXiv:2106.07447 — **full text** (Table IV PNMI; Table V loss on masked vs unmasked frames; MFCC purity)
- Jansen A, Thomas S, Hermansky H (2013). Weak top-down constraints for unsupervised acoustic model training. *Proc ICASSP 2013* — **memory** (its result as tabulated in Kamper et al. 2015, full text)
- Kamper H, Elsner M, Jansen A, Goldwater S (2015). Unsupervised neural network based feature extraction using weak top-down constraints. *Proc ICASSP 2015*. https://www.cstr.ed.ac.uk/downloads/publications/2015/kamper+elsner+jansen+goldwater_icassp2015.pdf — **full text** (Tables 1 and 3: AP values; share of same-speaker pairs) — backprop
- Kim B, Chang S, Lee J, Sung D (2021). Broadcasted residual learning for efficient keyword spotting. *Proc Interspeech 2021*. arXiv:2106.04140 — **abstract** (98.0% / 98.7%) — backprop
- Ko T, Peddinti V, Povey D, Khudanpur S (2015). Audio augmentation for speech recognition. *Proc Interspeech 2015*, 3586–3589. https://www.danielpovey.com/files/2015_interspeech_augmentation.pdf — **search summary** (speed factors; 4.3%)
- Liu OD, Tang H, Goldwater S (2023). Self-supervised predictive coding models encode speaker and phonetic information in orthogonal subspaces. *Proc Interspeech 2023*. arXiv:2305.12464 — **full text** (HTML v3: method, number of directions, Tables 2–3 as extracted; the extraction of Table 2 was partly garbled, values used are from Table 3)
- Lostanlen V, Salamon J, Cartwright M, McFee B, Farnsworth A, Kelling S, Bello JP (2019). Per-channel energy normalization: why and how. *IEEE Signal Process Lett* 26:39–43 — **search summary**
- Meng Z, Li J, Chen Z, Zhao Y, Mazalov V, Gong Y, Juang B-H (2018). Speaker-invariant training via adversarial learning. *Proc ICASSP 2018*. arXiv:1804.00732 — **abstract** (4.99%, CHiME-3) — backprop
- Mohamed M, Liu OD, Tang H, Goldwater S (2024). Orthogonality and isotropy of speaker and phonetic information in self-supervised speech representations. arXiv:2406.09200 (title from memory) — **search summary**
- Nguyen TA, de Seyssel M, Rozé P, Rivière M, Kharitonov E, Baevski A, Dunbar E, Dupoux E (2020). The Zero Resource Speech Benchmark 2021: metrics and baselines for unsupervised spoken language modeling. arXiv:2011.11588 — **full text** (Table 4; Tables S1 and S2)
- van Niekerk B, Nortje L, Baas M, Kamper H (2021). Analyzing speaker information in self-supervised models to improve zero-resource speech processing. *Proc Interspeech 2021*, 1554–1558. doi:10.21437/Interspeech.2021-1182; arXiv:2108.00917 — **full text** via ar5iv (method sentence; Tables 2–4)
- van den Oord A, Li Y, Vinyals O (2018). Representation learning with contrastive predictive coding. arXiv:1807.03748 — **full text** (Tables 1 and 2; the speaker paragraph)
- Park DS, Chan W, Zhang Y, Chiu C-C, Zoph B, Cubuk ED, Le QV (2019). SpecAugment: a simple data augmentation method for automatic speech recognition. *Proc Interspeech 2019*, 2613–2617. arXiv:1904.08779 — **abstract**
- Pasad A, Chou J-C, Livescu K (2021). Layer-wise analysis of a self-supervised speech representation model. *Proc IEEE ASRU 2021*. arXiv:2107.04734 — **full text** (contribution list; phonetic peak at layers 6–7 for Base; fine-tuning section)
- Qian K, Zhang Y, Gao H, Ni J, Lai C-IJ, Cox D, Hasegawa-Johnson M, Chang S (2022). ContentVec: an improved self-supervised speech representation by disentangling speakers. *Proc ICML 2022*, PMLR 162. arXiv:2204.09224 — **full text** (the transform and its ranges; same-utterance negatives; speaker conditioning; the 36% and 81.4% statements)
- Rabiner LR, Levinson SE, Rosenberg AE, Wilpon JG (1979). Speaker-independent recognition of isolated words using clustering techniques. *IEEE Trans Acoust Speech Signal Process* 27:336–349; reprinted in *Readings in Speech Recognition* (1990), doi:10.1016/b978-0-08-051584-7.50017-6 — **listing** (reprint record); the scanned PDF had no text
- Rabiner LR, Wilpon JG (1979). Speaker-independent isolated word recognition for a moderate size (54 word) vocabulary. *IEEE Trans Acoust Speech Signal Process* (December 1979, per the search summary; exact title, volume and pages not checked) — **search summary** (54 words, 95–98% across many talkers)
- Sakoe H, Chiba S (1978). Dynamic programming algorithm optimization for spoken word recognition. *IEEE Trans Acoust Speech Signal Process* 26:43–49; reprint doi:10.1016/b978-0-08-051584-7.50016-4 — **listing** (reprint record)
- Saon G, Soltau H, Nahamoo D, Picheny M (2013). Speaker adaptation of neural network acoustic models using i-vectors. *Proc IEEE ASRU 2013* — **search summary** (the 10% figure second-hand)
- Schädler MR, Meyer BT, Kollmeier B (2012). Spectro-temporal modulation subspace-spanning filter bank features for robust automatic speech recognition. *J Acoust Soc Am* 131:4134–4151. doi:10.1121/1.3699200; author copy https://medi.uni-oldenburg.de/download/pdfs/marc-schaedler-gaborfilterbank-jasa-2012-authorscopy.pdf — **full text** (abstract numbers; parameter table; the importance analysis of single filters)
- Snyder D, Garcia-Romero D, Sell G, Povey D, Khudanpur S (2018). X-vectors: robust DNN embeddings for speaker recognition. *Proc ICASSP 2018*. doi:10.1109/ICASSP.2018.8461375 — **memory**
- Solomonoff A, Campbell WM, Boardman I (2005). Advances in channel compensation for SVM speaker recognition. *Proc ICASSP 2005* — **memory**
- Swietojanski P, Li J, Renals S (2016). Learning hidden unit contributions for unsupervised acoustic model adaptation. *IEEE/ACM Trans Audio Speech Lang Process* 24(8). arXiv:1601.02828 — **abstract** (5–23%, 270 speakers)
- Synnaeve G, Schatz T, Dupoux E (2014). Phonetics embedding learning with side information. *Proc IEEE SLT 2014*. doi:10.1109/SLT.2014.7078558 — **search summary**
- Thiollière R, Dunbar E, Synnaeve G, Versteegh M, Dupoux E (2015). A hybrid dynamic time warping–deep neural network architecture for unsupervised acoustic modeling. *Proc Interspeech 2015*. https://www.isca-archive.org/interspeech_2015/thiolliere15_interspeech.pdf — **full text** (Table 2; the speaker-identity experiment) — backprop
- Viikki O, Laurila K (1998). Cepstral domain segmental feature vector normalization for noise robust speech recognition. *Speech Commun* 25:133–147. doi:10.1016/s0167-6393(98)00033-8 — **listing**
- Lobanov BM (1971). Classification of Russian vowels spoken by different speakers. *J Acoust Soc Am* 49:606–608. doi:10.1121/1.1912396 — **listing**
- Wang Y, Getreuer P, Hughes T, Lyon RF, Saurous RA (2017). Trainable frontend for robust and far-field keyword spotting. *Proc ICASSP 2017* (venue from memory). arXiv:1607.05666 — **full text** (equation 2 and the PCEN formula, the fixed parameters, the 14% figure, the four smoothers, the RASTA remark)
- Zhang Y, Glass JR (2009). Unsupervised spoken keyword spotting via segmental DTW on Gaussian posteriorgrams. *Proc IEEE ASRU 2009*, 398–403. doi:10.1109/ASRU.2009.5372931 — **full text**, in part (definition; 50 components)
- Zhang Y, Glass JR (2010). Towards multi-speaker unsupervised speech pattern discovery. *Proc ICASSP 2010*. https://people.csail.mit.edu/ydzhang/papers/icassp2010.pdf — **full text** (Table 1; speaker coverage)

### Brain and models compared

- Földiák P (1990). Forming sparse representations by local anti-Hebbian learning. *Biol Cybern* 64:165–170. doi:10.1007/BF02331346 — **memory** (the decorrelation rule used in section 3.3)
- Belin P, Zatorre RJ, Lafaille P, Ahad P, Pike B (2000). Voice-selective areas in human auditory cortex. *Nature* 403:309–312. doi:10.1038/35002078 — **memory**
- Chrupała G, Gelderloos L, Alishahi A (2017). Representations of language in a model of visually grounded speech signal. *Proc ACL 2017*. doi:10.18653/v1/P17-1057; arXiv:1702.01991 — **abstract**
- Li Y, Anumanchipalli GK, Mohamed A, Chen P, Carney LH, Lu J, Wu J, Chang EF (2023). Dissecting neural computations in the human auditory pathway using deep neural networks for speech. *Nat Neurosci* 26:2213–2225. doi:10.1038/s41593-023-01468-4 — **abstract**
- Millet J, Caucheteux C, Orhan P, Boubenec Y, Gramfort A, Dunbar E, Pallier C, King J-R (2022). Toward a realistic model of speech processing in the brain with self-supervised learning. *NeurIPS 2022*. arXiv:2206.01685 — **abstract**

### 2. Biology

- Chi T, Ru P, Shamma SA (2005). Multiresolution spectrotemporal analysis of complex sounds. *J Acoust Soc Am* 118:887–906. doi:10.1121/1.1945807 — **search summary** (citation, model structure); parameter ranges **memory**
- de Boer B, Kuhl PK (2003). Investigating the role of infant-directed speech with a computer model. *Acoust Res Lett Online* 4:129–134. doi:10.1121/1.1613311 — **listing** (claim from memory)
- Dilley LC, Pitt MA (2010). Altering context speech rate can cause words to appear or disappear. *Psychol Sci* 21:1664–1670. doi:10.1177/0956797610384743 — **abstract**
- Ding N, Patel AD, Chen L, Butler H, Luo C, Poeppel D (2017). Temporal modulations in speech and music. *Neurosci Biobehav Rev* 81:181–187. doi:10.1016/j.neubiorev.2017.02.011 — **abstract**
- Elliott TM, Theunissen FE (2009). The modulation transfer function for speech intelligibility. *PLoS Comput Biol* 5:e1000302. doi:10.1371/journal.pcbi.1000302 — **full text** (the first 100,000 characters: method, low-pass and notch results, core region, gender band)
- Feldman NH, Griffiths TL, Morgan JL (2009). The influence of categories on perception: explaining the perceptual magnet effect as optimal statistical inference. *Psychol Rev* 116:752–782. doi:10.1037/a0017196 — **abstract**
- Ghitza O (2011). Linking speech perception and neurophysiology: speech decoding guided by cascaded oscillators locked to the input rhythm. *Front Psychol* 2:130. doi:10.3389/fpsyg.2011.00130 — **abstract**
- Giraud A-L, Poeppel D (2012). Cortical oscillations and speech processing: emerging computational principles and operations. *Nat Neurosci* 15:511–517. doi:10.1038/nn.3063 — **abstract**
- Guenther FH, Gjaja MN (1996). The perceptual magnet effect as an emergent property of neural map formation. *J Acoust Soc Am* 100:1111–1121. doi:10.1121/1.416296 — **abstract**
- Guinan JJ Jr (2006). Olivocochlear efferents: anatomy, physiology, function, and the measurement of efferent effects in humans. *Ear Hear* 27:589–607. doi:10.1097/01.aud.0000240507.83072.e7 — **abstract**
- Guinan JJ Jr (2018). Olivocochlear efferents: their action, effects, measurement and uses, and the impact of the new conception of cochlear mechanical responses. *Hear Res* 362:38–47. doi:10.1016/j.heares.2017.12.012 — **abstract**
- Hamilton LS, Edwards E, Chang EF (2018). A spatial map of onset and sustained responses to speech in the human superior temporal gyrus. *Curr Biol* 28:1860–1871. doi:10.1016/j.cub.2018.04.033 — **abstract**
- Hernández-Pérez H, Mikiel-Hunter J, McAlpine D, Dhar S, Boothalingam S, Monaghan JJM, McMahon CM (2021). Understanding degraded speech leads to perceptual gating of a brainstem reflex in human listeners. *PLoS Biol* 19:e3001439. doi:10.1371/journal.pbio.3001439 — **abstract**
- Hullett PW, Hamilton LS, Mesgarani N, Schreiner CE, Chang EF (2016). Human superior temporal gyrus organization of spectrotemporal modulation tuning derived from speech stimuli. *J Neurosci* 36:2014–2026. doi:10.1523/JNEUROSCI.1779-15.2016 — **abstract** (full text blocked)
- Hyafil A, Fontolan L, Kabdebon C, Gutkin B, Giraud A-L (2015). Speech encoding by coupled cortical theta and gamma oscillations. *eLife* 4:e06213. doi:10.7554/eLife.06213 — **abstract** (the article page failed to load)
- Kawase T, Delgutte B, Liberman MC (1993). Antimasking effects of the olivocochlear reflex. II. Enhancement of auditory-nerve response to masked tones. *J Neurophysiol* 70:2533–2549 — **memory**
- Kopp-Scheinpflug C, Sinclair JL, Linden JF (2018). When sound stops: offset responses in the auditory system. *Trends Neurosci* 41:712–728. doi:10.1016/j.tins.2018.08.009 — **abstract**
- Kösem A, Bosker HR, Takashima A, Meyer A, Jensen O, Hagoort P (2018). Neural entrainment determines the words we hear. *Curr Biol* 28:2867–2875. doi:10.1016/j.cub.2018.07.023 — **abstract**
- Kuhl PK (1991). Human adults and human infants show a "perceptual magnet effect" for the prototypes of speech categories, monkeys do not. *Percept Psychophys* 50:93–107. doi:10.3758/BF03212211 — **abstract**
- Kuhl PK, Andruski JE, Chistovich IA, Chistovich LA, Kozhevnikova EV, Ryskina VL, Stolyarova EI, Sundberg U, Lacerda F (1997). Cross-language analysis of phonetic units in language addressed to infants. *Science* 277:684–686. doi:10.1126/science.277.5326.684 — **abstract**
- Liberman MC, Guinan JJ Jr (1998). Feedback control of the auditory periphery: anti-masking effects of middle ear muscles vs. olivocochlear efferents. *J Commun Disord* 31:471–482. doi:10.1016/s0021-9924(98)00019-7 — **abstract**
- Lotto AJ, Kluender KR (1998). General contrast effects in speech perception: effect of preceding liquid on stop consonant identification. *Percept Psychophys* 60:602–619. doi:10.3758/bf03206049 — **abstract**
- Lotto AJ, Kluender KR, Holt LL (1997). Perceptual compensation for coarticulation by Japanese quail (*Coturnix coturnix japonica*). *J Acoust Soc Am* 102:1134–1140. doi:10.1121/1.419865 — **abstract**
- Lundstrom BN, Higgs MH, Spain WJ, Fairhall AL (2008). Fractional differentiation by neocortical pyramidal neurons. *Nat Neurosci* 11:1335–1342. doi:10.1038/nn.2212 — **abstract**
- Lyon RF (2011). Cascades of two-pole–two-zero asymmetric resonators are good models of peripheral auditory function. *J Acoust Soc Am* 130:3893–3904. doi:10.1121/1.3658470 — **abstract** (Crossref record; the coupled multi-time-scale AGC is from memory)
- Mann VA (1980). Influence of preceding liquid on stop-consonant perception. *Percept Psychophys* 28:407–412 — **memory** (the effect as described in the abstract of Lotto & Kluender 1998)
- Masapollo M, Polka L, Ménard L (2016). When infants talk, infants listen: pre-babbling infants prefer listening to speech with infant vocal properties. *Dev Sci* 19:318–328. doi:10.1111/desc.12298 — **abstract**
- McMurray B, Tanenhaus MK, Aslin RN (2002). Gradient effects of within-category phonetic variation on lexical access. *Cognition* 86:B33–B42. doi:10.1016/s0010-0277(02)00157-9 — **abstract**
- McMurray B, Kovack-Lesh KA, Goodwin D, McEchron W (2013). Infant directed speech and the development of speech perception: enhancing development or an unintended consequence? *Cognition* 129:362–378. doi:10.1016/j.cognition.2013.07.015 — **abstract**
- Messum P, Howard IS (2015). Creating the cognitive form of phonological units: the speech sound correspondence problem in infancy could be solved by mirrored vocal interactions rather than by imitation. *J Phon* 53:125–140. doi:10.1016/j.wocn.2015.08.005 — **search summary**
- Miller JD (1989). Auditory-perceptual interpretation of the vowel. *J Acoust Soc Am* 85:2114–2134. doi:10.1121/1.397862 — **abstract**
- Oertel D, Bal R, Gardner SM, Smith PH, Joris PX (2000). Detection of synchrony in the activity of auditory nerve fibers by octopus cells of the mammalian cochlear nucleus. *Proc Natl Acad Sci USA* 97:11773–11779. doi:10.1073/pnas.97.22.11773 — **abstract**
- Oganian Y, Chang EF (2019). A speech envelope landmark for syllable encoding in human superior temporal gyrus. *Sci Adv* 5:eaay6279. doi:10.1126/sciadv.aay6279 — **abstract** (the term "peakRate" is the paper's, from memory; the abstract says "local maxima in the envelope rate of change")
- Rabinowitz NC, Willmore BDB, Schnupp JWH, King AJ (2011). Contrast gain control in auditory cortex. *Neuron* 70:1178–1191. doi:10.1016/j.neuron.2011.04.030 — **abstract**
- Räsänen O, Rasilo H (2015). A joint model of word segmentation and meaning acquisition through cross-situational learning. *Psychol Rev* 122:792–829. doi:10.1037/a0039702 — **abstract**
- Shannon RV, Zeng F-G, Kamath V, Wygonski J, Ekelid M (1995). Speech recognition with primarily temporal cues. *Science* 270:303–304. doi:10.1126/science.270.5234.303 — **abstract**
- Smith SB, Cone B (2021). Efferent unmasking of speech-in-noise encoding? *Int J Audiol*. doi:10.1080/14992027.2020.1862425 — **abstract**
- Smith LB, Yu C (2008). Infants rapidly learn word-referent mappings via cross-situational statistics. *Cognition* 106:1558–1568. doi:10.1016/j.cognition.2007.06.010 — **abstract**
- Smith ZM, Delgutte B, Oxenham AJ (2002). Chimaeric sounds reveal dichotomies in auditory perception. *Nature* 416:87–90. doi:10.1038/416087a — **abstract**
- Ulanovsky N, Las L, Farkas D, Nelken I (2004). Multiple time scales of adaptation in auditory cortex neurons. *J Neurosci* 24:10440–10453. doi:10.1523/JNEUROSCI.1905-04.2004 — **abstract**

### Looked for and not usable, or not found

- A published local-rule (no backprop) system that reaches talker tolerance on raw multi-talker speech: not found
  beyond the GMM/DPGMM line (Heck et al.; Chen et al.; Jansen et al.), which is unsupervised but not neural.
- A recording of cortical neurons that subtract a talker-specific subspace: not found.
- The Hyafil et al. 2015 decoding numbers; the Chi et al. 2005 parameter tables; human MOC time constants.
