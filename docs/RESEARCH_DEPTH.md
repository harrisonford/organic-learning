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

### B1. Dendritic, multi-compartment credit assignment

Feedforward input lands on basal dendrites, feedback on the apical tuft; a synapse changes to reduce the mismatch
between a dendritic prediction and what the soma does, or by a top-down-driven plateau or burst.

- Urbanczik & Senn 2014, Neuron: a three-factor rule on dendritic synapses minimises the mismatch between somatic
  firing and the local dendritic potential; **supervised or unsupervised depending only on what drives the soma.**
  https://doi.org/10.1016/j.neuron.2013.11.030 [V-abs]
- Guerguiev, Lillicrap & Richards 2017, eLife: segregated apical compartment, plateaus, fixed random feedback, two
  global phases with a label-driven teaching current; MNIST error 4.1% with one hidden layer, 3.2% with two, more
  layers did not help. https://pmc.ncbi.nlm.nih.gov/articles/PMC5716677/ [V]
- Sacramento et al. 2018, NeurIPS: SST-like interneurons learn to cancel top-down feedback in the apical dendrite,
  so what remains is an error; no phases, but one-to-one interneuron matching and an output nudge; MNIST error
  1.96%. https://arxiv.org/abs/1810.11393 [V]
- Payeur et al. 2021, Nat Neurosci: bursts gate the sign of plasticity; short-term dynamics multiplex burst
  (feedback) and event (feedforward) signals. https://doi.org/10.1038/s41593-021-00857-x [V-abs]; CIFAR/ImageNet
  numbers UNVERIFIED.
- Greedy et al. 2022, NeurIPS (BurstCCN): single phase; MNIST error 1.84%; CIFAR-10 error 38.99% with random
  feedback, 22.92% with symmetric weights. https://arxiv.org/abs/2206.11769 [V]
- Richards & Lillicrap 2019, Curr Opin Neurobiol (review). https://doi.org/10.1016/j.conb.2018.08.003 [V-abs]
- Newer: Senn et al. 2024, eLife (least action; plasticity online on the somato-dendritic mismatch, prospective
  firing) https://doi.org/10.7554/eLife.89674 [V-abs]; Mikulasch et al. 2023, TINS (errors computed in dendrites,
  not in error neurons) https://doi.org/10.1016/j.tins.2022.09.007 [V-abs]; Rossbroich & Zenke 2023, NeurIPS
  (disinhibitory error delivery) https://arxiv.org/abs/2310.19614 [V-abs]; Galloni et al. 2025 (dendritic target
  propagation with E/I types and BTSP-like rules; still a sensory then a nudged phase in each trial)
  https://pmc.ncbi.nlm.nih.gov/articles/PMC12154792/ [V]; Max et al. 2024, Nat Mach Intell UNVERIFIED.

