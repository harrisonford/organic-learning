# Typical models and controllers for audio-visual orienting: what others measured (2026-12-05)

Survey by a search agent with generic queries, for the contrast Kris asked for (compare our results with typical
models and controllers). Tags: **[V]** the source was opened and the numbers read; **[V-abs]** abstract or metadata
only; **UNVERIFIED** not confirmed at source: not to be cited for that claim until opened. Our own baselines in the
same room and measure are in experiments/orient_baselines.py and docs/EXPERIMENT_ORIENTING.md.

## Engineered sound localisation and orienting
- Evers et al. 2020, *The LOCATA Challenge*, IEEE/ACM TASLP, doi:10.1109/TASLP.2020.2990485 [V]. Real room (7.1 x
  9.8 x 3 m, T60 about 0.55 s). Mean azimuth error during voice activity, best system / baseline: hearing aids on a
  dummy head (4 microphones) 8.5 / 15.9 degrees for a static loudspeaker, 7.2 / 16.0 for a moving talker, 11.8 / 14.6
  with talker and array moving; a 12-microphone robot head 0.7 / 4.2, 3.1 / 9.4, 2.2 / 5.4. No online adaptation.
- Murray, Erwin & Wermter 2009, Neural Networks 22:173, doi:10.1016/j.neunet.2009.01.013 [V, preprint]. Two
  microphones on a mobile robot, cross-correlation of arrival times and a recurrent predictor; the robot turns to the
  source; attended angle 0-4 degrees short; resolution about 8 degrees a sample near the sides. No adaptation.
- Ma, May & Brown 2017, IEEE/ACM TASLP 25:2444, doi:10.1109/TASLP.2017.2750760 [V]. A network (and a Gaussian-mixture
  baseline) on binaural cross-correlation and level difference, with a head turn against front-back confusion;
  simulated from measured room responses. Share of sources within 5 degrees: mixture 62.9% (clean training) and 92.6%
  (multi-condition); network 87.0% and 95.0%, about 96% with the head turn. Supervised, frozen.
- Kim, Nakadai & Okuno 2015, Applied Intelligence 42:63 (citation [V]; its numbers UNVERIFIED). Nakadai et al. 2000,
  *Active audition for humanoid*, AAAI [V-abs].

## Maps from sound to movement taught by sight
- Hörnstein, Lopes, Santos-Victor & Lacerda 2006, IROS, doi:10.1109/IROS.2006.281849 [V]. A humanoid head, two
  microphones with artificial pinnae; a linear audio-motor map fitted in batch and then updated online with a face
  detector as teacher. Error under 5.7 degrees everywhere and under 1.1 at the centre; online error "towards less
  than one degree". Compensation for moved or exchanged microphones is claimed for small changes; no swap tested.
- Natale, Metta & Sandini 2002, Robotics and Autonomous Systems 39:87 (citation [V]; content UNVERIFIED).
- Gonzalez-Billandon et al. 2020, arXiv:2011.06544 [V]: a head policy rewarded by face fixation; no accuracy given.

## Models of the barn owl's tectum
- Rucci, Tononi & Edelman 1997, J Neurosci 17:334, doi:10.1523/JNEUROSCI.17-01-00334.1997 [V]. Simulation;
  value-dependent (neuromodulated) Hebbian learning. Mean foveation error for auditory saccades 2.60 degrees after
  15,000 audio-visual stimuli; reared with a 20-degree prism 2.24; after prism removal 18.8 falling to 2.24 after
  20,000 saccades; without the value signal it does not adapt (21.9 after 40,000).
