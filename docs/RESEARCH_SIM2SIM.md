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

### The check in MuJoCo, read (18:03; ten adults, 40 rows; out/tmp/read_s2s_mj.py)

- *Camera dark and its control*: the life's own number in **20 rows of 20**, to the third decimal.
- *With the camera on* (both senses, ears off): the life's own number in 15 rows of 20; the other five differ by
  0.001 (adult 119, both senses), 0.002 (112, both senses), 0.005 (115, ears off), 0.009 (118, ears off) and
  **0.015 (111, both senses: 0.381 against the life's 0.396)**.
- So statement 1 (every row to 0.01) **fails in one row of 40**, and by its own words nothing after is read until
  this is settled. What the rows say about the cause: the examination copies the kept adult afresh for each
  room and the dark rows repeat exactly, so the head, the sound and the room's plan are the same; what differs
  is in the picture. Either MuJoCo's renderer does not draw the same picture bit for bit from one process to
  another (the lives drew theirs beside eighteen others, the check beside others again), or the life's process
  carried something into its pictures that a fresh process does not.

*The repeat, stated before it is run* (`organic-s2s-rep`, out/tmp/s2s_rep.sh: the same script on adult 111 twice
more, each a fresh process; rows to out/bench/orient_sim2sim_repeat.jsonl, apart from the rows that are read):
- If the two repeats differ from each other or from the first check's 0.381 in the rows with the camera on, the
  picture is not repeatable run to run, the dark rows are what a check can hold to the third decimal, and
  statement 1 is re-read as: dark rows equal, lit rows within the spread the repeats show (I expect this, and
  a spread of 0.02 or less).
- If both give 0.381 again, a fresh process is repeatable and it is the life's process that differed: then the
  cause is looked for in what a life's process carries to its examination (the renderer's state after an hour
  of pictures), before Isaac's rows are read.
- Either way the dark rows must come out as before (0.374, 0.050); if they do not, the examination itself is
  not repeatable and that is found first.
The Isaac side may run meanwhile (it waits for memory); its rows are not read before this is settled.

*A direct look at the first cause (18:07; out/tmp/render_repeat.py):* three fresh processes drew the same 200 steps
of a fixed head path in adult 111's first examination room; the pictures the room hands to the eye are **the
same bit for bit in all three**. So the room's renderer repeats from process to process and the first cause as
I wrote it is out. What is left for a difference only with the camera on: arithmetic on the picture that is
not bit-repeatable from process to process (sums over large arrays whose order depends on where the array
lies in memory), a last-digit difference that on rare steps tips a choice (a saccade begun or not) after which
the two examinations part; or something the life's process carried. The repeat separates the two as stated:
repeats that differ among themselves say the first, repeats equal to each other say the second.

*The repeat's first pass and two more looks (18:44).* Adult 111 in a second fresh process: 0.381, 0.141, 0.374,
the first check's numbers again (the second pass is running). So **a fresh process repeats itself and the
life's own process gave the other number** (0.396): the second branch of the statement. Looked for since:
(i) the room's pictures after the process has made and drawn four other rooms: the same bit for bit
(out/tmp/render_repeat2.py); (ii) a living head's copy against its kept copy (a head built as the standard
life builds it, three minutes lived; out/tmp/pickle_vs_live.py): no difference found in what they hold, and
stepped side by side in two rooms of one seed they go the same way to the last digit for a whole
two-minute examination, lit and dark. So the kept head is the living head, and the pictures are the pictures.
*Not found yet.* What is left is something that makes a lit examination depend, rarely (5 rows of 20, each
row eight runs of two minutes), on what its process did before. One more look, stated: `organic-s2s-thrice`
(out/tmp/s2s_thrice.py, after the repeat ends) examines adult 111 with both senses three times in one
process, with other rooms drawn and memory taken in between. Three equal numbers (0.381): the life's
difference is not found by me and is left open under its bound. Numbers that differ: a lit examination
depends on its process's history, by arithmetic or by something kept, and the next step is to find which.
*What the check is for, re-read before any Isaac row exists:* statements 2 to 4 set an adult's score in Isaac
beside **this script's own MuJoCo row** for the same adult, not beside the life's log; the script repeats
itself to the third decimal in fresh processes, so those comparisons stand on rows that repeat. The check
against the lives says the script examines as the life does to 0.015 at worst (0.000 in 35 rows of 40), which
is far inside the 0.05 and 0.08 of statements 3 and 4. So the Isaac rows will be read when they come, against
the script's MuJoCo rows, and statement 1 is recorded as failed in one row of 40 with its cause open.

*The repeat whole and the in-process look (20:03).* Adult 111's two fresh passes give the first check's four numbers
again, row for row (0.381, 0.141, 0.374, 0.050): **a fresh process repeats itself to the third decimal.** In one
process, examined with both senses, with other rooms drawn and memory taken in between: 0.381 and 0.381 (the
third pass is ending as this is written). So nothing I could vary moves the script's number, and the life's
0.396 is its own: **the cause is not found.** One thing on record that fits and that today's looks did not
reproduce: the paper's section 7, item 3 (2026-12-05) found the GPU's renderer drawing the same state
differently on 0.7 % of steps, a few pixels at a small moving shape; today five processes drew the same
pictures bit for bit, so if it is that, it comes and goes with something I have not found (what else the GPU
is doing at that moment is the first suspect; a life's examination follows an hour of its own rendering beside
nineteen other lives). Left open, with its bound: the script against the lives, 35 rows of 40 equal, the rest
within 0.015; the script against itself, equal. Isaac's rows are read against the script's MuJoCo rows.

