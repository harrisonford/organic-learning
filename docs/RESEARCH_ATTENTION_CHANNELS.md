# Which channel carries the message, what is only noise, and how to answer within a second

Literature survey, 2026-12-01. The questions behind it are three things Kris saw on the page (docs/LIVE.md, "Kris's
first try of the typed voice"):

1. **One channel carries the information, and the learner does not turn to it.** When he types and the camera view
   does not change, the learner does not give the typed letters its full processing; the same goes for sound.
2. **Noise makes the shown recall dance.** With only noise at the microphone the learner still "recalls" past
   pictures, and the picture keeps changing. Its sparse competitive code always picks some winners, even for noise.
3. **The answer comes 7 to 20 seconds after a word.** The turn is set by a drive that builds while no one speaks and
   is held down by a voice (Choi et al. 2015, marmoset constants). Infants answer in about 1 s.

Related reports, not repeated here: docs/RESEARCH_TURNS.md (vocal turn-taking in infants, marmosets and songbirds; the
drive and its inhibition), docs/RESEARCH_DIALOGUE_LEARNING.md and docs/DIALOGUE_PLAN.md (predicting the partner,
learning the wait from contingent replies), docs/RESEARCH_RECALL.md (what a recall is, decoding as display),
docs/RESEARCH_HOMEOSTASIS.md (time scales of homeostasis), docs/RESEARCH_VOICES.md (contrast gain control),
docs/RESEARCH_WORD_UNITS.md (stimulus-specific adaptation). Numbers taken from them are marked "earlier report".

## How to read this report

- Nothing was downloaded and run. Web pages, abstracts and PDFs were read; two PDFs were converted to text and
  searched. All searches were generic searches about the science.
- Every reference carries a reading marker:
  - **full text**: the body was read (often only the relevant passages, or the first 100,000 characters).
  - **abstract**: only the abstract, a database record of it, or a publisher's or lab's summary was read.
  - **secondary**: read only as described in another source that was read; that source is named.
  - **earlier report**: read for another report in this folder; carried over, not re-read today.
  - **listed only**: a classic named for orientation; never the only support for a claim here.
- Every claim carries a grade:
  - **strong**: replicated by several groups or methods, or textbook consensus.
  - **moderate**: one or a few direct studies, small samples, one method or one species.
  - **weak**: one source read second-hand, an extrapolation, or my own inference (marked [I]).

## Short answer

1. **Brains select a channel by turning gains up and down, at several stages, before the input arrives.** Attending
   one modality raises activity in its sensory cortex and lowers it below baseline in the other's (Johnson & Zatorre
   2005). Alpha power rises over the cortex of the modality to be ignored in the last ~300 ms before the input (Foxe &
   Snyder 2011). In mice, prefrontal cortex lowers the gain of the distracting modality's thalamus through its own
   sector of the thalamic reticular nucleus, before the stimulus (Wimmer et al. 2015), and does so through the basal
   ganglia (Nakajima et al. 2019). (strong that unattended modalities are turned down; moderate for the circuit)
2. **In those experiments a cue told the animal which channel mattered. Without a cue, change and surprise decide.**
   Unchanging input is adapted away (stimulus-specific adaptation, repetition suppression); prediction error grows
   along the auditory pathway (Parras et al. 2017); a novel sound pulls attention from a visual task (P3a at about 230
   and 315 ms, 17 ms slower answers; Escera et al. 1998); Bayesian surprise draws 72% of gaze shifts (Itti & Baldi
   2009). In theory the gain of a channel is the precision expected of it (Feldman & Friston 2010), with acetylcholine
   for expected and noradrenaline for unexpected uncertainty (Yu & Dayan 2005). (strong for adaptation and capture;
   moderate for the neuromodulator account)
3. **Channels are combined by reliability, and one local circuit gives that without learned weights.** People weight
   each sense by its inverse variance (Ernst & Banks 2002; Alais & Burr 2004), as do MSTd neurons trial by trial
   (Fetsch et al. 2012). Divisive normalisation over a pool of multisensory units, with fixed weights, gives inverse
   effectiveness, cross-modal suppression and weights that shift with each input's strength (Ohshiro et al. 2011).
   Children pick one sense and do not combine optimally until about 8 years (Gori et al. 2008). (strong for adults;
   moderate for the circuit and for children)
4. **Infants attend to what is synchronous across senses and to what is neither too simple nor too complex.**
   5-month-olds detected a rhythm change only when sight and sound were synchronous (Bahrick & Lickliter 2000);
   infants favour sound over sight (Robinson & Sloutsky 2004) and look away from sequences that are too predictable
   or too surprising (Kidd et al. 2012). (moderate)
5. **Noise tolerance is built by adaptation, step by step.** Neurons subtract the mean level and divide by the
   contrast of the recent input; contrast adaptation takes 35 ms in the midbrain and 117 ms in cortex, and noise
   tolerance rises from nerve to midbrain to cortex (Rabinowitz et al. 2013). Ferret A1 needs both a subtractive
   depression (~70 ms) and a divisive gain normalisation (~90 ms) to keep speech stable in noise (Mesgarani et al.
   2014). Human auditory cortex responds to a new background with a transient, then suppresses it within ~400 ms
   (Khalighinejad et al. 2019). **But noise alone keeps driving auditory cortex; the suppression is contingent on
   speech being present.** (strong for adaptation; moderate for the speech contingency)
6. **Cortex is never silent; a percept needs a second threshold.** Spontaneous population patterns cover the space of
   evoked ones (Luczak et al. 2009). In monkeys, weak stimuli are lost at successive stages and a report needs a
   non-linear "ignition" in frontal cortex; false alarms (5–10%) are spontaneous ignitions (van Vugt et al. 2018). A
   competitive code that always yields winners has the first stage and lacks the second. (moderate)
7. **Percepts are sticky.** Auditory objects are predictive regularity representations that compete (Winkler et al.
   2009); in ambiguous streaming perception switches only now and then (Pressnitzer & Hupé 2006); vision pulls the
   present percept towards what was seen up to ~15 s before, if attended (Fischer & Whitney 2014). (moderate)
8. **Infants in noise:** 5-month-olds know their name at 10 dB signal-to-noise, not at 5 dB; 13-month-olds at 5 dB
   (Newman 2005). Toddlers learn new words at 10 dB, not 5 dB, unless they first heard the words in quiet (McMillan &
   Saffran 2016). A synchronous face lets 7.5-month-olds separate speech at 0 dB (Hollich et al. 2005). Infants listen
   broadband and suffer more from competing speech than from steady noise (Erickson & Newman 2017). (strong for the
   need of more signal-to-noise; moderate for the numbers)
9. **The 7–20 s gap is the drive's marmoset time constants, not a decision [I].** Infants reply in about 1 s while
   they call spontaneously only about 4 times a minute (earlier report), so an infant's reply is not the spontaneous
   drive reaching threshold: it is a fast response to the partner's offset. Reacting to a speech offset takes adults
   ~280 ms without prosodic cues (Torreira & Bögels 2022). The urgency-gating model (Cisek et al. 2009) commits when
   low-passed evidence times an urgency that grows from an event crosses a bound: fast when the evidence is clear,
   later when not. It is contested as a general account (Hawkins et al. 2015). (moderate for the facts; weak for the
   application)
