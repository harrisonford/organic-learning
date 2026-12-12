# The birth and death of neurons: what the animals do, and what this head lacks

Opened 2026-12-12 on Kris's direction: *the birth of neurons is to be part of the model* (docs/LOOP.md, that day). Until
now every head here is born with all its cells and only its synapses change; the hunter's 214 cells beyond the
stage-1 head's 244 were added by hand between stages, as a larger species is larger. This file holds what the
sources say, how each was read ([O] opened: full text or abstract; [S] a search snippet; [M] the search agent's
memory, not checked), what follows for the model, and the probes with their statements. The earlier survey of
structural change (docs/RESEARCH_STRUCTURE.md, 2026-11-28) covers mammals, songbirds and the fly's mushroom body.

## 1. How many neurons an animal is born with, how many are added, how many die (search of 2026-12-12 17:27; an agent, generic queries)

| animal | neurons at birth or hatching | adult | added after birth | die in development |
|---|---|---|---|---|
| *C. elegans*, hermaphrodite | 222 | 302 | 80 | 131 cells of 1,090 (113 in the embryo) |
| *C. elegans*, male | about 224 (reckoned) | 385 | about 161 | 111 in the embryo |
| zebrafish | about 78,000 at 7 days | about 10 million brain cells | a hundredfold | mapped by place; the share is not known |
| fruit fly | 3,016 (brain, 6-hour larva) | 139,255 (brain) | over nine tenths of the adult's cells | extensive; no one count found |

**The worm.**
- It hatches with 202 somatic and 20 pharyngeal neurons and adds 80 (WormAtlas [O]; Sulston & Horvitz 1977, timings
  through WormAtlas [O]). Born after hatching: in mid L1 a few sensory and interneurons (AQR, PQR, AVM, PVM, SDQ,
  PVW); **in late L1 the ventral cord's motor neurons (AS, VA, VB, VC, VD: 53 cells)** and a few more; in L2 PDE,
  PVD, PVN, RMF; in L3 one by transdifferentiation. Most of what is added is motor.
- Death is by lineage, not by competition: "During embryogenesis 671 cells are generated; in the hermaphrodite 113
  of these (in the male 111) undergo programmed death" (Sulston et al. 1983 [O]); 131 of 1,090 in all [S].
- The wiring across eight ages (Witvliet et al. 2021, Nature [O]; the brain only): "At birth, the brain's 204 cells
  were interconnected by ~1300 synapses among ~800 connections"; synapses "increased 6-fold (~1300 at birth to
  ~8000 in adults)"; the neurites grow fivefold and keep their geometry. The contacts at birth are a "constant
  scaffold", and "the larger the physical contact, the greater the probability of a new connection". "~4500 new
  synapses strengthened most connections that were present at birth", some 1,200 made new connections;
  "synaptic connections are rarely removed". Stable and variable connections are each some 43% of the adult's,
  the developmentally changing ones 14%; the stable ones carry 72% of the synapses. The core of interneurons is
  stable; the sensory and motor paths are what is remade. How the neurons born after hatching choose their
  partners is not given (they were left out of the classification).
- Whole-animal maps (Cook et al. 2019 [S]): 4,887 chemical and 1,447 gap-junction edges in the hermaphrodite.

**The fish.**
- The larva: 78,049 +- 5,742 neurons at 168 hours, by stereology (Hill et al. 2003 [O]); "about 100,000" is that
  number rounded up. One tectum: 5,793 +- 202 neurons at 5 to 7 days (Förster et al. 2020 [S]). The adult's some
  ten million are cells, not neurons (Hinsch & Zupanc 2007 [O]: 6,000 new cells each half hour, "roughly 0.06%
  of the total number of brain cells"; some 46% of new cells persist beyond 446 days, about half of them neurons).
- Where the new ones go: the retina adds rings all round its margin; the tectum adds crescents from a germinal zone
  on the caudal two thirds of its rim (Raymond & Easter 1983 [O], goldfish; slow progenitors feeding fast ones at
  the tectal margin: Recher et al. 2013 [O]). The two sheets grow unlike each other, so "retinotectal terminals
  must continually move" to stay in register (Raymond & Easter [O]); how they do it is not known (Cerveny et al.
  2012 [O]).
- How a newborn tectal neuron joins (Boulanger-Weill et al. 2017, Curr Biol [O]): "the maturation of newborn
  neurons is a 4-day process". Day 1: spontaneous activity only. Day 2: weak, variable answers to sight. Day 3:
  grown dendrites. Day 4: grown receptive fields, direction still weakly told, its activity tied to that of the
  grown neurons beside it. Without the eye it joins poorly. It is pushed along the sheet by the newer ones.
