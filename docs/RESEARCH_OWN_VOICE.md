# How a brain knows its own voice: corollary discharge, learned prediction and self-hearing

Literature research, 2026-11-28. The question behind it: a simulated infant-like learner babbles through a loudspeaker and hears itself through its own microphone, mixed with the person talking to it. Today an internal flag keeps its own voice out of the word-learning ear, and the loudspeaker echo is not handled. People do hear themselves when they talk. How does a real brain tell its own voice from another's, how does it learn to, and what does it do with the voice it hears?

## How to read this report

- Every reference in the list at the end was opened on PubMed, PubMed Central (PMC) or Crossref during this session. Each one is marked:
  - **full text**: the article body was retrieved from PMC and the passages used here were read in it. The bodies were searched for the relevant passages; they were not all read from the first line to the last.
  - **abstract**: only the abstract was read (PubMed or Crossref).
  - **listing only**: a bibliographic record exists without an abstract. These are named for orientation and are never the source of a claim. Where their content is described, the description comes from an opened paper that is named.
- Numbers are quoted with the paper they come from. "Not found" means the number was not in what could be read.
- Numbers taken from full texts were found by searching the text for passages. Before any of them is built into code, recheck it against the PDF, above all the learning time courses in section 3.3 and the songbird numbers in section 6.
- Europe PMC could not be reached in this session, and seven PMC pages returned no text. Those papers are marked "abstract".
- Grades: **(a)** well established, **(b)** supported by a few studies, **(c)** a proposal.

## Short answer

1. The brain does not label the sound. The vocal motor system sends a signal to the auditory system that starts before the voice does and inhibits auditory neurons while the voice lasts. In marmoset auditory cortex 65 to 90% of neurons are suppressed, starting about 200 ms before voice onset on average (Eliades & Wang 2019). In human recordings the motor-to-auditory signal peaks about 70 ms before articulation (Khalilian-Gourtani 2024). The same principle is carried by one identified neuron in the cricket (Poulet & Hedwig 2006). Grade (a).
2. The signal has two parts. One is a blunt gate, timed to each vocal phrase and not tuned to the sound. The other is a prediction of the sound that is expected, tuned to the frequencies of the voice (Tsunada 2024). The ear and brainstem add a third, peripheral part: middle-ear muscles contract with the voice (Borg & Zakrisson 1975; Suga & Jen 1975).
3. Suppression is not deafness. The suppressed neurons are the ones most sensitive to a change in the feedback (Eliades & Wang 2008). When the heard voice does not match, the suppression shrinks, the response grows with the size of the mismatch, and the voice is corrected within 130 to 200 ms. What gets through is the error.
4. A motor signal to the auditory cortex exists without any hearing (deaf mice, Harmon 2024). What the signal predicts is learned from experience: mice learn within days to suppress an arbitrary tone tied to their own movement (Schneider 2018), a brainstem nucleus does it within minutes (Singla 2017), and the learning rule is known in cerebellum-like circuits (Bell 1997). In human infants the outcome is known (hearing is needed for babbling; five-month-olds already correct a shifted voice pitch, Belia 2026), the neural measurement is missing.
5. "Recognising my voice" is two different abilities. While speaking, a voice is taken as one's own when it arrives on time and matches closely enough, and this is easy to fool (Zheng 2011; Lind 2014). Recognising a recording as oneself is a memory task on an unfamiliar sound (the recording lacks bone conduction), and people are worse at it than at recognising others (Candini 2014).
6. The heard voice is used. Without it song falls apart within weeks (Nordeen & Nordeen 1992) and speech drifts (Waldstein 1990). The residual error drives learning (Sober & Brainard 2009; Kim 2025; Gadagkar 2016). Deaf infants vocalise less until an implant lets them hear themselves (Fagan 2014).

---

## 1. Telling one's own voice from another's while vocalising

### 1.1 The principle

A copy of the motor command is routed to the sensory pathway, where it meets the sound the movement causes. The idea dates from Sperry (1950) and von Holst & Mittelstaedt (1950) (both listing only; described by Schneider & Mooney 2018 and Crapse & Sommer 2008; identified pathways are reviewed by Poulet & Hedwig 2007). Reviews separate two uses of the words (Straka 2018; Tsunada 2024; Eliades & Wang 2019):

- **Corollary discharge** in the narrow sense: a timing signal from the motor side that gates or scales sensory input. It says "I am vocalising now".
- **Efference copy / forward model**: a signal that carries the expected sensory result. It says "and this is what it should sound like".

The auditory system during vocalisation shows both.

### 1.2 The cricket: one neuron. Grade (a)

- A singing cricket produces chirps of about 100 dB SPL next to its own ears. Its auditory afferents receive presynaptic inhibition and an identified auditory interneuron receives postsynaptic inhibition, in phase with each sound pulse of the song (Poulet & Hedwig 2002).
- The inhibition persists when the wings make no sound and in an isolated nervous system that only "sings" fictively. It is therefore central, from the song motor network, not a response to sound (Poulet & Hedwig 2002, 2003).
- A single interneuron running through several segments delivers both the pre- and the postsynaptic inhibition (Poulet & Hedwig 2006).
- Function shown directly: without the inhibition a loud self-generated sound desensitises the auditory neuron for the quieter sounds that follow; with it, sensitivity between chirps is kept (Poulet & Hedwig 2002, 2003).
- The inhibition is tuned in time (to each pulse) and not to the content of the sound. This is the pure gate.

### 1.3 Bats: muscles plus brainstem. Grade (a)

- Middle-ear muscles: in the little brown bat the muscles "received a message from the vocalization system when the bat vocalized, and contracted synchronously with vocalization". The contraction and relaxation is so brief that the outgoing call is attenuated and the returning echo is not. The acoustic reflex alone would be too slow: its shortest latency was 3 to 4 ms in the muscle and 4 to 8 ms in the cochlear response (Suga & Jen 1975). The classic description is Henson 1965 (listing only).
- Neural attenuation on top: responses of lateral lemniscus neurons to the bat's own call were smaller than to the same sound played back even when the auditory nerve responded equally. Mean attenuation 25 dB (Suga & Schlegel 1972); located in the nucleus of the lateral lemniscus, about 15 dB, synchronised with vocalisation (Suga & Shimozawa 1974).
- Consequence for hearing: the big brown bat's threshold for an echo is 36 dB SPL at 1.0 ms after the call and 8 dB SPL at 6.4 ms (Kick & Simmons 1984). The self-suppression decays within milliseconds and doubles as a gain control for echoes.
- Cortex: frontal-to-auditory information flow dominates before a call and reverses to auditory-to-frontal after an echolocation pulse (García-Rosales 2022). Vocalisation-related changes in midbrain (collicular) neurons: Schuller 1979 (listing only).

### 1.4 Monkeys: single neurons in auditory cortex. Grade (a)

- Squirrel monkey: more than half of the cells that responded to playback of the animal's own call responded weakly or not at all while it called (Müller-Preuss & Ploog 1981).
- Marmoset: 65 to 90% of auditory cortex neurons are suppressed below their spontaneous rate during the animal's own calls. Suppression begins "on average ~200ms" before voice onset and "can be as long as a second before" (Eliades & Wang 2019 review, summarising Eliades & Wang 2003).
- The remaining 10 to 35% are excited, starting after voice onset. They respond to outside sounds about as well as when the animal is silent. The suppressed neurons respond poorly to outside sounds while the animal calls (Eliades & Wang 2003; 2019). So the cortex keeps a channel open to the world, and it is the smaller population.
- Suppression holds during each phrase of a multi-phrase call and is released between phrases (Eliades & Wang 2005).
- Summed over all neurons the net cortical activity during calling is weakly excitatory (Eliades & Wang 2005). This explains why human methods that average many neurons see a reduced response, not silence.
- Subcortical attenuation of 20 to 40 dB (middle ear, brainstem) cannot account for the cortical suppression, and the central nucleus of the inferior colliculus of the squirrel monkey shows no vocal suppression (Eliades & Wang 2019). The cortical effect is added in or near the cortex.
- **What remains.** When the feedback is shifted in frequency, suppression falls. Suppressed neurons are more sensitive to the shift than their passive responses would predict; excited neurons are less affected (Eliades & Wang 2008; 2019). Masking the feedback with noise has the same effect and predicts the Lombard rise in loudness in the next phrases (Eliades & Wang 2012).
- **Two processes in one neuron.** In twitter calls, a phasic suppression is present during each phrase "regardless of frequency tuning (gating)", and a tonic suppression that starts before the call "was selective for vocal frequencies and feedback (prediction)". Only the tonic part correlated with pre-vocal activity in the 200 ms before onset (Tsunada 2024).
- Caveat stated by the authors: marmoset recordings have used a single size of feedback shift, so whether the response is a graded error signal or unspecific suppression added to tuning is not settled in monkeys (Eliades & Wang 2019).

### 1.5 Mice: the circuit. Grade (a) for movement in general, (b) for vocalisation

- Neurons in secondary motor cortex (M2) project directly to auditory cortex. Their synapses are excitatory, but their main effect is suppression through local parvalbumin interneurons (feedforward inhibition) (Nelson 2013). Many of the same deep-layer M2 cells also project to brainstem motor regions, so the copy branches off the command itself (Nelson 2013; Schneider & Mooney 2018).
- Excitatory auditory cortex neurons are suppressed "before and during movement"; silencing or driving the M2 input removes or mimics the effect (Schneider 2014).
- Sounds produced by the animal's own behaviour evoke weaker cortical responses than the same sounds played independently, more so the more the sound is expected (Rummell 2016).
- During courtship vocalising, a vocalisation-specific signal suppresses neurons excited by playback of the calls, emerges before vocal onset and scales with the power of the call. It is distinct from the effects of running, odour and arousal (Harmon 2024).
- Brainstem: neurons of the dorsal cochlear nucleus, the first central station, are "largely unaffected by self-generated sounds while remaining sensitive to external acoustic stimuli". The licking sound is cancelled by non-auditory inputs arriving on mossy fibres (Singla 2017).

### 1.6 Humans. Grade (a) for the effect, (b) for source and timing

- The response of auditory cortex to one's own speech is smaller than to a recording of it (MEG: Curio 2000, Houde 2002; EEG N1: Ford 2001, Heinks-Maldonado 2005; reviews Ford 2010, Whitford 2019). The own-voice response peaks about 100 ms after voice onset and is delayed by 11 ms in the left hemisphere (Curio 2000).
- Single neurons in the human superior temporal gyrus mostly responded differently to speaking and to listening (Creutzfeldt 1989).
- Direct cortical recordings: suppression varies from site to site, with suppressed, unsuppressed and a few enhanced sites (Flinker 2010; Greenlee 2011). In Heschl's gyrus the transient response at voice onset was the same for speaking and playback (Behroozmand 2016). The picture matches the monkey: a mix, not a blanket.
- **Source and timing.** Granger-causal analysis of cortical recordings in eight patients found information flow from ventral speech motor cortex to auditory cortex peaking 70 ms before articulation onset, in five speech tasks, and its strength predicted the degree of auditory suppression (Khalilian-Gourtani 2024). EEG synchrony before speech predicts the later N1 suppression (Ford 2007a). Probe tones presented while a speaker plans an utterance already evoke a reduced N1 (Daliri & Max 2015).
- **Tuning.** Suppression is largest for the unaltered own voice. It is reduced for a pitch-shifted voice or a stranger's voice fed back in real time (Heinks-Maldonado 2005, 2006), shrinks as the shift grows to 200 cents and is "almost completely eliminated" at 400 cents (Behroozmand & Larson 2011). Tones are suppressed too, noise bursts are not (Houde 2002).
- **What the prediction is.** Vowels that fall far from the speaker's own typical production are suppressed less, although the motor commands that made them were available. The prediction looks like the intended sound, not the sound the current command will make (Niziolek 2013). A related result in 99 subjects: the N1 is less suppressed for utterances whose formants deviate most from the preceding utterance (Sitek 2013). Grade (b).
- **What remains.** Separate sites in posterior superior temporal gyrus show suppressed responses to normal feedback and enhanced responses to altered feedback, and the enhanced responses predict the vocal correction (Chang 2013). Across 35 patients the sites with the strongest suppression were the sites most sensitive to delayed feedback (Ozker 2024).
- Brainstem: wave V of the click-evoked brainstem response is reduced during speech and whispering, earlier waves are not (Papanicolaou 1986). One study; grade (b).
- A single agreed number for the size of human speaking-induced suppression was **not found** in the texts read. Indices of the form (listen − speak)/(listen + speak) are used per electrode (Flinker 2010; Ozker 2024).

