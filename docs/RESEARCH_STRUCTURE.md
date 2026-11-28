# Structure that changes: how brains grow, allocate and prune, what the fly's wiring diagram shows, and what a simulated learner can take from it (literature survey, 2026-11-28)

Asked by Kris on 2026-11-28: *"if performance doesn't improve are we generating more clusters? and then pruning? it
has to be a slow process, probably neurons form connections slowly in human brains, correct? ... it feels like
we're just embedding images and concepts ... memory allocation dynamics in our brain need work too ... they mapped
the fruit fly brain; it doesn't have language but could give hints on how structure learns things."* A survey by a
research agent. docs/PRUNING.md (2026-11-16) holds the earlier, shorter pass on pruning in sleep and its first
measurements; docs/FLY.md holds the project's own counts on the whole-brain connectome (visual-motor side);
docs/RESEARCH_MEMORY.md and docs/RESEARCH_RECALL.md cover the two memory systems and recall. This file asks how
structure itself changes: what is added, what is removed, on which signal, how fast, and which units a memory
lands on.

**How to read it.** Every claim carries a grade: **(a)** well established (many laboratories, methods or species),
**(b)** supported by a few studies, **(c)** a proposal or a model. **[I]** marks the surveyor's inference, **[M]**
something recalled from the literature and not re-read in this session. Every reference in the list at the end was
opened in this session (Europe PMC / PubMed record, PubMed Central full text, Crossref, arXiv or the proceedings
page) and is marked **full text** (passages of the text were read), **abstract** (the abstract was read) or
**listing only** (the bibliographic record was opened; no abstract exists there or it was not read). A
listing-only reference is never the sole source of a number here. Numbers are quoted with their paper. Records
were fetched by script with generic queries; full texts were searched by pattern and the matching sentences read,
so a paper marked full text was read in its relevant passages, not cover to cover. The list has 417 entries: 26 full text, 368 abstract, 23
listing only. Nothing here is measured in this project.

## The short answer

- **"If performance doesn't improve, are we generating more clusters, and then pruning?"** A brain does not add
  neurons because learning stalled. In the human neocortex neurons "are not generated in adulthood at detectable levels but are
  generated perinatally" (Bhardwaj et al. 2006). What is overproduced and then pruned is *synapses*: density peaks at about 3 months in auditory cortex
  and after 15 months in prefrontal cortex, about 50% above the adult value, and removal runs into adolescence
  and, for prefrontal spines, the third decade (sections 1.1). New neurons are added for life only in a few places
  (dentate gyrus and olfactory bulb of rodents, the song nucleus of songbirds), there they are a standing supply
  whose *survival* depends on use, not a response to a plateau, and their existence in adult humans is disputed
  (1.5). When something new has to be learned, the brain *recruits what already exists and is uncommitted*:
  silent synapses, the more excitable neurons, the youngest granule cells (sections 2.1, 2.2).
- **"It has to be slow; neurons form connections slowly, correct?"** Half right. Making a connection is fast: a
  spine can grow in seconds, touch an axon within tens of minutes and be a synapse within a day; motor learning
  adds about 10% new spines within an hour. What is slow is *deciding which to keep*: most new spines are gone
  within two weeks, roughly half of the learning-induced ones survive training, and a few percent last for
  months. In adult cortex only 3–5% of spines turn over in two weeks. Developmental pruning takes years
  (sections 1.2, 1.3, 6). Slowness is selection and consolidation, and theory says it protects old knowledge.
- **"It feels like we're just embedding images and concepts."** The fly's learning centre *is* an embedding
  followed by learned links: about 2,000 Kenyon cells each sample about 6–7 of the roughly 150 olfactory
  projection neurons, largely at random, and their synapses onto a few dozen output neurons are what learning
  changes. What the fly has around that embedding and this learner does not: a sparse code held at 5–10% by one
  inhibitory feedback neuron, a teaching signal (dopamine) that must coincide within about a second and whose
  timing sets the sign, fifteen compartments that learn at different speeds and keep memories for different
  times, feedback from the outputs back onto the teaching neurons, and a compartment whose output is a novelty
  signal (section 3). So the embedding is not the wrong part; the gating, the allocation and the time scales are
  the missing parts.
- **"Memory allocation dynamics need work."** Yes, and biology is specific here. Which neurons take a memory is
  decided by a competition on excitability just before the event; the winners stay more excitable for about six
  hours, so a second event in that window lands on overlapping neurons and the two memories are linked, while
  events a day apart land on different neurons; the number of neurons allocated stays constant because
  inhibition holds it (section 2.2, 2.3). Claiming every unit by winner-take-all in the first minutes of life has
  no counterpart.
- **The fly.** The wiring that makes the embedding is laid down without experience; the count of Kenyon cells and
  their number of inputs are set by development, and Kenyon cells are born over the whole larval and pupal life,
  the earliest with one input each, later ones with several. The learned part is a small set of synaptic weights
  at the output, plus slow structural change at the input after long-term memory (section 3.6).
- **Candidates**, in the order biology supports them: overproduce links and prune by use; hold the code sparse
  with one inhibitory feedback unit; let new links form fast and keep only those that are used again; gate
  plasticity with an internally computed novelty signal over a seconds-long trace; close plasticity by what has
  been learned, not by the clock; allocate by excitability; consolidate offline; give links several time scales;
  keep a reserve of young units; recruit on mismatch (closing section).

## 1. How a brain's structure changes with learning, and how fast

### 1.1 Synapse overproduction and pruning in human and primate cortex

- **(a)** Human cortex makes more synapses than it keeps. In layer 3 of the middle frontal gyrus synaptic density
  was already in the adult range at birth, rose "reaching a maximum at age 1–2 years which was about 50% above
  the adult mean", and fell between 2 and 16 years to an adult value of 11.05 × 10^8 synapses/mm³ that was then
  constant to 72 years (Huttenlocher 1979; 21 brains). In visual cortex "rapid synapse production ... ends at
  about postnatal age 8 months" and elimination "extends past age 3 years" (Huttenlocher et al. 1982).
- **(a)** Areas differ in timing. Maximum density is reached "near postnatal age 3 months" in auditory cortex and
  "not ... until after age 15 months" in middle frontal gyrus; net elimination "has ended by age 12 years" in
  auditory cortex and "extends to midadolescence" in prefrontal cortex (Huttenlocher & Dabholkar 1997). For
  dendritic spines of prefrontal pyramidal cells, childhood density "exceeds adult values by two- to threefold"
  and elimination "continues beyond adolescence and throughout the third decade of life" (Petanjek et al. 2011;
  newborn to 91 years).
- **(a)** In the macaque the rise is concurrent across areas (Rakic et al. 1986). In V1 density reaches "about 90
  synapses per 100 µm³ of neuropil by the third postnatal month", stays near 80 for two years and falls around
  puberty to "about 40–50"; the "40% decrease ... between 2.7 and 5 years represents a loss of about 5000
  synapses per second" in V1 of both hemispheres, mainly asymmetric synapses on spines (Bourgeois & Rakic 1993).
  Prefrontal cortex has the same rapid phase (2 months before to 2 months after birth), a plateau to 3 years and
  a slow decline to 20 years (Bourgeois et al. 1994). **(b)** The amount of spine growth and pruning differs
  "dramatically among sensory, association, and executive cortex"; V1 pyramidal cells lose more spines than they
  grow after the onset of vision (Elston et al. 2009). The human-versus-macaque difference in synchrony is
  stated by Huttenlocher & Dabholkar 1997 and is not settled **[I]**.
- **(a)** In mice the same course runs in weeks: in barrel cortex about 40% of synapses were pruned between
  postnatal days 19 and 29 and the rate then fell (Navlakha et al. 2015; 41 animals, 16 time points); in
  one-month-old mice 13–20% of spines were eliminated and 5–8% formed over two weeks in barrel, motor and frontal
  cortex (Zuo, Lin et al. 2005).
- **(a)** Pruning depends on activity. Trimming the whiskers of adolescent mice "prevents net spine loss by
  preferentially reducing the rate of ongoing spine elimination, not by increasing the rate of spine formation",
  and blocking NMDA receptors does the same (Zuo, Yang et al. 2005). The classical statement that activity
  selects among overproduced synapses is Changeux & Danchin 1976.
- **(c)** Why overproduce: with Hebbian synapses and a limited resource, memory performance "is maximized if
  synapses are first overgrown and then pruned" by removing the weakest (Chechik et al. 1998); a pruning rate
  that decreases with time gives more efficient and robust networks than a constant one (Navlakha et al. 2015).

### 1.2 Dendritic spines during learning in adult animals

- **(a)** Adult cortical spines are mostly stable, with a minority that turns over. In adult mouse visual cortex
  about 96% of spines were stable over a month, "with a half-life greater than 13 months", against about 73% in
  young animals in the critical period (Grutzendler et al. 2002). In barrel cortex about 50% persisted at least
  a month and the rest "a few days or less" (Trachtenberg et al. 2002). The persistent fraction grows with age
  (35% at postnatal days 16–25, 54% at 35–80, 66% at 80–120, 73% at 175–225; Holtmaat et al. 2005). In adults
  3–5% of spines were eliminated and formed over two weeks, and over 18 months 26% were eliminated and 19%
  formed (Zuo, Lin et al. 2005). The two laboratories' numbers differ with method and cell type (reviews:
  Holtmaat & Svoboda 2009; Caroni et al. 2012; Holtmaat & Caroni 2016; Berry & Nedivi 2017).
- **(a)** Learning makes new spines quickly and keeps a selected part. After the first session of a reaching
  task, mice imaged within an hour "showed 10.6 ± 1.1% new spines" in motor cortex. Of spines formed in the
  first four days, 64%, 55% and 51% remained at days 6, 8 and 16 in trained mice against 44%, 26% and 19% in
  controls; at day 120, 42% against 13.5%. Total density returned to baseline because old spines were removed,
  and "practice of novel, but not previously learned, tasks further promotes dendritic spine formation" (Xu et
  al. 2009).
- **(a)** The lasting part is small. "Most new spines (>75%)" formed over two days were gone within two weeks;
  about 4–5% of new spines lasted at least 3–5 months, "~0.2% of the total spines"; the authors estimate that
  the new spines of two days that would last a mouse's life are "~0.04% of the total spines", while most spines
  made in development last for life (Yang et al. 2009). Their summary: learning leaves "minute but permanent
  marks".
- **(b)** Related observations. A third of the new spines of motor learning appear in clusters, mostly pairs,
  which persist better and need repetition of the same task (Fu et al. 2012). Closing one eye in adult mice
  doubled spine formation in binocular cortex and many of the spines persisted after vision was restored
  (Hofer et al. 2009). Fear conditioning increased spine *elimination* in frontal association cortex and
  extinction increased *formation* within two micrometres of the lost spines (Lai et al. 2012). Shrinking the
  spines potentiated by one motor task erased that skill and not another (Hayashi-Takagi et al. 2015). In
  juvenile zebra finches, birds with more spine turnover before tutoring imitated better, and hearing the tutor
  stabilised and enlarged spines in about 24 hours (Roberts et al. 2010).
- **(b)** The hippocampus turns over faster. CA1 spines fitted a single population with a mean lifetime of
  "approximately 1–2 weeks", implying near complete turnover in a few weeks (Attardo et al. 2015); with
  super-resolution imaging turnover was "~40% within 4 days" (Pfeiffer et al. 2018). Fast structure in the fast
  learner, slow in the slow one **[I]**.
- **(a)** Behavioural time course at the level of synapse counts: rats trained on skilled reaching had more
  synapses per neuron in motor cortex after 7 and 10 days, not after 3, and the motor map changed only after 10
  days although accuracy had improved from day 3 (Kleim et al. 2004).

### 1.3 How long a new synapse takes to form and to stabilise

- **(a)** Growth: seconds to minutes. Uncaged glutamate grew a new spine from the dendritic shaft of a young
  cortical neuron, the head going "from 10 to 90% of maximum within ... 5.9 ± 0.8 sec", with a success rate up
  to about 50%, needing NMDA receptors (Kwon & Sabatini 2011). LTP-inducing stimulation makes new spines appear
  on the stimulated dendrite within tens of minutes (Engert & Bonhoeffer 1999; Maletic-Savatic et al. 1999), and
  an existing small spine enlarges rapidly and lastingly when stimulated (Matsuzaki et al. 2004).
- **(a)** Becoming a synapse: hours to a day. New spines in slices touch an existing bouton "within tens of
  minutes", rarely have a synapse in the first hours and "consistently" have one at 15–19 hours (Nägerl et al.
  2007). In adult cortex in vivo, spines "reconstructed shortly after they appeared often lacked synapses,
  whereas spines that persisted for 4 d or more always had synapses" (Knott et al. 2006). New spines already
  carry AMPA currents like older spines of the same size (Zito et al. 2009) and are functional within 24 hours
  (De Roo et al. 2008). In mature hippocampus, electron microscopy at 5 minutes, 30 minutes and 2 hours after
  LTP shows new shaft synapses and stubby spines at 5 minutes, filopodia at 30 minutes, and by 2 hours a loss of
  the smallest spines "perfectly counterbalanced" by enlargement of the rest (Bourne & Harris 2011).
- **(a)** Stabilising: days to weeks, and it needs use. LTP-type stimulation of a nascent spine raised its
  survival beyond 14 hours (Hill & Zito 2013); in culture, plasticity induction stabilised the activated spines
  and replaced non-activated ones (De Roo et al. 2008). In vivo the survival curves in 1.2 give the scale: about
  half of learning-induced spines survive two weeks of training, a few percent of ordinary new spines survive
  months.
- **(b)** Spines also change with no activity at all: volumes fluctuate, small spines appear and vanish, and the
  future life of a spine is predicted by its age and size (Yasumatsu et al. 2008; Loewenstein et al. 2015;
  reviews: Kasai et al. 2010; Mongillo et al. 2017; Ziv & Brenner 2018; Kasai et al. 2021). A model of structure
  must have a random birth-and-death term besides the learned one.

### 1.4 Myelination

- **(a)** Myelin is added for decades and by activity. Neocortical myelination is "developmentally protracted in
  humans compared with chimpanzees" (Miller et al. 2012). In mouse cortex "half of the final complement of
  oligodendrocytes [is] generated after 4 months of age" and sensory enrichment increases their integration
  (Hughes et al. 2018; also Hill et al. 2018). Stimulating premotor neurons promotes oligodendrocyte production
  and myelination (Gibson et al. 2014). In human white matter the oligodendrocyte population is stable (annual
  exchange 1 in 300) while myelin itself is exchanged at a high rate (Yeung et al. 2014).
- **(a)** Learning needs it. Blocking the production of new oligodendrocytes prevented mice from mastering a
  complex running wheel (McKenzie et al. 2014); new oligodendrocytes appeared "within just 2.5 h" in subcortical
  white matter and 4 hours in motor cortex (Xiao et al. 2016). It is also needed for consolidating spatial and
  fear memories (Steadman et al. 2020; Pan et al. 2020). In adult humans training a complex visuo-motor skill
  changed white matter under the intraparietal sulcus (Scholz et al. 2009). Reviews: Fields 2015; Xin & Chan 2020.
- **[I]** Myelin changes conduction delay, which matters for a learner whose signals have travel times; this
  learner has none, so myelin is noted and not carried into the candidates.

### 1.5 Adult neurogenesis

- **(a, rodents)** The dentate gyrus adds granule cells for life (first shown by Altman & Das 1965). Young adult
  rats make about 9,000 new cells a day, "more than 250,000 per month", which is 6% of the granule cell
  population per month (Cameron & McKay 2001). Many die: survival is "competitively regulated" by the cell's own
  NMDA receptors in a short period soon after birth (Tashiro et al. 2006). Enrichment gave mice 15% more granule
  cells (Kempermann et al. 1997); running doubled the surviving newborn cells (van Praag et al. 1999);
  hippocampus-dependent learning doubled the number of adult-generated neurons and other learning did not (Gould
  et al. 1999).
- **(a, rodents)** A new granule cell matures over weeks: its axon reaches CA3 at 10–11 days, the first spines
  form 5–6 days later, spine growth peaks in the first 3–4 weeks and remodelling continues for months (Zhao et
  al. 2006); it makes functional output synapses (Toni et al. 2008). Young cells are more excitable and
  potentiate more easily (Schmidt-Hieber et al. 2004), with a window "between 1 and 1.5 months of the cell age"
  of enhanced LTP (Ge et al. 2007).
- **(b)** Function. Without new neurons mice fail to tell apart places that are close together and manage
  places far apart (Clelland et al. 2009); more new neurons improve the discrimination of similar contexts
  (Sahay et al. 2011). New neurons also cause forgetting: raising neurogenesis after learning made adult mice
  forget, and high neurogenesis in infancy accounts for infantile forgetting in mice, while guinea pigs and
  degus, born with most granule cells, did not forget as infants (Akers et al. 2014). Reviews: Lledo et al.
  2006; Denoth-Lippuner & Jessberger 2021.
- **(a, rodents)** Olfactory bulb. Continuous neurogenesis replaces "the majority of granule neurons in the
  olfactory bulb" and adds to the dentate gyrus (Imayoshi et al. 2008). The number of labelled new granule cells
  peaks at day 15 and falls by 50% between days 15 and 45, and smell is needed for survival in that window
  (Petreanu & Alvarez-Buylla 2002); discrimination learning raises survival, most in the regions the odour
  activates (Alonso et al. 2006). Review: Lepousez et al. 2013.
- **(a, songbirds)** Adult canaries add neurons to the song nucleus HVC (Goldman & Nottebohm 1983), and peaks of
  cell death precede peaks of recruitment, in step with the seasons in which the song changes (Kirn et al.
  1994). This is the clearest case of neuron replacement tied to relearning.
- **The dispute about adult humans.** For: BrdU-labelled new neurons in the dentate gyrus of patients who had been given
  BrdU (Eriksson et al. 1998); carbon-14 dating giving "700 new neurons ... in each hippocampus per day", an annual
  turnover of 1.75% within a renewing third of the neurons (Spalding et al. 2013); thousands of immature neurons
  from 14 to 79 years (Boldrini et al. 2018); abundant immature neurons in healthy people into old age, falling
  in Alzheimer's disease (Moreno-Jiménez et al. 2019); immature granule cells by single-nucleus sequencing with
  machine-learning classification (Zhou et al. 2022); proliferating progenitors in adults (Dumitru et al. 2025).
  Against: young neurons decline sharply in the first year, only a few are seen at 7 and 13 years, and none
  were detected in 17 adult controls and 12 surgical samples (Sorrells et al. 2018); a cross-species
  transcriptomic study found signatures of neurogenesis in adult mouse, pig and macaque "but not humans"
  (Franjic et al. 2022). Positions: Kempermann et al. 2018 (no reason to abandon it); Sorrells et al. 2021 (rare
  or absent); methods: Terreros-Roncal et al. 2023. Grade: **(a)** that it falls steeply after infancy; open
  whether the adult rate is low or nil. In the human olfactory bulb there is "very limited, if any" postnatal
  neurogenesis (Bergmann et al. 2012), and the stream of migrating neurons seen before 18 months "is nearly
  extinct by adulthood" (Sanai et al. 2011).
- **(a)** For an *infant-like* learner the relevant facts are the early ones: dentate neurogenesis is high in the
  first year (Sorrells et al. 2018), and young inhibitory neurons migrate into the human frontal lobe and
  integrate during infancy (Paredes et al. 2016). Neocortical excitatory neurons are not added after birth
  (Bhardwaj et al. 2006).

### 1.6 What triggers growth, and what triggers pruning

Growth and stabilisation:

- **(a)** Local glutamate and NMDA-receptor activation (Kwon & Sabatini 2011; Engert & Bonhoeffer 1999).
- **(a)** Novel experience, and not repetition of the known: enriched housing gives more synapses per neuron
  (Turner & Greenough 1985); novel tasks, and not practised ones, add spines (Xu et al. 2009); the first
  deprivation doubles formation (Hofer et al. 2009). Greenough et al. 1987 separate "experience-expectant"
  development (overproduce, then prune by expected input) from "experience-dependent" storage (make new synapses
  when events require it).
- **(a)** Neuromodulators within a short window: dopamine promoted spine enlargement "only during a narrow time
  window (0.3 to 2 seconds) after the glutamatergic inputs" (Yagishita et al. 2014).
- **(b)** Sleep: after motor learning, sleep promotes new spines on particular branches, depending on
  reactivation of the task neurons in non-REM sleep (Yang et al. 2014); REM sleep prunes most new spines and
  strengthens and keeps some, which makes room for later ones (Li et al. 2017). On balance waking adds spines
  and sleep removes them in adolescent mice (Maret et al. 2011), and the synaptic interface is about 18% smaller
  after sleep, a scaling that about 80% of synapses follow and the largest do not (de Vivo et al. 2017;
  hypothesis: Tononi & Cirelli 2014).
- **Error.** **(b)** No direct evidence was found here that a *performance error* triggers spine growth in
  cortex. What is shown is growth on novelty and on neuromodulators that report surprise (section 5). In the
  cerebellum and the fly the teaching signal is an error or reinforcement signal, and it changes weights
  (section 3.4).

Pruning:

- **(a)** Disuse and depression. LTD shrinks spines (Zhou et al. 2004); after LTD, synapses were followed for a
  week and "many depressed synapses and their neighbors were eliminated", the unreliable ones first (Wiegert &
  Oertner 2013); shrinkage is input-specific and depends on size (Oh et al. 2013).
- **(a)** Competition. Potentiating one spine shrinks and weakens its unstimulated neighbours (Oh et al. 2015);
  in visual cortex in vivo, strengthened spines are accompanied by depression of adjacent ones through Arc
  (El-Boustani et al. 2018); in amygdala neurons potentiation of some inputs is balanced by depression of
  others, conserving total weight (Royer & Paré 2003). At the neuromuscular junction axons innervate about ten
  times more fibres at birth than in maturity (Tapia et al. 2012) and the stronger input wins (Buffelli et al.
  2003; review: Lichtman & Colman 2000, listing only). The classics are monocular deprivation (Wiesel & Hubel 1963; Hubel et al. 1977) and its fast anatomy:
  deprived-eye axon branches are withdrawn rapidly (Antonini & Stryker 1993).
- **(a)** Microglia and complement. Complement protein C1q is at developing synapses and is needed for
  elimination in the visual thalamus (Stevens et al. 2007); microglia engulf inputs, depending on activity and
  on complement receptor 3 (Schafer et al. 2012), and are needed for normal pruning (Paolicelli et al. 2011).
  Their processes sit near small, transiently growing spines that are "typically lost over 2 d" (Tremblay et
  al. 2010). A protective signal exists too: without CD47, microglia over-prune and no longer prefer the less
  active inputs (Lehrman et al. 2018). Astrocytes also engulf synapses, in adults as well (Chung et al. 2013).
  In adult mice microglia remove synapses of memories by complement, a mechanism of forgetting (Wang et al.
  2020). Excess complement C4A expression is a risk factor for schizophrenia, a disease with reduced synapse
  numbers (Sekar et al. 2016). Review: Faust et al. 2021.
- **[I]** The glia are the executors; the *decision* is local and relative: a synapse goes when it is weak or
  silent compared with its neighbours on the same cell. No global threshold appears in this literature.

## 2. Does the brain add units when learning stalls?

### 2.1 Recruitment versus re-use

- **(a)** No new excitatory neurons in neocortex (1.5). Where neurons are added, the supply is continuous and
  experience decides who survives (1.5); nothing read here shows production being switched on by a learning
  plateau **[I]**.
