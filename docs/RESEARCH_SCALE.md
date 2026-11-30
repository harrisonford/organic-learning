# Is size what the learner is missing? The brain at birth, scale across animals and learners, and growing slowly

Literature survey, 2026-11-30. The question behind it: *"Is the sheer massiveness of the human brain what our model is
missing? How many neurons and connections does the brain have when the baby stage begins, and should we find a way to
train at massive scale and let connections form and emerge slowly?"*

For scale, the learner today has about 30,000 units and about 50 million synapses: an ear (64-channel cochlea, about
16,000 sound-pattern units with 256 sparse inputs each, about 4 million synapses), an eye (about 4,096 code units with a
dense 4096 × 4096 relay, about 17 million synapses) and dense association matrices between sound kinds, letters and
sight (the rest). It runs on one desktop: 16 CPU cores, 14 GB RAM, one RTX 3070 with 8 GB. The adult fruit-fly brain
has 54.5 million synapses (docs/FLY.md), so the learner is fly-sized in synapses and a fifth of a fly in units.

Related reports in this folder: docs/RESEARCH_STRUCTURE.md (2026-11-28) covers synapse overproduction and pruning,
spine turnover, myelination, critical-period mechanisms and growing models in depth; this report does not repeat it
and takes a few numbers from it, marked "earlier report". docs/RESEARCH_CORTEX.md has the early visual cortex in
numbers; docs/RESEARCH_CHILDHOOD_INPUT.md has the input a child receives.

## How to read this report

- Nothing was downloaded and run. Web pages, abstracts and PDFs were read; PDFs were converted to text and searched.
- Every reference at the end carries a reading marker:
  - **full text**: the body of the article was read (often only the relevant passages, found by searching the text).
  - **abstract**: only the abstract (or the first page) was read.
  - **secondary**: the number was read only as quoted in another source that was read; that source is named.
  - **press release**: a university, company or news summary, not the paper.
  - **landing page**: a specification sheet, slide or institutional page.
  - **earlier report**: read for docs/RESEARCH_STRUCTURE.md; carried over, not re-read today.
  - **listed only**: seen as a bibliographic record; never the only support for a number here.
- Every number carries a grade:
  - **strong**: direct measurements replicated by several groups or methods, or textbook consensus.
  - **moderate**: one or a few direct studies, small samples, or a single method.
  - **weak**: one source read second-hand, a press claim, an extrapolation, or my own calculation (inputs shown).
- "Units" in our learner are not neurons. Comparisons of counts across brains and the learner are order-of-magnitude
  only.

## Short answer

1. **At birth the cortex already has all its neurons; what it still has to build is synapses, dendrites, glia and
   myelin.** The neocortex of children from birth to 3 years holds about 20.7 billion neurons (range 18–25 billion),
   the adult number, unchanged over the first three years (Kjær et al. 2017). (moderate; consistent with adult counts
   of 19–23 billion, strong)
2. **The adult brain has about 86 billion neurons, not 100 billion, and about as many other cells (glia and the
   rest), not ten times more glia**: 16.3 billion neurons in the cerebral cortex (19%), 69 billion in the cerebellum
   (80%), 0.7 billion in the rest (Azevedo et al. 2009). (strong)
3. **What is still being made after birth:** cerebellar granule cells (the cerebellum grows 240% in the first year)
   and dentate gyrus granule cells (falling steeply during the first year). Glia increase linearly over the first
   three years. (moderate)
4. **Synapses: adult neocortex about 1.5 × 10^14** (0.15 quadrillion; 164 × 10^12 in five young men), about 7,000 per
   cortical neuron. **Nobody has counted the total at birth.** Density is already in the adult range at birth in
   frontal cortex and peaks about 50% above adult at 1–2 years; auditory cortex peaks near 3 months, prefrontal after
   15 months. From densities and volumes, my estimate is about 0.5 × 10^14 cortical synapses at birth (about 2,500 per
   neuron) and about 2 × 10^14 at 2 years (about 10,000 per neuron). (adult: strong; birth and peak totals: weak)
5. **"One million new connections per second":** no primary measurement behind it. The figure has moved from "700
   per second" to "more than 1 million" in child-development briefs without a cited study, and the Harvard centre's
   current fact page gives no number. My estimate from the counts above is a net gain of about 2 million cortical
   synapses per second over the first two years, so the order of magnitude is plausible, but it is a calculation,
   not a finding. The widely quoted "2,500 synapses per neuron at birth, 15,000 at age 2" traces to a 1997 magazine
   account of Huttenlocher's work; I found no paper giving those per-neuron numbers. (weak)
6. **The brain at birth is about a quarter of adult weight** (380 g against 1,450 g) and about a third of adult volume;
   it doubles in the first year (72% of adult volume at 1 year, 83% at 2). Primary sensory and motor pathways
   myelinate first, frontal and temporal association regions last; sensitive periods close earlier for phonetic
   categories (before the end of the first year) than for syntax. (strong)
7. **Across animals**, speech-sound categorisation has been shown in mice (71 million neurons), chinchillas, zebra
   finches (131 million) and budgerigars (322 million); learning names for objects in a few rare "gifted" dogs (the
   two dogs counted had 430–630 million cortical neurons) and in a grey parrot (850 million pallial neurons). Our
   learner is 3–5 orders of magnitude below every one of them in units. Absolute pallial or cortical neuron number
   goes with flexible cognition across bird and primate species (111 bird species: pallial neurons predict
   innovation), but elephants (5.6 billion cortical neurons, 257 billion in all) and pilot whales (37 billion
   neocortical) do not fit a simple rule. (moderate for the association, weak as a law)
8. **Width helps local learners, with diminishing returns**: k-means features on CIFAR-10 went from 77.9% at 1,600 to
   79.6% at 4,000 features; test error falls with hidden-layer size for every local method tested, but past about
   1,000 units learned features beat fixed random ones only marginally; SoftHebb gains from depth only if each layer is
   wider than the last; in a brain-like Hebbian network the error is U-shaped in fan-in (more connections per unit is
   not always better). Associative memory capacity grows linearly with the number of units for sparse codes, at under
   1 bit per synapse. (strong for "width helps", moderate for the rest)
9. **What fits on our desktop:** the RTX 3070 can hold about 1 billion plastic synapses in a sparse format (6–8 bytes
   each with index and weight), 1.7 billion with 16-bit local indices, or 3.5 billion as dense 16-bit blocks: 20–70
   times today's learner, honeybee scale, about 1% of a mouse's neocortex. Static synapses can be regenerated on the
   fly instead of stored ("procedural connectivity": 24 billion synapses on one 24 GB GPU at about 8 minutes per
   simulated second), but plastic synapses must be stored. A full plastic sweep over 10^9 synapses moves 6–10 GB, about
   20–40 ms on this card; with sparse activity, hundreds of updates per second are possible. (weak; my calculation
   from reported numbers)
10. **Growing from small to large has not been shown to beat starting large** on final quality, in biology or in
    machine learning; growth saves compute and helps add new classes without forgetting. Biology's recipe at the baby
    stage is different: all cortical neurons present, few synapses, spontaneous activity and prenatal sound wire the
    first maps (newborns already prefer the mother's voice and the native language's melody), then synapses are
    overproduced and pruned by use, sensory areas first. (moderate)

---

## 1. The brain at the start of the baby stage

### 1.1 Neurons at birth and where they are

| Population | Number | Age | Method, sample | Source | Grade |
|---|---|---|---|---|---|
| Whole adult brain | 86.1 ± 8.1 billion neurons; 84.6 ± 9.8 billion non-neuronal cells | 50–71 years, 4 men | isotropic fractionator | Azevedo et al. 2009 | strong |
| Adult cerebral cortex (grey + white matter) | 16.3 ± 2.2 billion (19.0% of neurons; 82% of brain mass) | as above | as above | Azevedo et al. 2009 | strong |
| Adult cerebellum | 69.0 ± 6.7 billion (80.2% of neurons; 10% of mass) | as above | as above | Azevedo et al. 2009 | strong |
| Adult rest of brain | 0.69 ± 0.12 billion | as above | as above | Azevedo et al. 2009 | strong |
| Adult neocortex | about 19 billion (women), 23 billion (men); about 10% lost from 20 to 90 years | 94 brains | stereology | Pakkenberg & Gundersen 1997 | strong |
| **Neocortex, birth to 3 years** | **20.7 billion (18.0–24.8)**, no change over the three years; glia 16 billion and rising linearly | 10 children | stereology | Kjær et al. 2017 | moderate |
| Whole brain at birth | not counted directly in humans | | | | |
| Mediodorsal thalamus | 11.2 million at birth against 6.4 million in adults (41% fewer) | 8 newborns, 8 adults | stereology | Abitz et al. 2007 | moderate |

- The two adult cortex numbers differ (16 billion by isotropic fractionator for the whole cortex, 19–23 billion by
  stereology for the neocortex alone). The gap is a difference of method; within one method, newborn and adult
  neocortex agree. (strong that the gap exists; its cause is not settled)
