# The gap between training and the live page: other voices, single words, faces, and tests that predict use (literature survey, 2026-11-28)

Asked for after three observations at the live page: (1) the ear, raised on one adult reader's sentences, recognises
nothing when another person says one word ("pizza", "dog") into a laptop microphone, and an earlier ear raised on
thirty voices at once fell to chance for every voice; (2) the eye does not follow the person's face as an infant
would; (3) what is measured offline (same voice, whole sentences, clean recordings) does not predict what the person
at the page experiences.

Made by a search agent with generic queries only (paper titles, authors, topics; nothing from this machine). Not yet
read by a person.

**How to read it.**

- Each answer carries a strength: **established** (replicated, in reviews), **likely** (a few consistent studies, or
  solid engineering practice without direct biology), **contested** (studies disagree, or a proposal).
- **[I]** marks my inference from the literature to this learner; "my arithmetic" marks a number I computed.
- Every reference at the end says how it was opened this session: **full text** (and what I checked in it),
  **abstract** (publisher abstract through Europe PMC, Crossref, OpenAlex or the arXiv listing), **listing**
  (bibliographic record only), **search summary** (I saw only a search engine's summary of the page), or **memory**
  (not opened). A number in the text comes from a full text or an abstract unless it says "from memory".
- It adds to four reports and does not repeat them: RESEARCH_VISION_VIDEO.md (newborn face preference, its
  conditions and critics, pursuit, head-camera counts, infant video corpora), RESEARCH_GAZE.md (priority map, reward,
  words), RESEARCH_BIO_AI.md part 3(b) (objects, movers), RESEARCH_OWN_VOICE.md (self-hearing). RESEARCH_STRUCTURE.md
  already has four lines on the thirty-voices result (Grossberg's stability problem; one voice first, then many);
  section A here is the long form of that.

## Short answer

1. **The brain does not categorise raw spectra and hope the categories come out talker-free. It normalises first.**
   Gain and contrast are adapted at every station from the auditory nerve up, with time constants that lengthen on
   the way (28 ms in the midbrain, 79 ms in the thalamus, 175 ms in primary cortex of the mouse); a vowel is heard
   relative to the spectrum of the voice that came just before it, and this is visible in human auditory cortex
   within about 120 ms; a new talker costs time that is paid off after about 0.6 s of their speech. The learner's
   cochlea has compression and nothing else: no adaptation, no reference to the preceding sound.
2. **A change of vocal-tract length is a shift along a logarithmic frequency axis**, and after vowel type it is the
   largest source of variation in formants (vowel type about 80% of formant variance, tract length about 90% of
   the rest). In the learner's 64-band cochlea a man-to-woman change moves the pattern by about 2–3 bands and a
   man-to-small-child change by about 8–10 (my arithmetic). Sound kinds made of 8-band windows cannot survive that
   unshifted. Engineering handles it by warping per talker or by pooling over small shifts; the direct evidence
   that neurons pool over tonotopic shift is thin.
3. **Thirty voices at once is not what an infant gets, and variability helps only a learner that has something
   to hold constant.** About two thirds of the tokens of a common word come from one person. Talker variability
   helps 14-month-olds who learn a word *with its object*; it hurts 2-month-olds' memory and 8-month-olds' first
   word-object links. The associative account is simple and local: variation washes out the links from cues that
   do not predict the object. An unsupervised competitive layer has no object, so it spends its units on the
   largest differences, which before normalisation are voice differences [I].
4. **Single words are a small, reliable and disproportionately useful part of infant input**: about 9% of
   utterances, a quarter of them repeated right next to a sentence containing the word; their frequency predicts
   which words are learned better than total frequency does; twelve-month-olds trained at home for three weeks
   remembered words heard alone and not words heard at the end of sentences. Transfer between sentence and
   isolated forms exists but is the fragile direction, also in adults.
5. **Faces: the literature supports a very small inborn bias and a large role for sound.** The newborn reflex is
   coarse (covered in RESEARCH_VISION_VIDEO.md); face looking proper rises between 5 and 9 weeks; a talking face
   intensifies scanning. Three working models get face preference or speaker tracking with no face detector: from
   the correlation of each pixel with sound energy over half a second, from sound contingency used as a label,
   and from Hebbian alignment of touch and sight. The learner has an ear and does not yet use it for the eye.
6. **Offline and live scores diverge in every field that has checked.** The reference dataset of isolated words
   reports 88.2% on aligned one-second clips and 49% of words matched on a continuous stream for the same model.
   The practices that close the gap are plain: held-out speakers, test in the form of use, through the real
   channel, in a stream, in closed loop.

---

## A. Talker normalisation

### A1. What differs between talkers, and what stays

**Answer.** Three things differ and are physically separable. (i) *Pitch* (glottal pulse rate): sets the spacing
of the harmonics. (ii) *Vocal-tract length*: scales all resonances (formants) by one factor, which is a rigid
shift of the spectral envelope on a logarithmic frequency axis. (iii) *Everything else*: spectral tilt and
breathiness of the voice source, accent, rate, and the microphone and room, which multiply the spectrum by a
fixed curve. What stays for a given vowel is the *pattern* of the envelope: the formants' positions relative to
each other and relative to that talker's other sounds. For consonants and words the fast changes in time (onsets,
transitions, the 2–7 Hz syllable rhythm) are also largely untouched by (i)–(iii).

**Numbers.**
- Reanalysis of the classic vowel data: "about 80% of the total variability in formant frequencies is accounted
  for by vowel type", and tract length "accounts for about 90% of the variability not attributable to vowel-type";
  speakers appear to keep a fixed formant pattern per vowel as they grow (Turner, Walters, Monaghan & Patterson
  2009, full text).
- "On a logarithmic frequency axis, the spectral envelope shifts along the axis as a unit" (Smith, Patterson,
  Turner, Kawahara & Irino 2005, full text). Adult men average about 16 cm of vocal tract (Fitch & Giedd 1999 as
  cited there); a child 95 cm tall about 9.4 cm (Turner et al. 2009); infants 7–8 cm (RESEARCH_SPEAKING.md).
- Men and women differ by roughly 15–20% in formant frequencies (**from memory**, Peterson & Barney 1952 and
  Hillenbrand et al. 1995; I opened only the abstracts, which do not give the table). Hillenbrand's replication:
  45 men, 48 women, 46 children; vowels are well separated only "if duration and spectral change information is
  included".
- Raw spectral features are about twice as confusable across talkers as within: in a phone-discrimination (ABX)
  test on untreated cepstral features the error is about 12% within a speaker and about 23% across speakers
  (averaged development languages; a supervised system reaches 5–8% and 7–10%) (Dunbar et al. 2017, full text,
  table 2).

**Which description of the invariant is right.** Contested, and the dispute is useful.
- *Within-sound ratios* ("intrinsic"): distances between neighbouring formants and between pitch and the first
  formant in critical bands (Bark), with a 3-Bark integration limit, cluster vowels and reduce talker differences
  (Syrdal & Gopal 1986); auditory cortex is sensitive to the ratios of the first and second formants to the third
  (Monahan & Idsardi 2010, MEG).
- *Relative to the same talker's other sounds* ("extrinsic"): identification of a vowel depends "not on the
  absolute values of its formant frequencies, but on the relationship between the formant frequencies for that
  vowel and the formant frequencies of other vowels pronounced by that speaker" (Ladefoged & Broadbent 1957).
  On 160 Dutch talkers, procedures that use a talker's statistics over several vowels "performed better than
  those that include only information contained in the vowel token itself", and procedures working on each
  formant separately beat those that combine formants (Adank, Smits & van Hout 2004).
- Pitch helps mostly indirectly, by telling the listener what kind of speaker this is (Barreda & Nearey 2012).
- The current review's summary: there are "aspects of auditory processing that help remove talker differences ...
  in auditory spectral encoding; and in contrast coding in an auditory frame of reference that seems to apply
  before lexical processing begins" (Johnson & Sjerps 2021, abstract only).

**Strength.** The physics and the 80/90% split: established. Extrinsic (context-relative) normalisation beating
intrinsic ratios: likely (one large comparison, consistent with the perception work below). Formant ratios as the
brain's code: contested.

### A2. Where in the pathway

**Answer.** The periphery is faithful; adaptation to level and contrast starts in the midbrain and strengthens
upward; talker-relative coding of speech sounds is demonstrated in human auditory cortex; tolerant, categorical
codes are a property of non-primary cortex (superior temporal gyrus), while primary cortex carries pitch, timbre
and location mixed in the same neurons. There is no single "normalisation centre".

- *Brainstem*: in gerbils trained on human vowels from speakers of different sizes, "the auditory brainstem
  retains a truthful representation of the frequency content"; "a small percentage of neurons in the midbrain and
  auditory cortex" are selective for a vowel type or a tract length in a way their pure-tone tuning does not
  predict (Schebesch et al. 2010). **Likely** (one study).
- *Midbrain, thalamus, primary cortex*: neurons adapt their level coding to the mean and variance of recent
  sound levels (Dean, Harper & McAlpine 2005, guinea-pig midbrain); adaptation to mean and contrast "increases as
  one ascends the auditory pathway" and the populations that adapt most are the most tolerant of added noise
  (Rabinowitz et al. 2013, ferret); contrast gain control is already present in midbrain and thalamus without the
  cortex, with median time constants of 28 ms (inferior colliculus), 79 ms (thalamus) and 175 ms (primary cortex)
  (Lohse et al. 2020, mouse, full text). **Established** (review: Willmore & King 2023).
- *Thalamus and vocal-tract length*: a correlate of size-scaling independent of pitch in the human medial
  geniculate body, and the interaction of size with pitch only in non-primary cortex (von Kriegstein et al. 2006,
  fMRI); left posterior superior temporal gyrus responds to acoustic scale specifically in voices (von Kriegstein
  et al. 2007). **Likely** (one group, imaging).
- *Primary and belt cortex in animals*: most ferret units are sensitive to two or more of pitch, timbre and
  location (Bizley et al. 2009), yet their spike rates carry robust information about formants while pitch and
  location vary, formants earlier than pitch (Walker et al. 2011); ferrets generalise a vowel across pitch
  "immediately" (Bizley et al. 2013), and cortex represents vowel identity robustly across pitch, level and
  location during that behaviour (Town, Wood & Bizley 2018). In rats, non-primary cortex is more invariant to
  distortions of vocalisations than primary (Carruthers et al. 2015). **Established** for the direction.
- *Human cortex*: a target vowel preceded by a phrase from a low- or a high-formant voice evokes a different
  response in auditory cortex, in every participant, in the direction of what the listener reports, and "follows
  from a contrast enhancement model" (Sjerps, Fox, Johnson & Chang 2019, direct recordings; 98 task-related
  temporal-lobe electrodes). The shift is in the evoked response by about 120 ms after vowel onset (Sjerps,
  Mitterer & McQueen 2011, EEG). Superior temporal gyrus codes phonetic features and categories (Chang et al.
  2010; Mesgarani et al. 2014) and is necessary for speech perception while primary cortex is not, the two working
  in parallel rather than in series (Hamilton et al. 2021). Vowels can be decoded from distributed cortical
  patterns for speakers not used in training (Formisano et al. 2008). **Established** that normalisation is
  visible in auditory cortex before words; **contested** whether it is inherited from below.

### A3. Is vocal-tract-length normalisation learned or built in

**Answer.** Mostly a general property of hearing, present very early and in other species, with a learned part on
top. **Likely**; the built-in transform itself is **contested**.

