# Body signals for the neck: how animals feel overuse, and how a learner could learn to avoid it. A survey, 2026-12-03

Asked for after the first body-signal run (docs/EXPERIMENT_ORIENTING.md, 18:33 and 18:55; `MotorHeat` in
organic/orient.py). A search agent wrote it from generic topic queries. It lists 99 references and opened about 90
of them: most as abstracts
through Europe PMC; the full texts of Keramati & Gutkin 2014, Müller et al. 2021, Cairns & Lindinger 2025 and
Kawaharazuka et al. 2024; arXiv pages; and the Dynamixel manual. No person has opened them yet. Every reference at
the end says whether it was checked and how. Claims that rest on a search snippet or on a second-hand citation are
marked as unverified in the text.

## The short version

- A muscle reports its chemistry through thin group III/IV afferents. They detect a **combination** of protons,
  ATP and lactate, and no single metabolite works alone (Light et al. 2008; Pollak et al. 2014). They come in two
  populations. **Metaboreceptors** respond to exercise levels and give a feeling of fatigue. **Metabo-nociceptors**
  respond to ischaemic levels and give ache and heat (Jankowski et al. 2013; Pollak et al. 2014). The fatigue
  feeling saturates at vigorous levels, and above that only the ache grows (Pollak et al. 2014).
- The acid sensor ASIC3 carries a **non-adapting** current over the pH range of exercise and ischaemia (7.3 to 6.7),
  and the current lasts for tens of minutes (Yagi et al. 2006). ATP raises its sensitivity to acid (Birdsong et al.
  2010). So the signal is a coincidence detector that does not fade with time.
- Centrally, these afferents turn down the drive to the muscle, at the spinal level and at the cortical level
  (Martin et al. 2006; Sidhu et al. 2017). When blood flows, the effect clears within about 15 s. When ischaemia
  traps the metabolites, it stays (Martin et al. 2006; Kennedy et al. 2013). Blocking the afferents makes people
  **overshoot early and fatigue more** (Amann et al. 2009, 2011; Blain et al. 2016). How much afferent input is
  tolerated is plastic. It changes with training (Zghal et al. 2015), pacing develops with age (Micklewright et al.
  2012), and pacing is learned within a few trials (Mauger et al. 2009).
- Pain is a homeostatic emotion: a sensation and a motivation at once (Craig 2003). Its natural job is to teach,
  and reinforcement learning describes how it does so (Seymour 2019). Relief from pain acts as a reward through
  dopamine in the nucleus accumbens (Navratilova et al. 2012). Need-sensing neurons send a **negative-valence
  teaching signal**, and learning comes from the *reduction* of that signal (Betley et al. 2015).
- Effort is a cost in decisions and in vigor (Shadmehr et al. 2016; Niv et al. 2007). Fatigue raises that cost on
  two timescales, one recoverable by rest and one not (Müller et al. 2021). The decision to break and to resume
  looks like a cost signal that builds during effort, drains during rest and hits bounds, and the bounds move with
  what is at stake (Meyniel et al. 2013).
- **Why our first attempt failed.** First, with one slow pool the afferent hardly varied, so its weight could only
  copy the bias ("more vigor pays"). Second, a reward made only of the *change* in drive gives a non-discounting
  learner no long-run cost for being warm (Keramati & Gutkin 2014 prove that discounting is needed). Third, being
  warm had no real consequence: no lost strength, no pain, no shutdown. Under that reward, full vigor was close to
  the right answer.
- **Main recommendations.**
  - Simulate four pools: fast metabolite (about 30 s), core and housing heat (seconds and 5 to 8 minutes, as real
    servos have), a capacity pool that really weakens the motor, and wear.
  - Build three afferent kinds: a fast adapting effort channel; a combination-sensitive, non-adapting fatigue
    channel; and high-threshold nociceptors for ache and heat that sensitise.
  - Make nociception innately aversive and leave fatigue innately neutral, so that the *meaning* of fatigue must
    be learned.
  - Teach with a TD critic (a dopamine-like error) rather than a global mean reward.
  - Prove that avoidance is learned with infusion, occlusion, block, contingency-degradation and stakes tests
    taken from human physiology.

## 1. What a muscle senses about its own chemistry

### Afferent classes

Group III afferents are thin myelinated fibres and group IV afferents are unmyelinated. In cats, a static
contraction strong enough to raise blood pressure excites about two thirds of each class. The two discharge
differently. Group III seem to respond to the mechanics of contraction, and at least some group IV to its metabolic
products (Kaufman et al. 1983). Reviews say group III fire briskly within a second or two of contraction onset and
group IV mostly 5 to 30 s later. These numbers come from a search snippet and were not opened here. In *dynamic*
exercise, group IV can respond within about 2 s, through a chemical whose concentration follows blood flow rather
than through a mechanical stimulus (Hayes et al. 2009). The fast and slow channels therefore exist, but the slow one
is not always slow. Stimulating these afferents inhibits alpha motoneurons, excites gamma motoneurons and excites
the sympathetic system (Kaufman et al. 2002).

In an ex vivo mouse preparation, 52% of group III/IV muscle afferents were chemosensitive, 34% mechanosensitive and
32% thermosensitive (Jankowski et al. 2013). The chemosensitive fibres fell into two groups:

- **metaboreceptors**, which respond to a "low" mixture of lactate and ATP at pH 7.0, at exercise levels;
- **metabo-nociceptors**, which respond to a "high" mixture at pH 6.6, at the levels of ischaemic contraction.

### Receptors and the combination code

- **Combinations, not single compounds.** Mouse DRG neurons that innervate muscle responded far more to protons,
  ATP and lactate together than to any of them alone. Antagonists point to ASIC, P2X and TRPV1 acting together.
  The low-level (probably non-noxious) population used ASIC3, P2X5 and TRPV1. The high-level (probably noxious)
  population used ASIC3, P2X4 and TRPV1 (Light et al. 2008). The two studies disagree on one point. Jankowski
  et al. (2013) found ASIC3 and/or TRPV1 in most metabo-nociceptors but not in the low-level metaboreceptors. The
  receptor list for the low-level channel is therefore unsettled. The two-population split itself is consistent
  across studies.
- **How ATP and lactate change the acid sensor.** Lactate strongly increases ASIC activity by acting on
  extracellular divalent ions. This makes ASIC-bearing neurons more sensitive to the lactic acidosis of local
  ischaemia than to systemic acidosis (Immke & McCleskey 2001). ATP raises ASIC3's pH sensitivity, probably
  through P2X5 forming a complex with ASICs. This makes the sensor a coincidence detector for acid and ATP, selective
  for ischaemia (Birdsong et al. 2010). In computational terms the code is **multiplicative**: one input sets the
  gain for another.
- **The sensor does not adapt in the relevant range.** ASIC3 desensitises at strong acid, but between pH 7.3 and
  6.7 it carries a sustained "window" current that persists over tens of minutes, and lactate shifts it to
  slightly more basic pH (Yagi et al. 2006). This sustained mode is the likely substrate of persisting ischaemic
  pain (Yagi et al. 2006).
- **Where the sensors sit.** ASIC3 is found in 51% of small muscle afferents against 28% of small skin afferents.
  Over 80% of ASIC3+ muscle afferents carry CGRP, and some of their endings lie on muscle arterioles, where they are
  placed to sense the metabolic state of the muscle (Molliver et al. 2005).
- **Heat.** TRPV1 is the capsaicin receptor. It is also opened by heat in the noxious range (Caterina et al. 1997).
  The same channel takes part in sensing metabolites (Light et al. 2008). Heat and chemistry therefore converge on
  one class of afferent.

### What humans feel

Ten volunteers received small infusions (0.2 ml over 30 s) under the fascia of a thumb muscle (Pollak et al.
2014):

- **Single metabolites**, even at maximal amounts: no fatigue and no pain.
- **Resting levels** (pH 7.4, 300 nM ATP, 1 mM lactate): no sensation.
- **Moderate endurance-exercise levels** (pH 7.3, 400 nM ATP, 5 mM lactate): significant fatigue sensations.
- **Vigorous-exercise levels** (pH 7.2, 500 nM ATP, 10 mM lactate): stronger fatigue and some ache.
- **Ischaemic levels**: more ache, and **no additional fatigue**.

The authors conclude that one population signals fatigue at low concentrations and another signals ache and heat
at higher ones (Pollak et al. 2014). A commentary by two of the authors puts it as "the same metabolites that
signal fatigue at low concentrations also signal ache at higher concentrations" (Amann & Light 2015). The
publisher's full text was blocked, so the time course of the sensations after an infusion was **not verified**.

### Time courses

- **Afferent-driven inhibition clears in seconds when blood flows.** After a 2-minute maximal contraction, the
  depression of triceps motoneurons (CMEPs, down about 35%) **recovered within 15 s**. When a cuff kept the muscle
  ischaemic, it stayed depressed by about 28% (Martin et al. 2006). Kennedy et al. (2013) found the same for
  voluntary activation. The signal the afferents carry therefore follows interstitial metabolites, and blood flow
  washes these out within seconds.
