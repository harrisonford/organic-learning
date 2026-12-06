# Exploring Emergent Intelligence through Organic Learning

**Draft 1 of the emergence paper, 2026-12-05. Not for circulation.** The full dated record,
with every number, correction and withdrawn claim, is docs/EXPERIMENT_ORIENTING.md; what may be claimed is kept in
docs/PUBLISH.md.

## Abstract

Animals with more neurons do more, and what they do appears in an order: the nematode *Caenorhabditis elegans*, with 302
neurons, steers toward food; a zebrafish larva (*Danio rerio*) of a hundred thousand tracks prey with its eyes; a
fruit fly (*Drosophila melanogaster*) of the same size turns toward a sound; a barn owl (*Tyto alba*) re-aims its
hearing by sight when its world is shifted; a cat joins sight and sound; a person talks. We ask whether
abilities appear the same way in a machine that is grown rather than trained: a learner with local learning rules,
no backpropagation, no labels and no reward for the ability in question, whose size we raise step by step along that
ladder of species. This paper is the first rung. A head with a camera, two microphones, an eye that jumps inside the
camera's frame and a slow neck is born with a rough map, a drive to look at what changes, and movements that fall
short: every command moves it a third of what it should. Nothing fixes that strength: from its own activity it
calibrates its eye and its neck, learns a reflex that holds its gaze while its head turns, and lets what it sees
teach its ears where sounds are. In a simulated room with three people who walk and talk, after an hour of life it
brings its gaze to whoever is talking with its camera dark: 0.29 of the talk time on average, against 0.08 for a
control that hears another room. With its ears swapped it looks away from every talker at once (0.02), and by sight
alone it is back at 0.29 two hours later. It carries to rooms it never lived in, to a second renderer (0.31), to
recordings of real rooms (0.25 against 0.10) and to bodies it never had. It has 244 units and about 5,500 learned
connections: fewer units than *C. elegans* has neurons. The ability appears between 64 and 108 units and does not
improve with more. Typical controllers given the
microphones' geometry, or labels, do better in the dark (0.42 on average) and cannot recover from swapped ears. We report what is given and what is learned, and
the faults we found on the way, one of which sat under every earlier result.

## 1. The idea: abilities that appear with size

*Figure 1, `emergence/fig_ladder.png`, is the picture this paper starts from.* Across animals, counted neurons run
over nine orders of magnitude, and abilities are not spread evenly along them. Some are there with a few hundred
neurons (moving toward what is good: the nematode *Caenorhabditis elegans*, 302 in the adult hermaphrodite). Some need about a hundred thousand (tracking prey with the
eyes: the zebrafish larva; turning toward a sound: the fruit fly, 139,255 neurons in its brain). Some are known
only from brains of hundreds of millions and more (the barn owl, about 690 million, hunts in the dark by hearing and
realigns its map of sound to its eyes when prisms shift its view; the cat, 1.2 billion, joins sight and sound in one
map). Language is known from one brain of 86 billion. There are documented absences too: a frog, with some 16
million neurons, never corrects its strike after an eye is rotated.

The usual way to get an ability into a machine is to train for it: a loss that names the ability, and gradients
sent back through every layer. A brain is not made that way. It grows, its parts learn by rules that use only what
is at hand at each connection, and nobody rewards a newborn for calibrating its eye movements. So the question of
this project is a different one: **if a learner is built the way a nervous system is built, and is made larger step
by step, which abilities appear, at what size, in what order, and do they hold outside the conditions they appeared
in?** We call an ability *emergent* here when three things hold, all decided before measuring: (1) it is absent in
the controls (a newborn, a learner with its learning switched off, a head fed another room's sound); (2) it grows
over the learner's life with no signal that names it; (3) it generalises: to rooms, people and voices never met,
after a sense is taken away or changed, after the body changes.

There is another way to say what is at stake. The strongest systems of today are tall and narrow: one plays chess
better than any person and does nothing else. Nervous systems are the other way about: at every size they do many
things at once, and a larger one does more things and does each better. Training for an ability raises one column.
A learner in which abilities emerge as it grows is a way to gain height without giving up breadth: to scale
horizontally as well as vertically. This paper measures one ability at one rung; the claim to breadth rests on the
rungs that follow.

The plan is a ladder, each rung a species' ability and the size at which animals show it: orienting first (this
paper), then the senses joined and re-aimed, then recognising, and on toward language. At every rung the same three questions: does it emerge, does it generalise,
and how large did the learner have to be.