- Kjær et al. conclude that "the total number of neocortical neurons is already determined in mid-fetal life"
  (abstract). (moderate)
- **In the rat** (isotropic fractionator, ages birth to adult): cortex and hippocampus have the same number of neurons
  at birth and in adulthood, but the cortex first gains about 24 million neurons in the first week and then loses
  60–70% of its maximum in the second; the cerebellum adds about 150 million neurons until about postnatal day 21;
  more than 90% of adult non-neuronal cells (about 138 million) are added in weeks 2 and 3 (Bandeira, Lent &
  Herculano-Houzel 2009, full text). Rat postnatal weeks 1–2 correspond roughly to late human gestation, so this is a
  picture of prenatal events in humans [my inference]. (moderate for the rat)

### 1.2 Which neurons are still being made after birth

- **Cerebellar granule cells**, the single largest neuron population (most of the cerebellum's 69 billion). The human
  external granular layer appears at 10–11 weeks of gestation and disappears after birth, when its last cells migrate
  inward (Rakic & Sidman 1970, abstract); accounts of when it is gone range from accelerated involution at 2–4 months
  with remnants later (Friede 1973, listed only) to "within twenty months" (an older clinical abstract, listed only).
  The cerebellum grows 240% in the first year, faster than any other structure (Knickmeyer et al. 2008; Holland et
  al. 2014). (strong that granule neurogenesis continues after birth; weak on the month it ends)
- **Dentate gyrus granule cells**: proliferating progenitors and young neurons "fall off steeply during the first year
  of life", with only isolated young neurons at 7 and 13 years and none detected in adults (Sorrells et al. 2018,
  abstract; 59 samples). Whether adult humans make any is disputed (Moreno-Jiménez et al. 2019, listed only; see
  docs/RESEARCH_STRUCTURE.md 1.5). (strong for the infant decline; disputed for adults)
- **Neocortex**: no postnatal neurogenesis at detectable levels (Bhardwaj et al. 2006, earlier report; Kjær et al.
  2017). (strong)
- **Glia**: oligodendrocytes and astrocytes rise linearly over the first three years (Kjær et al. 2017). (moderate)

### 1.3 Overproduction and death of neurons

- Neurons are overproduced and many die around the time they connect, but in the human cortex this is mostly a
  **prenatal** event; after birth the cortical count is stable (1.1). (strong)
- Measured cases: about 40% of mouse cortical interneurons die between postnatal days 5 and 20, a fixed fraction
  regardless of transplant size, "intrinsically determined" (Southwell et al. 2012, abstract). In the rat, 60–70% of
  the cortex's first-week maximum is lost in the second week (Bandeira et al. 2009). The human mediodorsal thalamus
  loses 41% of its neurons between birth and adulthood (Abitz et al. 2007). (moderate)
- Reviews put the loss at "about half" of the neurons in many structures, or up to 30% of cortical neurons in the
  first postnatal week in rodents (review abstracts seen in search results, not opened). (weak)

### 1.4 Synapses at birth, at the peak and in adults

| Quantity | Value | Source | Grade |
|---|---|---|---|
| Adult neocortex, total synapses | about 0.15 × 10^15 | Pakkenberg et al. 2003 (review) | strong |
| Adult neocortex, five young men | 164 × 10^12 (CV 0.17) | Tang et al. 2001 | moderate |
| Adult frontal density (layer 3) | 11.05 × 10^8 per mm³, constant from 16 to 72 years | Huttenlocher 1979 (earlier report) | strong |
| Frontal density at birth | already in the adult range | Huttenlocher 1979 | strong |
| Frontal peak | 1–2 years, about 50% above adult | Huttenlocher 1979 | strong |
| Auditory cortex peak | near 3 months; net elimination over by 12 years | Huttenlocher & Dabholkar 1997 | strong |
| Prefrontal peak | after 15 months; elimination to mid-adolescence | Huttenlocher & Dabholkar 1997 | strong |
| Striate cortex (V1) | fastest synaptogenesis at 2–4 months; about 40% lost between 8 months and 11 years; V1 volume adult-sized at about 4 months | Huttenlocher & de Courten 1987 | strong |
| Prefrontal spines | childhood density 2–3 × adult; pruning into the third decade | Petanjek et al. 2011 (earlier report) | strong |
| Adult synapses per cortical neuron | about 7,000 (1.5–1.64 × 10^14 ÷ 21–23 × 10^9) | my calculation | moderate |
| Mouse neocortex, per neuron | 8,200; 7.2 × 10^8 synapses per mm³ | Schüz & Palm 1989 (abstract) | moderate |
| **Total synapses at birth** | **not measured**; my estimate about 0.5 × 10^14 | below | weak |
| **Total at the peak (about 2 years)** | **not measured**; my estimate about 2 × 10^14 | below | weak |

- **How the estimate is made** (weak): frontal density at birth is adult-like; cortical grey matter grows by 149% in
  the first year and 14% in the second (Knickmeyer et al. 2008), so grey matter at birth is about 1/2.8 of its size at
  2 years, which is close to the adult size. That gives about 0.35 × 1.5 × 10^14 ≈ 0.5 × 10^14 synapses at birth if
  density everywhere were adult-like (V1 is lower at birth, so this is an upper bound for V1). At 2 years, adult-sized
  grey matter at 1.2–1.5 × adult density gives 1.8–2.2 × 10^14.
- **Synapses per neuron** (weak, from the same estimate and 20.7 billion neocortical neurons): about 2,400 at birth,
  about 10,000 at 2 years, about 7,000 in adults. This matches the popular "about 2,500 per neuron at birth"; the
  popular "15,000 at age 2" is higher than this estimate. The popular pair comes from a 1997 *Time* article that
  attributes them to Huttenlocher's autopsy work ("about 2,500 synapses per neuron at birth" in one layer of visual
  cortex, "as many as 18,000" six months later, about 15,000 across the cortex at two; Nash 1997, full text of one
  page). The Huttenlocher abstracts read here give densities, not counts per neuron.
- **Formation rate.** Briefs from child-development organisations give "700 new neural connections every second"
  (an older Harvard Center on the Developing Child fact sheet, secondary), "700 to 1,000" (a Harvard-derived
  document, secondary) and "more than 1 million every second" (a later InBrief copy hosted by a state legislature,
  secondary; repeated by others without citation). The centre's current fact page states only that the early years
  are the most active period, with no number and no citation (landing page). No primary study was found. My estimate
  (weak): a net gain of about 1.3–1.7 × 10^14 cortical synapses over the first two years (6.3 × 10^7 s) is **about 2
  million per second net**; gross formation is higher because elimination runs at the same time. So "one million per
  second" has the right order of magnitude for the neocortex, while "700 per second" is wrong by three orders. The one
  measured per-second figure in the primate literature is a *loss*: about 5,000 synapses per second in both V1s of the
  macaque between 2.7 and 5 years (Bourgeois & Rakic 1993, abstract). (weak for the human rate; moderate for the
  macaque loss)
- **The popular "100 trillion to 1 quadrillion synapses"**: the neocortex holds about 0.15 quadrillion. The cerebellum
  adds synapses on 69 billion small granule cells, each with only a few input synapses, so the whole-brain total is
  probably a few times 10^14 [my inference], below a quadrillion. (weak)

### 1.5 Brain size and weight, 0–3 years

| Age | Brain weight, boys / girls (g) | Volume, % of adult | Source | Grade |
|---|---|---|---|---|
| Newborn | 380 / 360 | 36% at 2–4 weeks; about a third of elderly-adult volume at birth | Dekaban & Sadowsky 1978; Knickmeyer et al. 2008; Holland et al. 2014 | strong |
| 3 months | | just over half; growth about 1% a day at birth slowing to 0.4% a day by 3 months; +64% in 90 days | Holland et al. 2014 (87 infants, 211 scans) | moderate |
| 1 year | 970 / 940 | 72%; total volume +101% in the first year; grey matter +149%, white matter +11%, cerebellum +240% | Dekaban & Sadowsky 1978; Knickmeyer et al. 2008 | strong |
| 2 years | 1,120 / 1,040 | 83%; +15% in the second year; hippocampus +13% from 1 to 2 years | as above | strong |
| 3 years | 1,270 / 1,090 | | Dekaban & Sadowsky 1978 | strong |
| 19–21 years | 1,450 / 1,310 | 100% | Dekaban & Sadowsky 1978 | strong |

Dekaban & Sadowsky's table was read through a university teaching page (secondary). Knickmeyer et al. 2008 had 98
children, largely cross-sectional. Since neocortical neuron number does not change, the growth is synapses, dendrites,
glia and myelin. (strong)

### 1.6 Myelination order

- At birth myelin is absent except in the cerebellum and brainstem. Myelination starts in the cerebellum and internal
  capsule before 3 months, then the splenium of the corpus callosum and the optic radiations, then the occipital and
  parietal lobes and the body of the corpus callosum, then the genu; "the last regions to myelinate ... are the
  frontal and temporal lobes". Myelin water fraction rises steeply over the first 12–16 months and more slowly from 2
  to 5 years (Deoni et al. 2012, full text in part, citing post-mortem Yakovlev & Lecours 1967; the 2011 study of
  3–11-month-olds found the same sequence, abstract). (strong)
