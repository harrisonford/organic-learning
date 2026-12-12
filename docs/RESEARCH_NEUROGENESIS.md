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