- *Other species*: chinchillas trained on /a/ and /i/ from 4 talkers "easily transferred the training to a new set
  of vowels produced by 24 new talkers" (Burdick & Miller 1975); zebra finches transfer a vowel distinction to new
  speakers of either sex (Ohms et al. 2010); gerbils and ferrets as above. A bat's cortex has units (14 of 109)
  that respond to an object's echo regardless of its size (Firzlaff et al. 2007).
- *Infants*: newborns' brain response to a phoneme change is the same with and without irrelevant speaker
  variation (Dehaene-Lambertz & Pena 2001); 2-, 3- and 6-month-olds treat a vowel as the same across a talker
  change (Marean, Werner & Kuhl 1992); 6-month-olds trained on a man's /a/ and /i/ transfer at once to women's and
  children's (Kuhl 1979); pre-babbling infants recognise a vowel category when it is produced with an infant's
  vocal tract (Polka, Masapollo & Ménard 2014).
- *Beyond experience*: adults recognise vowels scaled to vocal tracts from about 5 cm to 32 cm ("a baby" to "a
  man 14 feet tall"), far outside anything heard, which the authors take as evidence for a general scaling
  mechanism (Smith et al. 2005). The proposed mechanism is a scale (Mellin-type) transform in the auditory pathway
  (Irino & Patterson 2002; listing only). The rival view, cited in the same paper, is a learned mapping that fails
  outside its training range (Assmann and colleagues; not opened).
- *Learned part*: phonetic coding becomes "increasingly detailed and acoustically invariant" between 4 and 11
  months (Di Liberto et al. 2023); accents need experience (9-month-olds fail and 12- to 13-month-olds succeed
  across dialect or foreign accent: Schmale & Seidl 2009; Schmale et al. 2010).

### A4. Rapid adaptation to a new talker

**Answer.** Fast, automatic, and in two stages. **Established.**

- A change of talker from trial to trial lowers word recognition (Mullennix, Pisoni & Martin 1989); the cost
  remains even between two members of one's own family (Magnuson et al. 2021).
- The cost shrinks as a carrier from the new talker grows from 0 to 600 ms and not further up to 1,500 ms (Choi,
  Kou & Perrachione 2022). Two to three syllables (my gloss).
- What is used is mainly the long-term spectrum of the preceding speech: a carrier played backwards works as
  well, and a fixed filter imitating a voice's average spectrum shifts the vowel boundary (Watkins & Makin 1994);
  even tones more than a second earlier shift speech categories (Holt 2005). The effect is a contrast: differences
  from the context are magnified (review: Stilp 2020). With 200 talkers in a row the effect of modest spectral
  peaks shrinks (Assgari & Stilp 2015): the reference needs a stable talker to form.
- Slower layers: an unfamiliar accent stops costing time within about a minute, or two to four sentences (Clarke &
  Garrett 2004); category boundaries are retuned using known words (Norris, McQueen & Cutler 2003); the general
  account is inference about which talker model applies now (Kleinschmidt & Jaeger 2015).

### A5. Development: when infants recognise a word across voices

| Age | Finding | Source |
|---|---|---|
| newborn | prefers the mother's voice; phoneme change detected across speakers | DeCasper & Fifer 1980; Dehaene-Lambertz & Pena 2001 |
| 2 months | detects a syllable change across 12 talkers as well as with one; but after a 2-min delay only the single-talker group remembers | Jusczyk, Pisoni & Mullennix 1992 |
| 6 months | words at utterance edges recognised in a male voice after a female one | Johnson, Seidl & Tyler 2014 |
| 7.5 months | isolated word from one talker recognised in another's passages only if the two are the same sex; next day only in the original voice | Houston & Jusczyk 2000, 2003 |
| 7.5 months | but: words heard in the mother's passages are recognised in the father's isolated words, and equally with strangers | van Heugten & Johnson 2012 |
| 7.5 months | variable emotional tone during familiarisation makes word memory generalise and become more precise; low variability does the opposite | Singh 2008 |
| 7–9 months | one new word with one object: no talker variability → learn the link but fail with a new talker; with variability → "difficulty forming the word-object link" | Bulgarelli & Bergelson 2022 |
| 8–10 months | segment a stream spoken by 8 alternating female voices, and fail with 2 | Estes & Lew-Williams 2015 |
| 9 months | two dissimilar native voices: succeed; a foreign accent: fail until 13 months | Schmale & Seidl 2009 |
| 10.5 months | across male and female voices in the original procedure | Houston & Jusczyk 2000 |
| 14 months | two similar words ("buk"/"puk"): fail with one speaker, succeed with 18 speakers (54 recorded tokens, 36 of each word heard in training) | Rost & McMurray 2009 |
| 15 vs 18 months | brief exposure to several accents helps with a new accent at 18 months, not at 15 | Potter & Saffran 2017 |

**Reading.** The 7.5- versus 10.5-month result is real for its procedure (two words, one brief exposure to
isolated tokens, a different-sex voice at test) and **contested** as a statement about when words become
talker-general: with richer or more natural exposure 6- and 7.5-month-olds cross the sex boundary. What is
**established** is the direction: early word memories carry the voice, generalisation across similar voices
comes before dissimilar ones, and accents come last.

**The real diet.** In 44 infants recorded from 6 to 17 months (about 66 hours annotated each), a common noun was
heard 71 times on average, 48 of them from the top talker (the mother in most families) and 23 from all others
together; about 5 talkers per word and 9 distinct talkers across five common words (Bulgarelli, Mielke &
Bergelson 2021, full text). So about two thirds of a word's tokens come in one voice (my arithmetic: 48/71).

### A6. Why variability across talkers helps, and when

**Answer.** It helps a learner that is *associating the sound with something held constant*, by weakening the
links from the cues that vary. **Likely** (several experiments, one explicit model).

- The experiments: 14-month-olds learn "buk"/"puk" only with many speakers (Rost & McMurray 2009); varying the
  *relevant* cue with one speaker does not help, varying the speaker while holding the relevant cue fixed does
  (Rost & McMurray 2010); one speaker with variable prosody is enough (Galle, Apfelbaum & McMurray 2015). Adults
  learning a foreign contrast from five talkers generalise to a new talker; from one talker they do not (Lively,
  Logan & Pisoni 1993).
- The model (Apfelbaum & McMurray 2011, full text): sound units for the contrastive cue and for pitch and voice,
  visual units for the objects, a Hebbian rule with decay, Δw = η(a·v − w). With one speaker the voice cues are
  identical for both words, so they become linked to *both* objects and swamp the small contrastive difference.
  With many speakers each voice cue is paired with each object only occasionally and its links stay weak; the
  contrastive cue is the only one consistently paired. "It is not variability in general ... rather it is the
  relative variability between relevant and irrelevant cues."
- The same logic in the other direction: 9-month-olds separate two unfamiliar speech sounds after seeing each
  paired consistently with its own object, and not with inconsistent pairing (Yeung & Werker 2009). Sight can
  teach the ear which differences matter.
- Why it hurts earlier: at 2 months variability costs memory (Jusczyk et al. 1992); at 8 months it costs the
  first word-object link (Bulgarelli & Bergelson 2022). A learner with no stable categories and little capacity
  cannot yet use it.

### A7. Why thirty voices at once collapses a competitive learner, and what biology does differently

**Why [I].** Winner-take-all prototype learning partitions its input along the directions of largest variance.
Before normalisation those are voice and channel, not speech sound: across-talker confusability of raw spectra is
twice the within-talker (A1), and in this cochlea the low bands resolve the harmonics of the voice (at a 200 Hz
pitch the harmonics are 200 Hz apart and the bands below about 1.5 kHz are narrower than that; my arithmetic), so
an 8 × 8 window contains a stripe pattern set by pitch. With thirty voices the units become cells of the product
"voice × sound"; each cell receives a thirtieth of the evidence; the link to sight is divided thirty ways; and a
new voice lands between cells. With one voice the same learner looks fine because the voice term is constant,
which is exactly why the offline score did not warn of the live result. Grossberg's point (RESEARCH_STRUCTURE.md)
adds instability; this adds that even a stable solution would be the wrong partition. Infant modelling agrees on
the ingredients: clustering needs competition to find categories at all (McMurray, Aslin & Toscano 2009), an
online competitive-Hebbian learner finds vowel categories in infant-directed speech "somewhat less reliably" than
a parametric one (Vallabha et al. 2007, abstract; I could not check how their tokens were normalised), a
clustering learner on raw natural speech learns units "too brief and too fine-grained" to be phonemes (Schatz et
al. 2021), and word context is needed to pull overlapping vowel categories apart (Feldman et al. 2013). The
early self-organising-map speech recogniser was "speaker-adaptive", not speaker-independent (Kohonen 1988).

**What biology does differently.**
1. *Normalises before it categorises* (A2, A4): level and contrast adaptation, a reference to the recent
   spectrum, some handling of scale, all below or at primary cortex.
2. *Does not give thirty voices equal shares* (A5): one voice dominates, a handful of others recur.
3. *Uses what the word goes with* (A6): the object, the situation, the known word (Norris et al. 2003).
4. *Adapts per talker at the moment of listening* (A4), in about half a second.
5. *Has its own voice as a second example of the same word.* Infants of 12–20 weeks imitate heard vowels with a
   tract half the adult length (Kuhl & Meltzoff 1996) and prefer and recognise infant-sized vowels (Polka et al.
   2014; Polka et al. 2025). A child who says the word it has just heard gets the same word in two very different
   voices within a second or two, with the object still in view. RESEARCH_SPEAKING.md and RESEARCH_OWN_VOICE.md
   have the detail; whether this is *how* normalisation is learned is a proposal. **Contested.**

**What a small local-rule system should do (A).**
- Put adaptation between the cochlea and the sound units: per band, subtract a slow running mean (seconds: the
  talker and the microphone) and divide by a faster running spread (about 100–200 ms: contrast). This is one leaky
  integrator and one division per band, and it is what the stations below cortex do.
- Give the sound units a view of the *envelope*, not of the harmonics: smooth across about 2–3 ERB (4–6 bands)
  before categorising, and keep the fine structure for a separate pitch reading [I; the 3-Bark integration limit
  of Syrdal & Gopal is the nearest published number].
- Raise the ear on one main voice plus a few, not thirty equal ones; bring more in after categories exist.
- Let the sight link shape the ear: sound units that fire with the same seen thing should come to be treated
  alike (A6); a competitive layer alone cannot know which variation to ignore.
- Give a new talker half a second before judging; score the first word and the later words separately.

---

## B. Single words versus running speech

**Answer.** Words said alone are a minority of what infants hear and matter more than their share. An infant can
carry a word from isolation into a sentence and back, in the laboratory, within minutes and in the same voice,
from about 7.5 months; outside those conditions the sentence-to-isolation direction is the weaker one. A learner
fed only read sentences has never heard a word start from silence and end in silence.

**How much is isolated. Established** (several corpora agree on the order of magnitude).
- 9% of caregiver utterances are isolated words, and 27% of those recur within neighbouring utterances ("See the
  doggie over there? Doggie!"); 75% of 18-month-olds' first words had been said in isolation by the mother (Brent
  & Siskind 2001, numbers as quoted in the full text of Lew-Williams, Pelucchi & Saffran 2011); 9% of American and
  Japanese mothers' utterances were single content words (Fernald & Morikawa 1993, quoted there).
- Words on the infant vocabulary list are spoken longer than their sounds predict: median ratio 1.28, 80th
  percentile 1.67 (Swingley & Humphrey 2018, full text).
- Caregivers put the word being taught at the end of the utterance, and infants segment words at utterance edges
  before words in the middle (Seidl & Johnson 2006, 7.5 months; Johnson, Seidl & Tyler 2014, 6 months).

**Does it matter. Likely** (correlational corpus work plus three experiments; one adult-directed counter-argument
is that it is only 9%).
- How often a mother says a word alone predicts whether her child learns it; total frequency does not (Brent &
  Siskind 2001). Re-analysed with controls for duration, utterance-final position, word class and short utterances
  in general, the isolated-word effect remains for comprehension at 12 and 15 months and production at 15
  (Swingley & Humphrey 2018).
- Infants of 8–10 months hearing natural Italian found the words' statistics "only when words appeared both in
  fluent speech and in isolation; brief exposure to fluent speech alone was not sufficient" (Lew-Williams et al.
  2011).
