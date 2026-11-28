# Seeing in time: what infants look at, how the eye follows, and what a brain learns from video — a survey, 2026-11-28

Asked for after a user said the learner is "really bad at following faces like humans do" and that "images are
basically static videos for our brain". Made by a search agent with generic queries only. Every reference in the
list at the end was opened on a publisher, PubMed / Europe PMC, Crossref or arXiv page and is marked **full text**,
**abstract** or **listing only**; a number in the text comes from the page so marked. Listing-only references are
named for the record and are never the source of a number. 255 references: 26 read in full text (6 of them in
part), 214 as abstracts, 14 as listings, plus dataset project pages. Not yet read by a person.

Each claim carries a grade: **[a]** well established (replicated, in reviews), **[b]** supported by a few studies,
**[c]** a proposal or a model. Where I did arithmetic on a paper's numbers it says "my arithmetic".

## Short answer

1. The newborn does not have a face detector that needs explaining first. It has a **coarse, change-driven
   orienting reflex**: blurry vision (about 0.7 c/deg), drawn to moving things, to dark blobs on a light ground and
   to patterns with more in their upper half. A face at arm's length is the thing in a baby's world that fits all
   of that. The preference is fragile in exactly the ways a general bias would be (it dies when contrast is
   reversed) and the specific "face" preference comes at 2–3 months, with experience. Whether anything more
   face-specific is inborn is still argued (chicks: yes; monkeys reared without faces: two studies disagree).
2. **Following** is a separate, later skill. Newborns track in jumps; smooth pursuit has a gain near 0.5 at
   2 months and 0.8 or more at 6 months, and it rises as cortical direction selectivity appears (7–13 weeks).
   A learner with no direction-selective units cannot pursue, and a drift "after motion" is not pursuit.
3. The front end of vision is a **change detector with adaptation**. A perfectly still image fades in seconds;
   the eye's own drift keeps it alive and sharpens fine detail. This part is textbook-solid and small to build.
4. **Direction selectivity in cortex is learned from seeing motion** in ferret and cat (hours of moving gratings
   suffice; flashed gratings and strobe rearing do not), is hard-wired in mouse, and is unknown in primates.
   Shuffled frames are the strobe-rearing control.
5. **Temporal contiguity builds tolerance, not features.** In rats, scrambling the frame order of the movies the
   pups grew up with left simple cells untouched and cut complex cells from 55% to 39%. A one-layer cortex of
   patch filters is the simple-cell stage: the earlier null result (real order taught it nothing) is what the
   biology predicts. The effect needs a second, pooling population.
6. The user's remark about illusions is half right: fading, afterimages and the motion aftereffect do follow from
   change detection plus adaptation and are measured in animals. Almost none has been measured in infants.

## 1. What newborns and young infants look at, and why

**The basic finding [a].** Forty newborns with a median age of 9 minutes turned eyes and head further after a
moving schematic face than after scrambled versions or a blank (Goren, Sarty & Wu 1975). Replicated twice in the
first hour of life, with the note that both the arrangement and the features matter; the preferential *tracking*
then **declines during the second month** (Johnson, Dziurawiec, Ellis & Morton 1991). With static pairs, newborns
look longer at blobs arranged as a face than at the same blobs inverted (Valenza, Simion, Macchi Cassia & Umiltà
1996), and the result holds for photographs (Macchi Cassia, Turati & Simion 2004).

**CONSPEC / CONLERN [c, with [b] support].** Morton & Johnson (1991): an inborn device (CONSPEC) holding the
structure of a face directs the newborn's orienting; a learning system (CONLERN) takes over, and "does not
influence looking behavior until 2 months". The later versions place CONSPEC in "a fast, low-spatial-frequency,
subcortical face-detection pathway" (Johnson 2005; Johnson, Senju & Tomalski 2015; usually given as colliculus –
pulvinar – amygdala, nuclei the abstracts I read do not name). Evidence
offered for the subcortical route: under one-eyed viewing newborns orient to the face-like pattern only in the
temporal half-field, the half that favours the retino-collicular path (Simion, Valenza, Umiltà & Dalla Barba 1998)
[b]; in monkey superficial colliculus, 216 of 605 neurons responded to the images and face-like patterns (three
dark blobs on a bright oval) gave the shortest latencies and were separable in the first 25 ms (Nguyen et al.
2014; also Le et al. 2020) [b]; adults make faster saccades to upright face-like patterns, only with face-like
contrast (Tomalski, Csibra & Johnson 2009) [b].

**Stimulus conditions: when the preference appears and disappears.**

- *Contrast polarity* [a, replicated in chicks]. Farroni et al. (2005), newborns 13–168 h old, 30 cm viewing
  distance. Schematic: head-shaped outline 14.5 × 23 cm holding three 2 × 2 cm squares (about 27° × 42° with
  3.8° blobs; my arithmetic). Dark blobs on a light head: upright preferred over inverted (t16 = 2.18, P < 0.05).
  Light blobs on a dark head: no preference, on a black or a grey background. Putting a 1 × 1 cm dark square
  inside each light blob (a "pupil") **restored** the preference. Photographs 17 × 25.5 cm: upright preferred in
  normal polarity (15 of 16 infants), not in negative. A face lit from above was preferred to the same face lit
  from below at equal mean luminance. Chicks: polarity reversal abolishes their preference too (Rosa-Salva,
  Regolin & Vallortigara 2012).
- *Top-heaviness* [a for the data, the interpretation is disputed]. Newborns prefer any pattern with more elements
  in its upper half (Simion et al. 2002); they do not prefer a face-like pattern over a non-face matched for
  elements in the upper half, and prefer a non-face pattern placed high over a face-like one placed low (Turati,
  Simion, Milani & Umiltà 2002). A second general property, *congruency* (more elements in the wider part of the
  outline), adds to top-heaviness (Macchi Cassia, Valenza, Simion & Leo 2008). The authors conclude that no
  face-specific template is needed (Turati 2004; Simion & Di Giorgio 2015).
- *Visibility* [a]. Preferences follow what the newborn's contrast sensitivity lets through: a pattern with the
  best spatial frequencies for the newborn eye is also preferred, yet the face-like pattern still wins against it
  (Valenza et al. 1996; Mondloch et al. 1999).
- *Motion* [a]. Goren's and Johnson's effect is for a **moving** pattern followed by eye and head.

**Ages at which it changes.** Preferential tracking of the schematic face fades in the second month (Johnson et
al. 1991) [b]. Preferences change at 6 and at 12 weeks, read as growing cortical control (Mondloch et al. 1999)
[b]. By 3 months infants prefer a face even against a top-heavy scramble, and the top-heavy bias itself is gone
at 3–5.5 months (Turati et al. 2002 as reviewed in Simion & Di Giorgio 2015; Chien 2011) [b]. A preference for
*human eyes* is absent in newborns and present from 3 months (Dupierrix et al. 2014) [b]. In cluttered displays a
face captures a 6-month-old's first look but not a 3-month-old's (Di Giorgio et al. 2012; Gliga et al. 2009) [b].
Watching film, 3-month-olds' fixations are predicted best by low-level salience and only between 3 and 9 months
do they settle on faces (Frank, Vul & Johnson 2009; Frank, Amso & Johnson 2014) [b]; with real scenes, 3- to
12-month-olds all react to a person in the picture, improving with age (Kelly et al. 2019) [b].

**Critics and complications.**

- *General biases suffice* (above) [b]. A model with only spatial-frequency-tuned units and the newborn contrast
  sensitivity function reproduced the newborn preferences (Acerra, Burnod & de Schonen 2002) [c]. A binocular
  account explains some cases by how a newborn's two unaligned eyes combine a pattern (Wilkinson et al. 2014) [c].
  Untrained networks already contain units that respond more to faces (Baek et al. 2021) [c].
- *The route is not purely subcortical.* Newborn EEG shows a stronger frequency-tagged response to upright than
  inverted face-like patterns with sources in cortex (Buiatti et al. 2019) [b]; newborn cortex responds to a
  moving face within days, more with each hour of age (Farroni et al. 2013) [b]. In adult macaques the colliculus
  does prefer faces within 40 ms (decoding about 80%), but silencing the lateral geniculate removes the visual
  response and the preference with it: the fast route runs through early cortex, not the direct retinal input (Yu,
  Katz, Quaia, Messinger & Krauzlis 2024) [b]. Only about 10% of macaque ganglion cells project to the colliculus
  at all, none of the fine-grained (P) kind (Perry & Cowey 1984) [a].
- *Fetuses.* Reid et al. (2017) reported that third-trimester fetuses turned toward three lights in a face-like
  arrangement; Scheel et al. (2018) list "three substantial problems" with method and analysis (39 fetuses). [c]
- *Monkeys reared without faces: two answers.* Sugita (2008): infants kept from all faces for 6–24 months
  preferred faces in photographs before ever seeing one, then narrowed to the species they were shown first [b].
  Arcaro et al. (2017): three monkeys hand-reared by masked staff looked at **hands more than faces**, developed
  hand domains and no face domains, while controls looked at faces before their face patches appeared (patches
  robust by about 200 days); the authors conclude "face looking is not innate" [b]. Unresolved.
- *Chicks: yes.* Two-day-old chicks that have never seen a face approach face-like patterns, with top-heaviness
  controlled and no top-heavy bias found (Rosa-Salva, Regolin & Vallortigara 2010; same stimuli in chicks and
  newborns: Rosa-Salva et al. 2011) [a for chicks]; one-week-old face-naive chicks have neurons selective for the
  face-like arrangement (Kobylkov, Rosa-Salva, Zanon & Vallortigara 2024) [b].
- *A possible biological root of top-heaviness* [c, my link]: the primate colliculus represents the upper visual
  field with smaller, more contrast-sensitive, faster receptive fields (Hafed & Chen 2016) [b].
- *Learned before birth?* Internally generated activity could train a face-like preference prenatally (Bednar &
  Miikkulainen 2003) [c].

**Other things that draw a newborn.**

- *Direct gaze* [b]. 17 newborns (24–120 h): 106.8 s looking at a face with direct gaze against 63.7 s for averted;
  17.8 against 12.7 orientations; all infants oriented more often to direct gaze. At 4 months the face-sensitive
  ERP is larger for direct gaze (Farroni, Csibra, Simion & Johnson 2002; review Senju & Johnson 2009). Read with
  the "pupil" result above: a dark disc in a light surround is the cue.
- *Movement* [a]. A moving stimulus, rotating or translating, is "consistently preferred to an identical
  stationary stimulus" by newborns (Slater, Morison, Town & Rose 1985). By 8 weeks no preference for slow motion
  yet; thresholds 5.08 deg/s at 16 weeks and 2.32 deg/s at 20 weeks (Dannemiller & Freedland 1989) [b].
- *Biological motion* [b; a in chicks]. Two-day-old babies prefer a point-light walking hen to non-biological
  motion and upright to upside-down (Simion, Regolin & Bulf 2008; Bardi, Regolin & Simion 2011: no preference
  between the walker and its spatially scrambled version, so the cue is local). Dark-hatched chicks do the same,
  for a hen or a cat (Vallortigara, Regolin & Marconato 2005). The local cue is probably the feet's motion (Troje
  & Westhoff 2006) [b]. Infants of 4–6 months: Fox & McDaniel (1982).
- *Self-propulsion and speed change* [b]. Newborns prefer an object that starts moving by itself (Di Giorgio et
  al. 2017); naive chicks prefer self-propelled objects and ones that change speed (Mascalzoni, Regolin &
  Vallortigara 2010; Rosa-Salva et al. 2016).
- *Looming* [a]. Infants of 2–11 weeks (n = 24) show an avoidance response to a symmetrically expanding shadow,
  not to an asymmetric or contracting one (Ball & Tronick 1971); newborns look longer at motion toward their body
  (Orioli et al. 2018) [b]; infant and adult monkeys avoid looming, not its reverse (Schiff, Caviness & Gibson
  1962); pigeon thalamic neurons compute expansion variables (Sun & Frost 1998).

**How much of an infant's view is faces and hands (head cameras).**

| Study | Sample | Finding |
|---|---|---|
| Sugden, Mohamed-Ali & Moulson 2014 | 1- and 3-month-olds | faces 25% of recorded time (25% at 1 month, 26% at 3); 70% female, 96% own-race, 81% adult |
| Jayaraman, Fausey & Smith 2015 | 22 infants, 1–11 months, over 72,000 scenes | faces in view 15 min of every waking hour for the youngest, 5 min for the oldest; few individuals, close and large, both eyes visible |
| Fausey, Jayaraman & Smith 2016 | 34 infants, 1–24 months, 143 h sampled at 1/5 Hz (103,383 scenes) | a person in 0.27 of scenes at every age; faces fall with age (F(1,32) = 10.73), hands rise (F = 26.11); 92% of hands are other people's, 76% touching something |
| Jayaraman & Smith 2019 | 51 infants, 1–15 months, 232 h | at 1–3 months faces are not only more frequent but stay in view longer |
| Jayaraman, Fausey & Smith 2017 | 84 + 36 infants | the decline is of faces specifically, not of people in view |
| Long et al. 2022; Kretch et al. 2014 | 8–16 months; 13 months | posture decides what is in view: crawlers see floor, walkers see faces |

All [b] (few labs, small samples), consistent. The early months' input is also simple in another way: infant
scenes are dominated by few edges and few orientations (Anderson, Candy, Gold & Smith 2024) [b].

## 2. How the eye moves in infancy

**Saccades [b for the numbers].** At 2.5 months, watching video: mean fixation 434 ms, 81.7 saccades per 50 s
(1.6 a second; my arithmetic), mean amplitude 4.1° (Gharib & Thompson 2022, n = 32). At 11 months: median
fixation 474 ms on still pictures, 540 ms on moving ones (Wass & Smith 2014, n = 21). Fixations shorten with age
(van Renswoude et al. 2019). The learner's 3.5 saccades a second is therefore about twice a young infant's rate
and near the adult figure usually quoted (about three a second; I did not re-check that number in a source).
Infant saccades follow the adult velocity–amplitude relation, slower on dull stimuli (Hainline et al. 1984). In
the first weeks scanning is often unrelated to contours and stays on one prominent feature; older infants scan
between features; **a flickering stimulus throws older infants back to the young pattern** (Bronson 1990) [b].
Scanning of the mother's moving face settles only after 18 weeks, on eyes and mouth (Hunnius & Geuze 2004) [b].
The adult shift from short "ambient" to long "focal" fixations within a view appears by 12 months (Helo et al.
2016) [b].

**Sticky fixation [a].** One-month-olds have trouble leaving what they fixate, and two competing targets slow
them down where they speed up 3-month-olds (Atkinson, Hood, Wattam-Bell & Braddick 1992). Only 4-month-olds
disengage easily from an attractive central stimulus, show more than twice the anticipatory looks, and learn that
a cue predicts a side (Johnson, Posner & Rothbart 1991). The standard account [c]: which pathways to the
eye-movement system are working at each age is set by how mature the primary visual cortex is (Johnson 1990).

