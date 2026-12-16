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

## 4. The local rules: what a progenitor or a young neuron has where it is (search of 2026-12-12 17:44; an agent, generic queries; [A] abstract read, [F] full text opened, [N] not opened)

Asked after Kris's correction: not the animal's timetable, the rules.
1. **Afferents present: the germinal zone keeps producing. Afferent activity high: the progenitor stops dividing and
   becomes a neuron.** Frog tadpole's tectum: two days of dark raised the dividing progenitors, light raised
   their turning into neurons: "increased brain activity in developing circuits decreases cell proliferation and
   increases neuronal differentiation" (Sharma & Cline 2010 [A]); with more to see, growth in cell number fell
   from 20.9% to 1.8% a day and neurons were 78.8% of the labelled cells against 62.6% (Bestman et al. 2012
   [F]). Goldfish: without the eye the tectum's births fall and stay low; when the nerve grows back they rise
   above the other side's (Raymond et al. 1983 [A]). The signal itself is not identified. (Zebrafish: dim rearing
   left births unchanged, Hall & Tropepe 2018 [F].) *Evidence: moderate.*
2. **A cell that commits to become a neuron holds its touching neighbours back as progenitors** (Notch and Delta).
   The committing daughter "is the source of Notch ligand" that keeps its sister a progenitor (Dong et al. 2012
   [A], zebrafish); in the adult zebrafish's pallium a stem cell is 2 to 4 times less likely to start within one
   cell's width of a committed one, and blocking Notch for a day ends that (Dray et al. 2021 [F]); the genes
   oscillate until one cell commits (Shimojo et al. 2008 [A], mouse). *Strong.*
3. **The cells produced put a brake on the progenitors that make them.** Olfactory epithelium: a factor from the
   neurons stops their progenitors; without it there are "more progenitors and neurons" (Wu et al. 2003 [A]).
   "GABA released from neuroblasts provides a feedback mechanism" on the stem cells (Liu et al. 2005 [A]). In the
   adult dentate, driving the local interneurons cut stem-cell activation by 53% and silencing them raised it by
   95%: "keeping NSCs in quiescence when activity levels are high" (Song et al. 2012 [F]). *Strong.*
4. **A young neuron lives if it gets enough of its target's limited supply, and a quiet target offers more.**
   Chick: at least 40% of motor neurons die; an extra leg keeps 11 to 27.5% more, by survival and not by more
   births (Hollyday & Hamburger 1976 [A]); with the muscles paralysed some 21,000 of 22,500 stay where 13,500
   would, and the excess dies when movement returns: "its action is somehow related to muscle activity" (Pittman
   & Oppenheim 1979 [A]). *Strong.*
5. **A young neuron that is driven through its own receptors within a window lives.** Mouse dentate: survival is
   "competitively regulated by their own NMDA-type glutamate receptor during a short, critical period" (Tashiro et
   al. 2006 [A]); olfactory bulb: only the days 14 to 28 count, and half die between days 15 and 45 with births
   unchanged (Yamaguchi & Mori 2005 [A]; Petreanu & Alvarez-Buylla 2002 [A]); zebrafish tectum: the first five
   days (Hall & Tropepe 2018 [F]). *Strong.*
6. **Birth where a circuit is overloaded or failing: not found.** Births answer death nearby (the songbird replaces
   only the kind that is replaceable: Scharff et al. 2000 [A]), injury and inflammation (Kyritsis et al. 2012
   [A]), running (van Praag et al. 1999 [A]); learning selects among cells already born. High local activity
   keeps stem cells quiet (rule 3). *Weak, and against a "demand" signal.*
7. **A newborn neuron is excited by the activity around it, and wires to what it touches and fires with.** In the
   young neuron GABA excites; made to inhibit, there are "marked defects in their synapse formation and dendritic
   development" (Ge et al. 2006 [A]); the tectal newborn ends with "spontaneous correlated activity with
   neighboring functionally mature neurons", and poorly without the eye (Boulanger-Weill et al. 2017 [A]); in the
   worm "the larger the physical contact, the greater the probability of a new connection" (Witvliet et al. 2021
   [F]). *Moderate.*
8. **The motor order (fast first, slow later) looks like a fixed programme**; activity shapes the dendrites
   afterwards ("genetic reduction of activity inverts this map", Kishore & Fetcho 2013 [A]); whether activity
   changes the order has not been tested. *Weak, untested.*
**Fixed in the animals, so far as known**: where the germinal zones sit, the order of the cell types, a class's
identity. **Decided where the cell is**: when a progenitor leaves the cycle (1 to 3), whether the neuron lives (4,
5), its synapses and tuning (7). **Not shown anywhere**: a neuron born because a circuit needs one.

## 5. The first probe, restated on local rules alone (2026-12-12; a design, nothing built; statements come when the code it touches has been read)

*Where*: the eye's map, where the rules are best supported (1, 2, 3, 5, 7 are all from tecta and the like). The
motors' pools wait: there the order is the animal's fixed programme (8), and Kris's direction is not to copy a
programme.
*Given* (as the animals' are fixed): that a sheet has a germinal zone at its rim; the kinds of cell; the rules
below and their numbers, set once. *Not given*: which sites are born, when, how many, which live.
- **The sheet at birth**: a patch of living sites at the middle of the eye's window (how many is the species'
  baseline: mine to set once, stated with the build). Every place beside a living site holds a progenitor.
