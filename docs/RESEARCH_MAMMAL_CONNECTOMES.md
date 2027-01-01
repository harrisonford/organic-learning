# Mouse, rat and cat wiring maps, and what they allow for stage 3 (2026-12-31)

Kris, 2026-12-31: look at the state of the cat's and the mouse's connectomes, to start gauging stage 3. His
hypothesis: stage 2 will give strategies to start from an incomplete connectome and mutate it until it works in a
new body.

## 1. The answer

- **No mammal has a neuron-by-neuron map of its brain, and none is near.** The mouse's first whole-brain *images*
  are extrapolated to 2036, and the reconstruction to "several more years" after that [1].
- **The mouse is the one to build on. The rat supplies the spinal cord. The cat has no usable map**: 65 cortical
  areas, joined yes or no, without colliculus, brainstem or spinal cord. The cat is a reference for behaviour and
  walking.
- **So stage 3 would start from an incomplete map, as Kris says.** Whether that works can be tested now, in the fly,
  by blurring its map down to what is known of the mouse. The true map is there to compare with (section 5).

## 2. What exists

| | Fly | Mouse | Rat | Cat |
|---|---|---|---|---|
| Neurons | 139,255 | about 71 million | | about 1.2 billion |
| Every neuron and synapse | yes, brain and nerve cord | 1 mm³ of visual cortex, of about 500 mm³ [1, 2] | no | no |
| Single neurons traced whole | all | cortex 18,600; hippocampus 10,100; hypothalamus 7,000; spinal projection 785 and their relays 1,464 [2] | | 39 in V1 [7] |
| Region to region | | 213 regions with weights [3]; over 3,000 tracer brains [2] | **840 regions, brain and spinal cord; 91.7 % of possible pairs have data** [4] | 65 cortical areas, 1,139 links [5]; about 650 more with 42 thalamic nuclei [6] |
| Cell types | over 8,000 | over 5,300 clusters, whole brain [2] | | |
| Sign of a connection | predicted per neuron | from the cell type, where the tracing kept it | not in the map | not in the map |

- **The mouse's 1 mm³ is mostly unproofread.** About 1,700 of its neurons were fully corrected in the version a 2025
  report cites [8]. A hundred hours of correction gives a whole sensory circuit in the fly and two neurons here [1].
- **Coming, not released as far as I found:** 10 mm³ of mouse hippocampus and 10 mm³ of the cortex, basal ganglia and
  thalamus loop [8]. A mouse dorsal horn volume (touch and pain input) appeared in October 2026 [9].
- **No synapse-level volume of the colliculus or of the brainstem's motor regions turned up.** Those are the parts
  a body that orients and hunts needs.
- **Access.** Open without registration, checked today: the 213-region mouse matrix, the cat matrix, the Allen
  tracer API. MICrONS lists its images on a public store (not fetched). Its current corrected version asks for a Google login. The rat's tables
  are published with the paper; I could not download them today (section 8).

## 3. Measured today

**Does the mouse's regional map hold the path our body would use?** Yes, down to the brainstem, and it keeps the side.
`experiments/connectome_mouse_path.py` on [3]; a star is p < 0.05 in the source.

| From | To | Same side | Opposite side |
|---|---|---:|---:|
| Colliculus, sensory | Colliculus, motor | 0.659* | 0.054 |
| Colliculus, motor | Midbrain reticular (MRN) | 0.536* | 0.116* |
| Colliculus, motor | Pontine reticular, rostral (PRNr) | 0.322* | 0.091* |
| Colliculus, motor | Gigantocellular (GRN) | 0.026 | 0.087* |
| Colliculus, motor | Medullary reticular, ventral (MDRNv) | 0.001 | 0.014* |

The far brainstem gets it from the opposite side, the near one mostly from the same side. The matrix has no retina and
no spinal cord: the eye's entry and the way out to the muscles must come from elsewhere.

**How well sampled are those parts?** In the Allen API's main set (2,409 tracer brains): cortex 864, medulla 149,
pons 90, whole colliculus 26 (8 sensory, 18 motor).

**The cat's file** has 65 nodes without names and 1,139 links without weights.