**Smooth pursuit [a for the course, b for exact gains].**

| Age | Finding | Source |
|---|---|---|
| newborn | smooth segments under 15% of viewing time; eye velocity follows the target up to 19 deg/s, none above 32 deg/s; optokinetic following of a whole striped field present to 40 deg/s | Kremenitzer et al. 1979 |
| 1 month | pursuit mixed with saccades and standstills, consistent for 8–32 deg/s targets | Phillips et al. 1997 |
| 1–3 months | for a large oscillating field, phase lag of gaze velocity falls from 170 to 70 ms, onset latency from 860 to 560 ms | von Hofsten & Rosander 1996 |
| under 6 weeks | optokinetic gain of eye and head low; "increased dramatically" after 6 weeks | Rosander & von Hofsten 2000 |
| 7–11 weeks | tracking of a small target faster than 10 deg/s "almost entirely saccadic until the end of the second postnatal month"; gain 0.50 at 3 deg/s | Shea & Aslin 1990 |
| 2, 3, 5 months | gain rises, most before 3 months; by 5 months the eye leads a sinusoidal target | von Hofsten & Rosander 1997 |
| 1–18 months | steep rise between 2 and 6 months; gain 0.8 or more by 6 months; still not adult at 18 months | Pieh, Proudlock & Gottlob 2012 (131 recordings) |
| to about 5 months | one-eyed optokinetic following is asymmetric (better nasalward) at 25 deg/s | Naegele & Held 1982 |

In adults pursuit turns "100 ms of visual motion" into eye velocity, driven by area MT's direction-selective
population (Lisberger 2010) [a]. The match in time between pursuit's rise (2–6 months) and cortical direction
selectivity (section 3) is the usual explanation [b].

**Tracking a moving face.** The newborn follows a slowly moving face with eye **and head**, in steps (Goren et al.
1975; Johnson et al. 1991) [a]. Nothing I found measures pursuit gain for a face against a matched object in
young infants.

**The colliculus priority map and what feeds it [a].** Superficial layers hold a map of visual conspicuity;
deeper layers hold a map of where the eye goes next, combining conspicuity with goals ("priority": Fecteau &
Munoz 2006; Veale, Hafed & Yoshida 2017; Krauzlis, Lovejoy & Zénon 2013). In monkeys freely watching natural
video, 27 of 34 superficial neurons followed a saliency model (luminance, two colour-opponent, orientation,
flicker and motion maps, equally weighted) whatever the next saccade; deeper neurons carried saliency only when
the saccade was going into their field (White, Berg, Kan, Marino, Itti & Munoz 2017) [b]. For a pop-out target
the saliency signal appears at 65 ms in superficial colliculus and 139 ms in V1 (White, Kan, Levy, Itti & Munoz
2017) [b]. Inputs: retina directly (the roughly 10% of ganglion cells above) and cortex; in the adult monkey the
visual response needs the cortical route (Yu et al. 2024). Infant relevance [c]: the route retina – pulvinar – MT
matures early and may carry motion before V1 does (Warner, Kwan & Bourne 2012; Bourne & Morrone 2017) [b in
marmoset].

**Stimulus-driven and goal-driven control in time (adults) [a].** Fast saccades go to the most salient item
whatever the goal; slow ones go to the goal: "two independent processes ... operating in different time windows"
(van Zoest, Donk & Theeuwes 2004). Salience steers only the saccades launched soon after a scene appears; late
ones are at chance for salience (Donk & van Zoest 2008). Reviews: Theeuwes (2010); a third term, selection
history, in Awh, Belopolsky & Theeuwes (2012). A colliculus model of the competition between the two inputs:
Trappenberg, Dorris, Munoz & Klein (2001) [c].

## 3. The retina and early vision as a detector of change

**Sustained and transient channels [a].** Cat ganglion cells divide into sustained (X) and transient (Y) types,
kept apart through the geniculate (Cleland, Dubin & Levick 1971, confirming Enroth-Cugell & Robson 1966); the
primate version is the parvo / magno split (Merigan & Maunsell 1993). Ganglion cells "encode local differences in
space and changes in time rather than the raw image intensity" (Hosoya, Baccus & Meister 2005); the centre –
surround is a prediction subtracted from the centre (Srinivasan, Laughlin & Dubs 1982) [c, influential].

**Adaptation [a].** After a rise in contrast, ganglion-cell sensitivity falls in two phases: under 0.1 s, and over
about 10 s (salamander; Baccus & Meister 2002). Receptive fields themselves change "after a few seconds in a new
environment" so as to keep predicting it, which a model with plastic (anti-Hebbian) synapses reproduces (Hosoya
et al. 2005) [b]. In cat V1 adaptation equalises average responses across the population and keeps units
independent (Benucci, Saleem & Carandini 2013) [b]; review Solomon & Kohn (2014).

**A stabilised image fades [a].** Shown by Ditchburn & Ginsborg (1952) and Riggs et al. (1953). Reported time
course "a few seconds to a minute or more, depending upon the conditions"; the shadows of one's own retinal
vessels vanish in under 80 ms (Coppola & Purves 1996). Stabilisation raises the contrast threshold about 20-fold
(Kelly 1979). In ordinary fixation a peripheral target fades (Troxler), and microsaccades become rarer and
smaller just before it fades and more frequent just before it returns (Martinez-Conde, Macknik, Troncoso & Dyar
2006) [b]. Whole photographs can fade during steady fixation (Simons et al. 2006) [b].

**Fixational eye movements carry fine detail [a for the benefit, b for the account].** Between saccades the eye
drifts: about 50 arcmin/s in natural viewing, faster with the head free; microsaccades (under 30 arcmin) at fewer
than 1–2 a second; tremor about 1 arcmin (Rucci & Poletti 2015). Removing this motion impairs discrimination of
high but not low spatial frequencies (Rucci, Iovin, Poletti & Santini 2007). The drift turns spatial detail into
temporal modulation whose amplitude grows with spatial frequency up to about 15 c/deg, which flattens ("whitens")
the spectrum of natural scenes before any neuron acts (Kuang, Poletti, Victor & Rucci 2012; Rucci & Poletti
2015); fixational behaviour improves acuity by more than 0.15 logMAR, two lines of an eye chart (Intoy & Rucci
2020).

**Direction selectivity in the retina [a].** Found in rabbit ganglion cells (Barlow & Hill 1963; Barlow & Levick
1965). In mouse it is present at eye opening, in dark-reared animals and in animals without cholinergic retinal
waves (Elstrott et al. 2008); experience then only aligns preferred directions with the cardinal axes (Bos,
Gainer & Feller 2016) [b]. Before eye opening, retinal waves travel for a few days in the direction of the
optic flow of forward motion, and disrupting that alters direction selectivity in the colliculus (Ge et al. 2021)
[b]. Direction-selective cells and circuitry also exist in macaque retina (Kim et al. 2022) [b]. In the review I
read, about 25% of mouse ganglion cells are direction selective against about 1% in cat (Roy et al. 2018).

**Direction selectivity in cortex: does it need visual motion? [a in carnivores]**

- *Ferret.* Orientation selectivity is there at eye opening (about one month); direction selectivity is not, and
  matures over the next 2 weeks. Dark-reared ferrets never get it, and light given afterwards does not rescue it
  although orientation tuning recovers (Li, Fitzpatrick & White 2006). Rescue works after dark-rearing to P35 and
  fails after P45–50 (Roy et al. 2018).
- *Motion training.* In visually naive ferrets (P30–35) a grating moving back and forth, 5 s on and 10 s off in
  20-min blocks, produced direction columns after 8–10 h and stronger single-cell selectivity after 3–6 h; the
  naive median direction index was 0.15 and only 6% of cells had 0.5 or more. **The same grating flashed at 4 Hz
  drove the cortex and gave no increase** (Li, Van Hooser, Mazurek, White & Fitzpatrick 2008). Training also cut
  noise correlations within hours (Smith et al. 2015).
- *Permissive more than instructive.* Naive cells carry weak biases that predict what they become; the biases
  exist in dark-reared animals; training with one direction strengthens cells already leaning that way and does
  not reverse the others (Van Hooser et al. 2012); training at 12.5 or 50 deg/s does not move speed tuning (about
  25 deg/s either way); several hours of *unpatterned* optogenetic activation of naive cortex also raise
  selectivity (Roy et al. 2018). Experience is needed; what it teaches is mostly already latent.
- *Cat.* Rearing under a strobe (form without motion) leaves orientation tuning and "virtually" abolishes
  direction selectivity, for good (Cynader & Chernenko 1976); 8-Hz strobe rearing removes the gradient of
  response timing across the receptive field that makes a cell directional (Humphrey & Saul 1998). Kittens
  exposed to one direction get more cells preferring it, with a critical period around 4–5 weeks (Daw & Wyatt
  1976).
- *Mouse.* Direction selective at eye opening and after dark-rearing (Rochefort et al. 2011); part of it is
  inherited from the retina (Hillier et al. 2017).
- *Primate.* Infant macaques of 10 days orient to motion direction, and sensitivity keeps improving for 3 years
  (Kiorpes & Movshon 2004); adult-like levels in about 4 weeks; no dark-rearing physiology exists (Roy et al.
  2018). Humans deprived early by cataracts have lasting deficits in global motion with a short sensitive period
  (Ellemberg et al. 2002; Lewis & Maurer 2005) [b].
- *How a cell becomes directional.* By combining inputs from neighbouring places with different delays: thalamic
  inputs with distinct time courses at distinct positions converge on a mouse cortical cell (Lien & Scanziani
  2018) [b]; in cat geniculate there are lagged and non-lagged cells (Saul & Humphrey 1990) [a]. Hebbian / STDP
  models turn such inputs into directional cells when shown moving stimuli (Feidler et al. 1997; Buchs & Senn
  2002, where learning also sets synaptic depression; Wenisch, Noll & van Hemmen 2005, intracortical delays) [c].

**Human infants [a].** A direction-specific evoked potential is absent in the first weeks: found in under 25% of
infants below 7 weeks and in 80% or more at 11–13 weeks, later than orientation (Braddick, Birtles, Wattam-Bell &
Atkinson 2005). It appears first for slow motion: median 74 days at 5 deg/s, 90 days at 20 deg/s (Wattam-Bell
1991). One-month-olds tell moving from static (at 10 deg/s or more) and coherent from incoherent motion, but show
no direction discrimination anywhere between 1 and 43 deg/s (Wattam-Bell 1996). The largest jump per frame over
which direction is seen grows from 8 to 15 weeks and is still under a third of the adult's (Wattam-Bell 1992).
By 4–5 months, 25 of 26 infants show a global-motion response and only 13 a global-form one (Wattam-Bell et al.
2010) [b].

**Temporal frequency by age [b].** Flicker sensitivity peaks at 1–2 Hz at 2 months, 4 Hz at 3 months, 8 Hz at
4 months; none responded at 32 Hz (Rasengane, Allen & Manny 1997). With moving gratings the luminance function at
3–4 months already has the adult shape (adult peak 5–10 Hz) while the colour one does not (Dobkins, Anderson &
Lia 1999). In infant monkeys temporal resolution is the one function that single neurons, at the geniculate, do
explain (Kiorpes 2015).

## 4. Learning to see from temporal continuity

**The evidence that the brain uses it.**

- *Breaking tolerance in adult monkey IT [a: three papers, one lab; models and human behaviour agree].* The
  monkey looks at an object 3° out; during the saccade it is swapped for another, at one of two positions only.
  Objects 1.5°, 101 neurons. At the swap position selectivity fell by about 5.6 spikes/s per 400 exposures (about
  5 spikes/s an hour), by both a rise to the non-preferred and a fall to the preferred object; nothing at the
  other position; significant in single neurons within an hour; present in the earliest spikes (Li & DiCarlo
  2008). The same for size, without eye movements, and it can *build* new tolerance (Li & DiCarlo 2010). It does
  not depend on reward or on a task (Li & DiCarlo 2012).
- *Humans.* Objects swapped during saccades become confused across positions (Cox, Meier, Oertelt & DiCarlo 2005)
  [b]. Faces that change identity as the head turns come to be treated as one person, only if the sequence is a
  smooth rotation and not jumbled (Wallis & Bülthoff 2001) [b]. A model of single-neuron change predicts the
  direction, size and time course of the human effect (Jia, Hong & DiCarlo 2021) [b].
- *Association by order.* IT neurons become selective for pictures that followed each other in training
  (Miyashita 1988) [a], and respond more to an unpredicted than a predicted successor (Meyer & Olson 2011) [b].
- *Newborn chicks, controlled rearing [a within one lab; automated, large samples].* A chick whose whole visual
  world is one virtual object turning through 60° recognises it from new views (Wood 2013). Speed matters: with a
  full turn every 15 s (24°/s) chicks built view-tolerant representations; every 1 s (360°/s), view-specific
  ones; 5 s in between (Wood & Wood 2016; 26 and 34 chicks). Smooth against abrupt change: with non-smooth motion
  recognition is "severely impaired" (Wood 2016) and tolerance and selectivity both drop (Wood & Wood 2018). The
  same images grouped as views of one object against images of different objects: most chicks in the second
  group "failed to recognize familiar images ... despite acquiring over 100 h of visual experience" (Wood, Prasad,
  Goldman & Wood 2016).
- *Rat V1, the cleanest causal test [b: one study].* Pups watched movies 4 h a day from P14 to P60, either natural
  (15 frames/s; autocorrelation 1.47 s) or the same frames shuffled (6.9 ms). Shuffling cut complex cells from
  55% (58/105) to 39% (61/158), made the remaining ones abnormally fast and less phase-tolerant, and left
  orientation tuning, receptive-field structure and direction selectivity unchanged (Matteucci & Zoccolan 2020).
  "Adaptation to the temporal structure of the visual input" builds tolerance "but not ... shape tuning".

**The local rules proposed.**

