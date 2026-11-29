# Where biology and AI meet: what the large labs and the bio-plausible literature offer a learner built of local rules (literature survey, 2026-11-28)

A survey by a research agent. The question: which work that joins neuroscience and AI, from the large AI
labs and from academia, could supply *mechanisms* to a learner that has no backpropagation: Hebbian links,
winner-take-all with inhibition, homeostasis and structural plasticity; an eye on low-resolution video, an ear
behind a cochlea model, a Hebbian link between them, a babbling vocal tract; one small machine, real time.
Biological plausibility ranks above benchmark score.

This file does not repeat the older surveys. Where one of them already holds the ground it is pointed to:
RESEARCH_STRUCTURE.md (growth, pruning, allocation, the fly's mushroom body, novelty signals, ART,
neurogenesis), RESEARCH_SEQUENCES.md (order, prediction, first words), RESEARCH_SPEAKING.md and
RESEARCH_OWN_VOICE.md (babbling models, self-hearing), RESEARCH_GAZE.md and RESEARCH_VISION_VIDEO.md (priority
map, infant looking), RESEARCH_MEMORY.md and RESEARCH_RECALL.md (two memory systems, replay, dense associative
memory), RESEARCH_RECENT.md and RESEARCH_ARCH.md (recent local-rule vision, whitening, temporal rules).

**How to read it.** Grades as in the other surveys: **(a)** well established (several laboratories or
methods), **(b)** a few studies or one strong one, **(c)** a proposal or a model. **[I]** marks the surveyor's
inference. **[M]** marks something recalled from the literature and not re-read in this session. **BP** marks
anything that needs backpropagation (or another gradient method across layers), **SCALE** anything shown only
at a size this project cannot reach.

**How the sources were opened.** Three ways, and the reference list says which for every entry:
- *abstract*: the abstract was read in the arXiv record or the Europe PMC record, fetched by script with a
  generic query;
- *passages*: the open-access full text was fetched from Europe PMC, searched by pattern, and the matching
  passages read (not cover to cover);
- *page, by summary*: the page was fetched with a tool that returns a small model's summary of the page, not
  the raw text. Numbers that come this way are marked **(s)** and must be checked on the page before they are
  printed anywhere. This applies to Dabney 2020, Ullman 2012, Russell 2014, Shapson-Coe 2024, Evci 2020,
  Leadholm 2025, Lindsey 2025 and Zhang 2024.
Nothing here was opened by a person. Author lists of journal papers were checked against the fetched
records. Laboratory affiliations are from memory unless the opened page showed them. Nothing here is measured in this project.

## The short answer

- **The large labs have produced few learning rules a local-rule system can use, and several things worth
  borrowing that are not learning rules.** Their neuroscience-flavoured results fall into three kinds:
  (1) *descriptions* of trained networks in biological language (superposition, sparse features, circuit
  tracing): useful as a way of measuring a layer, and they converge on two practices this learner can copy,
  a top-k code over an overcomplete layer and the re-seeding of dead units; (2) *models of the brain trained
  by backprop* (grid cells, the Tolman-Eichenbaum machine, connectome-constrained fly vision): the result is a
  representation or a wiring fact, the training is out of reach; (3) *data* (the human cortex fragment, the
  cubic millimetre of mouse cortex, the fly brain): wiring statistics that constrain what a learning rule
  must produce.
- **The one lab result that is itself a local rule** is distributional dopamine (Dabney et al. 2020): a set of
  value units that each weight good and bad surprises differently. It needs nothing but a scalar error per
  unit.
- **The academic bio-plausible methods split cleanly.** Those that approximate backprop (feedback alignment,
  target propagation, equilibrium propagation, dendritic error models, predictive coding) all need an error or
  a target at the top and either settling phases or a second pathway; they are aimed at a supervised
  benchmark this learner does not have. Those that are unsupervised and local (similarity matching, soft
  Hebbian competition, sparse coding with local rules, the spatial pooler of hierarchical temporal memory,
  the self-organising recurrent network) are the same family this learner is already in, and what they add is
  the *stabilising* machinery: fast normalisation, a per-unit sliding threshold, boosting of idle units.
- **Three weak points.**
  (a) *Words out.* The best biological evidence is the songbird: dopamine in the song basal ganglia reports
  whether this rendition was better than recent ones against a stored auditory memory, and learning follows it
  (Gadagkar 2016; Kasdin 2025; Qi 2025). The rule that fits is three-factor and local (Fiete 2007). I found no
  model of 2024–2026 that gets from a heard word to an intelligible spoken word with local rules; the finding
  of RESEARCH_SPEAKING.md stands.
  (b) *Gaze on objects.* Infants segment by common motion before they use static cues, people fixate object
  centres, and cortex has cells that say which side of an edge is the figure. A motion-defined "figure" can
  teach a static one without any detector (Dorfman 2013; Ullman 2012). The best fixation model of this kind
  (Russell 2014) is wired by hand, not learned.
  (c) *A layer usable for life.* Biology: firing rates return to a per-cell set point over days, during
  waking; excitability itself is plastic. Models: without a fast normaliser and a per-unit threshold rule,
  some units fall silent for ever and others fire always (Lazar 2009). Deep learning has met the same thing
  under the name "loss of plasticity" and fixes it by re-initialising the least useful units, a non-gradient
  step (Dohare 2024).
- **Shortlist** (end of file): three-time-scale homeostasis in the winner-take-all layer; recycling of
  low-utility units with a protected youth; motion-defined proto-objects as the teacher of gaze; song-style
  reinforcement for babbling with the learner's own ear as critic; use-dependent rewiring with Hebbian growth
  and two-state links.

---

# Part 1. The large labs

## 1.1 Superposition, sparse autoencoders, and sparse coding in cortex

- **Claim.** Trained networks represent many more features than they have neurons by letting sparse features
  share neurons ("superposition"; Elhage et al. 2022). A wide, sparse dictionary trained on a layer's activity
  pulls the features apart again (Bricken et al. 2023; Cunningham et al. 2023; Templeton et al. 2024; Gao et
  al. 2024). This is the same mathematics as sparse coding in visual cortex (Olshausen & Field 1996), run on a
  network instead of on images.
- **Mechanism, as the labs do it (BP, SCALE).** A one-hidden-layer autoencoder, hidden layer 1 to 256 times
  wider than the layer it reads, rectified units, trained by gradient descent to reconstruct the activity
  under a sparsity penalty (Bricken: mean-squared error plus an L1 term, 8 billion samples, 512 neurons read
  into 512 to 131,072 features). Gao et al. replace the penalty by keeping the k largest hidden activities
  and silencing the rest ("k-sparse"), which is a k-winners-take-all layer. Bricken et al. say of their encoder
  that it "can be thought of as a linear, amortized approximation to more powerful sparse coding algorithms".
- **Two practices that carry over.**
  1. *Dead units are re-seeded.* "Over the course of training some neurons cease to activate"; Bricken et al.
     "periodically check for neurons which have not fired in a significant number of steps and reset the
     encoder weights on the dead neurons to match data points that the autoencoder does not currently
     represent well". Gao et al. report changes that leave "few dead latents" (details not read).
  2. *More units split features, they do not only add new ones.* With 512, 4,096 and 16,384 features the
     number specific to one context went "from 1 to 3 to many more" (Bricken et al., "feature splitting").
- **Mechanism, as cortex could do it (local).** Rozell et al. 2008: units charge up on their input, a unit that
  crosses threshold inhibits the others (in proportion to how much their receptive fields overlap, **[M]**);
  the steady state is a sparse code. Zylberberg et al. 2011 (SAILnet): spiking units with three local rules, Hebbian
  feedforward weights, anti-Hebbian lateral inhibition, and a threshold that tracks a target firing rate,
  learn the full range of V1 simple-cell shapes from natural images; the learned inhibition is strongest
  between cells whose receptive fields overlap. Their proof: sparseness and decorrelation are what make a
  local rule sufficient for a linear generative model. (The three update equations are in the paper; I did not
  recover them from the text layer. **[M]**: each is a running difference between a product of activities and
  a target.)
- **Evidence.** Sparse coding as an account of V1 simple cells: **(a)** as a model. Superposition in artificial
  networks: **(a)** empirically, in toy models and in language models. That cortex uses superposition in this
  sense: **(c)**; I found only early comparisons (search results, not opened).
- **For a small no-backprop system.** Take the two practices and the measuring habit, not the training.
  (i) Report for the competitive layer what the labs report for a dictionary: fraction of dead units, how
  often each unit is active (its lifetime sparsity), how many units are active at once. (ii) Re-seed a unit
  that has not won for a long time onto an input that is currently badly represented (low best-match
  activation); this is local to the unit plus one broadcast "nobody matched well" signal, and is the same
  operation as recruitment on mismatch (RESEARCH_STRUCTURE.md, candidate 10) reached from the engineering
  side. (iii) Expect splitting when units are added. **Cannot take:** the dictionary training itself, which
  is gradient descent on a reconstruction loss; for one layer it has a local form (SAILnet), which is the
  thing to use.

## 1.2 "Biology of a large language model": circuit tracing

- **Claim.** With a sparse replacement for a model's neurons one can draw, for a single prompt, a graph of
  which features drive which, and test it by perturbing features (Lindsey et al. 2025, on a production
  language model).
- **Mechanism (BP, SCALE).** A "cross-layer transcoder" with 30 million features (s) stands in for the model's
  neurons; attribution graphs are built on it and checked by intervention. The authors say the graphs gave
  "satisfying insight for about a quarter of the prompts we've tried" (s), that the replacement "incompletely
  and imperfectly captures the original" (s), and compare the work to a neuroscientist's wiring diagram while
  warning that "the analogy between features and cells shouldn't be taken too literally" (s).
- **Evidence.** One laboratory, case studies chosen by the authors, their own caveats. **(b)** as a method.
- **For a small system.** No learning rule in it. What transfers is the discipline: a claim about what a unit
  or a link does is a hypothesis until a lesion or a stimulation of that unit changes the output as predicted.
  In a learner with hard competition and Hebbian weights this is cheap: follow the strongest weights from an
  input to an output, then silence the units on the path and see whether the behaviour goes. Worth doing for
  any mechanism the paper claims.

## 1.3 The forward-forward algorithm

- **Claim.** A layer can learn with two forward passes and no backward pass: raise a local "goodness" (the sum
  of squared activities) for real data, lower it for "negative" data (Hinton 2022).
- **Mechanism.** Per layer, a local objective; the weight change is Hebbian in the positive pass and
  anti-Hebbian in the negative pass, scaled by how wrong the layer's goodness was **[M for the exact form]**.
  Activity is normalised between layers so that goodness is not simply passed on **[M]**. Negative data "could
  be generated by the network itself", and "if the positive and negative passes could be separated in time,
  the negative passes could be done offline", which the paper relates to sleep.
- **Evidence.** The author's "few small problems". Chen et al. 2025 (self-contrastive version) is listed in
  RESEARCH_RECENT.md. As a theory of cortex: **(c)**.
- **For a small system.** Attractive in principle: waking is Hebbian, the learner's own generated activity
  (replay, babble heard through its own ear) is anti-Hebbian. Two cautions. It needs good negatives, and bad
  ones unlearn real structure. And the gradient of the layer's goodness, though local to the layer, is a
  delta rule, not plain Hebb. A cheap test exists (one layer, replayed scenes as negatives) but I would not
  rank it above the items in the shortlist.