- **Rule 1 and 3 together, at a progenitor**: it is excited by the afferent activity at its own place (what the
  camera's points there see change) and held back by the activity of the grown sites it touches (their brake).
  Where things happen and no grown site yet answers them, it commits; where the grown sites already answer, it
  stays a progenitor.
- **Rule 2**: when it commits, the progenitors touching it are held back for a while.
- **Rule 7, the newborn site**: it has none of its input points yet. The activity of its neighbours excites it
  (as GABA does the young neuron); whenever it is so excited while one of the camera's points in its reach is
  active, that point becomes its own. Its answer to sight grows with the points it holds: silent, then weak, then
  whole, and only if the eye feeds it. Its synapses onto the eye's command begin as its neighbours' (a contact
  makes a connection) and are then taught as any site's.
- **Rule 5**: a young site that is not driven through its own points within its window dies, and its place holds
  a progenitor again.
- Rule 4 (the target's limited supply) is left for the motors; rule 6 has no source and is not used.
*What it can show, each of which can fail*: the sheet grows from the middle toward where things happen and stops
where nothing does; fewer sites than the full window, placed by the life it led; the ability to look at a voice
in the dark no worse than the head born whole; and, at sizes where the head born whole does not learn in a life
(the paper's 2,740 and 6,004 units), whether a sheet that grows keeps what the small one learned. Where the
grown sheet departs from the fish's (rings at the margin whatever the fish sees), that is reported as it is.
*A measure of smoothness, written before any of this is built* (Kris's question): (a) the landing error of the
first saccade to a voice, in degrees, and the number of saccades until the gaze is within 5 degrees; (b) the
gaze's wander while it rests on the talking target (the spread of its error over the rest, in degrees); for the
hunter (c) the spread of the advance made against the advance asked, by size of the advance, and (d) flights for
each prey. These are read on the heads as they stand first, so that there is something to be smoother than.

## 6. How smooth and how fine the heads are as they stand, by size (2026-12-12 18:05; stated before it is read)

Kris's question can be put to adults that are already kept: the paper's heads of 64, 84, 108, 172, 244 and 756
units (out/heads/gaze_psz<units>_s<seed>_adult.pkl; ten lives a size, every cell present from birth). *The exam*
(experiments/orient_gaze_smooth.py, rows in out/bench/orient_gaze_smooth.jsonl): five adults a size (s6 to s10),
two rooms never lived in, two minutes each, with the camera dark and with both senses, nothing learning. For each
time a person begins to talk more than 20 degrees from the gaze: where the first saccade lands (degrees from the
talker), how many saccades and how long until the gaze is within 5 degrees, and the gaze's wander once it rests
within 15 degrees (the spread of its error, degrees).
*Stated before it is read:*
1. From 172 to 756 units the first landing is no nearer and the wander no smaller (medians within a degree of each
   other), as the paper's score was the same over these sizes. If more cells made this head finer, this is where
   it would show, and I expect it does not: every one of these heads has the same two motor units an eye and a
   neck and the same noise in them, whatever the number of sites.
2. At 64 units the head does not reach the talker (the paper: no ability at this size): under a third of the
   episodes come within 15 degrees in the dark.
3. Read, no direction stated: both senses beside the dark; saccades to come within 5 degrees.
What it is for: the line that a grown or larger head would have to be smoother than. It is not a test of
growth: none of these heads grew.

**The build begins (2026-12-12 19:18): the map's own tests read the living sites only.** The map asks in nine places
whether a site "stands out above four times the median" of all sites; a sheet with places not yet born would
pull that median to nothing. Those medians now go through one helper (`CollicularHead._med` in organic/orient.py;
organic/gaze_head.py uses it once): over the sites of `alive` when the sheet has such a mask, over all sites
otherwise. Nothing else is changed and no head has a mask yet. *Checks*: a kept stage-1 adult and a kept newborn,
one minute each with learning on, end in the same state to the last digit as before the edit
(out/tmp/same_stage1.py: neck, eye, the sums of the eye's map, the sound's map and the reflex, the saccades made);
the hunter's default path the same (out/tmp/same107.py). The files before: out/tmp/orient.before_alive.py,
out/tmp/gaze_head.before_alive.py.

### 6 read (19:38): born whole, a head with more sites is not finer; one of my measures could not tell

Thirty adults (five a size), two rooms of two minutes, no traceback (out/bench/orient_gaze_smooth.jsonl). Medians
of five adults, camera dark (both senses in brackets):

| units | sites | gaze on the talker | comes within 15 deg (share of episodes) | within 5 deg | seconds to 5 deg | saccades to 5 deg | wander at rest, deg | error at rest, deg |
|---|---|---|---|---|---|---|---|---|
| 64 | 8 | 0.08 (0.09) | 0.11 (0.09) | 0.04 (0.07) | 1.85 | 0.5 | 2.6 (4.6) | 7.5 (8.2) |
| 84 | 24 | 0.29 (0.24) | 0.47 (0.41) | 0.38 (0.35) | 1.70 | 4 | 3.4 (2.6) | 7.1 (7.9) |
| 108 | 40 | 0.39 (0.41) | 0.51 (0.53) | 0.50 (0.47) | 1.50 | 4 | 6.2 (5.0) | 5.6 (5.3) |
| 172 | 96 | 0.35 (0.35) | 0.53 (0.51) | 0.42 (0.49) | 1.90 | 5 | 4.4 (3.7) | 7.4 (6.2) |
| 244 | 160 | 0.36 (0.39) | 0.51 (0.58) | 0.42 (0.49) | 1.70 | 4 | 5.9 (5.7) | 6.7 (5.5) |
| 756 | 640 | 0.38 (0.43) | 0.60 (0.62) | 0.49 (0.53) | 1.43 | 4 | 4.4 (4.0) | 6.9 (6.1) |

1. **In substance as expected; as worded it fails on one number.** From 172 to 756 units the error at rest is 7.4,
   6.7, 6.9 degrees (within a degree) and the wander 4.4, 5.9, 4.4 (not within a degree of each other, and with no
   direction). Nothing gets finer with more sites. The largest head comes within 5 degrees a little sooner (1.4 s
   against 1.7 to 1.9) and a little more often (0.49 against 0.42): a hint, on five adults.
2. **Holds**: at 64 units the gaze comes within 15 degrees in 0.11 of the episodes.
3. *Read.* With both senses the same picture. It takes four saccades and a second and a half to two seconds to come
   within 5 degrees at every size that has the ability.
**A measure of mine that could not tell**: "where the first saccade lands" came out at 63 to 84 degrees at every
size. The eye's orbit is 26 degrees and most talkers begin further off than that, so the first saccade's landing
says where the talker was, not how fine the head is. It is dropped; a landing measure has to be taken only where
the talker begins inside the orbit (not enough such episodes here).
**The line to be smoother than** (the standard head, 244 units): at rest on a talker the gaze is 6 to 7 degrees
off and wanders by 4 to 6; four saccades to come within 5 degrees. The sites are 3.75 degrees apart, the motors
carry a tenth of noise, and no size of map changes either. So for *this* head the answer to "more neurons, more
fluid?" is: not by more sites on the map. Where the animals get fineness is in the motor pools (section 2) and in
how a sheet is grown (sections 4 and 5), and that is where the probes go.

## 7. To ten thousand units, born whole (2026-12-12 19:46; Kris: "one order of magnitude is very little"; stated before any run)

Section 6 went from 64 to 756 units. Kris: go to ten thousand. What the record already has above 756 (the paper,
three lives each): a head of 2,740 units needs some three hours of life and one of 6,004 some five to orient as
the standard head does after one ("with the same childhood, the larger head is the worse head"); their grown
adults were not kept, so how fine they are was never read. *The runs*, all born whole as every head so far:
- **6,004 units again** (96 x 60 sites, 192 direction cells; the three kept one-hour adults
  size4_96x60_d192_s30..32): they live on as the first time (examined at 60, 120 and 240 minutes more, in the
  same rooms), the head kept at each age (`KEEP_ON=1` in experiments/orient_live_on.py;
  `organic-big-on96-s30..32`). The check that this is the same life: the dark scores of the first time (0.36,
  0.44, 0.47 at 240 minutes more).
- **10,548 units** (128 x 80 sites, 256 direction cells, 32 ear channels, 20 motor and model units; three lives
  s30..32): the standard hour (`organic-big-128-s<seed>`, experiments/orient_gaze.py with `GRID=128,80
  N_DIR=256`, kept), then living on to 960 minutes more, kept at each age (60, 120, 240, 480, 960).
  The 6,004-unit lives took thirty hours of the machine each; these will take several days. They run at the
  machine's lowest priority beside everything else.
- At each kept age the smoothness exam of section 6 (experiments/orient_gaze_smooth.py).
*Stated before any run:*
1. The 10,548-unit head, born whole, is at its control after its first hour (dark score under 0.15 in three lives
   of three), as the 2,740 and 6,004-unit heads were.
2. It learns with a long enough life: at 960 minutes more at least two lives of three are at 0.30 or above in the
   dark. (I hold this at two to one; the 6,004-unit head took 240.)
3. Grown up, the larger heads are finer than the standard head *only a little or not at all*: the error at rest
   on a talker stays above 4 degrees and the saccades to come within 5 degrees stay at 3 or more, at 6,004 and at
   10,548 units (the standard head: 6 to 7 degrees, 4 saccades). My reason: the sites get finer (0.6 and 0.5
   degrees apart against 3.75) but the motors and their noise are the same. If this fails, more cells on the map
   do make the head finer, and Kris's guess is right for this head.
4. Read: the eye's map (its slope) and the sound's map at each age; how long the machine takes.
What it is for: Kris's question at two orders of magnitude, on heads born whole; and the line that a head *grown*
to this size by local rules (section 5) will be set against, both for what it learns in a life and for how fine
it is.

## 8. The growing sheet: the build and its first check (2026-12-12 20:42; no life read, nothing stated yet)

*Built* (organic/gaze_head.py `grow_sheet`, `sheet_step`; `SHEET=<columns>,<rows>` in experiments/orient_gaze.py):
the rules of section 5 as code, off unless asked for; both default paths the same to the last digit.
*The check of the build* (out/tmp/sheet_diag.py: a head born as the middle 6 x 4 patch of the standard 16 x 10
window lives four minutes; what reaches every place is recorded; nothing tuned): **no cell is born**, and the
record says why.
- *Sight hardly drives a place.* I had scaled what is seen to change at a place by the map's usual standing-out
  level (0.2); the change the camera gives at a place is far under it. A place away from the horizon is over my
  "active" level 0.1 to 0.9 % of the time. The scale is wrong for what it measures: my error.
- *Sound drives a band.* What the ears call up falls on the two rows at the eye's level, 35 to 40 % of the time
  at the middle columns, falling to 3 % at the window's sides. Mean drive there 0.30 to 0.37; everywhere else
  0.01.
- *The numbers I set* (10 s of unbraked drive to commit, leaking in 60 s) ask a place to be driven a sixth of
  the time: only the sound's band comes near (the largest progenitor reached 0.59 of its commitment in four
  minutes).
*What follows, before any life:* (a) what counts as "something happens at this place" must be the map's own
test of standing out (a change above four times the map's middle value and a floor: organic/orient.py), not a
scale of mine; (b) the progenitor's memory of its drive should last as long as the source says activity acts on
progenitors (hours to a day of the animal: Sharma & Cline 2010; Bestman et al. 2012), not a minute; the amount
that commits is then set once from this check's measured drive, and said to be so; (c) as the rules stand the
sheet would grow first along the horizon, where sound calls: this is what "cells are born where something
happens that no grown cell answers" gives in this world, and it is to be stated as such before the lives, with
the born-whole head of the same seeds beside it.

**Mended and checked again (21:00).** (a) and (b) done in `sheet_step` (the map's own test of standing out; the
progenitor keeps its drive for a day, 300 s of this head's life); the commitment left at the 10 s set the first
time, so (c)'s "set from the measured drive" was not needed and nothing was fitted. Both default paths the same
to the last digit. The same four-minute check: **the first cell is born at 119.8 s**, at the right end of the
sound's band (row 5, column 11, beside the patch). A place off the horizon is now over the "active" level 1.5 to
5 % of the time, the band's middle 35 to 43 %. After four minutes the progenitors round the patch hold 0.32 to
0.77 of their commitment: highest at the band's left end and under the patch (where the floor's pattern moves
as the head turns), lowest above it.

### The first lives (stated 21:00, before any is read)

Three lives growing (`SHEET=6,4`: born with the 24 middle sites of the standard 16 x 10 window, 108 units at
birth against 244) and three born whole, the same seeds 23, 24, 25 (never used), the standard hour, kept
(`organic-sheet1-grow-s<seed>`, `organic-sheet1-whole-s<seed>`; out/tmp/sheet1.sh; logs
out/bench/orient_gaze_sheet1_*.log; heads out/heads/gaze_sheet1_*). The exam is the standard one.
1. *It grows.* At least 10 cells are born in the hour, in three lives of three.
2. *Along the horizon first.* Of the new sites alive at the hour's end, at least half are in the two rows at the
   eye's level (they are 2 rows of 10; chance for a place beside the patch is far less). This is what the rule
   gives here: sound calls the horizon, and the eye brings what it sees to the middle, where sites already
   answer.
3. *Off the horizon many newborn die or stay unfinished.* A newborn takes its points only while its grown
   neighbours are active and something changes at its own place together; off the band that is rare. Of the
   cells born off the two rows whose window (five days, 1,500 s) has closed by the hour's end, at least a third
   are dead.
4. *Orienting.* In the dark the growing head is under its born-whole twin in at least two lives of three, and
   at or above twice its own control in at most one: with sites only near the middle, a sound far to the side
   calls no living site. (A guess, held at two to one; I do not know how the head-centred columns bring a far
   sound into the window.) With the camera, the growing head is not below its twin by more than 0.10 in at
   least two of three: what is seen is brought to the middle, where it has its sites.
5. *Read, not stated:* when and where each cell is born and dies (the sheet's log), the eye map's slope, the
   sound map, saccades a second.
What would change my mind about the rule: if no cell lives beyond the patch's first ring, the maturation rule
(points taken only with grown neighbours active) is too strict for a place the eye keeps empty; that would be
looked at in the log before anything is altered.

### The first lives, read (22:38; six lives whole, no errors; out/tmp/read_sheet1.py)

| life | born | dead | living at the hour | new sites alive: in the horizon's two rows | first birth | dark: growing / born whole (controls) | both senses: growing / whole | eye map's slope: growing / whole |
|---|---|---|---|---|---|---|---|---|
| 23 | 16 | 3 | 37 | 8 of 13 | 1,883 s | 0.13 / 0.40 (0.07, 0.13) | 0.13 / 0.42 | 0.51 / 0.96 |
| 24 | 20 | 1 | 43 | 8 of 19 | 1,840 s | 0.24 / 0.30 (0.07, 0.06) | 0.22 / 0.30 | 0.56 / 0.94 |
| 25 | 13 | 0 | 37 | 8 of 13 | 2,029 s | 0.11 / 0.36 (0.08, 0.12) | 0.12 / 0.39 | 0.51 / 0.96 |

1. *It grows* (at least 10 born, three of three): **holds** (16, 20, 13).
2. *Along the horizon first* (half or more of the new living sites in the two rows): **holds in two lives, fails
   in one** (8 of 13, 8 of 19, 8 of 13). In every life the same eight places of the band were taken (two
   columns each side of the patch, two rows), all eight grown or nearly; a third column is young in two lives.
3. *Off the horizon the newborn die* (a third or more of those whose window has closed): **holds on very
   few**: 4 such cells in all (3, 1, 0), all 4 dead. Too few to lean on; the off-band cells born later are
   still inside their windows.
4. *Orienting.* In the dark under its twin in three of three (stated two), and at twice its control in one
   (stated at most one): **holds**. With both senses "not below its twin by more than 0.10 in two of three":
   **fails** (below by 0.29, 0.09, 0.27). My reason was wrong: what is seen is not brought to the middle by a
   head whose map is half calibrated (slope 0.51 to 0.56 against 0.94 to 0.96).
*Read, not stated.* **No cell is born in the half hour with eyes alone**, in three of three; the first comes
30 to 230 s after the ears begin. With eyes alone the growing head hardly moves its eye (0.04 to 0.09
sound-or-sight-driven saccades a second against 0.31 to 0.54 for its twin), so little changes at the patch's
rim; when sound begins to move the eye (1.4 to 1.7 a second), places off the horizon are born too (below the
patch above all, where the floor's pattern passes). Births by ten minutes after the ears begin: 3 to 6, 3 to
8, 6 to 7: not slowing. The eye's map of the growing head is at 0.34 after the eyes' half hour (twin: 0.71
to 0.76): the rule that calibrates it teaches the site at the place the view moved by, and beyond the patch
there is no site to teach.
*What it says, plainly.* The rules make cells where something happens and no grown cell answers; in this world
that is first the band where sound calls. A head born with 15 % of its map is, after the same hour, a much
worse head than its twin born whole (the same lesson as the large heads: what is not there at birth must be
grown *and* taught within the life). One hour is twelve of this head's days; the map has gone from 24 to 37
to 43 sites of 160. Whether it catches its twin with a longer life is what the next step asks.

### Living on (stated 22:38, before any is read)

The six kept adults live on as large heads did (experiments/orient_live_on.py, both senses, a new room each
stretch, examined in the dark at 60, 120 and 240 minutes more, the head kept at each age;
`organic-sheet1on-grow|whole-s23..25`; rows out/bench/orient_sheet1_on.jsonl).
1. The sheet keeps growing: at 240 minutes more at least 70 sites live, in three of three.
2. It grows as a band: at 240 minutes more the two rows at the eye's level are whole from side to side (16
   of 16 places living in each row) in at least two of three, and off those rows fewer than half of the places
   outside the patch hold a site.
3. In the dark the growing head reaches 0.25 or more by 240 minutes more in at least two of three, and is
   within 0.10 of its twin (which also lives on) in at least two of three. (Held at about even: the band is
   where talkers are heard, but the map must also be taught.)
4. Read: births and deaths over time, the eye map's slope, where the dead were.

### Living on, read (03:39; six lives whole to 240 minutes more, no errors)

| life | dark, growing: as kept, +60, +120, +240 (control) | dark, born whole: the same ages (control) | living / grown at +240 | the band's two rows | off band and patch: places with a site (grown) | born / died in the five hours |
|---|---|---|---|---|---|---|
| 23 | 0.13, 0.47, 0.48, **0.45** (0.13) | 0.40, 0.47, 0.47, **0.47** (0.14) | 79 / 44 | 16, 16 of 16 | 35 of 116 (0) | 342 / 287 |
| 24 | 0.24, 0.25, 0.33, **0.35** (0.07) | 0.30, 0.34, 0.38, **0.37** (0.07) | 81 / 44 | 16, 16 | 37 of 116 (0) | 349 / 292 |
| 25 | 0.11, 0.31, 0.37, **0.40** (0.11) | 0.36, 0.40, 0.40, **0.41** (0.12) | 85 / 44 | 16, 16 | 41 of 116 (0) | 364 / 303 |

1. *The sheet keeps growing, at least 70 living*: **holds** (79, 81, 85).
2. *As a band*: **holds**, three of three: the two rows at the eye's level are whole from side to side, and off
   them a third of the places hold a site (35, 37, 41 of 116), none of them grown.
3. *In the dark at 0.25 or more and within 0.10 of its twin*: **holds**, three of three: 0.45, 0.35, 0.40 against
   0.47, 0.37, 0.41: within 0.03.
*Read.* **The grown map is the same in every life: 44 sites, the patch it was born with and the band where
sound calls, 27 % of the map its twin was born with.** Everything else turns over: after the first hour some
80 to 90 cells are born and as many die in each hour, in balance; an off-band cell is born where the moving eye
brings change, never takes its points (no grown neighbour is active with it) and dies when its window
closes. The eye's map is at 0.79 to 0.89 (twins 1.06 to 1.08). **Two to four hours after its first, a head
born with 15 % of its map and left to grow by local rules orients by ear as its twin born whole does, with a
quarter of the map.** *Its limits:* three lives; the exams of the long life are in the dark only (the exam
with the camera at these ages is run next, stated below); the day's length and the rules' numbers are mine
(section 8's list); the band is this world's (voices at the horizon): another world would grow another map,
which is the point and is untested.

### The camera at 240 minutes more (stated 03:39, before any is read)

The six kept heads at 240 minutes more (`gaze_sheet1_<grow|whole>_s<seed>_on240_adult`) take the standard
exam with both senses and with the ears off (out/tmp/exam_sheet.py, `organic-sheetexam-*`, rows
out/bench/orient_sheet1_exam.jsonl). *Stated:* (a) with both senses the growing head is within 0.10 of its
twin in at least two of three (in the dark it has caught up, and what it sees is near the horizon too); (b)
with the ears off it is not above its twin in any life, and under it by 0.03 or more in at least two: off the
band it has no grown site to answer what it sees.

### The camera at 240 minutes more, read (04:19; out/bench/orient_sheet1_exam.jsonl; six exams whole)

| life | both senses: growing / whole | ears off: growing / whole | camera dark (again): growing / whole |
|---|---|---|---|
| 23 | 0.46 / 0.46 | 0.10 / 0.12 | 0.45 / 0.47 |
| 24 | 0.36 / 0.42 | 0.12 / 0.14 | 0.35 / 0.37 |
| 25 | 0.41 / 0.40 | 0.11 / 0.16 | 0.40 / 0.41 |

(a) *With both senses within 0.10 of its twin*: **holds**, three of three (0.00, 0.06, 0.01 apart). (b) *With the
ears off not above its twin*: **holds** (under it in three of three); *under it by 0.03 or more in two*:
**fails** (0.02, 0.02, 0.05): what the band lacks off the horizon costs little in this exam, where sight alone
scores low for both heads. **So after five hours the head that grew its map is level with its twin with the
camera too.**

## 9. The growing sheet on a larger map (stated 05:34, before any life; Kris: "dare larger structures")

Section 8's map was the standard 16 x 10. Born whole, a map of 64 x 40 sites (2,740 units) needs some three
hours of life where the standard needs one (the paper; three lives, dark 0.12 to 0.16 after the hour, 0.47,
0.37, 0.44 after three). *The question:* does a large map that is born as a patch and grows only where the
rules make cells reach the level sooner, later, or as its twin born whole?
- Three lives growing: `GRID=64,40 N_DIR=128 SHEET=24,16` (the same patch in degrees as section 8's 6 x 4: 384
  of 2,560 sites at birth) and three born whole, the same seeds 120 to 122 (never used), the standard of today
  (`JOINT=1 RANGE=1`), the hour and then living on to 240 minutes more, kept at each age
  (`organic-sheet64-<grow|whole>-s<seed>`, started by `organic-sheet64-go` when the machine has room;
  out/tmp/sheet64.sh; logs out/bench/orient_gaze_sheet64_*.log, out/bench/orient_sheet64_on_*.log, rows
  out/bench/orient_sheet64_on.jsonl).
*Stated:* (1) the band grows again and is whole from side to side (two rows of 64) by 240 minutes more in at
least two lives of three, and the grown sites off the patch and the band stay under a tenth of the places
there; (2) the growing head is *not* sooner than its twin: what holds the large head back is its sound map of
119 columns (the paper), which growing the eye's map does not shorten; at each age the growing head's dark
score is at or under its twin's in at least two of three (if it is sooner, the eye's map and not the sound's
was the brake, and the paper's reading is wrong); (3) by 240 minutes more both are at 0.30 or more in the
dark in at least two of three.

## 10. The growing map becomes the standard head (2026-12-13 22:18; Kris; stated before any life)

**Kris, 2026-12-13 about 22:15:** the birth and death of cells should be part of our model, and it was not: the
standard head of stage 1 was still born whole and the growing map an option (`SHEET`). **Why it was not, and
that this was my fault:** section 8 ended with a head that grows its map and matches its twin two to four
hours after the first; I then left it as an option because every number of the paper is of an hour-long life
and a growing head is at its control's level after that hour. That is choosing by the score and the clock.
The project's rule is the other way (a mechanism the animal has stays on, even at a cost; Kris on 2026-12-12:
neurogenesis must be part of the model), and I applied it to the pain circuit and to the converging eyes and
not here; nor did I put the choice to him.

**From now the standard head of stage 1 is born as a patch and grows:** `HEAD_CENTRED=1 JOINT=1 RANGE=1
SHEET=6,4` (the middle 6 x 4 sites of the 16 x 10 window at birth; the rules and their numbers as set once in
section 8, none changed). *What this changes and must be said:* the standard life is no longer one hour.
Section 8's three lives (the joint felt, the range held: `RANGE` was not yet the standard) were at their
control after the hour and level with their twins two to four hours later, so the life is the hour and 240
minutes more, examined at 60, 120 and 240. The paper's "after one hour" is the head born whole.

**The lives.** Ten growing (`std6_s110..119`, the standard life with `SHEET=6,4`, then living on with both
senses to 240 minutes more, the head kept at each age), and their twins born whole, which exist: the ten kept
adults of `std5_s110..119` (the same seeds: a twin pair shares its seed, by the convention) live on in the
same rooms to the same ages (experiments/orient_live_on.py; out/tmp/std6.sh, started by `organic-std6-go` as
the machine has room, the growing ones first; logs out/bench/orient_gaze_std6_s*.log,
out/bench/orient_std6_on_<grow|whole>_s*.log; rows out/bench/orient_std6_on.jsonl). Nothing running is stopped
for them.
*Stated* (from section 8's three lives; these ten are the first with the range learned):
1. *It grows:* ten or more cells born in the first hour in at least nine lives of ten; at 240 minutes more
   between 70 and 95 sites live and the two rows at the eye's level are whole from side to side in at least
   eight.
2. *After the hour it is behind:* in the dark under its twin in at least eight of ten (the twins: 0.32 to
   0.45), the ten's median under 0.25.
3. *At 240 minutes more it is level:* in the dark 0.30 or more in at least eight of ten, and within 0.10 of
   its twin at the same age in at least eight.
4. *The range the eye covers alone* (the pain circuit on a head that hardly turns to a sound in its first
   hour): I do not know where it stands after the hour; at 240 minutes more it is at 23 degrees or more in at
   least eight of ten (read from the kept heads).
5. *If 3 fails* the standard stays the growing head (the rule does not turn on the score) and the paper says
   what it costs; what would be looked at first is the range (4) and the eye's map (0.79 to 0.89 in section 8
   against 1.06 to 1.08).
*After these:* the examination with the camera at 240 minutes more; the swap of the ears on the grown head;
then the paper's other rows (sizes, real rooms, the second renderer) on the growing head, in that order, each
stated first. The larger growing map of section 9 goes on as it is.

## 11. The study: is the growing map a strong point of paper 1, or a small one said with rigour? (2026-12-13 22:29; Kris; stated before any of it is read)

Kris: do the work on neurogenesis properly; we must know whether it is a strong point or stays small but
rigorous; the ideal is a good neurogenesis from our first models. This section sets what would decide it,
before the runs.

**What the model's neurogenesis is, said exactly** (organic/gaze_head.py `grow_sheet`, `sheet_step`).
- *What is born and dies:* the sites of the eye's map only (160 in the standard head; 24 at birth). The
  direction cells, the columns of the sound's place, the motors, the eye's model and the reflex are born
  whole. A newborn site gains its nine input points one at a time (its afferent synapses) and its synapses
  onto the eye's command are taught as any site's.
- *The rules:* a place with no site beside a living one is excited by what happens there (sight's change, or
  what sound calls up) and braked by its grown neighbours; enough of it, kept for a day, and a site is born;
  the newborn holds its neighbours' progenitors back for a day; it takes a point when its grown neighbours
  excite it while its own place is active; unused by the end of its window (five days) it dies.
- *What is given and must not be taken for found:* sound is written on the two rows at the eye's level by the
  model (no height is heard: organic/orient.py), so **that the grown map is a band at those rows is the
  model's geometry, not the world's**. Section 8's "another world would grow another map" is not shown and
  is not claimed until a world is run that could show it.
- *Numbers that are mine* (section 8): the day (300 s), the commitment (10 s), a point's time (5 s), the use
  that keeps a site (5 s), the active level (0.25).

**What is known so far** (sections 8, 9; three lives, the range held): the map grows to the same 44 sites in
every life (patch and band), everything else turns over (80 to 90 born and dead an hour), and two to four
hours after the first the head orients as its twin born whole, by ear and with the camera. **No site off the
band and patch ever becomes a grown one**: the grown head answers nothing seen in 73 % of its window. The
examination cannot see that loss (sight alone scores at the control's level for both heads), so "level with
its twin" is said of orienting to voices and of nothing else.

**The questions, and what is run for each.**
- **A. Does it hold on ten lives of the standard head?** Section 10 (running): ten pairs.
- **B. Why does sight not make a grown site?** (out/tmp/sheet_diag2.py on a kept grown head, ten minutes; no
  life changed.) For the young sites by row: how long their own place is active, by sight and by sound; how
  long their grown neighbours excite them; how long both hold at once, against the 45 s nine points need
  within a window of 1,500 s. *Stated:* off the band the own place is active under 5 % of the time (section
  8's check) and both at once under 1 %, which gives under 15 s in a window: a third of what is needed. If so
  the limit is how seldom two neighbouring places change together in this room (three walking figures; the
  eye's own movement is not counted), and the choice is between saying it as a limit and looking in the
  literature for what drives the animal's tectum before its eyes have much to see (nothing is changed on this
  reading alone).
- **C. Which rules does the result need?** Two controls, three lives each, twins of `std6_s110..112`:
  - *No death* (`SHEET_NO_DEATH=1`: an unused young site is kept). *Stated:* at 240 minutes more over 120
    sites live (against 70 to 95); in the dark within 0.10 of its standard twin in at least two of three:
    death is not what makes the head orient, it is what keeps the map small. How many sites are grown: I do
    not know (a kept site has the whole life to take its points): read.
  - *Births not where something happens* (`SHEET_SHUFFLE=1`: what excites the free progenitors is dealt out
    among them at random at each step; as much is born). *Stated:* the band is whole later: at the hour fewer
    new living sites in the band's rows than its standard twin in at least two of three, and in the dark at
    60 minutes more under its twin by 0.05 or more in at least two of three (held at about even: a site born
    anywhere in the band still matures).
- **D. Does it hold if my numbers are other?** The day at half and at double (`SHEET_DAY=150`, `600`; the
  progenitor's memory, the hold on neighbours and the window go with it), three lives each, the same seeds.
  *Stated:* at both, the band's two rows whole at 240 minutes more and the dark within 0.10 of the standard
  twin, in at least two of three each. With the longer day, whether a site off the band grows: read.
- **E. A sense that comes late.** Raised deaf for the hour (`RAISED=deaf`), then living on with both senses:
  three growing, three born whole, the same seeds. *Stated:* (1) growing and deaf: fewer than five sites born
  in the hour in at least two of three (section 8: none in the half hour with eyes alone); (2) with the ears
  the band grows: whole at 240 minutes more in at least two of three; (3) in the dark at 240 minutes more
  0.30 or more and within 0.10 of its twin born whole and raised deaf, in at least two of three. This is the
  model's parallel of survival that needs the sense (Hall & Tropepe 2018), and of a map that is built when a
  sense arrives in a grown animal.
- **F. Scale:** section 9 (running): the map of 64 x 40.
- **G. Beside the animal** (no run): the share of the born that die, where cells are born, what they need to
  live, the window, the model's numbers set beside the sources of sections 1 and 4, in one table.

**What will decide it** (set now):
- *A strong point* if A holds (level in at least eight of ten by 240 minutes more), D holds (the result does
  not hang on my day), E holds (the map is built when the sense comes), and C shows that where cells are
  born matters (the shuffle is slower). Then the paper can say: a map that builds itself where its senses
  call, by local rules taken from the fish's tectum, reaches the same orienting with a quarter of the sites.
- *Small, with rigour* if A holds and D or E fails, or the shuffle does as well as the rule: then it is one
  knob of section 6, said with its numbers, its controls and what failed.
- *Either way the limits are said:* sight alone grows nothing here (B); the band's place is given; three
  lives a control; the day's length is mine.
The lives: out/tmp/ng.sh (`ng_<kind>_s<seed>`), started by `organic-ng-go` after section 10's twenty, as the
machine has room; rows out/bench/orient_ng_on.jsonl.

### 11.B read (22:48): sight makes no grown site because of two things I set, not because the room is quiet

*The diagnostic* (out/tmp/sheet_diag2_s23.log: the grown head of life 23, five hours old, ten more minutes
with both senses; 21 born, 10 died in them). For the 48 young sites seen, all off the band and the patch:
their own place is active 3.4 % of the time, all of it by sight; their **grown neighbours excite them 0.15 %
of the time**; both at once 0.04 %: 0.6 s in a window, against the 45 s nine points need.
*Stated* "own place under 5 %, both under 1 %, under 15 s in a window": **holds, and far more than I said**
(a seventy-fifth of what is needed, not a third). *My reason was wrong:* it is not that two neighbouring
places seldom change together; it is that a young site off the band almost never has a grown neighbour that
is active, since most of its neighbours are young sites like itself.

*The record of every birth and death the three grown heads carry* (out/tmp/sheet_log_read.py; five hours each):

| life | born / died (share dying) | band and patch (44 places): born, died | beside them (36 places): born, died, kept with part of their points | further off (80 places): born, died, grown |
|---|---|---|---|---|
| 23 | 342 / 287 (0.84) | 20, 0 | 22, 15, 6 (3.7 to 4.5 points of 9) | 300, 272, 0 |
| 24 | 349 / 292 (0.84) | 20, 0 | 17, 10, 7 (3.1 to 6.1) | 312, 282, 0 |
| 25 | 364 / 303 (0.83) | 20, 0 | 22, 16, 6 (3.8 to 5.0) | 322, 287, 0 |

Every site born in the band lives and is whole (20 of 20, three lives). Beside the band and the patch a third
of the born are kept by use, **with four or five of their nine points, for good**. Further off some 300 are
born and die in five hours, four to a place, none kept. Every death is at the window's end (1,500 s).
*What stops the map there, read in the code:* (i) a site takes points only while it is young: at the end of
its window a kept site's points are frozen; (ii) only a site with all nine points counts as grown, and only
grown sites excite a young neighbour or brake a progenitor. So the sites beside the patch, which sight did
drive (half their points in one window), can never pass anything on to the row beyond them. Both (i) and
(ii) are my reading, not a source's sentence, and they decide the result: the map cannot spread by sight
however long the head lives.
*What is not done on this reading alone:* nothing is changed. An agent is reading the sources on the order of
events for a newborn neuron (is survival decided before its synapses are complete, and do they go on forming
after; do young or half-joined neurons act on their neighbours; what drives the tectum where little is seen;
whether the place of new cells is set by activity at all). **The eighteen lives of C, D and E are held until
that is read**: if (i) or (ii) is against the sources it is mended first (stated, checked, and then the
standard), and the controls are run on the mended rules, not on rules about to change. Section 10's twenty
lives go on: they are the standard as section 8 left it, on ten lives, and stay as the row before the mend.

### 11.B, the sources read (23:09): two of my rules are against them; the mend, stated before its check

An agent read the primary sources on a newborn neuron's order of events (generic queries, nothing written by
it; [R] full text read, [F] full text through an extraction tool, [A] abstract; its list of 35 references is
in this session's record and the ones leaned on are named here).
- *The larval zebrafish's tectum, a neuron born at 4 days* (Boulanger-Weill et al. 2017, Curr Biol 27:1707
  [R]): day 1, 17 % answer to sight; day 2, answering but untuned; day 3, a tuned receptive field and
  correlations with its mature neighbours at the mature level; day 4, mature dendrites and receptive field;
  after it the field's place goes on moving and correlations are pruned to day 10; receptive fields sharpen
  to about 18 days [second-hand]. *Survival* (Hall & Tropepe 2018, J Neurosci 38:2000 [F]): dim light in the
  first five days after birth cuts survival, in days 5 to 11 it does not; the loss shows by day 16, so the
  death comes after the tuning is mature. Dim light does not change how many cells are made.
- *Inputs go on forming after survival is decided* (mouse dentate gyrus: survival's window is weeks 1 to 3,
  Tashiro et al. 2007 [F]; spines peak at 3 to 4 weeks "but further structural modifications take place for
  months", Zhao et al. 2006 [A]; connectivity changes to two months, Toni et al. 2007 [A]; olfactory bulb:
  spine turnover stays high at any age, Sailor et al. 2016 [A]).
- *Young neurons already act* (a four-week granule cell drives its targets, Temprana et al. 2015 [F];
  neuroblasts' GABA holds progenitors back, Liu et al. 2005 [F]; the differentiating daughter gives the
  Notch signal to its sister, Dong et al. 2012 [A]).
- *A point taken only when neighbours are active with the afferents:* shown in the dentate gyrus through
  GABA (Chancey et al. 2013 [A]; Ge et al. 2006 [F]); in the tectum the answer to sight (day 2) comes before
  the coupling to neighbours (day 3), and synchrony with mature cells stabilising synapses is the authors'
  proposal, untested. **Not established for the tectum.**
- *Where and whether cells are made:* at the rim, by anatomy (Raymond & Easter 1983 [A]; growth at the caudal
  margin in the zebrafish). Activity makes progenitors into neurons in Xenopus (Sharma & Cline 2010 [F];
  Bestman et al. 2012 [F]) and does not change proliferation in the larval zebrafish (Hall & Tropepe 2018).
- *What builds the map where little is seen:* the zebrafish has retinal waves at 2.5 to 3.5 days that reach
  the tectum (Zhang et al. 2016 [R]); tuning and topography do not need patterned sight (Niell & Smith 2005
  [A]); without any retinal axon all the tectum's cell types form in place (Sherman et al. 2023 [R]).

**The verdict on my rules.**
1. *"A kept site's points are frozen at its window's end"*: **against the sources.** Mine, and wrong.
2. *"Only a site with all its points acts on its neighbours"*: **against the sources.** Mine, and wrong.
3. *"A point is taken only with neighbours active"*: from the dentate gyrus; not established in the tectum.
   Kept as it is and said so.
4. *"A progenitor commits by the activity at its place"*: Xenopus's finding; not the larval zebrafish's, where
   making cells does not turn on light. Kept as it is and said so; the shuffle control (C) asks what the
   placing does. *My rule for deciding strong or small leaned on the shuffle being slower: withdrawn.* C is
   reported whichever way it falls and the decision rests on A, D, E and on what the mend below gives.
5. *Death at the window's end:* in the animal it comes days after the window. A departure, not mended now
   (one source, read through a tool; it only lengthens an unused site's stay).
6. *The animal builds most of its map without experience* (an inner programme, and waves of spontaneous
   activity that sweep neighbouring afferents together). The model has neither: its map is only what
   activity calls. **Said as a limit; the waves are the next candidate, with their source, after the mend is
   read** (they would give exactly what B found missing: neighbouring places active together).

**The mend (rules 2; organic/gaze_head.py `sheet_step`, `SHEET_RULES=2`; rules 1 are left as they were, so
that the lives running on them are not changed under way).** (i) A site kept at its window's end goes on
taking its points, by the same condition as before. (ii) Every living neighbour counts by the points it
holds, on a young site and on a progenitor: the sum of what the neighbours carry, over the points they hold
together, or over one whole site's worth if they hold less. With every neighbour whole this is rules 1's
number. Nothing else is changed; no number is changed.
*The check of the build, before any life* (out/tmp/sheet_check3.sh, started when 2.9 GB are available): (a) a
growing head's four minutes under today's file with rules 1 are the same to the last digit as under the file
before today's switches; (b) rules 2 and the three controls' switches run; (c) the grown head of life 23 with
rules 2 switched on lives thirty minutes more (out/tmp/sheet_diag2_s23_rules2.log). *Stated for (c):* the six
sites kept beside the patch with 3.7 to 4.5 points gain points (each by one or more in thirty minutes; they
took four in their twenty-five-minute window); a young site off the band has neighbours exciting it over
0.15 % of the time. Whether any site further off takes a point in thirty minutes: I do not know: read.
*If (a) fails the build is mended before anything else; if (c) shows no gain the mend does not do what the
sources say it should and is looked at again before any life.* Then: ten lives of the standard with rules 2
(`std7_s110..119`), and C, D, E on rules 2.

*The build's check, first part read (23:34; out/tmp/sheet_check3.log).* (b) holds: rules 2 and the controls'
switches run. **(a) does not hold as stated:** the old file and today's under rules 1 give the same birth
(119.8 s, place 91), the same points at every site and the same sound weights to the last digit, **but the
progenitors' drive and the eye's map differ from the fifth digit** (the drives' sum 9.68089 against 9.680669).
Today's file under rules 1 and under rules 2 give each other's numbers to the last digit (in four minutes no
site is yet half-joined, so the rules cannot differ). Read side by side, the default path does the same
arithmetic in the same order; and the eye's map is not touched by the lines that changed. What differs is
what depends on the picture's fine values (the drive, the eye's map) and not what depends on where things are
(births, points, the sound's weights): the mark of a picture drawn a little differently in one process, the
same thing sim-to-sim's check met (docs/RESEARCH_SIM2SIM.md). *Not concluded on that reading:*
`organic-sheetcheck4` runs new, old, new, old (out/tmp/sheet_check4.log). Both olds equal and apart from both
news: it is the file, and it is found and mended before any life. An old equal to a new: it is the run, and
it is one more case for the open question of the renderer, with this time a pair of four-minute runs that
show it. No life on rules 2 before this is read.

### The build's check, read whole (00:44, 2026-12-14): the mend does what the sources say; the fine values differ from run to run, not from file to file

*(c) The grown head of life 23 with rules 2 switched on, thirty minutes more* (out/tmp/sheet_diag2_s23_rules2.log).
The six sites kept beside the patch with 3.7 to 4.5 points now hold 9.0, 9.0, 8.7, 9.0, 9.0, 9.0: **the row
above the patch is whole**. *Stated* "each gains one point or more": **holds** (four to five each). Next to
them three sites have begun (0.6, 0.2 and 0.3 points); under rules 1 no site there ever held one. *Stated*
"a young site off the band has neighbours exciting it over 0.15 % of the time": **does not hold** (0.15 %
again over the 58 young sites seen: nearly all are still far from any site that holds points). *Read:* the
map spreads by sight one row at a time and slowly (a row was finished in thirty minutes that had half its
points); only the side above the patch had kept sites, none below. How far it goes in five hours is for the
lives to say.
*(a) The default path.* `organic-sheetcheck4` so far (new, old; two more to come): births and every site's
points the same again between the files, the fine values different again; and **today's file differs from
itself between the two checks** (the drives' sum 9.680669 then 9.692671; the points' sum 221.62 then 221.64).
So it is the run and not the file: two processes with the same code and seed do not give the same fine
values on this machine as it is tonight (forty processes drawing on one GPU), though they give the same
births. In check 3 two processes did give each other's numbers to the last digit. *Stated branch:* "an old
equal to a new" is not what came; what came is a new unequal to a new, which settles the same thing. The
statement "the same to the last digit" cannot be asked of two processes tonight, and my earlier checks that
passed it were on a quieter machine. One more look is cheap and is queued after check 4 (out/tmp/sheet_check5.sh:
today's file twice with Python's hash seed fixed): equal numbers would say the difference is an order of
iteration in our own code and not the GPU.
**The mend passes its check. Rules 2 are the standard growing head from now** (`HEAD_CENTRED=1 JOINT=1 RANGE=1
SHEET=6,4 SHEET_RULES=2`); section 10's lives (rules 1) stay as the row before the mend.

### The lives on rules 2 (stated 00:44, before any is run)

out/tmp/ng2.sh, started by `organic-ng2-go` at 4.5 GB each, in this order: three of the standard
(`std7_s110..112`), the sense that comes late, the day at half and double, the two controls (three lives each,
seeds 110 to 112), then the standard's other seven (`std7_s113..119`). Rows out/bench/orient_ng2_on.jsonl.
C, D and E are as stated in section 11, now on rules 2. *For the standard on rules 2, ten lives, beside
section 10's ten on rules 1 and the ten born whole (the same seeds):*
1. Section 10's statements 1 to 4 again (it grows; behind after the hour; level at 240 minutes more; the range).
2. In the dark at 240 minutes more within 0.10 of its twin on rules 1 in at least eight of ten (orienting by
   ear hangs on the band, which both rules grow alike).
3. More of the map is whole: at 240 minutes more over 50 sites hold all their points in at least eight of
   ten (rules 1: 44 in every life). How many, and whether any site further than one place from the band and
   the patch is whole: I do not know: read. If the count is 44 again in most lives the mend does not spread
   the map in a life and the limit stands as B found it, with the waves as the next candidate.
4. The examination with the camera at 240 minutes more is stated when these are whole.

*Check 4 whole (00:52).* new, old, new, old: one birth at the same moment and place in all four; the fine values
different in all four (the drives' sum 9.692671, 9.683257, 9.694153, 8.903098), the two news apart and the
two olds apart. **It is the run, not the file.** Check 5 (the hash seed fixed) follows.

*Check 5 (01:15): the hash seed fixed, the same file twice:* the fine values differ again (the drives' sum 9.694037
and 9.690032), the birth the same. So it is not an order of iteration that Python's hashing sets; what is
left is the drawing on a busy GPU or the timing of threads. Left there, said in docs/RESEARCH_SIM2SIM.md.

### Section 10's lives, the first hour (read 01:15; nine of ten whole; rules 1, the range learned; out/tmp/read_std6.py)

| life | born, died, living in the hour | sites with all points | dark: growing / twin born whole (control) | both senses: growing / twin | range learned |
|---|---|---|---|---|---|
| 110 | 35, 6, 53 | 31 | 0.148 / 0.364 (0.089) | 0.183 / 0.392 | 14.9 |
| 111 | 37, 2, 59 | 33 | 0.239 / 0.374 (0.048) | 0.257 / 0.396 | 15.0 |
| 112 | 35, 5, 54 | 37 | 0.375 / 0.447 (0.058) | 0.394 / 0.458 | 14.6 |
| 114 | 21, 0, 45 | 31 | 0.310 / 0.374 (0.109) | 0.299 / 0.406 | 15.0 |
| 115 | 33, 4, 53 | 30 | 0.241 / 0.385 (0.084) | 0.242 / 0.422 | 15.0 |
| 116 | 24, 6, 42 | 32 | 0.107 / 0.424 (0.093) | 0.102 / 0.417 | 14.8 |
| 117 | 21, 0, 45 | 34 | 0.240 / 0.373 (0.126) | 0.241 / 0.391 | 15.0 |
| 118 | 21, 0, 45 | 31 | 0.196 / 0.323 (0.083) | 0.198 / 0.293 | 15.0 |
| 119 | 30, 3, 51 | 32 | 0.219 / 0.399 (0.061) | 0.219 / 0.410 | 15.0 |

*Statement 1, its first half* (ten or more born in the hour in nine of ten): **holds** on the nine (21 to 37).
*Statement 2* (behind after the hour: under its twin in eight of ten, the median under 0.25): **holds** on
the nine (under in nine; median 0.239 against the twins' 0.374). Six of nine are already over twice their
control: more than section 8's three lives showed (one of three). *Statement 4, read:* **the range has not
moved from 15 degrees in any life** (14.6 to 15.0; the twins born whole end at 23.7 to 24.0): in its first
hour the growing head neither tires its neck nor brings its eye to the orbit's end, so nothing teaches the
range. Where it stands at 240 minutes more is the statement's second half. Life 113's hour is not whole yet.

*Section 10's lives as they go (03:00; not the read: that is at 240 minutes more).* The tenth hour is whole (life
113: dark 0.25 against its twin's 0.427): statements 1's first half and 2 hold on ten of ten (born 21 to 37;
under the twin in ten; median 0.239 against 0.380; seven of ten over twice their control); the range at 14.6
to 15.0 in all ten. At 60 minutes more, in the dark, the ten growing heads: 0.365, 0.346, 0.426, 0.458,
0.356, 0.416, 0.362, 0.372, 0.328, 0.395 (their twins after their first hour: 0.364, 0.374, 0.447, 0.427,
0.374, 0.385, 0.424, 0.373, 0.323, 0.399; the three twins that have lived on 60 minutes: 0.400, 0.374, 0.382).

### 11.G The model beside the animal (03:56, 2026-12-14; no run; the model's numbers are section 8's three lives under rules 1 and will be set again from the lives on rules 2)

| | the animal (source) | the model | the same? |
|---|---|---|---|
| born with | a part of its neurons: the larval fish some 78,000 of an adult's millions (Hill et al. 2003); one tectum 5,800 at a week | the eye's map with 24 of its 160 sites (15 %); every other part whole (108 of the head's 244 units at birth) | in kind, for one sheet only |
| where cells are added | at the sheet's rim, by anatomy: the tectum's caudal margin (Raymond & Easter 1983) | at any place touching a living site | the rim, yes; the model's rim is all round |
| what makes a cell | cells are made whatever the light (larval zebrafish: Hall & Tropepe 2018); in the tadpole sight turns progenitors into neurons (Sharma & Cline 2010) | a progenitor commits by the activity at its place | the tadpole's way, not shown in the fish |
| a newborn's first days | answers to sight by day 2, tuned and tied to its neighbours by day 3, mature by day 4 (Boulanger-Weill et al. 2017) | takes its nine points one by one, each when its neighbours are active with its own place; a "day" is 300 s | the order of sight before neighbours is not the model's (it asks for both at once) |
| what decides survival | activity in its first five days (NMDA receptors, BDNF); death comes days later (Hall & Tropepe 2018) | use through its own points within five days; death at the window's end | the window, yes; the delay of death, no |
| after survival | inputs go on forming and being pruned for weeks (Zhao et al. 2006; Sailor et al. 2016) | rules 1: frozen. Rules 2: goes on taking points | rules 2 only |
| young cells on others | they drive their targets and hold progenitors back (Temprana et al. 2015; Liu et al. 2005) | rules 1: nothing until whole. Rules 2: by the points they hold | rules 2 only |
| the share of the born that die | about half in many vertebrate populations and among adult-born neurons (Oppenheim 1991 and others, not opened); the larval fish's share is not known | 0.83 to 0.84 over five hours (three lives, rules 1) | higher than any figure found |
| where the dead were | where the sense did not reach them (dim light: the medial tectum) | off the band and the patch, where nothing kept them: 272 to 287 of some 300 born there | in kind |
| with the sense missing | reared dim: fewer survive; without the eye a newborn joins poorly, the map's cell types still form (Sherman et al. 2023) | with eyes alone, no site born in half an hour (three lives); raised deaf: question E | the model makes nothing without the sense; the animal makes the cells and loses some |
| what builds the map with little to see | an inner programme and retinal waves at 2.5 to 3.5 days (Zhang et al. 2016) | nothing | **lacking** |

*Read of the table.* The model has the fish's window for survival, its rim, and (under rules 2) inputs that go
on forming and young cells that act. It departs in three ways that a reader should be told: cells are made by
activity (the tadpole's finding, not the fish's); far more of the born die than any animal figure found; and
nothing builds the map where the senses are quiet. The first and third lean the same way: this model's map
is more a child of experience than the animal's is.

*Section 10's lives at 120 minutes more (04:56; not the read).* The ten growing heads in the dark: 0.402, 0.361,
0.423, 0.423, 0.392, 0.411, 0.426, 0.389, 0.348, 0.400. The three twins that have lived on to 240 minutes
more: 0.378, 0.391, 0.420.

### Section 10 read (07:42, 2026-12-14): ten lives of the growing head (rules 1, the range learned) are level with their twins; an hour after their first they already were

Ten lives whole to 240 minutes more, no errors (out/tmp/read_std6.py; the kept heads' maps read from
out/heads/gaze_std6_s*_on*_adult.pkl). The twins born whole: three have reached 240 minutes more; seven are
living on (two were stopped and started again at 00:19, the others waited for memory).

| life | dark: the hour, +60, +120, **+240** | twin born whole: its hour; +240 where reached | living / whole / kept with part of their points, at +240 | born / died in five hours | range learned: hour, +60, +240 |
|---|---|---|---|---|---|
| 110 | 0.148, 0.365, 0.402, **0.389** | 0.364; 0.378 | 102 / 44 / 13 | 464 / 386 | 14.9, 23.9, 24.0 |
| 111 | 0.239, 0.346, 0.361, **0.387** | 0.374; 0.391 | 125 / 50 / 24 | 494 / 393 | 15.0, 23.6, 24.0 |
| 112 | 0.375, 0.426, 0.423, **0.416** | 0.447; 0.420 | 98 / 44 / 10 | 472 / 398 | 14.6, 24.0, 23.9 |
| 113 | 0.250, 0.458, 0.423, **0.448** | 0.427 | 108 / 45 / 15 | 481 / 397 | 14.9, 24.0, 24.0 |
| 114 | 0.310, 0.356, 0.392, **0.401** | 0.374 | 103 / 45 / 14 | 468 / 389 | 15.0, 22.3, 23.9 |
| 115 | 0.241, 0.416, 0.411, **0.401** | 0.385 | 110 / 43 / 14 | 490 / 404 | 15.0, 24.0, 23.4 |
| 116 | 0.107, 0.362, 0.426, **0.455** | 0.424 | 108 / 45 / 13 | 431 / 347 | 14.8, 23.2, 24.0 |
| 117 | 0.240, 0.372, 0.389, **0.377** | 0.373 | 102 / 44 / 14 | 462 / 384 | 15.0, 23.9, 23.9 |
| 118 | 0.196, 0.328, 0.348, **0.332** | 0.323 | 106 / 44 / 17 | 466 / 384 | 15.0, 23.4, 23.6 |
| 119 | 0.219, 0.395, 0.400, **0.407** | 0.399 | 99 / 44 / 10 | 484 / 409 | 15.0, 23.5, 23.6 |

1. *It grows* (ten or more born in the hour in nine of ten): **holds** (21 to 37, ten of ten). *At 240 minutes
   more the band's two rows whole in eight*: **holds** (ten of ten). *Between 70 and 95 sites living*: **fails**:
   98 to 125 in all ten. More live than in section 8's three lives (79 to 85), and more are kept with part of
   their points (10 to 24 against 6 or 7): these heads move their eyes over a learned range, those did not.
2. *Behind after the hour*: **holds** (under its twin in ten of ten; median 0.24 against 0.38).
3. *Level at 240 minutes more* (0.30 or more in eight of ten): **holds**, ten of ten (0.33 to 0.46; median
   0.40). *Within 0.10 of its twin at the same age in eight*: three of three so far (0.011, 0.004 and 0.004
   apart); seven twins to come. Beside the twins' own first hour all ten are within 0.03 or above.
4. *The range* (not known after the hour; 23 degrees or more at 240 minutes more in eight): at the hour it
   had not moved (14.6 to 15.0); **at 60 minutes more it is at 22.3 to 24.0 and at 240 at 23.4 to 24.0, ten of
   ten: holds.**
*Read, not stated.* **Sixty minutes after its first hour the growing head is already where its twin was after
its hour** (0.33 to 0.46 against 0.32 to 0.45), and it gains little after. The grown map is again the patch
and the band: 44 sites with all their points in six lives, 43 to 45 in three, 50 in one (life 111, where six
sites beside the patch became whole inside their window). 431 to 494 are born and 347 to 409 die in five
hours: 0.79 to 0.85 of the born.
*What can be said on ten lives:* a head born with 15 % of its eye's map, growing it by these rules, orients by
ear as its twin born whole does, about an hour later, with 27 to 31 % of the map whole. *Its limits:* section
11's (the band's place is given; sight alone grows nothing under rules 1; the day is mine); the twins' rows
at 240 minutes more for seven lives are still to come; these are rules 1, which the sources contradict in
two places, and the standard is now rules 2 (`std7`, three lives living).

### The camera at 240 minutes more, ten lives (stated 07:42, before any is run)

The ten kept growing heads at 240 minutes more and the twins at the same age take the standard examination
with both senses, with the ears off and in the dark again (out/tmp/exam_kept.py, `organic-exam-std6`, rows
out/bench/orient_std6_exam.jsonl; the three twins that exist now, the other seven when they have lived on).
*Stated* (section 8's three lives: within 0.06 with both senses; with the ears off under the twin by 0.02 to
0.05): (a) with both senses within 0.10 of its twin in at least eight of ten; (b) with the ears off under its
twin in at least seven of ten, and by 0.05 or more in fewer than half (sight alone scores low for both
heads: the examination hardly sees what the band lacks, as said in section 11).

### Two things read on the way (10:42, 2026-12-14)

*E, statement 1 read (the hour is whole for the three raised deaf):* "growing and deaf, fewer than five sites
born in the hour in at least two of three" **fails**: 31, 17 and 13 born (10, 6 and 9 dead), none of them
whole by the hour's end (24 or 25 sites whole: the patch). Under rules 2 and with the range learned, an hour
of sight alone does make cells be born; it does not make them whole. Section 8's "none in the half hour with
eyes alone" was rules 1 with the range held; here, in the same half hour, 2 to 5 are born under rules 1 and 2
to 12 under rules 2. E's other two statements are read at 240 minutes more (they live on with ears now).

*Two lives that should be one.* `std7_s110` and `ng2_deafgrow_s110` have the same seed, the same code and the
same settings for their first half hour (eyes only, the same room). Their examinations at birth are equal to
the last digit; **after the half hour they are not the same life**: 5 sites born against 12, the reflex's
slope 0.80 against 0.45, saccades 0.05 against 0.08 a second (the score with eyes is 0.074 in both). This is
the run-to-run difference of the fine values (docs/RESEARCH_SIM2SIM.md; this morning's checks 4 and 5)
carried forward by learning and, in a growing head, amplified by births. **What it means for every paired
comparison in this project:** on this machine as it is, a twin of the same seed is a fresh draw from the same
rules, not a replay. The paired reads ("within 0.10 of its twin") are therefore reads of two draws, and the
ten-life medians are what carries the claims. Said in the limits when this is written up.

### Read on the way (12:30, 2026-12-14)

*Section 10's twins.* Two more twins born whole have reached 240 minutes more (lives 113 and 114: 0.430 and
0.379 in the dark, the growing heads 0.448 and 0.401). Statement 3's paired half: **five of five within 0.10**
(0.011, 0.004, 0.004, 0.018, 0.022 apart). Five twins (115 to 119) are living on. The camera examination
(section 10, stated 07:42) has head 110 whole and 111 begun; the rest wait in the launcher.

*The first life on rules 2 whole to 240 minutes more* (`std7_s110`; out/tmp/read_sheet240.py on its kept head,
beside section 10's life of the same seed on rules 1):

| | dark: hour, +60, +120, +240 | living / whole / kept with part of their points | born / died in five hours | whole sites by row of the window, the first row to the tenth (the patch is rows 4 to 7, the band rows 5 and 6) |
|---|---|---|---|---|
| rules 2 (`std7_s110`) | 0.312, 0.313, 0.402, **0.381** | 120 / **79** / 6 | 433 / 337 | 1, 1, 3, 8, 16, 16, 12, 13, 9, 0 |
| rules 1 (`std6_s110`) | 0.148, 0.365, 0.402, **0.389** | 102 / 44 / 13 | 464 / 386 | 0, 0, 0, 6, 16, 16, 6, 0, 0, 0 |

On one life of ten, so nothing is held or failed yet: *statement 3* (over 50 whole in eight of ten) has its first
life at 79; **whole sites stand further than one place from the patch and the band** (rows 1, 2 and 9: eleven
sites), which section 11.B found no life on rules 1 could make. The mend spreads the map in a life. *Statement
2* (within 0.10 of the rules-1 life in the dark at +240): 0.008 apart on this one. Of the born, 0.78 die (rules 1
on this seed: 0.83). Lives 111 and 112 are at 120 minutes more (0.346, 0.438); 113 to 119 are queued.

*Section 9's first large growing life whole* (13:28; `sheet64_grow_s120`, rules 1, the 64 x 40 map born as its 24 x 16
patch). Dark: the hour 0.250, +60 0.330, +120 0.386, +240 **0.402**; its twin born whole: 0.189, 0.409, 0.417
(+240 to come). Its map at +240: 481 living, 464 whole; **the band's two rows whole from side to side (64 and
64)** and not one whole site off the patch and the band; 107 born and 10 dead in five hours (the 16 x 10 map:
430 to 490 born, eight in ten dead). On one life of three: statement 1 holds here; statement 3 holds for the
growing head; statement 2 (at or under its twin at each age) **does not hold at the hour** (0.250 against
0.189) and holds at +60 and +120. Read when the three pairs are whole.

### Section 10 whole (14:26, 2026-12-14): all ten twins born whole at 240 minutes more

| life | 110 | 111 | 112 | 113 | 114 | 115 | 116 | 117 | 118 | 119 |
|---|---|---|---|---|---|---|---|---|---|---|
| growing, dark at +240 | 0.389 | 0.387 | 0.416 | 0.448 | 0.401 | 0.401 | 0.455 | 0.377 | 0.332 | 0.407 |
| twin born whole, dark at +240 | 0.378 | 0.391 | 0.420 | 0.430 | 0.379 | 0.436 | 0.459 | 0.401 | 0.360 | 0.410 |
| growing less twin | +0.011 | -0.004 | -0.004 | +0.018 | +0.022 | -0.035 | -0.004 | -0.024 | -0.028 | -0.003 |

Statement 3's paired half (within 0.10 of its twin at the same age in eight of ten): **holds, ten of ten**, and
every pair is within 0.035. Medians: growing 0.401, born whole 0.406. The growing head is under its twin in
seven pairs of ten by 0.003 to 0.035: if a cost is left at +240 it is about a hundredth, under what two draws of
one seed differ by on this machine ("Two lives that should be one"). **Section 10 is read whole:** statements 1
(but the count of living sites, 98 to 125 against 70 to 95), 2, 3 and 4 hold on ten lives.

### The first three lives on rules 2 at 240 minutes more (14:26; std7_s110..112; out/tmp/read_sheet240.py)

| life | dark: hour, +60, +120, **+240** | the same seed on rules 1, +240 | living / whole / kept with part | born / died | whole sites by row, first to tenth (rules 1 in brackets) |
|---|---|---|---|---|---|
| 110 | 0.312, 0.313, 0.402, **0.381** | 0.389 | 120 / **79** / 6 | 433 / 337 | 1, 1, 3, 8, 16, 16, 12, 13, 9, 0 (0, 0, 0, 6, 16, 16, 6, 0, 0, 0) |
| 111 | 0.230, 0.345, 0.346, **0.351** | 0.387 | 148 / **125** / 4 | 395 / 271 | 13, 12, 16, 15, 16, 16, 12, 11, 7, 7 (1, 1, 1, 9, 16, 16, 6, 0, 0, 0) |
| 112 | 0.342, 0.396, 0.438, **0.428** | 0.416 | 118 / **80** / 2 | 416 / 322 | 2, 1, 2, 7, 16, 16, 13, 12, 2, 9 (0, 0, 0, 6, 16, 16, 6, 0, 0, 0) |

On three of ten (the statements are read at ten): *statement 3* (over 50 whole in eight of ten): three of three
(79, 125, 80 against 44, 50, 44 on rules 1); **life 111 has grown 125 of its 160 sites whole, every row of the
window has whole sites in all three, and in life 111 the first three rows are nearly whole.** *Statement 2*
(within 0.10 of the rules-1 life in the dark): three of three (-0.008, -0.036, +0.012). *Section 10's
statements again:* born ten or more in the hour, three of three (23 to 42); under the twin born whole after the
hour, three of three; 0.30 or more at +240, three of three; the range at 14.9 to 15.0 after the hour (read at
+240 when all ten are whole). Fewer of the born die on rules 2 (0.69 to 0.78 against 0.79 to 0.85). **What
this says, held until ten:** with the two rules that the sources contradicted mended, the map no longer stops
at the patch and the band; orienting by ear, which needs only the band, is the same. Whether the larger grown
map does anything the examination can see is a question for sight (the camera examination at +240, stated in
section 10, to be run on these heads too).

### E read whole (15:54, 2026-12-14): a sense that comes late (rules 2; three raised deaf growing, three born whole)

| life | growing, dark: +60, +120, **+240** (control at +240) | born whole and raised deaf, dark at +240 | growing less whole | growing map at +240: living / whole / kept part; born / died | whole sites by row, first to tenth |
|---|---|---|---|---|---|
| 110 | 0.308, 0.380, **0.385** (0.070) | 0.381 | +0.004 | 138 / 107 / 9; 388 / 274 | 10, 10, 9, 12, 16, 16, 9, 10, 7, 8 |
| 111 | 0.312, 0.378, **0.384** (0.049) | 0.371 | +0.013 | 150 / 136 / 1; 338 / 212 | 16, 16, 16, 16, 16, 16, 14, 12, 8, 6 |
| 112 | 0.063, 0.424, **0.429** (0.057) | 0.438 | -0.009 | 103 / 61 / 3; 374 / 295 | 0, 1, 1, 6, 16, 16, 8, 9, 4, 0 |

*Statement 1* (fewer than five born in the deaf hour) failed at 10:42 (13 to 31 born). *Statement 2* (with the ears
the band grows whole by +240 in two of three): **holds, three of three** (rows 5 and 6 whole, 16 and 16, in all).
*Statement 3* (0.30 or more in the dark at +240 and within 0.10 of its twin raised deaf, in two of three):
**holds, three of three** (within 0.013). Life 112 was still at its control's level 60 minutes after the ears
came (0.063) and level with its twin 60 minutes later. *Read, not stated:* raised deaf and then hearing, two of
the three grow more of the map whole (107 and 136 of 160) than any life that heard from birth on the same rules
(79 to 125); one life is not a count, and the deaf hour's births (sight alone, rules 2) are the likely source,
which a read of where they were born would show.

### Read on the way (17:10, 2026-12-14)

*Section 9, the second large growing life whole* (`sheet64_grow_s121`, rules 1). Dark: the hour 0.277, +60
0.298, +120 0.362, +240 **0.373** (control 0.127); its twin born whole: 0.142, 0.229, 0.392 (+240 to come). Its
map at +240: 464 living, 464 whole, 93 born and 13 dead; **the band's two rows whole from side to side again
(64 and 64), nothing whole off the patch and the band**. Statement 1 holds in both lives whole; statement 2
(at or under its twin at each age) does not hold at the hour (0.277 against 0.142) nor at +60 (0.298 against
0.229) and holds at +120: the same order as life 120. Statement 3 holds for both growing heads. Life 122's
pair and the twins' +240 are to come.

*Section 10's camera examination, the growing heads 110 to 116 whole* (the twins' rows come after 117 to 119
in the same unit, so nothing is read against statements (a) and (b) yet). Both senses 0.359 to 0.455; ears
off 0.081 to 0.223 (median 0.129); camera dark 0.387 to 0.455.

### Read on the way (19:13, 2026-12-14; nothing here is a statement's read)

*D, the day at half (`ng2_day150_s110..112`, rules 2), at 120 minutes more.* Two of three heads are going
quiet, not growing: in the dark 0.22, 0.10, 0.105 (s110: the hour, +60, +120) and 0.188, 0.216, 0.084 (s112),
while s111 rises 0.147, 0.292, 0.351. Their maps are not what differs: the band's two rows are whole by +120
in s110 and s111 (16 and 16; 44 sites living, none dead) and nearly in s112 (13 and 13). What differs is the
head's use of them: driven saccades fall to 0.30 and **0.01 a second** (s111: 0.76; the standard: 1.5 to 1.7),
the eye's range learned from the joint shrinks to 8.8 and 11.2 degrees (s111: 20.1; it shrinks when the eye
sits at the orbit's edge more than the neck aches or tires), and the sound map's fit to the eye's falls (0.30,
0.36 against 0.71). The day at half changes only the sheet's three times (a progenitor's memory, the hold on
its neighbours, a newborn's window: organic/gaze_head.py `grow_sheet`), so whatever quiets these heads goes
through the sites that are born and kept twice as fast. The day at double (`day600`) is at 0.376 to 0.379 at
+60 in all three. D is read at +240 as stated; if it fails there, what is looked at next is where the eye sits
in its orbit through an examination and the motor commands of the sites born, against s111 and the standard.

*Rules 2's ten, at the hour.* std7_s113 is at 0.055 in the dark with its sound map reversed against the eye's
(r = -0.41), the case of a map learned the wrong way round; s114 0.324, s115 0.186. Read at 240 minutes more.

*The camera examination:* the ten growing heads are whole (ears off 0.080 to 0.223, median 0.128; both senses
0.332 to 0.455); the twins born whole have begun (110: both 0.374, ears off 0.129). Read when the ten twins are in.

*On the way (20:09).* std7_s113, whose sound map was reversed after its hour (0.055), is at **0.378 at +60**: the
map turned round in living on, as the swapped-ears lives do. Section 9's third growing life (`sheet64_grow_s122`)
at +240: 0.341 in the dark (control 0.064), so statement 3 holds for the three growing heads; its map and the
twins' +240 are read when the machine has room for the reader (2.0 GB available now). The camera examination's
twins: 110 both 0.374, ears off 0.129, dark 0.378; 111 0.405, 0.219, 0.391; 112 both 0.457, ears off 0.162.

### D read for the day at half (21:06, 2026-12-14): it fails

*Stated (11, D):* at the day at half and at double, the band's two rows whole at 240 minutes more and the dark
within 0.10 of the standard twin, in at least two of three each. The standard twins are rules 2's lives of the
same seeds (`std7_s110..112`: 0.381, 0.351, 0.428 at +240).

| the day at half (`ng2_day150`) | the hour | +60 | +120 | +240 (control) | its twin at +240 | sites living / born / died by +240 |
|---|---|---|---|---|---|---|
| s110 | 0.220 | 0.100 | 0.105 | **0.136** (0.094) | 0.381 | 44 / 20 / 0 |
| s111 | 0.147 | 0.292 | 0.351 | to come | 0.351 | 44 / 20 / 0 at +120 |
| s112 | 0.188 | 0.216 | 0.084 | **0.112** (0.083) | 0.428 | 40 / 21 / 5 |

The band is whole (or within three sites of it) in all three, but the dark is under its twin by 0.245 and 0.316
in two of three, so **D fails at the day at half**, whatever s111 gives. The two heads orient at their
controls' level: they have not learned and lost a map, they have stopped using it (driven saccades 0.60 and
0.23 a second at +240 against 1.56 to 1.62 for the twins; the eye's range learned from the joint 7.5 and 5.3
degrees against 24). One thing the half day does that is plain in the numbers: **births nearly stop once the
band is whole** (20 or 21 born in five hours; the standard twins 433 born and 337 dead, 120 living): with a
progenitor's memory of half the time, a place must be driven twice as often to commit, and only the band's
places are. The day at double is read at +240 (0.367 to 0.441 at +120).

*By the rule set before (section 11, "What will decide it"):* D fails, so the growing map is **a knob said with
rigour, not a strong point**: its result hangs on a number I chose. That is what the paper says. It does not
change that birth and death stay in the standard head (Kris, 2026-12-13; the project's rule that a mechanism
the animal has stays on); it changes what may be claimed of them. Why the two heads stop using their map is
looked at now (out/tmp/d150_diag.py, `organic-d150-diag`: the map's slope over the living sites only, and
where the eye sits in its orbit through one examination, against s111 and two standard twins).

*The look at why, read (21:11; out/tmp/d150_diag.log; one examination room each, dark, two minutes).*
| head | living | map's slope, living sites only | eye's range | the eye's mean distance from the orbit's middle | at the orbit's edge | saccades a second | neck moves a minute |
|---|---|---|---|---|---|---|---|
| day150 s112, +240 | 40 | 1.08 | 5.3 | 2.3 | 0.01 | 0.18 | 3.0 |
| day150 s110, +240 | 44 | 1.13 | 7.5 | 5.6 | 0.02 | 0.36 | 5.5 |
| day150 s111, +120 | 44 | 1.22 | 20.1 | 12.1 | 0.06 | 0.86 | 19.5 |
| std7 s112, +240 | 118 | 1.06 | 23.9 | 13.9 | 0.06 | 1.57 | 15.5 |
| std7 s110, +240 | 120 | 1.07 | 24.0 | 15.3 | 0.08 | 1.48 | 18.5 |

- **The living sites' map is right in all five** (slope 1.06 to 1.22). The examination's `eye_map_slope_yaw`
  (0.68 here) fits all 160 sites, the unborn at their birth value of a third, so **for a growing head it is not
  the map's slope**; it is not used for growing heads anywhere in the paper and is said so here.
- **My first guess is out:** the quiet heads' eyes are not held at the orbit's edge (1 and 2 % of the time);
  they sit near the middle and seldom move.
- **What comes first, from the rows of living on:** the sound map's fit to the eye's falls before the saccades
  do. s110: r 0.54 at the hour, **0.08 at +60** (saccades still 0.67 a second), then 0.30 and 0.39; s112: 0.66,
  0.53, **0.36 at +120** with saccades 0.01. In s111 and the standard twins it holds (0.59 to 0.73 throughout).
  So in two of three heads with the day at half the ears' map is unlearned in living on, and the head then
  stops being called to turn. Why it is unlearned when births stop is not found; what the sound map learns from
  is what the eye sees changing while a sound is heard, through the sites that exist (44 here, 118 to 120 in the
  twins), and s111 has 44 too and keeps its map. Left open with this order of events.

### Read on the way (22:11, 2026-12-14)

*Section 7, statement 1 read (the 10,548-unit head born whole, after the standard hour; out/bench/orient_gaze_size4_128x80_d256_s*.log):*

| life | born | lived with eyes, tested with eyes | both senses | ears off | camera dark | control | eye's map slope | sound map r |
|---|---|---|---|---|---|---|---|---|
| s30 | 0.127 | 0.154 | 0.189 | 0.134 | **0.171** | 0.118 | 0.40 | 0.38 |
| s31 | 0.134 | 0.144 | 0.287 | 0.146 | **0.314** | 0.095 | 0.40 | 0.61 |
| s32 | 0.190 | 0.127 | 0.219 | 0.221 | **0.191** | 0.102 | 0.39 | 0.48 |

Stated: under 0.15 in the dark in three of three. **It fails: none is under 0.15.** One life orients (s31, 3.3
times its control), one is near twice its control (s32, 1.9 times), one a little above (s30, 1.4 times). The
2,740 and 6,004-unit heads were at their controls in all three lives after the same hour (0.12 to 0.17 against
0.08 to 0.12), so the largest head is not the worst after the hour, though its eye's map is the least
calibrated (slope 0.39 to 0.40, against 0.49 to 0.51 at 2,740). Three lives, one examination each: an order,
not a law. Its numbers: 10,240 sites, 256 direction cells, 52 others = 10,548 units; 81,700 learned connections
(the sound map 256 x 239 = 61,184, the eye's map 20,480, 36 others; out/tmp/count_conn.py). The hour took the
machine some 48 hours a life (eyes alone 16 to 18 h, eyes and ears 30 h, at Nice=19 beside everything). At that
pace living on to 960 minutes more is some 20 days; they go on (patience). Statements 2 and 3 are read there.

*The 6,004-unit heads living on a second time (`organic-big-on96`), against the first time:* s30 0.082, 0.104 at
+60, +120 (first time 0.068, 0.103); s31 0.407, 0.421 (first 0.078, 0.173); s32 0.467, 0.483 (first 0.452, 0.460).
Two of three follow their first time; s31 learned an hour sooner this time. Two lives of one kept head are two
draws, not replays, as known. Read at +240 against 0.36, 0.44, 0.47.

*D, the day at half, the third head:* `ng2_day150_s111` at +240 0.344 (control 0.059) against its twin's 0.351:
it holds, with 44 sites living (20 born, none dead; the band 16 + 16 and 6 + 6 beside it). D at the half day is
one of three. *The day at double, the first at +240:* `ng2_day600_s110` 0.376 (twin 0.381): it holds, and its
whole map has grown, **160 of 160 sites living** (180 born, 44 dead); s111 and s112 at +120 have 150 and 128 of
160 whole (out/tmp/read_d_2208.log). So the day sets how far the map grows past the band: at half 40 to 44
sites, at the standard day 118 to 120, at double all 160. Read at +240 for all three.

*The camera examination:* seven twins of ten whole (std5_s110..116); read at ten.

### C and D read whole on rules 2 (23:09, 2026-12-14; out/tmp/read_cd.py, out/tmp/read_cd.log)

Twins: `std7_s110..112` (rules 2), in the dark at +240 0.381, 0.351, 0.428; at +60 0.313, 0.345, 0.396.

| life | the hour: new living sites in the band's rows (rows 4, 5; the patch's 12 taken off) | +60 dark | +240 dark (control) | +240 living / whole of 160 | born / died by +240 |
|---|---|---|---|---|---|
| std7 s110 | 10 | 0.313 | 0.381 (0.073) | 120 / 79 | 433 / 337 |
| std7 s111 | 8 | 0.345 | 0.351 (0.063) | 148 / 125 | 395 / 271 |
| std7 s112 | 8 | 0.396 | 0.428 (0.061) | 118 / 80 | 416 / 322 |
| shuffle s110 | 4 | 0.364 | 0.376 (0.068) | 152 / 132 | 344 / 216 |
| shuffle s111 | 6 | 0.338 | 0.353 (0.055) | 156 / 144 | 328 / 196 |
| shuffle s112 | 4 | 0.345 | 0.424 (0.053) | 151 / 123 | 378 / 251 |
| no death s110 | | 0.375 | 0.383 (0.061) | 160 / 160 | 136 / 0 |
| no death s111 | | 0.362 | 0.386 (to come) | 160 / 160 | 136 / 0 |
| no death s112 | | 0.388 | 0.388 (to come) | 160 / 160 | 136 / 0 |
| day at double s110 | | 0.376 | 0.376 (0.064) | 160 / 160 | 180 / 44 |
| day at double s111 | | 0.377 | 0.385 (0.063) | 160 / 160 | 170 / 34 |
| day at double s112 | | 0.379 | 0.420 (0.058) | 160 / 160 | 187 / 51 |

- **C, no death: holds.** Over 120 sites living in three of three (160: every site born is kept and the map
  fills; births stop at 136 when no place is left) and in the dark within 0.10 of the twin in three of three
  (+0.002, +0.035, -0.040). Death is not what makes the head orient; it is what keeps the map small.
- **C, the shuffle: fails.** The first part holds (at the hour fewer new living sites in the band's rows than the
  twin in three of three: 4, 6, 4 against 10, 8, 8), the second does not (at +60 under the twin by 0.05 or more
  in one of three: s112 by 0.051; s110 is 0.051 *above*, s111 0.007 under). The band fills more slowly when
  births are dealt out at random, but the head is not behind for it, and at +240 it is level (-0.005, +0.002,
  -0.004) with more of the map grown (151 to 156 living, against 118 to 148). In this room **where cells are born
  does not matter to orienting.** By section 11's rule this is the second way to "small, with rigour".
- **D at double: holds** in three of three (band whole, the whole map whole, dark within 0.10: -0.005, +0.034,
  -0.008). **D as stated (at both) fails**, on the half day (read at 21:06).
- **Section 11 decided:** A holds (ten of ten level at +240, rules 1), E holds in what it asks (the band is built when the ears come, and
  the head is level with its twin: statements 2 and 3; statement 1 failed, sight alone made 13 to 31 births in the
  deaf hour), D fails at half, and the
  shuffle does as well as the rule. So the growing map is **a knob said with rigour**: the head reaches the same
  orienting when its map grows by these rules, an hour later; what decides how much of the map grows is the day
  and whether the unused die, not where the births are put. The paper's paragraph says this with the numbers.

### Section 9 read whole (23:10, 2026-12-14): the large map grows its band in three of three; at the hour the growing head is not behind its twin

Rules 1, the 64 x 40 map born as a patch of 24 x 16 (384 sites), three lives, against twins born whole (the same seeds).
Dark (sound map's r from the eye):

| seed | the hour: growing / whole | +60 | +120 | +240 (controls) | growing map at +240: living / whole; born / died |
|---|---|---|---|---|---|
| 120 | 0.250 (0.79) / 0.189 (0.48) | 0.330 / 0.409 | 0.386 / 0.417 | 0.402 / 0.413 (0.085 / 0.103) | 481 / 464; 107 / 10 |
| 121 | 0.277 (0.67) / 0.142 (0.26) | 0.298 / 0.229 | 0.362 / 0.392 | 0.373 / 0.365 (0.127 / 0.105) | 464 / 464; 93 / 13 |
| 122 | 0.099 (-0.29) / 0.333 (0.66) | 0.199 / 0.334 | 0.340 / 0.351 | 0.341 / 0.352 (0.064 / 0.074) | 479 / 464; 113 / 18 |

- *(1) The band whole from side to side by +240, and under a tenth of the places off the patch and band grown:*
  **holds, three of three** (rows 20 and 21 whole, 64 and 64; no whole site off the patch and band; 0 to 17
  living there of 2,096 places; out/tmp/read_sheet64_s122.log).
- *(2) The growing head not sooner: at or under its twin at each age in two of three:* **fails at the hour**
  (two of three growing heads above their twins, by 0.061 and 0.135; the third under by 0.234); holds at +60
  (two of three), +120 (three of three) and +240 (two of three). What I set for a failure: "the eye's map and not
  the sound's was the brake, and the paper's reading is wrong". What the rows show is narrower: where the growing
  head is ahead at the hour, its sound map is further along (r 0.79 and 0.67 against 0.48 and 0.26), and where it
  is behind, its sound map is reversed (-0.29, turned round by +120 as std7_s113's was). So the sound map is still
  what is unfinished; what is new is that a head with fewer eye sites finished it sooner in two lives of three.
  The paper's sentence that the hour was too short and the head was not the problem is kept, with this added
  plainly; three pairs, two draws each, do not settle it.
- *(3) Both at 0.30 or more in the dark by +240 in two of three:* **holds, six of six** (0.341 to 0.413).

### The camera at 240 minutes more, ten lives, read (00:11, 2026-12-15; out/bench/orient_std6_exam.jsonl)

Rules 1, the ten growing heads (`std6_s110..119_on240`) and their twins born whole (`std5_s110..119_on240`).
Medians, growing / whole: both senses 0.397 / 0.404; ears off 0.128 / 0.154; dark 0.401 / 0.405.

| seed | 110 | 111 | 112 | 113 | 114 | 115 | 116 | 117 | 118 | 119 |
|---|---|---|---|---|---|---|---|---|---|---|
| both senses, growing / whole | .359 / .374 | .370 / .405 | .455 / .457 | .429 / .455 | .389 / .398 | .432 / .402 | .431 / .446 | .401 / .388 | .332 / .357 | .393 / .420 |
| ears off, growing / whole | .086 / .129 | .223 / .219 | .081 / .162 | .147 / .188 | .119 / .113 | .129 / .202 | .133 / .149 | .127 / .139 | .080 / .125 | .149 / .159 |

- (a) with both senses within 0.10 of its twin in at least eight of ten: **holds, ten of ten** (within 0.035).
- (b) with the ears off under its twin in at least seven of ten, by 0.05 or more in fewer than half: **holds**
  (under in eight; by 0.05 or more in two, seeds 112 and 115).
So with the camera on, the growing head (rules 1) is level with its twin, and by sight alone it is a little
lower (median 0.128 against 0.154), as the band it lacks would make it; both are low by sight alone in this room.
The std7 lives (rules 2) on the way: s113 0.404 (control 0.067), s114 0.380 (0.121), s115 0.430 (0.089), s116
0.467 at +240; s117 to s119 to come.

### Rules 2's ten read whole (01:11, 2026-12-15; out/tmp/read_std6.py std7, out/tmp/read_std7.py and its log)

| seed | 110 | 111 | 112 | 113 | 114 | 115 | 116 | 117 | 118 | 119 |
|---|---|---|---|---|---|---|---|---|---|---|
| born in the hour | 42 | 30 | 23 | 15 | 26 | 16 | 33 | 25 | 45 | 23 |
| dark after the hour (twin born whole) | .312 (.364) | .230 (.374) | .342 (.447) | .055 (.427) | .324 (.374) | .186 (.385) | .324 (.424) | .211 (.373) | .289 (.323) | .243 (.399) |
| dark at +240 (control) | .381 (.073) | .351 (.063) | .428 (.061) | .404 (.067) | .380 (.121) | .430 (.089) | .467 (.079) | .398 (.061) | .352 (.067) | .403 (.092) |
| twin born whole at +240 | .378 | .391 | .420 | .430 | .379 | .436 | .459 | .401 | .360 | .410 |
| rules 1, the same seed, at +240 | .389 | .387 | .416 | .448 | .401 | .401 | .455 | .377 | .332 | .407 |
| living / whole at +240 | 120 / 79 | 148 / 125 | 118 / 80 | 125 / 78 | 145 / 121 | 136 / 102 | 130 / 96 | 134 / 101 | 139 / 110 | 113 / 72 |
| born / died by +240 | 433 / 337 | 395 / 271 | 416 / 322 | 389 / 288 | 370 / 249 | 363 / 251 | 423 / 317 | 394 / 284 | 394 / 279 | 440 / 351 |
| range at +240, degrees | 24.0 | 24.0 | 23.9 | 24.0 | 23.9 | 24.0 | 24.0 | 23.9 | 24.0 | 24.0 |

*Section 10's statements again:* (1) ten or more born in the hour, ten of ten; the band whole at +240, ten of
ten; but living 113 to 148, not 70 to 95 (rules 1 failed this count too, 98 to 125): **holds but the count**.
(2) under its twin after the hour, ten of ten, **but the median is 0.266, not under 0.25**: the half on the
median fails (rules 1: 0.24). (3) 0.30 or more at +240, ten of ten; within 0.10 of its twin, ten of ten (every
pair within 0.03; medians 0.401 against 0.406): **holds**. (4) range 23 or more at +240, ten of ten (23.9 to
24.0): **holds**.
*Rules 2's own:* (2) within 0.10 of the rules-1 life of its seed at +240: **ten of ten** (within 0.044). (3) over
50 sites whole at +240: **ten of ten** (72 to 125, against 44 to 50 on rules 1); every life has whole sites
in eight to ten of the ten rows. So with the two rules mended the map spreads past the band in every life (69 to
79 of every 100 born die, against 79 to 85), and orienting by ear is the same as on rules 1 and as the head born
whole. The paper's ten pairs (rules 1) are kept as they are and rules 2's ten are set beside them.

### The camera at 240 minutes more on rules 2 (stated 01:11, before any is run)

The ten kept heads `std7_s110..119_on240` take the standard examination with both senses, with the ears off and
in the dark (out/tmp/exam_kept.py, as for rules 1; `organic-exam-std7`, out/tmp/exam_std7.sh, one head after
another; rows out/bench/orient_std7_exam.jsonl). The twins born whole are those already examined.
*Stated:* (a) with both senses within 0.10 of its twin in at least eight of ten (rules 1: ten of ten, within
0.035). (b) with the ears off, the ten's median at or above rules 1's growing heads' (0.128): held at about even,
since far more of the map is whole now (72 to 125 sites against 44 to 50) but sight alone scores low for every
head in this room (0.08 to 0.22), so the measure may not see what the larger map adds. (c) under its twin with
the ears off by 0.05 or more in fewer than three of ten (rules 1: two).

### Section 7, statement 3: the smoothness exam begun on the kept ages (02:13, 2026-12-15; nothing read)

Section 7 said the smoothness exam of section 6 would run at each kept age; it had not. `organic-smooth-big`
(out/tmp/smooth_big.sh, out/tmp/smooth_kept.py: section 6's exam unchanged, on any kept pickle; rows in
out/bench/orient_gaze_smooth.jsonl, log out/tmp/smooth_big.log) runs the 6,004-unit heads at +120 of their second
living-on first (s31 and s32 orient there: 0.421 and 0.483 in the dark; s30 does not, 0.104), then as kept and at
+60, then the three 10,548-unit adults as kept. *Which rows read statement 3*: only the heads grown up (orienting,
0.30 or more in the dark): s31 and s32 at +120 for 6,004 units now; the 10,548-unit heads only when they are grown.
The rest are read beside them, not counted. Measures as section 6 left them: error at rest on the talker and
saccades to come within 5 degrees (the first landing was dropped there). A smoke of one head (0.1 minute) ran clean.

### Section 7, statement 3 read at 6,004 units (03:14, 2026-12-15; out/bench/orient_gaze_smooth.jsonl, out/tmp/smooth_big.log)

The exam runs fast with nothing learning (the nine 6,004-unit rows in under an hour). Camera dark (both senses in
brackets); "rests" is the number of episodes in which the gaze rested on the talker long enough to measure:

| head (6,004 units) | gaze on the talker | within 15 deg (share) | within 5 deg | s to 5 deg | saccades to 5 deg | wander, deg | error at rest, deg | rests |
|---|---|---|---|---|---|---|---|---|
| s31 +120 (grown) | 0.47 (0.47) | 0.74 (0.65) | 0.65 (0.62) | 1.55 | 4 | 2.9 | 6.5 | 2 (0) |
| s32 +120 (grown) | 0.44 (0.47) | 0.73 (0.64) | 0.63 (0.61) | 1.23 | 3 | 4.3 | 7.4 | 2 (0) |
| s31 +60 | 0.46 (0.46) | 0.69 (0.69) | 0.67 (0.67) | 1.38 | 3.5 | 9.3 | 9.7 | 1 (3) |
| s32 +60 | 0.43 (0.44) | 0.66 (0.58) | 0.58 (0.52) | 1.6 | 4.5 | - | - | 0 (0) |
| s30 +120 (not orienting) | 0.13 (0.13) | 0.14 (0.27) | 0.14 (0.22) | 1.83 | 3.5 | 5.2 | 6.6 | 2 (0) |
| as kept, s30 / s31 / s32 | 0.17 / 0.10 / 0.18 | 0.18 / 0.26 / 0.23 | 0.15 / 0.22 / 0.23 | 2.1 to 2.4 | 4 to 6.5 | - | 7.4 (s30) | 1 / 0 / 0 |

The standard head (244 units, section 6, five adults, seeds 6 to 10): within 15 degrees 0.47 to 0.55, error at rest
3.9 to 7.3 (median 6.7), four saccades (3 to 5); 756 units: 0.54 to 0.60, median 6.9, four.
**Statement 3 holds at 6,004 units** (error at rest above 4 degrees, three or more saccades to come within 5): the
two grown heads rest 6.5 and 7.4 degrees off the talker and take four and three saccades. *Weak*: the error at rest
stands on two episodes a head (the gaze seldom rests long enough with the room's talkers taking turns), and with
both senses on none. *Read beside it*: the grown heads come within 15 degrees more often (0.73 and 0.74 against
0.47 to 0.60 for the heads of 244 and 756 units), and within 5 degrees more often (0.63, 0.65 against 0.37 to
0.53); their exam rooms are other rooms (9,700 + 10 seed + j, seeds 30 to 32 against 6 to 10), and the head of
the same size that does not orient comes within 15 degrees in 0.14 of them (the rooms give nothing to a head that
does not orient; whether they are easier for one that does is not known: the standard head has not been examined
in them). If it holds, it is reaching more often, not finer: the grown large head finds the talker more often, and
rests on it no more closely. To tell, the standard head's five adults take the same exam in rooms 30 to 32. The 10,548-unit adults are next in the unit (read beside, not counted: one of three orients).
*The rooms' control (stated 03:14, before it is read)*: `organic-smooth-rooms` (out/tmp/smooth_rooms.sh) puts the
standard head's five adults (psz244 s6 to s10, born whole) in the exam rooms of seeds 30, 31 and 32; rows named
`psz244_s<k>_adult` with seed 30 to 32. *Stated*: their median share within 15 degrees in the dark is under 0.65
(their own rooms gave 0.47 to 0.55). If it is 0.70 or more, the rooms, not the size, made the large heads reach more
often, and the sentence goes.

### The rooms' control, read (04:17, 2026-12-15; rows psz244_s6..10_adult with seeds 30 to 32)

The standard head's five adults in the rooms of seeds 30, 31, 32, camera dark: within 15 degrees median **0.65**
(room 30: 0.59 to 0.71; room 31: 0.59 to 0.68; room 32: 0.47 to 0.69); error at rest 3.4 to 7.2 degrees (ten rests
of fifteen exams); saccades to come within 5 degrees 3.5 to 6. *Stated under 0.65*: **fails, at 0.65**; not the
0.70 that would put it all on the rooms. Most of the gap I read at 03:14 (0.73, 0.74 against 0.47 to 0.60) was the
rooms; in their own rooms the grown 6,004-unit heads are 0.05 and 0.04 above the best standard adult (0.74 against
0.68 in room 31, 0.73 against 0.69 in room 32). On two heads that is not a claim: the paper says "a little more
often, on two heads". *Statement 3 stands* in the same rooms (the standard head rests as far off and needs as many
saccades). The 10,548-unit adults as kept (read beside, not grown): s31 (the one that orients) dark 0.26, within 15
degrees 0.49, error at rest 11.0 on two rests, five saccades; s30 and s32 0.29 and 0.35 within 15. The paper's size
section has the result (fineness not changed by size; sites six times closer, motors the same; the cause expected,
not tested).

### The camera at 240 minutes more on rules 2, read whole (05:25, 2026-12-15; out/bench/orient_std7_exam.jsonl)

| seed | 110 | 111 | 112 | 113 | 114 | 115 | 116 | 117 | 118 | 119 |
|---|---|---|---|---|---|---|---|---|---|---|
| both senses, rules 2 / twin born whole | .385 / .374 | .348 / .405 | .454 / .457 | .403 / .455 | .412 / .398 | .417 / .402 | .450 / .446 | .382 / .388 | .341 / .357 | .409 / .420 |
| ears off, rules 2 / twin / rules 1 | .114 / .129 / .086 | .174 / .219 / .223 | .155 / .162 / .081 | .134 / .188 / .147 | .176 / .113 / .119 | .181 / .202 / .129 | .116 / .149 / .133 | .137 / .139 / .127 | .113 / .125 / .080 | .159 / .159 / .149 |
| camera dark, rules 2 | .381 | .351 | .428 | .404 | .380 | .430 | .467 | .398 | .352 | .403 |

Medians: both senses 0.406 (twins 0.404); ears off **0.146** (twins 0.154, rules 1 0.128); dark 0.401.
- (a) both senses within 0.10 of the twin in at least eight of ten: **holds, ten of ten** (eight within 0.02;
  seeds 111 and 113 under by 0.057 and 0.052).
- (b) ears off, the median at or above rules 1's growing heads' (0.128): **holds** (0.146).
- (c) under the twin with the ears off by 0.05 or more in fewer than three of ten: **holds** (one: seed 113,
  0.054; under the twin at all in eight).
By sight alone the rules-2 heads are above the rules-1 heads of the same seed in seven of ten, by 0.019 on average
(seeds 112 and 114 by 0.07 and 0.06; 111 under by 0.05): a small shift toward the twins, with far more of the map
whole (72 to 125 sites against 44 to 50). Sight alone is low for every head in this room, so the measure says little
about what the larger map adds. Driven saccades with the ears off 0.35 to 0.52 a second (with both senses 1.72 to 1.84).
The paper's birth-and-death paragraph has the camera on rules 2.

### The 6,004-unit heads' second living-on read at +240 (10:29, 2026-12-15; out/bench/orient_big_on.jsonl)

| head | +60 | +120 | +240 (control) | first time at +240 | eye map slope at +240 | sound map r at +240 |
|---|---|---|---|---|---|---|
| s30 | 0.082 | 0.104 | **0.395** (0.102) | 0.36 | 0.69 | 0.62 |
| s31 | 0.407 | 0.421 | **0.417** (0.089) | 0.44 | 0.69 | 0.72 |
| s32 | 0.467 | 0.483 | **0.475** (0.072) | 0.47 | 0.70 | 0.67 |

*The check that this is the same life* (the dark at +240 near the first time's 0.36, 0.44, 0.47): **holds**, every
head within 0.035. All three orient at +240 both times; s31 got there an hour sooner the second time, s30 only at
+240 both times. The three units ended 09:43 to 10:13 with their heads kept (`*_on240_adult.pkl`). The smoothness
exam runs on them now (`organic-smooth-240`, out/tmp/smooth_240.sh): statement 3 read on three grown heads where
it had two; I expect it to hold on all three (error at rest above 4 degrees, three or more saccades to 5 degrees).

### Section 7 statement 3 read again at +240 (11:29; out/tmp/smooth_240.log, rows in out/bench/orient_gaze_smooth.jsonl)

| head (6,004 units, +240, grown) | gaze on the talker, dark (both) | within 15 deg | within 5 deg | s to 5 deg | saccades to 5 deg | wander, deg | error at rest, deg | rests |
|---|---|---|---|---|---|---|---|---|
| s30 | 0.38 (0.37) | 0.72 | 0.57 | 2.3 | 6 | 3.4 | 9.5 | 1 (0) |
| s31 | 0.46 (0.44) | 0.78 | 0.68 | 1.8 | 5 | 4.0 | 5.9 | 4 (2) |
| s32 | 0.48 (0.50) | 0.68 | 0.68 | 1.5 | 4 | 3.6 | 4.7 | 1 (0) |

**Statement 3 holds on three grown heads of three** (error at rest above 4 degrees: 4.7 to 9.5; three or more
saccades to come within 5: four to six). Within 15 degrees against the best standard adult in the same room: room
30 0.72 against 0.71, room 31 0.78 against 0.68, room 32 0.68 against 0.69: level in two rooms, ahead in one. Each
figure stands on few rests (one to four). The paper's sentence is brought to the three heads.

*Kris's decision (16:03, 2026-12-15):* paper 1 closes with the 10,548-unit heads at **+240** (statements 2 and 3 of
section 7 are read there for the paper; the lives go on toward 960 for a later update).

*The 10,548-unit heads at +60 (whole 11:55 to 12:00, read 17:16; out/bench/orient_big_on.jsonl):* in the dark s30
**0.387**, s32 **0.322**, s31 0.114 (its sound map not yet turned the eye's way: r -0.06 from the eye). Two of three
orient one hour after their first. Sixty minutes took 14.5 to 15.9 h of the machine, far less than the first hour
(48 h); at that pace +240 is some 45 h away (about 2026-12-17 morning), not the five days I told Kris at 15:59.

*The 10,548-unit heads at +120 (whole 18:14 to 18:20, read 20:24):* in the dark s30 **0.408**, s32 **0.474**, s31 0.170
(its sound map still unturned: r 0.02 from the eye); the eye's map slope 0.51 to 0.57. Sixty minutes took 6.3 h of
the machine this time (the machine lighter): **+240 is about 2026-12-16 07:00**. The smoothness exam on the two
grown heads (s30, s32; s31 beside) started (`organic-smooth-128-120`): statement 3 at 10,548 units, expected to hold
as at 6,004 (error at rest above 4 degrees, three or more saccades to 5 degrees); read again at +240.

*Section 7 statement 3 at 10,548 units, +120 (21:24; out/tmp/smooth_128_120.log).* Grown s30 (dark 0.32 here) and s32
(0.47): within 15 degrees 0.73 and 0.64, within 5 0.63 and 0.62, s to 5 degrees 1.7 and 1.45, saccades to 5 five and
four; rests: s30 none, s32 one (error at rest 9.6 degrees). Statement 3 holds where it can be read (four or more
saccades; the one rest 9.6 degrees off); the error at rest stands on one rest. Within 15 degrees level with the best
standard adult in the same rooms (0.71 in room 30, 0.69 in room 32). s31 beside (0.15; within 15 degrees 0.29). Read
again at +240.

### Section 7 at +240: the 10,548-unit heads (whole 03:54 to 04:10, 2026-12-16; read for paper 1 by Kris's decision)

| head | as kept (after the hour) | +60 | +120 | **+240** (dark) | eye map slope | sound map r from the eye | height error |
|---|---|---|---|---|---|---|---|
| s30 | 0.171 | 0.387 | 0.408 | **0.408** | 0.64 | 0.64 | 11.0 |
| s31 | 0.314 | 0.114 | 0.170 | **0.382** | 0.59 | 0.50 | 11.7 |
| s32 | 0.191 | 0.322 | 0.474 | **0.469** | 0.63 | 0.71 | 10.0 |

**Statement 2, read at +240 instead of 960** (at least two of three at 0.30 or more in the dark): **holds, three of
three** (s31 got there between +120 and +240). Living on ran no control until its last age (960), so the control is
run now on the kept heads, with the other three examinations (out/tmp/exam_kept4.py; `organic-exam128-s30..32`, rows
out/bench/orient_big128_exam240.jsonl). *Stated before it runs (04:21):* the dark row equals the life's +240 row to
0.01 (the check; if not, the life's row is the one read and the difference said); the control under 0.15 in three of
three (as kept 0.10 to 0.12); with both senses within 0.10 of the dark in three of three; by sight alone 0.10 to
0.20 (low for every head here). And the smoothness exam on all three (`organic-smooth-128-240`): statement 3 read on
three grown heads.

*The four examinations at +240, read (05:03; out/bench/orient_big128_exam240.jsonl).*

| head | camera dark (the life's row) | control | both senses | ears off | driven saccades, ears off |
|---|---|---|---|---|---|
| s30 | 0.408 (0.408) | 0.094 | 0.416 | 0.161 | 1.67 /s |
| s31 | 0.382 (0.382) | 0.093 | 0.381 | 0.210 | 1.50 /s |
| s32 | 0.469 (0.469) | 0.080 | 0.479 | 0.264 | 1.49 /s |

- the dark row equals the life's to the third decimal: **holds** (the check);
- the control under 0.15 in three of three: **holds** (0.080 to 0.094);
- both senses within 0.10 of the dark in three of three: **holds** (within 0.010);
- by sight alone 0.10 to 0.20: **fails at the top** (0.161, 0.210, 0.264): two of three see better alone than I
  stated, at the level of the 756-unit heads (0.21 to 0.23) and above the standard twins (0.11 to 0.22), with many
  more saccades by sight alone (1.5 to 1.7 a second, the standard head 0.35 to 0.52) and a large height error (18 to
  26 degrees). Read, not explained.
*Statement 3 at 10,548 units, +240 (out/tmp/smooth_128_240.log):* in the dark, error at rest 8.8 (s30, four rests)
and 6.7 degrees (s32, two rests; s31 none long enough), saccades to come within 5 degrees five, three and four (s30,
s32, s31): **holds** (above 4 degrees; three or more). Within 15 degrees 0.72, 0.64 (s31), 0.67 (s32) against the
best standard adult in the same rooms 0.71, 0.68, 0.69: level or a little under. **Section 7 closes for paper 1:** the
10,548-unit head is at its control's level after the hour in two of three (statement 1 failed in one), orients in
three of three after four hours more (statement 2, read at +240), and is not finer grown (statement 3). In the
draft's size section. The lives go on toward 960.

### The half day's quieting: is the shrinking range the cause? (2026-12-16 08:08, stated before any run)

*What the rows already show* (out/bench/orient_ng2_on_day150_s11*.log, read now): the eye's range learned from the
felt joint (organic/gaze_head.py: it widens by 3 degrees a minute while the neck is fatigued or aching and narrows
while the eye is held at its orbit's edge) **narrows in the two heads that go quiet** (s110: 14.9, 11.9, 8.8, 7.5 at
the hour, +60, +120, +240; s112: 15.0, 14.2, 11.2, 5.3) **and widens in the one that holds** (s111: 15.0, 18.2, 20.1,
20.0; the standard twins end at 24). From the hour the two quiet heads move their neck less (8.4 and 4.5 times a
minute, s111 12.3, the standard twins 15 to 18), so their neck seldom tires and the eye's strain at its edge wins.
Which leads is not plain: s110's sound map has fallen by +60 (r 0.54 to 0.08) with its range still 11.9; s112's
saccades stop at +120 (0.01 a second) and its range falls fastest after.
*The probe* (out/tmp/live_on_range.py; `organic-d150r-<seed>-<mode>`; rows out/bench/orient_d150_range.jsonl): the
kept hour's adults of s110 and s112 live on again as their lives did (same rooms, same ages 60, 120, 240), twice
each: **learned** (as they lived: a second draw of the same life) and **held** (the range kept where it is, 15
degrees; the only change). The as-kept row must repeat the life's own (dark 0.220 and 0.188): the check.
*Stated:* (1) the learned redo goes quiet again in at least one of the two (dark under 0.15 at +240), as two lives
of a kept head are two draws; (2) if the shrinking range is the cause, both held heads orient at +240 (0.25 or
more) while their learned redo that goes quiet does not. I expect the range is a consequence, not the cause: the
held heads go quiet too (held at 60 to 40 against). If they do not, the range rule's balance (strain against
fatigue) is what the half day upsets, and that is said in the paper's paragraph.
*The check (08:29):* the as-kept rows repeat the lives' own (dark 0.220 and 0.188; sound map r 0.54 and 0.66; range 14.9
and 15.0; neck 8.4 and 4.5 moves a minute) in all four runs; `learn_range` is on in the redo and off in the held.
*On the way (08:56; read at +240):* s110 goes quiet again in both runs: redo dark 0.083, 0.073 at +60, +120 (sound map r
0.14, 0.27), **held 0.121, 0.086 (r 0.27, 0.16) with its range kept at 14.9**. So in s110 the range is not the cause:
the sound map falls first with the range held. s112: redo 0.244 then 0.085 at +120 (range 12.7); held 0.254 at +60
(range 15.0), +120 to come.

*The probe read whole (09:56; out/bench/orient_d150_range.jsonl).* At +240 in the dark (control in brackets):

| head | its life | redo, range learned | range held at 15 |
|---|---|---|---|
| s110 | 0.136 (0.094) | **0.087** (0.050), range 7.6, r 0.25 | **0.158** (0.059), r 0.54 |
| s112 | 0.112 (0.083) | **0.185** (0.106), range 6.0, r 0.58 | **0.090** (0.066), r 0.35 |

(1) The redo goes quiet again in at least one of two: **holds** (s110 0.087; s112's redo stays a little above its
control, 0.185 against 0.106, its range narrowing to 6.0 all the same). (2) Both held heads orient at +240 (0.25 or
more): **fails** (0.158 and 0.090). As expected: **the narrowing range is not the cause**; held at 15 degrees, both
heads still lose most of their orienting (s110's sound map falls to 0.16 by +120 and climbs back to 0.54 at +240 with
its saccades, s112's held head stops saccades at +240). The redos differ from the lives (two draws, as known). The
paper's sentence: the range follows the quieting and does not cause it. Cause still open.

*The order of events in the probe's rows (10:58, no new run).* Every quiet reading (dark under 0.1) with its driven
saccades a second and the sound map's r: s110 redo +60 0.083 (saccades 0.76, r 0.14), +120 0.073 (0.05, 0.27), +240 0.087
(0.05, 0.25); s110 held +120 0.086 (0.12, 0.16); s112 redo +120 0.085 (0.20, r 0.58); s112 held +240 0.090 (0.11, 0.35).
(1) **Five of six quiet readings come with the driven saccades stopped** (0.2 a second or less, against 0.5 to 0.9 when
the head orients); the sixth (s110 redo +60) still saccades but its sound map has fallen (r 0.14). (2) **The sound map
does not always fall first**: in s112's redo at +120 the head is quiet with the map intact (r 0.58). So the "sound map
falls first" read from s110 above does not hold for s112. (3) **The quieting comes and goes**: s110 held climbs back
from 0.086 to 0.158 (saccades 0.64, r 0.54), s112's redo from 0.085 to 0.185 (saccades 0.48); its range narrowed to 6.0
while it oriented again, a further sign the range is not the cause. What stops is the driven saccade; a map lost is one
way there, not the only one. Next stated probe (not yet run): on the same kept adults, freeze the sound map (no Hebbian
change) and live on as here; if the heads still stop their saccades, the cause is downstream of the map (the motor map
or the drive to saccade).

### The half day's quieting: the sound map frozen (2026-12-16 11:58, stated before any run)
The same kept hour adults (ng2_day150_s110, s112) live on as in the range probe (same rooms, same ages +60, +120, +240,
range learned), with one change: the sound map does not learn (`sound_rate = sound_decay = 0` on the eye; A and the
scaffold's maps stay as kept). out/tmp/live_on_frozen.py, rows to out/bench/orient_d150_frozen.jsonl, units
`organic-d150f-110`, `organic-d150f-112` (started ten minutes apart). Check: the as-kept rows equal the range probe's.
Statements: (1) at least one of the two goes quiet (dark under 0.1) at some age with its map frozen (r staying near
0.54 and 0.66); if so, the cause is downstream of the map (the motor map or the drive to saccade); (2) if neither goes
quiet at any age, the map's change is needed for the quieting. Expected: (1), since s112's redo went quiet with its
map intact.
