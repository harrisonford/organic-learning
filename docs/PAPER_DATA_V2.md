# The paper's data, run again on the standard head of 2026-12-06

Kris, 2026-12-06: the head with the build-up over the saccade's latency (`sac_sum` 1, the default since
06:57) is the standard head, and every number of the paper is run again on it. A seed does not repeat a life,
so anything compared is run side by side. This file lists what the paper holds, how each set is run, and its
state; results go to docs/EXPERIMENT_ORIENTING.md as they are read, and what may be said to docs/PUBLISH.md.
The first draft's numbers (the head through 2026-12-05) stay in the record and are reproduced with SAC_SUM=0.

| set (paper section) | how | lives | state |
|---|---|---|---|
| the standard life: both senses, ears off, dark, control (3) | `HEAD_CENTRED=0 KEEP=1` experiments/orient_gaze.py | 6 | 3 read (0.32, 0.36, 0.36 dark; sacsum_s0..2); 3 more to run |
| the life's curve in the dark (3) | `CURVE=...` at the ages of the first draft | 3 to 240 min, 6 to 120 | to run |
| ears swapped, to 120 minutes (3) | `SWAP_AGES=10,30,60,120` | 4 | to run |
| raised blind, raised deaf (3) | `RAISED=...` | 3 each | to run |
| six bodies never met (3) | `BODIES=all` | 3 | to run |
| one ear plugged, with and without timing cells (new) | `BODIES="one ear plugged" BODY_AGES=10,30,60,120`, `EARS=owl` | 3 each | to run on the new head (six lives exist on the old) |
| another renderer (3) | `ROOM=isaac`, one instance at a time | 3 | to run |
| recordings of real rooms (3) | experiments/orient_real*.py | 3 | to run |
| the reflex by elevation (3) | the elevation field | 3 | to run |
| sizes, 64 to 6,004 units (5) | `GRID`, `N_DIR` | 3 a size, 13 sizes | to run (the largest takes hours) |
| typical controllers and the oracle (3) | experiments/orient_baselines.py | 3 seeds | unchanged (they do not use the head) |
| the gap crossed: hearing and body (3) | experiments/orient_gap.py on kept adults | 3 | to run; the text changes (the body's part is the price of saccades, 2026-12-06 05:40) |
| heads put into the trapping state (6) | experiments/orient_gaze_escape.py | 6 | to run |
| the film and its charts | experiments/orient_film_*.py | | after the numbers |

Order: the standard life and the swap first (they carry the abstract), then the curve, the bodies and the
raised lives, then the renderer and the real rooms, then the sizes.

**2026-12-06 08:41.** Two forms of the standard head are carried through the first sets until Kris says which
is the paper's: the sound's map where the eye looks (`HEAD_CENTRED=0`: nothing given about the eye's place;
0.32-0.36 in the dark, three lives) and in the head's coordinates (`HEAD_CENTRED=1`: the shift by the eye's
place given; 0.37-0.44, three lives, the classical controller's level). Running for the first: `organic-v2-swap-s3..6`
(the standard life and the swap). Read for the second: v2levelsHC_s0..2 (the standard life); its swap is to
run. Human ears only (levels; the mammalian timing code where timing is wanted): no owl settings.

**2026-12-06 08:55, Kris: the standard head is the one more faithful to the primate.** `HEAD_CENTRED=1` (the
default of experiments/orient_gaze.py), `SAC_SUM` 1 (default), levels. State of the sets on it:

| set | state |
|---|---|
| the standard life | 3 read (v2levelsHC_s0..2: dark 0.37, 0.44, 0.39; control 0.09, 0.09, 0.14; both senses 0.39, 0.44, 0.40); 4 running (std_s3..6) |
| ears swapped to 120 minutes | 4 running (std_s3..6) |
| the same two sets with the map where the eye looks (nothing given) | standard life 3 read (sacsum_s0..2); with the swap 4 running (v2_s3..6) |
| the plug with mammalian timing and with levels (map where the eye looks) | 6 running (v2plugM, v2plugL); to be run on the standard head after |
| everything else in the first table | to run, on the standard head only |

**2026-12-06 11:34.** Read on the standard head: seven standard lives (dark 0.37-0.44, mean 0.40; controls
0.09-0.14) and the swap on four (all back at the 120-minute examination, 0.30-0.41; later than on the
comparison head). Read on the comparison head: the swap (four of four by 120 minutes) and the plug with a
person's ears. **Mind the ladder's reordering of 11:30** (docs/RESEARCH_LADDER_PREY.md): the first rung becomes
prey and hunger; what of this table is still to be run for people who talk is decided after the prey world's
first lives, since the same sets (the standard life by sense, the swap, the plug, the bodies, the sizes) are
the ones to run there.

**2026-12-06 19:00. The standard head changed twice today, and the sets are run on the last form.** (1) 14:41:
two inborn reflexes of posture (a saccade with no reason to go up or down goes to the orbit's middle in
height; the neck's tilt returns to level), after the external review's first point: the gaze's height error
was 21-50 degrees and is 8-14 with them, the bearing unchanged in paired lives. (2) 18:59: each site of the
eye's map reads its field at 3 x 3 points pooled by the largest instead of one point (found by
experiments/orient_eye_exam.py; docs/RESEARCH_LADDER_PREY.md sections 25-26), the bearing among people
unchanged in paired lives, prey caught by sight alone up from 0.9 to 1.3 a minute. **Every result in the
tables above is from the head before these two and is kept as the record of that head; none is carried into
the paper without its set run again.** With every bearing the height error is reported.

| set | state on the standard head of 18:59 |
|---|---|
| the standard life (people), by sense, with the control | **7 read** (std3f_s6..8, std4_s10..13): dark 0.41, 0.33, 0.38, 0.44, 0.35, 0.40, 0.38 (mean 0.38); both senses 0.32-0.45; control 0.05-0.10; height error in the dark 9-13 degrees; by sight alone (ears off) 0.11-0.19 |
| ears swapped to 120 minutes | **4 read** (std4_s10..13): at once 0.01-0.03; after 10 and 30 min 0.01-0.02; after 60 min 0.19, 0.32, 0.36, 0.25; after 120 min 0.40, 0.38, 0.40, 0.41: back in four of four by 120 minutes, none by 30 |
| ears swapped, the rooms counterbalanced, and the wires put back (the external review of 2026-12-06) | experiments/orient_swap_rooms.py on copies of the four kept adults (std4_s10..13), in the dark, the 120 minutes with swapped ears lived three ways: the four rooms *as before* (the life script's order), *reversed*, and *one room* never left; examined at once and after 10, 30, 60, 120 minutes; then the wires put back: examined at once and after 30 minutes more in a room not lived before (out/bench/orient_swap_rooms.jsonl). Written 09:29, before any reading (to start when memory is free). *Stated before*: (1) back by 120 minutes (0.30 or above) in at least three of four adults in each of the three orders (the lives: 0.38 to 0.41, four of four); (2) the order of the rooms does not set the pace: the mean of the four at 60 minutes within 0.08 between *as before* and *reversed* (the lives: 0.19, 0.32, 0.36, 0.25); (3) with the wires put back, at once under 0.10 in four of four (the map was learned over, not kept beside a new one: the gaze goes the other way, as at once after the swap, 0.01 to 0.03); (4) and after 30 minutes with its own ears still under 0.20 in at least three of four (no saving: the way back takes as long as the way there, where none was back by 30). No statement for *one room* against the others at 60 minutes. **Two adults of four read (14:11; s12 and s13 to run).** Bearing in the dark, before / at once / after 10 / 30 / 60 / 120 minutes swapped / wires back at once / 30 minutes later. *s10*: as before 0.44 / 0.01 / 0.01 / 0.02 / 0.25 / 0.41 / 0.02 / 0.01; reversed 0.44 / 0.01 / 0.02 / 0.02 / 0.03 / 0.34 / 0.02 / 0.01; one room 0.44 / 0.01 / 0.01 / 0.02 / 0.02 / 0.38 / 0.02 / 0.01. *s11*: as before 0.35 / 0.02 / 0.02 / 0.02 / 0.13 / 0.38 / 0.04 / 0.02; reversed 0.35 / 0.02 / 0.01 / 0.02 / 0.14 / 0.38 / 0.01 / 0.02; one room 0.35 / 0.02 / 0.01 / 0.03 / 0.25 / 0.37 / 0.02 / 0.01. Against the statements, so far: (1) back by 120 minutes in every order, both adults (0.34 to 0.41); (3) with the wires put back, at once 0.01 to 0.04 in six of six: the gaze goes the other way again; (4) and 30 minutes later still 0.01 to 0.02 in six of six: no saving, the old map is not kept. (2) is not yet readable and is going against me: at 60 minutes the two adults' mean is 0.19 as before and 0.08 reversed. But the 60-minute reading is not steady within one adult and one order either: the lives read 0.19 and 0.32 for these two adults and their copies in the same order 0.25 and 0.13. What can be said already: **by 30 minutes none is back and by 120 all are, whatever the rooms and their order; where in between a head is found back is that run's own chance, not the room's** (the review's point is met for the ends and not for the middle). **The third adult read (18:00).** *s12*: as before 0.40 / 0.01 / 0.01 / 0.03 / 0.34 / 0.41 / 0.02 / 0.01; reversed 0.40 / 0.01 / 0.01 / 0.09 / 0.39 / 0.40 / 0.02 / 0.02; one room 0.40 / 0.01 / 0.01 / 0.02 / 0.32 / 0.38 / 0.01 / 0.01. Three adults of four: (1) back by 120 minutes in nine runs of nine (0.34 to 0.41); (3) wires put back, at once 0.01 to 0.04 in nine of nine; (4) 30 minutes later 0.01 to 0.02 in nine of nine. (2), the mean at 60 minutes: as before 0.24, reversed 0.19, one room 0.20 over the three adults: within 0.08 so far (the fourth adult, s13, started at this time). **The fourth adult read (21:26); the set is whole.** *s13*: as before 0.38 / 0.03 / 0.03 / 0.02 / 0.33 / 0.41 / 0.01 / 0.01; reversed 0.38 / 0.03 / 0.04 / 0.05 / 0.34 / 0.41 / 0.01 / 0.02; one room 0.38 / 0.03 / 0.02 / 0.06 / 0.38 / 0.43 / 0.01 / 0.02. **All four statements hold on four adults**: (1) back by 120 minutes in twelve runs of twelve (0.34 to 0.43); (2) the mean at 60 minutes 0.26 as before and 0.22 reversed (0.23 in one room): within 0.08; (3) with the wires put back, 0.01 to 0.04 at once, twelve of twelve; (4) and 0.01 to 0.02 thirty minutes later, twelve of twelve. The order of the rooms lived in does not set when a head is found back, and nothing of the old map is kept |
| prey, half buzzing, by sense, with the control | 3 read (prey3f_s6..8: both senses 1.44-2.62 a minute, ears off 1.06-1.56, dark 0.81-0.94, control 0.25-0.31) |
| prey with a store and hunger, the range learned | 3 read (store3_s10..12: 2.00-2.38 a minute, never empty, the store full and the range at its stop: the world is too rich for this head, docs/RESEARCH_LADDER_PREY.md section 29); run again in a poorer world (a prey worth 0.025), under two rules and two prey speeds with the lead: **12 read** (rule*_sp*_s40..42, docs/RESEARCH_LADDER_PREY.md section 35 read): hold-slow never empty (store 0.71-1.00), hold-fast ends empty (8-26 minutes empty), strike always full; the range leaves its stop only under hold among fast prey (16.7-21.5 against 24) |
| the typical controllers among prey | read (experiments/orient_baselines_prey.py; they do not use the head) |
| raised blind | **3 read** (blind4_s30..32): in the dark 0.08, 0.09, 0.08, the same as with the ears in another room, and not one saccade called by sound; with both senses as adults 0.09-0.17. A head that never saw does not turn to a voice |
| raised deaf | **3 read** (deaf4_s30..32): in the dark 0.06, 0.09, 0.12, the control's level, no saccade called by sound; by sight 0.14-0.19 |
| the life's curve in the dark, to 120 minutes of the ears' life | **3 read** (curve4_s30..32), bearing in the dark at 0, 2, 5, 10, 15, 20, 30, 45, 60, 90, 120 min, mean of three: 0.09, 0.17, 0.31, 0.31, 0.37, 0.39, 0.41, 0.44, 0.41, 0.42, 0.42 (the three at 120: 0.34, 0.42, 0.49); the control at the end 0.09, 0.09, 0.07. Most of it is there by 5 minutes (0.30-0.32 in three of three; at 2 minutes two of three have left the control's level), it rises to about 20-45 minutes and is flat after; height error 10-13 degrees from 2 minutes on |
| ten bodies never met, each to 60 minutes | **3 read** (bodies4_s30..32; out/tmp/read_bodies.py), bearing in the dark; before: 0.35, 0.42, 0.46 (control 0.10, 0.10, 0.08). Mean of three at once / after 10 / 30 / 60 minutes: eye half as strong 0.32 / 0.43 / 0.42 / 0.42; eye half again as strong 0.40 / 0.40 / 0.43 / 0.42; neck half as strong 0.34 / 0.43 / 0.44 / 0.43; neck half again as strong 0.42 / 0.44 / 0.42 / 0.41; neck sluggish 0.40 / 0.42 / 0.41 / 0.42; neck three times heavier 0.41 / 0.43 / 0.41 / 0.43; orbit narrower 0.38 / 0.38 / 0.37 / 0.39; ears half again as far apart 0.43 / 0.42 / 0.41 / 0.42; a magnifying lens 0.41 / 0.40 / 0.40 / 0.40; one ear plugged (levels alone) 0.08 / 0.16 / 0.20 / 0.26 (the three: 0.18, 0.18, 0.41). **Nine of ten are absorbed**: only a weaker eye and a weaker neck cost anything at once (0.32, 0.34) and both are back by 10 minutes in three of three; the narrower orbit stays 0.02-0.04 under; the plug with levels alone is the one not absorbed in an hour (see its own row). Height error 5-12 degrees throughout |
| one ear plugged, to 120 minutes, with levels alone and with the mammal's timing cells | **3 read each** (plug4_levels_s30..32, plug4_mammal_s30..32), bearing in the dark before; at once; after 10, 30, 60, 120 min. *Levels alone*: 0.38, 0.42, 0.46; at once 0.10, 0.08, 0.07 (the control's level); then 0.14, 0.10, 0.18; 0.11, 0.12, 0.13; 0.12, 0.17, 0.38; 0.18, 0.28, 0.41: back in one life of three by 120 minutes. *With timing cells*: 0.37, 0.39, 0.48; at once 0.13, 0.10, 0.07; then 0.23, 0.36, 0.40; 0.32, 0.34, 0.41; 0.34, 0.38, 0.44; 0.37, 0.39, 0.45: back in three of three, most of it by 10 minutes. The share of the map's weight on the cells of level goes from 0.63-0.65 to 0.21-0.22 in the three: the map moves onto the cue the plug left whole. *Against what was stated*: **fails**: at once the loss is the same with and without timing cells (both at the control's level); what the timing cells give is the way back. Still owed (external review): the timing cells silenced, with a matched control |
| the plug with one set of the ears' cells silenced (the external review of 2026-12-06) | experiments/orient_plug_silenced.py (run from out/tmp/probe_plugsil.py) on copies of the three adults raised with timing cells (plug4_mammal_s30..32), in the dark: whole; the 32 timing cells silenced (their synapses onto the sound's map set to nil in the copy); the 32 cells of level silenced; a random half of all the cells silenced (32, both kinds); at three stages: before the plug, at once after it, after 60 minutes lived with it (a room not lived before). Running since 08:29 (`organic-plugsil-s30..32`, out/tmp/tick0845.sh; logs probe_plugsil_s3*.log, out/bench/probe_plugsil.jsonl; about an hour). *Stated before*: (1) before the plug, silencing the timing cells costs less than silencing the cells of level, in three of three (the map rests 0.63 to 0.65 on the cells of level); (2) after 60 minutes with the plug, silencing the timing cells costs more than silencing the random half, in three of three (the adapted head leans on timing); (3) and with the timing cells silenced it still stays at 0.15 or above in at least two of three (in the lives the cells of level alone still read the map at r 0.45). *Seen before stating, in a three-second smoke run of one adult, so not a prediction*: at once after the plug the head with its cells of level silenced read higher than whole. *What silencing is here*: the weights from those cells to the map are nil and the map's columns are normalised again over what is left, so the amount of drive is partly made up; the share of the map's weight silenced is reported with each reading. **The first two stages read (2026-12-07 09:27; the 60 minutes are still being lived).** Bearing in the dark, by adult (s30, s31, s32). *Before the plug*: whole 0.37, 0.39, 0.48; timing cells silenced (0.36 to 0.38 of the map's weight) 0.35, 0.39, 0.46; cells of level silenced (0.63 to 0.65) 0.25, 0.28, 0.37; a random half silenced (0.45, 0.72, 0.43 of the weight) 0.35, 0.29, 0.45. Statement (1) **holds, three of three**: silencing timing costs 0.02, 0.00, 0.02; silencing level 0.12, 0.12, 0.11. Either set alone still orients: the two codes are redundant in the unplugged adult. *At once after the plug*: whole 0.10, 0.09, 0.07 (the control's level); timing cells silenced 0.09, 0.08, 0.07; **cells of level silenced 0.26, 0.28, 0.35, what the same copies read before the plug**; a random half silenced 0.10, 0.11, 0.09. So the plug breaks the cells of level only; the timing cells still point right at once, and the whole head does not follow them because the map rests more on level. What the head must do to adapt is then to lean off the plugged code, not to learn timing anew (a reading, to be tested by statement 2). The saccades called by sound stay at 1.5 to 1.6 a second in every reading: the head turns as often, it lands elsewhere. **The last stage read (10:13), after 60 minutes lived with the plug.** Whole 0.34, 0.40, 0.44 (back, as in the lives); timing cells silenced (now 0.86, 0.82, 0.72 of the map's weight) 0.24, 0.24, 0.40; cells of level silenced (0.14, 0.18, 0.28) 0.26, 0.34, 0.39; a random half silenced (0.52, 0.68, 0.47) 0.29, 0.33, 0.40. Statement (2) **fails as stated** (three of three): silencing timing costs 0.09, 0.16, 0.04 and the random half 0.05, 0.07, 0.04: more in two adults, the same in the third. Statement (3) **holds**, three of three (0.24, 0.24, 0.40 with the timing cells silenced). What it says: the adapted head leans on timing (its map's weight is there, and silencing timing costs most in two of three), **and the cells of level have also been taught again under the plug**: alone they now read 0.24, 0.24, 0.40 where at once after the plug they read 0.09, 0.08, 0.07. My reading of the first stages (that adapting is only leaning off the plugged code) is therefore half right: both happen. To be set beside it: lives with levels alone are back in one of three by 120 minutes, so the cells of level are taught again faster in a head that also has timing cells; why is not read (a guess, not tested: with the timing cells calling the saccades the gaze lands on the talker, and sight then teaches both sets at the right place). The saccades called by sound stay 1.5 to 1.6 a second in every reading |
| the reflex by elevation | 3 lives with the reflex's weights in five sets by the gaze's elevation (`FIELD=5`) and 3 without, side by side, the same seeds (field4_on_s50..52, field4_off_s50..52; out/tmp/tick0930.sh; logs orient_gaze_field4_*.log), started 09:27. The option is off in the standard head. *Stated before*: (1) in the dark above twice its control in three of three, in both groups; (2) the two groups' means in the dark within 0.05 of each other (the earlier head: 0.29 and 0.29, six lives each); (3) read from the kept adults, the reflex's set for the gaze 60 degrees up stays under 0.2 of the whole in three of three (the earlier head: 0.0 to 0.13: the gaze is hardly ever there to teach it), and the set at level is at 0.5 or above. **Read 10:48.** Camera dark / control, by life: *with the five sets* 0.40 / 0.10, 0.41 / 0.10, 0.25 / 0.08 (mean 0.35); *without* 0.45 / 0.09, 0.39 / 0.11, 0.39 / 0.07 (mean 0.41). Statement (1) **holds** (above twice the control in three of three, both groups). Statement (2) **fails, narrowly**: the means differ by 0.059, not within 0.05, by one life of the three with the sets (0.25); three lives a side cannot tell a cost from that life's own chance, and nothing here says the sets help the bearing. Statement (3) **fails in its first part, and what is read is better than stated**: the sets, as shares of the neck's turn, at 60 down / 30 down / level / 30 up / 60 up: 0.42, 0.93, 0.99, 0.93, 0.38; 0.48, 0.90, 1.04, 0.77, 0.40; 0.40, 0.85, 1.12, 0.77, 0.44. The cosine of the elevation gives 0.50, 0.87, 1.00, 0.87, 0.50. On the earlier head the upper sets stayed near nil (the gaze was held at the tilt's stop under a plain ceiling); on this head, kept near level by its reflexes of posture, **the reflex is learned as the cosine on both sides**, three lives of three. The option stays off (no gain in bearing); the reading goes into the paper as what was learned |
| reaction times (Kris, 2026-12-07: the capacities of reaction) | experiments/orient_reaction.py on the four kept adults (std4_s10..13), the standard examination's rooms, learning off: for each onset of talk, seconds to the first saccade the map calls and seconds until the gaze is within 15 degrees of that talker while they still talk; both senses, camera dark, and the control with the ears in another room (out/bench/orient_reaction.jsonl). Written 19:24, before any reading. *Stated before*: (1) in the dark the first saccade comes at a median between 0.25 and 0.6 seconds after the onset (the latency is 0.2 seconds once a place stands out; a saccade under way must end first), in at least three adults of four; (2) in the dark the head reaches at least a third of the talkers it has to reach within two seconds, and the control under half as many, in at least three of four; (3) when it arrives, the median arrival is under 1.5 seconds, in at least three of four. The classical controller's times are to be read beside these after. **Read 20:11** (four adults, 184 to 194 onsets of talk each in sixteen minutes of examination; by adult s10, s11, s12, s13). *Camera dark*: the gaze is already on the talker at 27, 27, 42, 40 onsets; of the others it reaches 0.76, 0.57, 0.59, 0.62 while they still talk; the first saccade the map calls comes at a median of **0.15 seconds** (quartiles 0.15 to 0.19) in all four; the arrival, when it arrives, at a median of **1.05, 1.10, 1.10, 1.25 seconds** (quartiles about 0.25-0.64 and 2.0-2.3); reached within one second 0.34, 0.26, 0.27, 0.25 and within two **0.57, 0.39, 0.41, 0.42** of the talkers to reach. *The control, ears in another room*: reaches 0.18, 0.14, 0.16, 0.17; within two seconds 0.12, 0.06, 0.13, 0.12; its first saccade at a median of 0.32 to 0.40. *Both senses*: reaches 0.77, 0.60, 0.63, 0.60; median arrival 1.20, 1.35, 1.13, 1.45; within two seconds 0.54, 0.39, 0.44, 0.37. Against the statements: (1) **fails, on the fast side**: the median first saccade is 0.15 seconds, not 0.25 to 0.6: it is the saccade's own latency (four steps of gathering, read from the step after the onset) and nothing more, in four of four; (2) **holds**, four of four (over a third reached within two seconds; the control under half as many, in fact a seventh to a third); (3) **holds**, four of four (median arrival under 1.5 seconds). So: the head begins to turn within a fifth of a second of a voice, has its gaze on the speaker in about a second when it gets there, and gets there for four to six talkers in ten before they stop, three to five times the control. Not read: the classical controller's times in the same rooms (to be run beside these). **The classical controller in the same rooms (started 20:12: `organic-reaction-classical-s10..13`, experiments/orient_reaction_classical.py, out/tmp/tick2020.sh).** *Stated before*: it has no latency and an ideal body, so (a) its first movement comes sooner than the head's first saccade (a median of 0.10 seconds or under), in four of four; (b) it reaches more of the talkers within two seconds than the head in at least three rooms of four (its bearing is 0.45 against the head's 0.40); (c) but its median arrival is not shorter than the head's by more than 0.3 seconds, in at least three of four: its estimate is averaged over a quarter of a second and its eye is led by a neck that is as slow as the head's. **The classical controller read (20:45; the same rooms, camera dark; s10, s11, s12, s13).** Already on the talker at 34, 33, 45, 57 onsets; of the others it reaches 0.63, 0.49, 0.56, 0.64 (the head 0.76, 0.57, 0.59, 0.62); first movement at a median of 0.10, 0.05, 0.05, 0.10 seconds; arrival at a median of 1.08, 1.20, 1.00, 0.95 seconds (the head 1.05, 1.10, 1.10, 1.25); reached within two seconds 0.42, 0.35, 0.43, 0.39 (the head 0.57, 0.39, 0.41, 0.42); its control reaches 0.23, 0.15, 0.26, 0.20. (a) **holds** (it moves first, four of four); (b) **fails**: it reaches more talkers within two seconds than the head in one room of four, not three; (c) **holds** (its arrival is not shorter than the head's by more than 0.3 seconds in any room). **The head is as quick to a new voice as the classical controller with an ideal body**, and reaches as many or more of them before they stop. Where the controller is ahead is in staying: it is already on the next talker more often (33 to 57 onsets against 27 to 42) and its share of talk time is higher (0.45 against 0.40) |
| a floor on sight's own noise (`own_floor`), among people | **6 read (20:45)**: three lives with `OWN_FLOOR=4` from birth and three without, side by side (floor4_on_s60..62, floor4_off_s60..62). Camera dark / control: with the floor 0.39 / 0.10, 0.35 / 0.08, 0.37 / 0.10 (mean 0.37); without 0.41 / 0.09, 0.43 / 0.10, 0.37 / 0.09 (mean 0.40); with both senses 0.38, 0.36, 0.39 and 0.40, 0.44, 0.37; ears off 0.15, 0.10, 0.16 and 0.16, 0.19, 0.19. Statement 3 of docs/RESEARCH_LADDER_PREY.md section 42 **holds** (the two groups' means within 0.05 in the dark and with both senses). The floor leaves the standard life as it is; it is an option, off in the standard head |
| a gate on the teacher (`teach_gate`): no lesson and no fading under a quality of picture | **read whole (02:57, 2026-12-08; docs/RESEARCH_LADDER_PREY.md sections 46 and "46 read")**. *At dusk* (copies of the three hunters, an hour at a light of 0.3; out/bench/orient_prey_senses_gate.jsonl): the eye's model of its own movements 0.92, 0.91, 0.92 with the gate; 0.69, 0.75, 0.80 without. *Put back in full light*: 1.75, 1.06, 2.56 caught a minute beside 1.88, 2.31, 2.12 for copies that never met dusk. *Among people* (gate4_on_s80..82 beside gate4_off_s80..82): camera dark / control 0.35 / 0.08, 0.44 / 0.07, 0.41 / 0.07 with the gate; 0.30 / 0.12, 0.42 / 0.08, 0.39 / 0.08 without; the eye's map 0.92, 0.96, 0.97 beside 0.95, 0.97, 0.92. All three statements hold (the second in two of three). An option, off in the standard head |
| depth: a second route from the ears to the map through 64 units between (`SCAFFOLD=64`; Kris, 2026-12-07: what each knob does) | **read whole (03:58, 2026-12-08; docs/RESEARCH_DEPTH.md D21)**: 3 lives with the route and 3 without, side by side (depth4_on_s90..92, depth4_off_s90..92). Camera dark / control: without 0.39 / 0.07, 0.41 / 0.08, 0.40 / 0.07; with 0.36 / 0.08, 0.29 / 0.08, 0.35 / 0.07. The same adults with the route through the units cut 0.35, 0.40, 0.36; with the direct route cut 0.20, 0.17, 0.17. The route's synapses onto the map, birth to end: 1,055 to 926, 1,062 to 846, 1,088 to 799. Its weight scaled (out/bench/orient_depth_scale.jsonl), x0 / x1/2 / x1 / x2 / rows shuffled: 0.40 / 0.37 / 0.36 / 0.31 / 0.34; 0.37 / 0.31 / 0.29 / 0.31 / 0.31; 0.35 / 0.32 / 0.35 / 0.31 / 0.33. Statements: (1) not above the lives without, as stated, but it costs 0.07 where 'within 0.05' was written; (2) and (3) hold. The scaffold could not be read on this head before 2026-12-08 (the head-centred read-out went around it): mended that day |
| pain: the joint felt, and the range where the neck begins to follow, learned (Kris, 2026-12-07: what each knob does) | 3 lives with the range learned (`RANGE=1`) and 3 with it fixed at 15 degrees (`JOINT=1`), side by side on the standard head as it stands (pain4_learned_s70..72, pain4_fixed_s70..72; out/tmp/tick2050.sh), started 20:45. On the head of 2026-12-06 10:33 (before the reflexes of posture and the nine-point sites): fatigued 0.00, 0.00, 0.02 of the time with the range learned against 0.21, 0.14, 0.07 fixed, the bearing 0.35-0.39 against 0.28-0.44, the range run to 23.8-24.0 (docs/RESEARCH_VALUE_AND_COST.md 6.7). *Stated before*: (1) in the dark the neck is fatigued under half as much with the range learned as with it fixed (group means); (2) the bearing in the dark within 0.05 between the groups' means; (3) the learned range ends above 20 degrees in three of three. **Read 21:59** (three lives a group, camera dark). *The range learned*: fatigued 0.01, 0.04, 0.00 of the time (mean 0.015), aching never, the neck's travel 627, 622, 570 degrees a minute, the bearing 0.44, 0.39, 0.35 (mean 0.39; control 0.07, 0.08, 0.07), the range at 24.0, 23.8, 23.3 degrees. *The range fixed at 15 degrees*: fatigued 0.12, 0.10, 0.16 (mean 0.13), aching 0.014, 0.014, 0.008, travel 736, 754, 812, the bearing 0.42, 0.42, 0.38 (mean 0.41; control 0.05, 0.10, 0.07). With both senses: fatigued 0.01, 0.04, 0.00 against 0.17, 0.18, 0.25. **All three statements hold**: the neck is fatigued a ninth as much with the range learned, the bearing is within 0.05 (0.39 against 0.41), and the range runs to 23 to 24 degrees in three of three. To be said with it: the range goes to the end of what it is allowed (24), so what is learned is 'use the eye as far as it reaches', and whether it would stop short of the end under a cost is not shown here (it does among fast prey under the rule of holding: 16.7 to 21.5, docs/RESEARCH_LADDER_PREY.md section 35) |
| heads put into the trapping state | **6 read** (out/bench/orient_gaze_escape_std4.log): every head leaves the stop 1.6 seconds after being put there and is never at it again (share of the time 0.00); the reflex, set to nil, is back at 0.70-0.99 of the whole turn after eight minutes. As stated. **For the paper: on the standard head the way out is a given reflex of posture (the tilt's return); the earlier head's numbers are the record of a head without it** |
| the gap to a typical controller: hearing and body | experiments/orient_gap.py on the four kept adults of the standard life (std4_s10..13), examined in the dark four ways; running since 07:33 (`organic-gap-std4-a`, `-b`; out/tmp/tick0745.sh; logs orient_gap_std4_s1*.log). The earlier head, three adults: the head 0.29, 0.30, 0.28; classical hearing on the head's body 0.34, 0.43, 0.34; the head's hearing on the ideal body 0.37, 0.38, 0.36; classical on the ideal body 0.41, 0.48, 0.40 (a gap of 0.12, 0.18, 0.12). *Stated before*: (1) the head as it is reads at least 0.33 in at least three of four; (2) the whole gap (classical on the ideal body less the head) is under 0.10 in at least three of four; (3) the head's hearing on the ideal body is within 0.05 of the classical hearing on it in at least three of four. **Read (08:25)**, the four adults: the head as it is 0.44, 0.33, 0.41, 0.41 (mean 0.40); classical hearing on the head's body 0.35, 0.31, 0.40, 0.41; the head's hearing on the ideal body 0.38, 0.32, 0.40, 0.25; classical on the ideal body 0.43, 0.39, 0.47, 0.53 (mean 0.45). (1) **holds** (four of four); (2) **holds**: the gap is -0.02, 0.06, 0.06, 0.13, mean 0.06 against 0.14 on the earlier head; (3) **fails**: the head's hearing on the ideal body is 0.05, 0.08, 0.07 and 0.28 under the classical on it. What it shows: on this head neither part put in alone helps. The classical hearing on the head's body is no better than the head's own (-0.09, -0.02, -0.01, 0.00), so **the head's learned hearing is no longer behind the microphones' geometry when it drives its own body**; and its hearing on the ideal body is worse than on its own. *A caution on that third reading*: it takes the peak of the head's sound map as its hearing, which is my reading of the map and not how the head uses it (the fourth adult reads 0.25 that way and 0.41 as itself), so it measures the read-out with the map. The 0.06 that remains is to the whole typical controller (given geometry with a body that is right), not to either part |
| recordings of real rooms | the first three lives (`organic-real-std4-s0..2`) were stopped by their 2 GB cap, one at 42 minutes and two in the control (it holds two recordings at once); before that, two had read 0.37 and 0.16 in the dark, **without their control, so nothing is said of them**. Running again since 04:38 one after another under a 3 GB cap (`organic-real-std4b`, out/tmp/tick0437.sh; logs orient_gaze_starss_std4b_s0..2.log; about 70 minutes a life). *Stated before, unchanged*: in the dark above the control in at least two lives of three. **First life read (05:44)**: with both senses 0.38, camera dark 0.37, control 0.09 (born 0.18, eyes only 0.12): above its control; **second life read (07:31)**: both senses 0.37, dark 0.37, control 0.11: **the statement holds already (two of three above their control, by more than three times)**; **third life read (08:25)**: born 0.13, eyes only 0.21, both senses 0.16, dark 0.16, control 0.09. **Three of three above their control in the dark: 0.37 / 0.09, 0.37 / 0.11, 0.16 / 0.09**; two by more than three times, the third weakly, and in that life the head with both senses (0.16) is under the same life raised by sight alone (0.21), though its sound map formed (side 0.65 to 0.76 right, r 0.5 to 0.6 over the last recordings). The statement holds; the third life's eight test recordings are the hard ones of this set and are to be said so |
| another renderer | 3 lives one after another since 03:14 (`organic-isaac-std4`, one instance; logs orient_gaze_isaac_std4_s30..32.log). *Stated before*: in the dark above twice the control in three of three (the earlier head: 0.29-0.35 against 0.06-0.13). **First life read (06:36)**: with both senses 0.37, camera dark 0.37, control 0.10 (born 0.11, eyes only 0.09, ears off 0.11): above twice its control; a life takes about three hours here, the second is running. **Second life read (10:21)**: with both senses 0.40, camera dark 0.40, control 0.11 (born 0.10, eyes only 0.11, ears off 0.15; height error in the dark 8 degrees): above twice its control. Two of two so far (0.37 / 0.10, 0.40 / 0.11); the third is running. **Third life read (18:30)**: camera dark 0.47, control 0.09 (ears off 0.07; height error in the dark 12 degrees). **The statement holds: in the dark above twice the control in three lives of three: 0.37 / 0.10, 0.40 / 0.11, 0.47 / 0.09** (the earlier head: 0.29-0.35 against 0.06-0.13). The set is whole |
| the sizes | **64, 84 and 108 units read (2026-12-07 05:42; three lives each, logs orient_gaze_size4_*.log, out/tmp/tick0440.sh).** Camera dark / control, by life: **64 units** (4 x 2 sites, 4 direction cells, 80 learned weights) 0.07 / 0.10, 0.13 / 0.08, 0.12 / 0.14; **84** (6 x 4, 8 cells, 172 weights) 0.28 / 0.08, 0.29 / 0.10, 0.42 / 0.07; **108** (8 x 5, 16 cells, 356 weights) 0.36 / 0.09, 0.40 / 0.10, 0.41 / 0.08; 244 is the standard life above (mean 0.38). Height error in the dark 12, 8 to 11, and 6 degrees. *Stated before*: at 64 the dark at the control's level (under 0.15) in three of three: **holds**; at 108 above twice its control in three of three: **holds** (four times). Nothing was stated for 84 before it was read: three of three above twice their control (the earlier head: one of three fully), so on this head **the ability comes in between 64 and 84 units**, and 108 units already stand at the level of 244. The 64-unit head learns its eye's map (slope 0.89 to 0.98) but its sound map barely follows the place of the sound (r 0.05 to 0.33; 0.52 to 0.64 at 84) and it hardly turns to a sound at all (0.0 to 0.3 saccades a second in the control, 1.5 at 84 and 108). Three lives a size, one exam each: an order, not a law. **Next, stated 05:42 before they run**: (a) 172, 460 and 756 units: each above twice its control in three of three, and each size's mean within 0.06 of 0.38 (size adds nothing above 108); (b) the four side sizes, one part grown alone: 4 x 2 sites with 16 cells (76 units) and 8 x 5 with 4 cells (96) both have their mean above 64's (0.11) and under 108's (0.39): neither part alone is the missing one; 6 x 4 with 16 cells (92) has a mean no lower than 6 x 4 with 8 (0.33) less 0.03; 8 x 5 with 8 cells (100) is above twice its control in three of three. Then 2,740 and 6,004. **172, 76 and 96 units read (06:35)**, camera dark / control by life: **172** (12 x 8, 24 cells, 756 weights) 0.34 / 0.09, 0.40 / 0.11, 0.43 / 0.08, mean 0.39: (a) **holds for 172** (460 and 756 to run). **76** (4 x 2 sites, 16 cells) 0.07 / 0.09, 0.13 / 0.08, 0.12 / 0.12, mean 0.11, the same as 64 units to two places: **(b) fails for this one**: sixteen direction cells on a 4 x 2 map add nothing. This head hardly turns to a sound at all (0.03 to 0.29 saccades a second in the control, as at 64 units; 1.4 to 1.6 at every other size), so its gaze rests where the 64-unit head's rests and the two score alike. *A limit of the measure, to be said with it*: the camera spans about 114 degrees across, so a site of the 4 x 2 map is about 28 degrees wide, wider than the 15-degree window that counts as on the talker; this map could hardly pass whatever its ears. **96** (8 x 5 sites, 4 cells) 0.16 / 0.09, 0.07 / 0.08, 0.29 / 0.09, mean 0.18: between 64's and 108's, as stated; it turns as often as the larger heads (1.4 to 1.6 a second) but lands by life: one orients (three times its control), one weakly, one not at all (its sound map does not follow the sound: r -0.01). So the two parts fail differently: **a coarse map does not turn, whatever its ears; few direction cells turn without aim**. Running since 06:35: 6 x 4 with 16 cells, 8 x 5 with 8, and 460 units (out/tmp/tick0637.sh). **92, 100 and 460 units read (07:31)**, camera dark / control by life: **92** (6 x 4 sites, 16 cells) 0.34 / 0.09, 0.24 / 0.08, 0.37 / 0.07, mean 0.32: **holds** (no lower than 0.30; the same map with 8 cells: 0.33, so the eight more cells add nothing on this map). **100** (8 x 5 sites, 8 cells) 0.29 / 0.08, 0.33 / 0.09, 0.38 / 0.10: **holds** (three of three above twice their control; with 4 cells one of three, with 16 all three at 0.36 to 0.41). **460** (24 x 15, 48 cells, 2,916 weights) 0.40 / 0.09, 0.40 / 0.10, 0.45 / 0.08, mean 0.42: (a) **holds for 460**. So far, by units: 64 and 76 at their control; 96 by life; 84, 92, 100 at 0.32 to 0.33; 108 to 460 at 0.39 to 0.42 (244: 0.38). Running since 07:31: 756 units, three lives (`organic-size4-32x20-s30..32`), and three of 2,740 (`organic-size4-64x40-s30..32`; out/tmp/tick0732.sh). *Stated 07:32 before they are read*: 2,740 above twice its control in three of three with its mean within 0.06 of 0.38, as (a). **756 units read (08:25)** (32 x 20, 64 cells): 0.37 / 0.07, 0.37 / 0.10, 0.47 / 0.08, mean 0.40: (a) **holds for 756**, so for the three sizes it named. 6,004 units (96 x 60, 192 cells) started 08:25, three lives (`organic-size4-96x60-s30..32`, out/tmp/tick0827.sh); *stated before*: the same as for 2,740. **2,740 units: read 09:36 (two lives whole, the third without its control yet).** Camera dark / control: 0.12 / 0.09, 0.14 / (running), 0.16 / 0.09; with both senses 0.13, 0.15, 0.15; raised by sight alone 0.18, 0.18, 0.19. **My statement fails** (above twice the control in three of three, the mean within 0.06 of 0.38): the mean is 0.14, and the head with both senses is under the same life raised by sight alone. The earlier head read 0.31 to 0.32 at this size. What is read beside it: the eye's map asks for 0.49 to 0.51 of the right turn at the end of the hour (0.37 to 0.38 after the eyes' life; at 756 units 0.71 to 0.74, at 244 units 0.91 to 0.98): sixteen times the sites of the standard head, each taught as seldom, and the hour ends with the eye half calibrated. The saccades called by sound are as many (1.5 to 1.6 a second), the sound's map read directly points to the talker's side in 0.73 and 0.77 of readings (r 0.46, 0.55; the standard head 0.71 to 0.89), the neck's gain and the reflex are learned (1.03; 0.88 to 0.92). So the head turns to sound and does not arrive, and which part holds it back is not read yet. *To tell which* (started 09:36: `organic-gap-size64-s30..32`, out/tmp/tick0940.sh, experiments/orient_gap.py on the three kept adults; logs orient_gap_size4_64x40_s3*.log): the four dark readings of the gap experiment. *Stated before*: the classical hearing driving this head's own learned body reads 0.25 or above in at least two of three (the body, though half calibrated, gets there by repeated saccades; the hearing is what is unfinished: 119 columns of bearing for 128 cells, each column taught seldom), and the head's hearing on the ideal body stays under 0.20 in at least two of three. I hold this at about three in five. If instead the classical hearing on this body reads low, the body is the limit and a longer childhood is the test. **2,740 units whole, and the gap experiment on its three adults, read 10:13.** Camera dark / control: 0.12 / 0.09, 0.14 / 0.12, 0.16 / 0.09: at its control in three of three. The gap's four dark readings (s30, s31, s32): the head as it is 0.12, 0.14, 0.16; **the classical hearing driving this head's own learned body 0.32, 0.32, 0.42**; the head's hearing (its map's peak) on the ideal body 0.11, 0.17, 0.16; classical on the ideal body 0.41, 0.45, 0.59. **The statement holds, three of three on both parts: the body, half calibrated, carries a good hearing to 0.32-0.42; what is unfinished after the hour is the sound's map.** Looked at after stating (the kept adults' maps, no life): the weights of two columns 30 degrees apart are alike by 0.41 and 0.49 (cosine) at 2,740 units, against 0.24 at 244 and 0.26 at 756: the large head's map tells bearings apart less. It has 119 columns and 128 cells to teach in the same 30 minutes of the ears' life, a column four times narrower than the standard head's. Not read: whether more life finishes it, or whether the lesson (the sharpened place of what is seen, a few sites wide) is too narrow at this grain whatever the time. The first is the test to run, stated beforehand. **More life for 2,740 units (started 10:17: `organic-liveon-size64-s30..32`, experiments/orient_live_on.py, out/tmp/tick1020.sh; out/bench/orient_live_on.jsonl):** copies of the three kept adults live on with both senses, examined in the dark as kept and after 30, 60 and 120 minutes more, with the control at the end. *Stated before*: (1) the eye's map goes on being calibrated and asks for 0.70 or more of the turn after 120 minutes more, three of three (0.37 to 0.50 in the second half hour); (2) in the dark still under 0.25 after 120 minutes more in at least two of three: more life alone does not finish the sound's map. I hold (2) weakly, a little over even: against it, the standard head has most of its level within five minutes of its ears' life; for it, the same number of lessons should have given this head more than nothing in thirty, so the lessons themselves may be what is wrong at this grain. **6,004 units read (18:00; three lives, about nine hours each).** Camera dark / control: 0.14 / 0.11, 0.15 / 0.09, 0.17 / 0.08; with both senses 0.15, 0.12, 0.23; raised by sight alone 0.19, 0.14, 0.17. **My statement fails here too** (level with the smaller heads): the mean in the dark is 0.15. The eye's map asks for 0.41 to 0.42 of the turn at the hour's end; the sound's map read directly points to the talker's side in 0.67 and 0.73 of readings in two lives and 0.42 in the third (no map). As at 2,740 units, the head with both senses is at or under the same life raised by sight alone. The live-on of the 2,740-unit adults (after 30 and 60 minutes more: 0.24, 0.11, 0.41 and 0.49, 0.33, 0.44; the 120-minute reading is running) says the hour is what is short, not the head. **More life for 2,740 units, read 19:01** (copies of the three kept adults living on with both senses; s30, s31, s32): in the dark as kept 0.12, 0.14, 0.16; after 30 minutes more 0.11, 0.41, 0.24; after 60 more 0.33, 0.44, 0.49; **after 120 more 0.37, 0.44, 0.47** (the control at the end 0.09 and 0.08 in the two read; the third is running). The eye's map asks for 0.49-0.51 of the turn as kept and 0.71-0.73 after 120 minutes more; the sound's map read directly points to the talker's side in 0.86-0.88 of readings (r 0.64-0.70). Statement (1) **holds** (the eye's map at 0.70 or above, three of three). Statement (2) **fails, and gladly**: I had stated that more life alone would not finish the sound's map; all three are at the smaller heads' level within one to two hours more. **A head of 2,740 units needs about three hours of life where 84 to 756 units need one: what was short was the childhood.** So the sizes read: the ability comes in between 64 and 84 units, is whole in an hour from 108 to 756, and at 2,740 (and by the same reading very likely 6,004, not yet tried) it is whole given more life. Not shown: that the large head ends *above* the small ones (0.43 on average against 0.38 to 0.42). **More life for 6,004 units (started 19:02: `organic-liveon-size96-s30..32`, out/tmp/tick1905.sh; about twenty hours):** copies of the three kept adults live on with both senses, examined in the dark as kept and after 60, 120 and 240 minutes more, the control at the end. *Stated before*: it has two and a quarter times the sites of the 2,740-unit head, which needed two hours more; so (1) after 120 minutes more at least two of three are still under 0.30, and (2) after 240 minutes more at least two of three are at 0.33 or above, with the eye's map at 0.70 or above. If (2) fails the reading 'a larger head only needs a longer childhood' does not carry to this size on this evidence. **First age read (2026-12-08 03:05)**: camera dark as kept 0.14, 0.15, 0.17; after 60 minutes more 0.07, 0.08, 0.45 (the eye's map 0.51, 0.49, 0.55 from 0.42, 0.41, 0.41; the sound's map, r from the head, 0.34, 0.05, 0.64). One of three is at the standard head's level two hours into its life with ears; no statement was made for this age. **After 120 minutes more (2026-12-08 08:40)**: camera dark 0.10, 0.17, 0.46 (the eye's map 0.57, 0.55, 0.62; the sound's map, r from the head, 0.47, 0.35, 0.67). **Statement (1) holds** (two of three still under 0.30). The two that are behind are rising (the sound's map from 0.34 and 0.05); statement (2) is read at 240 minutes more, the lives go on |

## More lives behind the headline numbers (2026-12-08 18:47; Kris agreed: three lives are thin for a paper)

Nothing about the head changes: the same recipes, new seeds, so that each number of the abstract stands on about
ten lives and is given with its spread. Lives side by side within a set; the earlier lives are not run again.

| set | recipe | new lives | units, files |
|---|---|---|---|
| the standard life with the swap to 120 minutes (the abstract's 0.38 and the swap's 0.40) | as std4_s10..13 (`people` in out/tmp/paper10.sh: `HEAD_CENTRED=1 JOINT=1 KEEP=1 SWAP_AGES=10,30,60,120`) | seeds 14 to 19 (six; with the four that makes ten) | `organic-paper-people-s14..19`, out/bench/orient_gaze_std4_s<seed>.log, heads `std4_s<seed>` |
| the sizes where the ability comes in: 64, 84, 108 units | as size4 (`size` in the same script: `GRID`, `N_DIR`) | seeds 33 to 39 a size (seven; with the three that makes ten) | `organic-paper-size-<grid>-s33..39`, logs orient_gaze_size4_<grid>_d<cells>_s<seed>.log |
| the typical controllers beside it | experiments/orient_baselines.py | seeds to ten | to set up after the two above |

*Stated before any of them runs.*
1. The standard life: each of the six new lives has its gaze on the talker in the dark between 0.30 and 0.50 and
   its control at 0.15 or under; the mean of the ten is within 0.05 of the mean of the four (0.40).
2. The swap: at once every new life is under 0.10 in the dark; by the examination at 120 minutes at least five
   of the six are at 0.30 or above.
3. The sizes: of the seven new lives at 64 units at least six are under 0.20 in the dark (the control's level);
   at 84 at least five of seven are above twice their control; at 108 at least six of seven are, and the mean of
   the ten at 108 is within 0.06 of the standard head's.
If 3 fails at 84, the sentence "the ability comes in between 64 and 84 units" becomes "between 64 and 108", and
is written so. If 1 or 2 fails, the abstract's numbers are replaced by the ten lives' and their spread, whatever
they are.

*Read so far (22:05; reader out/tmp/read_paper10.py; the swap's later ages and some controls are not in).*

| set | the earlier lives | the new lives |
|---|---|---|
| the standard life, camera dark / control | 0.44 / 0.08, 0.35 / 0.05, 0.40 / 0.07, 0.38 / 0.10 (std4_s10..13) | 0.38 / 0.06, 0.40 / 0.11, 0.39 / 0.07, 0.40 / 0.11, 0.39 / 0.06, 0.39 / 0.08 (s14..19) |
| ears swapped, at once | 0.01, 0.02, 0.01, 0.03 | 0.01, 0.02, 0.01, 0.02, 0.03, 0.01 |
| 64 units, camera dark / control | 0.07 / 0.10, 0.13 / 0.08, 0.13 / 0.14 | 0.10 / 0.04, 0.11 / 0.07, 0.12 / 0.05, 0.12 / 0.07, 0.08 / 0.08, 0.11 / 0.10, 0.08 / 0.08 |
| 84 units | 0.28 / 0.08, 0.29 / 0.10, 0.42 / 0.08 | 0.05 / 0.07, 0.34 / 0.10, 0.36 / 0.09, 0.29 / 0.07, 0.24, 0.32, 0.32 (three controls not in) |
| 108 units | 0.36 / 0.09, 0.40 / 0.10, 0.42 / 0.08 | 0.21 / 0.08, 0.38, 0.36, 0.28, 0.23, 0.26, 0.38 (six controls not in) |

1. The standard life: **holds**. Every new life is between 0.38 and 0.40 in the dark with its control at 0.11 or
   under; the mean of the ten is 0.39, the mean of the four was 0.39. Ten lives of ten: 0.35 to 0.44.
2. The swap: its first half **holds** (at once every new life is under 0.03); the 120-minute examinations are to
   come.
3. The sizes, on the dark values alone until the controls are in: at 64 units seven of seven new lives are under
   0.20 (**holds**; ten of ten at 0.07 to 0.13). At 84 six of the seven are at 0.24 or above and one is at 0.05:
   it will hold if the three controls not yet in are ordinary. **At 108 the last part will fail**: the ten lives
   are 0.21 to 0.42 with a mean of 0.33, which is 0.065 under the standard head's 0.39 where the statement
   allowed 0.06. With three lives 108 units looked level with 244 (0.39); with ten they are a little under and
   much more spread. The sentence of the paper to change when the controls are in: not "whole by 108 units" but
   "by 108 units nearly so (0.33 against 0.39 on ten lives each), and more uneven from life to life".

*The sizes read whole (23:04; all 21 new size lives ended).* Camera dark / control, the ten lives of each size
(three earlier, seven new):

| units | the ten lives, camera dark | mean | above twice their own control |
|---|---|---|---|
| 64 | 0.07, 0.13, 0.13; 0.10, 0.11, 0.12, 0.12, 0.08, 0.11, 0.08 | 0.10 | none |
| 84 | 0.28, 0.29, 0.42; 0.05, 0.34, 0.36, 0.29, 0.24, 0.32, 0.32 | 0.29 | nine of ten |
| 108 | 0.36, 0.40, 0.42; 0.21, 0.38, 0.36, 0.28, 0.23, 0.26, 0.38 | 0.33 | ten of ten |
| 244 (the standard head) | 0.44, 0.35, 0.40, 0.38; 0.38, 0.40, 0.39, 0.40, 0.39, 0.39 | 0.39 | ten of ten |

Statement 3: at 64 at least six of the seven new lives under 0.20: **holds** (seven). At 84 at least five of seven
above twice their control: **holds** (six; one life at 0.05, under its control). At 108 at least six of seven
above twice their control: **holds** (seven); the mean of the ten within 0.06 of the standard head's: **fails by
a hair** (0.33 against 0.39: 0.065). As written beforehand, the sentences change: the ability comes in between
64 and 84 units (ten lives each: none of ten, then nine of ten), and **it goes on growing to 244: 0.10, 0.29,
0.33, 0.39**. "Whole by 108" is withdrawn.

**That puts the sizes above 108 in question too**: 172, 460 and 756 units stand on three lives each, and the
paper says of them that size adds nothing. Seven more lives of each are started now (`organic-paper-size-
<12x8|24x15|32x20>-s33..39`; `size` in out/tmp/paper10.sh with 24, 48 and 64 direction cells). *Stated before
they run*: at each of the three sizes at least nine of the ten lives are above twice their own control, and the
mean of the ten is within 0.06 of the standard head's 0.39. If a size's mean is outside that, the paper gives
the curve as the ten lives draw it, whatever its shape.

*The swap on ten lives (00:06; one new life's 120-minute examination not in).* Ears swapped, camera dark, at once /
10 / 30 / 60 / 120 minutes: the four earlier lives 0.01 to 0.03 at once and 0.40, 0.38, 0.40, 0.41 at 120; the
new lives at once 0.01 to 0.03, at 60 minutes 0.29, 0.19, 0.21, 0.32, 0.32, 0.02, at 120 minutes 0.36, 0.42,
0.39, 0.37, 0.37 and one to come. Statement 2 (at least five of six at 0.30 or above by 120 minutes): **holds**
already. Nine lives of nine read are back between 0.36 and 0.42 two hours after the swap; the tenth was still
at 0.02 an hour after it.

*Read at 01:25: the swap whole, 172 units whole, 6,004 units at 240 minutes more.*

**The swap, ten lives.** The last new life is in: 0.38 at 120 minutes (it was at 0.02 an hour after the swap).
Statement 2: **holds**, six of six. On ten lives: at once 0.01 to 0.03; at 60 minutes 0.02 to 0.36; **at 120
minutes 0.36 to 0.42 in ten of ten** (mean 0.39, where the same ten lives were at 0.39 before the swap).

**172 units, ten lives**: 0.34, 0.40, 0.43; 0.13, 0.36, 0.38, 0.36, 0.32, 0.39, 0.36 (controls 0.07 to 0.11): mean
0.35; nine of ten above twice their control. The statement for this size: **holds** (0.35 is within 0.06 of 0.39).
460 units so far: 0.40, 0.40, 0.45; 0.16, 0.43, 0.39, 0.34, 0.36, 0.41, 0.40 (mean 0.37; four controls not in).
756 units: running.
*One life is low at every size*: seed 33 is at 0.05 (84 units), 0.21 (108), 0.13 (172) and 0.16 (460), where the
other new lives of those sizes are at 0.23 to 0.43. A seed names a life (the same room, people and voices in the
same order), so this is a hard life, not a weak head; the standard head was not run on it. To be run (one life,
`people 33`) before the size paragraph is written, and said in it either way.

**6,004 units, living on** (`organic-liveon-size96-s30..32`): camera dark after 240 minutes more 0.36, 0.44, 0.47
(controls 0.09, 0.10, one not in); the eye's map 0.68, 0.65, 0.70 (from 0.42, 0.41, 0.41 as kept); the sound's
map, r from the head, 0.63, 0.56, 0.64. Statement (2) as written, "at least two of three at 0.33 or above, with
the eye's map at 0.70 or above": **the first part holds in three of three; the second in one of three** (0.65 and
0.68 are short of 0.70). Read plainly: **five hours into its life the 6,004-unit head orients as the standard
head does after one (0.36 to 0.47 against 0.39), with its eye's map still rising.** "A larger head needs a
longer childhood" carries to this size for the ability; the number I set for the eye's map was not reached in
two lives, and that is said. The course of the three: as kept 0.14, 0.15, 0.17; +60 min 0.07, 0.08, 0.45; +120
min 0.10, 0.17, 0.46; +240 min 0.36, 0.44, 0.47.

*The size curve on ten lives a size (02:23; all the size lives ended; seeds 30 to 39).*

| units | camera dark, the ten lives in the order of their seeds | mean | spread (sd) | above twice their own control | controls |
|---|---|---|---|---|---|
| 64 | 0.07, 0.13, 0.12, 0.10, 0.11, 0.12, 0.12, 0.07, 0.11, 0.08 | 0.10 | 0.02 | two of ten (their controls 0.04 and 0.05) | 0.04 to 0.14 |
| 84 | 0.28, 0.29, 0.42, 0.05, 0.34, 0.36, 0.29, 0.24, 0.32, 0.32 | 0.29 | 0.09 | nine of ten | 0.07 to 0.11 |
| 108 | 0.36, 0.40, 0.41, 0.21, 0.38, 0.36, 0.28, 0.23, 0.26, 0.38 | 0.33 | 0.07 | ten of ten | 0.06 to 0.10 |
| 172 | 0.34, 0.40, 0.43, 0.13, 0.36, 0.38, 0.36, 0.32, 0.39, 0.36 | 0.35 | 0.08 | nine of ten | 0.07 to 0.11 |
| 460 | 0.40, 0.40, 0.45, 0.16, 0.43, 0.39, 0.34, 0.36, 0.41, 0.40 | 0.37 | 0.08 | ten of ten | 0.07 to 0.11 |
| 756 | 0.37, 0.37, 0.47, 0.35, 0.40, 0.40, 0.37, 0.38, 0.41, 0.17 | 0.37 | 0.07 | ten of ten | 0.06 to 0.10 |

(A correction to what was written an hour ago for 64 units: two of its ten lives are above twice their own
control, because those two controls are very low; all ten are at 0.13 or under, the control's level.)

The statement for 172, 460 and 756 (at least nine of ten above twice their control; the mean within 0.06 of the
standard head's 0.39): **holds for all three** (0.35, 0.37, 0.37).

**But the standard head's ten lives are other lives.** Its 0.39 is on seeds 10 to 19; the sizes are on seeds 30
to 39, and one of those, seed 33, is low at four sizes of six. Run once on the standard head (`people 33`) it
gives **0.14 in the dark against a control of 0.09**: it is a hard life for the standard head too, not a matter
of size. So the curve above and the standard head's 0.39 cannot be set side by side as they are: a seed names a
life, and I compared sizes across different lives. **Started now: the standard head on the same ten lives**
(`organic-paper-size-16x10-s30..39` less 33, which is in: `size 16,10 32` in out/tmp/paper10.sh). *Stated before
they are read*: the nine other lives are each between 0.30 and 0.50; with seed 33's 0.14 the mean of the ten is
within 0.04 of the means of 172, 460 and 756 on the same lives (0.35, 0.37, 0.37). If so, the curve is: absent
at 64, most of the way at 84, and level from about 172 units up, with one hard life in ten at every size. If the
standard head is above all three by more than 0.04, 244 is a best size on these lives and that is what is
written.

To be looked at before the paper says anything about it: what the life of seed 33 is (who talks, from where,
how often), since it defeats the head at four sizes and the standard one; and seed 39, which is low only at 756.

*A first look at the hard life (02:24; from the logs, nothing run).* In the life of seed 33 the head's own
calibrations are whole at every size (the eye's map 0.79 to 1.03, the reflex 0.88 to 1.11, the neck's gain 1.03
on the standard head), and it looks at the talker little **even with both senses** (0.16 to 0.21, where the
other lives are near 0.40); its sound map follows the place of the sound less (r from the head 0.38 to 0.44
against 0.58 to 0.75). So the hardness is not in the hearing alone: either this life's examination rooms are hard
to look into (the examination's rooms follow from the seed), or its life is. To be told apart by examining an
adult of another life in seed 33's examination rooms and seed 33's adult in another's (kept adults; to set up).

*The standard head on the size study's ten lives, and what the hard life is (03:17).* `size 16,10 32`, seeds 30 to 39
(seed 33 from `people 33`): camera dark / control 0.37 / 0.10, 0.38 / 0.08, 0.45 / 0.08, 0.14 / 0.09, 0.38 / 0.09,
0.40 / 0.08, 0.36 / 0.08, 0.37 / 0.08, 0.38 / 0.07, 0.39 / 0.07: mean 0.36. The statement: the nine other lives
each between 0.30 and 0.50 (**holds**: 0.36 to 0.45), and the mean within 0.04 of 172, 460 and 756 on the same lives
(**holds**: 0.36 against 0.35, 0.37, 0.37). **The curve, all on the same ten lives: 0.10, 0.29, 0.33, 0.35, 0.36,
0.37, 0.37 at 64, 84, 108, 172, 244, 460, 756 units**: absent at 64, most of the way at 84, level from 172 up. The
"108 is a little under" of yesterday stands only as 0.33 against 0.35 to 0.37, inside what one low life moves.

*The hard life is a poor childhood.* The examinations of the swap use the same examination rooms as the adult's
(experiments/orient_gaze.py `test`: rooms 9,000 + 10 x seed + j). Seed 33's head, at 0.14 in them as an adult,
is at 0.05 at once with its ears swapped, 0.08 after 10 minutes, **0.34 after 30 and 0.38 after 60** of living on in
other rooms. So the examination is not hard and the head is not weak: its half hour with ears (the room of seed
34) taught its ears badly (the sound map's r from the head 0.44; 0.58 to 0.75 in the other lives), and more life
mends it. Still to look at, for the record and not for the paper's claim: what in that room teaches badly.

*The draft is rewritten on all of this* (03:17): the abstract (0.38 over twenty-three lives, one poor childhood
said; the swap on ten lives; the sizes on ten lives; 6,004 units after four hours more), section 3 (the sixteen
further lives; the six further swaps), section 4's table, and section 5 (the table's seven main rows as mean and
range on ten lives; "whole by 108" withdrawn and said to have been written on three lives; the 6,004-unit head
living on). A subagent brings the Doc to it.

*The typical controllers on the head's own examination rooms (04:04; stated before any of them runs).*
experiments/orient_baselines.py examines in rooms 9,000 + 10 x seed + j, the rooms the head of that seed is
examined in. Its three seeds so far (0, 1, 2) are not the seeds of the head's lives. Run now with the seeds of
the ten standard lives (10 to 19: `organic-paper-base-s10..19`, out/tmp/paper_base.sh, rows appended to
out/bench/orient_baselines.jsonl), so that controller and head are compared room for room; the seeds of the
size study (30 to 39) after.
1. The classical controller (cross-correlation), camera dark, over the ten: its mean between 0.37 and 0.47 (its
   three seeds gave 0.39, 0.49, 0.38), and above the head's mean on the same rooms (0.39) by no more than 0.08.
2. With the ears swapped it is under 0.06 in ten of ten (nothing in it learns).
3. For seed 33, when it is run: the controller is not low in those rooms (0.30 or above), since the head's 0.14
   there is a poor childhood and not a hard examination.
If 1 fails upward, the sentence "a little better in the same rooms (0.45 against 0.40)" is rewritten with the
ten rooms' numbers, whatever they are.

*Read (04:51): the controllers on the rooms of the ten standard lives (seeds 10 to 19).* Gaze on the talker,
camera dark, mean and range over the ten sets of rooms.

| | camera dark | control | ears swapped |
|---|---|---|---|
| oracle | 0.67 (0.58-0.72) | | |
| cross-correlation | 0.45 (0.40-0.52) | 0.09 (0.06-0.12) | 0.03 (0.01-0.07) |
| linear map, labels | 0.41 (0.36-0.46) | 0.08 (0.05-0.12) | 0.03 (0.01-0.04) |
| network, labels | 0.43 (0.40-0.46) | 0.08 (0.04-0.12) | 0.01 (0.00-0.02) |
| this head, the same rooms | 0.39 (0.35-0.44) | 0.08 (0.05-0.11) | 0.02 (0.01-0.03); 0.39 (0.36-0.42) at 120 min |

Room for room, the classical controller less the head: +0.06 on average (from -0.02 to +0.14), above it in nine of
ten, within 0.10 in eight; the network +0.04 (above in nine); the linear map +0.01 (above in five).
1. **Holds**: the classical controller's mean is 0.45 (stated 0.37 to 0.47) and 0.06 above the head's (stated: by
   no more than 0.08).
2. **Fails by the letter**: with the ears swapped it is under 0.06 in nine of ten (0.067 in the rooms of seed 18).
   What the statement was for stands: none of the ten comes near its control, none can learn.
3. Not yet read (seed 33's rooms: `organic-paper-base-s30..39`, started 04:51).
The draft's sentence "0.45 against 0.40" stood on four adults; it now reads 0.45 against 0.39 on ten sets of rooms,
and the paragraph and the table of the controllers carry the ten.

*Read (05:36): the controllers on the rooms of the size study's ten lives (seeds 30 to 39).* Camera dark, mean and
range: oracle 0.66 (0.60-0.71); cross-correlation 0.46 (0.39-0.58), control 0.09, ears swapped 0.03 (0.01-0.06);
linear map 0.39 (0.33-0.47); network 0.41 (0.34-0.50); the standard head in the same rooms 0.36 (0.14-0.45), 0.39
without seed 33.
3. **Holds**: in seed 33's rooms the classical controller reads 0.41 (the linear map 0.34, the network 0.34, the
   oracle 0.60), where the head reads 0.14: the examination there is not a hard one (it is at the low end for
   the oracle and the fitted ones, inside their range); the head's childhood was poor.
Over the twenty sets of rooms: cross-correlation 0.45, the head 0.38 (0.39 without the poor childhood). The
draft's paragraph on the controllers says both tens.

*What made the poor childhood: the room, the head, or chance (08:27; stated before the lives run).* Seed 33's life
is half an hour with eyes in room 33 and half an hour with eyes and ears in room 34; no other life has its ears'
half hour in room 34 (seed 34 only looks there, ears off). Four lives of the standard head, an hour each
(`organic-paper-room-<ears' room>-s<seed>`, out/tmp/paper_room.sh; `EARS_ROOM` in experiments/orient_gaze.py
names the room of the second half hour, by default seed + 1): seed 33 with room 34 again; seed 33 with room 36
(where seed 35's ears learned well: 0.40); seed 35 with room 34; seed 35 with room 36 again.
1. **If the room teaches badly** (what I expect, from the low agreement of the sound map with the head in that
   life): both lives with ears in room 34 end under 0.25 in the dark and both lives with ears in room 36 end
   above 0.30.
2. If instead seed 33 is low in both rooms and seed 35 good in both: it is what that head brought from its
   first half hour (its eyes' room, or its birth).
3. If seed 33 with room 34 is above 0.30 this time: the same seed does not repeat a life, and one life in
   twenty-three was poor by chance; then only that can be said.
Whatever comes out is for the record; the paper's sentence ("one poor childhood, mended by more life") does not
wait on it, and if the room is the cause the paper says which room and why.

*Read (09:26): what made the poor childhood.* Camera dark / control: seed 33 with ears in room 34 again **0.32** /
0.08 (it was 0.14); seed 33 with ears in room 36 0.36 / 0.08; seed 35 with ears in room 34 0.40 / 0.08; seed 35
with ears in room 36 again 0.42 / 0.08 (it was 0.40).
- **Outcome 3, by the letter**: the same seed with the same rooms is above 0.30 this time. A seed does not repeat
  a life (0.14 and 0.32; 0.40 and 0.42), so the poor childhood was not the room's doing alone: another head
  learns in room 34 at 0.40.
- Not nothing, though, and said as seen: the two lives of seed 33 are the two lowest of the four, and in the
  size study the same seed was the low life at five sizes. Lives from that seed tend low and once fell very
  low; whether that is its first half hour (room 33) or how that head is born is not told apart by four lives.
- "Its ears' room taught badly" was my reading of one life and is withdrawn; the draft now says what was run.
  The paper's claim (twenty-two of twenty-three; the one mended by more life) is as it was.

*The floor under the fixation pool in the stage-1 head (Kris, 2026-12-09 09:20: run ten standard lives with the
floor beside, decide with the numbers; stated before any of them runs).* The fault is in prey record 13 and 74:
the pool can hold the gaze with nothing in it. `HOLD_FLOOR=0.005` in experiments/orient_gaze.py (the value of
2026-12-06). Ten lives with it, seeds 10 to 19, no swap, and five plain lives beside them, seeds 10 to 14, since
a seed does not repeat a life (`organic-paper-floor-s10..19`, `organic-paper-plain-s10..14`; out/tmp/paper_floor.sh).
The plain reference on these seeds, from the paper's ten: camera dark 0.39 (0.35 to 0.44), both senses 0.40 (0.35
to 0.43), control 0.11 or under, the reflex 0.82 to 0.97.
1. Camera dark with the floor: the mean of ten within 0.03 of the plain lives' (0.39, and the five beside), and
   at least nine of ten between 0.30 and 0.50.
2. Both senses with the floor: the mean within 0.03 of the plain lives' (0.40).
3. The control at 0.12 or under in ten of ten.
4. What is learned is learned as before: the reflex at 0.80 or more and the eye's map between 0.9 and 1.1 in at
   least nine of ten.
If all four hold, the floor changes nothing the paper reports and the paper can say so in a sentence; whether
the frozen head then takes it is Kris's to say. If one fails, the numbers go to him as they are.

*Read (10:44): the floor under the fixation pool in the stage-1 head changes nothing the paper reports.* Ten lives
with the floor (seeds 10 to 19), five plain lives run beside them (seeds 10 to 14), and the paper's ten.

| | camera dark | control | both senses | the reflex | the eye's map |
|---|---|---|---|---|---|
| with the floor (10) | 0.39 (0.36-0.42) | 0.05-0.11 | 0.39 (0.36-0.42) | 0.83-0.96 | 0.96-1.00 |
| plain, beside (5) | 0.38 (0.36-0.41) | 0.05-0.11 | 0.39 (0.36-0.41) | 0.87-0.99 | 0.92-0.96 |
| plain, the paper's (10) | 0.39 (0.35-0.44) | 0.05-0.11 | 0.40 (0.35-0.43) | 0.82-0.97 | 0.91-0.98 |

1. **Holds**: camera dark 0.387 with the floor against 0.384 beside and 0.393 in the paper's ten; ten of ten
   between 0.30 and 0.50.
2. **Holds**: both senses 0.391 against 0.388 and 0.396.
3. **Holds**: the control at 0.11 or under in ten of ten.
4. **Holds**: the reflex 0.83 or more and the eye's map 0.96 to 1.00 in ten of ten.
Also alike: the share of time with everything at rest (0.42 and 0.39 to 0.42), saccades a second (1.69 and 1.69
to 1.71), the neck's moves a minute (23.6 and 22.4 to 23.1), and with eyes alone (0.15 in all three). In the
room with people something always moves and the pool is never silent for long, as expected. **For Kris**: the
numbers say the stage-1 head can take the floor or leave it; with the swap (two hours more a life) not run with
it.


## More lives behind the sets that stood on three (2026-12-10 22:10; Kris: whatever the paper of stage 1 still lacks)

The paper says of several sets that they stand on three lives. Seven more of each, on the head as it stands (the
paper's head; the same commands as the first three: out/tmp/paper11.sh), to make ten. Run behind the stage-2 lives
(sections 114, 115), so they end over the night. *Stated before any of them is read:*
1. **Raised blind** (blind4_s33..39): in the dark under 0.15 (the control's level) in at least nine lives of ten.
2. **Raised deaf** (deaf4_s33..39): in the dark under 0.15 in at least nine of ten.
3. **Pain** (pain4_learned_s73..79, pain4_fixed_s73..79): with the range learned the neck is fatigued under half as
   much as with it fixed (means of ten); the gaze in the dark within 0.05 between the two means; the learned range
   ends above 20 degrees in at least nine of ten.
4. **Bodies never met** (bodies4_s33..39; seven hours a life, run last): on the means of ten, each of the nine bodies
   other than the plug is within 0.05 of the head's own bearing before the change by 60 minutes; the plugged ear
   (levels alone) is not.
Not run again here: the second renderer and the real rooms (three hours and 3 GB a life; next, if the machine is
free), the heads of 2,740 and 6,004 units (hours of life each; they stay on three lives and the paper says so).
If a statement fails, the paper's sentence is changed to what ten lives say.

**Read 05:50 (2026-12-11): raised blind and raised deaf, on ten lives each.** *Raised blind* (blind4_s30..39): in the
dark 0.06 to 0.12 (0.083, 0.085, 0.079, 0.061, 0.086, 0.108, 0.067, 0.091, 0.085, 0.117), each the same as its
control, no saccade called by sound; with both senses 0.09 to 0.18; the eye's map at 0.33, the reflex at 0.31 to 0.32,
the neck's gain 1.01 to 1.02, ten of ten. **Statement 1 holds** (under 0.15 in ten of ten). *Raised deaf*
(deaf4_s30..39): in the dark 0.06 to 0.12 (0.057, 0.086, 0.115, 0.089, 0.077, 0.063, 0.094, 0.069, 0.123, 0.101), no
saccade called by sound; by sight 0.11 to 0.19. **Statement 2 holds** (under 0.15 in ten of ten). The paper's
paragraph now says ten lives and these ranges. Pain and the bodies: running.

**Read 10:34 (2026-12-11): pain, on ten lives each** (pain4_learned_s70..79, pain4_fixed_s70..79; camera dark). *The
range learned*: fatigued 0.009, 0.035, 0.0, 0.05, 0.012, 0.075, 0.107, 0.032, 0.086, 0.028 of the time (mean 0.043),
aching 0.002, the gaze 0.34 to 0.44 (mean 0.378; control 0.082), the range at 20.3 to 24.0 degrees, the neck's travel
674 degrees a minute. *Fixed at 15 degrees*: fatigued 0.122, 0.104, 0.164, 0.0, 0.077, 0.325, 0.189, 0.305, 0.249,
0.134 (mean 0.167), aching 0.019, the gaze 0.29 to 0.42 (mean 0.372; control 0.078), travel 782. With both senses:
fatigued 0.094 against 0.245. **Statement 3 holds** on ten: fatigued a quarter as much (0.26 of the fixed group's
mean; the three lives had said a ninth), the gaze within 0.05 (0.38 against 0.37), the range above 20 degrees in ten
of ten. The paper's paragraph and Figure 7 now stand on the twenty lives ("about a quarter", not the three lives'
ninth).

**Real rooms, seven more lives (stated 17:29, 2026-12-11, before any is read).** The recordings of real rooms stand on
three lives (camera dark / control 0.37 / 0.09, 0.37 / 0.11, 0.16 / 0.09). Seven more (seeds 3..9, the same command,
one after another under a 3 GB cap: `organic-real-std4c`, out/tmp/real7.sh, logs orient_gaze_starss_std4c_s3..9.log;
some 70 minutes a life on a free machine). *Stated*: on the ten lives, the dark is above its control in at least
nine, and above twice its control in at least seven. If either fails, the paper's sentence is changed to what ten
lives say (the third life's weak score is already said there).

**Read 21:48 (2026-12-11): the bodies, on ten lives** (bodies4_s30..39; out/tmp/read_bodies.py; no traceback).
**An error of mine found while reading, and mended in the paper.** The bodies and the plugged ear are examined
*with both senses*, not in the dark as this file (above) and the paper said: experiments/orient_gaze.py calls its
examination for a changed body with the camera on, and the heavier neck's first examination is the both-senses
examination of the adult to the last digit in ten lives of ten. The "before" set beside them was the dark's (0.35,
0.42, 0.46); the right one is the both-senses score: 0.375, 0.401, 0.469, 0.225, 0.396, 0.400, 0.369, 0.329, 0.408,
0.388 (mean 0.376; the dark 0.374; ears off 0.16; the control 0.085). The two means are 0.002 apart, so no
conclusion moves, but the description and the "before" numbers were wrong and are corrected (the bodies' paragraph
and table; the plug's table: before 0.40, 0.40, 0.49 with levels alone and 0.38, 0.39, 0.48 with timing).
Mean of ten at once / 10 / 30 / 60 minutes (lives within 0.05 of their own score before, or above):
eye half as strong 0.29 / 0.37 / 0.39 / 0.39 (2, 9, 10, 10); eye half again as strong 0.37 / 0.37 / 0.40 / 0.39;
neck half as strong 0.29 / 0.37 / 0.38 / 0.40 (1, 10, 10, 10); neck half again as strong 0.40 / 0.38 / 0.40 / 0.40;
sluggish neck 0.36 / 0.37 / 0.39 / 0.39; neck three times heavier 0.38 / 0.38 / 0.38 / 0.39; narrower orbit 0.34 /
0.34 / 0.35 / 0.36 (9, 9, 6, 8); ears half again as far apart 0.38 / 0.38 / 0.38 / 0.40; a magnifying lens 0.37 /
0.36 / 0.37 / 0.38; one ear plugged 0.09 / 0.14 / 0.17 / 0.19 (0, 0, 0, 0; the best life 0.41 from 0.47).
**Statement 4 holds**: by 60 minutes each of the nine bodies other than the plug is within 0.03 of the score before
(0.36 to 0.40 against 0.376); the plugged ear is not (0.19). With the right "before", what the three lives had said
of the plug changes in one place: no life of ten is back within 0.05 at 60 minutes (the three lives had "one of
three", against the dark's 0.46), and with levels alone at 120 minutes one life of three is most of the way back
(0.41 from 0.49), none fully. The paper says so now. One life of the ten (s33) is weak from birth (0.23 with both
senses, 0.19 in the dark) and is kept.

**Real rooms: what a weak life is (stated 06:59, 2026-12-12, before it runs; eight of the ten lives seen).** Of the
eight lives whole so far, two are weak in the dark (s2 0.16, s3 0.15) and six are at 0.31 to 0.45. The two are not
alike in the course of the sound's map (s3: its correlation with the speaker's side stays near -0.1 over the forty
recordings while the side itself is right 0.77 to 0.85 of the time; s2: 0.5), and each life is examined in its own
eight recordings of the 156. So a weak life may be a weak head or eight hard recordings. *The diagnostic*
(out/tmp/diag_real_weak.py, rows in out/tmp/diag_real_weak.jsonl): the lives of s2, s3 (weak) and s4, s5 (strong)
lived again and the adults kept; each adult examined with the camera dark, recording by recording, in the four
lives' test sets (a recording that was among an adult's forty is marked and left out of its sums).
*Stated:*
1. The check of the build: each adult's pooled score in its own eight recordings is its life's own dark score to the
   third digit (0.162, 0.149, 0.446, 0.425). If not, the replica is not the life and nothing else is read.
2. It is the recordings more than the head (I hold this at two to one): the strong adults score under 0.25 in each
   weak life's test set, and the weak adults score above 0.30 in each strong life's test set.
3. Read, no direction stated: the score recording by recording (how far apart the 32 recordings are, and whether the
   hard ones share a room).
If 2 holds, the paper says that the real rooms' score depends on which eight recordings a life is examined in, and
gives the adults examined on each other's sets; if it fails toward the head, the paper says two lives of ten did not
learn the map in forty recordings, and the next thing is to give them more recordings (stated then).

**Read 08:00 (2026-12-12): the real rooms on ten lives** (orient_gaze_starss_std4b_s0..2.log and std4c_s3..9.log, all
whole; out/tmp/read_real10.py). The statement **holds on both marks**: the dark is above its control in ten lives of
ten and above twice its control in eight (stated: nine and seven). Camera dark / control: 0.367 / 0.094, 0.370 /
0.107, 0.162 / 0.086, 0.149 / 0.144, 0.446 / 0.060, 0.425 / 0.056, 0.312 / 0.075, 0.380 / 0.080, 0.365 / 0.120,
0.307 / 0.040 (mean 0.328 against 0.086; with both senses 0.336). Two lives are weak (s2 and s3); s3 is barely above
its control (0.149 against 0.144), and its sound map's correlation with the speaker's side, read in three of its
test recordings, never rose above -0.04 (the other nine end at 0.26 to 0.70). The paper's paragraph, its summary row
and its limits line now give the ten lives (draft and Doc). What a weak life is: the diagnostic above
(`organic-realweak-s3` and `-s4` began at 07:5x when the last life ended; then `-s2` and `-s5`).

**Read 10:25 (2026-12-12): what a weak real-room life is** (out/tmp/diag_real_weak.jsonl, 124 rows: four adults in
31 recordings; logs out/tmp/diag_real_weak_s2..5.log; no traceback; the adults kept in out/heads/real_s2..5.pkl).
1. **The check passes**: each replica's pooled dark score in its own eight recordings is its life's own (0.162,
   0.149, 0.446, 0.425, the same speech steps).
2. **Fails; it is the head** (I had held "the recordings" at two to one). Pooled dark score of each adult in each
   life's test set, recordings among the adult's own forty left out:

   | adult | set of s2 | set of s3 | set of s4 | set of s5 |
   |---|---|---|---|---|
   | s2 (weak) | 0.162 | 0.233 | 0.194 | 0.111 |
   | s3 (weak) | 0.074 | 0.149 | 0.144 | 0.106 |
   | s4 (strong) | 0.344 | 0.210 | 0.446 | 0.303 |
   | s5 (strong) | 0.422 | 0.212 | 0.431 | 0.425 |

   The weak adults are low in every set (0.07 to 0.23), 0.11 to 0.19 in the strong lives' sets (stated: above
   0.30). The strong adults score 0.34 and 0.42 in s2's set (stated: under 0.25) and 0.21 in s3's. So s2's eight
   recordings are not hard ones (**the paper said they were: wrong, and corrected**); s3's are harder (a strong
   head scores half its usual there), and its head is weak besides.
3. *Read.* Recording by recording (28 with 1,000 speech steps or more) the two strong adults agree (rank
   correlation +0.91: 0.00 to 0.69 by recording); the weak adults follow neither (-0.08 to +0.08) and each other
   a little (+0.52). By room the strong adults are best in rooms 2, 6, 7, 9, 13 (0.44 to 0.63) and poorest in
   rooms 21 and 24 (0.18 to 0.25); s2 is best in rooms 21, 22 and 24 (0.35 to 0.55), where the strong ones are
   poor. Rooms 21 to 24 are the dataset's second recording site (58 recordings of the 156). The share of a life's
   forty that comes from that site does not tell a weak life (16 of 40 in both weak lives; 12 to 21 in the eight
   others; rank correlation with the dark score +0.31).
**What is known and what is not.** A weak life is a weak head: it carries its low score to recordings other heads
do well in. Why these two heads learned poorly is not known: s3's sound map never formed (its correlation with
the speaker's side stays near -0.1), s2's did form (0.5) and suits other recordings than the strong heads' maps
do. Not the site mix of the forty. *Next, stated before it runs (below)*: whether a weak head recovers by living
longer, as the simulated room's one poor life did.

**Real rooms: a weak head that lives on (stated 10:26, 2026-12-12, before it runs).** In the simulated room the one
life with a poor childhood recovered by living longer. *The run* (out/tmp/diag_real_more.py, rows in
out/tmp/diag_real_more.jsonl; one after another, `organic-realmore-s<seed>`): the kept adults of s3 and s2 (weak)
and s4 (strong) live on with eyes and ears in the next forty recordings of their own order (never met, none of
them their test recordings), examined with the camera dark in their own eight test recordings as kept, after
twenty more and after forty more; the sound map read each time. No control examination (it is what needs the
memory; each life's control is known: 0.144, 0.086, 0.060).
*Stated:*
1. The check: as kept, each adult's dark score is its life's (0.149, 0.162, 0.446).
2. At least one of the two weak heads is at 0.25 or above after forty more recordings. I hold it at about even;
   I expect it of s3 (whose sound map never formed) more than of s2 (whose map formed and does not suit).
3. The strong head stays within 0.06 of its score (0.446).
4. Read: the sound map's correlation with the speaker's side at each examination.
If a weak head recovers, the paper says so with the number; if neither does, the paper says that forty more
recordings did not mend them.

**Read 13:09 (2026-12-12): a weak head that lives on** (out/tmp/diag_real_more.jsonl; no traceback).
1. **The check passes**: as kept, the three adults score 0.149, 0.162 and 0.446.
2. **Fails** (I had held it at about even): after forty more recordings neither weak head is at 0.25. s3: 0.149,
   0.181 after twenty, 0.157 after forty (its sound map's correlation with the speaker's side -0.13, -0.07,
   -0.03: it still has not formed). s2: 0.162, 0.184, 0.204 (its map 0.50, 0.49, 0.71): it rises a little at each
   examination and is not mended. My guess that s3 would be the one to recover was wrong.
3. **Holds**: the strong head stays (0.446, 0.489, 0.473).
The paper says that forty more recordings did not mend the two weak heads (draft and Doc).

## The standard head with the pain circuit on (2026-12-13 01:18; Kris: "en la etapa 1 no apagues el dolor, si es necesario rehacer los resultados está bien")

Until now the paper's standard life felt the joint (`JOINT=1`) and kept the range where the neck begins to
follow fixed at 15 degrees; the range learned from the joint's fatigue and ache (`RANGE=1`) was one of the
knobs (three lives, then the ten `pain4_learned` lives). **From now the standard stage-1 life is `JOINT=1
RANGE=1`.** What exists on it and what is run again, in this order:
1. *The headline's ten lives*: exist (`pain4_learned_s70..79`, read 2026-12-13): camera dark 0.34 to 0.44
   (median 0.38) against controls 0.07 to 0.12; the range ends at 20 to 24 degrees; the neck fatigued 0.00 to
   0.11 of the time. The fixed-range lives (`std4_s10..19`, `pain4_fixed_s70..79`) stay as the comparison row.
2. *The swap to 120 minutes*: ten new lives, seeds 110 to 119 (never used), `std5_s<seed>`: the standard life
   with `RANGE=1` and `SWAP_AGES=10,30,60,120`, kept (`organic-std5-s<seed>`, started by `organic-std5-go` as
   the machine has room; out/tmp/std5.sh; logs out/bench/orient_gaze_std5_s*.log).
   *Stated before any is read:* (a) camera dark at the hour 0.30 or more in at least eight of ten (the ten
   `pain4_learned` lives: ten of ten); (b) the neck fatigued under 0.05 of the time in at least six of ten
   (`pain4_learned`: six of ten); (c) with the ears swapped, at once under 0.10 in ten of ten, and back at 0.30
   or more by 120 minutes in at least seven of ten (the fixed-range head: four of four, then the paper's ten);
   (d) read: the range, the eye map's slope, the sound map after the swap.
3. *Then, as the machine allows*: the sizes on three lives each (the 13 sizes), the real rooms and the second
   renderer; each stated when its turn comes. The paper's text changes when (2) is read: the standard head is
   said to feel its joint and learn its range, and the fixed range becomes the knob.


### Read 2026-12-13 07:33: the ten `std5` lives whole (readers out/tmp/read_std5.py, out/tmp/read_std5d.py)

| life (seed) | 110 | 111 | 112 | 113 | 114 | 115 | 116 | 117 | 118 | 119 | median |
|---|---|---|---|---|---|---|---|---|---|---|---|
| eyes and ears, tested with both | 0.39 | 0.40 | 0.46 | 0.47 | 0.41 | 0.42 | 0.42 | 0.39 | 0.29 | 0.41 | 0.41 |
| camera dark | 0.36 | 0.37 | 0.45 | 0.43 | 0.37 | 0.39 | 0.42 | 0.37 | 0.32 | 0.40 | 0.38 |
| control (ears in another room) | 0.06 | 0.05 | 0.06 | 0.08 | 0.10 | 0.09 | 0.09 | 0.07 | 0.07 | 0.09 | 0.07 |
| the adult, ears off | 0.15 | 0.14 | 0.17 | 0.15 | 0.18 | 0.19 | 0.18 | 0.16 | 0.13 | 0.19 | 0.16 |
| ears swapped, at once | 0.03 | 0.04 | 0.03 | 0.02 | 0.03 | 0.02 | 0.02 | 0.04 | 0.05 | 0.02 | 0.03 |
| after 10 min | 0.02 | 0.03 | 0.04 | 0.02 | 0.02 | 0.02 | 0.02 | 0.03 | 0.05 | 0.02 | 0.02 |
| after 30 min | 0.02 | 0.02 | 0.03 | 0.03 | 0.02 | 0.02 | 0.02 | 0.02 | 0.04 | 0.02 | 0.02 |
| after 60 min | 0.26 | 0.30 | 0.03 | 0.38 | 0.03 | 0.03 | 0.03 | 0.39 | 0.28 | 0.37 | 0.27 |
| after 120 min | 0.39 | 0.38 | 0.44 | 0.43 | 0.39 | 0.39 | 0.43 | 0.40 | 0.37 | 0.45 | 0.39 |
| range learned (degrees) | 24.0 | 23.7 | 23.8 | 23.8 | 24.0 | 24.0 | 24.0 | 24.0 | 23.8 | 24.0 | 24.0 |
| neck fatigued (share of the time) | 0.106 | 0.015 | 0.018 | 0.090 | 0.092 | 0.105 | 0.052 | 0.002 | 0.043 | 0.047 | 0.050 |

Against the statements:
- (a) **holds**: camera dark 0.30 or more in ten of ten (0.32 to 0.45, median 0.38; controls 0.05 to 0.10).
- (b) **fails by one life**: the neck is fatigued under 0.05 of the time in five of ten (the mark was six; one
  life is at 0.052, four are at 0.09 to 0.11). With the `pain4_learned` lives (six of ten) that is eleven of
  twenty: what may be said is "fatigued a tenth of the time or less in every life, under a twentieth in half",
  not "almost never fatigued". Aching: 0.00 to 0.02 of the time.
- (c) **holds**: at once under 0.10 in ten of ten (0.02 to 0.05); back at 0.30 or more by 120 minutes in ten of
  ten (0.37 to 0.45, median 0.39, where the same lives were at 0.38 before the swap). At 60 minutes six of ten
  are back at 0.26 or more and four are still at 0.03: as on the fixed-range head (0.02 to 0.36 at 60 minutes),
  a life is either still wrong or already back, and the hour is where the ten lives divide.
- (d) *read*: the range ends at 23.7 to 24.0 degrees in every life (the end of the orbit's free travel, as in
  `pain4_learned`: a drift to a stop, not a balance) and stays there through the swap; the eye map's slope is
  0.97 to 1.05 at the hour and 1.09 to 1.13 after the two hours more (a slow rise, to watch on longer lives);
  the sound map's agreement with the eye (r) is 0.60 to 0.81 before the swap, -0.40 to -0.67 at once, and 0.57
  to 0.80 at 120 minutes: the map is rewritten, and at 60 minutes it has the sign of the gaze score life by
  life (positive in the six that are back, -0.47 to -0.62 in the four that are not).

**What this changes.** The paper's headline numbers stand on the pain-on head: dark 0.38 (median of ten; the
fixed-range ten 0.38 too), the swap back in ten of ten by 120 minutes at 0.39. So the standard head of the
paper can be the one that feels its joint and learns its range, with no change of the abstract's numbers; the
fixed range becomes the knob's other setting. Still to run on the pain-on head before the text says "all
results": the 13 sizes, the real rooms, the second renderer (item 3).
*The paper's text is not changed yet* (a correction to item 3's "changes when (2) is read"): a paper whose
headline is on one head and whose sizes, rooms and renderer are on another would mislead; the text changes in
one piece when those three are read on the pain-on head. Until then the Doc keeps the fixed-range head as its
standard, with the learned range as the knob.

### The sizes on the pain-on head: stated 2026-12-13 07:34, before any is run

Six sizes, three lives each, seeds 130 to 132 (never used), the standard life with `RANGE=1` and nothing kept
(`size5_<grid>_d<cells>_s<seed>`; out/tmp/size5.sh; started by `organic-size5-go` after the launchers of
convergence's lives and of the larger growing map have ended, as the machine has room; logs
out/bench/orient_gaze_size5_*.log): 4 x 2 sites with 4 direction cells (64 units), 6 x 4 with 8 (84), 8 x 5
with 16 (108), 12 x 8 with 24 (172), 24 x 15 with 48 (460), 32 x 20 with 64 (756). The standard size (244) has
its ten `std5` lives; 2,740 units and above wait for the large lives now running to end.
*Stated* (beside the fixed-range head's ten lives a size, the table above: means 0.10, 0.29, 0.33, 0.35, 0.37,
0.37, with one life in ten far under its fellows at most sizes): (1) at 64 units the dark is at its control's
level (under 0.15) in three of three; (2) at 84 units above twice its control in at least two of three (fixed
range: nine of ten); (3) at 108, 172, 460 and 756 units above twice its control in at least two of three at
each size and in at least eleven of the twelve lives, and each size's mean of three within 0.10 of the
fixed-range mean at that size; (4) the range learned ends at 23 degrees or more at every size from 84 units
up; at 64 units, where the head hardly turns to a sound, I do not know where it ends: read. If (1) to (3)
hold, the paper's size curve can be said of the pain-on head; if one fails, the pain-on curve is shown beside
the fixed one and the difference said. Three lives a size cannot show a difference smaller than about 0.10.

### The real rooms on the pain-on head: stated 2026-12-13 08:47, before any is run

The ten real-room lives read on 2026-12-12 ran without the neck's body (experiments/orient_gaze_starss.py had
neither `JOINT` nor `RANGE`: seen today while preparing this). With the range fixed nothing acts on the joint's
afferents, so those lives behaved as the fixed-range head does and the paper's row stands as it is; what they
lack is only the joint's readings. The script now takes `JOINT=1` and `RANGE=1` as the simulated life does (off unless asked for;
a smoke life of one recording ran whole, the range moving from 15.0). Ten lives, **the same seeds 0 to 9** (a
seed here names which forty recordings are lived in and which eight examine, and the earlier read showed a
life's score goes with its seed: so each life is set beside its own earlier twin), one after another under
4.5 GB (`organic-real5`, out/tmp/real5.sh, logs out/bench/orient_gaze_starss_std5_s0..9.log; started by
`organic-real5-go` when the other launchers have ended and 7 GB are available; some three hours a life;
*09:28: that launcher was stopped before it started anything and `organic-s2s-go` starts these lives instead,
after the sim-to-sim examination in Isaac, which takes the first room in memory: docs/RESEARCH_SIM2SIM.md*).
*Stated:* (1) camera dark above its control in at least nine of ten and above twice its control in at least
seven (the lives without the joint: ten and eight; mean 0.33 against 0.09); (2) the mean in the dark within
0.05 of 0.33, and a life within 0.10 of its twin of the same seed in at least seven of ten; (3) the two weak
seeds (2 and 3: 0.16 and 0.15) stay under 0.25 (held at two to one: that read said the weakness is the head's,
and the head is not the same head now); (4) the range: in real rooms I do not know where it ends (the
recordings' speakers are spread less evenly than the simulated room's voices): read. The fatigue's meter is
not in this script's examination: the range is what is read of the joint here, and said so.


*Sizes on the pain-on head, as they end (21:04, 2026-12-13; not a read: the read is when the eighteen are whole).*
Four lives whole: the three at 64 units (read before) and the first at 84 units (seed 130): camera dark 0.322
against its control 0.067, both senses 0.319, ears off 0.118, born 0.128. Fourteen run or wait.

*Real rooms on the pain-on head, as they end (23:45, 2026-12-13; not a read: the read is when the ten are whole).*
The first life (seed 0): camera dark 0.451 against its control 0.10 (its twin without the joint: 0.367), both
senses 0.436, born 0.182; the range learned ends at 23.7 degrees. Nine run one after another.

### The sizes on the pain-on head, read (02:07, 2026-12-14; eighteen lives whole, no errors; out/tmp/read_size5.py)

| units | dark, seeds 130, 131, 132 (mean) | control | both senses | ears off | range learned | fatigued |
|---|---|---|---|---|---|---|
| 64 | 0.088, 0.103, 0.076 (0.089) | 0.123, 0.114, 0.056 | 0.113, 0.162, 0.111 | 0.094, 0.112, 0.103 | 14.8, 14.9, 14.6 | 0, 0, 0 |
| 84 | 0.322, 0.194, 0.268 (0.261) | 0.067, 0.076, 0.075 | 0.319, 0.176, 0.315 | 0.118, 0.093, 0.109 | 23.5, 14.0, 14.8 | 0, 0.006, 0 |
| 108 | 0.342, 0.324, 0.309 (0.325) | 0.073, 0.069, 0.060 | 0.355, 0.336, 0.315 | 0.110, 0.152, 0.121 | 24.0, 19.9, 24.0 | 0.017, 0, 0 |
| 172 | 0.366, 0.318, 0.389 (0.358) | 0.090, 0.040, 0.062 | 0.341, 0.333, 0.386 | 0.134, 0.151, 0.163 | 23.7, 24.0, 24.0 | 0.048, 0.015, 0.009 |
| 460 | 0.376, 0.287, 0.437 (0.367) | 0.094, 0.058, 0.086 | 0.396, 0.277, 0.419 | 0.161, 0.200, 0.150 | 24.0, 20.1, 24.0 | 0.015, 0.133, 0.007 |
| 756 | 0.397, 0.332, 0.419 (0.383) | 0.089, 0.047, 0.078 | 0.390, 0.358, 0.442 | 0.206, 0.233, 0.213 | 24.0, 23.9, 24.0 | 0.008, 0.066, 0.041 |

1. *At 64 units at its control's level (under 0.15) in three of three*: **holds**.
2. *At 84 units above twice its control in at least two of three*: **holds** (three of three).
3. *At 108, 172, 460, 756 above twice the control in two of three at each and in eleven of twelve; each mean
   within 0.10 of the fixed-range mean*: **holds** (twelve of twelve; apart 0.005, 0.008, 0.003, 0.013; at 84
   units 0.029, at 64 units 0.011).
4. *The range ends at 23 degrees or more at every size from 84 units up*: **fails**: eleven of fifteen lives;
   14.0 and 14.8 at 84 units (seeds 131, 132), 19.9 at 108 (seed 131), 20.1 at 460 (seed 131, which is also
   that size's lowest life and its most fatigued, 0.133). At 64 units the range stays at 15 (read).
**By the statement's own rule (1 to 3 hold): the paper's size curve can be said of the pain-on head.** Put in
the draft (section 5, a table and a paragraph after the fixed-range table; the Doc is not yet brought to it).
Seed 131 is the low life at 84, 172 (lowest of three), 460 and 756: one life in three low at most sizes, as
one in ten was on the fixed-range head. Not read here: 2,740 units and above on the pain-on head (the large
lives are still living).

*Real rooms on the pain-on head, as they end (06:55, 2026-12-14; three of ten; not the read).* Seeds 0, 1, 2: dark
0.451, 0.449, 0.368 (controls 0.100, 0.082, 0.050; their twins without the joint 0.367, 0.370, 0.162); both
senses 0.436, 0.452, 0.361; the range learned 23.7, 22.2, 21.2. Seed 2 was one of the two weak lives of the
earlier ten: on this head it is not weak (statement 3 held it would stay under 0.25: not so for seed 2; seed 3
is living now).

*Real rooms on the pain-on head, as they end (10:42, 2026-12-14; four of ten).* Seed 3, the other weak life of the
earlier ten (0.149): dark 0.231 against its control 0.129 (above it, not twice it); both senses 0.225; range
23.8. Statement 3 (the two weak seeds stay under 0.25): seed 3 holds, seed 2 does not (0.368).

*Real rooms on the pain-on head, as they end (17:10, 2026-12-14; six of ten; out/tmp/read_real5.py).* Seed 4: dark
0.432 (control 0.085; its twin without the joint 0.446), both senses 0.434, range 19.8. Seed 5: dark 0.384
(control 0.047; twin 0.425), both senses 0.378, range 21.3. On the six whole: dark above its control in six,
twice it or more in five (seed 3 the one); mean dark 0.386 against the twins' 0.330; within 0.10 of the twin in
five; controls' mean 0.082. Seeds 6 to 9 are to come, one at a time.

*Real rooms on the pain-on head, as they end (21:05, 2026-12-14; seven of ten).* Seed 6: dark **0.158 against its
control 0.154** (its twin without the joint 0.312), both senses 0.164, range 23.3: this life does not orient by
ear. On the seven: dark above twice its control in five (seeds 3 and 6 not), so statement 1 (at least seven of
ten) needs all three still to come; within 0.10 of its twin in five (seeds 2 and 6 not), statement 2 needs two
of three; mean dark 0.353.

*Real rooms on the pain-on head, as they end (00:10, 2026-12-15; eight of ten).* Seed 7: dark **0.435** (control 0.080;
its twin without the joint 0.380), both senses 0.427, range 23.1. On the eight: dark above twice its control in
six (seeds 3 and 6 not), so statement 1 needs seeds 8 and 9 both; within 0.10 of its twin in six, statement 2
needs one of the two; mean dark 0.364 against the twins' 0.330.

*Real rooms on the pain-on head, read whole (04:17, 2026-12-15; ten of ten; out/tmp/read_real5.py).* Seed 8: dark **0.071
against its control 0.063** (its twin 0.365; born 0.249), both senses 0.084, range 23.7: does not orient. Seed 9:
dark 0.357 (control 0.090; twin 0.307), range 23.5. On the ten: dark 0.451, 0.449, 0.368, 0.231, 0.432, 0.384,
0.158, 0.435, 0.071, 0.357 (mean **0.334**; controls 0.047 to 0.154, mean 0.088; both senses mean 0.331).
(1) above its control in ten and above twice it in seven: **holds as worded**, though two of the ten (seeds 6 and 8)
are at their control in substance (by 0.004 and 0.008). (2) mean within 0.05 of 0.33 (**0.334, holds**) and within
0.10 of its twin in seven of ten (**seven, holds**: seeds 2, 6, 8 not). (3) the two weak seeds stay under 0.25:
**fails** (seed 2 at 0.368; seed 3 0.231 holds). (4) the range: 19.8 to 23.8 (simulated room: 24). *What it says*:
the mean is the same, the poor lives are other lives (two strong ones on the fixed range, 6 and 8, do not orient;
one weak one, 2, is strong): two or three lives in ten learn poorly in real rooms, and which ones changes with the
head, so the weakness is a life's, not its recordings'. In the paper (section 3, after the real rooms).
