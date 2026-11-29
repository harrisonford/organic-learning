# Staying on, following and finding again: trackers, attention and the infant's face, for a nine-window eye (literature survey, 2026-11-29)

Asked for after the eye's exam on its written list of thirty clips (docs/VISION.md 09:08: the face's centre in the
eye's window 0.78 → 0.82 with the hold, 1.75 → 0.84 jumps a second, a stay with the face 0.70 → 1.15 s; habituation
nothing) and the still-photograph check (11:46: contrast-salient places hold the named thing 0.23, chance 0.21, the
middle place 0.33), and after Kris's remark that the eye "does not follow my face the way a person would". Made by a
search agent with three search sub-agents, generic queries only; nothing from this machine went into a query.
**Not yet read by a person.**

**What this adds, and what it does not repeat.** RESEARCH_GAZE.md has the priority map, reward-gated plasticity,
words as templates (Bichot et al. 2015), rise-to-threshold and one line on fixation timing (Nuthmann et al. 2010),
the fovea, and gaze following as learned from reward (Triesch et al. 2006); its second part has normalisation
across alternatives and the time course of salience against goal. RESEARCH_VISION_VIDEO.md §1–2 and its mechanisms
3–5 have the newborn face data (top-heaviness, polarity, the subcortical route and its critics), sticky fixation,
infant pursuit by age, direction selectivity and pursuit as slip-nulling. RESEARCH_PAGE_GAP.md §D has the
development of face following, sound helping to find the face, synchrony models (Hershey & Movellan; Butko et al.)
and the minimal inborn bias. RESEARCH_EYE_DEPTH.md has the ventral stages and the deeper eye. Those are cited here
by name and not re-opened. **New here:** what visual object trackers do and why they work (correlation filters,
Siamese and transformer trackers, re-detection), saliency models and the centre bias as models include it,
glimpse and object-centric models, motion segmentation; and in biology: predictive pursuit and pursuit through
occlusion, catch-up saccades, predictive remapping and trans-saccadic correction, feature templates in V4/FEF and
priming, object-based attention and object files, fixation-duration models, the talking face in adults, gaze
following and its hand-following alternative, eye contact, centre bias and its development, sticky fixation and the
infant's heart-rate-defined sustained attention. Then the eight untried mechanisms, ranked.

**Marks.** For sources: **[O]** opened this session, full text, with what was checked; **[O-abs]** opened, abstract
or landing page only; **[S]** seen only as a search engine's summary (unverified); **[M]** from memory, not opened;
**[prev]** taken from an earlier survey in this folder, not re-opened. Where a sub-agent opened a source, the mark
is the sub-agent's report of what it opened; I did not re-open those pages myself except where said. For claims:
**established**, **likely**, **contested**; **[I]** my inference; "my arithmetic" where I computed from a paper's
numbers. **BP** flags a method that needs backpropagation.

## Short answer

1. **Nothing in the eye is about the thing it is on.** Its choice is contrast and motion, recomputed every frame;
   its pursuit drifts toward any motion in the window; its hold sits on the grid place it last jumped to; nothing carries
   "what I was on" across a jump, a pause in the speaker's movement or a brief occlusion. Every tracker that works
   and every account of primate tracking has that thing: **a template of the target learned from the target, a
   velocity of the target that outlives the signal, and a check after each jump** (A1, B1–B3). *Established.*
2. **The best cheap trackers are a running average of what is being followed.** MOSSE updates its template with a
   rate of 0.125 a frame, runs at hundreds of frames a second on a CPU, and knows when it has failed: the peak of its
   own response stands 20–60 deviations above the rest while tracking and about 7 at failure, and it stops learning
   then [O]. Read as plasticity it is a Hebbian product of input and a "here" signal, divided by the input's own
   energy [I]. Deep trackers need backprop for their features, but their logic carries over: one template from the
   moment of choice, a second refreshed rarely and only under high confidence, and a whole-view search when
   confidence falls (A2).
3. **The centre alone beats the classic saliency model**: AUC 0.783 against 0.543 on MIT300 [O]; 40% of fixations
   in the central 11% of photographs [O]. That is the eye's 0.33 (middle) against 0.23 (contrast) on photographs.
   **Before building anything, score a still eye on the middle place on the exam**: if it reaches 0.82, the
   face-in-window number cannot see following and the window's middle on the face must become the headline (D0).
4. **Adult following, in numbers**: pursuit velocity is held about 190 ms after the target vanishes and decays over
   about 280 ms to 40–60% of the target's speed [O-abs]; no catch-up saccade while the eye would cross the target
   within 40–180 ms, otherwise one of 0.86 × the position error plus about 90 ms of slip [O]; the jump commits what pursuit follows;
   the colliculus holds the goal at the target, not at a place [O-abs]; after landing, corrective saccades find the
   original target 87–98% of the time from a memory of its features [O]. *Established.*
5. **A template can be the eye's own choice.** Priming of pop-out: whatever was selected biases the next selections
   for 5–8 trials, with no instruction [O-abs]; one active template at a time [O-abs]. That is a template made by
   looking, which is what the user asked for. *Established.*
6. **People keep their gaze on a single talking face 85–90% of the time** and move within it every 0.4–1 s
   (eyes, nose, mouth) [O]. Sound tells *which* face and *where in it* (the mouth, more in noise), not where a lone
   face is: with the sound off, a moving mouth does not draw adults' gaze [O]. This agrees with the eye's own weak
   synchrony probe. Infants pursue a face no better than a scrambled face [O-abs], which closes a gap left in
   RESEARCH_VISION_VIDEO.md: following is not face-specific.
7. **People return to what was worth looking at**: return saccades are about 2.7 times more frequent than expected
   in free viewing, to more salient places [O]. The eye's inhibition of return blocks the way back to the face for
   about a second after any glance away.
8. **The eight, ranked (section D):** (1) a template of what the eye holds, learned while it holds it, with a
   confidence gate; (2) pursuit of that template's peak, with catch-up saccades by the eye-crossing rule and a
   velocity memory; (3) an object file that survives jumps and occlusion, checked on landing, searched for when
   lost; (4) return to what was followed (inhibition of return weighted by the template); (5) a labile stage in
   which a saccade can still be cancelled; (6) a learned *kind* (CONLERN) trained only during the eye's own stays,
   taught by synchrony with the ear and contingency with its own voice; (7) an engaged state that grows during a
   look and suppresses the periphery by about 40%; (8) a centre prior strongest at scene onset. Mechanisms 1–3 are the
   answer to "follow my face the way a person would"; 4–5 are cheap; 6 is the answer to choosing the face before
   it moves; 7–8 are smaller.

---

## 0. The eye as it is, read in the code today

- **Choosing.** `places()` scores nine windows (half the frame, step a quarter) by centre–surround energy; `motion()`
  takes the frame difference after the best global shift of up to ±3 px (the camera's own motion discounted) less
  the frame's median. Each source is divided by its own strongest and the two are added, times (1 − inhibition of
  return, fading over 1 s). The race (`Race`, rate 1.6 a second on the page, noise 0.5) lets a place gather only by
  what it draws above the fixated place (the hold).
- **Following.** With `pursuit_tau = 0.1` s (organic/live.py) the window drifts toward the centroid of *all*
  residual motion inside it and a quarter-window margin. That is a position servo on whatever moves most in the
  field (the mouth, a hand, a passer-by), not on the thing fixated, and it stops when nothing there moves.
- **Three things the code shows that bear on the literature below [I].**
  1. *Nothing about the look of what the eye is on enters the choice.* Priority is contrast and motion only. When
     the speaker holds still the face's motion term falls to zero and contrast alone holds it; when the speaker
     moves, the face competes with every other mover on equal terms. There is no signal that persists because
     *this* is the thing being looked at: what the literature calls a template, a goal that "arrives later and
     stays" (RESEARCH_GAZE.md, second part).
  2. *The race and the hold know only the nine grid places.* Pursuit carries the window (`pos`) off the grid, but
     the hold's own draw is read at the grid place `where`, and a saccade snaps the window back to a grid place.
     The thing the hold protects is the grid place the eye last jumped to, not the pursued window.
  3. *A saccade's target is a place, never a thing.* After landing nothing checks whether what was aimed at is
     there; nothing carries "what I was on" across a saccade or a blank.
- **The measure.** The window is half the frame wide, so a central face's centre lies in four of the nine places;
  the exam's own chance for the face's centre was 0.44 on its first three clips (VISION.md 23:59). The readout is
  coarse near the top. Two readouts already printed or cheap to add separate "near the face" from "on it": the
  window's middle on the face (the exam prints it), and the share of saccades that begin and end on the face (a
  person's saccades on a talking face are mostly *within* it, eyes to mouth; section C1).

---

## A. Machine vision: what trackers and attention models do, and their nearest biology

Frame-rate arithmetic throughout: 20 frames a second, one frame 50 ms. Benchmark numbers are as the sub-agent read
them on the pages marked; every "runs at 128 × 128 × 20 on a CPU" is an estimate, not a published figure.

### A1. Correlation-filter trackers: a template learned online by a running average (established as engineering)

- **MOSSE** (Bolme et al. 2010) [O]. A filter H is learned so that correlating it with the target patch F gives a
  sharp Gaussian peak G at the target. Per frame, with ⊙ elementwise in the Fourier domain and * the conjugate:
  A ← η·G⊙F* + (1 − η)·A; B ← η·F⊙F* + (1 − η)·B; H* = A / (B + ε); η = 0.125. The patch is log-transformed,
  normalised to mean 0 and norm 1 and weighted by a cosine window (more weight near the centre); the first filter is
  built from 8 random small warps of the first frame. **Confidence**: the peak-to-sidelobe ratio PSR = (peak − mean
  of the sidelobe) / its standard deviation, an 11 × 11 region round the peak left out: **20–60 while tracking,
  about 7 at occlusion or failure**; a low PSR stops the update and lets the track be picked up again. 669 frames a
  second on a 2007-era CPU. On a face sequence every filter drifted "from the center of the face to the eye" when
  the head turned. OTB-50 precision at 20 px: 43.1% at 615 frames a second (as tabulated in the KCF paper [O]).
- **KCF / DCF** (Henriques et al. 2015) [O]. The same idea as ridge regression over all cyclic shifts of the patch,
  with a kernel; model updated by linear interpolation at rate 0.075 (pixels) or 0.02 (HOG); region 2.5 times the
  target. OTB-50 precision at 20 px: KCF-HOG 73.2% at 172 frames a second, DCF-HOG 72.8% at 292, KCF on raw pixels
  56.0%; for comparison Struck 65.6%, TLD 60.8%. No recovery when the target leaves the view.
- **DSST** (Danelljan et al. 2014) [O]: a translation filter of the MOSSE kind plus a 1-D filter over 33 scales
  (step 1.02), η = 0.025; 24 frames a second in Matlab on two cores.
- **TLD** (Kalal, Mikolajczyk & Matas 2012) [O-abs]: long-term tracking split into a short-term tracker, a detector
  that re-finds appearances seen before and resets the tracker, and P–N learning: places along the trajectory are
  labelled positive (temporal continuity), detections far from the single object's place negative (spatial
  uniqueness). OTB-50 60.8% at 28 frames a second [O, KCF table].
- **What makes them work, for this eye [I].** (1) The template is *of what is being tracked*, learned from it while
  it is tracked: nothing about faces is built in. (2) It gives a drive that does not vanish when the thing holds
  still, unlike frame difference. (3) The update is gated by a confidence that the learner computes itself (PSR),
  which is what keeps the template from drifting onto the background. (4) Re-finding is a separate search over the
  whole view when confidence is low.
- **Read as plasticity [I; no paper found that says it].** MOSSE's numerator is a Hebbian product of the wanted
  output (a peak where the eye is) and the input, with exponential forgetting; its denominator is the input's own
  energy, i.e. divisive normalisation or whitening, per spatial frequency. In the image domain the filter is a
  whitened matched filter of what the window held. The division across frequencies is not local in space; a
  spatial form (below, ranked mechanism 1) keeps the Hebbian half and uses the eye's existing whitening.
- **Nearest biology.** A template of the sought thing biases the visual map: IT neurons hold a memory template and
  non-targets are suppressed 90–120 ms before the eye moves to the target (Chelazzi et al. 1993) [O-abs]; in V4,
  during free-viewing search, cells are enhanced in parallel across the field for stimuli that share the target's
  features (Bichot, Rossi & Desimone 2005) [O-abs]; V4 tuning shifts toward the remembered cue, the "matched
  filter" hypothesis (Hayden & Gallant 2013) [O-abs]; attention to a feature multiplies responses by how similar a
  cell's preference is to it, about 12% in MT (Martinez-Trujillo & Treue 2004) [O-abs]. **Established** that such
  templates exist and guide search; **[I]** that a running average of the fixated pattern is how they are formed
  during tracking.

### A2. Siamese and transformer trackers: a fixed or gated template, features learned offline (BP)