10. **Ranked (end of report):** (1) a gain per channel set by its own surprise, normalised across channels; (2) no
    winner and no recall unless the best match stands out from that unit's usual level; (3) fast background
    adaptation before the ear; (4) urgency from the partner's offset; (5) continuity of the shown recall; then a
    change detector feeding arousal, a synchrony bonus, and the urgency slope learned from contingent replies.

---

## 0. What the learner does now [I]

Read from the code (organic/stream.py, organic/hear_stream.py, organic/grown.py, organic/live.py) and docs/LIVE.md.

- **Every channel is taken the same way.** The eye's code, the sound kinds and the typed letters each leave traces
  tied by Hebb's rule to what the eye holds; the word typed at the turn is the form most excited by what was heard in
  the last seconds and what the eye holds. Nothing weighs a channel by whether it is changing. With a still camera
  the eye's constant contribution is as loud as ever. (strong as a reading of the code)
- **The ear normalises each band by its own running mean and variance**, so a steady noise becomes unit-variance
  fluctuation, which is what a word also looks like after normalisation. A stretch counts as sound if its smoothed
  loudness stands 1.25 times above the room's adapted floor (`room_clear`, set by hand). Anything above that is cut
  into stretches, each going to grown layers where one inhibitory unit settles the competition; the winners
  (`a > 0`) learn and feed the recall, for noise as for words (Kris's observation 2). (strong as a reading)
- **The recall shown** is the blend of the six kept views nearest to the evoked code, faint when the best stands no
  more than chance above the rest (decision 27). The threshold is on the display, after the code; the code itself
  has already fired. (strong as a reading)
- **The turn** comes from Choi et al.'s drive (threshold 1,000, self-excitation α = 0.0003 per 0.01 step), held down by
  a heard voice; arousal raised by a voice (fading over 2 s) brings it on sooner: median 6.8–8.2 s after a word with
  arousal, 13.7 s without; arousal is off on the page (VISION.md 2026-11-30 03:22; LIVE.md). (strong as a reading)

---

## A. Selecting a sensory channel

### A.1 Intermodal attention in cortex

- **The attended modality goes up, the other goes down.** In fMRI, attending melodies or shapes presented together
  raised activity in the matching sensory cortex and lowered it in the cortex of the ignored modality; ignored items
  were remembered worse (Johnson & Zatorre 2005, abstract). Even without a task, sound alone lowered visual cortex
  below baseline and sight alone lowered auditory cortex; the deactivation vanished when both came together
  (Laurienti et al. 2002, abstract). (strong as a pattern; the deactivation without a task: moderate)
- **Alpha as an active, modality-specific suppressor.** Cued to attend audition, people showed more 8–14 Hz power
  over parieto-occipital cortex than when cued to vision, concentrated in the ~300 ms before the audio-visual
  stimulus (Foxe et al. 1998; replicated with auditory cues by Fu et al. 2001; both secondary via Foxe & Snyder 2011,
  full text). Alpha is not just idling: in a design that kept both hemispheres desynchronised, it rose above baseline
  only on the ignored side (Kelly et al. 2006, secondary). Higher alpha means lower excitability: phosphene threshold
  rises with alpha power, and 10 Hz stimulation impairs detection on the stimulated side (Romei et al. 2008, 2010,
  secondary). Parietal alpha mechanisms are shared across modalities but invoked in a sensory-specific manner
  (Banerjee et al. 2011, secondary via search summary). (strong that alpha rises over the ignored modality's cortex;
  moderate that it causes the suppression)
- **Rhythm as selection.** Monkeys watching interleaved visual and auditory streams at ~1.5 Hz entrained low-frequency
  oscillations in sensory cortex to the attended stream, with opposite phase depending on which one was attended, so
  excitable phases met the attended events (Lakatos et al. 2008, secondary via later papers). (moderate)

### A.2 The thalamic gate

- **Wimmer et al. 2015 (full text).** Mice were told by a noise cue (brown: vision; blue: audition) which modality to
  use, held 0.5–0.7 s, then chose between conflicting light and sweep. 138 neurons of the visual sector of the
  thalamic reticular nucleus (visTRN) fired less when vision was to be used and more when audition was; 161 neurons of
  the visual thalamus (LGN) fired more, at baseline and evoked, when vision was used; chloride photometry showed more
  inhibition of LGN on attend-audition trials, diverging *before* the stimulus. Silencing visTRN removed the
  difference; inhibiting visTRN mainly hurt the auditory trials (visual gain stayed up when it should have gone down);
  prefrontal (prelimbic) disruption in the anticipation period hurt both and abolished the visTRN modulation.
  "visTRN dynamically controls visual thalamic gain through feedforward inhibition." (moderate: one laboratory, mice,
  15 trained animals, bidirectional manipulations)
- **The route is through the basal ganglia.** Prefrontal cortex does not project to the sensory TRN sectors; it
  reaches them through a basal ganglia pathway that lets the animal choose between vision and hearing "mainly by
  suppressing the modality that is distracting" and also helps suppress background noise (Nakajima, Schmitt &
  Halassa 2019, abstract). (moderate)
- **For the learner [I].** The biological operation is a multiplicative gain per channel, applied early (before the
  association areas), set in advance and acting by inhibition of the channel that is *not* used. In these tasks the
  setting came from a learned cue; the next sections say what can set it without one.

### A.3 Neuromodulators: expected and unexpected uncertainty

- **Yu & Dayan 2005 (abstract).** In a Bayesian model of cued attention, "acetylcholine signals expected uncertainty,
  coming from known unreliability of predictive cues within a context"; noradrenaline signals unexpected uncertainty,
  when observations contradict the context (an unsignalled switch). They interact, sometimes antagonistically.
  (moderate)
- **What acetylcholine does to the circuit.** It strengthens thalamic (afferent) input and suppresses intracortical
  feedback: nicotinic receptors boost thalamocortical synapses, muscarinic presynaptic inhibition dampens recurrent
  excitation (Hasselmo 2006; Gil et al. 1997; both secondary via search summaries; modelled by Avery et al. 2012, full
  text). So high acetylcholine means "trust the input over the internal model". (strong for the synaptic effects;
  moderate for the reading as signal-to-noise)
- **Attention as precision.** In predictive coding, attention is the optimisation of the synaptic gain of units that
  report prediction error, to the expected precision of that error (Feldman & Friston 2010, abstract). (weak: theory)
- **Noradrenaline.** The locus coeruleus fires phasically to task-relevant events, about 200 ms before the response,
  and is proposed to facilitate the response (adaptive gain theory: Aston-Jones & Cohen 2005, abstract; timing
  secondary via a review citing Aston-Jones et al. 1994 and Clayton et al. 2004). (moderate)
- **For the learner [I].** Two signals that a local learner can compute: per channel, how well its own recent input
  has been predicted (expected uncertainty, slow), and globally, a jump in any channel's statistics (unexpected
  uncertainty, fast). The first sets a channel's gain; the second resets running statistics and raises arousal.

### A.4 Habituation of the unchanging input

- **Stimulus-specific adaptation (SSA).** Auditory neurons respond less to a repeated sound and recover for a rare one,
  over several time scales (Ulanovsky et al. 2003, 2004, earlier report). Part of the deviant response is true
  deviance detection beyond adaptation in rat cortex (Taaseh, Yaron & Nelken 2011, abstract), though in awake monkey
  A1 the differential response was explained by adaptation alone (Fishman & Steinschneider 2012, secondary). With
  sequences built to separate the two, prediction-error signals are already present subcortically and grow towards
  cortex (Parras et al. 2017, abstract). (strong for SSA; moderate for the hierarchy of prediction error)
