# Depth that the learner gives itself: literature (2026-12-05)

Kris, 2026-12-05 15:05: the orienting head has one learned layer from the ears' direction cells to a
colliculus-like map. Brains have stages, layers and neurons with a shape of their own. He wants an architecture
that decides its own depth, biologically faithful, with nothing cut to save time, whether or not the task needs it.

Three surveys were run in parallel by research agents (generic queries, nothing written by them). Tags are theirs:
**[V]** the page or full text was opened and the claim found there; **[V-abs]** the abstract page was opened;
**[V-abs*]** abstract-level text seen in search results only; **UNVERIFIED** from memory. Nothing here is to be cited
in the paper before it is opened again by us.

Parts: A. where depth comes from in real nervous systems; B. learning in depth with local rules; C. networks that
grow their own structure; D. what follows for our design.

## C. Networks that decide their own depth and structure

**Short answer: no published model grows its own sensor-to-effector depth using only local rules.** The pieces
exist apart: constructive networks grow depth from a global error; self-organising networks grow width from local
novelty; structural-plasticity models grow wiring locally and never report depth.

### C1. Classic constructive networks (all grow from a global, supervised error)

- Cascade-correlation: a unit is added when the output error stops falling and is still too high; the candidate
  takes input from all inputs and all earlier hidden units, so each unit is a new layer; it is trained to maximise
  covariance with the residual output error, then frozen. No backprop, but trigger and teacher are the global
  output error. Fahlman & Lebiere 1990, NIPS 2.
  https://proceedings.neurips.cc/paper/1989/hash/69adc1e107f7f7d035d7baf04342e1ca-Abstract.html [V]
- Tiling: each layer gets a master unit; if it still errs, ancillary units are added until no two patterns with
  different targets share a representation, then a new layer starts. Depth and width are outputs of the algorithm.
  Mézard & Nadal 1989, J. Phys. A 22:2191. https://www.marcmezard.fr/wp-content/uploads/2019/01/89_MN_JPA.pdf [V]
- Upstart: units added recursively to correct the errors of existing units. Frean 1990, Neural Computation 2:198.
  https://mlanthology.org/neco/1990/frean1990neco-upstart [V-abs*]
- Dynamic node creation: hidden units added one at a time to one layer when the error curve flattens (width only).
  Ash 1989, Connection Science 1:365. https://doi.org/10.1080/09540098908915647 [V-abs*]
- GMDH: layers of polynomial units, survivors selected per layer by an external criterion. Ivakhnenko 1971, IEEE
  Trans. SMC 1:364. [V-abs*]; that layers stop when the criterion stops improving is UNVERIFIED.