- The general rule from imaging reviews: sensory before motor, projection before association, posterior before
  anterior (Gilmore et al. review, secondary in a search summary); "sensory-motor regions develop early and quickly,
  whereas associative regions develop later and slowly" (Dubois et al. 2014, abstract). This is Flechsig's classic
  myelogenetic order (not read). By 9 months myelin is visible everywhere and near-adult in some regions (press
  release on Deoni et al. 2011). (strong)

### 1.7 Critical periods open and close up the hierarchy

- Synapse density peaks first in sensory cortex (auditory near 3 months, visual near 8 months) and last in prefrontal
  cortex (after 15 months), and elimination ends first in sensory cortex (1.4). (strong)
- In language, "the critical period for phonetic learning occurs prior to the end of the first year", while syntactic
  learning flourishes later; critical periods differ by level and their exact timing is not documented (Kuhl 2010,
  full text). Native vowel categories appear by 6 months, non-native consonant contrasts are lost between 6 and 12
  months (Kuhl et al. 1992; Werker & Tees 1984; both via docs/RESEARCH_STRUCTURE.md 2.4). Werker & Hensch 2015 frame
  speech perception within the critical-period model and discuss the biological triggers that open and close it
  (abstract); the cellular mechanisms (inhibition maturing, perineuronal nets and other brakes) are in
  docs/RESEARCH_STRUCTURE.md 2.4. (strong)
- Across the cortex, maturation and the closing of plasticity run from primary sensorimotor to transmodal association
  areas, which keep developing through childhood and adolescence (the sensorimotor–association axis; Sydnor et al.
  2021, abstract). (strong)

### 1.8 The parts that matter for us

| Part | Neurons | Notes | Source | Grade |
|---|---|---|---|---|
| Primary visual cortex (V1, area 17) | about 140 million per hemisphere (90–200 million) | huge spread between people; adult volume and surface by the end of the first year; no loss with age | Leuba & Kraftsik 1994 (abstract; number via BioNumbers) | moderate |
| V1, newer methods | human density 79,000 per mm³, 35% of macaque's; chimpanzee V1 737 million per hemisphere by isotropic fractionator | suggests the 1994 number may be low by a factor of up to 4 | Garcia-Marin et al. 2024 (abstract); Collins et al. 2016 (abstract) | weak for the human total |
| Primary auditory cortex (A1) | **no stereological total found** | A1 occupies nearly half of Heschl's gyrus; neuron number tracks its left–right volume asymmetry | Smiley et al. 2013 (abstract) | — |
| Superior temporal gyrus association cortex (BA22/TA) | 91 ± 15 million pyramidal neurons | 11 cases aged 4–48 years; no change with age; the abstract does not say whether per hemisphere | Barger, Sheley & Schumann 2015 (first page) | moderate |
| Hippocampus (one side, adults 47–85) | granule cells 15 million, hilus 2.0 million, CA3–2 2.7 million, CA1 16 million, subiculum 4.5 million (about 40 million) | 5 hippocampi | West & Gundersen 1990 (secondary, via a citing review and an excerpt) | moderate |

For comparison with the learner: the eye's 4,096 code units are at least 34,000 times fewer than the neurons of one
human V1; the ear's 16,000 sound-pattern units are about 5,700 times fewer than the pyramidal neurons of one superior
temporal association area. (weak; order of magnitude)

---

## 2. Scale across animals, and what each can do with sound, sight and words

### 2.1 Counts

| Animal | Neurons | Synapses | Source | Grade |
|---|---|---|---|---|
| *C. elegans* | 302 (hermaphrodite) | about 7,000 | White et al. 1986 (secondary, via a list) | strong |
| Fruit fly (adult brain) | 139,255 | 54.5 million (about 390 per neuron) | Dorkenwald et al. 2024 (earlier report, docs/FLY.md) | strong |
| Honeybee | about 960,000 ("fewer than a million") | about 10^9 (estimate) | Chittka & Niven 2009 press release; list citing Menzel & Giurfa (secondary) | moderate / weak for synapses |
| **This learner** | **about 30,000 units** | **about 5 × 10^7** | project | — |
| Mouse | 71 million (70.9 ± 10.4) | neocortex about 8 × 10^10 (7.2 × 10^8 per mm³ × 112 mm³) | Herculano-Houzel, Mota & Lent 2006; Schüz & Palm 1989 | strong / moderate |
| Mouse cortex | 14 million | | Herculano-Houzel et al. 2015 (secondary, via a list) | moderate |
| Zebra finch | 131 million; pallium 55 million | not counted | Olkowicz et al. 2016 (secondary, via a list citing the paper's table) | moderate |
| Zebra finch song nucleus HVC | not read; volume about 0.35 mm³ per side; RA-projecting neurons double in number over adulthood with song barely changing | | Walton, Pariser & Nottebohm 2012 (abstract); volume from a 2017 study (secondary) | weak |
| Rat | about 200 million; cortex 31 million | | Herculano-Houzel's counts (secondary, via a list) | moderate |
| Budgerigar | 322 million; pallium 149 million | not counted | Olkowicz et al. 2016 (secondary) | moderate |
| Cat | 1.2 billion; cortex 250 million | | Jardim-Messeder et al. 2017 | moderate |
| Dog | 1.8 and 2.6 billion; cortex 429 million (7.45 kg mixed breed) and 623 million (32 kg golden retriever) | | Jardim-Messeder et al. 2017 (full text; two dogs) | moderate |
| Grey parrot | 1.57 billion; pallium 850 million | | Olkowicz et al. 2016 (secondary) | moderate |
| Raven; blue-and-yellow macaw | 2.17 billion; 3.14 billion | | Olkowicz et al. 2016 (secondary) | moderate |
| Chimpanzee | about 28 billion (secondary); neocortex 3.71 billion in one hemisphere (about 7.4 billion for two) | | Collins et al. 2016 (abstract) | moderate |
| African elephant | 257 billion, 97.5% in the cerebellum; cortex 5.6 billion | | Herculano-Houzel et al. 2014 (abstract; one brain) | moderate |
| Long-finned pilot whale | neocortex 37.2 billion | | Mortensen et al. 2014 (abstract; 10 brains) | moderate |
| Human newborn | neocortex 20.7 billion; whole brain not counted | not counted (1.4) | Kjær et al. 2017 | moderate |
| Human adult | 86 billion; cortex 16 billion (19–23 billion neocortical by stereology) | neocortex 1.5 × 10^14 | 1.1, 1.4 | strong |

### 2.2 What each does with sound, sight and words

| Animal | Documented ability | Source | Grade |
|---|---|---|---|
| Fruit fly, honeybee | learn odours and visual patterns; bees solve visual categorisation and numerosity tasks with under a million neurons, and models suggest such tasks need few neurons | Chittka & Niven 2009 (abstract) | strong |
| Chinchilla | identification of a synthetic /da/–/ta/ voice-onset-time continuum with a boundary like humans' (1975); in later work the boundary shifted with place of articulation as it does in humans | Kuhl & Miller 1975 (secondary descriptions); Kuhl & Miller 1978 (listed only) | strong (classic, replicated) |
| Mouse | learned to discriminate consonants and generalised them to new vowel contexts and new speakers, "consistent with true category learning" | Saunders & Wehr 2019 (abstract) | moderate |
| Quail, rats, macaques, songbirds | learn phonetic categories | as listed by Saunders & Wehr 2019 (secondary) | moderate |
| Zebra finch | learns its tutor's song in juvenile life; categorised monosyllabic words by vowel and transferred the categories to new speakers of either sex (8 birds) | Ohms et al. 2010 (abstract) | moderate |
| Budgerigar | discriminates human vowels with fine formant sensitivity; perceives consonants categorically with boundaries roughly like humans' | Dooling and colleagues (secondary, via later papers) | moderate |
| Grey parrot ("Alex") | labels for about 50 objects, 7 colours, 5 shapes and quantities up to 6 (later 8); over 100 words | Pepperberg 1999 (secondary) | weak |
| Dog | ordinary dogs did **not** learn two toy names in 3 months of training (34 family dogs, against 6 that already knew names, found in 2 years of searching); "gifted word learners" learned up to 12 new names in a week and kept most for at least two months | Fugazza et al. 2021 and a 2021 follow-up in Royal Society Open Science (abstracts, search summaries) | moderate |
| Gifted dogs | learned new toy names by overhearing their owners, at about the level of 18–23-month-old children (7 of 10 dogs); ordinary Border collies did not | Dror et al. 2026 (press release) | weak |
| Bonobo ("Kanzi"), raised among humans with a lexigram keyboard | responded correctly to about 72–74% of 660 spoken English requests, against 65–66% for a 2-year-old girl; whether this shows grammar is disputed | Savage-Rumbaugh et al. 1993 (secondary; the two secondary accounts disagree slightly) | weak |
| Human infant | native vowel categories by 6 months; phonetic tuning before 12 months; prenatal learning of voice and prosody (5.2) | 1.7, 5.2 | strong |

- **Pattern** [my inference] (weak): speech-*sound* categories with human-like boundaries appear in every mammal and
  bird tested, from 10^7–10^8 neurons up (where counted; the chinchilla has not been counted); *mapping words to
  objects* has been shown only in animals with 10^8–10^9 pallial or cortical neurons, and even there only in rare
  individuals (gifted dogs, one trained parrot, one bonobo raised among humans). Neither ability has been reported for
  an animal at our learner's scale, but neither has been tested in flies or bees.

### 2.3 Does absolute neuron number track cognitive ability?

- **The argument.** Herculano-Houzel argues that cognitive ability is better predicted by the absolute number of
  cortical neurons than by brain size or encephalization; the human brain is a primate brain scaled up, with the
  neuron numbers expected for a primate of its brain size (Azevedo et al. 2009, full text; Herculano-Houzel 2012,
  abstract). Parrots and songbirds pack about twice as many neurons as primate brains of the same mass, mostly into the
  pallium, and a macaw has more forebrain neurons than a macaque (Olkowicz et al. 2016, abstract and press release).
  A golden retriever had more cortical neurons (627 million) than a lion (545 million) with a cortex twice as large,
  and a brown bear only as many as a cat (Jardim-Messeder et al. 2017, full text).
- **The best support.** Across 111 bird species, the number of pallial neurons is positively associated with
  innovation propensity, and pallial neurons are higher in brains large in both absolute and relative terms
  (Sol et al. 2022, full text of the first pages). Among primates, absolute brain size predicted cognitive ability
  best in a meta-analysis (Deaner et al. 2007, secondary in Herculano-Houzel 2012). (moderate)
- **The critics and counter-examples.**
  - The elephant has three times our neurons, but 97.5% are in the cerebellum and only 5.6 billion in the cortex
    (Herculano-Houzel et al. 2014): consistent with the argument only if one counts *cortical* neurons.
  - The long-finned pilot whale has 37.2 billion neocortical neurons, "almost twice as many as humans"; the authors
    conclude that the absolute number of neocortical neurons does not account for human abilities, at least against
    cetaceans (Mortensen et al. 2014, abstract).
  - Insects show categorisation, numerosity and attention with under a million neurons; bigger brains may be "bigger
    hard drives, not necessarily better processors": more replicated circuits, more detail, more storage (Chittka &
    Niven 2009, abstract and press release).
  - Within the argument's own data, two carnivores of similar cortex mass can differ almost twofold (raccoon 438
    million against cat 250 million), and the bear has as few cortical neurons as the cat with a cortex ten times
    larger (Jardim-Messeder et al. 2017). Neuron number is one factor among wiring, neuron size and development.
  - The cognitive measures are few and coarse (innovation counts from field reports, a handful of laboratory tasks), the
    samples small (one elephant, two dogs), and the relation is a correlation across species, not a manipulation.