- Twelve-month-olds given new words at home for three weeks recognised, in word lists, the ones presented in
  isolation and not the ones presented sentence-finally; neither group recognised them inside test sentences
  (Keren-Portnoy, Vihman & Lindop Fisher 2019).
- Infant-directed prosody itself makes segmentation possible where adult-directed prosody does not (Thiessen,
  Hill & Saffran 2005). It is not clearer in its vowels and consonants: across a large Japanese corpus contrasts
  are slightly *less* clear to infants than to adults (Martin et al. 2015). The help is in rhythm, pauses,
  repetition and length, not in articulation. **Contested** point in the field (the older claim was
  hyperarticulation).

**From sentence to isolation and back.**
- 7.5-month-olds familiarised with two isolated words listen longer to passages containing them, and "even when
  ... initially familiarized with target words in sentential contexts rather than in isolation" recognise them
  afterwards; 6-month-olds do neither (Jusczyk & Aslin 1995). Same talker, immediate test. The preference is
  stable across 168 experiments and 3,774 infants (Bergmann & Cristia 2016 meta-analysis).
- At 10 months, measured by brain response, every infant recognises a word first heard alone; only some recognise
  one first heard inside an utterance, and those have larger vocabularies at 12 and 24 months (Junge et al.
  2012). Words heard alone are recognised in continuous speech from about their first syllable (Kooijman, Hagoort
  & Cutler 2005).
- By 18 months a familiar frame *helps*: a known word is understood 120 ms faster after a familiar carrier
  phrase than alone (Fernald & Hurtado 2006). Sentences are not the problem once words are known.
- Adults who learned ten voices from sentences got no benefit on isolated words from those voices; learning from
  words helped words, sentences helped sentences (Nygaard & Pisoni 1998). Words cut out of fluent speech are
  poorly understood alone and intelligibility rises with the length of the excerpt (Pickett & Pollack 1963;
  Pollack & Pickett 1963; the often-quoted "about half" for single excised words is **from memory**).
- Speech technology treats the two as different tasks: sentence corpora "aren't easily adaptable to keyword
  spotting", so the standard isolated-word set was recorded as "single words spoken in isolation, rather than as
  part of a sentence" (Warden 2018, full text).

**Strength.** Established: the proportion, and transfer in both directions in the laboratory from 7.5 months.
Likely: the causal role of isolated words; the asymmetry (isolation → sentence easier than sentence → isolation).

**Why a sentence-raised ear misses an isolated word [I].** The isolated form is longer and unreduced; it starts
from silence, where an adapting ear gives its largest response, and ends in silence; its pitch falls over the
whole word; and windows that straddle the neighbouring words in a sentence have no counterpart. Sound kinds
learned as 80 ms windows of fluent reading may be largely *transition* kinds.

**What a small local-rule system should do (B): the diet.**
- About one utterance in ten a single word; a quarter of those immediately before or after a sentence that
  contains the word; the taught word at the end of its sentence. This is the measured infant diet, not a guess.
- Slower, longer target words (ratio about 1.3), pauses between utterances.
- Test in both forms and report both; never only the form trained on.
- If single-word recordings cannot be made in the main voice, cutting words out of its sentences is a poor
  substitute (they are not citation forms); better a second source of real isolated words (E3).

---

## C. Mechanisms without backprop that give talker-tolerant sound categories

Ordered by how well the biology is established. Each has a test that runs on stored cochleagrams in minutes.
A common yardstick for all of them: **across-talker match**, the share of windows of the same word from two
talkers that fall on the same sound unit (or an ABX error: is X nearer to the same word from another talker than
to a different word), reported beside the within-talker value. Untreated spectra give roughly 12% within and 23%
across (A1); the aim is to close that ratio, not to hit a number.

**C1. Gain and contrast adaptation per band. Established biology (A2), standard engineering.**
- *Rule.* For each band keep a slow mean m (time constant 1–3 s) and a faster spread s (100–200 ms); pass on
  (x − m) / (s + ε). Local, causal, no learning.
- *What it removes.* Any fixed filter: microphone, room colour, distance, the talker's average spectrum (a fixed
  filter multiplies the spectrum, so after compression it is close to an added constant per band). Loudness.
- *Engineering twins.* Mean and variance normalisation of features per talker, and per-channel energy
  normalisation, an automatic gain control per band that replaced log compression for far-field keyword spotting
  and improved recognition on re-recorded far-field sets (Wang et al. 2017). Suppressing reverberant distortion in
  ferret cortex needed both synaptic depression and feedback gain normalisation in the model (Mesgarani, David,
  Fritz & Shamma 2014).
- *Test.* Filter test recordings with random equalisation curves and gains, or re-record them through a laptop;
  measure across-talker and across-channel match with and without the stage.
- *Caution.* The slow mean needs a stable talker (A4: 200 talkers in a row weaken it). Reset or speed it up at a
  detected change of voice.

**C2. Contrast with what came before. Established in perception and human cortex (A2, A4).**
- *Rule.* C1 with a longer memory used as a reference: the input to categorisation is the difference from the
  running spectrum of the last second or two. Bands that were just active respond less, so the *new* peaks stand
  out (the old demonstration: after adapting to a spectrum with gaps, a flat spectrum sounds like the vowel whose
  formants fill the gaps; Summerfield et al. 1984, listing only).
- *Test.* The Ladefoged–Broadbent design: the same ambiguous vowel after a carrier with raised or lowered low
  formants should land on different units. A system that shows this effect has talker-relative coding.

**C3. Relative coding across frequency. Likely as a contributor, contested as the code (A1).**
- *Rule.* Lateral inhibition along the tonotopic axis (centre minus surround), then divide by the summed activity
  of the neighbourhood. Peaks are kept, tilt and level go. Smooth across 2–3 ERB first so that the peaks are
  formants and not harmonics.
- *Limit.* Intrinsic schemes lose to per-talker statistics (Adank et al. 2004). Use with C1/C2, not instead.
- *Test.* Across-talker match for vowels on a set with men, women and children (E3: the 139-speaker vowel set).

**C4. Tolerance to a shift along the tonotopic axis. The mathematics is established; engineering shows it works;
direct evidence that the auditory system pools this way is weak.**
- *Size of the shift in this cochlea (my arithmetic, 64 bands, 0.46 ERB per band).* A 1.18 scale factor (man to
  woman, from memory) moves a 500 Hz formant by 2.3 bands and a 2,500 Hz formant by 3.1; a 1.7 factor (16 cm man
  to 9.4 cm child) by 7.9 and 10 bands. On the ERB scale the shift is smaller at low frequencies, so it is not a
  rigid translation; on a pure log axis it would be.
- *Engineering evidence.* Choosing one warp factor per talker by which warp best fits the existing model "is
  consistently able to reduce word error rate by 20% even for very short utterances" (Lee & Rose 1998). Training
  with a random warp per utterance between 0.9 and 1.1 improved phone recognition by 0.65 points on average
  (Jaitly & Hinton 2013, full text). Pooling over neighbouring frequency bands gives tolerance to "small shifts in
  frequency, such as those that may arise from differing vocal tract lengths", with a pooling size of 6 bands in
  the reported systems (Abdel-Hamid et al. 2014, full text); but as pooling grows from 1 to 12 bands, phones with
  nearby formants are confused more and more (Deng, Abdel-Hamid & Yu 2013, full text). There is a best width and
  it is small.
- *Biological evidence.* Listeners generalise far outside experienced tract lengths (Smith et al. 2005); a scale
  transform is proposed (Irino & Patterson 2002); thalamus and superior temporal gyrus respond to acoustic scale
  (von Kriegstein et al. 2006, 2007); a few gerbil midbrain and cortical neurons are selective for vowel type
  regardless of size (Schebesch et al. 2010); bat cortex has size-invariant units (Firzlaff et al. 2007). I found
  **no recording that shows a neuron pooling the same spectral shape over tonotopic shifts** in the way complex
  cells pool position. The reviews say the dominant invariances of the auditory hierarchy are still unidentified
  (Sharpee, Atencio & Schreiner 2011). **Contested.**
- *Two local forms.* (a) *Pooling units*: a second population, each unit taking the maximum of one sound kind
  over shifts of ±2–3 bands (adults); either wired as copies along the axis (a developmental assumption, like the
  tonotopic map itself) or learned by C5. (b) *Settling on a shift*: try a handful of shifts of the incoming
  pattern, keep the one for which the existing sound units respond most strongly over the last half second, hold
  it while the voice lasts. This is per-talker warping done by the units' own total activity; it matches the
  0.6 s adaptation (A4) and it is how a model built for one voice can serve another without relearning.
- *Test.* Warp the band centres of the *test* cochleagrams by factors 0.85–1.2 and measure how often the winning
  unit survives; then held-out men, women and children. Sweep the pooling width; expect a peak, then confusions.

**C5. Slowness, the trace rule. Established for vision in animals (RESEARCH_VISION_VIDEO.md section 4); for
talker tolerance in hearing it is a proposal.**
- *Rule.* A pooling unit keeps a decaying trace of its own activity and strengthens inputs that arrive while the
  trace is up (Földiák 1991). Slow feature analysis has the same aim and can be written as a Hebbian rule, or as
  spike-timing plasticity with a particular window (Sprekeler, Michaelis & Wiskott 2007); applied to sound by
  spiking neurons, one slow unit found the tempo (Bellec et al. 2016); demanding sustained responses from model
  cortical units yields receptive fields like the recorded ones (Carlin & Elhilali 2013).
- *The catch for talkers [I].* Slowness binds what follows what. In a stream from one reader the slowest thing
  is the reader and the channel; phonemes are the *fast* things. A slowness unit on such a stream learns the
  voice, which is the opposite of what is wanted. It gives talker tolerance only when the same word arrives in
  two voices inside the trace window: an adult's word and the child's echo, two caregivers taking turns, a word
  repeated by a second speaker. And slow feature analysis "degrades if the network is trained to learn multiple
  invariances simultaneously" (Wiskott & Sejnowski 2002).
- *Test.* Train one pooling layer by trace on (a) the single-voice stream, (b) a stream where each isolated word
  is said by voice A and within 1–2 s by voice B. Compare across-talker match. Control: (b) with the pairing
  shuffled.

**C6. A teacher from the other sense. Likely (A6).**
- *Rule.* Hebbian links with decay from sound units to what is seen (the learner has these). Add the return path:
  sound units that drive the same seen thing are pulled together, or pooled by a unit that the seen thing
  excites; sound units that drive different things are kept apart. Three-factor: sound activity × pooling-unit
  activity × "the same thing is in view".
