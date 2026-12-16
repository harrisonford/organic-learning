# Small Emergent Intelligence through Organic Learning

## Abstract

The strongest AI models today use the same training paradigms which result in very optimized models for a narrow
scope, but real brains achieve a much wider scope of possibilities by learning differently: biological neurons and
architectures use local rules and just by living their skills emerge, for example, nothing rewards a newborn directly
for calibrating its eyes yet we achieve it. In this paper we explore if this concept of emergent capabilities is what
allows an architecture to improve generalization without the need to patch it out, and at what scale can we expect
said emergence. We build a learner from the parts of a nervous system (local rules only: no backpropagation, no
labels, no reward for the ability) and raise its size systematically. The first stage that pertains to this experiment
is a simple head with a camera, two microphones, an eye that jumps and a slow neck, born with movements only a third
as strong as they should be, living in a simulated room where three targets walk and talk. After one hour of life,
with its camera dark (hearing alone), it turns its gaze to whoever is making sound (its gaze is on the talking target
0.38 of the time, over 23 lives; 0.08 for a control; 0.45 for a classical controller). If we swap its ears it looks
the wrong way; two hours later it is back to normal in ten lives out of ten, where a classical controller never
recovers unless it’s patched in advance to expect this possibility. The ability to orient by ear appears between 64
and 84 units, and it holds in many different sense-sabotage configurations.

## 1. The idea: abilities that emerge with size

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
| the neck | it follows the eye when the eye rests far from the centre; it senses how far it has turned, and how its two motors fare (effort, fatigue, ache, heat) | its gain, by comparing the turn it senses with the command it sent; and how far the eye goes alone before the neck follows, from the fatigue and ache of its own joint |
| posture | two reflexes: the neck's tilt returns to level, and a saccade with no reason to move vertically goes to mid-height in the orbit | nothing |
| the ears | 32 direction cells, each a random mixture of the level differences in 16 frequency bands, tuned to nothing; an empty map of 30 bearings around the head; the shift between that map and the eye's map according to the eye's position in its orbit | which cells stand for which bearing, from what the eye sees changing while a sound is heard |