- **Verdict** (moderate as a correlation within birds and primates; weak as a general law): more pallial or cortical
  neurons goes with more flexible behaviour, but it is not a law across all mammals, and it does not say what a
  *learner* gains from added units. For our question its use is as a bracket: the animals that do what we want
  (speech categories, object names) have 10^7–10^9 neurons in the relevant forebrain.

---

## 3. Does scale help learners with local rules?

### 3.1 Width in unsupervised and local-rule feature learners

| Study | Learner | What was varied | Result | Grade |
|---|---|---|---|---|
| Coates, Lee & Ng 2011 | k-means, sparse autoencoder, sparse RBM, Gaussian mixtures; one layer, then a linear classifier | features 100–1,600 (and 4,000), stride, receptive field, whitening | "large numbers of hidden nodes and dense feature extraction are critical"; k-means (triangle) 77.9% on CIFAR-10 with 1,600 features, 79.6% with 4,000; the choice of algorithm mattered less than these factors; advice: spend compute on smaller stride and more features | strong |
| Krotov & Hopfield 2019 | local competing hidden units (global inhibition, anti-Hebbian term), then a supervised top layer | fixed at 2,000 hidden units (no size sweep) | MNIST 98.48% (backprop, same architecture, about 98.5%); CIFAR-10 50.75% against 55.26% for backprop | strong (as a benchmark) |
| Illing, Gerstner & Brea 2019 | one hidden layer: random projections, random Gabor filters, PCA, ICA, sparse coding (local rules); readout by a local rule; also spiking with STDP | hidden size 100 to 5,000+; localized receptive fields | test error falls with hidden size for every method; above about 1,000 units sparse coding is "only marginally better" than fixed random Gabor filters; with 5,000 units and 10-pixel local fields: CIFAR-10 random Gabor 55.6%, ICA 53.9%, sparse coding 50.2%, random projections 52.0%, backprop 58.3%; MNIST 98.9% (random Gabor) against 98.8% (backprop); "the high dimensionality of the hidden layers is more important" than the learned features | strong |
| Journé et al. 2023 (SoftHebb) | Hebbian soft winner-take-all, convolutional, no feedback of any kind | width factor 1, 2, 4 per layer; depth 1–5 | widths 96 → 384 → 1,536 channels give CIFAR-10 80.3%; ImageNet 27.3% with 48 → … → 12,288 channels; **depth helps only if the layers widen**; one layer: SoftHebb 71.1% against random weights 63.9% and backprop 72.4%; fully connected stacking hurts (43.9% → 32.9%) | moderate |
| Ravichandran, Lansner & Herman 2024/25 (BCPNN) | Bayesian–Hebbian hypercolumns of competing minicolumns, structural plasticity choosing sparse inputs | hidden minicolumns, minicolumns per hypercolumn, fan-in | 400 × 100 = 40,000 hidden units with fan-in 78 of 784 input hypercolumns (10%): MNIST 98.6%, CIFAR-10 61.2%; error is U-shaped in fan-in and in minicolumns per hypercolumn | moderate |

### 3.2 Associative memory: capacity grows with size, per synapse it does not

- A Hopfield net stores about 0.15 N patterns (at about 1 bit in 200 retrieved wrong); a sparse distributed memory
  stores about 10% of its number of hard locations with exact addresses, and should be kept at 1–5% with noisy cues;
  "doubling the hardware doubles the number of words of a given size that can be stored" (Kanerva 1993, full text).
  (strong)
- For sparse patterns the capacity follows Tsodyks & Feigel'man: patterns ∝ C × N / (a |ln a|), with a the fraction of
  active units. A 2026 benchmark of seven local rules fitted C from 0.043 (plain Hebb) to 0.143–0.148 (Bayesian–Hebbian
  BCPNN rules), with the Bayesian–Hebbian rules best "in almost all different conditions"; the information stored per
  weight peaked below 1 bit (0.64), against about 5 bits a biological synapse can represent; the authors note that
  diluted connectivity in scaled-up networks would lower the capacity they measured (Lansner, Knoblauch, Ravichandran
  & Herman 2026, full text). (moderate)
- So for the association matrices, more units buy more storable associations almost linearly, provided the codes are
  sparse; the rule matters by a factor of about 3. (moderate)

### 3.3 What does not get better with size alone

- **The learning rule's advantage shrinks with width.** With enough units, fixed random features nearly match learned
  local features (Illing et al. 2019); scale then mostly buys dimensionality, not better features. (strong)
- **Depth without width fails** in SoftHebb; stacked fully connected Hebbian layers got worse (Journé et al. 2023).
  (moderate)