- **SiamFC** (Bertinetto et al. 2016) [O]: response = φ(template) ⋆ φ(search) + b, with φ a network trained
  offline; the template is taken from the first frame **and never updated** ("updating … through simple strategies,
  such as linear interpolation, does not gain much performance"). 86 frames a second on a GPU; OTB-13 success AUC
  0.612 against DSST 0.554 in the same plot. **SiamRPN++** (Li et al. 2019) [O]: VOT2018 EAO 0.414, LaSOT AUC 49.6%.
- **STARK** (Yan et al. 2021) [O]: a first-frame template plus a *dynamic* template replaced only every 200 frames
  **and** only when a learned "target present" score exceeds 0.5, so as not to update when the target is occluded,
  out of view or drifted. LaSOT AUC 67.1. **TransT** (Chen et al. 2021) [O]: attention in place of correlation,
  LaSOT AUC 64.9, no dynamic template. **OSTrack** (Ye et al. 2022) [O]: LaSOT AUC 69.1 at 105 frames a second
  (GPU), no online update. **MixFormer** (Cui et al. 2022) [O-abs]: a score module picks reliable templates. A
  transformer tracker built for CPUs runs at 47 frames a second (E.T.Track; Blatter et al. 2023) [O-abs], trained by
  BP.
- **Long-term tracking** (LaSOT: 1,400 sequences, targets that leave and return [O-abs]; VOT long-term: an update
  strategy and image-wide re-detection are "critical" [O-abs]). **GlobalTrack** (Huang et al. 2020) [O-abs] searches
  the whole image every frame with no motion prior, so one failure does not carry forward (LaSOT 52.1%).
- **What carries over without backprop [I].** Not the features. The *logic*: one template from the moment of
  choice, a second one refreshed rarely and only under high confidence, and a whole-view search when confidence
  falls. Nearest biology: one "active" template in working memory guides attention while others wait (Olivers et
  al. 2011) [O-abs]; gated working-memory updating [M].

### A3. Saliency models and the centre bias: the centre alone beats the classic model

- **Itti, Koch & Niebur 1998** [O-abs]: centre–surround contrast in intensity, colour and orientation at several
  scales, normalised and summed; winner-take-all with inhibition of return. **The eye's present choice is this
  model with motion added.** Superficial colliculus neurons follow such a map in free viewing (White et al. 2017)
  [prev].
- **MIT300 benchmark** (Kümmerer et al., MIT/Tübingen; results page [O]):

  | model | AUC | NSS |
  |---|---|---|
  | **a centre-bias map alone** | **0.783** | **1.10** |
  | Itti–Koch, original | 0.543 | 0.41 |
  | Itti–Koch, GBVS implementation | 0.781 | 1.11 |
  | GBVS (Harel, Koch & Perona 2006) | 0.806 | 1.25 |
  | AIM (Bruce & Tsotsos) | 0.762 | 0.88 |
  | SUN (Zhang et al. 2008) | 0.694 | 0.76 |
  | Judd et al. 2009 | 0.810 | 1.19 |
  | DeepGaze IIE (BP) | 0.883 | 2.53 |
  | people (gold standard) | 0.934 | 3.14 |

  Only learned deep models clearly beat the centre. Much of the gain of GBVS and of reimplementations of Itti–Koch is
  their own implicit centre bias: SUN's authors show that border handling alone gives a uniform map ROC 0.62–0.73,
  and a centred Gaussian 0.80, above the published models of the day (Zhang et al. 2008) [O].
- **How big the bias is.** In 1,003 photographs, 40% of fixations fall in the central 11% of the image and 70% in the
  central 25%; a model with every feature except the centre does about as well as the centre alone (Judd et al.
  2009) [O]. The first response to a scene's onset is to look at the screen's centre, whatever the image or task
  (Tatler 2007) [O-abs]. **A baseline with no fitting** (Clarke & Tatler 2014, ten datasets) [O]: a Gaussian with
  zero mean and covariance diag(σ², v·σ²), coordinates in half-widths (x from −1 to 1), **σ² = 0.22–0.23 and v =
  0.45**: the vertical spread is less than half the horizontal, and setting v to the aspect ratio "does not capture
  all of this effect"; early in a view σ² is smaller (they give σ² = 0.23 − 0.29/n for the first n < 10 fixations).
  *For the nine places* (centres at −0.5, 0, +0.5 half-widths; my arithmetic): relative weight 1 for the middle,
  0.57 left and right, 0.28 above and below, 0.16 at the corners.
- **How models put it in.** A multiplicative prior on the map (adding its logarithm), as DeepGaze does [O]; a
  distance-to-centre feature (Judd); implicitly through borders; or cancelled in the shuffled-AUC metric.
- **Oculomotor biases beyond the centre.** A model built only on how eyes tend to move (amplitudes, directions,
  the centre), blind to the image, outperformed popular salience models (Tatler & Vincent 2009) [O-abs; no number
  on the page]. In free viewing, periods of local scanning with small saccades alternate with large relocations, and
  small corrective saccades follow large ones; reversals of 180° are *more* common than many other changes of
  direction (Tatler & Vincent 2008) [O].
- **Faces in saliency.** A face was fixated first in 61.4% of trials and within two fixations in 88.9%; adding a face
  detector's channel at equal weight beat plain saliency on 154 of 176 images (Cerf et al. 2008) [O]. In
  conversation videos, faces, especially talking ones, explain gaze best, the soundtrack makes viewers follow the
  turns of speech, and low-level saliency "was not a relevant predictor" (Coutrot & Guyader 2014) [O-abs].
- **Scanpath models.** SceneWalk (Engbert et al. 2015) [O-abs]: a leaky attention map driven by saliency and a
  leaky inhibitory map of where the eye has been; selection from their difference. DeepGaze III (Kümmerer et al.
  2022) [O]: up to four previous fixations as inputs; scene content matters more than history; no explicit
  inhibition of return. LATEST is in B6.

### A4. Glimpse models (choosing among a few places)

- **Recurrent attention model** (Mnih et al. 2014) [O]: MNIST error 1.29% with six 8 × 8 glimpses; trained by
  backprop and REINFORCE; the authors found it "difficult to learn policies over more than 25 possible discrete
  locations" — nine places is in the range where such policies are learnable.
- **Infomax control of fixation** (Butko & Movellan 2010) [O]: a belief over a grid of possible target places,
  updated multiplicatively by each place's observation, whose reliability falls with distance from the fixation;
  the next fixation is chosen to gain the most information; the policy is learned by policy gradient (weight sharing
  cut 14,641 parameters to 61 and learning 20 times faster). 90% correct on 49 alternatives about 1.1 fixations
  sooner than greedy and 3.5 sooner than random; face search twice as fast as a full scan. The per-place belief
  update is local; the choice compares all places. Nearest biology: a Bayesian priority map in colliculus / LIP, and
  looking where uncertainty falls most (Najemnik & Geisler 2005) [prev].

### A5. Objects: slots and object files

- **Slot Attention** (Locatello et al. 2020) [O]: K slots compete for the input features through a softmax over
  *slots*; each slot becomes a weighted mean of what it won, refined three times; ARI 98.8 on CLEVR6. **SAVi** (Kipf et
  al. 2022) [O]: the same frame after frame, trained to predict optical flow; a slot can be *seeded* by a point on the
  first frame, which is how a chosen object is followed (FG-ARI 93.8 with centre-of-mass seeding); 30 h on eight GPUs
  to train. Both **BP**.
- **What carries over [I].** A small number of records, each owning the part of the input it best explains, seeded
  by where the eye lands, carried frame to frame. Nearest biology: object files (Kahneman, Treisman & Gibbs 1992) and
  FINST indexes (Pylyshyn & Storm 1988); B5.

### A6. Moving-object segmentation from motion

- **Dominant motion plus residual** (Odobez & Bouthemy 1998) [O]: fit an affine model of the whole view's motion by
  a robust (M-estimator) least squares; pixels with a large normalised residual move by themselves. The eye's
  `motion()` is the translation-only, ±3 px version of this. An affine fit adds zoom and rotation (a person leaning
  toward the laptop) at well under a millisecond a frame at 128 × 128 (estimate).
- **Motion grouping** (Yang et al. 2021) [O]: a slot-style network segments optical flow alone into object and
  background, self-supervised; DAVIS2016 Jaccard 68.3; needs a heavy flow network and **BP**. Brox & Malik (2010)
  cluster long point trajectories by common fate [S].
- **Nearest biology.** MSTd units tuned to whole-field self-motion and MT surround suppression for object motion [M];
  common fate as a grouping principle. **Established** that residual motion after removing self-motion marks
  objects; what is missing in the eye is not this signal but a *region* built from it (B5, ranked 3).

### A7. Explicit links between trackers and biology

Mahadevan & Vasconcelos (2012) [O-abs] treat tracking as top-down, feature-tuned centre–surround saliency, report
that people track salient targets more reliably, and give a V1/MT/LIP-style implementation. Hierarchical attentive
recurrent tracking (Kosiorek et al. 2017) [O-abs] is cortex-inspired but **BP**. No paper found treats the
correlation-filter update as a Hebbian rule.

| machine mechanism | nearest biology | how close |
|---|---|---|
| running-average template (MOSSE, KCF) | IT/V4 template, feature-similarity gain, matched filter | function close; the Hebbian reading is mine |
| confidence (PSR) gating the update | match enhancement in IT/V4; gated working memory | moderate |
| re-search of the whole view on low confidence | saccade to the template-weighted peak of the colliculus/FEF map | close in function |
| prior around the last position, moved by the eye's own shift | predictive remapping (B3) | close; no tracker has it, the eye can |
| tracker + detector + P–N learning (TLD) | pursuit (MT/MST) + saccadic recapture + object-file continuity | architecture close |
| centre-bias prior | central fixation bias (behaviour; mechanism unclear) | behavioural |
| seeded slots | object files, FINST indexes | conceptual |
| dominant-motion fit and residual | MSTd self-motion, MT surround | close |

---

## B. Adult biology: staying on, following and finding again

All sources in B were opened by a search sub-agent this session, as marked; most are abstracts, and numbers not on
an abstract are flagged. One frame of the eye = 50 ms.

### B1. Pursuit keeps going when the motion signal stops (established)

- **Velocity memory.** When a pursued target vanishes, eye velocity does not drop to zero: deceleration starts about
  190 ms after disappearance and lasts about 280 ms, settling near 60% of target velocity (55%, 47%, 39% at 5, 10,
  20 °/s when velocities are random); 300 ms or less of viewing sets the remembered velocity (Becker & Fuchs 1985)
  [O-abs]. With an 18 °/s target blanked for 1 s, the minimum was 47% of the pre-blank velocity, followed by
  recovery scaled to the *expected* velocity in 86.4% of presentations; saccades during the blank made up whatever
  the smooth drift had not covered, so gaze at reappearance did not depend on how far smooth pursuit had gone, and
  smooth movement alone aligned gaze in only 8% of 882 responses (Orban de Xivry, Bennett, Lefèvre & Barnes 2006)
  [O]. Seven of nine people re-accelerated before reappearance (Bennett & Barnes 2003) [O-abs].
- **It is learned.** Rewarding good tracking through blanks raised the blank gain from 0.59 to 0.89 over 8–10 daily
  sessions; yoked controls 0.60 → 0.63 (Madelain & Krauzlis 2003) [O-abs]. A predictive drive builds over the first
  2–4 cycles of a repeated motion, peaks about 200 ms after a flash and decays with a time constant of 0.5–2 s
  (Barnes & Asselman 1991) [O-abs].
- **One estimator, two sources.** A model with two Kalman filters, one on what the retina sees and one a memory of
  the target's motion, weighted by their reliability, gives anticipatory pursuit, pursuit through a blank and
  zero-lag tracking of a sinusoid without switching controllers (Orban de Xivry, Coppe, Blohm & Lefèvre 2013)
  [O-abs]. **Likely** as an account. Reviews: prediction shows as anticipatory pursuit, pursuit through occlusion
  and better tracking of self-generated or biological motion, retinal motion being one cue among several (Barnes
  2008; Kowler, Rubinstein, Santos & Wang 2019) [O-abs].
- **Where it lives.** Foveal MT pursuit cells fall silent when the target is blinked off; dorsomedial MST cells go on
  responding (Newsome, Wurtz & Komatsu 1988) [O-abs]; 85 MST neurons responded alike to pursuit of a real and of an
  "imaginary" target, MT neurons not (Ilg & Thier 2003) [O-abs]; a parietal population codes target motion in
  world coordinates (Ilg, Schumann & Thier 2004) [O-abs]; in the FEF pursuit area 75% of neurons kept discharging
  for up to 500 ms after blanking while eye velocity dropped (Fukushima et al. 2002) [O-abs].
- **For the eye [I].** Its pursuit stops the moment nothing moves in the window (a speaker who pauses). The biology
  keeps a velocity of *the target*, in world (frame) coordinates, held about 4 frames and then decaying over about
  6 frames toward half, and lets a saccade absorb the position error that builds meanwhile.

### B2. Catch-up saccades: when to jump and how far (established)

- **When.** The eye-crossing time T_XE = −(position error) / (retinal slip) is the time until the eye would cross
  the target at the present slip. With T_XE between **40 and 180 ms** no saccade comes and tracking stays smooth;
  outside it a saccade follows after about 125 ms (de Brouwer, Yuksel, Blohm, Missal & Lefèvre 2002) [O-abs].
- **How far.** From 2,825 catch-up saccades in six people: saccade amplitude = 0.09 + **0.86·PE + 0.091·RS**
  (R = 0.98, PE in degrees, RS in °/s, both sampled about 100 ms before the saccade): slip is extrapolated by about
  91 ms; the slip term saturates above 15 °/s; the pursuit velocity is added on top of the saccade (de Brouwer,
  Missal, Barnes & Lefèvre 2002) [O].
- **One process.** Saccades and pursuit share target selection and error signals (Orban de Xivry & Lefèvre 2007;
  Krauzlis 2004) [O-abs]. With two moving targets, pursuit first *averages* their motions and is enhanced for one
  only after a saccade selects it, even when the saccade comes after 300 ms (Gardner & Lisberger 2001) [O-abs]:
  **the jump commits what is followed**.
- **The colliculus holds the goal, not the place.** Its neurons encode the eye-to-target mismatch for saccades and
  pursuit alike (Krauzlis, Basso & Wurtz 1997) [O-abs]; rostral "fixation" cells are active during pursuit, tuned to
  small position errors (Krauzlis, Basso & Wurtz 2000) [O-abs], and stay active through brief blinks of the target
  (Krauzlis 2001) [O-abs]; they are more active tracking an *invisible* midpoint between two bars (Hafed & Krauzlis
  2008) [O-abs]; silencing part of the map shifts where gaze rests during tracking (Hafed, Goffart & Krauzlis 2008)
  [O-abs]; subthreshold stimulation biases which target is chosen for pursuit and saccades (Carello & Krauzlis 2004)
  [O-abs]. Fixation cells pause 33–36 ms before a saccade and keep firing during pursuit (Munoz & Wurtz 1993) [O-abs].
- **For the eye [I].** The hold is right in kind (B6), but it is held at a grid place; in the biology it is held at
  the *target's estimated position*, and small errors drive drift while only an error outside the fovea drives a
  jump. Translated: stay smooth while T_XE predicts crossing in 1–3.6 frames; otherwise jump, 2–3 frames later, by
  0.86·PE plus about two frames of slip, carrying the pursuit velocity through the jump.

### B3. Across a saccade: remapping and checking the target (established for correction; remapping's form contested)

- **Remapping.** Some LIP receptive fields shift before a saccade to where the stimulus will be (Duhamel, Colby &
  Goldberg 1992) [O-abs]; 32 of 39 LIP neurons responded to stimuli in their future field even 400 ms before the
  saccade (Kusunoki & Goldberg 2003) [O-abs]; the corollary discharge runs colliculus → mediodorsal thalamus → FEF,
  and silencing it impairs the second of two saccades, not single ones (Sommer & Wurtz 2002) [O-abs], and the FEF's
  presaccadic field shift with it (Sommer & Wurtz 2006) [O-abs]; just before a
  saccade FEF fields converge on the target by up to 18° and the share of fields covering it triples (Zirnsak et al.
  2014) [O-abs]. **Of attention:** attention appears at the attended thing's future retinal place before the saccade
  (Rolfs, Jonikaitis, Deubel & Cavanagh 2011) [O-abs], but a replication (n = 10) found it beat only a distant
  control, from −64 to −24 ms, and not near controls (BF01 = 3.21): attention spreads round the saccade's target
  rather than jumping to a remapped spot (Arkesteijn et al. 2019) [O]. Stability comes from remapping a few attention
  "pointers", not the image (Cavanagh et al. 2010) [O-abs]. **Contested** in its exact form.
- **The saccade target is checked, the rest is assumed.** A target displaced during a saccade is hard to notice,
  but if it is blanked for 50–300 ms after the saccade, displacements of 0.33° in 6° saccades are seen reliably: the
  system assumes the target is where it lands if it is there at once (Deubel, Schneider & Bridgeman 1996) [O-abs].
  Displacing the saccade target object is noticed about twice as often as displacing the background (Currie et al.
  2000) [O-abs].
- **Corrective saccades use a memory of the target's features.** With the array rotated during the saccade,
  corrective saccades reached the original target 98.1% of the time among 12 colour discs and 87% among 8 novel
  objects (100% alone), 39–46 ms slower among distractors; a colour-memory load cut accuracy from 90.2% to 80.8%, a
  verbal load did not; 96% correct even when the rotation went unnoticed (Hollingworth, Richard & Luck 2008) [O].
  **Established.**
- **For the eye [I].** The camera does not move when the eye's window does, so remapping in frame coordinates is
  exact and free: the jump is known. What the eye lacks is the *check*: store the features of what it aimed at,
  compare after landing, and if they are not at the window's middle, search the landing neighbourhood and correct
  within 4–5 frames.

### B4. Templates and selection history (established)

- IT memory template (Chelazzi et al. 1993), parallel feature enhancement in V4 with spatial enhancement added
  later (Bichot et al. 2005), feature-based attention in FEF before V4, larger when fewer saccades are needed (Zhou
  & Desimone 2011), feature-similarity gain of about 12% in MT (Martinez-Trujillo & Treue 2004) — all [O-abs]; one
  active template at a time (Olivers et al. 2011) [O-abs]; a model in which a prefrontal template sensitises V4 and
  IT and FEF re-entry adds spatial gain before the saccade (Hamker 2005) [O-abs].
- **Priming of pop-out: a template made by selecting, with no instruction.** The previous target's feature biases
  the next selection automatically; one trial's trace lasts about 5–8 trials, roughly 30 s (Maljkovic & Nakayama
  1994) [O-abs]; the target's position is primed too (1996) [O-abs]. Selection history is a third source of priority
  beside goals and salience (Awh, Belopolsky & Theeuwes 2012) [O-abs].