*The third pass (read 21:04).* 0.381 a third time (out/tmp/s2s_thrice.log: three examinations of adult 111 with
both senses in one process, every reading of the three the same to the last digit shown). The statement's
first branch: three equal numbers, so the life's difference is not found by me and stays open under its bound.

*A pair of runs that shows it (00:44, 2026-12-14; met while checking another build: docs/RESEARCH_NEUROGENESIS.md,
"The build's check, read whole").* The same file, the same seed, a growing head living four minutes, in
separate processes on the machine as it is tonight (forty processes on one GPU): the births and every
site's points come out the same, **the values that hang on the picture's fine values do not** (the sum of the
progenitors' drive 9.680669 in one run, 9.692671 in another; the eye's map and, in one pair, the sound's
weights differ too). In another pair of processes the same evening every number was equal to the last digit.
So two processes of this code are not always the same run, and a learning head carries the difference
forward: enough to move a lit examination's score in the third decimal (the life's 0.396 against the
script's 0.381 is larger than anything shown here and stays open, with this as its first shown mechanism).
Whether it is the GPU's drawing or an order of iteration in our own code is asked by one more pair with
Python's hash seed fixed (out/tmp/sheet_check5.log).

### Isaac's rows begin (2026-12-15 12:51; `organic-s2s-isaac` started 11:31; out/tmp/read_s2s_isaac.py; read at ten)

Adult 110, Isaac against the script's MuJoCo row: both senses 0.387 / 0.392, ears off 0.157 / 0.151, camera dark
0.364 / 0.364, control 0.063 / 0.063; eye map slope 1.01 / 1.01, reflex 0.92 / 0.92, height error 10.9 / 10.2
degrees. 76,800 pictures, the GPU at 62 C at its hottest, no wait. About an hour a head: the ten whole near 21:30.

### Five adults, not ten (Kris, 2026-12-15 17:16: "podemos hacer 5 cabezas para isaac sim nomas, sobretodo si es consistente")

The examination ends after its fifth adult (std5_s114, now running): `organic-isaac-stop5` (out/tmp/isaac_stop5.sh)
stops `organic-s2s-isaac` by name once s114's last line is written. *Section 2's statements set for five, before
s114 is read* (the proportions kept, rounded to the stricter side): (2) dark and control within 0.02 of the MuJoCo
row in five of five; (3) both senses 0.30 or more in at least four of five, and within 0.08 of the MuJoCo row in at
least four of five; (4) ears off within 0.05 in at least four of five. Four adults are whole and meet all four
(read on the way, not counted until five). The reverse direction (adults raised in Isaac, examined in MuJoCo) is
left out of paper 1 (said in its limits).

### Section 2 read on five adults (18:24, 2026-12-15; out/tmp/read_s2s_isaac.py; Isaac stopped by name at 18:17 after s114)

| adult | both senses, Isaac / MuJoCo | ears off | camera dark | control | height error (both), deg | GPU hottest |
|---|---|---|---|---|---|---|
| std5_s110 | 0.387 / 0.392 | 0.157 / 0.151 | 0.364 / 0.364 | 0.063 / 0.063 | 10.9 / 10.2 | 62 C |
| std5_s111 | 0.367 / 0.381 | 0.187 / 0.141 | 0.374 / 0.374 | 0.050 / 0.050 | 9.9 / 7.0 | 59 C |
| std5_s112 | 0.457 / 0.456 | 0.152 / 0.167 | 0.447 / 0.447 | 0.062 / 0.062 | 11.7 / 8.9 | 59 C |
| std5_s113 | 0.450 / 0.468 | 0.143 / 0.145 | 0.427 / 0.427 | 0.079 / 0.079 | 14.2 / 14.5 | 60 C |
| std5_s114 | 0.390 / 0.406 | 0.168 / 0.181 | 0.374 / 0.374 | 0.098 / 0.098 | 9.3 / 7.6 | 63 C |

- (2) dark and control to 0.02 in five of five: **holds** (equal to the third decimal: only the picture differs).
- (3) both senses 0.30 or more in four of five, within 0.08 in four of five: **holds, five of five** (at most 0.018
  apart; lower in Isaac in four of five).
- (4) ears off within 0.05 in four of five: **holds, five of five** (at most 0.046, s111; the others within 0.016).
- (5) read: the eye map's slope is read from the head's weights and cannot differ (1.01 to 1.05 both); the reflex's
  slope is the same to two decimals (0.83 to 0.98); the gaze's height error with both senses is larger in Isaac in
  four of five (by 0.7 to 2.9 degrees). 76,800 pictures an adult; the GPU never above 63 C and never waited.
The sixth process (s115) had started and written no row when it was stopped; its log removed. Into the paper's
paragraph "From one simulator to the other" and the generalisation table.