- **Vision fades without change.** A retinal image held still fades (Troxler fading); microsaccades came more often
  before a faded target returned (Martinez-Conde et al. 2006, secondary), a role later disputed (secondary). (strong
  for fading; contested for the cause)
- **Orienting and its habituation.** An orienting response follows a mismatch between the input and a stored model of
  the recent input; it habituates with repetition and returns on change (Sokolov 1963, listed only; later
  electrodermal work, secondary). Infants' looking falls with familiarisation and returns to novelty (Hunter & Ames
  1988, listed only; now under a large multi-lab test, secondary). (strong as phenomenon)
- **Not too simple, not too complex.** 7–8-month-olds were most likely to look away from events whose probability
  under an ideal learner was very high or very low (Kidd, Piantadosi & Aslin 2012, abstract; an auditory replication
  by the same group, secondary). (moderate)
- **For the learner [I].** A still camera view adapts towards zero drive in its own channel within seconds, so its
  share of the association falls without any rule about typing. The typed letters, each a change, keep their drive.

### A.5 Change detection and orienting

- **MMN and P3a.** While participants judged digits, an irrelevant sound before each: 80% standard, 10% slightly
  higher deviant, 10% novel. Deviants gave a mismatch negativity at ~150 ms and lowered the hit rate; novel sounds
  gave an enhanced N1, a P3a at ~230 and ~315 ms, and slowed answers by 17 ms. Two mechanisms: a transient detector
  (N1) and a change detector (MMN) (Escera et al. 1998, abstract). The P3a marks the involuntary turn of attention
  (Escera & Corral 2007, listed only). (strong)
- **Surprise draws gaze.** Surprise, the distance between an observer's beliefs before and after the data, computed
  by simple model neurons on video, predicted where people looked: 72% of gaze shifts went to more surprising than
  average places, 84% where all observers agreed (Itti & Baldi 2009, abstract from the lab's page). (moderate)
- **For the learner [I].** The event that should turn the learner to a channel is a change that its own model of
  that channel did not predict: the first letter after a pause, a voice onset over the room's sound. A transient
  detector (onset) and a change detector (mismatch) are two local signals per channel.

### A.6 Multisensory integration and its rules

- **The superior colliculus principles.** Multisensory neurons respond most when cues come from the same place
  (spatial rule) at about the same time (temporal rule), and the proportional gain is largest when each cue alone is
  weak (inverse effectiveness) (Stein & Stanford 2008, abstract; Stanford et al. 2005, secondary). Integration needs
  cortical input (anterior ectosylvian cortex) and develops only after birth with experience of consistent
  cross-modal events; dark-reared cats lack it (Stein & Stanford 2008, abstract; dark rearing: Wallace et al. 2004,
  listed only, described in later papers, secondary). (strong in cats; the human and cortical forms moderate)
- **For the learner [I].** Weak cues gain most from agreement: a faint word with a matching mouth or object in view
  should count for more than either alone. And integration is learned from coincidences, not wired.

### A.7 Reliability-weighted combination and its neural form

- **Behaviour.** Visual and haptic size estimates are combined with weights proportional to inverse variance, giving a
  combined variance below either (Ernst & Banks 2002, abstract). In the ventriloquist effect vision captures sound
  only when vision is the more precise; with blurred blobs sound captures vision (Alais & Burr 2004, abstract).
  Monkeys re-weight visual and vestibular cues trial by trial with reliability, and MSTd population decoding predicts
  the weights (Fetsch et al. 2012, abstract). (strong)
- **Children do not.** Under about 8 years one sense dominates (touch for size, vision for orientation) and the
  combination is not optimal until 8–10 years (Gori et al. 2008, abstract). (moderate)
- **The divisive normalisation model (Ohshiro, Angelaki & DeAngelis 2011, full text).** Each multisensory unit sums
  its inputs with fixed dominance weights, E = d₁·I₁ + d₂·I₂, then R = Eⁿ / (αⁿ + mean over the pool of Eⁿ), with
  n = 2 and α = 1. "The modality dominance weights are fixed"; the effective mixing weights change with input
  strength because the pool's activity does. The same circuit gives inverse effectiveness (super-additivity only when
  both inputs are weak), the spatial and temporal rules, and cross-modal suppression: an input that drives a unit not
  at all still suppresses it through the pool. "This result depends mainly on response saturation." (moderate: one
  model, fitted to several data sets; the suppression prediction was later tested in monkeys, secondary)
- **For the learner [I].** The learner already has the parts: a pool (one inhibitory unit) and units with fixed-then-
  learned weights. Letting the association units' inhibition be divisive over all channels' input, rather than a
  sum per channel, would give reliability-like weighting with no learned reliability.

### A.8 How infants allocate attention across channels

- **Intersensory redundancy (Bahrick & Lickliter 2000, full text).** 5-month-olds habituated to a hammer tapping an
  irregular rhythm. With synchronous sight and sound they detected a rhythm change (mean recovery 5.29 s; t(7) = 3.37);
  with sight alone (−0.55 s) or sound alone (1.11 s) they did not; with asynchronous sight and sound they did not
  either, and synchronous displays drew more initial looking (45.6 against 27.0 s). Amodal properties (rhythm,
  tempo, synchrony) are picked up first when redundant; modality-specific ones (colour, pitch) are said to be learned
  better when presented to one sense alone ("unimodal facilitation", proposed). Groups of 8–16. (moderate)
- **Synchrony helps in noise.** 7.5-month-olds separated a target passage from an equally loud distractor with a
  synchronous face, and with a synchronous oscilloscope trace, but not with a static or asynchronous face (Hollich,
  Newman & Jusczyk 2005, abstract). (moderate)
- **Auditory dominance.** 137 infants favoured auditory input, 4-year-olds alternated, adults favoured vision; younger
  participants processed mainly their preferred modality when both were present, but either one when alone (Robinson
  & Sloutsky 2004, abstract). (moderate; one group)
- **For the learner [I].** An infant-like learner should not be a perfect reliability-weigher; it should be captured
  by one channel at a time (sound first), be helped by synchrony between channels, and let a channel shown alone have
  its full processing. This is what Kris asked for: with the view still, the letters alone.

### A.9 Local mechanisms for channel selection