| Rule | Form | Status |
|---|---|---|
| Trace rule (Földiák 1991; Wallis & Rolls 1997; Rolls 2012) | Δw_j = α ȳ x_j, ȳ(t) = (1 − η) y(t) + η ȳ(t−1), inside a competitive layer | [c] as a rule. Offered bases: IT firing outlasting the stimulus (a trace of "the last 300 ms"), NMDA binding of "100 ms or more", associations "typically within 1 s" (Rolls 2012). None is a measured synaptic trace rule. |
| Slow feature analysis (Wiskott & Sejnowski 2002) | find outputs that vary slowest, with unit variance and decorrelated | [c]. Gives complex-cell properties from image sequences (Berkes & Wiskott 2005). Original is a batch eigen-solver, not local. |
| Hebbian / STDP forms of slowness (Sprekeler, Michaelis & Wiskott 2007) | a modified Hebbian rule; for Poisson neurons, STDP with a particular window; includes the trace rule | [c]; the windows are "compatible with physiological data both in shape and timescale". |
| Online SFA with local updates (Lipshutz, Windolf, Golkar & Chklovskii 2020) | feedforward Hebbian, lateral anti-Hebbian | [c], preprint / conference. |
| Temporal coherence / stability objectives (Hurri & Hyvärinen 2003; Einhäuser et al. 2005; Wyss, König & Verschure 2006) | maximise correlation of a unit with itself a moment later | [c]. |
| Predictive + Hebbian (Halvagal & Zenke 2023) | Δw ∝ x · f′ · [ −dz/dt + (λ/σ²)(z − z̄) ] plus decorrelation | [c], with [b] support: reproduces Li & DiCarlo's swap result. Needs pre, post, previous post, and running mean and variance. |
| Local contrastive prediction across saccades (Illing, Ventura, Bellec & Gerstner 2021) | Hebbian with a dendritic prediction and a broadcast factor | [c]. |
| Predictive coding with local error units (Rao & Ballard 1999; Brucklacher et al. 2023) | each layer predicts the one below | [c]; the 2023 model learns position-tolerant object units from sequences. |
| Continuous-transformation learning (Stringer, Perry, Rolls & Proske 2006) | no trace at all: overlapping successive views recruit the same winner | [c]; see failures. |

Biologically supported: that contiguity does it (above), that it is unsupervised and reward-free, that it acts on
tolerance and not on feature shape, and the time scale (sub-second across a saccade, seconds across a slow
rotation). Only computational: every specific rule.

**Reported failures and limits.**

- *Not needed for moderate view changes [a].* Monkeys that only learned to tell objects apart at each of four
  views 30° apart, never seeing them turn, recognised them across up to 60° (Wang, Obama, Yamashita, Sugihara &
  Tanaka 2005), and their IT neurons generalised across views to the same degree as after rotation training
  (Okamura, Yamaguchi, Honda, Wang & Tanaka 2014). Shared features carry that far; contiguity is for what
  similarity cannot bridge.
- *Slowness alone collapses.* Remove the Hebbian (variance) term and activity goes to zero in every layer; remove
  decorrelation and all units become one; remove the predictive term and the code is worse than raw pixels (27.0%
  against 31.6% on STL-10; full rule 63.2% layer-local) (Halvagal & Zenke 2023).
- *Slowness and sparseness disagree* about what complex cells should look like (Lies, Häfner & Bethge 2014) [c].
- *Order must also be smooth in space* (Wallis & Bülthoff 2001); contiguity training in humans changed behaviour
  mostly by creating confusions, with weak fMRI evidence (Van Meel & Op de Beeck 2018) [b].
- *Too fast is as bad as shuffled* (Wood & Wood 2016): what counts is change per unit time.
- *With deep networks on a child's head-camera video*, generic self-supervised objectives give usable high-level
  features (Orhan, Gupta & Lake 2020; Zhuang et al. 2021; Orhan & Lake 2024: about 70% of an ImageNet-trained
  model's performance from 200 h of one child's video); time-based "views" help
  most when the object is being handled (Aubret, Ernst, Teulière & Triesch 2022); the *youngest* infants' video
  is the best starting curriculum because it is slow and simple (Sheybani, Hansaria, Wood, Smith & Tiganj 2023).
  All use backpropagation. Chicks and networks given the same visual diet: Lee, Gujarathi & Wood (2021); Pandey,
  Lee, Wood & Wood (2024), where a no-backprop model (Greedy InfoMax) is among those tested.

**What this says about our earlier probe.** A single layer of 5×5 patch filters trained by winner-take-all Hebbian
learning is the simple-cell stage. Matteucci & Zoccolan's rats show that stage does not care about frame order.
The probe's null is the expected result, not evidence against temporal learning.

## 5. Development order

**Acuity and contrast sensitivity by age [a; values depend on method, evoked potentials read higher].**

| Age | Acuity | Contrast | Source |
|---|---|---|---|
| birth (39–40 weeks gestational age) | 0.69 c/deg (20/866), cards; improving 0.46 octaves a month around term | | Brown & Yamamoto 1986 |
| typical newborn | "below 20/600" | | cited in Vogelsang et al. 2018 |
| 2–3 weeks | | threshold 7% at low spatial frequency (sweep VEP) | Norcia, Tyler & Hamer 1990 |
| 1 month | 2.4 c/deg (looking); 4.5–5 c/deg (VEP) | | Banks & Salapatek 1978; Norcia & Tyler 1985; Norcia et al. 1990 |
| 2 months | 2.8 c/deg (looking) | | Banks & Salapatek 1978 |
| 9 weeks | | 0.5%, the asymptote; a 4–5-fold gain at all frequencies between 4 and 9 weeks | Norcia et al. 1990 |
| 3 months | 4.0 c/deg (looking) | the adult curve's fall-off at low spatial frequency is present at 2 and 3 months | Banks & Salapatek 1978 |
| 8 months | 16.3 c/deg (VEP); about 20 c/deg at 8–13 months | | Norcia et al. 1990; Norcia & Tyler 1985 |
| adult | 31.9 c/deg (VEP) | 0.22–0.32% | Norcia et al. 1990 |

Why: the eye. Foveal cones are 7.5 µm wide at 5 days and 2 µm at 45 months; density 18 against 42 cones per
100 µm (Yuodelis & Hendrickson 1986) [a]; optics and cone immaturity explain much, not all, of the gap (Banks &
Bennett 1988) [b]. Seeing is needed for the improvement: infants treated for cataract at 1 week to 9 months have
newborn acuity at first and improve measurably after one hour of patterned vision (Maurer, Lewis, Brent & Levin
1999) [b]. Classic review: Dobson & Teller (1978).

**Does starting blurry help? [c, with a clinical hint]** The idea that sensory limits organise early learning is
old (Turkewitz & Kenny 1982). Vogelsang et al. (2018): children treated late for congenital cataract start with
unnaturally sharp vision and later fail at configural face tasks (one boy treated at 4.5 years: acuity 20/40,
face identification at chance); a network trained on blurred faces first and sharp ones after grew larger
receptive fields that sharp training did not shrink, and generalised best across resolutions; sharp-then-blurred
did poorly; about 20% of blurred training was enough. The same order helped basic-level category learning in
another network (Jinsi, Henderson & Tarr 2023), and the same argument was made for colour: ten children given
sight late lean on colour where controls do not (Vogelsang et al. 2024) [b]. The authors call the support
"tentative"; all the models use backpropagation.

**Colour [a].** Newborns: 74% told a large red patch from grey at every luminance, but only 14% a blue, 36% a
green and 25% a yellow one; little better at 1 month (Adams, Courage & Mercer 1994). "Most normal 3-month olds
have at least some color vision", and the earlier failure is mostly general insensitivity to contrast (Brown
1990); by 2 months some chromatic discriminations (Teller 1998); by 6 months the dimensions of colour, categories
and rudimentary constancy (Skelton, Maule & Franklin 2022). Colour feeds motion more strongly in 2- to
4-month-olds than in adults (Dobkins & Anderson 2002) [b].

**Motion [a].** Order of arrival: a reflex to moving and looming things and whole-field following at birth;
direction selectivity in cortex at 7–13 weeks, slow speeds first; pursuit gain up from 2 to 6 months; global
motion by 4–5 months, ahead of global form (sections 2 and 3). Area MT matures early, alongside the primary
areas (marmoset; Bourne & Rosa 2006) [b].

**Critical periods [a].** Closing one eye of a kitten: susceptibility "begins suddenly near the start of the
fourth week", stays high to 6–8 weeks and is gone by about 3 months; 3–4 days of closure are enough at the peak
(Hubel & Wiesel 1970). Direction: kittens around 4–5 weeks (Daw & Wyatt 1976); ferrets rescued after darkness to
P35, not to P45–50 (Roy et al. 2018); strobe-reared cats never recover (Cynader & Chernenko 1976). The period
opens when local inhibition matures (Hensch 2005). In children, different functions have different sensitive
periods: long for acuity, "surprisingly short" for global motion (Lewis & Maurer 2005; Ellemberg et al. 2002),
while sensitivity to biological motion is spared after early deprivation (Hadad, Maurer & Lewis 2012) [b]. Faces:
children treated for early cataract show face-discrimination deficits years later (as described in Vogelsang et
al. 2018; first report Le Grand et al. 2001, listing only), and Sugita's monkeys locked onto the first
species of face they saw.

## 6. Illusions as tests

| Illusion | Follows from | Measured in animals | In infants |
|---|---|---|---|
| **Motion aftereffect** (after watching motion, a still scene drifts the other way) | direction-selective units that adapt, read out by comparison between directions (Anstis, Verstraten & Mather 1998; Mather et al. 2008) [a]. In owl-monkey MT the response to the adapted direction falls and to the opposite rises (Petersen, Baker & Allman 1985); macaque MT changes contrast gain (Kohn & Movshon 2003); human MT stays active during the illusion for as long as it lasts (Tootell et al. 1995) | rhesus monkey, magnitude "within the range found in human subjects" (Scott & Powell 1963); pigeon (Xiao & Güntürkün 2008); fly and zebrafish by title (Srinivasan & Dvorak 1979; Pérez-Schuster et al. 2016; listing only) | none found |
| **Fading of a steadily fixated or stabilised image; Troxler** | transient coding plus adaptation; fixational movements undo it (section 3) [a] | I found no behavioural animal test; the neural adaptation is measured in retina and V1 | none found |
| **Afterimage** (complementary colour after a patch is removed) | slow subtractive adaptation in retinal ganglion cells and a rebound at offset, "much slower" than photoreceptors (Zaidi, Ennis, Cao & Lee 2012) [b] | recorded in macaque retina (same paper) | none found |
| **Apparent motion** (a jump seen as movement) | direction-selective units respond to sampled motion within limits of step and interval (Adelson & Bergen 1985, model [a]; Newsome, Mikami & Wurtz 1986: MT thresholds match perception) | macaque (above) | newborns (mean 72 h) see a rod moving stroboscopically behind a box as one object (Valenza, Leo, Gava & Simion 2006) [b]; the largest usable step grows from 8 to 15 weeks, and at 8–11 weeks was larger with 40-ms than 20-ms intervals (Wattam-Bell 1992) [b] |
| **Reverse-phi** (contrast flips between frames, motion reverses) | motion computed by multiplying or correlating signals with their sign | fly, behaviour and neurons (Tuthill, Chiappe & Reiser 2011); zebrafish larvae follow first- and second-order motion (Orger, Smear, Anstis & Baier 2000) | none found |
| **Flash-lag** (a flash beside a moving thing looks behind it) | disputed [b/c]: extrapolation (Nijhawan 1994; Hogendoorn 2020), shorter latency for moving things (Krekelberg & Lappe 2001), or integration over about 80 ms after the flash (Eagleman & Sejnowski 2000). The retina already anticipates: activity travels near the leading edge of a moving bar (Berry, Brivanlou, Jordan & Meister 1999) [b] | macaques report it, growing linearly with speed, smaller than in humans (Subramaniyan et al. 2013); V1 responds sooner to moving than flashed bars (Subramaniyan et al. 2018); V4 maps shift along the path (Sundberg, Fallah & Reynolds 2006) | none found |
| **Rotating snakes** (a still pattern that seems to turn) | not settled; a network trained only to predict the next video frame "sees" it (Watanabe et al. 2018) [c] | fish (Gori et al. 2014); rhesus monkeys (Agrillo, Gori & Beran 2015) | 6- to 8-month-olds look longer at it than at a matched control (Kanazawa, Kitaoka & Yamaguchi 2013) [b] |

Usable as observations for a model, in order of how cheaply and safely they can be read: fading (seconds, needs
only the front end); afterimage rebound; motion aftereffect (needs direction-selective units; none before motion
experience, so it is also a test of development); apparent-motion limits. Flash-lag is a matter of tens of
milliseconds and cannot be measured at 10 frames a second. The user's claim that illusions exist because the
brain is built for moving pictures fits the first three rows and is a fair summary of them; it does not cover
illusions of size, lightness or geometry, which I did not survey.

## 7. Material

**From an infant's or child's point of view.**