- **For the eye [I].** This is the eye's own "what to follow" signal: a running average of the features of what it
  chose and held, multiplying each place's drive by about 1 + g·similarity, g of order 0.1–0.3, decaying per
  selection (5–8) more than per second.

### B5. Objects: attention spreads over the object; files persist by space and time (established)

- **Same-object advantage**: with two rectangles and a cue 75% valid, a target at the uncued end of the cued
  rectangle is found faster than one equally far on the other rectangle (Egly, Driver & Rafal 1994) [O-abs; about
  10–15 ms, M]. In V1, all segments of an attended curve are enhanced together (median modulation 0.27), from about
  235 ms, 200 ms after the visual response (Roelfsema, Lamme & Spekreijse 1998) [O].
- **Object files**: a preview benefit specific to the object a letter appeared in, unchanged with previews up to
  1 s and gaps to 590 ms (Kahneman, Treisman & Gibbs 1992) [O-abs]. **Tracking**: up to 5 of 10 identical moving
  objects at 87%, where serial scanning predicts about 40% (Pylyshyn & Storm 1988) [O-abs]; capacity from 8 slow
  objects to 1 fast (Alvarez & Franconeri 2007) [O-abs]; tracking survives full occlusion when objects disappear and
  reappear at an occluding edge, even an invisible one, and fails when they shrink to nothing and grow back (Scholl &
  Pylyshyn 1999) [O-abs]; persistence is computed from space and time, not surface features (Mitroff & Alvarez 2007;
  Flombaum & Scholl 2006) [O-abs]; review Scholl (2001) [O-abs].
- **For the eye [I].** The hold should cover every window that holds the fixated object, so moving within it is not
  leaving it; a record of the object (position, velocity, template) should outlive an occlusion that happened at an
  edge; matching should go first by predicted path, then by look; two to four records at most.

### B6. How long to stay (models likely; the components established)

- **CRISP** (Nuthmann, Smith, Engbert & Henderson 2010) [O]: a random-walk timer (mean 250 ms, 11 states) starts
  saccade programs; foveal processing difficulty slows it; each program has a **labile stage of 180 ms** in which a
  newer program cancels it, then a non-labile 40 ms and execution 40 ms. In simulation 79% of fixations had no
  cancellation, 16.5% one, 3.5% two. Mean fixations 267 ms in memorising, 232 ms in search.
- **Mixed control** (Henderson & Pierce 2008) [O-abs]; with the scene withheld 0–800 ms at the start of a fixation,
  one population of fixations ignored the delay (slope 0.05) and another waited it out (slope 1.06; numbers from the
  CRISP paper [O]). **Asymmetry**: darkening the scene lengthened fixations at once, brightening did not shorten them
  (Walshe & Nuthmann 2014) [O-abs].
- **LATEST** (Tatler, Brockmole & Carpenter 2017) [O]: each candidate place runs its own stay-or-go LATER decision;
  go evidence from what is there and the cost of the saccade, stay evidence from what is at the fovea; richer foveal
  content (edges, salience, rated interest) slows the decision; AUC 0.62 for where people look, against 0.52–0.63 for
  eight salience models.
- **Others**: separate "when" and "where" with a fixate centre and a move centre inhibiting each other (Findlay &
  Walker 1999) [O-abs]; an autonomous timer whose mean adapts to task and history (ICAT; Trukenbrod & Engbert 2014)
  [O-abs].
- **For the eye [I].** The hold is the fixate centre; what is missing is a labile stage (a crossing is not yet a
  saccade: for about 3–4 frames a rise of the held place's draw can cancel it) and a stay term that comes from the
  *fixated thing's* value rather than its momentary contrast and motion. Habituation of unchanging places, which
  removed draw elsewhere, added nothing; the literature puts the lever on the stay side.

### B7. Returning is normal (established in free viewing)

In more than 550,000 fixations from 235 people, return saccades were far more frequent than expected from saccade
statistics (to the place fixated two before: 0.0108 against 0.0040 in controls, about 2.7 times), return locations
were more salient (AUC 0.733 against 0.670 for ordinary fixations), and there was no extra temporal inhibition before
returns once saccadic momentum was allowed for (Wilming, Harst, Schmidt & König 2013) [O, first 100,000 characters].
Reversals of 180° are more common than many other changes of direction (Tatler & Vincent 2008) [O]. **For the eye
[I]:** its inhibition of return is total on leaving and fades over 1 s, so a glance away from the face blocks the
way back for about a second; people go back to what was worth looking at.

---

## C. Development and social attention

### C1. What a person does with a talking face: the behaviour to aim at (established)

| study | viewers, material | what they did |
|---|---|---|
| Võ, Smith, Mital & Henderson 2012 [O] | 88 adults, two interview clips (~2 min), 44 with speech and 44 without | faces got **87% of fixations with speech, 82% without**; no general preference for the eyes (eyes, nose, mouth equal shares); eye contact with the camera raised eye looking; talking raised mouth looking **only when the speech was audible**; fast head motion pulled gaze to the nose as an anchor |
| Vatikiotis-Bateson, Eigsti, Yano & Munhall 1998 [O] | 10 adults, 35–45 s monologues, four noise levels | time on the mouth from about 35% to 55% as noise rose; the eyes still 45% at high noise; eye-to-mouth transitions halved and mouth fixations 3.5 times longer; eye movements not locked to speech sounds |
| Foulsham, Cheng, Tracy, Henrich & Kingstone 2010 [O] | 25 adults, 20-s clips of three-person groups | 77% of fixations on the people (37% of the screen); the speaker got 47–49% while talking; mean fixation 377 ms; **mean continuous gaze on one person 810 ms** |
| Hirvenkari et al. 2013 [O] | 19 adults (plus 9 sound-only, 9 picture-only), a 5.5-min two-person conversation | the current speaker got 74% of gaze; shifts to the new speaker peaked **about 0.5 s after the turn change**, no anticipation; with one sense only, shifts came about 200 ms later and 20% fewer |
| Rogers, Speelman, Guidetti & Longmuir 2018 [O] | 49 people in live four-minute conversations | gaze off the partner's face 29% of the time while speaking, **10% while listening**; of face gaze, eyes 43–48%, mouth 29–34%; fixations just under 1 s; mutual face-gaze episodes 2.2 s, eye contact 0.36 s; each person keeps a stable place on an eye-to-mouth axis (r = 0.93–0.94) |
| Coutrot & Guyader 2014 [O-abs], 2015 [O] | 40 adults, 15 meeting videos | faces weigh more than three times bodies; centre bias and static or moving salience "barely significant"; speaking faces weigh more than silent ones, most with sound |

**What this says for the exam [I].** A listener keeps gaze on a single talking face about 85–90% of the time and
leaves it rarely, but within it makes saccades every 0.4–1 s between eyes, nose and mouth. The eye's 0.84 jumps a
second and 1.15 s stays are in the human range *for stays on one person* (0.81 s in groups, 2.2 s for mutual face
gaze); what differs is probably *where in the face* the window sits and *how often it leaves the face*. Readouts
that would show it: the window's middle on the face, departures from the face per second, and the share of jumps
that land on the face again. Sound's role in the data is in **which** face (the speaker) and **where in it** (the
mouth, more with noise), not in finding a lone face: without sound adults' gaze does not go to a moving mouth. That
fits the eye's own synchrony probe (VISION.md 23:56: true sound above shifted in 65% of clips, change alone pointed
better).

### C2. Infants and the talking mouth (established for the shift; synchrony's causal role likely)

- The share of looking on the eyes fell from .25–.32 at 6 months to .15–.21 at 12, the mouth stayed at .25–.32 and
  exceeded the eyes at 9–12 months, and the mouth got more looking on speaking than smiling trials at every age
  (Tenenbaum et al. 2013, n = 97, 65, 62) [O].
- **Synchrony itself steers to the mouth, at one age**: with the sound leading the picture by 666 ms, 10-month-olds
  lost their mouth preference, no other age did; 8-month-olds still looked at the mouth .36–.40 against .12–.17 for
  the eyes when desynchronised (Hillairet de Boisferon et al. 2017, n = 93 + 81) [O]. With a speaker trying to engage
  the infant, 3–4-month-olds looked about equally at eyes and mouth and 9-month-olds more at the eyes (Wilcox et al.
  2013) [O-abs]; with still faces, infants of 4.5–6.5 months concentrate on the eyes (Oakes & Ellis 2013) [O-abs].
