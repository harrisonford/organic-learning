# Typing key by key: how production is learned (2026-12-02 00:30)

Kris (2026-12-02 00:15, before presenting the page): *"dado que salen words espero que no sea básicamente bag of words
con extra steps, deja que escriba bytes out quizás y lo hacemos palabra ya que le entran bytes, no tiene eso sentido?"*.
The page's brain types by choosing a whole word form (organic/word_forms.py: a unit formed from a run of keys read twice,
linked to sound and sight) and playing its stored keys. The question: how a brain learns to produce a sequence key by
key, so that words come out of sequences and are not picked whole.

A survey by a research agent (abstracts and excerpts; [m] = cited from memory, not checked), condensed.

## 1. Songbirds learn a sequence by imitation
- A tutor memory: NIf activity can stand in for the tutor (Zhao et al. 2019, Science); NIf neurons fire at syllable
  onsets both when the juvenile babbles and when it hears the tutor, and in a model the groups formed by hearing train
  the HVC motor chain: perception trains production (Mackevicius, Happ & Fee 2020, Nat Commun).
- Babbling (subsong) is driven by LMAN, a basal-ganglia loop's output, not by HVC (Aronov, Andalman & Fee 2008,
  Science); LMAN adds exploration noise (Ölveczky et al. 2005 [m]).
- HVC(RA) neurons fire once per motif at a fixed time, a sparse clock (Hahnloser, Kozhevnikov & Fee 2002, Nature); a
  chain (Long, Jin & Fee 2010 [m]); juvenile HVC starts with one rhythmic proto-sequence that splits into syllable types
  as it grows (Okubo et al. 2015, Nature).
- Mirror neurons: HVC(X) neurons fire alike when the bird sings a sequence and when it hears it (Prather et al. 2008,
  Nature).
- Dopamine to Area X dips after distorted feedback, only while singing: a performance error (Gadagkar et al. 2016,
  Science).
- Transitions are learned one at a time, in finches and infants (Lipkind et al. 2013, Nature); syllables first, matched
  to the nearest target wherever they sit, order later (Lipkind et al. 2017).
- About seven weeks to a match, sometimes worse before better (Tchernichovski et al. 2001, Science).

## 2. Infants: babble shaped toward words
- Hearing infants babble canonically by ten months, deaf ones do not (Oller & Eilers 1988); vowels move toward the
  heard vowel between 12 and 20 weeks (Kuhl & Meltzoff 1996).
- Contingent replies within about 2 s reshape babble toward the reply's sounds; yoked replies do not (Goldstein &
  Schwade 2008); adults answer speech-like sounds more and a reply makes the next sound more speech-like (Warlaumont et
  al. 2014, 13,836 hours of home audio).
- Consistent consonants in babble at 9-16 months predict first words (McCune & Vihman 2001); production shapes
  perception by six months (Bruderer et al. 2015).
- Models: DIVA/GODIVA (error-driven sensorimotor maps under a competitive-queuing plan; sequences loaded, not learned:
  Bohland, Bullock & Guenther 2010); Kröger et al. 2009 (self-organising maps from babbling, then imitation); Howard &
  Messum 2011 (learning from the caregiver's rewording, up to naming); Warlaumont & Finnegan 2016 (dopamine-modulated
  STDP drives babbling toward canonical); Moulin-Frier, Nguyen & Oudeyer 2014 (curiosity stages); Garagnani,
  Wennekers & Pulvermüller 2009 (babbling links articulatory and auditory assemblies by Hebb; heard words reactivate
  them).

## 3. Serial order in typing
- Competitive queuing: all upcoming items active at once in a graded order, the strongest fires and is suppressed
  (Grossberg 1978; Houghton 1990; Bullock 2004 [m]); seen in monkey prefrontal cortex before drawing (Averbeck et al.
  2002) and in human MEG before finger sequences (Kornysheva et al. 2019).
- Rumelhart & Norman 1982: keypress units active in parallel, each holding back the later ones; gives typists'
  transpositions and doublings. Typing has an outer loop of words and an inner loop of keys (Logan & Crump 2011 [m]).
- Seeing a letter activates the finger that types it, in touch typists (Rieger 2004); seeing letters activates a
  premotor writing area (Longcamp et al. 2003).

## 4. Perception to production by Hebb
- STDP plus perceiving one's own actions gives mirror neurons (Keysers & Gazzola 2014); mirror neurons come from
  correlated seeing and doing, and training reverses them (Cook et al. 2014; Catmur, Walsh & Heyes 2007).
- A Hebbian rule with an eligibility trace on sensory-to-motor synapses during motor exploration gives mirror neurons
  that act as an inverse model (Hanuschkin, Ganguli & Hahnloser 2013). Simple Hebbian imitation is exact when feedback
  is a linear function of motor output: a keyboard is (Pagliarini, Leblois & Hinaut 2021 [m]).

## 5. Sequences with local rules
- STDP with a cap on each neuron's total weight organises chains (Fiete et al. 2010); a three-factor rule learns song
  (Fiete, Fee & Seung 2007); eligibility traces times delayed reward train recurrent nets (Miconi 2017); a spiking HTM
  learns higher-order sequences and replays them (Bouhadjar et al. 2022); STDP in winner-take-all circuits learns a
  hidden Markov model (Kappel, Nessler & Maass 2014).
- No local-rule model was found that writes open-vocabulary text a character at a time; demonstrations reach about 200
  syllables or one song. Chains and transition statistics are easy to learn locally; reward alone is slow.

## What this suggests for the learner (ranked)
1. **A mirror map from its own keys**: babbled keys read back; Hebb between the key pressed (its trace) and the byte read
   (Prather 2008; Hanuschkin 2013). Early: echo of what it reads.
2. **A key chain with competitive queuing**: Hebbian transitions from the bytes it reads (a key after the one or two
   before it), and at output the plan's keys compete under the chain's order, each spent when typed (Houghton 1990;
   Rumelhart & Norman 1982). Early: common pairs and slips; later whole words as paths.
3. **Reinforcement against a remembered template** (three-factor, Gadagkar 2016; Fiete 2007).
4. **Timely replies reshape the babble** (Goldstein & Schwade 2008; the turn learning already has the reply signal).
5. **One proto-sequence splitting into word chunks** (Okubo 2015): the word forms become perceptual templates, not
   outputs.

Built first (2026-12-02): 1 and 2, with the word forms as the plan's source (perceptual templates, as 5 says), and the
bytes just read as a plan of their own (imitation without a lexicon). organic/hand.py; LIVE.md.