## 4. What stage 2 says so far about the hypothesis

**For.**
- The fly's wiring with a local rule learns an inverted body, 7 of 7 lives, and keeps the normal one (L43).
- When attempts and judgement travel through the brain, the fly's wiring beats a shuffled one: 0.82 against 0.52
  while living (L58).
- In a model, a *random* spinal network with a Hebbian rule and spontaneous twitches organises itself around its
  muscles; the authors say this suits changes of body in evolution [10]. In young rats, feedback from sleep
  twitches changes the reflexes as such a rule predicts [11].
- A fixed fly connectome helps control bodies of two, three, four and six legs when its inputs and outputs are
  learned again [12, preprint; trained by reinforcement].

**Against, or not yet.**
- **Nothing has been mutated yet.** The rule scales existing synapses between 1/10 and 10 times. It never makes one,
  removes one or changes a sign. I found no test of new synapses in L01 to L72.
- Scaling is not always enough. Without DNb06, the best setting found by hand drives the inverted body at 0.34 (L24).
  With base activity and the whole eye, a hand setting reaches 1.00 leaving DNb06 as it was born, so part of the limit
  was drive and not wiring.
- With attempts and judgement supplied by the program, a shuffled input learned as well as the fly's (0.90 against
  0.87, L18) and then pursued better (0.29 against 0.005, L22).
- In a whole-fly model, the strongest 6 % of connections keep 79 % of the feeding response. The same number chosen at
  random, or rewired keeping each cell's count, abolishes it [13, preprint]. **A regional map is closer to the second
  case: it gives totals and loses who with whom.** (My reading.)
- The same synapses with different cell properties can give different activity; recording a few cells removes the
  ambiguity [14]. A map alone is not the whole start.

## 5. The test that gauges stage 3 now: blur the fly

Take the fly's map, erase what is not known of the mouse, and see what is lost at birth and what a life recovers.

| Map | What it keeps | Stands for |
|---|---|---|
| A | everything | the fly |
| B | totals between classes of cells; partners drawn within them | mouse, tracing by cell type |
| C | totals between regions, and each cell's sign | mouse, regional tracing |
| D | C, with 8.3 % of region pairs erased | the rat's gaps |
| E | only the number of cells, of synapses and of each sign; everything else at random | no animal |

**The class in B must be coarse.** A fly type has about 17 cells; a mouse cluster has about 13,000 (71 million over
5,300). Blurring by fly type would hardly blur. Use broad classes, and report how many cells each holds.