## 1.4 Predictive coding networks

- **Claim.** If each area predicts the one below and passes up only the error, local Hebbian changes on the
  error units approximate backprop (Rao & Ballard 1999; Whittington & Bogacz 2017; review: Millidge, Seth &
  Buckley 2021; Song et al. 2024 argue the network should first settle to the activity it ought to have and
  then consolidate it).
- **Mechanism.** Value units and error units per layer; for every input the activities are relaxed over many
  steps until errors are small; then each weight changes by (error of the target unit) × (activity of the
  source unit).
- **Evidence.** Mathematics **(a)**; as cortex **(c)**, and RESEARCH_ARCH.md records that sensory cortex shows
  little of the classical error response (Westerberg 2024) and that surprise looks like a gain change
  (Furutachi 2024). Scale: a 2024 benchmark set out to "clearly highlight what the current limitations" are
  and names scalability as "one of the main open problems" (Pinchetti et al. 2024).
- **For a small system.** The relaxation costs many passes per input, which is expensive in real time, and
  explicit error units are not well supported in early sensory cortex. The useful core is one link deep and
  the learner already has the place for it: the eye-ear link can carry "what the ear expected given the eye"
  and learn from the difference. Not more than that.

## 1.5 Connections that are grown and pruned during training, against synaptic turnover

- **Claim.** A network that is sparse from the start and keeps moving its connections can match a dense one
  (Mocanu et al. 2018, SET; Evci et al. 2020, RigL; Jayakumar et al. 2020, Top-KAST; Bellec et al. 2018, deep
  rewiring).
- **Mechanisms.**
  - *SET.* Start from a random sparse graph; after each epoch remove the weakest weights and add the same
    number at random; the graph drifts to a scale-free one (abstract; the removed fraction, about 0.3, is
    **[M]**).
  - *RigL* (Google). Every ΔT = 100 steps drop the smallest-magnitude fraction α (0.3 at first, annealed to
    zero by three quarters of training) and grow the same number where the *gradient* is largest; new links
    start at zero (s). ResNet-50 at 80% sparsity: 74.6–75.1% against 76.8% dense, 77.1% with five times the
    training (s). **BP**, and growth needs the gradient of connections that do not exist.
  - *Deep rewiring.* The number of connections is strictly bounded; a connection whose parameter crosses zero
    goes dormant and a random dormant one wakes; rewiring is sampling from a posterior. **BP** for the weights.
  - *Cannistraci-Hebb training* (Zhang et al. 2024; 2025). Regrowth is "gradient-free" and "topology-driven":
    a new link is placed where a link-prediction score computed from the existing graph is highest (paths of
    length three through shared neighbours; the exact score is **[M]**). The weights are still trained by
    backprop. The authors report matching dense networks at 1% connectivity; I found no independent
    replication. **(b)** at most.