| Mechanism | Biology | Local form in this learner | Cheap test |
|---|---|---|---|
| Gain by own change | SSA, fading, orienting (A.4) | per channel c, a running mean and spread of its input (or of its code's change from one step to the next), τ of 1–10 s; drive to the association = input × gain g_c, g_c rising with the channel's surprise | still image + typed word: share of the typed answer and recall decided by the letters, gain on against off |
| Normalised across channels | divisive normalisation (Ohshiro 2011), thalamic gate (Wimmer 2015) | g_c = s_c / (σ + Σ_k s_k): turning one channel up turns the others down | as above, then the reverse: a new view and idle keys |
| Expected and unexpected uncertainty | Yu & Dayan 2005; ACh afferent boost | per channel, how well its input has been predicted (slow) sets trust in input over recall; a jump in any channel's statistics (fast) resets them and raises arousal | log g_c and the reset events over a page session; the reset should fire at the first key after a pause, not on every key |
| Onset and mismatch detectors | N1 and MMN/P3a (Escera 1998) | per channel, a transient detector (rise above own floor) and a change detector (input unlike the last few seconds) | count orienting events per minute in a still room against a session with talk |
| Synchrony bonus | intersensory redundancy; SC rules | a channel's gain rises when its changes coincide (±100–200 ms) with another channel's | word spoken while the view changes against while it is still; and against a delayed view |

---

## B. Noise

### B.1 How auditory cortex builds noise-invariant representations

- **Rabinowitz, Willmore, King & Schnupp 2013 (full text; ferrets, anaesthetised; auditory nerve modelled, midbrain
  and cortex recorded).** Neurons adapt to the statistics of the ongoing sound: they subtract the mean level
  (baseline invariance, median 87% nerve model, 96% midbrain, 98% cortex) and divide by its contrast (gain change 11%,
  27%, 44%; time constant negligible, 35 ms, 117 ms). Noise tolerance rises along the pathway, and "populations that
  show the strongest adaptation to stimulus statistics are also the most noise-tolerant". Limits stated by the
  authors: stationary noise only, four natural sounds, no attention. (strong for adaptation to statistics; moderate
  for its role in noise tolerance)
- **Mesgarani, David, Fritz & Shamma 2014 (full text; ferret A1).** Responses to speech stayed stable in white and
  pink noise and in reverberation; reconstructions from noisy responses were closer to the clean sound than to the
  noisy one. A linear model with a static nonlinearity "failed to suppress the distortions". A feed-forward
  subtractive synaptic depression (~70 ms) removed the additive noise floor; a feedback multiplicative gain
  normalisation (~90 ms) was needed besides for reverberation; only the two together matched the neurons. (moderate)
- **Khalighinejad, Herrero, Mehta & Mesgarani 2019 (full text; 6 patients, 167 electrodes).** Background noise
  switched every 3 or 6 s among none, jet, city and bar at 6 dB SNR. After a switch, cortex encoded the new noise for a
  transient (mean peak 670 ms), then suppressed it: noise features faded over ~390 ms and the speech representation
  recovered by ~420 ms (R² with clean speech 0.64 during adaptation, 0.91 after). Consonant recognition was worse in
  the adaptation window. A visual distraction task did not change the adaptation ("primarily a bottom-up"). The
  authors favour synaptic depression and divisive normalisation. **Noise alone evoked sustained responses: the
  suppression was "contingent upon the presence of foreground speech".** (moderate: intracranial, small sample)
- **Level adaptation.** Midbrain neurons shift their rate-level functions towards the most common levels (Dean,
  Harper & McAlpine 2005, abstract), with a time constant of about 100 ms after a switch (Dean et al. 2008,
  secondary). Contrast gain control in cortex: earlier report (Rabinowitz et al. 2011). (strong)
- **For the learner [I].** The ear's per-band z-score is the subtractive and divisive steps with one slow time
  constant. What the biology adds: (a) fast (~0.1 s) subtractive and divisive stages; (b) a transient on a new
  background, then suppression; (c) the suppression of the background is relative to a foreground, so noise *alone*
  is not made silent by adaptation; what keeps it from becoming a percept is section B.3.

### B.2 What evokes a response at all, as opposed to ongoing background

- **Onsets dominate; sustained firing is selective.** In awake marmoset A1 and belt, neurons fire throughout a sound
  only for their preferred stimulus; non-preferred sounds give a brief onset response (Wang et al. 2005, abstract).
  Onset responses are far more common than offset responses; offset responses exist and mark sound endings (reviews,
  secondary; mouse work in section C). (strong)
- **Spontaneous activity samples the same patterns.** In rat auditory and somatosensory cortex, spontaneous population
  events had the same sequential structure as evoked ones; evoked patterns fell inside a larger space that
  spontaneous events explore (Luczak, Barthó & Harris 2009, abstract). The brain also "recalls" without input; it does
  not report those patterns as percepts. (moderate)
- **Old plus new.** Bregman's old-plus-new heuristic: when a spectrum grows, the continuing part is taken as the old
  sound and only the residue is treated as a new event (Bregman 1990, listed only; described in Bendixen 2014,
  secondary). (strong as a perceptual rule)
- **For the learner [I].** An event for the ear is an onset over what continues; noise has one only at its start.

### B.3 Gating responses and recall by evidence

- **Signal detection and ignition (van Vugt et al. 2018, full text, PDF).** Monkeys reported faint gratings (contrast
  thresholds 2.5–7%) while V1, V4 and dorsolateral prefrontal cortex were recorded. Weak stimuli were lost before V1
  and between V1 and V4; intermediate ones reached V4 and were lost before frontal cortex. "For conscious detection to
  occur in the model, stimuli must elicit a threshold level of prefrontal activity that is sufficient for ignition";
  ignition is self-sustained activity by parieto-frontal recurrence. On stimulus-absent trials monkeys reported a
  stimulus 5–10% of the time: "the ignition threshold is occasionally reached on stimulus-absent trials, so that a
  false alarm occurs", prestimulus state predicting part of it. (moderate: one laboratory; the framework is debated)
- **Superstitious perception.** Shown pure noise and asked to find a letter, observers say yes sometimes, and the
  average noise they said yes to is their template (Gosselin & Schyns 2003, earlier report). People also see things
  in noise; their criterion keeps it rare. (moderate)
- **Vigilance.** Adaptive resonance theory: a winner is accepted only if its top-down prototype matches the input above
  a vigilance level; otherwise it is reset and the next tried, and if none passes a new category is made (Carpenter &
  Grossberg 1987, listed only; descriptions secondary). Proposed neural correlates (acetylcholine setting vigilance)
  are a model's claims, not tested directly in what was read. (weak as biology; strong as a working algorithm)
- **Recognition against recall.** Taking the nearest stored item is a recognition computation; it always returns
  something, also when nothing is recalled (earlier report, RESEARCH_RECALL.md section 6). (strong)
- **For the learner [I].** Two thresholds in series: the competition (which units win) and an evidence floor (is the
  best win better than this unit usually gets from background input?). With only the first, every noise stretch
  yields winners, they learn, and the recall reads them. The floor belongs to the code, before learning and before
  the display, and a false-alarm rate of a few percent is biological.

### B.4 Stability of auditory objects

- **Regularities as objects.** Auditory objects are representations of predictable regularities that generate
  expectations; competing regularity representations offer alternative interpretations and the one whose
  predictions hold is perceived (Winkler, Denham & Nelken 2009, abstract). The old-plus-new rule is the simultaneous
  form (B.2). (moderate as theory)
- **Build-up and bistability.** Segregation of alternating tones into two streams builds up over seconds, and A1
  responses in awake macaques follow the build-up (Micheyl et al. 2005, abstract). An ambiguous sequence switches
  between one and two streams with the temporal statistics of visual bistable plaids, under partial voluntary control
  (Pressnitzer & Hupé 2006, abstract). (strong for build-up and bistability)
- **Serial dependence (Fischer & Whitney 2014, full text, PDF).** Reported orientation was pulled towards the previous
  grating (peak ±8.2° when the two differed by ~28°), still significant two and three trials (~15 s) back, spatially
  tuned (s.d. 15°), and absent for an unattended previous grating. "A continuity field ... may promote visual
  stability over time." (moderate; extended to faces by the same group, secondary)
- **For the learner [I].** Show a recall only when the evoked code has held for a while (build-up), keep showing it
  until another clearly beats it (a margin, hysteresis), and let the last recall bias the next towards itself when
  the two are close (serial dependence). Noise that flickers among winners then shows nothing.

### B.5 How infants cope with noise when learning words

- **Own name in babble.** 5-month-olds listened longer to their own name at 10 dB above multi-talker babble, not at
  5 dB; 9-month-olds failed at 5 dB; 13-month-olds succeeded at 5 dB (Newman 2005, abstract). Against a single talker
  5- and 8.5-month-olds failed at 10 dB where they succeeded against nine talkers (Newman 2009, secondary via Werner
  2013). Familiar words were recognised at 5 dB, not 0 dB, at 7.5 months (Newman & Jusczyk 1996, secondary). (strong
  that infants need more signal-to-noise than adults; moderate for the thresholds)
- **Vowels in noise.** About 7-month-olds discriminated vowels near −4 dB in steady noise and gained little from dips
  in modulated noise (0.2 d′ against 1.3 for adults) (Werner 2013, full text). (moderate)
- **Word learning.** 22–24- and 28–30-month-olds learned new labels at 10 dB, not 5 dB; older toddlers who had first
  heard the labels in quiet learned at 5 dB (McMillan & Saffran 2016, abstract). (moderate)
- **Why.** Infants and children suffer more from informational masking (competing speech) than from energetic
  masking, listen across the whole spectrum rather than in the informative band ("broadband listening", Werner 2007
  via Erickson & Newman 2017), and their selective attention develops late; steady-noise perception matures around
  age 10, speech-on-speech as late as 16 (Erickson & Newman 2017, full text). (strong for the direction)
- **For the learner [I].** An infant-like ear is allowed to fail in noise. It should not hallucinate in noise: the
  biological failure is a miss (no recognition), not a false recall. Words heard in quiet first help in noise.

### B.6 Local mechanisms for noise, with cheap tests

| Mechanism | Biology | Local form | Cheap test |
|---|---|---|---|
| Fast background subtraction and gain | B.1 (70–117 ms; ~100 ms level adaptation) | per band, a subtractive depression of the recent baseline (τ ≈ 0.1 s) and a divisive gain by recent output (τ ≈ 0.1 s), in front of the present slow z-score | replay 60 s of each: room tone, fan, keyboard, music, one talker, babble; stretches cut per minute before and after |
| New-background transient | Khalighinejad 2019 | a change in the band statistics gives one onset event, then the new background is the floor | switch backgrounds every 3–6 s under words: events at switches only |
| Evidence floor on the code | ignition, vigilance (B.3) | each unit keeps a running mean and spread of its own pre-inhibition drive on background stretches; it may win only if its drive exceeds that by κ spreads; the layer may then have no winner | the same noise replay: winners per stretch and recalls per minute should fall towards zero; the 300-word typing exam at 10, 5 and 0 dB babble should keep its score at 10 dB |
| No learning without an event | ACh gating plasticity (A.3) | units learn only on stretches that passed the floor | after 30 min of noise, the word exam unchanged |
| Hysteresis of the shown recall | B.4 | a recall needs ~0.5 s of the same evoked code to appear and a margin to be replaced | changes of the shown recall per minute in noise and in speech |
| Synchrony against noise | Hollich 2005 | the synchrony bonus of A.9 lets a weak voice with a moving view pass the floor | word at 0 dB with a matching mouth video against a still frame |

---

## C. Fast turn-taking: what is new beyond docs/RESEARCH_TURNS.md

docs/RESEARCH_TURNS.md has the infant numbers (gaps 0.3–1 s in the first half-year; about 1 s across studies, Nguyen
et al. 2022), the drive and its inhibition (Choi et al. 2015), the stochastic response curve of Grijseels et al. 2024
and contingent learning. docs/DIALOGUE_PLAN.md plans the partner predictor (Voice Activity Projection), the
prediction feeding the drive, and three-factor learning of the wait. Only what is new follows.

### C.1 Why the learner is slow [I]

- The drive's constants come from marmosets, whose spontaneous calls come about every 10 s and replies about 3 s after
  the partner's call (earlier report). The learner's 7–20 s is the drive crossing its threshold, not a decision.
- Infants call spontaneously about 4 times a minute alone (Oller et al. 2019), one every ~15 s, but reply about 1 s
  after the adult stops: a reply is a separate, fast response to the partner's offset, not the spontaneous drive
  reaching threshold sooner. In marmoset infants replies become faster than the spontaneous interval only after about
  day 17 (Takahashi et al. 2016), and in the model of Grijseels et al. 2024 the response curve is the one factor that
  changes conversation statistics (all earlier report). (moderate as data; the reading is mine)

### C.2 Reacting to an offset, and predicting it

- Speakers asked to say a prepared "ja" as fast as possible answered speech-like offsets without final prosodic cues
  in 283 ms on average, against 215 ms for tone onsets; under 200 ms only 3% of the time (Torreira & Bögels 2022,
  abstract). Adult gaps near 200 ms need prediction from words and prosody; an offset reaction alone costs ~0.3 s
  plus planning. (moderate)
- Offset responses in mouse auditory cortex are partly inherited and partly generated there; reducing them impaired
  detection of a sound's end (Solyga & Barkat 2021, abstract). (moderate)
- [I] An infant's ~1 s is offset detection (~0.3 s), a short commitment, and motor time. A learner that waits for its
  own slow drive cannot reach it; one that answers the offset can, before it can predict turn ends.

### C.3 Urgency gating

- **The model (Cisek, Puskas & El-Murr 2009, abstract).** In a task where the evidence changed within a trial, choices
  fitted a model in which evidence is low-pass filtered with a short time constant and multiplied by an urgency signal
  that grows with time; commitment comes when the product crosses a bound. Clear evidence commits early, weak evidence
  late. (moderate)
- **Neurons.** Premotor and motor cortex activity combines a rapid evidence estimate with a growing urgency signal
  (Thura & Cisek 2014, secondary); urgency is proposed to come from the basal ganglia and to set the speed-accuracy
  trade-off and vigour (Carland, Thura & Cisek 2019, abstract). (moderate)
- **Contested.** Across human and monkey data sets, fixed bounds were favoured over collapsing bounds or urgency in
  most cases; the choice depended on paradigm and practice (Hawkins et al. 2015, abstract). Whether urgency is distinct
  from accumulation is still argued (later papers, secondary). (moderate that urgency is not universal)
- **Expectation of a moment.** Monkey parietal neurons carry the subjective hazard rate of a go signal, and reaction
  time follows elapsed time (Janssen & Shadlen 2005, abstract). (moderate)
- **Arousal.** Phasic noradrenaline precedes responses by ~200 ms (A.3); no test of arousal speeding responses
  through urgency was found (search summaries). (weak for that link)

### C.4 The least hand-wired way to answer within about a second [I]

- The partner's voice offset (from the ear's own offset or "quiet after sound" signal) starts an urgency that rises
  over about a second; the word forms' evidence (the present `mind_trace` excitation, low-passed over ~0.2 s) is
  multiplied by it; the first key goes when the product crosses the bound. A clear word is answered in under a second,
  an unclear one later or not at all; the slow drive stays as the spontaneous call when nothing was said.