Two rules on each map: **strengths only** (today's) and **strengths plus local making and losing of synapses**, which
is Kris's mutation and the project's own founding idea. Controls: the consequence signal of another life, and the same
map without learning. Lives and exam as in L43 and L58.

**Expected (my prediction, before running).**
1. At birth in the normal body: A 0.90 or more, B in between, C and D 0.50 or less.
2. With strengths only, after 15 minutes: B 0.80 or more, C under 0.60.
3. With making and losing of synapses, C reaches 0.80 or more.
4. E is at chance at birth. With making and losing of synapses it improves, and stays 0.15 or more under C.

**Decides.** If 3 holds, a regional map is a sufficient start and the mouse is within reach with today's data. If only B
recovers, stage 3 needs maps by cell type, and the parts of the mouse that have them set its scope. If C fails with
both rules, the regional map gives anatomy and no behaviour, and stage 3 waits for data or becomes a grown brain.
**C against E says what the animal is worth.** If E ends level with C, the map only saves time at birth, and the animals
can become references from the start (section 7).

**First look, by the plasticity line (L74, 2026-12-31; one seed per map, no life lived, a look and not a test).** Partners
redrawn within 134 classes (class and side) or 25 (broad class and side):
- The brain does not ignite, which was the risk feared from L05.
- **The two judging cells go almost silent.** The signal is not lost (see the second look). AOTU025, left and right, with
  the target on their side, fall from 16.0 and 6.2 Hz to 0.8 and 2.1 with 134 classes, and to 0.0 and 2.1 with 25.

**Prediction 2 is changed by this, before any life is run.** It said B 0.80 or more with strengths only. The plasticity
line now expects B under 0.60, and I agree. The final predictions are theirs, committed before running.

**Changes to the design, theirs:**
- Each map runs with two judgements, the brain's own and the program's. It separates "the wiring does not let it learn"
  from "the signal does not arrive" (L18 and L58 differed for this reason).
- The eye, the judging, trying and turning cells are chosen by their type in the fly, more than is known of the mouse.
  Declared as given.
- A short exploration of making and losing synapses comes first, on the whole fly map. No rule in L01 to L74 does it.
- A third judgement, proposed by this study and taken: cells chosen for how they *respond* in the blurred brain and not by
  their type, on paths kept out of the exam. In a mouse that is what a recording could give, and a few recorded cells
  are what a map lacks most [14].

**Second look (L74, four draws per map, no life lived): the signal is not lost, it is in other cells.** Cells that say "the
target is to one side", criterion fixed in the code beforehand, chosen in one sweep and counted in the next:

| Map | AOTU025, left and right | Central cells that say it | Descending cells that say it |
|---|---|---:|---:|
| The fly | 26 and 12 Hz | 129 | 35 |
| 134 classes | 0.2 and 0.1 | 110 | 7 |
| 25 classes | 0.3 and 1.0 | 111 | 5 |

About as many central cells say it, and not the same ones. **What breaks is the way down to the body.** If lives confirm
it, the blurred brain still perceives and no longer commands, and new synapses are needed at the exit most of all.
**Without the side in the class** (third look, same day) 47 and 52 central cells say it, and 2 descending ones. So more than
half of what survived was the side, which had been kept on purpose. How well each of these cells would teach is not known.

**The side in map C: keep it, and add one draw without it.** The mouse's regional map gives same-side and opposite-side
weights separately (section 3), so keeping it is what is known of the mouse. The draw without it says how much of the
result the side alone carries.

## 6. If the test passes: the first mouse

- **Scope: one path.** Eye, colliculus, brainstem, neck and steering. In mice, two colliculus cell types split prey
  capture: one detects and starts the approach, the other keeps the aim [15]. It is the same task as stage 2.
- **Size.** The mouse is about 500 flies. Its cortex alone has some 8 × 10^10 synapses, 320 GB at 4 bytes each; this
  machine has 14 GB. A model with the fly's number of neurons fits here, and is a sample of the path, to be said so.
- **Body.** There is an open rat body for MuJoCo [16]. I did not find a whole mouse one.
- **Given by us, not by the map:** partners inside each region, cell properties, gap junctions, modulators, and the
  spinal cord, borrowed from the rat.
- **The cat.** Its V1 circuit was completed from 39 neurons by assuming that axons and dendrites that share a layer
  connect in proportion [7]. That is the standard way to fill a gap, and the null model for ours. In mouse cortex the
  real wiring is more specific than that rule predicts [2].

## 7. The hybrid, and a connectome of its own

Kris, 2026-12-31, after reading the above: use cat and mouse together as a hybrid mutation which, with the plasticity
that comes out of stage 2, makes a connectome of its own; in time the animals are only references.

**Join by parts, do not average.** The maps are of different kinds (weights, ranks, yes or no), so each part comes from
the animal in which it is best known:

| Part | From | Why |
|---|---|---|
| Eye, colliculus, brainstem | mouse | weights and sides (section 3); prey capture studied by cell type [15] |
| Brainstem to spinal cord | rat | the only one with both; its regions were chosen for being established across mammals [17] |
| Rhythm of walking | cat | a spinal circuit model reproduces cats walking, intact and with the cord cut [18]. A model, not a map |

The cat's cortex map adds nothing to this path. It would enter later, if a cortex is added.

**The seams are the hard part.** No data says which mouse neuron joins which rat neuron. A warning from the fly: compass
networks trained on one fly's wiring failed when moved to another fly's. Refitting some 30 cell-type gains recovered 33 to
55 % of them, over a short test [19, preprint]. So a seam does not work as copied, and can sometimes be learned.
**A candidate rule (2027-01-01):** the pieces are joined by the twitches of the one body they share
([H1](loops/ideas/H1.md)). It holds in arithmetic and has not been run in a fly.

**Test it in flies first.** Two flies are mapped with brain and nerve cord, a female and a male. Join the brain of one to
the cord of the other, and ask whether the rule repairs the joint. The true joint is known in both. (Only FlyWire's brain
is on this machine; access to the other two was not checked.)

**When is the connectome its own?** Written now, so that it is not decided afterwards:
1. *Made in life:* the share of the synapses that carry the behaviour which were made or changed in life. Undo them and
   the behaviour should fall.
2. *The body decides:* the same body from two starts, hybrid and random (E). If both end with similar wiring, the body
   shaped it. If they stay different and both work, the start still shows.
3. *The animals afterwards:* compare with mouse, rat and cat as a reading, never as a goal. A departure from the
   species is a finding and not a fault (Kris, 2026-12-12).

**Order:** blur the fly; join two flies; mouse and rat with the cat's walking; then its own.

## 8. Sources, and how each was read

1. Dorkenwald, Wanner, Collman 2026, *Sci Adv*, doi:10.1126/sciadv.aeg8814. Mouse and outlook sections.
2. da Costa et al. 2026, *Sci Adv*, doi:10.1126/sciadv.aej6508. Full text.
3. Oh et al. 2014, *Nature* 508:207. Data only, as hosted by NeuroData.
4. Swanson, Hahn, Sporns 2025, *PNAS*, doi:10.1073/pnas.2519768122. Passages. A 2026 paper adds the peripheral
   nerves, 924 regions (doi:10.1073/pnas.2620995123, abstract). **Tables not opened:** the download failed and the
   authors' sheets ask for a Google login.
5. Scannell, Blakemore, Young 1995, *J Neurosci*, doi:10.1523/JNEUROSCI.15-02-01463.1995. Abstract, and the data as
   redistributed after de Reus and van den Heuvel 2013.
6. Scannell et al. 1999, *Cereb Cortex*, doi:10.1093/cercor/9.3.277. Abstract.
7. Binzegger, Douglas, Martin 2004, *J Neurosci*, doi:10.1523/JNEUROSCI.1400-04.2004. Abstract.
8. State of Brain Emulation Report 2025, arXiv:2510.15745. Mouse section.
9. Xiang et al. 2026, bioRxiv, doi:10.64898/2026.09.27.754691. Abstract, preprint.
10. Enander, Loeb, Jörntell 2022, *J Neurophysiol*, doi:10.1152/jn.00054.2022. Abstract.
11. Petersson et al. 2003, *Nature*, doi:10.1038/nature01719. Abstract.
12. Yu et al. 2026, arXiv:2612.27285. Abstract and passages, preprint.
13. An 2026, bioRxiv, doi:10.64898/2026.09.19.752860. Abstract and passages, preprint by a single author.
14. Beiran, Litwin-Kumar 2025, *Nat Neurosci*, doi:10.1038/s41593-025-02080-4. Abstract.
15. Hoy, Bishop, Niell 2019, *Curr Biol*, doi:10.1016/j.cub.2019.10.017. Abstract.
16. MIMIC-MJX 2025, arXiv:2511.20532. Search excerpt only.
17. The Neurome Project, sites.google.com/view/the-neurome-project. Home page.
18. Rybak et al. 2024, *eLife*, doi:10.7554/eLife.98841. Abstract.
19. Yad, Nabila 2026, arXiv:2610.29205. Abstract and passages, preprint.

Neuron counts of mouse and cat, and the mouse's cortical synapses, are those already in docs/RESEARCH_SCALE.md. L-numbers
are in docs/loops/plasticidad on the branch `loop/plasticidad/lazo-cerrado`.

**Not found, which is not proof of absence:** a new tracer map of the cat after the 1990s collations (a 2024
study compares connectomes of deaf and hearing cats, doi:10.1016/j.neuroimage.2024.120554, title only); a mouse volume of colliculus or motor brainstem;
anyone who has blurred a complete connectome to a mammal's resolution and asked whether a body can be learned from it.
