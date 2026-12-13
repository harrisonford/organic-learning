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
