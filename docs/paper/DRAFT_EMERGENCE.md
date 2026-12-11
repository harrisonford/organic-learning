# Small Emergent Intelligence through Organic Learning

## Abstract

The strongest AI models today use the same training paradigm: a flavour of gradients propagate through every layer in
the architecture which result in very optimized models for a narrow scope, but real brains of any species achieve a
much wider scope of possibilities by learning quite differently: biological neurons and architectures use local rules
and just by living their skills emerge, for example, nothing rewards a newborn directly for calibrating its eyes yet
we achieve it. In this paper we explore if this concept of emergent capabilities is what allows an architecture to
improve generalization without the need to patch and at what scale can we expect said emergence. We build a learner
from the parts of a nervous system (local rules only: no backpropagation, no labels, no reward for the ability) and
raise its size step by step. The first stage that pertains to this paper is a simple head with a camera, two
microphones, an eye that jumps and a slow neck, born with movements only a third as strong as they should be, living
in a simulated room where three targets walk and talk. After one hour of life, with its camera dark (hearing alone),
it turns its gaze to whoever is making sound (its gaze is on the talking target 0.38 of the time, over 23 lives; 0.08
for a control; 0.45 for a classical controller). If we swap its ears it looks the wrong way; two hours later, taught
only by what it sees, it is back to normal in ten lives out of ten, where a classical controller never recovers unless
it’s patched in advance to expect this possibility. The ability to orient by ear appears between 64 and 84 units, and
it holds in many different sense-sabotage configurations.

## 1. The idea: abilities that appear with size

<!-- figure 1 goes here: `emergence/fig_ladder.png` -->

Across animals, counted neurons run over nine orders of magnitude, and abilities are not spread evenly along them.
Some are there with a few hundred neurons (moving toward what is good: the nematode *Caenorhabditis elegans*, 302 in
the adult hermaphrodite: White et al. 1986). Some need about a hundred thousand (tracking prey with the eyes: the
zebrafish larva; turning toward a sound: the fruit fly, 139,255 neurons in its brain). Some are known only from brains
of hundreds of millions and more (the barn owl, about 690 million: Olkowicz et al. 2016, hunts in the dark by hearing
(Payne 1971) and, when young, realigns its sound localisation to its eyes when prisms shift its view (Knudsen &
Knudsen 1989, 1990); the cat, 1.2 billion (Jardim-Messeder et al. 2017), joins sight and sound in one map: Stein &
Meredith 1993). Language is known from one brain of 86 billion (Azevedo et al. 2009). There are documented absences
too: a frog, with some 16 million neurons, does not correct its strike in the weeks after an eye is rotated (Sperry
1944).

The usual way to get an ability into a machine is to train for it: a loss that names the ability, and gradients sent
back through every layer. A brain is not made that way. It grows, its parts learn by rules that use only what is at
hand at each connection, and nobody rewards a newborn for calibrating its eye movements. So the question of this
project is a different one: **if a learner is built the way a nervous system is built, and is made larger step by
step, which abilities appear, at what size, in what order, and do they hold outside the conditions they appeared in?**
We call an ability *emergent* here when three things hold, all decided before measuring: (1) it is absent in the
controls (a newborn, a learner with its learning switched off, a head fed another room’s sound); (2) it grows over the
learner’s life with no signal that names it; (3) it generalises: to configurations never met, even after a sense is
taken away or changed, or after the body changes.

The strongest systems of today are tall and narrow: one model can play chess better than any person and do nothing
else. Nervous systems are the other way around: at every size they do many things at once, and a larger one does more
things and does each better. Training for an ability raises one column. A learner in which abilities emerge as it
grows may be a way to gain height without giving up breadth: to scale horizontally as well as vertically. This paper
measures one ability at one simple configuration stage; the claim to breadth rests on the configurations that will
follow.

The plan is to climb a ladder: we match each stage to a species' ability and the size at which animals show it. It
begins where small nervous systems begin which is finding food: we simulate that with a static head that turns to what
moves and sounds (stage 1, this paper); then a body that goes to its prey, moved by a need (stage 2); then use the
same setting but introducing a necessity to move to its own kind (stage 3), then planning to scale further towards
emergent language. At every step we ask the same three questions: does it emerge, does it generalise, and how large
did the learner have to be.