- Modern descendants: AutoGrow adds a layer while accuracy improves (Wen et al. 2020, KDD;
  https://arxiv.org/abs/1906.02909 [V-abs]); GradMax initialises new neurons to maximise the gradient of the new
  weights (Evci et al. 2022, ICLR; https://arxiv.org/abs/2201.05125 [V-abs]).

### C2. Self-organising growing networks (local triggers; they grow units in a map, not stages)

- Growing neural gas: Hebb-like; a node is inserted every λ steps beside the unit with the highest accumulated
  error. Fritzke 1995, NIPS 7.
  https://proceedings.neurips.cc/paper/1994/hash/d56b9fc4b0f1be8871f5e1c40c0067e7-Abstract.html [V-abs]
- Grow-when-required: a node is added when the best-matching unit's activity is below a threshold **and** its
  habituation counter says it is already trained (a novel input, not an undertrained unit); old edges and isolated
  nodes are removed. Local, grounded in habituation. Marsland, Shapiro & Nehmzow 2002, Neural Networks 15:1041.
  https://doi.org/10.1016/S0893-6080(02)00078-3 [V]
- Growing hierarchical SOM: a map widens until its mean quantisation error falls to a fraction of its parent's; a
  unit whose error stays high spawns a child map. Depth is data-driven, but it is a refinement tree, not a chain
  from sensor to effector. Dittenbach, Merkl & Rauber 2000, IJCNN.
  https://www.ifs.tuwien.ac.at/~andi/somlib/publications/html/dit_ijcnn2000/ijcnn00.html [V]
- SOINN: insertion at high-error nodes, nodes with one or no neighbour deleted as noise; two layers fixed by design.
  Furao & Hasegawa 2006, Neural Networks 19:90. [V for the authors' slides]
- Stacked GWR networks growing by how well they reconstruct temporally ordered input: Parisi et al. 2017, Neural
  Networks 96:137. https://doi.org/10.1016/j.neunet.2017.09.001 [V-abs*]; that the number of levels is designer-set
  is UNVERIFIED. No deep or stacked SOM was found that sets its own number of layers.

### C3. Neurogenesis and structural plasticity

- Neurogenesis deep learning: nodes are added to an autoencoder level when enough samples exceed a
  reconstruction-error threshold there, and when the level below added nodes; old features kept by intrinsic replay.
  The layer count is fixed. Draelos et al. 2017, IJCNN. https://arxiv.org/abs/1612.03770 [V]
- Homeostatic structural plasticity: each neuron grows spines and boutons when its calcium (time-averaged activity)
  is below a set-point and retracts them above it, depending solely on its own activity; free elements pair with a
  Gaussian distance kernel; reproduces rewiring after retinal lesions. Butz & van Ooyen 2013, PLoS Comput Biol.
  https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003259 [V]
- Spatial growth: new nodes land at random and connect with probability β·e^(−αd); unconnected nodes die; gives
  clusters and, in a narrow range, small-world networks matching cat and macaque cortical statistics. Kaiser &
  Hilgetag 2004, Phys Rev E 69:036103. https://arxiv.org/abs/cond-mat/0312037 [V]
- Timing of neurogenesis: time-staggered, spatially ordered neuron birth plus purely stochastic axon growth
  recovers the wiring-cost and homophily relations of fly-to-human connectomes (median about 83% of the empirical
  fit), with no activity, guidance or pruning; hierarchy not analysed. Goulas, Betzel & Hilgetag 2019, Science
  Advances. https://doi.org/10.1126/sciadv.aav9694 [V]
- Hebbian growth plus random pruning gives heavy-tailed weights and clustering. Lynn, Holmes & Palmer 2024, Nature
  Physics. https://www.nature.com/articles/s41567-023-02332-9 [V-abs*]
- **STDP makes feedforward structure**: standard STDP eliminates loops and leaves mainly feedforward connections
  (100 neurons, fixed size). Kozloski & Cecchi 2010, Front. Neural Circuits. https://arxiv.org/abs/0810.0029 [V]
- STDP plus heterosynaptic competition forms long chains with a power-law length distribution. Fiete et al. 2010,
  Neuron 65:563. https://doi.org/10.1016/j.neuron.2010.02.003 [V-abs*]

### C4. Spatial embedding and wiring cost

- seRNN: 100 units on a 5×5×4 grid, a regulariser of weight × distance × communicability added to the task loss;
  gives modular small-world networks and spatial clustering of function. Fixed size, gradient-trained, no
  input-output depth analysis found. Achterberg et al. 2023, Nat Mach Intell 5:1369.
  https://www.nature.com/articles/s42256-023-00748-9 [V-abs]
- Brain organisation as a trade-off between wiring cost and valuable topology. Bullmore & Sporns 2012, Nat Rev
  Neurosci. https://doi.org/10.1038/nrn3214 [V-abs]
- Wiring is not minimal: macaque and C. elegans wiring could be 32% and 48% shorter; rewiring to minimal length
  raises the number of processing steps. Kaiser & Hilgetag 2006, PLoS Comput Biol.
  https://arxiv.org/abs/q-bio/0607034 [V-abs]
- A connection cost makes hierarchy evolve (evolution, NSGA-II; hierarchy as heterogeneity of node reach). Mengistu
  et al. 2016, PLoS Comput Biol. https://arxiv.org/abs/1505.06353 [V]
- A length penalty in RNNs gives anatomical modules (gradient-trained). Liu, Khona, Fiete & Tegmark 2023.
  https://arxiv.org/abs/2310.07711 [V-abs*]

### C5. Developmental and lifelong growth

- Neural developmental programs: a learned replication model decides which nodes divide from local graph state;
  optimised by CMA-ES or gradient; the authors state it has no activity-dependent growth. Najarro, Sudhakaran & Risi
  2023. https://arxiv.org/abs/2307.08197 [V]. Lifelong NDP: activity- and reward-dependent synapse addition and
  pruning, hidden-node count constant, CMA-ES. Plantec et al. 2024. https://arxiv.org/abs/2406.09787 [V]
- Growing neural cellular automata: a local rule trained by backprop through time; grows images, not wiring.
  Mordvintsev et al. 2020, Distill. https://distill.pub/2020/growing-ca/ [V]
- ES-HyperNEAT: neuron placement and density from an evolved pattern (evolved). Risi & Stanley 2012, Artificial
  Life 18:331. [V-abs*]
- Progressive networks (https://arxiv.org/abs/1606.04671 [V-abs]) and dynamically expandable networks
  (https://arxiv.org/abs/1708.01547 [V-abs]): growth per task; details UNVERIFIED.
- Local structural triggers with gradient weights: SMGrNN inserts a relay node on an edge whose recent weight
  updates are high-variance and sign-unresolved; non-layered graphs emerge; weights by Adam; no depth metric (Jia &
  Zhou 2025; https://arxiv.org/abs/2512.12713 [V]). FlowGenesis splits neurons with high "representation flux"
  (Kazanskii 2026; https://arxiv.org/abs/2610.35108 [V-abs]).

### C6. Depth without layers

- Adaptive computation time: the network learns how many steps to take (differentiable). Graves 2016.
  https://arxiv.org/abs/1603.08983 [V-abs]. Deep equilibrium models: depth replaced by a fixed point. Bai, Kolter &
  Koltun 2019. https://arxiv.org/abs/1909.01377 [V-abs]
- Recurrent nets with a confidence threshold predict human reaction times. Spoerer et al. 2020, PLoS Comput Biol.
  https://doi.org/10.1371/journal.pcbi.1008215 [V-abs*]
- Recurrence gives greater and more flexible computational depth and compresses computation into limited hardware.
  van Bergen & Kriegeskorte 2020. https://arxiv.org/abs/2003.12128 [V-abs]
- CORnet-S: four hand-designed areas with recurrence; a handful of ventral-stream areas against hundreds of ResNet
  layers. Kubilius et al. 2019, NeurIPS. https://arxiv.org/abs/1909.06161 [V]. A recurrent ResNet-18-style model
  nearly equals ResNet-34 (Nayebi et al. 2018, NeurIPS; https://arxiv.org/abs/1807.00053 [V]).

### C7. Local learning with growth; depth measured as an outcome

- **Closest hit**: one sheet of spiking neurons, STDP with lateral excitation and inhibition, synapses grown and
  pruned with a wiring cost; regions emerge side by side without a predefined architecture; no neurogenesis. Bertens
  & Lee 2022, NeurIPS.
  https://papers.nips.cc/paper_files/paper/2022/hash/2c625366ae28066fcb1827b44517d674-Abstract-Conference.html [V-abs]
- A spontaneous activity wave plus a local rule grows a pooling layer from a single cell (Raghavan & Thomson 2019;
  https://arxiv.org/abs/1906.01039 [V-abs]); in the multi-layer version the layers are stacked by the designer
  (https://arxiv.org/abs/2006.06902 [V-abs]).
- Hebbian plus structural plasticity in a BCPNN feedforward network (Ravichandran, Lansner & Herman 2024;
  https://arxiv.org/abs/2406.04733 [V-abs]).
- **Depth measured in a real brain**: in the Drosophila larva connectome, signal cascades from sensory neurons give
  each neuron an order; no brain neuron is more than 4 hops from an input, most are 2-3; signals reach the
  descending neurons in 3-6 hops, by about three path lengths per modality; 41% of neurons sit in recurrent loops.
  Winding et al. 2023, Science. https://doi.org/10.1126/science.add9330 [V]

### C-a. Local growth triggers with a biological counterpart

1. Activity below or above a homeostatic set-point grows or retracts synaptic elements (Butz & van Ooyen).
2. A poor match with an already-habituated winner recruits a unit (Marsland): novelty that training did not cure.
3. Local reconstruction or quantisation error at a level (Draelos, GHSOM), local if computed between adjacent stages.
4. Distance-dependent connection probability and the timing of birth (Kaiser & Hilgetag; Goulas).
5. STDP's asymmetry prunes loops and leaves feedforward chains (Kozloski & Cecchi; Fiete).
6. Per-neuron limits on inputs and outputs with a length cost (Bertens & Lee).
7. Spontaneous waves before experience (Raghavan & Thomson).

### C-b. How to measure the depth a network has given itself

- The Winding cascade: seed the sensors, propagate with probability scaled by synapse count, take each neuron's
  lowest hop as its order; report the hop distribution at the effectors (shortest, typical, number of distinct
  lengths).
- The recurrent fraction, and the settling time to a confident output (depth in time).
- Hierarchy as reach heterogeneity (Mengistu); steps against wiring length (Kaiser & Hilgetag 2006).
- All of these tracked over the life.

### C-c. Gaps (what nobody seems to have done)

- No model combines neurogenesis, synaptogenesis, pruning and local learning without backprop while reporting
  sensor-to-effector path length as an outcome.
- Self-organising networks grow width by novelty; none adds a stage when a stage saturates.
- Wiring-cost models are fixed-size and gradient-trained or evolved; growth models carry no learning or task.
- Developmental programs are evolved and mostly activity-independent.
- Nobody compares grown depth with recurrence-as-depth in one system, or tests whether hop counts scale with size
  as the larva's 3-6 hops suggest.

## A. Where depth comes from in real nervous systems

(The agent could not open PMC, PubMed, J Neurosci, PNAS, Cell, bioRxiv or Nature pages; four sources were read in
full [V], most others checked against their abstract in Europe PMC [V-abs]. Links are DOIs.)

### A1. From the ears to orienting

*Barn owl.*
- ITD and ILD are processed in parallel, frequency-specific brainstem channels; they reach the tonotopic ICC, where
  one channel is still spatially ambiguous; **ICX combines across frequencies to make the space map**, which goes to
  the optic tectum and merges with the visual map. Knudsen 2002, Nature, https://doi.org/10.1038/417322a [V]
- Magnocellularis axons are delay lines and laminaris neurons coincidence detectors, mapping ITD within each band.
  Carr & Konishi 1990, J Neurosci, https://doi.org/10.1523/jneurosci.10-10-03227.1990 [V-abs]. Nucleus angularis as
  the start of the level pathway: UNVERIFIED.
- Space-specific neurons combine ITD and ILD by **multiplying** subthreshold potentials, not adding. Peña & Konishi
  2001, Science, https://doi.org/10.1126/science.1059201 [V-abs]
- A parallel forebrain route (ICC, thalamic ovoidalis, auditory field, archistriatal gaze fields) holds a clustered,
  non-topographic space code and also drives orienting. Knudsen 2002 [V]. After tectal inactivation owls still
  orient, with short, slow responses. Knudsen, Knudsen & Masino 1993, J Neurosci,
  https://doi.org/10.1523/jneurosci.13-07-02837.1993 [V-abs]

*Where the plasticity sits (owl).*
- Prism rearing shifts ITD tuning in ICX and tectum; ICC tuning is unchanged. **The ICC-to-ICX projection sprouts
  new bouton-bearing axons, and the normal projection persists alongside.** Knudsen 2002 [V]; DeBello, Feldman &
  Knudsen 2001, J Neurosci, https://doi.org/10.1523/jneurosci.21-09-03161.2001 [V-abs]
- Newly learned responses depend preferentially on NMDA receptors. Feldman, Brainard & Knudsen 1996, Science,
  https://doi.org/10.1126/science.271.5248.525 [V-abs]
- **The old map is not erased; GABA-A inhibition silences it selectively.** Zheng & Knudsen 1999, Science,
  https://doi.org/10.1126/science.284.5416.962 [V-abs]
- **The teaching signal is a topographic visual template sent point-to-point from the intermediate tectal layers
  back to ICX**; this projection forms before hatching. Knudsen 2002 [V]. A focal tectal lesion abolishes plasticity
  only in the matching part of the ICX map. Hyde & Knudsen 2002, Nature, https://doi.org/10.1038/415073a [V-abs].
  The visual signal into ICX is gated by inhibition in the tectum. Gutfreund, Zheng & Knudsen 2002, Science,
  https://doi.org/10.1126/science.1073712 [V-abs]
- Innate connections are privileged: a normal map forms without validation; learned connections can be reduced to
  zero, normal ones cannot. Knudsen 2002 [V]
- Large shifts only in a juvenile sensitive period (to about 200 days, longer in rich housing). Brainard & Knudsen
  1998, J Neurosci, https://doi.org/10.1523/jneurosci.18-10-03929.1998 [V-abs]. Adults adapt if the shift comes in
  small steps, or if they hunt live prey (about five times larger shifts). Linkenhoker & Knudsen 2002, Nature,
  https://doi.org/10.1038/nature01002 [V-abs]; Bergan et al. 2005, J Neurosci,
  https://doi.org/10.1523/jneurosci.2533-05.2005 [V-abs]. Juvenile learning leaves a persistent anatomical trace
  adults can re-express. Linkenhoker, von der Ohe & Knudsen 2005, Nat Neurosci, https://doi.org/10.1038/nn1367
  [V-abs]

*Mammals.*
- LSO computes ILD from ipsilateral excitation against contralateral glycinergic inhibition via MNTB; MSO computes
  ITD from bilateral excitation plus inhibition; the output is a broad hemispheric code, not the owl's labelled-line
  map, and adapts to recent stimulus history. Grothe & Pecka 2014, Front Neural Circuits,
  https://doi.org/10.3389/fncir.2014.00116 [V]. Two broad hemispheric channels in IC. McAlpine, Jiang & Palmer 2001,
  Nat Neurosci, https://doi.org/10.1038/86049 [V-abs]
- A topographic auditory map aligned with the visual one appears only in the intermediate and deep SC. Middlebrooks
  & Knudsen 1984, J Neurosci, https://doi.org/10.1523/jneurosci.04-10-02621.1984 [V-abs]. Its main input is the
  nucleus of the brachium of IC and external IC. King, Jiang & Moore 1998, J Comp Neurol, PMID 9455897 [V-abs]
- Vision guides the ferret SC auditory map during development. King et al. 1988, Nature,
  https://doi.org/10.1038/332073a0 [V-abs]. Removing superficial SC layers disrupts the deep auditory map; the site
  of plasticity in mammals is undetermined. Knudsen 2002 [V]
- Adult ferrets relearn with an earplug only when trained, by re-weighting cues, without vision or error feedback.
  Kacelnik et al. 2006, PLoS Biol, https://doi.org/10.1371/journal.pbio.0040071 [V]. That relearning, not baseline
  localisation, needs the descending layer-5 projection from auditory cortex to IC. Bajo et al. 2010, Nat Neurosci,
  https://doi.org/10.1038/nn.2466 [V-abs]

*For our design*: a faithful version has at least three stages (per-frequency cue channels; a plastic
cross-frequency map; the motor map), the motor map sending a topographic, inhibition-gated teaching signal back to
the plastic stage, and a second, non-topographic route in parallel.

### A2. The colliculus's layers and the late cortical loop

- Superficial layers are visual, with direct retinal input; they feed the deeper layers, which are multimodal and
  premotor and receive auditory, somatosensory, basal-ganglia, cerebellar and eye-field input. May 2006, Prog Brain
  Res, https://doi.org/10.1016/s0079-6123(05)51011-2 [V-abs]. A route from optic tract to intermediate layers passes
  through superficial neurons under strong GABA suppression. Isa, Endo & Saito 1998, J Neurosci,
  https://doi.org/10.1523/jneurosci.18-20-08496.1998 [V-abs]
- In kittens deep-layer neurons are unimodal for 10 days; multisensory neurons appear at 12-20 days but cannot
  integrate; integration appears abruptly at 28 days and spreads over about two months. Wallace & Stein 1997, J
  Neurosci, https://doi.org/10.1523/jneurosci.17-07-02429.1997 [V-abs]. **That onset coincides, neuron by neuron,
  with association cortex gaining functional control.** Wallace & Stein 2000, J Neurophysiol,
  https://doi.org/10.1152/jn.2000.83.6.3578 [V-abs]
- Deactivating AES and rLS removes multisensory enhancement and leaves unisensory responses almost intact. Jiang et
  al. 2001, J Neurophysiol, https://doi.org/10.1152/jn.2001.85.2.506 [V-abs]; Alvarado et al. 2009, J Neurosci,
  https://doi.org/10.1523/jneurosci.0525-09.2009 [V-abs]
- Integration is not predetermined and needs cross-modal experience. Stein, Stanford & Rowland 2014, Nat Rev
  Neurosci, https://doi.org/10.1038/nrn3742 [V-abs]. Dark-reared cats have multisensory neurons that cannot combine
  cues. Wallace et al. 2004, J Neurosci, https://doi.org/10.1523/jneurosci.2535-04.2004 [V-abs]. Only
  spatiotemporally concordant pairs instruct it. Xu et al. 2012, J Neurosci,
  https://doi.org/10.1523/jneurosci.4304-11.2012 [V-abs]. Late exposure works quickly, under anaesthesia, with no
  reward. Yu, Rowland & Stein 2010, J Neurosci, https://doi.org/10.1523/jneurosci.5575-09.2010 [V-abs]. Brief
  cortical deactivation in the developmental window delays the ability for years. Rowland, Jiang & Stein 2014, J
  Neurosci, https://doi.org/10.1523/jneurosci.3782-13.2014 [V-abs]

### A3. How depth develops

- Cortical layers form inside-out by birth date; no neocortical neurons are made after birth in monkeys. Rakic
  1974, Science, https://doi.org/10.1126/science.183.4123.425 [V-abs]
- Subplate neurons are born first, form a transient relay to layer 4, and are needed for thalamic axons to find
  their target. Ghosh et al. 1990, Nature, https://doi.org/10.1038/347179a0 [V-abs]; Kanold & Luhmann 2010, Annu Rev
  Neurosci, https://doi.org/10.1146/annurev-neuro-060909-153244 [V-abs]
- **Projections start exuberant and are pruned**: occipital layer-5 neurons first send a pyramidal-tract collateral
  that is later eliminated. Stanfield, O'Leary & Fricks 1982, Nature, https://doi.org/10.1038/298371a0 [V-abs]
- Spontaneous activity shapes circuits first, sensory experience later. Katz & Shatz 1996, Science,
  https://doi.org/10.1126/science.274.5290.1133 [V-abs]. Retinocollicular refinement needs correlated retinal waves
  in a brief critical period. McLaughlin et al. 2003, Neuron, https://doi.org/10.1016/s0896-6273(03)00790-6 [V-abs].
  Critical periods open when inhibition matures. Hensch 2005, Nat Rev Neurosci, https://doi.org/10.1038/nrn1787
  [V-abs]
- In adults arbors are largely stable while a subset of spines and boutons turn over with experience. Holtmaat &
  Svoboda 2009, Nat Rev Neurosci, https://doi.org/10.1038/nrn2699 [V-abs]
- Adult mammalian neurogenesis is confined to the dentate gyrus and the subventricular zone to olfactory bulb. Ming
  & Song 2011, Neuron, https://doi.org/10.1016/j.neuron.2011.05.001 [V-abs]; disputed in humans (Sorrells et al.
  2018, Nature; Boldrini et al. 2018, Cell Stem Cell) [V-abs]. Adult canaries add neurons to the song nucleus HVc.
  Goldman & Nottebohm 1983, PNAS, https://doi.org/10.1073/pnas.80.8.2390 [V-abs]

*Does the number of stages used change with learning?* **Yes, by routing, not by building new stages.**
- Motor cortex is needed to learn a skill and not to execute it afterwards. Kawai et al. 2015, Neuron,
  https://doi.org/10.1016/j.neuron.2015.03.024 [V-abs]; Hwang et al. 2019, Sci Adv,
  https://doi.org/10.1126/sciadv.aay0001 [V-abs]
- The reverse (a late cortical loop added to a shallow path that already works) is the collicular case of A2, and
  Bajo 2010 in A1.
- Either the direct thalamo-amygdala route or the cortical route alone supports fear conditioning. Romanski &
  LeDoux 1992, J Neurosci, https://doi.org/10.1523/jneurosci.12-11-04501.1992 [V-abs]
- **No source was found showing experience inserting a new anatomical stage in an adult brain.**

### A4. Single neurons as deep units

- A back-propagating spike coinciding with distal input triggers a dendritic calcium spike and a burst, coupling
  inputs from different layers. Larkum, Zhu & Sakmann 1999, Nature, https://doi.org/10.1038/18686 [V-abs]
- Clustered basal inputs evoke local NMDA spikes. Schiller et al. 2000, Nature, https://doi.org/10.1038/35005094
  [V-abs]. Inputs on one thin branch sum sigmoidally and across branches linearly. Polsky, Mel & Schiller 2004, Nat
  Neurosci, https://doi.org/10.1038/nn1253 [V-abs]; the two-layer model: Poirazi, Brannon & Mel 2003, Neuron,
  https://doi.org/10.1016/s0896-6273(03)00149-1 [V-abs, model]
- A layer-5 pyramidal cell model needs a 5-8 layer temporal convolutional network; without NMDA receptors one
  hidden layer suffices. Beniaguev, Segev & London 2021, Neuron, https://doi.org/10.1016/j.neuron.2021.07.002
  [V-abs, a model of a model]. Human layer 2/3 dendrites can solve linearly non-separable problems. Gidon et al.
  2020, Science, https://doi.org/10.1126/science.aax6239 [V-abs]
- *Outside the cortex*: mouse SC wide-field cells fire dendritic spikes from input to a small part of the arbor,
  local inhibition sharpening selectivity for small moving objects. Gale & Murphy 2016, J Neurosci,
  https://doi.org/10.1523/jneurosci.0645-16.2016 [V-abs]. Tectal wide-field cells have "bottlebrush" dendritic
  endings in specific retinal-input layers. Luksch, Cox & Karten 1998, J Comp Neurol [V-abs]. Tadpole tectal
  dendrites carry a subcellular retinotopic map that depends on NMDA receptors. Bollmann & Engert 2009, Neuron,
  https://doi.org/10.1016/j.neuron.2009.01.018 [V-abs]. Bipolar dendrites improve brainstem coincidence detection.
  Agmon-Snir, Carr & Rinzel 1998, Nature, https://doi.org/10.1038/30505 [V-abs, model]. No source found showing
  apical/basal calcium-spike coupling in tectal neurons.
- *The structure inside a neuron is experience-dependent*: visual activity grows tectal dendritic arbors via NMDA
  receptors. Sin et al. 2002, Nature, https://doi.org/10.1038/nature00987 [V-abs]. Co-active synapses cluster
  within 16 µm, by activity. Kleindienst et al. 2011, Neuron, https://doi.org/10.1016/j.neuron.2011.10.015 [V-abs].
  Branch-to-soma coupling is itself plastic. Losonczy, Makara & Magee 2008, Nature,
  https://doi.org/10.1038/nature06725 [V-abs]

### A5. Recurrence as depth in time

- For "challenge" images the decodable solution in monkey IT arrives about 30 ms later; feedforward networks
  predict these late responses poorly. Kar et al. 2019, Nat Neurosci, https://doi.org/10.1038/s41593-019-0392-5
  [V-abs]. Human MEG dynamics need recurrent models. Kietzmann et al. 2019, PNAS,
  https://doi.org/10.1073/pnas.1905544116 [V-abs]. Occluded objects give delayed ventral-stream responses. Tang et
  al. 2018, PNAS, https://doi.org/10.1073/pnas.1719397115 [V-abs]
- A recurrent network reaches arbitrary depth with finite parameters and can spend more time on hard inputs. van
  Bergen & Kriegeskorte 2020, Curr Opin Neurobiol, https://doi.org/10.1016/j.conb.2020.11.009 [V]
- In the colliculus itself, local recurrent excitation with NMDA receptors generates the intermediate-layer burst
  once GABA inhibition is released. Saito & Isa 2003, J Neurosci,
  https://doi.org/10.1523/jneurosci.23-13-05854.2003 [V-abs]

### A-summary. Ways depth could arise by itself

*With direct biological evidence*: exuberant early wiring pruned by activity (spontaneous first, sensory later);
axonal sprouting and synapse formation inside an existing projection, guided by a topographic teaching signal from
the motor map, old circuits kept and gated by inhibition; late recruitment of a longer cortical loop onto a shallow
path that already works, needing correlated experience; the reverse (cortex tutors, then disengages);
activity-dependent dendritic growth, synapse clustering and branch-strength plasticity (depth inside a neuron);
recurrent processing taking extra time on hard stimuli; addition of neurons to an existing nucleus, in restricted
sites only.

*Only models so far*: the pyramidal neuron as a two-layer network (the branch nonlinearity is measured; the mapping
to a network is a model); the single neuron as a 5-8 layer network; the equivalence of recurrence and depth;
apical/basal segregation as a local substitute for backpropagation; **experience creating a wholly new processing
stage: no evidence found.**

## B. Learning in depth with local rules

(pending: the survey is running)

## D. What follows for our design

(to be written when A and B are in)