- **(a)** There is a reserve, and it is made of synapses and of quiet cells. Many hippocampal synapses have NMDA
  and no AMPA receptors, are silent at rest and gain AMPA responses with LTP (Liao et al. 1995; Isaac et al.
  1995). In adult mouse visual cortex "about 25%" of the synapses of layer 5 pyramidal cells lack AMPA
  receptors; they sit on filopodia (about 30% of protrusions) and can be unsilenced by Hebbian pairing,
  "recruiting new active connections" (Vardalaki et al. 2022). In cortex a minority of neurons fire most of the
  spikes and many are nearly silent (Shoham et al. 2006; Barth & Poulet 2012).
- **(a)** Training enlarges a representation and then gives territory back. Frequency discrimination training
  enlarged the trained band in owl monkey A1 in step with performance (Recanzone et al. 1993); pairing tones
  with nucleus basalis stimulation does it without a task (Kilgard & Merzenich 1998); string players have a
  larger cortical representation of the fingering hand, more so the earlier they started (Elbert et al. 1995).
  But map expansion "improves learning but is not necessary for improved performance": it is followed by
  renormalisation with no loss of skill (Reed et al. 2011).
- **(a)** New skills take over old circuits. Reading occupies a reproducible patch of left ventral visual
  cortex, where it competes slightly with faces (Dehaene & Cohen 2007; Dehaene et al. 2010); "neural reuse" as a
  general principle is argued by Anderson 2010 **(c)**.
- **(b)** Even a learned representation keeps moving: in CA1 each day's map used a different subset of cells
  with 15–25% overlap, enough to keep the place code (Ziv et al. 2013); in parietal cortex patterns drift over
  days and new associations are laid "in the neurons used for existing representations" (Driscoll et al. 2017;
  review: Rule et al. 2019).

### 2.2 Which neurons take a memory

- **(a, rodents; mainly a few connected laboratories)** Allocation is a competition on excitability. Raising
  CREB in a random subset of lateral amygdala neurons made those neurons more likely to join a fear memory (Han
  et al. 2007); deleting just them afterwards erased it (Han et al. 2009); silencing them at recall disrupted
  it, and they are more excitable than their neighbours (Zhou et al. 2009). Raising excitability by other means
  does the same, so "allocation is based on relative neuronal excitability immediately before training" (Yiu et
  al. 2014). The rule holds in the dentate gyrus (Park et al. 2016). Learning itself transiently raises
  excitability (Moyer et al. 1996; review: Zhang & Linden 2003).
- **(a, rodents)** Memories close in time share neurons. Two fear events 1.5–6 hours apart were co-allocated to
  overlapping amygdala neurons and behaved as linked; 18–24 hours apart they were not, and the window matches
  the time CREB stays active after the first event (Rashid et al. 2016). In CA1, contexts 5 hours apart
  overlapped more than contexts 7 days apart, and fear transferred between them; aged mice with less excitable
  CA1 showed no linking unless excitability was raised (Cai et al. 2016). A neutral cue 3 hours, not 24 hours,
  after conditioning became a false fear memory (Lau et al. 2020). Linking also needs the same dendritic
  branches (Sehgal et al. 2025) and a dopamine signal from the locus coeruleus to CA1 (Chowdhury et al. 2022).
  Reviews: Silva et al. 2009; Rogerson et al. 2014; Josselyn & Frankland 2018; Josselyn & Tonegawa 2020. A
  model with active dendrites reproduces linking by overlap (Kastellakis et al. 2016) **(c)**.
- **(b)** Excitability rises again after recall for a while, which sharpens recognition of the context
  (Pignatelli et al. 2019).

### 2.3 What sets the size of an engram

- **(a)** Engrams are sparse and the tagged neurons are sufficient and necessary for recall (Reijmers et al.
  2007; Liu et al. 2012; Han et al. 2009); the cells of an engram are preferentially connected and their
  synapses enlarged (Choi et al. 2018; Ryan et al. 2015). Ensemble sizes in CA1 measured by gene expression
  match those from recordings (Guzowski et al. 1999).
- **(a)** Size is constant and inhibition holds it. "The strength of the memory varied, but the size of the
  Arc+ engram in the LA remained constant" across stronger shocks or more CREB (Josselyn & Frankland 2018,
  summarising Han et al. 2007 and later work). Silencing parvalbumin interneurons during conditioning enlarged
  the amygdala engram (Morrison et al. 2016); in the dentate gyrus granule cells drive somatostatin interneurons
  that inhibit the dendrites of their neighbours, and this lateral inhibition sets engram size (Stefanelli et
  al. 2016). The fly's counterpart is one neuron (3.3).

### 2.4 Critical periods: what opens and closes them

- **(a)** A critical period opens when inhibition matures. Mice lacking a GABA-synthesising enzyme show no
  ocular dominance plasticity until inhibition is enhanced with a benzodiazepine (Hensch et al. 1998); the
  potential "is retained throughout life until an inhibitory threshold is attained", after which the period
  runs once (Fagiolini & Hensch 2000); more BDNF matures inhibition earlier and ends the period earlier (Huang
  et al. 1999). Review: Hensch 2005.
- **(a)** It closes with structural brakes that can be lifted. Perineuronal nets form at the end of the period
  and dissolving them in adult rats restores plasticity (Pizzorusso et al. 2002); Lynx1 damps cholinergic
  signalling and its removal restores plasticity (Morishita et al. 2010); in adult men an HDAC inhibitor
  improved learning of absolute pitch (Gervain et al. 2013) **(b)**. Reviews: Takesian & Hensch 2013; Reh et al.
  2020.
- **(a)** The clock depends on input. Rat A1 is shaped by tone exposure only at postnatal days 11–13 (de
  Villers-Sidani et al. 2007); pulsed tones enlarge their representation (Zhang et al. 2001); but rearing in
  continuous moderate *noise* delays the adult map "long beyond normal developmental benchmarks" and leaves the
  period open, so that tones later still reorganise it (Chang & Merzenich 2003). Dark rearing delays the nets
  (Pizzorusso et al. 2002).
- **(a)** Neuromodulators are required: depleting catecholamines prevents the ocular dominance shift (Kasamatsu
  & Pettigrew 1976), and acetylcholine and noradrenaline together are needed (Bear & Singer 1986; review: Gu
  2002).
- **(a)** Human speech. By 6 months vowel perception is already language-specific (Kuhl et al. 1992); between 6
  and 12 months non-native consonant contrasts are lost (Werker & Tees 1984, listing only; reviews: Kuhl 2004;
  Werker & Hensch 2015; Maurer & Werker 2014); faces narrow in the same months (Pascalis et al. 2002). At 9–10
  months a foreign contrast is learned from a live person and not from a recording (Kuhl et al. 2003).

## 3. The fruit fly as a fully mapped learner

### 3.1 The parts and their numbers

| part | number | source |
|---|---|---|
| whole adult brain | 139,255 neurons, 54.5 million synapses; 8,453 cell types | Dorkenwald et al. 2024; Schlegel et al. 2024 |
| whole larval brain | 3,016 neurons, about 548,000 synaptic sites; 93 connectivity types | Winding et al. 2023 |
| olfactory projection neurons into the adult mushroom body | about 150, from 51 glomeruli | Li et al. 2020; Aso et al. 2014a |
| adult Kenyon cells (per hemisphere) | about 2,000 (γ 33%, α′/β′ 18%, α/β 49%) | Aso et al. 2009; Aso et al. 2014a |
| inputs per adult Kenyon cell | 2–11 claws, mean 7 (n = 200); "on average, six", one projection neuron per claw | Caron et al. 2013; Li et al. 2020 |
| Kenyon cells with mainly visual input | about 8% | Li et al. 2020 |
| Kenyon cells active to one odour | about 5–10%, a few spikes each | Lin et al. 2014 (introduction, citing recordings); Turner et al. 2008; Honegger et al. 2011 |
| inhibitory feedback neuron (APL) | one per mushroom body, innervating all of it | Lin et al. 2014; Li et al. 2020 |
| compartments | 15, tiled along the Kenyon cell axons | Aso et al. 2014a |
| output neuron types (MBONs) | 21 typical types; 14 atypical types added by the connectome | Aso et al. 2014a; Li et al. 2020 |
| dopamine neuron types (DANs) | 20, each projecting to one or at most two compartments | Aso et al. 2014a |
| larval (first instar) mushroom body | 223 Kenyon cells on the two sides, of which 145 mature; and, as the text counts them, 24 MBONs, 7 DANs, 4 octopamine and 5 other modulatory neurons; one APL per side | Eichler et al. 2017 |

### 3.2 Is the input wiring random or structured?

- **(a)** Mostly random, with bias. Each Kenyon cell "integrates input from a different and apparently random
  combination of glomeruli" (Caron et al. 2013), and odour responses of genetically identified Kenyon cells are
  as different across animals as across cells (Murthy et al. 2008). The connectomes add structure: in the larva
  multi-claw cells are random while single-claw cells are more numerous than chance and each takes a different
  projection neuron (Eichler et al. 2017); in the adult, food-odour projection neurons converge on the same
  Kenyon cells above chance (Zheng et al. 2022; first seen in Zheng et al. 2018), inputs of different senses
  are kept in separate Kenyon cell classes (Li et al. 2020), and attractive and aversive odours are partly
  separated already in the calyx (Seki et al. 2017).
- **(b)** A spike needs several claws at once: the claws of one cell have different tuning and must be coactive
  (Gruntman & Turner 2013); convergence is low and thresholds are high (Turner et al. 2008).
- **(c)** Why these numbers. The dimension of the Kenyon cell code is predicted to be greatest at about the
  observed number of inputs per cell, and sparse wiring beats dense wiring when the input synapses do not learn
  (Litwin-Kumar et al. 2017). Random expansion separates patterns and also amplifies noise, and "the low
  dimensionality of the input layer ... limit[s] the benefit of expansion" (Babadi & Sompolinsky 2014). The
  same design is Marr's cerebellar theory (Marr 1969), and as an algorithm it is a similarity-preserving sparse
  hash (Dasgupta et al. 2017). Despite random wiring, the summed output over many Kenyon cells is similar across
  animals without any learning (Mittal et al. 2020; Endo et al. 2020).

### 3.3 The sparse code and the neuron that enforces it

- **(a)** Sparseness "is controlled by a negative feedback circuit between Kenyon cells and the GABAergic
  anterior paired lateral (APL) neuron". Blocking the loop made responses less sparse, raised correlations
  between odours and "prevented flies from learning to discriminate similar, but not dissimilar, odors" (Lin et
  al. 2014). The locust has the same normalising giant neuron (Papadopoulou et al. 2011), and APL also acts in
  the calyx on the input boutons and Kenyon cell dendrites (Prisco et al. 2021). In the larva APL "synapses
  reciprocally with all mature ipsilateral KCs" (Eichler et al. 2017). In the moth only one or two spikes per
  responding Kenyon cell, at odour onset, support learning (Ito et al. 2008).

### 3.4 Compartments and the plasticity rule

- **(a)** Layout. The axons of all Kenyon cells run through 15 compartments. In each, one or two types of
  dopamine neuron and one or a few output neurons meet the Kenyon cell synapses, "a highly ordered unit that
  can support learning to impose valence on sensory representations" (Aso et al. 2014a). Output neurons code
  valence and bias approach or avoidance as an ensemble (Aso et al. 2014b; Owald et al. 2015; Séjourné et al.
  2011). The Kenyon cell transmitter is acetylcholine (Barnstedt et al. 2016).
  Activating chosen dopamine neurons in place of shock or sugar writes a memory (Schroll et al. 2006;
  Claridge-Chang et al. 2009; Aso & Rubin 2016).
- **(a)** What must coincide and the sign. Kenyon cell activity (the odour) together with dopamine in that
  compartment depresses the active Kenyon-cell-to-output synapses. One pairing of a 1-second odour with four
  1-millisecond light pulses on the dopamine neuron cut the output neuron's response to that odour from 118 ± 8
  to 24 ± 7 spikes, left the other odour nearly unchanged, and lasted the 40 minutes of recording (Hige et al.
  2015). Plasticity is confined to the compartment that received dopamine (Hige et al. 2015; Cohn et al. 2015).
  Learning works by removing drive from an output whose own effect is the opposite behaviour: blocking the M4/6
  output neurons in naive flies "mimics appetitive conditioning", turning avoidance of an odour into approach
  (Owald et al. 2015).
- **(a)** The time window. Dopamine at the same time as or after the odour depresses; dopamine *before* the
  odour potentiates; a shift of "only a few hundred milliseconds" reverses the learned behaviour; an interval of
  6 seconds gives almost no plasticity; two dopamine receptors with different second messengers carry the two
  signs, and flies rewrite the association trial by trial (Handler et al. 2019). Behaviourally the same is seen
  as "relief" learning when shock precedes odour (Tanimoto et al. 2004). Dopamine alone, without odour,
  restores depressed synapses, which is a mechanism of forgetting (Cohn et al. 2015; Berry et al. 2012; Berry et
  al. 2018). Compare the mammalian spine rule in 1.6 (0.3–2 s).
- **(b)** Where. Only 6% of Kenyon-cell-to-output synapses receive a direct dopamine synapse, so dopamine acts
  by volume; dopamine neurons also synapse directly on output neurons, and Kenyon cells synapse back onto
  dopamine neurons (Takemura et al. 2017; Cervantes-Sandoval et al. 2017). Part of the change is postsynaptic
  (Pribbenow et al. 2022), and single boutons of one Kenyon cell change independently (Bilz et al. 2020).
- **(a)** How fast. One short pairing is enough (Hige et al. 2015; Handler et al. 2019). In the classical assay
  one training cycle makes about 95% of flies avoid the odour, and memory decays over hours (Tully & Quinn
  1985).
- **(b)** Compartments differ. With the same optogenetic training, compartments differ in how much training
  they need, how long the memory lasts, their capacity and how easily they are rewritten: memory written by the
  dopamine neuron of one γ compartment is full after a single training and "largely decayed by 24 hr", while
  four-day memory needed ten spaced trainings and dopamine neurons of the γ2, α′1, α′2 and α2 compartments
  together (Aso & Rubin 2016). "Different learning rules are executed
  in seemingly parallel memory systems."

### 3.5 Consolidation across compartments, and recurrence

- **(a)** Spacing and protein synthesis. Ten training cycles with rests give long-term memory that shows "no
  appreciable decay over 7 days" and needs protein synthesis; massed training gives a memory that is gone in 4
  days and does not (Tully et al. 1994); long-term memory needs CREB (Yin et al. 1994), as in mice
  (Bourtchuladze et al. 1994).
- **(a)** Memory moves between Kenyon cell classes. Output from α′/β′ cells is needed to acquire and stabilise
  and not to retrieve; α/β output is needed to retrieve (Krashes et al. 2007); long-term memory needs the
  vertical lobes (Pascual & Préat 2001); all three classes are involved in retrieving short- and
  intermediate-term memory, and the authors describe the change with time as "a system-like consolidation
  process" (Cervantes-Sandoval et al. 2013); a calcium trace appears in the α branch 9–24
  hours after spaced training, not at 3 hours (Yu et al. 2006). Output is not needed while learning, only at
  retrieval (Dubnau et al. 2001). Two output pathways retrieve the phases of aversive memory (Bouzaiane et al.
  2015).
- **(b)** The transfer is driven by loops. A reward dopamine neuron and the output neuron of the same
  compartment form a feedback loop needed for acquiring and consolidating long-term memory (Ichinose et al.
  2015); slow oscillations of two pairs of dopamine neurons after spaced training gate it (Plaçais et al. 2012);
  during spaced training one Kenyon cell circuit disinhibits a dopamine neuron that turns on gene expression in
  another (Awata et al. 2019); after spaced training a second, slower "safety" memory forms for the unpaired
  odour at other junctions (Jacob & Waddell 2020). For courtship memory, dopamine neurons used in learning are
  reactivated in sleep (Dag et al. 2019).
- **(a)** Recurrence. Output neurons feed back to dopamine neurons, within and across compartments. Extinction
  is a new, opposite memory in another compartment, written because the expected punishment did not come, and
  the two coexist (Felsenberg et al. 2017; Felsenberg et al. 2018). The larval connectome shows this feedback
  in full: dopamine neurons "compare convergent feedback from aversive and appetitive systems" (Eschbach et al.
  2020), and in a model trained on such a circuit a reward prediction error emerges across the dopamine
  population (Jiang & Litwin-Kumar 2021) **(c)**. In the whole larval brain "the brain's most recurrent
  circuits comprised the input and output neurons of the learning center" (Winding et al. 2023). Kenyon cells
  also synapse on each other, axon to axon, with no relation to the similarity of their inputs (Eichler et al.
  2017).
- **(b)** Novelty without a teacher. Output neurons of the α′3 compartment respond strongly to a new odour and
  the response "is rapidly suppressed upon repeated exposure"; this needs the compartment's dopamine neuron,
  which the odour itself drives; activating these output neurons causes the alerting response and silencing
  them removes it (Hattori et al. 2017). A familiarity memory, written by the stimulus alone, read out as
  novelty.

### 3.6 How much is hard-wired, how much learned

- **(a)** Hard-wired: the cell types and their counts, the compartments, which dopamine neuron goes where. The
  pattern of projection-neuron-to-Kenyon-cell connections "forms normally in the absence of most olfactory
  sensory activity" (Hayashi et al. 2022). Kenyon cells "produce fixed distributions of dendritic claws" and the
  input side adjusts, so the convergence ratio is set by development and sparse responses survive changes in
  cell number (Elkahlah et al. 2020).
- **(a)** Units are added over development, not during learning. Four neuroblasts per hemisphere make Kenyon
  cells from the embryo to late in the pupa, twice as long as other neuroblasts (Ito & Hotta 1992). In the
  first-instar larva 78 of 223 Kenyon cells are still immature; single-claw cells are born first and "as
  additional KCs are added, the advantage of single-claw KCs diminishes" (Eichler et al. 2017; Winding et al.
  2023).
- **(a)** Learned: the strength of Kenyon-cell-to-output synapses (3.4). **(b)** And slowly, structure: after
  appetitive long-term memory the number of input microglomeruli responding to the trained odour increases,
  blocked by protein synthesis inhibition (Baltruschat et al. 2021); the honeybee shows the same (Hourcade et
  al. 2010). Fibre number in the adult fly's mushroom body rises about 15% in the first week and is lower in
  isolated or antenna-deprived flies (Technau 1984; Heisenberg et al. 1995); bees' mushroom bodies change with
  the move from nursing to foraging (Withers et al. 1993).
- **(b)** The mushroom body is not only olfactory: visual and olfactory memories use the same Kenyon cell
  output and dopamine neurons (Vogt et al. 2014), with separate Kenyon cell classes per sense (Li et al. 2020).
  Review: Modi et al. 2020 (pattern separation, convergence, plasticity).

### 3.7 What the whole-brain connectomes say in general

- **(a)** Many small types. 8,453 types among about 140,000 neurons, cell types and
  strong connections are stereotyped between brains, with "occasional variability in neuron count and
  connectivity" (Schlegel et al. 2024; Schlegel et al. 2021; Scheffer et al. 2020). The optic lobe alone is a
  catalogue of types with wiring rules (Matsliah et al. 2024). The mushroom body is the exception: many near
  identical cells, wired at random.
- **(a)** Recurrent and rich-club. The adult network "displays rich-club organization, with a large population
  (30% of the connectome) of highly connected neurons", some integrators and some broadcasters (Lin et al.
  2024). The larval brain has a "highly recurrent architecture, abundant feedback from descending neurons", and
  most of its hubs are "pre- or postsynaptic to the learning center" (Winding et al. 2023).
- **(a)** Senses converge early. In the larva only 12–14% of brain neurons receive from one sense alone within
  5–8 synaptic steps (Winding et al. 2023). In the adult, olfactory third-order neurons receive other senses and
  memory-related feedback (Bates et al. 2020).
- **(b)** Development changes wiring on a fixed scaffold. Eight nematode brains from birth to adulthood keep
  their geometry while connections are added and strengthened; sensory and motor pathways remodel most, the
  central decision circuit least; individuals differ (Witvliet et al. 2021; adult wiring: Varshney et al. 2011;
  Cook et al. 2019).

### 3.8 Limits of inferring learning from wiring

- **(a)** A connectome has no weights in use, no neuromodulatory state, no dynamics. Circuits with known wiring
  produce different behaviour under different modulators (Bargmann & Marder 2013); in the nematode the map of
  monoamine and peptide signalling barely overlaps the synaptic one (Bentley et al. 2016); what else the fly
  needs is listed by Scheffer & Meinertzhagen 2021. Standard analysis methods applied to a microprocessor with
  known wiring fail to recover how it works (Jonas & Kording 2017).
- **(b)** Wiring does predict a good deal of *fixed* function: a network constrained by the connectome predicts
  responses across the fly's visual system (Lappalainen et al. 2024); a spiking model from wiring and
  transmitter identity predicts feeding and grooming circuits (Shiu et al. 2024); the dominant dynamics come
  from many small, nearly independent circuits (Pospisil et al. 2024).
- **[I]** For learning the limit is sharper. One brain at one moment shows where plasticity *can* happen (the
  convergence of dopamine neurons on Kenyon-cell-to-output synapses) and not what was learned: the memory is in
  synaptic strength, the rule and its time window came from physiology (3.4), and the direct dopamine contacts
  are a small minority of the modulated synapses (Takemura et al. 2017). The connectome contributed the
  *architecture* of the learner: an expansion wired by development, one normalising neuron, a teaching signal
  per compartment, and feedback from output to teacher.

## 4. Computational models that grow and prune

