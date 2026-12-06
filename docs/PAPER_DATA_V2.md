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

