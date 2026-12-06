# Orienting: the first emergent capability (plan, 2026-12-02 21:00)

From the first meeting with the robotics and neuroscience colleagues (Kris, 2026-12-02): the simplest robotic
experiment possible, a neck with two axes (pan and tilt), a camera and two microphones, joined to the learner, to see
whether **turning to look at whoever speaks or moves in the room emerges from the network**, with no training signal
and no controller written by hand. Then: does it **take in a new sense** (sound added to sight) and control better, and
does it **keep doing the task when a sense is taken away** or the body changes (a camera moved, a motor swapped)?
Robot learners in production fail at what wears the body (motors that tire or overheat), so the body's own signals
(heat, effort, the "lactate" of a muscle) come in as senses too. Movement first, as in animals; language and world
knowledge after.

## Why orienting, and what biology says it is built from

- Newborns turn toward a sound within seconds of birth, crudely, and the response changes over the first months
  (Muir & Field 1979; Clifton et al. 1981). Turning to a face or a moving thing is the first skill of the eyes.
- The superior colliculus holds aligned maps of visual, auditory and body space and drives orienting; its auditory map
  is **calibrated by vision during development**: owls raised with prisms shift their auditory map to match what they
  see (Knudsen & Knudsen 1989; Knudsen 2002), and ferrets with an ear plugged relearn to localise sound with training
  (Kacelnik et al. 2006). Blind animals and people still orient to sound, often better (cross-modal plasticity).
  Exactly the three tests a colleague proposed: a sense added, a sense removed, a body changed.
- The motor side is learned by babbling and its consequences: a movement made, what the senses then report
  (sensorimotor contingencies, O'Regan & Noë 2001; reafference and efference copy, von Holst & Mittelstaedt 1950); an
  inverse model forms from motor exploration by Hebbian association (Hanuschkin et al. 2013; Rolf, Steil & Gienger
  2010 goal babbling). What makes a movement worth repeating is intrinsic: what lands in the fovea is new or
  informative (curiosity and learning progress: Oudeyer & Kaplan 2007; the colleagues' maximum occupancy principle,
  Moreno-Bote et al. 2026: an agent that keeps its future options open moves to see).
- The body's state: muscle metabolites (lactate, H+, ATP) excite group III/IV afferents that signal fatigue and pain
  and turn down the central motor drive (Amann et al. 2011); homeostatic reinforcement learning makes the reduction of
  such a drive the reward (Keramati & Gutkin 2014). A motor that heats up becomes a body signal that the learner
  learns to avoid, not a rule.

## Stages

### Stage 0 — now, kid-a live with the PC's camera (and a two-microphone headset if one is at hand)
- **A virtual neck**: the brain sees only a window of the camera's wide frame (its field of view) and has a pan/tilt
  "motor" that moves the window with inertia and a speed limit; the rest of the frame reaches it only as a coarse,
  low-resolution periphery (the magnocellular glance the eye already has). Moving the window is an action like typing
  a key.
- **Sound direction**: with two microphones, the level and timing differences between them (ILD/ITD), as a population
  code of direction cells (no formula of direction given: the cells are tuned at random and the map is calibrated by
  what vision finds, as in the owl).
- **No orienting rule**: the motor units start with random links; the window moves by babbling; what is learned is
  which motor command, from which state of the periphery and the ears, brings something new to the centre of view
  (a three-factor rule: Hebbian eligibility between sensory state and motor command, times an intrinsic signal: the
  rise in what the fovea reports as new). The existing hard-wired saliency saccade stays as the innate reflex it is,
  and is measured as the baseline to beat, then taken away.
- **Tests** (each against a random-movement control and the innate reflex, three seeds): a person who speaks or moves at
  a place in the frame; the share of time they are in the window, the time to turn, the angle error. Conditions: sight
  only; sound only (the camera dark); both. Adaptation: the two microphone channels swapped (the owl's prism for the
  ear), the window's motor gain doubled (a new motor), the camera covered after learning with both.
- Text keeps coming in as before; the focus moves to movement.

### Stage 1 — a simulated room
- A pan-tilt head with a camera in a simulated room, people (or moving textured shapes) that talk and walk, sound
  rendered to two ears with the room's echo. **MuJoCo** (runs on this machine's CPU and GPU, open source, pip) with
  **pyroomacoustics** for the room sound is the light choice now; **NVIDIA Isaac Sim** gives photorealism but wants a
  bigger GPU than the RTX 3070 (8 GB), so it waits for the bigger machine. Both raise the learner much faster than the
  clock and cannot break a motor.
- Body signals simulated: each motor's temperature rising with effort and falling at rest, its current, its position
  error; sent in as senses.
- The same tests, plus: a motor made weaker or slower mid-life; the camera's mount moved.

### Stage 2 — the real neck
- Two smart servos with temperature, current and position feedback (for example Dynamixel XL330 or XC330 on a U2D2
  adapter), a USB camera, two microphones at ear distance. Under 300 USD. A colleague's lab for the build.
- The learner raised in simulation goes on the neck: does it adapt to the real body (a body change it has never met)?
  Then the same three tests in the real room; the servos' heat and effort as senses.

## What counts as emergence (decided before measuring)
- Orienting that the controls do not show (random movement; a learner with the learning switched off), that grows over
  its life, and that **generalises**: to people and voices never seen, to places in the room never used, after a sense
  is added or removed, after the body changes. Every one with three seeds and its control. Observations are recorded as
  they are; none is a gate or a target.

## Order of work
1. Stage 0 offline first: recorded webcam video with a person moving and speaking (and synthetic sources), the virtual
   neck, the learner; the tests above. Then on the page.
2. Stage 1 when stage 0 shows orienting emerging (MuJoCo + pyroomacoustics in .venv).
3. Stage 2 with the colleagues.

## Results so far (synthetic world, stage 0; experiments/orient_lab2.py; three seeds)

**2026-12-02 23:19 — the map calibrates by itself and orienting emerges to the level of a hand-written reflex.** The
colliculus-style head (organic/orient.py `CollicularHead`), born with a rough map at a third of the gain, babbling and
looking for 30 simulated minutes, its map calibrated only by its own movements (the whole view's shift against the
command that caused it): time with the target in the fovea **0.14 / 0.18 / 0.16 born → 0.41 / 0.39 / 0.40 after**; the
hand-written reflex (turn to the strongest change) 0.36 / 0.42 / 0.37. The map's gain went from 0.33 to 0.64 (r 0.89).
Earlier designs: motor units taught by reward alone learned nothing in an hour; a fovea-patch match taught a map of a
quarter the right size (LOOP.md 22:20, 22:47).

**Sound, first version (23:19), mixed**: with sound added for 30 minutes the time on target went 0.39 → 0.29 and 0.40 →
0.49 in two seeds and collapsed to 0.01 in the third; with the camera dark, turning to the speaker within 3 s 0.47 and
0.30 against the uninformative-sound control's 0.14 and 0.24, and 0.20 against 0.18 in the third. The sound map, added
to sight as it was, grew until it outweighed it. Joined now as multisensory enhancement (a sound strengthens what is seen
where they agree, and pulls on its own only relative to its strongest place): rerunning.

**A stronger neck (gain doubled), eyes only**: the map recalibrates within 5 minutes (its gain 0.64 x 2 = 1.28 → 1.06 →
0.91) and orienting holds (0.60 → 0.40-0.44 on target). **Ears swapped** (first version): the first turn goes to the wrong
side at once (toward the target 0.35-0.46), and back toward it after 15 minutes with sight in one seed of three (0.62).

**2026-12-03 00:06 — the five questions, three seeds, the sound map now an azimuth row (two ears without pinnae give
no height; as a full map its strongest site pulled the tilt to its end).** Synthetic world, 80 targets a test, learning
off in tests; s0 / s1 / s2:

| question | measure | s0 | s1 | s2 |
|---|---|---|---|---|
| does orienting emerge? | time on target: born → after 30 min of babbling and looking (reflex) | 0.14 → **0.41** (0.36) | 0.18 → **0.39** (0.42) | 0.16 → **0.40** (0.37) |
| is a new sense taken in? | turned to the target within 3 s: eyes only → eyes and ears after 30 min with sound | 0.48 → 0.47 | 0.47 → **0.58** | 0.48 → **0.57** |
| | time on target, same | 0.41 → 0.30 | 0.39 → **0.45** | 0.40 → **0.43** |
| does it work with a sense cut? | camera dark, turned to the speaker within 3 s: ears learned / ears never paired with sight / sound that never matches anything | **0.42** / 0.21 / 0.29 | **0.38** / 0.32 / 0.24 | **0.41** / 0.22 / 0.25 |
| does it adapt to a changed sense? | ears swapped, camera dark: at once → after 15 min with sight | 0.11 → **0.48** | 0.18 → **0.32** | 0.17 → **0.40** |
| does it adapt to a changed body? | neck twice as strong, time on target: at once → after 15 min | 0.45 → 0.45 | 0.53 → 0.47 | 0.56 → 0.50 |

What emerged and what was given: the drive to look at what changes is innate (as a newborn's), and so is a rough
topography of the map (as the colliculus's, laid out before birth); **where to turn** is calibrated by its own
movements, **sound** comes to point where sight confirmed it, and **swapped ears** are realigned by sight within
minutes, as the barn owl's map is by its eyes. The body test is weak as built: the born map falls short, so a stronger
neck first helps; the map's own recalibration to a doubled gain was seen with the eyes alone (23:19: its gain 1.28 →
0.91 in 15 minutes). Next: real rooms (STARSS23), then the page's camera and a two-microphone headset.

**2026-12-03 02:07 — real rooms (STARSS23: 156 recordings of people talking, walking, knocking and playing in real
rooms, 360-degree video and Ambisonic sound; experiments/orient_starss.py). Each seed's head lives in 40 recordings and
is tested on 8 others; measured: while someone speaks, the share of time they are within +-15 degrees of the head's
azimuth (a head pointing anywhere: about 0.08).**

| | s0 | s1 | s2 |
|---|---|---|---|
| born, eyes and ears | 0.08 | 0.09 | 0.16 |
| lived with eyes only, tested with eyes | **0.17** | **0.13** | **0.19** |
| lived with eyes and ears, tested with both | 0.10 | 0.13 | 0.15 |
| same, camera dark | 0.09 | **0.11** | **0.16** |
| control: camera dark, ears hearing another recording | 0.13 | 0.09 | 0.09 |

Sight's calibration carries to real rooms: orienting to speakers improves on all three seeds. Sound is weaker there:
in the dark it beats the control in two seeds of three, and added to sight it lowered the score in two. In a real room
many things sound at once and the walls return every sound: the ears' level difference correlates 0.63 with a lone
speaker's azimuth but 0.16 over all speech moments (00:38). Next, from biology: the precedence effect (direction read
from the onset of a sound, before its echoes arrive: Litovsky et al. 1999), so the ears report a direction only when
a sound begins.

**2026-12-03 03:24 — the precedence effect (the ears report a direction only at a sound's onset, the level a nat above
its half-second mean; `PRECEDENCE=1`), same recordings and seeds; without → with:**

| | s0 | s1 | s2 |
|---|---|---|---|
| lived with eyes and ears, tested with both | 0.10 → 0.12 | 0.13 → 0.12 | 0.15 → 0.11 |
| same, camera dark | 0.09 → 0.08 | 0.11 → 0.12 | 0.16 → 0.10 |
| control: camera dark, ears hearing another recording | 0.13 → 0.12 | 0.09 → 0.09 | 0.09 → 0.08 |

No gain: in the dark it still beats the control in the same two seeds, and one seed fell. Not adopted. Before trying
more on the sound, the cue itself is being measured (experiments/orient_cue.py): how well the ears' level difference
tells the side of a sound of any class (the head turns to a knock or a phone as much as to a voice, and only speech
was scored), at every step and at onsets only.

**2026-12-03 03:47 — the cue is good; the map is what is weak.** The two virtual ears' level difference against the
side of the labelled sounds, head facing front, 24 recordings (experiments/orient_cue.py):

| steps | every step | onsets only |
|---|---|---|
| one sound, any class | r 0.67 (44,956 steps) | r 0.75 (12,256) |
| one sound, speech | r 0.66 (20,910) | r 0.78 (7,429) |
| any sounds (the mean side of all) | r 0.60 (60,740) | r 0.69 (16,669) |

The 0.16 read at 00:38 was speech alone while other sounds played. The ears do tell the side in real rooms; onsets
tell it better but are a quarter of the steps, which is why the precedence effect did not pay. What fails is the sound
map learned from sight: it ties a sound to the strongest change seen at that moment, and in a room that is as often
someone walking as the one who sounds. Next: binding by synchrony (sight tied to sound where its change rises and falls
with the sound's level over the last second: organic/orient.py `bind_sync`; `BIND=sync`), and every class of sound
scored, not speech only (`any_on_yaw`).

**2026-12-03 04:02 — the head on a flat camera (experiments/orient_camera.py: the front 70 x 40 degrees of the 360
videos as a laptop's camera; a window of half its height moved by the head; 8-10 unseen recordings; the share of time
a speaker in the camera's view is inside the window).** Inconclusive, set aside:

| | s0 | s1 | s2 |
|---|---|---|---|
| a still window in the middle | 0.008 | 0.42 | 0.00 |
| the head as born | 0.013 | 0.22 | 0.002 |
| born, after living in 30 camera crops | 0.011 | 0.24 | 0.003 |
| calibrated in the synthetic world first | 0.011 | 0.21 | 0.001 |
| the same, after living in 30 camera crops | 0.005 | 0.21 | 0.001 |

Living in the crops changed nothing, and the numbers follow where the speakers happen to stand in each seed's test
recordings. These runs began before the neck reported its stop (03:03), so at the frame's edges the map learned that
a turn moves nothing. The page's own exam (one person speaking to a laptop camera, 30 clips) replaces this test.

**The page's gaze exam (experiments/gaze_exam.py, 30 clips, the page's settings), the page's eye read again today:**
the face's centre inside the window 0.82 (a still window in the middle: 0.84; one of the nine places at chance:
0.41); the window's middle on the face 0.68 (still middle: 0.49); 0.84 jumps a second; a stay with the face 1.15 s.
The learned head, born on the page, is being read on the same thirty.

**04:13 — the learned head on the page's exam, born there (living through the thirty clips, 10 minutes):** the face's
centre inside the window **0.48** (the page's eye 0.82, a still middle window 0.84, a place at chance 0.41); the
window's middle on the face 0.27 (0.68). Far below the page's eye. Two causes seen: the babble never rests (a command
renewed every 0.4 s, so with nothing standing out the window sweeps, and on a frame 30 degrees across it lies against
the edges), and a head born on the page has had ten minutes to calibrate. Next: babbling as turns and holds
(`babble_saccades`: a burst of 0.3 s, then a fixation of about 0.6 s, as an infant's spontaneous saccades), checked on
the five synthetic questions (three seeds), and heads raised 30 minutes in the synthetic world carried to the page.

**04:32 — the five synthetic questions with babbling as turns and holds (`BABBLE_SACCADES=1`), against the
continuous babble (00:06 table); s0 / s1 / s2:**

| measure | continuous | turns and holds |
|---|---|---|
| time on target after 30 min, eyes only (reflex) | 0.41 / 0.39 / 0.40 (0.36 / 0.42 / 0.37) | 0.34 / 0.37 / 0.31 (0.37 / 0.40 / 0.33) |
| camera dark, turned to the speaker within 3 s: ears learned | 0.42 / 0.38 / 0.41 | 0.41 / 0.43 / 0.49 |
| the same, ears never paired with sight / sound that matches nothing | 0.21 / 0.32 / 0.22 ; 0.29 / 0.24 / 0.25 | 0.17 / 0.21 / 0.24 ; 0.20 / 0.27 / 0.20 |
| ears swapped: at once → after 15 min | 0.11 → 0.48 / 0.18 → 0.32 / 0.17 → 0.40 | 0.10 → 0.33 / 0.23 → 0.38 / 0.12 → 0.33 |
| neck twice as strong: at once → after 15 min | 0.45 → 0.45 / 0.53 → 0.47 / 0.56 → 0.50 | 0.43 → 0.45 / 0.54 → 0.46 / 0.58 → 0.46 |

Every answer keeps its sign: orienting emerges, the ears are taken in and work in the dark above both controls (a
wider margin now), swapped ears are realigned. Sight alone holds the target a little less (a head that rests explores
less of a world where the target is often behind it).

**05:09 — heads raised 30 minutes in the synthetic world, carried to the page's exam (same thirty clips):**

| eye | face's centre in the window | quartiles over clips | window's middle on the face | a stay with the face |
|---|---|---|---|---|
| the page's eye (race of nine places, pursuit, hold) | **0.82** | 0.76 / 0.92 / 0.94 | **0.68** | 1.15 s |
| a still window in the middle | 0.84 | | 0.49 | |
| learned head, born on the page | 0.48 | 0.29 / 0.42 / 0.65 | 0.27 | 0.80 s |
| learned head raised in the synthetic world, continuous babble | 0.62 | 0.44 / 0.61 / 0.87 | 0.38 | 0.80 s |
| the same, babbling as turns and holds | 0.69 | 0.59 / 0.76 / 0.93 | 0.47 | 1.25 s |

Raised elsewhere, the head carries what it learned into a new body (a flat camera, another field of view) and does
better than one born there; resting between turns helps again. Still below the page's eye and a still window: with
nothing standing out at a moment it leaves the face. Next (running): the colliculus's fixation zone (`fixation_hold`:
the fovea's pool and the rest of the map inhibit each other, and the fovea holds the gaze while it has been the more
active over the last second; Munoz & Wurtz 1993), on the five synthetic questions and the page's exam. The page keeps
its own eye (`ORIENT` off) until the learned head matches it.

**05:36 — binding by synchrony in real rooms (`BIND=sync`), against the strongest-change binding (02:07); speech
within +-15 degrees, s0 / s1 / s2:**

| | strongest change | synchrony |
|---|---|---|
| lived with eyes and ears, tested with both | 0.10 / 0.13 / 0.15 | 0.11 / 0.15 / 0.10 |
| same, camera dark | 0.09 / 0.11 / 0.16 | 0.06 / 0.10 / 0.09 |
| control: camera dark, ears from another recording | 0.13 / 0.09 / 0.09 | 0.09 / 0.09 / 0.08 |
| any labelled sound, camera dark / control | | 0.08 / 0.16 / 0.13 ; 0.11 / 0.14 / 0.13 |

No gain: in the dark the head is at its control's level for any sound as for speech. With the precedence effect, two
mechanisms from biology for the real room's sound have now failed, while the cue itself is good (03:47). The map
learned from sight in a room is the open question; next it is read directly (where the sound map points for a lone
sound against where the sound is) before anything more is added.

**05:36 — the fixation zone's hold, synthetic questions (turns and holds → with the hold):** eyes-only time on target
0.34 / 0.37 / 0.31 → 0.27 / 0.30 / 0.31; eyes and ears turned-to within 3 s 0.43 / 0.53 / 0.55 → 0.48 / 0.50 / 0.68;
camera dark 0.41 / 0.43 / 0.49 → 0.30 / 0.42 / 0.45, its control 0.20 / 0.27 / 0.20 → 0.31 / 0.30 / 0.30; neck twice
as strong after 15 min 0.45 / 0.46 / 0.46 → 0.35 / 0.32 / 0.46. Worse in the synthetic world (it holds on a place
whose activity was only noise). The page's exam with it is running.

**06:03 — the fixation zone's hold on the page's exam (head raised 30 min in the synthetic world, turns and holds, the
hold on; same thirty clips): the face's centre in the window 0.80 (the page's eye 0.82), quartiles over clips 0.74 /
0.95 / 0.99 (the page's eye 0.76 / 0.92 / 0.94), the window's middle on the face 0.63 (0.68), a stay with the face
1.12 s (1.15 s).** The learned head now does what the hand-built eye does, its typical clip better; the hold that
hurt in the synthetic world (where the target always flickers) is what a face that speaks and pauses needs. One head
(seed 0); heads of seeds 1 and 2 are being raised and examined on the same clips before the page's eye is changed.

**06:03 — the real room's sound map read directly (experiments/orient_soundmap.py, seed 0, 20 recordings lived):**
the teacher is right: at the moments the map was taught with one sound playing, sight's locus and the sound agree
r 0.54, on the same side 0.75, within 15 degrees 0.60. The direction cells carry the side (a linear readout of them,
held out: r 0.44 with the sound's sine; the mean level difference alone 0.59). But the map learned points on the
right side 0.54 of the time (r 0.18). Suspect: the cells are read as departures from their mean over the last 5 s, so a
sound that goes on from one side stops counting after a moment. Being read with means of 50 s and 250 s.

**06:57 — three seeds on the page's exam (heads raised 30 min in the synthetic world with turns and holds and the
fixation zone's hold, carried to the page's camera; same thirty clips):**

| eye | face's centre in the window | quartiles over clips | window's middle on the face |
|---|---|---|---|
| the page's eye (hand-built: race of nine places, pursuit, hold) | 0.82 | 0.76 / 0.92 / 0.94 | 0.68 |
| learned head, seed 0 | 0.80 | 0.74 / 0.95 / 0.99 | 0.63 |
| learned head, seed 1 | 0.81 | 0.72 / 0.96 / 0.99 | 0.63 |
| learned head, seed 2 | 0.81 | 0.75 / 0.97 / 1.00 | 0.67 |

**The learned head matches the hand-built eye on three seeds, its typical clip better.** Nothing in it is a rule about
faces: it turns to what changes by itself, its map was calibrated by its own movements in another world (360 degrees,
another field of view), and the fovea holds what it has been watching. **On kid-a live since 06:57** (`ORIENT`, the
seed 0 head, out/live/orient_head.pkl; it keeps calibrating to the page's camera as it lives). The race and pursuit
still run beside it but no longer place the window. Back: remove the drop-in orient.conf and restart.

**06:57 — the sound map with the cells' usual activity averaged over longer (seed 0, 20 recordings lived):**

| mean over | teacher: same side / r | map, sounds within +-60: same side / r | map, all sounds: same side |
|---|---|---|---|
| 5 s (as before) | 0.75 / 0.54 | 0.54 / 0.18 | 0.63 |
| 50 s | 0.81 / 0.76 | 0.60 / 0.36 | 0.71 |
| 250 s | 0.75 / 0.52 | 0.61 / 0.25 | 0.76 |

Better (the map's side right 0.71-0.76 of all moments from 0.63), still far from its teacher. To be run through the
whole real-room test (orienting in the dark against the control) with the 50 s mean.

**08:00 — sound works in real rooms: the direction cells read against their usual activity over 50 s, not 5 s
(`S_MEAN_RATE=0.001`), same recordings and seeds; s0 / s1 / s2, a speaker within +-15 degrees (any labelled sound):**

| | 5 s (02:07) | 50 s |
|---|---|---|
| lived with eyes only, tested with eyes | 0.17 / 0.13 / 0.19 | 0.17 / 0.13 / 0.19 (the same life) |
| lived with eyes and ears, tested with both | 0.10 / 0.13 / 0.15 | **0.18 / 0.16 / 0.17** (0.21 / 0.20 / 0.25) |
| same, **camera dark** | 0.09 / 0.11 / 0.16 | **0.19 / 0.21 / 0.19** (0.21 / 0.24 / 0.26) |
| control: camera dark, ears from another recording | 0.13 / 0.09 / 0.09 | 0.10 / 0.09 / 0.10 (0.10 / 0.15 / 0.13) |

**In a real room, in the dark, the head now turns to who speaks twice as often as its control, on all three seeds**,
as well as it did with its eyes; with both senses it is at least as good as with sight alone (better in one seed).
The cue was always there and sight taught the right place (03:47, 06:03); what lost it was reading the direction cells
as departures from the last five seconds, so that a voice that went on from one side stopped counting. Adaptation in
the auditory pathway runs on many time scales at once, from a fraction of a second to tens of seconds (Ulanovsky et al.
2004), and the coding of spatial cues adapts to their statistics too (Dahmen et al. 2010); the single five-second scale
was my choice, not biology's (a fast and a slow scale together is the next form to try). Next: the page's whole head (turns and holds, the fixation zone, the 50 s mean) in real rooms and on
the five synthetic questions (running), so that one head answers in every world.

**08:22 — the page's whole head (turns and holds, the fixation zone, the 50 s mean) on the five synthetic questions,
against the first head (00:06); s0 / s1 / s2:**

| question | first head | the page's head |
|---|---|---|
| eyes only: born → after 30 min (reflex) | 0.14 / 0.18 / 0.16 → 0.41 / 0.39 / 0.40 (0.36 / 0.42 / 0.37) | 0.16 / 0.16 / 0.16 → 0.27 / 0.30 / 0.27 (0.37 / 0.40 / 0.33) |
| eyes and ears, turned to within 3 s | 0.47 / 0.58 / 0.57 | 0.43 / 0.64 / 0.63 |
| camera dark: ears learned / never paired / sound that matches nothing | 0.42 / 0.38 / 0.41 ; 0.21 / 0.32 / 0.22 ; 0.29 / 0.24 / 0.25 | **0.36 / 0.45 / 0.57** ; 0.12 / 0.18 / 0.19 ; 0.22 / 0.20 / 0.22 |
| ears swapped: at once → after 15 min | 0.11 → 0.48 / 0.18 → 0.32 / 0.17 → 0.40 | 0.13 → 0.31 / 0.12 → 0.43 / 0.14 → 0.31 |
| neck twice as strong: at once → after 15 min | 0.45 → 0.45 / 0.53 → 0.47 / 0.56 → 0.50 | 0.50 → 0.36 / 0.50 → 0.51 / 0.47 → 0.30 |

The answers about the senses all hold (hearing taken in, used alone above both controls by a wider margin, swapped
ears realigned). What the page's head gives up is sight alone in this world: it now holds a wandering, ever-flickering
target less than the reflex does (its first five minutes 0.46, then 0.26-0.31: the hold grows as its map sharpens),
and the stronger neck is not recovered in two seeds. On the page (a face that speaks and pauses) the same hold took it
from 0.69 to 0.80. The world decides what a mechanism is worth; recorded, not tuned away. Real rooms with this head:
running.

**08:53 — the page's whole head in real rooms; s0 / s1 / s2, a speaker within +-15 degrees in azimuth (and in
azimuth and height):**

| | first head, 50 s mean (08:00) | the page's head |
|---|---|---|
| lived with eyes only, tested with eyes | 0.17 / 0.13 / 0.19 (0.05 / 0.04 / 0.07) | **0.44 / 0.16 / 0.33 (0.34 / 0.13 / 0.24)** |
| lived with eyes and ears, tested with both | 0.18 / 0.16 / 0.17 (0.04 / 0.04 / 0.06) | 0.44 / 0.15 / **0.02** (0.06 / 0.01 / 0.00) |
| same, camera dark | 0.19 / 0.21 / 0.19 | 0.18 / 0.12 / 0.07 (height 0.00) |
| control: camera dark, ears from another recording | 0.10 / 0.09 / 0.10 | 0.06 / 0.13 / 0.00 |

With its eyes, the page's head (turns and holds, the fixation zone) is far better in real rooms than the first head:
a speaker in its fovea in both azimuth and height 0.13-0.34 of the time against 0.04-0.07; real rooms, like the page,
have people who speak and pause. With its ears it breaks: the height of its gaze leaves every speaker (0.00-0.06) and
one seed is lost. The sound's map has no height and was spread over a whole column, so its pull was that column's mean
tilt; once the map was calibrated unevenly in height, the tilt ran while anything sounded. Running: the sound placed at
the head's own level (`sound_horizon`), in real rooms and the synthetic world, three seeds each; the tests now report
where the tilt sits.

**09:20 — the sound at the head's level, synthetic questions (page's head → with it):** eyes and ears, time on target
0.32 / 0.40 / 0.45 → 0.21 / 0.09 / 0.23; camera dark turned-to 0.36 / 0.45 / 0.57 → 0.33 / 0.45 / 0.35 (controls 0.17 /
0.17 / 0.22, 0.17 / 0.17 / 0.26); neck twice as strong 0.50 / 0.50 / 0.47 → 0.25 / 0.08 / 0.33. Worse here: this
world's targets sit up to 40 degrees above and below, and a sound pulled to the horizon pulls the head off them. A
caution on this lab's numbers: the eyes-only phase, untouched by the change, read 0.27 / 0.30 / 0.27 → 0.37 / 0.26 /
0.42 between two runs (threads now capped at two, so the arithmetic's order changed and the run diverged): one run of
60 targets moves by about 0.1, so differences below that between configurations here are not results.

**09:51 — the sound at the head's level in real rooms did not help, and showed the real cause:** after the life with
ears the tilt sat at its stop 0.84-1.00 of every test's time (with both senses, in the dark, in the control), at 60
degrees, looking at the ceiling or the floor; after the life with eyes only it was there 0.04-0.08 of the time. The
sound was not pulling it: the tilt's stop was teaching the map wrong. A turn into the stop moves the view only sideways,
so the site found by the view's shift learned the whole command, tilt included, and the middle row came to command a
tilt toward the stop: a runaway that the second life finished. The same flaw was mended for the flat camera's edges at
03:03 (proprioception); now the head itself has it (`proprio`: at the stop the map learns from the part of the
command carried out, and the stop takes the momentum). Running: the page's head with it, real rooms and synthetic,
three seeds each.

**10:12 — a correction to 08:53, and the spread of the real-room test.** The page's head *as born* (no life) already
had a speaker in its fovea 0.31 / 0.34 / 0.25 of the time in azimuth (0.20 / 0.18 / 0.09 in azimuth and height); after
the life with eyes 0.44 / 0.16 / 0.33 (0.34 / 0.13 / 0.24). So most of its advantage over the first head in real rooms
is innate (resting between turns and the fovea's hold, which keep it on a person once it is there), and its life with
eyes added in two seeds and took away in one. And the same born head, changed only at its tilt's stop (proprioception,
which a born head meets 0.07-0.09 of the time), read 0.11 / 0.10 / 0.34: one pass through eight recordings is a single
trajectory of a chaotic system, and two passes of nearly the same head differ by up to 0.2. The real-room test will
start each recording from three directions (0, 120, 240 degrees) and average, before more configurations are compared.

**10:12 — proprioception at the tilt's stop, synthetic questions (page's head → with it), all within this lab's ~0.1
spread:** eyes only 0.27 / 0.30 / 0.27 → 0.23 / 0.40 / 0.27; camera dark 0.36 / 0.45 / 0.57 → 0.47 / 0.36 / 0.45
(controls 0.15-0.28); ears swapped, after 15 min 0.31 / 0.43 / 0.31 → 0.36 / 0.42 / 0.51. Neutral here, as expected
(targets stay within 45 degrees of the level; the stop is at 60).

**10:44 — proprioception at the tilt's stop alone did not keep the tilt (page's head, real rooms; s0 / s1 / s2):**
with eyes only the tilt is at its stop 0.07 / 0.12 / 0.01 of the time and a speaker is in the fovea 0.27 / 0.25 / 0.37
(0.25 / 0.17 / 0.17 in azimuth and height); after the life with ears 0.36-0.86 with both senses and 0.56-0.99 in the
dark. So the ears' life itself drives the tilt: in the dark the head turns by the sound's column, whose sites all count
alike, so the command is that column's mean tilt, and a map calibrated unevenly in height (the floor is textured, the
ceiling plain) tilts the head every time it hears. Proprioception mends what the stop taught; the sound at the head's
level removes the column's tilt; each alone failed (09:51, 10:44). Running both together, tested from three directions
(`organic-starss-ph0..2`, heads kept as out/bench/heads/pageh_*).

**11:46 — proprioception and the sound at the head's level together, tested from three directions (the page's head,
real rooms; s0 / s1 / s2, speaker within +-15 degrees in azimuth; in azimuth and height in brackets):**

| | |
|---|---|
| born | 0.19 / 0.21 / 0.23 (0.11 / 0.13 / 0.13) |
| lived with eyes only, tested with eyes | **0.31 / 0.25 / 0.30 (0.23 / 0.19 / 0.17)** |
| lived with eyes and ears, tested with both | 0.43 / 0.24 / 0.08 (0.00) |
| same, camera dark | **0.43 / 0.24 / 0.09** |
| control: camera dark, ears from another recording | 0.13 / 0.03 / 0.03 |

From three directions the eyes' life helps on all three seeds, and the ears turn the head to the speaker in the dark
three to eight times as often as the control, in azimuth. But the tilt still sat at its stop 0.92 of the time after
the ears' life. Read in the kept head: the map's two middle rows command a tilt of +0.15 on average (+3 degrees a turn)
in both the eyes' and the ears' head, so every turn called by a sound tilted the head a little, whatever rows the
sound was put on. The principle that follows: a sound tells the side, not the height, so the turn it calls for is a
turn of the neck alone; the tilt comes from what is seen, or stays (`sound_yaw_only`). Running: the kept heads' tests
read again with it (`organic-starss-yo0..2`) and the synthetic questions (`organic-orient-lab-yo0..2`).

**12:08 — a sound turns the neck only: the tilt is kept.** The heads kept from 11:46, tested again with
`sound_yaw_only` (three directions; s0 / s1 / s2; azimuth, and azimuth and height in brackets):

| | eyes' life, tested with eyes (11:46) | ears' life, sound turns the neck only |
|---|---|---|
| tested with both senses | 0.31 / 0.25 / 0.30 (0.23 / 0.19 / 0.17) | **0.44 / 0.28 / 0.10 (0.40 / 0.26 / 0.06)** |
| camera dark | | **0.43 / 0.24 / 0.09 (0.41 / 0.13 / 0.07)** |
| control: camera dark, ears from another recording | | 0.13 / 0.03 / 0.03 (0.12 / 0.01 / 0.02) |
| tilt at its stop | 0.01-0.12 | 0.00 |

The tilt stays off its stops (0.00 of the time, its mean 4-19 degrees). In the dark the ears bring the speaker into the
fovea, in azimuth and height alike, three to nine times as often as the control on all three seeds; with both senses
the head does better than with its eyes alone in two seeds (0.40 and 0.26 against 0.23 and 0.19 in both directions),
worse in the third, whose sound map is weak (0.09 in the dark). Synthetic questions with it (12:08): every answer
keeps its sign (camera dark 0.28 / 0.52 / 0.39 against controls 0.13-0.23; swapped ears 0.08 → 0.36 / 0.15 → 0.61 /
0.15 → 0.30; within the lab's 0.1 spread otherwise). Fresh lives with the whole head running (`organic-starss-final0..2`,
heads kept as out/bench/heads/final_*).