### 1.7 Songbirds. Grade (a) for motor-to-auditory signals, (b) for the comparison site

- A class of forebrain neurons that innervate the striatum fires the same pattern when the bird sings a note sequence and when it hears it. Disrupting feedback does not change the singing-related firing, so during song the activity is motor: a copy of the command in sensory coordinates (Prather 2008, swamp sparrow). Sensory responses mirror motor activity with an offset of roughly 40 ms (Giret 2014).
- Auditory input to the striatum-projecting cells of the premotor nucleus HVC is gated off during singing: distorted feedback does not perturb their synaptic activity while singing, though many of the same cells respond to sound when the bird is silent (Hamaguchi 2014).
- A separate cell type carries vocal motor signals to the auditory cortex. Killing these cells in juveniles disrupts imitation; in adults it blocks adaptive changes of syllable timing (Roberts 2017).
- In the auditory forebrain of juvenile zebra finches most neurons respond alike to singing and to playback, with song responses leading by a few milliseconds. A subset fires to perturbed song but not to unperturbed song or perturbed playback (Keller & Hahnloser 2009). A ventral arcopallium area that projects to dopamine neurons responds to disruptive feedback only during singing (Mandelblat-Cerf 2014).

### 1.8 Summary

| Question | Answer | Sources |
|---|---|---|
| What is sent | A timing signal (gate) and a prediction of the expected sound | Tsunada 2024; Straka 2018 |
| From where to where | Cricket: song pattern generator to auditory afferents and interneuron. Mouse: M2 to auditory cortex interneurons. Human: ventral speech motor cortex to superior temporal gyrus. Bird: vocal motor neurons to auditory cortex. Also to middle-ear muscles and brainstem | Poulet & Hedwig 2006; Nelson 2013; Khalilian-Gourtani 2024; Roberts 2017; Suga & Jen 1975; Singla 2017 |
| When | Before the sound: about 200 ms on average in marmoset cortex, up to 1 s; peak flow at −70 ms in human cortex; in phase with each pulse in the cricket | Eliades & Wang 2019; Khalilian-Gourtani 2024; Poulet & Hedwig 2002 |
| How strong | Marmoset: 65–90% of neurons below spontaneous rate. Bat brainstem: 15 to 25 dB. Human: reduced, not abolished; size per site varies | Eliades & Wang 2019; Suga & Schlegel 1972; Suga & Shimozawa 1974; Flinker 2010 |
| Tuned or general | Both. Phasic gate untuned; tonic component tuned to the voice; in humans gone at a 400-cent shift | Tsunada 2024; Behroozmand & Larson 2011 |
| What remains | A minority of unsuppressed neurons that still hear the world; in the suppressed ones, heightened sensitivity to mismatch; dedicated mismatch responses | Eliades & Wang 2003, 2008; Chang 2013; Keller & Hahnloser 2009; Audette 2022 |

---

## 2. When feedback does not match the prediction

### 2.1 Pitch, loudness and formant perturbations. Grade (a)

| Perturbation | Response | Latency | Size | Source |
|---|---|---|---|---|
| Pitch shift of ±10 to ±50 cents for 200 ms | Voice pitch moves the opposite way | 130 ms (high voice) to 152 ms (low voice) | 13 to 16 cents; 100% of a 10-cent shift, 37% of a 50-cent shift | Liu & Larson 2007 |
| Pitch shift of 25 to 300 cents | Opposing responses become rarer and "following" responses more common as the shift grows | not in abstract | no systematic change with stimulus size | Burnett 1998 |
| Pitch shift longer than 500 ms | Two responses: an early automatic one, often in the wrong direction when instructed otherwise, and a late voluntary one | not in abstract | | Hain 2000 |
| Loudness shift of ±1, 3, 6 dB | Compensation in 76% of trials | 157 ms mean | 0.75 dB for 1 dB, 0.98 dB for 6 dB | Bauer 2006 |
| First formant shifted within a vowel | Opposite change | under 460 ms | up to 16.3% and 10.6% of the shift | Purcell & Munhall 2006a |
| First formant shifted unexpectedly in words | Opposite change; more activity in bilateral superior temporal cortex | about 136 ms | | Tourville 2008 |
| Marmoset, frequency shift mid-call | Opposite change | about 200 ms | about 0.3 to 0.4 semitones | Eliades & Tsunada 2018 as summarised by Eliades & Wang 2019 |
| Bengalese finch, feedback altered at a syllable | Changes in syllable timing and order | "within tens of milliseconds" | | Sakata & Brainard 2006 |

Three regularities:

- Compensation is partial and its gain falls as the error grows. Small errors are corrected fully, large ones hardly (Liu & Larson 2007). A Bayesian reading is that large errors are less likely to be one's own (Hahnloser & Narula 2017, a model). With 100-cent shifts the brain responds as to its own error; with 400-cent shifts vocal responses are smaller and the neural response looks like a response to an external sound (Korzyukov 2017).
- Auditory cortex is in the loop. Feedback-sensitive neurons predict the correction, and electrical stimulation of auditory cortex changes the voice with a latency of about 40 ms (Eliades & Tsunada 2018; Eliades & Wang 2019).
- If the shift persists, the motor plan itself changes. Speakers learn to produce a different vowel, and the learning generalises to other contexts and vowels (Houde & Jordan 1998). The change outlasts the perturbation (after-effect): formants return to baseline only gradually (Purcell & Munhall 2006b; shifts usually had to exceed 60 Hz to start compensation), and pitch overshoots in the opposite direction when feedback is restored (Jones & Munhall 2000).

Hearing is not the only reference. Speakers adapt to a mechanical load on the jaw on the basis of somatosensory information "wholly separate from the sounds produced" (Tremblay 2003), and when the two senses are put in competition some speakers follow touch and some follow sound (Lametti 2012).

### 2.2 Delayed auditory feedback. Grade (a)

- Hearing one's own voice late makes speech slow and stutter-like (Lee 1950; review Yates 1963, listing only).
- The effect depends on the delay. In 17 normal speakers delays of 25 and 50 ms caused no more dysfluency than no delay; 200 ms caused two to three times more (Stuart 2002).
- In cortical recordings of 15 patients reading aloud with delays of 0, 50, 100 and 200 ms, auditory responses were enhanced in proportion to the delay, across temporal, parietal and frontal sites, and speakers slowed down (Ozker 2022). Superior temporal activation scales with the behavioural effect (Hashimoto & Sakai 2003).
- In the Bengalese finch the most disruptive delays are about one syllable long (Sakata & Brainard 2006). Zebra finches: Cynx & von Rad 2001 (listing only).
- A pitch shift that begins some time after voice onset evokes a larger response during vocalising than during playback; one that begins at voice onset does not (Behroozmand, Liu & Larson 2011). The comparison is sharpest once the voice is under way.

### 2.3 The Lombard effect. Grade (a) as behaviour, (b) for the circuit

- Speakers raise their voice in noise, and equally when their own voice is made quieter in their ears (Lane & Tranel 1971).
- It is found in birds and mammals and may be as old as the amniotes (Brumm & Zollinger 2011). Monkeys: Sinnott 1975 (listing only). Five-year-old children show it (Amazi & Garber 1982).
- Proposed circuit: a subcortical network that cortex can modulate (Luo, Hage & Moss 2018, a review with a proposal). In horseshoe bats the rise appears in the first call after noise onset, "suggesting that no auditory feedback was required", and the rise in amplitude occurred only when the noise band was centred on the dominant frequency of the call (Hage 2013).
- In marmoset auditory cortex, noise that masks the feedback moves activity toward the pattern seen with normal feedback as the animal calls louder, and activity in one phrase predicts the loudness of the next (Eliades & Wang 2012).
- The latency of the human Lombard response was **not found** in what was read.

### 2.4 What comparison is being computed

- The prediction is specific in frequency content and in time. A match gives suppression. A mismatch in pitch (Behroozmand & Larson 2011), in voice identity (Heinks-Maldonado 2005), in timing (Ozker 2022) or by masking (Eliades & Wang 2012) gives less suppression or outright enhancement, graded with the size of the mismatch.
- The output of the comparison is used at two speeds: within 130 to 200 ms to push the voice back, and across repetitions to change the plan.
- The comparison also decides whose sound it is. Small deviations are treated as one's own errors and corrected. Large ones are treated as someone else's sound and left alone (Korzyukov 2017; Burnett 1998; Subramaniam 2018).
- The reference is closer to "what I meant to say" than to "what this exact command produces" (Niziolek 2013).

---

## 3. How the prediction is learned

### 3.1 Human infants: babbling needs hearing. Grade (a)

- Hearing infants establish well-formed syllables within the first 10 months; deaf infants do not (Oller & Eilers 1988). The reason given by a movement-level analysis: auditory feedback is needed to coordinate the larynx with the articulators (Koopmans-van Beinum 2001).
- Before a cochlear implant, infants with profound hearing loss vocalise significantly less often than hearing infants. Soon after implantation they vocalise as often as hearing peers. Crying does not change with hearing (Fagan 2014).
- Repetitive babbling is rare before implantation and at the level of hearing peers four months after activation (Fagan 2015). The earlier the implant, the smaller the delay in babbling onset (Schauwers 2004, 10 children).
- Infants of 12 to 20 weeks change the vowels they produce after short laboratory exposure to adult vowels (Kuhl & Meltzoff 1996).
- Infants of 4 to 6 months, who do not yet babble, prefer listening to vowels with infant vocal properties (Masapollo 2016).

This shows that the map between gesture and sound is built with the infant's own heard voice. It does not show what the auditory cortex does with that voice.

### 3.2 When does the comparison start to work in children

- **5 months.** Infants respond to an upward transposition of the pitch of their own voice by correcting it, at an age when they do not recognise themselves in a mirror (Belia 2026). This is the earliest evidence found that a prediction of the own voice exists and is used. One study; grade (b).
- **Toddlers.** Toddlers did not change their vowels when formant feedback was shifted, while older children and adults did (MacDonald 2012; the exact ages are not in the abstract). Toddlers did compensate for pitch shifts (Scheerer 2020). The authors of the second study conclude that toddlers are more sensitive to pitch than to formants.
- **4 to 30 years.** Vocal response latency, pitch variability and the evoked potentials to altered feedback change with age (Scheerer 2013).
- **12 to 36 years.** The suppression of the N1 during talking relative to listening increases with age in healthy subjects (Mathalon 2019, 103 controls). Suppression is still maturing in adolescence.
- **Infant marmosets.** Until postnatal day 17 the interval from a parent's call to the infant's next call equals the interval between the infant's own spontaneous calls: the infant times itself from a parent's call as it does from its own. After that the two intervals separate. The authors read this as the development of self-monitoring (Takahashi 2016). It is an inference from call timing, with no neural recording; grade (b).
- A measurement of speaking-induced suppression in human infants or young children was **not found**. A study that links the amount of babbling to the growth of suppression was **not found**.

### 3.3 Does suppression depend on experience with one's own sound

Both yes and no, and the split is informative.

**No: a motor signal to the auditory cortex exists without hearing.** In congenitally deaf mice, auditory cortex is modulated by vocalising, the modulation often starts before the call, and it scales with the power of the call. Its magnitude was larger than in hearing mice (Harmon 2024). Mouse ultrasonic calls are innate: deaf mice develop them normally (Hammerschmidt 2012). So for an innate call the pathway and its scaling come without auditory experience. Grade (b), one study.

**Yes: what is suppressed is learned when the sound is arbitrary.**

- Mice ran on a treadmill that produced a tone of fixed frequency at a rate tied to their running, about 2 hours a day. Over the first 5 days suppression during running became progressively more specific to that frequency, by more suppression of that tone and less of others. Tones one octave away were spared, tones half an octave away partly. The change was carried in part by stronger motor-cortical drive onto the auditory interneurons that respond to that tone. After about a week of such experience mice detected other tones better while running (Schneider 2018).
- Mice trained to press a lever that makes a sound show suppression specific to the expected sound, to the exact position in the movement and to that movement. Unexpected sounds recruit otherwise silent "prediction-error" neurons, and when the sound is omitted, activity appears at the time the sound was due (Audette 2022).
- In the dorsal cochlear nucleus, responses to a noise paired with licking "declined over the course of several minutes of pairing (>1000 paired lick-sound presentations)", specifically in the window of the sound (Singla 2017).
- Humans pressing a button that triggers a tone develop suppression of the M100. For a zero delay it does not transfer to other delays; for a 100 ms delay it develops within 300 trials (Aliu 2009). Training with a tone delayed by 100 ms removes the difference in N1 between immediate and delayed tones (Elijah 2016).