- **More inputs per unit is not monotonically better** (BCPNN's U-shaped fan-in; Ravichandran et al. 2024/25).
  (moderate)
- **Local learners fall behind on hard data at scale.** Target propagation and feedback alignment "perform
  significantly worse than BP" on CIFAR and ImageNet, especially with locally connected units; none scaled to ImageNet
  (Bartunov et al. 2018, abstract). The Hebbian results above also drop from 98–99% on MNIST to 50–80% on CIFAR-10 and
  27% on ImageNet. (strong)
- **Capacity per synapse stays below 1 bit** in every Hebbian rule benchmarked (3.2): a bigger memory stores more,
  it does not make each association better. (moderate)
- **Parameters already exceed experience.** The brain must fit about 10^14 connection weights in about 10^9 seconds
  of life (Hinton, talk slide, landing page): even a child has far more synapses than labelled moments, so scale does
  not substitute for experience or for a learning rule that uses unlabelled structure. (weak as a quotation; the
  arithmetic is strong)
- **Bigger brains as bigger hard drives** (Chittka & Niven 2009): more storage and detail, not necessarily new
  computations. (moderate)
- I found **no scaling-law study** (performance as a power law of size and data) for Hebbian or spiking learners
  trained with local rules only; the published spiking "scaling" work uses backpropagation. (weak; absence of
  evidence from a limited search)

---

## 4. How large plastic brain models run today

### 4.1 Simulations

| System | Neurons | Synapses | Plastic? | Hardware | Speed | Source | Grade |
|---|---|---|---|---|---|---|---|
| Thalamocortical model (Izhikevich & Edelman 2008) | 1 million multicompartment | about 0.5 × 10^9 | yes: dendritic STDP on excitatory synapses (GABAergic synapses non-plastic), short-term plasticity | 60 processors at 3 GHz, 1.5 GB each | 1 min per simulated second (60 × slower than real time) | full text (mirror) | strong |
| Cortical microcircuit (Potjans & Diesmann 2014) in GeNN (Knight & Nowotny 2018) | 77,169 | 0.3 × 10^9 | no | one Tesla V100 (16 GB, 900 GB/s); 3.1 GB of device memory used | "approaching 0.5 × real-time" (about 2 s per simulated second); even a 4 GB GTX 1050 Ti beat SpiNNaker | full text | strong |
| Balanced random network with STDP (GeNN, Knight & Nowotny 2018) | 112,500 | about 10,000 inputs per neuron (about 1.1 × 10^9, my product) | yes, excitatory STDP | fitted on a 12 GB card only after storing the non-plastic connections as a bitmask; ran on Tesla K40c (12 GB) and V100 (16 GB) | V100 "more than 10× faster" than a K40c on the plastic model; the K40c was 4 × faster than the original cluster (60 h per 1,000 s), so the V100 ran at roughly ≤ 5 s per simulated second (my derivation) | full text | moderate |
| Multi-area macaque cortex with procedural connectivity (Knight & Nowotny 2021) | 4.13 million | 24.2 × 10^9 | **no**: weights regenerated on every spike; stored format would need ≥ 5 B per synapse, over 100 GB | one Titan RTX (24 GB), 12 GB used (8.5 GB for delay buffers) | 7.7–8.4 min per simulated second, 30–35% faster than over 1,000 supercomputer nodes | full text (preprint) | strong |
| Whole fly brain, leaky integrate-and-fire (Shiu et al. 2024) | 127,400 | about 50 million | no | Brian2; "can run on a laptop" | 30 runs of 1 s per experiment; wall time not stated | full text (preprint methods); press release | moderate |
| Biophysical mouse cortex on Fugaku (Kuriyama et al., SC25, 2025) | about 9–10 million | 26 × 10^9 | not stated in the material read | full Fugaku (over 158,000 nodes, 7.6 million cores) | not reported in the material read | press release | weak |
| Human-scale cerebellum (Yamazaki/Yamaura et al. 2021) | 68 × 10^9 | 5.4 × 10^12 | not stated | K computer, 82,944 nodes | 578 × slower than real time | secondary (Zanichelli et al. 2025) | moderate |
| "Digital Twin Brain" (Lu et al. 2024) | 86 × 10^9 | 47.8 × 10^12 (about 1,000 inputs per cortical neuron) | no; parameters fitted to fMRI by data assimilation | 14,012 GPUs, 16 GB each | 65–119 × slower than real time | secondary (Zanichelli et al. 2025, and search summary of the paper) | moderate |
| Spaun (Eliasmith et al. 2012) | 2.5 million | not read | weights computed offline; "cannot learn new tasks" | cluster (not read) | about 2.5 h per simulated second (a course slide) | abstract; press; secondary | weak |

### 4.2 Neuromorphic systems

| System | Neurons | Synapses | Plastic? | Power, speed | Source | Grade |
|---|---|---|---|---|---|---|
| Intel Hala Point (2024; 1,152 Loihi 2 chips, 140,544 cores) | 1.15 × 10^9 | 128 × 10^9 | Loihi chips support on-chip learning rules (not checked for Hala Point) | 2,600 W maximum; runs its full capacity "20 times faster than a human brain" on spiking models (vendor claim) | press release | weak |
| SpiNNaker2 / SpiNNcloud, TU Dresden (2024–25; 35,000 chips, over 5 million cores) | "10 billion" (2024 fact sheet) | "10 billion" (same) | programmable | real-time, sub-millisecond latency (claim) | press release | weak |
| Darwin Monkey, Zhejiang (2025; 960 Darwin 3 chips) | over 2 × 10^9 | over 100 × 10^9 | not stated | about 2,000 W | press release | weak |
| IBM TrueNorth (2014), per chip | 1 million | 256 million | no | | secondary (Zanichelli et al. 2025) | moderate |

None of these has been shown to *learn* a perceptual task with plastic synapses at its full scale; the largest
published plastic simulations remain at 10^9 synapses or below (4.1). (weak; from what was read)

### 4.3 What one RTX 3070 (8 GB) and 14 GB of RAM can hold

The card: 8 GB GDDR6, 448 GB/s, 5,888 CUDA cores (NVIDIA specification and reviews; strong). The machine: 14 GB of
RAM, of which the running lives take about 7 GB (CLAUDE.md). Assume about 7 GB of the card and about 5 GB of RAM are
usable for synapses. All entries are my calculation (weak).

| Storage per synapse | Bytes | On the GPU (7 GB) | In RAM (5 GB) |
|---|---|---|---|
| dense block, 16-bit weight, no index (all-to-all between two populations) | 2 | 3.5 × 10^9 | 2.5 × 10^9 |
| dense block, 32-bit weight | 4 | 1.75 × 10^9 | 1.25 × 10^9 |
| sparse, 16-bit weight + 16-bit local index (fan-in source ≤ 65,536 units) | 4 | 1.75 × 10^9 | 1.25 × 10^9 |
| sparse, 16-bit weight + 8-bit delay + 16-bit index (GeNN's minimum for the macaque model) | 5 | 1.4 × 10^9 | 1.0 × 10^9 |
| sparse, 16-bit weight + 32-bit index | 6 | 1.2 × 10^9 | 0.8 × 10^9 |
| sparse, 32-bit weight + 32-bit index | 8 | 0.9 × 10^9 | 0.6 × 10^9 |
| add a 16-bit eligibility trace per synapse | +2 | | |
| add a transposed index for updates triggered by the postsynaptic side (as GeNN does for STDP) | +4 | | |
| static random synapses generated on the fly (procedural) | about 0 | limited by per-neuron state | |

- **So: about 1 × 10^9 plastic synapses** with an index format and a trace (6–10 B), up to 3.5 × 10^9 if the plastic
  parts are dense 16-bit blocks. Today's learner is 5 × 10^7: 20–70 times more fits. That is honeybee scale (about
  10^9), about 1% of a mouse neocortex (8 × 10^10), about 1/150,000 of a human neocortex. Measured cross-check: the
  GeNN microcircuit used 3.1 GB for 0.3 × 10^9 synapses including all other state, about 10 B per synapse in practice
  (Knight & Nowotny 2018). (weak)
- **Speed.** Plastic updates are limited by memory bandwidth, not arithmetic (Knight & Nowotny 2021 make the same point
  for spiking simulation). Reading index and weight and writing the weight back moves 6–10 B per synapse; a full sweep
  over 10^9 synapses moves 6–10 GB, 13–22 ms at the card's peak, about 20–40 ms in practice: **25–50 full plastic
  sweeps per second**. If only 2–5% of presynaptic units are active and updates are event-driven (as for a sparse
  code), the bytes moved fall 20–50-fold: **several hundred to about 1,000 updates per second** at 10^9 synapses. A
  spiking simulation at 0.1 ms resolution needs 10,000 steps per simulated second, which is why the spiking examples in
  4.1 run between 0.5 × and 500 × slower than real time; a rate-based learner with tens of updates per second of
  experience could run 10^9 plastic synapses at or faster than real time on this card. (weak)
- **RAM is a poor substitute**: a desktop's main memory typically delivers a few tens of GB/s, about a tenth of the
  card's bandwidth, and the lives already use half of it (weak; typical figure, not measured on this machine).
- **Procedural connectivity** fits a fixed random expansion of any size into almost no memory (24 billion synapses
  needed 12 GB of state on a 24 GB card, most of it delay buffers our learner does not have). The authors note that
  plastic weights "need to be stored in memory rather than generated procedurally", though connectivity could still be
  generated procedurally, "potentially halving the memory requirements" (Knight & Nowotny 2021, full text). (strong)

---

## 5. Growing slowly: developmental programmes that build big brains

### 5.1 Spontaneous activity before experience

- **Retina.** Before the eyes open, correlated bursts sweep across the retina (retinal waves) and are relayed to
  central visual targets; removing them disrupts eye-specific segregation and retinotopic refinement, and locally
  correlated spontaneous activity suffices for retinotopic refinement (reviews and studies seen in search summaries;
  Ackman, Burbridge & Crair 2012, secondary). Whether waves *instruct* eye-specific segregation or only permit it is
  debated (two opposing essays in Neural Development 2009, Feller for and Chalupa against, secondary). (strong that they
  refine maps; moderate on how)
- **Cochlea.** Before hearing begins, inner supporting cells release ATP that depolarises inner hair cells; their
  bursts excite spiral ganglion neurons and "pass through auditory centers of the brain"; in mice this starts at birth
  and follows a base-to-apex gradient, and it promotes cellular and synaptic refinement and the emergence of tonotopic
  maps (reviews by Wang & Bergles 2015 and Ceriani & Marcotti 2026, secondary through search summaries; Tritsch et
  al. 2007, listed only). (strong that it exists and refines; moderate on what it specifies)
- **The common point** [my inference]: maps (retinotopy, tonotopy) are laid down by internally generated, spatially
  correlated activity before structured input arrives, so the first plastic phase needs no data.

### 5.2 Prenatal hearing

- The fetus responds to sound from 19 weeks, first to 500 Hz tones, with responses to other frequencies (100 Hz to
  3,000 Hz tested) appearing later, up to 35 weeks (Hepper & Shahidullah 1994, abstract). The often quoted "blink-
  startle from 24–25 weeks, consistent from 28" (Birnholz & Benacerraf 1983) was not verified (listed only). (strong
  that hearing starts in the second half of gestation; moderate on the weeks)