**12:39 — references checked (abstracts or citing papers, docs/paper/bibliography.bib):** Dahmen et al. 2010 (Neuron
66: 937-948) found that inferior colliculus neurons shift their preferred level difference to the mean of the recent
distribution and that listeners' left-right judgments shift with it: the auditory pathway codes space relative to its
recent statistics, at a cost to absolute position, which is the trade the 5 s mean made too strongly (08:00).
Ulanovsky et al. 2004 (J Neurosci 24: 10440): adaptation with several time scales at once, hundreds of ms to tens of s.
Munoz & Wurtz 1993 (J Neurophysiol 70: 559): rostral colliculus cells that fire through fixation and pause before
saccades; their role is debated (a microsaccade account competes), which the fixation hold here does not settle.
Middlebrooks & Green 1991 (Annu Rev Psychol 42: 135): interaural differences give azimuth, the pinnae's spectral cues
give elevation (read through citing papers).

**13:10 — fresh lives with the whole head (turns and holds, the fixation zone, the 50 s mean, proprioception, the
sound at the head's level turning the neck only), three directions; s0 / s1 / s2 (azimuth and height in brackets):**

| | |
|---|---|
| born | 0.19 / 0.21 / 0.23 (0.11 / 0.13 / 0.13) |
| lived with eyes only, tested with eyes | 0.31 / 0.25 / 0.34 (0.23 / 0.19 / 0.18) |
| lived with eyes and ears, tested with both | 0.15 / 0.18 / **0.46** (0.14 / 0.15 / 0.25) |
| same, camera dark | 0.12 / **0.14** / **0.39** (0.10 / 0.07 / 0.23) |
| control: camera dark, ears from another recording | 0.17 / 0.07 / 0.05 |
| tilt at its stop | 0.00-0.01 |

The tilt is kept on fresh lives too. But the sound map is not reliable from one life to the next: in the dark the
ears beat their control in two seeds of three here (by eight times in s2), where the kept heads of 11:46 beat it in
all three, strongest in s0; and adding the ears to sight helped in one seed and cost in two. Whether a life's sound map
comes out good is, so far, chance. Reading each kept head's map against where sounds are (experiments/orient_mapread.py)
before changing anything.

**13:21 — the fresh lives' sound maps read (experiments/orient_mapread.py; head facing front, one labelled sound, 8
unseen recordings):** s0 r -0.06, same side 0.39 (the map points the wrong way, which is why its ears lost to the
control in the dark); s1 r 0.33, same side 0.69; s2 r 0.45, same side 0.55. In all three the map's weight is piled on
the middle columns (0.10-0.14 of it on each of the central three, 0.02-0.04 on the outer ones): sight's locus, the
teacher, is most often at the middle because the head is mostly already looking at what it hears, so the middle sites
are taught most and win the readout by the size of their weights. Being read: each site's incoming weights scaled to
one norm (synaptic scaling, Turrigiano et al. 1998), on these heads and the 11:46 ones.

**13:32 — synaptic scaling read offline on the six kept heads (each site's incoming weights from the direction cells
brought to one norm; r with where the sound is, sounds within +-60):** fresh lives 13:10: -0.06 / 0.33 / 0.45 → 0.20 /
0.37 / 0.42 (same side 0.39 / 0.69 / 0.55 → 0.57 / 0.66 / 0.67); heads of 11:46: 0.24 / 0.28 / -0.16 → 0.31 / 0.29 /
-0.01. No map left pointing the wrong way and the chosen column spreads wider (sd 14-21 → 25-37 degrees), but the
best maps hardly move; a modest, principled mend, not the whole answer. Put in the head (`sound_scaling`, a readout
through scaled weights) and running on fresh lives (`organic-starss-sc0..2`, heads kept as scaled_*) and the
synthetic questions (`organic-orient-lab-sc0..2`). Note: the map's reading and the head's orienting in the dark do not
rank the heads alike (a map at r -0.16 still turned to the speaker three times as often as its control): in a closed
loop only the sign of the turn near the middle has to be right.

**14:03 — synaptic scaling on the five synthetic questions (whole head, sound turns the neck only → with scaling):**

| measure | without | with scaling |
|---|---|---|
| eyes and ears: turned to within 3 s | 0.58 / 0.53 / 0.52 | **0.72 / 0.74 / 0.80** |
| eyes and ears: time on target | 0.41 / 0.43 / 0.44 | **0.51 / 0.54 / 0.56** |
| camera dark: ears learned | 0.28 / 0.52 / 0.39 | **0.66 / 0.71 / 0.51** |
| controls: ears never paired / sound that matches nothing | 0.23 / 0.17 / 0.16 ; 0.17 / 0.13 / 0.15 | 0.23 / 0.35 / 0.22 ; 0.23 / 0.27 / 0.19 |
| ears swapped: at once → after 15 min | 0.08 → 0.36 / 0.15 → 0.61 / 0.15 → 0.30 | 0.20 → 0.24 / 0.10 → 0.34 / 0.13 → 0.25 |
| neck twice as strong: after 15 min | 0.34 / 0.47 / 0.42 | 0.54 / 0.53 / 0.50 |

Beyond this lab's 0.1 spread: the senses joined are clearly better (in the dark more than twice the controls on all
three seeds; with both senses the target is acquired within 3 s three times in four). What it costs: swapped ears are
realigned more slowly (in 15 minutes two seeds of three recover part of the way, one hardly), because a map whose sites
are held to one norm moves its direction, not its size, and must turn further. Real rooms running.

**14:34 — synaptic scaling on fresh real-room lives (the whole head with `sound_scaling`, three directions; s0 / s1 / s2,
azimuth, and azimuth and height in brackets):**

| | without scaling (13:10) | with scaling |
|---|---|---|
| lived with eyes only, tested with eyes | 0.31 / 0.25 / 0.34 (0.23 / 0.19 / 0.18) | the same life |
| lived with eyes and ears, tested with both | 0.15 / 0.18 / 0.46 (0.14 / 0.15 / 0.25) | **0.27 / 0.23 / 0.52 (0.24 / 0.21 / 0.31)** |
| same, camera dark | 0.12 / 0.14 / 0.39 | **0.23 / 0.20 / 0.49** (0.22 / 0.03 / 0.22) |
| control: camera dark, ears from another recording | 0.17 / 0.07 / 0.05 | 0.16 / 0.03 / 0.04 |
| tilt at its stop | 0.00-0.01 | 0.00-0.01 |

**Every answer now holds on fresh lives, all three seeds**: in the dark the ears bring the speaker in front of the head
above the control (1.4, 6 and 12 times), and with both senses the speaker is in the fovea in azimuth and height more
often than with the eyes alone (0.24 / 0.21 / 0.31 against 0.23 / 0.19 / 0.18). The whole head: an innate drive to
look at what changes, a rough map, turns and holds, the fixation zone, proprioception at its stops, sound read against
50 s of its usual and turning the neck only, each site's sound weights scaled.

**14:34 — the page's exam, turns counted from rest:** 1.10 turns a second (a fixation 0.91 s; the page's old eye 0.84
jumps a second, an infant of ten weeks about 1.6), the face in the window 0.80 as before.

**15:06 — the map's competition as a circuit (`ei_map`; the neuron iteration Kris was offered at 14:15, applied first
where the head has its one formula).** The eighth power and the "four times the median" test are replaced by the rest
state of the map's own excitatory and inhibitory cells: input divided by the map's mean (the inhibitory pool's divisive
normalization), a resting threshold, each site's recurrent and neighbours' excitation, and shared inhibition from all
active sites (organic/orient.py `_ei_settle`). On test inputs: noise and broad change leave nothing active; a place a
quarter above the noise keeps a bump; of two distant places only the stronger survives; two neighbouring places share
the bump and the turn lands between them, as the colliculus's averaging saccades do for near targets (Ottes et al.
1984). Running: the five synthetic questions, real rooms (fresh lives, three directions) and the page's exam, three
seeds where it applies.

**15:28 — the circuit's first readings (whole head with `ei_map`, against the same head with the formula):**
- *The page's exam* (head raised 30 min in the synthetic world): the face in the window **0.81** (0.80 with the
  formula), quartiles 0.73 / 0.94 / 0.99; 1.10 turns a second; stays with the face shorter (0.70 s against 1.12 s).
  Equal on what the page needs.
