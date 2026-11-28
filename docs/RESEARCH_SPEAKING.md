# From babble to words: how infants come to speak, and a vocal tract a simulated learner could borrow

Literature and engineering research, 2026-11-28. The question behind it: a simulated infant-like learner babbles through a toy source-filter mouth (a pulse train at a child's pitch through three formant resonators, one static (F1, F2) point held for 200 ms). It learns by local rules a map from each gesture to the sound it hears, and its ear learns syllable-sized sound units from speech. A person who talked to it heard "just babbles", could not identify the vowels, and asked for "horse" and "mom" in vain. How do infants get from babble to words, and what is the smallest body that could make syllables?

## How to read this report

- Every reference in the list at the end was opened during this session on PubMed, PubMed Central (PMC), Crossref, OpenAlex, arXiv, a publisher or university repository page, or (for software) the project's own repository. Each is marked:
  - **full text**: the article body was retrieved and the passages used here were read in it. Bodies were searched for the relevant passages; they were not read from first line to last. Three PMC pages (Vorperian & Kent 2007; Tourville & Guenther 2011; Warlaumont et al. 2013) were read through a page-summarising tool that covered only the first 100 000 characters.
  - **abstract**: only the abstract was read (PubMed, Crossref or OpenAlex).
  - **listing only**: a bibliographic record without an abstract. Named for orientation, never the source of a claim. Where its content is described, the description comes from an opened paper that is named.
- Numbers are quoted with the paper they come from. "Not found" means the number was not in what could be read. Numbers marked "my calculation" are mine and are not from a paper.
- Grades: **(a)** well established, **(b)** supported by a few studies, **(c)** a proposal.
- Before a number is built into code, recheck it against the PDF, above all the Klatt (1980) table in section 8, which was read from an OCR text layer.
- A section "Looked for and not usable" at the end lists what could not be verified.

## Short answer

1. Infants do not go from vowels to words. They go through a jaw. Around 7 months (range 3 to 10 months in hearing infants, Eilers & Oller 1994) they start to open and close the mouth rhythmically while phonating, at about 3 cycles per second (Dolata 2008). That alone gives consonant-vowel syllables ("bababa"). Grade (a) for the milestone, (b) for the pure-jaw account of it.
2. This milestone needs hearing oneself. Deaf infants reached it at 11 to 49 months, with no overlap with hearing infants (Eilers & Oller 1994), and reach it 1 to 4 months after a cochlear implant is switched on (Schauwers 2004). Grade (a).
3. Vowel imitation exists by 12 to 20 weeks but it is weak and statistical (Kuhl & Meltzoff 1996). The more robust early phenomenon is the other way round: the mother matches the infant (Papoušek & Papoušek 1989), and her contingent response moves the infant's babble toward syllables within minutes (Goldstein, King & West 2003; Goldstein & Schwade 2008). Grade (a) for the contingency effect.
4. First words are built out of the few syllables the child already babbles consistently (McCune & Vihman 2001). "Mama" is such a word. "Horse" is not: it needs frication, which is late. An honest one-year-old learner would answer "say mom" and fail "say horse".
5. The present mouth cannot make a syllable at all, and its vowels are hard to identify for known reasons: static formants are identified worse than moving ones (Hillenbrand & Nearey 1999) and a high pitch samples the formants sparsely (Ryalls & Lieberman 1982).
6. The smallest faithful body that makes "ba", "da", "ma" is a tube model with a jaw or a few constrictions and a velum. Two open ones exist with a published description: the Pink Trombone tract (MIT licence, 44 tube sections, adult length) and the gnuspeech Tube Resonance Model (GPL-3, 10 sections, 16 controls, ships a "baby" voice with a 7.5 cm tract). The Maeda model has the ideal parameters (jaw first) but no open licence was found for its code.
7. No published model that learns by local rules alone produces intelligible words. Local-rule models reach vowels (Westermann & Miranda 2004; Warlaumont, Westermann & Oller 2011) and canonical babbling (Warlaumont & Finnegan 2016, with a reward). Words were reached only with a designed reward plus a caregiver who teaches (Howard & Messum 2014) or with a trained speech recogniser as the teacher (Xu et al. 2024).

---

# Part A. How infants get from babble to words

## 1. Stages of vocal development and the body behind them

### 1.1 The stages and their timing. Grade (a) for the order, (b) for sharp stage boundaries

The scheme used most often comes from Oller (1980) and Stark (1980) (both listing only). Nathani, Ertmer & Stark (2006) give it with expected ages and tested it on 30 infants aged 0 to 20 months:

| Level | Expected age | What is produced |
|---|---|---|
| 1 Reflexive | 0-2 months | cry, vegetative sounds, quasi-resonant nuclei (brief, muffled, no energy above about 2000 Hz) |
| 2 Control of phonation | 1-4 months | fully resonant nuclei (vowel-like, not transcribable as a vowel), closant-vocant combinations, chuckles |
| 3 Expansion | 3-8 months | isolated vowels (transcribable as adult vowels), marginal babbling, and other new sound types listed in the paper's appendix |
| 4 Basic canonical syllables | 5-10 months | single CV syllables, canonical babbling (repeated CV, same or different) |
| 5 Advanced forms | 9-18 months | more complex forms (listed in the paper's appendix; not read here) |

In their data infants of 0-2, 3-5 and 6-8 months produced mainly levels 1 to 3; level 4 appeared from 9 months; level 5 in significant quantity only at 16-20 months.

Timing of the canonical stage:

- Hearing infants began canonical babbling before 11 months (range 3 to 10 months, mode 7 months), n = 94 (Eilers & Oller 1994). "Nearly all infants with normal hearing begin the canonical stage by 10 months" (Oller 1999, a screening of over 3400 infants). A review gives 5 to 10 months across English, Dutch, Swedish, Spanish and German (Lang 2019).
- The usual criterion is a canonical babbling ratio: canonical syllables divided by all syllables at or above 0.15, or canonical syllables divided by all utterances at or above 0.20 (Lang 2019; Schauwers 2004 used 0.2).
- Late onset predicts smaller vocabularies at 18, 24 and 30 months (Oller 1999). Babble onset, not pointing, predicted first words in 46 infants followed from 9 to 18 months (McGillion 2017).
- Onset is robust: neither prematurity (at corrected age) nor low socioeconomic status delayed it (Eilers 1993; Oller 1994).

Reduplicated then variegated babbling is not two stages. Both kinds co-occur from the start: 10 infants followed from about 6 to 18 months (Smith, Brown-Sweeney & Stoel-Gammon 1989) and 8 infants at 7, 9 and 11 months (Mitchell & Kent 1990). What changes is slower and finer: each new syllable type first appears at the edge of an utterance (8.6 ± 4 % above chance) and acquires its transitions to other syllables one pair at a time over about 20 weeks (Lipkind 2013).

First words: the abstract of the norming study (Fenson 1994, 1803 children, 8 to 30 months) stresses the wide variability and gives no single age. "Around 1 year" is the figure repeated in the modelling literature (Moulin-Frier 2014). Comprehension is earlier: infants of 6 to 9 months look at the named picture for common nouns (Bergelson & Swingley 2012). Babbling and words overlap for months and share their sounds within each child (Vihman 1985; Locke 1989).

Before any of this, infants vocalise a great deal for no reason: protophones outnumber cries even in preterm infants, and occur at high rates when the infant is alone (Oller 2019).

### 1.2 The body: vocal tract and voice. Grade (a)

- Length. The vocal tract grows "from approximately 7 to 8 cm in infants to 15 to 18 cm in adult females and males" (Vorperian 2009, 605 imaging studies, birth to 19 years). "Vocal tract length in neonates is about 6 to 8 cm"; adult women about 15 cm, men about 18 cm (Vorperian & Kent 2007). Growth is fastest between birth and 18 months, and in that period the oral part contributes as much as the pharynx (Vorperian 2005, 63 children and 12 adults).
- Shape. In the newborn the epiglottis touches the soft palate and the infant breathes through the nose; the epiglottis descends between 4 and 6 months (Sasaki 1977, cineradiography). This is the "larynx descent" usually cited for the infant's high larynx; the classic statement that the newborn tract cannot make the full vowel set is Lieberman, Crelin & Klatt (1972) (listing only).
- That anatomy does not forbid vowels: an articulatory model with a newborn-sized tract and adult-like control reaches all 10 French oral vowels perceptually, though the newborn shape favours low and front vowels (Ménard, Schwartz & Boë 2004). Grade (b), a model result.
- Pitch. Mean f0 was 445 Hz at 3 months, 450 Hz at 6 months, 415 Hz at 9 months (Kent & Murray 1982). The infant range is 300 to 600 Hz, stable until about 9 months, falling to about 250 Hz by 3 to 5 years (Vorperian & Kent 2007).
- Duration. Most infant vocalic utterances at 3, 6 and 9 months last under 400 ms (Kent & Murray 1982).
- Formants. The ranges of F1 and F2 widen from 3 to 6 to 9 months while the centre of the F1-F2 cloud hardly moves (Kent & Murray 1982). Mean F1 and F2 change little from 4 to 25 months while their bandwidths shrink (Robb, Chen & Gilbert 1997). The vowel triangle emerges within 16 to 64 weeks in one infant (Buhr 1980); vowels become categorically separated by 24 months in two Japanese infants (Ishizuka 2007). Hz values for infant vowel formants were not found in what could be read; the review reports only birth-cry formants (F1 about 1455 Hz, F2 about 2995 Hz, averaged over three studies; Vorperian & Kent 2007).

### 1.3 Motor control: the jaw comes first. Grade (a) for jaw before lips, (b) for the rest

- At 1 and 2 years the jaw's movement pattern in speech is already adult-like, while upper and lower lip are variable and mature later (Green, Moore & Reilly 2002; Green 2000).
- Reduplicated babbling runs at about 3 cycles per second; adults repeating syllables are faster (Dolata, Davis & MacNeilage 2008, 4 infants and 4 adults). Adult speech opens the mouth and modulates the envelope at 2 to 7 Hz (Chandrasekaran 2009).
- Canonical babbling starts together with a peak of other rhythmic movements. Rattle shaking rose sharply at babble onset in infants of 4 to 9 months (Iverson 2007) and of 5 to 9 months (Ejiri 1998, 28 infants). At onset infants shake a silent rattle as much as an audible one; afterwards they prefer the audible one (Ejiri 1998), which fits section 3.
- The babbling jaw is not the chewing jaw. Muscle coordination in babbling and early words of 15-month-olds differs from chewing and sucking (Moore & Ruark 1996); at 9 months all three are weakly coupled but already organised differently (Steeve 2008).
- A primate precursor exists: macaque lip-smacking runs at about 5 Hz with speech-like coordination of lips, tongue and hyoid, unlike chewing (Ghazanfar 2012), and it gets faster and less variable with age as human babbling does (Morrill 2012). Grade (b).

### 1.4 The frame/content account

The claim (MacNeilage 1998; Davis & MacNeilage 1995): the syllable is one cycle of mandibular oscillation. The closed phase is the consonant, the open phase the vowel. In babbling the jaw does nearly all the work ("frame dominance") and the tongue stays roughly where it was, so the content comes "for free". Grade (c) as a full account; the jaw's leading role is (a).

Evidence for:

- Three consonant-vowel co-occurrences predicted by a passive tongue: labial with central vowels, coronal with front vowels, dorsal with back vowels. All 30 predictions held in 6659 utterances of 6 infants (Davis & MacNeilage 1995); the same patterns appear in first words, in 10 languages and in reconstructed proto-words (MacNeilage & Davis 2000; MacNeilage 2000).
- Within an utterance vowels vary more in height than in front-back position, and consonants vary more in manner than in place, as jaw-only variation predicts (Davis & MacNeilage 1995).
- These preferences ignore how often the combinations occur in the speech the infant hears (Whalen 2012: correlations with adult spoken corpora were positive for French, absent for Mandarin, negative for English), so they are biomechanical, not copied.
- The jaw matures before the lips (section 1.3).

Evidence against, or limiting it:

- The preferences do not fade from 6 to 9 to 12 months as control improves, which the account implies they should (Giulivi 2011, English, French and Mandarin).
- Simulations with an articulatory synthesiser: a jaw-only model with random tongue position fits babbling data worse than a model in which lips, tongue tip and tongue body are separate constricting organs with synergies (Nam 2013; Giulivi 2011).
- The step from chewing to babbling is not supported by muscle recordings (Moore & Ruark 1996; Steeve 2008).
- Deaf infants exposed to sign produce manual babbling with syllabic organisation; the authors conclude babbling is amodal, not a product of the jaw (Petitto & Marentette 1991). The manual rhythm they claim (1 per second) differs from the vocal one (about 3 per second; Dolata 2008).
- Variegation is present from the start (section 1.1), so "frames first, content later" is not a clean sequence.

What survives for a builder: a rhythmic open-close gesture superimposed on phonation is real, early, and sufficient for canonical syllables. Whether the closing organ is "the jaw" or the lips/tongue tip/tongue body carried by it is the disputed part, and the dispute matters little at this level.

## 2. Imitation

### 2.1 Vowels in the first months. Grade (b)

- Infants of 18 to 20 weeks match a heard vowel to the face that makes it, and "some infants imitated the sounds" (Kuhl & Meltzoff 1982).
- The controlled study: 72 infants aged 12, 16 and 20 weeks watched and heard a filmed adult say /a/, /i/ or /u/ on three days. 45 infants produced 224 vowel-like utterances. Their vowels moved toward the vowel they had heard, and the three categories became more separated in formant space from 12 to 20 weeks (Kuhl & Meltzoff 1996). Imitation here is a shift in a distribution, not a copy on demand.
- Pitch matching was reported earlier (Kessen, Levine & Wendrich 1979, listing only; criticised in Kuhl & Meltzoff 1996 because infants were trained over months).
- In free play at 2, 3 and 5 months, 41 to 57 % of infant non-cry sounds were part of a vocal match, and the match "primarily depended on mothers' propensities" to copy the infant (Papoušek & Papoušek 1989). Maternal vocal imitation reinforces vocalising in infants of 3 to 8 months (Pelaez 2011, 10 of 11 infants).
- A cautious review: infants show no mimicry of eight modelled behaviours at 6 months, and different behaviours are first copied at different ages across the second year (Jones 2007, 162 infants; Jones 2009). Which of the eight were vocal is not in the abstract.

### 2.2 The auditory-motor map and the "articulatory filter". Grade (b)

- The proposal (Vihman 1993, listing only; described in DePaolis 2013): the sounds an infant produces often become salient to that infant in adult speech, because producing them has tied a motor pattern to their sound.
- Evidence: infants with one well-practised consonant treated passages with their own and with other consonants alike; infants with two practised consonants listened longer to the consonant they did not yet produce (DePaolis, Vihman & Keren-Portnoy 2011, 18 infants). English infants' listening times followed their own production of the test consonants; Welsh infants, who produce both consonants equally, showed no effect (DePaolis, Vihman & Nakai 2013). Replicated in 26 Italian infants, with age at first stable consonant related to vocabulary at 12 months (Majorano, Vihman & DePaolis 2014). Mothers' speech did not explain the preferences.
- Production shapes perception directly at 6 months: a teether that blocks the tongue tip impairs discrimination of a non-native contrast made with the tongue tip (Bruderer 2015).
- Length of practice with a consonant predicts later nonword repetition with that consonant at 26 months (Keren-Portnoy 2010).

### 2.3 Syllables and words around the first birthday. Grade (b)

- Contingent adult speech at 9.5 months makes infants restructure their babbling toward the phonological form they just heard (vowel-like or consonant-vowel), but not its phonetic content (Goldstein & Schwade 2008). This is the earliest form of "repeating the kind of thing you said".
- In natural play at 13, 17 and 21 months infants spontaneously repeat words; repeating novel words (not familiar ones) at 13 months predicts vocabulary growth (Masur & Eichorst 2002, 20 infants). The classic study of when and why children imitate words is Bloom, Hood & Lightbown (1974) (listing only).
- Nonword repetition can be measured from 20 months and tracks vocabulary (Hoff, Core & Bridges 2008).
- First words use the child's own practised consonants. Number of consonants produced consistently between 9 and 16 months predicted referential word use at 16 months; the earliest talkers had prior consistent [p/b] (McCune & Vihman 2001, 20 children). Early word forms are fitted to a few templates the child can say (Vihman & Croft 2007).
- An exact age at which an infant will repeat a new adult word on request was not found.

### 2.4 The pathway. Grade (a) in adults, (b) in infants

- Adults: a dorsal stream maps sound onto frontal articulatory networks, left dominant; a ventral stream serves comprehension (Hickok & Poeppel 2007; Rauschecker & Scott 2009). Its hub is area Spt at the left parietal-temporal boundary, active both in hearing and in covert production (Hickok 2003). Lesions of 14 patients with conduction aphasia (fluent speech, failed repetition) overlap exactly on Spt as defined in 105 fMRI subjects (Buchsbaum 2011). Listening to syllables activates ventral premotor cortex (Wilson 2004). In the current account the stream serves production: it carries the auditory target and the predicted sound of one's own speech (Hickok, Houde & Rong 2011).
- Infants: at 2 days speech activates the temporal cortex, but connections within a hemisphere are immature (Perani 2011). A dorsal tract from temporal to premotor cortex is present at birth; the dorsal tract to the inferior frontal gyrus matures later (Brauer 2013, newborns, 7-year-olds, adults). Between 6 and 22 weeks the dorsal pathway is less mature than the ventral one but catches up in the first months (Dubois 2016, 21 infants).
- Function: inferior frontal responses to speech emerge between birth, 6 and 12 months (Imada 2006). At 7 months speech activates auditory and motor areas (Broca's area, cerebellum) alike for native and non-native syllables; at 11 to 12 months native sounds drive auditory areas more and non-native sounds drive motor areas more (Kuhl 2014).

### 2.5 Songbirds: how a heard template guides a motor system. Grade (a)

- Like infants, birds must hear adults in a sensitive period and must hear themselves while practising (Brainard & Doupe 2002; Doupe & Kuhl 1999; the founding experiments are Konishi 1965 and Marler 1970, both listing only).
- Babbling has its own circuit. Subsong needs LMAN, the output of a basal ganglia loop, and does not need HVC, the adult premotor nucleus (Aronov, Andalman & Fee 2008). Silencing LMAN removes the variability of juvenile song at once (Ölveczky, Andalman & Fee 2005). The proposal built on this: LMAN injects variation, the basal ganglia bias it toward better-than-expected outcomes, and the bias is then consolidated in the motor pathway (Fee & Goldberg 2011, grade (c) as a whole).
- The evaluation signal exists: dopamine neurons pause after a distorted syllable and burst when an expected distortion is absent (Gadagkar 2016). It evaluates the match to an internal goal, not an external reward.
- The template is stored partly in the motor system. Disrupting HVC only while the tutor sings prevents copying (Roberts 2012). Tutor song drives premotor neurons in the juvenile; inhibition later silences that drive for exactly the syllables already learned (Vallentin 2016).
- Sensory-motor mirroring: neurons in the swamp sparrow respond to a note sequence when heard and fire the same way when it is sung (Prather 2008). In zebra finch LMAN, responses to playback mirror the motor activity with an offset of about 40 ms, the loop delay (Giret 2014).
- A local rule suffices in theory: Hebbian learning between a sensory and a motor area during random motor exploration, weighted by an eligibility trace and stabilised by heterosynaptic competition, yields mirror neurons and an inverse model (sound to the motor command that caused it). Random exploration gives a useful "causal" inverse; stereotyped exploration gives a less useful one (Hanuschkin, Ganguli & Hahnloser 2013; linear model). Grade (c), with (b) support from Giret 2014.
- The course of imitation: exposure to a model song makes the bird produce one repeated prototype sound, from which different syllables then differentiate (Tchernichovski 2001). In HVC, rhythmic bursts locked to one protosyllable (5 to 10 Hz) come first, and the sequences for later syllables grow and split from it (Okubo 2015).

## 3. Drift toward the ambient language, and hearing oneself

### 3.1 Babbling drift. Grade (b): present in melody and vowels, weak or absent in consonants, and disputed

For:

- Newborn cries follow the melody of the mother's language: rising in 30 French, falling in 30 German newborns (Mampe 2009).
- Adults can tell their own community's infants at 6, 8 and 10 months only from long samples with coherent intonation; the segments of canonical babbling do not suffice (Boysson-Bardies, Sagart & Durand 1984).
- 1047 vowels from twenty 10-month-olds (French, English, Cantonese, Arabic): F1-F2 distributions differ by language in the direction of the adult languages (Boysson-Bardies 1989).
- Reduplicated babbling of 5 French and 5 English infants (5 to 13 months): 75 % of the rising-or-falling English utterances fall, the French split evenly (Whalen, Levitt & Wang 1991); French infants show more final-syllable lengthening (Levitt & Wang 1991).
- From 10 to 18 months mean F1 falls in French-learning and mean F2 in English-learning infants (Rvachew 2006). Korean and English infants share consonant patterns and differ in vowels, each matching the mothers' infant-directed speech (Lee, Davis & MacNeilage 2010).
- Consonant place and manner distributions already differ among French, English, Japanese and Swedish infants in babbling (Boysson-Bardies & Vihman 1991, 5 infants per language).

Against:

- Adults could not identify English versus Spanish background at 7 to 10 or at 11 to 14 months (Thevenin 1985).
- Phoneticians heard no ambient-language effect in pure babble of American and Swedish 12- and 18-month-olds; an effect appeared only when word-like vocalisations were included (Engstrand, Williams & Lacerda 2003).

### 3.2 Hearing oneself. Grade (a)

- Deaf infants do not reach canonical babbling in the first 10 months (Oller & Eilers 1988). Onset 11 to 49 months (mode 24) in 37 infants with severe to profound loss, against 3 to 10 months in 94 hearing infants, with no overlap; onset correlated 0.68 with the age at which hearing aids were fitted (Eilers & Oller 1994).
- What is missing is the coordination of phonation with articulation (Koopmans-van Beinum, Clement & van den Dikkenberg-Pot 2001). Consonant repertoires of hearing-impaired infants are smaller and shrink over time (Stoel-Gammon & Otomo 1986).
- Restoring hearing restores it: all 10 infants implanted between 6 and 18 months began babbling 1 to 4 months after activation (Schauwers 2004); 2 to 6 months in another cohort (Moeller 2007). Before implantation infants vocalise less; soon after, as much as hearing peers (Fagan 2014).
- A child with a tracheostomy from 5 to 20 months babbled, once decannulated, like an infant of 6 months or younger. The mouth could move throughout; what was missing was the sound of it (case reported in Warlaumont & Finnegan 2016 from earlier work that was not opened here). Grade (b).

## 4. What a caregiver's contingent response does

Grade (a) for the effect on form; (b) for the mechanism.

- At 3 months: an adult who answers in turn (versus at random) raises the ratio of syllabic to vocalic sounds; two groups of 20 (Bloom, Russell & Wassenberg 1987). The effect needs the adult's speech: turn-taking with a smile, a touch and a "tsk" sound does not raise it (Bloom 1988).
- At 8 months: 30 infants, 10 minutes baseline, 10 minutes in which the mother smiled, moved closer and touched (no modelling of sounds), then extinction. Mothers responding immediately after each vocalisation had infants who produced more syllables and more canonical syllables; yoked controls, receiving the same amount of response at unrelated times, vocalised often but did not change in quality (Goldstein, King & West 2003).
- At 9.5 months: contingent speech makes the infant adopt the phonological pattern of that speech (resonant vowels after vowels, CV syllables after words) while producing its own sounds, not copies (Goldstein & Schwade 2008).
- In daily life: mothers respond to more than 70 % of prelinguistic vocalisations (Gros-Louis 2006). In 13 836 hours of day-long recordings adults respond more to speech-like child sounds, and a child's next sound is more likely to be speech-like if the last speech-like one was answered (Warlaumont, Richards, Gilkerson & Oller 2014). What mothers respond to are specific acoustic cues, among them degree of resonance and the timing of the consonant-vowel transition (Albert, Schwade & Goldstein 2018). Speech given in response is simpler than other speech (Elmlinger, Schwade & Goldstein 2019). Sensitive responses to directed vocalisations predict more consonant-vowel sounds later (Gros-Louis, West & King 2014).
- The same holds in infant marmosets (contingent parental calls speed vocal development; Takahashi 2015) and in cowbirds, where females shape male song with a visual display (West & King 1988, listing only; described in Goldstein 2003).

Two things follow. The adult's response does not have to be an imitation or a correct model to work (2003), and when it is speech the infant takes its form (2008).

## 5. How a heard word comes to drive a sequence of gestures

This is the least understood part. Grade (b) for the existence of syllable-sized motor chunks, (c) for every mechanism.

- Stored syllable programs. Adult speakers appear to retrieve ready-made gestural scores for frequent syllables from a "mental syllabary" (Levelt & Wheeldon 1994; Levelt, Roelofs & Meyer 1999): words with a frequent syllable are named faster, independently of word frequency (Levelt & Wheeldon 1994; Cholin, Levelt & Schiller 2006, where the effect held for the first syllable only).
- Where. Syllable-level adaptation is found in left ventral premotor cortex, phoneme-level in SMA, pallidum, posterior superior temporal gyrus and cerebellum (Peeva 2010). Three-syllable sequences recruit, with complexity, inferior frontal sulcus, pre-SMA, basal ganglia and cerebellum (Bohland & Guenther 2006). Learning new consonant clusters over two days reduces activity in premotor cortex, frontal operculum, posterior superior temporal cortex, basal ganglia and pre-SMA (Segawa 2015). Cooling Broca's region in patients alters the timing of speech; cooling ventral precentral gyrus alters articulation (Long 2016). In sensorimotor cortex the articulators are laid out somatotopically and a consonant-vowel syllable is a trajectory through that layout over tens of milliseconds (Bouchard 2013).
- A model of the adult state. DIVA gives each frequent "speech sound" (phoneme, syllable or word) one cell in a premotor "speech sound map"; the cell reads out a learned auditory target and a learned feedforward command, and errors heard in early attempts are folded into the command (Guenther 2006; Tourville & Guenther 2011). Its sequencing extension uses competitive queuing: all items of the plan are active in parallel with graded strength, the strongest is released and then suppressed; frames (syllable structure) and content (phonemes) are planned separately (Bohland, Bullock & Guenther 2010). Both describe what must be there; neither explains how a cell gets assigned to a heard word.
- The bird's answer for sequences. HVC neurons fire once per song in a chain; cooling HVC slows the whole song by up to 45 % (Long & Fee 2008). The chain grows during learning from one rhythmic protosyllable and splits (Okubo 2015). Spike-timing-dependent plasticity with heterosynaptic competition can organise a network into such chains without sequential teaching input (Fiete 2010, a model).
- The infant's side. The ability to hold and repeat a new word form (the phonological loop, Baddeley, Gathercole & Papagno 1998) is not a given store: it is predicted by earlier babbling practice (Keren-Portnoy 2010; Vihman 2022). New syllable transitions are acquired one pair at a time in birds and infants (Lipkind 2013).
- What is not known: how the auditory trace of a two-syllable word selects and orders two motor chunks in an infant. No infant experiment or neural recording addressing this was found.

---

# Part B. A vocal tract to borrow

## 6. Candidate synthesisers

The speed of sound used below is 350 m/s. "My calculation" marks arithmetic that is mine.

| Model | Controls | Makes | Cannot / weak | Cost | Licence | Published description | Infant size |
|---|---|---|---|---|---|---|---|
| **Kelly-Lochbaum tube** | cross-section area of each tube section, glottal source | vowels; stops and nasals if sections can close and a side branch is added | no anatomy: areas must come from somewhere | a few operations per section per sample | idea, no licence; first published 1962 | Smith's online book page (opened); Kelly & Lochbaum 1962 itself not found; refinements in Välimäki & Karjalainen 1994, Mullen 2006 | length is set by number of sections and sample rate |
| **Pink Trombone** (Thapen 2017) | tongue position (index, diameter), any number of extra constrictions (position, diameter), velum, pitch, voice tenseness, loudness | vowels, stops (transient added on release), nasals (28-section nose branch), fricatives (noise injected at constriction), aspiration | built for a finger on a screen: no jaw parameter; the lips are just the last tube sections | 44 sections, two tube steps per output sample | MIT (header of the page source) | cites Smith's book, Story 2005, Lu & Smith 2000, Mullen's thesis; code is one readable file | not provided. 44 sections at two steps per 44.1 kHz sample is 17.5 cm; a 7.5 cm tract would be about 19 sections (my calculation) |
| **gnuspeech Tube Resonance Model** (Hill, Manzara, Schock) | 16: glottal pitch, glottal volume, aspiration volume, frication volume, position, centre frequency and bandwidth, 8 region radii, velum | full English text-to-speech has been built on it | "simple vocal tract model"; fricatives and plosives of the CPU version are less balanced than the old DSP version (repository README) | 10 oral sections in 8 regions and 6 nasal sections; designed for real time on 1990s hardware | GPL-3 | Hill, Taube-Schock & Manzara 2017; based on the Distinctive Region Model (Mrayati, Carré & Guérin 1988, listing only) | yes: voice files with tract length 17.5 cm (male), 10 cm (small child), 7.5 cm (baby) |
| **Maeda** (1982, 1990) | 7 articulatory: jaw position, tongue dorsum position, tongue dorsum shape, tongue apex position, lip height, lip protrusion, larynx height; plus glottal area, f0, nasality in the VTCALCS-derived version (Howard & Messum 2014) | vowels, stops, nasals, fricatives | derived from images of one speaker's vocal tract (Moulin-Frier 2014) | area function then acoustic simulation; real time not checked | no open licence found | Maeda 1982, 1990 (both listing only); parameter list read in Howard & Messum 2014 | growth versions exist: VLAM (Ménard 2004; Rvachew 2006) and an MRI-scaled DIVA variant (Callan 2000); no code found |
| **DIVA synthesiser** (Guenther lab) | 13 inputs, 10 of them principal components of vocal tract contours, of which 7 matter (Moulin-Frier 2014) | as Maeda | as Maeda | Matlab/Simulink | none stated on the download page | Tourville & Guenther 2011 | via Callan 2000 only |
| **Praat articulatory synthesiser** (Boersma 1998) | muscle activities over time (lungs, laryngeal muscles, masseter, orbicularis oris, levator palatini and others); 20 were driven in Warlaumont 2013 | vowels and consonants from muscle physics, including the aerodynamics of closure | slow: "the main processing bottleneck" (Warlaumont & Finnegan 2016); the manual's example takes about 1 s on a 2019 computer | walls as coupled mass-spring systems | GPL-3 or later | Boersma 1998, chapters 2 and 3 (thesis not opened; cited by the manual page that was) | speakers Female, Male, Child differing only in relative size; no infant (Warlaumont & Finnegan 2016) |
| **VocalTractLab** (Birkholz) | 3-D articulatory model of the tract; parameter count not verified here | CV syllables with /b d g l r m n/ and 8 vowels: consonants recognised 82.4 %, vowels 95.4 %, 20 listeners (Birkholz 2013) | heavy; built on MRI of one adult speaker of German | C++ backend | GPL (since version 2.3); backend and a Python wrapper GPL-3 | Birkholz 2013; Birkholz, Kröger & Neuschaefer-Rube 2011 | adult and two child configurations were used in Xu et al. 2024; an infant model was not found |
| **Haskins ASY** (Mermelstein 1973; Rubin, Baer & Mermelstein 1981) | 6 articulators: jaw, tongue body, tongue tip, lips, velum, hyoid | intelligible VCV sequences | not checked | not checked | not checked | both papers (abstracts) | not found |
| **Story's area-function model** (2005, 2013) | 2 vowel mode coefficients, constriction location, area and range, length change, nasal coupling | words and phrases (Story 2013) | MRI-based, adult | simulation of acoustic wave propagation (Story 2013) | code not found | Story 2005; Story, Titze & Hoffman 1996 (area functions of one man for 12 vowels, 3 nasals, 3 plosives) | not found here |
| **Klatt formant synthesiser** (1980) | 39 control parameters, up to 20 varied; updated every 5 ms; 10 kHz | anything acoustically: cascade branch for vowels, parallel branch for frication and bursts, nasal pole and zero | no body: every consonant is a table of numbers | a handful of second-order resonators per sample | paper includes the Fortran; Python port `tdklatt` MIT; TypeScript `klatt-syn` MIT | Klatt 1980 (full text); Klatt & Klatt 1990 | scale the formants |
| **HLsyn** (Hanson & Stevens 2002) | "a relatively small number" of quasi-articulatory parameters mapped onto Klatt parameters, with source-filter constraints | obstruents and sonorants | commercial; licence not checked | as Klatt | not open | Hanson & Stevens 2002 (abstract) | not found |

Reading the table for this project:

- A formant synthesiser is the wrong kind of body. It has no closure, so nothing can emerge from a jaw; whatever consonants it makes are the designer's table.
- The two candidates that are small, open, described and able to close are the Pink Trombone tract and the gnuspeech tube. The gnuspeech tube is the only one found that ships an infant length. Its GPL-3 licence binds anything that copies its code; the Pink Trombone code is MIT. Both are simple enough to re-implement from their descriptions in NumPy, which is the cleaner route if licence matters. (This is a reading of the licence texts, not legal advice.)
- The Maeda parameters are the most faithful anatomy for a frame/content learner, because the first parameter is the jaw and a cycle on it closes the tract. Its growth variants are the only vocal tracts in this list fitted to infant anatomy. No openly licensed code was found.
- Cost in Python was not measured. A tube of 19 to 44 sections needs a per-sample loop; plain NumPy calls per sample will be near or over real time, so a compiled inner loop is likely needed (my estimate).

Why the present vowels are hard to identify (grade (a) for each effect, the application to this learner is my inference):

- Flat formants. Vowels resynthesised with formants frozen at their steady value are identified with substantially lower accuracy than the same vowels synthesised with their natural formant movement (Hillenbrand & Nearey 1999, 300 utterances of men, women and children). English vowels are poorly separated by one static formant sample and well separated once duration and spectral change are included (Hillenbrand 1995).
- High pitch. Synthetic vowels are identified less accurately at f0 250 Hz than at 100 or 135 Hz, because the harmonics sample the vocal tract's transfer function more sparsely; [i] and [u] survive best (Ryalls & Lieberman 1982). With natural voices the point vowels /i a u/ stay identifiable up to almost 1 kHz, while /e ø o/ fall to chance (Friedrichs 2017). At an infant's 400 to 450 Hz only the corners of the vowel space are safe.
- Scale. A listener judges formants against the size of the speaker implied by the pitch. A neutral 7.5 cm tube resonates near 1170, 3500 and 5830 Hz, a 17.5 cm tube near 500, 1500 and 2500 Hz (my calculation, quarter-wave resonances). Adult formant values under a child's pitch, or the reverse, give a voice with no consistent size.

## 7. Computational models of babbling and vocal learning

Flags: **BP** = trained by backpropagation or another gradient method; **RW** = a reward designed by the modeller; **TM** = a trained speech model as teacher.

| Model | Body | Learning | Reached | Did not reach |
|---|---|---|---|---|
| Guenther 1994, 1995; DIVA (Guenther 2006; Tourville & Guenther 2011) | Maeda-based | babbling tunes the map from sensory error to corrective movement; then each given sound gets a cell, an auditory target region and a feedforward command built from feedback corrections. Error-driven; the learning laws are in Guenther 1995 (abstract only read) | "phonemes, syllables, words" from audio samples; compensation for lip and jaw perturbation (Guenther, Ghosh & Tourville 2006) | the sound to learn and its cell are handed to it; no listener test found |
| Callan, Kent, Guenther & Vorperian 2000 | DIVA's Maeda tract resized from children's MRI | as DIVA | keeps 11 English vowel targets while the tract grows | vowels only |
| Westermann & Miranda 2004 | not verified | **Hebbian** links between a motor and an auditory layer formed in babbling; ambient vowels reshape the auditory side | vowel prototypes; motor units that respond to heard vowels | vowels only |
| Heintz, Beckman, Fosler-Lussier & Ménard 2009 | infant-like vowel data | as above, with adaptation in both layers | maps adult vowels onto the child's | vowels only |
| Warlaumont, Westermann & Oller 2011 | Praat tract, adult female | **Hebbian** auditory-motor weights, optionally self-organising maps | vowel imitation improves with self-production; the more adult input during babbling, the worse the imitation | vowels only |
| Yoshikawa 2003; Miura 2007; Ishihara 2009 | silicone tract with 5 motors, or simulation | self-organising auditory and articulatory layers; the caregiver imitates the robot | vowels, sharpened by the caregiver's bias toward her own categories | vowels only; Miura assumes the caregiver's categories are known |
| Rasilo, Räsänen & Laine 2013; Rasilo & Räsänen 2017 | a virtual infant producing static vowels | online associative learning from caregiver imitations of its babble, tolerant of ambiguous replies | 70 to 80 % vowel imitation accuracy after 1000 babble-response pairs with Finnish adults | vowels only |
| Warlaumont, Westermann, Buder & Oller 2013 | Praat, 20 muscles | 5×5 self-organising map updated only when reinforced. **RW**: voicing, or closeness to target vowels (within 3 mel) | phonation; more of the vowels of the rewarded language (English, Korean) | no syllables |
| Warlaumont 2013; Warlaumont & Finnegan 2016 | Praat, masseter and orbicularis oris only, adult female | 1000 spiking neurons, dopamine-modulated spike-timing plasticity (potentiation only). **RW**: reward when the sound is more auditorily salient than its recent sounds | rate of canonical syllables rises, more than in yoked controls | no particular syllable, no imitation |
| Moulin-Frier, Nguyen & Oudeyer 2014; Acevedo-Valle 2018 | DIVA synthesiser, 7 articulators plus 2 | Gaussian mixture model (28 components) fitted by online EM; goals chosen by learning progress. Not neural | stages emerge in order: phonation, unarticulated sounds, articulated proto-syllables, then imitation of ambient sounds | adult sounds assumed directly imitable; output judged as F1, F2, intensity, not by listeners |
| Howard & Messum 2011, 2014 (Elija) | Maeda, 10 parameters | motor patterns found by optimisation. **RW**: salience, diversity, low effort, low sensitivity. Then a real caregiver reformulates its sounds and it stores gesture-reply pairs; replies are recognised by dynamic time warping | caregivers of English, French and German taught it some words, by serial imitation of the component sounds | its motor patterns do not change through interaction; words are concatenations |
| Kröger 2009, 2011, 2014, 2022 | gesture scores (2022); synthesiser not verified | self-organising maps plus associative learning (2014) | syllables whose ordering on a phonetic map yields features such as high-low, front-back, place and manner (2014); motor programs for new syllables adapted from similar ones (2022) | training items and rates not read |
| Philippsen 2016, 2021 | 3-D vocal tract model | goal babbling in a low-dimensional goal space derived from ambient speech; inverse model | five vowels (2016); vowels and syllables (2021) | no listener test in the abstracts |
| Oudeyer 2005 | abstract sensory-motor maps | coupled perception-production maps in a population of agents | a shared discrete "speech code" self-organises | no real sounds |
| Kanda 2009 | Maeda | recurrent network with parametric bias. **BP** | vowel sequences segmented and imitated | vowels |
| Prom-on, Birkholz & Xu 2013 | VocalTractLab | stochastic gradient descent. **BP** | matches natural utterances | not a developmental account |
| Zurbuchen 2016 (preprint) | VocalTractLab, speakers of several anatomies | echo state network and reinforcement learning. **RW** | vowels | vowels |
| Georges 2022 | pre-trained neural synthesiser | deep forward and inverse models. **BP**, **TM** | imitation of speech | body is itself a trained model |
| Shitov 2023 | articulatory synthesiser | model-based deep reinforcement learning with learned acoustic word embeddings. **BP** | vowel-to-vowel imitation | vowels |
| Xu et al. 2024 | 3-D tract, adult and two child configurations | exploration guided by a deep speech recogniser. **TM** | intelligible CVC English words, judged by listeners; better than acoustic imitation | the teacher is a trained recogniser |
| Nam 2013; Giulivi 2011 | Haskins-type articulatory synthesis | no learning | test of frame/content (section 1.4) | |

A review of this field with the same three-part breakdown (sensory system, motor device, learning) is Pagliarini, Leblois & Hinaut (2021).

What the table says:

- With local rules alone the literature stops at vowels and at "more syllables". Nobody has shown a Hebbian learner going from a heard word to an intelligible spoken word.
- Every model that reaches words uses something this project forbids: a designed reward, a recogniser, or a human who teaches sound by sound.
- The speaker normalisation problem (an infant cannot produce the adult's formants) is solved in the vowel models either by assuming it away or by letting the caregiver imitate the infant, which makes the pairing "my gesture, your version of it" available to plain association (Miura 2007; Rasilo 2013; Howard & Messum 2014; argued in Messum & Howard 2015). This matches the infant data in section 2.1.
- One warning result: more passive adult input during babbling made Hebbian imitation worse (Warlaumont, Westermann & Oller 2011).

## 8. The cheapest way to get "ba", "da", "ma" from a Klatt-style synthesiser

Four things have to be added to a pulse train through three static resonators. The cues are grade (a); they are among the oldest results in speech science.

**1. Closure: the amplitude envelope.** During the closed phase voicing amplitude goes to zero (or nearly, for a voiced stop). Envelope alone carries a great deal: speech reduced to the envelopes of a few noise bands is recognised well, with high performance from only three bands (Shannon 1995). The jaw cycle supplies the envelope at 3 Hz.

**2. Formant transitions toward a locus.** Each place of closure has a second-formant frequency the transition points to, whatever the vowel (Delattre, Liberman & Cooper 1955):

- F2 locus for /d/ 1800 Hz, for /b/ 720 Hz. For /g/ a locus exists only when the vowel's F2 is above about 1200 Hz.
- The transition must not start at the locus: its first part must be silent, and stops sound best when the silent part is as long as the transition.
- The F1 locus is the same for /b d g/ (the value is not in the abstract; it is low).

Klatt's (1980, Table III) values for an adult male before front vowels, "virtual loci" that the formants start from at release:

| | F1 | F2 | F3 | burst spectrum (parallel branch amplitudes, dB) |
|---|---|---|---|---|
| [b] | 200 | 1100 | 2150 | flat bypass path only (AB 63) |
| [d] | 200 | 1600 | 2600 | high formants (A3 47, A4 60, A5 62, A6 60) |
| [g] | 200 | 1990 | 2850 | mid (A3 53, A4 43, A5 45, A6 45; before non-front vowels A2 about 60) |

The same numbers for [p t k] with F1 300 to 400 Hz and wider B1. Transitions alone, without any burst, are classified consistently by place; bursts alone are not; bursts improve it (Stevens & Blumstein 1978). The spectrum at release is diffuse and falling for labials, diffuse and rising for alveolars, compact in mid frequency for velars, and these three templates classify about 85 % of natural stops (Blumstein & Stevens 1979). In natural speech no single formant cue is invariant across vowels (Kewley-Port 1982); what is constant is a line relating F2 at onset to F2 of the vowel, with a slope and intercept per place (Sussman 1991, 20 speakers; numbers not in the abstract), which one child approached gradually from 7 to 40 months (Sussman 1999). A short vowel does not reach its target and stays displaced toward the consonant's locus (Lindblom 1963), which is what a 3 Hz jaw cycle will produce.

**3. A burst.** A few milliseconds of noise at release through the parallel branch with the spectrum above. Klatt's example for [pa] is a 5 ms burst.

**4. A nasal branch for "ma".** One extra pole and zero. Klatt's murmur values: nasal pole 270 Hz, nasal zero 450 Hz, F1 480 Hz, F2 1270 ([m]) or 1340 ([n]), F3 2130 or 2470, with wide bandwidths for F2 and F3 (200 to 300 Hz). (The column header of these two rows was lost in the OCR text; the order is inferred. Recheck.) Outside nasals pole and zero both sit at 270 Hz and cancel. For a nasalised vowel at release raise F1 by about 100 Hz and put the zero halfway between that F1 and 270 Hz. The murmur tells the listener "nasal"; which nasal is carried mainly by the same vowel transitions as for stops (Malécot 1956), and by the antiformant position (Fujimura 1962).

Not found: a verified number for transition duration (Liberman 1956 is listing only). Let the jaw's own opening time set it.

All these Hz values are for a 17.5 cm tract. For a child-sized voice they scale up roughly with the inverse of tract length (my statement, not from a paper).

The caveat that matters for this project: steps 2 to 4 written as a table from "closure place" to locus and burst are the designer's phonetics. They are defensible as body only if they are tied to a physical variable (how closed the mouth is, where, whether the velum is open) and never to a phoneme label. In a tube model none of them needs writing: closing the lips of the tube lowers the resonances toward the labial pattern, releasing pressure makes the burst, opening the velum branch makes the murmur. That is the argument for borrowing a tube and not extending the formant synthesiser.

---

# A path for a simulated learner

Each step names the biology, what to build as body and as brain, what should emerge, the shortcut to refuse, and the infant observation that would show it working. Body may be borrowed. Brain learns by local rules.

**Step 0. A voice whose vowels can be heard.**
- Biology: infant vowels are short (under 400 ms), high pitched (around 400 Hz), and only the corners of the vowel space are reliably identifiable at that pitch (section 6).
- Body: formants scaled to one consistent tract length; some formant movement into and out of each vowel; breathiness and pitch drift on the source.
- Brain: nothing new.
- Should emerge: nothing; this is a repair.
- Wrong shortcut: lowering the pitch to an adult's to make it sound clear.
- Observation: adults label its /i a u/ above chance; vowel space area in F1-F2 (Vorperian & Kent 2007).

**Step 1. A tract that can close, and a jaw.**
- Biology: the open-close cycle is the syllable (grade (a) for its role); it runs at about 3 Hz at onset (Dolata 2008); the jaw is under control before the lips (Green 2002).
- Body: a tube model with a jaw or lip opening that can reach zero, a tongue position, a velum, and pressure behind a closure. Borrow the Pink Trombone or gnuspeech design at 7 to 8 cm, or Maeda-style parameters if code can be had.
- Brain: one more motor dimension to babble with, treated like the others. A rhythmic drive may be given as a built-in oscillator (other primates have such a rhythm in lip-smacking, Ghazanfar 2012), but coupling it to phonation must be learned (step 2).
- Should emerge: marginal babbling first (closures ill-timed with voicing), and co-occurrences from a passive tongue: closures with the lips sound labial with central vowels (Davis & MacNeilage 1995).
- Wrong shortcut: a list of syllables; a "ba" gesture; a table from phoneme to formant locus.
- Observation: proportion of utterances with a closure; syllable rate; the three co-occurrence ratios.

**Step 2. Hearing itself makes babble syllabic.**
- Biology: canonical babbling needs self-hearing (Eilers & Oller 1994; Koopmans-van Beinum 2001); at onset infants begin to prefer movements that make sound (Ejiri 1998).
- Body: the ear already responds more to abrupt onsets than to steady sound; a syllable is a string of onsets.
- Brain: gestures followed by strong activity in its own ear are strengthened (a local three-factor rule, as in Warlaumont & Finnegan 2016, with the factor coming from its own auditory response and not from a classifier).
- Should emerge: reduplicated "bababa"; a rising canonical babbling ratio; phonation and jaw falling into phase.
- Wrong shortcut: a reward for "this was a canonical syllable".
- Observation: canonical babbling ratio crossing 0.15; the deaf control: with the ear cut off the ratio must not rise (Eilers & Oller 1994), and must rise soon after it is restored (Schauwers 2004).

**Step 3. A map from sound back to gesture, for syllables.**
- Biology: mirrored sensory-motor responses with the loop delay (Giret 2014; Prather 2008); the infant's own practised sounds become salient in speech (DePaolis 2011, 2013).
- Body: none.
- Brain: the existing gesture-to-sound map extended from a static point to a short trajectory, and learned in the reverse direction as well by Hebbian association between what the ear reports and the motor activity one loop delay earlier, with competition among inputs (Hanuschkin 2013).
- Should emerge: playing back one of its own syllables activates the gesture that made it; ear units for syllables it can make respond more strongly than for ones it cannot.
- Wrong shortcut: computing the inverse by search or regression outside the network.
- Observation: playback test on its own recordings; listening preference for own-repertoire consonants (the DePaolis design).

**Step 4. Crossing from the adult's voice to its own.**
- Biology: early matching is done mostly by the mother (Papoušek & Papoušek 1989); her imitation reinforces (Pelaez 2011); vowel imitation by the infant is a distribution shift at 12 to 20 weeks (Kuhl & Meltzoff 1996).
- Body: none. An ear whose units respond to formant pattern relative to pitch would help, and is anatomy of the ear, not a trained model.
- Brain: when a person answers its sound with their version of it, the gesture just made and the sound just heard are active together; ordinary association ties them (Messum & Howard 2015).
- Should emerge: a heard adult vowel or syllable evokes the gesture for the nearest sound in its own repertoire.
- Wrong shortcut: a hand-written adult-to-child formant conversion; a speech recogniser; dynamic time warping against stored targets.
- Observation: the Kuhl & Meltzoff measure: after hearing /a/, /i/ or /u/, do its vowels shift toward that category in formant space, and do listeners agree.

**Step 5. The person's reply shapes the form.**
- Biology: contingent replies raise the share of syllabic sounds within minutes; the timing matters, not the amount (Goldstein 2003); speech replies transfer their form (Goldstein & Schwade 2008); people reply more to speech-like sounds (Warlaumont 2014; Albert 2018).
- Body: none.
- Brain: whatever already makes a reply rewarding in the turn-taking mechanism, applied to the gesture that preceded the reply.
- Should emerge: more syllables in sessions where the person answers promptly than in sessions with the same replies at unrelated times.
- Wrong shortcut: rewarding closeness to the word the person said.
- Observation: the contingent versus yoked design; canonical ratio before, during and after.

**Step 6. Drift.**
- Biology: vowels and melody of babble move toward the ambient language by 10 months (Boysson-Bardies 1989; Whalen 1991); consonants hardly (section 3.1).
- Body: none.
- Brain: nothing new. Once step 4 exists, sounds heard often pre-activate their gestures, and those gestures get produced and practised more. The warning from Warlaumont, Westermann & Oller (2011) applies: adult input must not overwrite the self-produced pairs.
- Should emerge: its vowel distribution moves toward that of the speech it hears.
- Wrong shortcut: fitting its vowel space to the ambient one.
- Observation: F1-F2 distributions after exposure to two different vowel inventories (the Boysson-Bardies comparison), judged against a non-exposed control.

**Step 7. A heard word evokes a rough sequence.**
- Biology: chains grow from one repeated syllable and split (Okubo 2015); new transitions are added one pair at a time, first at utterance edges (Lipkind 2013); words are built from practised syllables (McCune & Vihman 2001); holding a word form depends on having practised its parts (Keren-Portnoy 2010).
- Body: none.
- Brain: gestures produced in succession become linked in order (an asymmetric, timing-dependent rule, as in Fiete 2010); the ear's trace of a word keeps its syllable units active together for a moment, and each evokes its gesture through step 4; mutual inhibition releases them one at a time (the competitive queuing idea of Bohland 2010, as a description of what must emerge).
- Should emerge: "say mama" answered by two labial-nasal syllables; a word outside its repertoire answered by the right number of syllables with wrong content, or by the nearest template. "Horse" should come out as a vowel, perhaps with a breathy start. That is the correct result at this stage.
- Wrong shortcut: a text-to-speech model; a table from word to gesture sequence written by the designer; a store of adult recordings replayed; a reward for matching a target word.
- Observation: for repeated words, match in syllable count and in consonant place, scored leniently; nonword repetition with syllables inside versus outside its repertoire (Keren-Portnoy 2010; Hoff 2008); new syllable types appearing at utterance edges.

Two notes on order. Steps 1 and 2 are the ones the person who talked to it was missing: without a closing tract there is nothing for the later steps to work on. And steps 4 and 5 depend on a person who answers; the infant data say that this person's imitation of the learner is at least as important as the learner's imitation of the person.

---

## References

Marked full text, abstract or listing only as defined at the top.

### Stages, milestones, anatomy, acoustics of infant voice

- Bergelson E, Swingley D (2012). At 6-9 months, human infants know the meanings of many common nouns. Proc Natl Acad Sci USA 109:3253-3258. doi:10.1073/pnas.1113380109. Abstract.
- Buhr RD (1980). The emergence of vowels in an infant. J Speech Hear Res 23:73-94. doi:10.1044/jshr.2301.73. Abstract.
- Eilers RE, Oller DK (1994). Infant vocalizations and the early diagnosis of severe hearing impairment. J Pediatr 124:199-203. doi:10.1016/s0022-3476(94)70303-5. Abstract.
- Eilers RE, Oller DK, Levine S, Basinger D, Lynch MP, Urbano R (1993). The role of prematurity and socioeconomic status in the onset of canonical babbling in infants. Infant Behav Dev 16:297-315. doi:10.1016/0163-6383(93)80037-9. Abstract.
- Fenson L, Dale PS, Reznick JS, Bates E, Thal DJ, Pethick SJ (1994). Variability in early communicative development. Monogr Soc Res Child Dev 59:1-173. PubMed 7845413. Abstract.
- Fitch WT, Giedd J (1999). Morphology and development of the human vocal tract: a study using magnetic resonance imaging. J Acoust Soc Am 106:1511-1522. doi:10.1121/1.427148. Abstract. (129 people aged 2 to 25; no infants.)
- Ishizuka K, Mugitani R, Kato H, Amano S (2007). Longitudinal developmental changes in spectral peaks of vowels produced by Japanese infants. J Acoust Soc Am 121:2272-2282. doi:10.1121/1.2535806. Abstract.
- Kent RD, Murray AD (1982). Acoustic features of infant vocalic utterances at 3, 6, and 9 months. J Acoust Soc Am 72:353-365. doi:10.1121/1.388089. Abstract.
- Lang S, Bartl-Pokorny KD, Pokorny FB, et al. (2019). Canonical babbling: a marker for earlier identification of late detected developmental disorders? Curr Dev Disord Rep 6:111-118. doi:10.1007/s40474-019-00166-w. Full text.
- Lieberman P, Crelin ES, Klatt DH (1972). Phonetic ability and related anatomy of the newborn and adult human, Neanderthal man, and the chimpanzee. Reprinted in The Speech of Primates, pp. 101-133. doi:10.1515/9783110819434-008. Listing only.
- Locke JL (1989). Babbling and early speech: continuity and individual differences. First Lang 9:191-205. doi:10.1177/014272378900900606. Abstract.
- McGillion M, Herbert JS, Pine J, Vihman M, dePaolis R, Keren-Portnoy T, Matthews D (2017). What paves the way to conventional language? The predictive value of babble, pointing, and socioeconomic status. Child Dev 88:156-166. doi:10.1111/cdev.12671. Abstract.
- Ménard L, Schwartz JL, Boë LJ (2004). Role of vocal tract morphology in speech development: perceptual targets and sensorimotor maps for synthesized French vowels from birth to adulthood. J Speech Lang Hear Res 47:1059-1080. doi:10.1044/1092-4388(2004/079). Abstract.
- Mitchell PR, Kent RD (1990). Phonetic variation in multisyllable babbling. J Child Lang 17:247-265. doi:10.1017/s0305000900013751. Abstract.
- Nathani S, Ertmer DJ, Stark RE (2006). Assessing vocal development in infants and toddlers. Clin Linguist Phon 20:351-369. doi:10.1080/02699200500211451. Full text (PMC3412408).
- Oller DK (1980). The emergence of the sounds of speech in infancy. In Child Phonology, vol. 1. doi:10.1016/b978-0-12-770601-6.50011-5. Listing only.
- Oller DK, Caskey M, Yoo H, et al. (2019). Preterm and full term infant vocalization and the origin of language. Sci Rep 9:14734. doi:10.1038/s41598-019-51352-0. Abstract.
- Oller DK, Eilers RE (1988). The role of audition in infant babbling. Child Dev 59:441-449. PubMed 3359864. Abstract.
- Oller DK, Eilers RE, Neal AR, Schwartz HK (1999). Precursors to speech in infancy: the prediction of speech and language disorders. J Commun Disord 32:223-245. doi:10.1016/s0021-9924(99)00013-1. Abstract.
- Oller DK, Eilers RE, Steffens ML, Lynch MP, Urbano R (1994). Speech-like vocalizations in infancy: an evaluation of potential risk factors. J Child Lang 21:33-58. doi:10.1017/s0305000900008667. Abstract.
- Robb MP, Chen Y, Gilbert HR (1997). Developmental aspects of formant frequency and bandwidth in infants and toddlers. Folia Phoniatr Logop 49:88-95. doi:10.1159/000266442. Abstract.
- Sasaki CT, Levine PA, Laitman JT, Crelin ES (1977). Postnatal descent of the epiglottis in man. Arch Otolaryngol 103:169-171. doi:10.1001/archotol.1977.00780200095011. Abstract.
- Smith BL, Brown-Sweeney S, Stoel-Gammon C (1989). A quantitative analysis of reduplicated and variegated babbling. First Lang 9:175-189. doi:10.1177/014272378900900605. Abstract.
- Stark RE (1980). Stages of speech development in the first year of life. In Child Phonology, vol. 1. doi:10.1016/b978-0-12-770601-6.50010-3. Listing only.
- Vihman MM, Macken MA, Simmons RMH, Miller J (1985). From babbling to speech: a re-assessment of the continuity issue. Language 61:397-445. doi:10.2307/414151. Abstract.
- Vorperian HK, Kent RD (2007). Vowel acoustic space development in children: a synthesis of acoustic and anatomic data. J Speech Lang Hear Res 50:1510-1545. doi:10.1044/1092-4388(2007/104). Full text (PMC2597712, first part).
- Vorperian HK, Kent RD, Lindstrom MJ, Kalina CM, Gentry LR, Yandell BS (2005). Development of vocal tract length during early childhood: a magnetic resonance imaging study. J Acoust Soc Am 117:338-350. doi:10.1121/1.1835958. Abstract.
- Vorperian HK, Wang S, Chung MK, et al. (2009). Anatomic development of the oral and pharyngeal portions of the vocal tract: an imaging study. J Acoust Soc Am 125:1666-1678. doi:10.1121/1.3075589. Full text (PMC2669667).

### Jaw, rhythm, frame/content

- Chandrasekaran C, Trubanova A, Stillittano S, Caplier A, Ghazanfar AA (2009). The natural statistics of audiovisual speech. PLoS Comput Biol 5:e1000436. doi:10.1371/journal.pcbi.1000436. Abstract.
- Davis BL, MacNeilage PF (1995). The articulatory basis of babbling. J Speech Hear Res 38:1199-1211. doi:10.1044/jshr.3806.1199. Abstract.
- Davis BL, MacNeilage PF, Matyear CL (2002). Acquisition of serial complexity in speech production: a comparison of phonetic and phonological approaches to first word production. Phonetica 59:75-107. doi:10.1159/000066065. Abstract.
- Dolata JK, Davis BL, MacNeilage PF (2008). Characteristics of the rhythmic organization of vocal babbling: implications for an amodal linguistic rhythm. Infant Behav Dev 31:422-431. doi:10.1016/j.infbeh.2007.12.014. Abstract.
- Ejiri K (1998). Relationship between rhythmic behavior and canonical babbling in infant vocal development. Phonetica 55:226-237. doi:10.1159/000028434. Abstract.
- Ghazanfar AA, Takahashi DY, Mathur N, Fitch WT (2012). Cineradiography of monkey lip-smacking reveals putative precursors of speech dynamics. Curr Biol 22:1176-1182. doi:10.1016/j.cub.2012.04.055. Abstract.
- Giulivi S, Whalen DH, Goldstein LM, Nam H, Levitt AG (2011). An articulatory phonology account of preferred consonant-vowel combinations. Lang Learn Dev 7:202-225. doi:10.1080/15475441.2011.564569. Abstract.
- Green JR, Moore CA, Higashikawa M, Steeve RW (2000). The physiologic development of speech motor control: lip and jaw coordination. J Speech Lang Hear Res 43:239-255. doi:10.1044/jslhr.4301.239. Abstract.
- Green JR, Moore CA, Reilly KJ (2002). The sequential development of jaw and lip control for speech. J Speech Lang Hear Res 45:66-79. doi:10.1044/1092-4388(2002/005). Abstract.
- Iverson JM, Hall AJ, Nickel L, Wozniak RH (2007). The relationship between reduplicated babble onset and laterality biases in infant rhythmic arm movements. Brain Lang 101:198-207. doi:10.1016/j.bandl.2006.11.004. Abstract.
- MacNeilage PF (1998). The frame/content theory of evolution of speech production. Behav Brain Sci 21:499-511. doi:10.1017/s0140525x98001265. Abstract.
- MacNeilage PF, Davis BL (2000). On the origin of internal structure of word forms. Science 288:527-531. doi:10.1126/science.288.5465.527. Abstract.
- MacNeilage PF, Davis BL, Kinney A, Matyear CL (2000). The motor core of speech: a comparison of serial organization patterns in infants and languages. Child Dev 71:153-163. doi:10.1111/1467-8624.00129. Abstract.
- Moore CA, Ruark JL (1996). Does speech emerge from earlier appearing oral motor behaviors? J Speech Hear Res 39:1034-1047. doi:10.1044/jshr.3905.1034. Abstract.
- Morrill RJ, Paukner A, Ferrari PF, Ghazanfar AA (2012). Monkey lipsmacking develops like the human speech rhythm. Dev Sci 15:557-568. doi:10.1111/j.1467-7687.2012.01149.x. Abstract.
- Nam H, Goldstein LM, Giulivi S, Levitt AG, Whalen DH (2013). Computational simulation of CV combination preferences in babbling. J Phon 41:63-77. doi:10.1016/j.wocn.2012.11.002. Full text (PMC3564651).
- Petitto LA, Marentette PF (1991). Babbling in the manual mode: evidence for the ontogeny of language. Science 251:1493-1496. doi:10.1126/science.2006424. Abstract.
- Steeve RW, Moore CA, Green JR, Reilly KJ, Ruark McMurtrey J (2008). Babbling, chewing, and sucking: oromandibular coordination at 9 months. J Speech Lang Hear Res 51:1390-1404. doi:10.1044/1092-4388(2008/07-0046). Abstract.
- Whalen DH, Giulivi S, Nam H, Levitt AG, Hallé P, Goldstein LM (2012). Biomechanically preferred consonant-vowel combinations fail to appear in adult spoken corpora. Lang Speech 55:503-515. doi:10.1177/0023830911434123. Abstract.

### Imitation, articulatory filter, first words

- Bloom L, Hood L, Lightbown P (1974). Imitation in language development: if, when, and why. Cogn Psychol 6:380-420. doi:10.1016/0010-0285(74)90018-8. Listing only.
- Bruderer AG, Danielson DK, Kandhadai P, Werker JF (2015). Sensorimotor influences on speech perception in infancy. Proc Natl Acad Sci USA 112:13531-13536. doi:10.1073/pnas.1508631112. Abstract.
- DePaolis RA, Vihman MM, Keren-Portnoy T (2011). Do production patterns influence the processing of speech in prelinguistic infants? Infant Behav Dev 34:590-601. doi:10.1016/j.infbeh.2011.06.005. Abstract.
- DePaolis RA, Vihman MM, Nakai S (2013). The influence of babbling patterns on the processing of speech. Infant Behav Dev 36:642-649. doi:10.1016/j.infbeh.2013.06.007. Abstract.
- Hoff E, Core C, Bridges K (2008). Non-word repetition assesses phonological memory and is related to vocabulary development in 1-year-olds. J Child Lang 35:903-916. doi:10.1017/s0305000908008751. Abstract.
- Jones SS (2007). Imitation in infancy: the development of mimicry. Psychol Sci 18:593-599. doi:10.1111/j.1467-9280.2007.01945.x. Abstract.
- Jones SS (2009). The development of imitation in infancy. Philos Trans R Soc B 364:2325-2335. doi:10.1098/rstb.2009.0045. Abstract.
- Keren-Portnoy T, Vihman MM, DePaolis RA, Whitaker CJ, Williams NM (2010). The role of vocal practice in constructing phonological working memory. J Speech Lang Hear Res 53:1280-1293. doi:10.1044/1092-4388(2009/09-0003). Abstract.
- Kessen W, Levine J, Wendrich KA (1979). The imitation of pitch in infants. Infant Behav Dev 2:93-99. doi:10.1016/s0163-6383(79)80014-4. Listing only.
- Kuhl PK, Meltzoff AN (1982). The bimodal perception of speech in infancy. Science 218:1138-1141. doi:10.1126/science.7146899. Abstract.
- Kuhl PK, Meltzoff AN (1996). Infant vocalizations in response to speech: vocal imitation and developmental change. J Acoust Soc Am 100:2425-2438. doi:10.1121/1.417951. Full text (PMC3651031).
- Legerstee M (1990). Infants use multimodal information to imitate speech sounds. Infant Behav Dev 13:343-354. doi:10.1016/0163-6383(90)90039-b. Listing only.
- Majorano M, Vihman MM, DePaolis RA (2014). The relationship between infants' production experience and their processing of speech. Lang Learn Dev 10:179-204. doi:10.1080/15475441.2013.829740. Abstract.
- Masur EF, Eichorst DL (2002). Infants' spontaneous imitation of novel versus familiar words: relations to observational and maternal report measures of their lexicons. Merrill-Palmer Q 48:405-426. doi:10.1353/mpq.2002.0019. Abstract.
- McCune L, Vihman MM (2001). Early phonetic and lexical development: a productivity approach. J Speech Lang Hear Res 44:670-684. doi:10.1044/1092-4388(2001/054). Abstract.
- Papoušek M, Papoušek H (1989). Forms and functions of vocal matching in interactions between mothers and their precanonical infants. First Lang 9:137-157. doi:10.1177/014272378900900603. Abstract.
- Vihman MM (1993). Variable paths to early word production. J Phon 21:61-82. doi:10.1016/s0095-4470(19)31321-x. Listing only.
- Vihman MM (2022). The developmental origins of phonological memory. Psychol Rev 129:1495-1508. doi:10.1037/rev0000354. Abstract.
- Vihman M, Croft W (2007). Phonological development: toward a "radical" templatic phonology. Linguistics 45(4). doi:10.1515/ling.2007.021. Abstract.

### Pathways in adults and infants

- Brauer J, Anwander A, Perani D, Friederici AD (2013). Dorsal and ventral pathways in language development. Brain Lang 127:289-295. doi:10.1016/j.bandl.2013.03.001. Abstract.
- Buchsbaum BR, Baldo J, Okada K, et al. (2011). Conduction aphasia, sensory-motor integration, and phonological short-term memory: an aggregate analysis of lesion and fMRI data. Brain Lang 119:119-128. doi:10.1016/j.bandl.2010.12.001. Abstract.
- Dubois J, Poupon C, Thirion B, et al. (2016). Exploring the early organization and maturation of linguistic pathways in the human infant brain. Cereb Cortex 26:2283-2298. doi:10.1093/cercor/bhv082. Abstract.
- Hickok G, Buchsbaum B, Humphries C, Muftuler T (2003). Auditory-motor interaction revealed by fMRI: speech, music, and working memory in area Spt. J Cogn Neurosci 15:673-682. doi:10.1162/089892903322307393. Abstract.
- Hickok G, Houde J, Rong F (2011). Sensorimotor integration in speech processing: computational basis and neural organization. Neuron 69:407-422. doi:10.1016/j.neuron.2011.01.019. Abstract.
- Hickok G, Poeppel D (2007). The cortical organization of speech processing. Nat Rev Neurosci 8:393-402. doi:10.1038/nrn2113. Abstract.
- Imada T, Zhang Y, Cheour M, Taulu S, Ahonen A, Kuhl PK (2006). Infant speech perception activates Broca's area: a developmental magnetoencephalography study. Neuroreport 17:957-962. doi:10.1097/01.wnr.0000223387.51704.89. Abstract.
- Kuhl PK, Ramírez RR, Bosseler A, Lin JF, Imada T (2014). Infants' brain responses to speech suggest analysis by synthesis. Proc Natl Acad Sci USA 111:11238-11245. doi:10.1073/pnas.1410963111. Abstract.
- Perani D, Saccuman MC, Scifo P, et al. (2011). Neural language networks at birth. Proc Natl Acad Sci USA 108:16056-16061. doi:10.1073/pnas.1102991108. Abstract.
- Rauschecker JP, Scott SK (2009). Maps and streams in the auditory cortex: nonhuman primates illuminate human speech processing. Nat Neurosci 12:718-724. doi:10.1038/nn.2331. Abstract.
- Skeide MA, Friederici AD (2016). The ontogeny of the cortical language network. Nat Rev Neurosci 17:323-332. doi:10.1038/nrn.2016.23. Abstract.
- Wilson SM, Saygin AP, Sereno MI, Iacoboni M (2004). Listening to speech activates motor areas involved in speech production. Nat Neurosci 7:701-702. doi:10.1038/nn1263. Abstract.

### Songbirds

- Aronov D, Andalman AS, Fee MS (2008). A specialized forebrain circuit for vocal babbling in the juvenile songbird. Science 320:630-634. doi:10.1126/science.1155140. Abstract.
- Brainard MS, Doupe AJ (2002). What songbirds teach us about learning. Nature 417:351-358. doi:10.1038/417351a. Abstract.
- Doupe AJ, Kuhl PK (1999). Birdsong and human speech: common themes and mechanisms. Annu Rev Neurosci 22:567-631. doi:10.1146/annurev.neuro.22.1.567. Abstract.
- Fee MS, Goldberg JH (2011). A hypothesis for basal ganglia-dependent reinforcement learning in the songbird. Neuroscience 198:152-170. doi:10.1016/j.neuroscience.2011.09.069. Abstract.
- Fiete IR, Senn W, Wang CZ, Hahnloser RH (2010). Spike-time-dependent plasticity and heterosynaptic competition organize networks to produce long scale-free sequences of neural activity. Neuron 65:563-576. doi:10.1016/j.neuron.2010.02.003. Abstract.
- Gadagkar V, Puzerey PA, Chen R, Baird-Daniel E, Farhang AR, Goldberg JH (2016). Dopamine neurons encode performance error in singing birds. Science 354:1278-1282. doi:10.1126/science.aah6837. Abstract.
- Giret N, Kornfeld J, Ganguli S, Hahnloser RHR (2014). Evidence for a causal inverse model in an avian cortico-basal ganglia circuit. Proc Natl Acad Sci USA 111:6063-6068. doi:10.1073/pnas.1317087111. Abstract.
- Hanuschkin A, Ganguli S, Hahnloser RH (2013). A Hebbian learning rule gives rise to mirror neurons and links them to control theoretic inverse models. Front Neural Circuits 7:106. doi:10.3389/fncir.2013.00106. Full text (PMC3686052).
- Konishi M (1965). The role of auditory feedback in the control of vocalization in the white-crowned sparrow. Z Tierpsychol 22:770-783. PubMed 5874921. Listing only.
- Lipkind D, Marcus GF, Bemis DK, et al. (2013). Stepwise acquisition of vocal combinatorial capacity in songbirds and human infants. Nature 498:104-108. doi:10.1038/nature12173. Full text (PMC3676428).
- Long MA, Fee MS (2008). Using temperature to analyse temporal dynamics in the songbird motor pathway. Nature 456:189-194. doi:10.1038/nature07448. Abstract.
- Marler P (1970). A comparative approach to vocal learning: song development in white-crowned sparrows. J Comp Physiol Psychol 71:1-25. doi:10.1037/h0029144. Listing only.
- Mooney R (2009). Neural mechanisms for learned birdsong. Learn Mem 16:655-669. doi:10.1101/lm.1065209. Abstract.
- Okubo TS, Mackevicius EL, Payne HL, Lynch GF, Fee MS (2015). Growth and splitting of neural sequences in songbird vocal development. Nature 528:352-357. doi:10.1038/nature15741. Full text (PMC4957523).
- Ölveczky BP, Andalman AS, Fee MS (2005). Vocal experimentation in the juvenile songbird requires a basal ganglia circuit. PLoS Biol 3:e153. doi:10.1371/journal.pbio.0030153. Abstract.
- Prather JF, Peters S, Nowicki S, Mooney R (2008). Precise auditory-vocal mirroring in neurons for learned vocal communication. Nature 451:305-310. doi:10.1038/nature06492. Abstract.
- Roberts TF, Gobes SM, Murugan M, Ölveczky BP, Mooney R (2012). Motor circuits are required to encode a sensory model for imitative learning. Nat Neurosci 15:1454-1459. doi:10.1038/nn.3206. Abstract.
- Tchernichovski O, Mitra PP, Lints T, Nottebohm F (2001). Dynamics of the vocal imitation process: how a zebra finch learns its song. Science 291:2564-2569. doi:10.1126/science.1058522. Abstract.
- Vallentin D, Kosche G, Lipkind D, Long MA (2016). Inhibition protects acquired song segments during vocal learning in zebra finches. Science 351:267-271. doi:10.1126/science.aad3023. Abstract.
- West MJ, King AP (1988). Female visual displays affect the development of male song in the cowbird. Nature 334:244-246. doi:10.1038/334244a0. Listing only.

### Drift and hearing oneself

- de Boysson-Bardies B, Hallé P, Sagart L, Durand C (1989). A crosslinguistic investigation of vowel formants in babbling. J Child Lang 16:1-17. doi:10.1017/s0305000900013404. Abstract.
- de Boysson-Bardies B, Sagart L, Durand C (1984). Discernible differences in the babbling of infants according to target language. J Child Lang 11:1-15. doi:10.1017/s0305000900005559. Abstract.
- de Boysson-Bardies B, Vihman MM (1991). Adaptation to language: evidence from babbling and first words in four languages. Language 67:297-319. doi:10.1353/lan.1991.0045. Abstract.
- Engstrand O, Williams K, Lacerda F (2003). Does babbling sound native? Listener responses to vocalizations produced by Swedish and American 12- and 18-month-olds. Phonetica 60:17-44. doi:10.1159/000070452. Abstract.
- Fagan MK (2014). Frequency of vocalization before and after cochlear implantation: dynamic effect of auditory feedback on infant behavior. J Exp Child Psychol 126:328-338. doi:10.1016/j.jecp.2014.05.005. Abstract.
- Koopmans-van Beinum FJ, Clement CJ, van den Dikkenberg-Pot I (2001). Babbling and the lack of auditory speech perception: a matter of coordination? Dev Sci 4:61-70. doi:10.1111/1467-7687.00149. Abstract.
- Lee SA, Davis B, MacNeilage P (2010). Universal production patterns and ambient language influences in babbling: a cross-linguistic study of Korean- and English-learning infants. J Child Lang 37:293-318. doi:10.1017/S0305000909009532. Abstract.
- Levitt AG, Wang Q (1991). Evidence for language-specific rhythmic influences in the reduplicative babbling of French- and English-learning infants. Lang Speech 34:235-249. doi:10.1177/002383099103400302. Abstract.
- Mampe B, Friederici AD, Christophe A, Wermke K (2009). Newborns' cry melody is shaped by their native language. Curr Biol 19:1994-1997. doi:10.1016/j.cub.2009.09.064. Abstract.
- Moeller MP, Hoover B, Putman C, et al. (2007). Vocalizations of infants with hearing loss compared with infants with normal hearing: Part I, phonetic development. Ear Hear 28:605-627. doi:10.1097/AUD.0b013e31812564ab. Abstract.
- Rvachew S, Mattock K, Polka L, Ménard L (2006). Developmental and cross-linguistic variation in the infant vowel space: the case of Canadian English and Canadian French. J Acoust Soc Am 120:2250-2259. doi:10.1121/1.2266460. Abstract.
- Schauwers K, Gillis S, Daemers K, De Beukelaer C, Govaerts PJ (2004). Cochlear implantation between 5 and 20 months of age: the onset of babbling and the audiologic outcome. Otol Neurotol 25:263-270. doi:10.1097/00129492-200405000-00011. Abstract.
- Stoel-Gammon C, Otomo K (1986). Babbling development of hearing-impaired and normally hearing subjects. J Speech Hear Disord 51:33-41. doi:10.1044/jshd.5101.33. Abstract.
- Thevenin DM, Eilers RE, Oller DK, Lavoie L (1985). Where's the drift in babbling drift? A cross-linguistic study. Appl Psycholinguist 6:3-15. doi:10.1017/s0142716400005981. Abstract.
- Whalen DH, Levitt AG, Wang Q (1991). Intonational differences between the reduplicative babbling of French- and English-learning infants. J Child Lang 18:501-516. doi:10.1017/s0305000900011223. Abstract.

### Contingent response

- Albert RR, Schwade JA, Goldstein MH (2018). The social functions of babbling: acoustic and contextual characteristics that facilitate maternal responsiveness. Dev Sci 21:e12641. doi:10.1111/desc.12641. Abstract.
- Bloom K (1988). Quality of adult vocalizations affects the quality of infant vocalizations. J Child Lang 15:469-480. doi:10.1017/s0305000900012502. Abstract.
- Bloom K, Russell A, Wassenberg K (1987). Turn taking affects the quality of infant vocalizations. J Child Lang 14:211-227. doi:10.1017/s0305000900012897. Abstract.
- Elmlinger SL, Schwade JA, Goldstein MH (2019). The ecology of prelinguistic vocal learning: parents simplify the structure of their speech in response to babbling. J Child Lang 46:998-1011. doi:10.1017/S0305000919000291. Abstract.
- Goldstein MH, King AP, West MJ (2003). Social interaction shapes babbling: testing parallels between birdsong and speech. Proc Natl Acad Sci USA 100:8030-8035. doi:10.1073/pnas.1332441100. Full text (PMC164707).
- Goldstein MH, Schwade JA (2008). Social feedback to infants' babbling facilitates rapid phonological learning. Psychol Sci 19:515-523. doi:10.1111/j.1467-9280.2008.02117.x. Abstract.
- Gros-Louis J, West MJ, Goldstein MH, King AP (2006). Mothers provide differential feedback to infants' prelinguistic sounds. Int J Behav Dev 30:509-516. doi:10.1177/0165025406071914. Abstract.
- Gros-Louis J, West MJ, King AP (2014). Maternal responsiveness and the development of directed vocalizing in social interactions. Infancy 19:385-408. doi:10.1111/infa.12054. Abstract.
- Pelaez M, Virues-Ortega J, Gewirtz JL (2011). Reinforcement of vocalizations through contingent vocal imitation. J Appl Behav Anal 44:33-40. doi:10.1901/jaba.2011.44-33. Abstract.
- Takahashi DY, Fenley AR, Teramoto Y, et al. (2015). The developmental dynamics of marmoset monkey vocal production. Science 349:734-738. doi:10.1126/science.aab1058. Abstract.
- Warlaumont AS, Richards JA, Gilkerson J, Oller DK (2014). A social feedback loop for speech development and its reduction in autism. Psychol Sci 25:1314-1324. doi:10.1177/0956797614531023. Abstract.

### Syllable programs and sequences

- Baddeley A, Gathercole S, Papagno C (1998). The phonological loop as a language learning device. Psychol Rev 105:158-173. doi:10.1037/0033-295x.105.1.158. Abstract.
- Bohland JW, Bullock D, Guenther FH (2010). Neural representations and mechanisms for the performance of simple speech sequences. J Cogn Neurosci 22:1504-1529. doi:10.1162/jocn.2009.21306. Abstract.
- Bohland JW, Guenther FH (2006). An fMRI investigation of syllable sequence production. Neuroimage 32:821-841. doi:10.1016/j.neuroimage.2006.04.173. Abstract.
- Bouchard KE, Mesgarani N, Johnson K, Chang EF (2013). Functional organization of human sensorimotor cortex for speech articulation. Nature 495:327-332. doi:10.1038/nature11911. Abstract.
- Cholin J, Levelt WJ, Schiller NO (2006). Effects of syllable frequency in speech production. Cognition 99:205-235. doi:10.1016/j.cognition.2005.01.009. Abstract.
- Guenther FH (2006). Cortical interactions underlying the production of speech sounds. J Commun Disord 39:350-365. doi:10.1016/j.jcomdis.2006.06.013. Abstract.
- Guenther FH, Ghosh SS, Tourville JA (2006). Neural modeling and imaging of the cortical interactions underlying syllable production. Brain Lang 96:280-301. doi:10.1016/j.bandl.2005.06.001. Abstract.
- Levelt WJ, Roelofs A, Meyer AS (1999). A theory of lexical access in speech production. Behav Brain Sci 22:1-38. doi:10.1017/s0140525x99001776. Abstract.
- Levelt WJ, Wheeldon L (1994). Do speakers have access to a mental syllabary? Cognition 50:239-269. doi:10.1016/0010-0277(94)90030-2. Abstract.
- Long MA, Katlowitz KA, Svirsky MA, et al. (2016). Functional segregation of cortical regions underlying speech timing and articulation. Neuron 89:1187-1193. doi:10.1016/j.neuron.2016.01.032. Abstract.
- Peeva MG, Guenther FH, Tourville JA, et al. (2010). Distinct representations of phonemes, syllables, and supra-syllabic sequences in the speech production network. Neuroimage 50:626-638. doi:10.1016/j.neuroimage.2009.12.065. Abstract.
- Segawa JA, Tourville JA, Beal DS, Guenther FH (2015). The neural correlates of speech motor sequence learning. J Cogn Neurosci 27:819-831. doi:10.1162/jocn_a_00737. Abstract.
- Tourville JA, Guenther FH (2011). The DIVA model: a neural theory of speech acquisition and production. Lang Cogn Process 26:952-981. doi:10.1080/01690960903498424. Full text (PMC3650855, first part).

### Synthesisers: papers

- Birkholz P (2013). Modeling consonant-vowel coarticulation for articulatory speech synthesis. PLoS One 8:e60603. doi:10.1371/journal.pone.0060603. Full text.
- Birkholz P, Kröger BJ, Neuschaefer-Rube C (2011). Model-based reproduction of articulatory trajectories for consonant-vowel sequences. IEEE Trans Audio Speech Lang Process 19:1422-1433. doi:10.1109/tasl.2010.2091632. Abstract.
- Hanson HM, Stevens KN (2002). A quasiarticulatory approach to controlling acoustic source parameters in a Klatt-type formant synthesizer using HLsyn. J Acoust Soc Am 112:1158-1182. doi:10.1121/1.1498851. Abstract.
- Hill DR, Taube-Schock CR, Manzara L (2017). Low-level articulatory synthesis: a working text-to-speech solution and a linguistic tool. Can J Linguist 62:371-410. doi:10.1017/cnj.2017.15. Abstract.
- Klatt DH (1980). Software for a cascade/parallel formant synthesizer. J Acoust Soc Am 67:971-995. doi:10.1121/1.383940. Full text (scanned copy at https://www.fon.hum.uva.nl/david/ba_shs/2009/klatt-1980.pdf).
- Klatt DH (1987). Review of text-to-speech conversion for English. J Acoust Soc Am 82:737-793. doi:10.1121/1.395275. Abstract.
- Klatt DH, Klatt LC (1990). Analysis, synthesis, and perception of voice quality variations among female and male talkers. J Acoust Soc Am 87:820-857. doi:10.1121/1.398894. Abstract.
- Maeda S (1982). A digital simulation method of the vocal-tract system. Speech Commun 1:199-229. doi:10.1016/0167-6393(82)90017-6. Listing only.
- Maeda S (1990). Compensatory articulation during speech: evidence from the analysis and synthesis of vocal-tract shapes using an articulatory model. In Speech Production and Speech Modelling, pp. 131-149. doi:10.1007/978-94-009-2037-8_6. Listing only.
- Mermelstein P (1973). Articulatory model for the study of speech production. J Acoust Soc Am 53:1070-1082. doi:10.1121/1.1913427. Abstract.
- Mrayati M, Carré R, Guérin B (1988). Distinctive regions and modes: a new theory of speech production. Speech Commun 7:257-286. doi:10.1016/0167-6393(88)90073-8. Listing only.
- Mullen J, Howard D, Murphy D (2006). Waveguide physical modeling of vocal tract acoustics: flexible formant bandwidth control from increased model dimensionality. IEEE Trans Audio Speech Lang Process 14:964-971. doi:10.1109/tsa.2005.858052. Abstract.
- Rubin P, Baer T, Mermelstein P (1981). An articulatory synthesizer for perceptual research. J Acoust Soc Am 70:321-328. doi:10.1121/1.386780. Abstract.
- Story BH (2005). A parametric model of the vocal tract area function for vowel and consonant simulation. J Acoust Soc Am 117:3231-3254. doi:10.1121/1.1869752. Abstract.
- Story BH (2013). Phrase-level speech simulation with an airway modulation model of speech production. Comput Speech Lang 27:989-1010. doi:10.1016/j.csl.2012.10.005. Abstract.
- Story BH, Titze IR, Hoffman EA (1996). Vocal tract area functions from magnetic resonance imaging. J Acoust Soc Am 100:537-554. doi:10.1121/1.415960. Abstract.
- Välimäki V, Karjalainen M (1994). Improving the Kelly-Lochbaum vocal tract model using conical tube sections and fractional delay filtering techniques. Proc ICSLP 1994, pp. 615-618. doi:10.21437/icslp.1994-156. Abstract.

### Synthesisers: software pages opened

- Pink Trombone, version 1.1, March 2017, Neil Thapen. https://dood.al/pinktrombone/ . MIT licence text and bibliography in the header of the page source; parameters read in the source.
- pynkTrombone (Python port of Pink Trombone). https://github.com/dkadish/pynktrombone . No licence reported by the repository listing.
- GnuspeechSA. https://github.com/mym-br/gnuspeech_sa . GPL-3.0. Voice files `data/en/voice_baby.txt` (7.5 cm), `voice_small_child.txt` (10 cm), `voice_male.txt` (17.5 cm); tube structure in `src/trm/Tube.h`.
- Standalone gnuspeech Tube Resonance Model with a Python wrapper. https://github.com/astoeckel/gnuspeech_trm . GPL-3.0.
- Praat. https://github.com/praat/praat (GPL version 3 or later); manual pages https://www.fon.hum.uva.nl/praat/manual/Articulatory_synthesis.html and https://www.fon.hum.uva.nl/praat/manual/Create_Speaker___.html .
- VocalTractLab. https://www.vocaltractlab.de/index.php?page=vocaltractlab-about ("open-source software under the GNU GPL (since version 2.3)"); backend https://github.com/TUD-STKS/VocalTractLabBackend-dev (GPL-3.0); Python wrapper https://github.com/paul-krug/VocalTractLab-Python (GPL-3.0 per the repository listing).
- DIVA source code. https://sites.bu.edu/guentherlab/software/diva-source-code/ . Matlab/Simulink; no licence stated on the page.
- tdklatt (Klatt 1980 in Python). https://github.com/guestdaniel/tdklatt . MIT.
- klatt-syn (Klatt in TypeScript). https://github.com/chdh/klatt-syn . MIT.
- Smith JO, Physical Audio Signal Processing, page "Singing Kelly-Lochbaum Vocal Tract". https://ccrma.stanford.edu/~jos/pasp/Singing_Kelly_Lochbaum_Vocal_Tract.html .

### Models of vocal learning

- Acevedo-Valle JM, Angulo C, Moulin-Frier C (2018). Autonomous discovery of motor constraints in an intrinsically motivated vocal learner. IEEE Trans Cogn Dev Syst 10:314-325. doi:10.1109/tcds.2017.2699578. Abstract.
- Callan DE, Kent RD, Guenther FH, Vorperian HK (2000). An auditory-feedback-based neural network model of speech production that is robust to developmental changes in the size and shape of the articulatory system. J Speech Lang Hear Res 43:721-736. doi:10.1044/jslhr.4303.721. Abstract.
- Georges M, Diard J, Girin L, Schwartz JL, Hueber T (2022). Repeat after me: self-supervised learning of acoustic-to-articulatory mapping by vocal imitation. ICASSP 2022. arXiv:2204.02269. Abstract.
- Gerazov B, van Niekerk D, Xu A, Krug PK, Birkholz P, Xu Y (2020). Evaluating features and metrics for high-quality simulation of early vocal learning of vowels. arXiv:2005.09986. Abstract.
- Guenther FH (1994). A neural network model of speech acquisition and motor equivalent speech production. Biol Cybern 72:43-53. doi:10.1007/BF00206237. Abstract.
- Guenther FH (1995). Speech sound acquisition, coarticulation, and rate effects in a neural network model of speech production. Psychol Rev 102:594-621. doi:10.1037/0033-295x.102.3.594. Abstract.
- Heintz I, Beckman M, Fosler-Lussier E, Ménard L (2009). Evaluating parameters for mapping adult vowels to imitative babbling. Interspeech 2009, pp. 688-691. doi:10.21437/interspeech.2009-238. Abstract.
- Howard IS, Messum P (2011). Modeling the development of pronunciation in infant speech acquisition. Motor Control 15:85-117. doi:10.1123/mcj.15.1.85. Abstract.
- Howard IS, Messum P (2014). Learning to pronounce first words in three languages: an investigation of caregiver and infant behavior using a computational model of an infant. PLoS One 9:e110334. doi:10.1371/journal.pone.0110334. Full text.
- Ishihara H, Yoshikawa Y, Miura K, Asada M (2009). How caregiver's anticipation shapes infant's vowel through mutual imitation. IEEE Trans Auton Ment Dev 1:217-225. doi:10.1109/tamd.2009.2038988. Abstract.
- Kanda H, Ogata T, Takahashi T, Komatani K, Okuno HG (2009). Continuous vocal imitation with self-organized vowel spaces in recurrent neural network. IEEE ICRA 2009, pp. 4438-4443. doi:10.1109/robot.2009.5152818. Abstract.
- Kröger BJ, Bekolay T, Cao M (2022). On the emergence of phonological knowledge and on motor planning and motor programming in a developmental model of speech production. Front Hum Neurosci 16. doi:10.3389/fnhum.2022.844529. Abstract.
- Kröger BJ, Birkholz P, Neuschaefer-Rube C (2011). Towards an articulation-based developmental robotics approach for word processing in face-to-face communication. Paladyn 2(2). doi:10.2478/s13230-011-0016-6. Abstract.
- Kröger BJ, Kannampuzha J, Kaufmann E (2014). Associative learning and self-organization as basic principles for simulating speech acquisition, speech production, and speech perception. EPJ Nonlinear Biomed Phys 2. doi:10.1140/epjnbp15. Abstract.
- Kröger BJ, Kannampuzha J, Neuschaefer-Rube C (2009). Towards a neurocomputational model of speech production and perception. Speech Commun 51:793-809. doi:10.1016/j.specom.2008.08.002. Listing only.
- Messum P, Howard IS (2015). Creating the cognitive form of phonological units: the speech sound correspondence problem in infancy could be solved by mirrored vocal interactions rather than by imitation. J Phon 53:125-140. doi:10.1016/j.wocn.2015.08.005. Abstract.
- Miura K, Yoshikawa Y, Asada M (2007). Unconscious anchoring in maternal imitation that helps find the correspondence of a caregiver's vowel categories. Adv Robot 21:1583-1600. doi:10.1163/156855307782148596. Abstract.
- Moulin-Frier C, Nguyen SM, Oudeyer PY (2014). Self-organization of early vocal development in infants and machines: the role of intrinsic motivation. Front Psychol 4:1006. doi:10.3389/fpsyg.2013.01006. Full text (PMC3893575).
- Oudeyer PY (2005). The self-organization of speech sounds. J Theor Biol 233:435-449. doi:10.1016/j.jtbi.2004.10.025. Abstract.
- Pagliarini S, Leblois A, Hinaut X (2021). Vocal imitation in sensorimotor learning models: a comparative review. IEEE Trans Cogn Dev Syst 13:326-342. doi:10.1109/tcds.2020.3041179. Abstract.
- Philippsen A (2021). Goal-directed exploration for learning vowels and syllables: a computational model of speech acquisition. KI - Künstliche Intelligenz 35:53-70. doi:10.1007/s13218-021-00704-y. Abstract.
- Philippsen AK, Reinhart RF, Wrede B (2016). Goal babbling of acoustic-articulatory models with adaptive exploration noise. IEEE ICDL-EpiRob 2016, pp. 72-78. Abstract (OpenAlex; record at https://pub.uni-bielefeld.de/record/2904706).
- Prom-on S, Birkholz P, Xu Y (2013). Training an articulatory synthesizer with continuous acoustic data. Interspeech 2013, pp. 349-353. doi:10.21437/interspeech.2013-98. Abstract.
- Rasilo H, Räsänen O (2017). An online model for vowel imitation learning. Speech Commun 86:1-23. doi:10.1016/j.specom.2016.10.010. Abstract (university repository page).
- Rasilo H, Räsänen O, Laine UK (2013). Feedback and imitation by a caregiver guides a virtual infant to learn native phonemes and the skill of speech inversion. Speech Commun 55:909-931. doi:10.1016/j.specom.2013.05.002. Listing only; described from Rasilo & Räsänen 2017.
- Shitov D, Pirogova E, Wysocki TA, Lech M (2023). Deep reinforcement learning for articulatory synthesis in a vowel-to-vowel imitation task. Sensors 23:3437. doi:10.3390/s23073437. Abstract.
- Warlaumont AS (2013). Salience-based reinforcement of a spiking neural network leads to increased syllable production. IEEE ICDL 2013. Abstract (OpenAlex).
- Warlaumont AS, Finnegan MK (2016). Learning to produce syllabic speech sounds via reward-modulated neural plasticity. PLoS One 11:e0145096. doi:10.1371/journal.pone.0145096. Full text. (Its code repository, named in the paper, was not opened.)
- Warlaumont AS, Westermann G, Buder EH, Oller DK (2013). Prespeech motor learning in a neural network using reinforcement. Neural Netw 38:64-75. doi:10.1016/j.neunet.2012.11.012. Full text (PMC3541464).
- Warlaumont AS, Westermann G, Oller DK (2011). Self-production facilitates and adult input interferes in a neural network model of infant vowel imitation. Conference paper; venue not printed on the copy read. Full text at https://eprints.lancs.ac.uk/id/eprint/62387/1/WarlaumontWestermannOller2011.pdf .
- Westermann G, Reck Miranda E (2004). A new model of sensorimotor coupling in the development of speech. Brain Lang 89:393-400. doi:10.1016/S0093-934X(03)00345-6. Abstract; its Hebbian architecture is described from Warlaumont, Westermann & Oller 2011.
- Xu A, van Niekerk DR, Gerazov B, Krug PK, Birkholz P, Prom-on S, Halliday LF, Xu Y (2024). Artificial vocal learning guided by speech recognition: what it may tell us about how children learn to speak. J Phon 105:101338. doi:10.1016/j.wocn.2024.101338. Abstract.
- Yoshikawa Y, Asada M, Hosoda K, Koga J (2003). A constructivist approach to infants' vowel acquisition through mother-infant interaction. Connect Sci 15:245-258. doi:10.1080/09540090310001655075. Abstract.
- Zurbuchen P (2016). A model of infant speech perception and learning. arXiv:1610.06214. Abstract.

### Acoustic cues for consonants and vowels

- Blumstein SE, Stevens KN (1979). Acoustic invariance in speech production: evidence from measurements of the spectral characteristics of stop consonants. J Acoust Soc Am 66:1001-1017. doi:10.1121/1.383319. Abstract.
- Delattre PC, Liberman AM, Cooper FS (1955). Acoustic loci and transitional cues for consonants. J Acoust Soc Am 27:769-773. doi:10.1121/1.1908024. Abstract.
- Friedrichs D, Maurer D, Rosen S, Dellwo V (2017). Vowel recognition at fundamental frequencies up to 1 kHz reveals point vowels as acoustic landmarks. J Acoust Soc Am 142:1025. doi:10.1121/1.4998706. Abstract.
- Fujimura O (1962). Analysis of nasal consonants. J Acoust Soc Am 34:1865-1875. doi:10.1121/1.1909142. Abstract.
- Hillenbrand J, Getty LA, Clark MJ, Wheeler K (1995). Acoustic characteristics of American English vowels. J Acoust Soc Am 97:3099-3111. doi:10.1121/1.411872. Abstract.
- Hillenbrand JM, Nearey TM (1999). Identification of resynthesized /hVd/ utterances: effects of formant contour. J Acoust Soc Am 105:3509-3523. doi:10.1121/1.424676. Abstract.
- Kewley-Port D (1982). Measurement of formant transitions in naturally produced stop consonant-vowel syllables. J Acoust Soc Am 72:379-389. doi:10.1121/1.388081. Abstract.
- Liberman AM, Delattre PC, Cooper FS, Gerstman LJ (1954). The role of consonant-vowel transitions in the perception of the stop and nasal consonants. Psychol Monogr 68:1-13. doi:10.1037/h0093673. Listing only.
- Liberman AM, Delattre PC, Gerstman LJ, Cooper FS (1956). Tempo of frequency change as a cue for distinguishing classes of speech sounds. J Exp Psychol 52:127-137. doi:10.1037/h0041240. Listing only.
- Lindblom B (1963). Spectrographic study of vowel reduction. J Acoust Soc Am 35:783 (meeting abstract). doi:10.1121/1.2142410. Abstract.
- Malécot A (1956). Acoustic cues for nasal consonants: an experimental study involving a tape-splicing technique. Language 32:274-284. doi:10.2307/411004. Abstract.
- Ryalls JH, Lieberman P (1982). Fundamental frequency and vowel perception. J Acoust Soc Am 72:1631-1634. doi:10.1121/1.388499. Abstract.
- Shannon RV, Zeng FG, Kamath V, Wygonski J, Ekelid M (1995). Speech recognition with primarily temporal cues. Science 270:303-304. doi:10.1126/science.270.5234.303. Abstract.
- Stevens KN, Blumstein SE (1978). Invariant cues for place of articulation in stop consonants. J Acoust Soc Am 64:1358-1368. doi:10.1121/1.382102. Abstract.
- Sussman HM (1991). An investigation of locus equations as a source of relational invariance for stop place categorization. J Acoust Soc Am 89:1998 (meeting abstract). doi:10.1121/1.2029833. Abstract.
- Sussman HM, Duder C, Dalston E, Cacciatore A (1999). An acoustic analysis of the development of CV coarticulation: a case study. J Speech Lang Hear Res 42:1080-1096. doi:10.1044/jslhr.4205.1080. Abstract.

### Looked for and not usable

- Kelly JL, Lochbaum CC (1962), "Speech synthesis", Proc. 4th International Congress on Acoustics: no record found. The model is described from Smith's book page.
- Boersma P (1998), Functional Phonology (thesis): no record found; cited by the Praat manual page that was opened.
- Hahnloser, Kozhevnikov & Fee (2002), "An ultra-sparse code underlies the generation of neural sequences in a songbird": only its erratum record was found; not used.
- Kent & Vorperian (1995) on craniofacial-oral-laryngeal anatomy; Masur (1995) on early verbal imitation; Liljencrants (1985); Ishizaka & Flanagan (1972); an acoustic-reflection study of infant vocal tract length: not found by title search; not used.
- Boë, Heim, Honda & Maeda (2002) and Serkhane et al. (2007) on the growth version of the Maeda model; Bailly (1997); Najnin & Banerjee (2017); Chartier et al. (2018): records exist without abstracts; not used.
- A count of VocalTractLab's control parameters and an infant speaker for it: not stated on the pages opened.
- Openly licensed code for the Maeda model: not found. A page of search results mentioned a university distribution (VTCALCS); it was not opened and its licence is unknown.
- Hz values for infant vowel formants, a number for the duration of stop transitions, and the F1 locus value: not in what could be read.
- Full texts of Philippsen (2021) and Kröger et al. (2014) are open access but the publisher pages redirected to a login; abstracts only.
- The sixth and later author names of two long author lists (marked "et al.") were not checked individually.