- Newborns prefer their mother's voice: two-day-olds sucked more to hear it than another woman's voice (DeCasper & Fifer
  1980, secondary through later papers). (strong, replicated)
- Two-day-olds prefer their native language (Moon, Cooper & Fifer 1993, abstract-level); four-day-old French infants
  distinguish French from Russian but not English from Italian, from prosody (Mehler et al. 1988, abstract-level).
  (strong)
- French newborns cry with mostly rising melodies, German newborns with falling ones, matching the two languages'
  prosody (30 + 30 newborns, 2–5 days old; Mampe et al. 2009, abstract). The authors cannot exclude learning in the
  first days after birth. (moderate)
- A pseudoword ("tatata") played from week 29 of pregnancy produced specific brain mismatch responses at birth, absent
  in unexposed newborns (17 against 16; Partanen et al. 2013, abstract). (moderate)
- [my inference] The fetus learns voices and prosody from a low-frequency-weighted signal for about 3 months before
  birth; the baby stage starts with sound categories at the level of melody and voice already shaped.

### 5.3 Synapse overproduction, then activity-dependent pruning

Covered in docs/RESEARCH_STRUCTURE.md 1.1–1.3 and docs/PRUNING.md. In short: density rises to about 50% above adult,
sensory areas first, and falls by use over years to decades; overgrow-then-prune of Hebbian synapses under a resource
limit maximises memory in theory (Chechik et al. 1998), and a pruning rate that falls over time beats a constant one
(Navlakha et al. 2015) (earlier report; strong for the biology, moderate for the theory). Spines form in seconds,
become synapses in hours and stabilise over days if used (earlier report; strong).

### 5.4 Machine models that grow, and whether growing beats starting large

| Model | What grows, on what signal | Shown | Source | Grade |
|---|---|---|---|---|
| Cascade-correlation (Fahlman & Lebiere 1990) | a hidden unit when error stops falling | builds its own depth; stage-like development in models of children | earlier report | moderate |
| Growing neural gas (Fritzke 1995) | a unit every λ inputs where accumulated error is largest; edges age out | follows a distribution; needs a stop criterion | earlier report | moderate |
| Homeostatic structural plasticity (Butz & van Ooyen 2013) | synaptic elements grow below an activity set-point and retract above it | reproduces cortical reorganisation after retinal lesions | earlier report | moderate |
| Neurogenesis deep learning (Draelos et al. 2016/2017) | nodes added to an autoencoder's layers when reconstruction error on new data is high, with "intrinsic replay" of old classes | learned new classes (NIST SD19 letters after MNIST digits) "with minimal impairment of original representations" | abstract | moderate |
| "Starting small" (Elman 1993) and its test (Rohde & Plaut 1999; 2003) | limited memory early, more later | Rohde & Plaut: learning "does not depend on starting small", and such restrictions "hinder acquisition" once the language is more realistic | abstract; secondary | moderate |
| Growing deep networks during training (Yuan, Savarese & Maire 2023; others) | width added by function-preserving steps | "comparable or better accuracy than training large fixed-size models" with a fraction of the compute | abstract (search summary) | weak |
| Growth with reduced exposure (FRAGrow 2024) | progressive growth | saves time, but a significant accuracy decline on ImageNet | search summary | weak |
| Critical periods in deep networks (Achille, Rovere & Soatto 2019) | — | a blur deficit early in training causes a permanent loss; the same deficit later does not | abstract | moderate |
| Loss of plasticity (Dohare et al. 2024) | small fractions of little-used units re-initialised ("continual backpropagation") | standard networks trained on a long series of tasks end up no better than a shallow network; injecting fresh units keeps plasticity | abstract | strong |

- **Verdict** (moderate): I found no demonstration that a network grown from small to large *ends* better than one
  started at the final size, with local rules or with backpropagation. What growth buys is compute (train small
  first), room for new material without overwriting old (neurogenesis models, continual learning), and protection from
  lost plasticity (fresh units). Early conditions do leave permanent marks in both brains and networks (Achille et al.
  2019), so what a growing learner sees first matters.
- **Biology does not grow neurons at the baby stage either** (1.1–1.2): the cortex starts with its full set of
  neurons; it grows connections, overproduces them and prunes them; only the cerebellar and dentate granule cells
  (and, in rodents, the olfactory bulb) are still being added. (strong)

---

## What this means for a learner like ours

1. **Size is a real gap but not the first one.** The learner is fly-sized in synapses; every counted animal shown to
   form speech-sound categories has at least 10^7 neurons, and every one shown to map words to objects has 10^8–10^9
   in the forebrain. But the gap to an infant is about 6 orders of magnitude and cannot be closed on this desktop; the
   reachable step is 20–70 times (about 10^9 plastic synapses, bee scale). Treat size as one lever among several.
   (weak)
2. **Copy the baby stage's shape, not its size:** many units, sparse connections at first (roughly a third of the
   adult number, by the estimate in 1.4), connections that grow by use, overshoot, and are pruned, sensory stages
   first and association later. This is what biology does at birth; "start with few units and add neurons" is not,
   except for granule-cell layers. (strong for the biology; the transfer is my inference)
3. **Spend extra size where local learning benefits from it.** Widening the first expansion layers (ear and eye codes)
   helps through dimensionality, and fixed random or procedurally generated expansions get most of that benefit at no
   memory cost; widening the association memories buys capacity almost linearly with sparse codes. Depth helps only if
   each stage is wider than the last. (moderate)