*Biological evidence for*: a back-propagating spike coinciding with distal input triggers a dendritic calcium
spike and a burst, vetoed by dendritic inhibition (Larkum, Zhu & Sakmann 1999, Nature
https://doi.org/10.1038/18686 [V-abs]); perirhinal input to layer 1 gates learning (Doron et al. 2020, Science
https://doi.org/10.1126/science.aaz3136 [V-abs]); in mouse retrosplenial layer 5 the dendrite-minus-soma residual
carried reward and error with opposite sign for neurons of opposite causal role, and silencing layer-1 NDNF
interneurons abolished it and impaired learning (Francioni et al., bioRxiv 2023
https://pmc.ncbi.nlm.nih.gov/articles/PMC10635122/ [V]; in Nature 2026 per MIT News [V]); **apical and basal
synapses of the same layer 2/3 neuron follow different rules in vivo, apical by local co-activity, basal by
coincidence with postsynaptic spikes** (Wright, Hedrick & Komiyama 2025, Science
https://doi.org/10.1126/science.ads4706 [V-abs]); over days V1 somata lose and apical dendrites gain sensitivity to
pattern violations (Gillon et al. 2024, J Neurosci https://doi.org/10.1523/jneurosci.1009-23.2023 [V-abs]).

*Against, limits*: soma and apical trunk are highly coupled in awake mouse V1 layer 5, so the "segregated"
compartment is at best a residual (Beaulieu-Laroche et al. 2019, Neuron
https://doi.org/10.1016/j.neuron.2019.05.014 [V-abs]; Francioni et al. 2019, eLife
https://doi.org/10.7554/eLife.49145 [V-abs]); Francioni's decoding is modest (57-63%). **Every model here still
needs a target at the top. With the target supplied by another sense or by reafference the family becomes
label-free, and that combination is mostly untested at scale.**

### B2. Predictive coding and equilibrium propagation

- Rao & Ballard 1999, Nat Neurosci https://doi.org/10.1038/4580 [V-abs]; Whittington & Bogacz 2017, Neural Comput
  https://doi.org/10.1162/NECO_a_00949 [V-abs]; Song et al. 2024, Nat Neurosci (prospective configuration)
  https://doi.org/10.1038/s41593-023-01514-1 [V-abs]; review Millidge, Seth & Buckley 2021
  https://arxiv.org/abs/2107.12979 [V-abs]
- Scale: matches backprop on a 5-layer VGG (CIFAR-10 89.5%), degrades with depth (ResNet-18 about 62% against
  93%), several times slower for the inference loop (Pinchetti et al. 2024 https://arxiv.org/abs/2407.01163 [V]).
- Equilibrium propagation: two phases (Scellier & Bengio 2017 https://doi.org/10.3389/fncom.2017.00024 [V-abs]);
  phases removed with oscillations (Laborieux & Zenke 2022 https://arxiv.org/abs/2209.00530 [V-abs]).
- Biology: mismatch responses in V1 layer 2/3 (Keller et al. 2012, Neuron
  https://doi.org/10.1016/j.neuron.2012.03.040 [V-abs]); evidence for dedicated error units is mixed (Mikulasch
  2023; Walsh et al. 2020 https://doi.org/10.1111/nyas.14321 [V-abs]). Both need a settling loop per input.

### B3. Layer-local objectives

- Forward-Forward (Hinton 2022 https://arxiv.org/abs/2212.13345 [V]): per-layer goodness up for real data, down for
  negative data; needs a negative pass and a source of negatives.
- Supervised local losses (Nøkland & Eidnes 2019 https://arxiv.org/abs/1901.06656 [V-abs]; Belilovsky et al. 2019
  https://arxiv.org/abs/1812.11446 [V-abs]): need labels and backprop inside auxiliary heads.
- GIM (Löwe et al. 2019 https://arxiv.org/abs/1905.11786 [V-abs]); **CLAPP** (Illing et al. 2021, NeurIPS): an
  online Hebbian rule with a dendritic prediction and a broadcast saccade/fixation signal standing in for
  negatives; 73.6% linear readout on STL-10. https://arxiv.org/abs/2010.08262 [V]
- **Hebbian + predictive** (Halvagal & Zenke 2023, Nat Neurosci): a BCM-like variance term, a temporal-prediction
  (slowness) term and decorrelation; layer-local, no negatives, works in spiking networks, reproduces Li & DiCarlo;
  layer-local linear readout 63.2% STL-10, 59.4% CIFAR-10. https://pmc.ncbi.nlm.nih.gov/articles/PMC10620089/ [V]
- Pure Hebbian: Krotov & Hopfield 2019 https://arxiv.org/abs/1806.10181 [V-abs]; Miconi 2021 (higher layers drift
  to simple features unless sparsified) https://arxiv.org/abs/2107.01729 [V-abs]; SoftHebb (Journé et al. 2023; no
  feedback, up to five layers; CIFAR-10 80.3%, ImageNet 27.3% linear readout) https://arxiv.org/abs/2209.11883
  [V-abs]
- Temporal contiguity: Földiák 1991 https://doi.org/10.1162/neco.1991.3.2.194 [V-abs]; Wiskott & Sejnowski 2002
  https://doi.org/10.1162/089976602317318938 [V-abs]; biology: Li & DiCarlo 2008, Science
  https://doi.org/10.1126/science.1160028 [V-abs]
- Negative benchmark: target propagation and feedback alignment fall well short on CIFAR and ImageNet (Bartunov et
  al. 2018 https://arxiv.org/abs/1807.04587 [V-abs]).

### B4. Three-factor rules

Frémaux & Gerstner 2016 https://doi.org/10.3389/fncir.2015.00085 [V-abs]; Gerstner et al. 2018 (seconds-long
eligibility traces) https://doi.org/10.3389/fncir.2018.00053 [V-abs]; Kuśmierz, Isomura & Toyoizumi 2017
https://doi.org/10.1016/j.conb.2017.08.020 [V-abs]; Bittner et al. 2017, Science (dendritic plateaus potentiate
inputs arriving seconds before or after, in one shot) https://doi.org/10.1126/science.aan3846 [V-abs]; e-prop
(Bellec et al. 2020) https://doi.org/10.1038/s41467-020-17236-y [V-abs]. A scalar global signal cannot assign
credit per neuron across stages: best used as a gate (novelty, saccade, surprise).

### B5. Label-free teaching signals in the brain

- One sense instructs another: the owl (Knudsen 2002); dark-reared cats' collicular neurons respond to each sense
  and almost never integrate (7 of 117) (Wallace et al. 2004 https://pmc.ncbi.nlm.nih.gov/articles/PMC6730167/
  [V]); the model counterpart, minimising disagreement between modality networks in place of labels (de Sa 1993,
  NIPS https://papers.neurips.cc/paper/1993/hash/e0ec453e28e061cc58ac43f91dc2f3f0-Abstract.html [V-abs]).
- Efference copy and reafference: Crapse & Sommer 2008 https://doi.org/10.1038/nrn2457 [V-abs]; cerebellum-like
  structures learn to predict and cancel self-generated input (Bell, Han & Sawtell 2008
  https://doi.org/10.1146/annurev.neuro.30.051606.094225 [V-abs]); motor-to-auditory cortex input learns to suppress
  movement-coupled sounds (Schneider et al. 2018, Nature https://doi.org/10.1038/s41586-018-0520-5 [V-abs]); V1
  mismatch responses need visuomotor-coupled rearing (Attinger, Wang & Keller 2017, Cell
  https://doi.org/10.1016/j.cell.2017.05.023 [V-abs]).
- These are the best-supported label-free targets in biology; working models built on them are small, none shown
  at CIFAR or ImageNet scale as the only signal for deep stages.

### B-ranking (online, no labels, no separate phases, units with dendrites)

1. **Dendritic prediction of somatic activity with a self-supervised target** (Urbanczik-Senn, the soma driven by
   the unit's own sense, the dendrite by another sense, an efference copy or the next moment). Meets all four,
   matches the cross-modal and reafference biology; unproven at depth.
2. Layer-local Hebbian + predictive plasticity (Halvagal & Zenke; CLAPP with a real saccade as the contrast gate).
3. Temporal-contiguity trace rules (the predictive term of 2 alone; needs something against collapse).
4. Soft competitive Hebbian (saturates at about five layers; no role for dendrites).
5. Three-factor gating with eligibility traces (a modulator of 1-3, not a credit signal).
6. Dendritic error microcircuits and burst rules (need a top-level target, specific interneuron wiring,
   near-symmetric feedback).
7. Predictive coding (a settling loop per input; depth-limited). 8. Equilibrium propagation, Forward-Forward.

## D. What follows for our design (2026-12-05 15:14)

### D1. What "deciding its own depth" is in a real brain

Read together, the three surveys say one thing we had not seen stated:

1. **Experience does not build new stages; it chooses and grows routes inside a scaffold that is larger than what
   ends up used.** Projections start exuberant and are pruned by activity; a direct route and a longer one exist
   side by side (ICC to tectum through ICX, and through the forebrain; retina to colliculus directly, and through
   cortex); the longer loop is recruited late, onto a shallow path that already works, and only with correlated
   experience; or it tutors and then lets go. No source shows experience inserting a new anatomical stage.
2. **Where learning sits is one stage back from the motor map, taught by the map.** In the owl the plastic stage
   is ICX; the tectum sends a topographic visual template back to it, point to point, gated by inhibition; new
   axons sprout inside the existing projection; the old circuit stays and is silenced, not erased.
3. **A neuron is not a point**: branches sum their own inputs nonlinearly, the owl's space cells multiply their two
   cues, and the dendrites' shape and the clustering of synapses on them follow activity.
4. **Time is depth**: recurrent excitation in the colliculus's own intermediate layers builds the burst that
   launches a movement; hard inputs take longer.
5. Measured in a whole brain (the fly larva): 3 to 6 synapses from sense to descending neuron, by about three
   path lengths per sense, 41% of neurons in loops.

And the literature's gap is ours to fill: **nobody has a learner with local rules that grows and prunes its own
wiring and reports its sensor-to-effector path length as a result**, let alone across sizes.

A caution for us: the language brain's "an area that stays surprised sprouts a child area" (organic/raw_brain.py,
organic/sprout.py) is a model without this evidence. The faithful form of the same idea is recruitment of a route
that already lies there, not the birth of an area.

### D2. Where the present head stands against this

| in the animal | in the head now |
|---|---|
| per-frequency cue channels (brainstem), each ambiguous alone | 16 bands, read by 32 direction cells with random fixed tuning |
| a plastic stage that combines across frequencies (ICX), then the map | none: the direction cells connect straight to the map's sites |
| the map teaches the stage before it, topographically, gated by inhibition | the same idea, one stage later: sight on the map teaches the cells-to-map weights by coincidence |
| old connections kept, silenced by inhibition; re-expressed later | old weights are overwritten |
| a second, non-topographic route in parallel | none |
| units with branches; cues multiplied | point units; cues added |
| superficial (visual) and deep (multisensory, motor) layers; recurrent burst | one sheet with competition |

So the head is right about *what teaches what* and wrong about *how many stages the signal crosses and what a unit
is*. Its one learned layer is the last hop of a path that in the animal has at least three.

### D3. Proposal: a grown sheet between senses and map, whose depth is measured, not set

Given (the genome's part; each with its source above):
- **Space.** Units have a place in a volume between the sensory surfaces (the ears' bands, the retina) and the
  motor map. Nothing says which layer a unit is in.
- **Birth order and exuberant wiring.** Units are born over time, in spatial order; each grows axons at random
  with a probability of connecting that falls with distance (Kaiser & Hilgetag; Goulas). This yields, at birth,
  many more routes than will be used: direct ones from the bands to the map (what the head has now), and routes
  through one, two or more intermediate units.
- **Units with branches.** Each unit has a few dendritic branches; inputs on a branch sum through a sigmoid,
  branches combine at the soma (Polsky; Poirazi & Mel), and inputs that arrive from "above" (nearer the map) land
  on a separate apical branch.
- **Local rules.** (a) the dendrite learns to predict its own soma (Urbanczik & Senn), the soma being driven from
  above by the map's topographic template when the eye has just found something (the instructive signal of the
  owl, gated by inhibition); (b) homeostatic structural plasticity: a unit that fires below its set-point grows
  synaptic elements, above it retracts them, free elements pair by distance (Butz & van Ooyen); (c) a synapse
  that is not used is silenced before it is removed, so an old route can be re-expressed (Zheng & Knudsen;
  Linkenhoker 2005); (d) temporal asymmetry in the rule, which prunes loops into chains (Kozloski & Cecchi).
- **Recurrence** on the map as now (competition, burst), with the time to a decision recorded.

Not given: which routes survive, how many synapses the surviving path from an ear to a neck muscle crosses, what
an intermediate unit comes to code, whether the direct route is kept.

**The measure** (C-b): the cascade of the larva study run on the head's own wiring at fixed ages: for each
effector, the shortest and the typical number of synapses from each sense, weighted by strength; the share of
units in loops; the settling time. Reported beside focus time, over the life and across sizes: the size ladder
then has a second axis, *depth grown*, that nobody has reported.

**What would count as the learner deciding** (stated before running):
- In the present room, where the direct route suffices (it does: 108 units are enough), the longer routes should
  be pruned or stay weak: depth near one. If they are not, the pruning is not doing its work.
- Make one band ambiguous alone, as in the animal (phase ambiguity across frequencies; or give the ears a
  vertical asymmetry so that height can only be read by combining bands), and the route through combining units
  should win: depth two or more, with no line of code changed.
- With the ears swapped, the change should sit in the stage before the map, the old route silenced and kept: a
  second swap back should be faster than the first learning (the owl's result).
- If depth comes out the same whatever the task, it was set by the scaffold, not decided, and we say so.

**Organic check.** Nothing above names the task or a target; the only teacher is the one the head already has
(sight on the map), now reaching one stage further back, as in the owl. What is hand-set is the scaffold's extent
(how deep a path *can* be), as a genome sets it; that bound has to be stated with every result, and varied.

**Honest limits.** Depth inside the neuron and depth in time are parts of this proposal that the literature
supports only as mechanisms, not as "deep learning that works"; rank 1 of part B is unproven beyond one or two
stages. This may not learn through more than two stages. That would be a finding about the biology's own way,
not a reason to fall back to one layer.

### D4. Order of work

1. The cascade measure on the present head (depth 1 by construction: the check of the measuring tool).
2. The scaffold with point units and the present coincidence rule, pruning only: does the head keep the direct
   route in this room? (cheap; isolates exuberance-and-pruning from everything else)
3. Units with branches and the dendritic prediction rule; the map's template reaching back.
4. The task that needs combining (ambiguous bands; ear asymmetry for height), and the swap with re-expression.
5. Sizes: depth grown against units, beside focus time against units.

### D5. Step 1 done: the measure, on the present head (2026-12-05 15:24)

organic/depth.py (the larva study's signal cascade on a learner's own wiring; each projection scaled to its own
strongest weight, connections under 2% of a unit's strongest input not counted) and experiments/orient_depth.py,
on kept heads of the standard life:

| head | ear to eye motor | ear to neck motor | retina to eye motor | retina to neck motor | nodes in loops |
|---|---|---|---|---|---|
| newborn | no route | no route | 2 | 3 | 0.03 |
| adult, life 0 | 3 | 4 | 2 | 3 | 0.46 |
| adult, life 1 | 3 | 4 | 2 | 3 | 0.46 |
| adult, life 2 | 3 | 4 | 2 | 3 | 0.46 |

(synapses crossed; of the ear's three to the eye, two are learned: direction cells to map, map to motor.) The tool
reads what the construction says, which was the check. Two things worth keeping: the newborn has **no route** from
its ears to any muscle, and the adult has one: in the cascade's terms the life grew that path (inside a projection
that was there from birth with all its weights at zero); and the loops (map, motor units and the traces of the
head's own commands) close only when the head has learned what its movements do to its picture. The larva's 3 to 6
synapses and 41% in loops are in the same range, which says only that the head is not absurdly shallow in hops; its
stages are fixed by us, and that is what the next steps change.

### D6. Step 2 started: more routes than will be used, and pruning (2026-12-05 16:28)

organic/orient.py `grow_scaffold` (SCAFFOLD=n in experiments/orient_gaze.py). Given: a place for every unit
(direction cells at depth 0, the map's sites at depth 1 each at its column, 64 units of no assigned stage scattered
between); axons that grow away from the ears and connect with probability exp(-d / 1.5); so the head is born with
the direct projection it always had (2,277 of its 5,120 possible synapses, by the distance rule) and with 1,131
synapses from direction cells to the units between, 1,250 among those units (onward only), and 5,654 from them to
the sites. The units between are point units with random inborn weights and a threshold that keeps each active a
fifth of the time. Learned by the head's one rule (what is seen changing while something sounds): every synapse
onto a site, whichever route it ends; a site's inputs are held to one norm together, so routes compete for it.
Pruned: a synapse onto a site under 2% of that site's strongest input for five minutes; a unit left with no output
dies with its inputs. Read at the end: synapses and units left, weight on the sites by route, the cascade's depth
from the ear, and the adult examined in the dark with the direct route cut and with the route through the units
between cut.

Stated before the lives end: in this room the direct route is enough (108 units do it), so if pruning decides
anything the routes through the units between should thin out or carry little, and cutting them should cost little.
If instead both routes carry the behaviour, or the longer one takes over, the head is deeper than it needs to be
and the reason has to be found (my reading beforehand: the units between are random mixtures of random mixtures,
no better informed than the direction cells, and there are more synapses from them, 5,654 against 2,277, so the
norm they share may hand them the larger part without their being any use). Controls: the same life with pruning
and no units between (SCAFFOLD=0: the thinned direct projection alone), and the standard head (0.27-0.31 in the
dark). Lives: `organic-gaze-scaf-s0..2` (out/bench/orient_gaze_scaf64_s*.log, then scaf0).

A first seven-minute smoke life is not a result (its line in out/bench/orient_gaze.jsonl, written 16:23 with
"scaffold born" and 666 talk steps an exam, is to be ignored, as are two shorter ones after it).

### D7. Step 2, first result: the longer route is thinned and is redundant, and it is not removed (2026-12-05 17:34)

Three lives with the scaffold (64 units between, lam 1.5; `organic-gaze-scaf-s0..2`):

| life | dark / control | direct synapses, born → left | units-between-to-map synapses, born → left | units between alive | weight on the sites: direct / through the units | dark with the direct route cut | dark with the other route cut |
|---|---|---|---|---|---|---|---|
| 0 | 0.27 / 0.06 | 2,277 → 1,906 | 5,654 → 2,224 | 64 of 64 | 7.6 / 14.9 | 0.22 | 0.27 |
| 1 | 0.26 / 0.08 | 2,207 → 1,960 | 5,659 → 2,159 | 64 of 64 | 6.2 / 11.6 | 0.16 | 0.32 |
| 2 | 0.29 / 0.12 | 2,247 → 2,083 | 5,702 → 1,718 | 64 of 64 | 7.2 / 9.9 | 0.16 | 0.27 |

- The head orients as the standard one does (0.26-0.29 in the dark; the standard 0.27-0.31).
- Pruning acted unevenly, as expected: the longer route lost 61 to 70% of its synapses onto the sites, the direct
  route 7 to 16%; nearly all of it in the first ten minutes with sound. No unit between died.
- **The behaviour rides on the direct route**: with the route through the units between cut, nothing is lost (0.27,
  0.32, 0.27); with the direct route cut, a weaker orienting is left (0.22, 0.16, 0.16; controls 0.06-0.12). The
  longer route learned a poorer copy of the same thing and adds nothing while the direct one is there.
- **And yet it holds the larger weight** (10 to 15 against 6 to 8), as feared beforehand: more numerous synapses
  under a shared norm. Weight on a site is not use.
- By the cascade the head now has two path lengths from the ear to the eye's motor (3 synapses, and 4 or more
  through the units between); the typical path to the effectors is 4.7 synapses against 3.85 in the standard head.
  That number went up without anything being gained: **the measure counts wiring, not use**, and has to be read
  beside the route-cut exams (or weighted by them).

So in this room the head keeps the direct route for its behaviour, which was the prediction, and it does not get
rid of a redundant route, which was not. Two readings, to be settled by the literature before anything is changed
(a search is running): (1) nothing here makes a synapse or a unit cost anything, so nothing removes what is merely
useless; in an animal upkeep is paid in energy and in competition for the target's support; (2) animals do keep
redundant routes (the owl still orients, slowly, without its tectum), so removal may be the wrong expectation and
the right question is what each kept route is good for. The control with pruning and no units between is running.

## E. What decides which synapses, axons and units are kept (survey of 2026-12-05 17:38, after D7)

(Tags as above; the agent read abstracts through Europe PMC where pages were blocked.)

### E1. Activity-dependent elimination: what is compared

- *Neuromuscular junction.* Relative, not absolute, activity decides: with one of two inputs to a fibre silenced the
  stronger is strongly favoured (Buffelli et al. 2003, Nature, doi:10.1038/nature01844 [V-abs]); a silent terminal
  persists if all its competitors at that endplate are silent too (Lee 2019, Neurosci Lett,
  https://pmc.ncbi.nlm.nih.gov/articles/PMC7144835 [V]). Blocking part of a junction removes the silenced sites;
  blocking all of it removes nothing (Balice-Gordon & Lichtman 1994, Nature, doi:10.1038/372519a0 [V-abs]). Timing
  at equal spike counts: offsets of 25 ms or more give elimination, synchrony (20 ms or less) prevents it (Favero,
  Busetto & Cangiano 2012, PNAS, doi:10.1073/pnas.1201147109 [V-abs]). proBDNF (through p75) speeds elimination,
  mature BDNF slows it (Je et al. 2013, J Neurosci, doi:10.1523/jneurosci.0163-13.2013 [V-abs]). The contest is
  reversible: a losing axon regrows into sites vacated when the stronger is removed (Turney & Lichtman 2012, PLoS
  Biol, doi:10.1371/journal.pbio.1001352 [V-abs]).
- *Climbing fibre to Purkinje cell.* One of more than five similar fibres is strengthened, only the winner moves
  onto the dendrite, the rest are removed in two phases, the later needing parallel-fibre input; retrograde signals
  split into "keep" and "remove" (Kano & Watanabe 2019, F1000Research,
  https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6662676/ [V]). Differences in strength widen before any removal
  (Hashimoto & Kano 2003, Neuron, doi:10.1016/s0896-6273(03)00298-8 [V-abs]). **The winner is the input firing
  closest in time to the cell's own output** (Kawamura et al. 2013, Nat Commun, doi:10.1038/ncomms3732 [V-abs]).
- *Retinogeniculate.* More than 20 inputs fall to 1-3 in three weeks, survivors strengthening about 50-fold (Chen &
  Regehr 2000, Neuron, doi:10.1016/s0896-6273(00)00166-5 [V-abs]); spontaneous activity drives the main pruning,
  vision maintains it, and late dark rearing reverses it (Hooks & Chen 2006, Neuron,
  doi:10.1016/j.neuron.2006.07.007 [V-abs]). The rule is burst coincidence within about 1 s (Butts, Kanold & Shatz
  2007, PLoS Biol, doi:10.1371/journal.pbio.0050061 [V-abs]).
- *Glia and complement.* Microglia engulf the relatively weaker eye's inputs (Schafer et al. 2012, Neuron,
  https://pmc.ncbi.nlm.nih.gov/articles/PMC3528177 [V]; Stevens et al. 2007, Cell, doi:10.1016/j.cell.2007.10.036
  [V-abs]).
- *Cortex.* Synapses out of sync with neighbours within 12 µm are depressed through proBDNF/p75 (Winnubst et al.
  2015, Neuron, doi:10.1016/j.neuron.2015.06.029 [V-abs]); spines compete for cadherin/catenin (Bian et al. 2015,
  Cell, doi:10.1016/j.cell.2015.07.018 [V-abs]).

### E2. Limited trophic support

- Axons compete for target-released neurotrophin (van Ooyen & Willshaw 1999, Proc R Soc B,
  doi:10.1098/rspb.1999.0719 [V-abs]); as a consumer-resource system, **spatial separation on the dendrite permits
  coexistence, and inputs using different factors coexist while same-type inputs exclude each other** (van Ooyen &
  Willshaw 2000, J Theor Biol, doi:10.1006/jtbi.2000.2114 [V-abs]).
- **Hebbian learning plus competition for a limited factor segregates inputs without weight normalisation**; excess
  factor abolishes competition (Harris, Ermentrout & Small 1997, PNAS, doi:10.1073/pnas.94.18.9944 [V-abs];
  Elliott & Shadbolt 1998, Neural Comput, doi:10.1162/089976698300016927 [V-abs]).
- Neuron death around target contact reaches 50% in several ganglia, but most CNS neurons do not follow the
  neurotrophic theory: their survival depends on activity and afferent input (Dekkers, Nikoletopoulou & Barde 2013,
  J Cell Biol, doi:10.1083/jcb.201306136 [V]); the excitatory input received predicts which cortical interneurons
  survive (Wong et al. 2018, Nature, doi:10.1038/s41586-018-0139-6 [V-abs]).

### E3. Energy and wiring cost

- Signalling budget of rodent grey matter: action potentials 47%, postsynaptic glutamate effects 34% (Attwell &
  Laughlin 2001, JCBFM, doi:10.1097/00004647-200110000-00001 [V-abs]); most brain energy goes to synapses (Harris,
  Jolivet & Attwell 2012, Neuron, doi:10.1016/j.neuron.2012.08.019 [V-abs]).
- **Consolidation is the costly step**: long-term memory lowers stress resistance in flies (Mery & Kawecki 2005,
  Science, doi:10.1126/science.1111331 [V-abs]); starved flies switch it off and forcing it shortens survival
  (Plaçais & Preat 2013, Science, doi:10.1126/science.1226018 [V-abs]).
- Metabolic gating: AMPK under energy stress blocks late LTP (Potter et al. 2010, PLoS One,
  doi:10.1371/journal.pone.0008996 [V-abs]); **astrocyte lactate is needed for long-term memory and LTP
  maintenance, not short-term memory** (Suzuki et al. 2011, Cell, doi:10.1016/j.cell.2011.02.018 [V-abs]); food
  restriction lowers AMPA conductance, saving 29% of synaptic ATP and broadening tuning by 32% (Padamsey et al.
  2022, Neuron, doi:10.1016/j.neuron.2021.10.024 [V-abs]).
- Models: caching changes in a cheap transient form and consolidating at a threshold saves energy several-fold (Li
  & van Rossum 2020, eLife, https://pmc.ncbi.nlm.nih.gov/articles/PMC7082127 [V]). Counterweight: plasticity costs
  about 4-11% of transmission energy (Karbowski 2019, J Neurophysiol, doi:10.1152/jn.00092.2019 [V-abs]).
- **No direct evidence was found that local energy state gates pruning itself**: the evidence is for
  consolidation, conductance and stabilisation.

### E4. Redundancy and degeneracy

- Degeneracy (different structures, same function) is ubiquitous and a product of selection (Edelman & Gally 2001,
  PNAS, doi:10.1073/pnas.231499798 [V-abs]).
- Owl: tectal inactivation impairs orienting; response probability and latency recover within 2 weeks by the
  forebrain route, the undershoot stays at least 12 weeks (Knudsen, Knudsen & Masino 1993, J Neurosci,
  doi:10.1523/jneurosci.13-07-02837.1993 [V-abs]). Monkey: a frontal-eye-field lesion recovers in 2-4 weeks, a
  collicular lesion leaves lasting modest deficits, both together are devastating (Schiller, True & Conway 1980, J
  Neurophysiol, doi:10.1152/jn.1980.44.6.1175 [V-abs]).
- A route can become dispensable and stay (Kawai et al. 2015). Apparently redundant connections speed learning, up
  to a size set by synaptic noise (Raman, Rotondo & O'Leary 2019, PNAS, doi:10.1073/pnas.1813416116 [V-abs]).

### E5. Silencing versus removal

- Silent synapses have NMDA and no AMPA receptors (Kerchner & Nicoll 2008, Nat Rev Neurosci, doi:10.1038/nrn2501
  [V-abs]); in adult mouse visual cortex about 25% of synapses are silent, on filopodia, and Hebbian pairing
  unsilences them (Vardalaki, Chung & Harnett 2022, Nature, doi:10.1038/s41586-022-05483-6 [V-abs]). The owl's old
  map stays, inhibited (Zheng & Knudsen 1999), and supports re-adaptation in the adult (Linkenhoker et al. 2005);
  spines added in a first deprivation persist and speed a second (Hofer et al. 2009, Nature,
  doi:10.1038/nature07487 [V-abs]). What decides between silencing and removal is not settled: removal clusters in
  developmental windows, disuse outside them gives silencing with the structure kept.

### E-conclusions, and what they say about D7

- **The step-2 head did what an animal would be expected to do, and my prediction was the wrong one.** Removal of a
  weaker input is documented for same-type inputs competing on one cell for one resource, with decorrelated
  activity, in early windows. Two routes that carry the same signal are correlated; correlated inputs are spared.
  At the level of systems, parallel orienting routes persist (owl, monkey) and a dispensable one stays. The route
  through the units between, weaker and able to carry a poorer orienting alone, is the owl's forebrain route in
  small. The test of it is the animal's: lesion the direct route and see whether the other takes over **with
  time** (here it was only examined at once: 0.16-0.22).
- The form of the pruning rule (relative to the strongest input at the same target, never an absolute level) is the
  documented one. What the head lacks: (1) a finite supply at each target, taken up in proportion to strength times
  coincidence, in place of the free normalisation (Harris, Ermentrout & Small); (2) upkeep, so that a synapse
  taking up less than it costs shrinks; (3) a silent state between active and removed; (4) time: a signal through
  one more unit arrives later, and it is coincidence with the target's own output that picks winners (Kawamura
  2013): the head's units have no conduction delay, so a longer route pays nothing for being longer; (5) a unit's
  survival tied to the input it receives, not only to its outputs.
- On Kris's question of what became of lactate and pain: the place biology gives metabolic state is in gating
  *consolidation* (lactate for long-term, not short-term, memory; AMPK), and no evidence was found that it gates
  pruning. So the body's cost belongs in the head as a gate on making changes lasting, not as a pruning knife.

### D8. Order of work, revised (2026-12-05 17:39)

1. (done) the measure. 2. (done, control running) exuberant routes and pruning.
3. Time and supply: one step of delay a synapse crossed; a finite supply at each site, taken up by strength times
   coincidence with the site's own activity; upkeep; a silent state. Then the same three lives: does the delayed
   route still hold its share? (the measure of depth read with the route-cut exams beside it)
4. The lesion as in the animal: cut the direct route of an adult and let it live: does the longer route take over,
   and how fast (exams at fixed ages)?
5. Units with branches and the dendritic rule; the map's template reaching one stage back (old step 3).
6. A task that needs combining (old step 4), then sizes (old step 5).
7. Metabolic state as a gate on consolidation (the body's signals of organic/body.py), with a cheap transient form
   of each change and a costly lasting one.

### D9. Steps 3 and 4 started (2026-12-05 17:56)

*The lesion with time* (experiments/orient_depth_lesion.py; `organic-depth-lesion-s0..2`): each of the three adults
grown with the scaffold has its direct projection destroyed for good and lives on an hour with eyes and ears; dark
exams before, at once, at 10, 30 and 60 minutes, and a control at the end; then, from the same kept adult, the
other route destroyed instead. Expected from the owl: the route left takes over, not wholly. Stated before: at once
0.16-0.22 (seen in D7); if sight goes on teaching the units-between-to-map synapses with the direct ones gone, it
should rise; if it does not rise, those synapses were held down by the shared norm and not by lack of teaching.

*Supply, delay, silence* (organic/orient.py grow_scaffold; `organic-gaze-scaf3-s0..2`, after the control lives):
the same life with (a) a finite supply at each site, the summed strength of its working synapses bounded at 0.05
(scarce: the grown adults' sites held 0.09-0.12 at the median, 0.2-0.24 at the ninth decile) and then at 0.1 (near
what they held unbounded); (b) 10 ms lost at each synapse more than the direct route crosses (a blend of this
step's signal and the last one's, the head's step being 50 ms); (c) weak synapses silenced, not removed, still
taught, back if they grow, removed after 30 minutes silent. Expected from Harris, Ermentrout & Small and Elliott &
Shadbolt: with scarce supply the routes should segregate site by site (a site held by one route or the other),
with plenty they should coexist as in D7; from the coincidence literature: correlated inputs are spared, so the
longer route should keep sites even when supply is scarce, and 10 ms of delay inside a 50 ms step should change
little. What would surprise: the longer route taking over the behaviour.

### D10. The control and the lesion: the longer route adds nothing and does not take over (2026-12-05 18:52)

*Pruning with no units between* (`SCAFFOLD=0`: the thinned direct projection alone; three lives): dark 0.28, 0.31,
0.28 (controls 0.08, 0.10, 0.11); 2,067 to 2,191 direct synapses left of about 2,250. As good as the head with the
units between (0.27, 0.26, 0.29) or a little better, and as the standard head (0.27-0.31) with fewer than half its
synapses. **The 64 units between added nothing to the behaviour.**

*The direct route destroyed in the adult, then an hour of life* (`organic-depth-lesion-s0..2`; dark):

| life | before | at once | 10 min | 30 min | weight on the route left: at 10, at 30 min |
|---|---|---|---|---|---|
| 0 | 0.27 | 0.22 | 0.22 | 0.22 | 17.2, 19.6 |
| 1 | 0.26 | 0.16 | 0.13 | 0.17 | 13.7, 16.6 |
| 2 | 0.29 | 0.15 | 0.19 | 0.16 | 11.2, 13.8 |

(the 60-minute exam and the control are to come.) **The route left does not take over.** Its synapses onto the
sites go on being taught and grow by a third or more in half an hour, and the gaze stays where the lesion put it.
So what limits that route is not teaching at the map: it is what the units between tell the map. They are random
mixtures of the direction cells behind fixed thresholds; no synapse into them ever learns. The owl's second route
recovers because it is a pathway with its own tuning; ours is noise that a teacher at the far end can only read as
well as it is written.

**What this settles for the design.** More routes and pruning, with the head's one rule at the last synapse only,
does not grow useful depth: the last synapse reads a stage it cannot shape. Depth needs learning at the synapses
*into* the units between, which is the owl's arrangement (the stage before the map is the plastic one, taught by the
map's template) and the dendritic rule of part B. Steps 3 (supply, delay, silence) will run as queued and say how
the routes share the sites; the step that can make a second stage worth having is the one D8 lists fifth, and it
moves up: next to build.

*The lesion's last exams (19:00)*: at 60 minutes 0.10, 0.16, 0.13 (controls at the end 0.08, 0.07, 0.08), with the
weight on the route left still growing (22, 18, 16). An hour of teaching at the last synapse made the route left no
better, and in one life worse (0.22 at once, 0.10 at an hour). The lesion of the other route was stopped after its
first exam (cutting it at once had cost nothing, D7), to free the machine for D11.

### D11. The stage before the map is taught (2026-12-05 19:08; running)

organic/orient.py grow_scaffold `teach` (SCAFFOLD_TEACH=1). The units between become two-compartment units
(Urbanczik & Senn 2014): a dendrite that sums what comes from the ears' side and alone decides what the unit sends
on, and a soma that the map's template also reaches. The template is what the head already uses to teach the last
synapse (the sharpened place where something was seen changing while something sounded), sent back along axons
from the sites that follow the same distance rule with a short reach (0.25), so each unit hears mostly from the
sites of its own column, as the owl's tectum writes point to point into the stage before it. Every synapse on a
dendrite changes by its own input times (what the template says at the soma minus what the dendrite said). No
label, no reward, nothing but the two ends of the synapse and the unit's own two compartments. A rate has a ceiling
of 1 (without one the taught chain of units ran away on the first try). Everything else as in step 2 (no supply
bound, no delay, pruning that removes), to change one thing.

Stated before the lives end: (1) with the direct route cut at once, the taught route should carry more than the
untaught one did (0.16-0.22), because the units between are now tuned to places; (2) after a lesion of the direct
route it should hold or recover, where the untaught one sank to 0.10-0.16; (3) whether the whole head does better
than the direct route alone (0.28-0.31) is open: the taught stage is a second layer over the same 32 cells, and
there may be nothing in this room that a second layer can tell and a first cannot. If (1) and (2) fail, the rule or
the template is at fault, to be read in the units' tuning before anything is changed. Lives:
`organic-gaze-scafteach-s0..2` (the life, then the lesion with time; out/bench/orient_gaze_scafTeach_s*.log,
orient_depth_lesion_teach_direct_s*.log).

### D12. Supply, the taught stage, and why neither helped: there is nothing more in these ears to read (2026-12-05 20:26)

*A scarce supply at each site* (0.05, with 10 ms a synapse and silent synapses; `organic-gaze-scaf3`, three lives):
dark 0.18, 0.17, 0.23 (controls 0.06, 0.06, 0.11), **worse than without a bound** (0.27, 0.26, 0.29); with the route
through the units between cut, 0.29, 0.29, 0.24: back to the usual level; with the direct route cut, 0.10, 0.09,
0.18. 1,642-1,681 of the longer route's 5,654 synapses onto the sites went silent, 50-60 of the direct route's
2,250. The bound did make the routes compete, and the wrong one took the larger share (weight 5.1-5.5 against 2.4):
supply taken up in proportion to strength alone favours the route with more synapses, not the better informed one.
The rule in the literature is uptake by strength *times coincidence with the target's own activity*; mine left the
second factor out, and this is what leaving it out does. (The plentiful supply, 0.1, is still running.)

*The stage before the map, taught* (D11; three lives): dark 0.28, 0.21, 0.22 (controls 0.07, 0.07, 0.10); with the
taught route cut 0.27, 0.25, 0.27; with the direct route cut 0.13, 0.11, 0.16 (untaught: 0.22, 0.16, 0.16); after
the direct route's lesion 0.14, 0.12, 0.15 at once and 0.10, 0.12, 0.13 at thirty minutes. Both things said
beforehand failed: the taught route carries less alone than the untaught one, and it does not recover.

*Read in the units* (experiments/orient_depth_probe.py; a kept adult hears a room with its eye and neck held):
each route alone, the side right and the correlation of its strongest column with the talker's place: direct 0.67-
0.79 and 0.49-0.60; through untaught units 0.56-0.67 and 0.29-0.36; through taught units 0.56-0.66 and 0.18-0.37.
Of a taught unit's dendrite, 4 to 8% of the variance follows the talker's place (untaught 1 to 3%), and a unit's
best place is not the place of its column (r 0.03, 0.13, 0.30): the template wrote no map into them.

*Why* (out/tmp/probe_bound.py, the same moments; ridge regression, a third held out): the talker's place can be
read linearly from the 32 direction cells with R² 0.51, from the 16 bands themselves 0.49, from the units'
dendrites 0.52. A place field (8 degrees wide), which is what a site needs, with R² 0.30 at 30 degrees to a side,
0.15 at 15, **0.12 straight ahead**; adding the cells' squares changes nothing (0.30, 0.14, 0.12), and the units'
dendrites give the same (0.29, 0.15, 0.12). **The second stage had nothing to find.** Two cardioids' level
difference in 16 bands says which side and roughly how far; no stage over it, taught by any rule, can say more.
The head's hearing is poorest straight ahead, which is where the gaze has to stay once it has arrived.

*What the ears could give* (out/tmp/probe_itd.py; the same room, places within 60 degrees of the head's front):
the timing between the ears, as coincidence at 13 delays in each band (the cross-correlation of the band at that
lag). A place field straight ahead read linearly: **from levels 0.00, from coincidence cells 0.64**; at 30 degrees
0.18-0.20 against 0.33-0.36. (The place as a number: levels 0.64, coincidence 0.48, both 0.68: levels are good at
"how far to the side", timing at "exactly here".) A second stage over the coincidence cells (300 random rectified
mixtures; or the sum across bands at each delay) adds nothing to the linear read (0.67 and 0.61 against 0.64).

**What this says about depth, plainly.** For turning toward a voice, with ears like these or with ears that give
timing, one learned stage onto a map that competes is enough, and a head given the means to grow more keeps its
behaviour on the one stage (D7, D10). The animal's four or five stations between cochlea and tectum are how
neurons get from pressure at two eardrums to "coincidence at a delay in a band"; our head is handed that as its
"ears" (and, until now, was handed less than that: levels only). So the honest account of today is: the
architecture was given the means to deepen itself, by three rules from the literature, and in this task it did
not, and measured against what is in its input it was right not to. Depth has to be looked for where the input
holds something a single stage cannot read: on the rungs after this one (who is talking; which of two moving
things makes the sound; where a sound is in height from the shape of its spectrum). And the scaffold, the measure,
the lesion and the probe are the instruments for it.

**What follows now**: the ears. organic/sim_room.py `ear_code`: "owl" (13 coincidence cells a band at delays
across the head's width, the same in every band; 208 cells) and "mammal" (two broadly tuned cells a band, one for
each side, best delay an eighth of the band's period: the hemispheric code; 32 cells), beside the cells of level.
Given, as the brainstem is; the map learns from them by the same rule. Lives running: `organic-gaze-ears-s0..2`
(EARS=owl, then EARS=mammal). Stated before: the owl's code should raise the gaze on the talker in the dark, most
of all in staying on a talker once found, toward the classical controller's level (0.38-0.49), which is built on
the same timing; the mammal's code, being two broad cells a band, should add less. If the owl's code does not
help, the map's own grain (3.75 degrees a site, read as two rows) or the body is the limit, as the gap analysis
suggested for two adults of three.

### D13. The owl's ears do not raise orienting; the rest of the day's readings (2026-12-05 21:15)

- *Ears with timing, the owl's code* (three lives): dark 0.30, 0.28, 0.28 (controls 0.06, 0.08, 0.11); the sound's
  map read directly, side right 0.74, 0.69, 0.84, r with the talker's place 0.56, 0.48, 0.72. **No better than with
  levels alone** (0.27-0.31; side 0.71-0.87). What was said beforehand for this case: then the limit is the map or
  the body. The first thing to rule out is ours: the sound's map is written in the eye's coordinates while the ears
  sit on the head, and the eye wanders up to 26 degrees in its orbit; a place code cannot be sharper than that
  wander unless the eye's place is taken into account, and the bound of D12 was measured from the head. With ears
  that could not tell places apart this did not matter (the head-centred map gave the same as the eye-centred one
  this morning); with ears that can, it may be the whole of it. Running: the owl's ears with the map kept in the
  head's coordinates (`organic-gaze-earshc-s0..2`, HEAD_CENTRED=1). The mammal's code is running too.
- *A plentiful supply* (0.1): dark 0.24, 0.19, 0.25; with the route through the units between cut 0.24, 0.26, 0.31;
  with the direct cut 0.20, 0.05, 0.19. A milder form of the scarce case: sharing by strength alone costs.
- *The taught head's lesion, at an hour*: 0.15, 0.18, 0.13 (controls 0.07, 0.11, 0.10). No recovery.

### D14. Ears with timing: a small rise only with the map in the head's coordinates (2026-12-05 22:02)

| ears | the sound's map in | dark / control, three lives | both senses |
|---|---|---|---|
| levels (as before) | the eye's coordinates | 0.27-0.31 / 0.06-0.13 (six lives) | 0.28-0.33 |
| levels | the head's | 0.27-0.29 / 0.07-0.14 (six lives) | |
| + the owl's code (13 delays a band) | the eye's | 0.30 / 0.06, 0.28 / 0.08, 0.28 / 0.11 | 0.28, 0.31, 0.29 |
| + the mammal's code (two cells a band) | the eye's | 0.29 / 0.08, 0.31 / 0.09, 0.28 / 0.13 | 0.32, 0.35, 0.30 |
| + the owl's code | the head's | **0.33 / 0.08, 0.36 / 0.08, 0.28 / 0.15** | 0.33, 0.38, 0.31 |

With the map in the eye's coordinates timing adds nothing, in either code. With the map in the head's coordinates
and the owl's code two lives of three are the highest this head has reached in the dark (0.33, 0.36) and the third
is where it was (0.28, with the highest control, 0.15). A rise of about 0.03 on the mean over three lives is a
hint, not a result: three more lives are running (`organic-gaze-owlhc-s3..5`), and the mammal's code with the
head's coordinates (`organic-gaze-mammalhc-s0..2`). It is far from what the input allows (D12) and from the
classical controller (0.38-0.49). The sound's map read directly is no sharper with timing (r with the talker's
place 0.5-0.7 in every row), so the ears' better signal is not reaching the map as written: the next reading is of
the map's teaching itself (what sight writes against what the ears say at that moment), on a kept adult.

### D15. What limits the sound's map is its teacher (2026-12-05 22:12)

Read on two kept adults with the owl's ears and the head-centred map (out/tmp/probe_teach.py; voices within 60
degrees of the head's front; a third of the moments held out). The share of moments in which the map's strongest
column is within 15 degrees of the talker (the behaviour's own criterion), and the correlation with the talker's
place:

| what reads the cells | within 15 degrees | r |
|---|---|---|
| a column at random | 0.24 | 0.00 |
| the adult's own map (taught by sight in its life) | 0.58, 0.54 | 0.71, 0.65 |
| the same rule, taught by the talker's true place | 0.72, 0.70 | 0.77, 0.77 |
| that, from the cells of level only | 0.62, 0.57 | 0.77, 0.75 |
| that, from the coincidence cells only | 0.67, 0.63 | 0.58, 0.53 |
| ridge regression to place fields (what the cells allow) | 0.77, 0.79 | 0.79, 0.79 |

Three steps down from what the cells allow: the head's rule (weights summed where the teacher points, a column
held to one norm) loses 0.05-0.09 against a regression; **the head's teacher loses 0.14-0.16 against a true one**;
and timing is worth 0.10-0.13 over levels when the teacher is true (0.72 against 0.62), which a poor teacher
mostly throws away. So the order of what to mend is: the teacher first, then the ears, and the rule last; and
depth nowhere.

The teacher is "the strongest change in view while something sounds". In a room where three people walk and one
talks, that is often someone walking (the reading of 2026-12-03, in real rooms; "only spatiotemporally concordant
pairs instruct", Xu et al. 2012). A teacher by synchrony (what is seen teaches where its change rises and falls
with the sound's level over the last second) was tried on 2026-12-03 in real rooms and gave nothing, under motion
detectors we now know were faulty, and written in the eye's coordinates, where a second of covariance is smeared
by every saccade. Tried again here with the mended head, in the head's columns (organic/gaze_head.py; BIND=sync):
`organic-gaze-sync-s0..2`, with the owl's ears and then with levels only. Stated before: if the teacher is the
limit, the map's "within 15 degrees" should rise toward 0.7 and the gaze on the talker in the dark with it; if
synchrony picks no better than the strongest change (the talkers here only nod while they talk), nothing changes
and the teacher's choice has to be read moment by moment.

### D16. The teacher, read moment by moment; three mends running (2026-12-05 23:30)

*More lives of the ears with timing* (head-centred map; dark / control): the owl's code on seeds 3-5: 0.35 / 0.09,
0.29 / 0.13, 0.29 / 0.09; with the first three (0.33, 0.36, 0.28) six lives average 0.32 against 0.28 for levels
with the same map: three lives at 0.33-0.36, three at 0.28-0.29. The mammal's code: 0.27 / 0.07, 0.30 / 0.08, 0.33
/ 0.12. A small gain from the owl's code, in half the lives.

*The teacher by synchrony, first form* (D15): much worse, 0.16, 0.14, 0.16 in the dark (controls 0.08-0.11), the
sound's map at chance (side right 0.54-0.59). Read moment by moment on two adults (out/tmp/probe_teacher.py): it
taught four to nine times as often as the strongest change does and pointed at the talker in 0.26 and 0.16 of its
lessons (the strongest change: 0.44 and 0.55), at nobody in 0.64-0.71. Two causes found: its gate let anything
through, and **there was nothing in this world for it to find**: the talkers' heads bobbed 2 cm at 4 Hz whatever
they were saying, so nothing seen went up and down with the voice.

*The strongest-change teacher, read* (out/tmp/probe_teacher2.py; two adults, 15 minutes each): the map gets a
lesson on 2-3% of steps (300-500 in 15 minutes). The taught column is within 10 degrees of some person in 0.68-0.71
of lessons and within 20 in 0.9: it points at people. At the talker (within 10 degrees) in 0.43 and 0.56; more
than 20 degrees from the talker in 0.37: it is teaching the place of someone walking. And 40-45% of lessons fall
while the neck is still coasting after a move (the gate was on the neck's command, not on the turn it feels),
where the talker is hit 0.35 and 0.53 of the time against 0.50 and 0.60 with the neck at rest.

*Three mends, each from the reading, running on three seeds* (`organic-gaze-teacher-s0..2`; the owl's ears and
the head-centred map throughout): **A** no lesson while the neck feels itself turning (`teach_still`); **B** A in
a world whose talkers move with their voice's loudness (organic/sim_room.py WORLD "voice": 3 cm with the envelope
of the last tenth of a second, as mouths and heads do; a change to the world, said as such); **C** B taught by
synchrony (its gate now asks that one place stand out among the columns, and it starts over when the neck moves).
Stated before: A should raise the map a little (fewer, cleaner lessons); B alone should change little (the
strongest change is still often a walker); C is the test of whether a teacher that asks "what moves with the
sound" finds the talker when the world gives it the means: the map's "within 15 degrees" toward 0.7, and the gaze
on the talker with it. If C is no better than A, synchrony over a second is too slow a measure against walkers
and the next reading is of what the covariance picks.

### D16, read (2026-12-06 00:54): none of the three mends raises the map

(dark / control, seeds 0-2; "map": the sound's map within 15 degrees of the talker, out/tmp/probe_teach.py; the
plain teacher on the same seeds: 0.33, 0.36, 0.28 in the dark, map 0.54-0.58 on the two adults read.)

| | dark / control | map |
|---|---|---|
| A, no lesson while the neck feels itself turning | 0.30 / 0.06, 0.34 / 0.10, 0.28 / 0.11 | 0.55, 0.51, 0.42 |
| B, A in a world whose talkers move with their voice | 0.31 / 0.06, 0.32 / 0.08, 0.24 / 0.10 | 0.51, 0.44, 0.41 |
| C, B taught by synchrony | 0.17 / 0.03, 0.16 / 0.09, 0.21 / 0.12 | 0.33, 0.32, 0.45 (read 2026-12-06 02:09; the same rule taught by the true place 0.72, 0.69, 0.65) |

Against what was stated: A was to raise the map a little and did not; B was to change little and did not (if
anything lower); C was to bring the map toward 0.7 and is far below A. C does form a map where the first form of
that teacher formed none (the map's r with the talker's place from the head 0.44, 0.36, 0.46; first form 0.03,
0.14; the plain teacher 0.52-0.62), so the gate and the world were both part of the first failure, and are not
the whole of it. Levels with the first form of the synchrony teacher, which were still running: 0.14, 0.18, 0.06,
the same failure. So: lessons while the neck coasts were not what held the map back (taking them out removes 40%
of the lessons and leaves the map where it was), and the lessons that point at a walker, a third of them, are
still there. The teacher stays as it was (the plain one); the synchrony teacher stays in the code as an option
that failed twice. Open, not next: what its covariance picks, moment by moment, in the new world.

*Seen on the way* (out/tmp/probe_eyewander.py; one adult, six minutes, both senses and dark): while someone
talks the eye is 16 degrees from the middle of its orbit on average and beyond 15 degrees 61% of the time. A
person's eye is mostly within 10-15 degrees and the head brings it back. This head's neck is not recentring the
eye as a person's does. Not mended; it is what makes the next section matter.

### D17. A job on this rung that one synapse cannot do: the eye's place (2026-12-06 00:54)

*Where depth is needed, in the animal.* The ears are on the head; the colliculus's map is where the eye looks. A
sound's site on that map is its place from the head minus the eye's place in its orbit. No single synapse from
a cell that knows the sound's direction, or from a cell that knows the eye's place, can say that: it takes a
cell that hears from both and answers to the two together. Animals whose eyes move have such cells on the way:
auditory fields in the monkey's colliculus move with the eyes (Jay & Sparks 1984); the eye's place changes the
answers to sound in a third of the cells of the inferior colliculus, one synapse before, in part as a gain
(Groh et al. 2001, Neuron 29:509, https://doi.org/10.1016/S0896-6273(01)00222-7 [V]); in the colliculus the
auditory answers are mostly in between the head's frame and the eye's at the sound's onset (64%) and mostly in
the eye's by the time of the saccade (69%) (Lee & Groh 2012, J Neurophysiol 108:227,
https://doi.org/10.1152/jn.00706.2011 [V]). Cells that answer to two things together are what a population
wired at random with thresholds gives (mixed selectivity: Rigotti et al. 2013, Nature 497:585,
https://doi.org/10.1038/nature12160 [V]), and a map read from such cells can be learned with no error signal
(Salinas & Abbott 1995, J Neurosci 15:6461 [V]; Zipser & Andersen 1988 trained theirs by backpropagation). The
barn owl, whose eyes move one to four degrees at most (Steinbach & Money 1973; du Lac & Knudsen 1990, as cited
in later papers [S]), has no such problem, and its map of sound goes straight to the tectum. So the animal's
own body says whether the longer route has work to do. That is a test of "deciding its own depth" that D7-D11
did not have: there the longer route was a second copy of the same information (D12), and the head kept it
without using it.

*Where our head stood.* Its two forms both had the answer given: `EYE_POS` multiplies every direction cell by
every eye-place cell (given gain fields), and `HEAD_CENTRED` keeps the map in the head's frame and shifts it by
the eye's place (a given remapping). The eye-centred head of the paper has neither and smears its map over
where the eye happens to be, which is far from the middle most of the time (above).

*Read offline before building* (out/tmp/probe_eyeplace2.py, probe_eyeplace3.py; two kept adults, 8,189 moments
heard in ten rooms, the eye's place drawn evenly across its orbit, which is close to how the adult's eye is;
the sound's place on the eye's map within 15 degrees, a third held out; chance 0.41). Read by the head's own
rule, as the head with a scaffold does it:

| | owl's ears | levels |
|---|---|---|
| direction cells, one synapse (the direct route) | 0.65 | 0.63 |
| direction cells and eye-place cells, both one synapse, no units between | 0.62 | 0.60 |
| 64 units between hearing from both, wired at random, active a fifth of the time, with the direct route | 0.70-0.71 | 0.69-0.70 |
| 128-512 such units | 0.72-0.74 | 0.70-0.71 |
| the same, the direct route cut | 0.66-0.76 | 0.69-0.75 |
| the same, the units between cut | 0.58-0.60 | 0.56-0.58 |
| given: the place from the head, shifted by the eye's place | 0.79 | 0.69-0.72 |

Half to all of what the given remapping gives is reached by units wired at random and read by the rule the head
already has; ridge regression on the same units reaches 0.77-0.80 (owl's ears), so the rule leaves some of it.
It does not depend on the share of the time the units are active (0.05 to 0.2), on the number of eye-place cells
(5 to 11) or on balancing the two inputs. Units that multiply instead of summing over a threshold are no better
by the head's rule (0.64-0.68). Eye-place cells with synapses straight onto the sites as well cost a little
(0.70 against 0.73; 0.65 against 0.70).

*Built* (organic/orient.py `grow_scaffold(eye_place=7)`; experiments/orient_gaze.py SCAFFOLD_EYE,
SCAFFOLD_EYE_DIRECT, SCAFFOLD_ACTIVE; organic/depth.py reads it): seven broad cells of the eye's place on the
ears' side beside the direction cells, their axons growing by the same distance rule as every other: onto the
units between and straight onto the sites. Given: those cells (the eye's place is a sense of the body), the
rule of growth, the units' thresholds. Not given: which synapses the life keeps, and which route carries the
sound. Every synapse onto a site is taught by the same lesson as before and pruned by the same rule.

*Running* (out/tmp/scafeye_lives.sh; the eye-centred map, three seeds each): `organic-gaze-scafeyelevels-s*`
(64 units, levels), `organic-gaze-scafeyeowl-s*` (64 units, the owl's ears), `organic-gaze-scafeyeowl0-s*`
(the owl's ears, a scaffold without the eye's place: the control), `organic-gaze-scafeyeowlnd-s*` (the owl's
ears, 128 units, the eye-place cells reaching only the units between).

*Stated before.* (1) The map's compensation for the eye's place (the sound's map read with the eye held at -15,
0 and +15 degrees; 1 is full, the eye-centred heads are at about 0) rises well above 0 with the eye's place and
stays near 0 in the control. (2) Cutting the units between costs gaze on the talker in the dark in the heads
with the eye's place, where in D10 it cost nothing; in the control it costs nothing again. (3) The gain in gaze
on the talker itself is small or none: the given remapping gave 0.28 against 0.27-0.31 with levels and 0.32
against 0.28-0.30 with the owl's ears, so 0.03 is the most to expect, and with three lives that is within the
spread. The claim, if (1) and (2) hold, is about structure: the same rules keep and use a longer route where
the body gives it work and not where it does not. (4) If (1) fails in the head though it held offline, the
lessons in a life differ from the probe's (the eye's place at a lesson is not spread evenly: the eye has just
jumped to what it saw), and that is the next reading. The last control, a body whose eye stays in the middle
(the owl's), where the route should carry nothing, is run after these.

### D17, read (2026-12-06 02:09): in a life the eye-place route is not learned, and why

*An error of mine first.* Of the twelve lives started at 00:52, the nine with the owl's ears died at birth: the
scaffold counted the direction cells from the cells of level (32) and the owl's ears bring 208 more. Only the
three with levels ran. Mended (organic/orient.py `grow_scaffold`: the cells that reach the map are counted from
the map's own synapses; organic/depth.py: the coincidence cells stand beside the cells of level, one given hop
from the ears), a short life with the owl's ears and the scaffold runs through.

*The three lives with levels* (64 units between, seven eye-place cells with synapses onto the units and
straight onto the sites; gaze on the talker in the dark / control; the scaffold without the eye's place, D10,
was 0.27, 0.26, 0.29):

| seed | dark / control | direct route cut | units between cut | the map's peak: slope on the talker's direction, on the eye's place |
|---|---|---|---|---|
| 0 | 0.20 / 0.09 | 0.12 | 0.18 | +0.20, +0.49 |
| 1 | 0.15 / 0.10 | 0.07 | 0.14 | +0.23, +1.02 |
| 2 | 0.11 / 0.09 | 0.10 | 0.13 | +0.17, +0.84 |

Against what was stated: (1) fails: with full compensation the second slope is minus the first; here it is
positive and larger than the first, the map's peak goes *with* the eye. (The figure `eye_place_compensation` in
the lives' logs is the ratio of the two slopes and is unsteady when the first is small: it read -2.4 to -5.6
here and 1.2, 1.1, -0.2 in three heads whose remapping is given; the two slopes are read apart from now on.)
(2) fails: cutting the units between costs 0.01-0.02 or nothing. (3) was too kind: not a small gain but a loss of
0.07 to 0.18.

*What lost it* (out/tmp/probe_scafeye_diag.py on the three kept adults; dark, and the map's two slopes):

| | seed 0 | seed 1 | seed 2 |
|---|---|---|---|
| as it is | 0.20 (+0.20, +0.49) | 0.15 (+0.23, +1.02) | 0.11 (+0.17, +0.84) |
| eye-place synapses onto the sites taken out | 0.25 (+0.29, +0.08) | 0.20 (+0.42, +0.35) | 0.17 (+0.22, +0.32) |
| eye-place synapses onto the units between taken out | 0.17 (+0.16, +0.54) | 0.14 (+0.29, +1.11) | 0.10 (+0.02, +1.00) |
| both taken out | 0.28 (+0.28, +0.05) | 0.26 (+0.25, +0.06) | 0.25 (+0.18, +0.07) |

With both out the head is the plain scaffold's again. The synapses from the eye-place cells straight onto the
sites did most of the harm: they learned that what is seen lies the way the eye has gone, which is true with
eyes open (the eye is on its way to what stood out, or follows a walker) and misleads in the dark, where it
pushes the eye further the way it already is. They were also not the animal's: the eye's place changes the
answers to sound, it does not by itself excite a place on the map. The route through the units between
learned a weaker form of the same thing and no compensation.

*The lessons of a life* (the same adults living twelve minutes with both senses; statement 4). Of 5,200-6,300
steps with someone talking, 109-196 were lessons (about ten a minute). At lessons the eye's place has a spread
of 9-11 degrees, against 17 at all moments of talk (lessons fall when all is still, and then the eye is nearer
the middle); it goes with the talker's direction from the head (r 0.20-0.32); the lesson's site is within 15
degrees of the talker in 0.44-0.73 of lessons.

*Which of these properties matters* (out/tmp/probe_eyeplace4.py; the offline reading of D17 again, 64 and 256
units, three draws; the test is always the eye drawn evenly and apart from the talker; within 15 degrees, and
the map's two slopes; levels, the owl's ears alike):

| lessons | direct alone | with the units between |
|---|---|---|
| as the first reading's: the eye even, 2,600, true teacher | 0.63 (+0.47, -0.02) | 0.68-0.70 (+0.60, -0.28 to -0.33) |
| the eye narrow (sd 10) | 0.64 | 0.65 (+0.58, -0.15) |
| the eye narrow and going with the talker (r 0.3) | 0.64 | 0.63-0.64 (+0.56, -0.01 to +0.06) |
| 400 lessons | 0.63 | 0.68-0.69 (+0.55, -0.16 to -0.20) |
| the teacher right in six of ten | 0.62 | 0.66-0.67 (+0.63, -0.27 to -0.29) |
| all of a life's together | 0.64 | 0.63-0.64 (+0.46, -0.05 to +0.04) |

Few lessons and a teacher wrong four times in ten do not take the gain away. What takes it away is that in a
life the eye is where the talker is: the lessons cover only a narrow band of pairs (sound's direction, eye's
place), and a read-out taught by coincidence cannot tell "the eye is to the right" from "the sound is to the
right". Even with the first reading's lessons the compensation was half (slope -0.3 against +0.6), which is
what the monkey's colliculus shows at a sound's onset (Lee & Groh 2012, above); that likeness is noted, not
claimed.

*A rule by difference does not mend it* (out/tmp/probe_eyeplace5.py: the synapses taught by the input times
what is seen minus what the sound itself called up, each lesson once: in the owl the visual signal reaches the
auditory map through a gate, as a template in the map's own places that the auditory answer can be compared
with, Gutfreund, Zheng & Knudsen 2002, Science 297:1556, https://doi.org/10.1126/science.1073712 (the record
found; the finding as later reviews tell it [S]); ridge regression as the most a linear read-out can do). With a life's lessons, 400 of them: coincidence 0.63-0.66, difference 0.54-0.55, ridge
0.53-0.59. With 2,000: 0.63-0.65, 0.54-0.58, 0.65-0.68. With 2,770 true lessons whose eye goes with the talker:
0.63-0.66, 0.59-0.73, 0.68-0.75. The information is thin in the lessons themselves; no rule on these units gets
it from the four hundred lessons of a life.

*What this says about depth.* The job is real (the animal has cells for it), units wired at random can do it
from lessons that cover the eye's places, and the gain to be had on this rung is small (0.03 at most with the
remapping given). In this head's life the lessons do not cover them, so the life cannot choose the longer
route; given eye-place synapses anyway, it learns a habit of its own gaze and is worse in the dark. For the
third time the limit is in the lessons, not in the units or the rule (D15: the teacher; D16: three mends of
the teacher; here: where the eye is when a lesson falls). A body whose eye comes back to the middle after each
gaze shift, as a person's does (ours stays beyond 15 degrees 61% of the time someone talks), would need this
route less, as the owl does not need it at all: that is the body deciding depth from the other side, and it is
a mend of a known fault, not a new route.

*Running, stated before* (out/tmp/scafeye2_lives.sh, started 02:06; three seeds each, the eye-centred map):
`organic-gaze2-levelsnd-s*` (levels, 64 units, the eye-place cells reaching only the units between),
`organic-gaze2-owlnd64-s*` and `organic-gaze2-owlnd-s*` (the owl's ears, 64 and 128 units, the same),
`organic-gaze2-owl0-s*` (the owl's ears, a scaffold without the eye's place: the control). Expected from the
readings above: no compensation (the slope on the eye's place not below zero by more than 0.1), gaze in the
dark at the control's level or 0.02-0.05 under it, the cut of the units between costing nothing. If instead a
life grown without the direct eye-place synapses compensates, the lesions on adults grown with them misled.

### D17, the second set read (2026-12-06 03:10): no compensation, as stated

Twelve lives (out/tmp/scafeye2_lives.sh; the eye-place cells reaching only the units between; gaze on the
talker in the dark / control; then with each route cut; the map's peak read with the eye held at -15, 0, +15
degrees by out/tmp/probe_slopes2.py: its slope on the talker's direction from the head, and on the eye's place):

| | dark / control | direct cut | units between cut | map, whole | map, through the units alone |
|---|---|---|---|---|---|
| levels, eye's place, 64 units | 0.25 / 0.07 | 0.11 | 0.28 | +0.24, +0.17 | +0.03, +0.20 |
| | 0.26 / 0.08 | 0.10 | 0.34 | +0.32, +0.25 | +0.12, +0.68 |
| | 0.26 / 0.11 | 0.15 | 0.29 | +0.31, -0.11 | +0.19, -0.10 |
| owl's ears, eye's place, 64 units | 0.20 / 0.05 | 0.09 | 0.28 | +0.24, +0.59 | +0.09, +0.63 |
| | 0.18 / 0.06 | 0.08 | 0.25 | +0.21, -0.05 | +0.01, +0.16 |
| | 0.20 / 0.11 | 0.13 | 0.26 | +0.18, +0.10 | +0.13, +0.13 |
| owl's ears, eye's place, 128 units | 0.25 / 0.06 | 0.14 | 0.28 | +0.25, -0.03 | +0.09, +0.08 |
| | 0.19 / 0.07 | 0.14 | 0.22 | +0.32, +0.03 | +0.31, +0.35 |
| | 0.20 / 0.12 | 0.09 | 0.26 | +0.22, +0.17 | +0.10, +0.22 |
| owl's ears, no eye's place (control) | 0.19 / 0.05 | 0.12 | 0.29 | +0.18, +0.07 | +0.00, -0.10 |
| | 0.22 / 0.10 | 0.07 | 0.25 | +0.30, +0.03 | -0.05, -0.10 |
| | 0.29 / 0.14 | 0.11 | 0.30 | +0.22, -0.03 | +0.06, -0.01 |

(The plain scaffold with levels, D10: dark 0.27, 0.26, 0.29; map, whole +0.29, +0.02; +0.26, +0.02; +0.26,
+0.05.)

Against what was stated at 02:09. *No compensation*: held. In none of nine lives is the slope on the eye's
place near minus the slope on the direction; where the route through the units carries the eye's place at all
it carries it the wrong way (+0.13 to +0.68 in seven of nine). *Gaze at the control's level or 0.02-0.05 under*:
held with levels (0.25-0.26 against 0.26-0.29), and with the owl's ears the means are 0.19 and 0.21 against the
control's 0.23, inside the spread of three lives. *The cut of the units between costing nothing*: wrong the
other way: the cut **raises** gaze in all twelve, by 0.01 to 0.11.

So the eye's place is closed on this rung for this body: a life does not teach it, with or without the direct
synapses, with either kind of ear.

### D18. The route through the units between blunts the map: two rules on one site (2026-12-06 03:10)

*Seen in the table above, and not looked for.* With the units between cut the head is better in the dark in
all twelve lives, and the map through the direct route alone is the sharper one (its slope on the talker's
direction +0.24 to +0.45, against +0.18 to +0.32 whole and -0.05 to +0.31 through the units alone). With the
owl's ears this is what put the scaffold's lives (0.19, 0.22, 0.29) under the same ears without a scaffold
(0.28-0.30, D13). The head keeps a route that costs it, and the rule that prunes (the weakest synapses onto a
site) cannot see it, because those synapses are not weak.

*A reading of why, to be tested.* The two kinds of synapse onto a site are not taught alike. The direction
cells reach the site as departures from their usual activity ("what every sound shares maps nowhere",
2026-12-02), so their synapses hold how a cell's answer goes with a place. The units between reach it as they
are, never below zero, each active a fifth of the time whatever the sound; their synapses therefore also hold
where lessons mostly fall, whatever the sound, and that part is added to every sound's answer: a pull toward
the sites taught most. Nothing in an animal's synapse is taught by its input alone: a synapse whose input is on
while the cell is driven elsewhere is weakened (homosynaptic and heterosynaptic depression; the sliding
threshold of Bienenstock, Cooper & Munro 1982 [S]), which is what taking the usual activity off does. The
offline readings of D17 did not show the fault because their lessons were spread evenly over the sites.

*Built* (organic/orient.py `grow_scaffold(centre=True)`; SCAFFOLD_CENTRE=1): the units between reach the
sites as departures from their own running mean, at the rate the direction cells use. One rule for every
synapse onto a site. Nothing else is changed; the pruning stays by weight, and a weight now says how much a
unit's answer goes with a place.

*Running, stated before* (out/tmp/scafcentre_lives.sh, started 03:10; three seeds each, the eye-centred map,
64 units): `organic-gaze3-levels-s*` (logs out/bench/orient_gaze_scafC_s*.log), `organic-gaze3-owl-s*`
(scafCOwl_s*), `organic-gaze3-levelseye-s*` (scafCEye_s*), `organic-gaze3-owleye-s*` (scafCEyeOwl_s*).
(1) Cutting the units between no longer raises gaze: whole within 0.02 of the cut, either way. (2) The owl's
ears with a scaffold come back to the level without one (0.28-0.30) or within 0.03 of it. (3) More synapses of
the units between are pruned than before (then 2,000-2,700 of 5,650 were left with levels), because a route
that says nothing of its own now has small weights: this is the part that bears on depth. If the route is
pruned away where it carries nothing, the head has for the first time removed a route by its own rules; if
it is kept and still costs nothing or helps, it is at least no burden. (4) The eye's place is still not
compensated (the lessons are the same). If (1) fails, the fault is not in the rule and the next reading is of
what the units between answer to (their drive is a random sum over 240 cells with the owl's ears).

### D18, read (2026-12-06 04:08): one rule for every synapse does not take the cost away

Twelve lives (out/tmp/scafcentre_lives.sh; gaze on the talker in the dark, whole / the units between cut / the
direct route cut; the units' synapses onto the sites left of those born):

| | seed 0 | seed 1 | seed 2 | synapses left |
|---|---|---|---|---|
| levels | 0.23 / 0.28 / 0.20 | 0.25 / 0.30 / 0.17 | 0.21 / 0.29 / 0.14 | 4,670-4,950 of 5,650-5,700 |
| owl's ears | 0.20 / 0.24 / 0.11 | 0.17 / 0.26 / 0.13 | 0.24 / 0.30 / 0.11 | 4,560-5,080 of 5,730-5,780 |
| levels, eye's place | 0.28 / 0.27 / 0.15 | 0.14 / 0.23 / 0.09 | 0.22 / 0.29 / 0.15 | 4,680-5,000 |
| owl's ears, eye's place | 0.11 / 0.28 / 0.09 | 0.25 / 0.30 / 0.17 | 0.17 / 0.26 / 0.11 | 3,890-4,740 |

All four statements of 03:10 failed. (1) Cutting the units between still raises gaze, in eleven lives of
twelve, by 0.04 to 0.17 (more than before, not less). (2) The owl's ears with the scaffold are at 0.17-0.24, not
back at 0.28-0.30. (3) Fewer synapses are pruned, not more (then 2,000-2,700 were left): as departures the units
give synapses of both signs and larger size, and fewer fall under 2% of a site's strongest. (4) was not read
(the eye's place is closed). So the cause of the cost is not that the two kinds of synapse were taught by two
rules; `centre` stays in the code as an option, off.

### D19. Looking for why a second route costs (2026-12-06 04:08; in progress)

Three readings offline on the moments kept for D17 (the read-out as the head does it, lessons with a life's
properties and lessons that cover the eye's places, the test with the eye even):

- *The static read-out shows little of the cost* (out/tmp/probe_zscore.py). With a life's lessons, whole
  against the same read-out with the units cut: from 0.03 over to 0.03 under (0.60-0.69 against 0.60-0.67),
  whether the units reach the sites as they are, as departures, or as departures in units of their own spread;
  in the lives the cut gained 0.04-0.17. Yet the units' part is nine tenths of what reaches a site (their
  activity is held to a norm of one; the direction cells' departures are small), falling to four or five
  tenths as departures. So in a kept, still map the second route is at most a small burden; most of the cost
  is made in the living head (its own lessons, its closed loop in the dark, or the units' thresholds and the
  cells' running means, which move with the sound).
- *Teaching the units only what the direct route leaves unexplained* (out/tmp/probe_cascade.py: the units'
  synapses taught by their input times the place sight says minus the place the direct route's own answer
  peaks at, lesson by lesson; meant to let a route that says nothing new stay small and be pruned). It fails
  as built: the direct route's answer is at the lesson's very site in 3-5% of lessons, so nearly every lesson
  is "unexplained", the units learn as much as before plus a push away from the direct answer, and the whole
  falls (0.56-0.62 against 0.61-0.65). A comparison of sharp peaks is too strict a test of agreement.
- (D17, above) ridge and the one-pass difference rule: no better with a life's lessons.

*Running* (out/tmp/probe_bscale.py, started 04:08, on the kept adults scaf64_s0..2 and scafOwl_s0..2;
out/bench/probe_bscale_*.log): the dark examination with the units' synapses onto the sites scaled by 0, 1/4,
1/2, 1, 2 and with the units' rows shuffled. If the cost grows with the weight and is the same with the rows
shuffled, the route adds noise to the answer and its size alone does the harm; if shuffling makes it worse,
the route says something, and what it says pulls the eye somewhere in particular (to be read next: where).

*Where this leaves depth on this rung.* Given a longer route between the ears and the map, the head does not
use it (D7-D12), cannot be taught the one job found for it by a life's lessons (D17), and is the worse for
having it (twenty-three of the twenty-four lives of 02:06 and 03:10), which its pruning does not see. The survey (E) had
said an animal keeps a dispensable route; it did not say the route would cost. Until the cost is understood no
later rung should be built on the scaffold: every later rung adds routes.

### D19, read (2026-12-06 04:36): the second route is noise in proportion to its weight

*The units' synapses scaled, in six kept adults* (out/tmp/probe_bscale.py; gaze on the talker in the dark):

| the units' synapses onto the sites | x0 | x1/4 | x1/2 | x1 | x2 | rows shuffled |
|---|---|---|---|---|---|---|
| levels, seed 0 | 0.29 | 0.30 | 0.28 | 0.27 | 0.25 | 0.28 |
| seed 1 | 0.32 | 0.28 | 0.28 | 0.26 | 0.25 | 0.31 |
| seed 2 | 0.31 | 0.28 | 0.30 | 0.29 | 0.27 | 0.24 |
| owl's ears, seed 0 | 0.30 | 0.26 | 0.22 | 0.19 | 0.17 | 0.29 |
| seed 1 | 0.29 | 0.25 | 0.24 | 0.22 | 0.18 | 0.22 |
| seed 2 | 0.29 | 0.27 | 0.29 | 0.29 | 0.22 | 0.27 |
| mean | 0.30 | 0.27 | 0.27 | 0.25 | 0.22 | 0.27 |

The cost grows with the route's weight, and with the units' rows shuffled (what each unit says about place
destroyed, the sizes kept) the head is on average no worse than with the route as it grew (better in three of six, the same in one, worse in two). The
route does not pull the eye anywhere in particular: it adds to every answer something that is not about the
sound's place, in proportion to its weight. With the route taken out altogether the six adults are at
0.29-0.32, the level of heads born without a scaffold (0.27-0.31; the owl's ears 0.28-0.30).

*What the units say, in the living adult* (out/tmp/probe_units_say.py; twelve adults living six minutes with
both senses, not learning; the sound's place from the eye within 15 degrees, a third held out in blocks; chance
0.41-0.48 here, because the eye is mostly near the talker):

| | the head's own synapses | taught by the true place (coincidence) |
|---|---|---|
| direction cells (the direct route) | 0.48-0.61, mean 0.56 | 0.53-0.64, mean 0.59 |
| units between | 0.40-0.55, mean 0.47 | 0.38-0.59, mean 0.50 |
| both | | 0.52-0.62, mean 0.57 |

The head's own synapses from the units read the place at chance. And the units' activity itself says less than
the direction cells' (random sums of them over a threshold lose some of what they carry), so even with a true
teacher adding the units to the direction cells gives nothing. This is D12 again from the other side: there is
nothing more in these ears to read, and a relay can only lose. The first offline reading of D17 had the units
as good as the cells because it built them on the cells' long-run mean, on moments spread evenly; in the head
the cells come as departures from a mean of the last seconds.

*Two more forms of teaching the units only what is not already said* (out/tmp/probe_cascade2.py: the units'
synapses changed by their input times the place sight says minus what all the site's synapses together already
say, as a graded profile). The units' share of the weight falls from 0.9 to 0.6-0.75; nine tenths of their
synapses would still be kept by the pruning; whole is 0.00-0.07 under the direct route alone with a life's
lessons. Not a mend.

*Where this stands.* Three things are now measured about a second route on this rung: it has nothing to add
(the units are a lossy copy), it is taught nothing by a life (its own synapses read at chance), and it is
given a say at each site in proportion to the size of its synapses, which by coincidence grow with how active a
unit is and not with what it tells. The fault is therefore not in how routes are grown or pruned but in how a
site weighs what converges on it. Not built, to be thought through with the literature before anything is
tried in a life: in animals a cue that tells nothing beyond one already learned gains no strength (blocking:
Kamin 1969; Rescorla & Wagner 1972 [S]; in cells and circuits: Waelti et al. 2001, Kim et al. 1998 [V], below); that is learning by what is not yet
predicted, at the site, and it is the one known behaviour that makes "this route is unnecessary" visible to a
local rule. The offline forms tried tonight (a one-pass difference rule on every synapse, D17; on the units
alone, sharp and graded, above) all read worse than coincidence with the few hundred lessons of a life, so
the question is as much how many lessons a life has as which rule; neither is to be changed in the paper's
head without Kris.

### Literature checked (2026-12-06 06:07; a search agent with generic queries; [V] abstract or full text read)

- *Blocking.* Kamin 1969, "Predictability, surprise, attention, and conditioning", in Campbell & Church (eds),
  Punishment and Aversive Behavior, pp. 279-296 (a book chapter [S]); Rescorla & Wagner 1972, in Black & Prokasy
  (eds), Classical Conditioning II, pp. 64-99 (a book chapter [S]): each cue changes by the outcome minus the
  summed prediction of all cues present. At the level of cells: dopamine neurons in a blocking design answer by
  the error of reward prediction, not by pairing, and learning goes with that error (Waelti, Dickinson & Schultz
  2001, Nature 412:43, https://doi.org/10.1038/35083500 [V]); in the rabbit's eyeblink conditioning the
  cerebellum's own output inhibits the inferior olive as learning proceeds, and disrupting that inhibition
  prevents blocking (Kim, Krupa & Thompson 1998, Science 279:570, https://doi.org/10.1126/science.279.5350.570
  [V, abstract]). So "a teaching signal that is cancelled by what is already predicted" is a circuit found in
  animals, not only a rule on paper.
- *The owl's instructive signal* (D17, D19). Gutfreund, Zheng & Knudsen 2002 (Science 297:1556 [V, full text]):
  with inhibition lifted in the tectum, visual responses appear in the external nucleus, with small fields
  aligned with the auditory tuning (r2 0.98); the visual response is much reduced when the sound's timing nears
  the value the visual field predicts; the authors conclude it encodes the mismatch. The sentence in D17 on this
  paper stands and is now [V].
- *How converging routes are weighed.* People combine cues by their reliability (Ernst & Banks 2002, Nature
  415:429 [V]; behaviour only). In the monkey's area MSTd the answer to two cues is a weighted sum of the
  answers to each, and the weight of a cue falls when it is degraded (Morgan, DeAngelis & Angelaki 2008, Neuron
  59:662 [V]; Fetsch et al. 2012, Nat Neurosci 15:146 [V]); divisive normalisation at the stage where they meet
  reproduces this in a model (Ohshiro, Angelaki & DeAngelis 2011, Nat Neurosci 14:775 [V]). Measured in cortex,
  not in the colliculus. Nothing found on a synapse-level rule that sets those weights.
- *The sliding threshold*: Bienenstock, Cooper & Munro 1982, J Neurosci 2:32,
  https://doi.org/10.1523/JNEUROSCI.02-01-00032.1982 [V] (a theory).
- *The saccade's latency* (organic/orient.py `sac_sum`). Rise to a threshold: Hanes & Schall 1996, Science
  274:427 [V]; Carpenter & Williams 1995, Nature 377:59 [V] (people's latencies and a model, no recordings); a
  fixed threshold is the exception in later recordings (Jantz et al. 2013, J Neurophysiol 109:2767 [V]). In the
  colliculus: a third of saccade cells build up before the movement (Munoz & Wurtz 1995, J Neurophysiol
  73:2313 [V]); activity at the target's place before it appears tells the latency and the chance of a saccade
  there (Dorris, Pare & Munoz 1997, J Neurosci 17:8566 [V]; Dorris & Munoz 1998, J Neurosci 18:7015 [V]; Basso
  & Wurtz 1997, 1998 [V]: it tells latency, not endpoint); prelude activity tells which saccade is chosen
  (Glimcher & Sparks 1992, Nature 355:542 [V]); the saccade's vector is the average of the active population
  (Lee, Rohrer & Sparks 1988, Nature 332:357 [V]). **Not shown**: that the endpoint is set by activity summed
  over the latency. Our `sac_sum` is a reading of these together and must be worded so.

### D20. Depth as animals at our scale have it: what the literature says (2026-12-07 10:30)

Kris, 2026-12-07: depth does not work in this architecture with the coincidence rule; build it as it is in the
brains of organisms at our level, and revise the architecture if it keeps us from scale. Checked through a
search agent with generic queries ([V] abstract or full text read by the agent, [S] snippet only; I have not
opened these myself, and each is to be opened before it goes into a paper).

*What is laid out, and what is learned.*
- *C. elegans*: 302 neurons in 118 classes in an essentially invariant structure (White et al. 1986 [V]);
  small and stereotyped, laid out along the flow of signals (Varshney et al. 2011 [V]; Cook et al. 2019 [V]).
  Across eight isogenic animals from birth to adult the core of interneurons is the most stable part and the
  sensory and motor ends are remade (Witvliet et al. 2021 [V]; about 43% of adult connections stable, 43%
  variable, 14% changing with age, the stable ones carrying about 72% of synapses: read through a summary,
  not checked on the page). Where experience writes: mostly at the first synapse, inside the sensory neuron
  (AFD for temperature: Hawk et al. 2018 [V]; AWC for odour, under an insulin signal: Cho et al. 2016 [V];
  ASER for salt: Hiroki et al. 2022 [V]). No formal synaptic rule is stated for the worm; what is described
  is a change in the presynaptic cell gated by insulin, monoamines or peptides (Sasakura & Mori 2013 [V]).
- *Drosophila*: the mushroom body is an expansion in which each Kenyon cell takes an apparently random
  combination of inputs (Caron et al. 2013 [V]; with a developmental bias: Zheng et al. 2022 [V]), read by
  output synapses that dopamine gates by compartment (Hige et al. 2015 [V]; Aso & Rubin 2016 [V]), the sign
  set by timing (Handler et al. 2019 [V]). The heading ring is given in the wiring (Hulse et al. 2021 [V]);
  what is learned is which visual input drives which compass neuron, by correlated activity (Fisher et al.
  2019 [V]; Kim et al. 2019 [V]), with dopamine neurons active during turns as a signal of when to learn
  (Fisher et al. 2022 [V]).
- *Zebrafish larva*: retina, pretectum (AF7) and tectum, then two identified reticulospinal neurons of the
  nMLF in series (Gahtan et al. 2005 [V]; Semmelhack et al. 2014 [V]; Bianco & Engert 2015 [V]). Hunting is
  there without experience; experience raises capture success by adapting an innate routine (Lagogiannis et
  al. 2020 [V]); the tectum's maps are alike with or without experience, and what changes is the drive to
  the forebrain and a lower threshold to begin a capture (Oldfield et al. 2020 [V]). Most of the tectum's
  response properties appear without patterned vision (Niell & Smith 2005 [V]).
- *Against too neat a summary*: wiring varies between isogenic worms (above); signals in the worm travel by
  peptides outside the synapses (Randi et al. 2023 [V]); long-term memory in the fly adds synapses upstream
  of the Kenyon cells (Baltruschat et al. 2021 [V]).

*What follows for this head* (my reading):
1. At this scale depth is **grown, not learned**: the stages and who may connect to whom are given. What we
   tried in D6-D19 (teach a middle stage by coincidence) is what these animals do not do. That it failed says
   little against depth and much about where we put the learning.
2. Learning sits at **few sites**, each with a local coincidence rule **and a broadcast signal that says when
   to learn** (dopamine in the fly's mushroom body and its heading ring; insulin and monoamines in the worm).
   This head has the coincidence and no such signal: every moment of sound with something seen teaches.
3. An **expansion** stage can be random and fixed, read by the learned synapses. The ears' direction cells
   are already that (random mixtures, never changed); it is the one deep thing in this head that works.
4. So the design to write, for stage 2 where a second and third stage are needed (the map, a premotor stage,
   the pattern for advancing): stages laid out as the larva's are (tectum to nMLF and reticulospinal cells to
   the cord's pattern generator), random or developmentally biased expansions where a stage must separate
   things, and learning at the last synapses of each route under a signal of when to learn. What that signal
   is here (a saccade landed, a prey caught, a need met: section 36 of the prey record has the need cell) is
   the open choice, and D19's question (a synapse that gains only by what is not yet predicted) is one form
   of it (Eschbach et al. 2020 [V]: the fly's dopamine neurons take feedback from the output neurons;
   Bennett, Philippides & Nowotny 2021 [V]: a model on that reproduces blocking).
Not built. Next: the design written out for stage 2's body, each part marked given or learned, before code.


### D21. The second route on the standard head (2026-12-08 00:28; the paper's depth knob, run again)

The paper's paragraph on depth rests on the head of draft 1 (the sound's map where the eye looks, no build-up).
Every other knob has been run again on the standard head; this one had not, and could not: with the sound's
map in the head's coordinates the scaffold was never read (the head-centred read-out and lesson went around
it). Mended in organic/orient.py (`grow_scaffold` places the map's side at the head's 30 columns) and
organic/gaze_head.py (the units between reach the columns as the direction cells do, each column's inputs
held to one norm together, taught by the same lesson, pruned by the same rule). Nothing else is changed: 64
units between, random inborn weights, the last synapse taught, `SCAFFOLD=64` and nothing more. An option,
absent in the standard head.

Run: three lives with the scaffold and three without, side by side, the same seeds (`depth4_on_s90..92`,
`depth4_off_s90..92`; out/tmp/tick0100.sh), adults kept; then each adult with the scaffold examined in the
dark with the route's synapses onto the columns scaled (x0, x1/2, x1, x2) and its rows shuffled
(experiments/orient_depth_scale.py).

*Stated before*: (1) the three lives with the route are not above the three without in the dark (the means
within 0.05): no gain, as on the earlier head; (2) in the adults grown with it, the gaze on the talker with
the route out (x0) is at or above the gaze with the route doubled (x2), in three of three (the cost grows
with weight; on the earlier head 0.30 / 0.25 / 0.22 at x0 / x1 / x2); (3) the route is thinned: fewer of its
synapses onto the map at the end of the life than at birth, in three of three. What would change the
paragraph: a life with the route above its pair by more than the spread between lives, or a route whose
removal costs. The head-centred map is a different job for the route than the old one (the sound's place no
longer depends on where the eye is), so the earlier head's answer is a guess here and not a given.


### D20, the sources opened for the paper (2026-12-08 00:39)

A second search agent opened each source of the draft's paragraphs on depth and on the units (publisher,
PubMed or PMC page; generic queries) and read the claim against the page. All [V]; what changed in the wording:
- Witvliet et al. 2021, Nature 596:257: eight isogenic animals, the *brain* (nerve ring and ventral ganglion),
  birth to adult; in the adult about 43% of connections stable, 43% variable, 14% changing with age; the stable
  ones hold about 72% of synapses. As we had it (the numbers are now read on the page).
- Sasakura & Mori 2013, Curr Opin Neurobiol 23:92: insulin, monoamines and neuropeptides are "required for the
  plasticity" (their word is required, not gated); the sites are sensory neurons *and* first interneurons
  (insulin onto ASER for salt, onto interneurons for temperature). The draft says "needs a signal besides the
  coincidence" and names no site.
- Hige et al. 2015, Neuron 88:985: depression at the Kenyon-cell-to-output-neuron synapse when it is active
  together with dopamine, confined to a compartment. Caron et al. 2013, Nature 497:113: each Kenyon cell takes
  "a different and apparently random combination of glomeruli"; one cell a fly was traced, and experience was
  not tested, so "not learned" is not theirs: the draft says only "wired apparently at random".
- Oldfield et al. 2020, eLife 9:e56619: larvae fed flakes (never prey) respond to prey with eye convergence
  and tail flicks, less often; experience raises success by raising initiation; the maps of prey position in
  pretectum and tectum are alike, the forebrain (telencephalon, habenula) responds more.
- Bianco & Engert 2015, Curr Biol 25:831: the tectum alone was imaged; the way on to reticulospinal neurons is
  their working model, not a finding. Not cited in the draft.
- Goodman et al. 1998, Neuron 20:763: ASER and 42 unidentified neurons, graded and with no sodium action
  potentials; Liu et al. 2018, Cell 175:57: AWA fires calcium action potentials. "Graded" is said of the
  neurons recorded, with the exception beside it.
- Randi et al. 2023, Nature 623:406: signal propagation differs from what the anatomy predicts, and
  extrasynaptic peptide signalling is part of the difference. Cook et al. 2019, Nature 571:63: 302 neurons in
  the hermaphrodite, 385 in the male.
- Dorkenwald et al. 2024, Nature 634:124: 139,255 neurons in one adult female's brain; Schlegel et al. 2024,
  Nature 634:139: 8,453 annotated types ("thousands" in the draft becomes "about 8,400").
- Budick & O'Malley 2000, J Exp Biol 203:2565: a series of small turns to line up with the prey, then a short
  slow swim; the word "J-turn" is not in it (it is McElligott & O'Malley 2005, Brain Behav Evol 66:177).
- Ernst & Banks 2002, Nature 415:429: two senses weighted by their reciprocal variances. Not cited yet (for
  the worth of a sense, when a rule for it holds).


### D21, read so far (2026-12-08 03:05)

Gaze on the talker in the dark, three lives each, side by side (logs orient_gaze_depth4_*.log):

| | s90 | s91 | s92 | mean |
|---|---|---|---|---|
| without the route | 0.39 | 0.41 | 0.40 | 0.40 |
| with the route (64 units between) | 0.36 | 0.29 | 0.35 | 0.33 |
| the same adults, the route through the units cut | 0.35 | 0.40 | 0.36 | 0.37 |
| the same adults, the direct route cut | 0.20 | 0.17 | 0.17 | 0.18 |
| controls (ears in another room) | 0.08 / 0.07 | 0.08 / 0.08 | 0.07 / 0.07 | |

- **(1)**: the lives with the route are not above those without, as stated, but the means are not within 0.05:
  **the route costs** (0.33 against 0.40; each of the three under its pair). As written the statement fails
  in its second half; the paper's sentence (the longer route never did anything the direct one did not)
  stands and is, if anything, too mild for this head.
- **(3) holds**: the route's synapses onto the map at birth and at the end 1,088 to 799, 1,062 to 846, 1,055 to
  926 (three of three thinned; the direct route 436 to 391, 428 to 363, 419 to 398). No unit between died. The
  route's summed weight is three to four times the direct one's (28 to 33 against 7.5 to 9.4).
- **New on this head**: with the direct route cut the adults still orient at 0.17 to 0.20, twice their
  controls, in three of three. On the head of draft 1 the units between told the sound's place at chance; with
  the sound's map in the head's coordinates the route through them carries the place, worse than the direct
  route does. It is a second, poorer copy, and adding it to the first costs.
- (2) waits for the weights scaled (x0 read: 0.40, 0.37, 0.35).


### D21, read (03:57): all in; the second route is a poorer copy and costs

The route's synapses onto the columns scaled in the three adults grown with it (experiments/orient_depth_scale.py;
out/bench/orient_depth_scale.jsonl), gaze on the talker in the dark:

| | x0 | x1/2 | x1 | x2 | rows shuffled |
|---|---|---|---|---|---|
| s90 | 0.40 | 0.37 | 0.36 | 0.31 | 0.34 |
| s91 | 0.37 | 0.31 | 0.29 | 0.31 | 0.31 |
| s92 | 0.35 | 0.32 | 0.35 | 0.31 | 0.33 |
| mean | 0.37 | 0.34 | 0.33 | 0.31 | 0.33 |

- **(2) holds**: out at or above doubled in three of three (0.40 / 0.31, 0.37 / 0.31, 0.35 / 0.31). On the
  earlier head 0.30 / 0.25 / 0.22 at x0 / x1 / x2; here 0.37 / 0.33 / 0.31.
- With the units' rows shuffled the adults are where they are with the route as grown (0.33 against 0.33): as
  on the earlier head, what the route says is not what costs; its weight is.
- With the route out the adults grown with it are at 0.37, under the 0.40 of the lives never given one: living
  an hour with the route left the direct one a little worse (its share of each column's norm was a fifth to a
  quarter of the whole).
- So, all three statements: (1) not above, as stated, and not within 0.05 either: it costs 0.07; (2) holds; (3)
  holds. And one thing not stated: on this head the route by itself carries the sound's place (0.17 to 0.20
  with the direct route cut, controls 0.08). The seeds of the thinning, corrected: s90 1,055 to 926, s91 1,062
  to 846, s92 1,088 to 799.
- The paper's paragraph on depth is rewritten on these numbers (docs/paper/DRAFT_EMERGENCE.md, section 6).
  Depth stays in "kept with no gain yet", to be read again at the next rung, where stages between the map and
  the body's movement are needed.