- The urgency's slope is the learned quantity: a contingent reply from the partner after the learner's turn (the
  third factor of DIALOGUE_PLAN.md mechanism 3) raises it, an interrupted or unanswered turn lowers it; arousal (the
  existing R) scales it. The hazard of a partner reply, once the partner predictor exists, replaces the offset.
- Wrong shortcuts: a 1 s timer after silence; a fixed threshold on loudness drop; a slope tuned to hit 1 s.

---

## Ranked for this learner

Ranked by strength of the biology, how much it would change what Kris sees, and how cheap the test is. Each is a
local mechanism; none is a rule about typing, noise or timing. Candidates 2 and 5 together answer the dancing recall,
1 the typed letters, 4 the slow turn [I]; each goes in after its organic check, with its test, three seeds.

### 1. A gain per channel set by its own surprise, normalised across channels

- **Biological ground.** Unattended modalities are turned down in thalamus and cortex (Wimmer 2015; Nakajima 2019;
  Johnson & Zatorre 2005; Foxe & Snyder 2011; strong to moderate); unchanging input adapts away and change captures
  attention (SSA, MMN/P3a, surprise; strong); divisive normalisation gives reliability-like weights with fixed
  synapses (Ohshiro 2011; moderate).
- **Local form.** Each channel (eye code, sound kinds, letters) keeps a running estimate of its own input's change or
  prediction error (τ 1–10 s). Its surprise s_c sets a gain g_c = s_c / (σ + Σ_k s_k) on what it sends to the
  association, to the word choice at the turn, and to Hebbian learning there.