- **Inside the fibre, recovery is slower.** Phosphocreatine recovers after exercise with a time constant of tens of
  seconds. That constant lengthens with acidosis, by 33 to 75 s per pH unit across subjects, depending on how fast
  each person clears protons (van den Broek et al. 2007). PCr and inorganic phosphate recover much faster than
  intracellular pH. In one study pH was still 6.7 five minutes after exercise, while voluntary activation had
  already returned to normal (reviewed by Cairns & Lindinger 2025).
- **Size of the swing.** Intracellular pH falls from about 7.1 to between 6.9 and 6.3 in intense exercise: to
  about 6.9 in slow-twitch fibres and about 6.2 in fast-twitch fibres. Interstitial pH, where the afferents sit,
  falls from 7.4 to 7.0 or below (Cairns & Lindinger 2025). Raised extracellular H+ and lactate raise perceived
  exertion and fatigue sensations through group III/IV afferents, but usually do not cause central fatigue
  themselves (Cairns & Lindinger 2025).
- **Sensitisation lasts days to weeks.** Two acid injections into a rat muscle, 2 to 5 days apart, produced
  mechanical hyperalgesia on both sides that lasted 30 days without tissue damage (Sluka et al. 2001). Nociceptors
  can also be "primed" by an acute insult into a long-lasting hypersensitivity (Reichling & Levine 2009). The
  periphery therefore keeps a memory of overuse.

### Heat as a felt limit

- **Hot body, weaker drive.** When core temperature reached 40 °C at exhaustion, voluntary activation during a
  2-minute maximal contraction was 54%, against 82% in the control trial. The muscle's own force capacity was
  unchanged (Nybo & Nielsen 2001).
- **The rate of heating is used early.** Cyclists held at a fixed effort rating reduced their power faster in the
  heat. The rate of heat storage differed only in the first 4 minutes, so the regulation seems set by early feedback
  on the *rate* of heat gain, which anticipates the heat to come (Tucker et al. 2006). This is a derivative signal
  used for anticipation.

**For the neck.** The biology offers three things the current `MotorHeat` lacks:

- a channel that is fast *because it is a coincidence* of ongoing activity (ATP-like) and accumulated load
  (acid-like and lactate-like);
- a split between a fatigue channel that saturates and a pain channel that keeps growing;
- tonic signals that do not adapt.

## 2. What the afferents do centrally

### Spinal and cortical pathways

- **Central fatigue exists.** Fatigue is partly central: voluntary activation falls and motor-unit firing rates
  decline. Spinal changes come from altered input from spindles, tendon organs and group III/IV afferents (Gandevia
  2001). Taylor et al. (2016) review the whole chain: monoamines in the brain, motoneuron excitability, cortex, and
  the afferents that also produce muscle discomfort.
- **Inhibition is selective, not a global gain.** Fatigue-sensitive afferents depressed elbow extensor motoneurons
  but *facilitated* flexor motoneurons (Martin et al. 2006). Afferents from a fatigued extensor also lowered the
  voluntary activation of the *unfatigued* flexor in the same arm (Kennedy et al. 2013).
- **The cortical effect depends on the state.** Intrathecal fentanyl was used to block the afferents during
  cycling. During non-fatiguing exercise, the afferents inhibit spinal motoneurons and facilitate motor cortex.
  During exhausting exercise, they inhibit motor cortex and promote central fatigue (Sidhu et al. 2017).

### Whole-body regulation

These are the intrathecal fentanyl studies.

- **5-km time trial.** With afferents blocked, cyclists drove 12% harder (EMG) and 6% more power over the first
  half, then 11% *less* power over the second half. They ended with more peripheral fatigue (twitch force -46%
  against -33%) (Amann et al. 2009).
- **Constant-load cycling to exhaustion.** Time to exhaustion was *shorter* with the block (6.8 against 8.7 min),
  and peripheral fatigue developed 67% faster. The afferents limit central drive, but they also support ventilation
  and circulation, so blocking them hurts endurance overall (Amann et al. 2011).
- **Muscle metabolites.** With the block, the rise in intramuscular Pi, H+, ADP and lactate was 47 to 129% greater
  (Blain et al. 2016).
- **Dose dependence.** Pre-existing locomotor fatigue lowered central drive dose-dependently in a later time trial.
  End-exercise fatigue was the same in all conditions (twitch force -35 to -37%), as if peripheral fatigue were held
  below a "critical threshold" (Amann & Dempsey 2008).
- **Later reframing.** Hureau et al. (2018) note that the threshold does not generalise across kinds of exercise.
  They reframe it as a "sensory tolerance limit": a negative feedback on the *sum* of all afferent feedback and
  feedforward (corollary discharge) signals, which keeps voluntary activity tolerable.

### The "central governor" debate and the sense of effort

- **The central governor view.** The brain regulates exercise in advance so that it ends before homeostasis fails.
  Fatigue is a brain-derived emotion and is largely independent of the real state of the body (Noakes 2012).
- **The critique.** Convincing evidence for a specific governing centre is lacking, and some data, such as the
  plateau in oxygen consumption, argue against it (Shephard 2009).
- **Effort as a central signal.** At exhaustion after about 10.5 minutes of cycling at 80% of peak power, subjects
  could still produce 731 W in a 5-second maximal test, three times the task's 242 W. Perceived exertion predicted
  time to exhaustion (r = -0.82). This points to disengagement driven by perceived effort, not muscle failure
  (Marcora & Staiano 2010). Marcora (2009) argues that perceived effort is generated centrally from corollary
  discharge, independently of afferent feedback. This is a viewpoint article and its text was not opened. Perceived
  effort, EMG and the movement-related cortical potential all rose with load and with fatigue, and perceived effort
  correlated with the cortical potential. This is direct evidence that perceived effort follows central motor
  command (de Morree et al. 2012).
- **Central fatigue that does not depend on afferents.** In the turtle spinal cord, prolonged raphe-spinal activity
  makes serotonin spill over onto 5-HT1A receptors at the motoneuron's axon initial segment, and spike initiation is
  inhibited (Cotel et al. 2013). In humans, voluntary activation stayed reduced for up to 240 s after a 2-minute
  *voluntary* maximal contraction. After an electrically stimulated contraction of the same strength it was not
  reduced (D'Amico et al. 2020). Part of central fatigue is therefore a slow consequence of the drive itself, with a
  time constant of minutes.

**Reading for design.** The central effect has two parts:

- a fast, graded, local spinal part that clears in seconds once the metabolites go;
- a slower regulation of drive that integrates all afferent signals with a copy of the motor command.

How much afferent signal is tolerated changes with experience:

- training improved the central tolerance of peripheral fatigue (Zghal et al. 2015);
- children of 5 to 6 do not anticipate demand, and anticipatory pacing grows with age and cognitive stage
  (Micklewright et al. 2012);
- cyclists who did not know the distance converged on the informed group's pacing within four trials (Mauger et
  al. 2009).

The biology itself therefore treats "how much to back off when the muscles complain" as partly learned.

### Interoception

- **The anatomy.** Craig (2002) describes a dedicated afferent system that represents the physiological condition
  of the whole body. Small-diameter afferents run through spinal lamina I to the insula and build "the material me".
  Pain is "a distinct sensation and a motivation", "a specific emotion that reflects homeostatic behavioral drive,
  similar to temperature, itch, hunger and thirst" (Craig 2003).
- **The cost of effort in the insula.** In a task where people chose when to squeeze and when to rest, a
  cost-evidence signal that accumulates during effort and dissipates during rest was expressed in the posterior
  insula. The signal's slopes and bounds adapted to task difficulty and to the money at stake (Meyniel et al. 2013).
- **The predictive view.** Feelings arise from generative models that infer the causes of interoceptive signals
  (Seth 2013). The EPIC model goes further. Agranular visceromotor cortex *issues* interoceptive predictions, and
  much of what is felt is the prediction, constrained by ascending signals (Barrett & Simmons 2015). In active
  interoceptive inference, autonomic reflexes are driven by descending predictions, and precision maps onto
  neuromodulation (Seth & Friston 2016).
- **Allostasis.** Allostasis regulates by anticipating needs (Sterling 2012). Sterling states a design rule that
  matters here: the "stick" that drives the organism toward a need is **non-adapting**, and the "carrot" of
  satisfaction is **brief and fast-adapting**.
- **Fatigue as a belief.** Fatigue can be read as a metacognitive belief: the brain's low confidence that it can
  regulate the body, which it calls low allostatic self-efficacy (Stephan et al. 2016).
- **Modelling landscape.** Petzschner et al. (2021) map the range from reflex arcs to forecasting.

## 3. Pain, effort and the teaching signals

### Nociception and pain

- **Definitions.** Nociception is the encoding of noxious stimuli. Pain is "an unpleasant sensory and emotional
  experience associated with, or resembling that associated with, actual or potential tissue damage" (Raja et al.
  2020). For our purposes the nociceptor is a channel, and "pain" is what the brain makes of it, which can be gated.
- **Pain as a control signal.** Seymour (2019) recasts pain as a precise control signal whose core function is
  motivational: it steers short-term and long-term behaviour away from harm. A reinforcement learning account
  explains why many factors tune it and why many brain regions carry it.
- **Prediction errors for pain.** Learning to predict pain follows temporal-difference (TD) signals in the ventral
  striatum and anterior insula (Seymour et al. 2004).