**The rule, where it is known.** Cerebellum-like structures (the electrosensory lobe of electric fish, the dorsal cochlear nucleus of mammals). Grade (a) in fish, (b) in the mammalian auditory brainstem.

- A principal cell receives sensory input on its basal dendrites and, through parallel fibres, a rich set of signals related to the motor command. Pairing sensory input with the command leaves behind a response to the command alone that is the "negative image" of the paired sensory response. Added to the real input it cancels the predictable part (Bell 1981; Bell 1997; Bell, Han & Sawtell 2008).
- The plasticity is anti-Hebbian and local to the parallel-fibre synapse: the synapse is depressed when a postsynaptic spike follows the synaptic potential within 60 ms, and it is reversible (Bell 1997). A non-associative potentiation runs in the other direction (Kennedy 2014).
- For this to work the motor copy must be spread out in time. Granule cells turn the brief command into responses that are delayed and varied over the approximately 200 ms that the negative image has to cover (Kennedy 2014).
- The same circuit design and anti-Hebbian plasticity are present in the dorsal cochlear nucleus (Requarth & Sawtell 2011; Singla 2017).

In cortex the corresponding change is stronger motor-driven inhibition of exactly those auditory neurons that respond to the self-made sound (Schneider 2018). The synaptic rule there has been proposed ("coincident motor and auditory activity ... strengthens M2 synapses" onto interneurons, Schneider 2018) but not measured. Grade (c) for the rule in cortex.

### 3.4 Songbirds: sensorimotor learning. Grade (a)

- A bird deafened before it has practised does not develop normal song (Konishi 1965, listing only; stated in Leonardo & Konishi 1999 and Brainard & Doupe 2000a).
- The match between sensory and motor codes (section 1.7) can arise from babbling alone in a model: a Hebbian rule with an eligibility trace, acting while the motor area explores and hears the result, and stabilised by competition between synapses, produces both mirror responses and an inverse model (Hanuschkin 2013). This is a model. The measured 40 ms sensory-motor offset is consistent with it (Giret 2014).

### 3.5 Models: what each assumes

| Model | What it assumes | What is evidence and what is model |
|---|---|---|
| DIVA (Guenther 1995; Guenther 2006; Tourville & Guenther 2011; Kearney & Guenther 2019) | Speech sounds have auditory and somatosensory target regions. A feedforward command runs in parallel with a feedback controller that turns auditory and somatosensory error into corrective commands. All mappings between motor, auditory and somatosensory maps are learned in a babbling phase of pseudo-random movements; corrections are then folded into the feedforward command | Evidence: compensation and adaptation data, imaging of error-related activity (Tourville 2008). Model: the error maps as cell populations, their locations, and the learning rule. Babbling as the source of the maps is an assumption that fits section 3.1 |
| State feedback control (Houde & Nagarajan 2011; Hickok, Houde & Rong 2011; Hickok 2012; FACTS, Parrell 2019) | The brain keeps an internal estimate of vocal-tract state. An efference copy drives a forward model that predicts the next state and the expected feedback. The difference between predicted and actual feedback corrects the estimate through a gain (a Kalman gain); commands are computed from the estimate. Speaking-induced suppression is the prediction being subtracted | Evidence: suppression and its specificity; speech is responsive to feedback yet survives without it for a time. Model: the estimator (an unscented Kalman filter in FACTS), optimal gains. An account of how the forward model is first acquired was not found in the passages read |
| Forward-model learning in general (Jordan & Rumelhart 1992; Wolpert 1995) | A forward model can be learned from one's own actions and their results, and then used to train the controller | Wolpert 1995 gives behavioural evidence for an internal model in arm movement. The learning procedure is a model |
| Predictive processing (Keller & Mrsic-Flogel 2018) | Cortex computes prediction errors in dedicated neurons by comparing top-down predictions (including motor ones) with input | Evidence in auditory cortex: mismatch neurons and expectation signals in mice (Audette 2022), feedback-sensitive neurons in birds and monkeys. The claim that this is the general cortical algorithm is a proposal |
| Reinforcement and curiosity models of babbling (Warlaumont 2013; Moulin-Frier 2014) | Vocal exploration is shaped by reward or by learning progress | Models; they address which sounds get practised, not suppression |

Overviews that compare these models component by component: Parrell & Houde 2019; Parrell, Lammert, Ciccarelli & Quatieri 2019. The first states the puzzle all of them must solve: the speech system "is sensitive to feedback perturbations", yet "sensory feedback does not seem to be critical to speech motor production".

All of these assume a learned map from motor command to expected sound. None of them needs a label that says "mine".

---

## 4. Recognising one's own voice as "mine"

Two abilities have to be kept apart.

### 4.1 Online: agency over the voice while vocalising

- **The comparator account.** The sound is felt as self-made when it matches the prediction that accompanied the command (Feinberg 1978; Ford 2007b). Suppression of the N1 is the physiological sign; the unaltered own voice gives the most suppression, an altered or alien voice less (Heinks-Maldonado 2005, 2006). Grade (a) for the correlation between match and suppression, (b) for suppression as the cause of the feeling.
- **The feeling is easy to move.** When a stranger's voice is fed back in time with a speaker's own words, speakers perceive it as a modified version of their own voice. When the words stop matching the illusion breaks. Their pitch still shifts toward compensation whether or not the illusion holds, "suggesting that auditory feedback from production may be used separately for self-recognition and for vocal motor control" (Zheng 2011).
- When a different word in the speaker's own voice was covertly substituted in real time, two thirds of the exchanges went undetected under good timing, and in 85% of those the speaker accepted the heard word as self-produced (Lind 2014).
- Speakers who vocalise with a baseline-shifted "alien" voice keep responding to brief pitch shifts in it. The authors conclude that the internal representation of one's voice is flexible and that agency is better described as an inference from several cues (Franken 2021; the multi-cue account is Synofzik 2008).
- Agency and control are linked: people with smaller and less variable corrective responses to small pitch shifts gave higher self-agency judgments in a separate memory task (Subramaniam 2018). One study; grade (b).

So online recognition depends first on timing and content agreeing with what was just said, and only loosely on the voice sounding like one's own.

### 4.2 Schizophrenia as evidence about the mechanism. Grade (b)

- Patients show less N1 suppression to their own speech than controls (Ford 2001; review Whitford 2019). The deficit is present before psychosis onset in people at clinical high risk (Mathalon 2019; 84 patients, 71 at risk, 103 controls).
- The suppression is also less precise. In controls the unaltered own voice is suppressed more than a pitch-shifted or alien voice; in hallucinating patients this pattern is absent, and the imprecision correlates with hallucination severity and with misattributing the voice (Heinks-Maldonado 2007).
- Pre-speech synchrony, taken as the forward signal, is weaker in patients, most in those with severe hallucinations (Ford 2007a).
- Patients who hallucinate tend to attribute their own distorted voice to someone else (Johns 2001).
- Blocking NMDA receptors with ketamine in healthy volunteers reduces the suppression about as much as schizophrenia does (Cohen's d = 1.14 against 0.85) (Kort 2017).
- Inner speech also produces suppression of a matching heard phoneme (Whitford 2017), which is the link from speaking to hearing voices.
- The reviewer's own caution: the evidence that reduced suppression relates to the specific symptoms "is currently limited" (Whitford 2019).

What this says about the mechanism: when the prediction is weak or imprecise, self-made sound is processed like sound from outside, and people then judge it to be from outside. It supports the comparison as a basis of "mine". It does not show that it is the only basis.

### 4.3 Offline: recognising a recording as oneself

- A recording sounds wrong to its owner because it lacks the bone-conducted part. The bone-conducted component of one's own voice dominates between 1 and 2 kHz for most phonemes (Reinfeldt 2010). People prefer low-pass-filtered recordings as closer to their live voice, but the transfer function could not be determined (Shuster & Durrant 2003). The classic is Békésy 1949 (abstract; it argues that the middle ear is built to minimise pick-up of the speaker's own body noise). Bone-conduction physiology: Stenfelt & Goode 2005. The early recognition studies are Holzman & Rousey 1966, Rousey & Holzman 1967 and Maurer & Landis 1990 (all listing only, not used for claims).
- In an explicit task people are less accurate with their own recorded voice than with others'; in an implicit same-or-different task they are equally accurate (Candini 2014). Recognising one's recorded voice is worse than recognising one's photograph (Hughes & Nicholson 2010).
- Both pitch and formants carry the recognition. When only frequencies above the third formant are left, own-voice recognition holds up better than recognition of others (Xu 2013).
- Adding bone-conducted vibration to the played voice improves self-other discrimination specifically; self voices are confused more with familiar than with unfamiliar voices (Orepic 2023).
- A right-hemisphere network responds to both own face and own voice (Kaplan 2008; Rosa 2008).
- Recent frameworks treat the own voice as built from auditory, motor, memory, multisensory and self-concept components (Orepic & Pinheiro 2026; development: Pinheiro 2026). These are proposals; grade (c).

### 4.4 Children

- Newborns show more distress to another newborn's recorded cry than to their own (Dondi 1999). This is discrimination, by an unknown cue.
- At 5 and 8 months infants look longer to a peer's vocal sounds than to their own; the authors' reading is that the own voice is already familiar (Legerstee 1998).
- At 5 months infants correct a shifted pitch of their own voice (Belia 2026).
- Children of 4 to 8 years recognise their recorded voice with about 80% accuracy (Strömbergsson 2013).

Online use of the own voice (5 months) comes years before a child can be asked whether a recording is theirs. Nothing found suggests that offline recognition is needed for the online mechanism.

---

## 5. Echoes and the body

### 5.1 The own voice returning late

- **Very short delays are fused.** A copy of a sound arriving a few milliseconds after the original is not heard as a second sound (the precedence effect; Litovsky 1999). Fusion thresholds are 5 to 10 ms for single clicks and reach 15 to 30 ms or more after several repetitions; for long sounds with realistically weaker reflections 15 to 26 ms; reported values range from 2 to 100 ms depending on the sound and the task (Brown 2015).
- **This suppression is itself adaptive.** It builds up over repeated presentations of the same lead-lag pair and breaks down when the pattern changes; both lead and lag must have been present for it to build (Freyman 1991; Brown 2015).
- **It is not there at birth.** Newborns turn toward a single sound source but not toward the leading one of a pair 7 ms apart (Clifton 1981). Correct responses to a 5 ms lead-lag pair appear at about 4 to 5 months (Muir 1989).
- **Longer delays are not fused and not suppressed.** The motor-based suppression is locked to the time the voice is due. A copy at 50 to 200 ms evokes an enhanced cortical response that grows with the delay (Ozker 2022) and disturbs speech most at about 200 ms (Stuart 2002).
- **The expected delay can be relearned** for a simple self-triggered tone: 100 ms within 300 trials (Aliu 2009; Elijah 2016).
- Whether a speaker in a steadily echoing room comes to suppress the echo of the own voice through the motor prediction, as opposed to through precedence, was **not found**. That speakers change loudness and rate with the room has been known since Black 1950 (Crossref record with abstract; the abstract was not read in detail and is not used for a number).

### 5.2 Echolocating bats: a self-made sound whose echo matters

- The bat attenuates its own call by muscle and by brainstem inhibition and has full sensitivity back within milliseconds (section 1.3). The recovery is so fast that it serves as a range-dependent gain control: about 11 dB per halving of range between 17 cm and 1.1 m (Kick & Simmons 1984), 6 to 7 dB per halving in another analysis, matched by the bat lowering its call level (Hartley 1992).
- The echo is not cancelled. Neurons in auditory cortex respond to an echo only when it follows the bat's own pulse at a preferred delay (O'Neill & Suga 1979). In horseshoe bats, midbrain neurons respond to a simulated echo depending on its delay after the bat's own vocalisation, and this delay sensitivity "disappeared completely when the act of vocalization was replaced by an auditory stimulus" that mimicked the call (Metzner 1993). The motor act opens a time window in which the returning sound is interpreted as the result of the call.

For the bat, then, "my call" and "the echo of my call" are distinguished from other sound by their timing relative to the motor command, and the two get different treatment: the first is attenuated, the second is used.

### 5.3 What the body contributes