## 2. The first rung: a head that orients

**The body.** A camera (113 by 80 degrees), two microphones 18 cm apart, an eye that is a window of 60 by 40
degrees moving inside the camera's frame (within 26 degrees aside and 20 up or down of the frame's middle, as an
eye in its orbit), and a neck that pans and tilts slowly (60 degrees a second at most, tilt to 40 degrees). As in a person, the eye moves fast and the neck follows.

**What is given and what is learned.** Each part is born rough, as a newborn's is laid out before birth, and is
tuned by the head's own movement. Nothing is learned with a label or a reward.

| part | given at birth | learned, and from what |
|---|---|---|
| the map: 160 sites over the eye's window, which compete; the winner moves the eye | a rough layout; each site's command a third of the turn it should make | each site's command, from what its own saccades did to the view |
| the eye | it moves in jumps, makes spontaneous ones, and is drawn to what changes | what its own movement does to the picture, from the slip its command does not explain |
| the reflex from neck to eye | there, at a third of its strength | its strength, from the slip left while the neck turns |
| the neck | it follows the eye when the eye rests far from the middle; it feels how far it has turned | its gain, from the turn felt against the command sent |
| the ears | 32 direction cells, random mixtures of the level difference in 16 bands, tuned to nothing | where sounds are on the map, from what is seen changing while something sounds |

The motion signal that teaches the first three is a pair of mirrored correlators (Hassenstein and Reichardt's
detector), which answers exactly nothing on a still picture. That sentence cost us a night; see section 6.

**Its size, counted.** 160 sites, 32 direction cells, 32 ear channels, and 20 motor and model units: 244 units,
and 5,476 learned connections. A unit here is a rate unit, not a neuron, and stands for many. Counted as it is, the
head sits below *C. elegans* on Figure 1.

### The units and their dynamics

*Figure 7, `emergence/fig_architecture.png`, is the whole head.* Everything runs in steps of 50 ms. There are six
kinds of unit; each is a rate unit (a number that stands for the activity of a small population), and each is
described here by what it computes in one step.

**Sites of the eye's window (160).** A grid of 16 by 10 places, 3.75 by 4 degrees apart, each reading the light at
its place in the camera's frame. What a site passes on is not the light but its *change that the eye's own movement
does not explain*: the light now, less the light a step ago read where the forward model says the picture came
from. An eye that predicts its own movement well sees a still room as still while it moves.