- *Test.* The Rost & McMurray design in the machine: one seen thing with one word in 1, 2, 8 or 18 voices; test
  with a new voice, and with a similar-sounding wrong word. The associative account predicts better
  generalisation *and* better rejection with more voices, provided the thing is in view.

**Not found.** A published model that learns talker-tolerant speech categories from raw multi-talker audio with
only local rules. The nearest: an adaptive-resonance model that normalises synthetic steady vowels by shifting a
strip map and matches human accuracy on the classic vowel set (Ames & Grossberg 2008; steady vowels only); a
convolutional spiking network with spike-timing plasticity and frequency weight sharing that reaches 97.5% on
spoken digits with a linear classifier on top (Dong, Huang & Xu 2018; I did not check whether its test speakers
were unseen).

**What a small local-rule system should do (C).** C1 and C2 first: they are textbook biology, need no learning,
and also remove the microphone. Then the envelope smoothing of C3. Then C4(b), because it explains fast
adaptation and needs no new population. C5 and C6 are the learned route to the same end and are the organic
ones; they need the diet of section B (the same word from more than one voice, close in time, with the thing in
view).

---

## D. Faces

RESEARCH_VISION_VIDEO.md section 1 has the newborn data, the top-heavy and contrast-polarity conditions, the
subcortical route and its critics, and the head-camera counts (faces in about a quarter of a young infant's
waking view, close, large, few individuals). The one-paragraph version, then what is new here.

**In brief (from that report).** A newborn turns further after a moving face-like pattern than after a scrambled
one. The preference needs dark blobs on a lighter ground and more elements in the upper half, is strongest in
the periphery, and a pattern with those properties that is not a face works as well: **established** behaviour,
**contested** specificity (general biases suffice in newborn humans; face-naive chicks do prefer faces; monkeys
reared without faces gave two answers). The fast route is **contested** (colliculus–pulvinar proposed; in
macaques the collicular face preference depends on the geniculate path).

### D1. How face following develops in the first months (new here)

- The newborn response is reflex-like and stimulus-driven; it "declines after 4–6 weeks", and preferential
  attention to faces then rises "at approximately 2 months", read as a hand-over from subcortical to cortical
  control; newborn orienting works best in the periphery, the 2-month-old's in central vision (Shultz, Klin &
  Jones 2018 review, full text). **Likely** as an account; the ages are **established**.
- Scanning: one-month-olds "fixated away from the faces most of the time" and when on a face stayed on a small
  part of the outline; two-month-olds fixated faces most of the time and the internal features, "especially the
  eyes" (Maurer & Salapatek 1976, 6 infants per age). "A dramatic increase in face fixations occurred between 5
  and 7 weeks", and "talking produced an intensification of scanning in the eye area" at 7 and 9–11 weeks (Haith,
  Bergman & Moore 1977).
- Face-to-face exchange with the mother grows between week 4 and week 9 (Lavelli & Fogel 2002, 16 dyads weekly).
- From 4 to 8 months attention moves from the eyes to the *mouth* of a talking face, and back towards the eyes at
  12 months for the native language (Lewkowicz & Hansen-Tift 2012).
- Smooth following of a moving face is a separate motor skill with its own timetable (pursuit gain 0.5 at 2
  months; RESEARCH_VISION_VIDEO.md section 2).

### D2. Sound helps find the face (new here)

- Newborns turn the head towards a sound 90° to the side, slowly: median 2.5 s to begin and 5.5 s to finish (Muir
  & Field 1979); they turn to a single source and not to a pair of loudspeakers giving the precedence illusion
  (Clifton et al. 1981). **Established.** A single microphone gives the learner no direction; this route is
  closed unless the page sends two channels.
- A newborn's preference for the mother's face appeared only when the infant had experienced her voice together
  with her face; with the voice withheld from birth there was no preference (Sai 2005, four experiments, one
  laboratory). **Likely.** Newborns later look longer at the face that *talked* to them, if it looked at them
  (Guellaï & Streri 2011).
- Information given in two senses in synchrony is learned where the same information in one sense is not
  (5-month-olds and rhythm; Bahrick & Lickliter 2000). Infants of 18–20 weeks match a heard vowel to the face
  making it (Kuhl & Meltzoff 1982); 8-month-olds notice when fluent speech leads the face by 500 ms and not by
  366 ms (Pons & Lewkowicz 2014). **Established** from about 4 months; I did not check newborns.
- The signal is there to be used: the area of the mouth opening and the sound envelope are robustly correlated,
  both fluctuate at 2–7 Hz, and the mouth moves 100–300 ms before the voice starts (Chandrasekaran et al. 2009).

### D3. Models that find faces or speakers without a face detector

| Model | Built in | Learned / result | Local? |
|---|---|---|---|
| Hershey & Movellan (NIPS 1999 meeting; full text) | nothing about faces. For every pixel, the correlation ρ between its intensity and the sound energy over the last 16 video frames (about half a second at 30 frames/s); synchrony = −½ log(1 − ρ²) | the map of synchrony peaks near the speaking mouth; its centroid follows which of two people is talking over 600 frames | yes: a running correlation per pixel |
| Butko, Fasel & Movellan 2006 (full text, one page) | a detector of *contingency in sound* (does the world answer when I make a noise); every camera frame is tagged "contingency present / absent". Tags are noisy: 30% of "present" frames had no person, 5% of "absent" frames had one | "in less than 6 minutes" a visual learner trained on those tags located people in new images and preferred schematic face drawings it had never seen. The authors' reading: newborn face preference could be rapid learning | the tag is local; the visual learner is a boosting-style method, not local |
| Rolf, Hanheide & Rohlfing 2009 (abstract) | bottom-up attention from audio-visual synchrony at signal level | attends to what a tutor shakes while naming it; shows that parents' speech and motion are synchronised | not stated |
| Pitti, Kuniyoshi, Quoy & Gaussier 2013 (abstract) | a model superior colliculus with a visual map and a touch map of the fetus's own face | Hebbian alignment of the two maps gives "sensitivity toward the spatial configuration of face-like patterns" | yes |
| Ullman, Harari & Dorfman 2012; Bednar & Miikkulainen 2003; Acerra et al. 2002 | see RESEARCH_BIO_AI.md 3(b) and RESEARCH_VISION_VIDEO.md | | |
| Deep networks trained on "does this sound belong to this frame" (Arandjelović & Zisserman 2018; Senocak et al. 2018; abstracts) | none | localise the sounding object; the second reports that without any supervision the method reaches "false conclusion in some cases" | no (backprop, scale) |

### D4. The minimal built-in bias the literature supports, and what is learned