- Rucci, Edelman & Wray 1999, IEEE Trans Robotics and Automation 15:96 [V]. **The closest prior work**: a real pan
  head, a camera, two microphones 30 cm apart, 15 targets (lamp and loudspeaker). After 15,000 targets ("a few
  hours") 0.59 degrees visual, 1.54 auditory; after a sudden shift of the image, back to 0.65 and 2.15; after a
  change of motor gain, from about 10 to 1.04 and 1.83. Static noise bursts, not people talking; a scalar value
  signal is needed.
- Huo, Yang & Murray 2008, NIPS 21:713 [V]; Huo, Murray & Wei 2012, IEEE TNNLS 23:1486 [V-abs]: a spiking model
  with axon growth on a small robot behind a prism; a remapped connection, no error in degrees.

## Deep networks, supervised
- DCASE 2023 Task 3 results (dcase.community) [V], on STARSS23 (the recordings our real-room lives use), evaluation
  set, error rate and F-score at 20 degrees, localisation error, recall: audio-only baseline 0.55, 29.4%, 20.5
  degrees, 48.0%; audio-visual baseline 1.10, 11.1%, 47.2, 35.2%; top audio-only system 0.33, 62.7%, 12.9, 72.1%; top
  audio-visual 0.31, 63.6%, 11.3, 72.0%. Shimada et al. 2023, arXiv:2306.09126 [V] (the dataset: 7 h 22 min, 16
  rooms). Jiang, Murdock & Ithapu 2022, CVPR, arXiv:2201.01928 [V]: active-speaker localisation, 86% mean average
  precision audio-visual, 78% audio-only. All trained on labelled data and frozen at test.

## Reinforcement learning
- Lathuilière, Massé, Mesejo & Horaud 2019, Pattern Recognition Letters 118:61, doi:10.1016/j.patrec.2018.05.023
  [V]. The closest task: a small humanoid learns gaze control; reward for faces and for a speaker in the field of
  view; about 150,000 simulated steps; 26% and 48% above a hand-made policy on those rewards; no sensor change tested.
- Chen et al. 2020, *SoundSpaces*, ECCV, arXiv:1912.11474 [V]: navigation to a sounding target, 30 and 60 million
  steps of training.

## Reflex and saccade adaptation
- Dean, Porrill & Stone 2002, Proc R Soc B 269:1895 [V-abs]: the cerebellum as an adaptive filter with a
  decorrelation rule. Kawato, Furukawa & Suzuki 1987, Biol Cybern 57:169 [V-abs]: feedback-error learning. Lisberger
  1988, Science 242:728; Lisberger & Sejnowski 1992, Nature 360:159 [V-abs].
- Time courses: Gonshor & Melvill Jones 1976, J Physiol 256:361 and 381 [V]: 16 minutes of reversed-vision tracking
  lower the reflex's gain by about 25%; continuous reversing prisms bring it to about 25% of normal within a week;
  recovery takes two to three weeks. Straube et al. 1997, J Neurophysiol 77:874 [V-abs]: a monkey's saccade gain
  adapts over hundreds to a thousand saccades.

## Animals and people as a yardstick
- Knudsen & Knudsen 1989, J Neurosci 9:3306 [V-abs]; 1990, 10:222 [V-abs]: owls reared with prisms shift their
  sound localisation by the prisms' displacement, about 20 degrees if begun young, 3 in adults; recovery "over
  weeks". Brainard & Knudsen 1998, J Neurosci 18:3929 [V]: the tectum's tuning shifts about a microsecond a day,
  nearing its limit after about two months. Linkenhoker & Knudsen 2002, Nature 419:293 [V-abs].
- Ears swapped in people: Young 1928, J Exp Psychol 11:399; Willey, Inglis & Pearce 1937, 20:114 (citations [V],
  findings through a secondary source): unseen sounds stayed reversed after up to 85 hours and 3 to 8 days. Aoyama &
  Kuriki 2017, Biomed Eng Lett 7:205 [V]: two people, four weeks, still reversed without sight. Bermejo et al. 2020,
  Sci Rep 10:4562 [V]: with active head movement and feedback, most participants relearned in about 90 minutes.
- Kacelnik et al. 2006, PLoS Biol 4:e71 [V]: ferrets with an ear plugged recover over about ten daily sessions, and
  not without training. Hofman, Van Riswick & Van Opstal 1998, Nat Neurosci 1:417 [V-abs]; Carlile & Blackman 2014,
  JARO 15:249 [V]: new outer ears are learned over weeks.

## What is and is not comparable
Most report an error in degrees on a still or single source; ours is the share of talk time with the gaze within 15
degrees of whoever is talking, among three people who walk, with the head free. Closest in kind: the speaker-in-view
reward of Lathuilière et al., the thresholded scores of DCASE (20 degrees) and Ma et al. (5 degrees). The survey
found **no** prior report of a robot readapting after its microphones are swapped (the owl models test shifts of
the image, not reversed ears), and none of thresholded time on a talker in the dark among several people.