| Corpus | Size | Access | Notes |
|---|---|---|---|
| **SAYCam** (Sullivan, Mei, Perfors, Wojcik & Frank 2021) | three children, 6–32 months, about 2 h a week; "more than 415 hours" in the introduction, "well over 500 hr" in the results; 480p, up to 30 frames/s, with sound; over 200,000 words transcribed | Databrary, authorised investigators only (institution signs the access agreement; ethics training; an IRB) | the corpus behind most "learning from a child's view" papers |
| **BabyView** (Long et al. 2024, preprint and CCN 2025) | paper: 868 h, children 6 months to 3 years, high resolution, large vertical field, gyroscope and accelerometer. Project page read 2026-11-28: release 2026.1 = 2,701 h from 50 children (released October 2026); 4,118 h from 99 children collected; a 31-h preschool set | Databrary volumes (IMU data on Redivis); authorised investigator, institutional approval of the planned use; models trained on it shared only with people who have access | **the access page restricts AI agents**: an agent may open the videos, frames, audio or transcripts only if the model runs locally or under terms that bar the provider from training on or reusing inputs |
| Head-camera corpora behind Fausey 2016 and Jayaraman & Smith 2019 | 143 h from 34 infants (1–24 months); 232 h from 51 infants (1–15 months) | I did not verify where or whether these are shared | includes the youngest ages (from 1 month), which SAYCam and BabyView lack; used in Sheybani et al. 2023 |
| Controlled-rearing chick material (Pandey, Lee, Wood & Wood 2024) | per condition 10,000 first-person images from a game-engine copy of the chamber; chick data from 35 chicks | "code and data ... along with the videos" at github.com/buildingamind/ChicksAndDNNs_ViewInvariance (article's statement; repository not opened) | the same lab's benchmark for raising machines and chicks alike: Pak, Lee, Wood & Wood 2023 |

**Other first-person natural video.**

| Corpus | Size | Licence / access |
|---|---|---|
| Visual Experience Dataset (Greene et al. 2024) | over 240 h, 717 sessions, 56 observers aged 7–46, with gaze and head tracking | de-identified world video and annotations on Databrary (volume 1612) |
| Ego4D (Grauman et al. 2022) | 3,670 h, 931 camera wearers, 74 locations; part with audio | licence agreement to sign, about 48 h for approval, credentials expire after 14 days; full primary set about 7.1 TB |
| EPIC-KITCHENS-100 (Damen et al. 2022) | 100 h, 20 M frames, 700 videos, 45 kitchens, audio-visual | CC BY-NC 4.0; direct download or torrent |
| Walking Tours (Venkataramanan et al. 2024) | 10 city walks plus one safari, 59 min to 2 h 55 min each, 4K at 60 frames/s, single takes | listed CC BY; fetched from the original video site by script |
| Toybox (Wang et al. 2018) | 12 categories × 30 objects, 12 videos each of a handled object (rotations, translations, zoom), 1080p at 30 frames/s, about 110 GB | public archive; no licence stated on the project page |
| CORe50 (Lomonaco & Maltoni 2017), already used here | 50 objects, 11 sessions, 15 s at 20 frames/s each | CC BY 4.0 |

**Freely licensed natural video with sound.** YFCC100M: about 0.8 million videos, every item under a Creative
Commons licence, terms vary per item (Thomee et al. 2016). Wikimedia Commons: free licences or public domain only;
non-commercial-only material "not accepted". VGGSound: over 200,000 ten-second clips, 550 h, 310 classes; the
list is CC BY 4.0 but the videos are other people's uploads and the project's download links are gone (Chen et
al. 2020). AudioSet (Gemmeke et al. 2017) is likewise a list of clips on a video site. Of the tables above,
EPIC-KITCHENS, SAYCam and BabyView carry sound. I could not verify the rights statement of the public-domain
film collections at the Internet Archive in this pass.

**For this learner.** The two infant corpora need an institutional agreement Kris may not have, and BabyView's
agent rule matters for a project run this way. Without an agreement, the nearest free material is first-person
video with sound (EPIC-KITCHENS, non-commercial), long single-take walks (Walking Tours), handled objects
(Toybox, CORe50) and the learner's own camera. Sheybani et al. (2023) say what to look for: slow, simple, close.

## Candidate mechanisms for a simulated learner

Ordered by how well established the biology is. "Frames" assume 10 a second (100 ms). Two limits of that rate:
nothing above 5 Hz can be represented, which is the flicker peak of a 3-month-old and below the adult's; and all
motion the learner sees is apparent motion with 100-ms steps. Angles cannot be turned into pixels here because I
do not know the window's field of view; that conversion has to be made before any speed below is used.

### 1. A front end that reports change and adapts [a]

- **Biology.** Sustained and transient ganglion-cell channels, ON and OFF; gain that falls within 0.1 s and again
  over about 10 s; a rebound at offset (Cleland et al. 1971; Baccus & Meister 2002; Zaidi et al. 2012).
- **Smallest form.** Per location two signals: sustained = the centre–surround of the present frame; transient =
  rectified difference between the present frame and a short running average (one or two frames), kept separately
  for brightening and darkening. Each unit divides its output by a running average of its own recent output with
  two time constants: about one frame, and about 100 frames (10 s). No learning rule; if one is wanted, Hosoya et
  al.'s anti-Hebbian lateral weights (a unit is inhibited by what has lately predicted it).
- **Should emerge.** A picture held still under a still eye fades over seconds and returns when the eye moves;
  removing a patch leaves a signal of the opposite sign; the cortex's input is dominated by what changes.
- **Wrong shortcut.** Background subtraction or a tracker from a library; resetting adaptation by rule at each
  saccade; a "novelty" score computed from stored frames.
- **Shows it working.** Fading in "a few seconds to a minute" and a 20-fold threshold rise under stabilisation
  (Coppola & Purves 1996; Kelly 1979); slow adaptation over about 10 s; ganglion-cell rebound.

### 2. An eye that never holds still [a for the movement and its benefit]

- **Biology.** Drift of about 50 arcmin/s between saccades, a few microsaccades; removing it costs fine detail
  (Rucci & Poletti 2015; Rucci et al. 2007; Intoy & Rucci 2020).
- **Smallest form.** Between saccades the window wanders as a slow random walk of about one receptor spacing per
  frame (sub-pixel sampling if the camera frame is larger than the window). State: a two-number offset. No rule.
- **Should emerge.** With mechanism 1, a static scene keeps producing transients at its edges, strongest for fine
  detail; without drift it fades. Edges become events that neighbouring units share in time.
- **Wrong shortcut.** Adding noise to the image instead of moving the eye; a sharpening filter.
- **Shows it working.** High-frequency patterns discriminated with drift and not without, low ones either way
  (Rucci et al. 2007).

### 3. One priority map: change, contrast, the upper field, and a goal that arrives late [a for the map]

- **Biology.** Superficial colliculus sums colour, luminance, orientation, flicker and motion contrast without
  regard to feature; deeper layers add goals; early saccades are stimulus-driven and later ones goal-driven; the
  upper field is represented more sharply; young infants disengage poorly (White et al. 2017; van Zoest et al.
  2004; Hafed & Chen 2016; Johnson, Posner & Rothbart 1991).
- **Smallest form.** The learner has the map. Add: (i) the transient signals of mechanism 1 as an input, so that
  onsets, flicker and an expanding dark region all raise priority; (ii) coarse resolution matching the eye's
  current acuity (mechanism 7), with dark-on-light and light-on-dark kept apart; (iii) a mild advantage for the
  upper part of the map; (iv) a "hold" signal at the fixated place that competes with the rest and is strong at
  first (sticky fixation), weakening as cortex learns; (v) learned or goal input entering the same competition a
  few frames after a new view, never replacing it. Winner-take-all; no rule here beyond those in RESEARCH_GAZE.md.
- **Should emerge.** At low acuity, a top-heavy pattern of dark blobs on a light oval draws the eye more than the
  same pattern inverted or contrast-reversed; a moving face (dark features, upper-heavy, moving) holds it; looming
  wins. Later the pull of that pattern should weaken as learned priority takes over (the second-month decline).
- **Wrong shortcut.** A trained face detector; a three-blob template matched to the image (that is CONSPEC
  installed, the one part of the account that is still a proposal); a rule "look at faces".
- **Shows it working.** Farroni et al. (2005) polarity conditions including the "pupil" rescue; Turati et al.
  (2002) top-heavy non-faces; Simion et al. (2008) upright point-light walker; Frank et al. (2009): at "3 months"
  gaze follows salience, later faces. If the face-like preference does not appear from (i)–(iii), record that; do
  not add a template.

### 4. Direction selectivity learned from watching motion [a in ferret and cat; hard-wired in mouse; unknown in primates]

- **Biology.** Cortical cells become directional by combining neighbouring inputs with different delays; in
  ferret this needs 3–6 h or more of moving patterns in a window after eye opening; flashed patterns and strobe
  rearing do not do it; weak biases exist beforehand and experience amplifies them (Li et al. 2006, 2008; Van
  Hooser et al. 2012; Roy et al. 2018; Humphrey & Saul 1998; Lien & Scanziani 2018).
- **Smallest form.** Give each cortical unit two copies of its 5×5 patch: the prompt one and a lagged one (the
  previous frame, or the sustained and transient channels of mechanism 1, which differ in timing). Same
  winner-take-all Hebbian rule as now, over the 5×5×2 input. State: one frame of delay. Inputs must overlap in
  space across the lag, so only displacements of a pixel or two per frame can be learned; that fits infants,
  whose direction sense starts at slow speeds.
- **Should emerge.** Units whose two halves are shifted copies of each other, i.e. direction selective, after
  video in true order and **not** after the same frames shuffled (the strobe-rearing control) nor after still
  photographs; a direction index that rises with hours of video; a motion aftereffect once mechanism 1's
  adaptation acts on these units.
- **Wrong shortcut.** Calling an optical-flow routine and feeding its output as a feature; wiring a fixed bank of
  motion detectors in four directions (defensible for a mouse retina, but it removes the thing to be observed).
- **Shows it working.** Naive median direction index 0.15 with 6% of cells at 0.5 or more, rising with motion and
  not with flashed training (Li et al. 2008); infants: no direction discrimination at 1 month, evoked response in
  under 25% below 7 weeks and 80% or more at 11–13 weeks, 5 deg/s before 20 deg/s (Wattam-Bell 1991, 1996;
  Braddick et al. 2005).

### 5. Pursuit as a slip-nulling reflex that waits for mechanism 4 [a for the behaviour and its course]

- **Biology.** Eye velocity is driven by the motion of the target's image, read from direction-selective cortex,
  with about 100 ms of delay; whole-field following exists at birth through a subcortical path; small-target
  pursuit is jerky in the newborn (under 15% smooth), gain about 0.5 at 2 months, 0.8 or more at 6 months;
  saccades make up the error (Lisberger 2010; Kremenitzer et al. 1979; Shea & Aslin 1990; Pieh et al. 2012).
- **Smallest form.** State: eye velocity (two numbers). Each frame, eye velocity += gain × (population vector of
  the direction-selective units at the centre of gaze), acting one frame late; a catch-up saccade when the target
  leaves the centre. The gain is not a schedule: it is whatever the direction-selective population delivers, so
  it starts near zero. The present "drift after motion" should be replaced by this, not kept beside it.
- **Should emerge.** No smooth following before direction-selective units exist, saccadic tracking instead; gain
  rising as they form, slow targets first; the eye staying on a moving face, which is what the user asked for.
- **Wrong shortcut.** An object tracker; centring the window on the centroid of frame differences (that is a
  position servo and gives perfect "pursuit" on the first day, which no infant shows).
- **Shows it working.** The table in section 2: fraction of time smooth, gain by age and speed, phase lag falling
  from 170 to 70 ms.

### 6. A pooling population that learns from what follows what [a for the phenomenon; every rule is c]

- **Biology.** Temporal contiguity builds and breaks tolerance in monkey IT within an hour, without reward;
  chicks need slow, smooth change to build view tolerance; in rat V1 it builds complex cells and leaves simple
  cells alone (Li & DiCarlo 2008, 2010, 2012; Wood & Wood 2016; Matteucci & Zoccolan 2020).
- **Smallest form.** A second population above the 256 filters, pooling over a neighbourhood, competitive and
  decorrelated like the first. Rule: Δw = α · ȳ · x with ȳ(t) = (1 − η) y(t) + η ȳ(t−1). For a trace lasting
  0.3–1 s at 10 frames/s, η is about 0.72–0.90 (my arithmetic from the windows Rolls 2012 gives). The trace must
  run **across saccades and pursuit**, since Li & DiCarlo's effect is exactly periphery-then-fovea. Guard against
  the known collapse: keep the competition and the relay's decorrelation, or use Halvagal & Zenke's two-term
  form.
- **Should emerge.** The same object coded more alike across its views when the video is in order than when
  shuffled, in this population and not in the first; tolerance to shifts of a few pixels (complex-cell-like);
  a deliberate swap during saccades producing confusions at the swapped place only.
- **Wrong shortcut.** Labels; a contrastive loss with negatives and backpropagation; augmentations standing in
  for time; pooling by a fixed max over positions (gives tolerance with nothing learned).
- **Shows it working.** Complex-like fraction 55% against 39% for ordered against shuffled rearing (Matteucci &
  Zoccolan 2020); view-tolerant after a turn every 15 s, view-bound after one every second, which at 10 frames/s
  is 2.4° against 36° per frame (Wood & Wood 2016; my arithmetic); −5.6 spikes/s per 400 swap exposures (Li &
  DiCarlo 2008). Expect no gain where views already look alike (Wang et al. 2005).

### 7. Blurry first [a for the facts; c for the benefit]

- **Biology.** Acuity from about 0.7 c/deg to 4 c/deg at 3 months and 16–20 c/deg at 8–13 months; contrast
  threshold from 7% to 0.5% by 9 weeks; red before blue, most colour by 3 months (section 5).
- **Smallest form.** Low-pass the eye's input and lower its contrast early, relaxing with the learner's age or
  amount of experience; colour gain rising likewise. This is the eye maturing, not a training trick.
- **Should emerge.** Larger receptive fields that stay large; the coarse-scale biases of mechanism 3.
- **Wrong shortcut.** A blur schedule tuned to a benchmark score.
- **Shows it working.** Receptive-field size after blurred-then-sharp against sharp-only exposure (Vogelsang et
  al. 2018); newborn preferences tracking the contrast sensitivity function (Valenza et al. 1996).

### 8. Practice before the eyes open [a in mouse and ferret; c for anything about faces]

- **Biology.** Retinal waves drive the whole visual system before vision; for a few days they travel in the
  direction of forward-motion flow and set up direction selectivity in the colliculus; dark-reared ferrets
  already have weak, locally coherent direction biases (Ackman, Burbridge & Crair 2012; Ge et al. 2021; Van
  Hooser et al. 2012). "Innate learning" from such patterns gives V1-like codes (Albert, Schnabel & Field 2008)
  [c].
- **Smallest form.** Before the first real image, run the same learning rules on internally generated travelling
  blobs. Gives mechanism 4 its initial biases without wiring them.
- **Wrong shortcut.** Initialising filters as Gabors or as direction detectors.
- **Shows it working.** Weak direction biases present before visual experience, strengthened and not reversed by
  it (Van Hooser et al. 2012).

### 9. Not yet buildable: predispositions for animate motion and for the face arrangement itself [b / c]

Newborns and naive chicks prefer biological motion, self-propelled starts and speed changes, and chicks have
face-selective neurons without experience. No mechanism is known at the level needed here (candidates: the local
motion of feet; onsets of motion). Keep them as observations to look for after mechanisms 1–5 exist.

**Suggested order of work:** 1 and 2 together (small, solid, and they give fading as a first observation); then 4
with the shuffled-frame control; then 5 on top of 4, which is the answer to "bad at following faces"; 3's
additions alongside; 6 only once there is a population for it to act on.

## Gaps and things not verified

- No study found of the motion aftereffect, flash-lag, Troxler fading or afterimages in human infants.
- No measurement found of pursuit gain for faces against matched objects in young infants.
- Whether cortical direction selectivity needs visual experience in primates is untested.
- The adult rate of "about three saccades a second" is from memory, not from a page opened here.
- Listing-only items (title and citation seen, no abstract): they are marked below; among them the fetal study
  (Reid et al. 2017, known here through its critique), the fly and zebrafish aftereffect papers, the first
  stabilised-image papers, Barlow's retina papers, Nijhawan (1994).
- Not opened at all and therefore not cited as sources: Wertheimer (1912), Troxler (1804), Yarbus, Johnson &
  Morton's 1991 book, Aslin's 1981 chapter on infant pursuit, Rucci & Victor (2015; blocked), the public-domain
  film collections.
- Availability of the head-camera corpora with infants under 6 months was not established.
- BabyView's release figures differed between two readings on the same day (a search summary and the project
  page); the table gives the project page.
- The earlier reports in this folder were not cross-checked against this one.

## References

Marks: **full text** = the article body was read (in part where noted); **abstract** = the abstract on PubMed,
Europe PMC, Crossref or arXiv; **listing only** = citation record only.

**1. What infants look at**