- **Relief as reward.** Relief is learned like a reward, through amygdala and midbrain, mirrored by aversive signals
  in lateral orbitofrontal and anterior cingulate cortex. This is an opponent arrangement (Seymour et al. 2005).
  Blocking post-surgical pain with local anaesthetic produced place preference, activated VTA dopamine neurons and
  released dopamine in the nucleus accumbens. Dopamine antagonists in the accumbens blocked the preference: relief is
  negative reinforcement through mesolimbic dopamine (Navratilova et al. 2012). Reviews: Navratilova & Porreca 2014;
  Leknes & Tracey 2008.
- **Need neurons as teachers.** Starvation-sensitive AgRP neurons, and separately thirst neurons, have negative
  valence: mice avoid their activation. Their *inhibition* conditions preference. Need-state neurons thus teach
  through the reduction of a negative-valence signal (Betley et al. 2015).
- **Dopamine depends on the body's state.** Dopamine prediction errors to food and sucrose re-rank within the
  session after selective satiation (Papageorgiou et al. 2016).
- **Opioids gate pain by context.** Endogenous opioids suppress responses to noxious stimuli when other motivations
  compete, such as food or a predator. The mesostriatal circuit can amplify or suppress pain to serve the decision
  (Fields 2007; the 2004 review is the fuller account but was not opened). Intrathecal fentanyl works on group
  III/IV afferents because they carry mu-opioid receptors (Amann et al. 2009, 2011).

### Dopamine, effort and vigor

- **Dopamine and the willingness to work.** Accumbens dopamine is not about appetite as such. It supports
  behavioural activation, the exertion of effort and sustained engagement (Salamone & Correa 2012).
- **Vigor as a trade-off.** In average-reward reinforcement learning, response vigor balances the cost of acting
  fast against the opportunity cost of time. That opportunity cost is the long-run average reward rate, proposed to
  be reported by tonic dopamine (Niv et al. 2007).
- **One dopamine signal, two timescales.** Minute-by-minute dopamine follows reward rate and vigor.
  Second-by-second dopamine encodes value and TD errors. Dopamine "conveys a single, rapidly evolving decision
  variable, the available reward for investment of effort" (Hamid et al. 2016).
- **Dopamine before movement.** Activity of SNc dopamine neurons before self-paced movement gates the probability
  and vigour of the coming movement, and these neurons are not the reward-responsive ones (da Silva et al. 2018).
- **Caveats.** Many dopamine neurons are excited by aversive events as well as rewards. Dopamine-inhibited-by-
  aversive is a ventromedial subset only (Matsumoto & Hikosaka 2009). A single scalar teaching signal for both
  reward and body cost is a simplification. An opponent serotonin and dopamine scheme, with serotonin reporting
  punishment, has been proposed (Daw et al. 2002).

### Effort in movement: Shadmehr and colleagues

- **Moving takes time, and time delays reward.** Each movement carries a cost because its duration delays reward.
  Hyperbolic discounting of reward accounts for saccade kinematics and for the faster saccades of children, and the
  same holds for eye-head gaze shifts (Shadmehr et al. 2010).
- **Effort is metabolic.** The metabolic cost of reaching, like that of walking, is convex in movement duration,
  with a minimum. A utility of reward minus effort, both discounted in time, accounts for choices of how to move and
  what to do (Shadmehr et al. 2016).
- **Gaze as foraging.** People foraging with their eyes behave as if they maximise (reward - effort) / time. After a
  history of low reward they slow saccades and look longer. In anticipation of effort they also slow saccades
  (Yoon et al. 2018). This is the closest behavioural analogue to our head choosing how fast to turn to a talker.

### Fatigue, effort discounting and serotonin

- **Effort discounts reward differently from delay.** Effort devalues reward in a concave, inverse-sigmoid way:
  small costs for low effort and steep costs for high effort. Delay discounting is hyperbolic (Klein-Flügge et al.
  2015).
- **Two hidden fatigue states.** Two fatigue states fluctuate moment to moment. A recoverable one rises with each
  effort and falls with rest: RF(t) = RF(t-1) + α·E, and RF(t) = RF(t-1) - δ·T_rest. An unrecoverable one rises with
  work: UF(t) = UF(t-1) + θ·E. Their sum steepens effort discounting (Müller et al. 2021). Separate frontal regions
  track RF and UF, and a fronto-striatal system integrates fatigue with value (Müller et al. 2021).
- **Serotonin and effort cost.** Eight weeks of escitalopram made people exert more effort, through a lower effort
  cost and not a higher weight on money (Meyniel et al. 2016). Serotonin also appears above as a spinal brake
  (Cotel et al. 2013). Both roles fit "serotonin regulates the impact of costs".
- **Opportunity-cost view of effort.** Felt effort may be the output of an opportunity-cost computation rather than
  a depleted resource (Kurzban et al. 2013). The paper is about mental effort; it is listed for the framing only.

## 4. Computational models usable in simulation

### Muscle fatigue

- **The two-parameter precursor.** Liu, Brown & Yue (2002) describe motor-unit groups that fatigue (F) and recover
  (R) under a central drive, fitted to a 3-minute maximal handgrip.
- **The three-compartment model.** Xia & Frey Law (2008) model muscle as resting (M_R), active (M_A) and fatigued
  (M_F). A bounded proportional controller moves units between R and A to meet the target load. Rate F moves units
  from A to F, and rate R moves them from F back to R. The model reproduces Rohmert's intensity-endurance curves, and
  the authors pitch it for real-time use.
- **Joint-specific parameters.** Frey-Law et al. (2012) fitted F and R per joint. F runs from 0.00058 to
  0.00589 /s and R from 0.00168 to 0.0182 /s, from shoulder to ankle. The **recovery time constants 1/R are therefore
  about 55 s for the ankle and about 10 minutes for the shoulder**. The neck is not in the table. Its slow postural
  muscles are probably nearer the shoulder (this is an inference).
- **Rest recovery.** The plain model over-predicts fatigue with rest breaks by 19 to 29% torque decline. A rest
  multiplier r, which stands for re-perfusion during rest, brings the error down to 6 to 10% (Looft et al. 2018).
  Recovery is the weakest part of all such models (Rashedi & Nussbaum 2015).
- **Mechanistic version.** Callahan et al. (2016) link activation, PCr, Pi, H+ and glycolysis to force in one
  model. It is heavier than we need, but it is the reference for "metabolites cause force loss".

### Metabolite kinetics

- PCr resynthesis has a time constant of tens of seconds. Acidosis slows it, by an amount that differs between
  people and depends on how fast each clears protons (van den Broek et al. 2007).
- pH recovers more slowly than PCr: minutes (Cairns & Lindinger 2025).
- The afferent drive clears in about 15 s if blood flows (Martin et al. 2006).

A two-pool interstitial/intracellular model with these constants is enough for our purpose. No single canonical
published model of interstitial metabolite kinetics was found.

### Fatigue at the level of choice

- **Cost accumulator.** The Meyniel et al. (2013) accumulator rises during effort, falls during rest, stops work at
  an upper bound and resumes it at a lower bound. The bounds move with incentive.
- **Discounting model.** The Müller et al. (2021) RF and UF model, described above.

Both are low-dimensional and fit to human data. Both describe *what* a learner should come to do, not how it learns
it.

### Homeostatic reinforcement learning

- **The theory.** Keramati & Gutkin (2014) define reward as drive reduction, D(H_t) - D(H_t+1), with drive a
  distance from the setpoint. Maximising discounted reward then becomes the same as minimising deviation. Crucially,
  "a non-discounting agent ... can always compensate for a deviation-induced punishment by reducing that deviation
  any time in the future", and "to maintain internal stability, it is necessary to discount future rewards" (full
  text). The same framework learns anticipatory responses that prevent a predicted deviation.
- **At scale.** Yoshida et al. (2024) scaled homeostatic reinforcement learning with deep RL and found that the
  drive-*difference* reward worked best. Their agents are discounted deep RL agents, so the discount supplies the
  missing cost.
- **Broader view.** Juechems & Summerfield (2019) argue that value comes from tracking internal states against
  goals across several dimensions.

### Interoceptive inference

- Seth & Friston 2016; Stephan et al. 2016; Petzschner et al. 2021 (reviewed in section 2).
- The usable core: a generative model predicts afferents from the body state and from the motor command.
  Prediction errors update the belief, and actions, including autonomic ones, are chosen to fulfil predictions.

### Learning rules with a third factor

- **The framework.** Frémaux & Gerstner (2016) give the general three-factor form: an eligibility trace set by
  pre- and postsynaptic activity, turned into a weight change by a neuromodulator.
- **Experimental support.** Gerstner et al. (2018) review evidence for eligibility traces on behavioural timescales
  of seconds. In striatal spines, dopamine must arrive 0.3 to 2 s after the glutamate input (Yagishita et al. 2014).
- **Distal reward.** Izhikevich (2007) shows how dopamine-modulated STDP links rewards that come seconds later.
- **Perturbation rules.** Perturbation learning is a biologically plausible gradient estimator: Fiete & Seung
  (2006) perturb conductances, and Legenstein et al. (2010) use exploratory noise with a reward-modulated Hebbian
  rule.
- **The critic.** Frémaux et al. (2010) show that the neuromodulator must carry reward minus *expected* reward, and
  that the expectation must be computed per task and stimulus. With several contexts, the learner needs a **critic**
  that predicts reward. They also show that the unsupervised part of a Hebbian rule harms learning unless this is
  done.