| model | how it decides to add or remove | what is not local | what it showed | read |
|---|---|---|---|---|
| Competitive learning, self-organising map (Rumelhart & Zipser 1985; Kohonen 1982) | nothing is added; a fixed set of units is claimed by winner-take-all | the winner search; the map's shrinking neighbourhood schedule | feature discovery; but learning is "temporally unstable" in a changing world (Grossberg 1987) | listing; Grossberg 1987 abstract |
| Conscience (DeSieno 1988) | a unit that wins too often is handicapped | a designer's win-count bias | all units get used | listing only |
| Growing cell structures, topology-representing networks (Fritzke 1994; Martinetz & Schulten 1994) | edges by competitive Hebbian learning between the two nearest units | as below | topology learned from data | listing only |
| Growing neural gas (Fritzke 1995) | every λ inputs, "determine the unit q with the maximum accumulated error" and insert a unit halfway to its worst neighbour; edges age and are removed past a maximum age; units without edges are removed | the insertion schedule λ; a global search for the largest error; a designer's stopping criterion ("net size or some performance measure") | no parameters that change over time; follows a distribution | full text |
| Grow-when-required (Marsland et al. 2002) | adds a node "whenever the network in its current state does not sufficiently match the input" | an activity threshold and a habituation threshold set by hand **[M]** | handles a changing input distribution; used for novelty detection | abstract |
| Adaptive resonance, ART (Carpenter & Grossberg 1987; Grossberg 1980; Grossberg 2013; Grossberg 2017; Carpenter et al. 1991; survey: Brito da Silva et al. 2019) | the winner's learned expectation is matched against the input; if the match is below the vigilance ρ, an orienting burst resets the winner and the search goes on, ending at an uncommitted unit | the reset is a global, nonspecific signal (which is how arousal works); the search is serial; ρ is a parameter (the theory makes it a neuromodulator level, acetylcholine in Grossberg 2017) | stable learning in a non-stationary world; high vigilance gives specific categories, low gives general ones | abstracts; Grossberg 2017 full text |
| Structural plasticity as storage (Chklovskii et al. 2004; Poirazi & Mel 2001; Knoblauch et al. 2014) | random formation of synapses among potential sites, kept if used and removed if not | none in principle | much higher capacity per synapse than weight change alone; with consolidation explains graded amnesia and the spacing effect | abstracts |
| Homeostatic structural plasticity (Butz & van Ooyen 2013; Butz et al. 2014; Gallinaro & Rotter 2018; Diaz-Pier et al. 2016; reviews Butz et al. 2009; Fauth & Tetzlaff 2016) | a neuron below its activity set-point grows synaptic elements, above it retracts them; free elements pair at random | none; the set-point is a parameter | reproduces cortical reorganisation after a retinal lesion; Hebbian-like assemblies emerge from a purely homeostatic rule | abstracts; Butz 2014 full text |
| Spine-level rules (Deger et al. 2012; Hawkins & Ahmad 2016; Limbacher & Legenstein 2020; Spiess et al. 2016; Bourjaily & Miller 2011) | each potential synapse has a slow "permanence"; it is connected above a threshold, raised by coincidence, lowered otherwise | none | cooperative multi-contact connections; clustered synapses; faster learning with fewer connections | abstracts; Hawkins full text |
| Rewiring as sampling (Kappel et al. 2015; deep rewiring, Bellec et al. 2017; Hiratani & Fukai 2018) | a connection whose parameter crosses zero goes dormant and a random dormant one is activated; total number fixed | deep rewiring uses back-propagated gradients for the weights | very sparse networks trained with small loss; rewiring is the resampling step of a particle filter | abstracts |
| Sparse evolutionary training; RigL (Mocanu et al. 2018; Evci et al. 2020) | remove the smallest weights each epoch; regrow at random (SET) or where the gradient is largest (RigL) | global ranking of weights; gradients | sparse-from-the-start training matches dense | abstracts |
| Cascade-correlation (Fahlman & Lebiere 1990); as a model of development (Mareschal & Shultz 1996; Shultz 2012; Shultz et al. 2007) | when error stops falling, train candidate units to correlate with the residual error, add the best, freeze its input weights | a global error signal and a designer's patience test for "stalled"; no back-propagation through layers | builds its own depth; stage-like development, each stage following a recruitment | proceedings page; listings; abstract |
| Constructivist manifesto and its critics (Quartz & Sejnowski 1997; Elman 1993; Marcus 1998; Westermann et al. 2007) | representational power grows with learning; "starting small" | – | Marcus: the constructive networks do not generalise as children do, so they give no support for constructivism | abstracts |
| Dentate neurogenesis models (Chambers et al. 2004; Becker 2005; Wiskott et al. 2006; Aimone et al. 2009; Aimone et al. 2011; Weisz & Argibay 2012) | new units arrive at a steady rate; young units are more plastic and more excitable; old ones are stable | the birth rate is given | new plastic units adapt to what is qualitatively new without interference; young units link events close in time; turnover costs old memories | abstracts |
| Network expansion in deep learning (Rusu et al. 2016; Yoon et al. 2017; Draelos et al. 2016; review Parisi et al. 2019) | add a column or units per task, or when reconstruction error is high | task boundaries given by the trainer; gradients | no forgetting, at the cost of growth | abstracts |
| Protecting old weights instead of adding (Kirkpatrick et al. 2017; Zenke, Poole & Ganguli 2017; Fusi et al. 2005; Benna & Fusi 2016; Roxin & Fusi 2013) | nothing added; each synapse carries slower hidden variables or an importance that lowers its plasticity | importance needs a task loss in the first two; the cascade models are local | long retention with high initial plasticity; memory lifetime grows with the number of time scales or stages | abstracts |

- **[I]** What this adds up to. Every growing model needs a signal for "the present structure does not cover
  this input". The engineering models take it from a schedule (growing neural gas), an error plateau
  (cascade-correlation) or a task label (progressive networks). The two that take it from inside are ART (match
  below vigilance) and grow-when-required (weak activation of a unit that has already habituated). Biology's
  version of that signal is section 5.
- **(a)** The stability side is the old result that a single set of fast weights overwrites itself
  (McCloskey & Cohen 1989, listing only; French 1999; Abraham & Robins 2005; Mermillod et al. 2013), that
  Hebbian growth needs fast normalisation and not only slow homeostasis (Zenke, Gerstner & Ganguli 2017;
  synaptic scaling: Turrigiano et al. 1998), and that anti-Hebbian lateral inhibition yields a sparse,
  decorrelated code (Földiák 1990). Time scales of the mechanisms are reviewed by Tetzlaff et al. 2012.

## 5. What decides between recruiting and refining

- **(a)** Novelty has its own signal and it habituates at once. Locus coeruleus neurons of a freely exploring
  rat fire to a new object or place and the response "habituated after one single visit" (Vankov et al. 1995).
  Their firing is "especially sensitive to environmental novelty", and stimulating them reproduces the memory
  benefit of novelty through dopamine release in the hippocampus (Takeuchi et al. 2016; Kempadoo et al. 2016);
  input from locus coeruleus to CA3 is needed to learn a new context in one trial (Wagatsuma et al. 2018). In
  people the midbrain dopamine area codes absolute novelty and hippocampal damage reduces the novelty response
  (Bunzeck & Düzel 2006; Knight 1996). Reviews: Ranganath & Rainer 2003; Sara 2009; Poe et al. 2020.
- **(a)** Novelty lowers the threshold for plasticity and rescues weak memories. Brief exposure to a new
  environment lowered the threshold for LTP in CA1, by dopamine (Li et al. 2003); weak training that gives only
  short-term memory becomes long-term if a novel, not a familiar, environment is explored close in time, which
  needs dopamine receptors and new protein ("behavioural tagging", Moncada & Viola 2007). Rapid place-field
  formation by plateau potentials is enriched in a novel context and decays with experience (Priestley et al.
  2022; rule: Bittner et al. 2017).
- **(c)** Where the signal is computed. The hippocampus as comparator of what is predicted with what arrives
  (Vinogradova 2001; Kumaran & Maguire 2007); a loop in which hippocampal novelty drives dopamine neurons which
  enable hippocampal LTP (Lisman & Grace 2005); two systems, one for novelty that fits what is known and feeds
  slow consolidation, one for novelty unlike anything known that gives distinct, lasting episodic memories
  (Duszkiewicz et al. 2019). **(b)** In visual cortex locus coeruleus axons carry "unsigned visuomotor
  prediction errors" and their stimulation speeds the plasticity that follows (Jordan & Keller 2023; framework:
  Keller & Mrsic-Flogel 2018). Novelty and surprise are different quantities (Barto et al. 2013).
- **(c)** What the modulators mean. Acetylcholine signals expected uncertainty and noradrenaline unexpected
  uncertainty (Yu & Dayan 2005), noradrenaline being an "interrupt" (Dayan & Yu 2006) or a "network reset"
  (Bouret & Sara 2005); tonic locus coeruleus activity goes with leaving a task to explore (Aston-Jones & Cohen
  2005). **(b)** Learning rate in people follows inferred change points and pupil-linked arousal (Nassar et al.
  2012) and estimated volatility (Behrens et al. 2007). Dopamine neurons report reward prediction error
  (Schultz et al. 1997) **(a)**. Acetylcholine strengthens feedforward input over recurrent recall and enhances
  synaptic change, a switch from retrieving to storing (Hasselmo et al. 1996; Hasselmo 2006).
- **(a)** A modulator paired with an input is enough to rewrite adult cortex. Tone paired with nucleus basalis
  stimulation retunes auditory cortex (Bakin & Weinberger 1996; Kilgard & Merzenich 1998), by a brief loss of
  inhibition that is rebalanced over hours (Froemke et al. 2007; fear learning needs the same disinhibition,
  Letzkus et al. 2011); pairing with locus coeruleus changes A1 for hours and perception for weeks (Martins &
  Froemke 2015).
- **(a)** The hippocampus shows the recruit-or-refine decision directly. Small changes to an enclosure alter
  firing rates within the same cells of CA3; larger differences recruit "nonoverlapping cell assemblies"
  (Leutgeb et al. 2007); between two learned shapes place cells "abruptly and simultaneously switch" (Wills et
  al. 2005); review: Colgin et al. 2008. Same-or-new is decided by how far the input is from what is stored.
- **(c)** The normative reading. An animal infers whether an observation comes from a known cause or a new one:
  small prediction errors update the old memory, large ones create a new one (Gershman et al. 2010; Gershman et
  al. 2017; reminders and prediction error in people: Sinclair & Barense 2019). ART's vigilance is the same
  decision with a fixed threshold (section 4). **(b)** Prior knowledge works the other way: what fits an
  existing schema is assimilated into cortex after one trial and becomes independent of the hippocampus quickly
  (Tse et al. 2007), consistent with slow cortical learning (McClelland 2013).
- **[I]** Put together: recruit when the input is far from everything stored (a mismatch signal, broadcast as
  arousal); refine when it is near; and in both cases let the broadcast scale how much anything changes. The
  stability-plasticity dilemma named by Grossberg 1980 is then handled by gating, not by one learning rate.

## 6. Speed

- **(a)** One-shot learning exists and has its own machinery: a single odour-dopamine pairing in the fly (3.4);
  taste aversion from one pairing across a long delay (Garcia & Koelling 1966, listing only); place fields
  created by a few plateau potentials, the rule spanning seconds (Bittner et al. 2017: "five pairings");
  a new context learned in one trial (Wagatsuma et al. 2018); a child's fast mapping of a word or a fact,
  tested after a week and a month (Markson & Bloom 1997), though at 24 months retention after a few minutes is poor without explicit naming (Horst &
  Samuelson 2008).
- **(a)** Making it last takes hours and needs new protein. LTP itself can last from hours to a year (Bliss &
  Lømo 1973; Abraham et al. 2002). Protein synthesis inhibitors block long-term and spare short-term memory
  (Flexner et al. 1963; Davis & Squire 1984, listing only; Kandel 2001). A potentiated synapse sets a tag that
  captures proteins made elsewhere in the cell for "less than three hours" (Frey & Morris 1997). In *Aplysia*
  long-term sensitisation grows new sensory varicosities and active zones within 48 hours (Bailey & Chen 1983;
  Bailey & Chen 1989; review Bailey & Kandel 1993, listing only). A motor memory is disrupted by learning a
  second task until about 5 hours have passed (Brashers-Krug et al. 1996; Shadmehr & Brashers-Krug 1997; Walker
  et al. 2003).
- **(a)** Reorganising it across the brain takes weeks. Hippocampal lesions made 1 day after contextual fear
  conditioning abolish the memory, lesions were also made at 7, 14 and 28 days, and the paper concludes that
  the hippocampus has "a time-limited role" (Kim & Fanselow 1992); in H.M. recent memories
  were lost and old ones spared (Scoville & Milner 1957, listing only). Reviews: Squire & Alvarez 1995;
  Frankland & Bontempi 2005; Dudai et al. 2015. Prefrontal engram cells are created at learning but are silent;
  they "became functionally mature with time" with hippocampal support while hippocampal ones "gradually
  became silent" (Kitamura et al. 2017; Tonegawa et al. 2018); the cortical cells must be tagged at encoding (Lesburguères et al. 2011). Sleep
  and waking rest carry the reactivation (Diekelmann & Born 2010; Rasch & Born 2013; Tambini & Davachi 2019).
  Skill has the same speeds: fast gains within a session, "a period of consolidation of several hours", then
  slow gains, with a larger motor cortex representation after 3 weeks (Karni et al. 1998).
- **(a)** Minimum times for structure, collected from section 1: spine growth, seconds to minutes; contact, tens
  of minutes; synapse, 15–19 hours to 4 days; first myelinating cells, 2.5–4 hours; more synapses per neuron in
  a trained cortex, 7 days; a new granule cell wired in, 2–4 weeks, most plastic at 4–6 weeks; spine selection,
  days to weeks; developmental pruning, years in humans and weeks in mice.
- **(c)** Is slowness a constraint or a feature? Both, and the theory is clear about the feature. A network that
  finds shared structure must learn each item gradually, interleaved with the others, or new items destroy old
  structure; hence a fast store that replays into a slow one (McClelland et al. 1995; Kumaran et al. 2016).
  Synapses with several internal time scales, or memory passed along a chain from more to less plastic stages,
  escape the trade-off between how strongly and how long a memory is held; lifetime grows with the number of
  stages (Fusi et al. 2005; Roxin & Fusi 2013; Benna & Fusi 2016). Structural change adds capacity because the
  choice of *which* connections exist stores information (Chklovskii et al. 2004; Knoblauch et al. 2014).
  Spacing works because consolidation steps have refractory times (Cepeda et al. 2006; Smolen et al. 2016; fly:
  Tully et al. 1994).
- **(b)** Forgetting is active and useful: dopamine-driven forgetting in the fly, with a Rac-dependent pathway
  (Berry et al. 2012; Shuai et al. 2010; Davis & Zhong 2017); neurogenesis and microglia in mammals (Akers et
  al. 2014; Wang et al. 2020); arguments that decay and transience are designed (Hardt et al. 2013; Richards &
  Frankland 2017).

## What this says about the four measured facts [I]

These are inferences from the literature to the learner's measurements, not findings.

- **Scores rise and then slow.** Expected of any system; in animals the synapse count keeps changing after the
  score has flattened (Kleim et al. 2004; Reed et al. 2011), so a plateau is not a signal the brain is known to
  act on. The signals it acts on are novelty, mismatch and reinforcement.
- **Four times as many sound units changed nothing.** Consistent with the expansion results: the benefit of
  more units is limited by the dimension of the input (Babadi & Sompolinsky 2014) and depends on inputs per unit
  and code sparseness (Litwin-Kumar et al. 2017). The fly uses about 2,000 Kenyon cells for about 150 input
  neurons, each cell reading about 6 of them, with 5–10% active. A unit that reads all 128 detectors, with one
  winner, is at the other end of each of those three numbers.
- **A second visual layer changed nothing.** The fly's learning circuit is shallow by design (input, expansion,
  readout) and its power is in parallel types and in gating (docs/FLY.md reached the same point from the motor
  side). Nothing here predicts a gain from stacking an ungated layer.
- **Raised among thirty voices, the sound units learn nothing useful.** Three parallels. Competitive learning
  with no match test is unstable when the input keeps shifting: each new voice recodes the units claimed by the
  last (Grossberg 1987). Auditory cortex reared in unstructured sound does not form its map and stays immature
  (Chang & Merzenich 2003). And infants do not start talker-general: at 7.5 months a familiarised word is
  recognised across two talkers of the same sex and not across a male and a female talker, at 10.5 months
  across sexes (Houston & Jusczyk 2000); the newborn's preferred voice is one, the mother's (DeCasper & Fifer
  1980); 7- to 9-month-olds taught a word with talker variability had "difficulty forming the word-object link"
  (Bulgarelli & Bergelson 2022). Variability across talkers *helps* later, in infants already learning words,
  by showing which dimension matters (Rost & McMurray 2009), and trained infants transfer a vowel contrast
  from a male talker to female and child talkers (Kuhl 1979). The order in the infant is one or a few voices
  first, then many.

## Candidate mechanisms for a simulated learner

Ordered by how well established the biology is. The forms are the surveyor's proposals **[I]**; the numbers in
them are the ones quoted above with their papers. Biological times are given as measured (seconds to years);
how a life of minutes maps onto them is a decision this survey cannot make, and the ratios between the time
constants are the part to keep (formation : selection : pruning is roughly minutes : days–weeks : years, or
1 : 10^3–10^4 : 10^5–10^6).

### 1. Overproduce links, then prune by use (a)

- **Biology.** 1.1, 1.6. Peak synapse density about 50% above adult (twofold to threefold for prefrontal
  spines), reached early in sensory areas and late in association areas; removal is activity-dependent,
  relative among neighbours, faster at first; deprivation *prevents* removal.
- **Smallest form.** State per link: weight, and a slow use trace (coincidence of pre and post, time constant
  long against a single experience). Each unit starts with more input links than it will keep (1.5–3 times).
  Removal is decided per receiving unit: the links whose use trace is lowest *relative to that unit's other
  links* lose weight (heterosynaptic depression when neighbours are potentiated, Oh et al. 2015; Royer & Paré
  2003) and are removed when they have stayed near zero; the removal rate falls with age of the unit. No input,
  no pruning (Zuo, Yang et al. 2005). The signal comes from inside the unit: its own coincidences.
- **Should emerge.** Unused links disappear; each unit's fan-in narrows to the detectors that co-occur for it;
  the code gets sparser and more selective; sensory layers finish before the layers that read them.
- **Wrong shortcut.** A global weight threshold tuned on a score; removing a fixed percentage on a schedule
  whatever was used; pruning units instead of links; pruning while input is absent.
- **Observation that would show it.** Fan-in per unit over life follows the rise-and-fall curve of Huttenlocher
  1979 with the sensory layer peaking first (Huttenlocher & Dabholkar 1997); a learner deprived of one sense
  keeps the links of that sense (Zuo, Yang et al. 2005).

### 2. A sparse code held by one inhibitory feedback unit (a)

- **Biology.** 2.3, 3.3. APL in the fly; parvalbumin and somatostatin interneurons in mammals. Blocking it
  enlarges the active set, raises correlations and hurts fine discrimination only.
- **Smallest form.** One unit per layer sums the layer's activity and subtracts in proportion from every unit
  (and, as in the calyx, from their inputs); units also need several inputs at once to fire (Gruntman & Turner
  2013). The active fraction is whatever the loop settles to; the fly's is 5–10% (Lin et al. 2014).
- **Should emerge.** The number of units active for a stimulus stays constant whatever its strength
  (Josselyn & Frankland 2018); similar stimuli share some units (generalisation, Hige et al. 2015) and differ in
  others; a memory is a set, so one unit's loss costs little.
- **Wrong shortcut.** Exactly one winner; a hard top-k with a chosen k; a number of clusters set by the
  designer.
- **Observation.** Removing the inhibitory unit should reproduce Lin et al. 2014: similar sounds confused,
  dissimilar ones not.

### 3. Links form fast and are kept only if used again (a)

- **Biology.** 1.2, 1.3, 2.1. About 10% new spines within an hour of new learning; most gone in two weeks;
  those active again are stabilised; silent synapses are the stock (about 25% of synapses in adult cortex,
  Vardalaki et al. 2022); a random birth-and-death term runs underneath.
- **Smallest form.** Every unit keeps a pool of *potential* links, each with a permanence between 0 and 1
  (the device of Hawkins & Ahmad 2016; Poirazi & Mel 2001). A potential link is silent; coincidence of its
  input with the unit's activity raises permanence and above a threshold the link transmits; without
  coincidence permanence decays; at zero the potential link is returned and another input is sampled at random
  (Kappel et al. 2015). Three time constants, from 1.3: growth minutes, becoming effective about a day,
  survival decided over two weeks. A small random drift on all permanences (Yasumatsu et al. 2008).
- **Should emerge.** Units are claimed gradually over the life, since links to new things keep forming; a new
  voice or kind of scene builds on silent links of units that are weakly driven and does not overwrite strong
  ones; total link count stays roughly constant while its membership changes (Xu et al. 2009); what is practised
  no longer adds links.
- **Wrong shortcut.** Adding links or units on a schedule or when a score plateaus; all-to-all weights with no
  membership; making new links permanent at once.
- **Observation.** The survival curve of new links should look like Xu et al. 2009 and Yang et al. 2009 (about
  half of learning-induced links at two weeks of practice, a few percent of unpractised ones at months); new
  links should cluster on units already involved (Fu et al. 2012).

### 4. Plasticity gated by a novelty signal over a seconds-long trace (a)

- **Biology.** 1.6, 3.4, 3.5, 5. Coincidence leaves a trace of about a second (0.3–2 s in mouse spines; under a
  second for the sign and nothing at 6 s in the fly); a broadcast modulator converts traces into change.
  Novelty neurons fire to the new and habituate in one exposure.
- **Smallest form.** Each link keeps an eligibility trace decaying over 1–2 s. One scalar per layer is
  broadcast: novelty. It is computed inside the learner in the fly's way (Hattori et al. 2017): a readout unit
  receives all the layer's active units through links that *depress* each time they are used, so its response
  is large for an unfamiliar pattern and small for a familiar one; that response is the broadcast. Weight
  change = trace × broadcast. Reinforcement, where the learner has it, is a second broadcast with the same
  form.
- **Should emerge.** Fast learning of what is new and near silence for what is known, with no learning-rate
  schedule; the thirty-voices case stops recoding old units on every utterance once voices are familiar;
  learning restarts by itself when the world changes.
- **Wrong shortcut.** A learning rate that falls with age by decree; a novelty threshold tuned for a score; a
  novelty signal computed outside the learner from labels.
- **Observation.** The broadcast should habituate within one to a few exposures (Vankov et al. 1995) and
  recover for a new stimulus; pairing any input with an artificially raised broadcast should enlarge that
  input's representation (Kilgard & Merzenich 1998).

### 5. Plasticity that closes by what has been learned, not by the clock (a)

- **Biology.** 2.4. Opens when inhibition matures, closes with structural brakes; structured input closes it,
  noise and deprivation keep it open; sensory areas first.
- **Smallest form.** A layer's link turnover (candidate 3) and pruning (candidate 1) run at a high rate until
  its inhibitory loop (candidate 2) holds a stable active fraction *and* its units respond reliably to repeated
  input; a slow brake variable then rises with accumulated reliable activity and lowers the rates toward the
  adult values (3–5% turnover per two weeks against 13–20%, Zuo, Lin et al. 2005). The brake is released by a
  strong broadcast (candidate 4), as in the adult experiments.
- **Should emerge.** Units claimed over a period whose length depends on the input: a clear single voice closes
  the sound layer early, thirty voices or noise keep it open longer (Chang & Merzenich 2003); early categories
  bias later ones (Kuhl et al. 1992).
- **Wrong shortcut.** Freezing after a fixed number of ticks or minutes; freezing when the last unit has been
  claimed.
- **Observation.** Native categories sharpen while unused contrasts are lost over the equivalent of 6–12 months
  (Kuhl 2004; Maurer & Werker 2014).

### 6. Allocation by excitability (a in rodents, from a small group of laboratories)

- **Biology.** 2.2. The most excitable driven neurons win; winners stay excitable for hours (1.5–6 h and not
  18–24 h); the size of the set is fixed by inhibition.
- **Smallest form.** State per unit: an excitability term added to its input before the competition of
  candidate 2. It has a slow random fluctuation, rises when the unit takes part in a stored event and decays
  back with a time constant of about 6 hours of the learner's day. Nothing else.
- **Should emerge.** A memory lands on the units that were most excitable; events close in time share units
  and recall each other, events a day apart are separate (Cai et al. 2016; Rashid et al. 2016); different units
  are favoured on different days, so use spreads over the population without a counter.
- **Wrong shortcut.** Assigning the next free unit; round-robin; a usage counter that forces equal use
  (conscience, DeSieno 1988); linking events by a rule on their time stamps.
- **Observation.** Overlap between the unit sets of two events as a function of the interval between them
  should fall from high at hours to chance at a day.

### 7. Offline selection and consolidation (b for the cellular mechanism, a for the behavioural fact)

- **Biology.** 1.6, 3.5, 6. Sleep reactivates task neurons, stabilises some new spines, removes most, and
  scales the rest down sparing the largest; memories move to other circuits over days to weeks, in flies too.
- **Smallest form.** In sleep the units used in the day are reactivated in the absence of input; links
  coactive again gain permanence, new links not reactivated lose it faster; all weights scale down by a common
  factor except the strongest (about 18% in area and about 80% of synapses in de Vivo et al. 2017). This is the
  project's existing sleep with a selection rule on new links added (docs/PRUNING.md).