- Goren CC, Sarty M, Wu PY (1975). Visual following and pattern discrimination of face-like stimuli by newborn infants. *Pediatrics* 56: 544-549. doi:10.1542/peds.56.4.544 — **abstract**
- Johnson MH, Dziurawiec S, Ellis H, Morton J (1991). Newborns' preferential tracking of face-like stimuli and its subsequent decline. *Cognition* 40: 1-19. doi:10.1016/0010-0277(91)90045-6 — **abstract**
- Morton J, Johnson MH (1991). CONSPEC and CONLERN: a two-process theory of infant face recognition. *Psychological review* 98: 164-181. doi:10.1037/0033-295x.98.2.164 — **abstract**
- Valenza E, Simion F, Cassia VM, Umiltà C (1996). Face preference at birth. *Journal of experimental psychology. Human perception and performance* 22: 892-903. doi:10.1037//0096-1523.22.4.892 — **abstract**
- Simion F, Valenza E, Macchi Cassia V, Turati C, Umiltà C (2002). Newborns’ preference for up–down asymmetrical configurations. *Developmental Science* 5: 427-434. doi:10.1111/1467-7687.00237 — **abstract**
- Turati C, Simion F, Milani I, Umiltà C (2002). Newborns' preference for faces: what is crucial?. *Developmental psychology* 38: 875-882. doi:10.1037/0012-1649.38.6.875 — **abstract**
- Cassia VM, Turati C, Simion F (2004). Can a nonspecific bias toward top-heavy patterns explain newborns' face preference?. *Psychological science* 15: 379-383. doi:10.1111/j.0956-7976.2004.00688.x — **abstract**
- Cassia VM, Valenza E, Simion F, Leo I (2008). Congruency as a nonspecific perceptual property contributing to newborns' face preference. *Child development* 79: 807-820. doi:10.1111/j.1467-8624.2008.01160.x — **abstract**
- Farroni T, Johnson MH, Menon E, Zulian L, Faraguna D, Csibra G (2005). Newborns' preference for face-relevant stimuli: effects of contrast polarity. *Proceedings of the National Academy of Sciences of the United States of America* 102: 17245-17250. doi:10.1073/pnas.0502205102 — **full text**
- Farroni T, Csibra G, Simion F, Johnson MH (2002). Eye contact detection in humans from birth. *Proceedings of the National Academy of Sciences of the United States of America* 99: 9602-9605. doi:10.1073/pnas.152159999 — **full text**
- Simion F, Valenza E, Umiltà C, Dalla Barba B (1998). Preferential orienting to faces in newborns: a temporal-nasal asymmetry. *Journal of experimental psychology. Human perception and performance* 24: 1399-1405. doi:10.1037//0096-1523.24.5.1399 — **abstract**
- Tomalski P, Csibra G, Johnson MH (2009). Rapid orienting toward face-like stimuli with gaze-relevant contrast information. *Perception* 38: 569-578. doi:10.1068/p6137 — **abstract**
- Johnson MH (2005). Subcortical face processing. *Nature reviews. Neuroscience* 6: 766-774. doi:10.1038/nrn1766 — **abstract**
- Johnson MH, Senju A, Tomalski P (2015). The two-process theory of face processing: modifications based on two decades of data from infants and adults. *Neuroscience and biobehavioral reviews* 50: 169-179. doi:10.1016/j.neubiorev.2014.10.009 — **abstract**
- Simion F, Giorgio ED (2015). Face perception and processing in early infancy: inborn predispositions and developmental changes. *Frontiers in psychology* 6: 969. doi:10.3389/fpsyg.2015.00969 — **full text**
- Turati C (2004). Why Faces Are Not Special to Newborns. *Current Directions in Psychological Science* 13: 5-8. doi:10.1111/j.0963-7214.2004.01301002.x — **abstract**
- Chien SH (2011). No more top-heavy bias: infants and adults prefer upright faces but not top-heavy geometric or face-like patterns. *Journal of vision* 11: 13. doi:10.1167/11.6.13 — **abstract**
- Dupierrix E, de Boisferon AH, Méary D, Lee K, Quinn PC, Di Giorgio E, et al (2014). Preference for human eyes in human infants. *Journal of experimental child psychology* 123: 138-146. doi:10.1016/j.jecp.2013.12.010 — **abstract**
- Di Giorgio E, Turati C, Altoè G, Simion F (2012). Face detection in complex visual displays: an eye-tracking study with 3- and 6-month-old infants and adults. *Journal of experimental child psychology* 113: 66-77. doi:10.1016/j.jecp.2012.04.012 — **abstract**
- Gliga T, Elsabbagh M, Andravizou A, Johnson M (2009). Faces Attract Infants' Attention in Complex Displays. *Infancy* 14: 550-562. doi:10.1080/15250000903144199 — **abstract**
- Frank MC, Vul E, Johnson SP (2009). Development of infants' attention to faces during the first year. *Cognition* 110: 160-170. doi:10.1016/j.cognition.2008.11.010 — **abstract**
- Frank MC, Amso D, Johnson SP (2014). Visual search and attention to faces during early infancy. *Journal of experimental child psychology* 118: 13-26. doi:10.1016/j.jecp.2013.08.012 — **abstract**
- Kelly DJ, Duarte S, Meary D, Bindemann M, Pascalis O (2019). Infants rapidly detect human faces in complex naturalistic visual scenes. *Developmental science* 22: e12829. doi:10.1111/desc.12829 — **abstract**
- Mondloch C, Lewis T, Budreau D, Maurer D, Dannemiller J, Stephens B, Kleiner-Gathercoal K (1999). Face perception during early infancy. *Psychological Science* 10: 419-422. doi:10.1111/1467-9280.00179 — **abstract**
- Acerra F, Burnod Y, de Schonen S (2002). Modelling aspects of face processing in early infancy. *Developmental Science* 5: 98-117. doi:10.1111/1467-7687.00215 — **abstract**
- Wilkinson N, Paikan A, Gredebäck G, Rea F, Metta G (2014). Staring us in the face? An embodied theory of innate face preference. *Developmental science* 17: 809-825. doi:10.1111/desc.12159 — **abstract**
- Baek S, Song M, Jang J, Kim G, Paik SB (2021). Face detection in untrained deep neural networks. *Nature communications* 12: 7328. doi:10.1038/s41467-021-27606-9 — **abstract**
- Bednar JA, Miikkulainen R (2003). Learning innate face preferences. *Neural computation* 15: 1525-1557. doi:10.1162/089976603321891792 — **abstract**
- Buiatti M, Di Giorgio E, Piazza M, Polloni C, Menna G, Taddei F, et al (2019). Cortical route for facelike pattern processing in human newborns. *Proceedings of the National Academy of Sciences of the United States of America* 116: 4625-4630. doi:10.1073/pnas.1812419116 — **abstract**
- Farroni T, Chiarelli AM, Lloyd-Fox S, Massaccesi S, Merla A, Di Gangi V, et al (2013). Infant cortex responds to other humans from shortly after birth. *Scientific reports* 3: 2851. doi:10.1038/srep02851 — **abstract**
- Yu G, Katz LN, Quaia C, Messinger A, Krauzlis RJ (2024). Short-latency preference for faces in primate superior colliculus depends on visual cortex. *Neuron* 112: 2814-2822.e4. doi:10.1016/j.neuron.2024.06.005 — **full text**
- Nguyen MN, Matsumoto J, Hori E, Maior RS, Tomaz C, Tran AH, et al (2014). Neuronal responses to face-like and facial stimuli in the monkey superior colliculus. *Frontiers in behavioral neuroscience* 8: 85. doi:10.3389/fnbeh.2014.00085 — **abstract**
- Le QV, Nishimaru H, Matsumoto J, Takamura Y, Hori E, Maior RS, et al (2020). A Prototypical Template for Rapid Face Detection Is Embedded in the Monkey Superior Colliculus. *Frontiers in systems neuroscience* 14: 5. doi:10.3389/fnsys.2020.00005 — **abstract**
- Perry VH, Cowey A (1984). Retinal ganglion cells that project to the superior colliculus and pretectum in the macaque monkey. *Neuroscience* 12: 1125-1137. doi:10.1016/0306-4522(84)90007-1 — **abstract**
- Hafed ZM, Chen CY (2016). Sharper, Stronger, Faster Upper Visual Field Representation in Primate Superior Colliculus. *Current biology* 26: 1647-1658. doi:10.1016/j.cub.2016.04.059 — **abstract**
- Reid VM, Dunn K, Young RJ, Amu J, Donovan T, Reissland N (2018). The Human Fetus Preferentially Engages with Face-like Visual Stimuli. *Current biology* 28: 824. doi:10.1016/j.cub.2018.02.025 — **listing only** (the record opened is the 2018 correction notice; the article appeared in 2017)
- Scheel AM, Ritchie SJ, Brown NJL, Jacques SL (2018). Methodological problems in a study of fetal visual perception. *Current biology* 28: R594-R596. doi:10.1016/j.cub.2018.03.047 — **abstract**
- Sugita Y (2008). Face perception in monkeys reared with no exposure to faces. *Proceedings of the National Academy of Sciences of the United States of America* 105: 394-398. doi:10.1073/pnas.0706079105 — **abstract**
- Arcaro MJ, Schade PF, Vincent JL, Ponce CR, Livingstone MS (2017). Seeing faces is necessary for face-domain formation. *Nature neuroscience* 20: 1404-1412. doi:10.1038/nn.4635 — **full text**
- Livingstone MS, Vincent JL, Arcaro MJ, Srihasam K, Schade PF, Savage T (2017). Development of the macaque face-patch system. *Nature communications* 8: 14897. doi:10.1038/ncomms14897 — **abstract**
- Rosa-Salva O, Regolin L, Vallortigara G (2010). Faces are special for newly hatched chicks: evidence for inborn domain-specific mechanisms underlying spontaneous preferences for face-like stimuli. *Developmental science* 13: 565-577. doi:10.1111/j.1467-7687.2009.00914.x — **abstract**
- Rosa Salva O, Farroni T, Regolin L, Vallortigara G, Johnson MH (2011). The evolution of social orienting: evidence from chicks (Gallus gallus) and human newborns. *PloS one* 6: e18802. doi:10.1371/journal.pone.0018802 — **abstract**
- Rosa Salva O, Regolin L, Vallortigara G (2012). Inversion of contrast polarity abolishes spontaneous preferences for face-like stimuli in newborn chicks. *Behavioural brain research* 228: 133-143. doi:10.1016/j.bbr.2011.11.025 — **abstract**
- Kobylkov D, Rosa-Salva O, Zanon M, Vallortigara G (2024). Innate face-selectivity in the brain of young domestic chicks. *Proceedings of the National Academy of Sciences of the United States of America* 121: e2410404121. doi:10.1073/pnas.2410404121 — **abstract**
- Senju A, Johnson MH (2009). The eye contact effect: mechanisms and development. *Trends in cognitive sciences* 13: 127-134. doi:10.1016/j.tics.2008.11.009 — **abstract**
- Slater A, Morison V, Town C, Rose D (1985). Movement perception and identity constancy in the new‐born baby. *British Journal of Developmental Psychology* 3: 211-220. doi:10.1111/j.2044-835x.1985.tb00974.x — **abstract**
- Dannemiller JL, Freedland RL (1989). The detection of slow stimulus movement in 2- to 5-month-olds. *Journal of experimental child psychology* 47: 337-355. doi:10.1016/0022-0965(89)90018-0 — **abstract**
- Simion F, Regolin L, Bulf H (2008). A predisposition for biological motion in the newborn baby. *Proceedings of the National Academy of Sciences of the United States of America* 105: 809-813. doi:10.1073/pnas.0707021105 — **abstract**
- Bardi L, Regolin L, Simion F (2011). Biological motion preference in humans at birth: role of dynamic and configural properties. *Developmental science* 14: 353-359. doi:10.1111/j.1467-7687.2010.00985.x — **abstract**
- Vallortigara G, Regolin L, Marconato F (2005). Visually inexperienced chicks exhibit spontaneous preference for biological motion patterns. *PLoS biology* 3: e208. doi:10.1371/journal.pbio.0030208 — **abstract**
- Troje NF, Westhoff C (2006). The inversion effect in biological motion perception: evidence for a "life detector"?. *Current biology* 16: 821-824. doi:10.1016/j.cub.2006.03.022 — **abstract**
- Fox R, McDaniel C (1982). The perception of biological motion by human infants. *Science (New York, N.Y.)* 218: 486-487. doi:10.1126/science.7123249 — **abstract**
- Di Giorgio E, Lunghi M, Simion F, Vallortigara G (2017). Visual cues of motion that trigger animacy perception at birth: the case of self-propulsion. *Developmental science* 20. doi:10.1111/desc.12394 — **abstract**
- Mascalzoni E, Regolin L, Vallortigara G (2010). Innate sensitivity for self-propelled causal agency in newly hatched chicks. *Proceedings of the National Academy of Sciences of the United States of America* 107: 4483-4485. doi:10.1073/pnas.0908792107 — **abstract**
- Rosa-Salva O, Grassi M, Lorenzi E, Regolin L, Vallortigara G (2016). Spontaneous preference for visual cues of animacy in naïve domestic chicks: The case of speed changes. *Cognition* 157: 49-60. doi:10.1016/j.cognition.2016.08.014 — **abstract**
- Ball W, Tronick E (1971). Infant responses to impending collision: optical and real. *Science (New York, N.Y.)* 171: 818-820. doi:10.1126/science.171.3973.818 — **abstract**
- Orioli G, Filippetti ML, Gerbino W, Dragovic D, Farroni T (2018). Trajectory Discrimination and Peripersonal Space Perception in Newborns. *Infancy* 23: 252-267. doi:10.1111/infa.12207 — **abstract**
- Schiff W, Caviness JA, Gibson JJ (1962). Persistent fear responses in rhesus monkeys to the optical stimulus of "looming". *Science (New York, N.Y.)* 136: 982-983. doi:10.1126/science.136.3520.982 — **abstract**
- Sun H, Frost BJ (1998). Computation of different optical variables of looming objects in pigeon nucleus rotundus neurons. *Nature neuroscience* 1: 296-303. doi:10.1038/1110 — **abstract**
- Sugden NA, Mohamed-Ali MI, Moulson MC (2014). I spy with my little eye: typical, daily exposure to faces documented from a first-person infant perspective. *Developmental psychobiology* 56: 249-261. doi:10.1002/dev.21183 — **full text (part)**
- Jayaraman S, Fausey CM, Smith LB (2015). The Faces in Infant-Perspective Scenes Change over the First Year of Life. *PloS one* 10: e0123780. doi:10.1371/journal.pone.0123780 — **full text (part)**
- Fausey CM, Jayaraman S, Smith LB (2016). From faces to hands: Changing visual input in the first two years. *Cognition* 152: 101-107. doi:10.1016/j.cognition.2016.03.005 — **full text**
- Jayaraman S, Smith LB (2019). Faces in early visual environments are persistent not just frequent. *Vision research* 157: 213-221. doi:10.1016/j.visres.2018.05.005 — **abstract**
- Jayaraman S, Fausey CM, Smith LB (2017). Why are faces denser in the visual experiences of younger than older infants?. *Developmental psychology* 53: 38-49. doi:10.1037/dev0000230 — **abstract**
- Long BL, Sanchez A, Kraus AM, Agrawal K, Frank MC (2022). Automated detections reveal the social information in the changing infant view. *Child development* 93: 101-116. doi:10.1111/cdev.13648 — **abstract**
- Kretch KS, Franchak JM, Adolph KE (2014). Crawling and walking infants see the world differently. *Child development* 85: 1503-1518. doi:10.1111/cdev.12206 — **abstract**
- Anderson EM, Candy TR, Gold JM, Smith LB (2024). An edge-simplicity bias in the visual input to young infants. *Science advances* 10: eadj8571. doi:10.1126/sciadv.adj8571 — **abstract**
- Smith LB, Jayaraman S, Clerkin E, Yu C (2018). The Developing Infant Creates a Curriculum for Statistical Learning. *Trends in cognitive sciences* 22: 325-336. doi:10.1016/j.tics.2018.02.004 — **abstract**