We start at the smallest scale, where an animal already finds food effectively, and simplify so that turning towards a
thing and “catching” it are one act (in the fish larva the approach to a prey is made of the same turns and slow swims
it moves about with: Budick & O'Malley 2000). Our head was raised among targets who walk and talk, and most of the
numbers in this paper come from that room. It has been examined among prey too (section 6), where to look at a prey
for long enough is counted as catching it. A head that follows and does not approach is an animal with its body held;
going to the prey is the next stage.

## 2. The first stage: a head that orients

**The body.** The head has a camera with a field of 113 by 80 degrees and two microphones 18 cm apart. Its eye is a
window of 60 by 40 degrees that moves inside the camera's frame, up to 26 degrees to either side and 20 degrees up or
down from the centre, like an eye in its orbit. Its neck pans and tilts slowly (at most 60 degrees a second; tilt up
to 40 degrees). As in a human, the eye moves fast and the neck follows.

**What is given and what is learned.** Every part starts out rough, the way a newborn's wiring is laid out before
birth, and the head tunes it through its own movements. Nothing is learned from labels or rewards.

| part | given at birth | learned, and what teaches it |
|---|---|---|
| the map: 160 sites covering the eye's window; the sites compete and the winner moves the eye | a rough layout. Each site samples its patch of the view at nine points and keeps the largest value. A saccade is triggered when the activity accumulated at a site over a few steps crosses a threshold. Each site's motor command starts at one third of the correct size | each site's motor command, from the effect of its own saccades on the view |
| the eye | it moves in jumps (saccades), makes spontaneous saccades, and is attracted to whatever changes | a model of how its own movement shifts the image, from the image motion its command fails to predict |
| the reflex from neck to eye | present, at one third of the correct strength | its strength, from the image motion that remains while the neck turns |
| the neck | it follows the eye when the eye rests far from the centre; it senses how far it has turned | its gain, by comparing the turn it senses with the command it sent |
| posture | two reflexes: the neck's tilt returns to level, and a saccade with no reason to move vertically goes to mid-height in the orbit | nothing |
| the ears | 32 direction cells, each a random mixture of the level differences in 16 frequency bands, tuned to nothing; an empty map of 30 bearings around the head; the shift between that map and the eye's map according to the eye's position in its orbit | which cells stand for which bearing, from what the eye sees changing while a sound is heard |

Three of these are simply given, and we say so: the posture reflexes, the shift of the sound map with eye position (in
a primate's colliculus the sound map also shifts with the eyes; here that shift is built in, not learned), and the
rule that triggers a saccade. The first three learned parts are taught by a motion signal from pairs of mirrored
correlators (Hassenstein and Reichardt's detector), which outputs exactly zero on a still image. That property cost us
a night of work; see section 7.

**Its size.** The head has 160 sites, 32 direction cells, 32 ear channels and 20 motor and model units: 244 units in
total, with 1,316 learned connections (320 from the map's sites to the eye's command, 960 from the direction cells to
the sound map, and 36 in the reflex, the eye's model and the neck). A unit here is a rate unit, not a neuron; it
stands for many neurons. Counted this way, the head sits below *C. elegans* in Figure 1.

### The units and their dynamics

*Figure 2, `emergence/fig_architecture.png`, shows the whole head.* Everything runs in steps of 50 ms. There are six
kinds of unit. Each is a rate unit (a number that stands for the activity of a small population of neurons). Below we
describe what each kind computes in one step.

**Sites of the eye's window (160).** The sites form a grid of 16 by 10, spaced 3.75 by 4 degrees apart. Each site
samples the light in its patch of the camera's frame at nine points (3 by 3) and keeps the largest response. A site
does not pass on the light itself. It passes on the *change in light that the eye's own movement does not explain*:
the light now, minus the light one step earlier at the place where the forward model says the image came from. An eye
that predicts its own movement well therefore sees a still room as still, even while it moves.

**Motion detectors (the teacher's sense).** These are pairs of mirrored correlators, after Hassenstein and Reichardt,
at four spacings (1, 3, 6 and 12 degrees) along each axis. One half of a detector compares the light now at one point
with the earlier light at a point slightly to one side; its mirror image compares in the other direction. The
detector's output is the difference of the two halves divided by their sum, between -1 and 1, averaged over the
window. Summed over the four spacings, this gives the *slip*: the direction, and roughly the amount, of image motion
that remains after the predicted shift is removed. On a still image the two halves are equal and the output is exactly
zero.

**Direction cells of the ears (32).** Each ear's sound over the last 50 ms is split into 16 frequency bands (150 to
7,900 Hz). The input is the level difference between the two ears in each band. A direction cell computes a random
weighted sum of the 16 differences plus a random threshold, clipped at zero. The 32 cells are normalised together, and
each then reports how far it departs from its own slow average (about 50 s), so anything that all sounds share excites
no cell. The cells are random from birth and never change. They are not tuned to directions; they only differ from one
another.

**The map (160 sites, the same grid).** A site is excited by the change it sees, and more so where a sound agrees: `e
= change x (1 + sound) + 0.3 x sound`, and `e = sound` in the dark. The `sound` term comes through the learned sound
map, which is anchored to the head, where the ears are: 30 columns of bearing, 3.75 degrees apart, covering as far to
each side as the eye can ever see. A column's activity is the direction cells' activity passed through its incoming
weights. These weights are held to a fixed norm (synaptic scaling), so the columns that were taught most do not win by
size alone. The eye's sites read the sound map through the eye's position in its orbit: a site at a given bearing from
the eye reads the head column shifted by the eye's position (in the monkey's colliculus the auditory fields move with
the eyes: Jay & Sparks 1984). This shift is given, not learned. Two ears without pinnae give no information about
height, so a sound excites the two rows at the eye's own level. The sites compete: the map acts only if its peak is
more than four times its median, and then each site is weighted by its excitation raised to the eighth power, which
leaves a single location (the locus).

**The saccade generator.** A locus must stand out for 0.2 s before the eye moves. (In the colliculus, build-up cells
raise their activity between the signal to move and the saccade: Munoz & Wurtz 1995; the 0.2 s is our setting.) During
those four steps, each site's share of the competition accumulates. The command sent is then the average of the sites'
learned commands, weighted by what has accumulated (the colliculus's saccade is the average of its active population:
Lee, Rohrer & Sparks 1988), delivered as a burst of 0.1 s. That the endpoint is set by activity summed over the
latency is our reading of those findings taken together, not a finding of theirs. A saccade triggered by sound, which
carries no height, goes to mid-height in the orbit. During the burst, and until the eye is at rest, nothing the eye
sees can drive or teach it (saccadic suppression, made total here; in humans it is selective for coarse patterns of
light: Burr, Morrone & Ross 1994). When nothing stands out, the eye makes a spontaneous saccade in a random direction,
of up to 15 degrees, followed by a pause of about 0.6 s. The gaze is held, with no spontaneous saccade, while the
sites at the fovea have been more active over the last second than the map as a whole (the fixation zone). The eye is
a first-order plant: at each step its speed moves 80% of the way to the commanded speed, up to 400 degrees a second,
within its orbit. Commands carry noise proportional to their size (one tenth).

**The neck and the reflex.** When the eye rests more than 15 degrees from the centre of its orbit, the neck turns
toward where the eye is looking. Its command is the eye's position times the neck's learned gain, updated at every
step. The neck is slow (at each step it moves 30% of the way to the commanded speed, at most 60 degrees a second). The
movement ends when the eye is back within 5 degrees of the centre, or when the neck senses that it has turned as far
as the eye was off-centre. Throughout the movement, the reflex turns the eye back by the amount that the neck's
command is predicted to shift the image, so the gaze stays in place while the head turns underneath it. The neck is
given one more thing: it knows which way is down, and its tilt returns to level over five seconds (the righting of the
head by the otoliths), whatever else is driving it.

### The learning rules

Each rule uses only signals available at the connection it changes. No rule sends an error back through another part.

| what is learned | rule, in one step | what teaches it |
|---|---|---|
| the eye's forward model `F` (2 x 8 weights) | copies of the last commands, filtered at four time constants (10 to 300 ms), form a vector `u`; the predicted shift is `F u`; then `F <- F - 0.03 x slip x u / (0.02 + u.u)` | the slip that remains in the image |
| the eye's motor map `M` (160 commands) | the predicted shifts summed over the last 0.5 and 1.5 s tell which site's position the view moved by; that site's command moves one twentieth of the way toward the mean command sent over that time | its own movements, through the forward model |
| the reflex `Fn` (2 x 8 weights) | same as the forward model, using copies of the neck's command (50 to 400 ms) and a rate of 0.01; taught only while the eye itself is at rest | the slip that remains while the neck turns |
| the neck's gain `Wn` (2 x 2) | at the end of a movement, `Wn <- Wn + 0.1 x (C - Wn D) D' / (D.D)`, where `C` is the command sent and `D` the turn sensed | the turn the neck senses |
| the sound map `A` (32 x 30) | while the eye is at rest, one location in view stands out, and a sound is heard: `A <- A + 0.02 x s v' - 0.0005 x A`, where `s` is the direction cells' activity and `v` the bearing of the sharpened locus, written into the head's columns according to where the eye was when it saw it | what the eye sees changing while a sound is heard |

The first and third rows put old ideas to work. One is the copy of a motor command that predicts what the movement
will do to the senses (von Holst & Mittelstaedt 1950). The other is a gaze-stabilising reflex taught by the slip that
its own command leaves (Miles & Lisberger 1981), written as a rule that removes whatever the command still has in
common with the slip (Dean, Porrill & Stone 2002).

Two things follow from the last row. First, the ears are taught only when a sound coincides with something seen, so a
head that never sees has no teacher for its ears (section 3, raised blind). Second, when the ears are swapped, the
same rule keeps writing, now with the new ears' cells, while the old weights decay. The map is rewritten simply by
living; nothing tells the head that anything changed.

### One moment of its life

A target on the left begins to talk while the head is looking straight ahead. The left ear is louder in most bands, so
a pattern of direction cells departs from its average. Through the sound map, this pattern excites the head's columns
on the left, and, through the eye's position, the sites on the left of the map's middle rows. If the camera is on and
the talking target's face is moving there, sight and sound agree and that locus stands out twice over. After 0.2 s the
saccade generator sends the command stored at that locus, and the eye jumps. The forward model predicts the shift
caused by the jump, so the room does not appear to move. The eye now rests 20 degrees to the left in its orbit. The
neck begins to turn left while the reflex turns the eye right by the same amount, so the gaze stays on the face. The
movement ends with the eye near the centre of its orbit and the head facing the talking target. Every error along the
way (the jump fell short, the image slipped while the neck turned, the neck turned too far) is exactly what teaches
the next movement.

**The world.** The room measures 6 by 5 by 3 metres. It has textured walls, furniture and three targets that walk and
take turns talking. MuJoCo renders it from the head's camera. The sound is real recorded speech, carried to the two
microphones through the room's acoustics (pyroomacoustics). Isaac Sim can render the same room behind the same
interface. The real rooms are recordings with 360-degree video and four-channel sound (STARSS23), inside which the
head turns. The learner never receives a label saying where anything is; labels are read from outside, only to score
it. One step is 50 ms. A life is 30 minutes with eyes alone, followed by 30 minutes with eyes and ears. Every
examination takes place in rooms the head has never lived in, from two starting directions, with learning switched
off.

## 3. What emerges

All numbers in this section are with the standard head of 2026-12-06 (section 2; section 7 says how it got there).
The measure: of the time a target is talking, the share with the gaze (neck plus eye) within 15 degrees of the
talking target's bearing. It is a measure of bearing: how far the gaze is from the talking target in height is given beside it.

**It learns its body.** After the eyes' life the eye's map asks for 0.67 to 0.74 of the right turn (born at 0.33)
and 0.91 to 0.98 by the end; its forward model predicts 0.93 to 0.96 of its own turns; the reflex holds 0.82 to 0.97
of the neck's turn (born at 0.33); the neck's gain settles at 1.02 to 1.03. Seven lives of seven.

**Sight teaches the ears, and the head orients by sound alone** (*Figure 3, `emergence/fig_dark.png`*).

| life | both senses | ears off | camera dark | control (dark, another room's sound) |
|---|---|---|---|---|
| 1 | 0.41 | 0.14 | 0.41 | 0.10 |
| 2 | 0.32 | 0.11 | 0.33 | 0.07 |
| 3 | 0.45 | 0.16 | 0.38 | 0.06 |
| 4 | 0.42 | 0.14 | 0.44 | 0.08 |
| 5 | 0.35 | 0.19 | 0.35 | 0.05 |
| 6 | 0.43 | 0.15 | 0.40 | 0.07 |
| 7 | 0.38 | 0.16 | 0.38 | 0.10 |

A newborn scores 0.07 to 0.14. With the camera dark the adult is on the talking target's bearing about four to seven times as
often as its control, on seven lives of seven (0.38 on average against 0.08). Sixteen more lives were then run with
nothing changed, so that the number does not rest on seven: six that go on to the swap below (camera dark / control:
0.38 / 0.06, 0.40 / 0.11, 0.39 / 0.07, 0.40 / 0.11, 0.39 / 0.06, 0.39 / 0.08) and ten on the lives of the size study
of section 5 (0.37 / 0.10, 0.38 / 0.08, 0.45 / 0.08, 0.14 / 0.09, 0.38 / 0.09, 0.40 / 0.08, 0.36 / 0.08, 0.37 / 0.08,
0.38 / 0.07, 0.39 / 0.07). Over the twenty-three lives the mean is 0.38 against 0.08, and twenty-two lives are between
0.33 and 0.45. One is not: at 0.14 it is hardly above its control, with its eye, its reflex and its neck calibrated as
well as any. Its ears learned poorly in their half hour (its map follows the place of a
sound at 0.44 where the others are at 0.58 to 0.75). No one room is at fault: run again from the same seed the life
ends at 0.32, with its half hour of ears spent in another life's room at 0.36, and another head learns in that same
room at 0.40; a seed names a life here and does not repeat it. The same head, living on in other rooms with its ears swapped,
is at 0.34 thirty minutes later and 0.38 after an hour, in the very examination where it had 0.14. A poor childhood,
not a poor head, and it is the one case in twenty-three. In height its gaze is 9 to 13 degrees from the
talking target: it is brought near level by its reflexes of posture and has no aim in height at a voice. Read directly, the
learned map points to the talking target's side in 0.71 to 0.89 of readings. Nothing in the head was told what a voice is or
where one was. Examined in the dark as its life with ears goes on (three lives, at ages fixed beforehand: 0, 2, 5, 10,
15, 20, 30, 45, 60, 90 and 120 minutes), the mean of the three runs 0.09, 0.17, 0.31, 0.31, 0.37, 0.39, 0.41, 0.44,
0.41, 0.42, 0.42: at chance at the start, most of it there by five minutes (0.30 to 0.32 in three of three), rising to
about 20 to 45 minutes and flat after.

**A sense taken away.** Cut the camera of an adult and it orients as well by ear (0.33 to 0.44) as with both
senses (0.32 to 0.45). Cut its ears and it falls to 0.11 to 0.19: in this room, orienting to a talking target is done by
ear, and sight's part was to teach the ear.

**A sense never had.** A head that lives its whole hour with the camera dark has ears and no teacher for them, and
no slip to calibrate its eye by. After that hour its eye's map still asks for a third of the turn (0.33) and its
reflex is at its inborn third (0.31 to 0.32); only its neck's gain, which is taught by the turn felt, is learned
(1.01 to 1.02). In the dark it is on a talking target 0.08, 0.09 and 0.08 of the talk time, exactly as with another room's
sound, and not one of its saccades is called by sound; with both senses switched on for the first time 0.09 to 0.17
(three lives). Sound alone, in this head, teaches nothing: what a sound *means* (a place to look) is given to it by
sight. And a head that lives its hour with eyes and no ears learns its body as any other, and has no map of sound when
its ears are switched on: in the dark 0.06, 0.09 and 0.12, the control's level, no saccade called by sound (three
lives). Nothing about where sounds are is inborn here beyond the empty map. Sight alone gives the body and no hearing;
hearing alone gives nothing; the two together give orienting by ear.

**A sense changed: the ears swapped** (*Figure 4, `emergence/fig_swap.png`*). Copies of the adult live on with the
wires of the two ears exchanged, and are examined in the dark at ages fixed beforehand.

| life | before | at once | 10 min | 30 min | 60 min | 120 min |
|---|---|---|---|---|---|---|
| 4 | 0.44 | 0.01 | 0.01 | 0.02 | 0.19 | 0.40 |
| 5 | 0.35 | 0.02 | 0.02 | 0.02 | 0.32 | 0.38 |
| 6 | 0.40 | 0.01 | 0.02 | 0.02 | 0.36 | 0.40 |
| 7 | 0.38 | 0.03 | 0.02 | 0.02 | 0.25 | 0.41 |

At once every head looks *away* from the talking target, below its own control (0.05 to 0.10): its map is the mirror of
the ears it now has, and it stays so through the 30-minute examination. At 60 minutes all four are on the way back
and at 120 all four are at their old level. Six more lives, run later with nothing changed, do the same: at once
0.01 to 0.03; at 60 minutes 0.29, 0.19, 0.21, 0.32, 0.32 and 0.02; at 120 minutes 0.36, 0.42, 0.39, 0.37, 0.37 and
0.38. Ten lives of ten are back between 0.36 and 0.42 two hours after the swap (0.39 on average, which is where the
same ten stood before it), and the slowest of them was still at 0.02 after one. Read directly, the map's agreement with the talking target's direction goes from
-0.55 to -0.74 at once to 0.02 to 0.37 at 60 minutes and 0.35 to 0.69 at 120: on this head the map is found between
the two, not only on one side or the other. This is the barn owl's prism experiment (Knudsen & Knudsen 1989), run on a head of 244 units. We
give the ages of the examinations and not a rate: simulated minutes are not an animal's time, and (section 7) the age
at which a given life is found readapted is that life's own chance. Copies of the four adults lived the same 120
minutes again with the rooms in the life's order, in the opposite order, and in one room never left: none is back at
30 minutes and all twelve runs are back at 120 (0.34 to 0.43), whatever the rooms; in between, when a head is found
back differs from run to run of the same adult in the same rooms. With the wires then put back, every one of the twelve looks
away from the talking target again at once (0.01 to 0.04) and still does 30 minutes later: the old map is not kept beside
the new one, it is written over.

**How fast it reacts.** The measure above is a share of time; this one is time itself. For each moment a target begins
to talk (about 190 in an examination), two times are read on four adults: to the first saccade the map calls, and to
the gaze being within 15 degrees of that target while it still talks. In the dark the first saccade comes at a
median of 0.15 seconds, which is the saccade's own latency and nothing more; the gaze is on the talking target at a median
of 1.05 to 1.25 seconds when it gets there, and it gets there for 0.57 to 0.76 of the talking targets it has to reach before
they stop (0.39 to 0.57 within two seconds), against 0.14 to 0.18 for the control that hears another room. With both
senses the times are the same within a fifth of a second. The classical controller of the comparison below, in the
same rooms and with its ideal body, moves first (0.05 to 0.10 seconds), arrives no sooner (0.95 to 1.20) and reaches
no more of the talking targets (0.49 to 0.64; 0.35 to 0.43 within two seconds). We had stated it would reach more. Where it
is ahead is in staying on the talking target once there. Steps here are 50 ms, and none of these is an animal's time.

**A body never met** (ten bodies, three lives each). Copies of the adult wake in a changed body and live on;
examined in the dark at once and 10, 30 and 60 minutes later. Before the change the three are at 0.35, 0.42 and 0.46
(mean 0.41).

| body | at once | 10 min | 30 min | 60 min |
|---|---|---|---|---|
| eye half as strong | 0.32 | 0.43 | 0.42 | 0.42 |
| eye half again as strong | 0.40 | 0.40 | 0.43 | 0.42 |
| neck half as strong | 0.34 | 0.43 | 0.44 | 0.43 |
| neck half again as strong | 0.42 | 0.44 | 0.42 | 0.41 |
| neck sluggish | 0.40 | 0.42 | 0.41 | 0.42 |
| neck three times heavier | 0.41 | 0.43 | 0.41 | 0.43 |
| orbit narrower | 0.38 | 0.38 | 0.37 | 0.39 |
| ears half again as far apart | 0.43 | 0.42 | 0.41 | 0.42 |
| a magnifying lens | 0.41 | 0.40 | 0.40 | 0.40 |
| one ear plugged | 0.08 | 0.16 | 0.20 | 0.26 |

(Mean of three lives.) Nine of the ten are absorbed. Only the weaker eye and the weaker neck cost anything at once,
and both are back by ten minutes in three lives of three; the narrower orbit stays 0.02 to 0.04 under. The plugged
ear is the one this head does not absorb in an hour: the plug takes it to its control's level and one life of three
is back by 60 minutes.

**One ear plugged, and what a second cue is for.** A plug that cuts one ear's level by 10 decibels leaves the time
between the ears untouched, so a head whose ears give timing as well has a cue left whole. The same lives were run
with ears that also give timing, in the code mammals use (32 coincidence cells beside the 32 cells of
level), each to 120 minutes with the plug, three lives each.

| ears | before | at once | 10 min | 30 min | 60 min | 120 min |
|---|---|---|---|---|---|---|
| levels alone | 0.38, 0.42, 0.46 | 0.10, 0.08, 0.07 | 0.14, 0.10, 0.18 | 0.11, 0.12, 0.13 | 0.12, 0.17, 0.38 | 0.18, 0.28, 0.41 |
| levels and timing | 0.37, 0.39, 0.48 | 0.13, 0.10, 0.07 | 0.23, 0.36, 0.40 | 0.32, 0.34, 0.41 | 0.34, 0.38, 0.44 | 0.37, 0.39, 0.45 |

We had stated that timing cells would soften the loss at once. They do not: at once both heads are at their
control's level. What the timing cells give is the way back: three lives of three, most of it within ten minutes,
against one of three in two hours without them. Over those two hours the share of the map's weight that rests on the
cells of level falls from 0.63-0.65 to 0.21-0.22: the map moves onto the cue the plug left whole. Silencing one set
of cells in copies of the same adults says why the loss at once is the same. Before the plug either set alone
orients (timing cells silenced: 0.35, 0.39, 0.46; cells of level silenced: 0.25, 0.28, 0.37; whole: 0.37, 0.39,
0.48). At once after the plug the head with its cells of level silenced is where it was before the plug (0.26, 0.28,
0.35), while the whole head is at its control's level (0.10, 0.09, 0.07): the timing cells still point right, and
(our reading) the head does not follow them because its map rests more on level. After 60 minutes with the plug the
whole head is back (0.34, 0.40, 0.44), its map's weight is on timing (0.72 to 0.86), and either set alone orients
again: with the timing cells silenced 0.24, 0.24, 0.40, with the cells of level silenced 0.26, 0.34, 0.39 (a random
half of all the cells silenced, as a control: 0.29, 0.33, 0.40). So two things happened in that hour: the map leaned
onto the cue left whole, and the cells of level were taught again under the plug. We had stated that silencing timing
would then cost more than silencing a random half in three adults of three; it does in two, and costs the same in
the third.

**Another renderer, and real rooms.** In the same room drawn by Isaac Sim: in the dark 0.37 against 0.10, 0.40 against 0.11
and 0.47 against 0.09, on three lives of three. In recordings of real rooms (40 lived in, 8 never met for the examinations): gaze on
the talking target's bearing with the camera dark **0.37 against 0.09 for the control, 0.37 against 0.11 and 0.16 against
0.09**, on three lives of three. The third is weak, and in that life the head with both senses (0.16) is under the
same life raised by sight alone (0.21), though its map of sound formed: its eight test recordings are the hard ones
of the set.

**An emergent reading: the head learns the geometry of its own neck.** A pan-tilt neck turns about the vertical, so
when the gaze points up or down, a turn of the neck shifts the picture by less: by the cosine of how high the gaze
points. If the reflex is allowed one strength per range of elevation (five sets of weights, born identical, taught by
the same slip), the sets come to these shares of the neck's turn, on three lives:

| gaze | 60 down | 30 down | level | 30 up | 60 up |
|---|---|---|---|---|---|
| life 1 | 0.42 | 0.93 | 0.99 | 0.93 | 0.38 |
| life 2 | 0.48 | 0.90 | 1.04 | 0.77 | 0.40 |
| life 3 | 0.40 | 0.85 | 1.12 | 0.77 | 0.44 |
| the cosine | 0.50 | 0.87 | 1.00 | 0.87 | 0.50 |

(*Figure 5, `emergence/fig_geometry.png`*.) Nobody told the head a cosine. On the head of draft 1 only the lower half
was learned (its gaze lived at the tilt's stop under a plain ceiling); kept near level by its reflexes of posture, it
learns both. This does not bring the gaze to the talking target more often: three lives with the sets read 0.40, 0.41 and
0.25 in the dark and three without, run beside them, 0.45, 0.39 and 0.39. So the sets stay an option, off in the
standard head, and we report them as a reading of what was learned, not as an improvement.

**Against typical controllers** (ten runs, each in the examination rooms of one of ten lives of the head). The same room, the same examinations and the same measure, for what an
engineer would put in the head's place. Each is *given* what the head has to learn: a body with the right gains and
a perfect reflex, and a way of telling where a sound is that is built or fitted from outside. (1) An oracle told the
talking target's true direction: the ceiling for this body in this room, where talking targets change, walk and stand behind the
head. (2) The classical controller: the delay between the microphones by generalised cross-correlation with phase
transform (Knapp & Carter 1976), turned into an angle with the known spacing of the microphones; no learning. (3) A linear map and (4) a
small network trained by backpropagation, both fitted with the simulator's true directions as labels, from the same
16 bands the head's direction cells get. Each is examined in the dark, with another room's sound, and with the ears
swapped, where none of them can do anything: nothing in them learns while they run. The oracle has the talking target in
its gaze 0.67 of the talk time on average (0.58 to 0.72): that is the ceiling. In the same ten sets of rooms the
classical controller reaches 0.45 (0.40 to 0.52), the network 0.43 (0.40 to 0.46), the linear map 0.41 (0.36 to
0.46), and this head 0.39 (0.35 to 0.44), with nothing told to it about its microphones and no label. Room for
room the classical controller is above the head in nine of the ten, by 0.06 on average and by under 0.10 in eight;
the linear map is above it in five. With the ears swapped every one of them looks away from the talking target (0.00 to
0.07) and stays so; this head is back at 0.36 to 0.42 by the 120-minute examination in ten of ten. In the rooms of
ten further lives (those of the size study, examined without the swap) the order is the same: the classical
controller 0.46, the network 0.41, the linear map 0.39, the head 0.36, or 0.39 without the life of the poor
childhood. In that life's rooms the controllers read 0.41, 0.34 and 0.34, within their range elsewhere: the
rooms are no harder to be examined in; the head that grew up beside them learned less (0.14). In an earlier
pairing on four adults, the classical controller with its ideal body reads 0.43, 0.39,
0.47 and 0.53 (mean 0.45) and the heads as they are 0.44, 0.33, 0.41 and 0.41 (mean 0.40): a gap of 0.06, under
0.10 in three of the four. The classical hearing driving the head's own learned body does no better than the head
(0.35, 0.31, 0.40, 0.41). We do not split the gap into a part for hearing and a part for the body: the reading that
would do so (the peak of the head's sound map driving the ideal body: 0.38, 0.32, 0.40, 0.25) is our read-out of the
map, not the head's use of it, and one adult of four reads far lower that way than as itself.

| system | given from outside | camera dark | control | ears swapped | after living with them |
|---|---|---|---|---|---|
| this head | the layout of section 2 | 0.39 (0.35-0.44) | 0.08 (0.05-0.11) | 0.02 (0.01-0.03) | 0.39 (0.36-0.42) by the 120-minute examination |
| oracle | the talking target's direction | 0.67 (0.58-0.72) | | | |
| cross-correlation + controller | microphone geometry, body's gains | 0.45 (0.40-0.52) | 0.09 (0.06-0.12) | 0.03 (0.01-0.07) | cannot change |
| linear map with labels | labels, body's gains | 0.41 (0.36-0.46) | 0.08 (0.05-0.12) | 0.03 (0.01-0.04) | needs new labels |
| network (backprop) with labels | labels, body's gains | 0.43 (0.40-0.46) | 0.08 (0.04-0.12) | 0.01 (0.00-0.02) | needs new labels |

Mean and range over the same ten sets of examination rooms (the head's ten lives with swapped ears and the
controllers run with those lives' seeds).

**Beside published systems.** Most published work reports an error in degrees toward a still or single source, not
time on a talking target among several targets that walk, so the contrast is of kind (what is given, what adapts) more than
of number (docs/RESEARCH_ORIENTING_BASELINES.md has the survey and marks what was read at the source).

| kind of system | needs labels | needs reward | adapts while it runs | reported |
|---|---|---|---|---|
| engineered localisation and tracking (LOCATA challenge, real room; Evers et al. 2020) | no | no | no | mean azimuth error 7-16 degrees with a binaural array, 0.7-9 with 12 microphones |
| network on binaural cues plus a head turn (Ma, May & Brown 2017) | yes | no | no | 95-96% of sources within 5 degrees; 1-3 sound sources, through impulse responses measured in real rooms |
| deep networks on the real-room recordings we also use (DCASE 2023 task 3, STARSS23) | yes | no | no | localisation error 20.5 degrees (audio-only baseline), 11-13 (best audio-only and audiovisual entries); F-score at 20 degrees 29% and 63-64% |
| reinforcement learning of gaze (Lathuilière et al. 2019) | no | yes (faces in view, more when a speaker is among them) | not tested | in simulation 48% above one hand-made policy on its reward (21% above the best; 11% on recorded data), about 150,000 steps |
| a sound-to-movement map taught by a face detector on a humanoid head (Hörnstein et al. 2006) | labels first, then sight as teacher | no | small changes claimed; no swap tested | under 1 to 6 degrees |
| a model of the owl's tectum on a real pan head, camera and two microphones (Rucci, Edelman & Wray 1999) | no | a scalar "value" signal | yes: a shifted image, a changed motor gain | 1.5-2.2 degrees to static sound sources, after about 15,000 targets |
| this head | no | no | yes: swapped ears, a plugged ear, changed bodies | gaze on the talking target's bearing 0.33-0.44 of talk time in the dark, three targets walking |

The closest relative is the owl model of Rucci and colleagues: the same ingredients (a camera, two microphones, a
map aligned by sight) on a real pan head, and it recovers from a shifted image and a changed motor. It differs in
what teaches: there a value signal, released when a target is foveated, gates the learning (without it their simulated owl
does not adapt to a shifted image: Rucci, Tononi & Edelman 1997), and the targets are still lamps with loudspeakers. Here the sound map is written by plain
coincidence of sound with seen change, with no value signal, among targets that walk and take turns. We found no
earlier report of a robot or model readapting after its two microphones are swapped (the owl models shift the
image), and none of time on a talking target in the dark among several targets.

**Beside animals and humans.** Here the head is *more* plastic than what it is modelled on, and that is a limit, not
a boast. Owls shift their map over weeks (the tectum's tuning moves about a microsecond a day: Brainard & Knudsen
1998) and adults hardly at all (Knudsen & Knudsen 1990). Humans who wear their ears swapped for days to weeks mostly go on hearing unseen
sounds reversed (Young 1928; Willey, Inglis & Pearce 1937; Aoyama & Kuriki 2017), though with active head movement
and feedback most find them within one session of about 90 minutes, except at the far sides (Bermejo et al. 2020). The gaze-stabilising reflex in humans changes by a
quarter of its gain in 16 minutes of reversed vision, falls to a quarter of normal in a week of reversing prisms,
and comes near to reversing only after two weeks (Gonshor & Melvill Jones 1976a, b); ours can be
unlearned in 20 seconds (section 7). A life here is an hour and must learn everything in it, so every rate is set
fast; rates that fall with age are what biology does and what this head does not yet do.

## 4. Does it generalise?

Against the three conditions of section 1:

| condition | what was measured | holds? |
|---|---|---|
| absent in controls | newborn 0.07-0.14; another room's sound 0.05-0.11; ears off 0.11-0.19 | yes, twenty-two lives of twenty-three (one poor childhood, mended by living on) |
| grows with no signal that names it | maps and gaze from birth to adult; no label, no reward | yes |
| rooms, targets and voices never met | every examination is in rooms never lived in | yes |
| a sense removed | camera dark: as good as both senses | yes |
| a sense changed | ears swapped: back by the 120-minute examination, ten of ten | yes |
| a sense never had | raised blind, raised deaf | as expected with one sense missing from birth: raised blind, only the neck's gain is learned; raised deaf, the body and no map of sound (three lives of three each) |
| the body changed | ten bodies never met | nine of ten, three lives each; one ear plugged is absorbed only with timing cells (three of three, against one of three with levels alone) |
| another renderer | Isaac Sim | three lives of three (0.37, 0.40, 0.47 against 0.09-0.11) |
| the real world | recordings of real rooms; then a real pan-tilt neck with a camera and two microphones | recordings: three lives of three above their control (0.37, 0.37, 0.16 against 0.09-0.11), the third weakly; the robot is next |

What this is not: the strategy of orienting (a map, competition, saccades, sight teaching sound) is designed, after
the superior colliculus, and so are the reflexes of posture and the remapping of sound by the eye's place. What
emerges is the calibration inside it and the use of a sense that was never rewarded. And the behaviour is modest: the
gaze is on a talking target's bearing a little under two fifths of the time, where an oracle with this body reaches two
thirds.

## 5. How large does it have to be?

The head above has 244 units. To find where the ability first appears, the same head is born at other sizes (the
map's sites and the ears' direction cells scaled together; everything else as it is) and lives the same life: ten lives a size for the seven sizes
from 64 to 756 units (the same ten lives at every size, the standard head among them), three for the rest:

| sites | direction cells | units | learned connections | camera dark: mean (range) / control (range) | lives above twice their own control |
|---|---|---|---|---|---|
| 8 (4 x 2) | 4 | 64 | 80 | 0.10 (0.07-0.13) / 0.08 (0.04-0.14) | 2 of 10 (their controls 0.04 and 0.05) |
| 24 (6 x 4) | 8 | 84 | 172 | 0.29 (0.05-0.42) / 0.09 (0.07-0.11) | 9 of 10 |
| 40 (8 x 5) | 16 | 108 | 356 | 0.33 (0.21-0.41) / 0.09 (0.06-0.10) | 10 of 10 |
| 96 (12 x 8) | 24 | 172 | 756 | 0.35 (0.13-0.43) / 0.09 (0.07-0.11) | 9 of 10 |
| 160 (16 x 10) | 32 | 244 | 1,316 | 0.36 (0.14-0.45) / 0.08 (0.07-0.10) | 9 of 10 |
| 360 (24 x 15) | 48 | 460 | 2,916 | 0.37 (0.16-0.45) / 0.08 (0.07-0.11) | 10 of 10 |
| 640 (32 x 20) | 64 | 756 | 5,156 | 0.37 (0.17-0.47) / 0.08 (0.06-0.10) | 10 of 10 |
| 2,560 (64 x 40) | 128 | 2,740 | 20,388 | 0.12 / 0.09, 0.14 / 0.12, 0.16 / 0.09 (three lives) | 0 of 3 |
| 5,760 (96 x 60) | 192 | 6,004 | 45,924 | 0.14 / 0.11, 0.15 / 0.09, 0.17 / 0.08 (three lives) | 0 of 3 |
| 8 (4 x 2) | 16 | 76 | 164 | 0.07 / 0.09, 0.13 / 0.08, 0.12 / 0.12 | 0 of 3 |
| 40 (8 x 5) | 4 | 96 | 176 | 0.16 / 0.09, 0.07 / 0.08, 0.29 / 0.09 | 1 of 3, 1 weakly |
| 24 (6 x 4) | 16 | 92 | 260 | 0.34 / 0.09, 0.24 / 0.08, 0.37 / 0.07 | 3 of 3 |
| 40 (8 x 5) | 8 | 100 | 236 | 0.29 / 0.08, 0.33 / 0.09, 0.38 / 0.10 | 3 of 3 |

(*Figure 6, `emergence/fig_size.png`*.) With 64 units the head does not come to look at a talking target: in the dark all
ten lives are at 0.13 or under, the control's level. With 84 it does, in nine lives of ten (0.29 on average); with
108 it is at 0.33, and from 172 units to 756 the level is the same (0.35 to 0.37; the standard head, on these same
ten lives, 0.36). So in this room the ability comes in between 64 and 84 units, is nearly whole at 108 and whole by
172; above that, size adds nothing here. (With three lives a size we had first written that it was whole by 108,
at 0.39; seven more lives a size put 108 a little under and showed how far one life can lie from another: at every
size from 84 up one life of the ten is low, at five sizes the same one, the poor childhood of section 3.) And with
2,740 and with 6,004 units the head is at its control again, on three lives of three each. We had stated it would be level with the smaller
heads; on the head of draft 1 it was. Its hour ends with its eye half calibrated (its map asks for 0.49 to 0.51 of
the turn) and yet that is not what holds it: the classical controller's hearing driving this head's own learned body
reads 0.32, 0.32 and 0.42 in the dark, while its own hearing reads 0.12 to 0.16 on any body. What is unfinished after
the hour is its map of sound: 119 columns of bearing for 128 cells to be taught in the same thirty minutes. The same three heads, living on, read 0.24, 0.11 and 0.41 after 30 minutes more,
0.49, 0.33 and 0.44 after an hour more and 0.47, 0.37 and 0.44 after two (their control 0.08 to 0.09): what was
short is the hour, not the head. We had stated that more life alone would not finish it. The three heads of 6,004
units, living on in the same way, read 0.07, 0.08 and 0.45 after an hour more, 0.10, 0.17 and 0.46 after two, and
**0.36, 0.44 and 0.47 after four** (controls 0.09 and 0.10), with the eye's map at 0.65 to 0.70 and still rising: five
hours into its life the largest head orients as the standard head does after one. A larger head needs a longer
childhood (here about three hours against one at 2,740 units and five at 6,004), and given the same one it is the
worse head. Two things grow
together between 64 and 108, the map's grain and the ears' direction cells. Varied one at a time (the last four
rows), they fail in different ways. A coarse map (4 x 2) does not turn to sound whatever its ears: with 16 direction
cells it is at its control as with 4, and it makes almost no saccades called by sound (0.03 to 0.29 a second, where
the others make 1.5). A fine enough map with few direction cells (8 x 5 with 4) turns as often as any head (1.4 to
1.6 saccades a second) and lands on the talking target by the life: it turns without aim. One caution on the coarse map: a
site of a 4 x 2 map is 28 degrees wide, wider than the 15 degrees the measure allows, so the measure itself is hard
on it. (These four rows and the two largest sizes are three lives each, one examination a life: an order, not a law. We had
stated beforehand that the coarse map with 16 cells would do better than with 4; it did not.) Two cautions about reading this against Figure 1. First, the
animals that show sound-guided orienting with recalibration have 10^5 to 10^9 neurons, most of them doing other
things; the comparison says how little the ability itself needs here, not how small an owl could be. Second, a
larger head is not a better one unless something asks for the size: the ladder's next stages are where size should
begin to matter, and saying at which size each ability appears is the purpose of the whole project.

## 6. What each knob does

A learner like this has a handful of knobs, and a paper about one stage owes the reader what each of them does there,
the ones that do nothing included. Size has its own section (5). The others, each read with lives run side by side:

**Time.** *The length of a life*: most of the ability is there within five minutes of the ears' life and all of it
by 20 to 45 (section 3); a head sixteen times larger needs about three hours for the same (section 5). *After a
change*: with the ears swapped none is back at 30 minutes and all are at 120; with one ear plugged and timing cells,
most is back in ten minutes; a weaker eye or neck is absorbed in ten. *What is kept*: nothing of an old map (wires
put back: the gaze goes the other way at once and still thirty minutes later). *Reaction*: 0.15 seconds to the first
saccade, about a second to the talking target (section 3).

**Depth.** We grew a second route from the ears to the map, through 64 units between, with more connections than
would be used and a rule that removes what is not: three lives with it beside three without. The longer route was
thinned (an eighth to a quarter of its synapses onto the map removed in the life) and it cost: 0.33 on the
talking target in the dark against 0.40 without it, each life under its pair. In the adults grown with it the gaze was
higher, on average, the less the route's synapses weighed (0.37 with the route out, 0.33 as grown, 0.31 at
twice its weight; out above doubled in three of three). The route is not empty: with the direct
route cut these adults still orient at 0.17 to 0.20, twice their controls. It is a second, poorer copy of what
the direct route already says, and adding a poorer copy costs. (On the head of draft 1, whose sound map was where
the eye looks, the units between told the sound's place at chance, and the route cost as much.) Here there is nothing more in these ears for a second stage to
read, and a relay can only lose. The one job here that a single stage cannot do (reading a sound's place through
where the eye is) was not learned in a life by coincidence, which is why that remapping is given (section 2). In a
worm, a fly and a fish larva most of the stages are laid out by development: the worm's connections that are
present in every animal from birth to adulthood carry about 72% of its synapses (Witvliet et al. 2021), and a larva that has never met
prey hunts, experience changing how often it begins a capture and not the tectum's map of where the prey is
(Oldfield et al. 2020). Learning sits at few synapses and needs a signal besides the coincidence: dopamine at the
output synapses of the fly's Kenyon cells, compartment by compartment (Hige et al. 2015), on an expansion whose
inputs are wired apparently at random (Caron et al. 2013); insulin, monoamines and peptides in the worm (Sasakura
& Mori 2013). That is the form depth will take at the next stage of the ladder, where a body that advances needs stages between
the map and its movement. Depth is kept as a knob that does nothing yet.

**Pain.** The neck carries a body. Each of its two motors has metabolites that build with effort, heat in its
core and housing as a servo's motor has, and motor units that tire (Xia & Frey Law 2008); the head feels these by
four separate channels, as the body's own afferents are kept apart (Craig 2002): effort, fatigue, an ache from the
metabolites, and heat. The ache and the heat are aversive from birth. In these lives the body is felt and does not
yet act on the motors (a hot motor's shutdown and a tired motor's weakening are built and left off).
(*Figure 7, `emergence/fig_pain.png`*.) Left as it is, the neck begins to follow the eye when the eye rests 15
degrees out. If that range is learned from the joint's fatigue, it runs out to 23 to 24 degrees (the eye does more of
the work), the neck is fatigued 0.015 of the time against 0.13, and the gaze is on the talking target as often (0.39 against
0.41 in the dark; three lives each, side by side). A felt cost changes how the body is used at no cost in the
ability. Not shown yet: that the head learns what fatigue means. On an earlier head, a critic and an actor taught
by these channels kept the neck fatigued less often than an innate brake alone, but controls fed the same afferents
replayed, or yoked to the learner's, did as well: the brake and the time course of the motors' vigour explain it.

**Reward and need.** The same head in a room of prey that move in bouts, half of them buzzing, where holding a prey
in the fovea for a second catches it: 1.4 to 2.6 caught a minute with both senses, 1.1 to 1.6 with the ears off, 0.8
to 0.9 with the camera dark, 0.25 to 0.31 for the control (three lives). With a store that prey fill and living
empties, and a need cell that reads it, the head that must hold fast prey runs empty and the head that strikes stays
full; with hunger the eye's range ends short of its stop where prey are hard to hold (16.7 to 21.5 degrees
against 24) and not elsewhere. What reward does not yet do here is
teach how much a sense is worth. Put among prey whose buzz comes from somewhere else, the head follows the lying
sound for the whole hour and catches 0.4 to 0.8 a minute where with its ears off it catches 1.1 to 1.6 (three
adults of three). Three rules for a learned worth, taught by what the eye finds or by prey eaten, were tried, and
none frees the head from the liar within the hour (the last, read with examinations of an hour, frees one adult of
three): in a room this full a prey is often caught soon after a call whether the call was true or not, and a judge
of that kind rates a lying sound (0.10 to 0.15) almost as an honest one (0.11 to 0.22). They are kept as options. One
mechanism of this family does its job: at dusk, when a noisy picture drowned the ears' call and the head caught more
with its camera dark than with poor sight, a floor that takes sight's own noise out before the senses meet brings the
catch back to the dark's level in two hunters of three, with nothing changed in full light or among targets (three lives each). A
second guards what was already learned: an hour of dusk wears down the eye's model of its own movements (from 0.93
to 0.69, 0.75 and 0.80), because a noisy picture teaches less while forgetting goes on as before; with the lesson
and the forgetting both gated by the picture's quality the model is kept (0.92, 0.91, 0.92), and among targets
nothing is lost (0.40 against 0.37 in the dark, three lives each).

**The units.** A unit here is one number every 50 ms that stands for the activity of a small population. It has no
spikes, no dendrites and no chemistry of its own; there are six kinds, alike within a kind. A neuron of *C. elegans*
is one of 302 in the hermaphrodite (Cook et al. 2019), each one its own; those recorded signal in graded potentials with no sodium
spikes (Goodman et al. 1998), some fire calcium spikes (Liu et al. 2018), and signals also travel by peptides
outside the synapses, so that the wiring alone does not tell what one neuron does to another (Randi et al. 2023). A
fly's is one of 139,255 (Dorkenwald et al. 2024) in about 8,400 types (Schlegel et al. 2024). Counting 244 units
against 302 neurons is generous to the units.

## 7. What went wrong, and how we found it

A learned system that mostly works hides its faults well. These were found by keeping every step of a life and
asking, for each learned number, who taught it.

1. **The teacher was not what its name said.** The "motion detectors" that teach each head what its own movement
   does to its view compared three points and answered on a still picture, as much as a 0.6-degree turn gives.
   Rebuilt as mirrored correlators they answer exactly zero when nothing moves. This fault was under every earlier
   result of the project's orienting work.
2. **One life in six was lost, and the first mend only moved the loss.** Born with a weak reflex instead of none,
   the lost life lived and two others were lost. Read step by step, all three went the same way: the head looked up
   to the end of its tilt, where (a) a turn shifts the picture by half as much, so one strength of reflex cannot be
   right, and (b) the ceiling is plain, so the teacher reads "no shift"; the reflex was unlearned in 20 seconds; and
   a neck movement ended only when the reflex had brought the eye back. Mended by a sense (the neck feels its turn,
   so a movement ends where it was planned) and by removing an inconsistency (the eye makes its spontaneous
   movements while the neck turns). A real pan-tilt neck under a real ceiling has the same geometry.
3. **A seed is not a life.** The same seed, code and settings give the same head at birth and different lives:
   the GPU's renderer draws the same state differently on 0.7% of steps (a few pixels, one grey level, at a small
   moving shape), and a life amplifies it. The same seed run three times gives 0.26 to 0.31 in the dark: as wide as
   different seeds. So we report lives, not seeds, and we do not judge a change by "that seed lived this time".
4. **A test that does not depend on luck** (*Figure 8, `emergence/fig_escape.png`*). Every head is *put* into the
   state that trapped lives (tilt at its stop, eye at its orbit's corner, reflex nil) and read: 1 of 6 leaves it
   with the head as it was, 2 of 6 with the felt turn, 6 of 6 with the eye free (in 6 to 66 seconds, the reflex
   learned again).

What the mends bought is that no life is lost. They did not buy a higher share of time on the talking target (0.29 against
0.33 in the five good lives before).

**What was given afterwards, and said so.** The head of this draft differs from the head those mends were made on in
four ways, all stated in section 2. A saccade is called by activity gathered at a site over a few steps, not by one
step's winner. The sound's map is kept in the head's coordinates, its shift by the eye's place laid out as a
primate's is and not learned. Each site of the eye's map reads its patch at nine points instead of one (the bearing
among targets unchanged in paired lives). And two reflexes of posture bring the tilt back to level and a saccade with
no reason to go up or down to the orbit's middle: with them the gaze's height error among targets falls from 21-50
degrees to 8-14 with the bearing unchanged in paired lives, and the trapping state of item 2 has a given way out: put
there, every head leaves the stop in 1.6 seconds and is never at it again, and its reflex, set to nil, is back at
0.70 to 0.99 of the turn after eight minutes (six of six). The level in the dark went from 0.29 to 0.38 with the
first two. We count them as gifts, not as findings.

## 8. Limits

- One simulated room of one shape; three lives in recordings of real rooms, one of them weak; the real robot is not
  yet in the claims.
- The measure is of bearing. In height the gaze is 9 to 13 degrees from the talking target in the dark: the head is brought
  near level by reflex and has no aim in height at a voice.
- The remapping of sound by the eye's place, the reflexes of posture and the way out of the trapping state are given.
- A plugged ear is not absorbed with levels alone; with timing cells it is, and those are not part of the standard
  head.
- The reflex is one strength by default and is pulled by the head's pose.
- The teacher cannot tell "nothing to see" from "nothing moved".
- The fixation zone compares two sums that fall together when nothing is seen, so it can go on holding the gaze
  with nothing in it. In this room something always moves and it does not show; among prey it held a gaze on
  nothing for up to twenty seconds. A floor under the hold (the zone holds only while it is itself active) ends
  that and changes none of the numbers here: in the dark 0.39 on ten lives with it against 0.38 on five run
  beside them without, the control, the reflex and the eye's map alike. The lives of this paper were run
  without it; the swap was not run with it.
- Times of readaptation are ages of examinations, not rates, and are not an animal's times.
- The orienting strategy is designed; the claim is about what calibrates and generalises inside it.
- Lives are an hour or two of simulated time. Nothing here says what a month would do.

## 9. Next

The next stage is a body that advances and hunts: first one that moves in bouts, as a fish larva does when it lines
itself up with its prey by small turns and short slow swims (Budick & O'Malley 2000), then one
that walks, with the stages
between the map and its movement laid out as a larva's are and learning at their last synapses. On the way to it: a
childhood long enough for the large heads; a head that weighs its senses; a teacher that a noisy picture does not
fool; and the real neck (two servos, a camera, two microphones), where the pictures are not drawn by us. We have also made advances on a later stage,
language (hearing and speaking), which will be reported on their own.

## Statement on the use of AI

This work was done by its authors with AI assistants, and much of it by the assistants. Claude (Anthropic; the models Claude
Fable 5.2 and Claude Opus 5.5, through Claude Code) wrote the model's code, designed and ran the experiments under
rules the first author set, read the results, kept the dated record and wrote this text; it stated what it expected
before each set of lives was run and kept the statements that failed. Its search agents found and opened the
literature cited here and checked each citation against its source; the record of that check, with links, is in
the repository. The first author set the questions and the constraints (nothing is to learn by backpropagation, labels
or reward for the ability measured; what is built must come from an animal's circuit; no rule fitted to a
behaviour) and chose the direction at each turn; the authors are responsible for the claims. A second assistant (Codex,
OpenAI) is asked to review the draft. Every number comes from a run recorded in docs/EXPERIMENT_ORIENTING.md and
docs/PAPER_DATA_V2.md.

## Code and data

Code: this repository (organic/gaze_head.py, organic/orient.py, organic/sim_room.py, organic/isaac_room.py;
experiments/orient_gaze.py and its companions). The voices and the real-room recordings are not in the repository.

## References

Each was checked against its source on 2026-12-09; the record, with links, is docs/paper/REFERENCES_CHECKED.md.

Aoyama & Kuriki 2017, Biomed Eng Lett 7:205 (ears swapped for four weeks). Azevedo et al. 2009, J Comp Neurol 513:532 (human neuron
count). Bermejo et al. 2020, Sci Rep 10:4562 (reversed hearing relearned with active movement). Brainard & Knudsen 1998, J Neurosci 18:3929 (the owl's
tectum shifts a microsecond a day). Budick & O'Malley 2000, J Exp Biol 203:2565 (the larval zebrafish's swimming, turning and prey capture). Burr, Morrone & Ross 1994, Nature 371:511 (saccadic suppression). Caron, Ruta, Abbott & Axel 2013, Nature 497:113 (random convergence of inputs in the fly's mushroom body).
 Cook et al. 2019, Nature 571:63 (the connectomes of both sexes of *C. elegans*). Craig 2002, Nat Rev Neurosci 3:655 (the body's own afferents, kept apart by kind). DCASE 2023 Task 3 results (dcase.community/challenge2023); Shimada et al. 2023, NeurIPS Datasets and Benchmarks, arXiv:2306.09126 (STARSS23). Dean, Porrill & Stone
2002, Proc R Soc B 269:1895 (decorrelation control). Dorkenwald et al. 2024, Nature 634:124 (the wiring diagram of an adult fly's brain). Evers et al. 2020,
IEEE/ACM TASLP 28:1620 (the LOCATA challenge). Gonshor & Melvill Jones 1976a, b, J Physiol 256:361, 381 (the reflex under
reversed vision). Goodman, Hall, Avery & Lockery 1998, Neuron 20:763 (graded signals in the neurons of *C. elegans*). Hassenstein & Reichardt 1956, Z Naturforsch B 11:513 (the correlation detector). Hige, Aso, Modi, Rubin & Turner 2015, Neuron 88:985 (plasticity gated by dopamine at the Kenyon cells' output synapses). von Holst & Mittelstaedt 1950,
Naturwissenschaften 37:464 (reafference). Hörnstein, Lopes, Santos-Victor & Lacerda 2006, IROS, 1170-1176 (an audio-motor map learned with labels, then updated by vision). Jardim-Messeder et al. 2017, Front Neuroanat 11:118 (neuron counts in carnivores; one cat, olfactory bulb excluded). Jay &
Sparks 1984, Nature 309:345 (auditory fields move with the eyes). Knapp & Carter 1976, IEEE Trans Acoust Speech Signal Process 24:320 (generalised cross-correlation). Knudsen &
Knudsen 1989, J Neurosci 9:3306; 1990, J Neurosci 10:222 (sound localisation recalibrated by sight in young owls). Knudsen & Konishi 1978, Science 200:795 (the owl's neural map of auditory space); 1979, J Comp Physiol 133:13 (the cues of sound localisation). Lathuilière
et al. 2019, Pattern Recognit Lett 118:61 (gaze control by reinforcement). Lee, Rohrer & Sparks 1988, Nature 332:357 (the saccade as the average of the colliculus's active population). Liu, Kidd, Dobosiewicz & Bargmann 2018, Cell 175:57 (calcium action potentials in a neuron of *C. elegans*). Ma, May & Brown 2017, IEEE/ACM TASLP
25:2444. Miles & Lisberger 1981, Annu Rev Neurosci 4:273 (plasticity of the vestibulo-ocular reflex). Munoz & Wurtz 1995, J Neurophysiol 73:2313 (the colliculus's burst and build-up cells). Oldfield et al. 2020, eLife 9:e56619 (experience and prey capture in the larval zebrafish). Olkowicz et al. 2016, PNAS 113:7255 (bird neuron
counts). Payne 1971, J Exp Biol 54:535 (the barn owl locates prey by sound in the dark). Randi, Sharma, Dvali & Leifer 2023, Nature 623:406 (how signals travel between the neurons of *C. elegans*). Rucci, Tononi & Edelman 1997, J Neurosci 17:334; Rucci, Edelman & Wray 1999, IEEE Trans Robot Autom 15:96
(the owl's map aligned by value-dependent learning, in simulation and on a robot). Sasakura & Mori 2013, Curr Opin Neurobiol 23:92 (learning and memory in *C. elegans*). Schlegel et al. 2024, Nature 634:139 (the cell types of the fly's brain). Sperry 1944, J Neurophysiol 7:57 (the frog's rotated eye). Stein & Meredith 1993, MIT Press (the merging of the senses). White et al. 1986, Phil Trans R Soc Lond B 314:1 (*C. elegans*). Willey, Inglis & Pearce 1937, J Exp Psychol 20:114 (hearing with the ears reversed). Witvliet et al. 2021, Nature 596:257 (the
worm's brain wired across development, eight animals). Xia & Frey Law 2008, J Biomech 41:3046 (a three-compartment model of muscle fatigue). Young 1928, J Exp Psychol 11:399 (hearing with the ears reversed). The chart's sources are in docs/RESEARCH_SCALE_CAPABILITIES.md.