- **Against biology [I].** RESEARCH_STRUCTURE.md 1.2–1.3 gives the measured rates: in adult cortex a few percent
  of spines turn over in two weeks; learning adds about a tenth more within an hour and most of the new ones
  are gone within two weeks. Set beside that: (1) the engineering schedules begin with a third of all
  connections replaced per update and anneal to none, which is the shape of development (overproduce, prune,
  stabilise) compressed, not adult turnover. (2) Dropping by small magnitude matches "small spines are the
  ones that go". (3) Growing by gradient has no counterpart: a synapse that does not exist reports nothing.
  Biology's growth is random sampling by filopodia followed by selection (SET's rule), or biased by what is
  near and co-active. (4) The graph rule of Cannistraci-Hebb training is local in the graph sense ("cells
  that share partners connect") and is the only one of the four that could be a biological growth rule as it
  stands. I found no paper that compares these schedules with measured turnover; the comparison is mine.
- **For a small system.** The no-backprop version is plain: per receiving unit, on a slow clock, remove the
  links with the lowest use (as RESEARCH_STRUCTURE.md candidate 1 says, relative to that unit's other links),
  and grow the same number to sources drawn at random from those within reach, kept only if the pre- and
  post-synaptic activity then coincide. The lab result it borrows is only the reassurance: a fixed budget of
  links with turnover loses little against dense wiring.

## 1.6 Neuroscience-led work around DeepMind

**Distributional dopamine (Dabney et al. 2020).** *Claim.* Dopamine neurons do not all report the same
prediction error; each has its own balance between good and bad surprises, so the population holds the whole
distribution of reward, not its mean. *Mechanism.* Many value units; unit i moves its estimate by α⁺ᵢ·δ when
the outcome beats it and by α⁻ᵢ·δ when it does not; a unit with α⁺ > α⁻ settles on an optimistic value, the
reverse on a pessimistic one (s). Nothing else changes: the rule is a scalar error per unit. *Evidence.*
Recordings from identified dopamine cells in mouse ventral tegmental area: reversal points differed between
cells and reliably so, optimistic and pessimistic cells sat side by side in one animal, and the reward
distribution could be decoded from the population (s). One data set; I did not look for replications or
critiques. **(b)**. *For a small system.* Wherever the learner has a critic (gaze, babbling), a handful of
value units with different asymmetries costs nothing and gives, in their spread, a measure of how uncertain
the outcome is **[I]**; that spread is a candidate internally computed signal for gating plasticity
(RESEARCH_STRUCTURE.md candidate 4 asks for one).

**The hippocampus as a predictive map (Stachenfeld, Botvinick & Gershman 2017) and its local rules.**
*Claim.* A place cell's firing codes how often its place will be visited in the near future, not where the
animal is. *Mechanism, local.* Fang et al. 2023: in a recurrent layer whose weights J hold "what follows
what", the settled activity is the predictive map, and the gain of the recurrence sets how far ahead it
looks. The rule is ΔJᵢⱼ = η·xᵢ(t)·xⱼ(t−1) − η·xⱼ(t−1)·Σₖ Jᵢₖ·xₖ(t−1): a time-asymmetric Hebbian term, and a
normalising term that makes each source's outgoing weights a probability distribution. George et al. 2023 get
close to the same map from spike-timing plasticity acting on fast "theta sweeps"; Bono et al. 2023 show a
spiking rule that amounts to temporal-difference learning with traces. *Evidence.* The predictive account
**(b)**; the local rules are models **(c)** that match recorded place fields. *For a small system.* The rule
is one line on top of an existing winner-take-all layer and gives prediction of the next winner, with a
horizon that a gain can lengthen. It is the principled form of the chain rules in RESEARCH_SEQUENCES.md 2.5.

**The Tolman-Eichenbaum machine (Whittington et al. 2020; from Oxford and UCL, not DeepMind).** *Claim.*
Entorhinal cells carry a code for structure (where in a graph), hippocampal cells bind that code to what is
sensed there; the same structural code is re-used in new environments. *Mechanism.* The binding is a fast
Hebbian memory; the structural code is learned by backpropagation through time (**BP**). Whittington, Warren &
Behrens 2022 show a transformer with recurrent position codes does the same job better. *For a small system.*
Only the division: a slowly changing code for position in a structure, bound by one-shot Hebbian memory to
content. The part that makes the structural code is not available without gradients.

**Grid cells from path integration (Banino et al. 2018).** A recurrent network trained by backprop to
integrate its own movement develops grid-like units, and an agent using them navigates well. **BP, SCALE.**
Schaeffer, Khona & Fiete 2022 examine such models and conclude that for grid cells one may get neither novel
predictions nor insight into what is being optimised. Nothing to take.

**Complementary learning systems and replay.** Kumaran, Hassabis & McClelland 2016 (two systems; replay
re-weights experience toward goals; cortex learns fast what fits known structure) and Mattar & Daw 2018
(replay ordered by how much it would improve choices) are covered in RESEARCH_MEMORY.md and RESEARCH_RECALL.md.
Wang et al. 2018 (dopamine trains prefrontal cortex to become a learner of its own) is trained by deep
reinforcement learning (**BP**).

## 1.7 Connectomes with AI-lab involvement, and what they say about wiring

The fly's learning centre and the whole-fly connectome are in RESEARCH_STRUCTURE.md section 3 and docs/FLY.md
and are not repeated. What is added here is cortex, and the two fly models built on the wiring.

- **Human cortex fragment, "H01" (Shapson-Coe et al. 2024; Harvard with Google Research).** One cubic
  millimetre of temporal cortex removed in epilepsy surgery: about 57,000 cells and 150 million synapses.
  *Wiring statistic.* 96.49% of connections between an axon and a target cell are a single synapse, 2.99% are
  two, 0.35% three, 0.092% four or more (s); yet "among thousands of weak connections to each neuron, there
  exist rare powerful axonal inputs of up to 50 synapses" (abstract), more often than a chance model built
  from the real paths of axons and dendrites allows (s). *Caveat.* One patient, tissue next to an epileptic
  focus. **(b)**. *Reading [I].* Strength is very unevenly spread: nearly all inputs are weak and a few are
  made strong by multiplying contacts. A rule that keeps every input weight in a narrow band cannot produce
  that; a rule that lets a used link gain further contacts can (RESEARCH_STRUCTURE.md lists such
  multi-contact models).
- **Cubic millimetre of mouse visual cortex, MICrONS (MICrONS Consortium 2025; Allen Institute, Baylor,
  Princeton).** About 75,000 neurons imaged while the mouse watched films, registered to an
  electron-microscope volume with more than 200,000 cells and 0.5 billion synapses.
  - *Like connects to like, everywhere* (Ding et al. 2025). Neurons with similar responses "are preferentially
    connected within and across layers and areas—including feedback connections". Only *what* a cell responds
    to predicts its connections beyond what the closeness of axon and dendrite explains; *where* its
    receptive field lies does not. And cells that share an input resemble each other more than pairwise
    like-to-like predicts. Networks trained by backprop develop the same pattern. **(a)** for like-to-like in
    V1 (several earlier studies), **(b)** for the rest. This is the footprint Hebbian plasticity would leave;
    the paper does not show which rule left it.
  - *Synapses look two-state plus noise* (Dorkenwald et al. 2022, an earlier part of the same volume). Between
    layer 2/3 pyramidal cells, synapse size "is well modeled by the sum of a binary variable and an analog
    variable drawn from a log-normal distribution"; when two synapses share both cells, their binary parts
    are highly correlated and their analog parts are not. The authors read the binary part as what a Hebbian
    rule driven by the two cells' activity would set. **(b)**. Against it: in hippocampus, pairs of synapses
    sharing axon and dendrite are so alike that at least 26 sizes can be told apart (Bartol et al. 2015), and
    a dense reconstruction of mouse layer 4 could put only upper bounds on the fraction of the circuit
    consistent with saturated Hebbian change (Motta et al. 2019). So "binary" is a cortical layer 2/3 result,
    not a law.
  - *Inhibition is specific* (Schneider-Mizell et al. 2025). Across 1,352 cells, interneurons choose among
    intermingled excitatory subpopulations and between cell body and dendrite; one class is a "disinhibitory
    specialist that targets basket cells". **(b)**. Loomba et al. 2022 add that human cortex has 2.5 times
    the interneurons of mouse and spends the surplus on interneurons that inhibit interneurons.
- **Fly vision constrained by the connectome (Lappalainen et al. 2024; Janelia and Tübingen).** The measured
  wiring of 64 cell types, unknown cell and synapse parameters fitted by backpropagation through time so that
  the network estimates optic flow; the fitted model predicts recorded activity "across 26 studies",
  including the ON/OFF split and direction selectivity of T4/T5. It works better "when neurons are sparsely
  connected". **BP** for the fitting.
- **Whole fly brain as a spiking model (Shiu et al. 2024).** Leaky integrate-and-fire units on the connectome
  with predicted transmitter signs and *no training* predict which neurons respond to tastes and which drive
  feeding and grooming.
- **For a small system.** (1) Both fly models say the same thing from two sides: with the wiring given, little
  or no learning is needed for early sensory and reflex circuits. For the eye's front end (ON and OFF
  channels, direction selectivity by delayed comparison) wiring by hand from known circuits is the
  biologically honest choice, and RESEARCH_VISION_VIDEO.md mechanism 4 notes direction selectivity is
  hard-wired in mouse. (2) A growth rule should prefer partners with similar responses among those within
  reach (like-to-like beyond proximity). (3) Links may be two-state with a slow "permanence" underneath (2.9
  below), and a few links should be allowed to become very strong. (4) One global inhibitory pool is a
  simplification the data do not support; whether that matters at this size is open. **Cannot take:** a
  learning rule read off the wiring. No connectome paper I opened infers one; they report statistics a rule
  must reproduce.

## 1.8 Other lab work, flagged

- *Speech models against the brain (Meta).* A self-supervised speech model trained on 600 hours aligns with
  listeners' fMRI and its layers follow the cortical hierarchy (Millet et al. 2022); the brain predicts over
  longer spans and more abstract levels than language models do (Caucheteux, Gramfort & King 2023). **BP,
  SCALE.** Comparisons, not mechanisms.
- *Speech without text (Lakhotia et al. 2021, Meta).* Raw audio to 50–200 discovered sound units, a language
  model over the units, and a decoder from units back to a waveform, "all trained without supervision".
  **BP, SCALE.** What carries over is the decomposition **[I]**: discover a small inventory of sound units,
  learn their order, map units to production. Each step has a local-rule counterpart this learner already
  aims at (competitive units on the cochlea, order links, the babbled map from sound to gesture).
- *Objects and intuitive physics.* A model that predicts masked video in its own representation space shows
  surprise at impossible events (Garrido et al. 2025, Meta); a model given object-level input learns physical
  concepts, and without objects does not (Piloto et al. 2022, DeepMind). **BP, SCALE.** The usable message is
  the second one: segmenting into objects comes first.
- *Hebbian rules found by search.* Najarro & Risi 2020 evolve per-synapse Hebbian rules so that a network
  with random initial weights organises itself in its lifetime; no backprop, but an outer evolutionary loop
  over hundreds of thousands of coefficients. Not for one machine in real time.

---

# Part 2. Academic bio-plausible learning that works at some scale

One paragraph each where an older survey covers the item. "Local" below means: the change of a weight uses
the activity of its two cells and at most one broadcast signal.

## 2.1 Methods that approximate backprop: what each needs

| method | what it needs that this learner lacks | how far it got | read |
|---|---|---|---|
| Feedback alignment (Lillicrap et al. 2016) and direct feedback alignment (Nøkland 2016) | an error vector at the output; a second set of fixed random weights carrying it back (to every layer directly, in Nøkland's form) | "perform significantly worse than BP" on CIFAR and ImageNet, "especially for networks composed of locally connected units" (Bartunov et al. 2018); the direct form trains several modern architectures "close to fine-tuned backpropagation" (Launay et al. 2020) | abstracts |
| Target propagation (Lee et al. 2015; Meulemans et al. 2020; Ernoult et al. 2022) | a learned inverse of every layer; a target at the top | "best performance ever achieved by DTP on CIFAR-10 and ImageNet 32×32" (Ernoult); theory: it is Gauss-Newton, not gradient descent | abstracts |
| Equilibrium propagation (Scellier & Bengio 2017; Laborieux et al. 2021; Laborieux & Zenke 2022) | settling to a fixed point twice per input (free, then nudged toward the target), near-symmetric weights | CIFAR-10 test error 11.7%, 13.2% with unequal forward and backward weights; matches backprop on ImageNet 32×32 with an oscillating nudge in place of two phases | abstracts |
| Dendritic error (Guerguiev et al. 2017; Sacramento et al. 2018; Payeur et al. 2021; review Richards & Lillicrap 2019) | feedback onto a separate (apical) compartment; interneurons that cancel the expected feedback so that the remainder is an error; or bursts that carry the feedback while single spikes carry the input | "challenging tasks that require deep network architectures" in simulation (Payeur) | abstracts |
| Three-factor rules with eligibility traces (Frémaux & Gerstner 2016; Gerstner et al. 2018); e-prop (Bellec et al. 2020) | a broadcast learning signal; for e-prop a per-neuron signal sent through random weights | traces of seconds are measured (Gerstner 2018); e-prop "approaches the performance of backpropagation through time" | abstracts |
| Predictive coding (1.4), forward-forward (1.3) | see above | | |

- **Evidence that the brain does any of this.** Lillicrap et al. 2020 argue that feedback connections "may
  instead induce neural activities whose differences can be used to locally approximate" error signals; that
  is a proposal **(c)**. Apical feedback gating plasticity has direct support (RESEARCH_RECENT.md, Dendrites;
  RESEARCH_ARCH.md, Francioni 2023). Eligibility traces of about a second closed by a neuromodulator: **(a)**
  (RESEARCH_GAZE.md).
- **For a small system.** All of the first four rows presuppose a supervised error at the top and several
  layers to push it through. This learner has neither, by choice. Two pieces are still usable.
  (1) *The three-factor rule* is already the gaze's rule (RESEARCH_GAZE.md) and is the rule for babbling in
  3(a) below. (2) *The two-compartment unit* **[I]**: let input from the other sense (or from above) land on
  a second compartment that does not make the unit fire but decides whether its feedforward synapses change.
  That gives the ear a way to teach the eye's units cell by cell instead of through one broadcast. The
  project's own probe of dendritic branches in the word cells was negative (RESEARCH_MEMORY.md, 2026-11-17),
  so this is a later idea, not a first one. *Target propagation* has one familiar instance: a learned
  inverse one stage deep is the inverse model of babbling (sound back to gesture, RESEARCH_SPEAKING.md).

## 2.2 Similarity matching

- **Claim.** Ask that the similarity between two outputs match the similarity between the two inputs that
  caused them; the online solution *is* a network with Hebbian feedforward and anti-Hebbian lateral weights
  (Pehlevan, Sengupta & Chklovskii 2018; review Pehlevan & Chklovskii 2019).
- **Mechanism.** One layer: output settles under feedforward drive minus lateral inhibition; then feedforward
  weights move toward (output × input) and lateral weights toward (output × output), each with decay
  **[M for the exact form]**. With non-negative outputs the same network clusters, extracts sparse features or
  tiles a manifold. Obeid, Ramambason & Pehlevan 2019 extend it to several layers and to structured
  connections: "credit assignment problem is solved elegantly by a factorization of the dual learning
  objective to synapse specific local objectives".
- **Evidence.** A derivation **(a)**; performance on images is modest ("learn meaningful features").
- **For a small system.** It is the justified form of what the competitive layer does, and it replaces a hard
  single winner by a few graded ones with learned inhibition between look-alikes, which is where
  RESEARCH_RECENT.md says the gain is (hard winner-take-all no better than random filters; soft competition
  better). The whitening circuits in RESEARCH_RECENT.md are from the same school.

## 2.3 Hebbian deep networks on images

Covered in RESEARCH_RECENT.md and RESEARCH_CORTEX.md; only what is new here.
- Journé et al. 2023 (SoftHebb), from the abstract: up to five hidden layers and a linear classifier reach
  99.4% on MNIST, 80.3% on CIFAR-10, 76.2% on STL-10 and 27.3% on ImageNet, "without any feedback, target, or
  error signals". The fall at ImageNet is the honest measure of how far pure local competition scales.
- Krotov & Hopfield 2019: global inhibition in the hidden layer; the winner learns by Hebb and a lower-ranked
  unit is pushed away **[M for which rank]**; early-layer features good enough that a supervised top layer
  reaches the level of end-to-end training on small sets.
- Illing et al. 2021 (CLAPP): a layer-local rule whose update "only depends on pre- and post-synaptic
  neuronal activity, predictive dendritic input and widely broadcasted modulation factors which are identical
  for large groups of neurons", with the *saccade* as the broadcast event: within a fixation a unit learns to
  predict what comes next, across a saccade it learns the opposite sign. It builds "deep hierarchical
  representations of images, speech and video". **(c)** as biology. For this learner the point is that its
  own eye movements are a free teaching signal for the layer's rule (the temporal term of RESEARCH_ARCH.md
  item 1, with the sign set by whether the eye moved).
- Liang et al. 2021: the mushroom-body motif (random sparse expansion, one inhibitory neuron, a local
  energy-based rule) learns word embeddings as sparse binary codes from raw text, comparable to standard
  methods at a fraction of the compute. Shows the motif is not specific to smell.
- Hua et al. 2026: local Oja-type competition plus "a sign-based signal that guides the direction" of each
  update narrows the gap to backprop on ImageNet. Abstract only; where the sign comes from is not in the
  abstract, and if it is the sign of a gradient the method is **BP** in disguise. Not usable until read.

## 2.4 Sparse distributed memory and modern Hopfield networks

Covered in RESEARCH_MEMORY.md section 3 and RESEARCH_RECALL.md section 7. Two additions.
- Krotov & Hopfield 2021: the very large capacity of dense associative memories does not need many-body
  synapses; it follows from an ordinary two-layer circuit, feature units and "hidden" memory units joined by
  two-body synapses, with a sharp competition among the memory units. Read from this side **[I]**, a
  winner-take-all layer with return connections to its inputs already has the shape of a dense associative
  memory; what decides its capacity is how sharp the competition is and whether the return weights mirror
  the forward ones.
- Wu & Maass 2025: the one-shot plasticity found in hippocampal CA1 (a plateau potential stamps in whatever
  was active within seconds; RESEARCH_STRUCTURE.md section 6) gives a content-addressable memory "without
  the need for high-resolution synaptic weights", with binary synapses, and reproduces the pulling-apart of
  similar memories. A model **(c)** on an established rule **(a)**. It agrees with the two-state synapses of
  1.7.
- Bricken & Pehlevan 2021 (attention in transformers approximates Kanerva's memory) and Bricken et al. 2023
  (a Kanerva-style layer that learns continually, every part of which "translated from biology is
  necessary") are in RESEARCH_MEMORY.md; the second is trained with backprop inside the layer (**BP**, **[M]**).

## 2.5 Cortical-column theories: hierarchical temporal memory and the "thousand brains"

- **Claim.** Every cortical column learns complete models of objects by binding what it senses to where the
  sensor is on the object, and columns vote (Hawkins et al. 2019, a proposal: "we propose that grid cells
  exist throughout the neocortex"). Earlier and more concrete: a neuron's many dendritic segments each
  recognise a pattern, and distal ones put the cell into a predictive state (Hawkins & Ahmad 2016;
  RESEARCH_STRUCTURE.md, spine-level rules).
- **Mechanism 1: the spatial pooler (Cui, Ahmad & Hawkins 2017), fully local.** Each unit has *potential*
  synapses onto a random subset of inputs; each potential synapse has a permanence in [0, 1] and counts as
  connected at or above 0.5. A unit's drive is the number of connected active inputs times its boost. The
  top 2% of units by drive are active (local or global inhibition). For an active unit, permanences of
  active inputs go up by 0.1 and of inactive inputs down by 0.02. Each unit keeps its own activity averaged
  over the last 1,000 inputs, ā, and its boost is exp(−β·(ā − the mean ā of its neighbours)) with β = 100:
  a unit that wins less than its neighbours becomes easier to excite, one that wins more becomes harder.
  Reported: fast adaptation when input statistics change, "efficient use of cells", noise robustness, and
  recovery after units or inputs are removed.
- **Mechanism 2: Monty (Clay, Leadholm & Hawkins 2024; Leadholm et al. 2025).** No gradients anywhere (s).
  A learning module stores points: a feature and a local surface orientation at a location in the object's
  own frame; movement is integrated to know the location; a new point is stored only if it differs enough
  from stored ones (s). Recognition accumulates evidence over movements; modules vote. The authors call the
  binding "the simplest possible form of Hebbian learning" (s). On 77 household objects, 98.6% recognition
  at learned rotations and 88.1% with noise and new rotations (s). It needs depth, surface normals and
  curvature from a simulated depth camera, and object identity and pose were given during learning (s).
- **Evidence.** As a theory of cortex **(c)**, from essentially one group. As algorithms **(b)**.
- **For a small system.** The spatial pooler is close to a specification for the competitive layer with its
  homeostasis and its structural plasticity already worked out, with numbers; it feeds shortlist items 1 and
  5. Monty cannot be taken as it is: this eye has no depth and no known pose. The idea that survives **[I]**
  is modest: bind what the fovea sees to *where the eye is relative to the last fixation on the same thing*,
  so that a thing is a set of features at gaze offsets. That needs gaze to stay on one object first, which
  is weak point (b).

---

# Part 3. Three weak points

## 3(a) From sound-sight association to producing simple words

RESEARCH_SPEAKING.md (stages, models, the synthesiser), RESEARCH_OWN_VOICE.md (corollary discharge) and
RESEARCH_SEQUENCES.md (order) hold the ground. Their finding: with local rules the literature stops at vowels
and "more syllables"; every model that reaches words uses a designed reward, a trained recogniser or a human
teaching sound by sound. I searched for local-rule or spiking models of 2024–2026 that go further and found
none. What the biology-plus-AI literature adds is about *where the teaching signal comes from*.

1. **The reward is computed inside, against the learner's own auditory memory. (a)**
   Gadagkar et al. 2016: dopamine neurons projecting to the song basal ganglia are suppressed after a
   syllable that was made to sound wrong and activated when an expected distortion does not come: "error
   signals can evaluate behaviors that are not learned for reward and are instead learned by matching
   performance outcomes to internal goals". Kasdin et al. 2025, in juveniles learning their song: dopamine
   "was activated after syllable renditions that were closer to the eventual adult version of the song,
   compared with recent renditions, and suppressed after renditions that were further away", it "predicted
   the future evolution of song", and it was explained by "the contrast between the quality of the current
   rendition and the recent history of renditions". Qi et al. 2025: dopamine tracks the learned quality of
   each rendition; acetylcholine from the premotor input raises dopamine during singing; both are needed for
   learning, "only dopamine tracks the learned quality".
   *What this changes [I].* RESEARCH_SPEAKING.md treats a reward as something a modeller designs. In the one
   vocal learner where it has been measured, the reward is the learner's own ear comparing what it just
   produced with what it remembers, relative to its recent average. For this learner the remembered sound
   exists already: the ear's units for heard words and syllables. "How strongly did my own sound drive a unit
   my ear learned from others, compared with my recent tries" is an internally computed scalar, not a designed
   one. Whether a child-sized vocal tract can drive an adult-trained ear unit at all is the speaker
   normalisation problem that RESEARCH_SPEAKING.md section 7 raises, and it remains.
2. **The rule is three-factor and uses injected variability. (b) as a model on (a) anatomy.**
   Fiete, Fee & Seung 2007: plasticity at the motor synapse depends on three signals, the premotor input, the
   fluctuating input from a separate "variability" pathway (LMAN) onto the same cell, and a reinforcement
   from "an internal critic that compares the bird's own song with a memorized template". In words: if this
   cell was pushed up by the noise at this moment and the result was better than usual, strengthen the
   premotor inputs that were active at this moment. It learns although "the reinforcement signal is delayed,
   temporally imprecise, and binarized". Fee & Goldberg 2011 place the pieces: a cortical circuit adds
   trial-to-trial variability, the basal ganglia bias that variability toward better outcomes, and the bias
   then teaches the motor pathway. Teşileanu, Ölveczky & Balasubramanian 2017 work out the second stage: the
   tutor circuit's corrective signal must match the student synapse's plasticity rule or learning is
   impaired.
3. **One actor per syllable, one shared reward. (b)**
   Toutounji et al. 2024: "the standard actor-critic model of birdsong learning fails to explain juvenile
   zebra finches' efficient learning of multiple syllables"; with "multiple independent actors that jointly
   maximize a common intrinsic reward", in which "each actor match[es] the target it is closest to", the
   birds' trajectories are reproduced; now and then an actor is excluded. For this learner: one motor
   program unit per syllable under competition, each credited by the heard target its output is nearest to.
4. **Learn from small errors, ignore large ones. (b)**
   Sober & Brainard 2012: shifting a singing finch's heard pitch a little is corrected fully and fast; a large
   shift is corrected slowly and incompletely; "the amount of compensation was proportional to the overlap
   between the baseline distribution of pitch production and the distribution experienced during the shift".
   For this learner: weight the reinforcement by how plausible the heard result is as its own output; this
   also keeps other voices and echoes from teaching the tract (RESEARCH_OWN_VOICE.md).
5. **Explore in the space of results, not of muscles. (b) in robotics.**
   Rolf, Steil & Gienger 2010 ("goal babbling"; record only, mechanism **[M]**): pick a target outcome, try to
   reach it with the current inverse map plus noise, and learn the inverse map from what happened, weighting
   tries that moved toward the target. It sidesteps the many-gestures-one-sound problem that random motor
   babbling cannot. Moulin-Frier, Nguyen & Oudeyer 2014 and Philippsen 2021 (in RESEARCH_SPEAKING.md) are the
   speech versions.
6. **A model that already does part of it with local rules.** Warlaumont & Finnegan 2016 (in
   RESEARCH_SPEAKING.md): 1,000 spiking neurons, dopamine-modulated spike-timing plasticity, reward when a
   sound is more salient than recent ones; the rate of canonical syllables rises against a yoked control.
   It shows the three-factor rule moves a real vocal tract model toward syllables; its reward is salience,
   not a target.

**What a small system can take [I].** Items 1–4 assemble into one local scheme: motor units for syllables in
competition; noise injected into the active unit's output; an eligibility trace of (input × noise); a scalar
from the learner's own ear, the response of its best-matching learned sound unit minus that unit's recent
average for self-produced sound; the product gated on "I am vocalising". Every part is a measured thing in
the songbird. **What it cannot take:** the labs' route (1.8), and any promise that this reaches an
intelligible word; no published local-rule system has.

## 3(b) Eye movements that land on objects and faces without a hand-made detector

RESEARCH_GAZE.md covers the priority map, reward and words; RESEARCH_VISION_VIDEO.md covers newborn
preferences, pursuit and the face question (its mechanism 9: not yet buildable). Added here: objecthood.

1. **Gaze is drawn to objects, and to their centres. (a)/(b)**
   Einhäuser, Spain & Perona 2008: objects that viewers later name "predict fixations in individual images
   better than early saliency, irrespective of task". Nuthmann & Henderson 2010: fixations cluster "close to
   the center of objects"; the blobs of a saliency map show this only where they overlap real objects.
   Infants: at 3 months fixations are "best predicted by low-level image salience", and between 3 and 9
   months they move onto faces (Frank, Vul & Johnson 2009). White et al. 2017: a feature-blind salience map
   appears in the superior colliculus before it appears in V1, consistent with the colliculus pooling V1.
2. **Cortex marks which side of an edge is the object. (a) for the cells, (c) for the circuit.**
   Zhou, Friedman & von der Heydt 2000: more than half of neurons in V2 and V4, and 18% in upper V1, respond
   differently to the same edge depending on which side the figure is; the difference appears within 25 ms
   of the response and hardly depends on figure size. Craft et al. 2007 explain this with "grouping" cells
   that collect the edge cells around a contour and feed back to them, and that give attention a handle on a
   whole figure.
3. **A fixation model built from that, with no object classes (Russell et al. 2014). (b)**
   *Mechanism (s).* Oriented edge units at several scales; for each, a pair of border-ownership units, one per
   side, each helped by centre-surround activity on its own side and suppressed by it on the other; grouping
   units with large ring-shaped receptive fields that pool the border-ownership units pointing inward; the
   grouping units respond at the centres of roughly closed, convex blobs; salience is their normalised
   activity summed over intensity, colour and orientation channels. Purely feedforward. *Result (s).* It
   predicts human fixations better than the classic feature-salience model on 100 images (normalised ROC area
   0.92 against 0.87). *Limit.* Every parameter is set by hand; nothing is learned. I found no model that
   learns these ring-shaped fields by a local rule.
4. **Infants get objects from motion first, and motion can teach the static cues. (a) for the order, (c) for
   the models.**
   Kellman & Spelke 1983 (record only; **[M]**: four-month-olds see a rod moving behind an occluder as one
   object, and do not when it is still). Dorfman, Harari & Ullman 2013: a model that starts with "only two
   basic capacities known to exist at an early age: the grouping of image regions by common motion and the
   detection of motion discontinuities" and then "learns significant aspects of object segregation in static
   images in an entirely unsupervised manner by observing videos of objects in motion" (abstract and first
   pages read; method and numbers not). Ullman, Harari & Dorfman 2012: an innate detector of "mover" events,
   a moving region that enters a quiet image cell and leaves it changed, finds hands: 65% of mover regions
   contain a hand against under 2% for regions picked by salience or generic motion (s); the appearance of
   hands, and then the direction of gaze (people look at what they are about to touch), are learned from
   those events with no labels. The event test is simple (s): a 30 × 30 pixel cell is still for 2 s, motion
   comes in and goes out within 1 s, the cell is still again and looks different. Its learning stages use
   standard classifiers and an existing face detector, not local rules.
5. **Eye movements and the code can train each other (active efficient coding). (c)**
   Eckmann et al. 2020; Lelais et al. 2019: a sparse coder learns the retinal input while reinforcement
   learners choose vergence, accommodation and pursuit movements whose reward is how well the coder encodes
   the result. Accurate fixation and tracking of a moving object self-calibrate, with no external teacher.
   The loop is self-reinforcing: "an efficiently encoded stimulus is preferred over other stimuli", so the
   eye sees more of it and the code adapts further. The same loop reproduces amblyopia when one eye is
   blurred.
6. **Flagged.** A learnable retinal lattice trained for search grows a fovea (Cheung, Weiss & Olshausen 2017),
   and a recurrent network learns where to look by reinforcement (Mnih et al. 2014): both **BP**. Motion
   boundaries from optical flow used as free object masks for contrastive training (Liang et al. 2025):
   **BP, SCALE**, but the premise is item 4.

**What a small system can take [I].**
- *A motion-defined figure as the first "object".* A region whose change moves together against a still
  surround is one thing; put the peak of the priority map at its centre, not at its leading edge. This uses
  only the change-reporting front end the eye already has (RESEARCH_VISION_VIDEO.md mechanism 1) and one
  pooling stage.
- *Let motion teach stillness.* While a motion-defined figure is present, units that see its static features
  (edges at its border, with the figure on a known side) are associated by Hebb with a "figure here" signal.
  Later, stills that drive the same units raise priority without motion. This is item 4 done with local
  rules; nobody has published it in that form.
- *Mover events as a second teacher* for hands and for where people look, when the video contains people
  handling things.
- *A hand-wired ring-pooling stage* (item 3) is a defensible reflex if learning it fails: it is generic
  ("closed blob"), not a detector of any class, and it is modelled on recorded cells.
- *Pursuit and re-centring rewarded by how well the layer encodes the foveal patch* (item 5), with
  habituation so that the loop does not lock onto one well-coded thing.
- *Faces.* Nothing in this literature gives a learned face preference from local rules. What this learner has
  that the vision-only models lack is an ear: a region whose motion coincides in time with sound is a
  candidate "speaker" for the eye-ear link to pick out. That is a proposal with no reference behind it here.
**Cannot take:** the learned-attention and object-discovery networks of item 6.

## 3(c) Keeping a layer of units usable for life

RESEARCH_STRUCTURE.md already covers: synaptic scaling and the need for fast normalisation (its section 4,
last paragraph), adult neurogenesis and its models (1.5, section 4), recruitment on mismatch in adaptive
resonance and grow-when-required (section 4), novelty signals and neuromodulator gating (section 5), and
candidates 4, 5, 9 and 10. Added here: what regulates the *unit* (not the synapse), and what deep learning
found when it tried to learn for life.

1. **Firing-rate homeostasis is real, per cell, slow, and happens in waking. (a)/(b)**
   Hengen et al. 2013: in freely behaving rats with one eye closed, V1 firing rates fell over two days "but
   then rebounded to baseline over the next 2–3 days despite continued" deprivation. Hengen et al. 2016:
   each neuron returns "to a precise, cell-autonomous set point during periods of active wake", and "this
   resetting of neuronal firing was suppressed during sleep". Turrigiano 2008: one mechanism is scaling of
   all of a neuron's excitatory synapses up or down together.
2. **Excitability itself is plastic. (a)**
   Desai, Rutherford & Turrigiano 1999: two days without activity made cultured cortical neurons more
   responsive to injected current by changing voltage-dependent conductances. Titley, Brunel & Hansel 2017
   (review): synaptic plasticity sets the map of connections, intrinsic plasticity "amplifies neuronal
   responsiveness and acutely drives" a cell's entry into an ensemble.
3. **Slow homeostasis alone cannot hold Hebbian learning; something fast must. (a) as theory.**
   Zenke, Gerstner & Ganguli 2017: "the slow evolution of homeostatic plasticity, as observed in experiments,
   is insufficient to prevent instabilities originating from Hebbian plasticity"; a rapid compensatory
   process is needed beside it.
4. **Models that put the three together, and what breaks without each.**
   - *Triesch 2007.* A unit adapts its gain and threshold so that its output distribution approaches a
     sparse (exponential) one with a set mean; with Hebbian learning on its synapses the unit finds
     heavy-tailed directions in its input, and the rule "may be an alternative explanation for the sliding
     threshold" of BCM. (Abstract read; the update equations, from Triesch 2005, are **[M]**.) Savin, Joshi &
     Triesch 2010: spike-timing plasticity plus synaptic scaling plus this rule make a spiking neuron learn
     an independent component; adaptive lateral inhibition makes different neurons learn different ones.
   - *Lazar, Pipa & Triesch 2009 (SORN).* A recurrent layer of threshold units with three local rules:
     spike-timing plasticity; synaptic normalisation at every step (each unit's incoming excitatory weights
     divided by their sum); and a threshold rule Tᵢ ← Tᵢ + η·(xᵢ − H) with η = 0.001 and a target rate
     H (0.1 in the ablation runs). Without the threshold rule "a number of neurons remain permanently silent, while others develop
     an unnaturally high activity"; without normalisation the units synchronise (mean pairwise correlation
     above 0.8 within 50,000 steps against 0.025 with it). They track "spike source entropy", how evenly the
     units share the firing, which reaches its maximum only with all three rules.
   - *Cui, Ahmad & Hawkins 2017.* Boosting relative to neighbours (2.5 above): the same end, with the target
     set by the local average instead of a fixed number.
5. **Deep learning's version: loss of plasticity, and unit recycling. (a) empirically in artificial
   networks.**
   Dohare et al. 2024: standard networks trained continually "gradually lose plasticity ... until they learn
   no better than a shallow network"; the signs include a rising share of dead units and falling effective rank
   (growing weights too, **[M]**). "Plasticity is maintained indefinitely only by algorithms that continually inject
   diversity", and "sustained deep learning requires a random, non-gradient component". Their algorithm: each
   unit has a utility, a running average (decay 0.99) of |its activity| × the summed size of its outgoing
   weights; at every step a very small fraction of *mature* units with the lowest utility (for example 10⁻⁵
   per step, about one unit in 200 steps for a layer of 512) is re-initialised, its outgoing weights set to
   zero so that nothing learned is disturbed, and it is protected from being re-initialised again until it
   has had a set number of updates. Sokar et al. 2023 find the same in reinforcement learning ("an increasing
   number of inactive neurons") and recycle them. Lyle et al. 2023 caution that plasticity is also lost "in
   the absence of saturated units", through the shape of the loss surface, so dead units are a part of the
   problem, not all of it.
   *The recycling step uses no gradient.* Utility is local to the unit and its outgoing links; the choice of
   "lowest" needs a comparison across the layer, which inhibition can make. The biological relatives are the
   standing supply of young, excitable, highly plastic neurons in the dentate gyrus whose survival depends on
   use (RESEARCH_STRUCTURE.md 1.5 and candidate 9), and the re-seeding of dead dictionary units in 1.1.
6. **Gating by novelty and adding on mismatch.** See RESEARCH_STRUCTURE.md section 5 and candidates 4 and 10.
   One addition **[I]**: the spread of a small set of optimistic and pessimistic value units (1.6) is an
   internally computed measure of uncertainty that could serve as the gate.

**What a small system can take.** Three regulators on three clocks **[I]**: (i) every step, normalise each
unit's incoming weights (fast, the stabiliser theory demands); (ii) over hundreds to thousands of inputs,
move each unit's threshold toward a target rate, or toward its neighbours' average (intrinsic plasticity);
(iii) over much longer, recycle units whose utility stays lowest, onto inputs that are currently badly
matched, with a protected youth of high excitability and high plasticity. And measure the layer the way
these papers do: share of units that never win, evenness of winning (entropy), and whether a late change in
the input is still learned as fast as an early one. **Cannot take:** nothing here needs backprop; the
continual-backprop paper's *weights* are trained by gradients, but the part worth taking is its non-gradient
step.

---

# Part 4. What needs backprop or scale, in one place

| item | needs | what is still usable |
|---|---|---|
| Sparse autoencoders, transcoders, attribution graphs (1.1, 1.2) | BP, very large data | top-k over an overcomplete layer; dead-unit re-seeding; lesion tests |
| RigL, Top-KAST, deep rewiring, Cannistraci-Hebb training (1.5) | BP for weights; RigL also for growth | fixed link budget with turnover; random or topology-based growth |
| Grid cells from path integration; Tolman-Eichenbaum machine; meta-RL prefrontal model (1.6) | BP through time | the split "structure code + fast Hebbian binding" only |
| Connectome-constrained fly vision (1.7) | BP through time for the parameters | wire the front end by hand from known circuits |
| Speech-brain alignment, textless speech generation, video prediction, object-based physics (1.8) | BP, SCALE | the unit-inventory decomposition; "objects first" |
| Feedback alignment, target propagation, equilibrium propagation, dendritic error models, predictive coding (2.1, 1.4) | a supervised error or target at the top; phases or a second pathway | three-factor rule; a plasticity-gating second compartment; one-stage inverse model |
| Hebbian learning with a global sign (2.3) | unknown; possibly a gradient sign | nothing until read |
| Monty (2.5) | depth sensing, known pose, labels during learning (no BP) | features bound to gaze offsets, later |
| Learned foveation and attention networks; motion-mask contrastive training (3b) | BP | motion as the teacher of objecthood |
| Rule search by evolution (1.8) | an outer loop over many lifetimes | nothing in real time |
| *No backprop needed:* distributional value units; the predictive-map rule; similarity matching; SAILnet; spatial pooler; SORN; one-shot plateau rule with binary synapses; song reinforcement rule; proto-object ring pooling (fixed); motion-defined figures; unit recycling by utility | | all of it |

---

# What was looked for and not found, and what is not verified

- No model of 2024–2026 that goes from a heard word to an intelligible spoken word with local rules (one web
  search returned only the models already in RESEARCH_SPEAKING.md).
- No model that *learns* border-ownership or grouping cells by a local rule; Dorfman et al. 2013 is the
  nearest and its method was not read.
- No paper comparing dynamic-sparse-training schedules with measured synaptic turnover; the comparison in 1.5
  is the surveyor's.
- No independent replication of the 1%-connectivity claims of Cannistraci-Hebb training.
- No replication or critique of the distributional dopamine result was searched for.
- No learning rule inferred from a connectome; the papers opened report wiring statistics.
- Numbers marked (s) came through an automated page summary: the percentages of single and multiple synapses
  in H01; RigL's schedule and accuracies; the cell counts and task details of Dabney 2020; the mover-event
  definition and the 65% figure of Ullman 2012; the mechanism and scores of Russell 2014; Monty's storage,
  sensors and accuracies; the 30 million features and the "quarter of the prompts" of Lindsey 2025; the
  claims of Zhang 2024.
- From memory, not re-read: the removal fraction of SET; the update equations of SAILnet, of Triesch's
  intrinsic plasticity and of similarity matching; which unit is pushed away in Krotov & Hopfield 2019; the
  inner details of forward-forward; the link-prediction score of Cannistraci-Hebb training; the mechanism of
  goal babbling; the finding of Kellman & Spelke 1983; that "Scaling Monosemanticity" first appeared on the
  lab's site in 2024; all laboratory affiliations not shown on an opened page.
- Read only in part: Bricken et al. 2023 (searched passages of a long page); Lindsey et al. 2025 (first half
  of the page, by summary); Leadholm et al. 2025 (first half, by summary; the comparison with a vision
  transformer and the stated limitations were in the unread half).

---

# References

Status after each entry: **abstract**, **passages**, **page by summary**, **record only**, or **not opened**
(see "How the sources were opened"). What was checked is named where it matters.

### Labs: sparse features, circuits, forward-forward, sparse training
- Elhage N, Hume T, Olsson C, et al. (2022). Toy models of superposition. arXiv:2209.10652. **abstract**.
- Bricken T, Templeton A, Batson J, Chen B, Jermyn A, et al. (2023). Towards monosemanticity: decomposing
  language models with dictionary learning. Transformer Circuits Thread.
  https://transformer-circuits.pub/2023/monosemantic-features/index.html. **passages** (page text downloaded;
  read: set-up, loss, dictionary sizes, neuron resampling, feature splitting, the sentence on amortised
  sparse coding).
- Templeton A, Conerly T, Marcus J, Lindsey J, Bricken T, et al. Scaling monosemanticity: extracting
  interpretable features from Claude 3 Sonnet. arXiv:2605.29358 (posted 2026-05-28). **abstract** (34 million
  features; the authors' statement of limits).
- Cunningham H, Ewart A, Riggs L, Huben R, Sharkey L (2023). Sparse autoencoders find highly interpretable
  features in language models. arXiv:2309.08600. **abstract**.
- Gao L, Dupré la Tour T, Tillman H, Goh G, Troll R, Radford A, Sutskever I, Leike J, Wu J (2024). Scaling and
  evaluating sparse autoencoders. arXiv:2406.04093. **abstract** (k-sparse; few dead latents; 16 million
  latents).
- Lindsey J, Gurnee W, Ameisen E, Chen B, Pearce A, Batson J, et al. (2025). On the biology of a large
  language model. Transformer Circuits Thread.
  https://transformer-circuits.pub/2025/attribution-graphs/biology.html. **page by summary** (first half).
- Hinton G (2022). The forward-forward algorithm: some preliminary investigations. arXiv:2212.13345.
  **abstract**.
- Mocanu DC, Mocanu E, Stone P, Nguyen PH, Gibescu M, Liotta A (2018). Scalable training of artificial neural
  networks with adaptive sparse connectivity inspired by network science. *Nat Commun* 9:2383.
  doi:10.1038/s41467-018-04316-3. **abstract**.
- Evci U, Gale T, Menick J, Castro PS, Elsen E (2020). Rigging the lottery: making all tickets winners. *ICML*
  (PMLR 119), 471–481. arXiv:1911.11134. **abstract**; schedule and table **page by summary**.
- Jayakumar SM, Pascanu R, Rae JW, Osindero S, Elsen E (2020). Top-KAST: top-K always sparse training.
  *NeurIPS* 33. arXiv:2106.03517. **abstract**.
- Bellec G, Kappel D, Maass W, Legenstein R (2018). Deep rewiring: training very sparse deep networks. *ICLR*.
  arXiv:1711.05136. **abstract**.
- Zhang Y, Zhao J, Wu W, Muscoloni A, Cannistraci CV (2024). Epitopological learning and Cannistraci-Hebb
  network shape intelligence brain-inspired theory for ultra-sparse advantage in deep learning. *ICLR* 2024
  (poster). https://iclr.cc/virtual/2024/poster/18058. **page by summary** (the conference page; the paper was
  not read).
- Zhang Y, Cerretti D, Zhao J, Wu W, Liao Z, Michieli U, Cannistraci CV (2025). Brain network science
  modelling of sparse neural networks enables Transformers and LLMs to perform as fully connected.
  arXiv:2501.19107. **abstract**.

### Labs and neuroscience: dopamine, hippocampus, grid cells
- Dabney W, Kurth-Nelson Z, Uchida N, Starkweather CK, Hassabis D, Munos R, Botvinick M (2020). A
  distributional code for value in dopamine-based reinforcement learning. *Nature* 577:671–675.
  doi:10.1038/s41586-019-1924-6. **abstract**; mechanism and counts **page by summary** (PMC7476215).
- Stachenfeld KL, Botvinick MM, Gershman SJ (2017). The hippocampus as a predictive map. *Nat Neurosci*
  20:1643–1653. doi:10.1038/nn.4650. **abstract**.
- Fang C, Aronov D, Abbott LF, Mackevicius EL (2023). Neural learning rules for generating flexible
  predictions and computing the successor representation. *eLife* 12:e80680. doi:10.7554/eLife.80680.
  **passages** (the rule, equation 4, and its two terms).
- George TM, de Cothi W, Stachenfeld KL, Barry C (2023). Rapid learning of predictive maps with STDP and theta
  phase precession. *eLife* 12:e80663. doi:10.7554/eLife.80663. **abstract**.
- Bono J, Zannone S, Pedrosa V, Clopath C (2023). Learning predictive cognitive maps with spiking neurons
  during behavior and replays. *eLife* 12:e80671. doi:10.7554/eLife.80671. **abstract**.
- Whittington JCR, Muller TH, Mark S, Chen G, Barry C, Burgess N, Behrens TEJ (2020). The Tolman-Eichenbaum
  machine: unifying space and relational memory through generalization in the hippocampal formation. *Cell*
  183:1249–1263. doi:10.1016/j.cell.2020.10.024. **abstract** (that the structural part is trained by
  backprop through time is **[M]**).
- Whittington JCR, Warren J, Behrens TEJ (2022). Relating transformers to models and neural representations
  of the hippocampal formation. *ICLR*. arXiv:2112.04035. **abstract**.
- Banino A, Barry C, Uria B, et al. (2018). Vector-based navigation using grid-like representations in
  artificial agents. *Nature* 557:429–433. doi:10.1038/s41586-018-0102-6. **abstract**.
- Schaeffer R, Khona M, Fiete IR (2022). No free lunch from deep learning in neuroscience: a case study
  through models of the entorhinal-hippocampal circuit. bioRxiv doi:10.1101/2022.08.07.503109 (NeurIPS 2022
  **[M]**). **abstract** (first part).
- Kumaran D, Hassabis D, McClelland JL (2016). What learning systems do intelligent agents need?
  Complementary learning systems theory updated. *Trends Cogn Sci* 20:512–534.
  doi:10.1016/j.tics.2016.05.004. **abstract**.
- Mattar MG, Daw ND (2018). Prioritized memory access explains planning and hippocampal replay. *Nat Neurosci*
  21:1609–1617. doi:10.1038/s41593-018-0232-z. **abstract**.
- Wang JX, Kurth-Nelson Z, Kumaran D, Tirumala D, Soyer H, Leibo JZ, Hassabis D, Botvinick M (2018).
  Prefrontal cortex as a meta-reinforcement learning system. *Nat Neurosci* 21:860–868.
  doi:10.1038/s41593-018-0147-8. **abstract**.
- Hassabis D, Kumaran D, Summerfield C, Botvinick M (2017). Neuroscience-inspired artificial intelligence.
  *Neuron* 95:245–258. doi:10.1016/j.neuron.2017.06.011. **abstract** (not used for any claim above; the
  labs' own statement of the programme).

### Connectomes and models built on them
- Shapson-Coe A, Januszewski M, Berger DR, et al. (2024). A petavoxel fragment of human cerebral cortex
  reconstructed at nanoscale resolution. *Science* 384:eadk4858. doi:10.1126/science.adk4858. **abstract**;
  the percentages by synapse count and the chance comparison **page by summary** (PMC11718559).
- MICrONS Consortium (2025). Functional connectomics spanning multiple areas of mouse visual cortex. *Nature*
  640:435–447. doi:10.1038/s41586-025-08790-w. **abstract**.
- Ding Z, Fahey PG, Papadopoulos S, et al. (2025). Functional connectomics reveals general wiring rule in
  mouse visual cortex. *Nature* 640:459–469. doi:10.1038/s41586-025-08840-3. **abstract** and **passages**
  (controls; synapse size).
- Schneider-Mizell CM, Bodor AL, Brittain D, et al. (2025). Inhibitory specificity from a connectomic census
  of mouse visual cortex. *Nature* 640:448–458. doi:10.1038/s41586-024-07780-8. **abstract**.
- Dorkenwald S, Turner NL, Macrina T, et al. (2022). Binary and analog variation of synapses between cortical
  pyramidal neurons. *eLife* 11:e76120. doi:10.7554/eLife.76120. **abstract** and **passages** (334 cells;
  dual connections).
- Bartol TM, Bromer C, Kinney J, Chirillo MA, Bourne JN, Harris KM, Sejnowski TJ (2015). Nanoconnectomic upper
  bound on the variability of synaptic plasticity. *eLife* 4:e10778. doi:10.7554/eLife.10778. **abstract**.
- Motta A, Berning M, Boergens KM, Staffler B, Beining M, Loomba S, Hennig P, Wissler H, Helmstaedter M
  (2019). Dense connectomic reconstruction in layer 4 of the somatosensory cortex. *Science* 366:eaay3134.
  doi:10.1126/science.aay3134. **abstract**.
- Loomba S, Straehle J, Gangadharan V, et al. (2022). Connectomic comparison of mouse and human cortex.
  *Science* 377:eabo0924. doi:10.1126/science.abo0924. **abstract**.
- Lappalainen JK, Tschopp FD, Prakhya S, McGill M, Nern A, Shinomiya K, Takemura S, Gruntman E, Macke JH,
  Turaga SC (2024). Connectome-constrained networks predict neural activity across the fly visual system.
  *Nature* 634:1132–1140. doi:10.1038/s41586-024-07939-3. **abstract** and **passages** (trained end to end by
  backpropagation through time on optic flow).
- Shiu PK, Sterne GR, Spiller N, et al. (2024). A Drosophila computational brain model reveals sensorimotor
  processing. *Nature* 634:210–219. doi:10.1038/s41586-024-07763-9. **abstract**.
- Dorkenwald S, Matsliah A, Sterling AR, et al. (2024). Neuronal wiring diagram of an adult brain. *Nature*
  634:124–138. doi:10.1038/s41586-024-07558-y. **record only** (covered in RESEARCH_STRUCTURE.md).
- Scheffer LK, Xu CS, Januszewski M, et al. (2020). A connectome and analysis of the adult Drosophila central
  brain. *eLife* 9:e57443. doi:10.7554/eLife.57443. **abstract** (not used for a claim above).

### Other lab work
- Millet J, Caucheteux C, Orhan P, Boubenec Y, Gramfort A, Dunbar E, Pallier C, King J-R (2022). Toward a
  realistic model of speech processing in the brain with self-supervised learning. *NeurIPS*.
  arXiv:2206.01685. **abstract**.
- Caucheteux C, Gramfort A, King J-R (2023). Evidence of a predictive coding hierarchy in the human brain
  listening to speech. *Nat Hum Behav* 7:430–441. doi:10.1038/s41562-022-01516-2. **abstract**.
- Lakhotia K, Kharitonov E, Hsu W-N, Adi Y, Polyak A, Bolte B, Nguyen T-A, Copet J, Baevski A, Mohamed A,
  Dupoux E (2021). Generative spoken language modeling from raw audio. arXiv:2102.01192 (*TACL* **[M]**).
  **abstract**.
- Garrido Q, Ballas N, Assran M, Bardes A, Najman L, Rabbat M, Dupoux E, LeCun Y (2025). Intuitive physics
  understanding emerges from self-supervised pretraining on natural videos. arXiv:2502.11831. **abstract**.
- Piloto LS, Weinstein A, Battaglia P, Botvinick M (2022). Intuitive physics learning in a deep-learning model
  inspired by developmental psychology. *Nat Hum Behav* 6:1257–1267. doi:10.1038/s41562-022-01394-8.
  **abstract**.
- Najarro E, Risi S (2020). Meta-learning through Hebbian plasticity in random networks. *NeurIPS*.
  arXiv:2007.02686. **abstract**.

### Sparse coding with local rules; predictive coding
- Olshausen BA, Field DJ (1996). Emergence of simple-cell receptive field properties by learning a sparse code
  for natural images. *Nature* 381:607–609. doi:10.1038/381607a0. **abstract** (first part).
- Rozell CJ, Johnson DH, Baraniuk RG, Olshausen BA (2008). Sparse coding via thresholding and local
  competition in neural circuits. *Neural Comput* 20:2526–2563. doi:10.1162/neco.2008.03-07-486.
  **abstract**.
- Zylberberg J, Murphy JT, DeWeese MR (2011). A sparse coding model with synaptically local plasticity and
  spiking neurons can account for the diverse shapes of V1 simple cell receptive fields. *PLoS Comput Biol*
  7:e1002250. doi:10.1371/journal.pcbi.1002250. **abstract** and **passages** (architecture; inhibition
  against receptive-field overlap; the equations did not survive the text layer).
- Rao RPN, Ballard DH (1999). Predictive coding in the visual cortex. *Nat Neurosci* 2:79–87.
  doi:10.1038/4580. **abstract**.
- Whittington JCR, Bogacz R (2017). An approximation of the error backpropagation algorithm in a predictive
  coding network with local Hebbian synaptic plasticity. *Neural Comput* 29:1229–1262.
  doi:10.1162/NECO_a_00949. **abstract** (first part).
- Millidge B, Seth A, Buckley CL (2021). Predictive coding: a theoretical and experimental review.
  arXiv:2107.12979. **abstract**.
- Song Y, Millidge B, Salvatori T, Lukasiewicz T, Xu Z, Bogacz R (2024). Inferring neural activity before
  plasticity as a foundation for learning beyond backpropagation. *Nat Neurosci* 27:348–358.
  doi:10.1038/s41593-023-01514-1. **abstract** (first part).
- Pinchetti L, Qi C, Lokshyn O, et al. (2024). Benchmarking predictive coding networks – made simple.
  arXiv:2407.01163. **abstract**.

### Bio-plausible credit assignment
- Lillicrap TP, Cownden D, Tweed DB, Akerman CJ (2016). Random synaptic feedback weights support error
  backpropagation for deep learning. *Nat Commun* 7:13276. doi:10.1038/ncomms13276. **abstract** (first
  part).
- Nøkland A (2016). Direct feedback alignment provides learning in deep neural networks. *NeurIPS*.
  arXiv:1609.01596. **abstract**.
- Bartunov S, Santoro A, Richards BA, Marris L, Hinton GE, Lillicrap T (2018). Assessing the scalability of
  biologically-motivated deep learning algorithms and architectures. *NeurIPS*. arXiv:1807.04587.
  **abstract**.
- Launay J, Poli I, Boniface F, Krzakala F (2020). Direct feedback alignment scales to modern deep learning
  tasks and architectures. *NeurIPS* 33:9346–9360. arXiv:2006.12878. **abstract**.
- Lillicrap TP, Santoro A, Marris L, Akerman CJ, Hinton G (2020). Backpropagation and the brain. *Nat Rev
  Neurosci* 21:335–346. doi:10.1038/s41583-020-0277-3. **abstract**.
- Lee D-H, Zhang S, Fischer A, Bengio Y (2015). Difference target propagation. *ECML/PKDD*. arXiv:1412.7525.
  **abstract**.
- Meulemans A, Carzaniga FS, Suykens JAK, Sacramento J, Grewe BF (2020). A theoretical framework for target
  propagation. *NeurIPS* **[M for venue]**. arXiv:2006.14331. **abstract**.
- Ernoult M, Normandin F, Moudgil A, Spinney S, Belilovsky E, Rish I, Richards B, Bengio Y (2022). Towards
  scaling difference target propagation by learning backprop targets. *ICML* **[M for venue]**.
  arXiv:2201.13415. **abstract**.
- Scellier B, Bengio Y (2017). Equilibrium propagation: bridging the gap between energy-based models and
  backpropagation. *Front Comput Neurosci* **[M for venue]**. arXiv:1602.05179. **abstract**.
- Laborieux A, Ernoult M, Scellier B, Bengio Y, Grollier J, Querlioz D (2021). Scaling equilibrium propagation
  to deep ConvNets by drastically reducing its gradient estimator bias. *Front Neurosci* **[M for venue]**.
  arXiv:2006.03824. **abstract**.
- Laborieux A, Zenke F (2022). Holomorphic equilibrium propagation computes exact gradients through finite
  size oscillations. *NeurIPS* **[M for venue]**. arXiv:2209.00530. **abstract**.
- Guerguiev J, Lillicrap TP, Richards BA (2017). Towards deep learning with segregated dendrites. *eLife*
  6:e22901. doi:10.7554/eLife.22901. **abstract** (first part).
- Sacramento J, Costa RP, Bengio Y, Senn W (2018). Dendritic cortical microcircuits approximate the
  backpropagation algorithm. *NeurIPS*. arXiv:1810.11393. **abstract**.
- Payeur A, Guerguiev J, Zenke F, Richards BA, Naud R (2021). Burst-dependent synaptic plasticity can
  coordinate learning in hierarchical circuits. *Nat Neurosci* 24:1010–1019.
  doi:10.1038/s41593-021-00857-x. **abstract**.
- Richards BA, Lillicrap TP (2019). Dendritic solutions to the credit assignment problem. *Curr Opin
  Neurobiol* 54:28–36. doi:10.1016/j.conb.2018.08.003. **abstract**.
- Frémaux N, Gerstner W (2016). Neuromodulated spike-timing-dependent plasticity, and theory of three-factor
  learning rules. *Front Neural Circuits* 9:85. doi:10.3389/fncir.2015.00085. **abstract**.
- Gerstner W, Lehmann M, Liakoni V, Corneil D, Brea J (2018). Eligibility traces and plasticity on behavioral
  time scales: experimental support of neoHebbian three-factor learning rules. *Front Neural Circuits*
  **[M for venue]**. arXiv:1801.05219. **abstract**.
- Bellec G, Scherr F, Subramoney A, Hajek E, Salaj D, Legenstein R, Maass W (2020). A solution to the learning
  dilemma for recurrent networks of spiking neurons. *Nat Commun* 11:3625.
  doi:10.1038/s41467-020-17236-y. **abstract** (first part).

### Unsupervised local learning, memory, columns
- Pehlevan C, Chklovskii DB (2019). Neuroscience-inspired online unsupervised learning algorithms. *IEEE
  Signal Process Mag*. arXiv:1908.01867. **abstract**.
- Pehlevan C, Sengupta AM, Chklovskii DB (2018). Why do similarity matching objectives lead to
  Hebbian/anti-Hebbian networks? *Neural Comput*. arXiv:1703.07914. **abstract**.
- Obeid D, Ramambason H, Pehlevan C (2019). Structured and deep similarity matching via structured and deep
  Hebbian networks. *NeurIPS*. arXiv:1910.04958. **abstract**.
- Krotov D, Hopfield JJ (2019). Unsupervised learning by competing hidden units. *PNAS* 116:7723–7731.
  arXiv:1806.10181. **abstract**.
- Journé A, Garcia Rodriguez H, Guo Q, Moraitis T (2023). Hebbian deep learning without feedback. *ICLR*.
  arXiv:2209.11883. **abstract**.
- Illing B, Ventura J, Bellec G, Gerstner W (2021). Local plasticity rules can learn deep representations
  using self-supervised contrastive predictions. *NeurIPS* **[M for venue]**. arXiv:2010.08262.
  **abstract**.
- Liang Y, Ryali CK, Hoover B, Grinberg L, Navlakha S, Zaki MJ, Krotov D (2021). Can a fruit fly learn word
  embeddings? *ICLR*. arXiv:2101.06887. **abstract**.
- Hua W, Zhao K, Leng L, Cheng R, Ma Y, Guo Q (2026). Hebbian learning with global direction. *ICASSP* 2026.
  arXiv:2601.21367. **abstract**.
- Krotov D, Hopfield JJ (2016). Dense associative memory for pattern recognition. *NeurIPS* 29:1172–1180.
  arXiv:1606.01164. **abstract**.
- Krotov D, Hopfield JJ (2021). Large associative memory problem in neurobiology and machine learning. *ICLR*.
  arXiv:2008.06996. **abstract**.
- Ramsauer H, Schäfl B, Lehner J, et al. (2020). Hopfield networks is all you need. arXiv:2008.02217.
  **abstract**.
- Wu Y, Maass W (2025). A simple model for behavioral time scale synaptic plasticity (BTSP) provides content
  addressable memory with binary synapses and one-shot learning. *Nat Commun* 16:342.
  doi:10.1038/s41467-024-55563-6. **abstract**.
- Bricken T, Pehlevan C (2021). Attention approximates sparse distributed memory. *NeurIPS*. arXiv:2111.05498.
  **abstract**.
- Bricken T, Davies X, Singh D, Krotov D, Kreiman G (2023). Sparse distributed memory is a continual learner.
  *ICLR*. arXiv:2303.11934. **abstract**.
- Kanerva P (1988). *Sparse distributed memory*. MIT Press. **not opened** (book; cited through the two
  entries above).
- Hawkins J, Lewis M, Klukas M, Purdy S, Ahmad S (2019). A framework for intelligence and cortical function
  based on grid cells in the neocortex. *Front Neural Circuits* 12:121. doi:10.3389/fncir.2018.00121.
  **abstract**.
- Hawkins J, Ahmad S (2016). Why neurons have thousands of synapses, a theory of sequence memory in neocortex.
  *Front Neural Circuits* 10:23. doi:10.3389/fncir.2016.00023. **abstract**.
- Cui Y, Ahmad S, Hawkins J (2017). The HTM spatial pooler—a neocortical algorithm for online sparse
  distributed coding. *Front Comput Neurosci* 11:111. doi:10.3389/fncom.2017.00111. **abstract** and
  **passages** (activation rule, permanence rule, boost equations 8–10, parameter table).
- Clay V, Leadholm N, Hawkins J (2024). The Thousand Brains Project: a new paradigm for sensorimotor
  intelligence. arXiv:2412.18354. **abstract**.
- Leadholm N, Clay V, Knudstrup S, Lee H, Hawkins J (2025). Thousand-brains systems: sensorimotor intelligence
  for rapid, robust learning and inference. arXiv:2507.04494. **abstract**; details **page by summary** (first
  half of the HTML version).
- Ahmad S, Scheinkman L (2019). How can we be so dense? The benefits of using highly sparse representations.
  arXiv:1903.11257. **abstract** (not used for a claim above).

### Vocal learning
- Gadagkar V, Puzerey PA, Chen R, Baird-Daniel E, Farhang AR, Goldberg JH (2016). Dopamine neurons encode
  performance error in singing birds. *Science* 354:1278–1282. doi:10.1126/science.aah6837. **abstract**.
- Kasdin J, Duffy A, Nadler N, Raha A, Fairhall AL, Stachenfeld KL, Gadagkar V (2025). Natural behaviour is
  learned through dopamine-mediated reinforcement. *Nature* 641:699–706. doi:10.1038/s41586-025-08729-1.
  **abstract**. (An author correction exists: *Nature* 651:E8, 2026; not read.)
- Qi J, Schreiner DC, Martinez M, Pearson J, Mooney R (2025). Dual neuromodulatory dynamics underlie birdsong
  learning. *Nature* 641:690–698. doi:10.1038/s41586-025-08694-9. **abstract**.
- Fiete IR, Fee MS, Seung HS (2007). Model of birdsong learning based on gradient estimation by dynamic
  perturbation of neural conductances. *J Neurophysiol* 98:2038–2057. doi:10.1152/jn.01311.2006.
  **abstract**.
- Fee MS, Goldberg JH (2011). A hypothesis for basal ganglia-dependent reinforcement learning in the songbird.
  *Neuroscience* 198:152–170. doi:10.1016/j.neuroscience.2011.09.069. **abstract**.
- Teşileanu T, Ölveczky B, Balasubramanian V (2017). Rules and mechanisms for efficient two-stage learning in
  neural circuits. *eLife* 6:e20944. doi:10.7554/eLife.20944. **abstract** and one **passage** (the plasticity
  rule's parameters).
- Toutounji H, Zai AT, Tchernichovski O, Hahnloser RHR, Lipkind D (2024). Learning the sound inventory of a
  complex vocal skill via an intrinsic reward. *Sci Adv* 10:eadj3824. doi:10.1126/sciadv.adj3824.
  **abstract** and **passages** (the multi-actor model).
- Sober SJ, Brainard MS (2012). Vocal learning is constrained by the statistics of sensorimotor experience.
  *PNAS* 109:21099–21103. doi:10.1073/pnas.1213622109. **abstract**.
- Rolf M, Steil JJ, Gienger M (2010). Goal babbling permits direct learning of inverse kinematics. *IEEE Trans
  Auton Ment Dev* 2:216–229. doi:10.1109/TAMD.2010.2062511. **record only** (Crossref).
- Warlaumont AS, Finnegan MK (2016). Learning to produce syllabic speech sounds via reward-modulated neural
  plasticity. *PLoS ONE* 11:e0145096. doi:10.1371/journal.pone.0145096. **record only** here; described in
  RESEARCH_SPEAKING.md.

### Gaze, objects
- Einhäuser W, Spain M, Perona P (2008). Objects predict fixations better than early saliency. *J Vis*
  8(14):18. doi:10.1167/8.14.18. **abstract**.
- Nuthmann A, Henderson JM (2010). Object-based attentional selection in scene viewing. *J Vis* 10(8):20.
  doi:10.1167/10.8.20. **abstract**.
- Frank MC, Vul E, Johnson SP (2009). Development of infants' attention to faces during the first year.
  *Cognition* 110:160–170. doi:10.1016/j.cognition.2008.11.010. **abstract**.
- White BJ, Kan JY, Levy R, Itti L, Munoz DP (2017). Superior colliculus encodes visual saliency before the
  primary visual cortex. *PNAS* 114:9451–9456. doi:10.1073/pnas.1701003114. **abstract**.
- Zhou H, Friedman HS, von der Heydt R (2000). Coding of border ownership in monkey visual cortex. *J
  Neurosci* 20:6594–6611. doi:10.1523/JNEUROSCI.20-17-06594.2000. **abstract**.
- Craft E, Schütze H, Niebur E, von der Heydt R (2007). A neural model of figure-ground organization. *J
  Neurophysiol* 97:4310–4326. doi:10.1152/jn.00203.2007. **abstract**.
- Russell AF, Mihalaş S, von der Heydt R, Niebur E, Etienne-Cummings R (2014). A model of proto-object based
  saliency. *Vision Res* 94:1–15. doi:10.1016/j.visres.2013.10.005. **abstract**; mechanism and scores **page
  by summary** (PMC3902215).
- Kellman PJ, Spelke ES (1983). Perception of partly occluded objects in infancy. *Cogn Psychol* 15:483–524.
  doi:10.1016/0010-0285(83)90017-8. **record only** (no abstract in the record).
- Dorfman N, Harari D, Ullman S (2013). Learning to perceive coherent objects. *Proc Annu Meet Cogn Sci Soc*
  35. https://escholarship.org/uc/item/4d26685g. **abstract and first two pages** (PDF).
- Ullman S, Harari D, Dorfman N (2012). From simple innate biases to complex visual concepts. *PNAS*
  109:18215–18220. doi:10.1073/pnas.1207690109. **abstract**; the event definition and percentages **page by
  summary** (PMC3497814).
- Eckmann S, Klimmasch L, Shi BE, Triesch J (2020). Active efficient coding explains the development of
  binocular vision and its failure in amblyopia. *PNAS* 117:6156–6162. doi:10.1073/pnas.1908100117.
  **abstract** and **passages** (the three modules; the feedback loop).
- Lelais A, Mahn J, Narayan V, Zhang C, Shi BE, Triesch J (2019). Autonomous development of active binocular
  and motion vision through active efficient coding. *Front Neurorobot* 13:49. doi:10.3389/fnbot.2019.00049.
  **abstract**.
- Mnih V, Heess N, Graves A, Kavukcuoglu K (2014). Recurrent models of visual attention. *NeurIPS*.
  arXiv:1406.6247. **abstract**.
- Cheung B, Weiss E, Olshausen B (2017). Emergence of foveal image sampling from learning to attend in visual
  scenes. *ICLR*. arXiv:1611.09430. **abstract**.
- Liang H, Wang X, Li Z, Yang Y, Wang N (2025). Object concepts emerge from motion. *NeurIPS* 2025.
  arXiv:2505.21635. **abstract**.

### Keeping units usable
- Hengen KB, Lambo ME, Van Hooser SD, Katz DB, Turrigiano GG (2013). Firing rate homeostasis in visual cortex
  of freely behaving rodents. *Neuron* 80:335–342. doi:10.1016/j.neuron.2013.08.038. **abstract**.
- Hengen KB, Torrado Pacheco A, McGregor JN, Van Hooser SD, Turrigiano GG (2016). Neuronal firing rate
  homeostasis is inhibited by sleep and promoted by wake. *Cell* 165:180–191.
  doi:10.1016/j.cell.2016.01.046. **abstract**.
- Turrigiano GG (2008). The self-tuning neuron: synaptic scaling of excitatory synapses. *Cell* 135:422–435.
  doi:10.1016/j.cell.2008.10.008. **abstract**.
- Desai NS, Rutherford LC, Turrigiano GG (1999). Plasticity in the intrinsic excitability of cortical
  pyramidal neurons. *Nat Neurosci* 2:515–520. doi:10.1038/9165. **abstract**.
- Titley HK, Brunel N, Hansel C (2017). Toward a neurocentric view of learning. *Neuron* 95:19–32.
  doi:10.1016/j.neuron.2017.05.021. **abstract**.
- Zenke F, Gerstner W, Ganguli S (2017). The temporal paradox of Hebbian learning and homeostatic plasticity.
  *Curr Opin Neurobiol* 43:166–176. doi:10.1016/j.conb.2017.03.015. **abstract** (also in
  RESEARCH_STRUCTURE.md).
- Triesch J (2007). Synergies between intrinsic and synaptic plasticity mechanisms. *Neural Comput*
  19:885–909. doi:10.1162/neco.2007.19.4.885. **abstract**.
- Triesch J (2005). A gradient rule for the plasticity of a neuron's intrinsic excitability. *ICANN*, LNCS
  3696:65–70. doi:10.1007/11550822_11. **record only** (Crossref).
- Savin C, Joshi P, Triesch J (2010). Independent component analysis in spiking neurons. *PLoS Comput Biol*
  6:e1000757. doi:10.1371/journal.pcbi.1000757. **abstract**.
- Lazar A, Pipa G, Triesch J (2009). SORN: a self-organizing recurrent neural network. *Front Comput Neurosci*
  3:23. doi:10.3389/neuro.10.023.2009. **abstract** and **passages** (normalisation rule, threshold rule and
  its constants, the two ablations, spike source entropy).
- Dohare S, Hernandez-Garcia JF, Lan Q, Rahman P, Mahmood AR, Sutton RS (2024). Loss of plasticity in deep
  continual learning. *Nature* 632:768–774. doi:10.1038/s41586-024-07711-7. **abstract** and **passages**
  (contribution utility, decay rate, replacement rate, maturity threshold, zeroed outgoing weights).
  Preprint: arXiv:2306.13812, **abstract**.
- Sokar G, Agarwal R, Castro PS, Evci U (2023). The dormant neuron phenomenon in deep reinforcement learning.
  *ICML*. arXiv:2302.12902. **abstract**.
- Lyle C, Zheng Z, Nikishin E, Avila Pires B, Pascanu R, Dabney W (2023). Understanding plasticity in neural
  networks. *ICML*. arXiv:2303.01486. **abstract**.

---

# Ranked shortlist: five mechanisms most worth trying next

Ranked by how well established the biology is and how directly the mechanism meets a named weak point, not by
expected score. Each test is offline or small, and a claim from it would need the project's usual three
seeds.

**1. Three regulators on three clocks in the winner-take-all layer: per-step normalisation of each unit's
incoming weights, a per-unit threshold that slides toward a target rate, and a boost for units that win less
than their neighbours.**
*Why.* Firing-rate set points and plastic excitability are among the best-established facts in this survey
(Hengen 2013, 2016; Desai 1999), theory says the slow regulator needs a fast one beside it (Zenke 2017), and
three independent model lines show the layer splitting into silent and always-on units without them (Lazar
2009; Cui 2017; Triesch 2007).
*Cheap test.* Replay one recorded stream of the layer's input through the layer with each regulator switched
off in turn; record the share of units that never win, the entropy of the winner distribution, and the
accuracy of the existing eye-ear association read from that layer.

**2. Recycling of low-utility units with a protected youth.**
*Why.* Two separate engineering literatures arrived at it because nothing else kept a layer learning for
life (Dohare 2024; the dead-unit re-seeding of Bricken 2023), the step uses no gradient, and its biological
relatives are the young excitable neurons of the dentate gyrus and recruitment on mismatch
(RESEARCH_STRUCTURE.md candidates 9 and 10).
*Cheap test.* Feed a long stream whose content changes half-way (a different set of pictures or voices); with
recycling off and on, compare how fast the second half is learned against how fast the first was, the share
of dead units at the end, and whether associations from the first half survive.

**3. Motion-defined proto-objects as the first target of gaze and as the teacher of static figure cues.**
*Why.* Infants segment by common motion before static cues, adults fixate object centres, and a simple
motion event finds hands far more often than salience does (Dorfman 2013; Nuthmann & Henderson 2010; Ullman
2012: 65% against under 2%, a figure read through a summary); the eye already receives video, so the
teacher is free.
*Cheap test.* On a few minutes of video for which object boxes exist (used only for scoring), count the
fixations that land inside a box under the present reflex, with the common-motion centre added, and, on
still frames afterwards, with the static cue that motion taught.

**4. Song-style reinforcement for babbling: injected variability, an eligibility trace, and a reward computed
by the learner's own ear against its recent average, gated on self-vocalisation, one motor unit per target
syllable.**
*Why.* It is the only account of vocal learning with causal neural evidence at every step (Gadagkar 2016;
Kasdin 2025; Qi 2025; Toutounji 2024), the rule is three-factor and local (Fiete 2007), and it removes the
objection that a reward must be designed: the critic is a memory the ear already holds.
*Cheap test.* With the simulated tract, take three syllables for which the ear has units; measure each unit's
response to the learner's own output over a few thousand renditions against a yoked control that receives
the same rewards at unrelated moments (the control of Warlaumont & Finnegan 2016).

**5. Use-dependent rewiring with Hebbian growth and two-state links under a slow permanence.**
*Why.* Cortex wiring shows like-to-like connection beyond what proximity gives, a two-state component of
synapse size, and a few very strong multi-contact inputs among thousands of weak ones (Ding 2025; Dorkenwald
2022; Shapson-Coe 2024); sparse networks with turnover lose little against dense ones (1.5); and the spatial
pooler supplies working constants (Cui 2017). It overlaps candidates 1 and 3 of RESEARCH_STRUCTURE.md; what
is new is the growth criterion, the two states, and the comparison below.
*Cheap test.* Run the eye-to-layer projection at 10–20% connectivity three ways on one stream, fixed random
wiring, wiring with turnover, and full wiring, and compare the quality of the code read downstream, the time
per step, and whether the surviving links of a unit come from sources with similar responses.