**2. Eye movements**

- Gharib A, Thompson BL (2022). Analysis and novel methods for capture of normative eye-tracking data in 2.5-month old infants. *PloS one* 17: e0278423. doi:10.1371/journal.pone.0278423 — **full text**
- Wass SV, Smith TJ (2014). Individual Differences in Infant Oculomotor Behavior During the Viewing of Complex Naturalistic Scenes. *Infancy* 19: 352-384. doi:10.1111/infa.12049 — **full text**
- van Renswoude DR, Visser I, Raijmakers MEJ, Tsang T, Johnson SP (2019). Real-world scene perception in infants: What factors guide attention allocation?. *Infancy* 24: 693-717. doi:10.1111/infa.12308 — **abstract**
- Hainline L, Turkel J, Abramov I, Lemerise E, Harris CM (1984). Characteristics of saccades in human infants. *Vision research* 24: 1771-1780. doi:10.1016/0042-6989(84)90008-7 — **abstract**
- Bronson GW (1990). Changes in infants' visual scanning across the 2- to 14-week age period. *Journal of experimental child psychology* 49: 101-125. doi:10.1016/0022-0965(90)90051-9 — **abstract**
- Hunnius S, Geuze RH (2004). Developmental Changes in Visual Scanning of Dynamic Faces and Abstract Stimuli in Infants: A Longitudinal Study. *Infancy* 6: 231-255. doi:10.1207/s15327078in0602_5 — **abstract**
- Helo A, Rämä P, Pannasch S, Meary D (2016). Eye movement patterns and visual attention during scene viewing in 3- to 12-month-olds. *Visual neuroscience* 33: E014. doi:10.1017/s0952523816000110 — **abstract**
- Atkinson J, Hood B, Wattam-Bell J, Braddick O (1992). Changes in infants' ability to switch visual attention in the first three months of life. *Perception* 21: 643-653. doi:10.1068/p210643 — **abstract**
- Johnson MH, Posner MI, Rothbart MK (1991). Components of visual orienting in early infancy: contingency learning, anticipatory looking, and disengaging. *Journal of cognitive neuroscience* 3: 335-344. doi:10.1162/jocn.1991.3.4.335 — **abstract**
- Johnson MH (1990). Cortical maturation and the development of visual attention in early infancy. *Journal of cognitive neuroscience* 2: 81-95. doi:10.1162/jocn.1990.2.2.81 — **abstract**
- Kremenitzer JP, Vaughan HG, Kurtzberg D, Dowling K (1979). Smooth-pursuit eye movements in the newborn infant. *Child development* 50: 442-448. doi:10.1111/j.1467-8624.1979.tb04127.x — **abstract**
- Phillips JO, Finocchio DV, Ong L, Fuchs AF (1997). Smooth pursuit in 1- to 4-month-old human infants. *Vision research* 37: 3009-3020. doi:10.1016/s0042-6989(97)00107-7 — **abstract**
- Von Hofsten C, Rosander K (1996). The development of gaze control and predictive tracking in young infants. *Vision research* 36: 81-96. doi:10.1016/0042-6989(95)00054-4 — **abstract**
- Rosander K, von Hofsten C (2000). Visual-vestibular interaction in early infancy. *Experimental brain research* 133: 321-333. doi:10.1007/s002210000413 — **abstract**
- Shea SL, Aslin RN (1990). Oculomotor responses to step-ramp targets by young human infants. *Vision research* 30: 1077-1092. doi:10.1016/0042-6989(90)90116-3 — **abstract**
- von Hofsten C, Rosander K (1997). Development of smooth pursuit tracking in young infants. *Vision research* 37: 1799-1810. doi:10.1016/s0042-6989(96)00332-x — **abstract**
- Pieh C, Proudlock F, Gottlob I (2012). Smooth pursuit in infants: maturation and the influence of stimulation. *The British journal of ophthalmology* 96: 73-77. doi:10.1136/bjo.2010.191726 — **abstract**
- Naegele JR, Held R (1982). The postnatal development of monocular optokinetic nystagmus in infants. *Vision research* 22: 341-346. doi:10.1016/0042-6989(82)90149-3 — **abstract**
- Lisberger SG (2010). Visual guidance of smooth-pursuit eye movements: sensation, action, and what happens in between. *Neuron* 66: 477-491. doi:10.1016/j.neuron.2010.03.027 — **abstract**
- Fecteau JH, Munoz DP (2006). Salience, relevance, and firing: a priority map for target selection. *Trends in cognitive sciences* 10: 382-390. doi:10.1016/j.tics.2006.06.011 — **abstract**
- Veale R, Hafed ZM, Yoshida M (2017). How is visual salience computed in the brain? Insights from behaviour, neurobiology and modelling. *Philosophical transactions of the Royal Society of London. Series B, Biological sciences* 372: 20160113. doi:10.1098/rstb.2016.0113 — **full text (part)**
- Krauzlis RJ, Lovejoy LP, Zénon A (2013). Superior colliculus and visual spatial attention. *Annual review of neuroscience* 36: 165-182. doi:10.1146/annurev-neuro-062012-170249 — **abstract**
- White BJ, Berg DJ, Kan JY, Marino RA, Itti L, Munoz DP (2017). Superior colliculus neurons encode a visual saliency map during free viewing of natural dynamic video. *Nature communications* 8: 14263. doi:10.1038/ncomms14263 — **full text**
- White BJ, Kan JY, Levy R, Itti L, Munoz DP (2017). Superior colliculus encodes visual saliency before the primary visual cortex. *Proceedings of the National Academy of Sciences of the United States of America* 114: 9451-9456. doi:10.1073/pnas.1701003114 — **full text**
- Warner CE, Kwan WC, Bourne JA (2012). The early maturation of visual cortical area MT is dependent on input from the retinorecipient medial portion of the inferior pulvinar. *The Journal of neuroscience* 32: 17073-17085. doi:10.1523/jneurosci.3269-12.2012 — **abstract**
- Bourne JA, Morrone MC (2017). Plasticity of Visual Pathways and Function in the Developing Brain: Is the Pulvinar a Crucial Player?. *Frontiers in systems neuroscience* 11: 3. doi:10.3389/fnsys.2017.00003 — **abstract**
- van Zoest W, Donk M, Theeuwes J (2004). The role of stimulus-driven and goal-driven control in saccadic visual selection. *Journal of experimental psychology. Human perception and performance* 30: 746-759. doi:10.1037/0096-1523.30.4.749 — **abstract**
- Donk M, van Zoest W (2008). Effects of salience are short-lived. *Psychological science* 19: 733-739. doi:10.1111/j.1467-9280.2008.02149.x — **abstract**
- Theeuwes J (2010). Top-down and bottom-up control of visual selection. *Acta psychologica* 135: 77-99. doi:10.1016/j.actpsy.2010.02.006 — **abstract**
- Awh E, Belopolsky AV, Theeuwes J (2012). Top-down versus bottom-up attentional control: a failed theoretical dichotomy. *Trends in cognitive sciences* 16: 437-443. doi:10.1016/j.tics.2012.06.010 — **abstract**
- Trappenberg TP, Dorris MC, Munoz DP, Klein RM (2001). A model of saccade initiation based on the competitive integration of exogenous and endogenous signals in the superior colliculus. *Journal of cognitive neuroscience* 13: 256-271. doi:10.1162/089892901564306 — **abstract**

**3. Retina, change, direction selectivity**

- Cleland BG, Dubin MW, Levick WR (1971). Sustained and transient neurones in the cat's retina and lateral geniculate nucleus. *The Journal of physiology* 217: 473-496. doi:10.1113/jphysiol.1971.sp009581 — **abstract**
- Enroth-Cugell C, Robson JG (1966). The contrast sensitivity of retinal ganglion cells of the cat. *The Journal of physiology* 187: 517-552. doi:10.1113/jphysiol.1966.sp008107 — **abstract**
- Merigan WH, Maunsell JH (1993). How parallel are the primate visual pathways? *Annual review of neuroscience* 16: 369-402. doi:10.1146/annurev.ne.16.030193.002101 — **listing only**
- Hosoya T, Baccus SA, Meister M (2005). Dynamic predictive coding by the retina. *Nature* 436: 71-77. doi:10.1038/nature03689 — **abstract**
- Srinivasan MV, Laughlin SB, Dubs A (1982). Predictive coding: a fresh view of inhibition in the retina. *Proceedings of the Royal Society of London. Series B, Biological sciences* 216: 427-459. doi:10.1098/rspb.1982.0085 — **abstract**
- Baccus SA, Meister M (2002). Fast and slow contrast adaptation in retinal circuitry. *Neuron* 36: 909-919. doi:10.1016/s0896-6273(02)01050-4 — **abstract**
- Benucci A, Saleem AB, Carandini M (2013). Adaptation maintains population homeostasis in primary visual cortex. *Nature neuroscience* 16: 724-729. doi:10.1038/nn.3382 — **abstract**
- Solomon SG, Kohn A (2014). Moving sensory adaptation beyond suppressive effects in single neurons. *Current biology* 24: R1012-22. doi:10.1016/j.cub.2014.09.001 — **abstract**
- Ditchburn RW, Ginsborg BL (1952). Vision with a stabilized retinal image. *Nature* 170: 36-37. doi:10.1038/170036a0 — **listing only**
- Riggs LA, Ratliff F, Cornsweet JC, Cornsweet TN (1953). The disappearance of steadily fixated visual test objects. *Journal of the Optical Society of America* 43: 495-501. doi:10.1364/josa.43.000495 — **listing only**
- Coppola D, Purves D (1996). The extraordinarily rapid disappearance of entoptic images. *Proceedings of the National Academy of Sciences of the United States of America* 93: 8001-8004. doi:10.1073/pnas.93.15.8001 — **abstract**
- Kelly DH (1979). Motion and vision. I. Stabilized images of stationary gratings. *Journal of the Optical Society of America* 69: 1266-1274. doi:10.1364/josa.69.001266 — **abstract**
- Martinez-Conde S, Macknik SL, Troncoso XG, Dyar TA (2006). Microsaccades counteract visual fading during fixation. *Neuron* 49: 297-305. doi:10.1016/j.neuron.2005.11.033 — **abstract**
- Simons D, Lleras A, Martinez-Conde S, Slichter D, Caddigan E, Nevarez G (2006). Induced visual fading of complex images. *Journal of vision* 6: 1093-1101. doi:10.1167/6.10.9 — **abstract**
- Rucci M, Poletti M (2015). Control and Functions of Fixational Eye Movements. *Annual review of vision science* 1: 499-518. doi:10.1146/annurev-vision-082114-035742 — **full text**
- Rucci M, Iovin R, Poletti M, Santini F (2007). Miniature eye movements enhance fine spatial detail. *Nature* 447: 851-854. doi:10.1038/nature05866 — **abstract**
- Kuang X, Poletti M, Victor JD, Rucci M (2012). Temporal encoding of spatial information during active visual fixation. *Current biology* 22: 510-514. doi:10.1016/j.cub.2012.01.050 — **abstract**
- Intoy J, Rucci M (2020). Finely tuned eye movements enhance visual acuity. *Nature communications* 11: 795. doi:10.1038/s41467-020-14616-2 — **abstract**
- Barlow HB, Hill RM (1963). Selective sensitivity to direction of movement in ganglion cells of the rabbit retina. *Science (New York, N.Y.)* 139: 412-414. doi:10.1126/science.139.3553.412 — **abstract**
- Barlow HB, Levick WR (1965). The mechanism of directionally selective units in rabbit's retina. *The Journal of physiology* 178: 477-504. doi:10.1113/jphysiol.1965.sp007638 — **listing only**
- Elstrott J, Anishchenko A, Greschner M, Sher A, Litke AM, Chichilnisky EJ, Feller MB (2008). Direction selectivity in the retina is established independent of visual experience and cholinergic retinal waves. *Neuron* 58: 499-506. doi:10.1016/j.neuron.2008.03.013 — **abstract**
- Bos R, Gainer C, Feller MB (2016). Role for Visual Experience in the Development of Direction-Selective Circuits. *Current biology* 26: 1367-1375. doi:10.1016/j.cub.2016.03.073 — **abstract**
- Ge X, Zhang K, Gribizis A, Hamodi AS, Sabino AM, Crair MC (2021). Retinal waves prime visual motion detection by simulating future optic flow. *Science (New York, N.Y.)* 373: eabd0830. doi:10.1126/science.abd0830 — **abstract**
- Ackman JB, Burbridge TJ, Crair MC (2012). Retinal waves coordinate patterned activity throughout the developing visual system. *Nature* 490: 219-225. doi:10.1038/nature11529 — **abstract**
- Kim YJ, Peterson BB, Crook JD, Joo HR, Wu J, Puller C, et al (2022). Origins of direction selectivity in the primate retina. *Nature communications* 13: 2862. doi:10.1038/s41467-022-30405-5 — **abstract**
- Li Y, Fitzpatrick D, White LE (2006). The development of direction selectivity in ferret visual cortex requires early visual experience. *Nature neuroscience* 9: 676-681. doi:10.1038/nn1684 — **abstract**
- Li Y, Van Hooser SD, Mazurek M, White LE, Fitzpatrick D (2008). Experience with moving visual stimuli drives the early development of cortical direction selectivity. *Nature* 456: 952-956. doi:10.1038/nature07417 — **full text**
- Smith GB, Sederberg A, Elyada YM, Van Hooser SD, Kaschube M, Fitzpatrick D (2015). The development of cortical circuits for motion discrimination. *Nature neuroscience* 18: 252-261. doi:10.1038/nn.3921 — **abstract**
- Van Hooser SD, Li Y, Christensson M, Smith GB, White LE, Fitzpatrick D (2012). Initial neighborhood biases and the quality of motion stimulation jointly influence the rapid emergence of direction preference in visual cortex. *The Journal of neuroscience* 32: 7258-7266. doi:10.1523/jneurosci.0230-12.2012 — **abstract**
- Roy A, Christie IK, Escobar GM, Osik JJ, Popović M, Ritter NJ, et al (2018). Does experience provide a permissive or instructive influence on the development of direction selectivity in visual cortex?. *Neural development* 13: 16. doi:10.1186/s13064-018-0113-x — **full text**
- Cynader M, Chernenko G (1976). Abolition of direction selectivity in the visual cortex of the cat. *Science (New York, N.Y.)* 193: 504-505. doi:10.1126/science.941025 — **abstract**
- Humphrey AL, Saul AB (1998). Strobe rearing reduces direction selectivity in area 17 by altering spatiotemporal receptive-field structure. *Journal of neurophysiology* 80: 2991-3004. doi:10.1152/jn.1998.80.6.2991 — **abstract**
- Daw NW, Wyatt HJ (1976). Kittens reared in a unidirectional environment: evidence for a critical period. *The Journal of physiology* 257: 155-170. doi:10.1113/jphysiol.1976.sp011361 — **abstract**
- Rochefort NL, Narushima M, Grienberger C, Marandi N, Hill DN, Konnerth A (2011). Development of direction selectivity in mouse cortical neurons. *Neuron* 71: 425-432. doi:10.1016/j.neuron.2011.06.013 — **abstract**
- Hillier D, Fiscella M, Drinnenberg A, Trenholm S, Rompani SB, Raics Z, et al (2017). Causal evidence for retina-dependent and -independent visual motion computations in mouse cortex. *Nature neuroscience* 20: 960-968. doi:10.1038/nn.4566 — **abstract**
- Kiorpes L, Movshon JA (2004). Development of sensitivity to visual motion in macaque monkeys. *Visual neuroscience* 21: 851-859. doi:10.1017/s0952523804216054 — **abstract**
- Lien AD, Scanziani M (2018). Cortical direction selectivity emerges at convergence of thalamic synapses. *Nature* 558: 80-86. doi:10.1038/s41586-018-0148-5 — **abstract**
- Saul AB, Humphrey AL (1990). Spatial and temporal response properties of lagged and nonlagged cells in cat lateral geniculate nucleus. *Journal of neurophysiology* 64: 206-224. doi:10.1152/jn.1990.64.1.206 — **abstract**
- Feidler J, Saul A, Murthy A, Humphrey A (1997). Hebbian learning and the development of direction selectivity: the role of geniculate response timings. *Network: Computation in Neural Systems* 8: 195-214. doi:10.1088/0954-898x/8/2/006 — **listing only**
- Buchs NJ, Senn W (2002). Spike-based synaptic plasticity and the emergence of direction selective simple cells: simulation results. *Journal of computational neuroscience* 13: 167-186. doi:10.1023/a:1020210230751 — **abstract**
- Wenisch OG, Noll J, Hemmen JL (2005). Spontaneously emerging direction selectivity maps in visual cortex through STDP. *Biological cybernetics* 93: 239-247. doi:10.1007/s00422-005-0006-z — **abstract**
- Braddick O, Birtles D, Wattam-Bell J, Atkinson J (2005). Motion- and orientation-specific cortical responses in infancy. *Vision research* 45: 3169-3179. doi:10.1016/j.visres.2005.07.021 — **abstract**
- Wattam-Bell J (1991). Development of motion-specific cortical responses in infancy. *Vision research* 31: 287-297. doi:10.1016/0042-6989(91)90119-p — **abstract**
- Wattam-Bell J (1996). Visual motion processing in one-month-old infants: preferential looking experiments. *Vision research* 36: 1671-1677. doi:10.1016/0042-6989(95)00236-7 — **abstract**
- Wattam-Bell J (1992). The development of maximum displacement limits for discrimination of motion direction in infancy. *Vision research* 32: 621-630. doi:10.1016/0042-6989(92)90178-l — **abstract**
- Wattam-Bell J, Birtles D, Nyström P, von Hofsten C, Rosander K, Anker S, et al (2010). Reorganization of global form and motion processing during human visual development. *Current biology* 20: 411-415. doi:10.1016/j.cub.2009.12.020 — **abstract**
- Rasengane TA, Allen D, Manny RE (1997). Development of temporal contrast sensitivity in human infants. *Vision research* 37: 1747-1754. doi:10.1016/s0042-6989(96)00300-8 — **abstract**
- Dobkins KR, Anderson CM, Lia B (1999). Infant temporal contrast sensitivity functions (tCSFs) mature earlier for luminance than for chromatic stimuli: evidence for precocious magnocellular development?. *Vision research* 39: 3223-3239. doi:10.1016/s0042-6989(99)00020-6 — **abstract**
- Kiorpes L (2015). Visual development in primates: Neural mechanisms and critical periods. *Developmental neurobiology* 75: 1080-1090. doi:10.1002/dneu.22276 — **abstract**