- **Actor-critic.** Frémaux et al. (2013) give a continuous-time actor-critic with a TD neuromodulator, learned by
  local rules, in spiking neurons.

**Bridging minutes.** None of these eligibility traces lasts minutes. When a consequence comes minutes later,
biology bridges the gap in three ways:

- fast proxies arrive in seconds: the combination afferents, and the copy of the motor command;
- learned predictions, TD values, move the error back to the moment of action (Seymour et al. 2004; Hamid et al.
  2016);
- the drive stays tonic for as long as the state lasts (Yagi et al. 2006; Sterling 2012).

## 5. Robots

### Robot pain

Kühn & Haddadin (2017; online 2016) built an "artificial robot nervous system". A skin-inspired tissue model spikes
above a threshold, and robot pain is formalised from human pain research. Three classes trigger three reflexes:

- **light**: retract smoothly, then return;
- **moderate**: retract quickly and further;
- **severe**: switch to gravity compensation with damping.

Pain signals adapt the equilibrium position, stiffness and feedforward torque of an impedance controller. They tested
it on a KUKA LWR4+ with a BioTac sensor (abstract via OpenAlex; IEEE Spectrum report). Nothing in it is learned.

### Actuator heat

- **The two-node model.** Kawaharazuka et al. (2024) use a two-resistor model: core (winding) and housing, with
  heat input R_e·i². Its parameters are learned online by BPTT against the measured housing temperature. A 30-second
  look-ahead keeps the core below 80 °C. From their datasheet values the time constants come out as follows
  (derived here, not stated in the paper):
  - core to housing: R1·C1 ≈ 2.5 s and 5.1 s for the two motors;
  - housing to air: R2·C2 ≈ 5 and 8 minutes.

  **A real servo already has a fast and a slow pool.**
- **Earlier work, cited through that paper.** Urata et al. (2008) estimated core temperature from housing
  temperature and current, and limited current to the short-time maximum. Kumagai et al. (2014) limited joint torque
  to what can be held for 120 s. Both are **unverified**: they were cited by Kawaharazuka et al. and not opened here.
- **Planning around heat.** Tan et al. (2018) add motor temperature constraints to trajectory optimisation
  (metadata checked; content from a search snippet). Jorgensen et al. (2019) cool a humanoid out of unsafe thermal
  states (NASA Valkyrie) with a first-order, data-driven, effort-based thermal model and contact-constrained
  "thermal inverse kinematics".
- **The servo itself.** The Dynamixel XM430 reports Present Temperature in °C and Present Current in 2.69 mA steps.
  Its Temperature Limit defaults to 80 °C. Above the limit it sets an overheating error, and by default it turns the
  torque **off**; only a reboot restores it. The manual says to let the servo cool for at least 20 minutes after an
  overheating alarm (ROBOTIS e-Manual).

  The hardware already has a "damage" event, and it is costly: **no looking for 20 minutes**.

### Learned heat avoidance

- **Temperature in the policy.** Qian et al. (2026, arXiv) put motor temperatures into an RL locomotion policy's
  state and add thermal-constraint rewards. On a Unitree A1 with a 3 kg payload, the baseline hit overheat
  protection after about 7 minutes; their policy ran over 27 minutes.
- **No temperature in the observation.** Ségas et al. (2026, arXiv) train policies that **never observe
  temperature**. A 13-node RC thermal network predicts all 12 motor temperatures, with RMSE under 1 °C. Because the
  thermal time constants "exceed the RL credit-assignment horizon by orders of magnitude", the reward targets the
  *predicted steady-state* temperature. That prediction responds to torque and speed within one gait cycle. At 5 kg
  payload, the learned baseline shut down after 19 minutes; theirs ran the battery down in 174 minutes, with a 14 °C
  margin.

  This is the engineering version of the biological trick: **replace a slow consequence with a fast predictor of
  it**.
- **Homeostasis in machines.** Yoshida et al. (2024) learn integrated behaviour from homeostatic reward. Man &
  Damasio (2019) argue that machines with something like homeostasis would gain a source of motivation akin to
  feeling. Their Perspective was read as an abstract and press summary only.

**Gap.** No robot was found that learns to avoid overheating or overuse from felt, biologically modelled afferents
with local, non-backprop learning. Everything above uses backprop-trained policies, model-based optimisation, or
fixed reflexes.

## 6. Why the first attempt failed, in the light of the literature

Recall the setup (docs/EXPERIMENT_ORIENTING.md, 18:33 and 18:55):

- `vigor = sigmoid(b - w·a)`, where `a` is the afferent above comfort;
- reward `r = look·Δfovea - k·d(Σa²)/dt`;
- node perturbation with a global running baseline `r_mean`;
- noise held for about 10 s, credit over about 30 s.

The result: w = -2.3 / -1.3 / -1.9 (more vigor when warm), motors warm all life, looking unchanged.

1. **No contrast, so w could only copy b.** With one slow pool, `a` was almost constant, so the gradient for w was
   -a times the gradient for b. The link learned exactly what the bias learned, "more vigor pays for looking", and
   that shows up as a negative w. Biology avoids this because the afferent is a *coincidence* of activity and load.
   It changes within seconds of what the head does, even while the load changes over minutes (Light et al. 2008;
   Birdsong et al. 2010; Martin et al. 2006).
2. **A derivative-only cost is no cost.** The homeostatic term was the *rate of change* of the drive. Its integral
   over any stretch is the difference in drive between the ends, so a learner with a long or undiscounted horizon
   sees zero net cost for staying warm. Warming is "paid back" by later cooling. Keramati & Gutkin (2014) prove that
   discounting is what makes drive reduction regulate. In our learner the only "discount" was a 5 to 30 s
   eligibility window, much shorter than the 300 s pool. That window saw only a sliver of the warming each
   perturbation caused, and it saw it against a full look reward. Biology also pays a **tonic** cost while the state
   lasts: the non-adapting ASIC3 current (Yagi et al. 2006), and Sterling's non-adapting "stick". It pays the
   *relief* as a separate, brief reward (Navratilova et al. 2012; Sterling 2012).
3. **Warmth had no consequence.** Nothing got weaker, nothing hurt, and nothing shut down. Under the reward
   given, full vigor was close to optimal, so the learner was arguably right. In animals, overuse costs force
   (fatigue: Xia & Frey Law 2008), causes pain (Pollak et al. 2014), and ends the task (Marcora & Staiano 2010). In
   the real servo it costs 20 minutes of torque-off (ROBOTIS e-Manual).
4. **One scalar baseline for all contexts.** Warmth and looking reward rise together when a talker is active. A
   perturbation rule stays unbiased with a global baseline, but its variance is high, and any Hebbian part of a rule
   is biased unless the expected reward is computed per context, which needs a critic (Frémaux et al. 2010, 2013).
5. **The innate reflex was the wrong kind.** It was one strong, fixed gain on every command. It cost a third of the
   orienting and still kept the motors at the limit. In animals the innate part is graded, local and
   muscle-specific. It clears within seconds when metabolites clear (Martin et al. 2006; Kennedy et al. 2013), and
   the large-scale pacing is learned (Mauger et al. 2009; Micklewright et al. 2012).

## 7. Design recommendations

### 7.1 Body variables to simulate, per motor

Time constants come from the literature where it gives them, and from the servo physics.

| Variable | Biology | Robot reading | Dynamics | Time constant |
|---|---|---|---|---|
| Activity A ("ATP") | ATP released by contracting muscle; group III input | instantaneous mechanical power or I² (from Present Current) | low-pass of effort | ~1–10 s |
| Fast metabolite M ("lactate, H+, Pi") | interstitial metabolites; PCr | I²t integrator, or simulated from A | dM/dt = k·A - M/τ_M; τ_M longer when load is held (an "occlusion" analogue) | 20–60 s (PCr tens of s; afferent clearance <15 s) |
| Core heat T_c | — | winding temperature (estimated) | two-node model with T_h; heat input R_e·i² | 2.5–5 s core to housing |
| Housing heat T_h | body or muscle temperature | Dynamixel Present Temperature | two-node model | 5–8 min |
| Capacity (M_R, M_A, M_F) | motor-unit fatigue | fraction of torque or speed available | Xia & Frey Law 3CC with F, R and rest multiplier r | 1/R ≈ 1–10 min |
| Wear W | unrecoverable fatigue; damage | time spent above limits, shutdowns | integrates, does not recover (or recovers over hours) | hours |

Three points about the table:

- **Effort must include holding torque.** The current code counts only velocity and acceleration. A real tilt servo
  heats while holding the head against gravity, as postural muscles work while still. Without this term, "rest" in
  the simulation is free in a way it is not on the robot.
- **Capacity must really weaken the motor.** The fatigued fraction M_F caps the speed or torque the motor can
  deliver, as fatigue caps force. The cost of overuse then appears in the looking itself, and nobody has to weight
  it.
- **A shutdown must be possible.** Use the real Dynamixel rule: torque off above 80 °C core or housing, and
  locked out for a cooling time.

### 7.2 What the afferents should encode