**Motion detectors (the teacher's sense).** Pairs of mirrored correlators, after Hassenstein and Reichardt, at four
distances (1, 3, 6 and 12 degrees) along each axis. One half-detector compares the light now at a point with the
light before at a point a little further one way; its mirror compares the other way; the detector's answer is their
difference over their sum, between -1 and 1, pooled over the window. Summed over the distances this is the *slip*:
which way, and roughly how much, the picture still moves after the predicted shift is taken out. On a still picture
the two halves are equal and the answer is exactly zero.

**Direction cells of the ears (32).** Each ear's sound of the last 50 ms is split into 16 bands (150 to 7,900 Hz);
the input is the level difference between the ears in each band. A direction cell is a random weighted sum of the 16
differences plus a random threshold, cut at zero; the 32 are normalised together, and each then gives its departure
from its own slow average (about 50 s), so that what every sound shares excites nothing. They are born random and
never change: they are not tuned to directions, they only differ from one another.

**The map (160 sites, the same grid).** A site's excitation is what it sees changing, raised where a sound agrees:
`e = change x (1 + sound) + 0.3 x sound`, and `e = sound` in the dark. `sound` at a site is the direction cells'
activity through the learned sound map, with each site's incoming weights held to one norm (synaptic scaling) so
that the sites taught most do not win by size; two ears without pinnae tell no height, so a sound excites the two
rows at the eye's own level. Sites compete: the map acts only if its peak stands above four times its median, and
then a site counts by its excitation to the eighth power, which leaves one locus.

**The saccade generator.** A locus must stand out for 0.2 s (the rise to threshold of the colliculus's build-up
cells). Then the command at the locus, the weighted mean of the sites' learned commands, is sent as a burst of 0.1 s;
during the burst and until the eye is at rest, nothing seen drives or teaches (saccadic suppression). When nothing
stands out, a spontaneous saccade is made in a random direction, up to 15 degrees, followed by a hold of about 0.6 s;
and the gaze is held, with no spontaneous saccade, while the sites at the fovea have been more active over the last
second than the map as a whole (the fixation zone). The eye is a first-order plant: each step its speed goes 80% of
the way to what the command asks, up to 400 degrees a second, inside its orbit. Commands carry noise in proportion
to their size (a tenth).

**The neck and the reflex.** When the eye rests more than 15 degrees from the middle of its orbit, the neck turns
toward where the eye looks: its command is the eye's place times the neck's learned gain, renewed every step; the
neck is slow (each step 30% of the way to the commanded speed, at most 60 degrees a second). The movement ends when
the eye is back within 5 degrees of the middle or when the neck feels it has turned as far as the eye was out. All
the while the reflex turns the eye back by what the neck's command is predicted to do to the picture, so that the
gaze stays where it was while the head comes round under it.

### The learning rules

Each rule uses only what is present at the connection it changes; none sends an error back through another part.

| what | rule, in one step | who teaches |
|---|---|---|
| the eye's forward model `F` (2 x 8 weights) | copies of the last commands at four time constants (10 to 300 ms) make a vector `u`; the predicted shift is `F u`; then `F <- F - 0.03 x slip x u / (0.02 + u.u)` | the slip left in the picture |
| the eye's motor map `M` (160 commands) | over the last 0.5 and 1.5 s, the summed predicted shifts say which site's place the view moved by; that site's command moves a twentieth of the way to the mean command sent over that time | its own movements, through the forward model |
| the reflex `Fn` (2 x 8 weights) | as the forward model, with copies of the neck's command (50 to 400 ms) and rate 0.01, taught only while the eye itself is at rest | the slip left while the neck turns |
| the neck's gain `Wn` (2 x 2) | at the end of a movement, `Wn <- Wn + 0.1 x (C - Wn D) D' / (D.D)`, with `C` the command sent and `D` the turn felt | the turn the neck feels |
| the sound map `A` (32 x 160) | while the eye is at rest and one place in view stands out as something sounds: `A <- A + 0.02 x s v' - 0.0005 x A`, with `s` the direction cells and `v` the sharpened locus | what is seen changing while it sounds |

Two things follow from the last row. The ears are taught only by coincidence with sight, so a head that never sees
has no teacher for them (section 3, raised blind). And when the ears are swapped the same rule goes on writing, now
with the new ears' cells, while the old weights decay: the map is rewritten by living, with nothing told to it.

### One moment of its life

Someone to the left begins to talk while the head looks ahead. The left ear is louder in most bands; a pattern of
direction cells departs from its average; through the sound map it excites sites on the left of the map's middle
rows. If the camera is on and the talker's face moves there, sight and sound agree and that locus stands out twice
over. After 0.2 s the saccade generator fires the command stored at that locus and the eye jumps; the forward model
predicts the jump's shift, so the room does not appear to move. The eye now rests 20 degrees left in its orbit: the
neck begins to turn left, the reflex turns the eye right by as much, the gaze stays on the face, and the movement
ends with the eye near the middle of its orbit and the head facing the talker. Whatever was wrong in any of this
(the jump fell short, the picture slipped while the neck turned, the neck turned too far) is exactly what teaches
the next one.

**The world.** A room of 6 by 5 by 3 metres with textured walls, furniture and three people who walk and talk in
turns, drawn by MuJoCo from the head's camera; the sound is real recorded speech carried to the two microphones
through the room's acoustics (pyroomacoustics). The same room is also drawn by Isaac Sim behind the same interface.
Real rooms are recordings with 360-degree video and four-channel sound (STARSS23) inside which the head turns. No
label of where anyone is ever reaches the learner; labels are read from outside to score. One step is 50 ms. A life
is 30 minutes with eyes alone and then 30 with eyes and ears; every examination is in rooms never lived in, from
two starting directions, with learning off.

## 3. What emerges

All numbers in this section are with the head as it stands on 2026-12-05 (section 6 says how it got there). The
measure: of the time someone is talking, the share with the gaze (neck plus eye) within 15 degrees of the talker.

**It learns its body.** After the eyes' life the eye's map asks for 0.73 to 0.79 of the right turn (born at 0.33)
and 0.94 to 1.05 by the end; its forward model predicts 0.94 to 0.97 of its own turns; the neck's gain settles at
1.01 to 1.04. Six lives of six.

**Sight teaches the ears, and the head orients by sound alone** (*Figure 2, `emergence/fig_dark.png`*).

| life | both senses | ears off | camera dark | control (dark, another room's sound) |
|---|---|---|---|---|
| 0 | 0.31 | 0.12 | 0.27 | 0.07 |
| 1 | 0.30 | 0.10 | 0.29 | 0.07 |
| 2 | 0.33 | 0.09 | 0.31 | 0.13 |
| 3 | 0.31 | 0.14 | 0.29 | 0.07 |
| 4 | 0.28 | 0.10 | 0.27 | 0.08 |
| 5 | 0.30 | 0.11 | 0.29 | 0.06 |

A newborn scores 0.08 to 0.12. With the camera dark the adult is on the talker three to five times as often as its
control, on six lives of six; a second set of six lives with the sound's map kept in the head's coordinates gives
0.27 to 0.29 against 0.07 to 0.14. Read directly, the learned map points to the talker's side in 0.71 to 0.87 of
readings. Nothing in the head was told what a voice is or where one was. Examined in the dark as its life with
ears goes on (nine lives, at ages fixed beforehand), it starts at chance (0.07 to 0.12), is above it within two to
ten minutes, reaches its level by 10 to 45 minutes and stays there to four hours (0.27 to 0.34 at 240 minutes,
three lives); not smoothly: two lives pass below chance at five minutes, their map pointing the wrong way for a
while, and are back by ten to fifteen.

**A sense taken away.** Cut the camera of an adult and it orients as well by ear (0.27 to 0.31) as with both
senses (0.28 to 0.33). Cut its ears and it falls to 0.09 to 0.14: in this room, orienting to a talker is done by
ear, and sight's part was to teach the ear.

**A sense never had.** A head that lives its whole hour with the camera dark has ears and no teacher for them, and
no slip to calibrate anything by. After that hour it is where it was born: its eye's map still asks for a third of
the turn (0.33), its reflex is at its inborn third, and with both senses switched on for the first time it looks at
a talker 0.07, 0.08 and 0.10 of the talk time, as a newborn does; in the dark 0.08, 0.08 and 0.09, the same as its
control (three lives). Sound alone, in this head, teaches nothing: what a sound *means* (a place to look) is given
to it by sight. And a head that lives its hour with eyes and no ears learns its body as any other, and has no map of
sound when its ears are switched on: in the dark 0.08, 0.10 and 0.09, the same as its control (three lives).
Nothing about where sounds are is inborn here. Sight alone gives the body and no hearing; hearing alone gives
nothing; the two together give orienting by ear.

**A sense changed: the ears swapped** (*Figure 3, `emergence/fig_swap.png`*). Copies of the adult live on with the
wires of the two ears exchanged, and are examined in the dark at ages fixed beforehand.

| life | before | at once | 10 min | 30 min | 60 min | 120 min |
|---|---|---|---|---|---|---|
| 0 | 0.29 | 0.01 | 0.02 | 0.01 | 0.02 | 0.29 |
| 1 | 0.31 | 0.02 | 0.02 | 0.02 | 0.31 | 0.27 |
| 2 | 0.29 | 0.02 | 0.03 | 0.22 | 0.32 | 0.31 |
| 3 (the life filmed) | 0.29 | 0.01 | 0.03 | 0.01 | 0.02 | 0.27 |

At once every head looks *away* from the talker, below its own control (0.06 to 0.12): its map is the mirror of
the ears it now has. The map is found back on the right side at the 30-minute examination in one life, at the
60-minute one in another, at the 120-minute one in the other two, and where it is back the gaze is back at its old
level. It does not pass through "no map": the map's agreement with the talker's direction stays near -0.6 and is
then found near +0.6. This is the barn owl's prism experiment, run on a head of 244 units. We give the ages of the
examinations and not a rate: simulated minutes are not an animal's time, and (section 6) the age at which a given
life is found readapted is that life's own chance.

**A body never met** (six bodies, three lives each). Copies of the adult wake in a changed body and live
on; examined at once and 10, 30 and 60 minutes later.

| body | what is misread at once | read right again | gaze on the talker, at once -> an hour later | lives |
|---|---|---|---|---|
| eye half as strong | the eye's map: 0.50 | 0.98-1.01 at 60 min | 0.26-0.28 -> 0.30-0.32 | 3 of 3 |
| eye half again as strong | the eye's map: 1.5 | 1.13-1.15 at 60 min | 0.27-0.31 -> 0.29-0.34 | 3 of 3 |
| neck half as strong | the neck's gain: 0.51 | 1.02-1.03 at 10 min | 0.23-0.26 -> 0.27-0.35 | 3 of 3 |
| neck half again as strong | the neck's gain: 1.52 | 1.01-1.02 at 10 min | 0.28-0.30 -> 0.28-0.33 | 3 of 3 |
| neck sluggish | nothing misread; the neck's gain follows (1.07-1.10) | | 0.26-0.30 -> 0.29-0.31 | 3 of 3 |
| orbit narrower | nothing misread | | 0.26-0.27 -> 0.23-0.33 | 3 of 3 |

The stronger eye and the weaker neck are the two bodies an earlier version of this head could not absorb (its
reflex ran to twice the turn or lost its sign). With the weaker neck the reflex is wrong at once (1.3 to 1.7 of
the turn: it was right for the old neck) and is learned again.

**Another renderer, and real rooms.** In the same room drawn by Isaac Sim: in the dark 0.29 against 0.06, 0.35
against 0.07 and 0.30 against 0.13, on three lives of three. In recordings of real rooms (40 lived in, 8 never met
for the examinations): gaze on the speaker with the camera dark **0.32 against 0.11 for the control, 0.24
against 0.10 and 0.18 against 0.10**, on three lives of three. The version of this head before the mends of section 6
was above its control on none of three lives there.

**An emergent reading: the head learns the geometry of its own neck.** A pan-tilt neck turns about the vertical, so
when the head is tilted, a turn of the neck shifts the picture by less: by the cosine of how high the gaze points.
If the reflex is allowed one strength per range of elevation (five sets of weights, born identical, taught by the
same slip), then looking level and down the sets come to 1.07 to 1.13 at 0 degrees, 0.79 to 0.85 at 30 degrees
down and 0.39 to 0.46 at 60 down, on three lives; the cosine gives 1.00, 0.87, 0.50 (*Figure 4,
`emergence/fig_geometry.png`*). Looking up they come to 0.7 to 0.8 and then to nothing: the room's ceiling is plain,
and there is nothing there to learn from. Nobody told the head a cosine. This reading makes the reflex twice as
exact near level and changes nothing in how often the gaze is on the talker (0.29 and 0.29), so we report it as a
reading of what was learned, not as an improvement.

**Against typical controllers** (three seeds). The same room, the same examinations and the same measure, for what an
engineer would put in the head's place. Each is *given* what the head has to learn: a body with the right gains and
a perfect reflex, and a way of telling where a sound is that is built or fitted from outside. (1) An oracle told the
talker's true direction: the ceiling for this body in this room, where talkers change, walk and stand behind the
head. (2) The classical controller: the delay between the microphones by generalised cross-correlation with phase
transform, turned into an angle with the known spacing of the microphones; no learning. (3) A linear map and (4) a
small network trained by backpropagation, both fitted with the simulator's true directions as labels, from the same
16 bands the head's direction cells get. Each is examined in the dark, with another room's sound, and with the ears
swapped, where none of them can do anything: nothing in them learns while they run. The oracle has the talker in
its gaze 0.66 to 0.67 of the talk time: that is the ceiling. The engineered and the supervised controllers reach
0.38 to 0.49, this head 0.27 to 0.31, with nothing told to it about its microphones and no label. With the ears swapped
every one of them looks away from the talker (0.00 to 0.06) and stays so; this head is back by the 120-minute
examination. The baselines were also given right motor gains and a perfect reflex, which the head has to learn.
Crossing the two on three adults says what the gap is made of: the classical hearing driving the head's own learned
body reaches 0.34, 0.43 and 0.34 (the heads as they are: 0.29, 0.30, 0.28), and the head's own learned hearing
driving the ideal body 0.37, 0.38 and 0.36 (classical hearing with the ideal body, in the same rooms: 0.41, 0.48,
0.40). Each part is worth about a quarter of the head's level, and neither is the whole gap.

| system | given from outside | camera dark | control | ears swapped | after living with them |
|---|---|---|---|---|---|
| this head | the layout of section 2 | 0.27-0.31 | 0.06-0.13 | 0.01-0.02 | 0.27-0.31 (by the 120-minute examination) |
| oracle | the talker's direction | 0.66, 0.67, 0.67 | | | |
| cross-correlation + controller | microphone geometry, body's gains | 0.39, 0.49, 0.38 | 0.07, 0.07, 0.13 | 0.03, 0.01, 0.05 | cannot change |
| linear map with labels | labels, body's gains | 0.40, 0.44, 0.38 | 0.06, 0.07, 0.14 | 0.06, 0.01, 0.04 | needs new labels |
| network (backprop) with labels | labels, body's gains | 0.43, 0.46, 0.41 | 0.08, 0.10, 0.12 | 0.00, 0.00, 0.03 | needs new labels |

**Beside published systems.** Most published work reports an error in degrees toward a still or single source, not
time on a talker among several people who walk, so the contrast is of kind (what is given, what adapts) more than
of number (docs/RESEARCH_ORIENTING_BASELINES.md has the survey and marks what was read at the source).

| kind of system | needs labels | needs reward | adapts while it runs | reported |
|---|---|---|---|---|
| engineered localisation and tracking (LOCATA challenge, real room; Evers et al. 2020) | no | no | no | mean azimuth error 7-16 degrees with a binaural array, 0.7-9 with 12 microphones |
| network on binaural cues plus a head turn (Ma, May & Brown 2017) | yes | no | no | 95-96% of sources within 5 degrees, simulated rooms |
| deep networks on the real-room recordings we also use (DCASE 2023 task 3, STARSS23) | yes | no | no | localisation error 20.5 degrees (baseline), 11-13 (best); F-score at 20 degrees 29% and 63-64% |
| reinforcement learning of gaze (Lathuilière et al. 2019) | no | yes (a speaker in view) | not tested | 48% above a hand-made policy on its reward, about 150,000 steps |
| a sound-to-movement map taught by a face detector on a humanoid head (Hörnstein et al. 2006) | sight as teacher | no | small changes claimed; no swap tested | under 1 to 6 degrees |
| a model of the owl's tectum on a real pan head, camera and two microphones (Rucci, Edelman & Wray 1999) | no | a scalar "value" signal | yes: a shifted image, a changed motor gain | 1.5-2.2 degrees to static sound sources, after about 15,000 targets |
| this head | no | no | yes: swapped ears, changed bodies | gaze on the talker 0.27-0.31 of talk time in the dark, three people walking |

The closest relative is the owl model of Rucci and colleagues: the same ingredients (a camera, two microphones, a
map aligned by sight) on a real pan head, and it recovers from a shifted image and a changed motor. It differs in
what teaches: there a value signal, released when a target is foveated, gates the learning (without it their model
does not adapt), and the targets are still lamps with loudspeakers. Here the sound map is written by plain
coincidence of sound with seen change, with no value signal, among people who walk and take turns. We found no
earlier report of a robot or model readapting after its two microphones are swapped (the owl models shift the
image), and none of time on a talker in the dark among several people.

**Beside animals and people.** Here the head is *more* plastic than what it is modelled on, and that is a limit, not
a boast. Owls shift their map over weeks (the tectum's tuning moves about a microsecond a day: Brainard & Knudsen
1998) and adults hardly at all. People who wear their ears swapped for days to weeks mostly go on hearing unseen
sounds reversed (Young 1928; Willey, Inglis & Pearce 1937; Aoyama & Kuriki 2017), though with active head movement
and feedback most relearn in about 90 minutes (Bermejo et al. 2020). The gaze-holding reflex in people changes by a
quarter in 16 minutes of reversed vision and takes a week to reverse (Gonshor & Melvill Jones 1976); ours can be
unlearned in 20 seconds (section 6). A life here is an hour and must learn everything in it, so every rate is set
fast; rates that fall with age are what biology does and what this head does not yet do.

## 4. Does it generalise?

Against the three conditions of section 1:

| condition | what was measured | holds? |
|---|---|---|
| absent in controls | newborn 0.08-0.12; another room's sound 0.06-0.13; ears off 0.09-0.14 | yes, six lives of six |
| grows with no signal that names it | maps and gaze from birth to adult; no label, no reward | yes |
| rooms, people, voices never met | every examination is in rooms never lived in | yes |
| a sense removed | camera dark: as good as both senses | yes |
| a sense changed | ears swapped: back by the 120-minute examination, four of four | yes |
| a sense never had | raised blind, raised deaf | as expected with one sense missing from birth: raised blind, nothing is learned; raised deaf, the body and no map of sound (three lives of three each) |
| the body changed | six bodies never met | yes: six of six bodies, three lives each |
| another renderer | Isaac Sim | three lives of three |
| the real world | recordings of real rooms; then a real pan-tilt neck with a camera and two microphones | recordings: three lives of three above their control (0.32, 0.24, 0.18 against 0.10-0.11); the robot is next |

What this is not: the strategy of orienting (a map, competition, saccades, sight teaching sound) is designed, after
the superior colliculus. What emerges is the calibration inside it and the use of a sense that was never rewarded.
And the behaviour is modest: a talker is in the gaze a little under a third of the time.

## 5. How large does it have to be?

The head above has 244 units. To find where the ability first appears, the same head is born at other sizes (the
map's sites and the ears' direction cells scaled together; everything else as it is) and lives the same life:

| sites | direction cells | units | learned connections | camera dark / control | lives that orient |
|---|---|---|---|---|---|
| 8 (4 x 2) | 4 | 64 | 84 | 0.08-0.09 / 0.06-0.10 | 0 of 3 |
| 24 (6 x 4) | 8 | 84 | 276 | 0.26 / 0.07, 0.17 / 0.09, 0.14 / 0.09 | 1 of 3 fully, 2 weakly |
| 40 (8 x 5) | 16 | 108 | 756 | 0.25-0.30 / 0.06-0.10 | 3 of 3 |
| 160 (16 x 10) | 32 | 244 | 5,476 | 0.27-0.31 / 0.06-0.13 | 6 of 6 |
| 640 (32 x 20) | 64 | 756 | 42,276 | 0.30-0.31 / 0.08-0.13 | 3 of 3 |
| 8 (4 x 2) | 16 | 76 | 180 | 0.19 / 0.09, 0.19 / 0.08, 0.10 / 0.09 | 2 of 3 weakly |
| 24 (6 x 4) | 16 | 92 | 468 | 0.31 / 0.06, 0.25 / 0.08, 0.18 / 0.09 | 3 of 3 (one weakly) |
| 40 (8 x 5) | 4 | 96 | 276 | 0.17 / 0.05, 0.21 / 0.09, 0.10 / 0.08 | 2 of 3 weakly |
| 40 (8 x 5) | 8 | 100 | 436 | 0.24 / 0.06, 0.24 / 0.09, 0.09 / 0.09 | 2 of 3 |
| 96 (12 x 8) | 24 | 172 | 2,532 | 0.28 / 0.08, 0.32 / 0.07, 0.18 / 0.12 | 3 of 3 (one weakly) |
| 360 (24 x 15) | 48 | 460 | 18,036 | 0.32 / 0.07, 0.30 / 0.08, 0.28 / 0.13 | 3 of 3 |
| 2,560 (64 x 40) | 128 | 2,740 | 332,836 | 0.31 / 0.07, 0.32 / 0.10, 0.31 / 0.12 | 3 of 3 |
| 5,760 (96 x 60) | 192 | 6,004 | 1,117,476 | 0.28 / 0.07, 0.28 / 0.08, 0.28 / 0.10 | 3 of 3 |

(*Figure 5, `emergence/fig_size.png`*.) With 64 units the head learns part of its body (its eye's map asks for 0.69
to 0.78 of the right turn) but does not come to look at a talker: in the dark it is at its control. With 108 it
does, as well as with 244. With 84, between them, one life orients as well as the larger heads and two do so weakly
(about one and a half times their control). So in this room the ability comes in between 64 and 108 units, by
degrees and by lives, not at one size. And above it, size adds nothing here: from 108 units to 6,004 the head stays
at the same level (0.28 to 0.31 on average), and the larger ones are slower to calibrate their eye (more sites,
each taught less often). Two
things grow together between those sizes, the map's grain (15 against 7.5 degrees a site) and the ears' direction
cells (4 against 16). Varied one at a time (the four rows of 76 to 100 units), neither alone is the missing part: a
coarse map with many direction cells orients weakly, and so does a fine map with few. Each step in either one
helps, and the heads fall roughly in the order of the connections they can learn between the two (cells times
sites): at its control with 84, weak or partial with 180 to 436, all three lives orienting with 468, fully with 756.
The third life's rooms are the hardest at every size and are the last to be won. (Three lives a size, one exam
each: an order, not a law.) Two cautions about reading this against Figure 1. First, the
animals that show sound-guided orienting with recalibration have 10^5 to 10^9 neurons, most of them doing other
things; the comparison says how little the ability itself needs here, not how small an owl could be. Second, a
larger head is not a better one unless something asks for the size: the ladder's next rungs are where size should
begin to matter, and saying at which size each ability appears is the purpose of the whole project.

## 6. What went wrong, and how we found it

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
4. **A test that does not depend on luck** (*Figure 6, `emergence/fig_escape.png`*). Every head is *put* into the
   state that trapped lives (tilt at its stop, eye at its orbit's corner, reflex nil) and read: 1 of 6 leaves it
   with the head as it was, 2 of 6 with the felt turn, 6 of 6 with the eye free (in 6 to 66 seconds, the reflex
   learned again).

What the mends bought is that no life is lost. What they did not buy is a higher share of time on the talker: it
is, if anything, slightly lower than in the five good lives before (0.29 against 0.33), and we do not yet know why.

## 7. Limits

- One simulated room of one shape; three lives in recordings of real rooms; the real robot is not yet in the claims.
- The reflex is one strength by default and is pulled between 0.5 and 0.9 of the turn by the head's pose; under a
  plain ceiling it is lost and learned again.
- The teacher cannot tell "nothing to see" from "nothing moved".
- Times of readaptation are ages of examinations, not rates, and are not an animal's times.
- The orienting strategy is designed; the claim is about what calibrates and generalises inside it.
- Lives are an hour or two of simulated time. Nothing here says what a month would do.

## 8. Next

The real neck (two servos, a camera, two microphones), where the pictures are not drawn by us; the sizes below and
above this head; a learner whose number of stages between sense and muscle is grown, not set; and the next rung of
the ladder, where sight and sound are joined for more than turning. We have also made advances on a later rung,
language (hearing and speaking), which will be reported on their own.

## Statement on the use of AI

The experiments were designed, run, read and written up with an AI assistant working beside the author, who set the
questions, the constraints and the direction and reviewed the claims. Every number in this draft comes from a run
recorded in docs/EXPERIMENT_ORIENTING.md.

## Code and data

Code: this repository (organic/gaze_head.py, organic/orient.py, organic/sim_room.py, organic/isaac_room.py;
experiments/orient_gaze.py and its companions). The voices and the real-room recordings are not in the repository.

## References (to be completed and each opened before sending)

Aoyama & Kuriki 2017, Biomed Eng Lett 7:205 (ears swapped for four weeks). Azevedo et al. 2009 (human neuron
count). Bermejo et al. 2020, Sci Rep 10:4562 (reversed hearing relearned with active movement). Bizzi, Polit &
Morasso 1976, J Neurophysiol 39:435 (final head position). Brainard & Knudsen 1998, J Neurosci 18:3929 (the owl's
tectum shifts a microsecond a day). Burr, Morrone & Ross 1994 (saccadic suppression). Chen et al. 2020, ECCV
(SoundSpaces). DCASE 2023 Task 3 results; Shimada et al. 2023, arXiv:2306.09126 (STARSS23). Dean, Porrill & Stone
2002, Proc R Soc B 269:1895 (decorrelation control). Dorkenwald et al. 2024 (fly connectome). Evers et al. 2020,
IEEE/ACM TASLP (the LOCATA challenge). Gonshor & Melvill Jones 1976, J Physiol 256:361, 381 (the reflex under
reversed vision). Hassenstein & Reichardt 1956 (the correlation detector). von Holst & Mittelstaedt 1950
(reafference). Hörnstein, Lopes, Santos-Victor & Lacerda 2006, IROS (an audio-motor map taught by vision). Jay &
Sparks 1984 (auditory fields move with the eyes). Knapp & Carter 1976 (generalised cross-correlation). Knudsen &
Knudsen 1989, 1990; Knudsen & Konishi 1979 (the barn owl's map of sound and its recalibration by sight). Lathuilière
et al. 2019, Pattern Recognit Lett 118:61 (gaze control by reinforcement). Ma, May & Brown 2017, IEEE/ACM TASLP
25:2444. Miles & Lisberger 1981 (plasticity of the vestibulo-ocular reflex). Olkowicz et al. 2016 (bird neuron
counts). Rucci, Tononi & Edelman 1997, J Neurosci 17:334; Rucci, Edelman & Wray 1999, IEEE Trans Robot Autom 15:96
(the owl's map aligned by value-dependent learning, in simulation and on a robot). Sperry 1943 (the frog's rotated
eye). Stein & Meredith 1993 (the merging of the senses). White et al. 1986 (*C. elegans*). Willey, Inglis & Pearce
1937; Young 1928 (hearing with the ears reversed). The chart's sources are in docs/RESEARCH_SCALE_CAPABILITIES.md.