**4. Temporal continuity**

- Li N, DiCarlo JJ (2008). Unsupervised natural experience rapidly alters invariant object representation in visual cortex. *Science (New York, N.Y.)* 321: 1502-1507. doi:10.1126/science.1160028 — **full text**
- Li N, DiCarlo JJ (2010). Unsupervised natural visual experience rapidly reshapes size-invariant object representation in inferior temporal cortex. *Neuron* 67: 1062-1075. doi:10.1016/j.neuron.2010.08.029 — **abstract**
- Li N, Dicarlo JJ (2012). Neuronal learning of invariant object representation in the ventral visual stream is not dependent on reward. *The Journal of neuroscience* 32: 6611-6620. doi:10.1523/jneurosci.3786-11.2012 — **abstract**
- Cox DD, Meier P, Oertelt N, DiCarlo JJ (2005). 'Breaking' position-invariant object recognition. *Nature neuroscience* 8: 1145-1147. doi:10.1038/nn1519 — **abstract**
- Wallis G, Bülthoff HH (2001). Effects of temporal association on recognition memory. *Proceedings of the National Academy of Sciences of the United States of America* 98: 4800-4804. doi:10.1073/pnas.071028598 — **abstract**
- Jia X, Hong H, DiCarlo JJ (2021). Unsupervised changes in core object recognition behavior are predicted by neural plasticity in inferior temporal cortex. *eLife* 10: e60830. doi:10.7554/elife.60830 — **abstract**
- Miyashita Y (1988). Neuronal correlate of visual associative long-term memory in the primate temporal cortex. *Nature* 335: 817-820. doi:10.1038/335817a0 — **abstract**
- Meyer T, Olson CR (2011). Statistical learning of visual transitions in monkey inferotemporal cortex. *Proceedings of the National Academy of Sciences of the United States of America* 108: 19401-19406. doi:10.1073/pnas.1112895108 — **abstract**
- Wood JN (2013). Newborn chickens generate invariant object representations at the onset of visual object experience. *Proceedings of the National Academy of Sciences of the United States of America* 110: 14000-14005. doi:10.1073/pnas.1308246110 — **abstract**
- Wood JN, Wood SM (2016). The development of newborn object recognition in fast and slow visual worlds. *Proceedings. Biological sciences* 283: 20160166. doi:10.1098/rspb.2016.0166 — **full text**
- Wood JN (2016). A smoothness constraint on the development of object recognition. *Cognition* 153: 140-145. doi:10.1016/j.cognition.2016.04.013 — **abstract**
- Wood JN, Wood SMW (2018). The Development of Invariant Object Recognition Requires Visual Experience With Temporally Smooth Objects. *Cognitive science* 42: 1391-1406. doi:10.1111/cogs.12595 — **abstract**
- Wood JN, Prasad A, Goldman JG, Wood SM (2016). Enhanced learning of natural visual sequences in newborn chicks. *Animal cognition* 19: 835-845. doi:10.1007/s10071-016-0982-5 — **abstract**
- Matteucci G, Zoccolan D (2020). Unsupervised experience with temporal continuity of the visual environment is causally involved in the development of V1 complex cells. *Science advances* 6: eaba3742. doi:10.1126/sciadv.aba3742 — **full text**
- Földiák P (1991). Learning Invariance from Transformation Sequences. *Neural computation* 3: 194-200. doi:10.1162/neco.1991.3.2.194 — **abstract**
- Wallis G, Rolls ET (1997). Invariant face and object recognition in the visual system. *Progress in neurobiology* 51: 167-194. doi:10.1016/s0301-0082(96)00054-8 — **abstract**
- Rolls ET (2012). Invariant Visual Object and Face Recognition: Neural and Computational Bases, and a Model, VisNet. *Frontiers in computational neuroscience* 6: 35. doi:10.3389/fncom.2012.00035 — **full text (part)**
- Wiskott L, Sejnowski TJ (2002). Slow feature analysis: unsupervised learning of invariances. *Neural computation* 14: 715-770. doi:10.1162/089976602317318938 — **abstract**
- Berkes P, Wiskott L (2005). Slow feature analysis yields a rich repertoire of complex cell properties. *Journal of vision* 5: 579-602. doi:10.1167/5.6.9 — **abstract**
- Sprekeler H, Michaelis C, Wiskott L (2007). Slowness: an objective for spike-timing-dependent plasticity?. *PLoS computational biology* 3: e112. doi:10.1371/journal.pcbi.0030112 — **abstract**
- Hurri J, Hyvärinen A (2003). Simple-cell-like receptive fields maximize temporal coherence in natural video. *Neural computation* 15: 663-691. doi:10.1162/089976603321192121 — **abstract**
- Einhäuser W, Hipp J, Eggert J, Körner E, König P (2005). Learning viewpoint invariant object representations using a temporal coherence principle. *Biological cybernetics* 93: 79-90. doi:10.1007/s00422-005-0585-8 — **abstract**
- Wyss R, König P, Verschure PF (2006). A model of the ventral visual system based on temporal stability and local memory. *PLoS biology* 4: e120. doi:10.1371/journal.pbio.0040120 — **abstract**
- Halvagal MS, Zenke F (2023). The combination of Hebbian and predictive plasticity learns invariant object representations in deep sensory networks. *Nature neuroscience* 26: 1906-1915. doi:10.1038/s41593-023-01460-y — **full text**
- Rao RP, Ballard DH (1999). Predictive coding in the visual cortex: a functional interpretation of some extra-classical receptive-field effects. *Nature neuroscience* 2: 79-87. doi:10.1038/4580 — **abstract**
- Brucklacher M, Bohté SM, Mejias JF, Pennartz CMA (2023). Local minimization of prediction errors drives learning of invariant object representations in a generative network model of visual perception. *Frontiers in computational neuroscience* 17: 1207361. doi:10.3389/fncom.2023.1207361 — **abstract**
- Stringer SM, Perry G, Rolls ET, Proske JH (2006). Learning invariant object recognition in the visual system with continuous transformations. *Biological cybernetics* 94: 128-142. doi:10.1007/s00422-005-0030-z — **abstract**
- Wang G, Obama S, Yamashita W, Sugihara T, Tanaka K (2005). Prior experience of rotation is not required for recognizing objects seen from different angles. *Nature neuroscience* 8: 1768-1775. doi:10.1038/nn1600 — **abstract**
- Okamura JY, Yamaguchi R, Honda K, Wang G, Tanaka K (2014). Neural substrates of view-invariant object recognition developed without experiencing rotations of the objects. *The Journal of neuroscience* 34: 15047-15059. doi:10.1523/jneurosci.1898-14.2014 — **abstract**
- Lies JP, Häfner RM, Bethge M (2014). Slowness and sparseness have diverging effects on complex cell learning. *PLoS computational biology* 10: e1003468. doi:10.1371/journal.pcbi.1003468 — **abstract**
- Van Meel C, Op de Beeck HP (2018). Temporal Contiguity Training Influences Behavioral and Neural Measures of Viewpoint Tolerance. *Frontiers in human neuroscience* 12: 13. doi:10.3389/fnhum.2018.00013 — **abstract**
- Zhuang C, Yan S, Nayebi A, Schrimpf M, Frank MC, DiCarlo JJ, Yamins DLK (2021). Unsupervised neural network models of the ventral visual stream. *Proceedings of the National Academy of Sciences of the United States of America* 118: e2014196118. doi:10.1073/pnas.2014196118 — **abstract**
- Orhan A, Lake B (2024). Learning high-level visual representations from a child’s perspective without strong inductive biases. *Nature Machine Intelligence* 6: 271-283. doi:10.1038/s42256-024-00802-0; arXiv:2305.15372 — **abstract**
- Sheybani S, Hansaria H, Wood JN, Smith LB, Tiganj Z (2023). Curriculum Learning with Infant Egocentric Videos. *Advances in neural information processing systems* 36: 54199-54212. doi:10.52202/075280-2360 — **abstract**
- Lipshutz D, Windolf C, Golkar S, Chklovskii DB (2020). A biologically plausible neural network for slow feature analysis. arXiv:2010.12644 (NeurIPS 2020) — **abstract**
- Illing B, Ventura J, Bellec G, Gerstner W (2021). Local plasticity rules can learn deep representations using self-supervised contrastive predictions. arXiv:2010.08262 (NeurIPS 2021) — **abstract**
- Orhan AE, Gupta VV, Lake BM (2020). Self-supervised learning through the eyes of a child. arXiv:2007.16189 (NeurIPS 2020) — **abstract**
- Aubret A, Ernst M, Teulière C, Triesch J (2022). Time to augment self-supervised visual representation learning. arXiv:2207.13492 — **abstract**
- Lee D, Gujarathi P, Wood JN (2021). Controlled-rearing studies of newborn chicks and deep neural networks. arXiv:2112.06106 — **abstract**
- Pandey L, Lee D, Wood SMW, Wood JN (2024). Parallel development of object recognition in newborn chicks and deep neural networks. *PLoS Computational Biology* 20(12): e1012600. doi:10.1371/journal.pcbi.1012600 — **full text**
- Pak D, Lee D, Wood SMW, Wood JN (2023). A newborn embodied Turing test for view-invariant object recognition. arXiv:2306.05582 — **abstract**

**5. Development order**