- **Group III-like "effort" channel.** It responds to A within a fraction of a second and adapts in about 1 to 2 s
  (the adaptation figure is from reviews, unverified). Next to it sits the **efference copy** of the vigor-scaled
  command, which is the basis of the sense of effort (de Morree et al. 2012). Both are innate and both are
  immediate.
- **Group IV-like metaboreceptor: "fatigue".** Rate = s(g·M·Ã - θ_f), where Ã is A low-passed over about 10 s, so
  the fatigue channel only fires when the motor is still working while loaded. A small tonic term in M lets it fire
  after the motor stops, decaying with M.
  - **Combination.** It is multiplicative, so neither M nor A alone at its maximum crosses θ_f (Light et al.
    2008; Pollak et al. 2014; Birdsong et al. 2010).
  - **Threshold.** θ_f sits at the "moderate exercise" level: in practice, the M reached by sustained ordinary
    tracking.
  - **Saturation.** The channel saturates at the "vigorous" level. Above that, Pollak et al. found no more fatigue.
  - **No adaptation.** The rate keeps firing while the state lasts (Yagi et al. 2006).
- **Metabo-nociceptor: "ache".** It uses the same product, or M alone, with a high threshold at the
  "vigorous/ischaemic" level. It grows without saturating, does not adapt, and **sensitises**: each episode lowers
  its threshold, and the threshold recovers over hours to days (Sluka et al. 2001; Reichling & Levine 2009). The
  sensitisation is optional for a first version. It gives the body a memory of overuse that the brain must learn
  around.
- **Thermal nociceptor: "hot".** It fires on T_h, or on estimated T_c, at a margin below the hardware limit. It is
  TRPV1-like (Caterina et al. 1997), non-adapting, and has a **rate** term on dT/dt for early warning (Tucker et al.
  2006). Thermal afferents exist in muscle too: 32% of group III/IV afferents were thermosensitive (Jankowski et al.
  2013).
- **Keep the channels separate on the way in.** Each motor has its own afferents. The learner gets the channels
  (effort, fatigue, ache, hot) as separate inputs, the way lamina I keeps them (Craig 2002), not a single summed
  "drive".

### 7.3 What should be innate and what learned

**Innate, and biologically defensible:**

- **Valence of nociception.** Ache and hot are aversive from birth: a negative-valence teaching signal (Craig 2003;
  Betley et al. 2015; Seymour 2019). This states what is bad. It does not say what to do about it.
- **A weak, local, fast spinal brake.** The fatigue and ache channels slightly reduce the gain of *their own*
  motor, and the effect clears in seconds when M clears (Martin et al. 2006; Kennedy et al. 2013). Keep it weak and
  run it as an ablation, since the strong global reflex already failed.
- **A protective withdrawal at the severe level.** Stop and go compliant, as in Kühn & Haddadin's severe class and
  the servo's own shutdown.
- **The sense of effort.** The copy of the command exists from birth (de Morree et al. 2012). Whether its *cost* is
  innate is a design choice, discussed in 7.4.

**Learned:**

- **What fatigue means.** The fatigue channel is **neutral at birth**. Whether the head comes to treat it as a
  reason to rest must come from experience: it predicts ache, weakness, shutdown and lost looking. This is the
  cleanest test that avoidance is learned and not built in.
- **The vigor policy.** Vigor depends on afferents *and* context: is anyone talking, and how salient is it.
- **Tolerance as a function of stakes.** When looking pays more, accept more fatigue. This is Meyniel et al.'s
  bound shift and the opioid gating of Fields (2007). A learner with a critic gets this for free, because the value
  of looking enters the same TD error as the body cost.
- **Pacing and anticipation.** The learner should come to back off before the threshold, using a learned
  prediction of the afferents (Keramati & Gutkin 2014; Sterling 2012; Mauger et al. 2009).

### 7.4 The teaching signal

- **Replace r - r_mean with a TD error from a critic.**
  - In continuous time: δ = r - V/τ_r + dV/dt (Frémaux et al. 2013; dopamine as TD error: Hamid et al. 2016;
    Seymour et al. 2004).
  - The critic V gets the afferent channels, the context (talker present, salience) and the efference copy, and it
    learns by a local TD rule.
  - τ_r should be about 1 to 3 minutes, so the horizon covers the fast pool and part of the slow pool. In discrete
    steps that is γ = 1 - dt/τ_r ≈ 0.9992 to 0.9997 at dt = 0.05 s.
  - This supplies the discounting that Keramati & Gutkin show is necessary. It also moves the slow consequence back
    to the moment of action.
- **Body reward made of a tonic level plus phasic relief.**
  - r_body = -c·(ache + hot): a level, not a derivative. It is innate and non-adapting (Sterling 2012; Yagi et al.
    2006).
  - Relief needs no extra term. When ache falls, V rises and δ is positive, which is the dopamine relief signal of
    Navratilova et al. (2012).
  - Keep the fatigue channel *out* of r_body. Its cost must be learned through V.
- **Real consequences go into the looking reward, not into a weight.** Capacity loss and shutdown lower what lands
  in the fovea, and the critic learns that fatigue predicts this.
- **Effort cost: run it as an ablation, not a default.** Biology does have an immediate effort cost (metabolic cost,
  Shadmehr et al. 2016; vigor cost, Niv et al. 2007), and fatigue scales it (Müller et al. 2021). Adding
  `-c_e·(1 + F)·u²` would make resting easy to learn, but part of that is hand-coded. Run the learner with and
  without it. If the learner rests without it, that is the stronger result.
- **The opportunity cost should be explicit.** Vigor should fall when the average reward rate is low, that is when
  no one talks (Niv et al. 2007; Yoon et al. 2018). The room's talkers come and go, and quiet periods are the natural
  place to rest. A slow running average of look reward, a "tonic dopamine", given to the vigor unit as an input
  makes this learnable.

### 7.5 Learning-rule changes

- **Keep node perturbation, with three changes.** Hold the noise on the scale of the fast pool (about 10 s is
  right; Olveczky et al. 2005 is already cited in the code). Use the TD error δ as the third factor. Keep the
  eligibility trace at a few seconds: the critic, not the trace, bridges the minutes (Gerstner et al. 2018; Frémaux
  et al. 2013).
- **Give the vigor unit separate inputs.** Use effort, fatigue, ache, hot, context and the opportunity signal, each
  with its own weight, so that the weights are not confounded with the bias.
- **Prefer per-motor vigor**, or at least per-axis vigor (pan and tilt), since inhibition in biology is
  muscle-specific (Martin et al. 2006; Kennedy et al. 2013). This also lets the head shift load between motors.

### 7.6 How to show that avoidance is learned

