# Sim-to-sim: the same head between MuJoCo and Isaac Sim

Kris, 2026-12-12: use MuJoCo and Isaac Sim both; transfer between two simulators is a validation before any
real robot. This file holds what is run for it, each step stated before its read.

## 1. What the two rooms share and what they do not (2026-12-13 09:28)

- *The same in both*: the room's plan, the furniture and the voices' places (one seed gives one room in both);
  the sound at the two ears and the head's own movement (the eye in its orbit, the neck, their speeds) are our
  code in both (organic/sim_room.py; `IsaacRoom` is built on it). Neither engine's physics moves the head yet.
- *Different*: the picture. MuJoCo's renderer and Isaac Sim's (RTX) light the room, shade its materials and
  draw the people differently; the picture is what the eye's map, the model of the eye's own movement and
  the steadying reflex learned from.
- So today's sim-to-sim is a transfer **of sight between two renderers**; the dark rows can only check the
  examination. A transfer of the body (two physics engines moving the neck, with their own delays and
  friction) needs the neck's joint in each engine: later, and said here so it is not taken as done.
- *Already had* (docs/PAPER_DATA_V2.md, 2026-12-07): three lives *lived* in the room Isaac draws scored as lives
  in MuJoCo's (dark 0.37, 0.40, 0.47 against controls 0.10, 0.11, 0.09). That is the same rules learning in
  another renderer, not a head carried from one to the other.

## 2. Adults raised in MuJoCo, examined in Isaac (stated 09:28, before any is run)

The ten kept adults of the pain-on standard life (`std5_s110..119_adult`, raised in MuJoCo's room), learning
off, the standard examination in their own examination rooms as each engine draws them
(experiments/sim2sim_exam.py; rows out/bench/orient_sim2sim.jsonl; MuJoCo side `organic-s2s-mujoco`, Isaac side
`organic-s2s-isaac`, one instance, started by `organic-s2s-go` when 9.5 GB are available).
*Stated:*
1. *The check*: examined in MuJoCo by this script each adult gives its life's own numbers (both senses, ears
   off, camera dark, control) to 0.01. If not, nothing after is read.
2. *Dark and its control in Isaac*: as in MuJoCo to 0.02 in ten of ten (the sound is the same code).
3. *Both senses in Isaac*: 0.30 or more in at least eight of ten, and within 0.08 of the adult's MuJoCo score
   in at least seven. I expect sight to carry: what stands out to the eye is change, not a material.
4. *Ears off (sight alone) in Isaac*: within 0.05 of the adult's MuJoCo score (0.13 to 0.19) in at least seven
   of ten. This is the row where a renderer shows: if it falls to the level of a newborn's (about 0.10) in
   most, sight learned in one renderer does not carry to the other, and that is the result.
5. Read: the eye's map slope and the reflex's slope as measured in Isaac's pictures, the height error.
The reverse (adults raised in Isaac, examined in MuJoCo) needs Isaac lives kept, three hours each, one at a
time: stated after this read.