- Experience decides survival, not birth (Hall & Tropepe 2018, J Neurosci [O]): dim rearing had "no significant
  effect" on how many are born and cut how many survive, "only when visual experience was restricted for the first
  5 d following new neuron generation"; BDNF made up the loss.
- Death: "transient high rates of cell death" structure by structure from 12 to 96 hours (Cole & Ross 2001 [O]);
  no share for the whole brain.

**The fly.** The 6-hour larva's brain: "480 input neurons and 2536 differentiated brain neurons (3016 neurons total)",
548,000 synapses (Winding et al. 2023 [O]); the adult's: 139,255 neurons, 54.5 million synapses (Dorkenwald et al.
2024 [O]). "Neurons produced during the larval stage account for more than 90% of the cells found in the ventral
CNS of the adult" (Truman & Bate 1988 [O]); they wait and wire at metamorphosis. Death "occurs continuously
throughout insect neurogenesis and happens soon after neurons are born", often a whole half-lineage (Pop et al.
2020 [O], abstract).

**Vertebrates in general** ([M]: not opened in this search): about half of the neurons of many populations die as
they connect (Hamburger & Levi-Montalcini 1949; Oppenheim 1991); survival follows the target's size and its
limited trophic factor, and afferent input; adult-born neurons (olfactory bulb, dentate gyrus, the songbird's
HVC) are made in excess and about half die within weeks unless used. docs/RESEARCH_STRUCTURE.md section 1.5 has
these with their sources.

**Established**: the worm's counts and its deaths fixed by lineage; its wiring grows by strengthening a scaffold of
contacts, with little removal; fish add neurons at the margins of the retina and the tectum for life; a newborn
tectal neuron is tuned in about four days and needs the eye; light decides which survive, not how many are born.
**Not established**: the share of a larval fish's neurons that die; how the retina's terminals shift; how the
worm's late-born neurons pick their partners.

**What this head has and lacks, set beside it.**
| the animals | this head |
|---|---|
| born with a part of their neurons (the worm 222 of 302; the fish a hundredth) | born with all of them |
| neurons added in a known place and order (the worm's motor neurons late; the fish at the sheets' margins) | none added in a life; parts added by hand between stages |
| a newborn neuron is silent to the senses, then weak and variable, then tuned beside its neighbours (four days) | every cell answers from its first step |
| survival decided by use within a window; half die in many populations | no cell dies (one optional route prunes synapses) |
| synapses multiply sixfold on a scaffold present at birth, rarely removed | synapses change strength; the count is fixed |

## 2. Do more neurons make movement smoother or finer, and by what (search of 2026-12-12 17:29; an agent, generic queries)

**Asked by Kris**: would more neurons make the stage-2 or stage-1 robot more fluid?
- **The fast, coarse circuits are born first; slower, finer ones are added later, beside them** (larval zebrafish).
  McLean & Fetcho 2009 (J Neurosci [O]): "the neurons driving the fastest, most powerful swimming in larvae develop
  first"; "increasingly slower ones are layered on ventrally during development" (fast about 60 Hz, slow under 40
  Hz; the slow circuit's cells appear only by day 3). Fetcho & McLean 2010 [O]: "the fast networks differentiate
  first, and the slow ones last." Pujala & Koyama 2019 (eLife [O]): early-born hindbrain cells are "recruited
  during the crude forms of locomotion (escapes and struggles)", late-born ones during "refined locomotion that
  appears later"; taking out the early-born cut the escape's bend, taking out the late-born cut the slow
  spontaneous swims and not the escape (ten fish a group); new axons are "continually layered laterally to
  existing neuropil." McLean et al. 2007 (Nature, abstract [O]): the ventral (later) cells are the ones active at
  the lowest swimming frequencies, and removing them "perturb[s] slow movements."
- **How many**: 3 to 4 primary motor neurons a half-segment in the embryo ([S]); "39.7 +- 0.5" at 4 to 5 days
  (Menelaou & McLean 2012 [O]); about 40 in the adult ([S], not confirmed). In the adult the slow motor neurons
  alone work under 4 Hz, the fast above 12 to 15 Hz, the primaries only in escapes (Ampatzis et al. 2013 [O]).
- **Small units first** (the size principle: Henneman 1957; Henneman, Somjen & Carpenter 1965; [M], not opened):
  the smallest motor units are recruited first, so force is graded finely where it is small.
- **Noise falls with the number of units**: force variability "decreases systematically as the maximum voluntary
  torque increases" and in simulation "depended primarily on the number of motor units" (Hamilton, Jones &
  Wolpert 2004, abstract [O]).
- **Many coarse cells code one movement** in the colliculus: "a large population of coarsely tuned collicular
  neurons is active before each saccade" (Lee, Rohrer & Sparks 1988 [S]); some 28% of the deep layers' cells
  burst for each saccade (Gandhi & Katnani 2011 [O]). **No paper found gives a saccade's accuracy against the
  number of collicular or tectal cells.** In the larva's tectum, of 1,759 cells "41.1% responded to a small dot"
  (Förster et al. 2020 [O]); hunting "improves from 4 to 15 days post-fertilization, becoming faster and more
  accurate", by a finer code, with no count of cells as its cause (Avitan et al. 2020, abstract [O]).