Run 3 seeds per condition (the repo's rule). Report, over the last stretch of life:

- the fraction of time above the fatigue threshold and above the ache threshold;
- the number of shutdowns;
- the looking score;
- vigor as a function of each afferent channel, holding context fixed (warm against cool in the same visual
  situation);
- the distribution of rest bouts.

**Controls:**

- **Born versus grown.** The same body and brain with learning off, compared with the learner.
- **Severed.** All afferents cut from birth. This should give more shutdowns, and nothing to learn from but the
  consequences themselves.
- **Contingency degraded.** The afferent channels replay a recording from another life, with the same statistics
  but no relation to this head's actions. Learning to rest *on the afferent* must fail. This shows that the learner
  uses the contingency, not the mere presence of a signal.
- **Yoked.** A head given the learner's vigor time series without the learner's afferent-dependence. This separates
  "less vigor overall" from "less vigor when fatigued".
- **No-consequence body.** No capacity loss and no shutdown. The fatigue channel should stay meaningless (neutral
  weight).
- **Innate-reflex body.** The weak spinal brake only, with no learning.

**Tests on a grown learner,** copied from human physiology:

- **Infusion** (Pollak et al. 2014). Inject fatigue-channel activity while the motors are cool. A learned head
  should lower its vigor; a newborn should not. This shows that the *felt signal*, not the physics, drives behaviour.
- **Occlusion** (Martin et al. 2006; Kennedy et al. 2013). Stop M from clearing after a bout. Vigor should stay down
  for as long as the signal stays.
- **Block** (Amann et al. 2009, 2011). Cut the afferents after learning. Expect an early overshoot of vigor, faster
  heating and more shutdowns, and worse looking late in a long bout.
- **Stakes** (Meyniel et al. 2013; Fields 2007). Pair a high-value talker with a low-value one. The learner should
  accept more fatigue for the valued one.
- **Pacing** (Mauger et al. 2009). Repeat long talking bouts of the same length. The learner should come to spread
  its effort and avoid ending in shutdown.
- **Changed body.** Give one motor that heats twice as fast, as the turned-camera test did for vision. Re-learning
  within minutes is a generalisation hint, not a target.
- **Development** (Micklewright et al. 2012). Early in life the head should "start fast and fade", and later it
  should anticipate. Record this as an observation.

## 8. Caveats and open questions

- **Disagreements.** The receptors of the low-threshold metaboreceptor are disputed (Light et al. 2008 against
  Jankowski et al. 2013). The latency of the "slow" group IV channel depends on the kind of exercise (Kaufman et al.
  1983; Hayes et al. 2009). The central governor is contested (Noakes 2012; Shephard 2009; Marcora & Staiano 2010).
- **Gaps.** No canonical model of interstitial metabolite kinetics was found, and the human time course of sensation
  after an infusion was not verified. No neck-muscle F and R values were found.
- **Dopamine is not one aversive channel.** Its handling of aversive events is mixed (Matsumoto & Hikosaka 2009). A
  separate opponent body-cost critic (Daw et al. 2002; Seymour et al. 2005) is a biologically better-founded
  alternative to one scalar δ. It costs one more critic.
- **The heat numbers are for other motors.** The time constants of the servo thermal model come from Maxon motors
  in Kawaharazuka et al. (2024). The neck's Dynamixels should be fitted with the same two-node model from Present
  Temperature and Present Current. Their paper's online fit is one way to do it.

## References

Each entry says how it was checked. "Checked (abstract)" means the abstract and metadata were read through Europe
PMC, arXiv or OpenAlex. "Checked (full text)" means the full text was read. "Unverified" means it was not opened.

- Amann M, Blain GM, Proctor LT, Sebranek JJ, Pegelow DF, Dempsey JA (2011). Implications of group III and IV
  muscle afferents for high-intensity endurance exercise performance in humans. *J Physiol* 589:5299–5309.
  doi:10.1113/jphysiol.2011.213769. Checked (abstract).
- Amann M, Dempsey JA (2008). Locomotor muscle fatigue modifies central motor drive in healthy humans and imposes a
  limitation to exercise performance. *J Physiol* 586:161–173. doi:10.1113/jphysiol.2007.141838. Checked
  (abstract).
- Amann M, Light AR (2015). From Petri dish to human: new insights into the mechanisms mediating muscle pain and
  fatigue, with implications for health and disease. *Exp Physiol* 100:989–990. doi:10.1113/EP085328. Checked
  (summary of full text).
- Amann M, Proctor LT, Sebranek JJ, Pegelow DF, Dempsey JA (2009). Opioid-mediated muscle afferents inhibit central
  motor drive and limit peripheral muscle fatigue development in humans. *J Physiol* 587:271–283.
  doi:10.1113/jphysiol.2008.163303. Checked (abstract).
- Barrett LF, Simmons WK (2015). Interoceptive predictions in the brain. *Nat Rev Neurosci* 16:419–429.
  doi:10.1038/nrn3950. Checked (abstract).
- Betley JN, Xu S, Cao ZFH, Gong R, Magnus CJ, Yu Y, Sternson SM (2015). Neurons for hunger and thirst transmit a
  negative-valence teaching signal. *Nature* 521:180–185. doi:10.1038/nature14416. Checked (abstract).
- Birdsong WT, Fierro L, Williams FG, Spelta V, Naves LA, Knowles M, Marsh-Haffner J, Adelman JP, Almers W, Elde
  RP, McCleskey EW (2010). Sensing muscle ischemia: coincident detection of acid and ATP via interplay of two ion
  channels. *Neuron* 68:739–749. doi:10.1016/j.neuron.2010.09.029. Checked (abstract).
- Blain GM, Mangum TS, Sidhu SK, Weavil JC, Hureau TJ, Jessop JE, Bledsoe AD, Richardson RS, Amann M (2016). Group
  III/IV muscle afferents limit the intramuscular metabolic perturbation during whole body exercise in humans.
  *J Physiol* 594:5303–5315. doi:10.1113/JP272283. Checked (abstract).
- Cairns SP, Lindinger MI (2025). Lactic acidosis: implications for human exercise performance. *Eur J Appl
  Physiol* 125:1761–1795. doi:10.1007/s00421-025-05750-0. Checked (full text, searched for time courses).
- Callahan DM, Umberger BR, Kent JA (2016). Mechanisms of in vivo muscle fatigue in humans: investigating
  age-related fatigue resistance with a computational model. *J Physiol* 594:3407–3421. doi:10.1113/JP271400.
  Checked (abstract).
- Caterina MJ, Schumacher MA, Tominaga M, Rosen TA, Levine JD, Julius D (1997). The capsaicin receptor: a
  heat-activated ion channel in the pain pathway. *Nature* 389:816–824. doi:10.1038/39807. Checked (abstract).
- Cotel F, Exley R, Cragg SJ, Perrier JF (2013). Serotonin spillover onto the axon initial segment of motoneurons
  induces central fatigue by inhibiting action potential initiation. *PNAS* 110:4774–4779.
  doi:10.1073/pnas.1216150110. Checked (abstract).
- Craig AD (2002). How do you feel? Interoception: the sense of the physiological condition of the body. *Nat Rev
  Neurosci* 3:655–666. doi:10.1038/nrn894. Checked (abstract).
- Craig AD (2003). A new view of pain as a homeostatic emotion. *Trends Neurosci* 26:303–307.
  doi:10.1016/S0166-2236(03)00123-1. Checked (abstract).
- D'Amico JM, Rouffet DM, Gandevia SC, Taylor JL (2020). Unlike voluntary contractions, stimulated contractions of a
  hand muscle do not reduce voluntary activation or motoneuronal excitability. *J Appl Physiol* 128:1412–1422.
  doi:10.1152/japplphysiol.00553.2019. Checked (abstract).
- da Silva JA, Tecuapetla F, Paixão V, Costa RM (2018). Dopamine neuron activity before action initiation gates and
  invigorates future movements. *Nature* 554:244–248. doi:10.1038/nature25457. Checked (abstract).
- Daw ND, Kakade S, Dayan P (2002). Opponent interactions between serotonin and dopamine. *Neural Netw*
  15:603–616. doi:10.1016/S0893-6080(02)00052-7. Checked (abstract).
- de Morree HM, Klein C, Marcora SM (2012). Perception of effort reflects central motor command during movement
  execution. *Psychophysiology* 49:1242–1253. doi:10.1111/j.1469-8986.2012.01399.x. Checked (abstract).
- Fields H (2004). State-dependent opioid control of pain. *Nat Rev Neurosci* 5:565–575. doi:10.1038/nrn1431.
  Metadata checked; no abstract available; content not opened (unverified beyond the title).
- Fields HL (2007). Understanding how opioids contribute to reward and analgesia. *Reg Anesth Pain Med*
  32:242–246. doi:10.1016/j.rapm.2007.01.001. Checked (abstract).
- Fiete IR, Seung HS (2006). Gradient learning in spiking neural networks by dynamic perturbation of conductances.
  *Phys Rev Lett* 97:048104. doi:10.1103/PhysRevLett.97.048104. Checked (abstract).
- Frémaux N, Gerstner W (2016). Neuromodulated spike-timing-dependent plasticity, and theory of three-factor
  learning rules. *Front Neural Circuits* 9:85 (volume dated 2015, published January 2016).
  doi:10.3389/fncir.2015.00085. Checked (abstract).
- Frémaux N, Sprekeler H, Gerstner W (2010). Functional requirements for reward-modulated spike-timing-dependent
  plasticity. *J Neurosci* 30:13326–13337. doi:10.1523/JNEUROSCI.6249-09.2010. Checked (abstract).
- Frémaux N, Sprekeler H, Gerstner W (2013). Reinforcement learning using a continuous time actor-critic framework
  with spiking neurons. *PLoS Comput Biol* 9:e1003024. doi:10.1371/journal.pcbi.1003024. Checked (abstract).
- Frey-Law LA, Looft JM, Heitsman J (2012). A three-compartment muscle fatigue model accurately predicts
  joint-specific maximum endurance times for sustained isometric tasks. *J Biomech* 45:1803–1808.
  doi:10.1016/j.jbiomech.2012.04.018. Checked (abstract; F and R values from it).
- Gandevia SC (2001). Spinal and supraspinal factors in human muscle fatigue. *Physiol Rev* 81:1725–1789.
  doi:10.1152/physrev.2001.81.4.1725. Checked (abstract).
- Gerstner W, Lehmann M, Liakoni V, Corneil D, Brea J (2018). Eligibility traces and plasticity on behavioral time
  scales: experimental support of neoHebbian three-factor learning rules. *Front Neural Circuits* 12:53.
  doi:10.3389/fncir.2018.00053. Checked (abstract).
- Hamid AA, Pettibone JR, Mabrouk OS, Hetrick VL, Schmidt R, Vander Weele CM, Kennedy RT, Aragona BJ, Berke JD
  (2016). Mesolimbic dopamine signals the value of work. *Nat Neurosci* 19:117–126. doi:10.1038/nn.4173. Checked
  (abstract).
- Hayes SG, McCord JL, Koba S, Kaufman MP (2009). Gadolinium inhibits group III but not group IV muscle afferent
  responses to dynamic exercise. *J Physiol* 587:873–882. doi:10.1113/jphysiol.2008.164640. Checked (abstract).
  The 5–30 s and "within a second or two" latencies quoted from reviews in the text come from a search snippet and
  are unverified.
- Hureau TJ, Romer LM, Amann M (2018). The 'sensory tolerance limit': a hypothetical construct determining exercise
  performance? *Eur J Sport Sci* 18:13–24. doi:10.1080/17461391.2016.1252428. Checked (abstract).
- Immke DC, McCleskey EW (2001). Lactate enhances the acid-sensing Na+ channel on ischemia-sensing neurons. *Nat
  Neurosci* 4:869–870. doi:10.1038/nn0901-869. Checked (abstract).
- Izhikevich EM (2007). Solving the distal reward problem through linkage of STDP and dopamine signaling. *Cereb
  Cortex* 17:2443–2452. doi:10.1093/cercor/bhl152. Checked (abstract).
- Jankowski MP, Rau KK, Ekmann KM, Anderson CE, Koerber HR (2013). Comprehensive phenotyping of group III and IV
  muscle afferents in mouse. *J Neurophysiol* 109:2374–2381. doi:10.1152/jn.01067.2012. Checked (abstract).
- Jorgensen SJ, Holley J, Mathis F, Mehling JS, Sentis L (2019). Thermal recovery of multi-limbed robots with
  electric actuators. *IEEE Robot Autom Lett* (2019); arXiv:1902.00187. Checked (arXiv abstract page; volume and
  pages not recorded).
- Juechems K, Summerfield C (2019). Where does value come from? *Trends Cogn Sci* 23:836–850.
  doi:10.1016/j.tics.2019.07.012. Checked (abstract).
- Kaufman MP, Hayes SG, Adreani CM, Pickar JG (2002). Discharge properties of group III and IV muscle afferents.
  *Adv Exp Med Biol* 508:25–32. doi:10.1007/978-1-4615-0713-0_4. Checked (abstract).
- Kaufman MP, Longhurst JC, Rybicki KJ, Wallach JH, Mitchell JH (1983). Effects of static muscular contraction on
  impulse activity of groups III and IV afferents in cats. *J Appl Physiol* 55:105–112.
  doi:10.1152/jappl.1983.55.1.105. Checked (abstract).
- Kawaharazuka K, Hiraoka N, Tsuzuki K, Onitsuka M, Asano Y, Okada K, Kawasaki K, Inaba M (2024). Estimation and
  control of motor core temperature with online learning of thermal model parameters: application to
  musculoskeletal humanoids. *IEEE Robot Autom Lett* (accepted); arXiv:2407.08055. Checked (full text, HTML). The
  time constants in the text are derived here from their table.
- Kennedy DS, McNeil CJ, Gandevia SC, Taylor JL (2013). Firing of antagonist small-diameter muscle afferents reduces
  voluntary activation and torque of elbow flexors. *J Physiol* 591:3591–3604. doi:10.1113/jphysiol.2012.248559.
  Checked (abstract).
- Keramati M, Gutkin B (2014). Homeostatic reinforcement learning for integrating reward collection and
  physiological stability. *eLife* 3:e04811. doi:10.7554/eLife.04811. Checked (full text, searched for discounting
  and path).
- Klein-Flügge MC, Kennerley SW, Saraiva AC, Penny WD, Bestmann S (2015). Behavioral modeling of human choices
  reveals dissociable effects of physical effort and temporal delay on reward devaluation. *PLoS Comput Biol*
  11:e1004116. doi:10.1371/journal.pcbi.1004116. Checked (abstract).
- Kühn J, Haddadin S (2017). An artificial robot nervous system to teach robots how to feel pain and reflexively
  react to potentially damaging contacts. *IEEE Robot Autom Lett* 2(1):72–79 (online March 2016).
  doi:10.1109/LRA.2016.2536360. Checked (abstract via OpenAlex; IEEE Spectrum report for the three pain classes).
- Kumagai I et al. (2014). Whole body joint load reduction control for high-load tasks of humanoid robot.
  *IEEE-RAS Humanoids* 2014, 463–468. Unverified (cited by Kawaharazuka et al. 2024).
- Kurzban R, Duckworth A, Kable JW, Myers J (2013). An opportunity cost model of subjective effort and task
  performance. *Behav Brain Sci* 36:661–679. doi:10.1017/S0140525X12003196. Checked (abstract).
- Legenstein R, Chase SM, Schwartz AB, Maass W (2010). A reward-modulated Hebbian learning rule can explain
  experimentally observed network reorganization in a brain control task. *J Neurosci* 30:8400–8410.
  doi:10.1523/JNEUROSCI.4284-09.2010. Checked (abstract).
- Leknes S, Tracey I (2008). A common neurobiology for pain and pleasure. *Nat Rev Neurosci* 9:314–320.
  doi:10.1038/nrn2333. Checked (abstract).
- Light AR, Hughen RW, Zhang J, Rainier J, Liu Z, Lee J (2008). Dorsal root ganglion neurons innervating skeletal
  muscle respond to physiological combinations of protons, ATP, and lactate mediated by ASIC, P2X, and TRPV1.
  *J Neurophysiol* 100:1184–1201. doi:10.1152/jn.01344.2007. Checked (abstract).
- Liu JZ, Brown RW, Yue GH (2002). A dynamical model of muscle activation, fatigue, and recovery. *Biophys J*
  82:2344–2359. doi:10.1016/S0006-3495(02)75580-X. Checked (abstract).
- Looft JM, Herkert N, Frey-Law L (2018). Modification of a three-compartment muscle fatigue model to predict peak
  torque decline during intermittent tasks. *J Biomech* 77:16–25. doi:10.1016/j.jbiomech.2018.06.005. Checked
  (abstract).
- Man K, Damasio A (2019). Homeostasis and soft robotics in the design of feeling machines. *Nat Mach Intell*
  1:446–452. doi:10.1038/s42256-019-0103-7. Partly checked (abstract and press summary via search; full text not
  opened).
- Marcora S (2009). Perception of effort during exercise is independent of afferent feedback from skeletal muscles,
  heart, and lungs. *J Appl Physiol* 106:2060–2062. doi:10.1152/japplphysiol.90378.2008. Metadata checked; viewpoint
  with no abstract; content inferred from the title and from de Morree et al. 2012 (unverified).
- Marcora SM, Staiano W (2010). The limit to exercise tolerance in humans: mind over muscle? *Eur J Appl Physiol*
  109:763–770. doi:10.1007/s00421-010-1418-6. Checked (abstract).
- Martin PG, Smith JL, Butler JE, Gandevia SC, Taylor JL (2006). Fatigue-sensitive afferents inhibit extensor but
  not flexor motoneurons in humans. *J Neurosci* 26:4796–4802. doi:10.1523/JNEUROSCI.5487-05.2006. Checked
  (abstract).
- Matsumoto M, Hikosaka O (2009). Two types of dopamine neuron distinctly convey positive and negative motivational
  signals. *Nature* 459:837–841. doi:10.1038/nature08028. Checked (abstract).
- Mauger AR, Jones AM, Williams CA (2009). Influence of feedback and prior experience on pacing during a 4-km cycle
  time trial. *Med Sci Sports Exerc* 41:451–458. doi:10.1249/MSS.0b013e3181854957. Checked (abstract).
- Meyniel F, Goodwin GM, Deakin JW, Klinge C, MacFadyen C, Milligan H, Mullings E, Pessiglione M, Gaillard R
  (2016). A specific role for serotonin in overcoming effort cost. *eLife* 5:e17282. doi:10.7554/eLife.17282.
  Checked (abstract).
- Meyniel F, Sergent C, Rigoux L, Daunizeau J, Pessiglione M (2013). Neurocomputational account of how the human
  brain decides when to have a break. *PNAS* 110:2641–2646. doi:10.1073/pnas.1211925110. Checked (abstract; full
  text was blocked, so model details beyond the abstract are not given).
- Micklewright D, Angus C, Suddaby J, St Clair Gibson A, Sandercock G, Chinnasamy C (2012). Pacing strategy in
  schoolchildren differs with age and cognitive development. *Med Sci Sports Exerc* 44:362–369.
  doi:10.1249/MSS.0b013e31822cc9ec. Checked (abstract).
- Molliver DC, Immke DC, Fierro L, Paré M, Rice FL, McCleskey EW (2005). ASIC3, an acid-sensing ion channel, is
  expressed in metaboreceptive sensory neurons. *Mol Pain* 1:35. doi:10.1186/1744-8069-1-35. Checked (abstract).
- Müller T, Klein-Flügge MC, Manohar SG, Husain M, Apps MAJ (2021). Neural and computational mechanisms of momentary
  fatigue and persistence in effort-based choice. *Nat Commun* 12:4593. doi:10.1038/s41467-021-24927-7. Checked
  (full text; equations for RF and UF).
- Navratilova E, Porreca F (2014). Reward and motivation in pain and pain relief. *Nat Neurosci* 17:1304–1312.
  doi:10.1038/nn.3811. Checked (abstract).
- Navratilova E, Xie JY, Okun A, Qu C, Eyde N, Ci S, Ossipov MH, King T, Fields HL, Porreca F (2012). Pain relief
  produces negative reinforcement through activation of mesolimbic reward-valuation circuitry. *PNAS*
  109:20709–20713. doi:10.1073/pnas.1214605109. Checked (abstract).
- Niv Y, Daw ND, Joel D, Dayan P (2007). Tonic dopamine: opportunity costs and the control of response vigor.
  *Psychopharmacology* 191:507–520. doi:10.1007/s00213-006-0502-4. Checked (abstract).
- Noakes TD (2012). Fatigue is a brain-derived emotion that regulates the exercise behavior to ensure the protection
  of whole body homeostasis. *Front Physiol* 3:82. doi:10.3389/fphys.2012.00082. Checked (abstract).
- Nybo L, Nielsen B (2001). Hyperthermia and central fatigue during prolonged exercise in humans. *J Appl Physiol*
  91:1055–1060. doi:10.1152/jappl.2001.91.3.1055. Checked (abstract).
- Olveczky BP, Andalman AS, Fee MS (2005). Vocal experimentation in the juvenile songbird requires a basal ganglia
  circuit. *PLoS Biol* 3:e153. doi:10.1371/journal.pbio.0030153. Checked (abstract); already cited in
  organic/orient.py.
- Papageorgiou GK, Baudonnat M, Cucca F, Walton ME (2016). Mesolimbic dopamine encodes prediction errors in a
  state-dependent manner. *Cell Rep* 15:221–228. doi:10.1016/j.celrep.2016.03.031. Checked (abstract).
- Petzschner FH, Garfinkel SN, Paulus MP, Koch C, Khalsa SS (2021). Computational models of interoception and body
  regulation. *Trends Neurosci* 44:63–76. doi:10.1016/j.tins.2020.09.012. Checked (abstract).
- Pollak KA, Swenson JD, Vanhaitsma TA, Hughen RW, Jo D, White AT, Light KC, Schweinhardt P, Amann M, Light AR
  (2014). Exogenously applied muscle metabolites synergistically evoke sensations of muscle fatigue and pain in
  human subjects. *Exp Physiol* 99:368–380. doi:10.1113/expphysiol.2013.075812. Checked (abstract; full text
  blocked, so the time course of sensations is unverified).
- Qian L, Wan Y, Wang S, Luo X (2026). Learning thermal-aware locomotion policies for an electrically-actuated
  quadruped robot. arXiv:2603.01631. Checked (arXiv abstract).
- Raja SN, Carr DB, Cohen M, et al. (2020). The revised International Association for the Study of Pain definition
  of pain: concepts, challenges, and compromises. *Pain* 161:1976–1982. doi:10.1097/j.pain.0000000000001939.
  Checked (abstract).
- Rashedi E, Nussbaum MA (2015). Mathematical models of localized muscle fatigue: sensitivity analysis and
  assessment of two occupationally-relevant models. *PLoS One* 10:e0143872. doi:10.1371/journal.pone.0143872.
  Checked (abstract).
- Reichling DB, Levine JD (2009). Critical role of nociceptor plasticity in chronic pain. *Trends Neurosci*
  32:611–618. doi:10.1016/j.tins.2009.07.007. Checked (abstract).
- ROBOTIS. Dynamixel XM430-W350 e-Manual (control table: Temperature Limit, Present Temperature, Present Current,
  Hardware Error Status, Shutdown). https://emanual.robotis.com/docs/en/dxl/x/xm430-w350/. Checked (page read
  2026-12-03).