4. **Keep fan-in sparse and let it be selected.** More inputs per unit is not monotonically better (BCPNN's U-shape);
   a structural rule that swaps weak inputs for unused ones, as in 5.4 and docs/RESEARCH_STRUCTURE.md, fits both the
   biology and the hardware (sparse storage at 4–8 B per synapse). (moderate)
5. **Give the learner a time before the world:** spontaneous correlated activity in the cochlea and the eye to lay
   down maps, and a "womb" period of low-frequency speech (voices and melody, not words) before the baby stage. Both
   are well established in biology; whether they help the learner is untested here. (strong for biology; weak for us)
6. **Let plasticity close up the hierarchy.** Lower stages settle first (sensory critical periods close early; their
   myelin comes first), association stays plastic longest. A learner that keeps every stage equally plastic forever
   misses this ordering. (strong for biology)
7. **Grow slowly only if growth has a signal.** Growing from small to large has not beaten starting large; if units
   are added, add them where input is poorly covered (reconstruction error, mismatch), and keep a reserve of fresh,
   highly plastic units as the dentate gyrus and the continual-learning results suggest. (moderate)
8. **Scale needs experience to match.** Even a child has about 10^5 synapses per second of life; a 20–70-fold larger
   learner needs a correspondingly longer and richer childhood (docs/RESEARCH_CHILDHOOD_INPUT.md), not just more
   memory. (weak)

---

## Not verified, left out, or uncertain

- No direct count exists of total synapses in the infant brain, or of synapses per neuron at any infant age; the
  numbers in 1.4 are my estimates from density and volume.
- The "1 million connections per second" and "2,500 → 15,000 synapses per neuron" figures have no primary source that
  I could find.
- Human A1 neuron number: no stereological total found. Human V1 counts differ by up to a factor of 4 between older
  density-times-volume estimates and newer isotropic-fractionator work in apes.
- Bird neuron numbers (zebra finch, budgerigar, grey parrot, raven, macaw) were read from a list that cites the table
  of Olkowicz et al. 2016, not from the table itself (the paper's pages were blocked). HVC neuron counts were not
  found.
- Run times for the fly model, the Fugaku mouse cortex and Spaun were not in the primary material read; the Spaun
  figure is from a course slide.
- Neuromorphic system capacities are vendor or university claims; none was checked against an independent
  benchmark of learning at full scale.
- Not read: Huttenlocher 1990 (no numbers in the abstract), Shankle et al. 1998 (an older claim that cortical neuron
  numbers rise after birth), Werker & Tees 1984, Birnholz & Benacerraf 1983, Tritsch et al. 2007, Ackman et al. 2012,
  Moreno-Jiménez et al. 2019, Net2Net and other growth papers beyond their summaries, Kaplan/Hoffmann scaling laws
  (backpropagation only, left out).
- The comparison of learner "units" with neurons is loose throughout.

## References

- Abitz M, Nielsen RD, Jones EG, Laursen H, Graem N, Pakkenberg B (2007). Excess of neurons in the human newborn
  mediodorsal thalamus compared with that of the adult. Cereb Cortex. **abstract**
- Ackman JB, Burbridge TJ, Crair MC (2012). Retinal waves coordinate patterned activity throughout the developing
  visual system. Nature 490. **secondary** (reviews citing it)
- Achille A, Rovere M, Soatto S (2019). Critical learning periods in deep networks. ICLR. **abstract**
- Azevedo FAC, Carvalho LRB, Grinberg LT, et al., Herculano-Houzel S (2009). Equal numbers of neuronal and nonneuronal
  cells make the human brain an isometrically scaled-up primate brain. J Comp Neurol 513:532–541. **full text**
  (pages 1–5, including Figure 2)
- Bandeira F, Lent R, Herculano-Houzel S (2009). Changing numbers of neuronal and non-neuronal cells underlie postnatal
  brain growth in the rat. PNAS 106:14108. **full text** (through a page-reading tool)
- Barger N, Sheley MF, Schumann CM (2015). Stereological study of pyramidal neurons in the human superior temporal
  gyrus from childhood to adulthood. J Comp Neurol 523:1054–1072. **abstract** (first page)
- Bartunov S, Santoro A, Richards BA, Marris L, Hinton GE, Lillicrap TP (2018). Assessing the scalability of
  biologically-motivated deep learning algorithms and architectures. NeurIPS. **abstract**
- Bhardwaj RD, et al. (2006). Neocortical neurogenesis in humans is restricted to development. PNAS 103:12564.
  **earlier report**
- Birnholz JC, Benacerraf BR (1983). The development of human fetal hearing. Science 222:516. **listed only**
- Bourgeois JP, Rakic P (1993). Changes of synaptic density in the primary visual cortex of the macaque monkey from
  fetal to adult stage. J Neurosci 13:2801. **abstract** (also earlier report)
- Butz M, van Ooyen A (2013). PLoS Comput Biol 9:e1003259. **earlier report**
- Ceriani F, Marcotti W (2026). Review of spontaneous activity in the developing cochlea. J Assoc Res Otolaryngol.
  **secondary** (search summary)
- Chechik G, Meilijson I, Ruppin E (1998). Synaptic pruning in development. Neural Comput. **earlier report**
- Chittka L, Niven J (2009). Are bigger brains better? Curr Biol 19:R995–R1008. **abstract**; **press release**
  (Queen Mary University of London)
- Coates A, Lee H, Ng AY (2011). An analysis of single-layer networks in unsupervised feature learning. AISTATS,
  JMLR W&CP 15:215. **full text**
- Collins CE, Turner EC, Sawyer EK, et al., Kaas JH (2016). Cortical cell and neuron density estimates in one
  chimpanzee hemisphere. PNAS 113:740–745. **abstract**
- Deaner RO, Isler K, Burkart J, van Schaik C (2007). Overall brain size, and not encephalization quotient, best
  predicts cognitive ability across non-human primates. Brain Behav Evol. **secondary** (Herculano-Houzel 2012)
- DeCasper AJ, Fifer WP (1980). Of human bonding: newborns prefer their mothers' voices. Science.
  **secondary** (later papers describing it)
- Dekaban AS, Sadowsky D (1978). Changes in brain weights during the span of human life. Ann Neurol 4:345–356.
  **secondary** (table on a University of Washington teaching page)
- Deoni SCL, Mercure E, Blasi A, et al. (2011). Mapping infant brain myelination with magnetic resonance imaging. J
  Neurosci 31:784–791. **abstract**; **press release** (King's College London)
- Deoni SCL, Dean DC, O'Muircheartaigh J, Dirks H, Jerskey BA (2012). Investigating white matter development in infancy
  and early childhood using myelin water fraction and relaxation time mapping. NeuroImage 63:1038. **full text** (first
  part)
- Dohare S, Hernandez-Garcia JF, Lan Q, Rahman P, Mahmood AR, Sutton RS (2024). Loss of plasticity in deep continual
  learning. Nature. **abstract** (reprint and preprint)
- Dorkenwald S, et al. (2024). Neuronal wiring diagram of an adult brain. Nature. **earlier report**
  (docs/FLY.md)
- Draelos TJ, Miner NE, Lamb CC, et al., Aimone JB (2016/2017). Neurogenesis deep learning. arXiv 1612.03770;
  conference version 2017 (Sandia listing). **abstract**
- Dror S, et al. (2026). Science (gifted word learner dogs learn new labels by overhearing). **press release** (NPR,
  AAAS, Vetmeduni Vienna)
- Dubois J, Dehaene-Lambertz G, Kulikova S, Poupon C, Hüppi PS, Hertz-Pannier L (2014). The early development of brain
  white matter. Neuroscience 276:48–71. **abstract**
- Eliasmith C, Stewart TC, Choo X, et al. (2012). A large-scale model of the functioning brain. Science.
  **abstract**; **press release** (IEEE Spectrum, University of Waterloo); run time **secondary** (University of Miami
  course slide)
- Fahlman SE, Lebiere C (1990). The cascade-correlation learning architecture. NIPS 2. **earlier report**
- Feller MB (2009) and Chalupa LM (2009). Opposing essays on whether retinal waves instruct eye-specific
  retinogeniculate segregation. Neural Dev 4. **secondary**
- FRAGrow (2024). arXiv 2401.03104 (title not read). **secondary** (search summary)
- Friede RL (1973). Dating the development of human cerebellum. Acta Neuropathol. **listed only**
- Fritzke B (1995). A growing neural gas network learns topologies. NIPS 7. **earlier report**
- Fugazza C, et al. (2021). Object-name learning in typical and gifted word learner dogs, 34 naive and 6
  knowledgeable dogs. Sci Rep 11. **abstract**; follow-up in R Soc Open Sci (2021) **abstract** (search summary)
- Garcia-Marin V, Kelly JG, Hawken MJ (2024). Neuronal composition of processing modules in human V1. Cereb Cortex 34.
  **abstract**
- Gilmore JH, Knickmeyer RC, Gao W (2018). Imaging structural and functional brain development in early childhood. Nat
  Rev Neurosci. **secondary** (search summary)
- Hepper PG, Shahidullah BS (1994). Development of fetal hearing. Arch Dis Child 71:F81–F87. **abstract**
- Herculano-Houzel S, Mota B, Lent R (2006). Cellular scaling rules for rodent brains. PNAS 103:12138. **abstract**
  (table excerpt)
- Herculano-Houzel S (2012). The remarkable, yet not extraordinary, human brain as a scaled-up primate brain and its
  associated cost. PNAS 109 Suppl 1. **abstract**
- Herculano-Houzel S, Avelino-de-Souza K, Neves K, et al. (2014). The elephant brain in numbers. Front Neuroanat 8:46.
  **abstract**
- Herculano-Houzel S, et al. (2015). Mouse and rat cortical neuron counts. **secondary** (Wikipedia list)
- Hinton G. Talk slide ("fit about 10^14 connection weights in only about 10^9 seconds"), University of Toronto.
  **landing page**
- Holland D, Chang L, Ernst TM, et al. (2014). Structural growth trajectories and rates of change in the first 3 months
  of infant brain development. JAMA Neurol 71(10). **abstract**
- Huttenlocher PR (1979). Synaptic density in human frontal cortex — developmental changes and effects of aging.
  Brain Res. **earlier report**
- Huttenlocher PR, de Courten C (1987). The development of synapses in striate cortex of man. Hum Neurobiol 6.
  **abstract**
- Huttenlocher PR, Dabholkar AS (1997). Regional differences in synaptogenesis in human cerebral cortex. J Comp Neurol.
  **abstract**
- Illing B, Gerstner W, Brea J (2019). Biologically plausible deep learning — but how far can we go with shallow
  networks? Neural Netw 118:90–101. **full text**
- Intel (2024). Intel builds world's largest neuromorphic system (Hala Point). **press release**
- Izhikevich EM, Edelman GM (2008). Large-scale model of mammalian thalamocortical systems. PNAS 105:3593. **full text**
  (mirror copy)
- Jardim-Messeder D, Lambert K, Noctor S, et al., Herculano-Houzel S (2017). Dogs have the most neurons, though not the
  largest brain. Front Neuroanat 11:118. **full text**
- Journé A, Rodriguez HG, Guo Q, Moraitis T (2023). Hebbian deep learning without feedback. ICLR. **full text**
  (through ar5iv)
- Kanerva P (1993). Sparse distributed memory and related models. In Hassoun MH (ed.), Associative Neural Memories,
  pp. 50–76. Oxford University Press. **full text**
- Kjær M, Fabricius K, Sigaard RK, Pakkenberg B (2017). Neocortical development in brain of young children — a
  stereological study. Cereb Cortex 27:5477–5484. **abstract** (through a page-reading tool)
- Knickmeyer RC, Gouttard S, Kang C, et al., Gilmore JH (2008). A structural MRI study of human brain development from
  birth to 2 years. J Neurosci 28:12176. **full text** (abstract and results, through a page-reading tool)
- Knight JC, Nowotny T (2018). GPUs outperform current HPC and neuromorphic solutions in terms of speed and energy
  when simulating a highly-connected cortical model. Front Neurosci 12:941. **full text**
- Knight JC, Nowotny T (2021). Larger GPU-accelerated brain simulations with procedural connectivity. Nat Comput Sci
  1. **full text** (bioRxiv preprint)
- Krotov D, Hopfield JJ (2019). Unsupervised learning by competing hidden units. PNAS 116:7723. **full text** (arXiv
  version through ar5iv)
- Kuhl PK (2010). Brain mechanisms in early language acquisition. Neuron 67. **full text** (part)
- Kuhl PK, Miller JD (1975). Speech perception by the chinchilla: voiced-voiceless distinction in alveolar plosive
  consonants. Science 190:69–72. **secondary** (bibliographic records and later descriptions)
- Kuhl PK, Miller JD (1978). Speech perception by the chinchilla: identification functions for synthetic VOT stimuli.
  J Acoust Soc Am. **listed only**
- Kuriyama R, et al. (2025). Whole mouse cortex simulation on Fugaku. SC25. **press release** (Allen Institute,
  University of Electro-Communications)
- Lansner A, Knoblauch A, Ravichandran NB, Herman P (2026). Benchmarking local Hebbian learning rules for memory
  storage and prototype extraction. Cognitive Computation; arXiv 2605.01074. **full text**
- Lansner A, Ravichandran NB, Herman P (2023/2025). Benchmarking Hebbian learning rules for associative memory. arXiv
  2401.00335. **abstract**
- Leuba G, Kraftsik R (1994). Changes in volume, surface estimate, three-dimensional shape and total number of neurons
  of the human primary visual cortex from midgestation until old age. Anat Embryol 190:351–366. **abstract**; number
  **secondary** (BioNumbers 105617)
- Lu W, et al., Feng J (2024). Simulation and assimilation of the digital human brain. Nat Comput Sci 4:890–898.
  **secondary** (Zanichelli et al. 2025; search summary)
- Mampe B, Friederici AD, Christophe A, Wermke K (2009). Newborns' cry melody is shaped by their native language. Curr
  Biol 19:1994–1997. **abstract**
- Mehler J, Jusczyk P, Lambertz G, Halsted N, Bertoncini J, Amiel-Tison C (1988). A precursor of language acquisition
  in young infants. Cognition 29. **abstract** (as quoted in later reviews)
- Menzel R, Giurfa M (2001). Cognitive architecture of a mini-brain: the honeybee. Trends Cogn Sci. **secondary**
  (honeybee counts via a list)
- Moon C, Cooper RP, Fifer WP (1993). Two-day-olds prefer their native language. Infant Behav Dev 16:495–500.
  **abstract** (as quoted in later reviews)
- Moreno-Jiménez EP, et al. (2019). Adult hippocampal neurogenesis is abundant in neurologically healthy subjects.
  Nat Med. **listed only**
- Mortensen HS, Pakkenberg B, Dam M, et al. (2014). Quantitative relationships in delphinid neocortex. Front Neuroanat
  8:132. **abstract**
- Nash JM (1997). Fertile minds. Time, 3 February 1997. **full text** (one page)
- Navlakha S, Barth AL, Bar-Joseph Z (2015). Decreasing-rate pruning optimizes the construction of efficient and
  robust distributed networks. PLoS Comput Biol. **earlier report**
- NVIDIA. GeForce RTX 3070 specifications; reviews (448 GB/s). **landing page**
- Ohms VR, Gill A, Van Heijningen CAA, Beckers GJL, ten Cate C (2010). Zebra finches exhibit speaker-independent
  phonetic perception of human speech. Proc R Soc B 277:1003–1009. **abstract**
- Olkowicz S, Kocourek M, Lučan RK, Porteš M, Fitch WT, Herculano-Houzel S, Němec P (2016). Birds have primate-like
  numbers of neurons in the forebrain. PNAS 113. **abstract**; **press release**; species numbers **secondary**
  (Wikipedia list of animals by number of neurons, citing the paper)
- Pakkenberg B, Gundersen HJG (1997). Neocortical neuron number in humans: effect of sex and age. J Comp Neurol
  384:312–320. **abstract** (as quoted)
- Pakkenberg B, Pelvig D, Marner L, et al. (2003). Aging and the human neocortex. Exp Gerontol 38:95–99. **abstract**
- Partanen E, Kujala T, Näätänen R, Liitola A, Sambeth A, Huotilainen M (2013). Learning-induced neural plasticity of
  speech processing before birth. PNAS 110. **abstract**
- Pepperberg IM (1999). The Alex Studies. Harvard University Press. **secondary** (Wikipedia, Scientific American)
- Petanjek Z, et al. (2011). Extraordinary neoteny of synaptic spines in the human prefrontal cortex. PNAS 108.
  **earlier report**
- Rakic P, Sidman RL (1970). Histogenesis of cortical layers in human cerebellum. J Comp Neurol 139:473–500.
  **abstract**
- Ravichandran NB, Lansner A, Herman P (2024/2025). Unsupervised representation learning with Hebbian synaptic and
  structural plasticity in brain-like feedforward neural networks. arXiv 2406.04733. **full text**
- Rohde DLT, Plaut DC (1999). Language acquisition in the absence of explicit negative evidence: how important is
  starting small? Cognition 72. **abstract**; Rohde & Plaut (2003) "Less is less" chapter **secondary**
- Savage-Rumbaugh ES, et al. (1993). Language comprehension in ape and child. Monogr Soc Res Child Dev 58(3–4).
  **secondary** (Britannica; Wikipedia; Schoenemann 2022)
- Saunders JL, Wehr M (2019). Mice can learn phonetic categories. J Acoust Soc Am 145:1168–1177. **abstract**
- Schüz A, Palm G (1989). Density of neurons and synapses in the cerebral cortex of the mouse. J Comp Neurol 286.
  **abstract** (as quoted by BioNumbers and PubMed)
- Shiu PK, et al. (2024). A Drosophila computational brain model reveals sensorimotor processing. Nature 634:210.
  **full text** (bioRxiv preprint, methods); **press release** (UC Berkeley)
- Smiley JF, et al. (2013). Hemispheric asymmetry of primary auditory cortex and Heschl's gyrus in schizophrenia and
  nonpsychiatric brains. Psychiatry Res. **abstract**
- Sol D, Olkowicz S, Sayol F, et al., Němec P (2022). Neuron numbers link innovativeness with both absolute and
  relative brain size in birds. Nat Ecol Evol 6. **full text** (first pages)
- Sorrells SF, et al. (2018). Human hippocampal neurogenesis drops sharply in children to undetectable levels in
  adults. Nature 555. **abstract**
- Southwell DG, et al. (2012). Intrinsically determined cell death of developing cortical interneurons. Nature
  491:109–113. **abstract**
- Sydnor VJ, et al. (2021). Neurodevelopment of the association cortices. Neuron 109:2820–2846. **abstract**
- Tang Y, Nyengaard JR, De Groot DMG, Gundersen HJG (2001). Total regional and global number of synapses in the human
  brain neocortex. Synapse 41. **abstract**
- Tritsch NX, Yi E, Gale JE, Glowatzki E, Bergles DE (2007). The origin of spontaneous activity in the developing
  auditory system. Nature 450. **listed only**
- TU Dresden (2024, 2025). SpiNNcloud fact sheet and launch. **press release**
- Walton C, Pariser E, Nottebohm F (2012). The zebra finch paradox: song is little changed, but number of neurons
  doubles. J Neurosci 32:761–774. **abstract**
- Wang HC, Bergles DE (2015). Spontaneous activity in the developing auditory system. Cell Tissue Res. **secondary**
  (search summary)
- Werker JF, Hensch TK (2015). Critical periods in speech perception: new directions. Annu Rev Psychol 66:173–196.
  **abstract**
- West MJ, Gundersen HJG (1990). Unbiased stereological estimation of the number of neurons in the human hippocampus.
  J Comp Neurol 296. **secondary** (citing review and excerpt)
- White JG, Southgate E, Thomson JN, Brenner S (1986). The structure of the nervous system of C. elegans. Phil Trans R
  Soc B 314. **secondary** (Wikipedia list)
- Yamazaki T, et al. (2021); Yamaura H, et al. Human-scale cerebellum simulation on the K computer. **secondary**
  (Zanichelli et al. 2025)
- Yuan X, Savarese P, Maire M (2023). Accelerated training via incrementally growing neural networks using variance
  transfer and learning rate adaptation. NeurIPS. **abstract** (search summary)
- Zanichelli N, Schons M, Freeman I, Shiu P, Arkhipov A (2025). State of Brain Emulation Report 2025. arXiv
  2510.15745. **full text** (simulation and hardware sections)
- Zhejiang University (2025). Darwin Monkey. **press release**
- Harvard Center on the Developing Child: InBrief copy (state legislature), Harvard-derived fact sheets, and the
  current "fast facts" page. **secondary** and **landing page**