- **Should emerge.** Room for new links next day (Li et al. 2017); spaced exposure better kept than massed.
- **Wrong shortcut.** Pruning in sleep by a global threshold; replaying stored inputs from a buffer the brain
  does not own.
- **Observation.** New-link survival higher with sleep between sessions; the spacing effect (Tully et al. 1994;
  Cepeda et al. 2006).

### 8. Links with several time scales (a that they exist; c for the particular models)

- **Biology.** 3.4, 3.5, 6. Fly compartments that learn in one trial and forget in a day beside ones that need
  spaced trials and last days; early and late LTP; tag and capture within three hours.
- **Smallest form.** Two or three sets of readout links from the same units, each with its own learning rate
  and decay, the slower fed only when the faster has been confirmed repeatedly (Benna & Fusi 2016; Roxin & Fusi
  2013); or one link with a fast and a slow variable.
- **Should emerge.** One-shot recall that fades unless repeated; slow knowledge that survives a burst of new
  input.
- **Wrong shortcut.** One learning rate tuned to trade the two off.
- **Observation.** Retention curves with two slopes (Tully & Quinn 1985; Tully et al. 1994).

### 9. A reserve of young units (a in rodents and birds; disputed for adult humans; high in infancy)

- **Biology.** 1.5. Continuous supply; young units more excitable and plastic for a window (4–6 weeks of cell
  age); half die unless driven; they help separate similar inputs and cost some old memories.
- **Smallest form.** Not all units are present at birth: a steady trickle matures over the life (the fly makes
  Kenyon cells through all of development; the infant dentate gyrus is still filling). A young unit has high
  excitability (so candidate 6 gives it the new things) and fast links; it is removed if it has not been
  recruited within its window. The rate is developmental, a given, and is *not* driven by performance.
- **Should emerge.** New kinds of input land on young units and leave old ones alone (Wiskott et al. 2006);
  better separation of similar inputs (Clelland et al. 2009); some forgetting of early memories (Akers et al.
  2014).
- **Wrong shortcut.** Adding units when the score stalls; adding units per task or per talker.
- **Observation.** Which units respond to a late-introduced voice or scene: predominantly late-born ones.

### 10. Recruit on mismatch (c as a brain mechanism; the hippocampal observation is a)

- **Biology.** 4, 5. ART's vigilance; grow-when-required; latent-cause inference; in the hippocampus small
  changes modulate the same cells and large changes call a new set.
- **Smallest form.** No separate mechanism if 2, 4 and 6 are present **[I]**: when the input matches no stored
  pattern well, the units it drives are weakly driven, the novelty broadcast is high, and the units that win
  are the excitable, uncommitted ones, which then learn fast. If an explicit match test is wanted, it is the
  comparison of the winner set's learned expectation with the input, and a failed match briefly suppresses
  that set so that the next most excitable set wins (the reset of ART).
- **Should emerge.** A new voice or scene recruits new units and does not overwrite old ones; a variant of a
  known thing refines the old units.
- **Wrong shortcut.** A vigilance value chosen to give a wanted number of categories; inserting a unit every N
  inputs at the place of greatest error (growing neural gas); a designer-set number of clusters.
- **Observation.** A graded change of the input gives first a rate change in the same units and then an abrupt
  switch of the active set (Leutgeb et al. 2007; Wills et al. 2005).

### What the fly's mushroom body would be in this learner

| fly | what it does | in this learner | the difference that matters |
|---|---|---|---|
| about 150 projection neurons from 51 glomeruli | dense, low-dimensional description of the stimulus | the eye's 256 filters; the ear's 128 detectors | none in kind |
| about 2,000 Kenyon cells, each reading about 6–7 inputs chosen mostly at random and fixed by development, firing only when several are coactive | sparse, high-dimensional expansion; not learned | the 2,048 sound units and 2,048 letter units | here each unit reads all inputs and is *learned* as a prototype in the first minutes; in the fly the fan-in is small and random and the unit never learns its input (only slowly, after long-term memory, Baltruschat et al. 2021). Expansion ratio is about 13:1 in the fly and 16:1 here, so the count is not the problem |
| one APL neuron, global feedback inhibition | holds 5–10% of Kenyon cells active | the winner-take-all competition | one winner in 2,048 (0.05%) is one to two hundred times sparser than the fly's code; with one winner two similar sounds share nothing or everything |
| Kenyon-cell-to-output synapses, depressed when odour and dopamine coincide within about a second | the only fast learned weights | the Hebbian links from units to the eye's code | here the links are plain Hebbian and ungated; in the fly nothing changes without the teaching signal, the sign depends on order, and the default change is depression |
| 20 dopamine neuron types, one or two per compartment | say *when* to learn and with what value; driven by reward, punishment, and by the stimulus itself (novelty) | nothing | the missing part; the smallest version is the novelty compartment (candidate 4) |
| 21 output neuron types reading all Kenyon cells | a few numbers per stimulus: approach, avoid, novel | the eye's code as the target of the links | the fly does not reconstruct one sense from another; it reads a handful of values. Linking sound units to the eye's code is closer to cortical association than to the mushroom body |
| 15 compartments with different speed and persistence; transfer from γ and α′/β′ to α/β over hours to days | several memories of the same event on different time scales | one set of links | candidate 8 |
| output-to-dopamine feedback, within and across compartments | the teaching signal shrinks when the outcome is predicted; extinction as a second memory | nothing | prediction error computed locally; needed once the learner has reinforcement |
| Kenyon cells born from embryo to pupa; single-input cells first, multi-input later | early coverage of every input channel, later combinations | all units present at birth | candidate 9, and an order: units that copy single detectors first, combining units later |
| separate Kenyon cell classes for smell, sight, temperature, converging on shared outputs and dopamine neurons | one learning circuit for all senses, senses kept apart in the expansion | separate sound and letter units | already like the fly |

## Not verified, left out, or uncertain

- Not found or not matched by the lookups and therefore not used: a 1996 report of adult neurogenesis in the
  cricket mushroom body; a 2017 book on computational structural plasticity; two recent reviews of continual
  learning and of biological lifelong learning; an early expository ART paper of 1988.
- Read only as a bibliographic record (no abstract in the databases opened): the entries marked listing only in
  the list below. Where one of them is named for a finding, the finding is also carried by a paper whose
  abstract or text was read, or the sentence says "listing only".
- The share of neurons in a mammalian engram is often given as a percentage; no percentage is quoted here
  because none was read in a primary source in this session.
- The grow-when-required thresholds, and the details of ARTMAP's match tracking, are recalled **[M]** and not
  re-read.
- Honegger et al. 2011 and Turner et al. 2008 are cited for sparse Kenyon cell coding from their abstracts; the
  figure "5–10%" is from the text of Lin et al. 2014, which cites them.
- The whole-brain statistic for the fraction of larval neurons in polysynaptic recurrent loops was not located
  in the text read and is not quoted.

## References