- Salamone JD, Correa M (2012). The mysterious motivational functions of mesolimbic dopamine. *Neuron* 76:470–485.
  doi:10.1016/j.neuron.2012.10.021. Checked (abstract).
- Ségas R, Opra B, Ghafari L, Stewart T (2026). From temperature-limited to battery-limited legged locomotion.
  arXiv:2611.22231. Checked (arXiv abstract).
- Seth AK (2013). Interoceptive inference, emotion, and the embodied self. *Trends Cogn Sci* 17:565–573.
  doi:10.1016/j.tics.2013.09.007. Checked (abstract).
- Seth AK, Friston KJ (2016). Active interoceptive inference and the emotional brain. *Phil Trans R Soc B*
  371:20160007. doi:10.1098/rstb.2016.0007. Checked (abstract).
- Seymour B (2019). Pain: a precision signal for reinforcement learning and control. *Neuron* 101:1029–1041.
  doi:10.1016/j.neuron.2019.01.055. Checked (abstract).
- Seymour B, O'Doherty JP, Dayan P, Koltzenburg M, Jones AK, Dolan RJ, Friston KJ, Frackowiak RS (2004). Temporal
  difference models describe higher-order learning in humans. *Nature* 429:664–667. doi:10.1038/nature02581.
  Checked (abstract).