- Eye looking **rises** by 3.6% a month from 2 to 6 months in typical infants while body looking falls 4.3% a month;
  in infants later diagnosed with autism it falls 4.8% a month; mouth looking peaks about 18 months (Jones & Klin
  2013, 25 + 11 boys, ten sessions) [O].
- **Pursuit of a face is no better than of a scrambled face** in 71 infants of 1–18 months (131 recordings; targets
  of 1.2° and 4.7° at 7.5–30 °/s; gain about 0.8 by 6 months) (Pieh, Proudlock & Gottlob 2012) [O-abs]. This answers
  a gap listed in RESEARCH_VISION_VIDEO.md: following is not face-specific; the newborn's face advantage is in how
  long tracking persists, which belongs to staying (the hold, C5), not to the pursuit gain.

### C3. CONSPEC and CONLERN as a two-process learner (likely as an account; the mechanism contested)

- CONSPEC biases the newborn toward face-like patterns; CONLERN learns "the visual characteristics of conspecifics"
  and does not affect looking until about 2 months (Morton & Johnson 1991) [O-abs]. That CONSPEC's *job* is to load
  CONLERN's input with faces is how later writing puts it [M]. Two-month-olds but not one-month-olds prefer a natural
  over a scrambled schematic face in ordinary viewing (Maurer & Barrera 1981) [O-abs]; moving the internal features
  changed preference only at 5 months (Johnson, Dziurawiec, Bartrip & Morton 1992) [O-abs].
- **Chicks show the logic most cleanly** (McCabe 2019 review) [O]: a predisposition for the head and neck region
  appears without exposure, can be switched on by unrelated stimulation (handling, light) 10–40 h after hatching,
  survives lesions of the forebrain area that stores the imprinted object, and is not species-specific (stuffed
  ducks and polecats also attract). The bias makes it likely that imprinting locks onto something animal-like;
  learning then makes the choice specific. **Established in chicks.**
- **Models of "a bias chooses the input, then a learner takes over".** O'Reilly & Johnson (1994) [O-abs]: recurrent
  excitation with lateral inhibition gives hysteresis (activity *stays* on the current object), and with a Hebbian
  covariance rule this learns position-invariant codes of what was stayed on, and a sensitive period; no
  predisposition inside. Nagai, Hosoda & Asada (2003) [O]: a robot's built-in salience looks at a bright object,
  right for joint attention only by chance; a network learns from the caregiver's face to a gaze shift, trained only
  when attention succeeds, and a sigmoid gate hands control from the built-in to the learned controller as the
  learner becomes reliable (the face window is cut out by the system, not found). Ullman, Harari & Dorfman (2012)
  [O; also RESEARCH_BIO_AI.md]: a built-in "mover" event (a cell stable ≥ 2 s, motion in and out within 1 s, stable
  again ≥ 2 s with a changed look) found hands in 65% of mover patches, where salience methods found under 2%.
- **For the eye [I].** The race of contrast and motion is the CONSPEC part. What has never been built is the CONLERN
  part learning *from what the eye stayed on*: the hold supplies O'Reilly & Johnson's hysteresis for free, and on
  talking-head video the eye stays on the face 0.82 of the time, so the input it would learn from is mostly faces.
  The Hebbian priority of 11:32–11:46 learned a position because its teacher was motion in every frame, not the
  eye's own holds.

### C4. Gaze following, hands and contingency (established in infants; mostly out of reach at this resolution)

- Following an adult's gaze becomes more common between 2 and 14 months (Scaife & Bruner 1975) [S; the
  proportions often quoted are from memory and not used]; 3–6-month-olds follow head and eye turns to targets in
  view (D'Entremont, Hains & Muir 1997) [S]; from about 10 weeks an averted gaze speeds orienting to its side
  (Hood, Willen & Driver 1998) [S].
- Young infants are cued by **motion**: at 4–5 months cueing needs the eye movement to be seen, and with the pupils
  still and the face moving they follow the motion's direction (Farroni et al. 2000) [S]; newborns are cued only
  when the shift is visible (Farroni et al. 2004) [S]. Butterworth & Jarrett's (1991) [S] "ecological" stage (about
  6 months): the infant turns the way the adult turns and the target's own salience finds the object.
- **Ostension gates following**: 6-month-olds follow a head turn only after direct gaze or infant-directed speech
  (Senju & Csibra 2008) [O-abs]; 8-month-olds followed the "turn" of a faceless object that had responded
  contingently to their own looking (15 infants against 1), not a non-contingent replay (Deligianni et al. 2011) [O].
  At 10 months infants follow eyes open more than eyes closed (33 of 48 against 19 of 48), at 9 months a head turn
  either way (Brooks & Meltzoff 2005) [O].
- **Hands more than eyes**: in toy play at 13.5 months, infants looked at the parent's face 11.6% of the time; the
  pair looked at the same thing 42.6–51.4% of the time; someone held an object 93% of the time, and infant looking
  followed hands more than gaze (Yu & Smith 2013, 17 dyads) [O]. In toddlers' head cameras one object dominated 30%
  of frames (parents 8%), 54% of the time in the toddler's own hands (Smith, Yu & Pereira 2011) [O].
- **For the eye [I].** At 128 × 128 a face 0.36 of the frame wide has eyes a few pixels across; gaze direction is not
  readable, a head turn is (coherent sideways motion). The buildable parts are a head-turn prime (the neighbouring
  place in the direction of a turn gains for about 1 s, only after an ostensive cue the eye measures itself), and
  contingency (C3). Not ranked: they serve "what is he showing me", not "stay on his face".

### C5. Centre bias: what causes it and how it develops (established as behaviour)

- In MTV-style clips cut every 2–4 s, centre bias went mostly with **photographer bias** (things of interest are
  framed in the middle) plus a strategy at scene onset; motor bias and the screen's centre contributed little
  (Tseng, Carmi, Cameron, Munoz & Itti 2009, 17 + 5 viewers) [O-abs]. Bindemann (2010) [O-abs] separates a scene
  centre and a screen centre. Hollywood trailers give more agreement between viewers than natural movies (Dorr et
  al. 2010, 54 viewers) [O-abs].
- **Infants have it from the first fixation, and it gives way to salience**: in 5–20-month-olds the first fixation
  had a centre bias, weaker when the strongest salience was off-centre, strong when nothing stood out (van
  Renswoude et al. 2019, Vision Research, n = 48, pre-registered) [O-abs]; after controlling for it, low-level
  salience predicted looking at 3–15 months, looking where adults look grew with age, and fixations shortened (van
  Renswoude et al. 2019, Infancy, n = 45) [O-abs]. Young children make longer fixations and shorter saccades and
  stay salience-driven longer (Helo et al. 2014) [O-abs].
- **For the eye [I].** The plain centre beat the eye's salience on still photographs (0.33 against 0.23) because
  people framed the photographs. On the page Kris frames himself. A centre term is a fact about framing that the eye
  can learn as a prior; the infant data say it should dominate at onset and when nothing stands out, and yield
  otherwise.

### C6. Sticky fixation, sustained attention and attentional inertia (established in infants)

- Disengagement latencies fall with age and are shortest when the central stimulus goes off before the peripheral
  one comes (Hood & Atkinson 1993) [S]; disengagement speeds up fastest between 9 and 16 weeks (Butcher, Kalverboer
  & Geuze 2000) [S]; look duration
  goes with slow disengagement when the central target stays on (Frick, Colombo & Saxon 1999, n = 94) [O-abs];
  review Colombo (2001) [O-abs].
- **Heart-rate-defined phases** (orienting, sustained attention, termination). In 155 infants of 14–26 weeks a
  peripheral stimulus was localised 82.6% of the time with no central stimulus, **39.8% during sustained attention
  and 65.4% after it ended**; during sustained attention localisation rose with age (35.8%, 39.5%, 51.9%) (Richards
  1997) [O]. A refractory period of about 3–6 s follows sustained attention (Casey & Richards 1991) [O-abs]. Watching
  Sesame Street: orienting 8.5 s, sustained attention 12.6 s, inattention 12.8 s (Mallin & Richards 2012, n = 44)
  [O].
- **Attentional inertia**: the longer a look has lasted, the less likely it is to end; looks past about 15 s are
  robust, durations roughly lognormal; at 12 months looks average about 16 s for Sesame Street, 12 s for faces,
  under 10 s for geometric patterns; distractibility falls over a look with normal or foreign speech but **not with
  backward speech** (Richards 2010 review) [O].
- **For the eye [I].** "Sticky fixation" in the biology is two different things: an immature disengagement (gone by
  4 months) and an *engaged state* that grows during a look, is fed by structured input, suppresses the periphery by
  about 40% (39.8 against 65.4, my arithmetic) and ends with a refractory period. The hold is a fixed form of the
  first. The second has not been built.

### C7. Eye contact (established as an infant and adult preference; the fast route contested)

Newborns prefer direct gaze (RESEARCH_VISION_VIDEO.md); speakers end turns with direct gaze, listeners start with
averted gaze, the partner's speech starting about 0.43 s after gaze lands on them (Ho, Foulsham & Kingstone 2015)
[O]; peripheral vision judges head orientation and expression well, gaze direction within 8° at 84 cm (Hessels 2020
review) [O, first part]; the "fast-track modulator" account: eye contact detected by a fast subcortical route that
modulates the cortical social brain (Senju & Johnson 2009) [prev]. **For the eye [I]:** the eyes and mouth share one
window; what is measurable is whether the face in the window is turned to the camera (left–right symmetry of the
window's contrast with little sideways motion). At most a modulator of the hold; not ranked.

---

## D. The eight most promising untried mechanisms, ranked

Ranked by how much each should do for staying on and following one thing, weighed against how well established the
biology is and how much the eye itself chooses what is followed. Every prediction is mine [I], said before any run;
"the exam" is experiments/gaze_exam.py on the written thirty clips at the page's rate (hold on: the face's centre in
the window 0.82, quartiles 0.76 / 0.92 / 0.94, 28 of 30 above chance, 0.84 jumps a second, a stay with the face
1.15 s), and each mechanism should also be read on a second thirty, because single-list differences of 0.03 have
not survived before (VISION.md 08:20, 08:46). Mechanisms 2 and 3 build on 1, and 4 is best with it (it has a form
without); the others stand alone. A detector measures; nothing below uses one.

### 0. First, two readings that need no new mechanism

- **A still eye on the middle place**, scored by the exam. The centre-bias map alone beats the classic saliency model
  on MIT300 (AUC 0.783 against 0.543, A3), and talking heads are framed in the middle (C5). **Said: 0.75–0.90** of
  the time the face's centre is in the middle window. If it is at or above 0.82, the face-in-window score cannot see
  following at all, and the exam's headline must become the next two readings.
- **The two readouts that separate "near the face" from "on it"**: the window's middle on the face (the exam
  already prints it) and departures from the face per second; and for re-finding, the median stay *without* the face
  (also printed). These are what the mechanisms below are predicted to move.

### 1. A template of what the eye holds, learned while it holds it (choose, stay, re-find)

- **What to build.** Grey frame at half resolution (64 × 64), local mean removed. When the eye has stayed on a
  window for 0.25 s (5 frames), seed a template T from the window (32 × 32 at half resolution, unit norm, cosine
  weighted toward its middle). Every frame, match T over the whole half-resolution frame by normalised
  cross-correlation (33 × 33 positions, about a million multiply-adds a frame, or an FFT), giving a map R.
  **Confidence** c = the peak-to-sidelobe ratio of R (peak less the mean of R outside a 5 × 5 region round it, over
  its standard deviation). **Update** only while c is high (above its own running 20th percentile during this stay,
  say): T ← (1 − η)·T + η·W, W the patch at R's peak, **η = 0.125 a frame** (MOSSE's rate; a time constant of 8
  frames, 0.4 s). Keep a second, slow copy S with η = 0.01 (100 frames, 5 s), updated under the same gate: what the
  eye has been following, for re-finding (mechanism 3) and returning (mechanism 4). **Use**: a third source in the
  race, each place's best R inside it, taken relative to its own strongest as contrast and motion are and added with
  the same weight as motion (the stream eye adds its two sources at equal weight today; RESEARCH_GAZE.md describes
  how the serial gaze learned such weights from reward on a fixed total, which could follow); the hold reads the
  template's draw at R's peak, so a speaker who holds still keeps his draw.
  The MOSSE form (A = η·G⊙F* + (1 − η)·A, B = η·F⊙F* + (1 − η)·B, H* = A / (B + ε)) is the same rule with the
  whitening done per frequency; it gives sharper peaks and its PSR has published thresholds (20–60 tracking, about
  7 failing).
- **Biology.** IT templates bias competition 90–120 ms before the saccade (Chelazzi et al. 1993); V4 enhances
  everything sharing the sought features in parallel (Bichot et al. 2005), with tuning shifting toward the
  remembered cue (Hayden & Gallant 2013); feature-similarity gain (Martinez-Trujillo & Treue 2004); the template is
  made by selecting, with no instruction, and lasts 5–8 selections (priming of pop-out; Maljkovic & Nakayama 1994);
  one active template at a time (Olivers et al. 2011).
- **Evidence.** **Established** that templates guide selection and are formed by selection history. **[I]** that a
  running average of the held pattern is how they form during tracking (the Hebbian reading of MOSSE is mine).
  Engineering: an online running-average template tracks at hundreds of frames a second (MOSSE 43%, KCF-HOG 73%
  precision on OTB-50), and failure is detectable from the template's own peak.