- Brown AM, Yamamoto M (1986). Visual acuity in newborn and preterm infants measured with grating acuity cards. *American journal of ophthalmology* 102: 245-253. doi:10.1016/0002-9394(86)90153-4 — **abstract**
- Banks MS, Salapatek P (1978). Acuity and contrast sensitivity in 1-, 2-, and 3-month-old human infants. *Investigative ophthalmology & visual science* 17: 361-365. PMID 640783 — **abstract**
- Norcia AM, Tyler CW (1985). Spatial frequency sweep VEP: visual acuity during the first year of life. *Vision research* 25: 1399-1408. doi:10.1016/0042-6989(85)90217-2 — **abstract**
- Norcia AM, Tyler CW, Hamer RD (1990). Development of contrast sensitivity in the human infant. *Vision research* 30: 1475-1486. doi:10.1016/0042-6989(90)90028-j — **abstract**
- Dobson V, Teller DY (1978). Visual acuity in human infants: a review and comparison of behavioral and electrophysiological studies. *Vision research* 18: 1469-1483. doi:10.1016/0042-6989(78)90001-9 — **listing only**
- Yuodelis C, Hendrickson A (1986). A qualitative and quantitative analysis of the human fovea during development. *Vision research* 26: 847-855. doi:10.1016/0042-6989(86)90143-4 — **abstract**
- Banks MS, Bennett PJ (1988). Optical and photoreceptor immaturities limit the spatial and chromatic vision of human neonates. *Journal of the Optical Society of America. A, Optics and image science* 5: 2059-2079. doi:10.1364/josaa.5.002059 — **abstract**
- Maurer D, Lewis TL, Brent HP, Levin AV (1999). Rapid improvement in the acuity of infants after visual input. *Science (New York, N.Y.)* 286: 108-110. doi:10.1126/science.286.5437.108 — **abstract**
- Turkewitz G, Kenny PA (1982). Limitations on input as a basis for neural organization and perceptual development: a preliminary theoretical statement. *Developmental psychobiology* 15: 357-368. doi:10.1002/dev.420150408 — **abstract**
- Vogelsang L, Gilad-Gutnick S, Ehrenberg E, Yonas A, Diamond S, Held R, Sinha P (2018). Potential downside of high initial visual acuity. *Proceedings of the National Academy of Sciences of the United States of America* 115: 11333-11338. doi:10.1073/pnas.1800901115 — **full text**
- Jinsi O, Henderson MM, Tarr MJ (2023). Early experience with low-pass filtered images facilitates visual category learning in a neural network model. *PloS one* 18: e0280145. doi:10.1371/journal.pone.0280145 — **abstract**
- Vogelsang M, Vogelsang L, Gupta P, Gandhi TK, Shah P, Swami P, et al (2024). Impact of early visual experience on later usage of color cues. *Science (New York, N.Y.)* 384: 907-912. doi:10.1126/science.adk9587 — **abstract**
- Adams RJ, Courage ML, Mercer ME (1994). Systematic measurement of human neonatal color vision. *Vision research* 34: 1691-1701. doi:10.1016/0042-6989(94)90127-9 — **abstract**
- Brown AM (1990). Development of visual sensitivity to light and color vision in human infants: a critical review. *Vision research* 30: 1159-1188. doi:10.1016/0042-6989(90)90173-i — **abstract**
- Teller DY (1998). Spatial and temporal aspects of infant color vision. *Vision research* 38: 3275-3282. doi:10.1016/s0042-6989(97)00468-9 — **abstract**
- Skelton AE, Maule J, Franklin A (2022). Infant color perception: Insight into perceptual development. *Child development perspectives* 16: 90-95. doi:10.1111/cdep.12447 — **full text (part)**
- Dobkins KR, Anderson CM (2002). Color-based motion processing is stronger in infants than in adults. *Psychological science* 13: 76-80. doi:10.1111/1467-9280.00414 — **abstract**
- Bourne JA, Rosa MG (2006). Hierarchical development of the primate visual cortex, as revealed by neurofilament immunoreactivity: early maturation of the middle temporal area (MT). *Cerebral cortex (New York, N.Y.* 16: 405-414. doi:10.1093/cercor/bhi119 — **abstract**
- Hubel DH, Wiesel TN (1970). The period of susceptibility to the physiological effects of unilateral eye closure in kittens. *The Journal of physiology* 206: 419-436. doi:10.1113/jphysiol.1970.sp009022 — **abstract**
- Hensch TK (2005). Critical period plasticity in local cortical circuits. *Nature reviews. Neuroscience* 6: 877-888. doi:10.1038/nrn1787 — **abstract**
- Lewis TL, Maurer D (2005). Multiple sensitive periods in human visual development: evidence from visually deprived children. *Developmental psychobiology* 46: 163-183. doi:10.1002/dev.20055 — **abstract**
- Ellemberg D, Lewis TL, Maurer D, Brar S, Brent HP (2002). Better perception of global motion after monocular than after binocular deprivation. *Vision research* 42: 169-179. doi:10.1016/s0042-6989(01)00278-4 — **abstract**
- Hadad BS, Maurer D, Lewis TL (2012). Sparing of sensitivity to biological motion but not of global motion after early visual deprivation. *Developmental science* 15: 474-481. doi:10.1111/j.1467-7687.2012.01145.x — **abstract**
- Le Grand R, Mondloch CJ, Maurer D, Brent HP (2001). Neuroperception. Early visual experience and face processing. *Nature* 410: 890. doi:10.1038/35073749 — **listing only**

**6. Illusions**

- Anstis S, Verstraten FA, Mather G (1998). The motion aftereffect. *Trends in Cognitive Sciences* 2: 111-117. doi:10.1016/s1364-6613(98)01142-5 — **abstract**
- Mather G, Pavan A, Campana G, Casco C (2008). The motion aftereffect reloaded. *Trends in cognitive sciences* 12: 481-487. doi:10.1016/j.tics.2008.09.002 — **abstract**
- Barlow HB, Hill RM (1963). Evidence for a physiological explanation of the waterfall phenomenon and figural after-effects. *Nature* 200: 1345-1347. doi:10.1038/2001345a0 — **listing only**
- Petersen SE, Baker JF, Allman JM (1985). Direction-specific adaptation in area MT of the owl monkey. *Brain research* 346: 146-150. doi:10.1016/0006-8993(85)91105-9 — **abstract**
- Kohn A, Movshon JA (2003). Neuronal adaptation to visual motion in area MT of the macaque. *Neuron* 39: 681-691. doi:10.1016/s0896-6273(03)00438-0 — **abstract**
- Tootell RB, Reppas JB, Dale AM, Look RB, Sereno MI, Malach R, et al (1995). Visual motion aftereffect in human cortical area MT revealed by functional magnetic resonance imaging. *Nature* 375: 139-141. doi:10.1038/375139a0 — **abstract**
- Scott T, Powell D (1963). Measurement of a Visual Motion Aftereffect in the Rhesus Monkey. *Science* 140: 57-59. doi:10.1126/science.140.3562.57 — **abstract**
- Xiao Q, Güntürkün O (2008). Do pigeons perceive the motion aftereffect? A behavioral study. *Behavioural brain research* 187: 327-333. doi:10.1016/j.bbr.2007.09.026 — **abstract**
- Srinivasan MV, Dvorak DR (1979). The waterfall illusion in an insect visual system. *Vision research* 19: 1435-1437. doi:10.1016/0042-6989(79)90220-7 — **listing only**
- Pérez-Schuster V, Kulkarni A, Nouvian M, Romano SA, Lygdas K, Jouary A, et al (2016). Sustained Rhythmic Brain Activity Underlies Visual Motion Perception in Zebrafish. *Cell reports* 17: 3089. doi:10.1016/j.celrep.2016.12.007 — **listing only** (the record opened appears to be a correction notice to the 2016 article)
- Zaidi Q, Ennis R, Cao D, Lee B (2012). Neural locus of color afterimages. *Current biology* 22: 220-224. doi:10.1016/j.cub.2011.12.021 — **abstract**
- Adelson EH, Bergen JR (1985). Spatiotemporal energy models for the perception of motion. *Journal of the Optical Society of America. A, Optics and image science* 2: 284-299. doi:10.1364/josaa.2.000284 — **abstract**
- Newsome WT, Mikami A, Wurtz RH (1986). Motion selectivity in macaque visual cortex. III. Psychophysics and physiology of apparent motion. *Journal of neurophysiology* 55: 1340-1351. doi:10.1152/jn.1986.55.6.1340 — **abstract**
- Valenza E, Leo I, Gava L, Simion F (2006). Perceptual completion in newborn human infants. *Child development* 77: 1810-1821. doi:10.1111/j.1467-8624.2006.00975.x — **abstract**
- Tuthill JC, Chiappe ME, Reiser MB (2011). Neural correlates of illusory motion perception in Drosophila. *Proceedings of the National Academy of Sciences of the United States of America* 108: 9685-9690. doi:10.1073/pnas.1100062108 — **abstract**
- Orger MB, Smear MC, Anstis SM, Baier H (2000). Perception of Fourier and non-Fourier motion by larval zebrafish. *Nature neuroscience* 3: 1128-1133. doi:10.1038/80649 — **abstract**
- Nijhawan R (1994). Motion extrapolation in catching. *Nature* 370: 256-257. doi:10.1038/370256b0 — **listing only**
- Hogendoorn H (2020). Motion Extrapolation in Visual Processing: Lessons from 25 Years of Flash-Lag Debate. *The Journal of neuroscience* 40: 5698-5705. doi:10.1523/jneurosci.0275-20.2020 — **abstract**
- Krekelberg B, Lappe M (2001). Neuronal latencies and the position of moving objects. *Trends in neurosciences* 24: 335-339. doi:10.1016/s0166-2236(00)01795-1 — **abstract**
- Eagleman DM, Sejnowski TJ (2000). Motion integration and postdiction in visual awareness. *Science (New York, N.Y.)* 287: 2036-2038. doi:10.1126/science.287.5460.2036 — **abstract**
- Berry MJ, Brivanlou IH, Jordan TA, Meister M (1999). Anticipation of moving stimuli by the retina. *Nature* 398: 334-338. doi:10.1038/18678 — **abstract**
- Subramaniyan M, Ecker AS, Berens P, Tolias AS (2013). Macaque monkeys perceive the flash lag illusion. *PloS one* 8: e58788. doi:10.1371/journal.pone.0058788 — **abstract**
- Subramaniyan M, Ecker AS, Patel SS, Cotton RJ, Bethge M, Pitkow X, et al (2018). Faster processing of moving compared with flashed bars in awake macaque V1 provides a neural correlate of the flash lag illusion. *Journal of neurophysiology* 120: 2430-2452. doi:10.1152/jn.00792.2017 — **abstract**
- Sundberg KA, Fallah M, Reynolds JH (2006). A motion-dependent distortion of retinotopy in area V4. *Neuron* 49: 447-457. doi:10.1016/j.neuron.2005.12.023 — **abstract**
- Watanabe E, Kitaoka A, Sakamoto K, Yasugi M, Tanaka K (2018). Illusory Motion Reproduced by Deep Neural Networks Trained for Prediction. *Frontiers in psychology* 9: 345. doi:10.3389/fpsyg.2018.00345 — **abstract**
- Gori S, Agrillo C, Dadda M, Bisazza A (2014). Do fish perceive illusory motion?. *Scientific reports* 4: 6443. doi:10.1038/srep06443 — **abstract**
- Agrillo C, Gori S, Beran MJ (2015). Do rhesus monkeys (Macaca mulatta) perceive illusory motion?. *Animal cognition* 18: 895-910. doi:10.1007/s10071-015-0860-6 — **abstract**
- Kanazawa S, Kitaoka A, Yamaguchi MK (2013). Infants see illusory motion in static figures. *Perception* 42: 828-834. doi:10.1068/p7460 — **abstract**
- Clarke F, Belcher S (1962). On the localization of troxler's effect in the visual pathway. *Vision Research* 2: 53-68. doi:10.1016/0042-6989(62)90063-9 — **listing only**

**7. Material**

- Sullivan J, Mei M, Perfors A, Wojcik E, Frank MC (2021). SAYCam: A Large, Longitudinal Audiovisual Dataset Recorded From the Infant's Perspective. *Open mind* 5: 20-29. doi:10.1162/opmi_a_00039 — **full text**
- Long B, Sparks RZ, Xiang V, Stojanov S, Yin Z, Keene GE, Tan AWM, Feng SY, Zhuang C, Marchman VA, et al (2024). The BabyView dataset: high-resolution egocentric videos of infants' and young children's everyday experiences. arXiv:2406.10447 (v2, 2025; Cognitive Computational Neuroscience 2025, doi:10.32470/vbbjtb0) — **abstract**; project pages babyview-project.github.io/dataset and /access read in full
- Greene MR, Balas BJ, Lescroart MD, MacNeilage PR, Hart JA, Binaee K, et al (2024). The visual experience dataset: Over 200 recorded hours of integrated eye movement, odometry, and egocentric video. *Journal of vision* 24: 6. doi:10.1167/jov.24.11.6 — **full text (part)**
- Grauman K, Westbury A, Byrne E, et al (2022). Ego4D: around the world in 3,000 hours of egocentric video. arXiv:2110.07058 (CVPR 2022) — **abstract**; access page ego4d-data.org/docs/start-here read
- Damen D, Doughty H, Farinella GM, et al (2022). Rescaling egocentric vision: collection, pipeline and challenges for EPIC-KITCHENS-100. *International Journal of Computer Vision* 130: 33-55. doi:10.1007/s11263-021-01531-2; arXiv:2006.13256 — **abstract**; project page epic-kitchens.github.io read
- Venkataramanan S, Rizve MN, Carreira J, Asano YM, Avrithis Y (2024). Is ImageNet worth 1 video? Learning strong image encoders from 1 long unlabelled video. arXiv:2310.08584 (ICLR 2024) — **abstract**; dataset card read
- Wang X, Ma T, Ainooson J, Cha S, Wang X, Molla A, Kunda M (2018). The Toybox dataset of egocentric visual object transformations. arXiv:1806.06034 — **abstract**; project page aivaslab.github.io/toybox read
- Lomonaco V, Maltoni D (2017). CORe50: a new dataset and benchmark for continuous object recognition. arXiv:1705.03550 — **abstract**; project page vlomonaco.github.io/core50 read
- Thomee B, Shamma DA, Friedland G, Elizalde B, Ni K, Poland D, Borth D, Li L-J (2016). YFCC100M: the new data in multimedia research. *Communications of the ACM* 59(2): 64-73. doi:10.1145/2812802; arXiv:1503.01817 — **abstract**
- Chen H, Xie W, Vedaldi A, Zisserman A (2020). VGGSound: a large-scale audio-visual dataset. ICASSP 2020. doi:10.1109/icassp40776.2020.9053174; arXiv:2004.14368 — **abstract**; project page read
- Gemmeke J, Ellis D, Freedman D, Jansen A, Lawrence W, Moore R, et al (2017). Audio Set: An ontology and human-labeled dataset for audio events. *2017 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*: 776-780. doi:10.1109/icassp.2017.7952261 — **listing only**
- Wikimedia Commons, "Commons:Licensing", commons.wikimedia.org/wiki/Commons:Licensing — page read

**Candidate mechanisms (not cited above)**

- Albert MV, Schnabel A, Field DJ (2008). Innate visual learning through spontaneous activity patterns. *PLoS computational biology* 4: e1000137. doi:10.1371/journal.pcbi.1000137 — **abstract**