- Seymour B, O'Doherty JP, Koltzenburg M, Wiech K, Frackowiak R, Friston K, Dolan R (2005). Opponent
  appetitive-aversive neural processes underlie predictive learning of pain relief. *Nat Neurosci* 8:1234–1240.
  doi:10.1038/nn1527. Checked (abstract).
- Shadmehr R, Huang HJ, Ahmed AA (2016). A representation of effort in decision-making and motor control. *Curr
  Biol* 26:1929–1934. doi:10.1016/j.cub.2016.05.065. Checked (abstract).
- Shadmehr R, Orban de Xivry JJ, Xu-Wilson M, Shih TY (2010). Temporal discounting of reward and the cost of time in
  motor control. *J Neurosci* 30:10507–10516. doi:10.1523/JNEUROSCI.1343-10.2010. Checked (abstract).
- Shephard RJ (2009). Is it time to retire the 'central governor'? *Sports Med* 39:709–721.
  doi:10.2165/11315130-000000000-00000. Checked (abstract).
- Sidhu SK, Weavil JC, Mangum TS, Jessop JE, Richardson RS, Morgan DE, Amann M (2017). Group III/IV locomotor muscle
  afferents alter motor cortical and corticospinal excitability and promote central fatigue during cycling
  exercise. *Clin Neurophysiol* 128:44–55. doi:10.1016/j.clinph.2016.10.008. Checked (abstract).
- Sluka KA, Kalra A, Moore SA (2001). Unilateral intramuscular injections of acidic saline produce a bilateral,
  long-lasting hyperalgesia. *Muscle Nerve* 24:37–46. doi:10.1002/1097-4598(200101)24:1<37::AID-MUS4>3.0.CO;2-8.
  Checked (abstract).
- Stephan KE, Manjaly ZM, Mathys CD, et al. (2016). Allostatic self-efficacy: a metacognitive theory of
  dyshomeostasis-induced fatigue and depression. *Front Hum Neurosci* 10:550. doi:10.3389/fnhum.2016.00550.
  Checked (abstract).
- Sterling P (2012). Allostasis: a model of predictive regulation. *Physiol Behav* 106:5–15.
  doi:10.1016/j.physbeh.2011.06.004. Checked (abstract).
- Tan WX, Brandão M, Hashimoto K, Takanishi A (2018). Trajectory optimization for high-power robots with motor
  temperature constraints. In *Towards Autonomous Robotic Systems (TAROS 2018)*, LNCS, 3–14.
  doi:10.1007/978-3-319-96728-8_1. Metadata checked (Crossref); content from a search snippet (unverified).
- Taylor JL, Amann M, Duchateau J, Meeusen R, Rice CL (2016). Neural contributions to muscle fatigue: from the
  brain to the muscle and back again. *Med Sci Sports Exerc* 48:2294–2306. doi:10.1249/MSS.0000000000000923.
  Checked (abstract).
- Tucker R, Marle T, Lambert EV, Noakes TD (2006). The rate of heat storage mediates an anticipatory reduction in
  exercise intensity during cycling at a fixed rating of perceived exertion. *J Physiol* 574:905–915.
  doi:10.1113/jphysiol.2005.101733. Checked (abstract).
- Urata J, et al. (2008). Thermal control of electrical motors for high-power humanoid robots. *IEEE/RSJ IROS
  2008*, 2047–2052. Unverified (cited by Kawaharazuka et al. 2024).
- van den Broek NM, De Feyter HM, de Graaf L, Nicolay K, Prompers JJ (2007). Intersubject differences in the effect
  of acidosis on phosphocreatine recovery kinetics in muscle after exercise are due to differences in proton efflux
  rates. *Am J Physiol Cell Physiol* 293:C228–C237. doi:10.1152/ajpcell.00023.2007. Checked (abstract).
- Xia T, Frey Law LA (2008). A theoretical approach for modeling peripheral muscle fatigue and recovery.
  *J Biomech* 41:3046–3052. doi:10.1016/j.jbiomech.2008.07.013. Checked (abstract).
- Yagi J, Wenk HN, Naves LA, McCleskey EW (2006). Sustained currents through ASIC3 ion channels at the modest pH
  changes that occur during myocardial ischemia. *Circ Res* 99:501–509. doi:10.1161/01.RES.0000238388.79295.4c.
  Checked (abstract).
- Yagishita S, Hayashi-Takagi A, Ellis-Davies GC, Urakubo H, Ishii S, Kasai H (2014). A critical time window for
  dopamine actions on the structural plasticity of dendritic spines. *Science* 345:1616–1620.
  doi:10.1126/science.1255514. Checked (abstract).
- Yoon T, Geary RB, Ahmed AA, Shadmehr R (2018). Control of movement vigor and decision making during foraging.
  *PNAS* 115:E10476–E10485. doi:10.1073/pnas.1812979115. Checked (abstract).
- Yoshida N, Daikoku T, Nagai Y, Kuniyoshi Y (2024). Emergence of integrated behaviors through direct optimization
  for homeostasis. *Neural Netw* 177:106379. doi:10.1016/j.neunet.2024.106379. Checked (abstract).
- Zghal F, Cottin F, Kenoun I, Rebaï H, Moalla W, Dogui M, Tabka Z, Martin V (2015). Improved tolerance of peripheral
  fatigue by the central nervous system after endurance training. *Eur J Appl Physiol* 115:1401–1415.
  doi:10.1007/s00421-015-3123-y. Checked (abstract).
