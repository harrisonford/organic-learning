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