- **Cheap test and prediction.** The exam with the template term on, against the same with T seeded but never
  updated, and against T seeded from a randomly chosen *other* window (should do nothing or harm). **Said**: a stay
  with the face 1.15 → 1.5–2.5 s; the window's middle on the face up by 0.05–0.15; the face's centre in the window
  0.82 → 0.84–0.88; jumps 0.84 → 0.5–0.8 a second; clips above chance 27–30 of 30. The risk, as with the hold: an
  eye that seeds on the wrong thing stays there (two clips of thirty is what the hold cost); the gate on c and the
  race's noise are what should free it.

### 2. Pursuit of the held thing, with catch-up saccades and a velocity memory (follow)

- **What to build.** Replace the drift toward the centroid of all motion in the window by: target position p = R's
  peak near the window (mechanism 1; with no template, the centroid of residual motion *inside the held region*);
  target velocity v = the frame-to-frame change of p (in frame coordinates, which are already the world's: the
  camera's shift is removed in `motion()`). Window velocity u ← u + k·(v − u), k = 0.5 a frame (a steady gain of
  0.8–0.9 within a few frames). Position error PE = p − window middle, slip = v − u, eye-crossing time T_XE = −PE /
  slip along the larger axis. **Stay smooth** while 1 ≤ T_XE ≤ 3.6 frames (40–180 ms) or |PE| is under 4 px; **else
  a catch-up saccade** 2–3 frames later (about 125 ms) of 0.86·PE + 1.8 frames of slip, to any position (not a grid
  place), with u carried through the jump. **When the target is lost** (c low): hold u for 4 frames (190 ms), then
  let it fall over 6 frames (280 ms) to half, and to zero by about 1 s, while saccades take up the position error.
  The hold is read at the window the eye is actually in (`pos`), not at the grid place it last jumped to; windows overlapping
  the held object share its hold (object-based, B5), so moving within it is not leaving it. Count catch-up saccades
  apart from jumps between places.
- **Biology.** Velocity held through a blank (Becker & Fuchs 1985: 190 ms, 280 ms, about 60%; Orban de Xivry et al.
  2006: 47%, saccades absorbing the error, smooth movement alone aligning gaze in 8%); the eye-crossing rule and
  catch-up amplitude (de Brouwer et al. 2002: 40–180 ms, 0.86·PE + 0.091·RS); target selection committed by the
  saccade (Gardner & Lisberger 2001); colliculus fixation cells active during pursuit and tuned to small errors at
  the target (Krauzlis et al. 2000); MST and FEF signals that persist without the target (Ilg & Thier 2003;
  Fukushima et al. 2002); object-based spread in V1 within about 200 ms (Roelfsema et al. 1998).
- **Evidence.** **Established** for the behaviour and its numbers in adults. The tension with
  RESEARCH_VISION_VIDEO.md mechanism 5 (pursuit should wait for learned direction-selective units, and a position
  servo is a wrong shortcut) is real: this is adult pursuit with its target chosen by a template, and the velocity
  comes from the displacement of a correlation peak, which is a correlation-type motion measurement restricted to
  the held thing. Pursuit is not face-specific in infants either (Pieh et al. 2012), so nothing here should be.
- **Cheap test and prediction.** The exam, with the template, against mechanism 1 alone. **Said**: the window's
  middle on the face up by a further 0.10–0.20 (the main gain); the face's centre in the window +0.02–0.05; jumps
  between places down by a quarter or more, with 1–3 catch-up saccades a second when the speaker moves; departures
  from the face per second down. On clips where the speaker hardly moves: no change.

### 3. An object file that lives through saccades and occlusion: check on landing, search again when lost (re-find)

- **What to build.** One record (at most two to four) of the held thing: position, velocity, fast template T, slow
  template S, age, confidence. **At take-off** of any saccade, keep T. **On landing**, compare T with the window's
  middle; if the match is poor, search the landing neighbourhood (the window and a quarter round it) for T's best
  match and correct by a small saccade within 4–5 frames (the jump is known exactly, so no remapping is needed in
  frame coordinates). **When confidence falls** (occlusion, the person leaves the frame): keep the record for up to
  3 s, its predicted position the last one plus a decaying velocity; every frame match S over the whole view, and
  where the match passes a threshold, that place gains in the race (a whole-view re-search; TLD's detector,
  GlobalTrack's search). Match first by predicted path, then by look; keep the record through a disappearance that
  happened at an edge, drop it after one that shrank to nothing.
- **Biology.** Corrective saccades guided by a memory of the target's features: 98.1% correct among 12 discs, 87%
  among 8 objects, impaired by a colour load and not a verbal one (Hollingworth, Richard & Luck 2008); the saccade
  target object is checked and the rest assumed (Deubel et al. 1996; Currie et al. 2000); object files persist by
  space and time (Kahneman et al. 1992; Scholl & Pylyshyn 1999; Mitroff & Alvarez 2007); remapping of attention
  pointers spreads round the saccade target (Cavanagh et al. 2010; Arkesteijn et al. 2019). Engineering: confidence-
  gated re-detection is what separates long-term from short-term trackers (Lukežič et al. 2018; Kalal et al. 2012).
- **Evidence.** **Established** for corrective saccades from feature memory and for spatiotemporal persistence;
  **likely** that this is the right decomposition for an eye.
- **Cheap test and prediction.** (a) The exam's median stay *without* the face: **said 30–50% shorter**. (b) An
  occlusion version of the exam: a grey box over the detector's face box for 0.5 s every 5 s (the eye sees only the
  occluded picture). **Said**: the face's centre back in the window within 0.5 s of reappearance in 70% or more of
  reappearances, against what the eye does today (measure it first; I expect 40–60%).

### 4. Return to what was worth looking at (re-find; cheap)

- **What to build.** Today a place is fully inhibited the moment the eye leaves it, fading over 1 s. Weight the
  inhibition by how far the place holds the followed thing: ior_k ← 1 − m_k on leaving, m_k the slow template's
  match in place k (0–1); or, with no template, shorten its time constant to 0.2–0.3 s for the place left after a
  stay longer than 0.5 s. Everything else keeps its 1-s inhibition.
- **Biology.** In more than 550,000 fixations of free viewing, return saccades were about 2.7 times more frequent
  than expected (to the place fixated two before), return places were more salient, and no extra temporal
  inhibition preceded returns (Wilming et al. 2013); 180° reversals are common in scenes (Tatler & Vincent 2008).
  Inhibition of return is well shown in search tasks [M]; in free viewing it does not stop returns.
- **Evidence.** **Established** that people return; **contested** whether inhibition of return acts in free viewing.
- **Cheap test and prediction.** The exam. **Said**: the median stay without the face 15–35% shorter; the face's
  centre in the window +0.01–0.03; jumps a second up by 0.05–0.15 (returns are jumps); stays with the face unchanged.

### 5. A labile stage: a saccade that can still be called off (stay)

- **What to build.** When a place's accumulator crosses 1 it does not fire at once: it enters a labile stage of
  180 ms (18 steps of 10 ms, 3.6 frames) during which, if the held place's draw rises above the winner's (the
  speaker moves or starts to talk), the program is cancelled and the accumulators keep their values; then a
  non-labile 40 ms, then the jump. A degraded or missing frame lengthens the stage; a richer one does not shorten it
  (the asymmetry of Walshe & Nuthmann 2014). No other change.
- **Biology.** CRISP: timer mean 250 ms, labile 180 ms, non-labile 40 ms, execution 40 ms; 16.5% of fixations with
  one cancellation in simulation (Nuthmann et al. 2010); mixed direct and indirect control of fixation duration
  (Henderson & Pierce 2008); stay-or-go decisions with stay evidence from the fovea (LATEST; Tatler et al. 2017);
  fixation cells pause only 33–36 ms before the saccade (Munoz & Wurtz 1993).
- **Evidence.** **Likely** (CRISP and LATEST are models fitted to data; that programs can be cancelled in a labile
  stage is a long-standing finding of double-step experiments [M, not opened]).
- **Cheap test and prediction.** The exam. **Said**: jumps 0.84 → 0.65–0.75 a second; a stay with the face +10–30%;
  the face's centre in the window +0.00–0.02; nothing else changes. If jumps do not fall, the eye's departures are
  not decided in the last 180 ms, and the stay side (mechanisms 1, 7) is where they are decided.

### 6. A learned kind: what the eye has stayed on, taught by its own signals (choose)