- **On the page.** With the view still, typed letters decide what is typed back and what is recalled; with keys idle,
  a new view does. A steady microphone hum takes no share.
- **Cheap test.** Through the page's entry points (as ~/kid-a/live/test/words_client.ts does): a still frame plus a
  typed word known to the brain, 30 words, gain on against off; then the reverse (new view, idle keys). Measure the
  share of answers and recalls that follow the letters. Three seeds.

### 2. An evidence floor on the code: no winner unless the best stands out from that unit's usual level

- **Biological ground.** Reports need a second, non-linear threshold above sensory competition (van Vugt 2018;
  moderate); spontaneous activity explores the evoked patterns without being reported (Luczak 2009; moderate); the
  biological failure in noise is a miss (Newman 2005; strong). The algorithmic form is ART's vigilance (weak as
  biology).
- **Local form.** Each grown unit keeps the running mean and spread of its own drive before inhibition. After the
  competition, a winner stays active only if its drive exceeds its own mean by κ spreads (κ set so that a few percent
  of background stretches pass, the monkeys' false-alarm rate). A layer may then answer with nothing; nothing learns
  and nothing is recalled.
- **On the page.** With noise only, the recall tile stays blank and the ear mark stays dim; a word over noise still
  brings up its picture.
- **Cheap test.** Replay 60 s of room tone, fan, keyboard and babble, and the 300-word typing exam with babble at 10,
  5 and 0 dB. Recalls per minute in noise should fall towards zero while the exam at 10 dB keeps its score.

### 3. Fast background adaptation before the ear, with a transient on a new background

- **Biological ground.** Subtractive and divisive adaptation at ~0.1 s, increasing along the pathway, makes responses
  noise-tolerant (Rabinowitz 2013; Mesgarani 2014; Dean 2005; strong to moderate); human cortex suppresses a new
  background within ~0.4 s, contingent on speech (Khalighinejad 2019; moderate).
- **Local form.** Per band, a depression of the recent baseline (τ ≈ 70 ms) and a gain divided by recent output
  (τ ≈ 90 ms) in front of the present slow z-score; a switch in band statistics gives one onset event.
- **On the page.** Fewer stretches cut from steady noise; the voice stands clearer against the room. It does not by
  itself silence noise (that is candidate 2).
- **Cheap test.** Stretches per minute for each background, and word ABX inside captions mixed with babble at 6 dB,
  against the present front.

### 4. Urgency from the partner's offset for the turn

- **Biological ground.** Infants reply ~1 s after the offset, far faster than they call spontaneously (earlier report;
  strong); offset reactions take ~0.3 s (Torreira & Bögels 2022; moderate); urgency gating of evidence (Cisek 2009;
  moderate, contested in general).
- **Local form.** C.4: offset starts an urgency rising over ~1 s; evidence of the best word form times urgency
  crosses a bound; slope scaled by arousal and learned from contingent replies. The slow drive stays for calls in
  silence.
- **On the page.** A known word said alone is typed back in about 1–2 s; an unknown one later or not at all.
- **Cheap test.** The typing exam with 3 s of quiet after each word (today, with 10 s of quiet, 2 of 19 answer): gap
  from word offset to first key, against infants' ~1 s and children's 0.5–0.9 s; the score must not fall.

### 5. Continuity of the shown recall

- **Biological ground.** Build-up over seconds and bistable dwell in auditory streaming (Micheyl 2005; Pressnitzer &
  Hupé 2006; strong); serial dependence over ~15 s, gated by attention (Fischer & Whitney 2014; moderate).
- **Local form.** A recall appears after its code has held for ~0.5 s, stays until another beats it by a margin, and
  the last recall biases the next when the two are close.
- **On the page.** No dancing; a recall changes when the word changes.
- **Cheap test.** Changes of the shown recall per minute in noise and during a repeated word; time from a new word to
  its recall.

### 6. A change detector per channel that orients and raises arousal

- **Biological ground.** MMN and P3a turn attention to change (Escera 1998; strong); noradrenaline for unexpected
  uncertainty (Yu & Dayan 2005; moderate); orienting habituates and returns on change (Sokolov, strong as phenomenon).
- **Local form.** Per channel, an onset event (rise over its own floor) and a mismatch event (input unlike the last
  seconds). A mismatch raises the existing arousal R and resets that channel's running statistics faster; it feeds
  candidate 1's surprise.
- **On the page.** The first key after a pause or a voice after silence turns the learner at once; repeated keys
  of the same word do not keep doing so.
- **Cheap test.** Orienting events per minute in a still room, with talk, with typing; arousal aligned to them.

### 7. A synchrony bonus across channels

- **Biological ground.** Intersensory redundancy (Bahrick & Lickliter 2000; moderate), synchrony against noise
  (Hollich 2005; moderate), the SC spatial and temporal rules and inverse effectiveness (strong in cats), learned from
  experience (dark rearing).
- **Local form.** A channel's gain rises when its changes coincide within ~0.1–0.2 s with another channel's; the
  coincidence weights are Hebbian, so the bonus is learned.
- **On the page.** A word said while pointing the camera at the thing, or with the face in view, counts more than
  either alone, most when the voice is faint.
- **Cheap test.** Words at 0 and 5 dB with a matching moving view, against a still frame and a view 1 s late.

### 8. The urgency slope and channel priors learned from contingent replies

- **Biological ground.** Infants learn that their sounds get answered between 2 and 5 months and adjust their pauses
  to the mother's latency (earlier report; strong to moderate); urgency adapts to reward rate (Carland 2019;
  moderate).
- **Local form.** The three-factor trace of DIALOGUE_PLAN.md mechanism 3, applied to the urgency slope of candidate
  4 and to each channel's prior gain in candidate 1 (a channel that led to answered turns is trusted more).