- **Bone conduction.** Part of one's voice reaches the cochlea through the skull, strongest relative to the airborne part between 1 and 2 kHz (Reinfeldt 2010). The speaker therefore always hears a version of the voice that no one else hears and that no microphone records.
- **Middle-ear muscles.** In people with a perforated eardrum, stapedius activity appears at the lowest vocal intensity the subject can produce, reaches about 50% of maximum at normal effort, and "often started before the vocal sound". The authors propose that it reduces masking by the low frequencies of one's own voice (Borg & Zakrisson 1975). Middle-ear muscles are also activated with other head and neck movements (Salomon & Starr 1963 and Carmel & Starr 1963, both listing only, as cited by Schneider & Mooney 2018; Mukerji 2010).
- The attenuation in decibels that the human stapedius produces during one's own speech, and its lead time in milliseconds, were **not found**. Eliades & Wang 2019 give 20 to 40 dB as what subcortical mechanisms "could account for" across species.
- The medial olivocochlear efferents of the bat showed "no sign of attenuation of self-stimulation" (Suga & Jen 1975).

---

## 6. Hearing oneself as a teacher

The brain uses the heard voice. Cancelling it is only half of the story.

### 6.1 Without self-hearing, learned vocal behaviour decays. Grade (a)

- Adult zebra finches after cochlear removal: song changes gradually, in some birds with no evident change for 6 to 8 weeks; by 16 weeks only 36% of syllables were reproduced accurately (Nordeen & Nordeen 1992). Birds deafened young (81 to 175 days) deteriorate severely; birds of 2 years and older change little in the first 51 weeks and are grossly altered by 100 weeks (Lombardino & Nottebohm 2000).
- Reviews: Brainard & Doupe 2000a; Tschida & Mooney 2012.
- Perturbing feedback without deafening makes adult song deteriorate slowly, with stuttering and with syllables created, deleted and distorted (Leonardo & Konishi 1999).
- The decay is driven, not passive: lesioning the basal ganglia-forebrain pathway prevents the deterioration after deafening (Brainard & Doupe 2000b). Ablating the motor-to-auditory neurons largely prevents the loss of song timing after deafening (Roberts 2017). The system keeps correcting toward a feedback it no longer gets.
- Humans deafened as adults lose precision in consonants, vowels and prosody over the long term (Waldstein 1990; Lane & Webster 1991). In adult cochlear implant users, switching the processor off for 24 hours changes vowel formants, pitch, loudness and airflow, and switching it on moves many of them back toward normal (Svirsky 1992).
- Not every species: mice do not need hearing for normal calls (Hammerschmidt 2012), and deafening studies in monkeys found no large change in call structure (Eliades & Wang 2019; a classic study is Talmage-Riggs 1972, listing only). Self-hearing as a teacher is tied to learned vocalisation. Adult marmosets do adjust their calls with social and acoustic context (Zhao 2019).

### 6.2 The residual error drives learning. Grade (a) behaviourally, (b) for the neural signal

- Adult Bengalese finches wearing headphones that shift the pitch of feedback by 100 cents change their song pitch in the opposite direction over two weeks (about 50 cents in the example shown; on average about 40% of the imposed shift across six experiments) and return slowly when the shift is removed (Sober & Brainard 2009).
- Birds shift the pitch of one syllable to escape a noise burst that is delivered only on some of the natural variants. The small variability of adult song is used as exploration (Tumer & Brainard 2007). The basal ganglia pathway supplies the corrective bias, which is consolidated in the motor pathway within a day (Andalman & Fee 2009).
- Dopamine neurons that project to the basal ganglia are suppressed after a distorted syllable and activated when an expected distortion does not happen, and the size depends on how likely the distortion was (Gadagkar 2016). This is a prediction error on the bird's own sound quality.
- In humans the reduction of speaking-induced suppression at the start of formant adaptation correlates with how much the speaker adapts, is absent when feedback is unaltered, and in some speakers suppression returns when adaptation has reached its plateau (Kim 2025). The size of suppression also correlates with compensation (Sato & Shiller 2018).
- Persistent shifts recalibrate the motor plan and leave after-effects (Houde & Jordan 1998; Jones & Munhall 2000; Purcell & Munhall 2006b).

### 6.3 Infants

- Vocalising is partly motivated by hearing the result: profoundly deaf infants vocalise less, and catch up soon after an implant (Fagan 2014). Repetitive babbling, read as exploration of the gesture-sound relation, appears when the infant can hear itself (Fagan 2015).
- Five-month-olds use the heard voice to correct pitch (Belia 2026).

---

## Candidate mechanisms for a simulated learner

Ordered from best to least established. The learner already has a gesture-to-sound map learned by babbling. That map is the forward model of every theory in section 3.5. What is missing is the place where it is used: as inhibition in the ear, timed by the mouth.

A note on the setup. For this learner the loudspeaker-to-microphone path is its air conduction: it is the normal route by which its voice reaches its ear, with a fixed latency and the colouring of the room. It is not a fault to be engineered away. A brain's forward model predicts what arrives at the ear, including the constant delay of its own body (the electric fish's negative image covers about 200 ms after the command, Kennedy 2014). Only the part of the return that varies (a moved loudspeaker, a different room) is an echo in the sense of section 5.

### 1. A motor-timed inhibitory gate on the ear (corollary discharge)

**Biology.** A branch of the vocal command inhibits auditory neurons from before voice onset until the voice ends. One interneuron in the cricket (Poulet & Hedwig 2006), brainstem inhibition of 15 to 25 dB in bats (Suga & Schlegel 1972; Suga & Shimozawa 1974), M2-driven interneurons in mouse cortex (Nelson 2013; Schneider 2014), phasic untuned suppression in marmoset cortex (Tsunada 2024). Present without hearing in mice (Harmon 2024). Grade (a).

**Smallest form.**
- State: a gate variable g(t) driven by the mouth's motor activity (the same units that drive the synthesiser), low-pass filtered so that it rises with motor preparation and falls when the gesture ends.
- Where: g inhibits the units of the auditory stage that feed word learning and partner detection. It scales or subtracts from their input. It does not touch the cochlea model's output itself, and it does not reach all units: in the marmoset 10 to 35% of neurons stay unsuppressed and keep reporting the outside world (Eliades & Wang 2019).
- How much: partial. Bats 15 to 25 dB; marmoset neurons go below spontaneous rate but still respond to changed feedback. Zero input would be the wrong limit.
- Time constants: onset about 200 ms before voice onset on average in the marmoset, up to 1 s (Eliades & Wang 2019); peak motor-to-auditory flow 70 ms before articulation in humans (Khalilian-Gourtani 2024); released between phrases (Eliades & Wang 2005); in the bat, recovery within milliseconds (Kick & Simmons 1984). For the learner the gate must also cover the loudspeaker latency.
- Learning: none needed for the pathway. This is the one part that biology wires.

**Should emerge.** Less drive from its own voice into word learning and into whatever makes it treat a sound as a partner. Preserved sensitivity right after each utterance, since the gate prevents the adaptation a loud own voice would cause (the cricket result).

**Wrong shortcut.** The present flag is close to this mechanism and differs in three ways that matter: the flag is all-or-none where the gate is graded; the flag removes the sound from learning where the gate leaves a reduced response; the flag is a symbol passed between modules where the gate is inhibition arriving at sensory units and can therefore be overcome by a strong or unexpected input. Muting the microphone while the mouth is active is the same error at the periphery, and it also deafens the learner to the person speaking over it.

**Observation.** Response of auditory units to its own utterance against the response to the same audio played back while the mouth is silent, as an index (listen − speak)/(listen + speak) per unit (Flinker 2010; Ozker 2024). With the gate alone the index is positive and equal for the own voice and for any other sound presented during vocalising (untuned).

### 2. Attenuation at the periphery, and a private channel

**Biology.** Middle-ear muscles contract with vocalising, in humans from the lowest vocal effort and often before the sound (Borg & Zakrisson 1975), in bats synchronously with each call and briefly enough to spare the echo (Suga & Jen 1975). Bone conduction gives the speaker a version of the voice that others do not hear (Reinfeldt 2010). Grade (a) for existence; the human attenuation in dB was not found.

**Smallest form.** A gain reduction on the microphone path, driven by the same motor signal as mechanism 1, weighted to low frequencies (Borg & Zakrisson 1975), partial, released at the end of the gesture. A private channel would be a direct internal copy of the synthesiser's sound to the ear, bypassing the room, which arrives with the motor act. Neither is needed if mechanisms 1 and 3 are in place. The private channel has one honest use: it gives the learner a sound that only it can hear, which is what makes a live own voice differ from a recording for a person.

**Should emerge.** Nothing new beyond mechanism 1; a lower chance that its own voice masks a quiet partner.

**Wrong shortcut.** Using the private channel as the only own-voice input and discarding the microphone during vocalising. Feeding the synthesiser waveform to a subtractor.

**Observation.** Detection of a quiet external sound during its own vocalising, with and without the attenuation.

### 3. A learned negative image of its own voice (tuned prediction)

**Biology.** Motor-related signals come to carry a negative image of the sensory response they are regularly paired with, by anti-Hebbian plasticity at the synapses that deliver the motor copy. Grade (a) in the electrosensory lobe of fish (Bell 1981; Bell 1997; Kennedy 2014), (b) in the mammalian dorsal cochlear nucleus (Singla 2017). In auditory cortex the equivalent is learned, frequency-specific, movement-specific suppression (Schneider 2018; Audette 2022), and the tonic, voice-tuned component in marmosets (Tsunada 2024). Human suppression is specific to the own unaltered voice (Heinks-Maldonado 2005; Behroozmand & Larson 2011). Grade (b) in cortex; the cortical synaptic rule is (c).

**Smallest form.**
- State: for each auditory unit i (a cochlear channel or a feature unit above it) a prediction p_i(t) = Σ_j w_ij · m_j(t − τ_k), summed over motor units j and over a small set of delayed, smeared copies k of the motor activity. The delayed copies are the temporal basis; without them a brief command cannot cancel a response that lasts and arrives late (Kennedy 2014).
- What is subtracted from what, and where: p_i is delivered as inhibition to auditory unit i, so the unit's output is the residual r_i = a_i − p_i (rectified by the unit itself). It happens at the auditory units, in units of firing rate. The reference signal is the motor code. The brain has no copy of its acoustic output, only of its command.
- Learning, local: Δw_ij ∝ m_j(t − τ_k) · r_i. A synapse from a motor copy onto the inhibition of unit i grows when the motor copy was active and the unit still fired, and decays slowly otherwise. This is the anti-Hebbian rule seen from the inhibitory side, with the non-associative term in the other direction (Bell 1997; Kennedy 2014). It stops changing when the residual is zero on average. Presynaptic term, postsynaptic term, nothing else.
- The gesture-to-sound map from babbling already holds these weights in associative form. The faithful step is to let that map's output act on the ear as inhibition and keep learning by the rule above. A second, separately trained canceller would be redundant.
- Time constants from the literature: plasticity window 60 ms after the synaptic potential (Bell 1997); negative image spanning about 200 ms (Kennedy 2014); in mouse cortex specificity grows over 5 days at about 2 hours a day (Schneider 2018); in the cochlear nucleus over minutes and more than 1000 pairings (Singla 2017); in humans within 300 button presses for a tone at a new delay (Aliu 2009). Width of the learned notch in mice: about half an octave (Schneider 2018).

**Should emerge.**
- Early, with untrained weights: its own voice excites the ear fully (apart from the gate), is learned from like any voice, and counts as a partner. This is the infant marmoset before day 17, which times itself from a parent's call as from its own (Takahashi 2016).
- Later: the response to its own voice shrinks, most for the sounds it makes most often, less for rare or badly produced ones (Niziolek 2013).
- The loudspeaker return at its usual latency and colour is part of the image and is cancelled with it. No separate echo handling.
- A mismatch still gets through: a changed room, an added delay of 50 to 200 ms (enhanced response growing with delay, Ozker 2022), a pitch-shifted return, a person speaking at the same time on channels the prediction does not cover.
- After a lasting change (new loudspeaker position) the residual is large at first and shrinks with exposure (Aliu 2009; Elijah 2016).
- Hearing of other sounds during vocalising improves compared with the gate alone, because suppression has become selective (Schneider 2018).

**Wrong shortcut.** An engineered acoustic echo canceller: an adaptive filter on the waveform that uses the loudspeaker signal as reference. It is the same mathematics and the wrong inputs. It works at sample precision on a signal the brain does not have, it removes the own voice before the ear instead of leaving a residual in it, and it does not depend on what the learner has learned about its own gestures. Also wrong: computing the prediction from the synthesiser's actual output; freezing the weights after babbling; making the cancellation complete.

