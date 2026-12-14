# A head born from an animal's wiring; two simulators (opened 2026-12-12 21:02)

Kris, 2026-12-12: for stage 1, start from the mapped brain of *C. elegans*, apply the same local rules, and set
its performance against our own baseline; use MuJoCo and Isaac Sim together (simulator to simulator, as a
validation before a real robot); the zebrafish the same way if its map can be had, else only the worm's
contrast is reported. He also pointed to Shiu et al. 2024 for ideas.

## 1. What Shiu et al. 2024 did (read 2026-12-12 from the open full text; PMC11446845)

Shiu et al., *A Drosophila computational brain model reveals sensorimotor processing*, Nature 634:210-219
(2024). The whole adult fly brain as wired (127,400 neurons, FlyWire), each a leaky integrate-and-fire cell;
a synapse's sign from the predicted transmitter of the cell that makes it, its strength the number of synapses
times **one free number**; nothing is trained, there is no body, and behaviour is read from motor neurons
(sugar-sensing cells activated, the proboscis motor neuron read). Its control is the **same wiring shuffled**:
the true wiring activates the motor neuron in every run, the shuffled one in 1 of 100. Activating 106 cell
types in real flies agreed with the model's prediction in over 90 %. Stated limits: resting firing is zero,
no neuromodulation; absolute rates are not to be trusted. (Not confirmed by me from the text: the value of the
free number; gap junctions left out; the code's licence.)
*What we take from it:* (a) wiring from the map, sign from the transmitter, strength from synapse counts, as
few free numbers as can be; (b) the shuffled wiring as the control that says the wiring matters; (c) what they
do not have and we do: a body in a room, and learning by local rules on top of the wiring.

## 2. The plan (nothing run yet; each step gets its statements before its lives)

1. *The worm's wiring as the born structure of the stage-1 head.* Open data only (which files: the survey of
   2026-12-12, to be added here). The head's senses go onto the worm's sensory neurons and its eye and neck
   motors are driven from the worm's head and neck motor neurons; which onto which is the one thing given, and
   it is said in full. Synapses between its neurons start at the map's counts and signs and are plastic by the
   rules the head already has. Same rooms, same hour, same exam.
2. *Three heads beside each other, the same seeds:* our baseline (244 units, hand-laid); the worm's wiring;
   the worm's wiring shuffled (same cells, same number of synapses). And with learning off, to tell what the
   wiring gives from what the rules give.
3. *Simulator to simulator.* Stage 1 has lived in Isaac Sim as another renderer (lives raised there: 0.37,
   0.40, 0.47 in the dark). New: an adult raised in one simulator examined in the other with learning off, both
   ways; then the neck and eye as bodies simulated by each engine (until now the plants are our own in both),
   which is the larger piece of work. One Isaac instance at a time, the GPU's temperature watched.
4. *The zebrafish:* only if a neuron-by-neuron map is openly available (the survey says); otherwise skipped
   and said so.

## 3. What can be had openly (survey of 2026-12-12, an agent with generic queries; unverified items said so)