- *Synthetic questions*: sight alone about the same (time on target 0.27 / 0.30 / 0.33 against 0.32 / 0.22 / 0.38;
  median time to the fovea 0.73 / 1.25 / 0.80 s). **Sound much worse**: in the dark 0.33 / 0.09 / 0.25 against 0.66 /
  0.71 / 0.51 (seed 1 below its control); with both senses turned-to within 3 s 0.40-0.54 against 0.72-0.80. The cause
  is plain in the circuit: the sound's map is broad (many columns answer a little), so divided by the map's mean it
  rarely stands three means above it, and no bump forms; the formula picked its peak whatever its width. Auditory
  fields in the colliculus are broad too, so a circuit that is to carry sound needs another reading of "stands out"
  (or sight and sound in separate layers that meet, as the colliculus's superficial and deep layers do). Not adopted;
  real rooms still running for the record.

**16:25 — the circuit in real rooms (fresh lives, three directions; s0 / s1 / s2; azimuth, and azimuth and height in
brackets), against the formula (14:34):**

| | formula | circuit |
|---|---|---|
| lived with eyes only, tested with eyes | 0.31 / 0.25 / 0.34 (0.23 / 0.19 / 0.18) | **0.42 / 0.26 / 0.35 (0.37 / 0.21 / 0.20)** |
| lived with eyes and ears, tested with both | 0.27 / 0.23 / 0.52 (0.24 / 0.21 / 0.31) | 0.37 / 0.22 / 0.28 (0.34 / 0.20 / 0.21) |
| same, camera dark | 0.23 / 0.20 / 0.49 | 0.32 / 0.18 / 0.23 |
| control: camera dark, ears from another recording | 0.16 / 0.03 / 0.04 | 0.13 / 0.04 / 0.10 |

In real rooms the circuit is better with the eyes on all three seeds, and its ears beat their control on all three in
the dark (2.5, 4 and 2.3 times), but joining the ears to sight no longer adds to sight alone. With the synthetic
world's broad sound map it failed (15:28). The circuit is the more biological of the two and is kept as an option
(`ei_map`); the formula stays the default until a circuit carries a broad auditory map too (next to try: sight and
sound in their own layers, each normalized within itself, meeting in a deep multisensory layer, as in the colliculus).

**17:00 — stage 1 begun: a simulated room (organic/sim_room.py; experiments/orient_sim.py).** MuJoCo renders the
head's eye (a camera of about 113 x 80 degrees on a pan-tilt neck at 1.2 m, on the GPU through EGL) in a 6 x 5 x 3 m
room with textured walls, furniture and three people who walk, stand and talk in turns (their heads nod as they
speak); pyroomacoustics gives the two ears (cardioids facing left and right, 18 cm apart) the room's echo (about
0.35 s) of real voices (SpokenCOCO speakers' words strung into utterances). Smoke test: the ears' level difference
correlates 0.60 with the talker's side, as in the real rooms; 400 steps (20 s) run in 0.6 s. The tests: the whole
head lives 30 minutes with eyes and 30 with eyes and ears, tested in four rooms it never lived in, from three
directions each; then the body changed as a robot's would be (the motor half as strong; the camera turned 15 degrees
on its mount; the ears' wires swapped), each at once and after 10 minutes. Three seeds running (`organic-orient-sim-s0..2`).

**17:32 — stage 1, the simulated room, three seeds (the whole head; four unseen rooms, three directions each; s0 / s1 /
s2; the talker within +-15 degrees in azimuth, and in azimuth and height in brackets):**

| | |
|---|---|
| born | 0.17 / 0.18 / 0.21 (0.11 / 0.09 / 0.11) |
| 30 min with eyes, tested with eyes | 0.18 / 0.21 / 0.20 (0.11 / 0.12 / 0.10) |
| then 30 min with eyes and ears, tested with both | **0.32 / 0.32 / 0.31 (0.23 / 0.20 / 0.14)** |
| same, camera dark | **0.22 / 0.30 / 0.26** |
| control: camera dark, ears in another room | 0.07 / 0.06 / 0.07 |
| motor half as strong: at once → after 10 min | 0.15 → 0.19 / 0.14 → 0.17 / 0.20 → 0.19 |
| camera turned 15 degrees on its mount: at once → after 10 min | 0.32 → 0.29 / 0.32 → 0.23 / 0.31 → 0.33 |
| ears' wires swapped, camera dark: at once → after 10 min with both senses | **0.03 → 0.34 / 0.03 → 0.25 / 0.04 → 0.19** |

In the room, the voices are what find the talker: with eyes alone the head barely beats its birth (a talker's nod is
a small change beside people walking), and once it has lived with ears it has the talker in front a third of the time
with both senses and three to five times its control in the dark, on all three seeds. Swapped ears first turn it away
(0.03, below the control) and ten minutes with sight realign them on all three seeds, as the barn owl's map is
realigned by its eyes. A weaker motor costs half the score at once and is partly made up in ten minutes in two seeds.
The camera turned on its mount is not a clean test as measured (the talker is scored from the neck's direction, and
the ears, which sit on the head, still point it); to be scored from the camera's direction next.

**17:59 — the camera turned 15 degrees on its mount, scored from where the camera looks (rerun, same seeds; the rest of
the table repeated to the digit):** at once 0.19 / 0.26 / 0.24 (from 0.32 / 0.32 / 0.31) → after 10 minutes 0.23 /
0.29 / 0.26 (in azimuth and height 0.12 / 0.15 / 0.16 → 0.17 / 0.19 / 0.14). A turned camera costs a quarter of the
score at once and is partly made up within ten minutes on all three seeds: the map recalibrates to a body that changed.

**18:33 — body signals, first reading (experiments/orient_heat.py; the whole head raised in the simulated room, then
an hour with motors that warm with effort and cool at rest; read over the last 20 minutes; s0 / s1 / s2):**

| | too warm (warmth > 1) | mean warmth | talker in front | the warmth→vigor link |
|---|---|---|---|---|
| warmth felt, not acted on | 1.00 / 1.00 / 1.00 | 2.17 / 2.11 / 2.20 | 0.28 / 0.31 / 0.27 | 0 |
| innate fatigue reflex (fixed strong link) | 0.97 / 0.92 / 0.99 | 1.04 / 1.03 / 1.05 | 0.17 / 0.22 / 0.17 | 6 (given) |
| learned (node perturbation, fast noise, 5 s credit) | 1.00 / 1.00 / 1.00 | 2.14 / 2.09 / 2.22 | 0.29 / 0.32 / 0.26 | -0.25 / -0.24 / 0.22 |

Nothing was learned in an hour: the vigor's noise changed every 50 ms while the motors warm over a minute, so no
perturbation lasted long enough to be credited with what it did to the warmth. The fixed reflex keeps the motors at
the limit and costs a third of the orienting. Running: the same with slow exploration (the vigor's variability held
for about 10 s, as motor variability is structured in time: Olveczky et al. 2005) and a 30 s credit window.

**18:55 — body signals, slow exploration (vigor's variability held about 10 s, credit over 30 s, rate 0.3):** the
link learned the wrong way (-2.3 / -1.3 / -1.9: more vigor when warm), the motors too warm all the time, the talker in
front 0.27 / 0.33 / 0.28. Read: the motors are warm all life long (the warmth's afferent hardly varies), so there is
no contrast between warm and cool moments to learn a link from, and the reward of looking wins over the slow drive.
Kris (18:40): the motors' warmth should be felt as lactate and the body's other processes are. Next: two signals, a
fast one like muscle lactate and acidity (rises within seconds of effort, cleared in tens of seconds) and a slow
temperature; the fast one gives the contrast that learning needs.

**19:20 — body signals rebuilt from the literature (docs/RESEARCH_BODY_SIGNALS.md: 99 references, about 90 opened;
organic/body.py; experiments/orient_body.py).** Kris (18:40): the motors' heat should be felt as lactate and the
body's other processes are, as close to the state of the art and to biology as possible. The survey's reading of the
first attempts' failure: with one slow pool the afferent was nearly constant (its weight could only copy the bias); a
reward made of the drive's change carries no long-run cost (discounting is needed: Keramati & Gutkin 2014); and the
warmth had no consequence, so full vigor was right under that reward. (The second attempt, lactate and temperature with
a fixed discomfort weight, also learned the wrong way at weight 4: -1.7 / -1.7 / -1.9 on lactate; weights 16 and 64
still running for the record.) The new body, per motor: activity, fast metabolites (about 40 s), core and housing
heat (two nodes, 4 s and 6 min), motor-unit fatigue that really caps the speed (Xia & Frey Law 2008), and a shutdown
above the heat limit; four channels kept apart: effort (fast, adapting), fatigue (metabolites times ongoing activity,
saturating, non-adapting, neutral at birth), ache (high threshold) and hot (heat and its rise). Innate: ache and hot
are aversive (a level in the reward), a weak local brake, the shutdown. Learned: one vigor unit per motor (actor) and a
critic over the channels, the scene's interest and what looking has been paying, with the critic's TD error (horizon
about two minutes) as the third factor of both (dopamine as TD error). Calibrated so that a head that does not regulate
is fatigued about half the time, aches sometimes and runs near its heat limit. Running, three seeds: the learner, no
learning with the brake, no learning without it, the learner with its afferents cut, the learner in a body without
consequences; then infusion (fatigue driven while cool) and block (afferents cut after learning).

**20:06 — first readings of the rebuilt body (last third of an hour's life; s0 / s1 / s2):** the learner is fatigued
0.03 / 0.03 / 0.07 of the time against 0.08 / 0.11 / 0.18 with no learning (the brake only), at about the same looking
(the talker in front 0.22 / 0.25 / 0.20 against 0.22 / 0.26 / 0.22); its vigor 0.90 / 0.91 / 0.83 against 0.95. In this
room the body did not reach ache or shutdown much (aching 0.00-0.02, no shutdowns), so the test is of fatigue. The
correlation of vigor with the fatigue channel is positive (0.43 / 0.17 / 0.87): effort raises fatigue, so it cannot
say what fatigue does to vigor; the infusion test (fatigue driven while the motors are cool) is the causal reading,
still to come. The lactate-and-temperature version (17:00s) at discomfort weights 16 and 64 learned nothing either
(links -1.2 to -2.0 and -9.4 to -0.1): recorded as negatives.

**20:37 — the rebuilt body, all conditions and tests (last third of an hour's life; s0 / s1 / s2):**

| condition | fatigued | aching | talker in front | vigor |
|---|---|---|---|---|
| no learning, no brake | 0.38 / 0.23 / 0.53 | 0.02 / 0.02 / 0.07 | 0.25 / 0.26 / 0.25 | 0.95 |
| no learning, the weak brake only | 0.08 / 0.11 / 0.18 | 0.00 / 0.00 / 0.02 | 0.22 / 0.26 / 0.22 | 0.95 |
| **the learner** (brake, critic, actor) | **0.03 / 0.03 / 0.07** | 0.00 | 0.22 / 0.25 / 0.20 | 0.90 / 0.91 / 0.83 |
| the learner, afferents cut from birth (no brake either) | 0.20 / 0.21 / 0.39 | 0.01 / 0.01 / 0.04 | 0.23 / 0.25 / 0.23 | 0.90 / 0.91 / 0.89 |
| the learner in a body without consequences | 0.18 / 0.71 / 0.08 | 0.00 / 0.23 / 0.00 | 0.13 / 0.30 / 0.12 | 0.65 / 0.78 / 0.56 |

Tests on the grown learner, as human physiology runs them:
- **Infusion** (the fatigue channel driven at 0.9 while the motors are cool, five minutes): vigor **0.93 / 0.92 / 0.72**
  against a newborn body's 0.95 / 0.95 / 0.95. The felt signal alone turns the grown head's vigor down, in all three
  seeds (strongly in one); the newborn's does not move. What fatigue means was learned.
- **Block** (afferents cut after learning, 20 minutes, against the same head not blocked in the same room): fatigued
  **0.45 / 0.29 / 0.08** against 0.03 / 0.11 / 0.03, and aching 0.11 / 0.08 / 0.00 against 0: without its afferents
  the grown head overreaches and tires, as people do when their muscle afferents are blocked (Amann et al. 2009, 2011).

Read: the learner keeps itself fatigued a third to a fifth as often as the brake alone, at the same looking, on all
three seeds; with its afferents cut it cannot (0.20-0.39), so it uses the signal, not only less vigor overall; the
infusion and the block show the dependence causally. Where there are no consequences, nothing steady is learned (one
seed tires a lot, two grow lazy and look less): the meaning of fatigue comes from what it predicts. Shutdowns were
rare in this room (one, in a head with neither brake nor learning); the heat limit is still to be tested in a busier
room. Next: the controls the survey asks for that are not yet run (afferents replayed from another life, a yoked
head), the occlusion and stakes tests, and pacing over repeated long bouts.

**20:50 — correction (an external review, docs/revisiones_externas/2026-12-03-orientacion.md, pointed at it).** The
infusion reading above compared the grown head under infusion (0.93 / 0.92 / 0.72) with a newborn under infusion
(0.95); but the grown head's own vigor without infusion was already lower (0.90 / 0.91 / 0.83 over its life's last
third). Against its own baseline, infusion lowered vigor in one seed (0.83 → 0.72) and not in two (0.90 → 0.93, 0.91 →
0.92). **The claim "what fatigue means was learned, 3/3" is withdrawn**: the fatigue reduction and the block result
stand; the causal reading needs infusion against dose zero from identical copies in the same scene, at each age, and
the difference compared between ages (rerunning). The review also notes that the eyes-only and the eyes-and-ears
tests differ in age (the second head lived 30 minutes more), so the senses' contributions must be read from copies of
one adult with vision, hearing, and both, on the same scenes (rerunning).

**21:11 — the senses read on one adult (the review's control; the head after its eyes-and-ears life, same scenes;
s0 / s1 / s2; talker within +-15 degrees in azimuth):**

| the same adult tested with | |
|---|---|
| both senses | 0.32 / 0.32 / 0.31 |
| eyes only (ears off) | 0.18 / 0.16 / 0.21 |
| ears only (camera dark) | 0.22 / 0.30 / 0.27 |
| control: camera dark, ears in another room | 0.07 / 0.06 / 0.07 |

With age held equal, the ears add to sight on all three seeds (+0.10 to +0.16) and hearing alone does at least as
well as sight alone: the difference read at 17:32 was the senses', not the extra half hour's. (The body learner rerun in
the controls' run gave fatigued 0.03 / 0.08 / 0.05 against 0.03 / 0.03 / 0.07 the first time: the same seeds, a spread
of up to 0.05 between runs; read the body's numbers with that.)

**21:37 — the body's controls (the review's and the survey's), and what they take back (s0 / s1 / s2; last third of
an hour; fatigued share):**

| | fatigued | talker in front | vigor |
|---|---|---|---|
| the learner (this run) | 0.03 / 0.08 / 0.05 | 0.23 / 0.25 / 0.19 | 0.90 / 0.90 / 0.81 |
| a learner whose channels replay another life (contingency gone) | 0.07 / 0.06 / 0.05 | 0.30 / 0.21 / 0.21 | 0.92 / 0.78 / 0.92 |
| a head yoked to the learner's vigor over time (no dependence on what it feels) | 0.02 / 0.11 / 0.03 | 0.30 / 0.21 / 0.20 | 0.90 / 0.91 / 0.81 |
| occlusion (metabolites held, 2 min): grown / newborn vigor | 0.93 / 0.95, 0.92 / 0.95, 0.70 / 0.95 | | |
| block after learning / not blocked | 0.27 / 0.02, 0.46 / 0.10, 0.14 / 0.02 | | |

**Both controls match the learner.** A learner fed another life's channels and a head that merely copies the
learner's vigor over time are as rarely fatigued as the learner: the reduction comes from vigor's time course and the
innate brake, not from vigor answering what is felt. The block result is confounded as built: cutting the afferents
also cuts the brake (it is driven by them), and the brake alone accounts for a large drop (0.23-0.53 → 0.08-0.18).
Occlusion, like the first infusion, is against a newborn, and the grown head's own baseline vigor (0.90 / 0.90 /
0.81) leaves a drop in one seed only. **So no claim that the head learned what fatigue means survives; recorded as a
negative.** Why it may not have learned: in these rooms overuse costs almost nothing (aching about 0, no shutdowns, a
capacity loss of a quarter that barely touches the looking), so the critic has little to predict and its TD error
little to teach. Next, before any claim: a body whose overuse has stakes (a busier room, or a harder motor, where the
unregulated head shuts down), with the brake made separate from the afferents the learner reads, and every test
against the same head's dose-zero baseline, with the replay and yoked controls.

**22:29 — what teaches the ear, and its course (experiments/orient_dev.py; the external review's priorities 1 and 3).**
One adult per seed (raised 30 min with eyes, 30 with eyes and ears) has its ears' wires swapped; copies of it live the
same rooms for the same time three ways; each is examined in the dark from a frozen copy at ages fixed beforehand, in
rooms it never lived in (two rooms, three directions each). The talker within +-15 degrees; s0 / s1 / s2. The adult
before the swap: 0.24 / 0.26 / 0.28.

| minutes after the swap | 0 | 1 | 3 | 10 | 30 | 60 |
|---|---|---|---|---|---|---|
| sight and sound in step | 0.02 / 0.01 / 0.05 | 0.02 / 0.03 / 0.04 | 0.04 / 0.02 / 0.03 | **0.15 / 0.33 / 0.31** | 0.16 / 0.24 / 0.24 | **0.22 / 0.35 / 0.27** |
| sight 3 s behind sound | 0.02 / 0.01 / 0.05 | 0.02 / 0.01 / 0.05 | 0.02 / 0.03 / 0.05 | 0.03 / 0.07 / 0.05 | 0.25 / 0.14 / 0.06 | 0.15 / 0.05 / 0.26 |
| plasticity frozen | 0.02 / 0.01 / 0.05 | 0.03 / 0.02 / 0.05 | 0.02 / 0.02 / 0.04 | 0.04 / 0.02 / 0.05 | 0.04 / 0.02 / 0.05 | 0.04 / 0.02 / 0.05 |

And the in-step head afterwards: **after 30 minutes in another room 0.22 / 0.22 / 0.27 (kept)**; ears swapped back
(its original body) 0.04 / 0.03 / 0.04 at once, **0.27 / 0.24 / 0.33 after 10 minutes**.

- *It is plasticity, and it is the concordance of sight and sound that teaches.* Frozen, the swapped head never
  recovers; with sight and sound in step it recovers between 3 and 10 minutes on all three seeds; with sight 3 s
  behind, nothing by 10 minutes on all three, and later only partly and unsteadily (a talker who stays put still sits
  where they were 3 s ago, so some spatial agreement survives the lag). The barn owl's map is realigned by what is seen
  where the sound is, and only then (Knudsen & Knudsen 1989; Knudsen 2002): the same dependence, here measured.
- *It is kept, and it can go back*: the recalibration survives half an hour in another room, and the original ears,
  given back, are first heard the wrong way (the new map has replaced the old: interference) and are realigned within
  10 minutes again. The course is not smooth: two seeds dip between 10 and 30 minutes before rising at 60.

**22:44 — a caution on the readaptation times (Kris, 22:35: "tener cuidado en sacar conclusiones con tiempos de
readaptación bajos"; the external review says the same).** "Recovers between 3 and 10 minutes" and "realigned in 10
minutes" above are what two exams in one simulated room showed, not a rate and not a biological time: an owl takes
days to weeks behind prisms, and a simulated minute here is 1,200 sensorimotor cycles of a small map with rates I
chose. The curves already dip between 10 and 30 minutes in two seeds, the swap-back was read at two points only, and
the out-of-step head did recover partly later. What can be said: by the exam at 10 minutes, in these rooms, the in-step
copies were above the frozen and the out-of-step ones on all three seeds. What cannot yet: when recovery begins, where
it settles, how long it lasts, how it scales with the map's rates. Running (`organic-orient-devlong-s0..2`): the same
design out to 6 hours with exams at 0, 1, 3, 5, 10, 20, 30, 60, 120, 180 and 360 minutes in four exam rooms, and the
swap-back read at 0, 1, 3, 10, 30 and 60 minutes. Further on: the learning opportunities counted (turns with a visible
consequence, changes of talker), not only minutes.

**22:55 — its own movement told from the world's: built, first readings (the external review's point; organic/orient.py
`Reafference`; experiments/orient_self.py).** Until now the room handed the head the world's change by comparing two
frames taken from one pose. Now the eye can get consecutive frames from the camera as it moves, and the head has: a
copy of each command (corollary discharge) kept as traces at four time constants; a linear forward model F from the
traces to the shift the view is about to make (born zero: the motor's strength and lag are unknown at birth); each
site comparing what it sees with what lay where its field was going to be (predictive remapping: Duhamel, Colby &
Goldberg 1992); and the slip that is left, read by opponent correlators at three scales (Hassenstein & Reichardt 1956),
teaching F by a delta rule (retinal slip as the teacher of a reflex's gain: Ito 1982; Miles & Fuller 1974).
Smoke readings over 10 simulated minutes from birth (one seed, eyes only): the predicted shift against the true turn
slope 0.74-0.84, r 0.96-0.99 (rate 0.03; at 0.1 and 0.3 the same slope with r 0.83-0.97: 0.03 kept); the change
during its own turns left at 0.58-0.68 of the raw change. The ceiling with this eye: given the true turn exactly, in
a still world, 0.39 of the raw change is still left (the camera has about one pixel a degree, and a flat sensor's
picture does not shift evenly), and what is left during a turn is some twenty times the change at rest. So full
cancellation is not available to this eye by prediction alone; animals also turn vision down during fast movements
(saccadic suppression: Burr, Morrone & Ross 1994), a next piece if the readings ask for it. Running, three seeds:
heads raised with the world's change given, with raw consecutive frames, and with the learned cancellation, tested
alike; then the learned head's motor made half as strong, read at 0, 1, 3, 10 and 30 minutes (a trajectory).

**23:40 — its own movement told from the world's: three heads per seed, raised and tested alike (experiments/
orient_self.py; four unseen rooms, three directions; the talker within +-15 degrees; s0 / s1 / s2):**

| the head's eye gets | eyes only (the adult) | both senses | camera dark |
|---|---|---|---|
| the world's change, given by the room (as until now) | 0.19 / 0.20 / 0.18 | 0.29 / 0.29 / 0.31 | 0.23 / 0.26 / 0.22 |
| consecutive frames, nothing done | 0.10 / 0.07 / 0.10 | 0.16 / 0.15 / 0.11 | 0.21 / 0.24 / 0.11 |
| consecutive frames, the shift predicted and the slip teaching | 0.14 / 0.17 / 0.14 | **0.28 / 0.28 / 0.22** | 0.27 / 0.23 / 0.16 |

- The reviewer was right that the room's gift mattered: with raw consecutive frames sight falls below a newborn's
  score with the gift (0.17-0.21) and drags the senses joined down with it (the ears' map is taught by sight).
- With the learned cancellation the forward model's predicted shift follows the true turn (slope 0.88 / 1.01 / 1.03, r
  0.99-1.00 after the hour), the change during its own turns is left at 0.52-0.65 of the raw change (this eye's
  ceiling is 0.39), the senses joined come back to the gift's level in two seeds (0.28, 0.28) and most of the way in
  the third (0.22), and sight alone about halfway (0.14-0.17 between 0.07-0.10 and 0.18-0.20).
- The motor made half as strong (frozen copies examined at ages fixed beforehand; a trajectory, read with Kris's
  caution about short times): at once the model predicts twice the turn (slope 2.0 / 1.8 / 2.1) and what is left
  exceeds the raw change (1.0-1.2: a wrong prediction is worse than none); at the exams at 1, 3, 10 and 30 minutes the
  slope reads 0.8 / 0.5 / 1.1, then 0.95 / 1.05 / 1.09, then 0.84 / 0.87 / 0.97, and what is left 0.64-0.83 then
  0.64-0.72. The model follows the changed body; where it settles and how steadily needs the longer course.
Next (running, `organic-orient-self2-s0..2`): what prediction cannot cancel is expected and turned down (each site's
usual leftover per degree of predicted shift, and its spread; only what stands 2.5 spreads above passes: saccadic
suppression, learned as the project's other adaptations to a signal's statistics are).

**00:12 — two notes, and a slip of mine.** (1) The "turned down" heads launched at 23:42 were not that: the list of
modes was split at the comma inside the mode's own name, so they ran the plain learned head again (stopped, fixed,
relaunched as `organic-orient-self3-s0..2`). As an unplanned replicate they give the run-to-run spread of the learned
head on the same seeds: both senses 0.23 / 0.28 / 0.27 against 0.28 / 0.28 / 0.22, eyes only 0.12 / 0.15 / 0.15
against 0.14 / 0.17 / 0.14: about 0.05, so the third seed's "most of the way" at 23:40 is within it. (2) The halved
motor at the 30-minute exam, in the two runs: slope 1.08 and 1.38 (s0), 0.95 and 0.94 (s1), 1.11 and 1.15 (s2); what
is left 0.67-0.80. The forward model stays near the changed body but wanders by tens of percent between exams; no
settling can be claimed.

**00:12 — the swapped ears' course to six hours, sight and sound in step (four exam rooms; frozen copies; s0 / s1 /
s2; the adult before the swap 0.26 / 0.22 / 0.27):**

| min | 0 | 1 | 3 | 5 | 10 | 20 | 30 | 60 | 120 | 180 | 360 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| s0 | 0.02 | 0.02 | 0.02 | 0.02 | 0.16 | 0.24 | 0.22 | 0.22 | 0.18 | 0.21 | 0.24 |
| s1 | 0.02 | 0.02 | 0.02 | 0.03 | 0.20 | 0.28 | 0.23 | 0.28 | 0.23 | 0.21 | 0.26 |
| s2 | 0.04 | 0.04 | 0.04 | 0.05 | 0.31 | 0.31 | 0.29 | 0.29 | 0.26 | 0.28 | 0.26 |

Nothing by the 5-minute exam on any seed; a large change between the 5- and the 10-minute exams on all three; from 20
minutes to 6 hours the scores stay between 0.18 and 0.31, about the adult's own level before the swap, moving by up
to 0.06 between exams with no drift either way (the run-to-run spread is about 0.05). So in this simulation the
recalibration, once there, lasts six hours of further life in changing rooms. Whether the step between 5 and 10
minutes is a property of the mechanism (the old map must first be outweighed) or of these rooms is not known; the
out-of-step course and the swap-back course are still running.

**00:43 — what prediction cannot cancel, expected and turned down (`suppress`): no gain, not adopted.** What passes
during its own turns falls to 0.14-0.16 of the raw change (from 0.52-0.65), but the scores do not rise: both senses
0.19 / 0.22 / 0.26 (the learned head and its replicate: 0.28 / 0.28 / 0.22 and 0.23 / 0.28 / 0.27), eyes alone 0.12 /
0.10 / 0.16 (0.14 / 0.17 / 0.14 and 0.12 / 0.15 / 0.15). Turning vision down during turns also takes away what moves
by itself while the head turns, and the leftover was not what held sight back. Sight alone with consecutive frames
stays below the room's gift (0.18-0.20); with this eye that may be what an honest camera gives.

**00:43 — the long courses, continued (frozen copies, four exam rooms; s0 / s1 / s2; trajectories, read with caution):**
- *Ears swapped back after six hours with them swapped* (the original wiring again): 0.04 / 0.03 / 0.03 at once; at
  the exams at 1 and 3 minutes 0.03-0.05; at 10 minutes 0.33 / 0.29 / 0.33; at 30 minutes 0.18 / 0.28 / 0.27; at 60
  minutes 0.16 / 0.24 / 0.31. The same shape as the first swap (nothing by 3 minutes, changed by 10), and one seed
  falls back by half afterwards: recovery is not monotone.
- *After 30 minutes in another room* (before the swap back): 0.20 / 0.21 / 0.31.
- *Sight 3 s behind sound* (to 120 minutes so far): 0.02-0.04 through 5 minutes and 0.02-0.06 at 10; then 0.11 /
  0.02 / 0.19 at 20, 0.30 / 0.25 / 0.10 at 30, 0.07 / 0.07 / 0.23 at 60, 0.20 / 0.05 / 0.04 at 120. It does reach the
  in-step head's level at single exams and loses it again: out of step, the map is pushed to and fro and does not
  hold, where in step it held for six hours.

**01:10 — which cue governs the turn (experiments/orient_conflict.py; the external review's scene).** Two people in
rooms never lived in: one stands still and talks without nodding, the other walks in silence; roles change every 45 s.
Heads raised as always in the ordinary rooms; learning off; s0 / s1 / s2. First rows: the eye fed consecutive frames
with the learned cancellation; in brackets the same with the room's gift.

| tested with | talker in front | walker in front | first turn toward the talker's side | talker reached within the utterance (begun > 30 degrees away) |
|---|---|---|---|---|
| both senses | 0.61 / 0.57 / 0.60 (0.64 / 0.58 / 0.63) | 0.09 / 0.11 / 0.11 (0.09 / 0.14 / 0.11) | 0.87 / 0.72 / 0.79 (0.91 / 0.71 / 0.74) | 0.37 / 0.17 / 0.25 (0.44 / 0.42 / 0.31) |
| eyes only | 0.12 / 0.12 / 0.12 (0.10 / 0.10 / 0.11) | 0.15 / 0.15 / 0.14 (0.22 / 0.26 / 0.23) | 0.48 / 0.42 / 0.48 (0.49 / 0.48 / 0.48) | 0.05 / 0.04 / 0.04 (0.07 / 0.06 / 0.04) |
| camera dark | 0.71 / 0.69 / 0.73 (0.74 / 0.70 / 0.75) | 0.08 / 0.09 / 0.09 | 1.00 / 0.86 / 0.85 (1.00 / 0.74 / 0.81) | 0.34 / 0.19 / 0.18 (0.39 / 0.21 / 0.19) |

- **Sound governs.** With a talker who gives sight nothing, the head is on the talker 0.57-0.64 of the talk and on the
  walker 0.09-0.14; its first turn after an utterance begins goes to the talker's side 0.72-0.91 of the time, within
  0.05-0.15 s (one to three steps). With eyes alone it follows the walker more than the talker and its first turn is
  at chance. The nod was not what found the talker in the ordinary rooms' senses-joined scores.
- **Here sight costs:** in the dark the head is on the talker more (0.69-0.75) than with both senses, on all six
  heads: the silent walker pulls the eyes away, and nothing in the head yet lets a sound choose among things seen
  when the sounding one does not move. A limit to keep in view (attention to the sounding object, not only to change).
- **It often does not get there in time:** of utterances that begin with the talker more than 30 degrees away, the
  talker is brought in front before the utterance ends in 0.17-0.44 of cases (about 2 s when it is). The high share
  of time on the talker comes from staying with a talker who stays put (stays of about 2 s, renewed), not from fast
  acquisition.

**01:45 — a correction to all of stage 1: in the simulated room the motor map never calibrated.** Found while reading
the active/passive pairs (their maps came out identical: yaw slope 0.33, r 1.00, born, active and passive alike). The
map's calibration finds how far the whole view has moved by matching the sites' content patches at shifts of whole
sites (7.5 degrees), and asks for a mean match of 0.7. In the simulated room's camera (about one pixel a degree, a
flat sensor, a field narrower than the head's sites) that match passes only when the head has not moved: in a
two-minute life, 15% of the 0.5 s comparisons and 4% of the 1.5 s ones passed, every one at shift zero, and one site of
160 was ever changed. So:
- every stage 1 score since 17:00 was made with the map as born (a third of the right gain); what the lives added in
  that room was the sound's map and, since 22:46, the forward model of its own movement. "The eyes' life adds nothing
  in the room" (17:32, 23:40) is this, not the room's scenes;
- **withdrawn**: "the map recalibrates to a body that changed" for the camera turned on its mount (17:59) and the reading
  of the halved motor as partly made up (17:32). Those score changes were within the run-to-run spread and no map
  changed. The swapped ears' results stand (they are the sound map's, which did learn), and so does the forward
  model's following of the halved motor (its slope was read directly);
- the synthetic world's calibration (the map's gain 0.33 to 0.64-0.91, read directly) and the page's head (raised
  there) stand; in the real rooms (STARSS) the map was not read directly: to be read.
The active/passive pair as built was also not a test: both heads see the same film and are the same function of it,
so the "passive" head's commands were nearly the active one's (its forward model came out as good: slope 0.8-1.2, r
0.92-0.99). To be rebuilt with the film delayed for the passive head, so that its commands have nothing to do with the
camera's movement.
Mending the calibration with what now exists: the forward model already tells, from the command's copies, how far the
view moves each step (slope about 1 against the true turn, taught by slip). The map can take the view's displacement
over a turn from that prediction, summed (the brain keeps the displacement of its own movements from their corollary
discharge: the double-step saccade, Sommer & Wurtz 2002), instead of from the patch match: slip teaches the forward
model, the forward model teaches the map (an inverse model learned through a forward one: Jordan & Rumelhart 1992;
Wolpert & Kawato 1998).

**01:55 — the map taught through the forward model (`calibrate_by_model`): it calibrates in the simulated room.** One
head from birth, eyes only, consecutive frames (smoke reading, one seed): the map's yaw slope 0.33 at birth, 0.47 at
the 5-minute reading, 0.54 at 10, 0.62 at 15 (r 0.86-0.87; 111 of 160 sites changed by then; pitch 0.33 to 0.45). No
patch match is used. Running (`organic-orient-sim-honest0..2`): all of stage 1 again with the honest eye (consecutive
frames, the forward model, the map taught through it), the map and the forward model read directly at every test,
and the body changes (motor half as strong, camera turned, ears swapped) examined at 0, 1, 3, 10, 30 and 60 minutes.

**01:55 — the out-of-step course, complete (sight 3 s behind sound; s0 / s1 / s2):** 0.02-0.04 through 5 minutes;
0.03 / 0.02 / 0.06 at 10; 0.11 / 0.02 / 0.19 at 20; 0.30 / 0.25 / 0.10 at 30; 0.07 / 0.07 / 0.23 at 60; 0.20 / 0.05 /
0.04 at 120; 0.19 / 0.11 / 0.26 at 180; 0.11 / 0.07 / 0.17 at 360. Against the in-step course (0.18-0.31 at every exam
from 20 minutes to 6 hours), the out-of-step map is at or near the swapped level at about half of its exams and never
holds two exams running in two seeds. (Both courses were run with the room's gift and the uncalibrated map of 01:45;
they are the sound map's and stand, to be repeated with the honest eye.)

**02:17 — stage 1 again with the honest eye (consecutive frames; its own movement told by the forward model; the map
taught through it), the learned structures read directly (s0 / s1 / s2; runs still going for the camera and ears):**

| read directly | born | after 30 min with eyes | after 30 more with eyes and ears |
|---|---|---|---|
| the map's yaw slope (1 = each site's command turns the head to it) | 0.33 | 0.94 / 0.89 / 0.88 | 1.01 / 0.99 / 0.98 (r 0.98 / 0.98 / 0.97) |
| the map's pitch slope | 0.33 | 0.76 / 0.68 / 0.73 | 0.93 / 0.92 / 0.89 |
| the forward model's shift against the true turn (slope) | 0 | 0.87 / 0.82 / 0.53 | 1.03 / 0.88 / 0.95 |

| the motor made half as strong (exams at ages fixed beforehand) | at once | 1 min | 3 min | 10 min | 30 min | 60 min |
|---|---|---|---|---|---|---|
| the map's yaw slope, s0 | 0.51 | 0.57 | 0.69 | 0.77 | 0.88 | 1.00 |
| s1 | 0.50 | 0.55 | 0.61 | 0.76 | 0.89 | 1.02 |
| s2 | 0.49 | 0.54 | 0.61 | 0.69 | 0.90 | 0.98 |
| the forward model's slope (s0 / s1 / s2) | 2.06 / 1.75 / 1.90 | 1.19 / 0.83 / 0.96 | 0.98 / 0.95 / 0.94 | 0.83 / 0.90 / 1.09 | 1.04 / 0.96 / 0.99 | 0.70 / 0.86 / 0.97 |

- **The body is learned, and learned again when it changes, and here it can be seen in the structures themselves**:
  the map goes from a third of the right gain to the right gain over an hour of life, with no patch match and no gift;
  with the motor halved its slope falls to half at once and climbs back at every exam, on all three seeds, to 0.98-1.02
  by the 60-minute exam; the forward model is back near 1 by the exams at 1-3 minutes and then wanders (0.70-1.09).
  (Trajectories in this simulation, not times: Kris's caution.)
- **The behaviour scores are far noisier than the structures**: the talker in front with both senses 0.27 / 0.21 / 0.44,
  in the dark 0.21 / 0.13 / 0.40 against the control's 0.13 / 0.09 / 0.06 (the ears' advantage is clear in one seed,
  small in two), eyes only 0.18 / 0.19 / 0.22 on the adult; after the motor is halved the scores jump about (0.14-0.42)
  without following the map. One pass of a score is not to be read alone; the structures are.

**02:49 — with the honest eye the sound's map does not hold: the six-hour "it lasts" was a property of the gift.**
(Kris's caution about conclusions from short readaptation times was right in a way neither of us had in view: the
course looked settled because the eye was being helped.) Swapped ears, sight and sound in step, the honest eye, the
sound map read directly beside the score (the head held still: the share of talk moments where the map points to the
talker's side; chance 0.5; s0 / s1 / s2; the adults before the swap 0.78 / 0.75 / 0.81, scores 0.27 / 0.26 / 0.42):

| min after the swap | 0 | 1 | 3 | 5 | 10 | 20 | 30 | 60 | 120 |
|---|---|---|---|---|---|---|---|---|---|
| map's side, s0 | 0.18 | 0.39 | 0.40 | 0.52 | 0.61 | 0.81 | 0.77 | 0.63 | 0.82 |
| s1 | 0.21 | 0.20 | 0.74 | 0.84 | 0.77 | 0.78 | 0.83 | 0.49 | 0.73 |
| s2 | 0.18 | 0.24 | 0.61 | 0.62 | 0.82 | 0.77 | 0.57 | 0.69 | 0.80 |
| score in the dark, s0 | 0.03 | 0.19 | 0.10 | 0.25 | 0.22 | 0.32 | 0.18 | 0.02 | 0.41 |
| s1 | 0.03 | 0.04 | 0.28 | 0.43 | 0.18 | 0.30 | 0.26 | 0.17 | 0.15 |
| s2 | 0.01 | 0.03 | 0.35 | 0.22 | 0.43 | 0.24 | 0.19 | 0.15 | 0.16 |

At the swap the map points to the wrong side four times in five, on all three seeds (0.18-0.21): the swap is read
cleanly. It then comes back toward the right side at different exams in different seeds (by 3 minutes in two, by 20
in the third), and afterwards does not stay: each seed has an exam where the map falls back toward chance (0.63, 0.49,
0.57) and its score with it (0.02 at 60 minutes in s0, with the map's correlation negative). The stage 1 rerun shows
the same from the score (after the swap 0.45 / 0.29 / 0.46 at 10 minutes, then 0.41 / 0.04 / 0.51 at 30 and 0.11 /
0.48 / 0.13 at 60). So with the honest eye: recalibration happens, and it is not kept steadily. The out-of-step and
frozen courses with the honest eye are still running; until they are in, nothing about concordance can be said for
the honest eye.
A cause to test: with the honest eye, what is left of the head's own movement stands out during its turns at places
that have nothing to do with the sound, and the sound's map was being taught then too. Running
(`organic-orient-devr-s0..2`): the sound's map taught only while the head is not turning (`bind_at_rest`).
The turned camera (02:17's runs): the map's slope stays 0.98-1.14 (a constant offset is nothing for it to learn) and
the scores swing 0.15-0.45 from exam to exam with no course: no reading.

**03:20 — the sound's map taught only at rest (`bind_at_rest`): worse, not adopted, and why is worth keeping.** The
adults' maps come out poor (the map's side 0.56 / 0.66 / 0.67 against 0.78 / 0.75 / 0.81) and after the swap they
barely move for an hour (0.2-0.5). At rest the head is mostly already looking at what sounds: the sound is ahead and
the seen locus is at the fovea, which teaches the map only its middle. The moments that teach where a sound to the
side is are the moments before and during the turn to it. So the turns must stay in the teaching; if what is left of
the head's own movement harms it, the remedy is elsewhere. (Runs stopped at 120 minutes of the in-step course.)

**03:20 — the honest eye, in step: retention and swap back, the map read directly (s0 / s1 / s2):** after 30 minutes
in another room the map's side 0.82 / 0.86 / 0.82 (scores 0.52 / 0.27 / 0.48); ears swapped back 0.15 / 0.20 / 0.19 at
once (the map inverted again), then at the exams at 1, 3, 10, 30 and 60 minutes: 0.24 / 0.49 / 0.29, 0.62 / 0.42 /
0.77, 0.79 / 0.72 / 0.70, 0.85 / 0.85 / 0.82, 0.77 / 0.61 / 0.79.
**The honest eye, out of step (so far to 30-60 minutes):** the map's side leaves the inverted state and wanders about
chance (0.2-0.8 from exam to exam), and the score in the dark never rises above 0.11 at any exam on any seed (in
step: 0.15-0.43 at most exams from the third minute on). So with the honest eye too, in step and out of step part,
and here chiefly in what the head does. The dips of the in-step map at single exams may be the reading's own noise
(two rooms of a minute and a half each): being measured on one frozen adult read in twelve rooms.

**03:51 — the honest eye, all three courses after the ears are swapped (the sound map's side read directly; chance
0.5; s0 / s1 / s2), and the reading's own noise.**

| min after the swap | 0 | 1 | 3 | 5 | 10 | 20 | 30 | 60 | 120 |
|---|---|---|---|---|---|---|---|---|---|
| plasticity frozen, map's side (all three seeds alike) | 0.18-0.21 | 0.18-0.20 | 0.18-0.20 | 0.20-0.21 | 0.18-0.20 | 0.17-0.19 | 0.18-0.20 | 0.17-0.20 | 0.17-0.19 |
| frozen, score in the dark | 0.01-0.03 | 0.01-0.03 | 0.02-0.04 | 0.02-0.03 | 0.02-0.03 | 0.02-0.04 | 0.01-0.03 | 0.01-0.03 | 0.02-0.03 |
| sight 3 s behind, map's side | 0.18 / 0.21 / 0.18 | 0.17 / 0.28 / 0.16 | 0.22 / 0.20 / 0.45 | 0.23 / 0.63 / 0.74 | 0.34 / 0.22 / 0.30 | 0.73 / 0.62 / 0.60 | 0.53 / 0.55 / 0.54 | 0.45 / 0.78 / 0.81 | 0.29 / 0.83 / 0.45 |
| sight 3 s behind, score | 0.03 / 0.03 / 0.01 | 0.01 / 0.11 / 0.09 | 0.00 / 0.07 / 0.09 | 0.11 / 0.05 / 0.09 | 0.10 / 0.07 / 0.08 | 0.08 / 0.09 / 0.09 | 0.08 / 0.08 / 0.08 | 0.08 / 0.08 / 0.08 | 0.09 / 0.08 / 0.08 |
| in step (from 02:49), map's side | 0.18 / 0.21 / 0.18 | 0.39 / 0.20 / 0.24 | 0.40 / 0.74 / 0.61 | 0.52 / 0.84 / 0.62 | 0.61 / 0.77 / 0.82 | 0.81 / 0.78 / 0.77 | 0.77 / 0.83 / 0.57 | 0.63 / 0.49 / 0.69 | 0.82 / 0.73 / 0.80 |
| in step, score | 0.03 / 0.03 / 0.01 | 0.19 / 0.04 / 0.03 | 0.10 / 0.28 / 0.35 | 0.25 / 0.43 / 0.22 | 0.22 / 0.18 / 0.43 | 0.32 / 0.30 / 0.24 | 0.18 / 0.26 / 0.19 | 0.02 / 0.17 / 0.15 | 0.41 / 0.15 / 0.16 |

- *The reading is steady for a head that does not change*: the frozen copies read 0.17-0.21 at all nine exams on all
  three seeds (the exams use the same rooms each time). So the in-step map's falls at single exams (0.49, 0.57, 0.63)
  are changes of the map, not of the reading. (Across different rooms one frozen adult reads with a spread of 0.07, and
  two adults of the same seed raised in separate runs read 0.78 and 0.57: the sound map with the honest eye differs
  much from life to life.)
- *With the honest eye the three courses part clearly*: frozen stays inverted and turns the head away (score 0.01-0.04);
  out of step leaves the inverted state, wanders about chance, and the head never orients (0.08-0.11, a head that
  might as well not hear, at every exam from the fifth minute); in step the map is on the right side at most exams
  after the fifth minute and the head orients (0.15-0.43) at all but a few. Concordance teaches the ear with the honest
  eye too; what it teaches is not held steadily.

**03:51 — the motor map read directly in the heads kept from the real rooms (STARSS) and on the page:** born 0.33;
after the eyes' life in 40 real recordings 0.46-0.48 in yaw and 0.52-0.56 in pitch (r 0.90-0.91, all twelve kept heads,
three seeds), 0.49-0.51 after the ears' life; the page's head (raised 30 minutes in the synthetic world) 0.61 and
0.67. So in real rooms the patch-match calibration did work, part of the way. (Those runs had the same gift as the
simulated room: the change read at the same place of a still world. The honest eye in the real rooms is still to do.)
Running: the active/passive pair rebuilt (`organic-orient-passive2-s0..2`: the passive head's film and sound 5 s late,
so its commands have nothing to do with the camera's movement), and the gift's in-step course with the map read
directly (`organic-orient-devg-s0..2`), to see whether "it holds" was the map's or only the score's.

**04:23 — with the room's gift the sound map itself holds; with the honest eye it does not.** The gift's in-step
course with the map read directly (s0 / s1 / s2; adults 0.80 / 0.86 / 0.82): the map's side 0.15 / 0.12 / 0.17 at the
swap, still 0.18-0.23 at the 5-minute exam, 0.69 / 0.73 / 0.84 at 10, then 0.83 / 0.87 / 0.82 at 20, 0.85 / 0.84 /
0.83 at 30, 0.85 / 0.83 / 0.84 at 60: steady to within 0.03. So the six-hour stability was the map's, and it was the
gift that made it; the honest eye's map (falls to 0.49-0.63 at single exams) is being taught worse. A cause under
test (`organic-orient-devt-s0..2`): the sound's map taught only by the change the head's own turn does not account
for (each site's usual leftover per degree of predicted shift, and its spread, already learned; only what stands above
is the teacher, while the head still acts on everything).

**04:23 — active against passive, rebuilt (the passive head's film and sound 5 s late; the honest eye; s0 / s1 / s2):**

| after an hour | talker in front, both senses | in the dark | the motor map's yaw slope | forward model's slope | sound map's side |
|---|---|---|---|---|---|
| born | 0.12 / 0.07 / 0.09 | 0.10 / 0.09 / 0.09 | 0.33 | 0 | |
| the active head | 0.22 / 0.19 / 0.43 | 0.19 / 0.24 / 0.42 | 0.97 / 1.01 / 0.90 | 0.87 / 0.60 / 0.98 | 0.74 / 0.73 / 0.80 |
| the passive head, given control | 0.08 / 0.08 / 0.08 | 0.08 / 0.08 / 0.08 | -27 / -220 / 644 | -33 / -53 / 18 | 0.39 / 0.22 / 0.42 |

The head that moved itself learned its body and its ears; the head carried through the same film learned nothing it
could use, on all three seeds (Held & Hein's kittens). But how the passive head fails here is partly my rule's doing:
its forward model, taught by slip that had nothing to do with its commands, walked off to shifts of tens of degrees a
step (far beyond what its motion detectors span, where no slip can call it back), took the map with it, and with a
model that wrong its sight of change is ruined and nothing can be taught through it. A model that nothing confirms
should fade, not run away: the forward model now has a slow decay and predicts no shift beyond twice its detectors'
span. Running again with that (`organic-orient-passive3-s0..2`), where the question is the fair one: does the passive
head come out knowing nothing of its body (model near zero, map as born), and what of the sound map then?

**05:00 — the gift's in-step course, complete, and the honest eye taken to the real rooms.** The gift's sound map at
the 120-minute exam: 0.80 / 0.88 / 0.83 (scores 0.23 / 0.22 / 0.29): steady from 20 minutes on, on all three seeds.
The passive heads of 04:23, given 20 minutes of acting: still nothing (0.08; the runaway model does not come back).
(The reruns of 04:25 failed at once on a name of mine clashing with another, a decay; mended and relaunched 04:57.)
The honest eye now runs in the real rooms too (experiments/orient_starss.py `REAFF=1`: consecutive frames of the
360-degree video read from the head's pose as it turns, between the pixels; the forward model, the map taught through
it; the map and the model read directly at every test). Smoke reading on one recording lived twice: the forward
model's slope 0.99 against the true turn (r 1.00), the map's slope 0.33 → 0.40. Three seeds running on 40 recordings
(`organic-starss-honest0..2`).

**05:28 — the honest eye in the real rooms, first reading (after the eyes' life in 40 recordings; unseen recordings,
three directions; s0 / s1 / s2):** the motor map's yaw slope 0.70 / 0.75 / 0.77 (r 0.92-0.94; the patch match with the
gift had reached 0.46-0.48), the forward model's shift against the true turn 0.97 / 0.89 / 0.89 (r 1.00); a speaker
within +-15 degrees 0.15 / 0.27 / 0.24. The body is learned from real video with no gift, and better than before. The
ears' life and its tests are running.

**05:59 — readings.**
- *The passive head with a bounded forward model* (film and sound 5 s late; s0 / s1 / s2): the active head as before
  (map 0.95 / 0.96 / 0.99, model 1.00 / 1.00 / 0.99, sound map's side 0.79 / 0.67 / 0.77, talker in front with both
  senses 0.35 / 0.23 / 0.36); the passive head, given control, does not orient at all (0.08 on every test), its model
  is wrong (-0.25 / -5.1 / -6.9) and its motor map grew without bound (slopes of tens of thousands to millions: taught
  through a model nothing confirmed, the map fed on its own commands). The result stands on all six pairs so far
  (passive experience teaches the head nothing it can use); the map's runaway is again partly my rule's: a command
  now saturates at twice what the neck's top speed asks (motor neurons have a top rate). To run again with that,
  for the fair question (bounded but wrong, and does acting mend it?).
- *The sound map taught only by unexplained change, the honest eye* (to the 60-minute exam): the adults' maps 0.56 /
  0.81 / 0.65 and after the swap 0.78 / 0.56 / 0.68 at 10 minutes, 0.82 / 0.74 / 0.57 at 20, 0.84 / 0.79 / 0.73 at 30,
  0.69 / 0.78 / 0.67 at 60: no steadier than the plain honest eye, and the adults no better. Not what was wrong.
- *The honest eye in the real rooms, after the ears' life*: the motor map 0.80 / 0.84 / 0.85, the forward model 1.00 /
  1.04 / 1.01; a speaker within +-15 degrees with both senses 0.15 / 0.18 / 0.39, in the dark 0.13 / 0.16 / 0.38
  (control so far 0.10 for s0); the tilt never at its stop. As in the simulated room: the body is learned well and
  alike on every seed, the ears' use differs much from life to life (one seed strong, two weak).
Instead of trying remedies by guess, what teaches the sound map is now being read moment by moment
(experiments/orient_teacher.py: at each teaching moment, where sight's locus was against where the talker was, at
rest and during turns, with the gift and with the honest eye).

**06:27 — what teaches the sound map, read moment by moment; and a fault of the simulated room found by it.**
- *The real rooms' control* (honest eye; dark, ears from another recording): 0.10 / 0.10 / 0.05, against 0.13 / 0.16 /
  0.38 with its own ears: above the control on all three, strongly on one.
- *The teacher* (experiments/orient_teacher.py; an adult's next 15 minutes in a new room, seed 0, one life each): at
  each moment the sound map is taught, where sight's strongest site was against where the talker was.

  | seed 0 | teaching moments | of them while turning (>= 5 deg/s) | locus on the talker's side (talker 15-60 deg off the middle) | within 15 deg of the talker (same) |
  |---|---|---|---|---|
  | the room's gift | 4327 | 94% | 0.83 | 0.66 |
  | the honest eye | 5104 | 98% | 0.58 | 0.39 |

  So the honest eye's teacher points at the talker's side little better than a coin, and nearly all teaching happens
  while the head turns: what its own turn leaves in the picture is what teaches. That is the cause of the unsteady map.
- *How much a turn must leave* (150 turns of up to 6 degrees, no one moving; the change left when the TRUE turn is
  given, as a share of the raw change): 0.31 for yaw turns at level gaze, 0.37 with tilt; 0.28 when each site is given
  its own shift from the rotation; 0.24 with an eye of three times the acuity. The learned model leaves 0.50-0.53. So
  a third of the change stayed even for a perfect model, and it was neither the eye's grain nor the geometry.
- *The fault:* MuJoCo's default lamp sits on the camera and turns with it (a "headlight", diffuse 0.4), so every
  surface's shading changed with each turn of the head: light that no room gives and no model of one's own movement
  could explain. With the room lit from four fixed lamps instead (`SIM_HEADLIGHT=0`, same mean light 0.33 against
  0.35): the change left with the true turn given falls from 0.0061 to 0.0020 for yaw turns (0.31 → 0.15 of raw) and
  from 0.0102 to 0.0052 with tilt (0.37 → 0.27; what stays there is one shift for all sites where a tilted gaze
  needs each its own). This is the room made more like a room, not a rule in the head. Everything measured with the
  honest eye so far was measured under the turning lamp (the gift's runs are untouched by it: both views there are
  taken from one pose). The old lamp stays the default until the runs are redone.
- Running with fixed lamps, honest eye, three seeds: the teacher's reading (`organic-orient-teacherl-s0..2`; the gift
  under the same lamps `-teacherlg-s0..2`; the old lamp's seeds 1 and 2 `-teacherh-s1..2`) and the swapped-ears
  course at the ages fixed before (`organic-orient-devl-s0..2`).

**07:04 — the lamp was a fault, but not the cause.** With fixed lamps (three seeds, one life each):

| the teacher (talker 15-60 deg off the middle) | locus on the talker's side | within 15 deg | talk time with the head at rest |
|---|---|---|---|
| the room's gift, fixed lamps | 0.78 / 0.70 / 0.72 | 0.48 / 0.44 / 0.47 | 0.13 / 0.11 / 0.12 |
| the honest eye, fixed lamps | 0.57 / 0.57 / 0.57 | 0.32 / 0.37 / 0.36 | 0.03 / 0.06 / 0.08 |
| the honest eye, the old lamp | 0.58 / 0.55 / 0.64 | 0.39 / 0.42 / 0.49 | - / 0.06 / 0.05 |

The fixed lamps did not mend the teacher (my guess of 06:27 was wrong as the cause; the lamp on the camera remains a
fault of the room worth removing). The swapped-ears course under fixed lamps is no steadier either (map's side, s0 /
s1 / s2; adults 0.83 / 0.73 / 0.77): 0.30 / 0.24 / 0.21 at the swap, 0.69 / 0.71 / 0.65 at the 10-minute exam, 0.64 /
0.79 / 0.71 at 20, 0.80 / 0.82 / 0.72 at 30, 0.69 / 0.57 / 0.62 at 60 (120 to come). Also read: the honest-eye head is
almost never at rest while someone talks (3-8% of talk steps, the gift's head 11-13%): what a turn leaves drives the
next turn.

What else was ruled out, with the true turn given and no one moving (yaw turns at level gaze, fixed lamps): the change
left is nearly the same size whatever the turn (0.0010 for turns of 0.05-0.25 degrees, 0.0018-0.0021 from 0.25 to 6),
so for the small turns the head mostly makes (median 0.7 degrees a step) knowing the turn takes away little (0.82 of
raw stays for the smallest, 0.41 for 0.25-1 degree). Pooling the light of each point's patch (the picture drawn 2, 4,
6 times finer and averaged, `SIM_SUPERSAMPLE`) does not lower it (so not the drawing's aliasing); wider receptive
fields (a blur of about a degree) lower its size threefold but not its share. A floor of this size is what the
picture's 8-bit light levels would give (each level 1/255; any move re-rolls every point's rounding).
Running (`organic-orient-leftover-s0..2`, experiments/orient_leftover.py): in a real life of the honest-eye head,
the same pair of frames read three ways (the gift; the previous frame placed by the TRUE turn; placed by the learned
model), and for each where the strongest site lies against the talker. If the true turn gives back the gift's teacher,
the head lacks a good sense of its own turn (canals, the neck's own report); if not, the fault is in what the eye
compares.

**07:30 — the true turn does not give back the gift's teacher: the fault is in what the eye compares, and the head
never holds still.** In a life of the honest-eye head (fixed lamps; raised 30 minutes, read over 10; three seeds), the
same pairs of frames read three ways; while someone talks 15-60 degrees off the middle, how often each picture's
strongest site lies on the talker's side (s0 / s1 / s2):

| picture of change | all moments | while the head moves (> 0.25 deg a step) | "at rest" (<= 0.25 deg a step) |
|---|---|---|---|
| the gift (both frames from one pose) | 0.82 / 0.81 / 0.87 | 0.80 / 0.78 / 0.82 | 0.87 / 0.89 / 0.95 |
| the previous frame placed by the TRUE turn | 0.60 / 0.59 / 0.62 | 0.58 / 0.56 / 0.59 | 0.63 / 0.67 / 0.67 |
| placed by the learned forward model | 0.59 / 0.58 / 0.61 | 0.56 / 0.55 / 0.57 | 0.63 / 0.66 / 0.67 |
| the gift, wider fields (about a degree) | 0.82 / 0.82 / 0.88 | 0.79 / 0.78 / 0.82 | 0.88 / 0.91 / 0.97 |
| the true turn, wider fields | 0.65 / 0.66 / 0.70 | 0.61 / 0.61 / 0.63 | 0.75 / 0.77 / 0.82 |

- The learned model is as good as the truth for this (0.59 against 0.60), though its slope against the true turn was
  0.58 / 0.87 / 0.78 (r 0.99; error 0.2-0.5 degrees a step at the median). A better sense of its own turn (canals, a
  gyroscope) would not mend the teacher: this answers the question set at 07:04.
- Mean change at a site: while moving, the world's own 0.0011, with the true turn 0.0060-0.0067, with the model
  0.0057-0.0063, raw 0.0089-0.0104; "at rest", the world's own 0.0001-0.0002 against 0.0010 for all the others.
- "At rest" the head was not at rest: the head's motor noise was a constant (0.05 of a command, about 0.15 degrees a
  step) added whether or not a command was sent, so the head shook through its whole life, and at this eye's grain
  that shake changes every site's light five times more than a talker does. Muscles do not do that: their noise
  grows with the command and is nothing without one (Harris & Wolpert 1998; Jones, Hamilton & Wolpert 2002); a servo
  without a command stands still. Now an option (`motor_noise_cv`, `MOTOR_NOISE_CV=0.1`: noise a tenth of the command).
  Running with it, fixed lamps, three seeds: this same reading (`organic-orient-leftovern-s0..2`) and the teacher's
  (`organic-orient-teachern-s0..2`).
- The swapped-ears course under fixed lamps, complete (map's side): at the 120-minute exam 0.50 / 0.79 / 0.80 after
  0.69 / 0.57 / 0.62 at 60: still unsteady, as before the lamps were fixed.

**07:47 (written 07:50) — with motor noise in proportion to the command, the honest eye at rest sees nearly as the gift; but while
anyone talks the head is almost never at rest.** (`MOTOR_NOISE_CV=0.1`, fixed lamps, three seeds; the reading of 07:30
repeated: locus on the talker's side, talker 15-60 degrees off the middle, s0 / s1 / s2)

| picture of change | at rest (<= 0.25 deg a step) | while the head moves |
|---|---|---|
| the gift | 0.92 / 0.94 / 0.94 | 0.83 / 0.88 / 0.81 |
| the previous frame placed by the true turn | 0.83 / 0.84 / 0.86 (was 0.63 / 0.67 / 0.67) | 0.61 / 0.65 / 0.60 |
| placed by the learned model | 0.82 / 0.84 / 0.84 | 0.59 / 0.54 / 0.59 |
| the true turn, wider fields | 0.88 / 0.91 / 0.92 | 0.64 / 0.74 / 0.63 |

Mean change at a site at rest: the world's own 0.0001-0.0002, the honest eye 0.0003-0.0005 (it was 0.0010). So at
rest the honest eye is now nearly the gift, and while moving it is still poor whatever it knows of its turn.
But the teacher's reading with ears on (`organic-orient-teachern-s0..2`) did not change: locus on the talker's side
0.53 / 0.54 / 0.58, because the head is at rest only 5-6% of the time someone talks (75-82 teaching moments at rest
of about 5000). Why: a locus (and a sound always raises one) renews the turn's command every 50 ms, so while anyone
talks the head pursues without pause; the map's commands mean "hold this for T_REF", a saccade, but only the babble was
made of saccades and holds.
Next (`saccadic`, an option; organic/orient.py act): a turn is a saccade of the head: a command once begun is held
T_REF; nothing new begins until the neck reports it has come to rest; then a locus must stand out for the saccade's
latency (0.2 s) before the next turn; what is seen while the head moves neither drives a turn nor teaches the sound's
map (saccadic suppression). It is also what a camera on a real neck needs (a moving camera blurs).

**07:52 — the saccadic head, a first look (seed 0, one short life each; not a result).** After 8 minutes with eyes the
motor map is as the pursuing head's (yaw slope 0.38 against 0.40); in 4 minutes with ears it is at rest 0.32 of the
time someone talks (the pursuing head 0.09), makes 0.83 driven saccades a second, and has the talker in front 0.19 of
talk time against 0.34 (one room, one run: within what one room's run-to-run spread allows, to be read on the real
runs). Running, three seeds, fixed lamps, noise by the command, saccadic: the teacher's reading with the honest eye
(`organic-orient-teachers1-s0..2`) and with the gift (`-teachers0-s0..2`), and the swapped-ears course with the honest
eye at the ages fixed before (`organic-orient-devs-s0..2`).

**08:23 — with turns as saccades the honest eye teaches the sound map as the gift does.** (fixed lamps, motor noise by
the command, `SACCADIC=1`; three seeds, one life each; s0 / s1 / s2)

| the teacher, in an adult's next 15 minutes (talker 15-60 deg off the middle) | locus on the talker's side | within 15 deg | at rest, of talk time | teaching moments | talker in front in that life |
|---|---|---|---|---|---|
| the honest eye, pursuing (07:47) | 0.53 / 0.54 / 0.58 | 0.30 / 0.35 / 0.35 | 0.05 / 0.06 / 0.05 | 5770 / 4654 / 5065 | - |
| the honest eye, saccadic | 0.79 / 0.77 / 0.79 | 0.60 / 0.59 / 0.61 | 0.28 / 0.29 / 0.28 | 547 / 661 / 539 | 0.29 / 0.26 / 0.29 |
| the gift, saccadic | 0.73 / 0.77 / 0.80 | 0.45 / 0.46 / 0.51 | 0.37 / 0.36 / 0.38 | 1168 / 1092 / 1074 | 0.15 / 0.17 / 0.17 |
| the gift, pursuing (07:04) | 0.78 / 0.70 / 0.72 | 0.48 / 0.44 / 0.47 | 0.13 / 0.11 / 0.12 | 3803 / 3760 / 3593 | - |

A tenth of the teaching moments, and each worth more. (Why the gift's saccadic head has the talker in front less than
the honest one in that life is not understood; one life each.)

The swapped-ears course with this head (the honest eye; the sound map's side read directly; ages fixed before):

| | adult (map's side; score in the dark) | swap | 1 | 3 | 5 | 10 | 20 | 30 | 60 min |
|---|---|---|---|---|---|---|---|---|---|
| s0 | 0.84; 0.27 | 0.23 | 0.23 | 0.21 | 0.24 | 0.28 | 0.40 | 0.39 | 0.83 |
| s1 | 0.81; 0.28 | 0.14 | 0.14 | 0.12 | 0.15 | 0.29 | 0.23 | 0.81 | 0.86 |
| s2 | 0.83; 0.27 | 0.16 | 0.17 | 0.17 | 0.18 | 0.37 | 0.80 | 0.83 | 0.83 |

- The adults are alike on the three seeds (map's side 0.81-0.84, score 0.27-0.28), which the honest eye had not given
  before (0.56 / 0.81 / 0.65 at 04:25; 0.83 / 0.73 / 0.77 under fixed lamps).
- After the swap the map stays inverted through the 5-minute exam on all three, and is on the right side on all three
  by the 60-minute exam (one seed by 20, one by 30); the exam at 120, the retention after another room and the swap
  back are still running. No time or rate is claimed: these are three lives in one kind of room, read at ages fixed
  beforehand, and the course is slower than the pursuing head's because it is taught ten times less often.
Running: the whole senses test with this head (`organic-orient-sims-s0..2`: born, eyes, both, dark, control; motor
halved, camera turned, ears swapped at 10, 30, 60 min) and two ablations of what was changed with the saccades, by the
teacher's reading and the adult's map (`organic-orient-teachera-s0..2`: the constant motor noise back;
`organic-orient-teacherb-s0..2`: the lamp on the camera back).

**08:48 — the saccadic head's course to 120 minutes, and the ablations: it was the saccades.**
- Swapped ears, the honest eye, saccadic: the map's side at the 120-minute exam 0.85 / 0.86 / 0.82 (at 60: 0.83 / 0.86 /
  0.83); score in the dark 0.24 / 0.30 / 0.32. Once on the right side it has stayed there at every later exam on all
  three seeds (s0 from 60, s1 from 30, s2 from 20); the pursuing head's map fell between exams (0.50-0.63). Retention
  after another room and the swap back still running.
- The ablations (saccadic head, honest eye; the adult's sound map read directly, then the teacher's reading):

  | | adult's map side | teacher: locus on the talker's side |
  |---|---|---|
  | saccadic, fixed lamps, noise by the command (08:23) | 0.84 / 0.81 / 0.83 (the course's adults) | 0.79 / 0.77 / 0.79 |
  | the constant motor noise back | 0.84 / 0.82 / 0.83 | 0.84 / 0.72 / 0.69 |
  | the lamp on the camera back | 0.83 / 0.86 / 0.78 | 0.80 / 0.77 / 0.73 |

  With saccades the adults' maps are as good with the old noise or the old lamp: neither fault was what kept the map
  unsteady; pursuing was. (Both stay corrected: a head that shakes without a command and a lamp that turns with the
  camera are not things a real head or room has.)
- Kris (08:45): go on to the real rooms with the saccadic head. `SACCADIC` and `MOTOR_NOISE_CV` added to
  experiments/orient_starss.py; three seeds running on 40 recordings with the honest eye (`organic-starss-sacc0..2`).

**08:58 — the saccadic head: retention, the swap back, and the senses test so far (honest eye; s0 / s1 / s2).**
- After the 120-minute exam, 30 minutes in another room: the map's side 0.84 / 0.85 / 0.83 (score 0.27 / 0.31 / 0.31):
  kept. The original ears given back: 0.16 / 0.17 / 0.17 at once, and still 0.16 / 0.19 / 0.17 at the 10-minute exam:
  not realigned at that age (after the first swap this head's map was still inverted at 10 minutes too). The earlier
  sentence "realigned in 10 minutes" belonged to the pursuing head with the room's gift and does not hold for this
  head; a swap-back course with later exams is owed.
- The senses test (30 min with eyes, 30 with eyes and ears; four new rooms):

  | | talker within +-15 deg | motor map's yaw slope |
  |---|---|---|
  | born | 0.10 / 0.12 / 0.11 | 0.33 |
  | lived with eyes, tested with eyes | 0.08 / 0.08 / 0.08 | 0.44 / 0.44 / 0.49 |
  | lived with eyes and ears, tested with both | 0.25 / 0.27 / 0.30 | 0.86 / 0.82 / 0.95 |
  | the same adult, ears off | 0.09 / 0.15 / 0.12 | |
  | the same adult, camera dark | 0.25 / 0.27 / 0.30 | |

  Two things to look into, not yet understood: (1) with saccades the motor map is learned later (0.44-0.49 at the
  30-minute test where the pursuing head had 0.88-0.94; 0.82-0.95 by 60); (2) sight alone does not bring the talker to
  the front with this head (at the born head's level), so all of its orienting to a talker is the ears' (the dark as
  good as both). The control and the body changes are still running.
Running: active against passive with this head (`organic-orient-passive4-s0..2`; the passive head's model and
commands now bounded).

**09:05-09:30 — Kris: the head is to be a person's, not an owl's** ("cuello con movimientos lentos y movimientos
sacádicos dentro de lo que ve la cámara"). The neck-only saccadic head stays as a comparison. Built
(organic/gaze_head.py `GazeHead`, experiments/orient_gaze.py; first version, smoke test running):
- *The eye*: a window of 60 by 40 degrees in the camera's frame (sites 3.75 degrees apart; the simulated camera drawn
  twice finer), held at a place in its orbit (+-26 by +-20 degrees: what the camera's 113 by 80 leaves). It is the
  saccadic colliculus of 07:55 with an eye's speed (a burst of 0.1 s, a plant that follows at once), its own forward
  model for its saccades, and the orbit's edge felt as a stop.
- *The neck*: slow (60 degrees a second at most); it moves only when the eye has come to rest more than 15 degrees
  from the orbit's middle (the range people cover with the eyes alone: Stahl 1999), one movement of 0.6 s toward where
  the eye looks, by a map from the orbit's place to a neck command (born at a third of its gain).
- *The reflex* (vestibulo-ocular): while the neck turns the eye turns back by what a forward model of the neck's
  commands predicts for the view (born zero, taught by the slip left: Ito 1982; Miles & Fuller 1974); the neck's map
  is taught by how far the reflex turned the eye back. Nothing is seen or taught while the neck moves.
- *Ears on the head, eye in its orbit*: cells of the eye's place multiply the sound's direction cells before the
  sound's map (Jay & Sparks 1984; Zipser & Andersen 1988); `EYE_POS=0` removes them (a sense's signal severed).
- *Given, not learned* (to be said wherever this is shown): that the eye leads and the neck recentres it beyond the
  eye-only range; the reflex's path; the copy of the neck's command standing where the canals would; the reflex moving
  the eye exactly. *Learned*: both motor maps, both forward models (so the reflex's gain), the sound's map.
- First two minutes (seed 0, eyes only, before any tuning; not a result): 15.6 ms a step; the reflex's prediction at
  0.47 of the true neck turn and rising; the neck moving 45% of the time (the reflex still weak, so a head movement
  does not yet bring the eye back to the middle and another follows).
(A slip of mine at 09:20: the new head was first written over organic/gaze.py, the reading gaze of November; restored
from git at once, nothing lost, and the new file is organic/gaze_head.py.)

**09:36-09:50 — readings, and the person's head mended once.**
- *The saccadic (neck-only) head's senses test, more of it* (s0 / s1 / s2): the control (dark, ears in another room)
  0.07 / 0.05 / 0.06 against 0.25 / 0.27 / 0.30 with its own ears. Motor made half as strong: the map's yaw slope 0.43 /
  0.41 / 0.48 at once, 0.58 / 0.58 / 0.56 at the 10-minute exam, 0.64 / 0.67 / 0.69 at 30 (60 running): relearning,
  later than the pursuing head did (which had reached 0.9-1.0 by its 60-minute exam).
- *The saccadic head in the real rooms, after the eyes' life* (40 recordings): the motor map 0.53 / 0.53 / 0.58 (the
  pursuing head 0.70-0.77), the forward model 1.00 / 0.91 / 0.93; a speaker within +-15 degrees 0.23 / 0.14 / 0.20; and
  the tilt at its stop 0.17 / 0.32 / 0.34 of the test time (the pursuing head 0.04): to be looked into when the ears'
  life is in.
- *The person's head, the 5 + 5 minute smoke* (seed 0; not a result): the reflex's prediction 0.82-0.84 of the true
  neck turn after 5 minutes; but the neck's map did not learn (0.34 as born). Cause: built as a map of separate places
  in the orbit, each movement taught only the place as far out as the head had turned, and a head born with a third of
  its gain never turns as far as the far places ask. Now the neck's command is a reflex with a learned gain (a linear
  map from the eye's place in its orbit, taught by the delta rule from how far the reflex turned the eye back and the
  command that did it): in 4 minutes the gain goes from 0.33 to about 1.5 (in units of an ideal plant; the real one
  lags) and a neck movement leaves the eye at 0.7 of its distance from the orbit's middle. The eye's own map learns
  slowly so far (0.33 → 0.42 in 10 minutes); its forward model is now read too. Three seeds running, 30 + 30 minutes
  (`organic-gaze-s0..2`).

**10:11 — readings (s0 / s1 / s2).**
- *The saccadic (neck-only) head in the REAL rooms, the honest eye* (40 recordings lived, 8 unseen, three directions;
  a speaker within +-15 degrees of the front, of speech time):

  | | both senses | in the dark | control (dark, ears from another recording) | motor map | forward model | tilt at its stop |
  |---|---|---|---|---|---|---|
  | the pursuing head (05:59) | 0.15 / 0.18 / 0.39 | 0.13 / 0.16 / 0.38 | 0.10 / 0.10 / 0.05 | 0.80 / 0.84 / 0.85 | 1.00 / 1.04 / 1.01 | 0.00 |
  | the saccadic head | 0.29 / 0.32 / 0.21 | 0.28 / 0.30 / 0.21 | 0.13 / 0.10 / 0.06 | 0.84 / 0.84 / 0.81 | 1.01 / 0.97 / 1.01 | 0.00-0.01 |

  In the dark the saccadic head is at two to three times its control on every seed (the pursuing head on one seed
  of three). One seed is lower than it was (0.38 → 0.21): the gain is in the evenness across lives, not in the best
  life. The tilt at its stop after the eyes' life (0.17-0.34, noted 09:36) is gone after the ears' life.
- *The saccadic head's senses test, the rest so far*: motor half as strong, the map at the 60-minute exam 0.62 / 0.69 /
  0.72 (from 0.41-0.48 at once): relearning, not complete at that age.
- **Active against passive is withdrawn as a result: the pair was not built right.** With the saccadic head the
  "passive" head (the active head's film and sound 5 s late) came out almost as the active one: the talker in front in
  the dark 0.21 / 0.18 / 0.26 against 0.28 / 0.28 / 0.28, the sound map's side 0.85 / 0.78 / 0.81 against 0.86 / 0.79 /
  0.84, the motor map 0.69 / 0.58 / 0.66 against 0.72 / 0.83 / 1.00. A head whose commands move nothing cannot learn a
  motor map; so its commands were not unrelated to the film. The likely reason: both heads answer the same events by
  the same rules with the same latency, and film and sound were delayed together, so the film's turns arrive just when
  the passive head sends its own. The earlier pairs (04:23, 05:59), where the passive head learned nothing and its
  model ran away, had the same fault and prove nothing either way. Rebuilt (experiments/orient_passive.py
  `YOKE=room`): the passive head is in ANOTHER room, its camera carried by the active head's movements, so what it
  answers to and how its camera moves are unrelated, and it still sees and hears its room's people together. The
  prediction is now sharper: nothing of its body (map, model), and perhaps its ears all the same (sight can teach
  hearing without one's own movement). Running: `organic-orient-passive5-s0..2`.
- *The person's head, first three seeds, 30 + 30 minutes* (gaze = neck + eye within +-15 degrees of the talker):

  | | gaze on the talker | all at rest | neck movements a minute | the reflex | eye's map | eye's forward model | orbit left after a neck movement |
  |---|---|---|---|---|---|---|---|
  | born | 0.07 / 0.09 / 0.10 | 0.12 | 76-80 | 0 | 0.33 | - | - |
  | lived with eyes, tested with eyes | 0.11 / 0.13 / 0.08 | 0.66-0.76 | 11-17 | 0.64 / 0.91 / 0.85 | 0.56 / 0.69 / 0.70 | 0.50 / 0.63 / 0.61 | 0.30 / 0.23 / 0.39 |
  | lived with eyes and ears, both | 0.20 / 0.18 / 0.15 | 0.25-0.36 | 37-46 | 0.60 / 1.03 / 1.08 | 0.91 / 0.90 / 0.80 | 0.62 / 0.53 / 0.50 | 0.68 / 0.41 / 0.87 |
  | the same adult, ears off | 0.13 / 0.12 / 0.14 | 0.61-0.65 | 17-23 | | | | |

  The parts learn (the reflex from nothing to about the true turn, the eye's map 0.33 → 0.8-0.9, the neck's gain), and
  the ears add to sight on the three seeds; the gaze is on the talker less than the neck-only head's (0.25-0.30) at
  this first version. Seen and not yet understood: with ears on the neck moves 37-46 times a minute and leaves the eye
  far from the orbit's middle (0.4-0.9 of where it was), so the head is busy most of the time; the eye's forward model
  stays at 0.5-0.6 of its true turns. The dark, the control and the sound map with the eye's place are still running.

**10:44 — readings (s0 / s1 / s2).**
- *The saccadic (neck-only) head's senses test, the ears swapped* (in the dark): 0.03 / 0.01 / 0.01 at once, 0.03 / 0.02
  / 0.02 at the 10-minute exam, 0.21 / 0.04 / 0.14 at 30, 0.23 / 0.28 / 0.25 at 60 (the adults' 0.25-0.30): the course of
  08:48 seen again in behaviour, on other lives.
- *The withdrawn pair's last lines* (passive head given 20 minutes of acting): as the active one (0.23-0.27 in the
  dark), as expected of a head that was never passive.
- *The person's head, the rest of its first three seeds:* in the dark the gaze is on the talker 0.21 / 0.14 / 0.13
  against the control's 0.08 / 0.07 / 0.10 (the neck-only head 0.25-0.30 against 0.05-0.07): the ears are used, weakly,
  and on one seed hardly above the control. The sound's map read directly: the peak on the talker's side as seen from
  the eye 0.71 / 0.79 / 0.79. **The eye's place is not being taken into account as intended**: with the eye held 15
  degrees to a side, the map's peak moves WITH the eye (compensation -1.2 / -1.1 / -2.0, where +1 is a map that
  follows the eye and 0 one that ignores it). A reading of why, not checked: in its life the eye is off to a side
  mostly because something is further out on that side, so what the eye-place cells learn is that regularity (the eye
  to the left: the sound is probably further left) and not the shift of each direction.
- Two variants running, three seeds each: the neck following the eye without stopping (`FOLLOW=smooth`: once the eye
  rests beyond its own range the neck's command is renewed from the eye's place every step until the eye is near the
  orbit's middle, and a sound may still move the eye meanwhile; `organic-gaze-smooth-s0..2`), and the eye's place
  severed from the sound's map (`EYE_POS=0`; `organic-gaze-nopos-s0..2`).

**11:17 — active against passive, rebuilt: the passive head learns its ears and nothing of its body.** (the saccadic
neck-only head, the honest eye; the passive head in another room, its camera carried by the active head's movements;
30 minutes with eyes and 30 with eyes and ears; s0 / s1 / s2)

| | talker in front, both senses | in the dark | motor map's yaw slope (r) | forward model against the true turn | change left, of raw | sound map's side |
|---|---|---|---|---|---|---|
| born | about 0.10 | about 0.10 | 0.33 (1.0) | 0 | 1 | - |
| the active head | 0.27 / 0.29 / 0.26 | 0.27 / 0.30 / 0.22 | 0.78 / 0.64 / 0.68 (0.84-0.87) | 1.09 / 0.78 / 0.68 | 0.59 / 0.59 / 0.63 | 0.84 / 0.74 / 0.83 |
| the passive head, given control | 0.08 / 0.11 / 0.08 | 0.08 / 0.12 / 0.09 | 0.32 / 0.31 / 0.24 (0.59 / 0.84 / 0.33) | -0.38 / -0.88 / -0.17 | 1.22 / 1.49 / 1.09 | 0.83 / 0.69 / 0.83 |

On all three seeds: the head carried through a room learns where sounds are as well as the one that moved itself
(sight teaches hearing without one's own movement), and learns nothing of its body: its motor map is as it was born
or worse, its model of its own movement is wrong (it makes its sight worse than no model), and it does not orient
(at the born head's level, with a sound map that is right). Knowing where a sound is and knowing how to turn there
are learned from different things; only the second needs one's own movement (Held & Hein's kittens saw, and could not
guide themselves by sight). What it does after 20 minutes of acting is still running. One caution: three lives, one
kind of room, an hour each; and the passive head's teaching moments are those when IT believes itself at rest, while
its camera may be moving.

**11:17-11:30 — the person's head: two variants read, three faults found.**
- *The neck following without stopping, with the eye-place cells* (`FOLLOW=smooth`): gaze on the talker with both
  senses 0.07 / 0.24 / 0.09, in the dark 0.06 / 0.24 / 0.10 (control 0.05 / - / 0.10). On two seeds of three the head
  never stops following (no new neck movement begins in the tests because one never ends): the eye-place cells say a
  sound lies further to the side the eye already looks (the bias read at 10:44; here "compensation" -3.5), the eye
  waits at that edge and the neck turns on. One seed works (0.24).
- *The eye's place severed* (`EYE_POS=0`, the first version's neck): 0.09 / 0.17 / 0.26 with both senses, 0.09 / 0.17 /
  0.26 in the dark (control - / 0.08 / 0.12); the sound's map is better without the cells (r with the talker as seen
  from the eye 0.61 / 0.70 against 0.43-0.52 with them). On s0 the reflex lost its sign during the ears' life (-0.19)
  and the neck moved 62 times a minute.
- Faults found and mended: (1) the eye's forward model kept its command copies at the neck's pace and was slow and
  short (0.2 of its true turns after 4.5 minutes, 0.5-0.6 after an hour): with traces at an eye's pace 0.72 after 4.5
  minutes; (2) the reflex was taught by the slip left when the eye was at its orbit's edge and could not turn back (its
  gain grew to 1.5-1.6, or lost its sign): no teaching at the stop now; (3) the eye-place cells as built learn a bias,
  not a shift, and feed a runaway: off by default (`EYE_POS=5` keeps them for a later, better design). Running again,
  three seeds each: `organic-gaze-v2-s0..2` (neck in steps), `organic-gaze-v2smooth-s0..2` (neck following).

**11:51 — the person's head, mended, on three seeds; and the passive head once it acts.**
(30 minutes with eyes, 30 with eyes and ears; gaze = neck + eye within +-15 degrees of the talker, of talk time; s0 / s1
/ s2)

| | both senses | in the dark | control (dark, ears in another room) | ears off | sound map: peak on the talker's side, from the eye |
|---|---|---|---|---|---|
| the neck-only saccadic head ("owl", 08:58) | 0.25 / 0.27 / 0.30 | 0.25 / 0.27 / 0.30 | 0.07 / 0.05 / 0.06 | 0.09 / 0.15 / 0.12 | 0.84 / 0.81 / 0.83 (adults of 08:23) |
| the person's head, neck in steps | 0.22 / 0.24 / 0.23 | 0.23 / 0.20 / 0.22 | 0.06 / 0.07 / 0.10 | 0.11 / 0.10 / 0.12 | 0.87 / 0.82 / 0.85 |
| the person's head, neck following | 0.33 / 0.35 / 0.15 | 0.34 / 0.36 / 0.16 | 0.07 / 0.10 / 0.11 | 0.11 / 0.11 / 0.13 | 0.76 / 0.80 / 0.51 |

What the person's head learned, read directly (neck in steps; following alike): the eye's forward model 0.85 / 0.85 /
0.91 of its true turns and its motor map 0.96 / 0.86 / 0.83; the reflex 0.68 / 0.89 / 0.76 of the true neck turn; the
neck's gain 1.5-2.0 (in an ideal plant's units), a neck movement leaving the eye at 0.3-0.6 of where it was.
- With the neck in steps the person's head is even across the three lives and its ears are used at two to three and a
  half times the control, a little under the owl. With the neck following, two lives are the best seen so far and one
  is weak (its sound map did not form: 0.51). Three more seeds of each are running (`organic-gaze-v2-s3..5`,
  `organic-gaze-v2smooth-s3..5`) before one is taken as the head.
- As in the owl, sight alone does not bring the talker to the gaze (at the born level): the ears do it.
- *The passive head given 20 minutes of acting* (the rebuilt pair): its motor map 0.60 / 0.50 / 0.56 (it was 0.32 / 0.31
  / 0.24), its model 0.50 / 0.70 / 0.36 (it was negative), the talker in front in the dark 0.11 / 0.13 / 0.09 (still the
  born head's level at this exam). Its body begins to be learned once it moves itself.
- Running: the ears swapped on the person's head (neck in steps), exams in the dark and the sound map at 0, 10, 30, 60
  and 120 minutes (`organic-gaze-swap-s0..2`).

**12:32 — the person's head on six seeds: the neck that follows is the head.** (gaze within +-15 degrees of the
talker; seeds 0 to 5)

| | both senses | in the dark | control |
|---|---|---|---|
| neck in steps | 0.22 / 0.24 / 0.23 / 0.23 / 0.10 / 0.21 | 0.23 / 0.20 / 0.22 / 0.23 / 0.11 / 0.23 | 0.06-0.10 |
| neck following the eye | 0.33 / 0.35 / 0.15 / 0.34 / 0.33 / 0.32 | 0.34 / 0.36 / 0.16 / 0.33 / 0.31 / 0.31 | 0.07-0.11 |
| the neck-only saccadic head (three seeds) | 0.25 / 0.27 / 0.30 | 0.25 / 0.27 / 0.30 | 0.05-0.07 |

Five lives of six with the following neck are above every life of the neck-only head; one (s2) did not form its sound
map (peak on the talker's side 0.51). With the neck in steps one life of six was lost another way (its reflex ended at
0.14 of the true neck turn). The following neck is now the experiment's default (`FOLLOW=smooth`). Not robust yet and
to be read, not guessed: the reflex ends between 0.45 and 0.9 of the true turn from life to life (0.57-0.61 with the
following neck, where the eye waits at its orbit's edge much of the time and the reflex is then not taught).
- *Ears swapped on the person's head* (neck in steps; so far): in the dark 0.01-0.02 at once (the adults' 0.21-0.24),
  0.03 at the 10-minute exam, 0.04 / 0.04 / 0.25 at 30; the sound map's side 0.23 / 0.15 / 0.15 at once, 0.20 / 0.20 /
  0.40 at 10, 0.23 / 0.40 / 0.84 at 30: inverted, and one life back by the 30-minute exam; 60 and 120 running.
- *The person's head in the real rooms*: experiments/orient_gaze_starss.py (the eye's window read from the 360-degree
  frame at the neck's pose plus the eye's place; the ears formed at the neck's direction). One recording lived twice,
  as a check: the reflex at 0.94 of the true neck turn, the eye's model 0.95. Three seeds running on 40 recordings
  (`organic-gaze-starss-s0..2`).

**13:15-13:40 — the person's head: ears swapped to 60 minutes; and in the real rooms its reflex ran away (two faults in
how it was taught, mended).**
- *Ears swapped* (neck in steps; s0 / s1 / s2; the adults 0.23 / 0.24 / 0.21 in the dark, map's side 0.76 / 0.81 / 0.84):

  | exam | at once | 10 min | 30 min | 60 min |
  |---|---|---|---|---|
  | gaze on the talker, in the dark | 0.01 / 0.02 / 0.02 | 0.03 / 0.03 / 0.04 | 0.04 / 0.04 / 0.25 | 0.22 / 0.24 / 0.23 |
  | sound map's side, from the eye | 0.23 / 0.15 / 0.15 | 0.20 / 0.20 / 0.40 | 0.23 / 0.40 / 0.84 | 0.64 / 0.78 / 0.84 |

  As in the neck-only head: inverted, then back at the adults' level on all three lives by the 60-minute exam (one by
  30). The 120-minute exam is running. No time claimed.
- *The real rooms, first try: the learning ran away.* After the eyes' life one seed's reflex stood at 5.5 times the
  true neck turn and its eye's map at 0.01; another's reflex at -4.3 after the ears' life, its neck's gain at 26.
  Stopped (`organic-gaze-starss-s0..2`). Two faults, both in the teaching of the reflex:
  1. "No teaching at the orbit's stop" (11:25) made a gain grown too large uncorrectable: it sends the eye to the
     stop every time. Now the reflex's model is always taught, by its true error: the part of the predicted shift the
     eye carried out is known (`applied`), the last frame is read at the rest, and what slips is the prediction's
     error whether or not the eye reached the stop.
  2. With the following neck the eye runs ahead of the neck toward a sound; what the eye's own model leaves
     unexplained of its saccades slips the same way the neck is turning, and was counted as the reflex's error (three
     recordings lived twice: the reflex at 2.2 times the true turn after the ears' life). Now the reflex is taught only
     while the eye makes no movement of its own (its command copies quiet): same three recordings, 0.63 after the
     eyes' life and 0.67 after the ears', the eye's model 0.98.
- Running with both mends: the real rooms (`organic-gaze-starss2-s0..2`, 40 recordings) and the simulated room again
  (`organic-gaze-v3-s0..2`), to see that what worked still does and whether the reflex is more even between lives.

**14:06 — the person's head: steady in the simulated room, still running away in the real rooms on two seeds of
three.**
- *Simulated room with both mends of 13:20-13:30* (neck following; s0 / s1 / s2): gaze on the talker with both senses
  0.29 / 0.34 / 0.29, in the dark 0.29 / 0.34 / 0.23 (the born head 0.08-0.09; ears off 0.09-0.10); the eye's model
  0.84-0.96, its map 0.78-1.08; the reflex 0.49 / 0.62 / 0.44 of the true neck turn (low on all three, steady). What
  worked still does, and the life that was lost before (s2) is no longer lost.
- *Ears swapped, the 120-minute exam* (neck in steps, the runs begun before the mends): the sound map's side 0.87 /
  0.85 / 0.86 (it has stayed right since it came back), but the gaze on the talker in the dark 0.10 / 0.28 / 0.13 after
  0.22 / 0.24 / 0.23 at 60: on two lives the behaviour fell while the map is right, so the fall is on the body's side
  (reflex, neck, eye's map: these runs had the reflex's old teaching). To be repeated with the mended head.
- *Real rooms with the mends* (40 recordings): one seed works (s1: gaze on a speaker 0.26 after the eyes' life, 0.35
  with both senses; the reflex 0.59-0.67, the eye's model 0.89-0.94); two do not: on s2 the reflex is at 10 times the
  true turn after the eyes' life and the neck's gain at 40; on s0 the eye's model and map are near zero after the
  eyes' life (they come back during the ears' life, 0.97 and 0.70, with the gaze at 0.14). Stopped. So something the
  real recordings have and the simulated room has not still breaks the learning of the reflex and of the eye's model.
  One thing they have: little to see in places (the mean change between frames is 0.0004-0.002 against the simulated
  room's 0.01), and the slip detectors' answer is a ratio that, with nothing to compare, is noise at full size.
  A floor on that ratio is now an option (`floor`: detectors answer in proportion to contrast). Running, on the seed
  that ran away: the eyes' life read recording by recording, without the floor and with it
  (`organic-gaze-diag-plain`, `organic-gaze-diag-floor`; experiments/orient_gaze_starss_diag.py).

**14:34 — the runaway in the real rooms, found: the neck did not feel its stop.** The eyes' life of the seed that ran
away, read recording by recording (out/bench/orient_gaze_diag_plain.log): for 31 recordings all is steady (the reflex
0.45-0.6 of the true neck turn, the eye's model 0.85-0.9), though the reflex's weights shrink slowly all the while
(their size 6.5 → 3); at recordings 32-33 the neck is "moving" half the time with no new movement begun and its tilt at
its stop (-40 degrees): the eye rested low at its orbit's edge, the neck was still commanded downward where it could
go no further, so the following never ended; for minutes the reflex's model was taught that the neck's commands move
nothing (its weights fell to a tenth), and at recording 34 the reflex and the neck's gain ran away (-5.9, then 13; the
gain 17, then -61). The neck-only head had met the same stop on 2026-12-03 (`proprio`); the person's head's neck had
no such sense. Now: at its stop the neck feels it; what the eye asks that way is not asked of the neck and does not
keep it following, and a command cut short by the stop leaves a copy only of the part carried out.
- The same life with a floor on the slip detectors' ratio (`FLOOR=0.004`) did not run away in its 40 recordings, though
  it too touched the stop several times: by chance or not is not known; the floor stays an option, off.
- *The one real-room seed that held (s1), complete*: gaze on a speaker 0.35 with both senses, 0.33 in the dark,
  control 0.07 (the neck-only saccadic head on that seed: 0.32 / 0.30 / 0.10).
- Running with the neck's stop felt: the real rooms again (`organic-gaze-starss3-s0..2`) and the simulated room with
  the ears swapped at 10, 30, 60 and 120 minutes (`organic-gaze-v4-s0..2`; the following neck).

**15:21 — with the neck's stop felt, no life runs away (so far).**
- *Real rooms, the person's head* (40 recordings; s0 / s1 / s2; the dark and the control still running): after the
  eyes' life the reflex 0.49 / 0.48 / 0.40 of the true neck turn, the eye's model 0.84 / 0.88 / 0.89, its map 0.63 on
  all three, the neck's gain 2.1-2.4; after the ears' life 0.53 / 0.55 / 0.48, 1.01 / 0.98 / 1.00, 0.68-0.71. Gaze on a
  speaker: 0.17 / 0.13 / 0.19 with eyes, 0.21 / 0.10 / 0.29 with both senses. The parts are learned alike on the three
  lives; the use of the ears differs much between them (s1, which had 0.35 in the run that held before the mend, has
  0.10 here: another trajectory of the same seed).
- *Simulated room* (the standard tests of the runs that go on to swap the ears): gaze on the talker 0.30 / 0.35 / 0.35
  with both senses, 0.27 / 0.32 / 0.34 in the dark; the reflex 0.92 / 0.68 / 0.84 (it was 0.44-0.62 before the stop
  was felt: there too the neck had been teaching the reflex at its stop).

**16:07 — the person's head: its ears swapped, and the real rooms (s0 / s1 / s2).**
- *Ears swapped, the following neck, the mended head* (adults: gaze on the talker in the dark 0.27 / 0.32 / 0.34,
  control 0.06 / 0.09 / 0.14; the sound map's side from the eye 0.75 / 0.83 / 0.78):

  | exam | at once | 10 min | 30 min | 60 min | 120 min |
  |---|---|---|---|---|---|
  | gaze on the talker, in the dark | 0.02 / 0.03 / 0.03 | 0.02 / 0.01 / 0.02 | 0.19 / 0.01 / 0.03 | 0.34 / 0.26 / 0.09 | 0.28 / 0.31 / 0.34 |
  | sound map's side | 0.18 / 0.16 / 0.17 | 0.17 / 0.17 / 0.16 | 0.50 / 0.33 / 0.19 | 0.80 / 0.80 / 0.54 | 0.72 / 0.85 / 0.85 |

  Inverted at once (below the control), and back at the adults' level in behaviour and in the map on all three lives by
  the 120-minute exam (one by 60, one nearly). The reflex stays between 0.5 and 1.25 of the true turn through it.
  As always: three lives, one kind of room, exams at ages fixed before; no time is claimed.
- *The real rooms* (40 recordings lived, 8 unseen from three directions; a speaker within 15 degrees of the gaze):

  | | both senses | in the dark | control (dark, another recording's sound) |
  |---|---|---|---|
  | the person's head | 0.21 / 0.10 / 0.29 | 0.26 / 0.08 / 0.28 | 0.08 / 0.16 / 0.06 |
  | the neck-only saccadic head (10:11) | 0.29 / 0.32 / 0.21 | 0.28 / 0.30 / 0.21 | 0.13 / 0.10 / 0.06 |

  Two lives of three use their ears well (three to five times the control); one does not at all (s1: below its
  control), though its parts were learned as the others' (reflex, eye's model and map). Three more seeds are running
  (`organic-gaze-starss3-s3..5`) to count lives before looking for the cause in that one.
- *Bodies never met, the rules fixed beforehand* (the external review's priority 4; `BODIES=all` in
  experiments/orient_gaze.py; `organic-gaze-bodies-s0..2`): copies of the adult wake with the eye half as strong, half
  again as strong, the neck half as strong, half again as strong, the neck sluggish (its lag 0.85), the orbit narrower
  (20 by 15 degrees); examined at once and after 10, 30 and 60 minutes, by gaze on the talker and by what they know of
  the body. The six were chosen before any was run; whatever fails is kept.

**16:59 — the person's head in the real rooms, six lives: three use their ears, three do not.** (in the dark: a speaker
within 15 degrees of the gaze; control: another recording's sound; seeds 0 to 5)

| | s0 | s1 | s2 | s3 | s4 | s5 |
|---|---|---|---|---|---|---|
| in the dark | 0.26 | 0.08 | 0.28 | 0.09 | 0.25 | 0.13 |
| control | 0.08 | 0.16 | 0.06 | 0.08 | 0.06 | 0.13 |

In all six the parts are learned alike (the reflex 0.48-0.61 of the true neck turn, the eye's model 0.96-1.04, its map
0.67-0.76). So in real rooms this head's sound map either forms in a life or does not (the neck-only head's formed in
three lives of three), and the same seed has gone both ways in two runs (s1: 0.33 at 14:34, 0.08 here). To see which
(never formed, or formed and lost) the sound map is now read directly along the life with ears, every five
recordings, in three recordings never lived in (`sound_map` in experiments/orient_gaze_starss.py); running on a seed
that used its ears and two that did not (`organic-gaze-starss4-s1..3`), the adults kept locally.
(A slip: a clean-up line after a check that timed out removed seed 5's record from out/bench/orient_gaze_starss.jsonl;
restored from that run's own log, marked `restored_from_log`.)

**17:53 — the real rooms' sound map read along the life: it does not form, and is at times inverted; the map moved
to the head's coordinates.**
- *Three new lives* (seeds 1, 2, 3; the sound map read directly every five recordings of the life with ears, in three
  recordings never lived in; side = peak column on the speaker's side, r = its azimuth against the speaker's):
  s1: side 0.34, 0.12, 0.49, 0.26, 0.37, 0.37, 0.54, 0.57 (r -0.04, -0.62, ..., 0.13);
  s2: 0.29, 0.22, 0.22, 0.27, 0.68, 0.60, 0.61, 0.27 (r -0.65, -0.60, -0.47, -0.39, 0.33, 0.16, 0.06, -0.32);
  s3: 0.41, 0.53, 0.33, 0.58, 0.64, 0.53, 0.55, 0.33 (r about 0).
  None formed a map, and in the dark none used its ears (0.07 / 0.03 / 0.09; controls 0.04 / 0.17 / 0.08), s2 included,
  which had 0.28 in its earlier life. With the six lives of 16:59: three of nine. Early in two lives the map is
  inverted (r -0.6): the sight that teaches a sound is being written on the wrong side.
- *A cause, to be tested, not yet shown*: the ears are on the head and the map was written in the eye's columns with
  no account of where the eye was in its orbit (the eye-place cells of 09:15 had been dropped at 11:25); a talker 10
  degrees to the left seen with the eye 20 degrees to the left is written on the right. In the simulated room it
  formed all the same (0.75-0.85).
- *Changed* (organic/gaze_head.py `head_centred`, now the default): the sound's map is kept in the head's coordinates
  (30 columns across what the eye can ever see, +-56 degrees), written where the seen locus is from the head (the
  eye's column plus the eye's place) and read through the eye's place. The shift by the eye's place is GIVEN (a
  remapping, as the colliculus's auditory fields move with the eyes: Jay & Sparks 1984; Groh & Sparks 1992), not
  learned; what is learned is the map itself, as before. Running: the real rooms with the map read along the life
  (`organic-gaze-starss5-s0..2`) and the simulated room (`organic-gaze-v5-s0..2`).
- *Bodies never met, so far* (the eye half as strong; gaze on the talker / the eye's map in true degrees; adults 0.23 /
  0.31 / 0.34 and 0.87 / 0.77 / 0.71): at once 0.20 / 0.27 / 0.28 and 0.44 / 0.38 / 0.35; after 60 minutes 0.11 / 0.34 /
  0.31 and 0.47 / 0.71 / 1.05. Two lives relearn the eye and keep their gaze; one does not within the hour and its
  gaze falls. The other five bodies are still running.

**19:01 — the sound map in the head's coordinates did not mend the real rooms; and a likelier cause.**
- *Real rooms, the map read along the life* (s0 / s1 / s2; peak on the speaker's side, and r): s0 about 0.5 throughout
  (r -0.1 to -0.4); s1 0.71-0.81 (r 0.59-0.69) from the first reading to the last; s2 0.22-0.39 (r -0.5 to -0.7)
  from the first reading to the last. In the dark: 0.06 / 0.13 / 0.04 (controls 0.12 / 0.13 / 0.05): no life uses its
  ears, the one with a right map included.
- *Simulated room with it* (gaze on the talker, both senses / dark): 0.19 / 0.33 / 0.09 and 0.17 / 0.30 / 0.09
  (control 0.07-0.10), the maps' side 0.73 / 0.80 / 0.82: no better than before it (0.27-0.34 in the dark at 16:07),
  and one life with a right map does not use it. `head_centred` stays in the code; whether it stays the default is to
  be settled by more lives, not by these three.
- *What the readings show that was not known*: in a real-room life the map settles early, right or INVERTED, and
  stays there (s1 right, s2 inverted, for forty recordings each). An inverted map that holds is not noise: it is a
  second resting state. A likely reason, to be tested: this head's eye sees 60 degrees and its own map decides where
  it looks; if the map sends the eye to the wrong side, the speaker is out of view, something else seen there is tied
  to the sound, and the wrong map confirms itself. The neck-only head sees 120 degrees and had no such state in three
  lives. Brains do not start from nothing here: the side of the louder ear is wired in the brainstem and newborns
  turn to sounds (Muir & Field 1979); our direction cells are random and the map is born empty. An inborn, coarse
  left-right layout of the sound map (as the motor map is born with a third of its gain) is the candidate, with the
  swapped ears as its test (a wired side must still be overturned by experience). Not built yet.
- *Also unexplained*: a life whose map is right and whose gaze does not go to the talker (real s1, simulated s2).

**19:00-19:15 — Isaac Sim on this machine (Kris: use Isaac Sim, a colleague works in it; try here and accept the
licence).** Installed in its own environment outside the repository (~/isaac-sim/venv, Python 3.12 through uv, 23 GB;
`isaacsim[all,extscache]==6.2.0.0`; nothing of the system touched). experiments/isaac_check.py: start without a
screen, a smallest room, one 264 by 144 camera turned as a neck would.
- It starts: 23 s to "started", with 5.5 GB of memory taken at that moment and under 1 GB on the GPU (the RTX 3070
  is recognised; the GPU is not what stops it).
- It does not get to a picture: with a cap of 5.5 GB the unit was killed for memory right after starting; with a cap
  of 7 GB it was killed again (peak 7.07 GB) before the room was up, and while it ran the machine had 0.5-1 GB left.
  The machine has 15 GB, of which 7.7 are free with the language services stopped; Isaac Sim's stated minimum is 32.
- One library the asset converter wants is missing from this system (libxml2.so.2; Arch ships a newer one): a
  system package, Kris's say; it does not stop the start.
- So: not usable here beside the brains as it stands. Ways on: more memory in the machine (32 GB meets the minimum);
  Isaac Sim on the colleague's machine with the head here; a cut-down application profile (the installed profiles are
  all the full one; uncertain gain). Whatever is chosen, the head keeps one interface to its room (set_head, step,
  sample, ears, people) so that MuJoCo, Isaac Sim and the real neck are interchangeable. Waiting on Kris.

**19:05 — Isaac Sim runs here when given nearly the whole machine.** (Kris: "dale toda la GPU no más"; the GPU was
never the limit, the memory was.) With the held-out-bodies runs and the picture collectors stopped by name and a cap
of 8 GB, experiments/isaac_check.py ran to its end (out/bench/isaac_check.json):

| | |
|---|---|
| start to "started" | 148 s (23 s the first time; here the machine was short of memory while it loaded) |
| memory taken | 8.2 GB after starting, 8.5 GB with the room and the camera |
| GPU memory | 1.1 GB after starting, 1.9 GB with the room (of 8) |
| a step with a picture (264 by 144) | 15 ms |
| pictures | 100 of 100; they change as the camera turns (mean change between frames 0.022; MuJoCo's room: about 0.01) |

- Found while making room: 3,578 leftover temporary directories from 30 November and 1 December, each a copy of one
  speech library (libespeak-ng.so, from the days of the partners' voices), were holding 2.3 GB of memory in /tmp
  (which is memory on this machine). Removed (each checked to hold only that file and to be more than a day old).
  The machine now has about 10 GB free with the language services stopped, so Isaac Sim leaves about 1.5 GB.
- What this means: one Isaac Sim at a time fits beside the brains (a person's-head run takes 0.3 GB), three in
  parallel do not; several rooms would have to live in one Isaac Sim. The "keep 2 GB free" rule cannot be kept while
  it runs; it runs capped and with the highest kill priority so that it dies first.
- Next: the room behind the same interface as the MuJoCo one (set_head, step, sample, ears, people_from_head), the
  ears still by pyroomacoustics from where people stand; the head's code runs inside Isaac Sim's Python.
- The picture collectors were started again and the held-out-bodies runs relaunched from the beginning (their
  partial logs kept as out/bench/orient_gaze_bodies_part_s*.log: 12-13 of 24 exams each), now with the sound map in
  the eye's columns as at 16:07 (`HEAD_CENTRED=0`), since the head-centred map has shown no gain.

**19:15 — Isaac Sim: what it costs the machine, with and without the renderer's effects** (Kris: effects are not
needed; and long simulations are said to wear the GPU out. 4,000 steps each at the fastest the machine gives, with
memory to spare this time; out/bench/isaac_check.jsonl):

| | as installed | effects off (`LEAN=1`: reflections, translucency, ambient occlusion, indirect light, sampled lights, shadows) |
|---|---|---|
| start | 14 s | 9 s |
| memory | 6.4-6.8 GB | 6.4-6.6 GB |
| a step with a 264 by 144 picture | 13.5 ms | 13.6 ms |
| GPU: temperature at most / power / use | 66 C / 131 W / 89% | 65 C / 131 W / 95% |
| the picture (mean light, contrast, change between frames) | 0.685, 0.084, 0.0217 | the same |

- With memory to spare Isaac Sim takes 6.4-6.8 GB (the 8.5 GB of 19:25 was read while the machine was short), and
  starts in 9-14 s.
- Turning the effects off changes nothing that can be measured in a picture this small of a room this plain: the
  cost is the application, not the effects. (Whether the settings took at all is not shown by this: the picture's
  numbers are identical. To be checked on a room with glass or shiny things if one is ever made.)
- The GPU: at full speed for a minute, 65-66 C and 131 W of its 220 W limit; the card slows itself at 95 C and shuts
  down at 98 C. In an experiment the renderer draws only when the head steps, and the head is the slower part, so
  the load is lower than this. Still to do: read the temperature through the first run of hours, and a guard in the
  room's code that pauses above 85 C.
- libxml2-legacy 2.13.9 (Arch's own repository) installed at Kris's word, for Isaac Sim's asset converter.

**19:20-19:40 — the room in Isaac Sim, and the first life there** (Kris: "armemos y probamos ahora con el experimento
en isaac sim").
- *Built* (organic/isaac_room.py `IsaacRoom`): the room of organic/sim_room.py drawn by Isaac Sim. Everything of the
  world is SimRoom's own code (the renderer was split from the world there: `_build`, `_place`, `_layout`; the MuJoCo
  room checked unchanged, frames and ears identical over 30 steps): the same furniture, people, walks, voices and
  ears from the same seed; only the picture is Isaac Sim's (textured walls and floor as MuJoCo's, lamps fixed to the
  room, a camera with the same 80-degree vertical field). One scene is kept and rearranged for each room; a room
  made for its sound only never touches it. The GPU's temperature is read every 400 pictures, with a wait above 85 C.
- *Checked* (experiments/isaac_room_check.py): a person stood 2 m away at +30, -30 and 0 degrees is read by `sample`
  at +31, -30 (-32 in one run) and 0 (-1): left is left and the field is the MuJoCo eye's. 15.8 ms a render.
- *What Isaac Sim's picture is like, and it matters*: (1) it is two renders LATE: after the camera turns 20 degrees,
  the first two pictures are still the old view; (2) the first new picture is noisy (0.010 mean difference from the
  settled view, where a 3-degree turn changes the picture by 0.015-0.020 and the people's own movement by about
  0.002), and the noise falls as more renders of the same view are averaged in (0.008, 0.006, 0.0056, 0.005 ... 0.0027
  at the twelfth: as one over the root of their number): its renderer traces a few rays a point and gathers them over
  frames. With nothing moving, consecutive pictures differ by 0.0006. (3) The settings meant to turn effects and
  frame-blending off, given at launch, changed none of these numbers, nor did naming another renderer: either they do
  not apply to this renderer or are not being taken; to be asked of someone who works in it. MuJoCo's picture is
  exact and of its own moment.
- So for now a picture is read after 5 renders (2 for the lateness, 3 gathered): about 90 ms a step, six times the
  MuJoCo room's.
- *Running*: the person's head's life in the Isaac Sim room, one seed, a shorter protocol for the first night (20
  minutes with eyes, 20 with eyes and ears; tests of 1 minute in four rooms from two directions; the following neck,
  the sound map in the eye's columns): unit `isaac-gaze-s0`, log out/bench/orient_gaze_isaac_s0.log. GPU while it
  runs: 65 C, 130 W.

**20:10 — Isaac Sim's picture made clean and of its own moment: its "RTX - Minimal" renderer.** (Kris: "no creo que mi
amigo sepa más que tú": looked up, not asked. Isaac Sim 6.2 has three renderers: Real-Time 2.0 (the default, which
gathers rays over frames), Interactive path tracing, and RTX - Minimal, which "disables indirect light transport"; its
modes are set by `/rtx/minimal/mode`.)
- With `renderer="MinimalRendering"`, `/rtx/minimal/mode=2` (textured diffuse) and one even ambient light
  (`/rtx/sceneDb/ambientLightIntensity=1.5`): with nothing moving, consecutive pictures are identical (0.0000); after a
  person is moved or the head turned, the first picture is the old one and the second is exactly the settled one. So
  a picture is read after 2 renders: 26 ms a step (it was 90). Mean light 0.33 and contrast 0.13 (the MuJoCo room's
  0.33), the people's own movement changes it by 0.0008, a 3-degree turn by 0.028; a person at +30 / -30 / 0 degrees
  is read at +31 / -28 / 0. Now the room's default (organic/isaac_room.py).
- Mode 2 without the ambient light, and mode 1, gave a black picture; the switches tried at 19:33 blacken it too
  (off now).
- The first life begun at 19:37 with the noisy renderer was stopped by name after its first test (a born head: gaze
  on the talker 0.10) and begun again with this one, the standard protocol (30 minutes with eyes, 30 with eyes and
  ears, tests of 2 minutes), seeds 0, 1, 2 one after another in one unit (`isaac-gaze`; only one Isaac Sim fits in
  the memory): logs out/bench/orient_gaze_isaac_s*.log, about two hours a seed.

**21:47 — the first life in the Isaac Sim room, and the bodies never met.**
- *Isaac Sim room, seed 0, complete* (83 minutes for the life and its tests; 187,200 pictures; the GPU at 61 C at its
  hottest): the body is learned from Isaac Sim's picture (the eye's model 0.91 of its true turns, its map 0.62, the
  reflex 0.48-0.50, the neck's gain 2.4), a little less than in the MuJoCo room at that age (0.80-0.93, 0.8-1.0,
  0.68-0.92). But this life's sound map came out INVERTED (peak on the talker's side 0.38, r -0.36), and its gaze
  avoids the talker: 0.04 with both senses and 0.03 in the dark, against 0.08 for the control and 0.11 with the ears
  off (the MuJoCo room's seed 0: 0.27 in the dark). The experiment runs end to end in Isaac Sim; what it shows first
  is the inverted state again (real rooms 17:53 and 19:01), now where the talker's place is known. Seeds 1 and 2 are
  running in turn.
- *Why a map inverts: read, not guessed* (experiments/orient_gaze_teacher.py, running in the MuJoCo room on three
  seeds, with the map in the eye's columns and in the head's): at every teaching moment, the talker's direction from
  the head, the eye's place in its orbit and the seen locus, in ten-minute parts of the life with ears. One thing
  already clear on paper: with the map in the eye's columns, a talker 10 degrees to the head's left seen by an eye 20
  degrees to the left is written 10 degrees to the RIGHT; an eye that runs ahead of the neck toward what it hears
  writes the opposite side. A small fault found on the way in the head-centred map (the locus was written by where
  the eye was AFTER it acted; a saccade just begun shifted it): mended (`yaw_seen`).
- *Bodies never met* (the rules fixed beforehand; MuJoCo room, the sound map in the eye's columns; adults' gaze on
  the talker with both senses 0.29 / 0.33 / 0.28; s0 / s1 / s2 at once → after 10 → 30 → 60 minutes):

  | body | gaze on the talker | what was read of the body | verdict |
  |---|---|---|---|
  | eye half as strong | 0.21 / 0.32 / 0.23 → 0.23 / 0.33 / 0.27 → 0.32 / 0.34 / 0.35 → 0.26 / 0.35 / 0.34 | the eye's map 0.44-0.50 at once, 0.73 / 0.89 / 1.08 at 60 | relearned, 3 of 3 |
  | eye half again as strong | 0.29 / 0.36 / 0.30 → 0.22 / 0.15 / 0.24 → 0.26 / 0.37 / 0.29 → 0.25 / 0.23 / 0.13 | the eye's map 1.33-1.51 → 1.13 / 0.92 / 0.78; the reflex lost its sign in s1 at 10 min and in s2 at 60 | the eye relearned; one life lost its reflex |
  | neck half as strong | 0.22 / 0.27 / 0.31 → 0.08 / 0.23 / 0.30 → 0.10 / 0.13 / 0.09 → 0.09 / 0.25 / 0.07 | the reflex stays at 2-2.7 times the true turn in s0, the eye's map falls to -0.14 / - / 0.26 | FAILS in 2 of 3: the reflex does not unlearn its old strength, and what it does to the view takes the eye's map with it |
  | neck half again as strong | 0.29 / 0.36 / 0.29 → 0.30 / 0.35 / 0.33 → 0.31 / 0.35 / 0.21 → 0.29 / 0.30 / 0.11 | - | holds in 2 of 3; one life worsens after 30 min |
  | neck sluggish | 0.26 / 0.33 / 0.30 → 0.20 / 0.28 / 0.27 → 0.29 / 0.34 / 0.28 → 0.28 / 0.35 / 0.33 | - | holds, 3 of 3 |
  | orbit narrower | 0.25 / 0.31 / 0.29 → 0.23 / 0.30 / 0.31 → 0.23 / 0.17 / 0.36 → 0.23 / 0.28 / 0.29 | - | holds, 3 of 3 (one dip) |

  So with the rules fixed: three bodies are absorbed on every life, one on two lives of three, and two are not
  (a weaker neck, a stronger eye): in both the reflex is what breaks (it does not come down from a gain that has
  become too large, or loses its sign), and a wrong reflex ruins what the eye sees while the neck moves. The reflex
  learns from nothing, but does not yet relearn. That is the next thing to mend in this head, and it is a failure
  worth keeping in the record as found.

**22:35 — what teaches the person's head's sound map: a weak teacher, and a reason for the inversions.**
(MuJoCo room, three seeds, the life with ears in ten-minute parts; at each teaching moment the talker's direction from
the head, the eye's place in its orbit, the seen locus; out/bench/orient_gaze_teacher.jsonl)
- The talker is inside the eye's 60-degree field at only 0.28-0.66 of the teaching moments (about half).
- The locus as an eye-centred map takes it: its correlation with the talker's direction -0.08 to 0.23 (most parts
  about 0.1), on the talker's side 0.54-0.71. As a head-centred map takes it (the locus plus the eye's place): -0.19 to
  0.32 (most 0.1-0.3), on the talker's side 0.56-0.74: better in 16 parts of 18, and still weak.
- The eye's place in its orbit goes with the talker's side (r 0.2-0.4 in most parts, the eye about 7 degrees from the
  middle on average): the eye leans toward what it hears.
- Yet the maps read at the end of each part are right in these lives (0.55-0.85 on the talker's side): a weak teacher,
  right on balance, is enough here over an hour. That is also why the outcome can go either way elsewhere: when the
  balance tips, nothing strong pulls it back.
- A reason the balance tips, fitting what was seen: an eye-centred map is written at (talker's direction minus the
  eye's place); if the eye leans further than the talker is off the head's front, that is the opposite side. The eye
  leans further when the reflex is weak (the neck turns to the talker and the eye is not turned back enough). The
  lives with inverted maps had weak reflexes: the Isaac Sim room's seed 0 (reflex 0.26 after the eyes' life, 0.48
  after the ears'; map inverted) against its seed 1 (0.86; gaze on the talker 0.34 with both senses, as the MuJoCo
  room's best); the real rooms (0.48-0.61; three lives of nine right); the MuJoCo room (0.68-0.92; right). Not shown
  yet, only fitting.
- So: the head-centred map is the better-founded one (the ears are on the head; its writing does not depend on how
  far the eye leans) and the better teacher by this reading, and it is tried again now that its small fault is
  mended (22:00): six seeds in the MuJoCo room (`organic-gaze-v6-s0..5`) and three in the Isaac Sim room after the
  eye-centred ones end (`isaac-gaze-hc`). And the reflex is the root of this and of the two bodies that failed: its
  learning is the next thing to work on.

**2026-12-05 00:10 — the head-centred sound map in six lives; the Isaac Sim room's seeds 1 and 2; and why the reflex
never settles, read step by step.**

*Head-centred map, MuJoCo room, six seeds (`organic-gaze-v6-s0..5`, 30 + 30 min; the small fault of 22:00 mended).*
Gaze on the talker in the dark / control with the ears in another room: 0.34 / 0.08, 0.09 / 0.08, 0.14 / 0.10,
0.29 / 0.10, 0.22 / 0.08, 0.22 / 0.08. Four lives clear, one marginal, one lost; the eye-centred map gave
0.27-0.36 in five lives of six (12:35) and 0.27/0.32/0.34 with all mends (16:07). So no gain from the head-centred
map here either; sound maps on the talker's side 0.65-0.80 in five lives. The lost life (seed 1) is the thing to
read: after the eyes' life its body was learned (eye's model 0.95, neck's gain 2.5); after the life with ears the
neck's gain was -0.97, the eye's model -0.15, and with ears off it made no movement at all.

*Isaac Sim room, eye-centred map (`isaac-gaze`).* Seed 1: gaze on the talker 0.34 with both senses, 0.09 with ears
off, 0.35 in the dark, control 0.08; sound map on the talker's side 0.78; reflex 0.86. Seed 2: 0.30 with both, 0.10
with ears off (dark and control still running). Seed 0 was the inverted one (0.03 dark). GPU 57-63 C through all of
it, never made to wait. Two lives of three in Isaac Sim's room at the MuJoCo room's level.

*The reflex, read step by step* (experiments/orient_gaze_reflex.py: the same life, nothing changed, every step kept:
out/bench/orient_gaze_reflex_s1_m0.npz; the lost life did not come apart when lived again, the run is not exactly
repeatable through the life with ears, but twice the reflex passed through zero).
- The reflex's model never settles: the shift it predicts for a steady command wanders between 0.4 and 1.0 of the
  true turn from minute to minute (0.62 +- 0.16 in the eyes' life, 0.64 +- 0.22 with ears, once 0.12 and once -0.18).
- The neck's gain is its mirror: gain times reflex stays about 1.0-1.1 throughout (the neck's gain is taught by how
  far the reflex turned the eye back, which is right for recentring the eye whatever the reflex is). So a reflex that
  passes through zero sends the neck's gain to large or negative values: that is how a life comes apart, and why the
  neck's gain read 2-3.5 in so many lives.
- Who teaches the reflex: of 7,279 steps with the neck turning in the eyes' life only 497 taught it (438 of 19,334
  with ears): the rule of 13:30 ("only while the eye's command traces are quiet") shuts the teaching for 1.7 s after
  every saccade, and the neck follows the eye, so it turns just then. 5,087 teaching steps (nine in ten) came with the
  neck slower than 5 degrees a second, on the tails of the command's traces: the true turn 0.01 degrees a step, the
  reported "slip" 0.12 (while turning 0.2). Their sum pulled the model down (-1.3 in a life, against +1.9 from the
  turning steps; twice as much total change as the turning steps made).
- Two faults of mine, then. (a) The motion detectors answered on a still picture (the two readings differ by the
  picture's own unevenness; a true motion detector answers only to change in time), and the model's fading was a fixed
  share each taught step (5,000 tail steps at 2e-4: most of a model in a life). (b) The gate on the eye's traces
  instead of on the eye's movement.
- Mends written as options (organic/orient.py `still_is_still`: the slip reported is bounded by the change between
  the two pictures, equal for a plain shift, and fading goes with use; organic/gaze_head.py `teach_reflex = "eye at
  rest"`: taught whenever the eye itself is felt still). First reading, one seed: detectors alone leave the reflex's
  prediction within 10-15% of the turn through the last 20 minutes (before: 22-95%), the neck's gain 1.19 +- 0.12
  (before 1.59 +- 0.43); the head at its tilt's stop 0.10-0.13 of the time (before 0.23-0.38: the head was living
  tilted to its stop, where it cannot see the people; a symptom of the same fault in the tilt's reflex). Teaching
  through the turning as well raises the mean and keeps a wander (0.8 +- 0.2-0.3).
- Why the turning steps are noisy teachers, read too: the slip left is under half a pixel (the camera's grain is 0.67
  degrees at its middle; the reflex errs by about 0.3 degrees a step) and the detectors report a tenth of it (their
  agreement with the true error r = -0.24 with the neck level, 0 at the tilt's stop, where a turn of the neck rolls
  the picture and a plain shift cannot describe it). The neck's speed limit is never reached (not the cause). A noisy
  teacher wants a slow learner (the reflex's adaptation in animals takes tens of minutes to days): the reflex's rate
  at 0.03, 0.01, 0.003 with both mends, and each mend alone, three seeds: `organic-gaze-reflexB-s0..2`.

**00:40 — Isaac Sim room, seed 2 complete.** Gaze on the talker 0.30 with both senses, 0.10 with ears off, 0.23 in
the dark, control 0.14 (a high control: the smallest margin of the lives that work); sound map on the talker's side
0.86 (r 0.71, the best read so far). GPU at most 61 C. The three eye-centred lives in Isaac Sim's room, dark /
control: 0.03 / 0.08 (map inverted), 0.35 / 0.08, 0.23 / 0.14. Running there now: the head-centred map, seeds 0-2
(`isaac-gaze-hc`).

**01:35 — the reflex mended: three faults in what taught it, each read before it was changed; now the head's default.**
(All in the MuJoCo room, the same 30 + 30 minute life, every step kept; readings by
experiments/orient_gaze_reflex_read.py over the last 20 minutes of each life, the reflex's prediction against the turn
the picture's middle makes, i.e. the neck's turn times its tilt's cosine; three seeds unless said.)

*What the first mends of 00:10 gave, three seeds.* Detectors bounded by the change alone: steady (the neck's gain
+-0.03-0.11) and off level either way (the reflex 1.2 times the turn in the eyes' life, 0.85-0.99 with ears): it is
still taught by the tails. Taught through the turning as well: the level depends on the rate. At 0.03 it wanders
(+-0.2-0.3); at 0.003 it settles at half the turn in all three lives (0.51-0.54, +-0.05). The cause of the half, read:
the model's fading (2e-4 a step) against a teacher that reports a tenth of the true slip; without fading it climbs
slowly (0.65-0.85 after 30 min). So the teacher itself had to be looked at.

*Fault 1: the motion detectors were not motion detectors.* Measured in a still room (two pictures a known small turn
apart, nothing else moving; three views, three tilts): with no turn at all they reported a slip of -0.66 to +0.35
sideways and -0.2 to -0.8 up and down, as much as a true turn of 0.6 degrees gives; a turn sideways was also reported
as a slip up or down of -0.4 to -0.8. They compared each point now with the earlier picture on either side of it
(three points), so the picture's own unevenness passed for slip. Rebuilt as Hassenstein and Reichardt's correlator
is: each pair of points read by two mirrored halves (this point now against that one before; that one now against
this one before). On a still picture: exactly 0. A sideways turn of 0.1 / 0.3 / 0.6 / 1 degree: about -0.1 / -0.3 /
-0.65 / -1.0 at every view (weaker at a 40-degree tilt, where the turn rolls the picture), with -0.2 to +0.15 leaking
to the other axis. (organic/orient.py `mirror`.) The eye's own model, taught by the same detectors, is at 0.91-0.98
of its true turns from the tenth minute on, every seed (before: 0.7-0.9 and wandering, once negative).

*Fault 2: the reflex was taught on the tails, and shut out while the neck turned* (00:10): `teach_reflex = "eye at
rest"`.

*Fault 3: a phantom slip after every saccade.* With mirrored detectors and teaching through the turning, the reflex
still sat at 0.74 of the turn (three seeds), its shape right (r 0.98 with the turn). Read: on steps with the eye's
command traces quiet the reported slip agrees with the reflex's true error at r = -0.77; on steps with the eye at rest
but its traces still alive, r = -0.2 to -0.27. On those steps the eye's own model still predicts a little shift (the
tail of a saccade's command), the last picture was read that much aside, and that reads as slip along the way the
neck is turning (the neck follows the eye). An eye felt at rest has moved nothing: no shift of its own is counted
then (`rest_is_rest`).

*With all three, three seeds.* Life with ears, last 20 minutes: the reflex 0.99 / 0.94 / 0.95 of the turn (as it was:
0.72 / 0.72 / 0.73), left over 0.15 / 0.19 / 0.19 of the turn (0.40 / 0.43 / 0.38, worst parts 0.62 / 0.97 / 0.46);
the neck's gain 1.06 +- 0.09, 1.14 +- 0.13, 1.14 +- 0.15 (1.73 +- 0.49, 1.59 +- 0.49, 1.75 +- 0.56; ranges 0.18 to
4.1); the neck at its tilt's stop 0.02 / 0.01 / 0.05 of the time (0.27 / 0.43 / 0.27: the old head lived a third of
its time tilted to the stop, where the people are out of the eye's field). In the eyes' life the model still wanders
(left 0.31-0.35; its steady answer twice touched zero): the still steps (neck under 5 degrees a second, 10,000 a life)
pull it one way and the turning steps the other, about equally (-1.4 to -3 against +1.9 to +3.5 on the steady answer).
At a third of the rate (0.01): with ears 0.90 / 0.95 / 0.89, left 0.16 / 0.12 / 0.16, the neck's gain +-0.08-0.18; in
the eyes' life left 0.24-0.29, and the steady answer never under 0.24 (at 0.03: -0.15). Taken as the default for not
passing near zero (the way a life came apart), chosen on these three lives; in animals this reflex's gain adapts
over tens of minutes to days (Miles & Fuller 1974).

*Not mended:* with the neck tilted, a turn about the upright rolls the picture; the eye has no roll and the reflex's
model no knowledge of the tilt, so at a 40-degree tilt the detectors' agreement with the true error falls to about
zero. A person's reflex has the third axis.

*What this means for the earlier record.* Every head here, the neck-only one too, was taught by the three-point
detectors. Their results stand as measured, with that teacher; whether they hold with the mended one is to be run
(the neck-only head's standard lives, senses test, swapped ears, passive pair). The person's head: all standard
lives, the bodies and the swap are to be run again.

*Running:* the standard lives with the mended head, MuJoCo room, six seeds, eye-centred then head-centred sound map
(`organic-gaze-v7-s0..5` -> out/bench/orient_gaze_v7e_s*.log, orient_gaze_v7h_s*.log); Isaac Sim room, eye-centred
seeds 0-2 then head-centred 0-1 (`isaac-gaze-m`, starts when the old head's head-centred seed 0 ends; that batch is
then stopped: with ears 0.08, dark 0.11 so far, the old reflex). `REFLEX=old` in experiments/orient_gaze.py gives the
head as it was.

**02:50 — the mended head's standard lives (MuJoCo room, six seeds, both sound maps); one life in six trapped at
birth, read, and the reflex now born weak instead of absent.**

*Standard lives, mended reflex (`organic-gaze-v7-s0..5`, 30 + 30 min).* Gaze on the talker in the dark / control
with the ears in another room:

| seed | eye-centred map | head-centred map |
|---|---|---|
| 0 | 0.30 / 0.07 | 0.33 / 0.08 |
| 1 | 0.32 / 0.08 | 0.30 / 0.07 |
| 2 | 0.32 / 0.13 | 0.31 / 0.13 |
| 3 | 0.36 / 0.08 | 0.28 / 0.08 |
| 4 | 0.34 / 0.09 | 0.35 / 0.10 |
| 5 | 0.08 / 0.08 (trapped at birth) | 0.08 / 0.08 (the same) |

With both senses 0.30-0.37 (eye-centred) and 0.23-0.37 (head-centred); ears off 0.07-0.15. Sound maps on the talker's
side 0.78-0.84 and 0.78-0.86. The head as it was: eye-centred 0.34/0.36/0.16/0.33/0.31/0.31 (12:35), head-centred
0.34/0.09/0.14/0.29/0.22/0.22 (00:10). So with the mended reflex the five lives that live agree (0.28-0.36 in the
dark, either map), and the head-centred map, which gained nothing before, now does as well as the eye-centred one:
what held it back was the reflex (its writing depends on where the eye is in the orbit, and the eye was being left
there). Not yet shown: that the head-centred map is the better one anywhere (real rooms, Isaac Sim's room: to run).
Note the reflex read in these lives' own tests is 0.6-0.8 (0.6-1.0 with ears): lower than in the step-by-step
readings, the neck's gain 1.4-1.6; the eyes' life is where it stays low.

*Seed 5, read* (the same life with every step kept; it comes apart only when the examination at birth comes first, as
in the standard life: a life's course depends on the order of the random draws, the head itself is not touched). In
its first minute: the eye rests at the corner of its orbit (26 degrees aside, 20 up), the neck at its tilt's stop (40
up) follows it, turning at its full 60 degrees a second; the reflex, born at zero, turns the eye back by nothing, so
the eye stays at the corner, so the neck goes on; with the head spinning under the ceiling the picture turns about a
point, the detectors read no steady slip (-0.4 to +0.3, mean about 0), and the reflex is never taught. Sight does not
move the eye while the neck is busy. Thirty minutes of that; then one movement "ended" with thousands of degrees
asked and two measured, and the neck's gain went to -715.
*What is wrong in the design, not in that life:* the following ends only by the reflex bringing the eye back, and
the reflex is born absent. In animals it is present at birth, before any sight, with a low gain, and sight calibrates
it. `born_reflex` (organic/gaze_head.py): the reflex's model born answering a steady command with a third of the true
turn, as the eye's map and the neck's gain are born at a third (given: the reflex's path and its weak inborn strength;
learned: its strength and its course in time). Seed 5 lived again with it: no trap (seven neck movements in its
first minute, the reflex at 0.6 of the turn by the minute's end, 0.6-0.8 after; the neck's gain 1.3-1.6). Now the
default; `old_reflex()` takes it away.
*Still open in the design:* a following has no end of its own (no plan of how far to turn); a head whose reflex fell
to zero later in life could be trapped the same way. A planned extent for each neck movement, or the neck's own sense
of how far it has turned, would close it. Not built.

*Running:* the standard lives again, born with the weak reflex: `organic-gaze-v8-s0..5` (MuJoCo, eye-centred then
head-centred: out/bench/orient_gaze_v8e_s*.log, orient_gaze_v8h_s*.log). Isaac Sim (`isaac-gaze-m`): seed 0 was
started before this change (born without the reflex; a life there now takes about 115 minutes, the mirrored detectors
read more points); its seeds 1 and 2 and the head-centred ones start with it.

### 2026-12-05 03:50 — born with the weak reflex: seed 5 lives, seeds 0 and 2 come apart instead; Isaac Sim's first mended life

*Standard lives born with the weak reflex (`organic-gaze-v8-s0..5`, MuJoCo, 30 + 30 min).* Gaze on the talker in the
dark / control:

| seed | eye-centred map | head-centred map | after the eyes' life: reflex, neck's gain, eye's model, eye's map |
|---|---|---|---|
| 0 | 0.08 / 0.08 (lost) | 0.08 / 0.08 (lost) | -0.66, 0.73, 0.12, 0.33 (no saccade, no neck movement in the tests) |
| 1 | 0.31 / 0.07 | 0.33 / 0.10 | 0.70, 1.57, 0.97, 0.73 |
| 2 | 0.08 / 0.08 (lost) | 0.26 / 0.11 (damaged) | 3.8, -151, 0.64, 0.37 (eye-centred run); 1.5, 108, 0.99, 0.43 (head-centred run) |
| 3 | 0.31 / 0.09 | 0.26 / 0.09 | 0.71, 1.48, 0.94, 0.70 |
| 4 | 0.33 / 0.10 | 0.37 / 0.10 | 0.90, 1.21, 0.96, 0.72 |
| 5 | 0.29 / 0.09 | 0.30 / 0.06 | 0.72, 1.45, 0.94, 0.71 |

So the inborn reflex did not remove the trap: it moved it. Seed 5, lost before, lives (0.29-0.30 in the dark); seeds
0 and 2, which lived before (0.30-0.33), are lost in the eyes' life, before any sound is heard (the two runs of a
seed are the same life until the ears open, and seed 0's two runs agree to the digit; seed 2's differ, which says
that life sits where a small difference decides). Lives lost: one of six born without the reflex, two of six (and a
third damaged) born with it. What 02:50 called a fault of one life's birth is a fault of the design: the eyes' life
has a state the head falls into and does not leave. Read step by step next (`organic-gaze-trap-s0`, `-s2`: the same
lives with every step kept; out/bench/orient_gaze_trap_s*.log).

*Isaac Sim's room, mended head, eye-centred map, seed 0* (`isaac-gaze-m`; born without the reflex: started before
02:49; 114 min): gaze on the talker 0.27 with both senses, 0.10 with the ears off, **0.29 in the dark, control 0.06**;
the sound's map on the talker's side 0.72 (r 0.54 from the eye, 0.61 from the head). The head as it was, same seed,
same room (22:00): 0.03 in the dark against 0.08, its map inverted. After the eyes' life the reflex 0.44 of the turn
(was 0.26), the eye's model 0.87 (0.62), its map 0.73 (0.65); adult: reflex 0.72, neck's gain 1.49. GPU hottest
62 C, the guard never paused. One life: seeds 1, 2 and the head-centred ones follow (these are born with the reflex).

### 2026-12-05 04:03 — the trap read: a plain ceiling unteaches the reflex in 20 seconds, and a following had no end of its own

*The two lost lives, every step kept* (`organic-gaze-trap-s0`, `-s2`: seeds 0 and 2 as in v8, the eyes' life;
out/bench/orient_gaze_reflex_s{0,2}_m7_born.npz). Both go the same way, in their second and third minute:

| | seed 0 | seed 2 |
|---|---|---|
| the neck reaches its tilt's stop (40 degrees up) at | 50 s | 100 s |
| the reflex's strength there, 10 s by 10 s | 0.41, 0.21, 0.01, -0.11, -0.20 | 0.61, 0.35, 0.18, -0.03, 0.00 |
| slip read along the turn meanwhile (positive: "the reflex is too strong") | +0.06 to +0.07 | +0.10 to +0.16 |
| from then to the life's end | eye at its orbit's corner (26 aside, 20 up), neck turning at 29 deg/s, reflex -0.2 to -0.8 | eye at the corner, neck at its full 60 deg/s, reflex 0.0 (its weights fading to nothing) |

So the reflex is not too weak at birth here (0.4-0.6): it is taken away once the head looks up. Why, measured in the
room with the head still and turned by hand (scratch script; twelve directions, turns of 0.5 and 1.5 degrees a step):
the reflex's strength at which the motion detectors read no slip, beside the true mean shift of the eye's window
(geometry: the neck's yaw is about the vertical, so a head tilted up sees the picture turn about the point overhead,
less and less shift the higher the eye looks):

| neck's tilt | eye in the middle | eye 17 up | eye at its orbit's corner (26 aside, 20 up) | eye 15 aside |
|---|---|---|---|---|
| 0 | 1.00 (true 1.00) | 0.99 (1.00) | 0.94-1.01 (1.00) | 1.00 (1.00) |
| 20 up | 0.92 (0.94) | 0.92 (0.83) | 0.63-0.75 (0.83) | 0.85-0.88 (0.94) |
| 40 up, the stop | 0.60-0.63 (0.77) | 0.31-0.38 (0.57) | **0.00** (0.55) | 0.50 (0.77) |

Two things in that table. (1) *One strength cannot be right for every pose*: with the neck level the reflex must turn
the eye back by the whole turn, at the stop by 0.77 of it and by 0.57 with the eye up as well (the picture also
rolls, which an eye that turns two ways cannot undo at all). (2) *At the stop the teacher reads less than even that,
and at the corner nothing*: the room's ceiling is a plain surface (organic/sim_room.py: one colour, no marks; Isaac
Sim's room the same), the eye's window there holds blank ceiling and, in its low corners, the tops of the walls, where
a turn of the head moves the picture up and down, not across. What can be seen does not shift sideways, so the
detectors say "no shift", which the rule takes as "the reflex is too strong", every step, and at its rate (0.01) the
reflex is gone in 20 seconds. Real ceilings are plain too: this is not a quirk of the simulation.
Then the second fault takes over, the one named at 02:50: a following ends only when the reflex has brought the eye
back, sight is shut while the neck turns, so nothing ever moves the eye again.
At 02:50 the first trapped life (seed 5, born without the reflex) was read as "the reflex is never taught under the
ceiling"; with this reading it is the same thing seen from zero: under the ceiling the teacher asks for zero.

*Faults, as they now stand:*
1. a following has no end of its own (mended below);
2. the reflex is one strength for every pose, though the shift a neck turn gives depends on the tilt and on where the
   eye is (not mended: it would take the tilt felt, or the canals' three axes, into the reflex);
3. the reflex's teacher takes "nothing to be seen shifting" for "no shift" (not mended: a teacher that weighs the
   fovea, as acuity does, or that keeps silent below a contrast its noise allows, are the candidates; to be measured
   on this same table before either is built);
4. the reflex can be unlearned in 20 seconds; in animals its strength moves over tens of minutes to days (Miles &
   Lisberger 1981; Gonshor & Melvill Jones 1976). A life here is 30 minutes long and must learn it from a third in
   that time, so the rate was set fast; a rate that falls with age is the biological answer (not built).

*The mend: the neck feels how far it has turned* (`feel_turn`, organic/gaze_head.py; the default; `FEEL_TURN=0` for
the head as it was). Given: a sense of the neck's own turn (in animals the neck's muscle spindles and the canals of
the inner ear; in the robot the servo's own angle), exact in the simulation unless `turn_noise_cv`. Used twice:
- a following ends when the head has turned as far as the eye was out when it began (plus the eye's own movements
  since), or when the eye is back at the orbit's middle, whichever comes first; the next begins only once the neck
  has come to rest, so sight gets its turn between two movements. In animals the head's final place is planned and
  reached even with the neck's own senses cut (Bizzi, Polit & Morasso 1976, J Neurophysiol 39:435): a head movement
  does not wait for the reflex to end it;
- the neck's gain is taught by the turn felt against the command sent. Before it was taught by how far the reflex
  had turned the eye back, which made the neck's gain 1/reflex (1.4-1.6 with the reflex at 0.6-0.8).
Learned as before: the neck's gain, the reflex. What this does not do: bring the eye back when the reflex is gone
(only a saccade does then), or protect the reflex under the ceiling (faults 2 to 4).

*Running:* `organic-gaze-v9-s0..5` (the six standard lives, eye-centred then head-centred, out/bench/orient_gaze_v9e_s*.log,
orient_gaze_v9h_s*.log) and `organic-gaze-trapB-s0`, `-s2` (seeds 0 and 2 with every step kept). Isaac Sim
(`isaac-gaze-m`): seed 1 began before this change (born with the reflex, followings as before); seed 2 and the
head-centred lives begin after it.

*The teacher's candidates, measured on the same poses before building any* (scratch script, turns of a degree, twelve
directions; "wrong" = the slip read at the orbit's corner under the ceiling with the reflex at 0.5, which unteaches
it; "right" = the slip read with the neck level and the reflex at 0.5, which teaches it):

| teacher | no slip read at (level / stop, eye in the middle / stop, eye 17 up / stop, corner) | wrong | right |
|---|---|---|---|
| as now | 0.99 / 0.60 / 0.33 / 0.05 | +0.46 | -0.38 |
| points weighed by the fovea (half at 5 degrees; at 2.5 the same) | 0.99 / 0.63 / 0.33 / 0.06 | +0.48 | -0.38 |
| a contrast floor under the detectors' ratio, 0.01 | 0.99 / 0.59 / 0.27 / 0.08 | +0.19 | -0.30 |
| the same, 0.03 | 0.99 / 0.57 / 0.25 / 0.09 | +0.10 | -0.21 |

Weighing the fovea changes nothing (the ratio is carried by wherever there is contrast, however little it is
weighed). A floor makes the wrong teaching smaller than the right (1.2 times it, then 0.6, then 0.5) but leaves where
it points. And looking *down* at the stop, onto the chequered floor where there is plenty to read (five times the
ceiling's), the detectors read no slip at 0.49-0.54: there the teacher is right and the answer is still half. So
fault 3 (the plain ceiling) is the smaller part; fault 2 is the larger: a head tilted to its stop needs about half
the reflex a level head needs, and one strength is asked to be both. That is also the likely reason the reflex read in
the standard lives sits at 0.6-0.8 and wanders (left open at 01:35): it is pulled toward 1 while the head is level and
toward a half while it is tilted. Neither candidate is built. What would mend fault 2 is the reflex's strength
depending on where the gaze points in elevation (the shift across is the turn times cos(tilt + eye's elevation) /
cos(eye's elevation), measured: 1.00, 0.94, 0.83, 0.77, 0.57): in animals the canals turn with the head, so the
reflex is driven in the head's own axes and this comes with the sense; here the reflex is driven by the neck's
command, whose pan axis stays upright. A real pan-tilt neck has exactly this geometry.

### 2026-12-05 04:28 — with the felt turn the two lost lives live; the reflex by the gaze's elevation learns the geometry downward, nothing upward

*Seeds 0 and 2 again, the neck feeling its turn* (`organic-gaze-trapB-s0`, `-s2`; every step kept): no trap in 60
minutes of either life. The neck's gain 1.03 +- 0.00 from minute 6 on (before: 1.4-1.6 and wandering, being
1/reflex). At the tilt's stop 38% of the last 20 minutes of the eyes' life (these two lives do look up a great deal).
The reflex, read against the shift the pose truly gives: 0.75 / 0.70 of it with the gaze near level, 0.92 / 0.88
with the gaze beyond 30 degrees, in the eyes' life; 0.83 / 0.87 and 0.90 / 0.93 in the life with ears (left over:
0.15-0.19 of the turn). One strength, pulled down by the tilted poses, too weak for the level ones.

*The option: the reflex's weights in five sets by the gaze's elevation* (`reflex_by_elevation`, FIELD=5;
`organic-gaze-field-s0..2`; every set born alike at a third). Each set's strength for a steady pan at the end of
the two lives, beside what the geometry gives (cos of the elevation, the eye near its orbit's middle):

| gaze's elevation | -60 | -30 | 0 | +30 | +60 |
|---|---|---|---|---|---|
| geometry | 0.50 | 0.87 | 1.00 | 0.87 | 0.50 |
| seed 0 | 0.46 | 0.85 | 1.07 | 0.75 | 0.10 |
| seed 1 | 0.39 | 0.81 | 1.13 | 0.73 | -0.03 |
| seed 2 | 0.45 | 0.79 | 1.11 | 0.80 | 0.03 |

Looking level and down the sets come to the geometry, which nothing told them (given: that the weights may differ
by elevation; learned: by how much). Looking up they do not: at +60 the reflex is nil, as the teacher under the plain
ceiling asks. Read against the pose's true shift, life with ears: gaze near level 0.95 / 0.97 / 0.97 of it, left over
0.06-0.08 (one strength: 0.83 / 0.87, left 0.15-0.19); gaze beyond 30 degrees 0.88 / 0.66 / 0.86, left 0.15 / 0.46 /
0.16 (one strength: 0.90 / 0.93, left 0.16). So: twice as exact where people are (near level), no better or worse
where the gaze is far up. Whether that moves what the head does (gaze on the talker) is what
`organic-gaze-v10-s0..5` asks (the standard lives with FIELD=5; out/bench/orient_gaze_v10e_s*.log, v10h); the option
stays off until then.

### 2026-12-05 04:45 — standard lives with the felt turn: six of six orient; seed 5 still loses its eyes' life

*`organic-gaze-v9-s0..5`, eye-centred map (MuJoCo, 30 + 30 min; born with the weak reflex, the neck feeling its
turn; one strength for the reflex).* Gaze on the talker:

| seed | both senses | ears off | dark | control | reflex, neck's gain (adult) | sound map on the talker's side |
|---|---|---|---|---|---|---|
| 0 | 0.29 | 0.13 | 0.29 | 0.07 | 0.87, 1.02 | 0.76 |
| 1 | 0.31 | 0.12 | 0.28 | 0.08 | 0.63, 1.01 | 0.81 |
| 2 | 0.30 | 0.15 | 0.29 | 0.11 | 0.82, 1.01 | 0.84 |
| 3 | 0.33 | 0.10 | 0.29 | 0.09 | 0.75, 1.02 | 0.81 |
| 4 | 0.32 | 0.12 | 0.32 | 0.12 | 0.80, 1.01 | 0.85 |
| 5 | 0.29 | 0.09 | 0.27 | 0.08 | 0.95, 1.01 | 0.80 |

Six of six: 0.27-0.32 in the dark against 0.07-0.12. (Born without the reflex, v7: five of six at 0.30-0.36; born
with it and followings ended by the reflex alone, v8: four of six at 0.29-0.33.) The living lives are a little lower
than v7's (0.29 against 0.33 on the same five seeds): not explained yet; the neck now turns as far as the eye was
out instead of 1.4-1.6 times that.

Seed 5 is among the six only because its life with ears mended it. After its eyes' life: at rest 5% of the time, 62
neck movements a minute, no saccade at all, the reflex -0.37, the eye's model 0.23, its map 0.33 as at birth. Read
step by step (`organic-gaze-trapC-s5`): in its first minute the head goes up to the ceiling, the reflex is untaught
to zero and below (as in seeds 0 and 2 before), and from the second minute on the eye sits at its orbit's edge
(1,093 to 1,188 steps of 1,200), each following ends where planned and the next begins the same step, the neck
moving 1,120 steps of 1,200: sight and the eye's spontaneous saccades are shut while the neck moves, so the eye is
never moved from the edge. The felt turn ends each movement; it does not end the run of them. Once the ears open,
a sound may move the eye while the neck turns (that was already so), the eye leaves the edge, the head comes down
from the ceiling and the body is learned in the second half-hour (the eye's map 0.76 by the end, the others'
0.93-0.96).

Two options, off until measured (organic/gaze_head.py), tried on that life (`organic-gaze-trapD-1..3`):
`neck_latency` (the eye must have rested beyond its range, the neck at rest, for 0.2 s before a following begins: a
head movement prepared as a saccade is) and `eye_free` (the eye's spontaneous saccades go on while the neck moves in
the life with eyes alone, as they already do in the life with ears; sight stays shut while the neck moves).

### 2026-12-05 05:25 — the escape test: heads put into the trap; the eye freed while the neck moves gets all six out

*Why a new test.* Tried on seed 5's eyes' life, the latency, the free eye and both each gave a life with no trap
(`organic-gaze-trapD-1..3`: the reflex 0.5-0.8, the eye at its orbit's edge under 20 steps a minute). That shows
nothing: with any change a head lives another life from its first minute, and in these three it did not go up to the
ceiling early. So every head is *put* into the state and read (experiments/orient_gaze_escape.py): two minutes of
life with eyes alone, then the neck at its stop (40 up), the eye at its orbit's corner (26 aside, 20 up), the
reflex's weights nil; eight minutes more. Six seeds a variant.

| variant | leave the stop (tilt under 30) | after, seconds | at the stop, share of the 8 min | reflex at the end |
|---|---|---|---|---|
| the neck feels its turn (v9's head) | 2 of 6 | 50, 55; four never | 0.97 in the four, 0.10 and 0.33 | -0.34 to -0.72 in the four; 0.71, 0.72 |
| + a latency of 0.2 s before a following | 6 of 6 | 19, 26, 32, 44, 113, 209 | 0.06-0.55 | 0.54-0.76 |
| + the eye free while the neck moves | 6 of 6 | 6, 10, 15, 27, 57, 66 | 0.12-0.24 | 0.43-0.84 |
| + both | 6 of 6 | 6, 13, 17, 44, 55, 55 | 0.03-0.20 | 0.57-0.92 |

With either option every head leaves, and its reflex is learned again from nil within the eight minutes. The free
eye is the quicker and the plainer: it adds no mechanism and no number, it takes away a difference between the two
lives (in the life with ears the eye already made its own movements while the neck turned; in the life with eyes
alone it did not, because the rule came from the neck-only head, where the head's turn *was* the saccade). Sight
still does not drive the eye while the neck moves. **`eye_free` is now the default** (organic/gaze_head.py;
`EYE_FREE=0` for the head as it was); the latency stays an option, off. Still to come from the same test: the head
as through 03:50 (`FEEL_TURN=0`) and the reflex by elevation with the free eye (`organic-gaze-escape-1`, `-6`).
What the test does not show: that nothing else traps a head. It tests the one state three lives were read in.

*The reflex by elevation, standard lives* (`organic-gaze-v10-s0..5`, FIELD=5, eye-centred, the eye not yet free):
dark / control 0.28 / 0.06, 0.29 / 0.09, 0.31 / 0.12, 0.31 / 0.09, 0.30 / 0.11, 0.26 / 0.09; with both senses
0.28-0.34; all six learned their body in the eyes' life (the eye's map 0.65-0.76). Against v9, the same lives with
one strength: 0.29, 0.28, 0.29, 0.29, 0.32, 0.27. No difference in what the head does (mean 0.29 and 0.29): a
reflex twice as exact near level does not bring the gaze to the talker more often. The option stays off; it is
kept for the bodies (where the reflex must relearn) and for the real neck.

*v9, head-centred map, so far* (controls not in): with both senses 0.28, 0.25, 0.24, 0.32, 0.21, 0.28 (eye-centred:
0.29-0.33). Seed 5's eyes' life lost there too (the same life), mended by its ears.

*Running:* `organic-gaze-v11` (the six standard lives with the free eye, eye-centred then head-centred:
out/bench/orient_gaze_v11e_s*.log, v11h; starts when v9 ends), `organic-gaze-escape-1`, `-6`, v10's head-centred
halves, `isaac-gaze-m` (seed 1 as at 02:49; seed 2 and the head-centred lives will begin with the felt turn and the
free eye).

### 2026-12-05 05:47 — the escape test's last two rows; v9 with the head-centred map

| variant (escape test, as at 05:25) | leave the stop | after, seconds | reflex at the end |
|---|---|---|---|
| the head as through 03:50 (followings ended by the reflex alone, eye not free) | 1 of 6 | 44; five never (neck moving 1.00 of the time) | -0.02 to -0.31 in the five |
| felt turn + eye free + reflex by elevation | 6 of 6 | 10, 11, 13, 23, 34, 48 | 0.21-0.92 (the set for +60 degrees 0.0-0.13 in all six) |

So, in order: 1 of 6, 2 of 6 (felt turn), 6 of 6 (eye free, with or without the elevation sets or the latency).

*v9, head-centred map, complete* (felt turn, eye not yet free): dark / control 0.28 / 0.06, 0.23 / 0.10, 0.26 / 0.13,
0.29 / 0.07, 0.22 / 0.10, 0.27 / 0.09; sound maps on the talker's side 0.78-0.85. Eye-centred, the same lives:
0.29, 0.28, 0.29, 0.29, 0.32, 0.27. Here the head-centred map is the lower on five lives of six (mean 0.26 against
0.29); in v7 the two were level (0.28-0.35 and 0.30-0.36). Not a claim either way yet: v11 gives both again.

*Isaac Sim, mended head, seed 1* (born with the reflex; followings as before 04:02), so far: gaze on the talker
with both senses 0.35; the reflex 0.54 after the eyes' life, 0.58 adult. GPU 60 C, 91 W.

### 2026-12-05 06:21 — standard lives with the free eye: six of six, every body learned in the eyes' life

*`organic-gaze-v11`, eye-centred map (MuJoCo, 30 + 30 min; the head as it now is by default: mended detectors, born
with the weak reflex, the neck feeling its turn, the eye free while the neck moves, one strength of reflex).*

| seed | both senses | ears off | dark | control | after the eyes' life: eye's map, its model, reflex | adult: reflex, neck's gain | sound map on the talker's side |
|---|---|---|---|---|---|---|---|
| 0 | 0.31 | 0.12 | 0.27 | 0.07 | 0.79, 0.95, 0.67 | 0.87, 1.04 | 0.87 |
| 1 | 0.30 | 0.10 | 0.29 | 0.07 | 0.76, 0.96, 0.70 | 0.67, 1.01 | 0.78 |
| 2 | 0.33 | 0.09 | 0.31 | 0.13 | 0.79, 0.94, 0.24 | 0.87, 1.02 | 0.85 |
| 3 | 0.31 | 0.14 | 0.29 | 0.07 | 0.73, 0.97, 0.85 | 0.65, 1.01 | 0.81 |
| 4 | 0.28 | 0.10 | 0.27 | 0.08 | 0.79, 0.96, 0.64 | 0.54, 1.01 | 0.86 |
| 5 | 0.30 | 0.11 | 0.29 | 0.06 | 0.78, 0.97, 0.61 | 0.91, 1.01 | 0.71 |

Six of six in the dark at 0.27-0.31 against 0.06-0.13, and for the first time no life of the six lost any part of
itself: every eye's map at 0.73-0.79 after the eyes' life (v9: 0.64-0.78 in five and 0.33, as at birth, in the
sixth). The night's standard lives side by side, dark, eye-centred map:

| head | lives that orient | dark, those lives |
|---|---|---|
| as through 2026-12-04 (v6's protocol, 12:35) | 5 of 6 clearly | 0.31-0.36, one at 0.16 |
| mended detectors and reflex teaching, born without the reflex (v7) | 5 of 6 | 0.30-0.36 |
| + born with the weak reflex (v8) | 4 of 6 | 0.29-0.33 |
| + the neck feels its turn (v9) | 6 of 6 (one with its eyes' life lost) | 0.27-0.32 |
| + the eye free while the neck moves (v11) | 6 of 6 | 0.27-0.31 |

What the mends bought is that no life is lost; what they did not buy is a higher share of the time on the talker
(it is, if anything, a little lower than v7's living five: 0.29 against 0.33; not explained; the neck now turns as
far as the eye was out, where before it turned 1.4-1.6 times that).

*The reflex by elevation with the head-centred map* (`organic-gaze-v10-s*`, second halves; the eye not free): dark /
control 0.23 / 0.06, 0.26 / 0.08, 0.30 / 0.13, 0.29 / 0.08, 0.29 / 0.14, 0.25 / 0.07.

*Running, with this head, eye-centred map, seeds 0-2:* the six bodies never met (`organic-gaze-bodies2-s0..2`,
BODIES=all, exams at once and after 10, 30, 60 minutes; out/bench/orient_gaze_bodies2_s*.log; about 3.5 hours) and
the ears swapped (`organic-gaze-swap2-s0..2`, exams at once and after 10, 30, 60, 120 minutes;
out/bench/orient_gaze_swap2_s*.log); v11's head-centred halves; Isaac Sim's seed 1.

### 2026-12-05 07:05 — Isaac Sim's second mended life; the same seed does not give the same life

*Isaac Sim's room, mended head, eye-centred map, seed 1* (`isaac-gaze-m`; born with the weak reflex, followings as
before 04:02; 186 min with the machine loaded): gaze on the talker 0.35 with both senses, 0.08 with the ears off,
**0.35 in the dark, control 0.07**; the sound's map on the talker's side 0.77. The reflex 0.54 after the eyes' life,
0.58 adult. GPU hottest 63 C, the guard never paused. With seed 0 (0.29 / 0.06): two lives of two in that room with
the mended head; the head as it was gave 0.03 (inverted), 0.35, 0.23 there. Seed 2 has begun, with the head as it
is now.

*v11, head-centred map, so far* (controls not in): dark 0.27, 0.28, 0.28, 0.27, 0.27, 0.29; with both senses 0.29,
0.29, 0.28, 0.23, 0.29, 0.26.

*A fault of method found while reading the new runs.* `organic-gaze-v11` (seeds 0-2), `organic-gaze-swap2-s0..2` and
`organic-gaze-bodies2-s0..2` are the same code, the same seeds and the same settings up to the adult's tests. Their
examinations at birth agree to every digit. After the eyes' life they do not: gaze 0.076 / 0.085 / 0.056 (seed 0),
the reflex 0.24 / 0.69 / 0.63 (seed 2); in the dark 0.27 / 0.29, 0.29 / 0.31, 0.31 / 0.29. So a seed names a room and
a birth, not a life: something in a life differs from run to run, and chaos does the rest. One minute of life run
twice at once is identical bit for bit (pictures and weights), so it is rare or late. Consequences to hold to until
it is found: (1) what 03:50 said, "the two runs of a seed are the same life until the ears open", is not safe (seed
0's two v8 runs did agree; seed 2's did not, and that is why); (2) a life "reproduced" by the step-by-step
diagnostic is a life of the same kind, not the same life; (3) no result may rest on one seed behaving the same
twice; counts over seeds and the escape test (which starts every head from an imposed state) do not depend on it.
Being searched: two runs of the same eyes' life with every weight hashed each ten seconds (`organic-gaze-det-a`,
`-b`), to see when they part and in what first.

### 2026-12-05 07:11 — why one seed gives several lives: the GPU's drawing is not exact to the last digit

Two runs of seed 2's eyes' life, every weight hashed each ten seconds (`organic-gaze-det-a`, `-b`): the pictures
part between 20 and 30 seconds of life, with the world (where the people are), the pose and every weight still
identical; the eye's own model parts by 50 seconds, the rest after. Another pair of 35 seconds: identical, all 700
pictures. So it is the drawing, and it is intermittent. Then one life in which every picture is drawn a second time
from the same state (scratch script, 10 minutes of life): the two drawings differ on 82 steps of 12,000 (0.7%), in 1
to 11 pixels, by one to three parts in 765 of full light (a single grey level of one colour), always in a small
patch a few pixels across, with someone talking (a talker's head nods, 2 cm at 4 Hz: a small moving shape's edge).
A still view drawn 1,000 times is identical every time. MuJoCo's renderer on this GPU (shared with Isaac Sim and a
dozen other lives) is therefore deterministic for a still scene and not, in its last digit, for a small moving one.

Nothing is wrong with a head for that: an eye's own noise is far larger. What it shows is how a life hangs on its
start: a grey level in ten pixels, once, and after 30 minutes the reflex stands at 0.24 or at 0.69. What follows for
the method (and replaces 07:05's "until it is found"):
1. a seed fixes the room, the people's paths, the voices and the head at birth; it does not fix the life;
2. no claim rests on a seed doing the same thing twice; results are counts and ranges over lives, and a change is
   judged over lives or from an imposed state (the escape test), never by "that seed lived this time";
3. a life "reproduced" for reading step by step is a life of the same kind;
4. the same seed run several times gives a free measure of how much of the spread between lives is the seed's
   (room, voices) and how much is chance within a life: `organic-gaze-v11`, `-swap2` and `-bodies2` share seeds 0-2
   and their protocol up to the adult's tests; in the dark so far 0.27 / 0.29, 0.29 / 0.31, 0.31 / 0.29 (two runs
   each; the third when bodies2 reaches it): about as far apart as different seeds are (0.27-0.31).
Not done: drawing on the CPU to have exact lives (slower, and exactness would only hide the dependence).

### 2026-12-05 07:33 — v11 with the head-centred map; the swap and the bodies with this head, so far

*`organic-gaze-v11`, head-centred map, complete:* dark / control 0.27 / 0.07, 0.28 / 0.10, 0.28 / 0.14, 0.27 / 0.09,
0.27 / 0.10, 0.29 / 0.08; with both senses 0.23-0.29; sound maps on the talker's side 0.78-0.87. Eye-centred, the
same batch: 0.27-0.31 / 0.06-0.13. With this head the two maps do the same (in v9 the head-centred was the lower,
0.26 against 0.29: within what a life's chance gives, see 07:11).

*The same seed three times* (v11, swap2, bodies2; one protocol to here), gaze on the talker in the dark: seed 0:
0.27, 0.29, 0.29; seed 1: 0.29, 0.31, 0.30; seed 2: 0.31, 0.29, 0.26. Within a seed the runs span 0.02 to 0.05;
across the six seeds of v11 the span is 0.04. The spread between lives is a life's own chance, not its room's.

*Ears swapped* (`organic-gaze-swap2-s0..2`, eye-centred map; exams at ages fixed beforehand; no time or rate is
claimed), gaze on the talker in the dark and the sound's map on the talker's side:

| seed | before | at once | after 10 min | after 30 min | 60, 120 |
|---|---|---|---|---|---|
| 0 | 0.29, 0.77 | 0.01, 0.23 | 0.02, 0.25 | 0.01, 0.32 | running |
| 1 | 0.31, 0.79 | 0.02, 0.20 | 0.02, 0.18 | 0.02, 0.23 | running |
| 2 | 0.29, 0.82 | 0.02, 0.18 | 0.03, 0.21 | 0.22, 0.77 | running |

At once the head looks away from every talker (0.01-0.02, under its control's 0.06-0.12: the map is inverted, as
it should be). One life of three has its map back on the right side at the 30-minute exam.

*Bodies never met* (`organic-gaze-bodies2-s0..2`), the first of six, an eye half as strong: the eye's map reads 0.50
at once (half the turn it asks for), 0.84-0.85 after 10 minutes, 0.91-0.98 after 30; gaze on the talker with both
senses 0.26-0.28 at once, 0.30-0.32 after 30 minutes; the reflex 0.72-0.83, the neck's gain 1.01-1.03 throughout.
Absorbed on three lives of three so far (as on 2026-12-04). The two bodies that failed then (a weaker neck, a
stronger eye) are still to come.

*Started:* the neck-only head's standard lives with mirrored detectors (`organic-neck-mirror-s0..2`:
experiments/orient_sim.py with `MIRROR=1`, otherwise the reader's guide's command; out/bench/orient_sim_mirror_s*.log)
and the person's head as it now is in the real rooms (`organic-gaze-starss6-s0`: experiments/orient_gaze_starss.py,
head-centred map as the last runs there; seeds 1 and 2 when memory allows).

### 2026-12-05 08:05 — ears swapped, with the head as it now is: three lives of three back by the 120-minute exam

*`organic-gaze-swap2-s0..2`, complete* (eye-centred map; copies of the adult live on with the ears' wires swapped;
exams at ages fixed beforehand: no time or rate of readaptation is claimed from them). Gaze on the talker in the
dark, and the sound's map read directly (share of readings on the talker's side; r against the talker's direction
from the eye):

| seed | before | at once | 10 min | 30 min | 60 min | 120 min |
|---|---|---|---|---|---|---|
| 0, gaze | 0.29 | 0.01 | 0.02 | 0.01 | 0.02 | 0.29 |
| 0, map | 0.77, +0.62 | 0.23, -0.64 | 0.25, -0.62 | 0.32, -0.62 | 0.43, -0.43 | 0.74, +0.65 |
| 1, gaze | 0.31 | 0.02 | 0.02 | 0.02 | 0.31 | 0.27 |
| 1, map | 0.79, +0.58 | 0.20, -0.61 | 0.18, -0.59 | 0.23, -0.58 | 0.78, +0.49 | 0.86, +0.58 |
| 2, gaze | 0.29 | 0.02 | 0.03 | 0.22 | 0.32 | 0.31 |
| 2, map | 0.82, +0.68 | 0.18, -0.70 | 0.21, -0.59 | 0.77, +0.63 | 0.85, +0.70 | 0.87, +0.75 |

Controls before the swap 0.06, 0.07, 0.12. At once every head looks away from the talker (0.01-0.02, below its
control: the map is the mirror of the ears it now has). The map is found on the right side again at the 30-minute
exam in one life, at the 60-minute exam in another, at the 120-minute exam in the third; where it is back, the gaze
is back at the level before the swap (0.27-0.31). While inverted it does not pass through "no map": r stays near
-0.6 and then is found near +0.5 to +0.7 (in seed 0 it is caught on the way at 60 minutes: -0.43, side 0.43). Three
lives of three, as with the first detectors on 2026-12-04; here with no life lost on the way. Each life's exam of
return differs (30, 60, 120): with what 07:11 showed, that order belongs to the lives, not to the seeds.

*Bodies never met, so far* (`organic-gaze-bodies2-s0..2`): the eye half as strong, complete: its map 0.50 at once,
0.98-1.01 at 60 minutes; gaze with both senses 0.26-0.28 at once, 0.30-0.32 at 60: absorbed, three of three. The eye
half again as strong (one of the two that failed on 2026-12-04, where the reflex ran to twice the turn or lost its
sign): its map 1.49-1.53 at once, 1.20-1.21 after 10 minutes, 1.12-1.18 after 30; gaze 0.27-0.31 at once, 0.28-0.32
after 30; the reflex 0.46-0.81, the neck's gain 1.01-1.02: being absorbed on three of three (60 minutes to come).

*The neck-only head with mirrored detectors, so far* (`organic-neck-mirror-s0..2`): gaze within 15 degrees of the
talker in yaw 0.08-0.10 after the eyes' life, 0.25, 0.29, 0.28 with both senses; its map 0.86-0.97 (first detectors,
the last standard lives: 0.25, 0.27, 0.30 with both; dark 0.25-0.30). The dark and the rest to come.

*Real rooms, this head, seed 0, so far* (`organic-gaze-starss6-s0`): after the eyes' life the reflex 0.97 of the turn
and the neck's gain 1.03 (the head as it was, same seed there: 0.45 and 2.6), the eye's map 0.72, its model 0.97.
The sound's map after 5, 10, 15 recordings: on the speaker's side 0.53-0.54, r 0.0 (no map yet; before: 0.58, r -0.23).
Seeds 1 and 2 follow it one at a time (`organic-gaze-starss6-s12`; a life there takes 2.3 GB).

### 2026-12-05 08:58 — real rooms, the two bodies that failed, the neck-only head re-run, and a smaller head

*Real rooms, the head as it now is, seed 0* (`organic-gaze-starss6-s0`; STARSS23 recordings, 40 lived in, 8 never
met for the tests; head-centred map): gaze on the speaker 0.17 at birth, 0.17 after the eyes' life, **0.30 with both
senses, 0.32 with the camera dark, control (ears from another recording) 0.11**. The reflex 0.97-0.98 of the turn,
the neck's gain 1.03, the eye's map 0.88. The head as it was on 2026-12-04, same protocol, three lives: 0.06 / 0.12,
0.13 / 0.13, 0.04 / 0.05 in the dark against the control: none above it (reflex 0.45-0.56, neck's gain 2-3, maps
inverted or absent). One life; seeds 1 and 2 are running one after the other (a life there takes up to 3.3 GB). The
sound's map read directly is weak along the life (on the speaker's side 0.41-0.54, r rising from 0.0 to 0.34 by the
40th recording) while the behaviour is clear: the reading and the behaviour are not the same measure there, to be
looked at when the three lives are in.

*Bodies never met, four of six read* (`organic-gaze-bodies2-s0..2`; at once, then after 10, 30, 60 minutes of life
in the new body; gaze with both senses):

| body | what is misread at once | read again by | gaze at once -> at 60 min | lives |
|---|---|---|---|---|
| eye half as strong | eye's map 0.50 | 0.98-1.01 at 60 min | 0.26-0.28 -> 0.30-0.32 | 3 of 3 |
| eye half again as strong | eye's map 1.49-1.53 | 1.13-1.15 at 60 min | 0.27-0.31 -> 0.29-0.34 | 3 of 3 |
| neck half as strong | neck's gain 0.51 | 1.02-1.03 at 10 min | 0.23-0.26 -> 0.27-0.35 | 3 of 3 |
| neck half again as strong | neck's gain 1.52-1.53 | (running) | 0.28-0.30 -> | running |

The two that failed on 2026-12-04 (the stronger eye and the weaker neck: "the reflex does not relearn; it stays at
twice the true turn or loses its sign and ruins the eye's own learning") are absorbed on three lives of three now.
With a weaker neck the reflex reads 1.3-1.7 of the turn at once (it was right for the old neck) and 0.45-0.8 ten
minutes later: it relearns. The neck's gain, taught by the turn felt, is right within 10 minutes. To come: the
stronger neck's later exams, the sluggish neck, the narrower orbit.

*The neck-only head with mirrored detectors, complete* (`organic-neck-mirror-s0..2`): on the talker in yaw with both
senses 0.25, 0.29, 0.28; in the dark 0.26, 0.29, 0.27; control 0.06, 0.06, 0.08; its map 0.86-0.97. With the first
detectors (the last standard lives): dark 0.25, 0.27, 0.30 against 0.05-0.07. So that head's standing results hold
with the mended detectors. One difference to keep: ears swapped and 10 minutes lived, 0.02, 0.02, 0.03 (still
inverted on all three), where with the first detectors it was read as realigned within ten minutes (0.15-0.33 at
10 minutes, 2026-12-03 22:29). The person's head, above, is back at the 30-, 60- or 120-minute exam. The neck-only
head's swap with mirrored detectors needs its own longer exams before that earlier sentence is repeated anywhere.

*A smaller head* (`organic-gaze-size-s0..2`; the map 8 by 5 sites and 16 direction cells: 108 units, 756 learned
weights, against 244 and 5,476): the eye's map 0.80-0.83 after the eyes' life, 1.05-1.07 adult; gaze on the talker
0.26-0.31 with both senses, **0.25, 0.28, 0.30 in the dark** (controls to come). The other sizes (64, 84 and 756
units) follow in turn.

### 2026-12-05 09:55 — at what size it appears; typical controllers in the same room; raised blind; more bodies; real rooms

*The head at other sizes* (`organic-gaze-size-s0..2`; the map's sites and the ears' direction cells scaled together,
everything else as it is; the standard life, eye-centred map; three lives a size):

| sites | direction cells | units | learned weights | eye's map after the eyes' life | both senses | dark / control | sound map on the talker's side |
|---|---|---|---|---|---|---|---|
| 8 (4 x 2) | 4 | 64 | 84 | 0.69, 0.69, 0.78 | 0.13, 0.07, 0.09 | 0.09 / 0.10, 0.09 / 0.06, 0.08 / 0.10 | 0.57, 0.51, 0.73 |
| 24 (6 x 4) | 8 | 84 | 276 | running | | | |
| 40 (8 x 5) | 16 | 108 | 756 | 0.81, 0.83, 0.80 | 0.31, 0.27, 0.26 | 0.30 / 0.06, 0.28 / 0.08, 0.25 / 0.10 | 0.80, 0.78, 0.84 |
| 160 (16 x 10) | 32 | 244 | 5,476 | 0.73-0.79 | 0.28-0.33 | 0.27-0.31 / 0.06-0.13 (six lives) | 0.71-0.87 |
| 640 (32 x 20) | 64 | 756 | | to run | | | |

With 64 units the head does not orient to a talker (dark at its control on three lives of three: 0.08-0.09 against
0.06-0.10), though it learns part of its body (the eye's map 0.69-0.78, born at 0.33); with 108 units it does, on
three of three, as well as with 244. So the ability appears between 64 and 108 units; the 84-unit lives will say more
closely where, and the 756-unit lives whether more size adds anything in this room. Two things change together
between 64 and 108 (the map's grain, 15 against 7.5 degrees a site across; and the direction cells, 4 against 16),
so which of the two is the limit is not known from this sweep.

*Typical controllers, the same room, tests and measure* (experiments/orient_baselines.py; each is given a body with
the right gains and a perfect reflex; seed 0 complete, seed 1 under way):

| system | given from outside | camera dark | control | ears swapped |
|---|---|---|---|---|
| oracle (the talker's true direction) | the answer | 0.66, 0.67 | | |
| cross-correlation of the two microphones (GCC-PHAT) + controller | microphones' spacing, speed of sound | 0.39, 0.49 | 0.07, 0.07 | 0.03, 0.01 |
| linear map from the 16 bands' level differences, fitted with labels | 10,395 labelled samples | 0.40 | 0.06 | 0.06 |
| small network (32 tanh units, backpropagation), the same labels | the same | 0.43 | 0.08 | 0.00 |
| this head (six lives) | none of these | 0.27-0.31 | 0.06-0.13 | 0.01-0.02, then 0.27-0.31 by the 120-min exam |

The oracle's 0.66 is this body's ceiling in this room (a talker behind the head takes seconds to reach at 60 degrees
a second, and talkers take turns). The engineered and the supervised controllers reach 0.39-0.49, that is 60 to 75%
of the ceiling; this head 0.27-0.31, 40 to 47% of it, with nothing told about its microphones and no label. With the
ears swapped all of them look away from the talker (0.00-0.06) and, having nothing that learns while they run, stay
so: the supervised ones would need new labels, the classical one a hand that swaps the sign. Note what the baselines
were given that the head was not: right motor gains and a perfect reflex (its own are learned, the reflex 0.5-0.9).
Part of the gap may be the body, not the hearing: a baseline with this head's learned body would say (not run).

*Raised blind, complete* (three lives of an hour with the camera dark; `organic-gaze-blind`): with both senses on for
the first time 0.07, 0.08, 0.10; in the dark 0.08, 0.08, 0.09; control 0.08, 0.08, 0.09; the eye's map 0.33 and the
reflex 0.31-0.32, as at birth. Nothing is learned without sight: no slip to calibrate the body by, no teacher for
the ears. (Raised deaf, running: the eye's map 0.76-0.81 after the first half-hour, as any life.)

*Bodies never met, five of six read:* the neck half again as strong: its gain read 1.52-1.53 at once and 1.01-1.02
ten minutes later; gaze with both senses 0.28-0.30 at once, 0.28-0.33 at 60 minutes: absorbed, three of three. The
sluggish neck (each step 15% of the way to the commanded speed, not 30%): 0.26-0.30 at once, 0.25-0.31 at 10 minutes,
the rest running. So far four bodies absorbed on three lives of three each, none failed.

*Real rooms, seed 1* (`organic-gaze-starss6-s12`): with both senses 0.24, **in the dark 0.24, control 0.10**; the
reflex 1.0, the neck's gain 1.03. With seed 0 (0.32 / 0.11): two lives of two above their control with this head;
the head of 2026-12-04 was above it on none of three. Seed 2 has begun.

*The film's life* (`organic-gaze-film-s0`, heads kept): ears swapped, still inverted at the 60-minute exam (0.02;
map on the talker's side 0.28); the 120-minute exam to come. (The earlier three lives were back at 30, 60 and 120.)

### 2026-12-05 10:17 — Isaac Sim's third life; the film in Isaac Sim

*Isaac Sim's room, seed 2* (`isaac-gaze-m`; the head as it now is: felt turn, free eye; 211 minutes with the machine
loaded): gaze on the talker 0.31 with both senses, 0.14 with the ears off, **0.30 in the dark, control 0.13**; the
sound's map on the talker's side 0.83. GPU hottest 62 C; the guard never paused. With seeds 0 and 1 (0.29 / 0.06,
0.35 / 0.07): three lives of three in that room with the mended head (the head as it was: 0.03 inverted, 0.35, 0.23).
The two head-centred lives that were to follow are held back for the film (`organic-isaac-free` stopped the unit).

*The film in Isaac Sim* (Kris, 09:35): organic/isaac_room.py has, off unless `ISAAC_OBSERVER=1`, a second camera in a
corner of the room and a visible head (a box and two spheres for the microphones, behind the head's own lens and
outside its field: its own picture is as in every life; drawn about twice a camera's size to be seen). The kept heads
(which lived in the MuJoCo room) are replayed there without learning (experiments/orient_gaze_film_isaac.py); the
gaze and the talker's mark are drawn on the outside picture by projection, not put in the room. It ran at the first
try. Six scenes of 30 s are being filmed (`isaac-film`); the swapped head after 120 minutes will be added when kept.

*Ears swapped, a fourth life* (`organic-gaze-film-s0`, the life whose heads are kept for the film; seed 0 again, so
another life of that seed): dark 0.29 before; 0.01 at once, 0.03 at 10 minutes, 0.01 at 30, 0.02 at 60 (map on the
talker's side 0.18, 0.11, 0.24, 0.28), and **0.27 at 120 minutes, the map back on the talker's side (0.78)**. Four
lives of four back by the 120-minute exam; found back at 30, 60, 120 and 120.

### 2026-12-05 10:36 — the size in between; raised deaf; baselines on three seeds; the sluggish neck

*The head of 84 units* (6 by 4 sites, 8 direction cells, 276 learned weights; `organic-gaze-size-s0..2`): gaze on
the talker in the dark / control 0.26 / 0.07, 0.17 / 0.09, 0.14 / 0.09; with both senses 0.28, 0.16, 0.11; the
sound's map on the talker's side 0.73, 0.69, 0.63; the eye's map after the eyes' life 0.81, 0.75, 0.73. So between
the size that never orients (64 units: 0.08-0.09 at its control, three of three) and the size that always does (108:
0.25-0.30, three of three) there is a size that does on one life fully and on two weakly (about one and a half times
their control). The ability does not switch on at one size: it comes in by degrees and by lives.

| units | learned weights | dark / control, three lives | sound map on the talker's side |
|---|---|---|---|
| 64 | 84 | 0.09 / 0.10, 0.09 / 0.06, 0.08 / 0.10 | 0.57, 0.51, 0.73 |
| 84 | 276 | 0.26 / 0.07, 0.17 / 0.09, 0.14 / 0.09 | 0.73, 0.69, 0.63 |
| 108 | 756 | 0.30 / 0.06, 0.28 / 0.08, 0.25 / 0.10 | 0.80, 0.78, 0.84 |
| 244 | 5,476 | 0.27-0.31 / 0.06-0.13 (six lives) | 0.71-0.87 |
| 756 | | running | |

*Raised deaf, complete* (three lives of an hour with eyes and no ears; `organic-gaze-blind`'s second halves): the body
is learned as in any life (the eye's map 0.76-0.81 after the first half-hour); with the ears switched on for the
first time, gaze on the talker 0.09, 0.17, 0.15 with both senses (what sight alone gives: 0.09-0.14 for an adult with
its ears off) and in the dark 0.08, 0.10, 0.09, the same as its control (0.08, 0.10, 0.09). A head that never heard
has no map of sound: nothing is inborn there. With the blind lives: sight alone gives the body and no hearing;
hearing alone gives nothing; the two together give orienting by ear.

*Typical controllers, three seeds* (the third's last tests running):

| system | camera dark | control | ears swapped |
|---|---|---|---|
| oracle | 0.66, 0.67, 0.67 | | |
| cross-correlation + controller | 0.39, 0.49, 0.38 | 0.07, 0.07, 0.13 | 0.03, 0.01, 0.05 |
| linear map with labels | 0.40, 0.44, 0.38 | 0.06, 0.07, 0.14 | 0.06, 0.01, 0.04 |
| network with labels | 0.43, 0.46, 0.41 | 0.08, 0.10, running | 0.00, 0.00, running |
| this head (six lives) | 0.27-0.31 | 0.06-0.13 | 0.01-0.02, then 0.27-0.31 |

The typical controllers: 0.38 to 0.49 in the dark, 57 to 73% of the oracle's ceiling; this head 0.27 to 0.31, 40 to
47%. None of them recovers from swapped ears (0.00-0.06).

*Bodies, the sluggish neck, complete:* gaze with both senses 0.26-0.30 at once, 0.29-0.31 at 60 minutes; the neck's
gain reads 1.07-1.10 at 60 minutes (a slower neck turns less for a command, and the gain follows), the reflex
0.83-0.88: absorbed, three of three. Five bodies of six absorbed on three lives of three each; the narrower orbit is
at 0.25-0.30 after 10 minutes and running.

### 2026-12-05 11:28 — a film of chosen stretches, and the classical controller filmed on the same moments

Kris (11:15): the team should see a film where the head does well, and another of how a typical controller behaves.
*Choosing* (experiments/orient_gaze_film_pick.py): the filmed life's adult, camera dark, in eight rooms never lived in
from two starts, two minutes each: over a whole run 0.21 to 0.40 of the talk time on the talker; the best stretch of
45 seconds in each run 0.23 to 0.50. The same for the head that lived 120 minutes with swapped ears: runs 0.18 to
0.40, best stretches 0.23 to 0.54. Chosen: room 9005 from direction 0, from 39 s (adult, 0.50) and from 13 s (swapped,
0.54). With the camera dark the course depends on the sound alone: filmed in Isaac Sim's room the two stretches gave
0.50 and 0.54 again, to the digit. With the camera on the stretch is chosen in Isaac Sim's own room (two runs: best
0.50) and run again to be filmed (0.48: Isaac Sim's picture is not exactly repeatable either).
*The controller on the same moments* (experiments/orient_gaze_film_agents.py: cross-correlation of the microphones,
their geometry known, a body with the right gains and a perfect reflex): 0.53 on the adult's chosen stretch (the head
0.50); with the microphones swapped 0.00 on the other stretch, where the head just swapped is at 0.00 too and the head
that lived 120 minutes with them is at 0.54. The film (experiments/orient_gaze_film_isaac.py with a list of scenes;
out/film/mejor_caso_y_controlador.mp4) says of each stretch that it is chosen and gives the whole examination's
figure beside it, the controller's better average included (0.38-0.49 against 0.27-0.31).

### 2026-12-05 11:30 — the largest head, the last body, the third life in real rooms, the baselines complete

*The head of 756 units* (32 by 20 sites, 64 direction cells, 42,276 learned weights; `organic-gaze-size-s0..2`): gaze
on the talker in the dark / control 0.30 / 0.08, 0.31 / 0.08, 0.31 / 0.13; with both senses 0.31, 0.34, 0.34; the
sound's map on the talker's side 0.77, 0.80, 0.81. Three of three, at the level of the heads of 108 and 244 units
(0.25-0.30, 0.27-0.31): three times the units and eight times the weights add nothing that this room asks for. One
thing it costs: after the eyes' life its eye's map asks for 0.56-0.60 of the right turn (0.73-0.83 in the smaller
heads): with four times the sites each is taught a quarter as often. The whole sweep:

| units | learned weights | dark / control, three lives (six at 244) | lives that orient |
|---|---|---|---|
| 64 | 84 | 0.09 / 0.10, 0.09 / 0.06, 0.08 / 0.10 | 0 of 3 |
| 84 | 276 | 0.26 / 0.07, 0.17 / 0.09, 0.14 / 0.09 | 1 of 3 fully, 2 weakly |
| 108 | 756 | 0.30 / 0.06, 0.28 / 0.08, 0.25 / 0.10 | 3 of 3 |
| 244 | 5,476 | 0.27-0.31 / 0.06-0.13 | 6 of 6 |
| 756 | 42,276 | 0.30 / 0.08, 0.31 / 0.08, 0.31 / 0.13 | 3 of 3 |

*Bodies never met, complete* (`organic-gaze-bodies2-s0..2`): the narrower orbit (20 by 15 degrees for 26 by 20): gaze
with both senses 0.26-0.27 at once; 0.25, 0.25, 0.30 at 10 minutes; 0.27, 0.30, 0.32 at 30; 0.23, 0.33, 0.30 at 60:
it holds (one life a little lower at 60, within what lives differ by). All six bodies, three lives each: none is
lost, none falls below where it was at once by more than lives differ; the four that misread something at once
(the eye's or the neck's strength) read it right again within the hour. On 2026-12-04, with the first detectors and
the neck's gain taught through the reflex, two of the six failed.

*Real rooms, seed 2* (`organic-gaze-starss6-s12`): with both senses 0.20, in the dark 0.18, control 0.10 (newborn with
both senses 0.19: in these recordings sight alone already finds speakers, who move). Three lives with this head: in
the dark 0.32 / 0.11, 0.24 / 0.10, 0.18 / 0.10: above the control on three of three (by 2.9, 2.4 and 1.9 times); the
head of 2026-12-04, on none of three. The reflex 0.97-1.0 and the neck's gain 1.03 on all three.

*Typical controllers, complete* (three seeds): cross-correlation + controller 0.39, 0.49, 0.38 dark; 0.07, 0.07, 0.13
control; 0.03, 0.01, 0.05 swapped. Linear map with labels 0.40, 0.44, 0.38; 0.06, 0.07, 0.14; 0.06, 0.01, 0.04.
Network with labels 0.43, 0.46, 0.41; 0.08, 0.10, 0.12; 0.00, 0.00, 0.03. Oracle 0.66, 0.67, 0.67.

### 2026-12-05 11:39 — what the gap to the classical controller is made of (first life)

The classical controller was given two things the head has to learn: where a sound is, and a body that is right.
Crossing them (experiments/orient_gap.py; the film life's kept adult, the standard examination's rooms, camera dark):

| hearing | body | gaze on the talker |
|---|---|---|
| the head's own (its learned map) | the head's own (learned gains, learned reflex) | 0.29 |
| classical (cross-correlation, known geometry) | the head's own | 0.34 |
| the head's own | ideal (true gains, a perfect reflex) | 0.37 |
| classical | ideal | 0.41 |

Both parts count and they add up (0.05 for the hearing, 0.08 for the body, 0.12 for both). The larger part is the
body: the head's own learned hearing, given a body that is right, reaches 0.37, nine tenths of the classical
controller's 0.41. So most of what the head loses to an engineered controller it loses in moving (its reflex at
0.5-0.9 of the turn, its neck's following), not in knowing where the voice is. One life; the same on two more kept
adults is queued (`organic-gaze-keep-s1`, `-s2`, then `organic-gaze-gap-s12`). If it holds, the next work on the
head is its reflex (one strength for all poses), not its ears.

### 2026-12-05 12:43 — the life's curve; the one film

*Orienting by ear as the life with ears goes on* (`organic-gaze-curve-s0..2`: the standard life, examined in the dark
at ages fixed beforehand, the head kept at each; gaze on the talker):

| life | 0 min | 2 | 5 | 10 | 15 | 20 | 30 |
|---|---|---|---|---|---|---|---|
| 0 | 0.08 | 0.16 | 0.03 | 0.08 | 0.15 | 0.25 | 0.29 |
| 1 | 0.08 | 0.24 | 0.26 | 0.32 | 0.30 | 0.34 | 0.29 |
| 2 | 0.08 | 0.23 | 0.19 | 0.21 | 0.27 | 0.30 | 0.28 |

Before any sound is heard the head is at chance (0.08). Two minutes of hearing are enough for 0.16-0.24: the map
begins at once. It is not smooth: one life is below chance at 5 minutes (0.03: its map pointing the wrong way for a
while, as after a swap) and back above by 15. All three end at 0.28-0.29; the classical controller is at 0.38-0.49
from its first step and learns nothing. (Exams every few minutes on three lives: a course, not a rate.)

*The one film* (Kris, 11:45; experiments/orient_film_assemble.py; out/film/organic_orienting.mp4, 1 min 45 s, silent):
a title; the adult with both senses (a chosen stretch, Isaac Sim, clean layout); its connections from direction
cells to map as they are at 0 to 30 minutes of one life (experiments/orient_film_architecture.py, from kept heads);
its units lit by what they did during the dark clip, beside that clip; the size chart opening onto the animals'
scale; the life's curve beside the classical controller; the ears swapped; the adaptation chart; the same 25 seconds
120 minutes later; an end card. Every clip is the same 25 seconds of one room, chosen as the adult's best (said on
screen in two words). The pieces are in out/film/assets/ and in the team's folder.

### 2026-12-05 12:50 — what sets the smallest size: the map's grain or the direction cells

The size sweep scaled the map's sites and the ears' direction cells together. Here one at a time
(`organic-gaze-sizeB-s0..2`, the standard life; gaze on the talker in the dark / its control, three lives):

| map | direction cells | units | learned weights | dark / control | sound map on the talker's side |
|---|---|---|---|---|---|
| 4 x 2 | 4 | 64 | 84 | 0.09 / 0.10, 0.09 / 0.06, 0.08 / 0.10 (earlier) | 0.57, 0.51, 0.73 |
| 4 x 2 | 16 | 76 | 180 | 0.19 / 0.09, 0.19 / 0.08, 0.10 / 0.09 | 0.59, 0.54, 0.71 |
| 6 x 4 | 8 | 84 | 276 | 0.26 / 0.07, 0.17 / 0.09, 0.14 / 0.09 (earlier) | 0.73, 0.69, 0.63 |
| 8 x 5 | 4 | 96 | 276 | 0.17 / 0.05, 0.21 / 0.09, 0.10 / 0.08 | 0.63, 0.81, 0.47 |
| 8 x 5 | 8 | 100 | 436 | 0.24 / 0.06, 0.24 / 0.09, 0.09 / 0.09 | 0.73, 0.68, 0.59 |
| 6 x 4 | 16 | 92 | 468 | 0.31 / 0.06, 0.25 / 0.08, 0.18 / 0.09 | 0.88, 0.73, 0.71 |
| 8 x 5 | 16 | 108 | 756 | 0.30 / 0.06, 0.28 / 0.08, 0.25 / 0.10 (earlier) | 0.80, 0.78, 0.84 |

Neither alone. Sixteen direction cells on the coarsest map (4 x 2) give a weak orienting on two lives of three
(twice the control) where four cells gave none; the finest of these maps (8 x 5) with four cells is as weak, with
eight better on two lives and at its control on the third. Each step in either helps. The heads fall roughly in the
order of their learned weights (cells times sites, plus the body's): 84 none; 180-436 weak or partial; 468 all
three lives above control; 756 all three fully. Not strictly (436 against 468 differ by one life). Life 2's rooms
(seed 2) are the hardest at every size and the last won: 0.08-0.10 up to 436 weights, 0.18 at 468, 0.25 at 756.
The sluggish small maps (4 x 2: 0.1-0.4 driven saccades a second against 1.5) are a different animal: few sites to
jump to. Three lives a size, one exam each.

The gap analysis on two more adults had not run: its unit waited on a file name that systemd had emptied (`${s}` in
an ExecStart line is expanded by systemd, not by bash). Restarted from a script file at 12:51
(`organic-gaze-gap-s12`, out/tmp/gap_s12.sh). Rule: loops with shell variables go in a script file, not in the
systemd-run command line.

### 2026-12-05 13:50 — the gap to the classical controller on three adults; Kris's review of the film

*The gap, three adults* (experiments/orient_gap.py; gaze on the talker, camera dark):

| adult | the head as it is | classical hearing, the head's body | the head's hearing, ideal body | classical hearing, ideal body |
|---|---|---|---|---|
| 0 | 0.29 | 0.34 | 0.37 | 0.41 |
| 1 | 0.30 | 0.43 | 0.38 | 0.48 |
| 2 | 0.28 | 0.34 | 0.36 | 0.40 |

An ideal body under the head's own hearing adds 0.08 on each of the three; the classical hearing on the head's own
body adds 0.05, 0.13 and 0.06. So the first life's reading ("more the body than the hearing") holds on two adults
of three and not on the third: both parts are there, each about a third of the head's own level, and neither is
the whole gap. The reflex (one strength for every pose) stays the first thing to mend in the body; the sound map's
grain (10 sites across 60 degrees at the eye's level) the first in the hearing.

*Kris's review of the one film (12:58)*: no small print in the frame (what was chosen and why goes in the
description beside the film), plain titles ("Capacidad emergente de seguimiento mediante voz y audio"; "Focus time
vs neurons"; "Adaptación a cambios sensoriales"), the measure named "focus time", no subtitle, no closing card, a
look that is not dated, and more data in the two charts (longer lives, more neurons). Done so: the takes are now
filmed with nothing on them (FILM_RAW=1: out/film/raw/toma_N.mp4 and what the head and the room did at each frame)
and everything drawn over them afterwards (experiments/orient_film_compose.py), so the look can change without
filming; one style for clips, charts and the architecture (experiments/orient_film_style.py); cross-dissolves.
Started for the charts: lives examined to 120 minutes (`organic-gaze-curve-s0..2`, CURVE to 120), and heads of
172, 460, 2,740 and 6,004 units (`organic-gaze-small/g64/g96-s0..2`; the largest about 4 hours a life). The takes
again: both senses 0.52, dark 0.65, swapped at once 0.00, 120 minutes later 0.64, the classical controller swapped
0.00 and in the dark 0.80, all on the same 25 seconds.

### 2026-12-05 15:46 — two more sizes; the life's curve to 120 minutes; the body's measures queued

*Sizes* (`organic-gaze-small-s0..2`; map and direction cells scaled together; dark / control, three lives):
172 units (12 x 8 sites, 24 cells): 0.28 / 0.08, 0.32 / 0.07, 0.18 / 0.12. 460 units (24 x 15, 48 cells): 0.32 /
0.07, 0.30 / 0.08, 0.28 / 0.13. With the earlier sizes: 108 (0.28 mean), 172 (0.26), 244 (0.29), 460 (0.30), 756
(0.31): flat from 108 up. 2,740 and 6,004 units are running.

*The life's curve, to 120 minutes of hearing* (`organic-gaze-curve-s0..2`, a second set of three lives; dark):

| life | 0 | 2 | 5 | 10 | 15 | 20 | 30 | 45 | 60 | 90 | 120 min |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.07 | 0.14 | 0.22 | 0.30 | 0.28 | 0.26 | 0.27 | 0.28 | 0.30 | 0.28 | 0.28 |
| 1 | 0.10 | 0.08 | 0.02 | 0.27 | 0.31 | 0.23 | 0.35 | 0.33 | 0.34 | 0.34 | 0.33 |
| 2 | 0.08 | 0.16 | 0.17 | 0.25 | 0.28 | 0.22 | 0.33 | 0.31 | 0.29 | 0.31 | 0.28 |

Reached by 10 to 30 minutes, and level from there to two hours (0.28-0.34): more life in this room does not add.
One life again passes below chance at 5 minutes (0.02) and is at 0.27 by 10. Three more lives examined to 240
minutes are running at Kris's word (`organic-gaze-curve240-s3..5`).

*The body's own measures* (Kris: change the body's dimensions too). Three bodies added, chosen before running
(organic/sim_room.py BODY): the ears half again as far apart (a head that grew), one ear plugged by 10 dB (the
ferret's earplug), a lens that magnifies 1.3 times (spectacles: the picture moves more for the same turn). A note
before the result: this head hears by level difference between two cardioids, so the distance between the ears
changes almost nothing in what it hears (mean level difference 0.062 against 0.063 in a probe); the plug shifts
every band by 0.69. Queued behind the 2,740-unit lives (`organic-gaze-bodydim-s0..2`).

### 2026-12-05 18:52 — the body's own measures (first two); the life's curve past two hours (partial)

*The ears half again as far apart* (three adults wake with them; gaze on the talker with both senses, adults
before: 0.29-0.30 in the dark): at once 0.30, 0.32, 0.29; after 60 minutes 0.27, 0.34, 0.30. Nothing to absorb, as
said beforehand: a head that hears by level difference between two cardioids does not notice the distance between
its ears. (A head that used the delay between its ears would.)

*One ear plugged by 10 dB*: at once 0.09, 0.08, 0.08 (every sound pulled to one side: the gaze at its control);
after 10 minutes 0.15, 0.11, 0.15; after 30 minutes 0.15, 0.11, 0.16. A partial return in ten minutes and no more
by thirty; the 60-minute exam and the lens are to come. (With both senses a head with no use of its ears is at
0.09-0.14, so 0.15 is barely above sight alone: at 30 minutes the plug is not absorbed.)

*The life's curve past two hours* (`organic-gaze-curve240-s3..5`, three new lives; dark): at 120 minutes 0.36,
0.30, 0.30; at 150 minutes 0.32, 0.31, 0.27; at 180 (one life) 0.28. Level, as at 30 to 120. To 240 by tonight.

### 2026-12-05 20:26 — lives to four hours; 6,004 units; the plugged ear and the lens; what is in the ears

*Lives examined to 240 minutes* (`organic-gaze-curve240-s3..5`; dark): at 120, 180 and 240 minutes 0.36, 0.28, 0.32;
0.30, 0.27, 0.34; 0.30, 0.28, 0.27. With the six earlier lives: reached by 10 to 45 minutes, level to four hours.

*6,004 units* (96 x 60 sites, 192 direction cells; three lives): dark 0.28, 0.28, 0.28 (controls 0.07, 0.08, 0.10);
its eye's map still asks for half the turn (0.48) after its hour: a map of 5,760 sites calibrates slowly. The
sizes now: 64 (0.09), 84 (0.19), 108 (0.28), 172 (0.26), 244 (0.29), 460 (0.30), 756 (0.31), 2,740 (0.31), 6,004
(0.28): level from 108 units over nearly two orders of magnitude.

*One ear plugged by 10 dB, to an hour* (both senses; three adults): at once 0.09, 0.08, 0.08; at 10 minutes 0.15,
0.11, 0.15; at 30 minutes 0.15, 0.11, 0.16; at 60 minutes 0.15, 0.14, 0.18. Not absorbed in an hour (the adults
were at 0.29-0.30; sight alone gives 0.09-0.14). The swapped ears took up to two hours; this is to be run longer
before anything is said.

*A lens that magnifies 1.3 times*: at once 0.29, 0.32, 0.29; at 60 minutes 0.26, 0.34, 0.32. No cost. For this
body that is expected and says little: the eye is a window that moves inside the camera's frame, so a lens scales
what the eye sees and how far its own jump carries it by the same factor; only what a neck's turn does to the
picture changes, and the reflex's reading (0.9, 0.7, 0.94 before; 0.78, 1.11, 0.77 after an hour) is too noisy to
say whether it followed. A head whose eye is a real motor would have to relearn; this one is not that head.

*What is in the ears* (docs/RESEARCH_DEPTH.md D12): from the level difference in 16 bands a place straight ahead
cannot be read at all (R² 0.00 from the bands, 0.12 through the direction cells), and no second stage helps; from
the timing between the ears, as coincidence at delays in each band, it can (0.64). The classical controller is
built on that timing, which is the "hearing" part of its lead. Ears that give timing, in the owl's code and in the
mammal's, are in the head as an option and three lives of each are running.

### 2026-12-05 22:02 — Isaac Sim with the head-centred map (two lives); the night's lives

*Isaac Sim, the sound's map in the head's coordinates* (`isaac-gaze-mhc`, restarted three times for filming; two
lives): dark 0.29 against 0.06 for the control, and 0.13 against 0.07. One life as in MuJoCo, one weak. (The
eye-centred lives in Isaac Sim were 0.29, 0.35, 0.30 against 0.06, 0.07, 0.13.)

*Started for the night* (out/tmp/night_lives.sh): three more lives of the owl's ears with the head-centred map
(seeds 3-5); the mammal's ears with it (seeds 0-2); one ear plugged, to two hours (`organic-gaze-plug-s0..2`); and
the paused test of an imperfect sense of the neck's turn (`organic-gaze-turn-s0..2`: noise 0.3 and 1.0 a step, a
constant misreading of 0.7 and 1.4; four lives a seed).

### 2026-12-06 00:32 — the plugged ear to two hours; an imperfect sense of the neck's turn

*One ear plugged by 10 dB, to two hours* (`organic-gaze-plug-s0..2`; eye-centred map, levels; tested with both
senses; three adults at 0.32, 0.32, 0.32 before, and 0.08, 0.08, 0.13 with sight alone):

| | at once | 10 min | 30 min | 60 min | 120 min |
|---|---|---|---|---|---|
| seed 0 | 0.09 | 0.09 | 0.10 | 0.12 | 0.16 |
| seed 1 | 0.07 | 0.16 | 0.14 | 0.21 | 0.19 |
| seed 2 | 0.09 | 0.15 | 0.18 | 0.17 | 0.19 |

Part of the way back in two hours (0.16-0.19 from 0.32), none of the three back. The swapped ears were back in
three lives of four by two hours; the plug, which is the smaller change to the eye of an engineer, is the harder
one for this head. A reading of why, not yet tested: swapped ears turn every sound's pattern into another
pattern the map already has cells for, so only the map's columns have to be rewritten; a plug shifts every level
difference by one amount, pushes the direction cells toward one end of their range, and leaves fewer cells
telling places apart. Animals with one ear plugged recover mostly by leaning on a cue the plug leaves alone, the
open ear's spectrum: ferrets raised with a plug (Keating, Dahmen & King 2013, Curr Biol 23:1291,
https://doi.org/10.1016/j.cub.2013.05.045 [V]) and adult people plugged for a week, who recovered with daily
training, not with shuffled spectra, and showed no clear adaptation of the timing or level cues themselves
(Kumpik, Kacelnik & King 2010, J Neurosci 30:4883, https://doi.org/10.1523/JNEUROSCI.5488-09.2010 [V]). This
head had no cue the plug leaves alone.

*Running, stated before* (`organic-gaze-plugowl-s0..2`, `organic-gaze-pluglevels-s0..2`; out/tmp/plug_cues_lives.sh;
head-centred map, exams at 10, 30, 60, 120 minutes): the same plug on heads whose ears also give timing (the
owl's code: its coincidence cells are untouched by a plug, checked in organic/sim_room.py: they are normalised
by both ears' levels), beside heads with levels alone and the same map. If the rule that binds sound to place
leans on whichever cells still agree with sight, the heads with timing should lose less at once and be further
back at each age; nothing was added for it. If they are no better, the binding is not reweighting cues and the
next reading is of the weights on the two kinds of cell after the plug.

*An imperfect sense of the neck's turn* (`organic-gaze-turn-s0..2`; eye-centred map; dark / control, three
lives each). The head feels its own turn (the inner ear; on a robot, the servo's angle); in the simulation that
sense was exact. With noise of 30% a step: 0.29 / 0.07, 0.33 / 0.10, 0.26 / 0.12. With noise of 100% a step:
0.26 / 0.08, 0.22 / 0.09, 0.29 / 0.12. Read 30% low throughout (gain 0.7): 0.30 / 0.09, 0.35 / 0.09, 0.30 / 0.12.
Read 40% high (gain 1.4): 0.28 / 0.06, 0.28 / 0.08, 0.25 / 0.12. The standard lives are 0.27-0.31. A sense as
noisy as the turn itself costs a little (mean 0.26); a constant misreading of 30-40% costs little or nothing:
the reflex and the maps are learned against whatever the sense says. The robot's servo read-out need not be
calibrated for this.

### 2026-12-06 02:09 — the plugged ear, with and without cells of timing

Stated at 00:32: if the rule that binds sound to place leans on whichever cells still agree with sight, heads
whose ears also give timing (the owl's code, untouched by a plug) should lose less at once and be further back
at each age than heads with levels alone. Six lives, the head-centred map, one ear plugged by 10 dB, tested
with both senses (out/bench/orient_gaze_plugOwlHC_s*.log, plugHC_s*.log):

| | before | at once | 10 min | 30 min | 60 min | 120 min |
|---|---|---|---|---|---|---|
| timing and levels, seed 0 | 0.31 | 0.11 | 0.26 | 0.26 | 0.24 | 0.29 |
| seed 1 | 0.22 | 0.11 | 0.29 | 0.29 | 0.26 | 0.29 |
| seed 2 | 0.30 | 0.09 | 0.19 | 0.27 | 0.27 | 0.26 |
| levels alone, seed 0 | 0.28 | 0.08 | 0.14 | 0.15 | 0.18 | 0.16 |
| seed 1 | 0.35 | 0.08 | 0.13 | 0.18 | 0.15 | 0.23 |
| seed 2 | 0.25 | 0.10 | 0.08 | 0.08 | 0.12 | 0.14 |

Half of the statement held. At once the two kinds of head fall alike, to where sight alone leaves them
(0.09-0.11 and 0.08-0.10): the map's synapses from the cells of level mislead it at first whatever else it
hears. After that the heads with timing are further back at every age in every seed: at 30 minutes 0.26-0.29
against 0.08-0.18, and at two hours 0.26-0.29 (their level before: 0.22-0.31) against 0.14-0.23 (before:
0.25-0.35). Nothing was added for it: the same binding, taught by sight, comes to rest on the cells the plug
left alone, as plugged ferrets and people come to rest on the cue their plug leaves alone (Keating, Dahmen &
King 2013; Kumpik, Kacelnik & King 2010, above). Not read yet: the synapses' weights on the two kinds of cell
before and after, which would show the reweighting itself; and the eye-centred map, where the first plug lives
ran. Three lives a kind.

*Running, stated before (2026-12-06 04:39)* (`organic-gaze-plugkind-s0..2`; out/tmp/plug_kind_lives.sh; logs
out/bench/orient_gaze_plugKind_s*.log; about an hour and a half): the same three lives with timing and levels,
the sound's map read by kind of cell before the plug, at once and at each age (experiments/orient_gaze.py
`by_kind`: the share of the map's synaptic weight on the cells of level; the map's correlation with the talker's
direction read with the cells of level alone and with the coincidence cells alone, in the plugged body). A head
can come back two ways. If it leans on the cells the plug leaves alone, the coincidence cells alone read
throughout as before the plug, the cells of level alone read wrong at once and stay wrong or lose their share
of the weight. If it rewrites its level synapses, the cells of level alone come back to reading right. The
first is what plugged animals are reported to do; nothing in the head prefers either.

### 2026-12-06 05:40 — the plugged ear: the map moves its weight to the cells the plug leaves alone; what in the body costs

*The plug, read by kind of cell* (`organic-gaze-plugkind-s0..2`; stated at 04:39; timing and levels, the
head-centred map, both senses; before the plug these three adults were at 0.34, 0.35, 0.29):

| | before | at once | 10 min | 30 min | 60 min | 120 min |
|---|---|---|---|---|---|---|
| gaze on the talker, seed 0 | 0.34 | 0.11 | 0.23 | 0.27 | 0.24 | 0.27 |
| seed 1 | 0.35 | 0.09 | 0.27 | 0.29 | 0.28 | 0.30 |
| seed 2 | 0.29 | 0.09 | 0.27 | 0.26 | 0.28 | 0.30 |
| share of the map's weight on the cells of level, seed 0 | 0.60 | 0.60 | 0.49 | 0.36 | 0.25 | 0.19 |
| seed 1 | 0.56 | 0.56 | 0.47 | 0.29 | 0.15 | 0.09 |
| seed 2 | 0.58 | 0.58 | 0.53 | 0.38 | 0.27 | 0.20 |
| the map read with the cells of level alone (r with the talker's direction), seed 0 | 0.65 | 0.27 | 0.34 | 0.43 | 0.50 | 0.48 |
| seed 1 | 0.47 | 0.27 | 0.28 | 0.26 | 0.27 | 0.30 |
| seed 2 | 0.64 | 0.34 | 0.49 | 0.39 | 0.46 | 0.50 |
| with the coincidence cells alone, seed 0 | 0.41 | 0.42 | 0.34 | 0.33 | 0.43 | 0.43 |
| seed 1 | 0.33 | 0.33 | 0.31 | 0.34 | 0.35 | 0.33 |
| seed 2 | 0.42 | 0.42 | 0.43 | 0.46 | 0.40 | 0.44 |

Both ways of coming back are there, the first the larger. The coincidence cells read the same throughout
(the plug does not touch them), and the map's weight moves onto them: the cells of level carry three fifths of
it before and a tenth to a fifth after two hours. The level synapses are also rewritten in part (two seeds of
three come back to 0.48-0.50 from 0.27-0.34; one does not). Nothing in the head prefers one way: the same
binding by sight, with its slow decay, lets the synapses that no longer agree with sight fade and feeds the
ones that still do. This is the reweighting toward the unaltered cue reported in plugged ferrets and people
(Keating, Dahmen & King 2013; Kumpik, Kacelnik & King 2010, above), here shown in the synapses. Two cautions:
three lives; and the same seeds run again gave other adults than at 00:54 (0.34, 0.35, 0.29 against 0.31,
0.22, 0.30 with both senses): a seed names a life, it does not repeat it exactly (the rooms' pictures are drawn
on the GPU), so lives are compared as groups, never one against its own earlier run.

*What in the body costs 0.08* (out/tmp/probe_body_gap.py; the head's own learned hearing driving the ideal
body of experiments/orient_gap.py, which is then made like the head's one property at a time; three kept
adults; gaze on the talker in the dark):

| the body | seed 0 | seed 1 | seed 2 |
|---|---|---|---|
| ideal (the eye tracks its target at every step; a perfect reflex) | 0.37 | 0.38 | 0.36 |
| the reflex at 0.75 of the turn | 0.36 | 0.38 | 0.36 |
| the reflex at 0.5 | 0.37 | 0.38 | 0.34 |
| the neck follows beyond 7.5 degrees, not 15 | 0.36 | 0.38 | 0.36 |
| the neck waits for the eye to rest, and ends when it has turned as planned | 0.34 | 0.35 | 0.32 |
| the eye moves by saccades (0.2 s of latency, then 0.3 s before the next) | 0.29 | 0.25 | 0.21 |
| saccades, the neck waiting, the reflex at 0.75 | 0.25 | 0.22 | 0.23 |
| (the head itself) | 0.29 | 0.30 | 0.28 |

The reading of 2026-12-05 ("the reflex is the first thing to mend in the body") was wrong. A reflex at half
strength costs nothing here; where the neck begins to follow costs nothing; the neck's waiting costs 0.03. What
costs is that the eye moves by saccades: it commits to one answer of the map for half a second, where the
engineer's eye corrects itself twenty times a second. That is the animal's way of moving, asked for on
2026-12-04, and the gap to the classical controller's body is mostly its price, not a fault of calibration.
Also read: in the ideal body the eye is beyond 15 degrees of its orbit's middle 0.66-0.70 of the talk time, so
the head's 0.61 (seen at 00:54 and listed as a fault of its neck) is what this map and this orbit give with any
body; that item is closed. (The emulated saccades are harsher than the head's own, 0.22-0.25 against
0.28-0.30: a guide to which property matters, not a copy of the head.)

*A build-up during the latency* (out/tmp/probe_body_gap2.py, the same emulation). The head's eye waits 0.2 s
before a saccade and then goes where the map's answer stands at that last moment; the four steps of waiting
only count time. In the colliculus activity builds at a place of the map before a saccade there (Munoz &
Wurtz 1995; Dorris, Pare & Munoz 1997) and the saccade's vector is the average of the active population (Lee,
Rohrer & Sparks 1988); that the endpoint follows activity summed over the latency is our reading of the two
together, not a finding (docs/RESEARCH_DEPTH.md, literature checked 2026-12-06 06:07). With the map's
answer summed at each site while the eye is at rest: 0.30, 0.33, 0.27 against 0.29, 0.25, 0.21; summed with a
leak: 0.33, 0.30, 0.30; with the neck waiting and the reflex at 0.75: 0.27, 0.31, 0.22 against 0.25, 0.22, 0.23.

*Built, and running on the head itself, stated before* (organic/orient.py `sac_sum`: while a place stands out
during the latency its activity gathers at the sites, and the saccade goes where it has gathered; off unless
set. out/tmp/probe_sacsum.py on the kept adults s0, s1, s2: `organic-probe-sacsum-s0..2`, logs
out/bench/probe_sacsum_s*.log; nothing is learned again). Expected: gaze in the dark up by 0.02 to 0.06 on the
three (the emulation's gain is uneven, and the head's own saccades already lose less than the emulation's);
the control (ears in another room) unchanged; with both senses not lower. If the dark does not rise, the
last moment's answer is as good as four moments' in the living head (its map's answer changes slowly) and the
saccade's price is in its refractory time, not in what it aims at.

### 2026-12-06 06:03 — the build-up over the saccade's latency, on kept adults

Stated at 05:40: gaze in the dark up by 0.02 to 0.06, the control unchanged, both senses not lower.
`organic-probe-sacsum-s0..2` (out/tmp/probe_sacsum.py; the three standard adults, nothing learned again; gaze on
the talker in the dark / control / with both senses):

| the saccade goes where | seed 0 | seed 1 | seed 2 |
|---|---|---|---|
| the map's answer stands at the last moment (as until now) | 0.29 / 0.06 / 0.29 | 0.30 / 0.10 / 0.30 | 0.29 / 0.12 / 0.29 |
| its activity has gathered over the latency (`sac_sum` 1) | 0.30 / 0.08 / 0.30 | 0.34 / 0.12 / 0.36 | 0.36 / 0.13 / 0.36 |
| gathered, 0.7 kept from step to step | 0.31 / 0.09 / 0.32 | 0.35 / 0.10 / 0.37 | 0.35 / 0.12 / 0.36 |

Held: in the dark +0.02, +0.05, +0.07 (mean 0.29 to 0.33), the control within 0.02, both senses higher by as
much. The eye makes as many saccades as before (1.6 a second); they land better. The head's own hearing with an
ideal body gave 0.36-0.38, so on these three adults half of the body's part of the gap is closed by letting the
latency gather activity where it waits (in the colliculus activity does build before a saccade; that it sets
the endpoint is our reading, see 05:40). Given: that activity gathers at a site while it waits (one line; no
number of ours beyond the latency already there). Not given: where it gathers. The two forms do not differ
beyond the spread; the plain one (all of it kept) has no number to choose and is the one taken.

*Running, stated before* (out/tmp/sacsum_lives.sh, started 06:02; three seeds each, about 45 minutes):
`organic-gaze-stdsum-s*` (the paper's standard life raised with the build-up; logs
out/bench/orient_gaze_sacsum_s*.log), `organic-gaze-std-s*` (the same life without it, run beside them,
because a seed does not repeat a life: orient_gaze_stdB_s*.log), `organic-gaze-owlsum-s*` (the owl's ears, the
head-centred map, with the build-up: orient_gaze_sacsumOwlHC_s*.log; six earlier lives of that kind without it
averaged 0.32). Expected: lives raised with it at 0.31-0.37 in the dark, 0.03 or more above the lives beside
them on average, controls alike; the owl's ears with it at 0.34 or more on average. Open either way: whether a
head raised with a steadier eye also learns a better map of sound (its lessons fall after saccades that landed
nearer), which would show as a gain larger than the adults' 0.04.

### 2026-12-06 06:47 — lives raised with the build-up over the latency

Stated at 06:03: lives raised with it at 0.31-0.37 in the dark, 0.03 or more above the lives run beside them on
average, controls alike; the owl's ears with it at 0.34 or more on average. Nine lives (out/tmp/sacsum_lives.sh;
gaze on the talker in the dark / control / with both senses; the sound map's r with the talker's place from the
eye):

| | seed 0 | seed 1 | seed 2 | mean in the dark |
|---|---|---|---|---|
| the standard life, run beside them | 0.31 / 0.07 / 0.30 | 0.33 / 0.08 / 0.33 | 0.29 / 0.12 / 0.32 | 0.31 |
| its map of sound | 0.66 | 0.62 | 0.64 | |
| the standard life with the build-up | 0.32 / 0.09 / 0.34 | 0.36 / 0.09 / 0.35 | 0.36 / 0.12 / 0.37 | 0.35 |
| its map of sound | 0.58 | 0.54 | 0.67 | |
| owl's ears, head-centred map, with the build-up | 0.18 / 0.08 / 0.22 | 0.44 / 0.10 / 0.43 | 0.40 / 0.12 / 0.40 | 0.34 |
| its map of sound | 0.05 | 0.61 | 0.70 | |

Held, narrowly: with the build-up the standard life is at 0.32-0.36 in the dark, 0.04 above the lives beside it
on average (and 0.04 with both senses); the controls differ by 0.01. The map of sound is no better in lives
raised with it (0.54-0.67 against 0.62-0.66), so the gain is in where the saccade lands, as in the adults, and
not in what was learned. With the owl's ears and the head-centred map two lives of three reach 0.40 and 0.44,
the highest seen in any life and inside the classical controller's range (0.38-0.49); the third did not learn
its map of sound at all (r 0.05) and stayed at 0.18. The mean (0.34) is where it was stated, but a mean of 0.18,
0.40 and 0.44 says little. (Today's standard lives without the build-up are themselves at 0.29-0.33, the upper
end of the 0.27-0.31 of earlier days: lives are compared with those run beside them.)

*Running, stated before* (out/tmp/sacsum_lives2.sh, started 06:46; seeds 3-5, about 45 minutes):
`organic-gaze2-owlsum-s3..5` (the owl's ears, head-centred, with the build-up: orient_gaze_sacsumOwlHC_s3..5.log)
and `organic-gaze2-owl-s3..5` (the same without it: orient_gaze_owlHCB_s3..5.log). Expected: with the build-up
0.03 or more above the lives beside them on average; lives whose map of sound is not learned (r under 0.2)
counted in both groups, since one of three is too few to lay on the build-up. Twelve earlier lives of this kind
without it were at 0.26-0.36 in the dark, none with a map lost.

### 2026-12-06 06:59 — Kris: the build-up is the standard head; the neck's joint under the head and under the classical controller

**Kris (about 06:50)**: starting the data again from zero is fine if the new head is better ("no nos tomó mucho
tiempo acumularlos así que dale no más"). So from now on the standard head has the build-up over the saccade's
latency (organic/gaze_head.py sets `sac_sum` 1; experiments/orient_gaze.py SAC_SUM, 0 for the head as it was
through 2026-12-05). Every number of the paper is run again on it, with whatever it is compared to run beside
it; the list and its state are kept in docs/PAPER_DATA_V2.md. He also asked: what became of joint stress (pain,
lactate), can its control be measured against the classical control, how the head learns to follow at all, and
whether anything came of an architecture deeper than two stages; and that the paper's draft need not be mailed
(the Google Doc and its PDF are the paper), and that the Doc's references ran together (now one a paragraph).

*The joint* (out/tmp/probe_joint.py; `organic-probe-joint-s0..2`). The body of 2026-12-03 (organic/body.py:
activity, fast metabolites "lactate" cleared in about 40 s, two-node heat as a servo's, motor-unit fatigue after
Xia & Frey Law 2008, an ache channel above a high level of metabolites) was built for the neck-only head and its
learned vigor ended as a negative (yoked controls matched the learner); the present head does not carry it. Here
it is used as a meter only: driven by the neck's movement, feeding nothing back. Three adults raised with the
build-up, and the classical controller (cross-correlation, the ideal body), in the standard examination's rooms:

| the pan motor | the head, camera dark | the head, both senses | classical controller, camera dark |
|---|---|---|---|
| gaze on the talker | 0.32, 0.36, 0.33 | 0.32, 0.35, 0.37 | 0.41, 0.48, 0.40 |
| neck travel, degrees a minute | 907, 886, 910 | 955, 962, 936 | 710, 671, 630 |
| neck movements a minute | 18, 25, 19 | 20, 27, 21 | 25, 19, 26 |
| rms speed, degrees a second | 21.5, 21.6, 21.8 | 22.0, 22.4, 21.9 | 18.8, 18.7, 17.4 |
| rms acceleration, degrees a second squared | 51, 60, 53 | 52, 62, 54 | 67, 60, 69 |
| metabolites, mean | 0.55, 0.55, 0.55 | 0.57, 0.59, 0.57 | 0.45, 0.43, 0.39 |
| share of time fatigued | 0.27, 0.35, 0.26 | 0.40, 0.49, 0.31 | 0.11, 0.08, 0.03 |
| share of time aching | 0.05, 0.08, 0.07 | 0.14, 0.22, 0.09 | 0, 0, 0 |
| housing heat, highest (1 = shutdown) | 0.42, 0.43, 0.44 | 0.44, 0.46, 0.44 | 0.34, 0.32, 0.30 |

No prediction was made. The head loads its joint more than the classical controller and has the talker in its
gaze less: its neck travels a third further (about 900 against 670 degrees a minute), is fatigued a quarter to
a third of the time against a tenth or less, and aches at times where the controller's never does. Neither
comes near the heat at which a servo shuts down. Two readings, not yet tested: the head's eye lands less
exactly, so it rests far from the middle of its orbit more often and the neck is asked to follow more; and
nothing in the present head feels the joint, so nothing can spare it. What can be run next: both controllers
in a body whose fatigue has consequences (the fatigued motor gives less, as body.py already models), to see
which holds its gaze as the joint tires; and the head with the body's channels as senses again, now that its
movements are calibrated (on 2026-12-03 they were not).

### 2026-12-06 07:30 — the last lives with the owl's ears; human timing ears started

Kris (about 07:05): the head is a person's; no more owl settings, owl studies stay as biology to cite. The six
lives started at 06:46 were left to end and are the last of their kind (the owl's ear code, the head-centred
map; gaze on the talker in the dark / control):

| | seed 3 | seed 4 | seed 5 |
|---|---|---|---|
| without the build-up | 0.36 / 0.06 | 0.32 / 0.12 | 0.26 / 0.10 |
| with the build-up | 0.45 / 0.09 | 0.45 / 0.13 | 0.40 / 0.07 |

Against what was stated at 06:47: with the build-up 0.12 above the lives beside them on average (0.03 or more
was stated); no life lost its map of sound in either group, so the life lost at 06:02 (0.18) is one of six
and not laid on the build-up. Five lives of six with timing cells, the head-centred map and the build-up are at
0.40-0.45, inside the classical controller's range (0.38-0.49). **Not claimed**: these are owl's ears. What it
asks of the human head is whether the mammalian timing code (two broad channels a band, as in people) with the
same map does as much: `organic-v2-mammalhc-s0..2` and, beside them, levels alone with the same map
`organic-v2-levelshc-s0..2` (out/tmp/v2_mammal_hc.sh, started 07:30; logs
out/bench/orient_gaze_v2mammalHC_s*.log, v2levelsHC_s*.log). Expected: less than the owl's code gave, since on
2026-12-05 the mammalian code with this map was at 0.27-0.33 against the owl's 0.28-0.36 without the build-up;
if the build-up adds to both alike, 0.33-0.40.

### 2026-12-06 08:41 — human ears with the sound's map in the head's coordinates: 0.40 in the dark

Stated at 07:30 for the mammalian timing code with this map and the build-up: 0.33-0.40 if the build-up adds to
it as to the others. Six lives of the standard head (`organic-v2-mammalhc-s0..2`, `organic-v2-levelshc-s0..2`;
gaze on the talker with both senses / in the dark / control; the last examinations of four lives were still
running when this was read, their controls and maps are added when they end):

| | seed 0 | seed 1 | seed 2 | mean in the dark |
|---|---|---|---|---|
| levels alone (the paper's ears), head-centred map | 0.39 / 0.37 / 0.09 | 0.44 / 0.44 / 0.09 | 0.40 / 0.39 / 0.14 | 0.40 |
| levels and mammalian timing, head-centred map | 0.40 / 0.39 / 0.08 | 0.45 / 0.45 / 0.07 | 0.35 / 0.35 / 0.13 | 0.40 |
| (today, levels alone, the eye-centred map, with the build-up) | 0.34 / 0.32 / 0.09 | 0.35 / 0.36 / 0.09 | 0.37 / 0.36 / 0.12 | 0.35 |
| (the classical controller, camera dark) | 0.39 | 0.49 | 0.38 | 0.42 |

Two things. The kind of ear does not matter here: levels alone do as well as levels with timing, so what the
last owl lives showed (0.40-0.45) was not the owl's ears. What matters is where the sound's map is kept: in
the head's coordinates, shifted by the eye's place, the head with the build-up is at 0.37-0.45 in the dark
with a person's ears, the classical controller's level, where the same head with the map kept where the eye
looks is at 0.32-0.36. Before the build-up the two maps did not differ (0.27-0.29 and 0.27-0.31, the paper's
first draft): a saccade that lands where the map's activity has gathered gains more from a map that does not
smear with the eye's place. **What is given must be said with it**: the shift of the head's map by the eye's
place is laid out, not learned (D17 found that a life's lessons do not teach it); in primates saccades to
sounds do take the eye's place into account, and the cells that carry it are there (Jay & Sparks 1984; Groh et
al. 2001). So the paper has two heads to report: one with nothing given about the eye's place (0.35) and one
with that remapping given (0.40). Which is the standard for the rest of the re-run is Kris's to say; until
then the sets that carry the abstract (the standard life, the swap) are run for both.

**08:55.** The six lives ended: the controls are in the table (0.07-0.14), and the maps of sound read alike in
both kinds (r with the talker's place from the eye 0.64-0.68). **Kris (08:50): "está bien ser más fiel al
primate".** The paper's standard head is therefore: the build-up over the saccade's latency, the sound's map in
the head's coordinates with the shift by the eye's place given, a person's ears (levels). The head with the
map where the eye looks is reported beside it as the one with nothing given about the eye's place. Started on
the standard head: `organic-std-swap-s3..6` (out/tmp/v2_std_swap.sh: the standard life, then the ears swapped
to 120 minutes; logs out/bench/orient_gaze_std_s*.log; kept as std_s*). With v2levelsHC_s0..2 they make seven
standard lives.

### 2026-12-06 10:33 — the re-run, first sets read: the swap, and the plug with human ears

Both on the head with the build-up and the map where the eye looks (the comparison head, nothing given about
the eye's place); the same sets on the standard head are running (`organic-std-swap-s3..6`).

*Ears swapped* (`organic-v2-swap-s3..6`; gaze on the talker in the dark):

| life | both senses | before / control | at once | 10 min | 30 min | 60 min | 120 min |
|---|---|---|---|---|---|---|---|
| 3 | 0.33 | 0.30 / 0.10 | 0.02 | 0.04 | 0.32 | 0.39 | 0.34 |
| 4 | 0.33 | 0.30 / 0.12 | 0.01 | 0.02 | 0.01 | 0.31 | 0.34 |
| 5 | 0.34 | 0.35 / 0.09 | 0.02 | 0.02 | 0.02 | 0.02 | 0.32 |
| 6 | 0.35 | 0.33 / 0.08 | 0.01 | 0.02 | 0.02 | 0.36 | 0.35 |

As in the first draft: at once every head looks away from the talker, below its control; one is back at the
30-minute examination, two at 60, one at 120; four of four by 120 minutes, at or above their level before
(0.32-0.35 against 0.30-0.35).

*One ear plugged, with a person's ears* (`organic-v2-plugm-s0..2`: levels and the mammalian timing code, two
broad channels a band; `organic-v2-plugl-s0..2`: levels alone; both senses). Stated at 07:09: at once both fall
alike; with timing the head is further back at each age and the map's weight moves off the cells of level; or
the two broad channels tell too little and the heads with timing come back no further.

| | before | at once | 10 min | 30 min | 60 min | 120 min |
|---|---|---|---|---|---|---|
| levels and timing, seed 0 | 0.38 | 0.08 | 0.34 | 0.29 | 0.28 | 0.29 |
| seed 1 | 0.35 | 0.07 | 0.34 | 0.36 | 0.31 | 0.31 |
| seed 2 | 0.36 | 0.09 | 0.27 | 0.26 | 0.26 | 0.31 |
| levels alone, seed 0 | 0.35 | 0.08 | 0.08 | 0.16 | 0.17 | 0.22 |
| seed 1 | 0.37 | 0.07 | 0.10 | 0.18 | 0.18 | 0.24 |
| seed 2 | 0.37 | 0.10 | 0.12 | 0.20 | 0.30 | 0.26 |
| share of the map's weight on the cells of level (with timing), seed 0 | 0.50 | 0.50 | 0.44 | 0.31 | 0.27 | 0.26 |
| seed 1 | 0.44 | 0.44 | 0.37 | 0.25 | 0.17 | 0.14 |
| seed 2 | 0.48 | 0.48 | 0.43 | 0.33 | 0.29 | 0.26 |

It holds with a person's ears, and faster than with the owl's: at once both kinds fall to where sight leaves
them (0.07-0.10); with timing the head is back to 0.27-0.34 at the first examination, ten minutes later, and
stays at 0.26-0.36 (0.35-0.38 before); with levels alone it is at 0.08-0.12 at ten minutes and 0.22-0.26 at
two hours. The map's weight moves off the cells of level (0.44-0.50 to 0.14-0.26) while the timing cells read
the same throughout (r 0.39-0.51). The owl's ears are no longer needed for this result. (Levels alone come back
further than with the first draft's head, 0.22-0.26 against 0.14-0.23 at two hours: not explained, one set
of three.)

### 2026-12-06 11:34 — the standard head: seven lives, and the swap to 120 minutes

The paper's standard head since 08:50 (the build-up, the sound's map in the head's coordinates with the shift
by the eye's place given, a person's ears). `organic-std-swap-s3..6`, with v2levelsHC_s0..2 of 08:41:

| life | both senses | ears off | camera dark | control |
|---|---|---|---|---|
| 0 | 0.39 | . | 0.37 | 0.09 |
| 1 | 0.44 | . | 0.44 | 0.09 |
| 2 | 0.40 | . | 0.39 | 0.14 |
| 3 | 0.42 | 0.14 | 0.41 | 0.09 |
| 4 | 0.39 | 0.12 | 0.39 | 0.11 |
| 5 | 0.39 | 0.09 | 0.39 | 0.09 |
| 6 | 0.40 | 0.10 | 0.42 | 0.09 |

Seven lives of seven: 0.37 to 0.44 in the dark (mean 0.40) against controls of 0.09 to 0.14. (Ears off was not
copied from the first three logs when they were read; it is in them.)

*Ears swapped* (gaze on the talker in the dark):

| life | before | at once | 10 min | 30 min | 60 min | 120 min |
|---|---|---|---|---|---|---|
| 3 | 0.41 | 0.04 | 0.04 | 0.05 | 0.08 | 0.41 |
| 4 | 0.39 | 0.02 | 0.02 | 0.02 | 0.10 | 0.36 |
| 5 | 0.39 | 0.03 | 0.02 | 0.06 | 0.33 | 0.37 |
| 6 | 0.42 | 0.02 | 0.02 | 0.02 | 0.02 | 0.30 |

Four of four are back at the 120-minute examination (0.30-0.41 against 0.39-0.42 before), and later than the
head with the map where the eye looks, run beside them this morning (found back at 30, 60, 60 and 120 minutes;
here at 60 in one and at 120 in three, one of those not yet at its old level). The external review of 11:00
saw the same at its cut and names two readings that these lives cannot tell apart: the given geometry slows
the rewriting, or the lives differ by chance and by the rooms they lived in after the swap (each stretch
between examinations is lived in another room). To separate them: the same rooms in another order, and one
room throughout. As always: ages of examinations, not rates.