**Observation.**
- The speak-versus-listen index of mechanism 1, followed over development from the gate-only value upward, and now larger for the own unaltered voice than for other sounds.
- The specificity curve: suppression against an imposed pitch shift of 0, 50, 100, 200 and 400 cents. In adults it falls to nearly nothing at 400 cents (Behroozmand & Larson 2011).
- The delay curve: extra delay of 50, 100, 200 ms in the loudspeaker path. Response should grow with delay (Ozker 2022), then fade over a few hundred utterances if the delay stays.
- Omission: with the loudspeaker off, activity or a negative residual at the time the sound was due (Audette 2022).
- The marmoset test: interval from its own utterance to its next utterance against interval from a partner's utterance to its next utterance. Equal early, different later (Takahashi 2016). And whether its own echo still resets its timing.

### 4. The residual as error signal: correct now, relearn slowly

**Biology.** Mismatch between predicted and heard voice produces partial, opposite corrections after 130 to 200 ms (Liu & Larson 2007; Bauer 2006; Tourville 2008; Eliades & Tsunada 2018) and, if it lasts, changes the motor plan (Houde & Jordan 1998; Sober & Brainard 2009). Auditory cortex is causal in the fast loop (Eliades & Tsunada 2018). The size of the cortical mismatch signal tracks learning (Kim 2025); dopamine neurons report it in birds (Gadagkar 2016). Without self-hearing learned vocal behaviour decays (Nordeen & Nordeen 1992; Waldstein 1990). Grade (a) for behaviour, (b) for the neural teaching signal.

**Smallest form.**
- The residual r of mechanism 3 is the signal. It goes three ways: to the forward weights (mechanism 3, which keeps the prediction calibrated), back through the gesture-to-sound map in the inverse direction to nudge the ongoing gesture against the error, and to arousal or salience.
- Gain below one and falling with error size: full correction near 10 cents, 37% at 50 cents (Liu & Larson 2007). A large residual should be treated as someone else's sound, not as an error to fix (Korzyukov 2017). This falls out if the corrective pathway saturates.
- A negative residual (less sound than predicted, as under masking noise or a quiet loudspeaker) raises vocal effort. This is the Lombard effect read as error correction (Lane & Tranel 1971; Eliades & Wang 2012). Biology also has a faster subcortical route that needs no feedback (Hage 2013; Luo 2018), which is not required here.
- Time constants: fast loop 130 to 200 ms; auditory cortex to voice about 40 ms (Eliades & Wang 2019); adaptation over days in birds, reaching about 40% of the shift in two weeks (Sober & Brainard 2009); the number of utterances a human needs to adapt was not found in the abstracts read; decay without feedback over weeks in young adult birds (Nordeen & Nordeen 1992).

**Should emerge.** Stable vowels over long runs although weights elsewhere keep changing. Compensation for a shifted return, with an after-effect when the shift is removed. Louder voice in noise. Drift of the voice if the microphone is cut for a long time.

**Wrong shortcut.** A controller that drives the output to a stored target spectrum. A rule "if noise then louder". Correcting the full error. Using the residual only to cancel and never to learn, which is what a flag or a muted microphone amounts to.

**Observation.** Pitch-shift and formant-shift tests with the published sizes (section 2.1); after-effect on removal; vowel stability with and without the microphone over a long run; voice level against background noise level.

### 5. "Mine" as an inference from the match, not a stored fact

**Biology.** People take a voice as their own when it arrives on time and agrees with what they just did, even when it is a stranger's (Zheng 2011; Lind 2014; Franken 2021). When the prediction is imprecise, own speech is attributed to others (Heinks-Maldonado 2007; Johns 2001). Agency is better described as weighing several cues than as a single comparator output (Synofzik 2008). Recognition of recordings is a separate, weaker ability (Candini 2014; Orepic 2023). Grade (b) for the online part, (c) for any single mechanism of the judgment.

