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
| prey, half buzzing, by sense, with the control | 3 read (prey3f_s6..8: both senses 1.44-2.62 a minute, ears off 1.06-1.56, dark 0.81-0.94, control 0.25-0.31) |
| prey with a store and hunger, the range learned | 3 read (store3_s10..12: 2.00-2.38 a minute, never empty, the store full and the range at its stop: the world is too rich for this head, docs/RESEARCH_LADDER_PREY.md section 29); run again in a poorer world (a prey worth 0.025), under two rules and two prey speeds with the lead: **12 read** (rule*_sp*_s40..42, docs/RESEARCH_LADDER_PREY.md section 35 read): hold-slow never empty (store 0.71-1.00), hold-fast ends empty (8-26 minutes empty), strike always full; the range leaves its stop only under hold among fast prey (16.7-21.5 against 24) |
| the typical controllers among prey | read (experiments/orient_baselines_prey.py; they do not use the head) |
| raised blind | **3 read** (blind4_s30..32): in the dark 0.08, 0.09, 0.08, the same as with the ears in another room, and not one saccade called by sound; with both senses as adults 0.09-0.17. A head that never saw does not turn to a voice |
| raised deaf | **3 read** (deaf4_s30..32): in the dark 0.06, 0.09, 0.12, the control's level, no saccade called by sound; by sight 0.14-0.19 |
| the life's curve in the dark, to 120 minutes of the ears' life | **3 read** (curve4_s30..32), bearing in the dark at 0, 2, 5, 10, 15, 20, 30, 45, 60, 90, 120 min, mean of three: 0.09, 0.17, 0.31, 0.31, 0.37, 0.39, 0.41, 0.44, 0.41, 0.42, 0.42 (the three at 120: 0.34, 0.42, 0.49); the control at the end 0.09, 0.09, 0.07. Most of it is there by 5 minutes (0.30-0.32 in three of three; at 2 minutes two of three have left the control's level), it rises to about 20-45 minutes and is flat after; height error 10-13 degrees from 2 minutes on |
| ten bodies never met, each to 60 minutes | **3 read** (bodies4_s30..32; out/tmp/read_bodies.py), bearing in the dark; before: 0.35, 0.42, 0.46 (control 0.10, 0.10, 0.08). Mean of three at once / after 10 / 30 / 60 minutes: eye half as strong 0.32 / 0.43 / 0.42 / 0.42; eye half again as strong 0.40 / 0.40 / 0.43 / 0.42; neck half as strong 0.34 / 0.43 / 0.44 / 0.43; neck half again as strong 0.42 / 0.44 / 0.42 / 0.41; neck sluggish 0.40 / 0.42 / 0.41 / 0.42; neck three times heavier 0.41 / 0.43 / 0.41 / 0.43; orbit narrower 0.38 / 0.38 / 0.37 / 0.39; ears half again as far apart 0.43 / 0.42 / 0.41 / 0.42; a magnifying lens 0.41 / 0.40 / 0.40 / 0.40; one ear plugged (levels alone) 0.08 / 0.16 / 0.20 / 0.26 (the three: 0.18, 0.18, 0.41). **Nine of ten are absorbed**: only a weaker eye and a weaker neck cost anything at once (0.32, 0.34) and both are back by 10 minutes in three of three; the narrower orbit stays 0.02-0.04 under; the plug with levels alone is the one not absorbed in an hour (see its own row). Height error 5-12 degrees throughout |
| one ear plugged, to 120 minutes, with levels alone and with the mammal's timing cells | **3 read each** (plug4_levels_s30..32, plug4_mammal_s30..32), bearing in the dark before; at once; after 10, 30, 60, 120 min. *Levels alone*: 0.38, 0.42, 0.46; at once 0.10, 0.08, 0.07 (the control's level); then 0.14, 0.10, 0.18; 0.11, 0.12, 0.13; 0.12, 0.17, 0.38; 0.18, 0.28, 0.41: back in one life of three by 120 minutes. *With timing cells*: 0.37, 0.39, 0.48; at once 0.13, 0.10, 0.07; then 0.23, 0.36, 0.40; 0.32, 0.34, 0.41; 0.34, 0.38, 0.44; 0.37, 0.39, 0.45: back in three of three, most of it by 10 minutes. The share of the map's weight on the cells of level goes from 0.63-0.65 to 0.21-0.22 in the three: the map moves onto the cue the plug left whole. *Against what was stated*: **fails**: at once the loss is the same with and without timing cells (both at the control's level); what the timing cells give is the way back. Still owed (external review): the timing cells silenced, with a matched control |
| heads put into the trapping state | **6 read** (out/bench/orient_gaze_escape_std4.log): every head leaves the stop 1.6 seconds after being put there and is never at it again (share of the time 0.00); the reflex, set to nil, is back at 0.70-0.99 of the whole turn after eight minutes. As stated. **For the paper: on the standard head the way out is a given reflex of posture (the tilt's return); the earlier head's numbers are the record of a head without it** |
| recordings of real rooms | the first three lives (`organic-real-std4-s0..2`) were stopped by their 2 GB cap, one at 42 minutes and two in the control (it holds two recordings at once); before that, two had read 0.37 and 0.16 in the dark, **without their control, so nothing is said of them**. Running again since 04:38 one after another under a 3 GB cap (`organic-real-std4b`, out/tmp/tick0437.sh; logs orient_gaze_starss_std4b_s0..2.log; about 70 minutes a life). *Stated before, unchanged*: in the dark above the control in at least two lives of three. **First life read (05:44)**: with both senses 0.38, camera dark 0.37, control 0.09 (born 0.18, eyes only 0.12): above its control; **second life read (07:31)**: both senses 0.37, dark 0.37, control 0.11: **the statement holds already (two of three above their control, by more than three times)**; the third life is running |
| another renderer | 3 lives one after another since 03:14 (`organic-isaac-std4`, one instance; logs orient_gaze_isaac_std4_s30..32.log). *Stated before*: in the dark above twice the control in three of three (the earlier head: 0.29-0.35 against 0.06-0.13). **First life read (06:36)**: with both senses 0.37, camera dark 0.37, control 0.10 (born 0.11, eyes only 0.09, ears off 0.11): above twice its control; a life takes about three hours here, the second is running |
| the sizes | **64, 84 and 108 units read (2026-12-07 05:42; three lives each, logs orient_gaze_size4_*.log, out/tmp/tick0440.sh).** Camera dark / control, by life: **64 units** (4 x 2 sites, 4 direction cells, 80 learned weights) 0.07 / 0.10, 0.13 / 0.08, 0.12 / 0.14; **84** (6 x 4, 8 cells, 172 weights) 0.28 / 0.08, 0.29 / 0.10, 0.42 / 0.07; **108** (8 x 5, 16 cells, 356 weights) 0.36 / 0.09, 0.40 / 0.10, 0.41 / 0.08; 244 is the standard life above (mean 0.38). Height error in the dark 12, 8 to 11, and 6 degrees. *Stated before*: at 64 the dark at the control's level (under 0.15) in three of three: **holds**; at 108 above twice its control in three of three: **holds** (four times). Nothing was stated for 84 before it was read: three of three above twice their control (the earlier head: one of three fully), so on this head **the ability comes in between 64 and 84 units**, and 108 units already stand at the level of 244. The 64-unit head learns its eye's map (slope 0.89 to 0.98) but its sound map barely follows the place of the sound (r 0.05 to 0.33; 0.52 to 0.64 at 84) and it hardly turns to a sound at all (0.0 to 0.3 saccades a second in the control, 1.5 at 84 and 108). Three lives a size, one exam each: an order, not a law. **Next, stated 05:42 before they run**: (a) 172, 460 and 756 units: each above twice its control in three of three, and each size's mean within 0.06 of 0.38 (size adds nothing above 108); (b) the four side sizes, one part grown alone: 4 x 2 sites with 16 cells (76 units) and 8 x 5 with 4 cells (96) both have their mean above 64's (0.11) and under 108's (0.39): neither part alone is the missing one; 6 x 4 with 16 cells (92) has a mean no lower than 6 x 4 with 8 (0.33) less 0.03; 8 x 5 with 8 cells (100) is above twice its control in three of three. Then 2,740 and 6,004. **172, 76 and 96 units read (06:35)**, camera dark / control by life: **172** (12 x 8, 24 cells, 756 weights) 0.34 / 0.09, 0.40 / 0.11, 0.43 / 0.08, mean 0.39: (a) **holds for 172** (460 and 756 to run). **76** (4 x 2 sites, 16 cells) 0.07 / 0.09, 0.13 / 0.08, 0.12 / 0.12, mean 0.11, the same as 64 units to two places: **(b) fails for this one**: sixteen direction cells on a 4 x 2 map add nothing. This head hardly turns to a sound at all (0.03 to 0.29 saccades a second in the control, as at 64 units; 1.4 to 1.6 at every other size), so its gaze rests where the 64-unit head's rests and the two score alike. *A limit of the measure, to be said with it*: the camera spans about 114 degrees across, so a site of the 4 x 2 map is about 28 degrees wide, wider than the 15-degree window that counts as on the talker; this map could hardly pass whatever its ears. **96** (8 x 5 sites, 4 cells) 0.16 / 0.09, 0.07 / 0.08, 0.29 / 0.09, mean 0.18: between 64's and 108's, as stated; it turns as often as the larger heads (1.4 to 1.6 a second) but lands by life: one orients (three times its control), one weakly, one not at all (its sound map does not follow the sound: r -0.01). So the two parts fail differently: **a coarse map does not turn, whatever its ears; few direction cells turn without aim**. Running since 06:35: 6 x 4 with 16 cells, 8 x 5 with 8, and 460 units (out/tmp/tick0637.sh). **92, 100 and 460 units read (07:31)**, camera dark / control by life: **92** (6 x 4 sites, 16 cells) 0.34 / 0.09, 0.24 / 0.08, 0.37 / 0.07, mean 0.32: **holds** (no lower than 0.30; the same map with 8 cells: 0.33, so the eight more cells add nothing on this map). **100** (8 x 5 sites, 8 cells) 0.29 / 0.08, 0.33 / 0.09, 0.38 / 0.10: **holds** (three of three above twice their control; with 4 cells one of three, with 16 all three at 0.36 to 0.41). **460** (24 x 15, 48 cells, 2,916 weights) 0.40 / 0.09, 0.40 / 0.10, 0.45 / 0.08, mean 0.42: (a) **holds for 460**. So far, by units: 64 and 76 at their control; 96 by life; 84, 92, 100 at 0.32 to 0.33; 108 to 460 at 0.39 to 0.42 (244: 0.38). Running since 07:31: 756 units, three lives (`organic-size4-32x20-s30..32`), and three of 2,740 (`organic-size4-64x40-s30..32`; out/tmp/tick0732.sh). *Stated 07:32 before they are read*: 2,740 above twice its control in three of three with its mean within 0.06 of 0.38, as (a) |