- **On the page.** With a responsive partner the gap drifts towards the partner's own; with a yoked one it does not.
- **Cheap test.** The partner loop, contingent against yoked, three seeds, 5-minute sessions.

---

## Not verified, left out, or uncertain

- Not in what could be read: durations of auditory bistable percepts (Pressnitzer & Hupé 2006); the urgency filter's
  time constant (Thura et al. 2012). Cisek 2009 and Yu & Dayan 2005: full texts blocked, abstracts only.
- A 2018 study (search summary only, not named) disputes that dark-reared cats lack integration, saying their default
  is competition. Not found: infants' vocal reaction time to a speech offset as such (the ~1 s is the conversational
  gap), and any test of arousal shortening turn latency through urgency. Intersensory redundancy groups are small.

## References

- Alais D, Burr D (2004). The ventriloquist effect results from near-optimal bimodal integration. Curr Biol
  14:257–262. **abstract**
- Aston-Jones G, Cohen JD (2005). An integrative theory of locus coeruleus-norepinephrine function: adaptive gain and
  optimal performance. Annu Rev Neurosci 28:403–450. **abstract**; response timing **secondary** (a review citing
  Aston-Jones et al. 1994 and Clayton et al. 2004)
- Avery MC, Nitz DA, Chiba AA, Krichmar JL (2012). Simulation of cholinergic and noradrenergic modulation of behavior
  in uncertain environments. Front Comput Neurosci 6:5. **full text** (first 100,000 characters)
- Bahrick LE, Lickliter R (2000). Intersensory redundancy guides attentional selectivity and perceptual learning in
  infancy. Dev Psychol 36:190–201. **full text** (first 100,000 characters)
- Banerjee S, Snyder AC, Molholm S, Foxe JJ (2011). Oscillatory alpha-band mechanisms and the deployment of spatial
  attention to anticipated auditory and visual target locations. J Neurosci 31:9923–9932. **secondary** (search
  summary)
- Bendixen A (2014). Predictability effects in auditory scene analysis: a review. Front Neurosci 8:60. **secondary**
  (search summary)
- Bregman AS (1990). Auditory Scene Analysis. MIT Press. **listed only**
- Carland MA, Thura D, Cisek P (2019). The urge to decide and act: implications for brain function and dysfunction.
  Neuroscientist. **abstract** (search summary)
- Carpenter GA, Grossberg S (1987). A massively parallel architecture for a self-organizing neural pattern
  recognition machine. Comput Vis Graph Image Process 37:54–115. **listed only**; vigilance described **secondary**
- Choi JY, Takahashi DY, Ghazanfar AA (2015). Cooperative vocal control in marmoset monkeys via vocal feedback. J
  Neurophysiol 114:274–283. **earlier report**
- Cisek P, Puskas GA, El-Murr S (2009). Decisions in changing conditions: the urgency-gating model. J Neurosci
  29:11560–11571. **abstract**
- Dean I, Harper NS, McAlpine D (2005). Neural population coding of sound level adapts to stimulus statistics. Nat
  Neurosci 8:1684–1689. **abstract** (search summary); Dean I, Robinson BL, Harper NS, McAlpine D (2008). Rapid
  neural adaptation to sound level statistics. J Neurosci 28:6430–6438. **secondary** (search summary)
- Erickson LC, Newman RS (2017). Influences of background noise on infants and children. Curr Dir Psychol Sci
  26:451–457. **full text**; within it, **secondary**: Werner LA (2007) on broadband listening
- Ernst MO, Banks MS (2002). Humans integrate visual and haptic information in a statistically optimal fashion.
  Nature 415:429–433. **abstract**
- Escera C, Alho K, Winkler I, Näätänen R (1998). Neural mechanisms of involuntary attention to acoustic novelty and
  change. J Cogn Neurosci 10:590–604. **abstract**
- Escera C, Corral MJ (2007). Role of mismatch negativity and novelty-P3 in involuntary auditory attention. J
  Psychophysiol 21:251–264. **listed only**
- Feldman H, Friston KJ (2010). Attention, uncertainty, and free-energy. Front Hum Neurosci 4:215. **abstract**
- Fetsch CR, Pouget A, DeAngelis GC, Angelaki DE (2012). Neural correlates of reliability-based cue weighting during
  multisensory integration. Nat Neurosci 15:146–154. **abstract**
- Fischer J, Whitney D (2014). Serial dependence in visual perception. Nat Neurosci 17:738–743. **full text** (PDF,
  searched)
- Fishman YI, Steinschneider M (2012). Searching for the mismatch negativity in primary auditory cortex of the awake
  monkey: deviance detection or stimulus specific adaptation? J Neurosci 32:15747–15758. **secondary** (search
  summary)
- Foxe JJ, Snyder AC (2011). The role of alpha-band brain oscillations as a sensory suppression mechanism during
  selective attention. Front Psychol 2:154. **full text** (first 100,000 characters); within it, **secondary**: Foxe
  JJ, Simpson GV, Ahlfors SP (1998) NeuroReport 9:3929–3933; Fu KM et al. (2001) Cogn Brain Res 12:145–152; Kelly SP
  et al. (2006) J Neurophysiol 95:3844–3851; Romei V et al. (2008, 2010); O'Connell RG et al. (2009)
- Gil Z, Connors BW, Amitai Y (1997). Differential regulation of neocortical synapses by neuromodulators and
  activity. Neuron 19:679–686. **secondary** (search summary)
- Gori M, Del Viva M, Sandini G, Burr DC (2008). Young children do not integrate visual and haptic form information.
  Curr Biol 18:694–698. **abstract** (search summary and preprint excerpt)
- Gosselin F, Schyns PG (2003). Superstitious perceptions reveal properties of internal representations. Psychol
  Sci 14:505–509. **earlier report**
- Grijseels DM, Fairbank DA, Miller CT (2024). A model of marmoset monkey vocal turn-taking. Proc R Soc B
  291:20240150. **earlier report**
- Hasselmo ME (2006). The role of acetylcholine in learning and memory. Curr Opin Neurobiol 16:710–715.
  **secondary** (search summary)
- Hawkins GE, Forstmann BU, Wagenmakers EJ, Ratcliff R, Brown SD (2015). Revisiting the evidence for collapsing
  boundaries and urgency signals in perceptual decision-making. J Neurosci 35:2476–2484. **abstract**
- Hollich G, Newman RS, Jusczyk PW (2005). Infants' use of synchronized visual information to separate streams of
  speech. Child Dev 76:598–613. **abstract** (press release reproducing it, and later citations)
- Hunter MA, Ames EW (1988). A multifactor model of infant preferences for novel and familiar stimuli. Adv Infancy
  Res 5:69–95. **listed only**
- Itti L, Baldi P (2009). Bayesian surprise attracts human attention. Vision Res 49:1295–1306. **abstract** (lab
  page)
- Janssen P, Shadlen MN (2005). A representation of the hazard rate of elapsed time in macaque area LIP. Nat Neurosci
  8:234–241. **abstract**
- Johnson JA, Zatorre RJ (2005). Attention to simultaneous unrelated auditory and visual events: behavioral and
  neural correlates. Cereb Cortex 15:1609–1620. **abstract**