**Smallest form.** No new state. "Mine" is the condition: motor activity present and residual small. "Other" is: residual large, or sound without motor activity. If the learner needs the distinction downstream (to decide whether a sound is a partner's turn), the downstream units should receive the residual of mechanism 3, not the raw ear and not a flag. Then own voice drops out of partner detection to the degree it is predicted.

**Should emerge.** Its own voice and its usual echo stop counting as a partner. A recording of itself played while it is silent counts as a partner, as it does for a person hearing a recording. A stranger's voice substituted in its loudspeaker in time with its gestures is partly accepted, the more so the closer it is to the prediction.

**Wrong shortcut.** A speaker-identity classifier trained to output "self". A stored voiceprint compared with the input. The flag.

**Observation.** Substitution tests in the loudspeaker path: own voice, pitch-shifted own voice, another voice saying the same vowel, the same voice late. Residual and partner-detection response for each.

### What "recognising its own voice" could honestly mean here, and how to measure it

Three things can be claimed, each with its own measurement. None of them is self-awareness, and the report on the learner should not use that word.

1. **Online, physiological.** Its auditory units respond less to its own voice while it vocalises than to the same sound played back while it is silent, the difference is specific to its own unaltered voice, and it was not there at the start. Measure: the speak-versus-listen index over development; the specificity and delay curves. This is what human studies call speaking-induced suppression, and it is the only sense in which adult humans demonstrably "recognise" their voice in real time.
2. **Online, behavioural.** It treats its own voice differently from a partner's: it does not answer itself or its echo, it corrects a small shift in its own voice and ignores a large one. Measure: the marmoset interval test (Takahashi 2016); compensation against shift size (Liu & Larson 2007; Korzyukov 2017). The five-month-old human passes a version of the second (Belia 2026).
3. **Offline.** Played a recording of its own babble while silent, its gesture map is activated more strongly and with a better fit than by another voice making similar sounds: it hears the recording as something it can produce (the mirror responses of Prather 2008 and Giret 2014). Measure: activation and reconstruction error of the gesture map for own recordings against recordings of another synthesiser voice and of a person imitating it. An honest label for a positive result is "familiar and reproducible", not "mine". Humans are poor at the explicit version (Candini 2014), and infants at 5 months attend more to a peer's voice than to their own (Legerstee 1998), which is discrimination by familiarity. If the learner has a private channel (mechanism 2), its own recording will also differ from its live voice, as a person's does.

A control that belongs with all three: the same measurements with the prediction weights reset, to show that the effect is learned and not a property of the gate.

---

## References

Marked as full text, abstract, or listing only, as defined at the top. DOIs are given as resolvable identifiers; where PubMed lists none, the PubMed address is given.

### Corollary discharge: principle and reviews

- Crapse TB, Sommer MA (2008). Corollary discharge across the animal kingdom. Nat Rev Neurosci 9(8):587-600. doi:10.1038/nrn2457. Abstract.
- Eliades SJ, Wang X (2019). Corollary discharge mechanisms during vocal production in marmoset monkeys. Biol Psychiatry Cogn Neurosci Neuroimaging 4(9):805-812. doi:10.1016/j.bpsc.2019.06.008. Full text.
- Poulet JFA, Hedwig B (2007). New insights into corollary discharges mediated by identified neural pathways. Trends Neurosci 30(1):14-21. doi:10.1016/j.tins.2006.11.005. Abstract.
- Schneider DM, Mooney R (2018). How movement modulates hearing. Annu Rev Neurosci 41:553-572. doi:10.1146/annurev-neuro-072116-031215. Full text.
- Sperry RW (1950). Neural basis of the spontaneous optokinetic response produced by visual inversion. J Comp Physiol Psychol 43(6):482-489. doi:10.1037/h0055479. Listing only.
- Straka H, Simmers J, Chagnaud BP (2018). A new perspective on predictive motor signaling. Curr Biol 28(5):R232-R243. doi:10.1016/j.cub.2018.01.033. Abstract.
- von Holst E, Mittelstaedt H (1950). Das Reafferenzprinzip. Naturwissenschaften 37(20):464-476. doi:10.1007/bf00622503. Listing only.

### Crickets

- Poulet JFA, Hedwig B (2002). A corollary discharge maintains auditory sensitivity during sound production. Nature 418(6900):872-876. doi:10.1038/nature00919. Abstract.
- Poulet JFA, Hedwig B (2003). Corollary discharge inhibition of ascending auditory neurons in the stridulating cricket. J Neurosci 23(11):4717-4725. doi:10.1523/JNEUROSCI.23-11-04717.2003. Abstract (PMC page opened).
- Poulet JFA, Hedwig B (2006). The cellular basis of a corollary discharge. Science 311(5760):518-522. doi:10.1126/science.1120847. Abstract.

### Bats

- García-Rosales F, López-Jury L, González-Palomares E, Wetekam J, Cabral-Calderín Y, Kiai A, Kössl M, Hechavarría JC (2022). Echolocation-related reversal of information flow in a cortical vocalization network. Nat Commun 13:3642. doi:10.1038/s41467-022-31230-6. Abstract.
- Hage SR, Jiang T, Berquist SW, Feng J, Metzner W (2013). Ambient noise induces independent shifts in call frequency and amplitude within the Lombard effect in echolocating bats. Proc Natl Acad Sci USA 110(10):4063-4068. doi:10.1073/pnas.1211533110. Abstract.
- Hartley DJ (1992). Stabilization of perceived echo amplitudes in echolocating bats. II. The acoustic behavior of the big brown bat, Eptesicus fuscus, when tracking moving prey. J Acoust Soc Am 91(2):1133-1149. doi:10.1121/1.402640. Abstract.
- Henson OW (1965). The activity and function of the middle-ear muscles in echo-locating bats. J Physiol 180(4):871-887. doi:10.1113/jphysiol.1965.sp007737. Listing only.
- Kick SA, Simmons JA (1984). Automatic gain control in the bat's sonar receiver and the neuroethology of echolocation. J Neurosci 4(11):2725-2737. doi:10.1523/JNEUROSCI.04-11-02725.1984. Abstract.
- Metzner W (1993). An audio-vocal interface in echolocating horseshoe bats. J Neurosci 13(5):1899-1915. doi:10.1523/JNEUROSCI.13-05-01899.1993. Abstract.
- O'Neill WE, Suga N (1979). Target range-sensitive neurons in the auditory cortex of the mustache bat. Science 203(4375):69-73. doi:10.1126/science.758681. Abstract.
- Schuller G (1979). Vocalization influences auditory processing in collicular neurons of the CF-FM-bat, Rhinolophus ferrumequinum. J Comp Physiol A 132(1):39-46. doi:10.1007/bf00617730. Listing only.
- Suga N, Jen PH (1975). Peripheral control of acoustic signals in the auditory system of echolocating bats. J Exp Biol 62(2):277-311. doi:10.1242/jeb.62.2.277. Abstract.
- Suga N, Schlegel P (1972). Neural attenuation of responses to emitted sounds in echolocating bats. Science 177(4043):82-84. doi:10.1126/science.177.4043.82. Abstract. (The PubMed record misprints the title as "rats"; the abstract is about bats.)
- Suga N, Shimozawa T (1974). Site of neural attenuation of responses to self-vocalized sounds in echolocating bats. Science 183(4130):1211-1213. doi:10.1126/science.183.4130.1211. Abstract.

### Monkeys

- Eliades SJ, Tsunada J (2018). Auditory cortical activity drives feedback-dependent vocal control in marmosets. Nat Commun 9:2540. doi:10.1038/s41467-018-04961-8. Abstract; numbers from Eliades & Wang 2019.
- Eliades SJ, Wang X (2003). Sensory-motor interaction in the primate auditory cortex during self-initiated vocalizations. J Neurophysiol 89(4):2194-2207. doi:10.1152/jn.00627.2002. Abstract.
- Eliades SJ, Wang X (2005). Dynamics of auditory-vocal interaction in monkey auditory cortex. Cereb Cortex 15(10):1510-1523. doi:10.1093/cercor/bhi030. Abstract.
- Eliades SJ, Wang X (2008). Neural substrates of vocalization feedback monitoring in primate auditory cortex. Nature 453(7198):1102-1106. doi:10.1038/nature06910. Abstract.
- Eliades SJ, Wang X (2012). Neural correlates of the Lombard effect in primate auditory cortex. J Neurosci 32(31):10737-10748. doi:10.1523/JNEUROSCI.3448-11.2012. Abstract.
- Müller-Preuss P, Ploog D (1981). Inhibition of auditory cortical neurons during phonation. Brain Res 215(1-2):61-76. doi:10.1016/0006-8993(81)90491-1. Abstract.
- Sinnott JM, Stebbins WC, Moody DB (1975). Regulation of voice amplitude by the monkey. J Acoust Soc Am 58(2):412-414. doi:10.1121/1.380685. Listing only.
- Takahashi DY, Fenley AR, Ghazanfar AA (2016). Early development of turn-taking with parents shapes vocal acoustics in infant marmoset monkeys. Philos Trans R Soc B 371(1693):20150370. doi:10.1098/rstb.2015.0370. Full text.
- Talmage-Riggs G, Winter P, Ploog D, Mayer W (1972). Effect of deafening on the vocal behavior of the squirrel monkey (Saimiri sciureus). Folia Primatol 17(5):404-420. doi:10.1159/000155458. Listing only.
- Tsunada J, Wang X, Eliades SJ (2024). Multiple processes of vocal sensory-motor interaction in primate auditory cortex. Nat Commun 15:3093. doi:10.1038/s41467-024-47510-2. Full text.
- Zhao L, Rad BB, Wang X (2019). Long-lasting vocal plasticity in adult marmoset monkeys. Proc R Soc B 286(1905):20190817. doi:10.1098/rspb.2019.0817. Abstract.

### Mice, and cerebellum-like circuits

- Audette NJ, Zhou W, La Chioma A, Schneider DM (2022). Precise movement-based predictions in the mouse auditory cortex. Curr Biol 32(22):4925-4940.e6. doi:10.1016/j.cub.2022.09.064. Full text.
- Bell CC (1981). An efference copy which is modified by reafferent input. Science 214(4519):450-453. doi:10.1126/science.7291985. Abstract.
- Bell CC, Han VZ, Sugawara Y, Grant K (1997). Synaptic plasticity in a cerebellum-like structure depends on temporal order. Nature 387(6630):278-281. doi:10.1038/387278a0. Abstract.
- Bell CC, Han V, Sawtell NB (2008). Cerebellum-like structures and their implications for cerebellar function. Annu Rev Neurosci 31:1-24. doi:10.1146/annurev.neuro.30.051606.094225. Abstract.
- Hammerschmidt K, Reisinger E, Westekemper K, Ehrenreich L, Strenzke N, Fischer J (2012). Mice do not require auditory input for the normal development of their ultrasonic vocalizations. BMC Neurosci 13:40. doi:10.1186/1471-2202-13-40. Abstract.
- Harmon TC, Madlon-Kay S, Pearson J, Mooney R (2024). Vocalization modulates the mouse auditory cortex even in the absence of hearing. Cell Rep 43(8):114611. doi:10.1016/j.celrep.2024.114611. Full text.
- Kennedy A, Wayne G, Kaifosh P, Alviña K, Abbott LF, Sawtell NB (2014). A temporal basis for predicting the sensory consequences of motor commands in an electric fish. Nat Neurosci 17(3):416-422. doi:10.1038/nn.3650. Full text.
- Nelson A, Schneider DM, Takatoh J, Sakurai K, Wang F, Mooney R (2013). A circuit for motor cortical modulation of auditory cortical activity. J Neurosci 33(36):14342-14353. doi:10.1523/JNEUROSCI.2275-13.2013. Abstract.
- Requarth T, Sawtell NB (2011). Neural mechanisms for filtering self-generated sensory signals in cerebellum-like circuits. Curr Opin Neurobiol 21(4):602-608. doi:10.1016/j.conb.2011.05.031. Abstract.
- Rummell BP, Klee JL, Sigurdsson T (2016). Attenuation of responses to self-generated sounds in auditory cortical neurons. J Neurosci 36(47):12010-12026. doi:10.1523/JNEUROSCI.1564-16.2016. Abstract.
- Schneider DM, Nelson A, Mooney R (2014). A synaptic and circuit basis for corollary discharge in the auditory cortex. Nature 513(7517):189-194. doi:10.1038/nature13724. Abstract.
- Schneider DM, Sundararajan J, Mooney R (2018). A cortical filter that learns to suppress the acoustic consequences of movement. Nature 561(7723):391-395. doi:10.1038/s41586-018-0520-5. Full text.
- Singla S, Dempsey C, Warren R, Enikolopov AG, Sawtell NB (2017). A cerebellum-like circuit in the auditory system cancels responses to self-generated sounds. Nat Neurosci 20(7):943-950. doi:10.1038/nn.4567. Full text.

### Humans: suppression, source, specificity

- Aliu SO, Houde JF, Nagarajan SS (2009). Motor-induced suppression of the auditory cortex. J Cogn Neurosci 21(4):791-802. doi:10.1162/jocn.2009.21055. Abstract.
- Behroozmand R, Larson CR (2011). Error-dependent modulation of speech-induced auditory suppression for pitch-shifted voice feedback. BMC Neurosci 12:54. doi:10.1186/1471-2202-12-54. Abstract.
- Behroozmand R, Liu H, Larson CR (2011). Time-dependent neural processing of auditory feedback during voice pitch error detection. J Cogn Neurosci 23(5):1205-1217. doi:10.1162/jocn.2010.21447. Abstract.
- Behroozmand R, Oya H, Nourski KV, Kawasaki H, Larson CR, Brugge JF, Howard MA, Greenlee JD (2016). Neural correlates of vocal production and motor control in human Heschl's gyrus. J Neurosci 36(7):2302-2315. doi:10.1523/JNEUROSCI.3305-14.2016. Abstract.
- Chang EF, Niziolek CA, Knight RT, Nagarajan SS, Houde JF (2013). Human cortical sensorimotor network underlying feedback control of vocal pitch. Proc Natl Acad Sci USA 110(7):2653-2658. doi:10.1073/pnas.1216827110. Abstract.
- Creutzfeldt O, Ojemann G, Lettich E (1989). Neuronal activity in the human lateral temporal lobe. II. Responses to the subjects own voice. Exp Brain Res 77(3):476-489. doi:10.1007/BF00249601. Abstract.
- Curio G, Neuloh G, Numminen J, Jousmäki V, Hari R (2000). Speaking modifies voice-evoked activity in the human auditory cortex. Hum Brain Mapp 9(4):183-191. doi:10.1002/(sici)1097-0193(200004)9:4<183::aid-hbm1>3.0.co;2-z. Abstract (PMC page opened).
- Daliri A, Max L (2015). Modulation of auditory processing during speech movement planning is limited in adults who stutter. Brain Lang 143:59-68. doi:10.1016/j.bandl.2015.03.002. Abstract.
- Elijah RB, Le Pelley ME, Whitford TJ (2016). Modifying temporal expectations: changing cortical responsivity to delayed self-initiated sensations with training. Biol Psychol 120:88-95. doi:10.1016/j.biopsycho.2016.09.001. Abstract.
- Flinker A, Chang EF, Kirsch HE, Barbaro NM, Crone NE, Knight RT (2010). Single-trial speech suppression of auditory cortex activity in humans. J Neurosci 30(49):16643-16650. doi:10.1523/JNEUROSCI.1809-10.2010. Abstract (PMC page opened for the index definition).
- Ford JM, Roach BJ, Mathalon DH (2010). Assessing corollary discharge in humans using noninvasive neurophysiological methods. Nat Protoc 5(6):1160-1168. doi:10.1038/nprot.2010.67. Abstract.
- Greenlee JD, Jackson AW, Chen F, Larson CR, Oya H, Kawasaki H, Chen H, Howard MA (2011). Human auditory cortical activation during self-vocalization. PLoS One 6(3):e14744. doi:10.1371/journal.pone.0014744. Abstract.
- Heinks-Maldonado TH, Mathalon DH, Gray M, Ford JM (2005). Fine-tuning of auditory cortex during speech production. Psychophysiology 42(2):180-190. doi:10.1111/j.1469-8986.2005.00272.x. Abstract.
- Heinks-Maldonado TH, Nagarajan SS, Houde JF (2006). Magnetoencephalographic evidence for a precise forward model in speech production. Neuroreport 17(13):1375-1379. doi:10.1097/01.wnr.0000233102.43526.e9. Abstract.
- Houde JF, Nagarajan SS, Sekihara K, Merzenich MM (2002). Modulation of the auditory cortex during speech: an MEG study. J Cogn Neurosci 14(8):1125-1138. doi:10.1162/089892902760807140. Abstract.
- Khalilian-Gourtani A, Wang R, Chen X, Yu L, Dugan P, Friedman D, Doyle W, Devinsky O, Wang Y, Flinker A (2024). A corollary discharge circuit in human speech. Proc Natl Acad Sci USA 121(50):e2404121121. doi:10.1073/pnas.2404121121. Full text.
- Kim KS, Hinkley LB, Brent K, Gaines JL, Pongos AL, Gupta S, Dale CL, Nagarajan SS, Houde JF (2025). Neurophysiological evidence of sensory prediction errors driving speech sensorimotor adaptation. J Neurosci 45(27). doi:10.1523/JNEUROSCI.2084-24.2025. Abstract.
- Niziolek CA, Nagarajan SS, Houde JF (2013). What does motor efference copy represent? Evidence from speech production. J Neurosci 33(41):16110-16116. doi:10.1523/JNEUROSCI.2137-13.2013. Abstract.
- Ozker M, Doyle W, Devinsky O, Flinker A (2022). A cortical network processes auditory error signals during human speech production to maintain fluency. PLoS Biol 20(2):e3001493. doi:10.1371/journal.pbio.3001493. Full text.
- Ozker M, Yu L, Dugan P, Doyle W, Friedman D, Devinsky O, Flinker A (2024). Speech-induced suppression and vocal feedback sensitivity in human cortex. eLife 13. doi:10.7554/eLife.94198. Full text.
- Papanicolaou AC, Raz N, Loring DW, Eisenberg HM (1986). Brain stem evoked response suppression during speech production. Brain Lang 27(1):50-55. doi:10.1016/0093-934x(86)90004-0. Abstract.
- Sato M, Shiller DM (2018). Auditory prediction during speaking and listening. Brain Lang 187:92-103. doi:10.1016/j.bandl.2018.01.008. Abstract.
- Sitek KR, Mathalon DH, Roach BJ, Houde JF, Niziolek CA, Ford JM (2013). Auditory cortex processes variation in our own speech. PLoS One 8(12):e82925. doi:10.1371/journal.pone.0082925. Abstract.

### Middle ear and bone conduction

- Békésy G von (1949). The structure of the middle ear and the hearing of one's own voice by bone conduction. J Acoust Soc Am 21(3):217-232. doi:10.1121/1.1906501. Abstract (Crossref).
- Borg E, Zakrisson JE (1975). The activity of the stapedius muscle in man during vocalization. Acta Otolaryngol 79(5-6):325-333. doi:10.3109/00016487509124694. Abstract.
- Carmel PW, Starr A (1963). Acoustic and nonacoustic factors modifying middle-ear muscle activity in waking cats. J Neurophysiol 26:598-616. doi:10.1152/jn.1963.26.4.598. Listing only.
- Mukerji S, Windsor AM, Lee DJ (2010). Auditory brainstem circuits that mediate the middle ear muscle reflex. Trends Amplif 14(3):170-191. doi:10.1177/1084713810381771. Full text.
- Reinfeldt S, Östli P, Håkansson B, Stenfelt S (2010). Hearing one's own voice during phoneme vocalization: transmission by air and bone conduction. J Acoust Soc Am 128(2):751-762. doi:10.1121/1.3458855. Abstract.
- Salomon G, Starr A (1963). Electromyography of middle ear muscles in man during motor activities. Acta Neurol Scand 39(2):161-168. doi:10.1111/j.1600-0404.1963.tb05317.x. Listing only.
- Shuster LI, Durrant JD (2003). Toward a better understanding of the perception of self-produced speech. J Commun Disord 36(1):1-11. doi:10.1016/s0021-9924(02)00132-6. Abstract.
- Stenfelt S, Goode RL (2005). Bone-conducted sound: physiological and clinical aspects. Otol Neurotol 26(6):1245-1261. doi:10.1097/01.mao.0000187236.10842.d5. Abstract.

### Altered feedback, delay, Lombard

- Amazi DK, Garber SR (1982). The Lombard sign as a function of age and task. J Speech Hear Res 25(4):581-585. doi:10.1044/jshr.2504.581. Abstract.
- Bauer JJ, Mittal J, Larson CR, Hain TC (2006). Vocal responses to unanticipated perturbations in voice loudness feedback: an automatic mechanism for stabilizing voice amplitude. J Acoust Soc Am 119(4):2363-2371. doi:10.1121/1.2173513. Abstract.
- Brumm H, Zollinger SA (2011). The evolution of the Lombard effect: 100 years of psychoacoustic research. Behaviour 148(11-13):1173-1198. doi:10.1163/000579511x605759. Abstract (Crossref).
- Burnett TA, Freedland MB, Larson CR, Hain TC (1998). Voice F0 responses to manipulations in pitch feedback. J Acoust Soc Am 103(6):3153-3161. doi:10.1121/1.423073. Abstract.
- Cynx J, von Rad U (2001). Immediate and transitory effects of delayed auditory feedback on bird song production. Anim Behav 62(2):305-312. doi:10.1006/anbe.2001.1744. Listing only.
- Hahnloser RHR, Narula G (2017). A Bayesian account of vocal adaptation to pitch-shifted auditory feedback. PLoS One 12(1):e0169795. doi:10.1371/journal.pone.0169795. Abstract.
- Hain TC, Burnett TA, Kiran S, Larson CR, Singh S, Kenney MK (2000). Instructing subjects to make a voluntary response reveals the presence of two components to the audio-vocal reflex. Exp Brain Res 130(2):133-141. doi:10.1007/s002219900237. Abstract.
- Hashimoto Y, Sakai KL (2003). Brain activations during conscious self-monitoring of speech production with delayed auditory feedback: an fMRI study. Hum Brain Mapp 20(1):22-28. doi:10.1002/hbm.10119. Abstract.
- Houde JF, Jordan MI (1998). Sensorimotor adaptation in speech production. Science 279(5354):1213-1216. doi:10.1126/science.279.5354.1213. Abstract.
- Jones JA, Munhall KG (2000). Perceptual calibration of F0 production: evidence from feedback perturbation. J Acoust Soc Am 108(3):1246-1251. doi:10.1121/1.1288414. Abstract.
- Korzyukov O, Bronder A, Lee Y, Patel S, Larson CR (2017). Bioelectrical brain effects of one's own voice identification in pitch of voice auditory feedback. Neuropsychologia 101:106-114. doi:10.1016/j.neuropsychologia.2017.04.035. Abstract.
- Lametti DR, Nasir SM, Ostry DJ (2012). Sensory preference in speech production revealed by simultaneous alteration of auditory and somatosensory feedback. J Neurosci 32(27):9351-9358. doi:10.1523/JNEUROSCI.0404-12.2012. Abstract.
- Lane H, Tranel B (1971). The Lombard sign and the role of hearing in speech. J Speech Hear Res 14(4):677-709. doi:10.1044/jshr.1404.677. Abstract (Crossref).
- Lee BS (1950). Effects of delayed speech feedback. J Acoust Soc Am 22(6):824-826. doi:10.1121/1.1906696. Abstract (Crossref).
- Liu H, Larson CR (2007). Effects of perturbation magnitude and voice F0 level on the pitch-shift reflex. J Acoust Soc Am 122(6):3671-3677. doi:10.1121/1.2800254. Abstract.
- Luo J, Hage SR, Moss CF (2018). The Lombard effect: from acoustics to neural mechanisms. Trends Neurosci 41(12):938-949. doi:10.1016/j.tins.2018.07.011. Abstract.
- Purcell DW, Munhall KG (2006a). Compensation following real-time manipulation of formants in isolated vowels. J Acoust Soc Am 119(4):2288-2297. doi:10.1121/1.2173514. Abstract.
- Purcell DW, Munhall KG (2006b). Adaptive control of vowel formant frequency: evidence from real-time formant manipulation. J Acoust Soc Am 120(2):966-977. doi:10.1121/1.2217714. Abstract.
- Sakata JT, Brainard MS (2006). Real-time contributions of auditory feedback to avian vocal motor control. J Neurosci 26(38):9619-9628. doi:10.1523/JNEUROSCI.2027-06.2006. Abstract.
- Stuart A, Kalinowski J, Rastatter MP, Lynch K (2002). Effect of delayed auditory feedback on normal speakers at two speech rates. J Acoust Soc Am 111(5):2237-2241. doi:10.1121/1.1466868. Abstract.
- Tourville JA, Reilly KJ, Guenther FH (2008). Neural mechanisms underlying auditory feedback control of speech. Neuroimage 39(3):1429-1443. doi:10.1016/j.neuroimage.2007.09.054. Abstract.
- Tremblay S, Shiller DM, Ostry DJ (2003). Somatosensory basis of speech production. Nature 423(6942):866-869. doi:10.1038/nature01710. Abstract.
- Yates AJ (1963). Delayed auditory feedback. Psychol Bull 60:213-232. doi:10.1037/h0044155. Listing only.

### Learning the prediction: infants, children, models

- Belia M, Fabre F, Borel C, Aucouturier JJ, Faivre N, Goupil L (2026). Infants respond to alterations in their own voice months before they recognize themselves in the mirror. Curr Biol (in press at the time of reading; no volume in the PubMed record). doi:10.1016/j.cub.2026.09.089. Abstract.
- Fagan MK (2014). Frequency of vocalization before and after cochlear implantation: dynamic effect of auditory feedback on infant behavior. J Exp Child Psychol 126:328-338. doi:10.1016/j.jecp.2014.05.005. Abstract.
- Fagan MK (2015). Why repetition? Repetitive babbling, auditory feedback, and cochlear implantation. J Exp Child Psychol 137:125-136. doi:10.1016/j.jecp.2015.04.005. Abstract.
- Giret N, Kornfeld J, Ganguli S, Hahnloser RHR (2014). Evidence for a causal inverse model in an avian cortico-basal ganglia circuit. Proc Natl Acad Sci USA 111(16):6063-6068. doi:10.1073/pnas.1317087111. Abstract.
- Guenther FH (1995). Speech sound acquisition, coarticulation, and rate effects in a neural network model of speech production. Psychol Rev 102(3):594-621. doi:10.1037/0033-295x.102.3.594. Abstract.
- Guenther FH, Ghosh SS, Tourville JA (2006). Neural modeling and imaging of the cortical interactions underlying syllable production. Brain Lang 96(3):280-301. doi:10.1016/j.bandl.2005.06.001. Abstract.
- Hanuschkin A, Ganguli S, Hahnloser RHR (2013). A Hebbian learning rule gives rise to mirror neurons and links them to control theoretic inverse models. Front Neural Circuits 7:106. doi:10.3389/fncir.2013.00106. Full text.
- Hickok G (2012). Computational neuroanatomy of speech production. Nat Rev Neurosci 13(2):135-145. doi:10.1038/nrn3158. Abstract.
- Hickok G, Houde J, Rong F (2011). Sensorimotor integration in speech processing: computational basis and neural organization. Neuron 69(3):407-422. doi:10.1016/j.neuron.2011.01.019. Abstract.
- Houde JF, Nagarajan SS (2011). Speech production as state feedback control. Front Hum Neurosci 5:82. doi:10.3389/fnhum.2011.00082. Full text.
- Jordan MI, Rumelhart DE (1992). Forward models: supervised learning with a distal teacher. Cogn Sci 16(3):307-354. doi:10.1207/s15516709cog1603_1. Abstract (Crossref).
- Kearney E, Guenther FH (2019). Articulating: the neural mechanisms of speech production. Lang Cogn Neurosci 34(9):1214-1229. doi:10.1080/23273798.2019.1589541. Abstract.
- Keller GB, Mrsic-Flogel TD (2018). Predictive processing: a canonical cortical computation. Neuron 100(2):424-435. doi:10.1016/j.neuron.2018.10.003. Abstract.
- Koopmans-van Beinum FJ, Clement CJ, van den Dikkenberg-Pot I (2001). Babbling and the lack of auditory speech perception: a matter of coordination? Dev Sci 4(1):61-70. doi:10.1111/1467-7687.00149. Abstract (Crossref).
- Kuhl PK, Meltzoff AN (1996). Infant vocalizations in response to speech: vocal imitation and developmental change. J Acoust Soc Am 100(4):2425-2438. doi:10.1121/1.417951. Abstract.
- MacDonald EN, Johnson EK, Forsythe J, Plante P, Munhall KG (2012). Children's development of self-regulation in speech production. Curr Biol 22(2):113-117. doi:10.1016/j.cub.2011.11.052. Abstract.
- Masapollo M, Polka L, Ménard L (2016). When infants talk, infants listen: pre-babbling infants prefer listening to speech with infant vocal properties. Dev Sci 19(2):318-328. doi:10.1111/desc.12298. Abstract.
- Moulin-Frier C, Nguyen SM, Oudeyer PY (2014, online 2013). Self-organization of early vocal development in infants and machines: the role of intrinsic motivation. Front Psychol 4:1006. doi:10.3389/fpsyg.2013.01006. Abstract.
- Oller DK, Eilers RE (1988). The role of audition in infant babbling. Child Dev 59(2):441-449. https://pubmed.ncbi.nlm.nih.gov/3359864/. Abstract.
- Parrell B, Houde J (2019). Modeling the role of sensory feedback in speech motor control and learning. J Speech Lang Hear Res 62(8S):2963-2985. doi:10.1044/2019_JSLHR-S-CSMC7-18-0127. Abstract.
- Parrell B, Lammert AC, Ciccarelli G, Quatieri TF (2019). Current models of speech motor control: a control-theoretic overview of architectures and properties. J Acoust Soc Am 145(3):1456. doi:10.1121/1.5092807. Abstract.
- Parrell B, Ramanarayanan V, Nagarajan S, Houde J (2019). The FACTS model of speech motor control: fusing state estimation and task-based control. PLoS Comput Biol 15(9):e1007321. doi:10.1371/journal.pcbi.1007321. Full text.
- Schauwers K, Gillis S, Daemers K, De Beukelaer C, Govaerts PJ (2004). Cochlear implantation between 5 and 20 months of age: the onset of babbling and the audiologic outcome. Otol Neurotol 25(3):263-270. doi:10.1097/00129492-200405000-00011. Abstract.
- Scheerer NE, Jacobson DS, Jones JA (2020). Sensorimotor control of vocal production in early childhood. J Exp Psychol Gen 149(6):1071-1077. doi:10.1037/xge0000706. Abstract.
- Scheerer NE, Liu H, Jones JA (2013). The developmental trajectory of vocal and event-related potential responses to frequency-altered auditory feedback. Eur J Neurosci 38(8):3189-3200. doi:10.1111/ejn.12301. Abstract.
- Tourville JA, Guenther FH (2011). The DIVA model: a neural theory of speech acquisition and production. Lang Cogn Process 26(7):952-981. doi:10.1080/01690960903498424. Full text.
- Warlaumont AS, Westermann G, Buder EH, Oller DK (2013). Prespeech motor learning in a neural network using reinforcement. Neural Netw 38:64-75. doi:10.1016/j.neunet.2012.11.012. Abstract.
- Wolpert DM, Ghahramani Z, Jordan MI (1995). An internal model for sensorimotor integration. Science 269(5232):1880-1882. doi:10.1126/science.7569931. Abstract.

### Songbirds

- Andalman AS, Fee MS (2009). A basal ganglia-forebrain circuit in the songbird biases motor output to avoid vocal errors. Proc Natl Acad Sci USA 106(30):12518-12523. doi:10.1073/pnas.0903214106. Abstract.
- Brainard MS, Doupe AJ (2000a). Auditory feedback in learning and maintenance of vocal behaviour. Nat Rev Neurosci 1(1):31-40. doi:10.1038/35036205. Abstract.
- Brainard MS, Doupe AJ (2000b). Interruption of a basal ganglia-forebrain circuit prevents plasticity of learned vocalizations. Nature 404(6779):762-766. doi:10.1038/35008083. Abstract.
- Gadagkar V, Puzerey PA, Chen R, Baird-Daniel E, Farhang AR, Goldberg JH (2016). Dopamine neurons encode performance error in singing birds. Science 354(6317):1278-1282. doi:10.1126/science.aah6837. Abstract.
- Hamaguchi K, Tschida KA, Yoon I, Donald BR, Mooney R (2014). Auditory synapses to song premotor neurons are gated off during vocalization in zebra finches. eLife 3:e01833. doi:10.7554/eLife.01833. Abstract.
- Keller GB, Hahnloser RHR (2009). Neural processing of auditory feedback during vocal practice in a songbird. Nature 457(7226):187-190. doi:10.1038/nature07467. Abstract.
- Konishi M (1965). The role of auditory feedback in the control of vocalization in the white-crowned sparrow. Z Tierpsychol 22(7):770-783. https://pubmed.ncbi.nlm.nih.gov/5874921/. Listing only.
- Leonardo A, Konishi M (1999). Decrystallization of adult birdsong by perturbation of auditory feedback. Nature 399(6735):466-470. doi:10.1038/20933. Abstract.
- Lombardino AJ, Nottebohm F (2000). Age at deafening affects the stability of learned song in adult male zebra finches. J Neurosci 20(13):5054-5064. doi:10.1523/JNEUROSCI.20-13-05054.2000. Abstract.
- Mandelblat-Cerf Y, Las L, Denisenko N, Fee MS (2014). A role for descending auditory cortical projections in songbird vocal learning. eLife 3:e02152. doi:10.7554/eLife.02152. Abstract.
- Nordeen KW, Nordeen EJ (1992). Auditory feedback is necessary for the maintenance of stereotyped song in adult zebra finches. Behav Neural Biol 57(1):58-66. doi:10.1016/0163-1047(92)90757-u. Abstract.
- Prather JF, Peters S, Nowicki S, Mooney R (2008). Precise auditory-vocal mirroring in neurons for learned vocal communication. Nature 451(7176):305-310. doi:10.1038/nature06492. Abstract.
- Roberts TF, Hisey E, Tanaka M, Kearney MG, Chattree G, Yang CF, Shah NM, Mooney R (2017). Identification of a motor-to-auditory pathway important for vocal learning. Nat Neurosci 20(7):978-986. doi:10.1038/nn.4563. Abstract.
- Sober SJ, Brainard MS (2009). Adult birdsong is actively maintained by error correction. Nat Neurosci 12(7):927-931. doi:10.1038/nn.2336. Full text.
- Tschida K, Mooney R (2012). The role of auditory feedback in vocal learning and maintenance. Curr Opin Neurobiol 22(2):320-327. doi:10.1016/j.conb.2011.11.006. Abstract.
- Tumer EC, Brainard MS (2007). Performance variability enables adaptive plasticity of 'crystallized' adult birdsong. Nature 450(7173):1240-1244. doi:10.1038/nature06390. Abstract.

### Loss of hearing in adult humans

- Lane H, Webster JW (1991). Speech deterioration in postlingually deafened adults. J Acoust Soc Am 89(2):859-866. doi:10.1121/1.1894647. Abstract.
- Svirsky MA, Lane H, Perkell JS, Wozniak J (1992). Effects of short-term auditory deprivation on speech production in adult cochlear implant users. J Acoust Soc Am 92(3):1284-1300. doi:10.1121/1.403923. Abstract.
- Waldstein RS (1990). Effects of postlingual deafness on speech production: implications for the role of auditory feedback. J Acoust Soc Am 88(5):2099-2114. doi:10.1121/1.400107. Abstract.

### Own-voice recognition and agency

- Candini M, Zamagni E, Nuzzo A, Ruotolo F, Iachini T, Frassinetti F (2014). Who is speaking? Implicit and explicit self and other voice recognition. Brain Cogn 92C:112-117. doi:10.1016/j.bandc.2014.10.001. Abstract.
- Dondi M, Simion F, Caltran G (1999). Can newborns discriminate between their own cry and the cry of another newborn infant? Dev Psychol 35(2):418-426. doi:10.1037//0012-1649.35.2.418. Abstract.
- Franken MK, Hartsuiker RJ, Johansson P, Hall L, Lind A (2021). Speaking with an alien voice: flexible sense of agency during vocal production. J Exp Psychol Hum Percept Perform 47(4):479-494. doi:10.1037/xhp0000799. Abstract.
- Holzman PS, Rousey C (1966). The voice as a percept. J Pers Soc Psychol 4(1):79-86. doi:10.1037/h0023518. Listing only.
- Hughes SM, Nicholson SE (2010). The processing of auditory and visual recognition of self-stimuli. Conscious Cogn 19(4):1124-1134. doi:10.1016/j.concog.2010.03.001. Abstract.
- Kaplan JT, Aziz-Zadeh L, Uddin LQ, Iacoboni M (2008). The self across the senses: an fMRI study of self-face and self-voice recognition. Soc Cogn Affect Neurosci 3(3):218-223. doi:10.1093/scan/nsn014. Abstract.
- Legerstee M, Anderson D, Schaffer A (1998). Five- and eight-month-old infants recognize their faces and voices as familiar and social stimuli. Child Dev 69(1):37-50. https://pubmed.ncbi.nlm.nih.gov/9499555/. Abstract.
- Lind A, Hall L, Breidegard B, Balkenius C, Johansson P (2014). Speakers' acceptance of real-time speech exchange indicates that we use auditory feedback to specify the meaning of what we say. Psychol Sci 25(6):1198-1205. doi:10.1177/0956797614529797. Abstract.
- Maurer D, Landis T (1990). Role of bone conduction in the self-perception of speech. Folia Phoniatr 42(5):226-229. doi:10.1159/000266070. Listing only.
- Orepic P, Kannape OA, Faivre N, Blanke O (2023). Bone conduction facilitates self-other voice discrimination. R Soc Open Sci 10(2):221561. doi:10.1098/rsos.221561. Abstract.
- Orepic P, Pinheiro AP (2026). From voice to self: an integrative framework on self-voice processing. Perspect Psychol Sci 21(5):455-487. doi:10.1177/17456916261422585. Abstract.
- Pinheiro AP (2026). The developing vocal self. Trends Cogn Sci 30(8):676-679. doi:10.1016/j.tics.2026.06.005. Abstract.
- Rosa C, Lassonde M, Pinard C, Keenan JP, Belin P (2008). Investigations of hemispheric specialization of self-voice recognition. Brain Cogn 68(2):204-214. doi:10.1016/j.bandc.2008.04.007. Abstract.
- Rousey C, Holzman PS (1967). Recognition of one's own voice. J Pers Soc Psychol 6(4):464-466. doi:10.1037/h0024837. Listing only.
- Strömbergsson S (2013). Children's recognition of their own recorded voice: influence of age and phonological impairment. Clin Linguist Phon 27(1):33-45. doi:10.3109/02699206.2012.735744. Abstract.
- Subramaniam K, Kothare H, Mizuiri D, Nagarajan SS, Houde JF (2018). Reality monitoring and feedback control of speech production are related through self-agency. Front Hum Neurosci 12:82. doi:10.3389/fnhum.2018.00082. Abstract.
- Synofzik M, Vosgerau G, Newen A (2008). Beyond the comparator model: a multifactorial two-step account of agency. Conscious Cogn 17(1):219-239. doi:10.1016/j.concog.2007.03.010. Abstract.
- Xu M, Homae F, Hashimoto R, Hagiwara H (2013). Acoustic cues for the recognition of self-voice and other-voice. Front Psychol 4:735. doi:10.3389/fpsyg.2013.00735. Abstract.
- Zheng ZZ, MacDonald EN, Munhall KG, Johnsrude IS (2011). Perceiving a stranger's voice as being one's own: a 'rubber voice' illusion? PLoS One 6(4):e18655. doi:10.1371/journal.pone.0018655. Full text.

### Schizophrenia

- Feinberg I (1978). Efference copy and corollary discharge: implications for thinking and its disorders. Schizophr Bull 4(4):636-640. doi:10.1093/schbul/4.4.636. Abstract.
- Ford JM, Gray M, Faustman WO, Roach BJ, Mathalon DH (2007b). Dissecting corollary discharge dysfunction in schizophrenia. Psychophysiology 44(4):522-529. doi:10.1111/j.1469-8986.2007.00533.x. Abstract.
- Ford JM, Mathalon DH, Heinks T, Kalba S, Faustman WO, Roth WT (2001). Neurophysiological evidence of corollary discharge dysfunction in schizophrenia. Am J Psychiatry 158(12):2069-2071. doi:10.1176/appi.ajp.158.12.2069. Abstract.
- Ford JM, Roach BJ, Faustman WO, Mathalon DH (2007a). Synch before you speak: auditory hallucinations in schizophrenia. Am J Psychiatry 164(3):458-466. doi:10.1176/ajp.2007.164.3.458. Abstract.
- Heinks-Maldonado TH, Mathalon DH, Houde JF, Gray M, Faustman WO, Ford JM (2007). Relationship of imprecise corollary discharge in schizophrenia to auditory hallucinations. Arch Gen Psychiatry 64(3):286-296. doi:10.1001/archpsyc.64.3.286. Abstract.
- Johns LC, Rossell S, Frith C, Ahmad F, Hemsley D, Kuipers E, McGuire PK (2001). Verbal self-monitoring and auditory verbal hallucinations in patients with schizophrenia. Psychol Med 31(4):705-715. doi:10.1017/s0033291701003774. Abstract.
- Kort NS, Ford JM, Roach BJ, Gunduz-Bruce H, Krystal JH, Jaeger J, Reinhart RMG, Mathalon DH (2017). Role of N-methyl-D-aspartate receptors in action-based predictive coding deficits in schizophrenia. Biol Psychiatry 81(6):514-524. doi:10.1016/j.biopsych.2016.06.019. Abstract.
- Mathalon DH, Roach BJ, Ferri JM, Loewy RL, Stuart BK, Perez VB, Trujillo TH, Ford JM (2019). Deficient auditory predictive coding during vocalization in the psychosis risk syndrome and in early illness schizophrenia: the final expanded sample. Psychol Med 49(11):1897-1904. doi:10.1017/S0033291718002659. Abstract.
- Whitford TJ (2019). Speaking-induced suppression of the auditory cortex in humans and its relevance to schizophrenia. Biol Psychiatry Cogn Neurosci Neuroimaging 4(9):791-804. doi:10.1016/j.bpsc.2019.05.011. Abstract.
- Whitford TJ, Jack BN, Pearson D, Griffiths O, Luque D, Harris AWF, Spencer KM, Le Pelley ME (2017). Neurophysiological evidence of efference copies to inner speech. eLife 6:e28197. doi:10.7554/eLife.28197. Abstract.

### Echoes

- Black JW (1950). The effect of room characteristics upon vocal intensity and rate. J Acoust Soc Am 22(2):174-176. doi:10.1121/1.1906585. Crossref record with abstract; named only, not used for a number.
- Brown AD, Stecker GC, Tollin DJ (2015). The precedence effect in sound localization. J Assoc Res Otolaryngol 16(1):1-28. doi:10.1007/s10162-014-0496-2. Full text.
- Clifton RK, Morrongiello BA, Kulig JW, Dowd JM (1981). Newborns' orientation toward sound: possible implications for cortical development. Child Dev 52(3):833-838. https://pubmed.ncbi.nlm.nih.gov/7285655/. Abstract.
- Freyman RL, Clifton RK, Litovsky RY (1991). Dynamic processes in the precedence effect. J Acoust Soc Am 90(2):874-884. doi:10.1121/1.401955. Abstract.
- Litovsky RY, Colburn HS, Yost WA, Guzman SJ (1999). The precedence effect. J Acoust Soc Am 106(4):1633-1654. doi:10.1121/1.427914. Abstract.
- Muir DW, Clifton RK, Clarkson MG (1989). The development of a human auditory localization response: a U-shaped function. Can J Psychol 43(2):199-216. doi:10.1037/h0084220. Abstract.

### Looked for and not usable, or not found

- A measurement of speaking-induced suppression in human infants or young children: not found. The youngest age with data found is 12 years (Mathalon 2019).
- A study relating the amount of babbling, or experience with one's own voice, to the strength of suppression in humans: not found.
- A single figure for the size of human speaking-induced suppression: not found in the texts read.
- Attenuation in dB by the human stapedius during one's own speech, and its lead time before voice onset in ms: not found. Borg & Zakrisson 1975 say only that the muscle activity "often started before the vocal sound".
- Latency of the human Lombard response: not found.
- Whether speakers come to suppress a steady room echo of their own voice through the motor prediction: not found.
- Belmore, Kewley-Port, Mobley & Goodman 1973 (delayed feedback in children of 6 to 19 months, J Speech Hear Res 16(4):709-720, doi:10.1044/jshr.1604.709) and Siegel, Pick, Olsen & Sawin 1976 (vocal intensity regulation in preschool children, Dev Psychol 12(3):255-261, doi:10.1037/0012-1649.12.3.255): listing only. Both bear directly on development and should be read from the PDF; they are not used here.
- Pörschmann 2000 (bone and air conduction of one's own voice, Acta Acustica): no record found on PubMed or Crossref; not used.
- A study of five-month-olds vocalising alone with amplified feedback, cited as Shimada 2012 in RESEARCH_TURNS.md: could not be found on PubMed in this session; not used here.
- Papers for which only the abstract could be read although the detail would matter for implementation: Eliades & Wang 2003, 2008, 2012; Eliades & Tsunada 2018; Chang 2013; Niziolek 2013; Behroozmand & Larson 2011; Bell 1997; Liu & Larson 2007; Belia 2026.