- **The worm: yes.** `cect` (OpenWorm's ConnectomeToolbox, MIT, on PyPI, no registration) carries Cook et al.
  2019 (both sexes, with the muscles), Witvliet et al. 2021 (eight brains from birth to adult; the brain only:
  161 neurons at birth, 180 adult), White 1986, Varshney 2011, the transmitter atlas (Wang et al. 2024, CC BY)
  and the measured signal propagation (Randi et al. 2023). A synapse's *sign* exists only as a prediction
  (transmitter and receptors: Fenyves et al. 2020, CC BY, 73 % of synapses predicted) or as measured propagation
  (Randi). No whole-animal wiring at birth was found. The data files' own licences are mostly unstated.
- **The zebrafish larva: no.** The first whole-brain neuron-by-neuron draft (about 140,000 neurons) is behind a
  sign-up form, may not be passed on, and is embargoed until 1 December 2027; another whole brain is open only
  to look at (no graph to download); what is open are a few regional circuits (some 3,000 brainstem neurons)
  and region-to-region atlases. By our rule (no sign-up, no gated data) **the zebrafish is skipped**, as Kris
  said, and the paper says why.
- **Has anyone taught a connectome by local rules on a control task?** The survey found none: every study with
  learning on top of a mapped wiring used backpropagation, reinforcement learning or evolutionary search. On
  whether the wiring itself helps the evidence is mixed: a whole-fly-brain policy on a simulated fly did better
  with the true graph than with a degree-preserving rewiring or a random graph (Jin et al. 2026, a preprint);
  a worm model's locomotion degraded when synapses were shuffled (Zhao et al. 2024); another preprint argues a
  random recurrent network would do as well. *The controls to copy:* the same graph rewired keeping every
  cell's number of connections, and a random graph of the same size.
- **Simulator to simulator** (for section 2, step 3): the usual measures are success and tracking error in the
  second simulator with learning off (He et al. 2025: 100 % kept in one simulator, 94 and 83 % in another);
  what differs between engines: contact and friction, reflected inertia and damping, the actuator's model,
  substeps, joint order (Isaac Lab's own guide; Erez, Tassa & Todorov 2015).

## 4. The worm's wiring in hand (2026-12-12 21:15)

`experiments/connectome_extract_worm.py` (the toolbox in its own environment, out/venvs/cect, so nothing the
lives import is touched) writes the adult hermaphrodite of Cook et al. 2019 as plain arrays
(out/data/connectome/celegans_cook2019_herm.npz and .json; not in git). Read from it:
- 473 cells: 302 neurons (280 outside the pharynx: **83 sensory, 81 interneurons, 116 motor**), muscles and
  others. Among the 280: **3,565 chemical connections** (20,267 by the map's weight) and **1,059 pairs joined by
  gap junctions**.
- **The head's muscles come in four quadrants** (dorsal left, dorsal right, ventral left, ventral right), and
  the neurons that drive them keep to their quadrants: SMB (58, 58, 53 on one quadrant each), SMD, RMD, RME,
  URA, RIV, SIA, SIB, and the IL1 sensory neurons, which reach the muscles directly. Four quadrants are two
  axes: dorsal against ventral, left against right. *That is a neck*: tilt and pan.
- The worm has neither eyes nor ears. Its nose carries sensory neurons in the same four- and six-fold
  arrangement round the head (IL1, IL2, OLQ, CEP, URY and others), and paired left and right ones (the
  amphids).
*The one thing to give, and to decide with care before anything runs:* which of our senses go onto which
sensory neurons. A first proposal, not yet settled: what the camera sees to change in each sector round the
gaze (up-left, up-right, left, right, down-left, down-right) onto the nose neurons of that sector; what the
ears give, left against right, onto the left and right amphid pairs; the pan motor from the right quadrants
against the left, the tilt from the dorsal against the ventral; the eye's motors the same way from a second
copy of the read-out, or the eye left as it is (to be decided). Signs from the transmitter prediction,
strengths from the map's counts times one number. This goes to the neuroscience guide of the team before the
lives.

## 5. The sign of each synapse (2026-12-12 21:44)

`experiments/connectome_sign_worm.py` joins Fenyves et al. 2020's per-connection prediction for Cook's wiring
(their S5 Data, CC BY; the file is kept apart in out/data/untrusted/ and only read) to the extracted arrays
(out/data/connectome/celegans_cook2019_herm_sign.npz). The rule, given and said: where the receptors of the
receiving cell give one sign, that sign; where they give none or both, the sign usual for the sending cell's
transmitter (acetylcholine and glutamate excite, GABA inhibits: their transmitter-only rule); a sending cell
with none of the three listed excites, and is counted. First count, among the 280 neurons: 3,065 exciting
and 500 inhibiting connections. *Mended 22:17:* the two sources spell the cord's motor neurons differently
(DA01, DA1); with one spelling 3,237 of the table's 3,242 rows meet the wiring, and the count is **3,016
exciting and 549 inhibiting**; the 28 neurons left with none of the three transmitters are the dopamine cells
(CEP, ADE, PDE) and a few others (ASI, AWA, RIP, RIC, RMG, RID, AVH, AVK, BDU, PVT, PVW).

## 6. The worm-wired head: the design proposed (2026-12-12 22:17; nothing built, nothing run)

*What takes whose place.* In the stage-1 head the eye's command comes from a map (160 sites, each with a
learned command) that sight and sound excite. In the worm-wired head the worm's 280 neurons stand where the map
and its direction cells stand: senses in, the eye's command out. Everything else stays as it is and is shared
by the heads compared (the camera and the ears, the eye in its orbit, the neck that follows the eye, the
reflex, the model of the eye's own movement), so that the contrast is the wiring and nothing else.
*Cells.* Rate cells with a time constant, as the head's own cells; a chemical connection's strength is the
map's count times one number, its sign from section 5; a gap junction pulls two cells' activities together by
its count times a second number. Two numbers, set once from the born network's own activity (it must neither
die out nor saturate), not from any score.
*Senses in (given).* What the camera sees to change, gathered into the six sectors round the gaze (dorsal
left, dorsal right, left, right, ventral left, ventral right), drives the nose's neurons of each sector (the
six-fold IL1 and IL2, the four-fold OLQ, CEP and URY take the nearest sectors). What the ears give drives the
left or the right amphid neurons that the worm follows toward a source (ASE, AWC, AWA), by which ear is
louder. *Why these:* they are the worm's only senses laid out by direction round the head, and the paired
ones it steers by. *What is lost and said:* six sectors against 160 sites; the worm has nothing like an ear's
map.
*Command out (given).* The neurons that reach the head's muscles drive the eye's command by quadrant: right
quadrants against left for the turn, dorsal against ventral for the tilt, each synapse onto a muscle of a
quadrant counted with its sign.
*What learns, by which rule.* The map's rule (a site learns the command that moves the view by the site's own
offset) needs sites with places; a network has none. The nearest rule the head already uses is the reflex's:
what the movement left undone teaches the synapses that were active. So: (a) the synapses onto the read-out
are taught by what is left between the gaze and the thing looked for after each eye movement, each by its own
cell's activity before the movement; (b) in a second version the synapses between neurons change too, by
activity on both sides weighed by the same outcome. **This is not literally "the same rule" as the map's, and
the paper must say so**; it is the same family (local; the outcome of the head's own movement teaches).
*Heads beside each other, the same seeds and rooms:* our baseline; the worm's wiring; the wiring rewired
keeping every cell's number of connections; a random graph of the same size; each with learning on and off.
*What I expect before building (to be made exact as statements before the lives):* the worm's wiring is worse
than the baseline at orienting, by a wide margin: it was never laid out to point at a place, and six sectors
are few. Whether it beats its own rewired and random versions is the open question, and the one worth the
work.
*Open for the neuroscience guide of the team:* the choice of sensory neurons; whether the eye's command or
the neck's should be read from the head's motor neurons.

## 7. The worm-wired head built; what the wiring gives at birth (2026-12-12 23:19; no life read yet)

*Built:* `organic/worm_net.py` (`WormNet`: the 280 cells, the three wirings, senses in, read-out, the lesson),
three hooks (organic/orient.py `act`: the network's command where the map's would be, and at a saccade's
launch; organic/gaze_head.py: the ears' signal passed to it), `NET=worm|rewired|random` in
experiments/orient_gaze.py. Off unless asked for; both default paths the same to the last digit. As built:
24 nose cells take sight, 6 amphid cells take the ears, **82 cells reach the head's muscles** and make the
read-out; 3,528 chemical connections and 1,053 gap-junction pairs among the 280.
*Read before any life, from the wiring alone* (one sector driven, the network settled, the command in degrees
of turn and tilt; a turn to the right and a tilt up are positive):

| driven | the worm's wiring | rewired (seed 0; 1) | random (seed 0; 1) |
|---|---|---|---|
| left | -10.1, -9.6 | -8.3, 2.9; -10.1, 4.7 | -11.8, -7.9; -6.9, -11.3 |
| right | 7.3, -1.9 | 10.0, 2.2; 6.1, 12.6 | -3.4, -3.2; 1.4, -9.7 |
| up-left | -3.0, 3.0 | -5.3, 7.1; -2.6, 6.8 | -7.9, -1.8; -3.2, -6.3 |
| up-right | -0.8, 1.7 | 10.2, 6.0; 2.7, 9.8 | -3.2, -0.5; -0.7, -5.0 |
| down-left | -12.6, -12.5 | -5.6, -8.3; -8.9, 5.1 | -10.7, -8.6; -1.1, -11.3 |
| down-right | 11.6, -7.7 | 5.8, -7.7; 3.2, 5.6 | -3.6, -15.0; 3.3, -12.5 |
| left ear louder | -2.6, 1.6 | -0.9, -1.5; -0.2, 0.2 | 0.2, -5.3; -1.4, -13.0 |
| right ear louder | -3.2, 2.1 | 6.1, -1.1; -5.9, -1.3 | -1.8, -1.4; -1.0, -15.6 |

**The worm's wiring, as mapped, turns the head toward the side of the nose that is touched**: left and
down-left to the left and down, right and down-right to the right and down; weakly for the two dorsal
sectors. Part of this is direct (the IL1 nose cells reach the muscles of their own quadrant) and stays in the
rewired control, which also turns toward the side; the random graph does not (it turns left or down whatever is
driven). **Its ears give no direction**: the two amphid sides drive nearly the same small command (the worm
steers by these cells in time, sweeping its head, not by comparing sides). So at birth the worm-wired head
should look toward what it sees on four sectors of six, and be lost in the dark; whether the lesson gives the
ears a side is what the lives ask.

### The lives (stated 23:19, before any is read)

Twelve lives, the standard hour and exam, seeds 26, 27, 28 (never used): the worm's wiring, rewired, random
(`NET=`), and our baseline (`organic-net1-<wiring>-s<seed>`; out/tmp/net1.sh; logs
out/bench/orient_gaze_net1_*.log; kept).
1. *With the camera* (the exam with both senses), the worm's wiring is above its own control in three of three
   but under the baseline of the same seed in three of three.
2. *In the dark* the worm's wiring is at its control (under twice it) in at least two of three: its ears give
   no side at birth, and the lesson reaches only the read-out, where both ears' cells drive the same cells.
   The baseline is at its usual level (0.30 or more in at least two of three).
3. *The wiring against its controls, with the camera:* the worm's wiring is above the random graph in three of
   three; against the rewired graph I expect no clear difference (within 0.05 in at least two of three), since
   the direct path from nose to muscle is in both.
4. *The lesson works:* what is left after an eye movement (degrees, the last hundred lessons) is smaller at the
   end of the hour than in its first hundred, for the worm's wiring, in three of three.
5. Read: lessons and launches, the commands of the six sectors and the two ears after the hour, saccades a
   second.

*A limit of the measure for statement 4, found 23:36 before any life is read:* the network keeps only its
last 400 lessons' residues, so "the first hundred" of a life with more lessons are not there to read. It will
be read as the residue at the half hour (the report after the eyes' half) against the residue at the hour's
end, and the first against the last hundred of the kept 400; the record of the first hundred is added to the
code once the twelve lives have all started (a recording change only), for later lives.

## 8. The zebrafish larva again: what is open, checked source by source (2026-12-13 01:34; corrects section 3)

Kris (2026-12-12): "why can't you use it, this is open research", with a list of sources. Section 3 said "the
zebrafish larva: no" after a first survey; that was too quick. A second survey opened each source's own pages,
and I then opened the main one myself. **What is open today:**
- **The 2025 correlated light and electron microscopy volume ("Fish1", Petkova et al. 2025; a 7-day larva,
  whole brain and front of the cord): open tables, no registration, since 2026-12-02**
  (https://storage.googleapis.com/fish1-public/tables/agg241003/; I read its README and manifest): 29,474,316
  automatically found synapses, each with the two objects it joins, its place, the atlas region at each end
  (31 and 70 regions, among them pretectum, the tectum's two layers, cerebellum, the oculomotor nuclei, the
  vestibular nuclei, the Mauthner cell, the ear's and the lateral line's ganglia) and a call of exciting or
  inhibiting from its fine structure; 187,052 cell bodies with their regions. Its terms: free to publish, no
  co-authorship asked, cite the resource paper; no licence is named. *Its limit:* the tables are the automatic
  segmentation, not proofread; most synapses lie on fragments with no cell body.
- **The hindbrain's wiring diagram** (Vishwanathan et al. 2024): about 2,900 cells with the 540-cell recurrent
  centre and its oculomotor module (abducens, integrator and vestibular cells named), as MATLAB files in two
  public repositories **with no licence** (to ask the authors before passing anything on); signs assumed.
- **A motion-integrating circuit of the front hindbrain** (Boulanger-Weill et al. 2025): 1,246 cells with
  function and transmitter, CC BY 4.0 on Zenodo, code MIT. Openly licensed, but not the eye's circuit.
- **mapzebrain**: 4,426 traced neurons and 112 region masks in one space, downloadable with no account; a
  region-to-region projection matrix can be computed from them (projections, no synapses, no sign). No licence
  text found.
- **Zebromes**: a project page that points to the 2017 image volumes; no graph.
- **Fish Fire&Wire** (the whole-brain draft of about 140,000 neurons): not open. A sign-up form, each user
  apart, no passing on, and "papers or preprints using this data will not be submitted before December 1,
  2027"; the oculomotor circuits, the cerebellum's loops and the lateral line are listed there as already
  taken by its collaborations. **Kris's call**; nothing of it is used.
**What is being built first** (`experiments/connectome_fish1_regions.py`, `organic-fish1-regions`; the
toolbox's own environment; the tables fetched shard by shard into out/data/untrusted/fish1 and removed): from
Fish1's tables, two readings of which regions talk to which, exciting and inhibiting apart: (a) synapses
between two objects that each carry exactly one cell body, by the bodies' regions; (b) synapses sent by an
object with one cell body, by the body's region and the region where the synapse lies. In the first fifteen
shards (a) keeps 0.7 % of the synapses and (b) 1.6 %: the rest lie on fragments. *What it is for:* to set the
hunter's hand-laid diagram of parts (eyes to pretectum and tectum, ears to the tectum, tectum to the eye's and
the body's motors, cerebellum, the strike in the hindbrain) beside the larva's own region-to-region wiring,
and say where they agree and where ours has a path the larva lacks or lacks one it has. *Stated before the
matrix is read:* our diagram's main paths exist in the larva (pretectum and tectum send to the hindbrain's
reticulospinal regions and to the oculomotor nuclei; the ear's ganglion reaches the hindbrain and, through it,
the tectum's neighbour the torus semicircularis); what I expect to find missing in ours: the tectum's and
pretectum's returns from the cerebellum and the thalamus, and the inhibition between the two tecta.

### The lives so far: two seeds of three whole (01:35; the third is running; nothing concluded yet)

| gaze on the voice | worm's wiring | rewired | random | our baseline |
|---|---|---|---|---|
| at birth, both senses | 0.12, 0.08 | 0.12, 0.10 | 0.09, 0.10 | 0.11, 0.18 |
| after the hour, both senses | 0.22, 0.23 | 0.23, 0.19 | 0.16, 0.25 | 0.41, 0.42 |
| after the hour, camera dark | 0.28, 0.17 | 0.30, 0.19 | 0.17, 0.20 | 0.41, 0.41 |
| control (ears of another room) | 0.08, 0.06 | 0.09, 0.06 | 0.12, 0.07 | 0.07, 0.07 |

As it stands on two seeds: every wired network learns to orient, in the dark too (my statement 2, "at its
control in the dark", is failing: the worm's wiring is at two to three times its control); the read-out's
lesson gives the two ears opposite turns, which the wiring did not have at birth (left ear louder +10 and +2
degrees, right -10 and -14, where both gave -3 at birth). The worm's wiring is under the baseline in both
seeds (as stated) and **not apart from the rewired or the random graph** (the random graph is not below it, so
statement 3's "above the random graph" is failing too). What is left after a movement does not fall over the
hour as the measure can see it (11.5 then 14.6 degrees, 9.0 then 14.6). To be read whole with the third seed.

### The larva's region wiring, read (02:07; out/tmp/read_fish1.py; out/data/connectome/zebrafish_fish1_regions.*)

All 96 shards: 29,474,316 synapses; **213,078 (0.7 %) join two objects with one cell body each**, 471,649 (1.6 %)
are sent by such an object; 179,786 objects carry exactly one body. *What this table can and cannot say:* it is
the automatic segmentation, and a long axon is the first thing it breaks, so near connections are over-counted
and far ones under-counted; a path seen here exists, a path not seen is not thereby absent. The atlas does not
tell left from right. Counts below are synapses between bodied cells by the bodies' regions; in brackets the
share the volume's classifier calls inhibiting.
- **Pretectum** (our size and distance cells): to the oculomotor nucleus nIII 173 (0.47), **the largest input
  that nucleus has here**; to the tectum's cell layer 224 (0.74); to the thalamus 217 and from it 388; to the
  **inferior olive 95 (0.19, exciting)**, the largest input the olive has here; from the hypothalamus 93 + 28.
- **Tectum** (our map and memory): 27,388 of its 29,783 synapses stay in the tectum, three quarters called
  inhibiting; out of it: diencephalon 1,047, **torus semicircularis 690**, tegmentum 203, **rhombomere 2 148
  (0.14) and rhombomere 1 93**, caudal hindbrain 50; to the oculomotor nucleus 18.
- **Torus semicircularis** (where the ear's and the lateral line's signals arrive in the midbrain): **to the
  tectum 1,227 (0.72)**, the tectum's largest input from outside itself; from rhombomeres 1 and 4.
- **Cerebellum**: 7,601 within; **to the tectum's cell layer 144** and 8 % of the synapses its cells send lie
  there; from the tectum 133.
- **Vestibular nuclei**: to the oculomotor nucleus (the tangential nucleus sends 11 % of its synapses there),
  to the Mauthner cell (40 + 9, exciting).
- *Not readable:* the ear's ganglion (no bodied cell of it carries a synapse in the table), the retina, and
  anything between the two tecta.
*Against the statements.* Our main paths exist: the tectum does send to the hindbrain's front rhombomeres,
mostly exciting (**holds**, on small counts); the pretectum to the eye's motor nucleus (**holds**, strongly);
the tectum to the eye's motor nucleus only weakly here (18): our map's direct synapse onto the eye's motors
is a short cut of a path the larva runs through the tegmentum and hindbrain. The ear to the torus cannot be
read; the torus to the tectum is there, as our direction cells onto the map. *What ours lacks, as expected:*
the thalamus's input to the pretectum and the cerebellum's return to the tectum (**both seen**); between the
tecta: not readable. *Not expected, and worth the next organic checks* (literature first, each as an option):
1. **the pretectum drives the eye's motor nucleus**: in the larva the eyes converge on the prey at the start
   of a hunt; our hunter has distance cells that read the two eyes but its eyes do not converge;
2. **the pretectum excites the inferior olive**: what is seen ahead may be the cerebellum's teacher, where ours
   is taught by the eye's own slip;
3. **the cerebellum returns to the tectum**: our model of the eye's movement does not reach the map;
4. **the hypothalamus reaches the pretectum**: our hunger cell acts on the map's level; the larva's wiring
   offers a second place, the cells that read size and distance.

### The twelve lives read whole (03:02; no errors; out/tmp/read_net1.py)

| gaze on the voice (seeds 26, 27, 28) | worm's wiring | rewired | random | our baseline |
|---|---|---|---|---|
| at birth, both senses | 0.12, 0.08, 0.08 | 0.12, 0.10, 0.09 | 0.09, 0.10, 0.08 | 0.11, 0.18, 0.08 |
| after the hour, both senses | 0.22, 0.23, 0.20 | 0.23, 0.19, 0.16 | 0.16, 0.25, 0.16 | 0.41, 0.42, 0.41 |
| after the hour, camera dark | 0.28, 0.17, 0.16 | 0.30, 0.19, 0.19 | 0.17, 0.20, 0.15 | 0.41, 0.41, 0.42 |
| control (ears of another room) | 0.08, 0.06, 0.10 | 0.09, 0.06, 0.05 | 0.12, 0.07, 0.05 | 0.07, 0.07, 0.08 |

1. *With the camera, above its control and under the baseline*: **holds**, three of three each way.
2. *In the dark at its control*: **fails**: the worm's wiring is above twice its control in two lives of three
   (0.28 against 0.08, 0.17 against 0.06; the third 0.16 against 0.10). The lesson on the read-out gave the two
   ears opposite turns in two lives of three (left ear louder +10, right -10; +2, -14; the third +11, +1),
   where the wiring at birth gave both the same. The baseline is at its usual level (0.41 to 0.42).
3. *Above the random graph with the camera*: **fails** as stated (above in two of three, by 0.04 to 0.06; under
   in one). *Not apart from the rewired graph*: **holds** (within 0.05 in three of three).
4. *What is left after a movement falls over the hour*: **fails as the measure can see it** (8 to 10 degrees at
   the half hour, 15 to 16 at the hour, in every wiring). The two readings are not of the same thing (the first
   half hour has no hearing; saccades called by sound leave more undone), so this says little; the first
   hundred lessons were not kept (the limit said beforehand).
*What it says.* A network of the worm's 280 cells, wired as mapped, with our senses on its nose cells and the
eye's command read from the cells that reach its head muscles, **learns to turn the eye toward a voice by the
read-out's lesson alone, in the dark too, at about half the level of our hand-laid head** (means over the three
lives: 0.22 with both senses and 0.20 in the dark, against 0.41 and 0.41). **The wiring itself is not what
does it**: the same cells rewired, or a random graph of the same size, learn as much (0.20 and 0.22; 0.19 and
0.17). At birth no wiring orients (all at the controls' level), though the worm's turns the command toward
the side driven. *Its limits:* three lives; only the read-out learns (version a); the senses enter through six
sectors and two sides where our head has 160 sites and 32 direction cells, so "half the baseline" mixes wiring
and coarseness; the worm steers by sweeping its head and comparing in time, which this head does not do.
*Next:* (b) the synapses between the cells learn too (the same lesson weighing a Hebbian change), on the three
wirings; and a baseline given the same six sectors, so that coarseness and wiring are told apart.

### A fourth control: the cells with no connection between them (stated 03:02, before any life)

`NET=none`: the same 280 cells, senses and read-out, and no chemical or gap connection among them. Only the six
IL1 nose cells, which themselves reach the head's muscles, carry anything to the read-out; the ears' cells
reach nothing. Three lives, seeds 26 to 28 (the same childhoods), `organic-net1-none-s<seed>`.
*Stated:* (1) with both senses it scores as the wired networks do (0.16 to 0.25), within 0.05 of the worm's
wiring in at least two of three: sight's path to the eye is the direct one; (2) in the dark it is at its
control in three of three: what a network adds, whatever its wiring, is a way for the ears to the read-out.

### The control with no connections, read; and a slip of mine it showed (04:51)

| gaze on the voice (seeds 26, 27, 28) | no connections | worm's wiring |
|---|---|---|
| after the hour, both senses | 0.16, 0.11, 0.08 | 0.22, 0.23, 0.20 |
| after the hour, camera dark | 0.13, 0.09, 0.08 | 0.28, 0.17, 0.16 |
| control | 0.08, 0.08, 0.08 | 0.08, 0.06, 0.10 |

(1) *With both senses as the wired networks*: **fails** (0.06, 0.13 and 0.11 under the worm's wiring): the nose
cells' own path to the muscles is not enough; a network between senses and read-out, of any wiring, is what
the wired heads score with. (2) *In the dark at its control*: **holds**, three of three.
**The slip.** This control's ear cells ended the hour with a learned command, though they reach no muscle. In
the code the lesson changed the read-out's synapse from *every* active cell, not only from the 82 cells that
reach a head muscle in the map, which is what section 7 says ("the synapses onto the read-out"). So the twelve
lives read above had a read-out free to take from any of the 280 cells: nearer to a network with a full
learned read-out than to the worm's own way out to its muscles. Their numbers stand as what they are and are
now named so ("read-out from every cell"). **Mended**: `readout="reach"` (the default from now; `NET_READOUT=all`
is the first twelve lives' way): the lesson changes only synapses that are in the map.

### The baseline at the worm head's coarseness: it is already in the lives run (07:35; nothing new run)

Section 7's "next" asked for a baseline given the same six sectors, to tell coarseness from wiring. Two sets of
lives already answer it, and are set side by side here instead of running a third:
- *The sensed cells straight onto the read-out, the same lesson*: that is the control with no connections as
  it first ran (read-out from every cell: with no connection only the sensed cells are active, so only their
  synapses onto the command learn). Both senses 0.16, 0.11, 0.08; dark 0.13, 0.09, 0.08; controls 0.08.
- *Our hand-laid head at nearly that coarseness*: 4 x 2 sites and 4 direction cells (64 units; ten lives,
  docs/PAPER_DATA_V2.md): dark 0.07 to 0.13, at its control. Not the same inputs (eight sites and four
  direction cells against six sectors and two sides), and said so.
So **coarseness alone puts a head with no network between senses and command at its control**, by our lesson
or by the hand-laid map; what the wired heads scored with a free read-out (0.16 to 0.28 in the dark) came from
the network's mixing of the eight inputs, of whatever wiring. "Half the baseline" was a comparison across
coarseness; at equal coarseness the networks with a free read-out are *above* the heads without one. The
repeat with the read-out on the map's own synapses (below) says whether any of that survives when the
command can only leave by the worm's own way out.

### The four wirings again, the lesson only on the map's own synapses (stated 04:51, before any life)

Twelve lives, seeds 26 to 28: worm, rewired, random, none (`organic-net2-<wiring>-s<seed>`, started by
`organic-net2-go` as the machine has room; out/tmp/net2.sh; logs out/bench/orient_gaze_net2_*.log).
1. Every wiring scores lower than with the read-out from every cell; the worm's wiring is still above its
   control with both senses in at least two of three.
2. *Now the wiring can matter*: what is heard must reach the 82 cells through the network. The worm's wiring
   in the dark is above twice its control in at least one life of three; the random graph in none. (Held at
   little better than even.)
3. The control with no connections is at its control in the dark in three of three and, with both senses, not
   above the worm's wiring.

### The four wirings again, read (08:36; twelve lives whole, no errors; out/tmp/read_net2.py)

| gaze on the voice (seeds 26, 27, 28) | worm | rewired | random | no connections |
|---|---|---|---|---|
| half an hour with eyes alone | 0.16, 0.20, 0.12 | 0.18, 0.16, 0.13 | 0.14, 0.15, 0.13 | 0.15, 0.18, 0.10 |
| after the hour, both senses | 0.11, 0.09, 0.08 | 0.24, 0.16, 0.11 | 0.18, 0.07, 0.13 | 0.11, 0.14, 0.11 |
| after the hour, camera dark | 0.09, 0.09, 0.09 | 0.19, 0.16, 0.08 | 0.16, 0.07, 0.13 | 0.08, 0.09, 0.08 |
| control | 0.09, 0.09, 0.09 | 0.11, 0.12, 0.08 | 0.07, 0.08, 0.08 | 0.08, 0.09, 0.10 |
| the two ears' learned turns (degrees; left louder, right louder) | +9, +5; +18, +19; -128, -126 | +10, -5; +5, -4; +6, +8 | +4, -26; -19, -19; +1, -1 | none (they reach nothing) |

1. *Every wiring lower than with the read-out from every cell*: **holds for the worm's wiring** (three of
   three: 0.09 against 0.22 on average), for the rewired and the random graph on average (0.17 against 0.19;
   0.13 against 0.19; one life of each a little higher), **fails for no connections** (0.12 against 0.12).
   *The worm's wiring above its control with both senses in two of three*: **holds by the letter and means
   nothing** (above by 0.02, 0.00, under by 0.01): it is at its control.
2. *The worm's wiring in the dark above twice its control in at least one life; the random graph in none*:
   **fails, and the other way round**. The worm's wiring is at its control in three of three; the random graph
   is above twice its control in one (0.16 against 0.07) and above it in another (0.13 against 0.08); the
   rewired above its control in two (0.19 against 0.11, 0.16 against 0.12).
3. *No connections at its control in the dark*: **holds** (three of three). *Not above the worm's wiring with
   both senses*: **fails** (above it in three of three, by 0.01 to 0.05).
The measure of what is left after a movement does not fall in any wiring (10 to 17 degrees in the first
hundred of the last four hundred lessons, 10 to 20 in the last hundred).

**Why, checked on the wirings themselves (no life needed; the cells settled with one ear driven, then the
other).** The lesson can give the two ears different turns only if they arrive differently at the 82 cells
that reach a head muscle. In the worm's wiring they arrive as one: the two patterns over those cells are alike
to 0.98 (cosine; over all 280 cells 0.72), where its left and right nose sectors arrive well apart (0.31).
Rewired: 0.83, 0.91, 0.93; random: 0.84, 0.89, 0.91. In nine lives of nine the head scores in the dark exactly
when its two ears ended with opposite turns (rewired 26 and 27, random 26 and 28), and is at its control when
they ended with the same turn (the worm's three, rewired 28, random 27). With both ears turning the eye one
way, every sound throws the gaze to that side: which is why the worm's wiring with both senses (0.09) is
under its own half hour with eyes alone (0.16) and under the cells with no connections.

**What it says.** With the command leaving only by the worm's own way out, **the worm's wiring cannot learn to
turn toward a sound by which side is louder: its wiring pools the two sides of its amphid senses before they
reach the head's muscles.** That agrees with the animal: the worm's two amphids are a few micrometres apart and
it does not steer by comparing them; it steers by how the signal changes in time as its head sweeps
(klinotaxis) and by turning more when things get worse (Pierce-Shimomura et al. 1999; Iino & Yoshida 2009;
to be checked at their sources before any paper). Its nose's sectors, which do tell sides, stay apart on the
way to the muscles, and by them it orients with the camera as well as any other wiring. The graphs that
scored by ear did so by breaking that pooling by chance. The first twelve lives' 0.16 to 0.28 in the dark came
from the read-out taking from the ear cells themselves, a way out the worm does not have.
*Its limits:* three lives a wiring; only the read-out learns; "sound on the amphid cells by side" is our
mapping, and this result says it is the wrong question to ask of this wiring.
*Next for this line (to design with its literature before any build):* give the worm-wired head the worm's
own cue: the amphid cells driven by the *change* of loudness in time as the gaze moves (the worm's on and off
cells), and the lesson as it is; the question becomes whether the worm's wiring turns a change in time into
a turn, where a rewired one does not. Version (b) (synapses between the cells learning) waits behind that.
Later worm lives run with `RANGE=1` like the rest of stage 1.

## 9. How the worm steers, checked at the sources (2026-12-13 08:48; an agent with generic queries; [FT] full text read, [A] abstract only, [2nd] second-hand)

- **In time, not by side.** Pierce-Shimomura, Morse & Lockery 1999, J Neurosci 19:9557 [FT]: turns ("pirouettes")
  begin by how the concentration changes in time, not by its level; comparing the two amphids is called
  unlikely, the amphids being 8 micrometres apart (Ward et al. 1975 [2nd]). Iino & Yoshida 2009, J Neurosci
  29:5370 [FT]: beside that, a gradual curving toward the side where there is more ("weathervane"); the worm
  needs only one ASE for it; how the sideways gradient is sensed is left open, most likely the change of
  concentration within each swing of the head. No source reports a comparison of left against right.
- **Cells of rise and cells of fall.** Suzuki et al. 2008, Nature 454:114 [FT]: ASEL answers a rise of salt, ASER
  a fall, both briefly; ASEL lengthens runs, ASER calls turns. Chalasani et al. 2007, Nature 450:63 [A]: AWC
  answers the removal of an odour, exciting AIB and inhibiting AIY. Kato et al. 2014, Neuron 81:616 [FT]: AWC's
  filter peaks at 0.9 s and is half gone 1.5 s later; it follows a flicker of 0.5 Hz. Thiele et al. 2009,
  J Neurosci 29:11904 [A]: ADF a further cell of rise, ASH of fall. (The decay of ASE in seconds: not found.)
- **The change is read against where the head is in its swing.** Kocabas et al. 2012, Nature 490:273 [FT]:
  exciting AIY only while the head is bent to one side turns the worm to that side (so too AWC, AIZ, SMB, RME).
  Hendricks et al. 2012, Nature 487:99 [FT]: RIA's two axon compartments carry the head's ventral and dorsal
  bends (from SMD), added to what is sensed. Liu et al. 2018, Neuron 97:390 [A, part FT]: in RIA the sensed
  signal (by AIY) suppresses the motor one, and the imbalance steers. Matsumoto et al. 2024, PNAS
  121:e2310735121 [FT]: a fall of salt during a ventral bend excites SMBD, which works against that bend; RIA
  is not needed for salt. Models: Izquierdo & Lockery 2010, J Neurosci 30:12908 [FT] (cells of rise and fall and
  two neck motor neurons suffice; the bias is a sinusoid of the swing's phase at which the change comes);
  Izquierdo & Beer 2013, PLoS Comput Biol 9:e1002890 [FT] (from the map: ASE, AIY, AIZ, SMB; a model).
- **The swing.** One cycle of crawling 4.2 s on agar (Izquierdo & Lockery [FT]); the head near 0.5 Hz while
  steering (Liu 2018 [FT]); 0.36 Hz (Karbowski et al. 2006, J Theor Biol 242:652; read through an extraction,
  to check). No measurement of the nose's excursion found.
- **The two sides pooled.** AIY, AIZ and AIA each meet their partner of the other side at the midline by a gap
  junction (White et al. 1986, by WormAtlas's pages; the paper not opened); no physiology of how strong. It
  fits what section 7's repeat found on the map (the two sides arrive as one), and is not a test of it.

### The worm's own cue: a design, nothing built (08:48)

What the repeat says is that we asked the worm's wiring a question its animal answers another way. The way
the animal answers it, in our head's terms:
- *A swing* (given, as the worm's is by its motor circuit): the mount that carries the ears goes left and right
  with a period of the animal's (2 to 4 s), a small arc. The head-motor cells of the side the mount is bent to
  are driven by the bend (the worm's SMD and their report in RIA).
- *One sense of loudness, not two sides* (given): how loud it is at the ears together, as the swing moves
  them; its rise drives the worm's cells of rise (ASEL, ADF), its fall the cells of fall (ASER, AWC, ASH), each
  through the measured filter (peak 0.9 s, half gone in 1.5 s).
- *Command out and lesson*: as they are (the 82 cells; what a movement left undone teaches the active
  synapses).
- *The question*: whether the worm's wiring turns "it got louder while I was bent left" into a turn left, at
  birth or after the lesson, where a rewired graph and the cells with no connections do not; read in the dark
  against the control, and by the born commands with the swing's two halves driven apart.
- *What must be settled before building*: (1) whether loudness at our two ears together changes enough with
  the mount's angle to be a cue at all (our ears were made to differ by side; a check on the simulated room
  before anything: loudness against the mount's angle to a voice); (2) the swing fights the head's own neck
  movements and its steadying reflex: where it enters (my proposal: on the neck's command, the reflex left as
  it is, so the eye stays on its place while the ears sweep, as the worm's nose sweeps while its body goes
  on); (3) the swing is new for every wiring and for the baseline too: the baseline with the swing is the
  fair row. Stated when built; if (1) shows no cue, the design stops there and that is said.

### The first check of the worm's own cue (09:39): no cue in a head that turns in place; the design stops as stated

out/tmp/worm_cue_check.py: the room's own echoes, a voice at 1.2, 1.7 and 2.7 m, the mount turned through the
circle (out/tmp/worm_cue_check.json).
- *Loudness at the two ears together* changes by 1.5 to 2.8 dB over the whole circle, is **loudest with the
  voice at the side and least when the head faces it** (or has its back to it), and within 20 degrees of facing
  changes by 0.1 to 0.4 dB. Our ears are two sensors pointing sideways: together they are nearly blind to the
  turn, and what little they tell does not point at the voice.
- *One ear alone* changes by 5 to 8 dB over the circle, loudest with the voice at that ear's side: 0.05 to 0.08
  dB a degree at facing. A swing of 15 degrees would move it by about 1 dB, under a voice whose own loudness
  moves far more than that within a second (not measured here); and climbing one ear's loudness ends with
  the voice at that ear, not ahead.
So, as stated beforehand, **the design stops here**: a head that turns in place in a room has no scalar that
grows as it turns toward the source, which is what the worm's nose has as it moves through a gradient. *What
this says about the contrast Kris asked for*: the worm's wiring is a wiring for **moving through a gradient**,
and stage 1 (a head turning in place, two ears compared) is not its problem; its fair trial is **stage 2**,
where the body advances and a buzzing prey is louder the nearer it is: there loudness is the worm's scalar,
the body's own turns are its swing, and the question "does the worm's wiring steer a body up a gradient of
loudness by the same lesson, where a rewired one does not" can be asked without giving the head a new sense.
That is a design for the hunter's world, to be written with its statements before any build (after
convergence's lives are read). Stage 1's contrast with the worm stands as read: by sight as any wiring, by
which ear is louder not at all, for a reason that is the animal's.


### The worm's cue in the hunter's world: the first check, stated (11:45, 2026-12-13) before it is run

The design for stage 2 waits for convergence's lives (they may change the hunter that is the baseline). What
does not wait is the check that stopped the stage-1 design: *is there a scalar here that grows toward the
source*. out/tmp/worm_cue_check2.py: the hunting room's own echoes (organic/hunt_room.py `_rir`: the head's
place to a tenth of a metre), a prey at three places on the open floor, the head brought toward each along a
straight line from 3 m (or as far as the open floor lets it) to 0.3 m in steps of 0.1 m, with the head facing
the prey and with it turned 90 degrees away; loudness is the energy at the two ears together. Also read: how
much a prey's own buzz moves in loudness (its flutter, over windows of 50 ms and of one second), and what
share of the time a buzzing prey sounds at all (it buzzes only while it moves).

Said before reading:
1. Loudness at the two ears together **rises as the head nears the prey** at every place and for both ways of
   facing: from 2 m to 0.5 m by 6 dB or more (the direct sound alone would give 12 dB; the room's echoes fill
   the far end).
2. It is **not smooth step by step**: the echoes will make single steps of 0.1 m go the wrong way; over 0.3 m
   (a bout's largest advance) the rise holds in three bouts of four or more between 2 m and 0.5 m.
3. **Far from the prey there is little to climb**: beyond 2 m a bout's advance changes loudness by under 1 dB.
4. **Turning is a rival cue**: a turn of 60 degrees changes loudness as much as a bout's advance does at 1.5 m
   or beyond (from the stage-1 check: 1.5 to 2.8 dB over the circle, least when facing).
What decides: if (1) holds, the scalar exists and the design is written; (2) to (4) say what the design must
deal with (averaging over bouts, the far field, the turn's own effect, a source that is silent while the prey
rests). If (1) fails, the worm contrast has no fair trial in our rooms as they are and that is said.

### Read (11:47): the scalar is there, weaker than said when facing, and a turn moves it more than an advance

out/tmp/worm_cue_check2.log, .json. The first two places are mirror images of each other in a room that is
symmetric, and gave the same numbers: **two distinct cases, not three** (a corner of the open floor, its centre).
1. *Rises as the head nears*: yes at every case and both ways of facing. From 2 m to 0.5 m: **6.9 and 7.0 dB
   with the prey at the side (as said), 4.1 and 4.3 dB when facing it (under the 6 dB said)**. Our ears point
   sideways: facing the prey is where each hears its direct sound least, so the echoes fill more of what is
   heard. The statement holds in direction, and in size only with the prey at the side.
2. *Step by step*: 1 to 5 steps of 0.1 m in 20 to 27 go the wrong way; over a bout's 0.3 m the rise holds in
   **13 of 13** between 2 m and 0.5 m in every case (said: three in four), by a median 0.6 to 0.7 dB facing and
   1.1 to 1.2 dB with the prey at the side.
3. *Far field*: beyond 2 m a bout changes loudness by a median 0.2 to 0.7 dB (said: under 1 dB). Holds.
4. *The turn*: turning 60 degrees away from the prey makes it **louder by 0.85 to 2.1 dB; a bout's advance
   toward it by 0.4 to 1.2 dB** at the same distances (1 to 2 m). At every distance read the turn's effect is
   the larger, 1.3 to 3 times. Holds, and it is worse than a rival: what the turn says is "louder with the
   prey at my side", so a body that climbs loudness by its turns ends with the prey abeam, not ahead.
Beside these: the buzz's own loudness moves by 0.76 dB (sd, windows of 50 ms; 0.45 to 1.08 over ten prey) and
by 0.15 dB over half a second, so a bout's rise within 2 m is above the buzz's own flutter once averaged over
the bout; and **a prey is heard 24% of the time** (one prey of three buzzes, and only while it moves).

What this leaves for the design (not written yet; it waits for convergence's lives):
- The scalar exists within about 2 m of a buzzing prey while it buzzes. The worm's wiring can be asked to use
  it, so the contrast has a fair trial here. It is a narrow one: by sound alone, near, a quarter of the time.
- Of the worm's two ways of steering, the one read against the swing (turn toward the side where it got
  louder) points the wrong way with our ears, for a reason that is the ears' and not the wiring's. The other
  (go on while it gets louder, turn when it gets fainter: Pierce-Shimomura et al. 1999) reads loudness only
  over the advance, where the sign is right in 13 of 13. The design has to keep the two apart: loudness read
  across a bout that advances without turning, or the turn's own effect taken out by what the body feels of
  its turn. Which, and whether that is given or learned, is the design's first question.
- A loudness that does not depend on the turn (the two ears' pressures added before the energy is taken) was
  considered and is not proposed: the two ears first meet in the brainstem, as firing, after each cochlea has
  taken its own sound; no cell adds the two pressures.

## 10. The worm's way in the hunter's world: the design (2026-12-13 18:32; nothing built; the lives wait for convergence's read)

### What the sources add (an agent with generic queries, 18:32; [FT] full text read, [A] abstract only, [2nd] second-hand)

- **From a sensed fall to a turn.** Suzuki et al. 2008 [FT]: ASEL answers a rise and raises the chance of going
  forward, ASER a fall and the opposite. Chalasani et al. 2007 [A]: AWC, active when an odour is taken away,
  excites AIB and inhibits AIY. Gray, Hill & Bargmann 2005, PNAS 102:3184 [FT, its tables not seen]: killing AWC
  or AIB gives fewer reversals and omega turns, killing AIY leaves them going (AIY holds them down), killing RIM
  gives more short reversals, killing AVA leaves no long reversals; of the turn itself SMD sets the size and
  RIV the ventral side. Larsch et al. 2015, Cell Rep 12:1748 [FT]: AIA answers small rises and holds turns
  down. *Two things I had wrong, corrected by the check:* Gray et al. did not kill AIA, and the backward set
  "AVA, AVD, AVE" comes second-hand (the introduction of Piggott et al. 2011, Cell 147:922 [FT]), whose own
  result is that only AVA's loss lowers reversals and that a second path (AIB inhibits RIM, RIM holds
  reversals down) runs beside it. Forward: AVB and PVC (Chalfie et al. 1985 [A]).
- **The worm's own movement gates what is sensed, at the first interneuron.** Ji et al. 2021, eLife 10:e68848
  [FT]: AFD (the sensor) is the same whatever the worm does; AIY carries the temperature only during runs and
  is low in reversals; the motor signal reaches it through RIM, and without RIM a cooling ends runs more
  often. Gordus et al. 2015, Cell 161:215 [FT]: AWC answers every time, AIB's answer depends on the state of
  AIB, RIM and AVA. No paper read shows the sensor itself silenced.
- **What food teaches.** Kunitomo et al. 2013, Nat Commun 4:2210 [FT]: a fed worm goes to the salt level it was
  fed at, within a few hours; the bias of its turns reverses with the sign of (level fed at minus level now);
  ASER answers falls always, AIB only when the level fed at is above the present one; the change is in ASER's
  output, not its calcium; six hours of starving reverses it (insulin path). Hiroki et al. 2022, Nat Commun
  13:2928 [FT]: ASER's basal release is set by PKC-1, and AIB's two receptors of opposite sign and different
  sensitivity turn that into a sign. Luo et al. 2014 [FT] is *not* a paper of sign change (my earlier belief).
- **The larva does it too.** Karpenko et al. 2020, eLife 9:e52882 [FT]: under even light, **a fall of relative
  intensity from one bout to the next raises the share of turn bouts and their size; a rise does not lower
  them**; no bias of side. Its numbers for the bouts are the ones the hunter's own bouts already carry (0.41
  turns; widths 0.6 and 0.1 radians; the side kept with a chance of 0.19 a bout of changing). Chen & Engert
  2014 [FT]: the first turn after the light goes off is large (113 degrees). Lunsford et al. 2019, Odstrcil et
  al. 2022, Pichler & Lagnado 2020 [FT]: the lateral line's afferents are silenced during a bout and for
  about 0.15 s after it by the motor command's copy; none looks at turn bouts apart.

### The design

*The question.* A buzzing prey the hunter cannot see. Its own way is the two ears compared: a direction, a
saccade, the body after the eye. The worm's way, and by Karpenko the larva's too, needs no direction: go on
while it gets louder, turn when it gets fainter. Does the worm's wiring, given that cue and that way out,
bring the body nearer the prey where the same cells rewired or unconnected do not, and how far is it from the
hunter's own way.
*What takes whose place.* When nothing calls the hunter's body it makes bouts of its own: a drive cell begins
one about every 1.1 s, and a coin says turn (0.41; 34 degrees, to the side the pair holds) or forward. **The
worm's cells take the coin's place, nothing else**: the eye, the strike, the need, the body, the pace and the
side of the turns stay as they are.
*Sense in (given).* How loud it is at the two ears together (each ear's own energy, added; decibels), taken
in the rest after each bout, less the same in the rest before it (the larva's comparison from bout to bout;
its senses are held down during the bout itself). A rise drives the worm's cells of rise (ASEL, ADF), a fall
its cells of fall (ASER, AWC, ASH), in proportion, a full drive at 1 dB (a bout's rise within a metre of the
prey with it at the side). *Lost and said:* the worm's own filter (peak 0.9 s, half gone in 1.5 s) is longer
than a bout and its rest (0.5 s); the cells here keep the network's own time constant.
*The body's own turn (given, and the design's first question answered from Ji et al.).* A turn changes the
loudness more than an advance does and with the wrong meaning (section 9's read). The worm's answer is not at
the sensor: its backward state, through RIM, holds AIY down while it reverses. So here: during and after a
bout whose felt turn is a turn bout's (10 degrees or more), **the worm's backward cells (AVA, RIM) are driven
by the felt turn**, and the change across that bout drives the sensors as any other. Whether the mapped
wiring then keeps that change from the read-out is the wiring's to show (read at birth, below); a second
row gives the gate outright (the change across a turn bout is not passed), so that a wiring without the gate
is not taken for a wiring without the way.
*Command out (given).* The share of turns of the next own bout: 0.41 times (1 + x), kept between 0 and 1,
where x is the backward command cells' activity (AVA, AVD, AVE) less the forward ones' (AVB, PVC), scaled once
so that a fall of 1 dB alone gives x = 1 in each wiring compared (as stage 1 scaled the born commands).
*What learns.* (a) Nothing: the sign the wiring is born with. (b) What food teaches, in the family of
Kunitomo's finding and of the hunter's own strike lesson: at each prey eaten, the synapses onto the read-out
of the cells active over the bouts before it move so that what those cells did then (run on) is done more.
Stated in full, with its rate, before any life of (b); (a) first.
*Rows beside each other, the same adults and rooms, camera dark, one buzzing prey:* the coin alone with the
two-ear path cut (the floor: what wandering finds); the worm's cells with the two-ear path cut; the same
rewired, and unconnected; each with the gate by the wiring and with the gate given; and the hunter as it is
(two ears compared). Measure: the mean distance to the buzzing prey while it buzzes (the rows' `buzzing_prey_m`)
and the share of time within reach. **Before any of it, the measure's check:** the floor row and the hunter's
own row must differ in the dark; if they do not, the dark examination cannot show a way of approaching and
the trial is set in the light with the prey out of the camera's field instead.
*What I expect, to be made exact before the lives:* the hunter's own way far ahead; the worm's cells ahead of
the floor only with the gate given; little between the worm's wiring and its rewired twin once the read-out
is scaled the same, unless the born read below shows the wiring carries the sign.

### What the wiring gives at birth, for turn or run: stated before the read (nothing lived)

out/tmp/worm_turn_read.py: the network settled with the cells of fall driven (ASER, AWCL, AWCR, ASHL, ASHR),
with the cells of rise driven (ASEL, ADFL, ADFR), with both, and each again with the backward state driven
(AVAL, AVAR, RIML, RIMR); read: x as above before its scaling (backward set less forward set), and AIB, AIY,
AIZ, AIA, RIM. The worm's wiring; ten rewired and ten random graphs (seeds 0 to 9); unconnected.
1. *The sign.* In the worm's wiring a fall gives a larger x than a rise does, and a positive one. In the
   rewired graphs the sign of (x at a fall less x at a rise) goes either way: positive in three to seven of
   ten. Unconnected: both zero.
2. *The path.* In the worm's wiring AIB is more active at a fall than at a rise and AIY more at a rise than at
   a fall (Chalasani; Suzuki).
3. *A rise holds a fall's turn down*: x with both driven is under x with the fall alone, in the worm's wiring.
4. *The gate.* AIY's activity at a rise is lower with the backward state driven than without. I do not know
   whether the signs we have give this (RIM's transmitter onto AIY is tyramine; the predicted sign may not
   carry it): read, no expectation.
What decides: (1) holding for the worm and not for most rewired graphs says the mapped wiring carries the
sign of run-and-turn at birth, which is a result before any life and makes row (a) worth its lives. (1)
failing says our reading of the wiring (rate cells, predicted signs, cells silent at rest so that nothing can
be held down from rest) does not carry it, and the trial rests on (b). The cells are silent at rest in this
model, so a holding-down shows only against something driven: statements 3 and 4 are made that way.

### Read (18:35): the map as we read it does not tell a rise from a fall

out/tmp/worm_turn_read.log, .json; and a second read with the drive made equal, written when the first showed
its fault (out/tmp/worm_turn_read2.py, .log).
- *The first read's fault, mine:* five cells of fall against three of rise, so the fall drove everything
  more. AIB "more active at a fall" (0.59 against 0.26) is that and nothing else: it holds in ten of ten
  rewired graphs too. The second read drives one cell against one (ASER, ASEL) and the sets at the same total.
1. *The sign*: **fails.** x at ASER alone -0.053, at ASEL alone -0.056 (difference 0.003); the sets at the same
   total differ by 0.000 and -0.008. Both are negative: the forward cells get a little more than the backward
   set whichever sensor is driven (AVA and AVB rise together: 0.35 and 0.24 for ASER, 0.33 and 0.23 for ASEL).
   The rewired graphs give a positive difference in seven to nine of ten (not the three to seven I said), by
   0.01 to 0.1: an effect of which cells the rewiring happens to give the larger sets, not a sign of anything.
2. *The path*: AIB answers ASER and ASEL alike (0.27, 0.26). **AIY is silent in every case**: both ASE cells,
   both AWC and AFD reach it with a negative sign (ASEL -0.41 and -0.27, ASER -0.12 and -0.48 on its two
   sides) and it has no activity at rest to be taken away. Fails for AIY; for AIB nothing is shown.
3. *A rise holds a fall's turn down*: x with both driven -0.077 against -0.065 with the fall alone. In the
   direction said, by 0.012, on numbers that carry no sign: not a result.
4. *The gate*: cannot be read, AIY being silent with and without the backward state.
**What it says.** In the map with one sign for each connection, the cell of rise and the cell of fall are the
same cell twice: ASEL and ASER reach the same partners with the same signs. What makes one lengthen runs and
the other call turns in the animal is not in the wiring diagram: it is in the sensors' own answers (given
here by which cell we drive), in AIY being active at rest (Ji et al.: high in runs), and in AIB's two
receptors of opposite sign and different sensitivity, where the level of ASER's release decides the sign
(Hiroki et al. 2022), the very place Kunitomo's learning acts. A rate cell that is silent at rest and a
synapse with one sign hold none of the three. So **row (a), the sign the wiring is born with, is not worth
lives**: as we can read the map it is born with none, and the rewired graphs would do as well or better by
chance of their sets.
*What is left of the trial:* (b), where food sets the sign at the read-out. My expectation, from stage 1's
repeat (the lesson on the read-out worked for every wiring, the unconnected one too): the lesson would carry
it and the wiring would not matter, which says something about the lesson and nothing about the worm. I do
not think that is worth twelve four-hour lives now; it is left stated and not queued, unless Kris or the
neuroscience guide sees it otherwise. *Two things the read does leave:* (i) for the contrast Kris asked for,
a second plain result beside stage 1's: the worm's mapped wiring carries where a touch at the nose turns the
head (section 7) and does not carry the worm's way of climbing a gradient, because that way is written in
receptors and resting activity, not in who connects to whom; a model from the map alone (Shiu et al.'s kind)
gets the first and not the second, unless the signs are made per receptor. (ii) the way itself (turn more
when it gets fainter) is the larva's too, for light (Karpenko et al. 2020), with the very bout numbers the
hunter's own bouts carry: as a mechanism of the hunter's animal it could stand in the hunter without any
worm, as a rise in the share of turns at a fall of loudness between bouts. Not shown for sound in the larva
(nothing found), so it goes through the organic check before anything is built: noted in the queue, not
started.

*Kris, 2026-12-13 19:04: the worm is compared in stage 1 only; stage 2 is compared with the zebrafish's map.*
Section 10 was my own extension (the worm's hearing cue had no fair trial in a head that turns in place, so I
took it to the body that advances); it was not asked for and goes no further: no lives, (b) not queued. Its
read stays as a stage-1 note on what the worm's map carries and what it does not. Stage 2's contrast is
section 8's: the hunter's diagram of parts beside the larva's region wiring from the open Fish1 volume, and
the four differences it showed, taken one at a time through the organic check (the first, the eyes'
convergence, is in docs/RESEARCH_LADDER_PREY.md section 148, its lives ending tonight).

*Fish Fire&Wire, the way in (19:18, 2026-12-13; the project's page https://www.janelia.org/node/70289 read through a
fetch; Kris: "we can register in good time").* Nothing of it is held here. One form serves both asking for the
data and joining (linked from that page); every user signs up apart, even in one lab. It asks: the project to
be worked on, whether it is close to a listed ongoing project (listed: oculomotor circuits, the cerebellum and
inferior olive loops, heading direction), an e-mail, the lab head and affiliation, agreement to the policies,
a name. Conditions as written: no paper or preprint using the data submitted before 2027-12-01; no passing the
data on; the snapshot's version named in any paper; authorship and acknowledgment discussed with the team
before submission. About 140,000 neurons of a 6-day larva with their synapses, and the same fish's recorded
activity; proofreading not finished (half of the synapse pairs joined to a cell body, the form says, in 2026).
Not found: the formats, how the data is handed over. **The sign-up is Kris's to make** (his name and
affiliation; no account is made by the loop). What it would bind: anything built from it stays out of the
public repository, and a paper that uses it waits for that date.

## 11. A whole-brain model of the fly from its wiring alone: Shiu et al. 2024, read (2026-12-13 23:12; Kris asked)

Shiu, Sterne, Spiller, ... Seeds & Scott 2024, "A Drosophila computational brain model reveals sensorimotor
processing", Nature 634:210-219, doi:10.1038/s41586-024-07763-9 (open; read by an agent from the Europe PMC
full text, every figure seen by it; I looked at figures 1, 2 and 5 myself). First author now at Eon Systems.

**What it is.** Every proofread neuron of the adult female fly's brain (FlyWire v630: 127,400 neurons) as a
leaky integrate-and-fire cell; a connection's weight is its synapse count times one number (0.275 mV a
synapse, the only free parameter, set so that sugar neurons at 100 Hz give about 80 % of the feeding motor
neuron's top rate); a neuron's sign is its predicted transmitter (GABA or glutamate inhibit). Rest -52 mV,
threshold -45 mV, membrane 20 ms, synapse 5 ms, delay 1.8 ms, refractory 2.2 ms. Brian2; about five minutes
of one processor thread for a second of brain. **Not in it:** any learning or plasticity ("no training"),
resting activity (every cell silent at rest), neuromodulators, gap junctions, cell shape, a body.
**How it is used.** Three computed experiments on a circuit: drive a set of sensory neurons at rising rates
and read who answers; drive each answering neuron alone and read the motor neuron (sufficient); silence each
while the sense is driven and read the motor neuron (required). Then the same in real flies with light.
**What held.** Of 164 predictions tested in flies, 91 % agreed (84 % without the screen). The screen: 106
cell types driven one by one; of 11 predicted to extend the proboscis 10 did, of 95 predicted not to, 4 did.
Shuffled weights: the motor neuron fires in 1 run of 100 (the real wiring: 100 of 100). The free weight
30 % up or down: 85 to 88 %. Glutamate taken as exciting: bitter no longer stops feeding. New in the fly:
Ir94e taste cells are mildly aversive; sugar and water share one pathway and add; the antennal grooming
circuit recovered from its ends alone.
**Its own limits:** rates are not to be believed in absolute; inhibition onto a silent cell does nothing;
circuits run by neuromodulators fail (its named misses are two inhibitory types and one peptidergic).

**Beside this project.** It is the opposite case: the animal's wiring given whole, nothing learned, no body.
Ours: no wiring given, everything learned in a body. What can be taken, in order of cost:
1. *The three computed experiments as a way of showing a learned circuit* (no life needed: kept adults,
   learning off): drive the ears at rising level differences and plot every unit against it; drive each unit
   alone and read the eye's command; silence each and read orienting. At birth and after the life, the same
   three panels: the circuit the life made, drawn as theirs is.
2. *The shuffle as a control of the learned wiring:* the adult's learned connections dealt out at random
   among the same cells; stated before: orienting in the dark at its control's level.
3. *One weight for all synapses and sign by transmitter* is how they read a connectome; our worm contrast gave
   one sign a connection too (section 10). Nothing to change there; the worm is closed (stage 1 only).
4. *A fly rung:* the fly's whole wiring is open and its model's code public
   (github.com/philshiu/Drosophila_brain_model), at the scale our ladder calls "fish larva, fly" (1e5). Not
   proposed now: stage 2's contrast is the zebrafish (Kris, 2026-12-13); put to Kris as an option only.
Nothing is built on this entry.