- Abraham WC, Logan B, Greenwood JM, Dragunow M (2002). Induction and experience-dependent consolidation of stable long-term potentiation lasting months in the hippocampus. *J Neurosci* 22(21):9626-9634. doi:10.1523/jneurosci.22-21-09626.2002 · PMID 12417688 · PMC6758050 · **abstract**
- Abraham WC, Robins A (2005). Memory retention--the synaptic stability versus plasticity dilemma. *Trends Neurosci* 28(2):73-78. doi:10.1016/j.tins.2004.12.003 · PMID 15667929 · **abstract**
- Aimone JB, Wiles J, Gage FH (2009). Computational influence of adult neurogenesis on memory encoding. *Neuron* 61(2):187-202. doi:10.1016/j.neuron.2008.11.026 · PMID 19186162 · PMC2670434 · **abstract**
- Aimone JB, Deng W, Gage FH (2011). Resolving new memories: a critical look at the dentate gyrus, adult neurogenesis, and pattern separation. *Neuron* 70(4):589-596. doi:10.1016/j.neuron.2011.05.010 · PMID 21609818 · PMC3240575 · **abstract**
- Akers KG, Martinez-Canabal A, Restivo L, Yiu AP et al. (2014). Hippocampal neurogenesis regulates forgetting during adulthood and infancy. *Science* 344(6184):598-602. doi:10.1126/science.1248903 · PMID 24812394 · **abstract**
- Alonso M, Viollet C, Gabellec MM, Meas-Yedid V, Olivo-Marin JC, Lledo PM (2006). Olfactory discrimination learning increases the survival of adult-born neurons in the olfactory bulb. *J Neurosci* 26(41):10508-10513. doi:10.1523/jneurosci.2633-06.2006 · PMID 17035535 · PMC6674694 · **abstract**
- Altman J, Das GD (1965). Autoradiographic and histological evidence of postnatal hippocampal neurogenesis in rats. *J Comp Neurol* 124(3):319-335. doi:10.1002/cne.901240303 · PMID 5861717 · **listing only**
- Anderson ML, Anderson ML (2010). Neural reuse: a fundamental organizational principle of the brain. *Behav Brain Sci* 33(4):245-66; discussion 266-313. doi:10.1017/s0140525x10000853 · PMID 20964882 · **abstract**
- Antonini A, Stryker MP (1993). Rapid remodeling of axonal arbors in the visual cortex. *Science* 260(5115):1819-1821. doi:10.1126/science.8511592 · PMID 8511592 · **abstract**
- Aso Y, Grübel K, Busch S, Friedrich AB, Siwanowicz I, Tanimoto H (2009). The mushroom body of adult Drosophila characterized by GAL4 drivers. *J Neurogenet* 23(1-2):156-172. doi:10.1080/01677060802471718 · PMID 19140035 · **abstract**
- Aso Y, Hattori D, Yu Y, Johnston RM et al. (2014a). The neuronal architecture of the mushroom body provides a logic for associative learning. *Elife* 3:e04577. doi:10.7554/elife.04577 · PMID 25535793 · PMC4273437 · **full text**
- Aso Y, Sitaraman D, Ichinose T, Kaun KR et al. (2014b). Mushroom body output neurons encode valence and guide memory-based action selection in Drosophila. *Elife* 3:e04580. doi:10.7554/elife.04580 · PMID 25535794 · PMC4273436 · **abstract**
- Aso Y, Rubin GM (2016). Dopaminergic neurons write and update memories with cell-type-specific rules. *Elife* 5:e16135. doi:10.7554/elife.16135 · PMID 27441388 · PMC4987137 · **full text**
- Aston-Jones G, Cohen JD (2005). An integrative theory of locus coeruleus-norepinephrine function: adaptive gain and optimal performance. *Annu Rev Neurosci* 28:403-450. doi:10.1146/annurev.neuro.28.061604.135709 · PMID 16022602 · **abstract**
- Attardo A, Fitzgerald JE, Schnitzer MJ (2015). Impermanence of dendritic spines in live adult CA1 hippocampus. *Nature* 523(7562):592-596. doi:10.1038/nature14467 · PMID 26098371 · PMC4648621 · **abstract**
- Awata H, Takakura M, Kimura Y, Iwata I, Masuda T, Hirano Y (2019). The neural circuit linking mushroom body parallel circuits induces memory consolidation in Drosophila. *Proc Natl Acad Sci U S A* 116(32):16080-16085. doi:10.1073/pnas.1901292116 · PMID 31337675 · PMC6690006 · **abstract**
- Babadi B, Sompolinsky H (2014). Sparseness and expansion in sensory representations. *Neuron* 83(5):1213-1226. doi:10.1016/j.neuron.2014.07.035 · PMID 25155954 · **abstract**
- Bailey CH, Chen M (1983). Morphological basis of long-term habituation and sensitization in Aplysia. *Science* 220(4592):91-93. doi:10.1126/science.6828885 · PMID 6828885 · **abstract**
- Bailey CH, Chen M (1989). Time course of structural changes at identified sensory neuron synapses during long-term sensitization in Aplysia. *J Neurosci* 9(5):1774-1780. doi:10.1523/jneurosci.09-05-01774.1989 · PMID 2723749 · PMC6569834 · **abstract**
- Bailey CH, Kandel ER (1993). Structural changes accompanying memory storage. *Annu Rev Physiol* 55:397-426. doi:10.1146/annurev.ph.55.030193.002145 · PMID 8466181 · **listing only**
- Bakin JS, Weinberger NM (1996). Induction of a physiological memory in the cerebral cortex by stimulation of the nucleus basalis. *Proc Natl Acad Sci U S A* 93(20):11219-11224. doi:10.1073/pnas.93.20.11219 · PMID 8855336 · PMC38311 · **abstract**
- Baltruschat L, Prisco L, Ranft P, Lauritzen JS et al. (2021). Circuit reorganization in the Drosophila mushroom body calyx accompanies memory consolidation. *Cell Rep* 34(11):108871. doi:10.1016/j.celrep.2021.108871 · PMID 33730583 · PMC8515896 · **abstract**
- Bargmann CI, Marder E (2013). From the connectome to brain function. *Nat Methods* 10(6):483-490. doi:10.1038/nmeth.2451 · PMID 23866325 · **abstract**
- Barnstedt O, Owald D, Felsenberg J, Brain R et al. (2016). Memory-Relevant Mushroom Body Output Synapses Are Cholinergic. *Neuron* 89(6):1237-1247. doi:10.1016/j.neuron.2016.02.015 · PMID 26948892 · PMC4819445 · **abstract**
- Barth AL, Poulet JF (2012). Experimental evidence for sparse firing in the neocortex. *Trends Neurosci* 35(6):345-355. doi:10.1016/j.tins.2012.03.008 · PMID 22579264 · **abstract**
- Barto A, Mirolli M, Baldassarre G (2013). Novelty or surprise? *Front Psychol* 4:907. doi:10.3389/fpsyg.2013.00907 · PMID 24376428 · PMC3858647 · **abstract**
- Bates AS, Schlegel P, Roberts RJV, Drummond N et al. (2020). Complete Connectomic Reconstruction of Olfactory Projection Neurons in the Fly Brain. *Curr Biol* 30(16):3183-3199.e6. doi:10.1016/j.cub.2020.06.042 · PMID 32619485 · PMC7443706 · **abstract**
- Bear MF, Singer W (1986). Modulation of visual cortical plasticity by acetylcholine and noradrenaline. *Nature* 320(6058):172-176. doi:10.1038/320172a0 · PMID 3005879 · **abstract**
- Becker S (2005). A computational principle for hippocampal learning and neurogenesis. *Hippocampus* 15(6):722-738. doi:10.1002/hipo.20095 · PMID 15986407 · **abstract**
- Behrens TE, Woolrich MW, Walton ME, Rushworth MF (2007). Learning the value of information in an uncertain world. *Nat Neurosci* 10(9):1214-1221. doi:10.1038/nn1954 · PMID 17676057 · **abstract**
- Bellec G, Kappel D, Maass W, Legenstein R (2017). Deep rewiring: training very sparse deep networks. *arXiv:1711.05136*. https://arxiv.org/abs/1711.05136 · **abstract**
- Benna MK, Fusi S (2016). Computational principles of synaptic memory consolidation. *Nat Neurosci* 19(12):1697-1706. doi:10.1038/nn.4401 · PMID 27694992 · **abstract**
- Bentley B, Branicky R, Barnes CL, Chew YL et al. (2016). The Multilayer Connectome of Caenorhabditis elegans. *PLoS Comput Biol* 12(12):e1005283. doi:10.1371/journal.pcbi.1005283 · PMID 27984591 · PMC5215746 · **abstract**
- Bergmann O, Liebl J, Bernard S, Alkass K et al. (2012). The age of olfactory bulb neurons in humans. *Neuron* 74(4):634-639. doi:10.1016/j.neuron.2012.03.030 · PMID 22632721 · **abstract**
- Berry JA, Cervantes-Sandoval I, Nicholas EP, Davis RL (2012). Dopamine is required for learning and forgetting in Drosophila. *Neuron* 74(3):530-542. doi:10.1016/j.neuron.2012.04.007 · PMID 22578504 · PMC4083655 · **abstract**
- Berry KP, Nedivi E (2017). Spine Dynamics: Are They All the Same? *Neuron* 96(1):43-55. doi:10.1016/j.neuron.2017.08.008 · PMID 28957675 · PMC5661952 · **abstract**
- Berry JA, Phan A, Davis RL (2018). Dopamine Neurons Mediate Learning and Forgetting through Bidirectional Modulation of a Memory Trace. *Cell Rep* 25(3):651-662.e5. doi:10.1016/j.celrep.2018.09.051 · PMID 30332645 · PMC6239218 · **abstract**
- Bhardwaj RD, Curtis MA, Spalding KL, Buchholz BA et al. (2006). Neocortical neurogenesis in humans is restricted to development. *Proc Natl Acad Sci U S A* 103(33):12564-12568. doi:10.1073/pnas.0605177103 · PMID 16901981 · PMC1567918 · **abstract**
- Bilz F, Geurten BRH, Hancock CE, Widmann A, Fiala A (2020). Visualization of a Distributed Synaptic Memory Code in the Drosophila Brain. *Neuron* 106(6):963-976.e4. doi:10.1016/j.neuron.2020.03.010 · PMID 32268119 · **abstract**
- Bittner KC, Bittner KC, Milstein AD, Grienberger C, Romani S, Magee JC (2017). Behavioral time scale synaptic plasticity underlies CA1 place fields. *Science* 357(6355):1033-1036. doi:10.1126/science.aan3846 · PMID 28883072 · PMC7289271 · **abstract**
- Bliss TV, Lomo T (1973). Long-lasting potentiation of synaptic transmission in the dentate area of the anaesthetized rabbit following stimulation of the perforant path. *J Physiol* 232(2):331-356. doi:10.1113/jphysiol.1973.sp010273 · PMID 4727084 · **abstract**
- Boldrini M, Fulmore CA, Tartt AN, Simeon LR et al. (2018). Human Hippocampal Neurogenesis Persists throughout Aging. *Cell Stem Cell* 22(4):589-599.e5. doi:10.1016/j.stem.2018.03.015 · PMID 29625071 · PMC5957089 · **abstract**
- Bouret S, Sara SJ (2005). Network reset: a simplified overarching theory of locus coeruleus noradrenaline function. *Trends Neurosci* 28(11):574-582. doi:10.1016/j.tins.2005.09.002 · PMID 16165227 · **abstract**
- Bourgeois JP, Rakic P (1993). Changes of synaptic density in the primary visual cortex of the macaque monkey from fetal to adult stage. *J Neurosci* 13(7):2801-2820. doi:10.1523/jneurosci.13-07-02801.1993 · PMID 8331373 · PMC6576672 · **abstract**
- Bourgeois JP, Goldman-Rakic PS, Rakic P (1994). Synaptogenesis in the prefrontal cortex of rhesus monkeys. *Cereb Cortex* 4(1):78-96. doi:10.1093/cercor/4.1.78 · PMID 8180493 · **abstract**
- Bourjaily MA, Miller P (2011). Excitatory, inhibitory, and structural plasticity produce correlated connectivity in random networks trained to solve paired-stimulus tasks. *Front Comput Neurosci* 5:37. doi:10.3389/fncom.2011.00037 · PMID 21991253 · PMC3170885 · **abstract**
- Bourne JN, Harris KM (2011). Coordination of size and number of excitatory and inhibitory synapses results in a balanced structural plasticity along mature hippocampal CA1 dendrites during LTP. *Hippocampus* 21(4):354-373. doi:10.1002/hipo.20768 · PMID 20101601 · PMC2891364 · **abstract**
- Bourtchuladze R, Frenguelli B, Blendy J, Cioffi D, Schutz G, Silva AJ (1994). Deficient long-term memory in mice with a targeted mutation of the cAMP-responsive element-binding protein. *Cell* 79(1):59-68. doi:10.1016/0092-8674(94)90400-6 · PMID 7923378 · **abstract**
- Bouzaiane E, Trannoy S, Scheunemann L, Plaçais PY, Preat T (2015). Two independent mushroom body output circuits retrieve the six discrete components of Drosophila aversive memory. *Cell Rep* 11(8):1280-1292. doi:10.1016/j.celrep.2015.04.044 · PMID 25981036 · **abstract**
- Brashers-Krug T, Shadmehr R, Bizzi E (1996). Consolidation in human motor memory. *Nature* 382(6588):252-255. doi:10.1038/382252a0 · PMID 8717039 · **abstract**
- Brito da Silva LE, Elnabarawy I, Wunsch DC (2019). A survey of adaptive resonance theory neural network models for engineering applications. *Neural Netw* 120:167-203. doi:10.1016/j.neunet.2019.09.012 · PMID 31610899 · **abstract**
- Buffelli M, Burgess RW, Feng G, Lobe CG, Lichtman JW, Sanes JR (2003). Genetic evidence that relative synaptic efficacy biases the outcome of synaptic competition. *Nature* 424(6947):430-434. doi:10.1038/nature01844 · PMID 12879071 · **abstract**
- Bulgarelli F, Bergelson E (2022). Talker variability shapes early word representations in English-learning 8-month-olds. *Infancy* 27(2):341-368. doi:10.1111/infa.12452 · PMID 34997679 · PMC9940035 · **abstract**
- Bunzeck N, Düzel E (2006). Absolute coding of stimulus novelty in the human substantia nigra/VTA. *Neuron* 51(3):369-379. doi:10.1016/j.neuron.2006.06.021 · PMID 16880131 · **abstract**
- Butz M, Wörgötter F, van Ooyen A (2009). Activity-dependent structural plasticity. *Brain Res Rev* 60(2):287-305. doi:10.1016/j.brainresrev.2008.12.023 · PMID 19162072 · **abstract**
- Butz M, van Ooyen A (2013). A simple rule for dendritic spine and axonal bouton formation can account for cortical reorganization after focal retinal lesions. *PLoS Comput Biol* 9(10):e1003259. doi:10.1371/journal.pcbi.1003259 · PMID 24130472 · PMC3794906 · **abstract**
- Butz M, Steenbuck ID, van Ooyen A (2014). Homeostatic structural plasticity increases the efficiency of small-world networks. *Front Synaptic Neurosci* 6:7. doi:10.3389/fnsyn.2014.00007 · PMID 24744727 · PMC3978244 · **full text**
- Cai DJ, Aharoni D, Shuman T, Shobe J et al. (2016). A shared neural ensemble links distinct contextual memories encoded close in time. *Nature* 534(7605):115-118. doi:10.1038/nature17955 · PMID 27251287 · PMC5063500 · **full text**
- Cameron HA, McKay RD (2001). Adult neurogenesis produces a large pool of new granule cells in the dentate gyrus. *J Comp Neurol* 435(4):406-417. doi:10.1002/cne.1040 · PMID 11406822 · **abstract**
- Caron SJ, Ruta V, Abbott LF, Axel R (2013). Random convergence of olfactory inputs in the Drosophila mushroom body. *Nature* 497(7447):113-117. doi:10.1038/nature12063 · PMID 23615618 · PMC4148081 · **full text**
- Caroni P, Donato F, Muller D (2012). Structural plasticity upon learning: regulation and functions. *Nat Rev Neurosci* 13(7):478-490. doi:10.1038/nrn3258 · PMID 22714019 · **abstract**
- Carpenter GA, Grossberg S (1987). A massively parallel architecture for a self-organizing neural pattern recognition machine. *Computer Vision, Graphics, and Image Processing* 37(1):54-115. doi:10.1016/s0734-189x(87)80014-2 · Crossref · **listing only**
- Carpenter GA, Grossberg S, Rosen DB (1991). Fuzzy ART: Fast stable learning and categorization of analog patterns by an adaptive resonance system. *Neural Networks* 4(6):759-771. doi:10.1016/0893-6080(91)90056-b · Crossref · **listing only**
- Cepeda NJ, Pashler H, Vul E, Wixted JT, Rohrer D (2006). Distributed practice in verbal recall tasks: A review and quantitative synthesis. *Psychol Bull* 132(3):354-380. doi:10.1037/0033-2909.132.3.354 · PMID 16719566 · **abstract**
- Cervantes-Sandoval I, Martin-Peña A, Berry JA, Davis RL (2013). System-like consolidation of olfactory memories in Drosophila. *J Neurosci* 33(23):9846-9854. doi:10.1523/jneurosci.0451-13.2013 · PMID 23739981 · PMC3733538 · **abstract**
- Cervantes-Sandoval I, Phan A, Chakraborty M, Davis RL (2017). Reciprocal synapses between mushroom body and dopamine neurons form a positive feedback loop required for learning. *Elife* 6:e23789. doi:10.7554/elife.23789 · PMID 28489528 · PMC5425253 · **abstract**
- Chambers RA, Potenza MN, Hoffman RE, Miranker W (2004). Simulated apoptosis/neurogenesis regulates learning and memory capabilities of adaptive neural networks. *Neuropsychopharmacology* 29(4):747-758. doi:10.1038/sj.npp.1300358 · PMID 14702022 · **abstract**
- Chang EF, Merzenich MM (2003). Environmental noise retards auditory cortical development. *Science* 300(5618):498-502. doi:10.1126/science.1082163 · PMID 12702879 · **abstract**
- Changeux JP, Danchin A (1976). Selective stabilisation of developing synapses as a mechanism for the specification of neuronal networks. *Nature* 264(5588):705-712. doi:10.1038/264705a0 · PMID 189195 · **listing only**
- Chechik G, Meilijson I, Ruppin E (1998). Synaptic pruning in development: a computational account. *Neural Comput* 10(7):1759-1777. doi:10.1162/089976698300017124 · PMID 9744896 · **abstract**
- Chklovskii DB, Mel BW, Svoboda K (2004). Cortical rewiring and information storage. *Nature* 431(7010):782-788. doi:10.1038/nature03012 · PMID 15483599 · **abstract**
- Choi JH, Sim SE, Kim JI, Choi DI et al. (2018). Interregional synaptic maps among engram cells underlie memory formation. *Science* 360(6387):430-435. doi:10.1126/science.aas9204 · PMID 29700265 · **abstract**
- Chowdhury A, Luchetti A, Fernandes G, Filho DA et al. (2022). A locus coeruleus-dorsal CA1 dopaminergic circuit modulates memory linking. *Neuron* 110(20):3374-3388.e8. doi:10.1016/j.neuron.2022.08.001 · PMID 36041433 · PMC10508214 · **abstract**
- Chung WS, Clarke LE, Wang GX, Stafford BK et al. (2013). Astrocytes mediate synapse elimination through MEGF10 and MERTK pathways. *Nature* 504(7480):394-400. doi:10.1038/nature12776 · PMID 24270812 · PMC3969024 · **abstract**
- Claridge-Chang A, Roorda RD, Vrontou E, Sjulson L et al. (2009). Writing memories with light-addressable reinforcement circuitry. *Cell* 139(2):405-415. doi:10.1016/j.cell.2009.08.034 · PMID 19837039 · PMC3920284 · **abstract**
- Clelland CD, Choi M, Romberg C, Clemenson GD et al. (2009). A functional role for adult hippocampal neurogenesis in spatial pattern separation. *Science* 325(5937):210-213. doi:10.1126/science.1173215 · PMID 19590004 · PMC2997634 · **abstract**
- Cohn R, Morantte I, Ruta V (2015). Coordinated and Compartmentalized Neuromodulation Shapes Sensory Processing in Drosophila. *Cell* 163(7):1742-1755. doi:10.1016/j.cell.2015.11.019 · PMID 26687359 · PMC4732734 · **abstract**
- Colgin LL, Moser EI, Moser MB (2008). Understanding memory through hippocampal remapping. *Trends Neurosci* 31(9):469-477. doi:10.1016/j.tins.2008.06.008 · PMID 18687478 · **abstract**
- Cook SJ, Jarrell TA, Brittin CA, Wang Y et al. (2019). Whole-animal connectomes of both Caenorhabditis elegans sexes. *Nature* 571(7763):63-71. doi:10.1038/s41586-019-1352-7 · PMID 31270481 · PMC6889226 · **abstract**
- Dag U, Lei Z, Le JQ, Wong A, Bushey D, Keleman K (2019). Neuronal reactivation during post-learning sleep consolidates long-term memory in Drosophila. *Elife* 8:e42786. doi:10.7554/elife.42786 · PMID 30801246 · PMC6428568 · **abstract**
- Dasgupta S, Stevens CF, Navlakha S (2017). A neural algorithm for a fundamental computing problem. *Science* 358(6364):793-796. doi:10.1126/science.aam9868 · PMID 29123069 · **abstract**
- Davis HP, Squire LR (1984). Protein synthesis and memory: a review. *Psychol Bull* 96(3):518-559. doi:10.1037/0033-2909.96.3.518 · PMID 6096908 · **listing only**
- Davis RL, Zhong Y (2017). The Biology of Forgetting-A Perspective. *Neuron* 95(3):490-503. doi:10.1016/j.neuron.2017.05.039 · PMID 28772119 · PMC5657245 · **abstract**
- Dayan P, Yu AJ (2006). Phasic norepinephrine: a neural interrupt signal for unexpected events. *Network* 17(4):335-350. doi:10.1080/09548980601004024 · PMID 17162459 · **abstract**
- De Roo M, Klauser P, Muller D (2008). LTP promotes a selective long-term stabilization and clustering of dendritic spines. *PLoS Biol* 6(9):e219. doi:10.1371/journal.pbio.0060219 · PMID 18788894 · PMC2531136 · **abstract**
- de Villers-Sidani E, Chang EF, Bao S, Merzenich MM (2007). Critical period window for spectral tuning defined in the primary auditory cortex (A1) in the rat. *J Neurosci* 27(1):180-189. doi:10.1523/jneurosci.3227-06.2007 · PMID 17202485 · PMC6672294 · **abstract**
- de Vivo L, Bellesi M, Marshall W, Bushong EA et al. (2017). Ultrastructural evidence for synaptic scaling across the wake/sleep cycle. *Science* 355(6324):507-510. doi:10.1126/science.aah5982 · PMID 28154076 · PMC5313037 · **abstract**
- DeCasper AJ, Fifer WP (1980). Of human bonding: newborns prefer their mothers' voices. *Science* 208(4448):1174-1176. doi:10.1126/science.7375928 · PMID 7375928 · **abstract**
- Deger M, Helias M, Rotter S, Diesmann M (2012). Spike-timing dependence of structural plasticity explains cooperative synapse formation in the neocortex. *PLoS Comput Biol* 8(9):e1002689. doi:10.1371/journal.pcbi.1002689 · PMID 23028287 · PMC3447982 · **abstract**
- Dehaene S, Cohen L (2007). Cultural recycling of cortical maps. *Neuron* 56(2):384-398. doi:10.1016/j.neuron.2007.10.004 · PMID 17964253 · **abstract**
- Dehaene S, Pegado F, Braga LW, Ventura P et al. (2010). How learning to read changes the cortical networks for vision and language. *Science* 330(6009):1359-1364. doi:10.1126/science.1194140 · PMID 21071632 · **abstract**
- Denoth-Lippuner A, Jessberger S (2021). Formation and integration of new neurons in the adult hippocampus. *Nat Rev Neurosci* 22(4):223-236. doi:10.1038/s41583-021-00433-z · PMID 33633402 · **abstract**
- DeSieno D (1988). Adding a conscience to competitive learning. *IEEE International Conference on Neural Networks*:117-124 vol.1. doi:10.1109/icnn.1988.23839 · Crossref · **listing only**
- Diaz-Pier S, Naveau M, Butz-Ostendorf M, Morrison A (2016). Automatic Generation of Connectivity for Large-Scale Neuronal Network Models through Structural Plasticity. *Front Neuroanat* 10:57. doi:10.3389/fnana.2016.00057 · PMID 27303272 · PMC4880596 · **abstract**
- Diekelmann S, Born J (2010). The memory function of sleep. *Nat Rev Neurosci* 11(2):114-126. doi:10.1038/nrn2762 · PMID 20046194 · **abstract**
- Dorkenwald S, Matsliah A, Sterling AR, Schlegel P et al. (2024). Neuronal wiring diagram of an adult brain. *Nature* 634(8032):124-138. doi:10.1038/s41586-024-07558-y · PMID 39358518 · PMC11446842 · **full text**
- Draelos TJ, Miner NE, Lamb CC, Cox JA et al. (2016). Neurogenesis deep learning. *arXiv:1612.03770*. https://arxiv.org/abs/1612.03770 · **abstract**
- Driscoll LN, Pettit NL, Minderer M, Chettih SN, Harvey CD (2017). Dynamic Reorganization of Neuronal Activity Patterns in Parietal Cortex. *Cell* 170(5):986-999.e16. doi:10.1016/j.cell.2017.07.021 · PMID 28823559 · PMC5718200 · **abstract**
- Dubnau J, Grady L, Kitamoto T, Tully T (2001). Disruption of neurotransmission in Drosophila mushroom body blocks retrieval but not acquisition of memory. *Nature* 411(6836):476-480. doi:10.1038/35078077 · PMID 11373680 · **abstract**
- Dudai Y, Karni A, Born J (2015). The Consolidation and Transformation of Memory. *Neuron* 88(1):20-32. doi:10.1016/j.neuron.2015.09.004 · PMID 26447570 · **abstract**
- Dumitru I, Paterlini M, Zamboni M, Ziegenhain C et al. (2025). Identification of proliferating neural progenitors in the adult human hippocampus. *Science* 389(6755):58-63. doi:10.1126/science.adu9575 · PMID 40608919 · **abstract**
- Duszkiewicz AJ, McNamara CG, Takeuchi T, Genzel L (2019). Novelty and Dopaminergic Modulation of Memory Persistence: A Tale of Two Systems. *Trends Neurosci* 42(2):102-114. doi:10.1016/j.tins.2018.10.002 · PMID 30455050 · PMC6352318 · **abstract**
- Eichler K, Li F, Litwin-Kumar A, Park Y et al. (2017). The complete connectome of a learning and memory centre in an insect brain. *Nature* 548(7666):175-182. doi:10.1038/nature23455 · PMID 28796202 · PMC5806122 · **full text**
- El-Boustani S, Ip JPK, Breton-Provencher V, Knott GW et al. (2018). Locally coordinated synaptic plasticity of visual cortex neurons in vivo. *Science* 360(6395):1349-1354. doi:10.1126/science.aao0862 · PMID 29930137 · PMC6366621 · **abstract**
- Elbert T, Pantev C, Wienbruch C, Rockstroh B, Taub E (1995). Increased cortical representation of the fingers of the left hand in string players. *Science* 270(5234):305-307. doi:10.1126/science.270.5234.305 · PMID 7569982 · **abstract**
- Elkahlah NA, Rogow JA, Ahmed M, Clowney EJ (2020). Presynaptic developmental plasticity allows robust sparse wiring of the Drosophila mushroom body. *Elife* 9:e52278. doi:10.7554/elife.52278 · PMID 31913123 · PMC7028369 · **full text**
- Elman JL (1993). Learning and development in neural networks: the importance of starting small. *Cognition* 48(1):71-99. doi:10.1016/0010-0277(93)90058-4 · PMID 8403835 · **abstract**
- Elston GN, Oga T, Fujita I (2009). Spinogenesis and pruning scales across functional hierarchies. *J Neurosci* 29(10):3271-3275. doi:10.1523/jneurosci.5216-08.2009 · PMID 19279264 · PMC6666449 · **abstract**
- Endo K, Tsuchimoto Y, Kazama H (2020). Synthesis of Conserved Odor Object Representations in a Random, Divergent-Convergent Network. *Neuron* 108(2):367-381.e5. doi:10.1016/j.neuron.2020.07.029 · PMID 32814018 · **abstract**
- Engert F, Bonhoeffer T (1999). Dendritic spine changes associated with hippocampal long-term synaptic plasticity. *Nature* 399(6731):66-70. doi:10.1038/19978 · PMID 10331391 · **abstract**
- Eriksson PS, Perfilieva E, Björk-Eriksson T, Alborn AM et al. (1998). Neurogenesis in the adult human hippocampus. *Nat Med* 4(11):1313-1317. doi:10.1038/3305 · PMID 9809557 · **abstract**
- Eschbach C, Fushiki A, Winding M, Schneider-Mizell CM et al. (2020). Recurrent architecture for adaptive regulation of learning in the insect brain. *Nat Neurosci* 23(4):544-555. doi:10.1038/s41593-020-0607-9 · PMID 32203499 · PMC7145459 · **abstract**
- Evci U, Gale T, Menick J, Castro PS, Elsen E (2020). Rigging the lottery: making all tickets winners. *Proc 37th Int Conf Mach Learn (as given by arXiv); arXiv:1911.11134*. https://arxiv.org/abs/1911.11134 · **abstract**
- Fagiolini M, Hensch TK (2000). Inhibitory threshold for critical-period activation in primary visual cortex. *Nature* 404(6774):183-186. doi:10.1038/35004582 · PMID 10724170 · **abstract**
- Fahlman SE, Lebiere C (1990). The cascade-correlation learning architecture. *Advances in Neural Information Processing Systems 2 (conference of 1989)*. https://proceedings.neurips.cc/paper/1989/hash/69adc1e107f7f7d035d7baf04342e1ca-Abstract.html · proceedings page · **abstract**
- Faust TE, Gunner G, Schafer DP (2021). Mechanisms governing activity-dependent synaptic pruning in the developing mammalian CNS. *Nat Rev Neurosci* 22(11):657-673. doi:10.1038/s41583-021-00507-y · PMID 34545240 · PMC8541743 · **abstract**
- Fauth M, Tetzlaff C (2016). Opposing Effects of Neuronal Activity on Structural Plasticity. *Front Neuroanat* 10:75. doi:10.3389/fnana.2016.00075 · PMID 27445713 · PMC4923203 · **abstract**
- Felsenberg J, Barnstedt O, Cognigni P, Lin S, Waddell S (2017). Re-evaluation of learned information in Drosophila. *Nature* 544(7649):240-244. doi:10.1038/nature21716 · PMID 28379939 · PMC5392358 · **abstract**
- Felsenberg J, Jacob PF, Walker T, Barnstedt O et al. (2018). Integration of Parallel Opposing Memories Underlies Memory Extinction. *Cell* 175(3):709-722.e15. doi:10.1016/j.cell.2018.08.021 · PMID 30245010 · PMC6198041 · **abstract**
- Fields RD (2015). A new mechanism of nervous system plasticity: activity-dependent myelination. *Nat Rev Neurosci* 16(12):756-767. doi:10.1038/nrn4023 · PMID 26585800 · PMC6310485 · **abstract**
- Flexner JB, Flexner LB, Stellar E (1963). Memory in mice as affected by intracerebral puromycin. *Science* 141(3575):57-59. doi:10.1126/science.141.3575.57 · PMID 13945541 · **abstract**
- Földiák P (1990). Forming sparse representations by local anti-Hebbian learning. *Biol Cybern* 64(2):165-170. doi:10.1007/bf02331346 · PMID 2291903 · **abstract**
- Franjic D, Skarica M, Ma S, Arellano JI et al. (2022). Transcriptomic taxonomy and neurogenic trajectories of adult human, macaque, and pig hippocampal and entorhinal cells. *Neuron* 110(3):452-469.e14. doi:10.1016/j.neuron.2021.10.036 · PMID 34798047 · PMC8813897 · **abstract**
- Frankland PW, Bontempi B (2005). The organization of recent and remote memories. *Nat Rev Neurosci* 6(2):119-130. doi:10.1038/nrn1607 · PMID 15685217 · **abstract**
- French RM (1999). Catastrophic forgetting in connectionist networks. *Trends Cogn Sci* 3(4):128-135. doi:10.1016/s1364-6613(99)01294-2 · PMID 10322466 · **abstract**
- Frey U, Morris RG (1997). Synaptic tagging and long-term potentiation. *Nature* 385(6616):533-536. doi:10.1038/385533a0 · PMID 9020359 · **abstract**
- Fritzke B (1994). Growing cell structures—A self-organizing network for unsupervised and supervised learning. *Neural Networks* 7(9):1441-1460. doi:10.1016/0893-6080(94)90091-4 · Crossref · **listing only**
- Fritzke B (1995). A growing neural gas network learns topologies. *Advances in Neural Information Processing Systems 7 (conference of 1994)*. https://proceedings.neurips.cc/paper/1994/hash/d56b9fc4b0f1be8871f5e1c40c0067e7-Abstract.html · proceedings page and PDF · **full text**
- Froemke RC, Merzenich MM, Schreiner CE (2007). A synaptic memory trace for cortical receptive field plasticity. *Nature* 450(7168):425-429. doi:10.1038/nature06289 · PMID 18004384 · **abstract**
- Fu M, Yu X, Lu J, Zuo Y (2012). Repetitive motor learning induces coordinated formation of clustered dendritic spines in vivo. *Nature* 483(7387):92-95. doi:10.1038/nature10844 · PMID 22343892 · PMC3292711 · **abstract**
- Fusi S, Drew PJ, Abbott LF (2005). Cascade models of synaptically stored memories. *Neuron* 45(4):599-611. doi:10.1016/j.neuron.2005.02.001 · PMID 15721245 · **abstract**
- Gallinaro JV, Rotter S (2018). Associative properties of structural plasticity based on firing rate homeostasis in recurrent neuronal networks. *Sci Rep* 8(1):3754. doi:10.1038/s41598-018-22077-3 · PMID 29491474 · PMC5830542 · **abstract**
- Garcia J, Koelling RA (1966). Relation of cue to consequence in avoidance learning. *Psychonomic Science* 4(1):123-124. doi:10.3758/bf03342209 · Crossref · **listing only**
- Ge S, Yang CH, Hsu KS, Ming GL, Song H (2007). A critical period for enhanced synaptic plasticity in newly generated neurons of the adult brain. *Neuron* 54(4):559-566. doi:10.1016/j.neuron.2007.05.002 · PMID 17521569 · PMC2040308 · **abstract**
- Gershman SJ, Blei DM, Niv Y (2010). Context, learning, and extinction. *Psychol Rev* 117(1):197-209. doi:10.1037/a0017808 · PMID 20063968 · **abstract**
- Gershman SJ, Monfils MH, Norman KA, Niv Y (2017). The computational nature of memory modification. *Elife* 6:e23763. doi:10.7554/elife.23763 · PMID 28294944 · PMC5391211 · **abstract**
- Gervain J, Vines BW, Chen LM, Chen LM et al. (2013). Valproate reopens critical-period learning of absolute pitch. *Front Syst Neurosci* 7:102. doi:10.3389/fnsys.2013.00102 · PMID 24348349 · PMC3848041 · **abstract**
- Gibson EM, Purger D, Mount CW, Goldstein AK et al. (2014). Neuronal activity promotes oligodendrogenesis and adaptive myelination in the mammalian brain. *Science* 344(6183):1252304. doi:10.1126/science.1252304 · PMID 24727982 · PMC4096908 · **abstract**
- Goldman SA, Nottebohm F (1983). Neuronal production, migration, and differentiation in a vocal control nucleus of the adult female canary brain. *Proc Natl Acad Sci U S A* 80(8):2390-2394. doi:10.1073/pnas.80.8.2390 · PMID 6572982 · PMC393826 · **abstract**
- Gould E, Beylin A, Tanapat P, Reeves A, Shors TJ (1999). Learning enhances adult neurogenesis in the hippocampal formation. *Nat Neurosci* 2(3):260-265. doi:10.1038/6365 · PMID 10195219 · **abstract**
- Greenough WT, Black JE, Wallace CS (1987). Experience and brain development. *Child Dev* 58(3):539-559. doi:10.1111/j.1467-8624.1987.tb01400.x · PMID 3038480 · **abstract**
- Grossberg S (1980). How does a brain build a cognitive code? *Psychological Review* 87(1):1-51. doi:10.1037/0033-295x.87.1.1 · Crossref · **listing only**
- Grossberg S (1987). Competitive Learning: From Interactive Activation to Adaptive Resonance. *Cognitive Science* 11(1):23-63. doi:10.1111/j.1551-6708.1987.tb00862.x · Crossref · **abstract**
- Grossberg S (2013). Adaptive Resonance Theory: how a brain learns to consciously attend, learn, and recognize a changing world. *Neural Netw* 37:1-47. doi:10.1016/j.neunet.2012.09.017 · PMID 23149242 · **abstract**
- Grossberg S (2017). Acetylcholine Neuromodulation in Normal and Abnormal Learning and Memory: Vigilance Control in Waking, Sleep, Autism, Amnesia and Alzheimer's Disease. *Front Neural Circuits* 11:82. doi:10.3389/fncir.2017.00082 · PMID 29163063 · PMC5673653 · **full text**
- Gruntman E, Turner GC (2013). Integration of the olfactory code across dendritic claws of single mushroom body neurons. *Nat Neurosci* 16(12):1821-1829. doi:10.1038/nn.3547 · PMID 24141312 · PMC3908930 · **full text**
- Grutzendler J, Kasthuri N, Gan WB (2002). Long-term dendritic spine stability in the adult cortex. *Nature* 420(6917):812-816. doi:10.1038/nature01276 · PMID 12490949 · **abstract**
- Gu Q (2002). Neuromodulatory transmitter systems in the cortex and their role in cortical plasticity. *Neuroscience* 111(4):815-835. doi:10.1016/s0306-4522(02)00026-x · PMID 12031406 · **abstract**
- Guzowski JF, McNaughton BL, Barnes CA, Worley PF (1999). Environment-specific expression of the immediate-early gene Arc in hippocampal neuronal ensembles. *Nat Neurosci* 2(12):1120-1124. doi:10.1038/16046 · PMID 10570490 · **abstract**
- Han JH, Kushner SA, Yiu AP, Cole CJ et al. (2007). Neuronal competition and selection during memory formation. *Science* 316(5823):457-460. doi:10.1126/science.1139438 · PMID 17446403 · **abstract**
- Han JH, Kushner SA, Yiu AP, Hsiang HL et al. (2009). Selective erasure of a fear memory. *Science* 323(5920):1492-1496. doi:10.1126/science.1164139 · PMID 19286560 · **abstract**
- Handler A, Graham TGW, Cohn R, Morantte I et al. (2019). Distinct Dopamine Receptor Pathways Underlie the Temporal Sensitivity of Associative Learning. *Cell* 178(1):60-75.e19. doi:10.1016/j.cell.2019.05.040 · PMID 31230716 · PMC9012144 · **full text**
- Hardt O, Nader K, Nadel L (2013). Decay happens: the role of active forgetting in memory. *Trends Cogn Sci* 17(3):111-120. doi:10.1016/j.tics.2013.01.001 · PMID 23369831 · **abstract**
- Hasselmo ME, Wyble BP, Wallenstein GV (1996). Encoding and retrieval of episodic memories: role of cholinergic and GABAergic modulation in the hippocampus. *Hippocampus* 6(6):693-708. doi:`10.1002/(sici)1098-1063(1996)6:6<693::aid-hipo12>3.0.co;2-w` · PMID 9034856 · **abstract**
- Hasselmo ME (2006). The role of acetylcholine in learning and memory. *Curr Opin Neurobiol* 16(6):710-715. doi:10.1016/j.conb.2006.09.002 · PMID 17011181 · PMC2659740 · **abstract**
- Hattori D, Aso Y, Swartz KJ, Rubin GM, Abbott LF, Axel R (2017). Representations of Novelty and Familiarity in a Mushroom Body Compartment. *Cell* 169(5):956-969.e17. doi:10.1016/j.cell.2017.04.028 · PMID 28502772 · PMC5806120 · **abstract**
- Hawkins J, Ahmad S (2016). Why Neurons Have Thousands of Synapses, a Theory of Sequence Memory in Neocortex. *Front Neural Circuits* 10:23. doi:10.3389/fncir.2016.00023 · PMID 27065813 · PMC4811948 · **full text**
- Hayashi TT, MacKenzie AJ, Ganguly I, Ellis KE et al. (2022). Mushroom body input connections form independently of sensory activity in Drosophila melanogaster. *Curr Biol* 32(18):4000-4012.e5. doi:10.1016/j.cub.2022.07.055 · PMID 35977547 · PMC9533768 · **abstract**
- Hayashi-Takagi A, Yagishita S, Nakamura M, Shirai F et al. (2015). Labelling and optical erasure of synaptic memory traces in the motor cortex. *Nature* 525(7569):333-338. doi:10.1038/nature15257 · PMID 26352471 · PMC4634641 · **abstract**
- Heisenberg M, Heusipp M, Wanke C (1995). Structural plasticity in the Drosophila brain. *J Neurosci* 15(3 Pt 1):1951-1960. doi:10.1523/jneurosci.15-03-01951.1995 · PMID 7891144 · PMC6578107 · **abstract**
- Hensch TK, Fagiolini M, Mataga N, Stryker MP, Baekkeskov S, Kash SF (1998). Local GABA circuit control of experience-dependent plasticity in developing visual cortex. *Science* 282(5393):1504-1508. doi:10.1126/science.282.5393.1504 · PMID 9822384 · PMC2851625 · **abstract**
- Hensch TK (2005). Critical period plasticity in local cortical circuits. *Nat Rev Neurosci* 6(11):877-888. doi:10.1038/nrn1787 · PMID 16261181 · **abstract**
- Hige T, Aso Y, Modi MN, Rubin GM, Turner GC (2015). Heterosynaptic Plasticity Underlies Aversive Olfactory Learning in Drosophila. *Neuron* 88(5):985-998. doi:10.1016/j.neuron.2015.11.003 · PMID 26637800 · PMC4674068 · **full text**
- Hill TC, Zito K (2013). LTP-induced long-term stabilization of individual nascent dendritic spines. *J Neurosci* 33(2):678-686. doi:10.1523/jneurosci.1404-12.2013 · PMID 23303946 · PMC6704923 · **abstract**
- Hill RA, Li AM, Grutzendler J (2018). Lifelong cortical myelin plasticity and age-related degeneration in the live mammalian brain. *Nat Neurosci* 21(5):683-695. doi:10.1038/s41593-018-0120-6 · PMID 29556031 · PMC5920745 · **abstract**
- Hiratani N, Fukai T (2018). Redundancy in synaptic connections enables neurons to learn optimally. *Proc Natl Acad Sci U S A* 115(29):E6871-E6879. doi:10.1073/pnas.1803274115 · PMID 29967182 · PMC6055135 · **abstract**
- Hofer SB, Mrsic-Flogel TD, Bonhoeffer T, Hübener M (2009). Experience leaves a lasting structural trace in cortical circuits. *Nature* 457(7227):313-317. doi:10.1038/nature07487 · PMID 19005470 · PMC6485433 · **abstract**
- Holtmaat AJ, Trachtenberg JT, Wilbrecht L, Shepherd GM et al. (2005). Transient and persistent dendritic spines in the neocortex in vivo. *Neuron* 45(2):279-291. doi:10.1016/j.neuron.2005.01.003 · PMID 15664179 · **abstract**
- Holtmaat A, Svoboda K (2009). Experience-dependent structural synaptic plasticity in the mammalian brain. *Nat Rev Neurosci* 10(9):647-658. doi:10.1038/nrn2699 · PMID 19693029 · **abstract**
- Holtmaat A, Caroni P (2016). Functional and structural underpinnings of neuronal assembly formation in learning. *Nat Neurosci* 19(12):1553-1562. doi:10.1038/nn.4418 · PMID 27749830 · **abstract**
- Honegger KS, Campbell RA, Turner GC (2011). Cellular-resolution population imaging reveals robust sparse coding in the Drosophila mushroom body. *J Neurosci* 31(33):11772-11785. doi:10.1523/jneurosci.1099-11.2011 · PMID 21849538 · PMC3180869 · **abstract**
- Horst JS, Samuelson LK (2008). Fast Mapping but Poor Retention by 24-Month-Old Infants. *Infancy* 13(2):128-157. doi:10.1080/15250000701795598 · PMID 33412722 · **abstract**
- Hourcade B, Muenz TS, Sandoz JC, Rössler W, Devaud JM (2010). Long-term memory leads to synaptic reorganization in the mushroom bodies: a memory trace in the insect brain? *J Neurosci* 30(18):6461-6465. doi:10.1523/jneurosci.0841-10.2010 · PMID 20445072 · PMC6632731 · **abstract**
- Houston DM, Jusczyk PW (2000). The role of talker-specific information in word segmentation by infants. *J Exp Psychol Hum Percept Perform* 26(5):1570-1582. doi:10.1037//0096-1523.26.5.1570 · PMID 11039485 · **abstract**
- Huang ZJ, Kirkwood A, Pizzorusso T, Porciatti V et al. (1999). BDNF regulates the maturation of inhibition and the critical period of plasticity in mouse visual cortex. *Cell* 98(6):739-755. doi:10.1016/s0092-8674(00)81509-3 · PMID 10499792 · **abstract**
- Hubel DH, Wiesel TN, LeVay S (1977). Plasticity of ocular dominance columns in monkey striate cortex. *Philos Trans R Soc Lond B Biol Sci* 278(961):377-409. doi:10.1098/rstb.1977.0050 · PMID 19791 · **listing only**
- Hughes EG, Orthmann-Murphy JL, Langseth AJ, Bergles DE (2018). Myelin remodeling through experience-dependent oligodendrogenesis in the adult somatosensory cortex. *Nat Neurosci* 21(5):696-706. doi:10.1038/s41593-018-0121-5 · PMID 29556025 · PMC5920726 · **abstract**
- Huttenlocher PR (1979). Synaptic density in human frontal cortex - developmental changes and effects of aging. *Brain Res* 163(2):195-205. doi:10.1016/0006-8993(79)90349-4 · PMID 427544 · **abstract**
- Huttenlocher PR, de Courten C, Garey LJ, Van der Loos H (1982). Synaptogenesis in human visual cortex--evidence for synapse elimination during normal development. *Neurosci Lett* 33(3):247-252. doi:10.1016/0304-3940(82)90379-2 · PMID 7162689 · **abstract**
- Huttenlocher PR, Dabholkar AS (1997). Regional differences in synaptogenesis in human cerebral cortex. *J Comp Neurol* 387(2):167-178. doi:`10.1002/(sici)1096-9861(19971020)387:2<167::aid-cne1>3.0.co;2-z` · PMID 9336221 · **abstract**
- Ichinose T, Aso Y, Yamagata N, Abe A, Rubin GM, Tanimoto H (2015). Reward signal in a recurrent circuit drives appetitive long-term memory formation. *Elife* 4:e10719. doi:10.7554/elife.10719 · PMID 26573957 · PMC4643015 · **abstract**
- Imayoshi I, Sakamoto M, Ohtsuka T, Takao K et al. (2008). Roles of continuous neurogenesis in the structural and functional integrity of the adult forebrain. *Nat Neurosci* 11(10):1153-1161. doi:10.1038/nn.2185 · PMID 18758458 · **abstract**
- Isaac JT, Nicoll RA, Malenka RC (1995). Evidence for silent synapses: implications for the expression of LTP. *Neuron* 15(2):427-434. doi:10.1016/0896-6273(95)90046-2 · PMID 7646894 · **abstract**
- Ito K, Hotta Y (1992). Proliferation pattern of postembryonic neuroblasts in the brain of Drosophila melanogaster. *Dev Biol* 149(1):134-148. doi:10.1016/0012-1606(92)90270-q · PMID 1728583 · **abstract**
- Ito I, Ong RC, Raman B, Stopfer M (2008). Sparse odor representation and olfactory learning. *Nat Neurosci* 11(10):1177-1184. doi:10.1038/nn.2192 · PMID 18794840 · PMC3124899 · **abstract**
- Jacob PF, Waddell S (2020). Spaced Training Forms Complementary Long-Term Memories of Opposite Valence in Drosophila. *Neuron* 106(6):977-991.e4. doi:10.1016/j.neuron.2020.03.013 · PMID 32289250 · PMC7302427 · **abstract**
- Jiang L, Litwin-Kumar A (2021). Models of heterogeneous dopamine signaling in an insect learning and memory center. *PLoS Comput Biol* 17(8):e1009205. doi:10.1371/journal.pcbi.1009205 · PMID 34375329 · PMC8354444 · **abstract**
- Jonas E, Kording KP (2017). Could a Neuroscientist Understand a Microprocessor? *PLoS Comput Biol* 13(1):e1005268. doi:10.1371/journal.pcbi.1005268 · PMID 28081141 · PMC5230747 · **abstract**
- Jordan R, Keller GB (2023). The locus coeruleus broadcasts prediction errors across the cortex to promote sensorimotor plasticity. *Elife* 12:RP85111. doi:10.7554/elife.85111 · PMID 37285281 · PMC10328511 · **abstract**
- Josselyn SA, Frankland PW (2018). Memory Allocation: Mechanisms and Function. *Annu Rev Neurosci* 41:389-413. doi:10.1146/annurev-neuro-080317-061956 · PMID 29709212 · PMC9623596 · **full text**
- Josselyn SA, Tonegawa S (2020). Memory engrams: Recalling the past and imagining the future. *Science* 367(6473):eaaw4325. doi:10.1126/science.aaw4325 · PMID 31896692 · PMC7577560 · **full text**
- Kandel ER (2001). The molecular biology of memory storage: a dialogue between genes and synapses. *Science* 294(5544):1030-1038. doi:10.1126/science.1067020 · PMID 11691980 · **abstract**
- Kappel D, Habenschuss S, Legenstein R, Maass W (2015). Network Plasticity as Bayesian Inference. *PLoS Comput Biol* 11(11):e1004485. doi:10.1371/journal.pcbi.1004485 · PMID 26545099 · PMC4636322 · **abstract**
- Karni A, Meyer G, Rey-Hipolito C, Jezzard P et al. (1998). The acquisition of skilled motor performance: fast and slow experience-driven changes in primary motor cortex. *Proc Natl Acad Sci U S A* 95(3):861-868. doi:10.1073/pnas.95.3.861 · PMID 9448252 · PMC33809 · **abstract**
- Kasai H, Fukuda M, Watanabe S, Hayashi-Takagi A, Noguchi J (2010). Structural dynamics of dendritic spines in memory and cognition. *Trends Neurosci* 33(3):121-129. doi:10.1016/j.tins.2010.01.001 · PMID 20138375 · **abstract**
- Kasai H, Ziv NE, Okazaki H, Yagishita S, Toyoizumi T (2021). Spine dynamics in the brain, mental disorders and artificial neural networks. *Nat Rev Neurosci* 22(7):407-422. doi:10.1038/s41583-021-00467-3 · PMID 34050339 · **abstract**
- Kasamatsu T, Pettigrew JD (1976). Depletion of brain catecholamines: failure of ocular dominance shift after monocular occlusion in kittens. *Science* 194(4261):206-209. doi:10.1126/science.959850 · PMID 959850 · **abstract**
- Kastellakis G, Silva AJ, Poirazi P (2016). Linking Memories across Time via Neuronal and Dendritic Overlaps in Model Neurons with Active Dendrites. *Cell Rep* 17(6):1491-1504. doi:10.1016/j.celrep.2016.10.015 · PMID 27806290 · PMC5149530 · **abstract**
- Keller GB, Mrsic-Flogel TD (2018). Predictive Processing: A Canonical Cortical Computation. *Neuron* 100(2):424-435. doi:10.1016/j.neuron.2018.10.003 · PMID 30359606 · PMC6400266 · **abstract**
- Kempadoo KA, Mosharov EV, Choi SJ, Sulzer D, Kandel ER (2016). Dopamine release from the locus coeruleus to the dorsal hippocampus promotes spatial learning and memory. *Proc Natl Acad Sci U S A* 113(51):14835-14840. doi:10.1073/pnas.1616515114 · PMID 27930324 · PMC5187750 · **abstract**
- Kempermann G, Kuhn HG, Gage FH (1997). More hippocampal neurons in adult mice living in an enriched environment. *Nature* 386(6624):493-495. doi:10.1038/386493a0 · PMID 9087407 · **abstract**
- Kempermann G, Gage FH, Aigner L, Song H et al. (2018). Human Adult Neurogenesis: Evidence and Remaining Questions. *Cell Stem Cell* 23(1):25-30. doi:10.1016/j.stem.2018.04.004 · PMID 29681514 · PMC6035081 · **abstract**
- Kilgard MP, Merzenich MM (1998). Cortical map reorganization enabled by nucleus basalis activity. *Science* 279(5357):1714-1718. doi:10.1126/science.279.5357.1714 · PMID 9497289 · **abstract**
- Kim JJ, Fanselow MS (1992). Modality-specific retrograde amnesia of fear. *Science* 256(5057):675-677. doi:10.1126/science.1585183 · PMID 1585183 · **abstract**
- Kirkpatrick J, Pascanu R, Rabinowitz N, Veness J et al. (2017). Overcoming catastrophic forgetting in neural networks. *Proc Natl Acad Sci U S A* 114(13):3521-3526. doi:10.1073/pnas.1611835114 · PMID 28292907 · PMC5380101 · **abstract**
- Kirn J, O'Loughlin B, Kasparian S, Nottebohm F (1994). Cell death and neuronal recruitment in the high vocal center of adult male canaries are temporally related to changes in song. *Proc Natl Acad Sci U S A* 91(17):7844-7848. doi:10.1073/pnas.91.17.7844 · PMID 8058721 · PMC44500 · **abstract**
- Kitamura T, Ogawa SK, Roy DS, Okuyama T et al. (2017). Engrams and circuits crucial for systems consolidation of a memory. *Science* 356(6333):73-78. doi:10.1126/science.aam6808 · PMID 28386011 · PMC5493329 · **abstract**
- Kleim JA, Hogg TM, VandenBerg PM, Cooper NR, Bruneau R, Remple M (2004). Cortical synaptogenesis and motor map reorganization occur during late, but not early, phase of motor skill learning. *J Neurosci* 24(3):628-633. doi:10.1523/jneurosci.3440-03.2004 · PMID 14736848 · PMC6729261 · **abstract**
- Knight R (1996). Contribution of human hippocampal region to novelty detection. *Nature* 383(6597):256-259. doi:10.1038/383256a0 · PMID 8805701 · **abstract**
- Knoblauch A, Körner E, Körner U, Sommer FT (2014). Structural synaptic plasticity has high memory capacity and can explain graded amnesia, catastrophic forgetting, and the spacing effect. *PLoS One* 9(5):e96485. doi:10.1371/journal.pone.0096485 · PMID 24858841 · PMC4032253 · **abstract**
- Knott GW, Holtmaat A, Wilbrecht L, Welker E, Svoboda K (2006). Spine growth precedes synapse formation in the adult neocortex in vivo. *Nat Neurosci* 9(9):1117-1124. doi:10.1038/nn1747 · PMID 16892056 · **abstract**
- Kohonen T (1982). Self-organized formation of topologically correct feature maps. *Biological Cybernetics* 43(1):59-69. doi:10.1007/bf00337288 · Crossref · **listing only**
- Krashes MJ, Keene AC, Leung B, Armstrong JD, Waddell S (2007). Sequential use of mushroom body neuron subsets during drosophila odor memory processing. *Neuron* 53(1):103-115. doi:10.1016/j.neuron.2006.11.021 · PMID 17196534 · PMC1828290 · **abstract**
- Kuhl PK (1979). Speech perception in early infancy: perceptual constancy for spectrally dissimilar vowel categories. *J Acoust Soc Am* 66(6):1668-1679. doi:10.1121/1.383639 · PMID 521551 · **abstract**
- Kuhl PK, Williams KA, Lacerda F, Stevens KN, Lindblom B (1992). Linguistic experience alters phonetic perception in infants by 6 months of age. *Science* 255(5044):606-608. doi:10.1126/science.1736364 · PMID 1736364 · **abstract**
- Kuhl PK, Tsao FM, Liu HM (2003). Foreign-language experience in infancy: effects of short-term exposure and social interaction on phonetic learning. *Proc Natl Acad Sci U S A* 100(15):9096-9101. doi:10.1073/pnas.1532872100 · PMID 12861072 · PMC166444 · **abstract**
- Kuhl PK (2004). Early language acquisition: cracking the speech code. *Nat Rev Neurosci* 5(11):831-843. doi:10.1038/nrn1533 · PMID 15496861 · **abstract**
- Kumaran D, Maguire EA (2007). Which computational mechanisms operate in the hippocampus during novelty detection? *Hippocampus* 17(9):735-748. doi:10.1002/hipo.20326 · PMID 17598148 · **abstract**
- Kumaran D, Hassabis D, McClelland JL (2016). What Learning Systems do Intelligent Agents Need? Complementary Learning Systems Theory Updated. *Trends Cogn Sci* 20(7):512-534. doi:10.1016/j.tics.2016.05.004 · PMID 27315762 · **abstract**
- Kwon HB, Sabatini BL (2011). Glutamate induces de novo growth of functional spines in developing cortex. *Nature* 474(7349):100-104. doi:10.1038/nature09986 · PMID 21552280 · PMC3107907 · **full text**
- Lai CS, Franke TF, Gan WB (2012). Opposite effects of fear conditioning and extinction on dendritic spine remodelling. *Nature* 483(7387):87-91. doi:10.1038/nature10792 · PMID 22343895 · **abstract**
- Lappalainen JK, Tschopp FD, Prakhya S, McGill M et al. (2024). Connectome-constrained networks predict neural activity across the fly visual system. *Nature* 634(8036):1132-1140. doi:10.1038/s41586-024-07939-3 · PMID 39261740 · PMC11525180 · **abstract**
- Lau JMH, Rashid AJ, Jacob AD, Frankland PW, Schacter DL, Josselyn SA (2020). The role of neuronal excitability, allocation to an engram and memory linking in the behavioral generation of a false memory in mice. *Neurobiol Learn Mem* 174:107284. doi:10.1016/j.nlm.2020.107284 · PMID 32745601 · PMC7583262 · **abstract**
- Lehrman EK, Wilton DK, Litvina EY, Welsh CA et al. (2018). CD47 Protects Synapses from Excess Microglia-Mediated Pruning during Development. *Neuron* 100(1):120-134.e6. doi:10.1016/j.neuron.2018.09.017 · PMID 30308165 · PMC6314207 · **abstract**
- Lepousez G, Valley MT, Lledo PM (2013). The impact of adult neurogenesis on olfactory bulb circuits and computations. *Annu Rev Physiol* 75:339-363. doi:10.1146/annurev-physiol-030212-183731 · PMID 23190074 · **abstract**
- Lesburguères E, Gobbo OL, Alaux-Cantin S, Hambucken A, Trifilieff P, Bontempi B (2011). Early tagging of cortical networks is required for the formation of enduring associative memory. *Science* 331(6019):924-928. doi:10.1126/science.1196164 · PMID 21330548 · **abstract**
- Letzkus JJ, Wolff SB, Meyer EM, Tovote P et al. (2011). A disinhibitory microcircuit for associative fear learning in the auditory cortex. *Nature* 480(7377):331-335. doi:10.1038/nature10674 · PMID 22158104 · **abstract**
- Leutgeb JK, Leutgeb S, Moser MB, Moser EI (2007). Pattern separation in the dentate gyrus and CA3 of the hippocampus. *Science* 315(5814):961-966. doi:10.1126/science.1135801 · PMID 17303747 · **abstract**
- Li S, Cullen WK, Anwyl R, Rowan MJ (2003). Dopamine-dependent facilitation of LTP induction in hippocampal CA1 by exposure to spatial novelty. *Nat Neurosci* 6(5):526-531. doi:10.1038/nn1049 · PMID 12704392 · **abstract**
- Li W, Ma L, Yang G, Gan WB (2017). REM sleep selectively prunes and maintains new synapses in development and learning. *Nat Neurosci* 20(3):427-437. doi:10.1038/nn.4479 · PMID 28092659 · PMC5535798 · **abstract**
- Li F, Lindsey JW, Marin EC, Otto N et al. (2020). The connectome of the adult Drosophila mushroom body provides insights into function. *Elife* 9:e62576. doi:10.7554/elife.62576 · PMID 33315010 · PMC7909955 · **full text**
- Liao D, Hessler NA, Malinow R (1995). Activation of postsynaptically silent synapses during pairing-induced LTP in CA1 region of hippocampal slice. *Nature* 375(6530):400-404. doi:10.1038/375400a0 · PMID 7760933 · **abstract**
- Lichtman JW, Colman H (2000). Synapse elimination and indelible memory. *Neuron* 25(2):269-278. doi:10.1016/s0896-6273(00)80893-4 · PMID 10719884 · **listing only**
- Limbacher T, Legenstein R (2020). Emergence of Stable Synaptic Clusters on Dendrites Through Synaptic Rewiring. *Front Comput Neurosci* 14:57. doi:10.3389/fncom.2020.00057 · PMID 32848681 · PMC7424032 · **abstract**
- Lin AC, Bygrave AM, de Calignon A, Lee T, Miesenböck G (2014). Sparse, decorrelated odor coding in the mushroom body enhances learned odor discrimination. *Nat Neurosci* 17(4):559-568. doi:10.1038/nn.3660 · PMID 24561998 · PMC4000970 · **full text**
- Lin A, Yang R, Dorkenwald S, Matsliah A et al. (2024). Network statistics of the whole-brain connectome of Drosophila. *Nature* 634(8032):153-165. doi:10.1038/s41586-024-07968-y · PMID 39358527 · PMC11446825 · **full text**
- Lisman JE, Grace AA (2005). The hippocampal-VTA loop: controlling the entry of information into long-term memory. *Neuron* 46(5):703-713. doi:10.1016/j.neuron.2005.05.002 · PMID 15924857 · **abstract**
- Litwin-Kumar A, Harris KD, Axel R, Sompolinsky H, Abbott LF (2017). Optimal Degrees of Synaptic Connectivity. *Neuron* 93(5):1153-1164.e7. doi:10.1016/j.neuron.2017.01.030 · PMID 28215558 · PMC5379477 · **abstract**
- Liu X, Ramirez S, Pang PT, Puryear CB et al. (2012). Optogenetic stimulation of a hippocampal engram activates fear memory recall. *Nature* 484(7394):381-385. doi:10.1038/nature11028 · PMID 22441246 · PMC3331914 · **abstract**
- Lledo PM, Alonso M, Grubb MS (2006). Adult neurogenesis and functional plasticity in neuronal circuits. *Nat Rev Neurosci* 7(3):179-193. doi:10.1038/nrn1867 · PMID 16495940 · **abstract**
- Loewenstein Y, Yanover U, Rumpel S (2015). Predicting the Dynamics of Network Connectivity in the Neocortex. *J Neurosci* 35(36):12535-12544. doi:10.1523/jneurosci.2917-14.2015 · PMID 26354919 · PMC6605403 · **abstract**
- Maletic-Savatic M, Malinow R, Svoboda K (1999). Rapid dendritic morphogenesis in CA1 hippocampal dendrites induced by synaptic activity. *Science* 283(5409):1923-1927. doi:10.1126/science.283.5409.1923 · PMID 10082466 · **abstract**
- Marcus GF (1998). Can connectionism save constructivism? *Cognition* 66(2):153-182. doi:10.1016/s0010-0277(98)00018-3 · PMID 9677762 · **abstract**
- Mareschal D, Shultz TR (1996). Generative connectionist networks and constructivist cognitive development. *Cognitive Development* 11(4):571-603. doi:10.1016/s0885-2014(96)90018-0 · Crossref · **listing only**
- Maret S, Faraguna U, Nelson AB, Cirelli C, Tononi G (2011). Sleep and waking modulate spine turnover in the adolescent mouse cortex. *Nat Neurosci* 14(11):1418-1420. doi:10.1038/nn.2934 · PMID 21983682 · PMC3203346 · **abstract**
- Markson L, Bloom P (1997). Evidence against a dedicated system for word learning in children. *Nature* 385(6619):813-815. doi:10.1038/385813a0 · PMID 9039912 · **abstract**
- Marr D (1969). A theory of cerebellar cortex. *J Physiol* 202(2):437-470. doi:10.1113/jphysiol.1969.sp008820 · PMID 5784296 · **abstract**
- Marsland S, Shapiro J, Nehmzow U (2002). A self-organising network that grows when required. *Neural Netw* 15(8-9):1041-1058. doi:10.1016/s0893-6080(02)00078-3 · PMID 12416693 · **abstract**
- Martinetz T, Schulten K (1994). Topology representing networks. *Neural Networks* 7(3):507-522. doi:10.1016/0893-6080(94)90109-0 · Crossref · **listing only**
- Martins AR, Froemke RC (2015). Coordinated forms of noradrenergic plasticity in the locus coeruleus and primary auditory cortex. *Nat Neurosci* 18(10):1483-1492. doi:10.1038/nn.4090 · PMID 26301326 · PMC4583810 · **abstract**
- Matsliah A, Yu SC, Kruk K, Bland D et al. (2024). Neuronal parts list and wiring diagram for a visual system. *Nature* 634(8032):166-180. doi:10.1038/s41586-024-07981-1 · PMID 39358525 · PMC11446827 · **abstract**
- Matsuzaki M, Honkura N, Ellis-Davies GC, Kasai H (2004). Structural basis of long-term potentiation in single dendritic spines. *Nature* 429(6993):761-766. doi:10.1038/nature02617 · PMID 15190253 · PMC4158816 · **abstract**
- Maurer D, Werker JF (2014). Perceptual narrowing during infancy: a comparison of language and faces. *Dev Psychobiol* 56(2):154-178. doi:10.1002/dev.21177 · PMID 24519366 · **abstract**
- McClelland JL, McNaughton BL, O'Reilly RC (1995). Why there are complementary learning systems in the hippocampus and neocortex: insights from the successes and failures of connectionist models of learning and memory. *Psychol Rev* 102(3):419-457. doi:10.1037/0033-295x.102.3.419 · PMID 7624455 · **abstract**
- McClelland JL (2013). Incorporating rapid neocortical learning of new schema-consistent information into complementary learning systems theory. *J Exp Psychol Gen* 142(4):1190-1210. doi:10.1037/a0033812 · PMID 23978185 · **abstract**
- McCloskey M, Cohen NJ (1989). Catastrophic Interference in Connectionist Networks: The Sequential Learning Problem. *Psychology of Learning and Motivation*:109-165. doi:10.1016/s0079-7421(08)60536-8 · Crossref · **listing only**
- McKenzie IA, Ohayon D, Li H, de Faria JP et al. (2014). Motor skill learning requires active central myelination. *Science* 346(6207):318-322. doi:10.1126/science.1254960 · PMID 25324381 · PMC6324726 · **abstract**
- Mermillod M, Bugaiska A, Bonin P (2013). The stability-plasticity dilemma: investigating the continuum from catastrophic forgetting to age-limited learning effects. *Front Psychol* 4:504. doi:10.3389/fpsyg.2013.00504 · PMID 23935590 · PMC3732997 · **listing only**
- Miller DJ, Duka T, Stimpson CD, Schapiro SJ et al. (2012). Prolonged myelination in human neocortical evolution. *Proc Natl Acad Sci U S A* 109(41):16480-16485. doi:10.1073/pnas.1117943109 · PMID 23012402 · PMC3478650 · **abstract**
- Mittal AM, Gupta D, Singh A, Lin AC, Gupta N (2020). Multiple network properties overcome random connectivity to enable stereotypic sensory responses. *Nat Commun* 11(1):1023. doi:10.1038/s41467-020-14836-6 · PMID 32094345 · PMC7039968 · **abstract**
- Mocanu DC, Mocanu E, Stone P, Nguyen PH, Gibescu M, Liotta A (2018). Scalable training of artificial neural networks with adaptive sparse connectivity inspired by network science. *Nat Commun* 9(1):2383. doi:10.1038/s41467-018-04316-3 · PMID 29921910 · PMC6008460 · **abstract**
- Modi MN, Shuai Y, Turner GC (2020). The Drosophila Mushroom Body: From Architecture to Algorithm in a Learning Circuit. *Annu Rev Neurosci* 43:465-484. doi:10.1146/annurev-neuro-080317-0621333 · PMID 32283995 · **abstract**
- Moncada D, Viola H (2007). Induction of long-term memory by exposure to novelty requires protein synthesis: evidence for a behavioral tagging. *J Neurosci* 27(28):7476-7481. doi:10.1523/jneurosci.1083-07.2007 · PMID 17626208 · PMC6672624 · **abstract**
- Mongillo G, Rumpel S, Loewenstein Y (2017). Intrinsic volatility of synaptic connections - a challenge to the synaptic trace theory of memory. *Curr Opin Neurobiol* 46:7-13. doi:10.1016/j.conb.2017.06.006 · PMID 28710971 · **abstract**
- Moreno-Jiménez EP, Flor-García M, Terreros-Roncal J, Rábano A et al. (2019). Adult hippocampal neurogenesis is abundant in neurologically healthy subjects and drops sharply in patients with Alzheimer's disease. *Nat Med* 25(4):554-560. doi:10.1038/s41591-019-0375-9 · PMID 30911133 · **abstract**
- Morishita H, Miwa JM, Heintz N, Hensch TK (2010). Lynx1, a cholinergic brake, limits plasticity in adult visual cortex. *Science* 330(6008):1238-1240. doi:10.1126/science.1195320 · PMID 21071629 · PMC3387538 · **abstract**
- Morrison DJ, Rashid AJ, Yiu AP, Yan C, Frankland PW, Josselyn SA (2016). Parvalbumin interneurons constrain the size of the lateral amygdala engram. *Neurobiol Learn Mem* 135:91-99. doi:10.1016/j.nlm.2016.07.007 · PMID 27422019 · **abstract**
- Moyer JR, Thompson LT, Disterhoft JF (1996). Trace eyeblink conditioning increases CA1 excitability in a transient and learning-specific manner. *J Neurosci* 16(17):5536-5546. doi:10.1523/jneurosci.16-17-05536.1996 · PMID 8757265 · PMC6578886 · **abstract**
- Murthy M, Fiete I, Laurent G (2008). Testing odor response stereotypy in the Drosophila mushroom body. *Neuron* 59(6):1009-1023. doi:10.1016/j.neuron.2008.07.040 · PMID 18817738 · PMC2654402 · **abstract**
- Nägerl UV, Köstinger G, Anderson JC, Martin KA, Bonhoeffer T (2007). Protracted synaptogenesis after activity-dependent spinogenesis in hippocampal neurons. *J Neurosci* 27(30):8149-8156. doi:10.1523/jneurosci.0511-07.2007 · PMID 17652605 · PMC6672732 · **abstract**
- Nassar MR, Rumsey KM, Wilson RC, Parikh K, Heasly B, Gold JI (2012). Rational regulation of learning dynamics by pupil-linked arousal systems. *Nat Neurosci* 15(7):1040-1046. doi:10.1038/nn.3130 · PMID 22660479 · PMC3386464 · **abstract**
- Navlakha S, Barth AL, Bar-Joseph Z (2015). Decreasing-Rate Pruning Optimizes the Construction of Efficient and Robust Distributed Networks. *PLoS Comput Biol* 11(7):e1004347. doi:10.1371/journal.pcbi.1004347 · PMID 26217933 · PMC4517947 · **full text**
- Oh WC, Hill TC, Zito K (2013). Synapse-specific and size-dependent mechanisms of spine structural plasticity accompanying synaptic weakening. *Proc Natl Acad Sci U S A* 110(4):E305-12. doi:10.1073/pnas.1214705110 · PMID 23269840 · PMC3557099 · **abstract**
- Oh WC, Parajuli LK, Zito K (2015). Heterosynaptic structural plasticity on local dendritic segments of hippocampal CA1 neurons. *Cell Rep* 10(2):162-169. doi:10.1016/j.celrep.2014.12.016 · PMID 25558061 · PMC4294981 · **abstract**
- Owald D, Felsenberg J, Talbot CB, Das G et al. (2015). Activity of defined mushroom body output neurons underlies learned olfactory behavior in Drosophila. *Neuron* 86(2):417-427. doi:10.1016/j.neuron.2015.03.025 · PMID 25864636 · PMC4416108 · **abstract**
- Pan S, Mayoral SR, Choi HS, Chan JR, Kheirbek MA (2020). Preservation of a remote fear memory requires new myelin formation. *Nat Neurosci* 23(4):487-499. doi:10.1038/s41593-019-0582-1 · PMID 32042175 · PMC7213814 · **abstract**
- Paolicelli RC, Bolasco G, Pagani F, Maggi L et al. (2011). Synaptic pruning by microglia is necessary for normal brain development. *Science* 333(6048):1456-1458. doi:10.1126/science.1202529 · PMID 21778362 · **abstract**
- Papadopoulou M, Cassenaer S, Nowotny T, Laurent G (2011). Normalization for sparse encoding of odors by a wide-field interneuron. *Science* 332(6030):721-725. doi:10.1126/science.1201835 · PMID 21551062 · PMC3242050 · **abstract**
- Paredes MF, James D, Gil-Perotin S, Kim H et al. (2016). Extensive migration of young neurons into the infant human frontal lobe. *Science* 354(6308):aaf7073. doi:10.1126/science.aaf7073 · PMID 27846470 · PMC5436574 · **abstract**
- Parisi GI, Kemker R, Part JL, Kanan C, Wermter S (2019). Continual lifelong learning with neural networks: A review. *Neural Netw* 113:54-71. doi:10.1016/j.neunet.2019.01.012 · PMID 30780045 · **abstract**
- Park S, Kramer EE, Mercaldo V, Rashid AJ et al. (2016). Neuronal Allocation to a Hippocampal Engram. *Neuropsychopharmacology* 41(13):2987-2993. doi:10.1038/npp.2016.73 · PMID 27187069 · PMC5101572 · **abstract**
- Pascalis O, de Haan M, Nelson CA (2002). Is face processing species-specific during the first year of life? *Science* 296(5571):1321-1323. doi:10.1126/science.1070223 · PMID 12016317 · **abstract**
- Pascual A, Préat T (2001). Localization of long-term memory within the Drosophila mushroom body. *Science* 294(5544):1115-1117. doi:10.1126/science.1064200 · PMID 11691997 · **abstract**
- Petanjek Z, Judaš M, Šimic G, Rasin MR et al. (2011). Extraordinary neoteny of synaptic spines in the human prefrontal cortex. *Proc Natl Acad Sci U S A* 108(32):13281-13286. doi:10.1073/pnas.1105108108 · PMID 21788513 · PMC3156171 · **abstract**
- Petreanu L, Alvarez-Buylla A (2002). Maturation and death of adult-born olfactory bulb granule neurons: role of olfaction. *J Neurosci* 22(14):6106-6113. doi:10.1523/jneurosci.22-14-06106.2002 · PMID 12122071 · PMC6757952 · **abstract**
- Pfeiffer T, Poll S, Bancelin S, Angibaud J et al. (2018). Chronic 2P-STED imaging reveals high turnover of dendritic spines in the hippocampus in vivo. *Elife* 7:e34700. doi:10.7554/elife.34700 · PMID 29932052 · PMC6014725 · **abstract**
- Pignatelli M, Ryan TJ, Roy DS, Lovett C et al. (2019). Engram Cell Excitability State Determines the Efficacy of Memory Retrieval. *Neuron* 101(2):274-284.e5. doi:10.1016/j.neuron.2018.11.029 · PMID 30551997 · **abstract**
- Pizzorusso T, Medini P, Berardi N, Chierzi S, Fawcett JW, Maffei L (2002). Reactivation of ocular dominance plasticity in the adult visual cortex. *Science* 298(5596):1248-1251. doi:10.1126/science.1072699 · PMID 12424383 · **abstract**
- Plaçais PY, Trannoy S, Isabel G, Aso Y et al. (2012). Slow oscillations in two pairs of dopaminergic neurons gate long-term memory formation in Drosophila. *Nat Neurosci* 15(4):592-599. doi:10.1038/nn.3055 · PMID 22366756 · **abstract**
- Poe GR, Foote S, Eschenko O, Johansen JP et al. (2020). Locus coeruleus: a new look at the blue spot. *Nat Rev Neurosci* 21(11):644-659. doi:10.1038/s41583-020-0360-9 · PMID 32943779 · PMC8991985 · **abstract**
- Poirazi P, Mel BW (2001). Impact of active dendrites and structural plasticity on the memory capacity of neural tissue. *Neuron* 29(3):779-796. doi:10.1016/s0896-6273(01)00252-5 · PMID 11301036 · **abstract**
- Pospisil DA, Aragon MJ, Dorkenwald S, Matsliah A et al. (2024). The fly connectome reveals a path to the effectome. *Nature* 634(8032):201-209. doi:10.1038/s41586-024-07982-0 · PMID 39358526 · PMC11446844 · **abstract**
- Pribbenow C, Chen YC, Heim MM, Laber D et al. (2022). Postsynaptic plasticity of cholinergic synapses underlies the induction and expression of appetitive and familiarity memories in Drosophila. *Elife* 11:e80445. doi:10.7554/elife.80445 · PMID 36250621 · PMC9733945 · **abstract**
- Priestley JB, Bowler JC, Rolotti SV, Fusi S, Losonczy A (2022). Signatures of rapid plasticity in hippocampal CA1 representations during novel experiences. *Neuron* 110(12):1978-1992.e6. doi:10.1016/j.neuron.2022.03.026 · PMID 35447088 · PMC9233041 · **abstract**
- Prisco L, Deimel SH, Yeliseyeva H, Fiala A, Tavosanis G (2021). The anterior paired lateral neuron normalizes odour-evoked activity in the Drosophila mushroom body calyx. *Elife* 10:e74172. doi:10.7554/elife.74172 · PMID 34964714 · PMC8741211 · **abstract**
- Quartz SR, Sejnowski TJ (1997). The neural basis of cognitive development: a constructivist manifesto. *Behav Brain Sci* 20(4):537-56; discussion 556-96. doi:10.1017/s0140525x97001581 · PMID 10097006 · **abstract**
- Rakic P, Bourgeois JP, Eckenhoff MF, Zecevic N, Goldman-Rakic PS (1986). Concurrent overproduction of synapses in diverse regions of the primate cerebral cortex. *Science* 232(4747):232-235. doi:10.1126/science.3952506 · PMID 3952506 · **abstract**
- Ranganath C, Rainer G (2003). Neural mechanisms for detecting and remembering novel events. *Nat Rev Neurosci* 4(3):193-202. doi:10.1038/nrn1052 · PMID 12612632 · **abstract**
- Rasch B, Born J (2013). About sleep's role in memory. *Physiol Rev* 93(2):681-766. doi:10.1152/physrev.00032.2012 · PMID 23589831 · PMC3768102 · **abstract**
- Rashid AJ, Yan C, Mercaldo V, Hsiang HL et al. (2016). Competition between engrams influences fear memory formation and recall. *Science* 353(6297):383-387. doi:10.1126/science.aaf0594 · PMID 27463673 · PMC6737336 · **full text**
- Recanzone GH, Schreiner CE, Merzenich MM (1993). Plasticity in the frequency representation of primary auditory cortex following discrimination training in adult owl monkeys. *J Neurosci* 13(1):87-103. doi:10.1523/jneurosci.13-01-00087.1993 · PMID 8423485 · PMC6576321 · **abstract**
- Reed A, Riley J, Carraway R, Carrasco A et al. (2011). Cortical map plasticity improves learning but is not necessary for improved performance. *Neuron* 70(1):121-131. doi:10.1016/j.neuron.2011.02.038 · PMID 21482361 · **abstract**
- Reh RK, Dias BG, Nelson CA, Kaufer D et al. (2020). Critical period regulation across multiple timescales. *Proc Natl Acad Sci U S A* 117(38):23242-23251. doi:10.1073/pnas.1820836117 · PMID 32503914 · PMC7519216 · **abstract**
- Reijmers LG, Perkins BL, Matsuo N, Mayford M (2007). Localization of a stable neural correlate of associative memory. *Science* 317(5842):1230-1233. doi:10.1126/science.1143839 · PMID 17761885 · **abstract**
- Richards BA, Frankland PW (2017). The Persistence and Transience of Memory. *Neuron* 94(6):1071-1084. doi:10.1016/j.neuron.2017.04.037 · PMID 28641107 · **abstract**
- Roberts TF, Tschida KA, Klein ME, Mooney R (2010). Rapid spine stabilization and synaptic enhancement at the onset of behavioural learning. *Nature* 463(7283):948-952. doi:10.1038/nature08759 · PMID 20164928 · PMC2918377 · **abstract**
- Rogerson T, Cai DJ, Frank A, Sano Y et al. (2014). Synaptic tagging during memory allocation. *Nat Rev Neurosci* 15(3):157-169. doi:10.1038/nrn3667 · PMID 24496410 · PMC3992944 · **abstract**
- Rost GC, McMurray B (2009). Speaker variability augments phonological processing in early word learning. *Dev Sci* 12(2):339-349. doi:10.1111/j.1467-7687.2008.00786.x · PMID 19143806 · PMC3011987 · **abstract**
- Roxin A, Fusi S (2013). Efficient partitioning of memory systems and its importance for memory consolidation. *PLoS Comput Biol* 9(7):e1003146. doi:10.1371/journal.pcbi.1003146 · PMID 23935470 · PMC3723499 · **abstract**
- Royer S, Paré D (2003). Conservation of total synaptic weight through balanced synaptic depression and potentiation. *Nature* 422(6931):518-522. doi:10.1038/nature01530 · PMID 12673250 · **abstract**
- Rule ME, O'Leary T, Harvey CD (2019). Causes and consequences of representational drift. *Curr Opin Neurobiol* 58:141-147. doi:10.1016/j.conb.2019.08.005 · PMID 31569062 · PMC7385530 · **abstract**
- Rumelhart D, Zipser D (1985). Feature discovery by competitive learning. *Cognitive Science* 9(1):75-112. doi:10.1016/s0364-0213(85)80010-0 · Crossref · **listing only**
- Rusu AA, Rabinowitz NC, Desjardins G, Soyer H et al. (2016). Progressive neural networks. *arXiv:1606.04671*. https://arxiv.org/abs/1606.04671 · **abstract**
- Ryan TJ, Roy DS, Pignatelli M, Arons A, Tonegawa S (2015). Memory. Engram cells retain memory under retrograde amnesia. *Science* 348(6238):1007-1013. doi:10.1126/science.aaa5542 · PMID 26023136 · PMC5583719 · **abstract**
- Sahay A, Scobie KN, Hill AS, O'Carroll CM et al. (2011). Increasing adult hippocampal neurogenesis is sufficient to improve pattern separation. *Nature* 472(7344):466-470. doi:10.1038/nature09817 · PMID 21460835 · PMC3084370 · **abstract**
- Sanai N, Nguyen T, Ihrie RA, Mirzadeh Z et al. (2011). Corridors of migrating neurons in the human brain and their decline during infancy. *Nature* 478(7369):382-386. doi:10.1038/nature10487 · PMID 21964341 · PMC3197903 · **abstract**
- Sara SJ (2009). The locus coeruleus and noradrenergic modulation of cognition. *Nat Rev Neurosci* 10(3):211-223. doi:10.1038/nrn2573 · PMID 19190638 · **abstract**
- Schafer DP, Lehrman EK, Kautzman AG, Koyama R et al. (2012). Microglia sculpt postnatal neural circuits in an activity and complement-dependent manner. *Neuron* 74(4):691-705. doi:10.1016/j.neuron.2012.03.026 · PMID 22632727 · PMC3528177 · **abstract**
- Scheffer LK, Xu CS, Januszewski M, Lu Z et al. (2020). A connectome and analysis of the adult Drosophila central brain. *Elife* 9:e57443. doi:10.7554/elife.57443 · PMID 32880371 · PMC7546738 · **abstract**
- Scheffer LK, Meinertzhagen IA (2021). A connectome is not enough - what is still needed to understand the brain of Drosophila? *J Exp Biol* 224(21):jeb242740. doi:10.1242/jeb.242740 · PMID 34695211 · **abstract**
- Schlegel P, Bates AS, Stürner T, Jagannathan SR et al. (2021). Information flow, cell types and stereotypy in a full olfactory connectome. *Elife* 10:e66018. doi:10.7554/elife.66018 · PMID 34032214 · PMC8298098 · **abstract**
- Schlegel P, Yin Y, Bates AS, Dorkenwald S et al. (2024). Whole-brain annotation and multi-connectome cell typing of Drosophila. *Nature* 634(8032):139-152. doi:10.1038/s41586-024-07686-5 · PMID 39358521 · PMC11446831 · **abstract**
- Schmidt-Hieber C, Jonas P, Bischofberger J (2004). Enhanced synaptic plasticity in newly generated granule cells of the adult hippocampus. *Nature* 429(6988):184-187. doi:10.1038/nature02553 · PMID 15107864 · **abstract**
- Scholz J, Klein MC, Behrens TE, Johansen-Berg H (2009). Training induces changes in white-matter architecture. *Nat Neurosci* 12(11):1370-1371. doi:10.1038/nn.2412 · PMID 19820707 · PMC2770457 · **abstract**
- Schroll C, Riemensperger T, Bucher D, Ehmer J et al. (2006). Light-induced activation of distinct modulatory neurons triggers appetitive or aversive learning in Drosophila larvae. *Curr Biol* 16(17):1741-1747. doi:10.1016/j.cub.2006.07.023 · PMID 16950113 · **abstract**
- Schultz W, Dayan P, Montague PR (1997). A neural substrate of prediction and reward. *Science* 275(5306):1593-1599. doi:10.1126/science.275.5306.1593 · PMID 9054347 · **abstract**
- Scoville WB, Milner B (1957). Loss of recent memory after bilateral hippocampal lesions. *J Neurol Neurosurg Psychiatry* 20(1):11-21. doi:10.1136/jnnp.20.1.11 · PMID 13406589 · PMC497229 · **listing only**
- Sehgal M, Filho DA, Kastellakis G, Kim S et al. (2025). Compartmentalized dendritic plasticity in the mouse retrosplenial cortex links contextual memories formed close in time. *Nat Neurosci* 28(3):602-615. doi:10.1038/s41593-025-01876-8 · PMID 39962274 · PMC11893454 · **abstract**
- Séjourné J, Plaçais PY, Aso Y, Siwanowicz I et al. (2011). Mushroom body efferent neurons responsible for aversive olfactory memory retrieval in Drosophila. *Nat Neurosci* 14(7):903-910. doi:10.1038/nn.2846 · PMID 21685917 · **abstract**
- Sekar A, Bialas AR, de Rivera H, Davis A et al. (2016). Schizophrenia risk from complex variation of complement component 4. *Nature* 530(7589):177-183. doi:10.1038/nature16549 · PMID 26814963 · PMC4752392 · **abstract**
- Seki Y, Dweck HKM, Rybak J, Wicher D, Sachse S, Hansson BS (2017). Olfactory coding from the periphery to higher brain centers in the Drosophila brain. *BMC Biol* 15(1):56. doi:10.1186/s12915-017-0389-z · PMID 28666437 · PMC5493115 · **abstract**
- Shadmehr R, Brashers-Krug T (1997). Functional stages in the formation of human long-term motor memory. *J Neurosci* 17(1):409-419. doi:10.1523/jneurosci.17-01-00409.1997 · PMID 8987766 · PMC6793707 · **abstract**
- Shiu PK, Sterne GR, Spiller N, Franconville R et al. (2024). A Drosophila computational brain model reveals sensorimotor processing. *Nature* 634(8032):210-219. doi:10.1038/s41586-024-07763-9 · PMID 39358519 · PMC11446845 · **abstract**
- Shoham S, O'Connor DH, Segev R (2006). How silent is the brain: is there a "dark matter" problem in neuroscience? *J Comp Physiol A Neuroethol Sens Neural Behav Physiol* 192(8):777-784. doi:10.1007/s00359-006-0117-6 · PMID 16550391 · **abstract**
- Shuai Y, Lu B, Hu Y, Wang L et al. (2010). Forgetting is regulated through Rac activity in Drosophila. *Cell* 140(4):579-589. doi:10.1016/j.cell.2009.12.044 · PMID 20178749 · **abstract**
- Shultz TR, Rivest F, Egri L, Thivierge J, Dandurand F (2007). Could knowledge-based neural learning be useful in developmental robotics? the case of KBCC. *International Journal of Humanoid Robotics* 04(02):245-279. doi:10.1142/s0219843607001035 · Crossref · **abstract**
- Shultz TR (2012). A constructive neural-network approach to modeling psychological development. *Cognitive Development* 27(4):383-400. doi:10.1016/j.cogdev.2012.08.002 · Crossref · **listing only**
- Silva AJ, Zhou Y, Rogerson T, Shobe J, Balaji J (2009). Molecular and cellular approaches to memory allocation in neural circuits. *Science* 326(5951):391-395. doi:10.1126/science.1174519 · PMID 19833959 · PMC2844777 · **abstract**
- Sinclair AH, Barense MD (2019). Prediction Error and Memory Reactivation: How Incomplete Reminders Drive Reconsolidation. *Trends Neurosci* 42(10):727-739. doi:10.1016/j.tins.2019.08.007 · PMID 31506189 · **abstract**
- Smolen P, Zhang Y, Byrne JH (2016). The right time to learn: mechanisms and optimization of spaced learning. *Nat Rev Neurosci* 17(2):77-88. doi:10.1038/nrn.2015.18 · PMID 26806627 · PMC5126970 · **abstract**
- Sorrells SF, Paredes MF, Cebrian-Silla A, Sandoval K et al. (2018). Human hippocampal neurogenesis drops sharply in children to undetectable levels in adults. *Nature* 555(7696):377-381. doi:10.1038/nature25975 · PMID 29513649 · PMC6179355 · **abstract**
- Sorrells SF, Paredes MF, Zhang Z, Kang G et al. (2021). Positive Controls in Adults and Children Support That Very Few, If Any, New Neurons Are Born in the Adult Human Hippocampus. *J Neurosci* 41(12):2554-2565. doi:10.1523/jneurosci.0676-20.2020 · PMID 33762407 · PMC8018729 · **abstract**
- Spalding KL, Bergmann O, Alkass K, Bernard S et al. (2013). Dynamics of hippocampal neurogenesis in adult humans. *Cell* 153(6):1219-1227. doi:10.1016/j.cell.2013.05.002 · PMID 23746839 · PMC4394608 · **abstract**
- Spiess R, George R, Cook M, Diehl PU (2016). Structural Plasticity Denoises Responses and Improves Learning Speed. *Front Comput Neurosci* 10:93. doi:10.3389/fncom.2016.00093 · PMID 27660610 · PMC5014863 · **abstract**
- Squire LR, Alvarez P (1995). Retrograde amnesia and memory consolidation: a neurobiological perspective. *Curr Opin Neurobiol* 5(2):169-177. doi:10.1016/0959-4388(95)80023-9 · PMID 7620304 · **abstract**
- Steadman PE, Xia F, Ahmed M, Mocle AJ et al. (2020). Disruption of Oligodendrogenesis Impairs Memory Consolidation in Adult Mice. *Neuron* 105(1):150-164.e6. doi:10.1016/j.neuron.2019.10.013 · PMID 31753579 · PMC7579726 · **abstract**
- Stefanelli T, Bertollini C, Lüscher C, Muller D, Mendez P (2016). Hippocampal Somatostatin Interneurons Control the Size of Neuronal Memory Ensembles. *Neuron* 89(5):1074-1085. doi:10.1016/j.neuron.2016.01.024 · PMID 26875623 · **abstract**
- Stevens B, Allen NJ, Vazquez LE, Howell GR et al. (2007). The classical complement cascade mediates CNS synapse elimination. *Cell* 131(6):1164-1178. doi:10.1016/j.cell.2007.10.036 · PMID 18083105 · **abstract**
- Takemura SY, Aso Y, Hige T, Wong A et al. (2017). A connectome of a learning and memory center in the adult Drosophila brain. *Elife* 6:e26975. doi:10.7554/elife.26975 · PMID 28718765 · PMC5550281 · **full text**
- Takesian AE, Hensch TK (2013). Balancing plasticity/stability across brain development. *Prog Brain Res* 207:3-34. doi:10.1016/b978-0-444-63327-9.00001-1 · PMID 24309249 · **abstract**
- Takeuchi T, Duszkiewicz AJ, Sonneborn A, Spooner PA et al. (2016). Locus coeruleus and dopaminergic consolidation of everyday memory. *Nature* 537(7620):357-362. doi:10.1038/nature19325 · PMID 27602521 · PMC5161591 · **abstract**
- Tambini A, Davachi L (2019). Awake Reactivation of Prior Experiences Consolidates Memories and Biases Cognition. *Trends Cogn Sci* 23(10):876-890. doi:10.1016/j.tics.2019.07.008 · PMID 31445780 · PMC6907733 · **abstract**
- Tanimoto H, Heisenberg M, Gerber B (2004). Experimental psychology: event timing turns punishment to reward. *Nature* 430(7003):983. doi:10.1038/430983a · PMID 15329711 · **abstract**
- Tapia JC, Wylie JD, Kasthuri N, Hayworth KJ et al. (2012). Pervasive synaptic branch removal in the mammalian neuromuscular system at birth. *Neuron* 74(5):816-829. doi:10.1016/j.neuron.2012.04.017 · PMID 22681687 · **abstract**
- Tashiro A, Sandler VM, Toni N, Zhao C, Gage FH (2006). NMDA-receptor-mediated, cell-specific integration of new neurons in adult dentate gyrus. *Nature* 442(7105):929-933. doi:10.1038/nature05028 · PMID 16906136 · **abstract**
- Technau GM (1984). Fiber number in the mushroom bodies of adult Drosophila melanogaster depends on age, sex and experience. *J Neurogenet* 1(2):113-126. doi:10.3109/01677068409107077 · PMID 6085635 · **abstract**
- Terreros-Roncal J, Flor-García M, Moreno-Jiménez EP, Rodríguez-Moreno CB et al. (2023). Methods to study adult hippocampal neurogenesis in humans and across the phylogeny. *Hippocampus* 33(4):271-306. doi:10.1002/hipo.23474 · PMID 36259116 · PMC7614361 · **abstract**
- Tetzlaff C, Kolodziejski C, Markelic I, Wörgötter F (2012). Time scales of memory, learning, and plasticity. *Biol Cybern* 106(11-12):715-726. doi:10.1007/s00422-012-0529-z · PMID 23160712 · **abstract**
- Tonegawa S, Morrissey MD, Kitamura T (2018). The role of engram cells in the systems consolidation of memory. *Nat Rev Neurosci* 19(8):485-498. doi:10.1038/s41583-018-0031-2 · PMID 29970909 · **abstract**
- Toni N, Laplagne DA, Zhao C, Lombardi G et al. (2008). Neurons born in the adult dentate gyrus form functional synapses with target cells. *Nat Neurosci* 11(8):901-907. doi:10.1038/nn.2156 · PMID 18622400 · PMC2572641 · **abstract**
- Tononi G, Cirelli C (2014). Sleep and the price of plasticity: from synaptic and cellular homeostasis to memory consolidation and integration. *Neuron* 81(1):12-34. doi:10.1016/j.neuron.2013.12.025 · PMID 24411729 · PMC3921176 · **abstract**
- Trachtenberg JT, Chen BE, Knott GW, Feng G et al. (2002). Long-term in vivo imaging of experience-dependent synaptic plasticity in adult cortex. *Nature* 420(6917):788-794. doi:10.1038/nature01273 · PMID 12490942 · **abstract**
- Tremblay MÈ, Lowery RL, Majewska AK (2010). Microglial interactions with synapses are modulated by visual experience. *PLoS Biol* 8(11):e1000527. doi:10.1371/journal.pbio.1000527 · PMID 21072242 · PMC2970556 · **abstract**
- Tse D, Langston RF, Kakeyama M, Bethus I et al. (2007). Schemas and memory consolidation. *Science* 316(5821):76-82. doi:10.1126/science.1135935 · PMID 17412951 · **abstract**
- Tully T, Quinn WG (1985). Classical conditioning and retention in normal and mutant Drosophila melanogaster. *J Comp Physiol A* 157(2):263-277. doi:10.1007/bf01350033 · PMID 3939242 · **abstract**
- Tully T, Preat T, Boynton SC, Del Vecchio M (1994). Genetic dissection of consolidated memory in Drosophila. *Cell* 79(1):35-47. doi:10.1016/0092-8674(94)90398-0 · PMID 7923375 · **abstract**
- Turner AM, Greenough WT (1985). Differential rearing effects on rat visual cortex synapses. I. Synaptic and neuronal density and synapses per neuron. *Brain Res* 329(1-2):195-203. doi:10.1016/0006-8993(85)90525-6 · PMID 3978441 · **abstract**
- Turner GC, Bazhenov M, Laurent G (2008). Olfactory representations by Drosophila mushroom body neurons. *J Neurophysiol* 99(2):734-746. doi:10.1152/jn.01283.2007 · PMID 18094099 · **abstract**
- Turrigiano GG, Leslie KR, Desai NS, Rutherford LC, Nelson SB (1998). Activity-dependent scaling of quantal amplitude in neocortical neurons. *Nature* 391(6670):892-896. doi:10.1038/36103 · PMID 9495341 · **abstract**
- van Praag H, Kempermann G, Gage FH (1999). Running increases cell proliferation and neurogenesis in the adult mouse dentate gyrus. *Nat Neurosci* 2(3):266-270. doi:10.1038/6368 · PMID 10195220 · **abstract**
- Vankov A, Hervé-Minvielle A, Sara SJ (1995). Response to novelty and its rapid habituation in locus coeruleus neurons of the freely exploring rat. *Eur J Neurosci* 7(6):1180-1187. doi:10.1111/j.1460-9568.1995.tb01108.x · PMID 7582091 · **abstract**
- Vardalaki D, Chung K, Harnett MT (2022). Filopodia are a structural substrate for silent synapses in adult neocortex. *Nature* 612(7939):323-327. doi:10.1038/s41586-022-05483-6 · PMID 36450984 · **abstract**
- Varshney LR, Chen BL, Paniagua E, Hall DH, Chklovskii DB (2011). Structural properties of the Caenorhabditis elegans neuronal network. *PLoS Comput Biol* 7(2):e1001066. doi:10.1371/journal.pcbi.1001066 · PMID 21304930 · PMC3033362 · **abstract**
- Vinogradova OS (2001). Hippocampus as comparator: role of the two input and two output systems of the hippocampus in selection and registration of information. *Hippocampus* 11(5):578-598. doi:10.1002/hipo.1073 · PMID 11732710 · **abstract**
- Vogt K, Schnaitmann C, Dylla KV, Knapek S et al. (2014). Shared mushroom body circuits underlie visual and olfactory memories in Drosophila. *Elife* 3:e02395. doi:10.7554/elife.02395 · PMID 25139953 · PMC4135349 · **abstract**
- Wagatsuma A, Okuyama T, Sun C, Smith LM, Abe K, Tonegawa S (2018). Locus coeruleus input to hippocampal CA3 drives single-trial learning of a novel context. *Proc Natl Acad Sci U S A* 115(2):E310-E316. doi:10.1073/pnas.1714082115 · PMID 29279390 · PMC5777050 · **abstract**
- Walker MP, Brakefield T, Hobson JA, Stickgold R (2003). Dissociable stages of human memory consolidation and reconsolidation. *Nature* 425(6958):616-620. doi:10.1038/nature01930 · PMID 14534587 · **abstract**
- Wang C, Yue H, Hu Z, Shen Y et al. (2020). Microglia mediate forgetting via complement-dependent synaptic elimination. *Science* 367(6478):688-694. doi:10.1126/science.aaz2288 · PMID 32029629 · **abstract**
- Weisz VI, Argibay PF (2012). Neurogenesis interferes with the retrieval of remote memories: forgetting in neurocomputational terms. *Cognition* 125(1):13-25. doi:10.1016/j.cognition.2012.07.002 · PMID 22841299 · **abstract**
- Werker JF, Tees RC (1984). Cross-language speech perception: Evidence for perceptual reorganization during the first year of life. *Infant Behavior and Development* 7(1):49-63. doi:10.1016/s0163-6383(84)80022-3 · Crossref · **listing only**
- Werker JF, Hensch TK (2015). Critical periods in speech perception: new directions. *Annu Rev Psychol* 66:173-196. doi:10.1146/annurev-psych-010814-015104 · PMID 25251488 · **abstract**
- Westermann G, Mareschal D, Johnson MH, Sirois S, Spratling MW, Thomas MS (2007). Neuroconstructivism. *Dev Sci* 10(1):75-83. doi:10.1111/j.1467-7687.2007.00567.x · PMID 17181703 · **abstract**
- Wiegert JS, Oertner TG (2013). Long-term depression triggers the selective elimination of weakly integrated synapses. *Proc Natl Acad Sci U S A* 110(47):E4510-9. doi:10.1073/pnas.1315926110 · PMID 24191047 · PMC3839749 · **abstract**
- Wiesel TN, Hubel DH (1963). Single-cell responses in striate cortex of kittens deprived of vision in one eye. *J Neurophysiol* 26:1003-1017. doi:10.1152/jn.1963.26.6.1003 · PMID 14084161 · **listing only**
- Wills TJ, Lever C, Cacucci F, Burgess N, O'Keefe J (2005). Attractor dynamics in the hippocampal representation of the local environment. *Science* 308(5723):873-876. doi:10.1126/science.1108905 · PMID 15879220 · PMC2680068 · **abstract**
- Winding M, Pedigo BD, Barnes CL, Patsolic HG et al. (2023). The connectome of an insect brain. *Science* 379(6636):eadd9330. doi:10.1126/science.add9330 · PMID 36893230 · PMC7614541 · **full text**
- Wiskott L, Rasch MJ, Kempermann G (2006). A functional hypothesis for adult hippocampal neurogenesis: avoidance of catastrophic interference in the dentate gyrus. *Hippocampus* 16(3):329-343. doi:10.1002/hipo.20167 · PMID 16435309 · **abstract**
- Withers GS, Fahrbach SE, Robinson GE (1993). Selective neuroanatomical plasticity and division of labour in the honeybee. *Nature* 364(6434):238-240. doi:10.1038/364238a0 · PMID 8321320 · **abstract**
- Witvliet D, Mulcahy B, Mitchell JK, Meirovitch Y et al. (2021). Connectomes across development reveal principles of brain maturation. *Nature* 596(7871):257-261. doi:10.1038/s41586-021-03778-8 · PMID 34349261 · PMC8756380 · **abstract**
- Xiao L, Ohayon D, McKenzie IA, Sinclair-Wilson A et al. (2016). Rapid production of new oligodendrocytes is required in the earliest stages of motor-skill learning. *Nat Neurosci* 19(9):1210-1217. doi:10.1038/nn.4351 · PMID 27455109 · PMC5008443 · **abstract**
- Xin W, Chan JR (2020). Myelin plasticity: sculpting circuits in learning and memory. *Nat Rev Neurosci* 21(12):682-694. doi:10.1038/s41583-020-00379-8 · PMID 33046886 · PMC8018611 · **abstract**
- Xu T, Yu X, Perlik AJ, Tobin WF et al. (2009). Rapid formation and selective stabilization of synapses for enduring motor memories. *Nature* 462(7275):915-919. doi:10.1038/nature08389 · PMID 19946267 · PMC2844762 · **full text**
- Yagishita S, Hayashi-Takagi A, Ellis-Davies GC, Urakubo H, Ishii S, Kasai H (2014). A critical time window for dopamine actions on the structural plasticity of dendritic spines. *Science* 345(6204):1616-1620. doi:10.1126/science.1255514 · PMID 25258080 · PMC4225776 · **abstract**
- Yang G, Pan F, Gan WB (2009). Stably maintained dendritic spines are associated with lifelong memories. *Nature* 462(7275):920-924. doi:10.1038/nature08577 · PMID 19946265 · PMC4724802 · **full text**
- Yang G, Lai CS, Cichon J, Ma L, Li W, Gan WB (2014). Sleep promotes branch-specific formation of dendritic spines after learning. *Science* 344(6188):1173-1178. doi:10.1126/science.1249098 · PMID 24904169 · PMC4447313 · **abstract**
- Yasumatsu N, Matsuzaki M, Miyazaki T, Noguchi J, Kasai H (2008). Principles of long-term dynamics of dendritic spines. *J Neurosci* 28(50):13592-13608. doi:10.1523/jneurosci.0603-08.2008 · PMID 19074033 · PMC2706274 · **abstract**
- Yeung MS, Zdunek S, Bergmann O, Bernard S et al. (2014). Dynamics of oligodendrocyte generation and myelination in the human brain. *Cell* 159(4):766-774. doi:10.1016/j.cell.2014.10.011 · PMID 25417154 · **abstract**
- Yin JC, Wallach JS, Del Vecchio M, Wilder EL et al. (1994). Induction of a dominant negative CREB transgene specifically blocks long-term memory in Drosophila. *Cell* 79(1):49-58. doi:10.1016/0092-8674(94)90399-9 · PMID 7923376 · **abstract**
- Yiu AP, Mercaldo V, Yan C, Richards B et al. (2014). Neurons are recruited to a memory trace based on relative neuronal excitability immediately before training. *Neuron* 83(3):722-735. doi:10.1016/j.neuron.2014.07.017 · PMID 25102562 · **abstract**
- Yoon J, Yang E, Lee J, Hwang SJ (2017). Lifelong learning with dynamically expandable networks. *arXiv:1708.01547*. https://arxiv.org/abs/1708.01547 · **abstract**
- Yu AJ, Dayan P (2005). Uncertainty, neuromodulation, and attention. *Neuron* 46(4):681-692. doi:10.1016/j.neuron.2005.04.026 · PMID 15944135 · **abstract**
- Yu D, Akalal DB, Davis RL (2006). Drosophila alpha/beta mushroom body neurons form a branch-specific, long-term cellular memory trace after spaced olfactory conditioning. *Neuron* 52(5):845-855. doi:10.1016/j.neuron.2006.10.030 · PMID 17145505 · PMC1779901 · **abstract**
- Zenke F, Poole B, Ganguli S (2017). Continual learning through synaptic intelligence. *arXiv:1703.04200*. https://arxiv.org/abs/1703.04200 · **abstract**
- Zenke F, Gerstner W, Ganguli S (2017). The temporal paradox of Hebbian learning and homeostatic plasticity. *Curr Opin Neurobiol* 43:166-176. doi:10.1016/j.conb.2017.03.015 · PMID 28431369 · **abstract**
- Zhang LI, Bao S, Merzenich MM (2001). Persistent and specific influences of early acoustic environments on primary auditory cortex. *Nat Neurosci* 4(11):1123-1130. doi:10.1038/nn745 · PMID 11687817 · **abstract**
- Zhang W, Linden DJ (2003). The other side of the engram: experience-driven changes in neuronal intrinsic excitability. *Nat Rev Neurosci* 4(11):885-900. doi:10.1038/nrn1248 · PMID 14595400 · **listing only**
- Zhao C, Teng EM, Summers RG, Ming GL, Gage FH (2006). Distinct morphological stages of dentate granule neuron maturation in the adult mouse hippocampus. *J Neurosci* 26(1):3-11. doi:10.1523/jneurosci.3648-05.2006 · PMID 16399667 · PMC6674324 · **abstract**
- Zheng Z, Lauritzen JS, Perlman E, Robinson CG et al. (2018). A Complete Electron Microscopy Volume of the Brain of Adult Drosophila melanogaster. *Cell* 174(3):730-743.e22. doi:10.1016/j.cell.2018.06.019 · PMID 30033368 · PMC6063995 · **abstract**
- Zheng Z, Li F, Fisher C, Ali IJ et al. (2022). Structured sampling of olfactory input by the fly mushroom body. *Curr Biol* 32(15):3334-3349.e6. doi:10.1016/j.cub.2022.06.031 · PMID 35797998 · PMC9413950 · **abstract**
- Zhou Q, Homma KJ, Poo MM (2004). Shrinkage of dendritic spines associated with long-term depression of hippocampal synapses. *Neuron* 44(5):749-757. doi:10.1016/j.neuron.2004.11.011 · PMID 15572107 · **abstract**
- Zhou Y, Won J, Karlsson MG, Zhou M et al. (2009). CREB regulates excitability and the allocation of memory to subsets of neurons in the amygdala. *Nat Neurosci* 12(11):1438-1443. doi:10.1038/nn.2405 · PMID 19783993 · PMC2783698 · **abstract**
- Zhou Y, Su Y, Li S, Kennedy BC et al. (2022). Molecular landscapes of human hippocampal immature neurons across lifespan. *Nature* 607(7919):527-533. doi:10.1038/s41586-022-04912-w · PMID 35794479 · PMC9316413 · **abstract**
- Zito K, Scheuss V, Knott G, Hill T, Svoboda K (2009). Rapid functional maturation of nascent dendritic spines. *Neuron* 61(2):247-258. doi:10.1016/j.neuron.2008.10.054 · PMID 19186167 · PMC2800307 · **abstract**
- Ziv Y, Burns LD, Cocker ED, Hamel EO et al. (2013). Long-term dynamics of CA1 hippocampal place codes. *Nat Neurosci* 16(3):264-266. doi:10.1038/nn.3329 · PMID 23396101 · PMC3784308 · **abstract**
- Ziv NE, Brenner N (2018). Synaptic Tenacity or Lack Thereof: Spontaneous Remodeling of Synapses. *Trends Neurosci* 41(2):89-99. doi:10.1016/j.tins.2017.12.003 · PMID 29275902 · **abstract**
- Zuo Y, Lin A, Chang P, Gan WB (2005). Development of long-term dendritic spine stability in diverse regions of cerebral cortex. *Neuron* 46(2):181-189. doi:10.1016/j.neuron.2005.04.001 · PMID 15848798 · **abstract**
- Zuo Y, Yang G, Kwon E, Gan WB (2005). Long-term sensory deprivation prevents dendritic spine loss in primary somatosensory cortex. *Nature* 436(7048):261-265. doi:10.1038/nature03715 · PMID 16015331 · **abstract**