- Khalighinejad B, Herrero JL, Mehta AD, Mesgarani N (2019). Adaptation of the human auditory cortex to changing
  background noise. Nat Commun 10:2509. **full text** (first 100,000 characters)
- Kidd C, Piantadosi ST, Aslin RN (2012). The Goldilocks effect: human infants allocate attention to visual sequences
  that are neither too simple nor too complex. PLoS ONE 7:e36399. **abstract**
- Lakatos P, Karmos G, Mehta AD, Ulbert I, Schroeder CE (2008). Entrainment of neuronal oscillations as a mechanism of
  attentional selection. Science 320:110–113. **secondary** (later papers describing it)
- Laurienti PJ, Burdette JH, Wallace MT, Yen YF, Field AS, Stein BE (2002). Deactivation of sensory-specific cortex by
  cross-modal stimuli. J Cogn Neurosci 14:420–429. **abstract**
- Luczak A, Barthó P, Harris KD (2009). Spontaneous events outline the realm of possible sensory responses in
  neocortical populations. Neuron 62:413–425. **abstract**
- Martinez-Conde S, Macknik SL, Troncoso XG, Dyar TA (2006). Microsaccades counteract visual fading during fixation.
  Neuron 49:297–305. **secondary** (later reviews)
- McMillan BTM, Saffran JR (2016). Learning in complex environments: the effects of background speech on early word
  learning. Child Dev 87:1841–1855. **abstract**
- Mesgarani N, David SV, Fritz JB, Shamma SA (2014). Mechanisms of noise robust representation of speech in primary
  auditory cortex. PNAS 111:6792–6797. **full text**
- Micheyl C, Tian B, Carlyon RP, Rauschecker JP (2005). Perceptual organization of tone sequences in the auditory
  cortex of awake macaques. Neuron 48:139–148. **abstract**
- Nakajima M, Schmitt LI, Halassa MM (2019). Prefrontal cortex regulates sensory filtering through a basal
  ganglia-to-thalamus pathway. Neuron 103:445–458. **abstract**
- Newman RS (2005). The cocktail party effect in infants revisited: listening to one's name in noise. Dev Psychol
  41:352–362. **abstract**
- Newman RS (2009). Infants' listening in multitalker environments: effect of the number of background talkers. Atten
  Percept Psychophys 71:822–836. **secondary** (via Werner 2013)
- Newman RS, Jusczyk PW (1996). The cocktail party effect in infants. Percept Psychophys 58:1145–1156. **secondary**
  (via Werner 2013)
- Nguyen V, Versyp O, Cox C, Fusaroli R (2022). A systematic review and Bayesian meta-analysis of the development of
  turn taking in adult-child vocal interactions. Child Dev 93:1181–1200. **earlier report**
- Ohshiro T, Angelaki DE, DeAngelis GC (2011). A normalization model of multisensory integration. Nat Neurosci
  14:775–782. **full text** (first 100,000 characters)
- Oller DK, et al. (2019). Language origins viewed in spontaneous and interactive vocal rates of human and bonobo
  infants. Front Psychol 10:729. **earlier report**
- Parras GG, Nieto-Diego J, Carbajal GV, Valdés-Baizabal C, Escera C, Malmierca MS (2017). Neurons along the auditory
  pathway exhibit a hierarchical organization of prediction error. Nat Commun 8:2148. **abstract**
- Pressnitzer D, Hupé JM (2006). Temporal dynamics of auditory and visual bistability reveal common principles of
  perceptual organization. Curr Biol 16:1351–1357. **abstract**
- Rabinowitz NC, Willmore BDB, Schnupp JWH, King AJ (2011). Contrast gain control in auditory cortex. Neuron
  70:1178–1191. **earlier report**
- Rabinowitz NC, Willmore BDB, King AJ, Schnupp JWH (2013). Constructing noise-invariant representations of sound in
  the auditory pathway. PLoS Biol 11:e1001710. **full text** (first 100,000 characters)
- Robinson CW, Sloutsky VM (2004). Auditory dominance and its change in the course of development. Child Dev
  75:1387–1401. **abstract**
- Sokolov EN (1963). Perception and the Conditioned Reflex. Pergamon. **listed only**
- Solyga M, Barkat TR (2021). Emergence and function of cortical offset responses in sound termination detection.
  eLife 10:e72240. **abstract**
- Stanford TR, Quessy S, Stein BE (2005). Evaluating the operations underlying multisensory integration in the cat
  superior colliculus. J Neurosci 25:6499–6508. **secondary** (search summary)
- Stein BE, Stanford TR (2008). Multisensory integration: current issues from the perspective of the single neuron.
  Nat Rev Neurosci 9:255–266. **abstract**
- Taaseh N, Yaron A, Nelken I (2011). Stimulus-specific adaptation and deviance detection in the rat auditory cortex.
  PLoS ONE 6:e23369. **abstract** (search summary)
- Takahashi DY, Fenley AR, Ghazanfar AA (2016). Early development of turn-taking with parents shapes vocal acoustics
  in infant marmoset monkeys. Philos Trans R Soc B 371:20150370. **earlier report**
- Thura D, Beauregard-Racine J, Fradet CW, Cisek P (2012). Decision making by urgency gating: theory and experimental
  support. J Neurophysiol 108:2912–2930. **secondary**; Thura D, Cisek P (2014). Deliberation and commitment in the
  premotor and primary motor cortex during dynamic decision making. Neuron 81:1401–1416. **secondary** (later papers
  by the same group)
- Torreira F, Bögels S (2022). Vocal reaction times to speech offsets: implications for processing models of
  conversational turn-taking. J Phon 94:101175. **abstract**
- Ulanovsky N, Las L, Nelken I (2003). Processing of low-probability sounds by cortical neurons. Nat Neurosci
  6:391–398; Ulanovsky N, Las L, Farkas D, Nelken I (2004). Multiple time scales of adaptation in auditory cortex
  neurons. J Neurosci 24:10440–10453. **earlier report**
- van Vugt B, Dagnino B, Vartak D, Safaai H, Panzeri S, Dehaene S, Roelfsema PR (2018). The threshold for conscious
  report: signal loss and response bias in visual and frontal cortex. Science 360:537–542. **full text** (PDF,
  searched)
- Wallace MT, Perrault TJ, Hairston WD, Stein BE (2004). Visual experience is necessary for the development of
  multisensory integration. J Neurosci 24:9580–9584. **listed only**; finding **secondary** (later papers)
- Wang X, Lu T, Snider RK, Liang L (2005). Sustained firing in auditory cortex evoked by preferred stimuli. Nature
  435:341–346. **abstract**
- Werner LA (2013). Infants' detection and discrimination of sounds in modulated maskers. J Acoust Soc Am
  133:4156–4167. **full text** (first 100,000 characters)
- Wimmer RD, Schmitt LI, Davidson TJ, Nakajima M, Deisseroth K, Halassa MM (2015). Thalamic control of sensory
  selection in divided attention. Nature 526:705–709. **full text** (author manuscript, first 100,000 characters)
- Winkler I, Denham SL, Nelken I (2009). Modeling the auditory scene: predictive regularity representations and
  perceptual objects. Trends Cogn Sci 13:532–540. **abstract**
- Yu AJ, Dayan P (2005). Uncertainty, neuromodulation, and attention. Neuron 46:681–692. **abstract**