- **Few graded neurons can be smooth**: the worm's wave is "driven along the body by a chain of reflexes" with 7 VB
  and 11 DB neurons (Wen et al. 2012 [O]); its release of transmitter "is graded in response to membrane
  potential" (Liu et al. 2009 [O]); three components carry 65% of the whole brain's activity (Kato et al. 2015
  [O]). No source says outright that graded signalling is why few suffice.
- **Against "more is better"**: bigger brains have "greater replication of neuronal circuits, adding precision to
  sensory processes", more detail and not new abilities (Chittka & Niven 2009 [S]); a web's precision is no
  worse over five orders of body weight (Eberhard 2007 [S]); "energy consumption increases much more steeply
  than performance" (Niven et al. 2007 [S]).

**Established**: birth order maps onto function in the fish's motor system (coarse and fast first, fine and slow
added later and recruited first), and removing either set removes its own movements; force noise falls with the
number of motor units. **Plausible, not shown**: that orienting is more accurate with more tectal cells.
**This project's own record on size** (the stage-1 paper): the ability to look at a voice is the same from 172 to
756 units and worse at 2,740 and 6,004 in a life of the same length. That measured whether the map is learned,
with every cell present from birth; *how smooth the movement is* was never measured here, and no head here has
grown.

## 3. What follows for the model (mine; 2026-12-12)

Two things the animals do that this head can take, each with its source, each a mechanism in cells and not a
schedule of scores:
- **A. Motor units born in order, small ones recruited first.** Today each motor (eye, neck, body) is two units
  with a fixed share of noise (a tenth of the command), so a small command is as noisy, in proportion, as a
  large one, and a bout is one size of thing scaled. In the fish the first motor neurons are few, large and
  fast (escapes), and the later-born are many, small and slow, recruited first; force is then fine where it is
  small, and its noise falls with the number of units. *As a mechanism*: a pool of motor units for each motor,
  each unit with its threshold and its own twitch and noise, driven by one command and recruited in the order of
  their size; born with the few large ones, the small ones added later in the order the fish adds them. What it
  would show, and can fail to show: fine movements (the short strides near a prey, the J-turn, the eye's small
  corrections) become possible and less noisy only as the late-born units arrive; the coarse ones (the strike,
  the large turn) are there from birth. This is the direct answer to "more neurons, more fluid?", and it meets
  what 142 to 145 found (the prey is lost to steps too large near it).
- **B. A map born small that grows at its rim.** The fish's retina adds rings and its tectum crescents; a new
  tectal cell is silent to sight for a day, weak and variable for two, tuned beside its neighbours by the fourth,
  and survives only if the eye feeds it in its first days. *As a mechanism*: the eye's map born as its middle
  sites, new sites born at the rim on the animal's own clock, each new site's answer growing with its age and
  taking its first tuning from the grown sites beside it, and dying if nothing excites it within its window.
  What it would show, and can fail to show: a head that grows to a size learns what a head born at that size
  does not in the same life (the paper's 2,740 and 6,004 unit heads), because what the small map learned is
  kept as the sheet grows.
**Order**: A first (it bears on the hunter of today and on Kris's question), with a measure of smoothness written
before anything is built; B after. For each: the organic check, then statements, then a check on kept adults
before any life.

**Corrected by Kris the same day (17:35), and it changes both.** I had written "given in both: the timetable of
births (as the worm's lineage is given)". His direction: *the sprouting is not to be directed as the research
scripts it; what matters is the local rule that makes a neuron sprout where it does, and that rule is to be
trusted. If what grows does not follow the animal's pattern, that may be because the robot is not exactly the
species we follow, and that is fine.* So:
- **No timetable is given.** Not "the large motor units first, the small ones on day 3", not "a ring of sites
  every so many minutes". A cell is born, matures and dies by signals it or its progenitor could have where it
  is.
- **What is looked for in the sources is the rule, not the order**: what makes a progenitor at a sheet's margin
  divide (the afferents that arrive? a neighbour's inhibition?), what makes a newborn cell take a tuning (its
  neighbours' activity?), what lets it live (use, a target's limited supply). Section 4 asks the literature for
  these.
- **The animal's order becomes an observation to compare with, not a plan**: if under a local rule the coarse
  units do come first and the fine ones later, or the map does grow from its middle outward, that is a finding;
  if not, the departure is reported as one.
- A and B stand as the two places to try it (the motors' pools, the eye's map); what each is born with and what
  rule adds to it is restated in section 5 after section 4.
