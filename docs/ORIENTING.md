# The orienting head: a reader's guide (2026-12-04)

The project's current experiment, in one page. The full dated record, with every number, correction and withdrawn
claim, is [EXPERIMENT_ORIENTING.md](EXPERIMENT_ORIENTING.md); what may be claimed is kept in
[PUBLISH.md](PUBLISH.md) (its last entries); an outside review is in
[revisiones_externas/2026-12-03-orientacion.md](revisiones_externas/2026-12-03-orientacion.md).

## The question
What can a head with a camera, two microphones and a neck acquire from its own activity, with local learning rules and
no backpropagation, no labels and no reward for orienting? And what happens when a sense is severed, added or changed?
Language is shelved for now (since 2026-12-02).

## The head
| part | what it is | code |
|---|---|---|
| the map (colliculus) | a retinotopic map of sites; each site holds a motor command (born at a third of its gain, with noise); sites compete; sight and sound are joined on it | `organic/orient.py` `CollicularHead` |
| the motor map's teacher | reafference: what its own commands did to the view teaches each site's command | `calibrate` |
| the sense of its own movement | a forward model from copies of its commands predicts the shift of the view; what still slips teaches it | `Reafference` |
| hearing | level differences between the ears in 16 bands, random "direction cells", a Hebbian map from them to the sites where something is seen while it sounds | `bind_sound` |
| turns as saccades | a command held, then rest, a latency before the next; nothing seen in movement drives or teaches | `saccadic` |
| the body's signals | a neck with metabolites, heat, fatigue and their afferents (an unfinished line) | `organic/body.py` |
| a person's head | an eye that jumps inside the camera's frame, a slow neck that follows, a learned vestibulo-ocular reflex | `organic/gaze_head.py` |

What is given and what is learned is stated for each part in the code's comments and in the record. In short: the
layout (a map, competition, saccades, the reflex's path) is given; every gain and every map is learned from its own
movement.

## How it is simulated
Nothing here is a physics simulation of a robot yet; the first real neck (two servos, a camera, two microphones) comes
after the simulations.
- **The simulated room** (`organic/sim_room.py`): a room with textured walls, furniture and three people who walk and
  talk. The picture is drawn by MuJoCo (used as a renderer, offscreen on the GPU) from a camera on the head, 113 by 80
  degrees; the neck is the head's own simple plant (a lag and a top speed), not a simulated joint. The sound is made
  with pyroomacoustics: each voice (real recorded speech, SpokenCOCO) is carried to two cardioid microphones through
  the room's impulse responses. One step is 50 ms; an hour of life takes about a quarter of an hour.
- **Real rooms** (`experiments/orient_starss.py`): STARSS23, recordings of real rooms with 360-degree video and
  four-channel sound. The head turns inside the recording; the dataset's labels are read only to score.
- **The page** (`experiments/gaze_exam.py`, kid-a live): a window moving in a flat camera's frame, on clips of faces.
- Labels of where people are never reach the learner; they are read from outside to score.
- Two faults of the simulated room found on 2026-12-04 and corrected as options: its lamp rode on the camera
  (`SIM_HEADLIGHT=0` for fixed lamps), and the head's motor noise shook it with no command (`MOTOR_NOISE_CV`).

## What stands today (simulation, three seeds, read directly in what was learned)
- The motor map learns the body (yaw slope 0.33 at birth to about 1) and relearns a motor made half as strong.
- A forward model of its own movement is learned from the slip of the view (slope about 1 against the true turn),
  also in the real rooms (0.89-1.04).
- Sight teaches the ears where sounds are; with the ears swapped the sound map is inverted and returns to the right
  side with experience, and stays there (exams to 120 minutes), with consecutive camera frames and no help from the
  simulator, once the turns are saccades.
- When a still talker stands beside a silent walker, the sound governs the turn.
- The person's head (an eye that saccades inside the camera's frame, a slow neck that follows; since 2026-12-04):
  it learns its eye's map and forward model, a vestibulo-ocular reflex and its neck's gain from nothing, brings its
  gaze to a talker 0.27-0.34 of talk time in the dark (controls 0.06-0.14), and after its ears are swapped is back at
  that level by the 120-minute exam on three lives of three. In real rooms two lives of three use their ears well.
- In real rooms (STARSS23), with saccadic turns and no help from labels (the neck-only head): the motor map 0.81-0.84, the forward model
  about 1, and in the dark a speaker in front 0.21-0.30 of speech time against 0.06-0.13 for the control, on three
  seeds.

## What does not stand, or not yet
- Claims withdrawn: that the body learned what fatigue means; that the map recalibrated to a turned camera in the first
  simulated room; any time or rate of readaptation (exams are at ages fixed beforehand; simulated minutes are not
  developmental time).
- Active against passive experience, rebuilt on 2026-12-04 (the passive head carried through another room by the
  active head's movements; three seeds, an hour each): the passive head learns where sounds are as well as the active
  one, and nothing of its body, and does not orient. First reading, to be repeated in other rooms and longer lives.
- Behaviour is modest everywhere (a talker in front about a quarter of the time against a tenth for the controls).
- The orienting strategy is designed (saccades, competition, fusion); what is learned is the calibration within it.
- Not yet done: held-out bodies and rooms with the rules fixed; lives longer than two hours; the real robot.

## Run it
```
python -m venv .venv && .venv/bin/pip install -r requirements.txt
BABBLE_SACCADES=1 FIXATION=1 PROPRIO=1 SOUND_HORIZON=1 SOUND_YAW_ONLY=1 SOUND_SCALING=1 S_MEAN_RATE=0.001 \
REAFF=1 SACCADIC=1 MOTOR_NOISE_CV=0.1 SIM_HEADLIGHT=0 SEED=0 .venv/bin/python experiments/orient_sim.py   # the senses test
SEED=0 .venv/bin/python experiments/orient_gaze.py                     # the person's head (in progress)
```
The voices and the real-room recordings are not in the repository (data stays local); `organic/sim_room.py` and
`experiments/orient_starss.py` say where they are read from.