Three of these are simply given, and we say so: the posture reflexes, the shift of the sound map with eye position (in
a primate's colliculus the sound map also shifts with the eyes; here that shift is built in, not learned), and the
rule that triggers a saccade. The first three learned parts are taught by a motion signal from pairs of mirrored
correlators (Hassenstein and Reichardt's detector), which outputs exactly zero on a still image. That property cost us
a night of work; see section 7.

**Its size.** The head has 160 sites, 32 direction cells, 32 ear channels and 20 motor and model units: 244 units in
total, with 1,316 learned connections (320 from the map's sites to the eye's command, 960 from the direction cells to
the sound map, 36 in the reflex, the eye's model and the neck, and the one number of the range). A unit here is a rate unit, not a neuron; it
stands for many neurons. Counted this way, the head sits below *C. elegans* in Figure 1.

### The units and their dynamics

*Figure 2 shows the whole head.* Everything runs in steps of 50 ms. There are six
kinds of unit. Each is a rate unit (a number that stands for the activity of a small population of neurons). Below we
describe what each kind computes in one step.

<!-- figure goes here: `emergence/fig_architecture.png` -->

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

**The neck and the reflex.** When the eye rests farther from the centre of its orbit than a set range, the neck turns
toward where the eye is looking. The range is 15 degrees at birth, and the head learns it from what its neck feels
(the rules below; section 6, pain). Its command is the eye's position times the neck's learned gain, updated at every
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
| the range `r` the eye covers alone (one number) | at every step, `r <- r + 3 degrees a minute x (n - e)`, kept between 5 degrees and 2 degrees short of the orbit's end; `n` counts the pan motor's afferents over their thresholds (fatigue over a half; any ache), `e` is 1 while the eye is held within 2 degrees of the orbit's end | the neck's own fatigue and ache, against the eye's strain at the end of its orbit |
| the sound map `A` (32 x 30) | while the eye is at rest, one location in view stands out, and a sound is heard: `A <- A + 0.02 x s v' - 0.0005 x A`, where `s` is the direction cells' activity and `v` the bearing of the sharpened locus, written into the head's columns according to where the eye was when it saw it | what the eye sees changing while a sound is heard |

The first and third rows put old ideas to work. One is the copy of a motor command that predicts what the movement
will do to the senses (von Holst & Mittelstaedt 1950). The other is a gaze-stabilising reflex taught by the slip that
its own command leaves (Miles & Lisberger 1981), written as a rule that removes whatever the command still has in
common with the slip (Dean, Porrill & Stone 2002).

Two things follow from the sound map's row. First, the ears are taught only when a sound coincides with something seen, so a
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

The standard head feels its neck's joint and learns from it how far the eye goes alone (section 2). The first table
below, and the ten further lives of the ear swap, come from that head. The other numbers of this section, and those of
sections 5 and 6, were measured on the same head with the range held at 15 degrees (the standard head until
2026-12-12; section 7 describes how we arrived at it). Where both heads lived the same lives they score alike (section
6, pain), the real rooms and the sizes up to 756 units have been run again on the head that learns its range (below), and adults of this head have been carried from one renderer to the other. The measure is the share of the time a target is talking during which the gaze (neck plus eye) is within 15
degrees of the talking target's bearing. This measure covers bearing only. We report separately how far the gaze is
from the talking target in height.

**The head learns its body.** After the part of the life lived with eyes alone, the eye's map commands 0.67 to 0.74 of
the correct turn (it starts at 0.33 at birth), and 0.91 to 0.98 by the end of the life. The eye's forward model
predicts 0.93 to 0.96 of its own turns. The reflex compensates for 0.82 to 0.97 of the neck's turn (it starts at 0.33
at birth). The neck's gain settles at 1.02 to 1.03. This holds in all seven lives.

**Sight teaches the ears, and the head orients by sound alone** (*Figure 3*).

| life | both senses | ears off | camera dark | control (dark, another room's sound) |
|---|---|---|---|---|
| 1 | 0.39 | 0.15 | 0.36 | 0.06 |
| 2 | 0.40 | 0.14 | 0.37 | 0.05 |
| 3 | 0.46 | 0.17 | 0.45 | 0.06 |
| 4 | 0.47 | 0.15 | 0.43 | 0.08 |
| 5 | 0.41 | 0.18 | 0.37 | 0.10 |
| 6 | 0.42 | 0.19 | 0.39 | 0.09 |
| 7 | 0.42 | 0.18 | 0.42 | 0.09 |
| 8 | 0.39 | 0.16 | 0.37 | 0.07 |
| 9 | 0.29 | 0.13 | 0.32 | 0.07 |
| 10 | 0.41 | 0.19 | 0.40 | 0.09 |

Ten lives of the standard head. At birth these heads score 0.09 to 0.17 with both senses. After the hour, with the
camera dark, each is on the talking target's bearing about four to seven times as often as its control (0.39 on
average against 0.08). The range the eye covers alone ends at 24 degrees in every life, which is as far as the rule
lets it go: in this room the neck's cost outweighs the eye's. The neck is fatigued 0.11 of the time or less in
every life, and under 0.05 in five.

<!-- figure goes here: `emergence/fig_dark.png` -->

The same head with its range held at 15 degrees, seven lives:

| life | both senses | ears off | camera dark | control (dark, another room's sound) |
|---|---|---|---|---|
| 1 | 0.41 | 0.14 | 0.41 | 0.10 |
| 2 | 0.32 | 0.11 | 0.33 | 0.07 |
| 3 | 0.45 | 0.16 | 0.38 | 0.06 |
| 4 | 0.42 | 0.14 | 0.44 | 0.08 |
| 5 | 0.35 | 0.19 | 0.35 | 0.05 |
| 6 | 0.43 | 0.15 | 0.40 | 0.07 |
| 7 | 0.38 | 0.16 | 0.38 | 0.10 |

A newborn head scores 0.07 to 0.14 here. With the camera dark, the adult head is on the talking target's bearing about
four to seven times as often as its control, in all seven lives (0.38 on average against 0.08). We then ran sixteen more
lives with nothing changed, so that the result does not rest on seven lives. Six of them go on to the swap described
below (camera dark / control: 0.38 / 0.06, 0.40 / 0.11, 0.39 / 0.07, 0.40 / 0.11, 0.39 / 0.06, 0.39 / 0.08). The other
ten are the lives of the size study of section 5 (0.37 / 0.10, 0.38 / 0.08, 0.45 / 0.08, 0.14 / 0.09, 0.38 / 0.09,
0.40 / 0.08, 0.36 / 0.08, 0.37 / 0.08, 0.38 / 0.07, 0.39 / 0.07). Over the twenty-three lives the mean is 0.38 against
0.08, and twenty-two lives are between 0.33 and 0.45. One life is not. It scores 0.14, hardly above its control,
although its eye, its reflex and its neck are calibrated as well as in any other life. Its ears learned poorly in
their half hour: its map follows the position of a sound at 0.44, where the other lives are at 0.58 to 0.75. No single
room is at fault. Run again from the same seed, the life ends at 0.32. With its half hour of ears spent in another
life's room, it ends at 0.36. Another head that learns in that same room reaches 0.40. Here a seed identifies a life
but does not reproduce it. The same head then lived on in other rooms with its ears swapped. It scores 0.34 thirty
minutes later and 0.38 after an hour, in the same examination where it had scored 0.14. The cause is a poor childhood,
not a poor head, and this is the one case in twenty-three. In height, the head's gaze is 9 to 13 degrees from the
talking target. The posture reflexes keep the gaze near level, and the head does not aim at a voice in height. Read
directly, the learned map points to the talking target's side in 0.71 to 0.89 of readings. Nothing in the head was
told what a voice is or where a voice was. We also examined three lives in the dark while the part of the life with
ears went on, at ages fixed beforehand: 0, 2, 5, 10, 15, 20, 30, 45, 60, 90 and 120 minutes. At these ages the mean of
the three lives is 0.09, 0.17, 0.31, 0.31, 0.37, 0.39, 0.41, 0.44, 0.41, 0.42, 0.42. The score is at chance at the
start. Most of the final level is reached by five minutes (0.30 to 0.32 in all three lives). The score rises until
about 20 to 45 minutes and is flat afterwards.

**A sense taken away.** When the camera of an adult head is switched off, the head orients as well by ear (0.33 to
0.44) as with both senses (0.32 to 0.45). When its ears are switched off, the score falls to 0.11 to 0.19. In this
room, the head orients to a talking target by ear, and the role of sight was to teach the ear.

**A sense the head never had.** A head that lives its whole hour with the camera dark has ears but no teacher for
them, and it has no slip to calibrate its eye with. After that hour its eye's map still commands one third of the turn
(0.33), and its reflex is still at its inborn third (0.31 to 0.32). Only its neck's gain is learned (1.01 to 1.02),
because that gain is taught by the turn the neck senses. In the dark, this head is on a talking target for 0.06 to
0.12 of the talk time, exactly the same as with another room's sound, and none of its saccades is triggered by sound.
With both senses switched on for the first time, it scores 0.09 to 0.18 (ten lives). In this head, sound alone teaches
nothing: sight gives a sound its *meaning* (a place to look). A head that lives its hour with eyes and no ears learns
its body like any other head, but it has no map of sound when its ears are switched on. In the dark it scores 0.06 to
0.12, which is the control's level, and no saccade is triggered by sound (ten lives). Nothing about where sounds are
is inborn here, apart from the empty map. Sight alone gives the body but no hearing. Hearing alone gives nothing. The
two together give orienting by ear.

**A sense changed: the ears swapped** (*Figure 4*). Copies of the adult head live on with
the wires of the two ears exchanged. They are examined in the dark at ages fixed beforehand.

<!-- figure goes here: `emergence/fig_swap.png` -->

| life | before | immediately | 10 min | 30 min | 60 min | 120 min |
|---|---|---|---|---|---|---|
| 4 | 0.44 | 0.01 | 0.01 | 0.02 | 0.19 | 0.40 |
| 5 | 0.35 | 0.02 | 0.02 | 0.02 | 0.32 | 0.38 |
| 6 | 0.40 | 0.01 | 0.02 | 0.02 | 0.36 | 0.40 |
| 7 | 0.38 | 0.03 | 0.02 | 0.02 | 0.25 | 0.41 |

Immediately after the swap, every head looks *away* from the talking target and scores below its own control (0.05 to
0.10). Its map is the mirror image of what its new ears require, and it stays that way through the 30-minute
examination. At 60 minutes all four lives are on the way back, and at 120 minutes all four are at their old level. Six
more lives, run later with nothing changed, do the same. Immediately after the swap they score 0.01 to 0.03. At 60
minutes they score 0.29, 0.19, 0.21, 0.32, 0.32 and 0.02. At 120 minutes they score 0.36, 0.42, 0.39, 0.37, 0.37 and
0.38. All ten lives are back between 0.36 and 0.42 two hours after the swap (0.39 on average, which is where the same
ten lives stood before the swap). The slowest of them was still at 0.02 after one hour. Read directly, the map's
agreement with the talking target's direction goes from -0.55 to -0.74 immediately after the swap, to 0.02 to 0.37 at
60 minutes, and to 0.35 to 0.69 at 120 minutes. In this head the map is therefore also found between the mirrored
state and the readapted state, not only in one or the other. This is the barn owl's prism experiment (Knudsen &
Knudsen 1989), run on a head of 244 units. We report the ages of the examinations, not a rate. Simulated minutes are
not an animal's time, and the age at which a given life is found readapted depends on chance in that life (section 7).
Copies of the four adult heads lived the same 120 minutes again: once with the rooms in the life's order, once with
the rooms in the opposite order, and once in a single room that they never left. No run is back at 30 minutes, and all
twelve runs are back at 120 minutes (0.34 to 0.43), whatever the rooms. Between these two ages, the time at which a
head is found readapted differs from run to run, even for the same adult in the same rooms. When the wires are then
put back, every one of the twelve runs immediately looks away from the talking target again (0.01 to 0.04), and it
still does so 30 minutes later. The old map is not kept beside the new one; it is overwritten.

The ten lives of the standard head (the first table of this section) went through the same swap. Immediately after it
they score 0.02 to 0.05, and they are still there at 10 and at 30 minutes. At 60 minutes six lives are back (0.26 to
0.39) and four are still at 0.03. At 120 minutes all ten are back, at 0.37 to 0.45 (0.41 on average, where the same ten
lives stood at 0.39 before the swap). The learned range does not move through the swap. Read directly, the sound map's
agreement with the eye goes from 0.60 to 0.81 before the swap to -0.40 to -0.67 immediately after it and 0.57 to 0.80
at 120 minutes. So the swap has now been lived through by twenty lives, on two settings of the head, and all twenty
are back by the 120-minute examination.

**How fast the head reacts.** The measure above is a share of time. This measure is a time. In an examination, a
target begins to talk about 190 times. For each of these moments we read two times, in four adult heads. The first is
the time to the first saccade triggered by the map. The second is the time until the gaze is within 15 degrees of that
target while the target is still talking. In the dark, the first saccade comes at a median of 0.15 seconds, which is
the saccade's own latency and nothing more. When the gaze reaches the talking target, it does so at a median of 1.05
to 1.25 seconds. The gaze reaches 0.57 to 0.76 of the talking targets it has to reach before they stop talking (0.39
to 0.57 within two seconds), against 0.14 to 0.18 for the control that hears another room. With both senses, the times
are the same to within a fifth of a second. The classical controller of the comparison below, in the same rooms and
with its ideal body, moves first (0.05 to 0.10 seconds), arrives no sooner (0.95 to 1.20) and reaches no more of the
talking targets (0.49 to 0.64; 0.35 to 0.43 within two seconds). We had stated that it would reach more. The classical
controller is ahead in staying on the talking target once it is there. Steps here are 50 ms, and none of these times
is an animal's time.

**A body the head has never met** (ten bodies, ten lives each). Copies of the adult head wake up in a changed body
and live on. They are examined with both senses immediately and 10, 30 and 60 minutes later. Before the change, the
ten lives score 0.23 to 0.47 with both senses (mean 0.38; in the dark 0.37).

| body | immediately | 10 min | 30 min | 60 min |
|---|---|---|---|---|
| eye half as strong | 0.29 | 0.37 | 0.39 | 0.39 |
| eye one and a half times as strong | 0.37 | 0.37 | 0.40 | 0.39 |
| neck half as strong | 0.29 | 0.37 | 0.38 | 0.40 |
| neck one and a half times as strong | 0.40 | 0.38 | 0.40 | 0.40 |
| sluggish neck | 0.36 | 0.37 | 0.39 | 0.39 |
| neck three times heavier | 0.38 | 0.38 | 0.38 | 0.39 |
| narrower orbit | 0.34 | 0.34 | 0.35 | 0.36 |
| ears one and a half times as far apart | 0.38 | 0.38 | 0.38 | 0.40 |
| a magnifying lens | 0.37 | 0.36 | 0.37 | 0.38 |
| one ear plugged | 0.09 | 0.14 | 0.17 | 0.19 |

(Mean of ten lives.) The head absorbs nine of the ten changes: by 60 minutes each is within 0.03 of the score before
the change. Only the weaker eye and the weaker neck lower the score immediately. By ten minutes nine of ten lives
with the weaker eye, and all ten with the weaker neck, are back within 0.05 of their own score before. The narrower
orbit stays 0.02 to 0.04 lower. The plugged ear is the one change that this head does not absorb in an hour. The plug
takes the head to 0.09, which is below its score with the ears switched off (0.16): a sound that points the wrong
way is worse than no sound. After 60 minutes the mean is 0.19, and no life of ten is back within 0.05 of its score
before (the best reaches 0.41 from 0.47).

**One ear plugged, and what a second cue is for.** A plug that lowers the level in one ear by 10 decibels does not
change the time difference between the ears. A head whose ears also give timing therefore keeps one cue intact. We ran
the same lives with ears that also give timing, in the code that mammals use (32 coincidence cells, the timing cells,
in addition to the 32 level cells). Each life ran to 120 minutes with the plug, with three lives for each kind of
ears, examined with both senses.

| ears | before | immediately | 10 min | 30 min | 60 min | 120 min |
|---|---|---|---|---|---|---|
| level alone | 0.40, 0.40, 0.49 | 0.10, 0.08, 0.07 | 0.14, 0.10, 0.18 | 0.11, 0.12, 0.13 | 0.12, 0.17, 0.38 | 0.18, 0.28, 0.41 |
| level and timing | 0.38, 0.39, 0.48 | 0.13, 0.10, 0.07 | 0.23, 0.36, 0.40 | 0.32, 0.34, 0.41 | 0.34, 0.38, 0.44 | 0.37, 0.39, 0.45 |

We had stated that timing cells would soften the immediate loss. They do not: immediately after the plug, both kinds
of head are at their control's level. What the timing cells give is the recovery. With them, all three lives recover,
and most of the recovery happens within ten minutes. Without them, one life of three comes most of the way back in
two hours (0.41 from 0.49) and two do not. Over those
two hours, the share of the map's weight that rests on the level cells falls from 0.63-0.65 to 0.21-0.22. The map
moves onto the cue that the plug left intact. Silencing one set of cells in copies of the same adult heads shows why
the immediate loss is the same (these examinations are in the dark). Before the plug, the head orients with either set alone (timing cells silenced: 0.35,
0.39, 0.46; level cells silenced: 0.25, 0.28, 0.37; whole head: 0.37, 0.39, 0.48). Immediately after the plug, the
head with its level cells silenced is where it was before the plug (0.26, 0.28, 0.35), while the whole head is at its
control's level (0.10, 0.09, 0.07). The timing cells still point in the correct direction. Our reading is that the
head does not follow them because its map rests more on level. After 60 minutes with the plug, the whole head is back
(0.34, 0.40, 0.44), and its map's weight is on timing (0.72 to 0.86). The head again orients with either set alone: it
scores 0.24, 0.24, 0.40 with the timing cells silenced and 0.26, 0.34, 0.39 with the level cells silenced. As a
control, silencing a random half of all the cells gives 0.29, 0.33, 0.40. So two things happened in that hour. The map
shifted its weight onto the intact cue, and the level cells were taught again under the plug. We had stated that
silencing the timing cells would then cost more than silencing a random half in all three adults. It costs more in two
adults and the same in the third.

**Another renderer, and real rooms.** In the same room rendered by Isaac Sim, the scores in the dark are 0.37 against
0.10, 0.40 against 0.11 and 0.47 against 0.09, in all three lives. In recordings of real rooms (40 lived in, 8 never
met and kept for the examinations), the share of talk time with the gaze on the talking target's bearing, with the
camera dark, is above the control in all ten lives and above twice the control in eight: **0.37, 0.37, 0.16, 0.15,
0.45, 0.43, 0.31, 0.38, 0.37 and 0.31, against controls of 0.04 to 0.14** (mean 0.33 against 0.09). Two lives are weak
(0.16 against 0.09 and 0.15 against 0.14). To find whether the fault was in these heads or in their test recordings,
we ran the two weak lives and two strong lives again. Each rerun reproduced its life's score to the third digit. We
then examined every adult in the test recordings of all four lives, leaving out any recording that the adult had lived
in. The fault is in the heads. The two weak heads stay low in every set (0.07 to 0.23). The two strong heads score
0.34 and 0.42 in the first weak life's recordings and 0.21 in the second's, so the second set is also a harder one.
Living longer did not mend them: after forty more recordings the two weak heads score 0.16 and 0.20, and a strong head
that also lived forty more stays at 0.47. We do not know why these two lives learned poorly. The recordings come from
two sites. Each weak life lived in 16 recordings of 40 from the second site, and the other eight lives in 12 to 21, so
the mix of sites does not explain it.

The same ten lives, in the same recordings, were run again on the head that learns its range (the standard head). In
the dark they score **0.45, 0.45, 0.37, 0.23, 0.43, 0.38, 0.16, 0.44, 0.07 and 0.36, against controls of 0.05 to
0.15** (mean 0.33, as before). All ten are above their control and seven above twice it. Two do not orient by ear
(0.16 against 0.15, and 0.07 against 0.06), and one is weak (0.23 against 0.13). The poor lives are not the same ones
as before. Of the two weak lives on the head with the fixed range, one is now strong (0.37) and the other is still
weak. Two lives that were strong (0.31 and 0.37) now do not orient. So in real rooms two or three lives in ten learn
poorly, and which ones changes with the head. The range the head learns ends at 20 to 24 degrees.

**From one simulator to the other.** In the three lives above, a head *lived* in the room that Isaac Sim draws. The
harder test carries a head across: adults of the standard head, raised in the room MuJoCo draws, are examined with
learning switched off in the same rooms as Isaac Sim draws them. Between the two rooms only the picture differs (the
light, the materials, how the targets are drawn). The sound at the ears and the head's own movement are the same code
in both, so this is a transfer of sight between two renderers. It is not a transfer of the body between two physics
engines, because neither engine moves the neck here. We stated beforehand what would count, for five adults: in the
dark and in its control, the adult's MuJoCo score to 0.02 in all five; with both senses, 0.30 or more and within 0.08
of the MuJoCo score in at least four; with the ears off, within 0.05 in at least four. (Examined in MuJoCo by the same
script, the adults give their lives' own numbers in the dark in twenty rows of twenty and with the camera on in
fifteen of twenty; the other five are within 0.015.) All of it holds in five of five. With both senses the adults
score 0.37 to 0.46 in Isaac Sim against 0.38 to 0.47 in MuJoCo, at most 0.018 apart (a little lower in Isaac Sim in
four of five). With the ears off they score 0.14 to 0.19 against 0.14 to 0.18, at most 0.046 apart. In the dark and in
its control every score is the same to the third decimal, as it must be when only the picture differs. The gaze's
height error with both senses is larger in Isaac Sim in four of five (by 0.7 to 2.9 degrees). So sight learned in one
renderer carries to the other at the level this examination can see; by sight alone every head is low in this room,
so the test of sight is weak. The other way round (heads raised in Isaac Sim, examined in MuJoCo) was not run.

**An emergent reading: the head learns the geometry of its own neck.** A pan-tilt neck turns about the vertical axis.
When the gaze points up or down, a turn of the neck therefore shifts the image by less: by the cosine of the gaze's
elevation. When the reflex is allowed one strength per range of elevation (five sets of weights, identical at birth
and taught by the same slip), the sets reach these shares of the neck's turn, in three lives:

| gaze | 60 down | 30 down | level | 30 up | 60 up |
|---|---|---|---|---|---|
| life 1 | 0.42 | 0.93 | 0.99 | 0.93 | 0.38 |
| life 2 | 0.48 | 0.90 | 1.04 | 0.77 | 0.40 |
| life 3 | 0.40 | 0.85 | 1.12 | 0.77 | 0.44 |
| the cosine | 0.50 | 0.87 | 1.00 | 0.87 | 0.50 |

(*Figure 5*.) Nobody told the head about a cosine. In the head of draft 1, only the
lower half was learned (its gaze stayed at the tilt's stop under a plain ceiling). Now that the posture reflexes keep
the gaze near level, the head learns both halves. This does not bring the gaze to the talking target more often. Three
lives with the sets score 0.40, 0.41 and 0.25 in the dark, and three lives without the sets, run alongside them, score
0.45, 0.39 and 0.39. The sets therefore remain an option that is switched off in the standard head. We report them as
a reading of what was learned, not as an improvement.

<!-- figure goes here: `emergence/fig_geometry.png` -->

**Against typical controllers** (ten runs, each in the examination rooms of one of ten lives of the head). We use the
same room, the same examinations and the same measure for the systems that an engineer would put in the head's place.
Each system is *given* what the head has to learn: a body with the correct gains and a perfect reflex, and a way of
locating a sound that is built or fitted from outside. (1) An oracle is told the talking target's true direction. It
is the ceiling for this body in this room, where the talking target changes and the targets walk and stand behind the
head. (2) The classical controller estimates the delay between the microphones by generalised cross-correlation with
phase transform (Knapp & Carter 1976) and converts it into an angle using the known spacing of the microphones. It
does not learn. (3) A linear map and (4) a small network trained by backpropagation are both fitted with the
simulator's true directions as labels, from the same 16 bands that the head's direction cells receive. Each system is
examined in the dark, with another room's sound, and with the ears swapped. With the ears swapped none of them can do
anything, because nothing in them learns while they run. The oracle has the talking target in its gaze for 0.67 of the
talk time on average (0.58 to 0.72). That is the ceiling. In the same ten sets of rooms, the classical controller
reaches 0.45 (0.40 to 0.52), the network 0.43 (0.40 to 0.46), the linear map 0.41 (0.36 to 0.46), and this head 0.39
(0.35 to 0.44). The head reaches this with nothing told to it about its microphones and with no labels. Room for room,
the classical controller is above the head in nine of the ten, by 0.06 on average and by less than 0.10 in eight. The
linear map is above the head in five. With the ears swapped, every one of them looks away from the talking target
(0.00 to 0.07) and stays that way. This head is back at 0.36 to 0.42 by the 120-minute examination in all ten lives.
In the rooms of ten further lives (those of the size study, examined without the swap), the order is the same: the
classical controller 0.46, the network 0.41, the linear map 0.39, and the head 0.36, or 0.39 without the life with the
poor childhood. In that life's rooms the controllers score 0.41, 0.34 and 0.34, which is within their range elsewhere.
The rooms are therefore no harder to be examined in; the head that grew up beside them learned less (0.14). In an
earlier pairing on four adult heads, the classical controller with its ideal body scores 0.43, 0.39, 0.47 and 0.53
(mean 0.45), and the heads as they are score 0.44, 0.33, 0.41 and 0.41 (mean 0.40). The gap is 0.06, and it is under
0.10 in three of the four. When the classical hearing drives the head's own learned body, it does no better than the
head (0.35, 0.31, 0.40, 0.41). We do not split the gap into a part for hearing and a part for the body. The reading
that would do so is the peak of the head's sound map driving the ideal body (0.38, 0.32, 0.40, 0.25). That reading is
our read-out of the map, not the head's use of it, and one adult of four scores far lower that way than as itself.

| system | given from outside | camera dark | control | ears swapped | after living with swapped ears |
|---|---|---|---|---|---|
| this head | the layout of section 2 | 0.39 (0.35-0.44) | 0.08 (0.05-0.11) | 0.02 (0.01-0.03) | 0.39 (0.36-0.42) by the 120-minute examination |
| oracle | the talking target's direction | 0.67 (0.58-0.72) | | | |
| cross-correlation + controller | microphone geometry, body's gains | 0.45 (0.40-0.52) | 0.09 (0.06-0.12) | 0.03 (0.01-0.07) | cannot change |
| linear map with labels | labels, body's gains | 0.41 (0.36-0.46) | 0.08 (0.05-0.12) | 0.03 (0.01-0.04) | needs new labels |
| network (backprop) with labels | labels, body's gains | 0.43 (0.40-0.46) | 0.08 (0.04-0.12) | 0.01 (0.00-0.02) | needs new labels |

The values are the mean and range over the same ten sets of examination rooms (the head's ten lives with swapped ears,
and the controllers run with those lives' seeds).

**Against standard reinforcement learning agents.** We put the same room, body and senses' front ends behind the
standard interface of reinforcement learning (Gymnasium) and let two standard agents, PPO and SAC (Stable-Baselines3,
the library's settings), live the head's hour in the rooms of three of its lives (seeds 110 to 112, each with two
rewards: six runs of each). Unlike the head, an agent is given a reward at every step: the examination's own measure
(1 when the gaze is within 15 degrees of the talking target, else 0), or that less the gaze's error. The agents lack
the neck's tilt and the stabilising reflex. Examined as the head is, PPO orients by ear within the hour in all six
runs (in the dark 0.32 to 0.47, median 0.41; controls 0.08 to 0.10), level with the head's lives of the same seeds
born whole (0.36, 0.37 and 0.45). SAC does not in any of six (0.07 to 0.21; controls 0.07 to 0.13), and each of its
hours took three hours of the machine. By sight alone every agent is at a random agent's level (0.08 to 0.13; the
head's lives of these seeds 0.13 to 0.22). In the dark the PPO agents move the neck 1,100 to 1,760 degrees a minute,
the head's ten adults 665 to 777 (and 165 to 203 when they hear nothing); nothing in either is rewarded or punished
for moving. So a standard agent learns this in
the same hour when it is told at every step whether it is looking at the talker; the head learns it with no reward.
With ten hours of life (the two rewards, the same three seeds), PPO in the dark is where it was after one hour
(median 0.41), but with both senses it climbs to 0.35 to 0.57 (0.48 to 0.57 in five runs of six), above the head's
lives of these seeds after their hour (0.37, 0.41 and 0.46): given a reward at every step for ten hours it learns to
use sight together with hearing. By sight alone it stays at a random agent's level (0.07 to 0.12), and its neck
travels 2,260 to 3,160 degrees a minute in the dark. We then swapped the ears of the six PPO agents and let each live on for two hours in rooms it had not lived in,
learning as before, once with its reward and once with the reward taken away (zero at every step). Frozen, every
agent looks away from the talker, as the head does (0.00 to 0.02, controls 0.08 to 0.10). Without its reward it stays
away for the two hours in six of six (0.01 to 0.04, each under its control at every examination). With its reward it
is still far from orienting after two hours in six of six (0.02 to 0.11; one above its control). The head, with no
reward, is back at 0.36 to 0.42 by then in all ten lives. Living on with its reward for twelve hours, none of the six
is at 0.30 after four hours, three are after twelve (0.34, 0.45 and 0.34; two of them got there between four and
eight hours), two are partly back (0.19, above twice their control), and one never re-maps (0.02). So a standard
agent told at every step whether it is looking at the talker re-maps swapped ears in half the runs within twelve
hours; the head, told nothing, does it in two hours in every life.

**Compared with published systems.** Most published work reports an error in degrees toward a still or single source,
not the time on a talking target among several targets that walk. The contrast is therefore one of kind (what is
given, what adapts) more than of number (docs/RESEARCH_ORIENTING_BASELINES.md has the survey and marks what was read
at the source).

| kind of system | needs labels | needs reward | adapts while it runs | reported |
|---|---|---|---|---|
| engineered localisation and tracking (LOCATA challenge, real room; Evers et al. 2020) | no | no | no | mean azimuth error 7-16 degrees with a binaural array, 0.7-9 with 12 microphones |
| network on binaural cues plus a head turn (Ma, May & Brown 2017) | yes | no | no | 95-96% of sources within 5 degrees; 1-3 sound sources, through impulse responses measured in real rooms |
| deep networks on the real-room recordings we also use (DCASE 2023 task 3, STARSS23) | yes | no | no | localisation error 20.5 degrees (audio-only baseline), 11-13 (best audio-only and audiovisual entries); F-score at 20 degrees 29% and 63-64% |
| reinforcement learning of gaze (Lathuilière et al. 2019) | no | yes (faces in view, more when a talking human is among them) | not tested | in simulation 48% above one hand-made policy on its reward (21% above the best; 11% on recorded data), about 150,000 steps |
| a sound-to-movement map taught by a face detector on a humanoid head (Hörnstein et al. 2006) | labels first, then sight as teacher | no | small changes claimed; no swap tested | under 1 to 6 degrees |
| a model of the owl's tectum on a real pan head, camera and two microphones (Rucci, Edelman & Wray 1999) | no | a scalar "value" signal | yes: a shifted image, a changed motor gain | 1.5-2.2 degrees to static sound sources, after about 15,000 targets |
| this head | no | no | yes: swapped ears, a plugged ear, changed bodies | gaze on the talking target's bearing 0.33-0.44 of talk time in the dark, three targets walking |

The closest relative is the owl model of Rucci and colleagues. It has the same ingredients (a camera, two microphones,
a map aligned by sight) on a real pan head, and it recovers from a shifted image and a changed motor. It differs in
what teaches. There, a value signal, released when a target is foveated, gates the learning (without it their
simulated owl does not adapt to a shifted image: Rucci, Tononi & Edelman 1997), and the targets are stationary lamps
with loudspeakers. Here, the sound map is written by plain coincidence of sound with seen change, with no value
signal, among targets that walk and take turns talking. We found no earlier report of a robot or model that readapts
after its two microphones are swapped (the owl models shift the image). We also found no earlier report of time on a
talking target in the dark among several targets.

**Compared with animals and humans.** Here the head is *more* plastic than what it is modelled on, and that is a
limit, not a boast. Owls shift their map over weeks (the tectum's tuning moves about a microsecond a day: Brainard &
Knudsen 1998), and adult owls hardly shift it at all (Knudsen & Knudsen 1990). Humans who wear their ears swapped for
days to weeks mostly continue to hear unseen sounds reversed (Young 1928; Willey, Inglis & Pearce 1937; Aoyama &
Kuriki 2017). With active head movement and feedback, however, most find the sounds within one session of about 90
minutes, except at the far sides (Bermejo et al. 2020). The gaze-stabilising reflex in humans changes by a quarter of
its gain in 16 minutes of reversed vision, falls to a quarter of normal in a week of reversing prisms, and comes close
to reversing only after two weeks (Gonshor & Melvill Jones 1976a, b). Ours can be unlearned in 20 seconds (section 7).
A life here is an hour, and the head must learn everything within it, so every rate is set fast. Rates that fall with
age are what biology does and what this head does not yet do.

## 4. Does it generalise?

We test the result against the three conditions of section 1:

| condition | what was measured | does it hold? |
|---|---|---|
| absent in controls | newborn 0.07-0.14; another room's sound 0.05-0.11; ears off 0.11-0.19 | yes, in twenty-two of twenty-three lives (one life had a poor childhood, and it recovered by living longer) |
| grows with no signal that names it | maps and gaze from birth to adult; no label, no reward | yes |
| rooms, targets and voices never met | every examination takes place in rooms the head has never lived in | yes |
| a sense removed | camera dark: as good as with both senses | yes |
| a sense changed | ears swapped: recovered by the 120-minute examination, in ten of ten lives, and in ten of ten lives of the head that learns its range | yes |
| a sense never had | raised blind, raised deaf | as expected when one sense is missing from birth: raised blind, the head learns only the neck's gain; raised deaf, it learns the body and no sound map (in all ten lives of each) |
| the body changed | ten bodies never met | nine of ten, ten lives each; one plugged ear is absorbed only with timing cells (three of three lives; with level differences alone none of three is fully back in two hours) |
| another renderer | Isaac Sim | lived in: in all three lives (0.37, 0.40, 0.47 against 0.09-0.11); raised in MuJoCo and examined in Isaac Sim: five adults of five within 0.02 of their MuJoCo scores with both senses (0.37-0.46), within 0.05 by sight alone |
| the real world | recordings of real rooms; then a real pan-tilt neck with a camera and two microphones | recordings: all ten lives are above their control and eight are above twice it (0.15 to 0.45, mean 0.33, against 0.04-0.14); two lives are weak (the heads, not their test recordings); on the head that learns its range seven of ten are above twice their control (mean 0.33), and the poor lives are other ones; the robot is next |

What this result is not. The strategy of orienting (a map, competition, saccades, sight teaching sound) is designed,
modelled on the superior colliculus. The posture reflexes and the shift of the sound map with eye position are
designed too. What emerges is the calibration inside this design, and the use of a sense that was never rewarded. The
behaviour is also modest: the gaze is on a talking target's bearing a little under two fifths of the time, while an
oracle with this body reaches two thirds.

## 5. How large does it have to be?

The head above has 244 units. To find where the ability first appears, we build the same head at other sizes and give
it the same life. We scale the map's sites and the ears' direction cells together and leave everything else unchanged.
The seven sizes from 64 to 756 units have ten lives each (the same ten lives at every size, with the standard head
among them). The other sizes have three lives each:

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
| 10,240 (128 x 80) | 256 | 10,548 | 81,700 | 0.17 / 0.12, 0.31 / 0.10, 0.19 / 0.10 (three lives) | 1 of 3 |
| 8 (4 x 2) | 16 | 76 | 164 | 0.07 / 0.09, 0.13 / 0.08, 0.12 / 0.12 | 0 of 3 |
| 40 (8 x 5) | 4 | 96 | 176 | 0.16 / 0.09, 0.07 / 0.08, 0.29 / 0.09 | 1 of 3, 1 weakly |
| 24 (6 x 4) | 16 | 92 | 260 | 0.34 / 0.09, 0.24 / 0.08, 0.37 / 0.07 | 3 of 3 |
| 40 (8 x 5) | 8 | 100 | 236 | 0.29 / 0.08, 0.33 / 0.09, 0.38 / 0.10 | 3 of 3 |

(*Figure 6*.) With 64 units the head does not learn to look at a talking target. In the
dark, all ten lives score 0.13 or less, which is the level of the control. With 84 units the head does learn, in nine
of ten lives (0.29 on average). With 108 units it scores 0.33. From 172 to 756 units the level is the same (0.35 to
0.37; the standard head scores 0.36 on these same ten lives). So in this room the ability appears between 64 and 84
units, is nearly complete at 108 and is complete by 172. Above that, size adds nothing here. (With three lives per
size, we had first written that the ability was complete by 108 units, at 0.39. Seven more lives per size put 108 a
little lower. They also showed how far one life can lie from another: at every size from 84 up, one of the ten lives
is low, and at five sizes it is the same life, the poor childhood of section 3.) With 2,740 units and with 6,004 units
the head is back at the level of its control, in all three lives at each size. We had stated that it would be level
with the smaller heads; on the head of draft 1 it was. With 10,548 units (128 x 80 sites) it is not quite: one life
of three orients after the hour (0.31, control 0.10), and the other two are a little above their controls (0.17
and 0.19, against 0.12 and 0.10). We had stated that all three would be at their control. The smaller of these two heads ends its hour with its eye half
calibrated (its map asks for 0.49 to 0.51 of the turn). Yet this is not what holds it back. When the classical
controller's hearing drives this head's own learned body, the score in the dark is 0.32, 0.32 and 0.42. The head's own
hearing scores 0.12 to 0.16 on any body. What is unfinished after the hour is its sound map, which has 119 columns of
bearing and 128 cells and must be taught in the same thirty minutes. When the same three heads live longer, they score
0.24, 0.11 and 0.41 after 30 more minutes, 0.49, 0.33 and 0.44 after another hour, and 0.47, 0.37 and 0.44 after two
more hours (their control is 0.08 to 0.09). The hour was too short; the head was not the problem. We had stated that a
longer life alone would not be enough. The three heads of 6,004 units, living longer in the same way, score 0.07, 0.08
and 0.45 after another hour, 0.10, 0.17 and 0.46 after two more hours, and **0.36, 0.44 and 0.47 after four**
(controls 0.09 and 0.10). Living on a second time from the same kept heads, in the same rooms, they score 0.40, 0.42
and 0.48 after four hours (controls 0.07 to 0.10); the second of them learned an hour sooner this time (0.41 after
one hour, against 0.08), the first again only after four. Their eye's map is then at 0.65 to 0.70 and still rising. Five hours into its life, the
largest head orients as well as the standard head does after one hour. A larger head needs a longer childhood (here
about three hours at 2,740 units, five at 6,004 and two to five at 10,548, against one hour). Grown, the larger head is not finer. Once the gaze rests on a talker in the
dark, it is 6.5 and 7.4 degrees off in the two grown heads of 6,004 units, which need four and three saccades to come
within 5 degrees; in the second life, after four hours, all three are grown and rest 4.7 to 9.5 degrees off with four
to six saccades. The standard head's five adults, examined in the same rooms, rest 3.4 to 7.2 degrees off and need 3.5
to 6 saccades. (Born whole, the heads from 172 to 756 units rest 6.7 to 7.4 degrees off and need four to five
saccades.) The grown large heads come within 15 degrees of a new talker a little more often than the standard head in
the same rooms (0.74 and 0.73, against 0.47 to 0.69, on two heads; in the second life after four hours 0.72, 0.78 and
0.68, against the best standard adult's 0.71, 0.68 and 0.69 in each head's rooms: level in two, ahead in one). Each of these figures stands on few rests, because
the talkers take turns quickly. The large head's sites are six times closer together (0.6 degrees against 3.75), but
its eye and neck have the same motor units and the same noise. We expect that this is what sets how fine the gaze is,
but we have not tested it. With the same childhood, the heads of 2,740 and
6,004 units are worse than the smaller heads; the head of 10,548 units is not worse than these two. Living longer, it
learns: after another hour it scores 0.39, 0.11 and 0.32, after two more hours 0.41, 0.17 and 0.47, and after four
0.41, 0.38 and 0.47 (controls 0.08 to 0.09; with both senses 0.38 to 0.48, by sight alone 0.16 to 0.26). All three
orient five hours into their lives, as the heads of 6,004 units do; the eye's map is then at 0.59 to 0.64 and still
rising. Grown, it is not finer either: in the dark it rests 8.8 and 6.7 degrees off the talker in the two heads that
rested long enough to measure, needs three to five saccades to come within 5 degrees, and comes within 15 degrees as
often as the best standard adult in the same rooms (0.72, 0.64 and 0.67 against 0.71, 0.68 and 0.69). Between 64 and 108 units two things grow together: how fine the map is, and how many direction cells the
ears have. When we vary them one at a time (the last four rows), they fail in different ways. A coarse map (4 x 2)
does not turn toward sound, whatever its ears. With 16 direction cells it stays at its control, as it does with 4. It
makes almost no saccades triggered by sound (0.03 to 0.29 a second, where the other heads make 1.5). A map that is
fine enough but has few direction cells (8 x 5 with 4) turns as often as any head (1.4 to 1.6 saccades a second), but
whether it lands on the talking target depends on the life. It turns without aim. One caution about the coarse map: a
site of a 4 x 2 map is 28 degrees wide, which is wider than the 15 degrees that the measure allows, so the measure
itself is hard on this map. (These four rows and the two largest sizes have three lives each, with one examination per
life. They give an order, not a law. We had stated beforehand that the coarse map would do better with 16 cells than
with 4; it did not.) Two cautions apply when reading this against Figure 1. First, the animals that show sound-guided
orienting with recalibration have 10^5 to 10^9 neurons, and most of those neurons do other things. The comparison
shows how little the ability itself needs here, not how small an owl could be. Second, a larger head is not a better
head unless something requires the size. Size should begin to matter at the next stages of the ladder, and the purpose
of the whole project is to say at which size each ability appears.

**The same sizes on the standard head, which learns its range.** The table above is of the head whose range is held at
15 degrees. We ran six of the sizes again on the head that feels its neck and learns its range, three new lives at
each size:

| units | camera dark, three lives (mean) | their controls | lives above twice their control | range learned, degrees |
|---|---|---|---|---|
| 64 | 0.09, 0.10, 0.08 (0.09) | 0.12, 0.11, 0.06 | 0 of 3 | 14.8, 14.9, 14.6 |
| 84 | 0.32, 0.19, 0.27 (0.26) | 0.07, 0.08, 0.08 | 3 of 3 | 23.5, 14.0, 14.8 |
| 108 | 0.34, 0.32, 0.31 (0.33) | 0.07, 0.07, 0.06 | 3 of 3 | 24.0, 19.9, 24.0 |
| 172 | 0.37, 0.32, 0.39 (0.36) | 0.09, 0.04, 0.06 | 3 of 3 | 23.7, 24.0, 24.0 |
| 460 | 0.38, 0.29, 0.44 (0.37) | 0.09, 0.06, 0.09 | 3 of 3 | 24.0, 20.1, 24.0 |
| 756 | 0.40, 0.33, 0.42 (0.38) | 0.09, 0.05, 0.08 | 3 of 3 | 24.0, 23.9, 24.0 |

The curve is the same. At 64 units the head stays at its control. From 84 units up it learns, and each size's mean is
within 0.03 of the mean in the table above (0.10, 0.29, 0.33, 0.35, 0.37, 0.37). We had stated all of this before the
lives were run. One thing we stated did not hold: that the range would end at 23 degrees or more at every size from
84 units up. It did in 11 of 15 lives. In four (two at 84 units, one at 108 and one at 460) it ended between 14 and
20 degrees. At 64 units, where the head does not turn to a sound, the range does not move from 15 degrees. Three
lives a size cannot show a difference smaller than about 0.10.

<!-- figure goes here: `emergence/fig_size.png` -->

## 6. What each knob does

A learner like this has a handful of knobs (settings). A paper about one stage should tell the reader what each knob
does at that stage, including the knobs that do nothing. Size has its own section (5). We tested each of the other
knobs with lives run side by side:

**Time.** *The length of a life*: most of the ability is present within five minutes of the life with ears, and all of
it by 20 to 45 minutes (section 3). A head sixteen times larger needs about three hours to reach the same level
(section 5). *After a change*: with the ears swapped, no life has recovered at 30 minutes and all have recovered at 120.
With one ear plugged and timing cells, most of the ability is back within ten minutes. A weaker eye or neck is
absorbed within ten minutes. *What is kept*: nothing of an old map. (When the wires are put back, the gaze goes the
opposite way at once, and it still does thirty minutes later.) *Reaction*: 0.15 seconds to the first saccade, and
about a second to reach the talking target (section 3).

**Depth.** We grew a second route from the ears to the map, passing through 64 intermediate units. It started with
more connections than it would use, and a rule removed the unused ones. We ran three lives with this route beside
three lives without it. The longer route was pruned (the rule removed an eighth to a quarter of its synapses onto the
map during the life), and it had a cost: the gaze was on the talking target 0.33 of the time in the dark, against 0.40
without the route, and each life with the route scored below its paired life. In the adults grown with the route, the
gaze score was higher, on average, the less weight the route's synapses had (0.37 with the route removed, 0.33 as
grown, 0.31 at twice its weight; the score with the route removed was above the score at twice the weight in all three
adults). The route is not empty: with the direct route cut, these adults still orient at 0.17 to 0.20, which is twice
their controls. The route carries a second, poorer copy of what the direct route already says, and adding a poorer
copy has a cost. (On the head of draft 1, whose sound map was anchored to where the eye looks, the intermediate units
reported the sound's position at chance level, and the route cost as much.) Here these ears hold nothing more for a
second processing stage to read, so a relay can only lose. One job here cannot be done by a single processing stage:
reading a sound's position through the eye's position. The head did not learn this job from coincidence within a life,
which is why that shift is given (section 2). In a worm, a fly and a fish larva, development lays out most of the
processing stages. In the worm, the connections that are present in every animal from birth to adulthood carry about
72% of its synapses (Witvliet et al. 2021). A fish larva that has never met prey still hunts; experience changes how
often it begins a capture, not the tectum's map of where the prey is (Oldfield et al. 2020). In these animals learning
happens at few synapses and needs a signal in addition to coincidence. In the fly this signal is dopamine at the
output synapses of the Kenyon cells, compartment by compartment (Hige et al. 2015), on an expansion whose inputs
appear to be wired at random (Caron et al. 2013). In the worm the signals are insulin, monoamines and peptides
(Sasakura & Mori 2013). Depth will take this form at the next stage of the ladder, where a body that advances needs
processing stages between the map and its movement. For now we keep depth as a knob that does nothing yet.

**Pain.** The neck has a physical body. Each of its two motors has metabolites that build up with effort, heat in its
core and housing like a servo motor, and motor units that tire (Xia & Frey Law 2008). The head senses these through
four separate channels, just as the body's own afferents are kept apart (Craig 2002): effort, fatigue, an ache from
the metabolites, and heat. The ache and the heat are aversive from birth. In these lives the head senses the body's
state, but that state does not yet act on the motors (the shutdown of a hot motor and the weakening of a tired motor
are built but switched off). (*Figure 7*.) The standard head learns from the joint's fatigue and ache how far the eye goes alone before the neck
follows (section 2). The knob's other setting holds that range at 15 degrees. Learned, the range widens to 20 to 24
degrees (the eye does more of the work). The neck is then fatigued 0.043 of the time against 0.167, about a quarter as much, and the
gaze is on the talking target as often (0.38 against 0.37 in the dark; ten lives each, side by side). A sensed cost
changes how the head uses its body, at no cost to the ability. Ten further lives of the head that learns its range
give the same (section 3: 0.39 in the dark, the neck fatigued 0.00 to 0.11 of the time), and they come back from the
ear swap as the lives with the range held do. Two limits belong here. The range ends at the far end the rule allows
in every one of those ten lives, so in this room the rule finds a stop and not a balance between the two costs. And
the pain acts on one number: it does not yet teach a movement. We have not yet shown that the head learns what fatigue
means. On an earlier head, a critic and an actor taught by these channels kept the neck fatigued less often than an
innate brake alone did. But controls did equally well when they were fed the same afferents replayed, or afferents
yoked to the learner's. The brake and the time course of the motors' vigour explain the result.

<!-- figure goes here: `emergence/fig_pain.png` -->

**Birth and death of cells.** In section 2 the eye's map is laid out whole at birth, and the heads of sections 3 to 5
are born that way. The standard head is not: it is born with 24 of the map's 160 sites (a patch of 6 by 4 at the
centre, 15 %) and grows the rest by local rules taken from the sources on the fish's tectum and the tadpole's. A
progenitor beside the living sites commits to a new site when its place is active; the newborn site takes its inputs
one at a time, each when its place and a living neighbour are active together; a site that has not taken all its
inputs within its window dies. Ten lives of this head and ten twins born whole, the same seeds, lived the standard
hour and then four hours more. After the hour the growing head is under its twin (in the dark, median 0.24 against
0.38). After four hours more it is level (median 0.401 against 0.406; every pair within 0.035; all ten at 0.33 or
more). It reaches its twin's level about an hour later than the twin. With the camera on as well, it is level with its twin
after four hours more (both senses within 0.035 in all ten pairs), and by sight alone a little lower (median 0.13
against 0.15; both are low by sight alone in this room). In five hours 431 to 494 sites are born and
about eight in ten of them die. What grows whole is the patch and the band of two rows at the eye's level, where what the
ears call up falls (a place we set when we laid out the sound map); nothing off them is completed, because in this room sight alone rarely makes two neighbouring places active together.
On a map sixteen times larger (64 by 40, born as a patch of 24 by 16) the band grows whole from side to side in all
three lives, and nothing off it. After four hours more the three growing heads and their three twins born whole all
orient (in the dark 0.40, 0.37 and 0.34 against 0.41, 0.37 and 0.35). We had stated that growing would not make the
large head sooner, since what holds it back is its sound map (section 5). After the hour two of the three growing
heads were ahead of their twins (0.25 against 0.19, 0.28 against 0.14; the third 0.10 against 0.33), and in those
two the sound map was further along. With three pairs this is not settled; it suggests that a map with fewer eye
sites can teach the sound map sooner. The result depends on a number we chose: the length of the rules' day
(the time over which a progenitor remembers its drive, a newborn's window, and the hold on neighbours). At half that
day, births nearly stop once the band is whole (20 in five hours against 433), and in two of three lives the ears' map
is then unlearned and the head stops turning to voices (in the dark 0.14 and 0.11 after four hours more, at the level
of their controls, against 0.38 and 0.43 for the standard lives of the same seeds). We do not yet know why. In those two lives the eye's learned range narrows as well (to 5 and 8 degrees, against 24), because the neck seldom tires; but when the two heads live their four hours again with the range held where it was, they go quiet too (0.16 and 0.09 in the dark, controls 0.06 and 0.07), so the narrowing range follows the quieting and does not cause it. At twice
the day all three lives orient as their standard lives do (0.38, 0.39 and 0.42 after four hours more, against 0.38,
0.35 and 0.43), and the whole map grows (160 of 160 sites). Two controls ask which rules the result needs (three
lives each). With no death, every site born is kept, the map fills (160 of 160) and the head orients as the
standard does (0.38, 0.39, 0.39). With births dealt out at random among the free progenitors, not where something
happens, the band fills more slowly (after the hour 4 to 6 new living sites in its two rows, against 8 to 10), but
the head is not behind: an hour later it is under its standard twin by 0.05 or more in one life of three, and after
four hours more it is level (0.38, 0.35, 0.42), with more of the map grown (151 to 156 sites). So in this room the
head orients as well whether its cells are born where something happens or anywhere, and whether the unused die or
not; what these rules and the day decide is how much of the map grows. (The day and the two controls ran on the
mended rules described below.) Three limits. Here activity makes the cells, as in the tadpole; this
is not shown in the fish. Far more die than in any animal figure we found. And the animal builds most of its map
before it has much to see (an inner programme and waves of spontaneous activity), which this head lacks. These ten
lives ran on the first version of the rules. Two of those rules went against the sources (a kept site stopped taking
inputs; only a complete neighbour counted). The mended rules are now the standard. In their ten lives (the same seeds) 72 to
125 sites are whole after four hours more (44 to 50 under the first rules), with whole sites in eight to ten of the
map's ten rows, and about seven in ten of the born die. The orienting is the same: after the hour under the twin
born whole in all ten (median 0.27 against 0.38), after four hours more level with it (median 0.401 against 0.406,
every pair within 0.03) and with the life of the same seed under the first rules (within 0.044); the eye's range is
24 degrees in all ten. With the camera on as well they are level with their twins after four hours more (both
senses within 0.02 in eight pairs, under by 0.05 and 0.06 in two). By sight alone their median is 0.15, against
0.15 for the twins and 0.13 under the first rules (above the first rules' life of the same seed in seven of ten, by
0.02 on average); sight alone is low for every head in this room, so this measure shows little of what the larger
whole map adds.

**Reward and need.** We put the same head in a room of prey that move in bouts; half of the prey buzz. The head
catches a prey by holding it in the fovea for a second. It catches 1.4 to 2.6 prey a minute with both senses, 1.1 to
1.6 with the ears off and 0.8 to 0.9 with the camera dark; the control catches 0.25 to 0.31 (three lives). We then add
a store that prey fill and living empties, and a need cell that reads the store. The head that must hold fast prey
runs empty, and the head that strikes stays full. With hunger, the eye's range ends short of its stop where prey are
hard to hold (16.7 to 21.5 degrees against 24), and not elsewhere. Reward does not yet teach the head how much a sense
is worth. When we put the head among prey whose buzz comes from somewhere else, it follows the misleading sound for
the whole hour. It catches 0.4 to 0.8 prey a minute, where it catches 1.1 to 1.6 with its ears off (in all three
adults). We tried three rules for learning the worth of a sense, taught either by what the eye finds or by prey eaten.
None of them frees the head from the misleading sound within the hour (the last rule, tested with examinations of an
hour, frees one adult of three). The reason is that in a room this full, a prey is often caught soon after a call,
whether the call was true or not. A judge of this kind therefore rates a misleading sound (0.10 to 0.15) almost as
high as a truthful one (0.11 to 0.22). Time changes this. We then let ten adults live four hours among such prey, with
and without the last rule (prey eaten soon after a saccade teaches the worth of the sense that called it). Without the
rule, the head is still misled after four hours: only one adult of ten catches as well with both senses as with its
ears off, although its catch with both senses rises from 0.44 to 1.25 prey a minute. With the rule, four adults of ten
are free of the misleading sound after one hour and eight of ten after four hours. Sound is not switched off; it is
weighed below sight. Put back among truthful prey, both kinds of head catch as before on the medians, but one adult
with the rule was then misled by truthful sound. We keep the three rules as options. Another mechanism of this family
also does its job. At dusk, a noisy image drowned out the ears' call, and the head caught more with its camera dark
than with poor sight. A floor that removes sight's own noise before the senses are combined brings the catch back to
the level of the dark in two of three hunters. It changes nothing in full light or among targets (three lives each). A
second mechanism protects what was already learned. An hour of dusk wears down the eye's model of its own movements
(from 0.93 to 0.69, 0.75 and 0.80), because a noisy image teaches less while forgetting continues as before. When both
the learning and the forgetting are gated by the quality of the image, the model is kept (0.92, 0.91, 0.92), and
nothing is lost among targets (0.40 against 0.37 in the dark, three lives each).

**The wiring: a worm's mapped nervous system in place of the map.** The map of section 2 is laid out by us. We asked
what the same head does with a wiring taken from an animal. In place of the map and the direction cells we put the 280
neurons of the adult *C. elegans* hermaphrodite outside the pharynx, wired as mapped (Cook et al. 2019). A chemical
connection's strength is its count of synapses times one number, and its sign is the one predicted from the
transmitter and the receptors (Fenyves et al. 2020). A gap junction pulls the two cells' activities together. The
three numbers this needs were set once from the born network's own activity and not from a score. What the camera
sees to stand out is gathered into six sectors around the gaze and drives the nose's neurons of each sector (IL1,
IL2, OLQ, CEP, URY). Which ear is louder drives the left or the right amphid neurons (ASE, AWC, AWA). The eye's
command is read from the 82 neurons that reach a muscle of the head, right quadrants against left and dorsal against
ventral. One rule learns, on those synapses onto the muscles: what a movement leaves undone teaches the synapses that
were active when it was launched (the reflex's rule). Everything else in the head is unchanged. Beside the worm's
wiring we ran the same cells rewired so that each keeps its number of connections, a random graph of the same size,
and the cells with no connection between them, three lives each in the same three childhoods.

| after the hour (three lives) | worm's wiring | rewired | random | no connections | our map |
|---|---|---|---|---|---|
| both senses | 0.11, 0.09, 0.08 | 0.24, 0.16, 0.11 | 0.18, 0.07, 0.13 | 0.11, 0.14, 0.11 | 0.41, 0.42, 0.41 |
| camera dark | 0.09, 0.09, 0.09 | 0.19, 0.16, 0.08 | 0.16, 0.07, 0.13 | 0.08, 0.09, 0.08 | 0.41, 0.41, 0.42 |
| control | 0.09, 0.09, 0.09 | 0.11, 0.12, 0.08 | 0.07, 0.08, 0.08 | 0.08, 0.09, 0.10 | 0.07, 0.07, 0.08 |

Read from the wiring alone, before any life, the worm's network turns the eye toward the side of the nose that is
driven (left sector: 10 degrees to the left; right sector: 7 to the right), and its two ear sides give the same small
command. After the hour the head with the worm's wiring is at its control, in the dark and with the camera, and far
under the head with our map. The reason can be read on the wiring itself. The two ear sides arrive at the 82 neurons
that reach a muscle as one pattern (the two patterns are alike to 0.98), where the left and the right sectors of the
nose arrive apart (0.31). A rule cannot give two ears opposite turns when they arrive as one. Some rewired and random
graphs break that pooling by chance, and those are the lives that score in the dark (0.19 against a control of 0.11,
0.16 against 0.12, 0.16 against 0.07, 0.13 against 0.08). In nine lives of nine, a head scores in the dark exactly when its two ears
ended the hour with opposite turns. This agrees with the animal. The worm's two amphids are a few micrometres apart,
and it does not steer by comparing them. It steers by how a signal changes in time as it moves, and turns more when
things get worse (Pierce-Shimomura et al. 1999; Iino & Yoshida 2009). Asking this wiring which ear is louder was the
wrong question, and the fault is ours.

We then asked whether the map carries the worm's own way. One of its salt neurons answers a rise and lengthens runs
(ASEL), the other answers a fall and calls turns (ASER; Suzuki et al. 2008). Read from the map with one sign for each
connection, the two reach the same partners with the same signs: driving one or the other gives the same balance
between the neurons that command backward and forward movement (0.003 apart). What tells them apart in the animal is
not in a wiring diagram of this kind. It is in the neurons' activity at rest and in two receptors of opposite sign at
one synapse, which is also where the worm's learning of a salt level acts (Kunitomo et al. 2013; Hiroki et al. 2022).

Three things we take from this. A mapped wiring was not a short cut at this stage: with these rules the hand-laid map
is ahead by a wide margin. The wiring does carry something, where a touch at the nose turns the head, and it does not
carry our task, for a reason that belongs to the animal. And a model built from who connects to whom, with one sign
for each connection, misses the part of the worm's steering that lives in receptors. The limits: three lives for each
wiring; only the synapses onto the muscles learn; rate cells that are silent at rest; six sectors where our map has
160 sites. In a first run the rule could change the command's synapse from any of the 280 cells, not only from the 82
that reach a muscle. Each of the three wirings then scored 0.15 to 0.30 in the dark. That is a learned read-out and not the worm's
way out to its muscles, and we report it as that.

**The units.** A unit here is one number every 50 ms that stands for the activity of a small population. It has no
spikes, no dendrites and no chemistry of its own. There are six kinds of unit, and the units of one kind are all
alike. A neuron of *C. elegans* is one of 302 in the hermaphrodite (Cook et al. 2019), and each one is individual. The
neurons that have been recorded signal with graded potentials and no sodium spikes (Goodman et al. 1998), and some
fire calcium spikes (Liu et al. 2018). Signals also travel by peptides outside the synapses, so the wiring alone does
not tell what one neuron does to another (Randi et al. 2023). A fly's neuron is one of 139,255 (Dorkenwald et al.
2024) in about 8,400 types (Schlegel et al. 2024). Counting 244 units against 302 neurons is generous to the units.

## 7. What went wrong, and how we found it

A learned system that mostly works hides its faults well. We found the faults below by keeping every step of a life
and asking, for each learned number, what taught it.

1. **The teacher was not what its name said.** The "motion detectors" teach each head what its own movement does to its view. They compared three points, and on a still image they gave an output as large as a 0.6-degree turn gives. Rebuilt as mirrored correlators, they output exactly zero when nothing moves. This fault lay under every earlier result of the project's orienting work.
2. **One life in six was lost, and the first fix only moved the loss.** When the heads were born with a weak reflex instead of none, the lost life survived and two other lives were lost. Read step by step, all three lost lives went the same way. The head looked up to the end of its tilt. There, (a) a turn shifts the image by half as much, so a single reflex strength cannot be right, and (b) the ceiling is plain, so the teacher reads "no shift". The reflex was unlearned in 20 seconds, and a neck movement ended only when the reflex had brought the eye back. We fixed this by adding a sense (the neck senses its turn, so a movement ends where it was planned) and by removing an inconsistency (the eye makes its spontaneous movements while the neck turns). A real pan-tilt neck under a real ceiling has the same geometry.
3. **A seed is not a life.** The same seed, code and settings give the same head at birth but different lives. The GPU's renderer draws the same state differently on 0.7% of steps (a few pixels, one grey level, at a small moving shape), and a life amplifies the difference. The same seed run three times gives 0.26 to 0.31 in the dark, which is as wide a range as different seeds give. So we report lives, not seeds, and we do not judge a change by "that seed lived this time".
4. **A test that does not depend on luck** (*Figure 8*). We *put* every head into the state that trapped lives (tilt at its stop, eye at the corner of its orbit, reflex at zero) and examine it. 1 of 6 leaves the state with the head as it was, 2 of 6 with the sensed turn, and 6 of 6 with the eye free (in 6 to 66 seconds, with the reflex learned again).

<!-- figure goes here: `emergence/fig_escape.png` -->

The fixes ensured that no life is lost. They did not raise the share of time on the talking target (0.29 against 0.33
in the five good lives before).

**What was given afterwards, and we say so.** The head of this draft differs in four ways from the head on which those
fixes were made. All four are stated in section 2. First, a saccade is triggered by activity accumulated at a site
over a few steps, not by the winner of a single step. Second, the sound map is kept in the head's coordinates, and its
shift with eye position is built in as a primate's is, not learned. Third, each site of the eye's map samples its
patch at nine points instead of one (the bearing among targets is unchanged in paired lives). Fourth, two posture
reflexes bring the tilt back to level and send a saccade with no reason to move vertically to mid-height in the orbit.
With these reflexes, the gaze's height error among targets falls from 21-50 degrees to 8-14, with the bearing
unchanged in paired lives. The trapping state of item 2 also has a given way out: when put there, every head leaves
the stop in 1.6 seconds and is never at it again, and its reflex, set to zero, is back at 0.70 to 0.99 of the turn
after eight minutes (six of six). The level in the dark went from 0.29 to 0.38 with the first two. We count them as
gifts, not as findings.

## 8. Limits

- We used one simulated room of one shape. Ten lives were examined in recordings of real rooms. Two or three of them learn poorly, which ones changes with the head, and we do not know why. The real robot is not yet part of the claims.
- The measure is of bearing. In height, the gaze is 9 to 13 degrees from the talking target in the dark: a reflex brings the head near level, and the head does not aim in height at a voice.
- The shift of the sound map with eye position, the posture reflexes and the way out of the trapping state are given.
- A plugged ear is not absorbed with level differences alone. It is absorbed with timing cells, and those are not part of the standard head.
- By default the reflex has a single strength, and the head's pose pulls this strength.
- The teacher cannot tell "nothing to see" from "nothing moved".
- The fixation zone compares two sums that fall together when nothing is seen, so it can keep holding the gaze on nothing. In this room something always moves, so the problem does not show. Among prey, the zone held the gaze on nothing for up to twenty seconds. A floor under the hold (the zone holds only while it is itself active) ends this and changes none of the numbers here: in the dark, 0.39 on ten lives with the floor against 0.38 on five lives run beside them without it, and the control, the reflex and the eye's map are alike. The lives of this paper were run without the floor. The ear swap was not run with it.
- Readaptation times are the ages at the examinations, not rates, and they are not an animal's times.
- The orienting strategy is designed. The claim is about what calibrates and generalises inside it.
- The sizes, the real rooms, the second renderer, the changed bodies and the comparison with controllers were measured with the neck's range held at 15 degrees. The standard head now learns that range. In the lives where both settings were run they score alike. The real rooms have been run again (the same mean; other lives are the poor ones), as have the sizes up to 756 units (the same curve), and five adults of this head were carried from MuJoCo's renderer to Isaac Sim's; the three lives that lived in Isaac Sim, the changed bodies and the comparison with controllers were not run again.
- The two simulators share our own code for the sound and for the head's movement. A head carried from one to the other meets another picture, not another body.
- Lives last an hour or two of simulated time. Nothing here says what a month would do.

## 9. Next

The next stage is a body that advances and hunts: first a body that moves in bouts, as a fish larva does when it lines
itself up with its prey using small turns and short slow swims (Budick & O'Malley 2000), and then a body that walks.
That stage is under way and will be reported in a second paper, where the hunter's parts are set beside the wiring of
the larval zebrafish's brain as this paper sets the head beside the worm's.
The processing stages between the map and its movement will be laid out as a larva's are, with learning at their last
synapses. On the way to it we will need a childhood long enough for the large heads; a head that weighs its senses; a
teacher that a noisy image does not fool; and the real neck (two servos, a camera, two microphones), where we do not
render the images ourselves. We have also made advances on a later stage, language (hearing and speaking), which we
will report separately.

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

Each was checked against its source on 2026-12-09 (those of the worm's wiring on 2026-12-12 and 2026-12-13); the record, with links, is docs/paper/REFERENCES_CHECKED.md.

Aoyama & Kuriki 2017, Biomed Eng Lett 7:205 (ears swapped for four weeks). Azevedo et al. 2009, J Comp Neurol 513:532 (human neuron
count). Bermejo et al. 2020, Sci Rep 10:4562 (reversed hearing relearned with active movement). Brainard & Knudsen 1998, J Neurosci 18:3929 (the owl's
tectum shifts a microsecond a day). Budick & O'Malley 2000, J Exp Biol 203:2565 (the larval zebrafish's swimming, turning and prey capture). Burr, Morrone & Ross 1994, Nature 371:511 (saccadic suppression). Caron, Ruta, Abbott & Axel 2013, Nature 497:113 (random convergence of inputs in the fly's mushroom body).
 Cook et al. 2019, Nature 571:63 (the connectomes of both sexes of *C. elegans*). Craig 2002, Nat Rev Neurosci 3:655 (the body's own afferents, kept apart by kind). DCASE 2023 Task 3 results (dcase.community/challenge2023); Shimada et al. 2023, NeurIPS Datasets and Benchmarks, arXiv:2306.09126 (STARSS23). Dean, Porrill & Stone
2002, Proc R Soc B 269:1895 (decorrelation control). Dorkenwald et al. 2024, Nature 634:124 (the wiring diagram of an adult fly's brain). Evers et al. 2020,
IEEE/ACM TASLP 28:1620 (the LOCATA challenge). Fenyves et al. 2020, PLoS Comput Biol 16:e1007974 (the sign of each chemical synapse of *C. elegans*, predicted from gene expression). Gonshor & Melvill Jones 1976a, b, J Physiol 256:361, 381 (the reflex under
reversed vision). Goodman, Hall, Avery & Lockery 1998, Neuron 20:763 (graded signals in the neurons of *C. elegans*). Hassenstein & Reichardt 1956, Z Naturforsch B 11:513 (the correlation detector). Hiroki et al. 2022, Nat Commun 13:2928 (how a salt neuron's release sets the sign of its partner's answer in *C. elegans*). Hige, Aso, Modi, Rubin & Turner 2015, Neuron 88:985 (plasticity gated by dopamine at the Kenyon cells' output synapses). von Holst & Mittelstaedt 1950,
Naturwissenschaften 37:464 (reafference). Hörnstein, Lopes, Santos-Victor & Lacerda 2006, IROS, 1170-1176 (an audio-motor map learned with labels, then updated by vision). Iino & Yoshida 2009, J Neurosci 29:5370 (two mechanisms of the worm's chemotaxis: turns, and a gradual curving). Jardim-Messeder et al. 2017, Front Neuroanat 11:118 (neuron counts in carnivores; one cat, olfactory bulb excluded). Jay &
Sparks 1984, Nature 309:345 (auditory fields move with the eyes). Knapp & Carter 1976, IEEE Trans Acoust Speech Signal Process 24:320 (generalised cross-correlation). Knudsen &
Knudsen 1989, J Neurosci 9:3306; 1990, J Neurosci 10:222 (sound localisation recalibrated by sight in young owls). Knudsen & Konishi 1978, Science 200:795 (the owl's neural map of auditory space); 1979, J Comp Physiol 133:13 (the cues of sound localisation). Kunitomo et al. 2013, Nat Commun 4:2210 (the worm goes to the salt level it was fed at; the change is at one neuron's output). Lathuilière
et al. 2019, Pattern Recognit Lett 118:61 (gaze control by reinforcement). Lee, Rohrer & Sparks 1988, Nature 332:357 (the saccade as the average of the colliculus's active population). Liu, Kidd, Dobosiewicz & Bargmann 2018, Cell 175:57 (calcium action potentials in a neuron of *C. elegans*). Ma, May & Brown 2017, IEEE/ACM TASLP
25:2444. Miles & Lisberger 1981, Annu Rev Neurosci 4:273 (plasticity of the vestibulo-ocular reflex). Munoz & Wurtz 1995, J Neurophysiol 73:2313 (the colliculus's burst and build-up cells). Oldfield et al. 2020, eLife 9:e56619 (experience and prey capture in the larval zebrafish). Olkowicz et al. 2016, PNAS 113:7255 (bird neuron
counts). Payne 1971, J Exp Biol 54:535 (the barn owl locates prey by sound in the dark). Pierce-Shimomura, Morse & Lockery 1999, J Neurosci 19:9557 (the worm's turns follow how the concentration changes in time). Randi, Sharma, Dvali & Leifer 2023, Nature 623:406 (how signals travel between the neurons of *C. elegans*). Rucci, Tononi & Edelman 1997, J Neurosci 17:334; Rucci, Edelman & Wray 1999, IEEE Trans Robot Autom 15:96
(the owl's map aligned by value-dependent learning, in simulation and on a robot). Sasakura & Mori 2013, Curr Opin Neurobiol 23:92 (learning and memory in *C. elegans*). Schlegel et al. 2024, Nature 634:139 (the cell types of the fly's brain). Sperry 1944, J Neurophysiol 7:57 (the frog's rotated eye). Stein & Meredith 1993, MIT Press (the merging of the senses). Suzuki et al. 2008, Nature 454:114 (the worm's two salt neurons: one answers a rise, the other a fall). White et al. 1986, Phil Trans R Soc Lond B 314:1 (*C. elegans*). Willey, Inglis & Pearce 1937, J Exp Psychol 20:114 (hearing with the ears reversed). Witvliet et al. 2021, Nature 596:257 (the
worm's brain wired across development, eight animals). Xia & Frey Law 2008, J Biomech 41:3046 (a three-compartment model of muscle fatigue). Young 1928, J Exp Psychol 11:399 (hearing with the ears reversed). The chart's sources are in docs/RESEARCH_SCALE_CAPABILITIES.md.