**Built in (established as behaviour):** (1) orienting to change and motion, coarse, peripheral; (2) extra weight
for dark-on-light blobs in the upper part of a region; (3) orienting to sound; and, **likely**, (4) sensitivity to
sight and sound changing together. None of these is a face detector.
**Learned:** the appearance of faces (by 2–3 months), the eyes and then the mouth as places to look, individual
faces (the mother's within hours, with her voice), following a moving face (needs direction-selective units).
**Contested:** whether anything face-shaped is inborn beyond (2).

**What a small local-rule system should do (D).**
- Add a **synchrony term to the priority map**: for each coarse patch, a running correlation over about half a
  second between its change in luminance and the sound envelope, with the sound allowed to lag by 100–300 ms.
  It is a Hebbian trace between two signals the learner already has. When someone speaks to the camera, the
  moving mouth and jaw win the map. In silence the term is zero and the existing reflex decides.
- Let Hebb carry it over: units active at the synchronous place become associated with "speaker here", so the
  static look of that place (a face) draws the eye later without sound. This is Butko's result with a local
  learner in place of his.
- Expect the infant's order, not a jump: sticky and outline-bound at first, the eyes and mouth later.
- Score with a ruler that is not inside the learner: the share of gaze samples inside a face box (hand-marked or
  from any off-the-shelf detector used only for scoring), with the true sound against the same video with the
  sound shifted by several seconds. The difference is the part owed to synchrony.

---

## E. Making offline measures predict the live page

### E1. What other fields found

| Field | Finding | Source |
|---|---|---|
| Keyword spotting | the same baseline model: 88.2% correct on aligned one-second clips; on a 10-minute continuous stream "49.0% matched, 46.0% correctly, 3.0% wrongly, 0.0% false positives". Stream tests "don't know when words start and end" | Warden 2018, full text |
| Driving | "offline prediction error is not necessarily correlated with driving quality, and two models with identical prediction error can differ dramatically"; the correlation improves "by selecting an appropriate validation dataset and suitable offline metrics" | Codevilla et al. 2018 |
| Brain–machine interfaces | offline analysis says decode in 100–300 ms bins; with a person in the loop 25–50 ms bins are better, confirmed in a monkey; "closed-loop testing may suggest different choices than offline analyses" | Cunningham et al. 2011 |
| Continual learning | when the stream does not wait for the learner, "a simple baseline outperforms state-of-the-art" methods | Ghunaim et al. 2023 |
| Unsupervised speech | units are scored on *new speakers*, within and across talker, with a test that needs no training (ABX) | Dunbar et al. 2017; Schatz et al. 2013 |
| Far-field recognition | training on many simulated rooms plus point-source noises removes the gap to real rooms and also helps close talking | Ko et al. 2017 |
| Noisy recognition (CHiME-3) | changing microphones or noise environments between training and test matters little *when training covered several environments* | Vincent et al. 2017 (search summary only) |

**Strength.** Established as a general fact (independent fields, same result). Which practice matters most for
this learner is my judgement.

### E2. Practices, in the order they would have caught the three observations

1. **Test in the form of use.** Isolated words, from silence, not cut from sentences (B). Would have caught (1).
2. **Hold out speakers.** Never score a voice the ear was raised on without also scoring one it was not; report
   within-talker and across-talker side by side, and men, women and children separately. Would have caught (1).
3. **Go through the real channel.** The live path is a laptop microphone, a room, the browser, 16 kHz, 50 ms
   pieces. The page asks the browser for echo cancellation on and noise suppression and automatic gain off
   (`live/web/src/App.svelte` in the page's repository, read today), so loudness arrives raw and varies with
   distance and device; a value passed without `exact` is a preference the browser may ignore, and
   `track.getSettings()` shows what was applied (MDN page, opened; it does not state defaults). Keep a frozen
   set recorded *through the page* and replay it through the same path (LIVE.md already drives the page with a
   fake microphone).
4. **Score the stream, not the clip.** No alignment given; count words matched within a time tolerance, wrong
   words, and responses in silence, as the keyword-spotting metric does. Would have predicted (3).
5. **Test-then-learn on the live stream.** Score each word before the learner adapts to it, then let it adapt;
   the running score is the honest one for a system that learns while used (prequential evaluation; Gama et al.
   2013, listing only). Score a new talker's first word apart from the rest (A4).
6. **Closed loop for the eye.** Gaze changes what is seen next; a gaze model scored on recorded frames is the
   driving result above. Score with the camera live or with recorded video that the eye's window really moves
   over, and with the sound-shift control of D.
7. **Perturb what should not matter.** Random equalisation, gain, a 0.85–1.2 frequency warp, reverberation; a
   measure that moves under these is measuring the channel or the voice.

### E3. Material: isolated spoken words from many speakers

| Set | What | Licence | Opened |
|---|---|---|---|
| **Speech Commands v0.02** (Warden 2018) | 105,829 one-second clips of 35 words from 2,618 speakers, 16 kHz; recorded in the browser "through phone or laptop microphones, wherever users happened to be"; training, validation and test sets assigned by a hash of the file name (that the hash covers only the speaker part, so that no speaker is in two sets, is from **memory** of the released code); words: digits, yes/no and other commands, and **bed, bird, cat, dog, happy, house, tree, wow**, Marvin, Sheila (no "pizza") | CC BY 4.0 (stated in the paper) | paper, full text |
| Common Voice "single word target segment" (release 7.0) | digits zero–nine, yes, no, "hey", "Firefox", several languages | listed as CC0-1.0, with a ban on re-hosting and on identifying speakers | search summary only |
| Multilingual Spoken Words Corpus (Mazumder et al. 2021) | about 23.4 million one-second clips, over 340,000 words, 50 languages (Spanish included), about 115,000 source speakers; **cut out of read sentences** by forced alignment, so not spoken in isolation; 124 GB, with a 584 MB English/Spanish subset | CC BY 4.0 | search summary only |
| Free Spoken Digit Dataset | 3,000 recordings, 6 speakers, 8 kHz, trimmed | CC BY-SA 4.0 | repository readme |
| AudioMNIST (Becker et al. 2018) | 30,000 spoken digits, 60 speakers | MIT (repository metadata) | readme, abstract |
| Vowel set of Hillenbrand et al. 1995 | 139 speakers (45 men, 48 women, 46 children), 12 vowels in h-vowel-d words, 1,668 tokens with pitch and formant measurements | from the author's page; **no licence found**, and the page did not load today | paper abstract; documentation of an R package that redistributes the measurements |
| TIDIGITS | 25,000 digit sequences, 300 speakers | commercial licence (per Warden 2018); **not free** | — |
| LibriSpeech (for contrast: sentences) | about 1,000 hours of read English, many readers, 16 kHz | CC BY 4.0 | corpus page |

For this learner: Speech Commands is the match (isolated, many voices, browser, laptop microphones, a word the
user actually tried). The vowel set is the cheap test of C3 and C4 across men, women and children, if its terms
allow.

### E4. Material: face video like a webcam's or an infant's view

Infant-view corpora (SAYCam, BabyView: Databrary agreements; BabyView restricts AI agents) are in
RESEARCH_VISION_VIDEO.md section 7 and I add nothing to them. Frontal talking faces with sound:

| Set | What | Licence | Opened |
|---|---|---|---|
| **GRID** (Cooke et al. 2006) | 34 talkers (18 men, 16 women) × 1,000 short sentences, frontal face video and 25 kHz audio, word-level time alignments; video missing for one talker | CC BY 4.0 on the archive record (the 2006 abstract says "for research use") | archive record, abstract |
| RAVDESS (Livingstone & Russo 2018) | 24 actors, 7,356 files, 720p frontal video with speech and song in several emotions, 24.8 GB | archive record: CC BY-NC-SA 4.0 (its description text says "Creative Commons Attribution"; the record field is the stricter one) | archive record |
| CREMA-D (Cao et al. 2014) | 7,442 clips, 91 actors aged 20–74, 12 sentences | Open Database License; contents under the Database Contents License | repository readme |
| AVSpeech (Ephrat et al. 2018) | about 4,700 hours of 3–10 s segments from 290,000 online videos, one visible speaker each | **no licence stated** on the project page; the clips are other people's uploads | project page, abstract |

None of these is infant-like: adults, studio light, the head still and centred. GRID's word alignments make it
usable for both D (does gaze go to the speaker) and B (isolated-ish short commands in 34 voices). The honest
webcam-like set is the one recorded at the page.

**What a small local-rule system should do (E).** Build one frozen "page test" and treat it as the number that
counts: (a) ten to twenty words, each said alone by three to five people (a man, a woman, a child if possible)
through the page on a laptop; (b) the same words inside short sentences; (c) Speech Commands clips of the
overlapping words from speakers held out by the dataset's own split, played into the fake microphone; (d) scored
on the stream, first word of each talker apart. Report it beside every offline score in the log.

---

## Gaps and things not verified

- **From memory, not opened:** the 15–20% formant difference between men and women and any per-vowel averages
  (Peterson & Barney; Hillenbrand); the "about half" intelligibility of single words cut from conversation
  (Pollack & Pickett); Lobanov-style per-talker z-scoring and RASTA filtering as names for C1/C2 (not cited
  above for that reason); venues of Codevilla et al. (ECCV 2018) and Ghunaim et al. (CVPR 2023); the journal
  version of the Bergmann & Cristia meta-analysis (I opened the preprint record); that the Speech Commands
  split keeps each speaker in one set.
- **Listing or search summary only:** Irino & Patterson 2002; Bladon, Henton & Pickering 1984 (an auditory theory
  of normalisation as a shift of about one Bark between men and women: not used above because unopened); Singh,
  Morgan & White 2004; Summerfield et al. 1984; Dodd 1979; Pollack & Pickett 1964; Gama et al. 2013; Vincent et
  al. 2017; the MSWC and Common Voice single-word pages.
- **Looked for and not found:** a recording that shows pooling over tonotopic shift (C4); a local-rule model that
  learns talker-tolerant categories from raw multi-talker speech (C); newborn data on audio-visual synchrony (D2);
  a free corpus of *isolated* words by children; a freely licensed corpus of infant-view face video.
- **Could not open:** the full text of Vallabha et al. 2007 (how talkers were handled in their competitive
  learner); the Hillenbrand data page (empty response); Rolf et al. 2009 full text.
- **Single-laboratory results leaned on:** Sai 2005 (voice needed for the mother's-face preference); Schebesch et
  al. 2010 (brainstem faithful, midbrain/cortex partly size-tolerant); Keren-Portnoy et al. 2019.
- **My inferences, not findings:** the explanation of the thirty-voices collapse (A7); that harmonics dominate
  the low bands of this cochlea; that slowness on a one-talker stream learns the talker (C5); the band counts in
  C4; the reasons a sentence-raised ear misses isolated words (B); the synchrony term for the eye (D4).
- Almost everything here was read as an abstract. Sample sizes and procedures were checked only where the entry
  below says "full text".

---

## References

Status in brackets: **full text** (with what was checked), **abstract**, **listing**, **search summary**, **memory**.

### A. Talkers

- Adank P, Smits R, van Hout R (2004). A comparison of vowel normalization procedures for language variation research. *J Acoust Soc Am* 116:3099–3107. doi:10.1121/1.1795335 — **abstract**
- Apfelbaum KS, McMurray B (2011). Using variability to guide dimensional weighting: associative mechanisms in early word learning. *Cogn Sci* 35:1105–1138. doi:10.1111/j.1551-6709.2011.01181.x · PMC3601333 — **full text** (the learning rule; the single-speaker explanation; "relative variability" sentence)
- Assgari AA, Stilp CE (2015). Talker information influences spectral contrast effects in speech categorization. *J Acoust Soc Am* 138:3023–3032. doi:10.1121/1.4934559 — **abstract**
- Barreda S, Nearey TM (2012). The direct and indirect roles of fundamental frequency in vowel perception. *J Acoust Soc Am* 131:466–477. doi:10.1121/1.3662068 — **abstract**
- Bizley JK, Walker KMM, Silverman BW, King AJ, Schnupp JWH (2009). Interdependent encoding of pitch, timbre, and spatial location in auditory cortex. *J Neurosci* 29:2064–2075. doi:10.1523/jneurosci.4755-08.2009 — **abstract**
- Bizley JK, Walker KMM, King AJ, Schnupp JWH (2013). Spectral timbre perception in ferrets: discrimination of artificial vowels under different listening conditions. *J Acoust Soc Am* 133:365–376. doi:10.1121/1.4768798 — **abstract**
- Bladon RAW, Henton CG, Pickering JB (1984). Towards an auditory theory of speaker normalization. *Lang Commun* 4:59–69. doi:10.1016/0271-5309(84)90019-3 — **listing** (not used for any claim)
- Bonte M, Hausfeld L, Scharke W, Valente G, Formisano E (2014). Task-dependent decoding of speaker and vowel identity from auditory cortical response patterns. *J Neurosci* 34:4548–4557. doi:10.1523/jneurosci.4339-13.2014 — **abstract** (background; not cited in the text)
- Bulgarelli F, Bergelson E (2022). Talker variability shapes early word representations in English-learning 8-month-olds. *Infancy* 27:341–368. doi:10.1111/infa.12452 — **abstract**
- Bulgarelli F, Mielke J, Bergelson E (2021). Quantifying talker variability in North-American infants' daily input. *Cogn Sci* 46(1):e13075. doi:10.1111/cogs.13075 · PMC9940033 — **full text** (results 3.1: 71 tokens, 48 from the top talker, 23 from others, 5 talkers per word, 9 across words, 66 h per infant)
- Burdick CK, Miller JD (1975). Speech perception by the chinchilla: discrimination of sustained /a/ and /i/. *J Acoust Soc Am* 58:415–427. doi:10.1121/1.380686 — **abstract**
- Carruthers IM, Laplagne DA, Jaegle A, et al., Geffen MN (2015). Emergence of invariant representation of vocalizations in the auditory cortex. *J Neurophysiol* 114:2726–2740. doi:10.1152/jn.00095.2015 — **abstract**
- Chang EF, Rieger JW, Johnson K, Berger MS, Barbaro NM, Knight RT (2010). Categorical speech representation in human superior temporal gyrus. *Nat Neurosci* 13:1428–1432. doi:10.1038/nn.2641 — **abstract**
- Choi JY, Kou RSN, Perrachione TK (2022). Distinct mechanisms for talker adaptation operate in parallel on different timescales. *Psychon Bull Rev* 29:627–634. doi:10.3758/s13423-021-02019-3 — **abstract**
- Clarke CM, Garrett MF (2004). Rapid adaptation to foreign-accented English. *J Acoust Soc Am* 116:3647–3658. doi:10.1121/1.1815131 — **abstract**
- Dean I, Harper NS, McAlpine D (2005). Neural population coding of sound level adapts to stimulus statistics. *Nat Neurosci* 8:1684–1689. doi:10.1038/nn1541 — **abstract**
- DeCasper AJ, Fifer WP (1980). Of human bonding: newborns prefer their mothers' voices. *Science* 208:1174–1176. doi:10.1126/science.7375928 — **abstract**
- Dehaene-Lambertz G, Pena M (2001). Electrophysiological evidence for automatic phonetic processing in neonates. *Neuroreport* 12:3155–3158. doi:10.1097/00001756-200110080-00034 — **abstract**
- Di Liberto GM, Attaheri A, Cantisani G, et al., Goswami U (2023). Emergence of the cortical encoding of phonetic features in the first year of life. *Nat Commun* 14:7789. doi:10.1038/s41467-023-43490-x — **abstract**
- Estes KG, Lew-Williams C (2015). Listening through voices: infant statistical word segmentation across multiple speakers. *Dev Psychol* 51:1517–1528. doi:10.1037/a0039725 — **abstract**
- Firzlaff U, Schuchmann M, Grunwald JE, Schuller G, Wiegrebe L (2007). Object-oriented echo perception and cortical representation in echolocating bats. *PLoS Biol* 5:e100. doi:10.1371/journal.pbio.0050100 — **abstract**
- Formisano E, De Martino F, Bonte M, Goebel R (2008). "Who" is saying "what"? Brain-based decoding of human voice and speech. *Science* 322:970–973. doi:10.1126/science.1164318 — **abstract**
- Galle ME, Apfelbaum KS, McMurray B (2015). The role of single talker acoustic variation in early word learning. *Lang Learn Dev* 11:66–79. doi:10.1080/15475441.2014.895249 — **abstract**
- Gennari G, Marti S, Palu M, Fló A, Dehaene-Lambertz G (2021). Orthogonal neural codes for speech in the infant brain. *Proc Natl Acad Sci USA* 118:e2020410118. doi:10.1073/pnas.2020410118 — **abstract** (background; not cited in the text)
- Hamilton LS, Oganian Y, Hall J, Chang EF (2021). Parallel and distributed encoding of speech across human auditory cortex. *Cell* 184:4626–4639. doi:10.1016/j.cell.2021.07.019 — **abstract**
- Hillenbrand J, Getty LA, Clark MJ, Wheeler K (1995). Acoustic characteristics of American English vowels. *J Acoust Soc Am* 97:3099–3111. doi:10.1121/1.411872 — **abstract** (speaker counts; the formant table not seen)
- Holt LL (2005). Temporally nonadjacent nonlinguistic sounds affect speech categorization. *Psychol Sci* 16:305–312. doi:10.1111/j.0956-7976.2005.01532.x — **abstract**
- Houston DM, Jusczyk PW (2000). The role of talker-specific information in word segmentation by infants. *J Exp Psychol Hum Percept Perform* 26:1570–1582. doi:10.1037//0096-1523.26.5.1570 — **abstract**
- Houston DM, Jusczyk PW (2003). Infants' long-term memory for the sound patterns of words and voices. *J Exp Psychol Hum Percept Perform* 29:1143–1154. doi:10.1037/0096-1523.29.6.1143 — **abstract**
- Irino T, Patterson RD (2002). Segregating information about the size and shape of the vocal tract using a time-domain auditory model: the stabilised wavelet-Mellin transform. *Speech Commun* 36:181–203. doi:10.1016/S0167-6393(00)00085-6 — **listing** (its claim as described in the full text of Smith et al. 2005)
- Johnson EK, Seidl A, Tyler MD (2014). The edge factor in early word segmentation: utterance-level prosody enables word form extraction by 6-month-olds. *PLoS One* 9:e83546. doi:10.1371/journal.pone.0083546 — **full text**, in part (design of the four experiments; the voice change; edge hypothesis)
- Johnson K, Sjerps MJ (2021). Speaker normalization in speech perception. In *The Handbook of Speech Perception*, 2nd ed., pp. 145–176. doi:10.1002/9781119184096.ch6 — **abstract**
- Jusczyk PW, Pisoni DB, Mullennix J (1992). Some consequences of stimulus variability on speech processing by 2-month-old infants. *Cognition* 43:253–291. doi:10.1016/0010-0277(92)90014-9 — **abstract**
- Kleinschmidt DF, Jaeger TF (2015). Robust speech perception: recognize the familiar, generalize to the similar, and adapt to the novel. *Psychol Rev* 122:148–203. doi:10.1037/a0038695 — **abstract**
- von Kriegstein K, Warren JD, Ives DT, Patterson RD, Griffiths TD (2006). Processing the acoustic effect of size in speech sounds. *NeuroImage* 32:368–375. doi:10.1016/j.neuroimage.2006.02.045 — **abstract**
- von Kriegstein K, Smith DRR, Patterson RD, Ives DT, Griffiths TD (2007). Neural representation of auditory size in the human voice and in sounds from other resonant sources. *Curr Biol* 17:1123–1128. doi:10.1016/j.cub.2007.05.061 — **abstract**
- Kuhl PK (1979). Speech perception in early infancy: perceptual constancy for spectrally dissimilar vowel categories. *J Acoust Soc Am* 66:1668–1679. doi:10.1121/1.383639 — **abstract**
- Kuhl PK, Meltzoff AN (1996). Infant vocalizations in response to speech: vocal imitation and developmental change. *J Acoust Soc Am* 100:2425–2438. doi:10.1121/1.417951 — **abstract**
- Ladefoged P, Broadbent DE (1957). Information conveyed by vowels. *J Acoust Soc Am* 29:98–104. doi:10.1121/1.1908694 — **abstract**
- Lively SE, Logan JS, Pisoni DB (1993). Training Japanese listeners to identify English /r/ and /l/. II: the role of phonetic environment and talker variability in learning new perceptual categories. *J Acoust Soc Am* 94:1242–1255. doi:10.1121/1.408177 — **abstract**
- Lohse M, Bajo VM, King AJ, Willmore BDB (2020). Neural circuits underlying auditory contrast gain control and their perceptual implications. *Nat Commun* 11:324. doi:10.1038/s41467-019-14163-5 — **full text**, in part (the three median time constants)
- Magnuson JS, Nusbaum HC, Akahane-Yamada R, Saltzman D (2021). Talker familiarity and the accommodation of talker variability. *Atten Percept Psychophys* 83:1842–1860. doi:10.3758/s13414-020-02203-y — **abstract**
- Marean GC, Werner LA, Kuhl PK (1992). Vowel categorization by very young infants. *Dev Psychol* 28:396–405. doi:10.1037/0012-1649.28.3.396 — **abstract**
- Mesgarani N, Cheung C, Johnson K, Chang EF (2014). Phonetic feature encoding in human superior temporal gyrus. *Science* 343:1006–1010. doi:10.1126/science.1245994 — **abstract**
- Monahan PJ, Idsardi WJ (2010). Auditory sensitivity to formant ratios: toward an account of vowel normalisation. *Lang Cogn Process* 25:808–839. doi:10.1080/01690965.2010.490047 — **abstract**
- Mullennix JW, Pisoni DB, Martin CS (1989). Some effects of talker variability on spoken word recognition. *J Acoust Soc Am* 85:365–378. doi:10.1121/1.397688 — **abstract**
- Norris D, McQueen JM, Cutler A (2003). Perceptual learning in speech. *Cogn Psychol* 47:204–238. doi:10.1016/s0010-0285(03)00006-9 — **abstract**
- Ohms VR, Gill A, Van Heijningen CAA, Beckers GJL, ten Cate C (2010). Zebra finches exhibit speaker-independent phonetic perception of human speech. *Proc R Soc B* 277:1003–1009. doi:10.1098/rspb.2009.1788 — **abstract**
- Peterson GE, Barney HL (1952). Control methods used in a study of the vowels. *J Acoust Soc Am* 24:175–184. doi:10.1121/1.1906875 — **abstract** (its formant averages are from **memory**)
- Polka L, Masapollo M, Ménard L (2014). Who's talking now? Infants' perception of vowels with infant vocal properties. *Psychol Sci* 25:1448–1456. doi:10.1177/0956797614533571 — **abstract**
- Polka L, Alonso-Arteche MF, Phillips NK, Moradi S, Ménard L, Masapollo M (2025). Infants' attraction to infant vocalizations: a catalyst for infant development. *Infant Behav Dev* 81:102150. doi:10.1016/j.infbeh.2025.102150 — **abstract**
- Potter CE, Saffran JR (2017). Exposure to multiple accents supports infants' understanding of novel accents. *Cognition* 166:67–72. doi:10.1016/j.cognition.2017.05.031 — **abstract**
- Rabinowitz NC, Willmore BDB, King AJ, Schnupp JWH (2013). Constructing noise-invariant representations of sound in the auditory pathway. *PLoS Biol* 11:e1001710. doi:10.1371/journal.pbio.1001710 — **abstract**
- Robinson BL, McAlpine D (2009). Gain control mechanisms in the auditory pathway. *Curr Opin Neurobiol* 19:402–407. doi:10.1016/j.conb.2009.07.006 — **abstract** (background; not cited in the text)
- Rost GC, McMurray B (2009). Speaker variability augments phonological processing in early word learning. *Dev Sci* 12:339–349. doi:10.1111/j.1467-7687.2008.00786.x · PMC3011987 — **full text**, in part (18 speakers, 54 exemplars, 36 heard in habituation, the switch task)
- Rost GC, McMurray B (2010). Finding the signal by adding noise: the role of noncontrastive phonetic variability in early word learning. *Infancy* 15(6). doi:10.1111/j.1532-7078.2010.00033.x — **abstract**
- Schebesch G, Lingner A, Firzlaff U, Wiegrebe L, Grothe B (2010). Perception and neural representation of size-variant human vowels in the Mongolian gerbil. *Hear Res* 261:1–8. doi:10.1016/j.heares.2009.12.016 — **abstract**
- Schmale R, Seidl A (2009). Accommodating variability in voice and foreign accent: flexibility of early word representations. *Dev Sci* 12:583–601. doi:10.1111/j.1467-7687.2009.00809.x — **abstract**
- Schmale R, Cristià A, Seidl A, Johnson EK (2010). Developmental changes in infants' ability to cope with dialect variation in word recognition. *Infancy* 15:650–662. doi:10.1111/j.1532-7078.2010.00032.x — **abstract**
- Sharpee TO, Atencio CA, Schreiner CE (2011). Hierarchical representations in the auditory cortex. *Curr Opin Neurobiol* 21:761–767. doi:10.1016/j.conb.2011.05.027 — **abstract**
- Singh L (2008). Influences of high and low variability on infant word recognition. *Cognition* 106:833–870. doi:10.1016/j.cognition.2007.05.002 — **abstract**
- Singh L, Morgan JL, White KS (2004). Preference and processing: the role of speech affect in early spoken word recognition. *J Mem Lang* 51:173–189. doi:10.1016/j.jml.2004.04.004 — **listing** (not used for any claim)
- Sjerps MJ, Fox NP, Johnson K, Chang EF (2019). Speaker-normalized sound representations in the human auditory cortex. *Nat Commun* 10:2465. doi:10.1038/s41467-019-10365-z — **full text**, in part (design; 98 task-related electrodes; contrast-enhancement account)
- Sjerps MJ, Mitterer H, McQueen JM (2011). Listening to different speakers: on the time-course of perceptual compensation for vocal-tract characteristics. *Neuropsychologia* 49:3831–3846. doi:10.1016/j.neuropsychologia.2011.09.044 — **abstract**
- Smith DRR, Patterson RD, Turner R, Kawahara H, Irino T (2005). The processing and perception of size information in speech sounds. *J Acoust Soc Am* 117:305–318. doi:10.1121/1.1828637 · PMC2346562 — **full text**, in part (the log-axis shift sentence; scaling range 0.5–3.0, 5–32 cm; 16 cm adult male mean; the rival learned-mapping view)
- Stilp C (2020). Acoustic context effects in speech perception. *WIREs Cogn Sci* 11:e1517. doi:10.1002/wcs.1517 — **abstract**
- Syrdal AK, Gopal HS (1986). A perceptual model of vowel recognition based on the auditory representation of American English vowels. *J Acoust Soc Am* 79:1086–1100. doi:10.1121/1.393381 — **abstract**
- Town SM, Wood KC, Bizley JK (2018). Sound identity is represented robustly in auditory cortex during perceptual constancy. *Nat Commun* 9:4786. doi:10.1038/s41467-018-07237-3 — **abstract**
- Turner RE, Walters TC, Monaghan JJM, Patterson RD (2009). A statistical, formant-pattern model for segregating vowel type and vocal-tract length in developmental formant data. *J Acoust Soc Am* 125:2374–2386. doi:10.1121/1.3079772 · PMC2824129 — **full text**, in part (80% and 90% figures; 9.4 cm and 15 cm examples)
- van Heugten M, Johnson EK (2012). Infants exposed to fluent natural speech succeed at cross-gender word recognition. *J Speech Lang Hear Res* 55:554–560. doi:10.1044/1092-4388(2011/10-0347) — **abstract**
- Walker KMM, Bizley JK, King AJ, Schnupp JWH (2011). Multiplexed and robust representations of sound features in auditory cortex. *J Neurosci* 31:14565–14576. doi:10.1523/jneurosci.2074-11.2011 — **abstract**
- Watkins AJ, Makin SJ (1994). Perceptual compensation for speaker differences and for spectral-envelope distortion. *J Acoust Soc Am* 96:1263–1282. doi:10.1121/1.410275 — **abstract**
- Willmore BDB, King AJ (2023). Adaptation in auditory processing. *Physiol Rev* 103:1025–1058. doi:10.1152/physrev.00011.2022 — **abstract**
- Yeung HH, Werker JF (2009). Learning words' sounds before learning how words sound: 9-month-olds use distinct objects as cues to categorize speech information. *Cognition* 113:234–243. doi:10.1016/j.cognition.2009.08.010 — **abstract**

### B. Single words and running speech

- Bergelson E, Amatuni A, Dailey S, Koorathota S, Tor S (2019). Day by day, hour by hour: naturalistic language input to infants. *Dev Sci* 22:e12715. doi:10.1111/desc.12715 — **full text**, in part (background; not cited for a number)
- Bergmann C, Cristia A (2016). Development of infants' segmentation of words from native speech: a meta-analytic approach. Preprint record doi:10.31234/osf.io/fbgc6_v2 — **abstract** of the preprint (168 experiments, 3,774 infants); the journal (*Dev Sci*) is from **memory**
- Brent MR, Siskind JM (2001). The role of exposure to isolated words in early vocabulary development. *Cognition* 81:B33–B44. doi:10.1016/s0010-0277(01)00122-6 — **abstract**; the 9%, 27% and 75% figures as quoted in the full text of Lew-Williams et al. 2011
- Fernald A, Hurtado N (2006). Names in frames: infants interpret words in sentence frames faster than words in isolation. *Dev Sci* 9:F33–F40. doi:10.1111/j.1467-7687.2006.00482.x — **abstract**
- Fernald A, Morikawa H (1993). Common themes and cultural variations in Japanese and American mothers' speech to infants. *Child Dev* 64:637–656. doi:10.2307/1131208 — **abstract**; the 9% figure as quoted in Lew-Williams et al. 2011
- Junge C, Kooijman V, Hagoort P, Cutler A (2012). Rapid recognition at 10 months as a predictor of language development. *Dev Sci* 15:463–473. doi:10.1111/j.1467-7687.2012.1144.x — **abstract**
- Jusczyk PW, Aslin RN (1995). Infants' detection of the sound patterns of words in fluent speech. *Cogn Psychol* 29:1–23. doi:10.1006/cogp.1995.1010 — **abstract**
- Keren-Portnoy T, Vihman M, Lindop Fisher R (2019; online 2018). Do infants learn from isolated words? An ecological study. *Lang Learn Dev* 15:47–63. doi:10.1080/15475441.2018.1503542 — **abstract**
- Kooijman V, Hagoort P, Cutler A (2005). Electrophysiological evidence for prelinguistic infants' word recognition in continuous speech. *Cogn Brain Res* 24:109–116. doi:10.1016/j.cogbrainres.2004.12.009 — **abstract**
- Lew-Williams C, Pelucchi B, Saffran JR (2011). Isolated words enhance statistical language learning in infancy. *Dev Sci* 14:1323–1329. doi:10.1111/j.1467-7687.2011.01079.x · PMC3280507 — **full text**, in part (introduction's figures; main result)
- Martin A, Schatz T, Versteegh M, Miyazawa K, Mazuka R, Dupoux E, Cristia A (2015). Mothers speak less clearly to infants than to adults: a comprehensive test of the hyperarticulation hypothesis. *Psychol Sci* 26:341–347. doi:10.1177/0956797614562453 — **abstract**
- Nygaard LC, Pisoni DB (1998). Talker-specific learning in speech perception. *Percept Psychophys* 60:355–376. doi:10.3758/bf03206860 — **abstract**
- Pickett JM, Pollack I (1963). Intelligibility of excerpts from fluent speech: effects of rate of utterance and duration of excerpt. *Lang Speech* 6:151–164. doi:10.1177/002383096300600304 — **abstract**
- Pollack I, Pickett JM (1963). The intelligibility of excerpts from conversation. *Lang Speech* 6:165–171. doi:10.1177/002383096300600305 — **abstract**
- Pollack I, Pickett JM (1964). Intelligibility of excerpts from fluent speech: auditory vs. structural context. *J Verbal Learn Verbal Behav* 3:79–84. doi:10.1016/s0022-5371(64)80062-1 — **listing**
- Seidl A, Johnson EK (2006). Infant word segmentation revisited: edge alignment facilitates target extraction. *Dev Sci* 9:565–573. doi:10.1111/j.1467-7687.2006.00534.x — **abstract**
- Swingley D, Humphrey C (2018). Quantitative linguistic predictors of infants' learning of specific English words. *Child Dev* 89:1247–1267. doi:10.1111/cdev.12731 · PMC5538897 — **full text**, in part (the controls on the isolated-word effect; the duration ratios)
- Thiessen ED, Hill EA, Saffran JR (2005). Infant-directed speech facilitates word segmentation. *Infancy* 7:53–71. doi:10.1207/s15327078in0701_5 — **abstract**

### C. Mechanisms

- Abdel-Hamid O, Mohamed A, Jiang H, Deng L, Penn G, Yu D (2014). Convolutional neural networks for speech recognition. *IEEE/ACM Trans Audio Speech Lang Process* 22:1533–1545. doi:10.1109/TASLP.2014.2339736 — **full text**, in part (the vocal-tract-length rationale; pooling size 6) — backprop; cited for the pooling result only
- Ames H, Grossberg S (2008). Speaker normalization using cortical strip maps: a neural model for steady-state vowel categorization. *J Acoust Soc Am* 124:3918–3936. doi:10.1121/1.2997478 — **abstract**
- Bellec G, Galtier M, Brette R, Yger P (2016). Slow feature analysis with spiking neurons and its application to audio stimuli. *J Comput Neurosci* 40:317–329. doi:10.1007/s10827-016-0599-3 — **abstract**
- Carlin MA, Elhilali M (2013). Sustained firing of model central auditory neurons yields a discriminative spectro-temporal representation for natural sounds. *PLoS Comput Biol* 9:e1002982. doi:10.1371/journal.pcbi.1002982 — **abstract**
- Deng L, Abdel-Hamid O, Yu D (2013). A deep convolutional neural network using heterogeneous pooling for trading acoustic invariance with phonetic confusion. *Proc ICASSP 2013*. https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/RevisedFinal-multiPooling-ICASSP2013-LiDongOssama.pdf — **full text**, in part (pooling 1 to 12 and the confusions) — backprop
- Dong M, Huang X, Xu B (2018). Unsupervised speech recognition through spike-timing-dependent plasticity in a convolutional spiking neural network. *PLoS One* 13:e0204596. doi:10.1371/journal.pone.0204596 — **abstract**
- Feldman NH, Griffiths TL, Goldwater S, Morgan JL (2013). A role for the developing lexicon in phonetic category acquisition. *Psychol Rev* 120:751–778. doi:10.1037/a0034245 — **abstract**
- Földiák P (1991). Learning invariance from transformation sequences. *Neural Comput* 3:194–200. doi:10.1162/neco.1991.3.2.194 — **abstract**
- Jaitly N, Hinton GE (2013). Vocal tract length perturbation (VTLP) improves speech recognition. *ICML Workshop on Deep Learning for Audio, Speech and Language*. https://www.cs.toronto.edu/~ndjaitly/jaitly-icml13.pdf — **full text**, in part (warp range 0.9–1.1; gains) — backprop
- Kohonen T (1988). The "neural" phonetic typewriter. *Computer* 21(3):11–22. doi:10.1109/2.28 — **abstract**
- Lee L, Rose RC (1998). A frequency warping approach to speaker normalization. *IEEE Trans Speech Audio Process* 6:49–60. doi:10.1109/89.650310 — **abstract**
- McMurray B, Aslin RN, Toscano JC (2009). Statistical learning of phonetic categories: insights from a computational approach. *Dev Sci* 12:369–378. doi:10.1111/j.1467-7687.2009.00822.x — **abstract**
- Mesgarani N, David SV, Fritz JB, Shamma SA (2014). Mechanisms of noise robust representation of speech in primary auditory cortex. *Proc Natl Acad Sci USA* 111:6792–6797. doi:10.1073/pnas.1318017111 — **abstract**
- Schatz T, Feldman NH, Goldwater S, Cao XN, Dupoux E (2021). Early phonetic learning without phonetic categories: insights from large-scale simulations on realistic input. *Proc Natl Acad Sci USA* 118:e2001844118. doi:10.1073/pnas.2001844118 — **abstract**
- Sprekeler H, Michaelis C, Wiskott L (2007). Slowness: an objective for spike-timing-dependent plasticity? *PLoS Comput Biol* 3:e112. doi:10.1371/journal.pcbi.0030112 — **abstract**
- Summerfield Q, Haggard M, Foster J, Gray S (1984). Perceiving vowels from uniform spectra: phonetic exploration of an auditory aftereffect. *Percept Psychophys* 35:203–213. doi:10.3758/bf03205933 — **listing** (the description in C2 is from **memory**)
- Vallabha GK, McClelland JL, Pons F, Werker JF, Amano S (2007). Unsupervised learning of vowel categories from infant-directed speech. *Proc Natl Acad Sci USA* 104:13273–13278. doi:10.1073/pnas.0705369104 — **abstract** (full text could not be opened)
- Wang Y, Getreuer P, Hughes T, Lyon RF, Saurous RA (2017). Trainable frontend for robust and far-field keyword spotting. arXiv:1607.05666 — **abstract** (venue, ICASSP 2017, from memory)
- Wiskott L, Sejnowski TJ (2002). Slow feature analysis: unsupervised learning of invariances. *Neural Comput* 14:715–770. doi:10.1162/089976602317318938 — **abstract**

### D. Faces

- Arandjelović R, Zisserman A (2018). Objects that sound. arXiv:1712.06651 — **abstract** — backprop
- Bahrick LE, Lickliter R (2000). Intersensory redundancy guides attentional selectivity and perceptual learning in infancy. *Dev Psychol* 36:190–201. doi:10.1037//0012-1649.36.2.190 — **abstract**
- Butko NJ, Fasel IR, Movellan JR (2006). Learning about humans during the first 6 minutes of life. *Proc 5th Int Conf on Development and Learning*. https://mplab.ucsd.edu/46/media/69_butko_paper.pdf — **full text** (a one-page paper; all numbers quoted are in it)
- Chandrasekaran C, Trubanova A, Stillittano S, Caplier A, Ghazanfar AA (2009). The natural statistics of audiovisual speech. *PLoS Comput Biol* 5:e1000436. doi:10.1371/journal.pcbi.1000436 — **abstract**
- Clifton RK, Morrongiello BA, Kulig JW, Dowd JM (1981). Newborns' orientation toward sound: possible implications for cortical development. *Child Dev* 52:833–838. doi:10.1111/j.1467-8624.1981.tb03121.x — **abstract**
- Dodd B (1979). Lip reading in infants: attention to speech presented in- and out-of-synchrony. *Cogn Psychol* 11:478–484. doi:10.1016/0010-0285(79)90021-5 — **listing** (not used for any claim)
- Guellaï B, Streri A (2011). Cues for early social skills: direct gaze modulates newborns' recognition of talking faces. *PLoS One* 6:e18610. doi:10.1371/journal.pone.0018610 — **abstract**
- Haith MM, Bergman T, Moore MJ (1977). Eye contact and face scanning in early infancy. *Science* 198:853–855. doi:10.1126/science.918670 — **abstract**
- Hershey J, Movellan J (2000). Audio vision: using audio-visual synchrony to locate sounds. *Advances in Neural Information Processing Systems 12* (the 1999 meeting), pp. 813–819. https://proceedings.nips.cc/paper_files/paper/1999/file/b618c3210e934362ac261db280128c22-Paper.pdf — **full text**, in part (the measure, the 16-frame window, the two-speaker test, the stated limits)
- Kuhl PK, Meltzoff AN (1982). The bimodal perception of speech in infancy. *Science* 218:1138–1141. doi:10.1126/science.7146899 — **abstract**
- Lavelli M, Fogel A (2002). Developmental changes in mother-infant face-to-face communication: birth to 3 months. *Dev Psychol* 38:288–305. doi:10.1037//0012-1649.38.2.288 — **abstract**
- Lewkowicz DJ, Hansen-Tift AM (2012). Infants deploy selective attention to the mouth of a talking face when learning speech. *Proc Natl Acad Sci USA* 109:1431–1436. doi:10.1073/pnas.1114783109 — **abstract**
- Maurer D, Salapatek P (1976). Developmental changes in the scanning of faces by young infants. *Child Dev* 47:523–527. doi:10.2307/1128813 — **abstract**
- Muir D, Field J (1979). Newborn infants orient to sounds. *Child Dev* 50:431–436. doi:10.1111/j.1467-8624.1979.tb04125.x — **abstract**
- Pitti A, Kuniyoshi Y, Quoy M, Gaussier P (2013). Modeling the minimal newborn's intersubjective mind: the visuotopic-somatotopic alignment hypothesis in the superior colliculus. *PLoS One* 8:e69474. doi:10.1371/journal.pone.0069474 — **abstract**
- Pons F, Lewkowicz DJ (2014). Infant perception of audio-visual speech synchrony in familiar and unfamiliar fluent speech. *Acta Psychol* 149:142–147. doi:10.1016/j.actpsy.2013.12.013 — **abstract**
- Rolf M, Hanheide M, Rohlfing KJ (2009). Attention via synchrony: making use of multimodal cues in social learning. *IEEE Trans Auton Ment Dev* 1:55–67. doi:10.1109/TAMD.2009.2021091 — **abstract**
- Sai FZ (2005). The role of the mother's voice in developing mother's face preference: evidence for intermodal perception at birth. *Infant Child Dev* 14:29–50. doi:10.1002/icd.376 — **abstract**
- Senocak A, Oh T-H, Kim J, Yang M-H, Kweon IS (2018). Learning to localize sound source in visual scenes. arXiv:1803.03849 — **abstract** — backprop
- Shultz S, Klin A, Jones W (2018). Neonatal transitions in social behavior and their implications for autism. *Trends Cogn Sci* 22:452–469. doi:10.1016/j.tics.2018.02.012 · PMC6554740 — **full text**, in part (the passages on reflex-like orienting, the decline at 4–6 weeks, the change at 2 months, subcortical to cortical)

### E. Evaluation and material

- Becker S, Vielhaben J, Ackermann M, Müller K-R, Lapuschkin S, Samek W (2018). AudioMNIST: exploring explainable artificial intelligence for audio analysis on a simple benchmark. arXiv:1807.03418; https://github.com/soerenab/AudioMNIST — **abstract**; repository readme and licence field
- Cao H, Cooper DG, Keutmann MK, Gur RC, Nenkova A, Verma R (2014). CREMA-D: crowd-sourced emotional multimodal actors dataset. *IEEE Trans Affect Comput* 5:377–390. doi:10.1109/TAFFC.2014.2336244; https://github.com/CheyneyComputerScience/CREMA-D — repository **readme** (counts, licence); the paper not opened
- Codevilla F, López AM, Koltun V, Dosovitskiy A (2018). On offline evaluation of vision-based driving models. arXiv:1809.04843 — **abstract**
- Cooke M, Barker J, Cunningham S, Shao X (2006). An audio-visual corpus for speech perception and automatic speech recognition. *J Acoust Soc Am* 120:2421–2424. doi:10.1121/1.2229005; archive record doi:10.5281/zenodo.3625687 — **abstract**; archive record (contents, licence field)
- Cunningham JP, Nuyujukian P, Gilja V, Chestek CA, Ryu SI, Shenoy KV (2011). A closed-loop human simulator for investigating the role of feedback control in brain-machine interfaces. *J Neurophysiol* 105:1932–1949. doi:10.1152/jn.00503.2010 — **abstract**
- Dunbar E, Cao XN, Benjumea J, Karadayi J, Bernard M, Besacier L, Anguera X, Dupoux E (2017). The Zero Resource Speech Challenge 2017. arXiv:1712.04313 — **full text**, in part (the task definitions and table 2)
- Ephrat A, Mosseri I, Lang O, Dekel T, Wilson K, Hassidim A, Freeman WT, Rubinstein M (2018). Looking to listen at the cocktail party: a speaker-independent audio-visual model for speech separation. *ACM Trans Graph* 37(4):112. arXiv:1804.03619; https://looking-to-listen.github.io/avspeech/ — **abstract**; project page (no licence stated)
- Free Spoken Digit Dataset. https://github.com/Jakobovski/free-spoken-digit-dataset — repository **readme**
- Gama J, Sebastião R, Rodrigues PP (2013). On evaluating stream learning algorithms. *Mach Learn* 90:317–346. doi:10.1007/s10994-012-5320-9 — **listing**
- Ghunaim Y, Bibi A, Alhamoud K, Alfarra M, Hammoud HAAK, Prabhu A, Torr PHS, Ghanem B (2023). Real-time evaluation in online continual learning: a new hope. arXiv:2302.01047 — **abstract**
- Ko T, Peddinti V, Povey D, Seltzer ML, Khudanpur S (2017). A study on data augmentation of reverberant speech for robust speech recognition. *Proc ICASSP 2017*, pp. 5220–5224. doi:10.1109/icassp.2017.7953152 — **abstract**
- LibriSpeech corpus page. https://www.openslr.org/12/ — **opened** (summary and licence line)
- Livingstone SR, Russo FA (2018). The Ryerson Audio-Visual Database of Emotional Speech and Song (RAVDESS). *PLoS One* 13:e0196391. doi:10.1371/journal.pone.0196391; archive record doi:10.5281/zenodo.1188976 — archive record (contents, licence field); the paper as **listing**
- Mazumder M, et al. (2021). Multilingual Spoken Words Corpus. *NeurIPS Datasets and Benchmarks*. — **search summary** (figures and licence as summarised from the dataset and proceedings pages; I did not open them)
- MDN Web Docs. MediaTrackConstraints: autoGainControl property. https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/autoGainControl — **opened**
- Mozilla Common Voice, "Single Word Target Segment" (release 7.0). — **search summary**
- phonTools (R package), documentation of the dataset `h95`. https://search.r-project.org/CRAN/refmans/phonTools/html/h95.html — **opened** (139 speakers, 1,668 rows, variables)
- Schatz T, Peddinti V, Bach F, Jansen A, Hermansky H, Dupoux E (2013). Evaluating speech features with the minimal-pair ABX task: analysis of the classical MFC/PLP pipeline. *Proc Interspeech 2013*, pp. 1781–1785. doi:10.21437/interspeech.2013-441 — **abstract**
- Vincent E, Watanabe S, Nugraha AA, Barker J, Marxer R (2017). An analysis of environment, microphone and data simulation mismatches in robust speech recognition. *Comput Speech Lang* 46:535–557. doi:10.1016/j.csl.2016.11.005 — **search summary** of the abstract
- Warden P (2018). Speech Commands: a dataset for limited-vocabulary speech recognition. arXiv:1804.03209 — **full text** (licence, counts, word list, collection method, the two evaluation results, the remarks on other corpora)

---

## Ranked: the five changes most likely to close the gap

1. **Make the page's situation the test: a frozen set of single words from other people, through the laptop
   microphone and the browser, scored on the stream.**
   *Why:* every other change here is judged by it, and the field's own reference shows the size of what an
   aligned, same-form test hides (88.2% on clips, 49% matched on a stream, same model).
   *Cheap test of the test:* record ten words from three people through the page and add held-out-speaker clips
   of "dog", "cat", "bird", "house", "tree" from Speech Commands (CC BY 4.0); replay through the fake microphone;
   the present ear should score near zero on it while scoring well offline. If it does, the test sees the gap.

2. **Normalise before categorising: per-band adaptation on two time scales (seconds for the talker and the
   microphone, 100–200 ms for contrast), and give the sound units the smoothed envelope, not the harmonics.**
   *Why:* this is what every station below auditory cortex does and what the cochlea model lacks; it removes the
   microphone and most of what makes one voice's spectra unlike another's, with no learning and no new units.
   *Cheap test:* on stored cochleagrams, across-talker against within-talker match of the same word (or ABX
   error), before and after; and the same recordings passed through random equalisation and gain.

3. **Change the diet to the infant's: one main voice for about two thirds, a handful of others brought in
   gradually, about one utterance in ten a single word said next to a sentence that contains it, the thing in
   view.**
   *Why:* thirty equal voices into an un-normalised competitive layer splits every sound thirty ways, and
   variability is known to help only a learner that is tying the word to something constant; isolated words are
   the form the page asks for and the form infants learn first.
   *Cheap test:* three short lives (one voice, sentences only / one voice with 10% isolated words / main voice
   plus four with 10% isolated words), three seeds each, scored on the page test of change 1.

4. **Tolerance to a shift along the frequency axis, set per talker in the first half second: try a few shifts
   of the incoming pattern and keep the one the existing sound units answer best; later, a pooling population
   over ±2–3 bands learned when the same word arrives in two voices close together.**
   *Why:* a different vocal-tract length moves the whole pattern by 2–3 bands between adults and 8–10 for a small
   child, more than an 8-band window tolerates, and listeners make this adjustment within about 0.6 s.
   *Cheap test:* warp the band centres of test cochleagrams by 0.85–1.2 and count how often the winning unit
   survives, with and without the shift search; then men, women and children from the held-out sets.

5. **For the eye: add sound–sight synchrony to the priority map (per coarse patch, the running correlation over
   about half a second between its change and the sound envelope), and let Hebb teach what the synchronous
   place looks like.**
   *Why:* it is the one face-finding signal in the literature that needs no face detector, has been shown to
   work with a per-pixel correlation, matches what infants do from two months (a talking face intensifies
   looking), and uses the ear the learner already has.
   *Cheap test:* talking-head video with sound (GRID, CC BY 4.0, or the page's own recordings): share of gaze
   samples inside a hand-marked face box with the true sound against the same video with the sound shifted by
   several seconds.