- **What to build.** Four to eight prototype units over the eye's existing code of a window (`cortex.whole`),
  competitive Hebbian (the winner moves toward the input at a rate of 0.01), trained **only during stays longer than
  0.5 s**, each update weighted by teachers the eye already has: the running correlation (10–20 frames) between the
  held window's change and the ear's envelope, with the sound lagging 100–300 ms; contingency between the brain's own
  vocal events and change in that window 0.3–1.5 s later (the page's speaker answers it); and the stay's length. Each
  place's best prototype match, computed at 5 frames a second to bound the cost of coding nine windows, enters the
  race as a source of its own, with a weight that grows only as the prototype predicts where stays happen (Nagai's
  gate, learned, not scheduled). Mechanism 1 is "this thing now"; this is "the kind of thing worth staying on", kept
  across clips and days.
- **Biology.** CONSPEC/CONLERN: a coarse bias directs looking, a learner takes over from about 2 months (Morton &
  Johnson 1991; Maurer & Barrera 1981); in chicks a predisposition steers imprinting, which then makes the choice
  specific (McCabe 2019); hysteresis plus Hebb learns what was stayed on (O'Reilly & Johnson 1994); a gate hands
  control from the built-in to the learned (Nagai et al. 2003); synchrony steers infants to the speaking mouth
  (Hillairet de Boisferon et al. 2017); contingency marks a partner (Deligianni et al. 2011; Butko et al. 2006,
  RESEARCH_PAGE_GAP.md).
- **Evidence.** **Established** in chicks; **likely** as an account in infants; **contested** as a mechanism. The
  eye's own earlier attempt (a Hebbian priority taught by motion in every frame) learned only a position; the
  difference here is the teacher (the eye's stays and its own two senses), not the rule.
- **Cheap test and prediction.** After the prototype has learned on the exam's thirty clips, test on the second
  thirty with contrast and motion switched off for the first second of each clip: **said**: the face's centre in
  the window above the nine places' chance in 60–80% of clips; on still photographs that contain a person, its top
  place holds the person a little more often than the middle place (+0.02–0.06). Controls: the same learning with
  the sound moved 7 s, and with updates taken at random moments instead of during stays (both should fall to the
  middle place's score).

### 7. An engaged state that grows during a look (stay)

- **What to build.** An engagement value E per stay: dE/dt = (s − E) / τ with τ = 2–5 s, s = the held thing's
  structured input (template confidence times within-window change, plus synchrony with the ear; *structured* sound,
  not loudness, after Richards' backward-speech result). E raises the hold and multiplies every other place's
  drive by (1 − 0.4·E) (the 65.4% → 39.8% drop in peripheral localisation, my arithmetic). When E falls below a
  threshold, the stay ends easily and E cannot rebuild for 3–6 s (the refractory period).
- **Biology.** Heart-rate-defined sustained attention suppresses peripheral orienting (Richards 1997: 39.8% against
  65.4%; Richards 1987); attentional inertia, roughly lognormal looks (Richards 2010); phases of about 8.5, 12.6 and
  12.8 s on television (Mallin & Richards 2012); a 3–6 s refractory period (Casey & Richards 1991).
- **Evidence.** **Established** in infants for the phases and the suppression; the neural basis (arousal systems)
  is not settled.
- **Cheap test and prediction.** The exam. **Said**: stays with the face +20–50% with a falling hazard (the longer a
  stay, the less likely it ends); jumps −10–30%; clips above chance at risk of falling by one or two (lock-in). Lower
  in the ranking because the eye's stays (1.15 s) already sit in the adult range for one person (0.81–2.2 s, C1) and
  the hold already did much of this.

### 8. A centre prior that is strongest at onset and yields to what stands out (choose; cheapest)

- **What to build.** Multiply each place's drive by a prior from Clarke & Tatler's baseline: 1 for the middle, 0.57
  left and right, 0.28 above and below, 0.16 in the corners (my arithmetic for σ² = 0.22, v = 0.45), raised to a
  power β that is largest just after a scene change (a cut, or a large global shift in `motion()`) and decays over
  about 1 s, and scaled by (1 − the strongest place's contrast relative to its usual) so it breaks ties rather than
  overrides. The prior itself may be learned as a running average of where the eye's long stays were, which is what
  the Hebbian priority of VISION.md 11:46 found: a position is a true fact about framed pictures.
- **Biology.** Central fixation bias at scene onset, independent of image features (Tatler 2007); mostly
  photographer bias (Tseng et al. 2009); from the first fixation in infants and weaker when salience is off-centre
  (van Renswoude et al. 2019).
- **Evidence.** **Established** as behaviour and as the strongest single predictor of where people look in photographs;
  its mechanism is mostly in the framing, not the eye.
- **Cheap test and prediction.** The still-photograph check (contrast's top two places hold the named thing 0.23,
  chance 0.21, middle 0.33): **said 0.28–0.33**. The exam: the face's centre in the window +0.00–0.03, jumps down a
  little; it cannot help following.

### Considered and not ranked

- **Synchrony with the ear as a pointer**: tried (VISION.md 23:56, weak). The literature agrees it is about *which*
  face and the mouth within it (C1, C2); kept as a teacher in mechanism 6.
- **Habituation of unchanging places**: tried, nothing (VISION.md 08:20). The literature puts the lever on the stay
  side (B6, C6), not on fading the competitors.
- **Gaze and head-turn following, eye contact**: out of reach at a few pixels per eye, or only a modulator (C4, C7).
- **Glimpse policies learned by reinforcement** (A4): learnable for nine places, but the reward needs a definition
  the eye does not have and the methods are BP; the per-place belief update of infomax control is local and could
  later replace the race's accumulators.
- **Slots and learned motion segmentation** (A5, A6): BP and heavy; an affine dominant-motion fit (A6) is a small,
  separate improvement to `motion()` for a person leaning toward the camera.

---

## Not verified, and gaps

- **None of the predictions in D has been run.** The most important unknown is D0: how often a still eye on the
  middle place has the face's centre in its window. If it is near 0.82, several "gains" of the night were inside
  what framing alone gives.
- **The Hebbian reading of correlation-filter trackers is mine.** No paper found states it. The thresholds for the
  spatial (normalised cross-correlation) form of the confidence are not published; MOSSE's 20–60 and 7 are for its
  own filter and must be recalibrated on clips.
- **Sub-agent sources.** Three search sub-agents opened the pages marked [O] and [O-abs] in sections A–C; I did not
  re-open them. I opened myself: Clarke & Tatler 2014 (full text: σ², v, the coordinate frame, the AUC remarks),
  Tatler & Vincent 2008 (full text: local and global scanning, corrective saccades, reversals), Tatler & Vincent 2009
  (landing page: the claim, no number), Wilming et al. 2013 (PMC full text, first 100,000 of about 116,000
  characters: the 2-back figures, AUCs, durations). MOSSE's full text was read from a third-party copy of the
  extended version.
- **Numbers not on the pages opened**: the size in ms of the same-object advantage (Egly et al. 1994; about 10–15 ms,
  memory) and of the object-specific preview benefit (Kahneman et al. 1992); the latency of remapping (Duhamel et al.
  1992); how much FEF leads V4 in feature attention (Zhou & Desimone 2011; full text blocked); effect sizes in Bichot
  et al. 2005 and Sommer & Wurtz 2006; when Bennett & Barnes's re-acceleration starts (full text blocked); the size of
  gaze offsets after collicular inactivation; Coutrot & Guyader's 2014 weights; Johnson et al. 1992's sample size.
- **Seen only as search summaries [S]**: Brox & Malik 2010, Odobez & Bouthemy 1995, Mahadevan & Vasconcelos 2013,
  Larochelle & Hinton 2010, Henderson & Smith 2009, Butterworth & Jarrett 1991, D'Entremont et al. 1997, Hood et al.
  1998, Farroni et al. 2000 and 2004, Hood & Atkinson 1993, Butcher et al. 2000, Tomalski et al. 2013, Scaife &
  Bruner 1975 (its often-quoted proportions are from memory and are not used).
- **From memory, not opened [M]**: that CONSPEC's role is to bias CONLERN's input (later restatements); Hendry,
  Johnson & Holmboe 2019; inhibition of return in search tasks (Klein's work); cancellation of saccade programs in
  double-step experiments (Becker & Jürgens 1979); "facilitation of return" in scene viewing (Smith & Henderson
  2009); DaSiamRPN's local-to-global switch; SiamRPN's original speed; that GBVS carries an implicit centre bias;
  MSTd and MT surround as the substrate of self-motion discounting.
- **Gaps in the literature.** No model found in which an online-learned template drives a collicular or FEF priority
  map with local rules (Hamker 2005 is closest, with a given template). No study found of infants' pursuit or
  staying on a *talking* face against a silent one at matched motion. No adult study found in which synchrony alone,
  with the same audio, moves gaze to the mouth. Only one study of face against scrambled-face pursuit in infants
  (Pieh et al. 2012, abstract only).
- **Cost figures** for running anything at 128 × 128 × 20 on a CPU are my estimates.
- The earlier reports in this folder were checked only for overlap (by author and topic), not re-read in full.

## References

Marks as in the header. For sources opened by a sub-agent, what it checked is in brackets. **BP**: needs
backpropagation. Authors, year, venue and DOI are as the opening agent recorded them; where it recorded no title,
the title was supplied from my memory and has not been checked against the page.

### Opened by me this session

- Clarke ADF, Tatler BW (2014). Deriving an appropriate baseline for describing fixation behaviour. *Vision Res*
  102:41–51. doi:10.1016/j.visres.2014.06.016 — **[O]** (σ² = 0.22–0.23, v = 0.45, coordinates in half-widths, ten
  datasets, σ² for few fixations, the Judd et al. 2012 AUC remarks)
- Tatler BW, Vincent BT (2008). Systematic tendencies in scene viewing. *J Eye Mov Res* 2(2):5, 1–18.
  https://bop.unibe.ch/JEMR/article/download/2263/3459 — **[O]** (abstract, local/global scanning, corrective
  saccades, reversals more common than other direction changes)
- Tatler BW, Vincent BT (2009). The prominence of behavioural biases in eye guidance. *Vis Cogn* 17:1029–1054.
  doi:10.1080/13506280902764539 — **[O-abs]** (the bias-only model outperforms salience models; no number on the page)
- Wilming N, Harst S, Schmidt N, König P (2013). Saccadic momentum and facilitation of return saccades contribute to
  an optimal foraging strategy. *PLoS Comput Biol* 9:e1002871. doi:10.1371/journal.pcbi.1002871 — **[O]**, first
  100,000 characters (235 subjects; 2-back 0.0108 against 0.0040; AUC 0.733 against 0.670; no temporal inhibition
  after correcting for momentum)

### A. Machine vision (opened by a sub-agent unless marked)

- Bertinetto L, Valmadre J, Henriques JF, Vedaldi A, Torr PHS (2016). Fully-convolutional Siamese networks for object
  tracking. *ECCV Workshops*. arXiv:1606.09549 — [O] (86/58 fps, fixed template, OTB-13 0.612) — BP
- Blatter P, Kanakis M, Danelljan M, Van Gool L (2023). Efficient visual tracking with exemplar transformers
  (E.T.Track). *WACV* [venue M]. arXiv:2112.09686 — [O-abs] (47 fps on a CPU) — BP
- Bolme DS, Beveridge JR, Draper BA, Lui YM (2010). Visual object tracking using adaptive correlation filters. *CVPR*.
  doi:10.1109/CVPR.2010.5539960 — [O], extended version from a third-party copy (update equations, η = 0.125, PSR
  with 11 × 11 exclusion, 20–60 against about 7, 669 fps, the face sequence's drift)
- Brox T, Malik J (2010). Object segmentation by long term analysis of point trajectories. *ECCV*.
  doi:10.1007/978-3-642-15555-0_21 — [S]
- Bruce NDB, Tsotsos JK (2009). Saliency, attention, and visual search: an information theoretic approach. *J Vis*
  9(3):5. doi:10.1167/9.3.5 — [O-abs]
- Butko NJ, Movellan JR (2010). Infomax control of eye movements. *IEEE Trans Auton Ment Dev* 2:91–107
  [doi M: 10.1109/TAMD.2010.2051029] — [O] (observation model, 61 parameters, 1.1 and 3.5 fixations, 0.57 against
  1.25 ms)
- Cerf M, Harel J, Einhäuser W, Koch C (2008). Predicting human gaze using low-level saliency combined with face
  detection. *NIPS 20* — [O] (61.4%, 88.9%, 154 of 176, 144 of 148)
- Chen X, Yan B, Zhu J, Wang D, Yang X, Lu H (2021). Transformer tracking (TransT). *CVPR*. arXiv:2103.15436 — [O]
  (LaSOT 64.9) — BP
- Cui Y, Jiang C, Wang L, Wu G (2022). MixFormer. *CVPR*. arXiv:2203.11082 — [O-abs] — BP
- Danelljan M, Häger G, Khan FS, Felsberg M (2014). Accurate scale estimation for robust visual tracking. *BMVC*.
  doi:10.5244/C.28.65 — [O] (η = 0.025, 33 scales, 93.3 / 75.5, 24 fps)
- Engbert R, Trukenbrod HA, Barthelmé S, Wichmann FA (2015). Spatial statistics and attentional dynamics in scene
  viewing. *J Vis* 15(1):14. doi:10.1167/15.1.14 — [O-abs]; equations [M]
- Fan H et al. (2019). LaSOT: a high-quality benchmark for large-scale single object tracking. *CVPR*.
  arXiv:1809.07845 — [O-abs] (sizes)
- Harel J, Koch C, Perona P (2006). Graph-based visual saliency. *NIPS 19* — [O-abs] (98% against 84%)
- Henriques JF, Caseiro R, Martins P, Batista J (2015). High-speed tracking with kernelized correlation filters.
  *IEEE TPAMI* 37:583–596. arXiv:1404.7584 — [O] (tables 1–2: precision, fps, rates)
- Huang L, Zhao X, Huang K (2020). GlobalTrack. *AAAI*. arXiv:1912.08531 — [O-abs] (LaSOT 52.1%) — BP
- Itti L, Koch C, Niebur E (1998). A model of saliency-based visual attention for rapid scene analysis. *IEEE TPAMI*
  20:1254–1259. doi:10.1109/34.730558 — [O-abs]
- Judd T, Ehinger K, Durand F, Torralba A (2009). Learning to predict where humans look. *ICCV* — [O] (40% in 11%,
  70% in 25%, 10% on faces, the centre-only result)
- Kalal Z, Mikolajczyk K, Matas J (2012). Tracking-learning-detection. *IEEE TPAMI* 34:1409–1422.
  doi:10.1109/TPAMI.2011.239 — [O-abs]
- Kipf T et al. (2022). Conditional object-centric learning from video (SAVi). *ICLR*. arXiv:2111.12594 — [O]
  (FG-ARI 93.8, training cost) — BP
- Kosiorek AR, Bewley A, Posner I (2017). Hierarchical attentive recurrent tracking. *NIPS*. arXiv:1706.09262 —
  [O-abs] — BP
- Kümmerer M, Bethge M, Wallis TSA (2022). DeepGaze III. *J Vis* 22(5):7. doi:10.1167/jov.22.5.7 — [O] (first
  100,000 characters: MIT300 numbers, scanpath inputs, centre bias in log space) — BP
- Kümmerer M, Wallis TSA, Bethge M (2016). DeepGaze II. arXiv:1610.01563 — [O-abs] (87% of explainable information
  gain) — BP
- Kümmerer M et al. MIT/Tübingen Saliency Benchmark, results. https://saliency.tuebingen.ai/results.html — [O]
  (the MIT300 rows in A3)
- Li B, Wu W, Wang Q, Zhang F, Xing J, Yan J (2019). SiamRPN++. *CVPR*. arXiv:1812.11703 — [O] (VOT2018 0.414,
  LaSOT 49.6, 35/70 fps) — BP
- Linardos A, Kümmerer M, Press O, Bethge M (2021). DeepGaze IIE. *ICCV*. arXiv:2105.12441 — [O-abs] — BP
- Locatello F et al. (2020). Object-centric learning with slot attention. *NeurIPS*. arXiv:2006.15055 — [O]
  (algorithm, ARI table) — BP
- Lukežič A, Čehovin Zajc L, Vojíř T, Matas J, Kristan M (2018). Now you see me: evaluating performance in long-term
  visual tracking. arXiv:1804.07056 — [O-abs]
- Mahadevan V, Vasconcelos N (2012). On the connections between saliency and tracking. *NIPS 25* — [O-abs]
- Mnih V, Heess N, Graves A, Kavukcuoglu K (2014). Recurrent models of visual attention. *NIPS*. arXiv:1406.6247 —
  [O] (table 1; the 25-location remark) — BP
- Odobez J-M, Bouthemy P (1998). Direct incremental model-based image motion segmentation for video analysis.
  *Signal Process* 66:143–155 — [O] (robust affine estimation, residual, cost)
- Yan B, Peng H, Fu J, Wang D, Lu H (2021). Learning spatio-temporal transformer for visual tracking (STARK). *ICCV*.
  arXiv:2103.17154 — [O] (200-frame interval, 0.5 score threshold, LaSOT 67.1) — BP
- Yang C, Lamdouar H, Lu E, Zisserman A, Xie W (2021). Self-supervised video object segmentation by motion grouping.
  *ICCV*. arXiv:2104.07658 — [O] (68.3, 0.012 s, 128 × 224) — BP
- Ye B, Chang H, Ma B, Shan S, Chen X (2022). Joint feature learning and relation modeling for tracking (OSTrack).
  *ECCV*. arXiv:2203.11991 — [O] (LaSOT 69.1 at 105 fps) — BP
- Zhang L, Tong MH, Marks TK, Shan H, Cottrell GW (2008). SUN: a Bayesian framework for saliency using natural
  statistics. *J Vis* 8(7):32. doi:10.1167/8.7.32 — [O] (border-only maps 0.62–0.73, centred Gaussian 0.80)

### B. Adult biology (opened by a sub-agent unless marked)

- Alvarez GA, Franconeri SL (2007). How many objects can you track? *J Vis* 7(13):14. doi:10.1167/7.13.14 — [O-abs]
- Arkesteijn K, Belopolsky AV, Smeets JBJ, Donk M (2019). The limits of predictive remapping of attention across eye
  movements. *Front Psychol* 10:1146. doi:10.3389/fpsyg.2019.01146 — [O] (n = 10; −64 to −24 ms; BF01 = 3.21)
- Awh E, Belopolsky AV, Theeuwes J (2012). Top-down versus bottom-up attentional control: a failed theoretical
  dichotomy. *Trends Cogn Sci* 16:437–443. doi:10.1016/j.tics.2012.06.010 — [O-abs]
- Barnes GR (2008). Cognitive processes involved in smooth pursuit eye movements. *Brain Cogn* 68:309–326.
  doi:10.1016/j.bandc.2008.08.020 — [O-abs]
- Barnes GR, Asselman PT (1991). The mechanism of prediction in human smooth pursuit eye movements. *J Physiol*
  439:439–461. doi:10.1113/jphysiol.1991.sp018675 — [O-abs] (200 ms peak, 0.5–2 s decay, 2–4 cycles)
- Becker W, Fuchs AF (1985). Prediction in the oculomotor system: smooth pursuit during transient disappearance of a
  visual target. *Exp Brain Res* 57:562–575. doi:10.1007/BF00237843 — [O-abs] (190 ms, 280 ms, 60%; 55/47/39%)
- Bennett SJ, Barnes GR (2003). Human ocular pursuit during the transient disappearance of a visual target. *J
  Neurophysiol* 90:2504–2520. doi:10.1152/jn.01145.2002 — [O-abs] (7 of 9 re-accelerated)
- Bichot NP, Rossi AF, Desimone R (2005). Parallel and serial neural mechanisms for visual search in macaque area V4.
  *Science* 308:529–534. doi:10.1126/science.1109676 — [O-abs]
- Carello CD, Krauzlis RJ (2004). Manipulating intent: evidence for a causal role of the superior colliculus in
  target selection. *Neuron* 43:575–583. doi:10.1016/j.neuron.2004.07.026 — [O-abs]
- Cavanagh P, Hunt AR, Afraz A, Rolfs M (2010). Visual stability based on remapping of attention pointers. *Trends
  Cogn Sci* 14:147–153. doi:10.1016/j.tics.2010.01.007 — [O-abs]
- Chelazzi L, Miller EK, Duncan J, Desimone R (1993). A neural basis for visual search in inferior temporal cortex.
  *Nature* 363:345–347. doi:10.1038/363345a0 — [O-abs] (90–120 ms)
- Currie CB, McConkie GW, Carlson-Radvansky LA, Irwin DE (2000). The role of the saccade target object in the
  perception of a visually stable world. *Percept Psychophys* 62:673–683. doi:10.3758/BF03206914 — [O-abs]
- de Brouwer S, Missal M, Barnes G, Lefèvre P (2002). Quantitative analysis of catch-up saccades during sustained
  pursuit. *J Neurophysiol* 87:1772–1780. doi:10.1152/jn.00621.2001 — [O] (0.09 + 0.86·PE + 0.091·RS, n = 2,825,
  saturation above 15 °/s)
- de Brouwer S, Yuksel D, Blohm G, Missal M, Lefèvre P (2002). What triggers catch-up saccades during visual
  tracking? *J Neurophysiol* 87:1646–1650. doi:10.1152/jn.00432.2001 — [O-abs] (40–180 ms; 125 ms)
- Deubel H, Schneider WX, Bridgeman B (1996). Postsaccadic target blanking prevents saccadic suppression of image
  displacement. *Vision Res* 36:985–996. doi:10.1016/0042-6989(95)00203-0 — [O-abs] (50–300 ms; 0.33° in 6°)
- Duhamel J-R, Colby CL, Goldberg ME (1992). The updating of the representation of visual space in parietal cortex
  by intended eye movements. *Science* 255:90–92. doi:10.1126/science.1553535 — [O-abs]
- Egly R, Driver J, Rafal RD (1994). Shifting visual attention between objects and locations. *J Exp Psychol Gen*
  123:161–177. doi:10.1037/0096-3445.123.2.161 — [O-abs]; effect size [M]
- Findlay JM, Walker R (1999). A model of saccade generation based on parallel processing and competitive inhibition.
  *Behav Brain Sci* 22:661–674. doi:10.1017/S0140525X99002150 — [O-abs]
- Flombaum JI, Scholl BJ (2006). A temporal same-object advantage in the tunnel effect. *J Exp Psychol Hum Percept
  Perform* 32:840–853. doi:10.1037/0096-1523.32.4.840 — [O-abs]
- Fukushima K, Yamanobe T, Shinmei Y, Fukushima J (2002). Predictive responses of periarcuate pursuit neurons to
  visual target motion. *Exp Brain Res* 145:104–120. doi:10.1007/s00221-002-1088-7 — [O-abs] (0.81 against 0.65; 75%
  up to 500 ms)
- Gardner JL, Lisberger SG (2001). Linked target selection for saccadic and smooth pursuit eye movements. *J
  Neurosci* 21:2075–2084. doi:10.1523/JNEUROSCI.21-06-02075.2001 — [O-abs]
- Hafed ZM, Goffart L, Krauzlis RJ (2008). Superior colliculus inactivation causes stable offsets in eye position
  during tracking. *J Neurosci* 28:8124–8137. doi:10.1523/JNEUROSCI.1317-08.2008 — [O-abs]
- Hafed ZM, Krauzlis RJ (2008). Goal representations dominate superior colliculus activity during extrafoveal
  tracking. *J Neurosci* 28:9426–9439. doi:10.1523/JNEUROSCI.1313-08.2008 — [O-abs]
- Hamker FH (2005). The reentry hypothesis: the putative interaction of the frontal eye field, ventrolateral
  prefrontal cortex, and areas V4, IT for attention and eye movement. *Cereb Cortex* 15:431–447.
  doi:10.1093/cercor/bhh146 — [O-abs]
- Hayden BY, Gallant JL (2013). Working memory and decision processes in visual area V4. *Front Neurosci* 7:18.
  doi:10.3389/fnins.2013.00018 — [O-abs]
- Henderson JM, Pierce GL (2008). Eye movements during scene viewing: evidence for mixed control of fixation
  durations. *Psychon Bull Rev* 15:566–573. doi:10.3758/PBR.15.3.566 — [O-abs]; slopes from the CRISP paper [O]
- Hollingworth A, Richard AM, Luck SJ (2008). Understanding the function of visual short-term memory: transsaccadic
  memory, object correspondence, and gaze correction. *J Exp Psychol Gen* 137:163–181. doi:10.1037/0096-3445.137.1.163
  — [O] (98.1%, 87%, 100%; +39–46 ms; 90.2% → 80.8%; 96%)
- Ilg UJ, Schumann S, Thier P (2004). Posterior parietal cortex neurons encode target motion in world-centered
  coordinates. *Neuron* 43:145–151. doi:10.1016/j.neuron.2004.06.006 — [O-abs]
- Ilg UJ, Thier P (2003). Visual tracking neurons in primate area MST are activated by smooth-pursuit eye movements of
  an "imaginary" target. *J Neurophysiol* 90:1489–1502. doi:10.1152/jn.00272.2003 — [O-abs] (85 neurons, 71%)
- Kahneman D, Treisman A, Gibbs BJ (1992). The reviewing of object files: object-specific integration of
  information. *Cogn Psychol* 24:175–219. doi:10.1016/0010-0285(92)90007-O — [O-abs] (1 s, 590 ms); effect size [M]
- Kowler E, Rubinstein JF, Santos EM, Wang J (2019). Predictive smooth pursuit eye movements. *Annu Rev Vis Sci*
  5:223–246. doi:10.1146/annurev-vision-091718-014901 — [O-abs]
- Krauzlis RJ (2001). Extraretinal inputs to neurons in the rostral superior colliculus of the monkey during
  smooth-pursuit eye movements. *J Neurophysiol* 86:2629–2633. doi:10.1152/jn.2001.86.5.2629 — [O-abs]
- Krauzlis RJ (2004). Recasting the smooth pursuit eye movement system. *J Neurophysiol* 91:591–603.
  doi:10.1152/jn.00801.2003 — [O-abs]
- Krauzlis RJ, Basso MA, Wurtz RH (1997). Shared motor error for multiple eye movements. *Science* 276:1693–1695.
  doi:10.1126/science.276.5319.1693 — [O-abs]
- Krauzlis RJ, Basso MA, Wurtz RH (2000). Discharge properties of neurons in the rostral superior colliculus of the
  monkey during smooth-pursuit eye movements. *J Neurophysiol* 84:876–891. doi:10.1152/jn.2000.84.2.876 — [O-abs]
- Kusunoki M, Goldberg ME (2003). The time course of perisaccadic receptive field shifts in the lateral
  intraparietal area of the monkey. *J Neurophysiol* 89:1519–1527. doi:10.1152/jn.00519.2002 — [O-abs] (32 of 39;
  29 of 45; 38%)
- Madelain L, Krauzlis RJ (2003). Effects of learning on smooth pursuit during transient disappearance of a visual
  target. *J Neurophysiol* 90:972–982. doi:10.1152/jn.00869.2002 — [O-abs] (0.59 → 0.89; controls)
- Maljkovic V, Nakayama K (1994). Priming of pop-out: I. Role of features. *Mem Cognit* 22:657–672.
  doi:10.3758/BF03209251 — [O-abs] (5–8 trials, about 30 s)
- Maljkovic V, Nakayama K (1996). Priming of pop-out: II. The role of position. *Percept Psychophys* 58:977–991.
  doi:10.3758/BF03206826 — [O-abs]
- Martinez-Trujillo JC, Treue S (2004). Feature-based attention increases the selectivity of population responses in
  primate visual cortex. *Curr Biol* 14:744–751. doi:10.1016/j.cub.2004.04.028 — [O-abs] (135 neurons; 12%; 20%)
- Mitroff SR, Alvarez GA (2007). Space and time, not surface features, guide object persistence. *Psychon Bull Rev*
  14:1199–1204. doi:10.3758/BF03193113 — [O-abs]
- Munoz DP, Wurtz RH (1993). Fixation cells in monkey superior colliculus. I and II. *J Neurophysiol* 70:559–575 and
  576–589. doi:10.1152/jn.1993.70.2.559; doi:10.1152/jn.1993.70.2.576 — [O-abs] (33–36 ms pause; active in pursuit)
- Newsome WT, Wurtz RH, Komatsu H (1988). Relation of cortical areas MT and MST to pursuit eye movements. II.
  *J Neurophysiol* 60:604–620. doi:10.1152/jn.1988.60.2.604 — [O-abs]
- Nuthmann A, Smith TJ, Engbert R, Henderson JM (2010). CRISP: a computational model of fixation durations in scene
  viewing. *Psychol Rev* 117:382–405. doi:10.1037/a0018924 — [O] (table 1 parameters; cancellation shares; the
  scene-onset-delay slopes)
- Olivers CNL, Peters J, Houtkamp R, Roelfsema PR (2011). Different states in visual working memory: when it guides
  attention and when it does not. *Trends Cogn Sci* 15:327–334. doi:10.1016/j.tics.2011.05.004 — [O-abs]
- Orban de Xivry J-J, Bennett SJ, Lefèvre P, Barnes GR (2006). Evidence for synergy between saccades and smooth
  pursuit during transient target disappearance. *J Neurophysiol* 95:418–427. doi:10.1152/jn.00596.2005 — [O] (n = 6;
  47%; 86.4%; 8% of 882)
- Orban de Xivry J-J, Coppe S, Blohm G, Lefèvre P (2013). Kalman filtering naturally accounts for visually guided and
  predictive smooth pursuit dynamics. *J Neurosci* 33:17301–17313. doi:10.1523/JNEUROSCI.2321-13.2013 — [O-abs]
- Orban de Xivry J-J, Lefèvre P (2007). Saccades and pursuit: two outcomes of a single sensorimotor process.
  *J Physiol* 584:11–23. doi:10.1113/jphysiol.2007.139881 — [O-abs]
- Pylyshyn ZW, Storm RW (1988). Tracking multiple independent targets: evidence for a parallel tracking mechanism.
  *Spat Vis* 3:179–197. doi:10.1163/156856888X00122 — [O-abs] (5 of 10; 87% against 40%)
- Roelfsema PR, Lamme VAF, Spekreijse H (1998). Object-based attention in the primary visual cortex of the macaque
  monkey. *Nature* 395:376–381. doi:10.1038/26475 — [O] (45 sites; 0.27; 235 ms)
- Rolfs M, Jonikaitis D, Deubel H, Cavanagh P (2011). Predictive remapping of attention across eye movements. *Nat
  Neurosci* 14:252–256. doi:10.1038/nn.2711 — [O-abs]
- Scholl BJ (2001). Objects and attention: the state of the art. *Cognition* 80:1–46.
  doi:10.1016/S0010-0277(00)00152-9 — [O-abs]
- Scholl BJ, Pylyshyn ZW (1999). Tracking multiple items through occlusion: clues to visual objecthood. *Cogn
  Psychol* 38:259–290. doi:10.1006/cogp.1998.0698 — [O-abs]
- Sommer MA, Wurtz RH (2002). A pathway in primate brain for internal monitoring of movements. *Science*
  296:1480–1482. doi:10.1126/science.1069590 — [O-abs]
- Sommer MA, Wurtz RH (2006). Influence of the thalamus on spatial visual processing in frontal cortex. *Nature*
  444:374–377. doi:10.1038/nature05279 — [O-abs]
- Tatler BW, Brockmole JR, Carpenter RHS (2017). LATEST: a model of saccadic decisions in space and time. *Psychol
  Rev* 124:267–300. doi:10.1037/rev0000054 — [O] (equations, n = 70, AUC 0.62 against 0.52–0.63)
- Trukenbrod HA, Engbert R (2014). ICAT: a computational model for the adaptive control of fixation durations.
  *Psychon Bull Rev* 21:907–934. doi:10.3758/s13423-013-0575-0 — [O-abs]
- Walshe RC, Nuthmann A (2014). Asymmetrical control of fixation durations in scene viewing. *Vision Res* 100:38–46.
  doi:10.1016/j.visres.2014.03.012 — [O-abs]
- Zhou H, Desimone R (2011). Feature-based attention in the frontal eye field and area V4 during visual search.
  *Neuron* 70:1205–1217. doi:10.1016/j.neuron.2011.04.032 — [O-abs]
- Zirnsak M, Steinmetz NA, Noudoost B, Xu KZ, Moore T (2014). Visual space is compressed in prefrontal cortex before
  eye movements. *Nature* 507:504–507. doi:10.1038/nature13149 — [O-abs] (up to 18°; threefold)

### C. Development and social attention (opened by a sub-agent unless marked)

- Bindemann M (2010). Scene and screen center bias early eye movements in scene viewing. *Vision Res* 50:2577–2587.
  doi:10.1016/j.visres.2010.08.016 — [O-abs]
- Brooks R, Meltzoff AN (2005). The development of gaze following and its relation to language. *Dev Sci* 8:535–543.
  doi:10.1111/j.1467-7687.2005.00445.x — [O] (33 of 48 against 19 of 48; 12 of 16 against 10 of 16)
- Butcher PR, Kalverboer AF, Geuze RH (2000). Infants' shifts of gaze from a central to a peripheral stimulus: a
  longitudinal study of development between 6 and 26 weeks. *Infant Behav Dev* 23:3–21 — [S]
- Butterworth G, Jarrett N (1991). What minds have in common is space. *Br J Dev Psychol* 9:55–72 — [S]
- Casey BJ, Richards JE (1991). A refractory period for the heart rate response in infant visual attention. *Dev
  Psychobiol* 24:327–340. doi:10.1002/dev.420240503 — [O-abs] (3–6 s)
- Colombo J (2001). The development of visual attention in infancy. *Annu Rev Psychol* 52:337–367.
  doi:10.1146/annurev.psych.52.1.337 — [O-abs]
- Coutrot A, Guyader N (2014). How saliency, faces, and sound influence gaze in dynamic social scenes. *J Vis*
  14(8):5. doi:10.1167/14.8.5 — [O-abs]
- Coutrot A, Guyader N (2015). An efficient audiovisual saliency model to predict eye positions when looking at
  conversations. *EUSIPCO 2015*. https://new.eurasip.org/Proceedings/Eusipco/Eusipco2015/papers/1570102201.pdf —
  [O] (n = 40, 15 videos, faces more than three times bodies)
- Deligianni F, Senju A, Gergely G, Csibra G (2011). Automated gaze-contingent objects elicit orientation following
  in 8-month-old infants. *Dev Psychol* 47:1499–1503. doi:10.1037/a0025659 — [O] (n = 36; 15 against 1)
- D'Entremont B, Hains SMJ, Muir DW (1997). A demonstration of gaze following in 3- to 6-month-olds. *Infant Behav
  Dev* 20:569–572. doi:10.1016/S0163-6383(97)90048-5 — [S]
- Dorr M, Martinetz T, Gegenfurtner KR, Barth E (2010). Variability of eye movements when viewing dynamic natural
  scenes. *J Vis* 10(10):28. doi:10.1167/10.10.28 — [O-abs]
- Farroni T, Johnson MH, Brockbank M, Simion F (2000). Infants' use of gaze direction to cue attention: the
  importance of perceived motion. *Vis Cogn* 7:705–718 — [S]
- Farroni T, Massaccesi S, Pividori D, Johnson MH (2004). Gaze following in newborns. *Infancy* 5:39–60 — [S]
- Foulsham T, Cheng JT, Tracy JL, Henrich J, Kingstone A (2010). Gaze allocation in a dynamic situation: effects of
  social status and speaking. *Cognition* 117:319–331. doi:10.1016/j.cognition.2010.09.003 — [O] (77%, 47–49%,
  377 ms, 810 ms)
- Frick JE, Colombo J, Saxon TF (1999). Individual and developmental differences in disengagement of fixation in
  early infancy. *Child Dev* 70:537–548. doi:10.1111/1467-8624.00039 — [O-abs]
- Helo A, Pannasch S, Sirri L, Rämä P (2014). The maturation of eye movement behavior: scene viewing characteristics
  in children and adults. *Vision Res* 103:83–91. doi:10.1016/j.visres.2014.08.006 — [O-abs]
- Hessels RS (2020). How does gaze to faces support face-to-face interaction? A review and perspective. *Psychon Bull
  Rev* 27:856–881. doi:10.3758/s13423-020-01715-w — [O], first part
- Hillairet de Boisferon A et al. (2017). Selective attention to a talker's mouth in
  infancy: role of audiovisual temporal synchrony and linguistic experience. *Dev Sci* 20:e12381.
  doi:10.1111/desc.12381 — [O] (n per age; 666 ms; shares)
- Hirvenkari L et al. (2013). Influence of turn-taking in a two-person conversation on the gaze of a viewer. *PLoS
  One* 8:e71569. doi:10.1371/journal.pone.0071569 — [O] (74%; about 0.5 s after the turn; 200 ms later with one sense)
- Ho S, Foulsham T, Kingstone A (2015). Speaking and listening with the eyes: gaze signaling during dyadic
  interactions. *PLoS One* 10:e0136905. doi:10.1371/journal.pone.0136905 — [O] (lags)
- Hood BM, Atkinson J (1993). Disengaging visual attention in the infant and adult. *Infant Behav Dev* 16:405–422 — [S]
- Hood BM, Willen JD, Driver J (1998). Adult's eyes trigger shifts of visual attention in human infants. *Psychol
  Sci* 9:131–134 — [S]
- Johnson MH, Dziurawiec S, Bartrip J, Morton J (1992). The effects of movement of internal features on infants'
  preferences for face-like stimuli. *Infant Behav Dev* 15:129–136. doi:10.1016/0163-6383(92)90011-T — [O-abs]
- Jones W, Klin A (2013). Attention to eyes is present but in decline in 2–6-month-old infants later diagnosed with
  autism. *Nature* 504:427–431. doi:10.1038/nature12715 — [O] (+3.6% and −4.3% a month; −4.8% a month)
- Mallin BM, Richards JE (2012). Peripheral stimulus localization by infants of moving stimuli on complex
  backgrounds. *Infancy* 17:692–714. doi:10.1111/j.1532-7078.2011.00109.x — [O] (8.5, 12.6, 12.8 s)
- Maurer D, Barrera M (1981). Infants' perception of natural and distorted arrangements of a schematic face. *Child
  Dev* 52:196–202. doi:10.1111/j.1467-8624.1981.tb03032.x — [O-abs]
- McCabe BJ (2019). Visual imprinting in birds: behavior, models, and neural mechanisms. *Front Physiol* 10:658.
  doi:10.3389/fphys.2019.00658 — [O], first 100,000 characters (10–40 h; lesions; not species-specific)
- Morton J, Johnson MH (1991). CONSPEC and CONLERN: a two-process theory of infant face recognition. *Psychol Rev*
  98:164–181. doi:10.1037/0033-295x.98.2.164 — [O-abs]
- Nagai Y, Hosoda K, Asada M (2003). How does an infant acquire the ability of joint attention? A constructive
  approach. *Proc 3rd Int Workshop on Epigenetic Robotics* (Lund University Cognitive Studies 101) — [O] (the gate;
  1, 3, 5, 10 objects; 30 × 25 px face image); the *Connection Science* 15:211 version [S]
- Oakes LM, Ellis AE (2013). An eye-tracking investigation of developmental changes in infants' exploration of upright
  and inverted human faces. *Infancy* 18:134–148 — [O-abs]
- O'Reilly RC, Johnson MH (1994). Object recognition and sensitive periods: a computational analysis of visual
  imprinting. *Neural Comput* 6:357–389. doi:10.1162/neco.1994.6.3.357 — [O-abs]
- Pieh C, Proudlock F, Gottlob I (2012). Smooth pursuit in infants: maturation and the influence of stimulation. *Br J
  Ophthalmol* 96:73–77. doi:10.1136/bjo.2010.191726 — [O-abs] (71 infants, 131 recordings; face against scrambled
  face no different; gain about 0.8 by 6 months)
- Richards JE (1987). Infant visual sustained attention and respiratory sinus arrhythmia. *Child Dev* 58:488–496 —
  [O-abs]
- Richards JE (1997). Peripheral stimulus localization by infants: attention, age, and individual differences in heart
  rate variability. *J Exp Psychol Hum Percept Perform* 23:667–680. doi:10.1037//0096-1523.23.3.667 — [O] (n = 155;
  82.6%, 30.4%, 39.8%, 65.4%; latencies)
- Richards JE (2010). The development of attention to simple and complex visual stimuli in infants: behavioral and
  psychophysiological measures. *Dev Rev* 30:203–219 — [O] (look lengths; inertia; backward speech)
- Rogers SL, Speelman CP, Guidetti O, Longmuir M (2018). Using dual eye tracking to uncover personal gaze patterns
  during social interaction. *Sci Rep* 8:4271. doi:10.1038/s41598-018-22726-7 — [O] (29% and 10%; 43–48% eyes,
  29–34% mouth; 2.2 s and 0.36 s)
- Scaife M, Bruner JS (1975). The capacity for joint visual attention in the infant. *Nature* 253:265–266.
  doi:10.1038/253265a0 — [S] (record without abstract)
- Senju A, Csibra G (2008). Gaze following in human infants depends on communicative signals. *Curr Biol*
  18:668–671. doi:10.1016/j.cub.2008.03.059 — [O-abs]
- Senju A, Johnson MH (2009). The eye contact effect: mechanisms and development. *Trends Cogn Sci* 13:127–134.
  doi:10.1016/j.tics.2008.11.009 — [O-abs] (also [prev])
- Smith LB, Yu C, Pereira AF (2011). Not your mother's view: the dynamics of toddler visual experience. *Dev Sci*
  14:9–17. doi:10.1111/j.1467-7687.2009.00947.x — [O] (30% against 8%; 15% against 5%; 54%)
- Tatler BW (2007). The central fixation bias in scene viewing: selecting an optimal viewing position independently
  of motor biases and image feature distributions. *J Vis* 7(14):4. doi:10.1167/7.14.4 — [O-abs]
- Tenenbaum EJ, Shah RJ, Sobel DM, Malle BF, Morgan JL (2013). Increased focus on the mouth among infants in the
  first year of life: a longitudinal eye-tracking study. *Infancy* 18:534–553. doi:10.1111/j.1532-7078.2012.00135.x —
  [O] (shares by age)
- Tomalski P et al. (2013). *Eur J Dev Psychol* 10:611 (on 6–9-month-olds' looking at the mouth with matched and
  mismatched audiovisual speech) — [S]
- Tseng P-H, Carmi R, Cameron IGM, Munoz DP, Itti L (2009). Quantifying center bias of observers in free viewing of
  dynamic natural scenes. *J Vis* 9(7):4. doi:10.1167/9.7.4 — [O-abs]
- Ullman S, Harari D, Dorfman N (2012). From simple innate biases to complex visual concepts. *PNAS* 109:18215–18220.
  doi:10.1073/pnas.1207690109 — [O] (the mover rule; 65%; 97% precision, 2% recall) (also in RESEARCH_BIO_AI.md)
- van Renswoude DR, van den Berg L, Raijmakers MEJ, Visser I (2019). Infants' center bias in free viewing of real-
  world scenes. *Vision Res* 154:44–53. doi:10.1016/j.visres.2018.10.003 — [O-abs] (n = 48)
- van Renswoude DR, Visser I, Raijmakers MEJ, Tsang T, Johnson SP (2019). Real-world scene perception in infants:
  what factors guide attention allocation? *Infancy* 24:693–717. doi:10.1111/infa.12308 — [O-abs] (n = 45)
- Vatikiotis-Bateson E, Eigsti I-M, Yano S, Munhall KG (1998). Eye movement of perceivers during audiovisual speech
  perception. *Percept Psychophys* 60:926–940 — [O] (35% → 55%; 45%; 3.5 times)
- Võ ML-H, Smith TJ, Mital PK, Henderson JM (2012). Do the eyes really have it? Dynamic allocation of attention when
  viewing moving faces. *J Vis* 12(13):3. doi:10.1167/12.13.3 — [O] (n = 88; 87% and 82%; event effects)
- Wilcox T, Stubbs JA, Wheeler L, Alexander GM (2013). Infants' scanning of dynamic faces during the first year.
  *Infant Behav Dev* 36:513–516. doi:10.1016/j.infbeh.2013.05.001 — [O-abs]
- Yu C, Smith LB (2013). Joint attention without gaze following: human infants and their parents coordinate visual
  attention to objects through eye-hand coordination. *PLoS One* 8:e79659. doi:10.1371/journal.pone.0079659 — [O]
  (11.6% and 37.2%; 42.6–51.4%; 93%)

### Cited from earlier surveys in this folder, not re-opened [prev]

Butko, Fasel & Movellan 2006 (RESEARCH_PAGE_GAP.md); Najemnik & Geisler 2005 (RESEARCH_GAZE.md); White, Berg, Kan,
Marino, Itti & Munoz 2017 (RESEARCH_VISION_VIDEO.md); the eye's own results (docs/VISION.md, 2026-11-28 23:56 to
2026-11-29 11:46).
