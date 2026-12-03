# Status and roadmap (2026-12-01 16:25)

Kris, after trying the page: *"todavía se siente random las fotos que muestra en ear y super rapido... le gusta applause,
la comida se le da algo, podría ser más dinámico... aún escribe lento... hay que seguir mejorando para que los resultados
de train y validar en kid a live sean más parecidos... dame el status de performance... el conteo de research... un
roadmap para mejorar la biología del modelo, en la práctica el modelo, su reactividad más orgánica... el tamaño del
modelo en neuronas... se siente mejor aunque aún le falta para ser presentable"*.

## Size

| | Units ("neurons") | Synapses | Note |
|---|---|---|---|
| the page's brain (many-voice childhood, level 40,000) | about 25,000 | about 54 million (92% dense all-to-all) | a fruit fly's synapses; 987 word forms |
| the developing brain (organic/develop.py), as run | 16,384 (four areas of 4,096) to 262,144 | 2-80 million sparse, plus the sight links | runs on the GPU; 79 million synapses at 0.87 x the clock |
| a newborn | 20.7 billion neocortical neurons | about 0.5 x 10^14 | |

## What has been measured (2026-11-30 to 2026-12-01)

The page's brain:
- a stranger's single word typed back 0.37 (chance 0.02; n=100); through the page itself 9 of 20; inside a sentence 0.06;
- steady room noise: 1,136 sound events a minute before the ear's adaptation, 0 after; a word over a fan 0.25 (0.12
  before; n=40);
- its answer: about 7 s after a single word in silence; 1.5-2 s in a running exchange;
- the turn learned from a caregiver's replies (simulated, one brain, two partner seeds): 1.8 s to about 1 s in 25 minutes
  and on to 0.1-0.4 s, flat with a yoked partner; with the end-or-pause predictor it stops jumping into pauses (overlap
  0.1 against 0.6). Hosted from nothing, learning from Kris (W 5 after his first minutes).

The developing brain:
- binding a word to its thing (looking while listening above the other-word control), three seeds: words heard alone
  +0.04; mixed with captions +0.018 / +0.007; one unit of plasticity per view +0.024 / +0.022; in a life about +0.04;
- size: 4,096 to 65,536 units an area changed nothing measured yet (kept open for a bigger machine);
- stacked areas above the first build no word units; an area that reads itself holds nothing yet (negative).

## Research used

About 3,860 works cited in the repository (the bibliography's 3,523 of 2026-11-30, then the surveys on scale 105, word
units 74, attention across channels 69, inner thought 81, and the two papers' groups about a dozen; some overlap). Read in
full about 630; by abstract about 2,250.

## Why the page feels as it does

- **Random, fast pictures**: a recall is searched each time a sound unit answers, at most twice a second, and shown
  whatever it is; the link from sounds to pictures is weak (the developing brain's best is +0.04 over chance on the
  exam), so what comes up is mostly noise of the association. Noise no longer drives it; weak binding still does.
- **"Applause", "music", "laughter"**: words the brain met as subtitles' sound tags in its YouTube videos ("[Applause]");
  a data fault, fixed for future childhoods (2026-11-30), still in this brain's 987 forms.
- **Food it gets somewhat**: food words were named with their photographs often (COCO).
- **Slow typing**: a key every 0.15 s, set by hand; whole words chosen, not typed by a learned hand. *(19:03: the pace
  is now learned from the keys it met while the words were spoken; a word is typed in about the time it is said, 0.4-0.7
  s; LIVE.md.)*
- **Train and page differ**: the exams use clean recorded speech and photographs; the page has a laptop microphone, a
  room, Kris's voice, a webcam's views and typed text.

## Roadmap

Near (days), on the page's brain, each measured before it goes on the page:
1. **Calm recalls**: a recall shown only when it stands out and held until another clearly wins (build-up and dwell of
   auditory objects; serial dependence: docs/RESEARCH_ATTENTION_CHANNELS.md candidate 5). *Hosted 16:48: 29 → 5 recalls
   over 20 words.*
2. **The learned rhythm**: three seeds, its control, a bound (synapses saturate), learning live from Kris. *Learned in
   4/4 contingent pairs, flat in 4/4 yoked; the predictor keeps it out of pauses; the covariance rule (to settle) finds
   the contingency but is slow; hosted from nothing 16:09.*
3. **Exams like the page**: the typing and binding exams through the page's own entry points with room acoustics, a
   laptop microphone and webcam-like views, so that what is measured is what is felt. *Running: experiments/
   page_like_exam.py (sound side; webcam views next).*
4. **One channel at a time**: a gain per channel set by its own surprise, shared across channels (candidate 1).

Middle (weeks), the developing brain, which is to replace the page's brain when it beats it on the page's exams:
5. **Inner activity**: an area that holds what it heard (redone with its own measure), reactivation in pauses, top-down
   links that predict the senses (docs/RESEARCH_INNER_THOUGHT.md 1-4): the depth Kris asked for, and the predictive term
   the word units lack.
6. **A childhood of days**: the day planner, the caregiver's talk about things (21,895 turns synthesised), words alone
   with their things, nights; contingent conversation from the start, so the rhythm is learned with the words.
7. **A typing hand** (Kris to decide): keys babbled and shaped by imitation and replies, as speech is.
8. **Scale**: the ladder on what binds, on a bigger machine when there is one.

Presentable, proposed: a known thing named right by voice half the time; an answer about a second after you stop,
without cutting in; pictures that come up calmly and match; a normal room's noise ignored; and the page behaving as its
exams say.

## 2026-12-02: the emergence program (after the first meeting with the robotics and neuroscience colleagues)

The paper becomes the first stages of emergent abilities: *Exploring Emergent Intelligence through Organic Learning*.
What we want to show is the minimal process in which a capability **emerges** (no training signal for it, no
controller written by hand), **generalises** (to people, places and voices never met) and **adapts** (a sense added, a
sense taken away, a body changed). The order follows the animals: **movement first** (orienting to who speaks or moves:
docs/EXPERIMENT_ORIENTING.md), then **language** (what exists now: words heard, read and typed key by key), then
**world knowledge** (the corvid level: causes, tools, plans). A chart of brain scale against capabilities across
animals, with our brains placed on it and the milestones to reach, is the map (the artifact "Scale and capabilities").

Next, in order:
1. Orienting, stage 0: a virtual neck on the page's camera, sound direction from two microphones, the motor side learned
   by babbling and an intrinsic signal; three tests (a sense added, removed, the body changed), three seeds.
2. The repository put in order (docs/INDEX.md, docs/ARCHITECTURE.md, the bibliography brought up to date).
3. Orienting, stage 1: a simulated room (MuJoCo and pyroomacoustics), body signals (heat, effort) as senses.
4. Orienting, stage 2: the real neck with the robotics lab.
5. Finer neurons, measured like any mechanism (docs/ARCHITECTURE.md, "Iterating the neuron itself").

## 2026-12-02 (later): language shelved, eyes and hearing first (Kris)
*"movement and eye movement in our case paired with hearing comes before we add language; we should shelve language for
now and focus on movement of the eyes with hearing... check what happens when we change things around or sever a sense
or introduce a new sense (hearing and vision), and we'll bring back all our language findings later."* The work now is
docs/EXPERIMENT_ORIENTING.md stage 0: a head (the virtual neck) that turns its eyes to what moves and to what sounds,
learned, with three tests: a sense severed, a sense introduced, a sense changed. The language results (hearing words,
binding, typing, turns, the hand) stay recorded and hosted as they are, untouched, to be taken up again after.
