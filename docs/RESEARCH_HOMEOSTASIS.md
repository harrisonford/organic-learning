# Keeping every unit in use: firing-rate homeostasis, allocation by excitability, sparse codes and their readers, critical periods of wiring, and new units (literature check, 2026-11-28)

A focused check by a research agent of five questions raised by one experiment: a layer of about 1,000 units on a
dense code for short stretches of speech (about 200 effective dimensions), about 3 units active per input, chosen
by one global inhibitory unit, Hebbian move-toward-the-input with a rate that falls with the unit's own use. The
four findings to hold against biology: (1) with nothing limiting a unit's activity about 20 units take over, and
a term that holds back units used more than the layer average fixes it; (2) larger active sets (1%, 7%) do worse
when the reader sums activity over an utterance; (3) units keeping a quarter of their input links (born with all,
weakest pruned, random new ones tried at each activation) do nearly as well, and the survival of new links falls
from 40% to 1% over the layer's life with no clock; (4) units with random, never-learned weights carry nothing.

docs/RESEARCH_STRUCTURE.md (same day) already covers spine turnover, adult neurogenesis, allocation by
excitability, critical periods and growing models in detail. This file does not repeat it: sections D and E give
only what that survey lacks and point to its sections; sections A, B and C are new.

**How to read it.** Each claim is graded **established** (several laboratories or methods), **likely** (a few
studies, or strong work from one group) or **contested**. **[I]** marks the surveyor's inference, **[M]** a detail
recalled and not re-read in this session. Every entry in the reference list says what was opened: **full text**
(passages found by pattern in the PubMed Central text and read, not cover to cover), **abstract** (the Europe PMC
record's abstract was read), **listing only** (bibliographic record, no abstract), **arXiv page** (opened through
a fetch tool that returns a summary, not the verbatim abstract) or **not opened**. Quoted numbers come from a text
or abstract read here unless marked [M] or attributed to the earlier survey. Nothing here was measured in this
project.

## The short answer

- **A. Homeostasis.** A cortical neuron holds its long-run firing rate near a set point with at least three slow
  tools (multiplicative scaling of all its excitatory synapses, a shift of its own excitability, and adjustment of
  the inhibition it receives) that act over hours to days, and the best in-vivo data say the set point is the
  cell's own: rates in one layer span 0.02 to 20 Hz and each cell returns "precisely to the neuron's own baseline".
  Slow homeostasis cannot by itself stop Hebbian runaway; theory requires a second, fast brake (seconds to minutes).
  "Held back in proportion to use relative to the layer average" is a fair abstraction of the function, with three
  differences from biology: the reference is the cell's own target, not the population; the correction is slow and
  works in both directions; and biology does not equalise use (the distribution of rates is strongly skewed).
- **B. Allocation by excitability** pulls the other way and the literature says so in those words ("CREB-dependent
  increases in excitability are nonhomeostatic"). The two are separated by time scale and by what they decide:
  the excitability bonus appears within an hour of learning and is gone within days (linking window of hours);
  rate homeostasis takes days and acts on long-run rate; inhibition (milliseconds) fixes how many cells win at
  any moment. One direct experiment shows homeostatic scaling arriving hours after Hebbian learning and making
  the memory specific instead of erasing it. No model read here combines both with per-cell set points.
- **C. Sparseness and readout.** Under 5% of auditory cortex neurons fire strongly to a sound at any instant and
  half respond to nothing tested; dentate gyrus and human medial temporal lobe are sparser, the mushroom body
  is at 5–10%. Readers are not plain sums: the fly's output neurons are a weighted sum with learned weights;
  cortical dendrites sum nearby inputs nonlinearly and are sensitive to their order; auditory systems contain
  neurons that fire only to a combination of elements in the right order and delay (bats, songbirds, cat and
  marmoset A1), and such order sensitivity can be learned. In human speech cortex "sum over time" is replaced by
  windows of 50–400 ms that lengthen up the hierarchy and by a moving code that holds the last three speech sounds
  at once, each tagged by the time since it began.
- **D. Critical periods.** Established: spine turnover is high in young cortex and falls with maturity, and new
  spines are stabilised by activity and use. Numbers are in the section. What was not found is an age-resolved
  in-vivo measurement of the *survival of new spines* in infancy; the one study read reports that most new spines
  are lost within two weeks at one month and in adults alike. Closing from learning itself, with no clock, is
  produced by Hebbian attractor models of speech categories and by deep networks; in animals the timing of
  closure is experience-dependent, but the best-studied closures also need molecular brakes.
- **E. Whole units.** Established in rodents: a steady supply of new granule cells in dentate gyrus and olfactory
  bulb, young cells more excitable, more easily potentiated, broadly tuned at first and refined by experience.
  Contested: whether adult humans make any. "Recruit a unit on mismatch" (adaptive resonance) remains a model.
  The earlier survey has the detail.

## A. Firing-rate homeostasis

### A.1 The mechanisms and their time scales

| mechanism | what it senses | what it changes | time scale | evidence |
|---|---|---|---|---|
| Feedback and feedforward inhibition; divisive normalisation | summed activity of a pool | every cell's response, divided by a common factor (Carandini & Heeger 2012) | milliseconds [M] | established |
| Spike-frequency adaptation (M-type and calcium-gated potassium currents, Benda & Herz 2003) | the cell's own recent spikes | its own excitability | tens of milliseconds to seconds [M] | established |
| Heterosynaptic plasticity | strong postsynaptic activity | the cell's *other* synapses, opposite in sign | "minutes of activity" (Field et al. 2020); same time scale as Hebbian change (Chistiakova et al. 2015) | likely as the fast stabiliser |
| Inhibitory synaptic plasticity | pre- and postsynaptic spikes at an inhibitory synapse | inhibition onto that cell | induced by minutes of pairing; in vivo inhibition drops within seconds of a paired stimulus and "slowly increased ... to rebalance" over hours (Froemke et al. 2007) | established in slices and in vivo (review: Hennequin et al. 2017); its role as a rate homeostat is the model of Vogels et al. 2011 (likely) |
| BCM sliding threshold (metaplasticity) | "a slowly varying time-averaged value of the postsynaptic activity" (Bienenstock et al. 1982) | the crossover between depression and potentiation | measured: dark rearing shifts it, reversed by "as little as two days of light" (Kirkwood et al. 1996); theory needs it faster | established that the threshold moves with history (reviews: Cooper & Bear 2012; Abraham 2008); its speed and whether it is per cell are open |
| Synaptic scaling | the cell's own firing, through somatic calcium and CaMKIV (Ibata et al. 2008; Goold & Nicoll 2010) | all its excitatory synapses, "in proportion to [their] initial strength" (Turrigiano et al. 1998) | hours to days: 48 h in culture; in rat V1, firing falls over 2 days of eye closure and returns over the next 2–3 (Hengen et al. 2013); after a retinal lesion activity rises again over 48 h with larger spines (Keck et al. 2013) | established (reviews: Turrigiano 2008, 2012) |
| Homeostatic intrinsic plasticity | the cell's own activity | voltage-dependent conductances, i.e. the current-to-rate curve (Desai et al. 1999) | 2 days of silence in culture | established |
| Homeostatic structural plasticity | the cell's own activity | number of synaptic elements | days (earlier survey, section 4) | model, some data |

- **Established.** Scaling and intrinsic change are driven together by one sensor in the same cell (CaMKIV:
  dominant-negative or constitutively active forms in single neurons moved both, and shifted the cell's
  spontaneous rate, while inhibitory scaling was untouched; Joseph & Turrigiano 2017). They can also be called
  separately: scaling by spiking, intrinsic change by NMDA-receptor signalling (Wen et al. 2025).
- **Established in theory, likely in biology: slow homeostasis is not enough.** In a recurrent network with a
  realistic Hebbian rule, "homeostasis has to detect rate changes on a timescale of seconds to minutes to keep
  the activity stable" (Zenke et al. 2013). Measured homeostasis is hours to days, so "homeostatic plasticity is
  complemented by additional rapid compensatory processes" (Zenke, Gerstner & Ganguli 2017), candidates being
  heterosynaptic depression after bursts of high postsynaptic rate (Zenke & Gerstner 2017) and inhibitory
  plasticity. A working spiking memory network needed Hebbian, fast heterosynaptic, slow homeostatic and
  consolidating plasticity together; "blocking any component ... prevented stable functioning" (Zenke et al.
  2015). Ocular dominance data are fitted only if the slow homeostatic factor *multiplies* a separate, fast
  Hebbian factor instead of adding to it (Toyoizumi et al. 2014).
- **The Vogels–Sprekeler rule** is the local form of "inhibit a cell more the more it fires": an inhibitory
  synapse strengthens when its presynaptic spike coincides with postsynaptic firing and weakens when the
  inhibitory cell fires alone, so each excitatory cell settles at a target rate set by the ratio of the two terms
  (rule form [M]; abstract: it gives balance, sparse responses and memories that are silent until cued). In
  auditory cortex slices, pairing potentiated inhibitory inputs "irrespective of precise temporal order within
  ~10 ms" (D'amour & Froemke 2015), which is the symmetric window the model assumes.
- **Intrinsic plasticity as the sliding threshold.** A threshold rule that drives each unit toward a target
  output distribution, combined with Hebbian learning, finds heavy-tailed directions in the input and "may be an
  alternative explanation for the sliding threshold postulated in the BCM theory" (Triesch 2007); a recurrent
  network with Hebbian timing rule, synaptic normalisation and such a threshold needs all three (Lazar et al.
  2009). Földiák's 1990 sparse coder is the ancestor (earlier survey).

### A.2 Is the set point the cell's own, or relative to the population?

- **Likely, per cell (rodent visual cortex in vivo).** Regular-spiking units recorded for days in freely
  behaving rats had mean rates "from as slow as 0.02 Hz to as fast as 20 Hz"; after eye closure firing "dropped
  by ~60% by the end of MD2" (the second day) and "returned to baseline by MD5-6", each neuron "precisely to the
  neuron's own baseline", "a precise, cell-autonomous set-point" (Hengen et al. 2016, full text). The regulation is
  bidirectional "around an individual set point" (Torrado Pacheco et al. 2021). Upward correction happened in
  active wake and was suppressed in sleep (Hengen et al. 2016); downward correction happened in sleep, with
  scaling down of synapses (Torrado Pacheco et al. 2021). Both are from one laboratory.
- **Established, cell-autonomous induction.** Silencing or exciting one neuron inside an active network changes
  that neuron's synapses in the compensating direction (Burrone et al. 2002; Ibata et al. 2008; Goold & Nicoll
  2010).
- **Contested, the population view.** In cultured hippocampal networks the *mean* rate recovered ("57 ± 8% and
  103 ± 14% of baseline after 1 and 2 days") while "on day 2 almost 90% of neurons had a firing rate that was
  different from their original", so the authors argue against a purely cell-autonomous account (Slomowitz et al.
  2015, full text). In adult mouse visual cortex after enucleation "only a fraction of excitatory neurons
  homeostatically recover", the ones correlated with each other, and inhibitory neurons do not (Barnes et al.
  2015). Pairwise correlations are restored along with rates (Wu et al. 2020).
- **Established: set points differ widely and use is not equal.** Rates are lognormally distributed; in awake rat
  auditory cortex "about 16% of neurons ... accounted for 50% of all spikes" (Hromádka et al. 2008, full text); the
  skew is stable across brain states and environments, "a preconfigured, highly active minority" (Mizuseki & Buzsáki
  2013; review: Buzsáki & Mizuseki 2014). Cells with a high set point have higher intrinsic excitability and
  stronger recurrent excitation (Trojanowski et al. 2021), and recently active cells receive more excitation, less
  inhibition and are more often connected to each other (Yassin et al. 2010). A skew follows from a Gaussian spread
  of inputs passed through an expansive current-to-rate curve (Roxin et al. 2011), so it needs no special rule.

### A.3 Is "held back in proportion to use relative to the layer average" a fair abstraction?

- **As a function, yes (established that the function exists).** A cell that has fired above its long-run level
  becomes harder to fire and its inputs are scaled down. The engineering name of the term is "conscience"
  (DeSieno 1988, listing only).
- **[I] The reference signal is closer to biology than it looks.** When one inhibitory unit fixes the number of
  active units, the layer's mean use per input is a constant (active units divided by units). Comparing a unit's
  use with the layer average is then comparing it with a fixed number, which is a per-cell set point shared by
  all units; no population signal has to reach the unit. The unbiological part is not the reference but the
  *sameness* of the target.
- **Three differences that matter.**
  1. *Own target, and targets differ.* Biology returns each cell to its own rate, and those rates span three
     orders of magnitude. A rule that drives every unit to the same use has no counterpart; a rule that keeps
     each unit near its own target has.
  2. *Slow, and in both directions.* The correction takes days against minutes for Hebbian change, and it lifts
     under-used cells as much as it lowers over-used ones. The quick use-dependent brake in a real neuron is a
     different thing, spike-frequency adaptation over seconds (and it is the brake that learning *removes* for a
     while, section B).
  3. *Multiplicative on synapses, additive on threshold.* Scaling multiplies all of a cell's excitatory weights,
     which keeps their ratios, hence what the cell is tuned to; the intrinsic part shifts the firing threshold.
- **The earlier survey** listed "a usage counter that forces equal use" as a wrong shortcut for allocation. This
  check qualifies it: a unit regulating its own long-run rate toward its own target is established biology; a
  counter that equalises use across units, or that acts within seconds, is not.

### A.4 What a small local-rule system should do [I]

- State per unit: a slow running average of its own activity, with a time constant long against one utterance
  (the biological ratio of homeostasis to Hebbian change is roughly days to minutes, 10^2–10^3), and its own
  target. Two actuators driven by (average − target): the firing threshold moves up, and all the unit's input
  weights are multiplied by a factor slightly below one; the reverse when the unit is under target.
- The same thing can be written as inhibitory plasticity, which fits a layer that already has one inhibitory
  unit: give each unit its own weight from that inhibitory unit and let it change by (inhibitory activity) ×
  (unit activity − target). That weight *is* the hold-back term, learned locally (Vogels et al. 2011).
- Targets: either one value for all units (what the current term amounts to) or, closer to the data, a broad
  spread whose mean equals the layer's mean use, so that the homeostat and the inhibitory unit do not fight.
  A skewed usage histogram is then the expected observation, not a fault to remove; a flat one would be the
  unbiological outcome.
- Keep the fast stabiliser separate and explicit. Here it is already present: the global inhibitory unit, and a
  Hebbian step that moves weights toward the input, which bounds them. If the hold-back term only works when its
  averaging window is short, it is acting as the fast brake, and theory says some fast brake is necessary; the
  honest biological names for that are adaptation and heterosynaptic normalisation, not rate homeostasis.
- If the learner sleeps: the one laboratory that has looked finds upward correction in wake and downward
  correction in sleep. Lifting unused units while awake and scaling over-used ones down in sleep is the
  arrangement that matches (likely, one group).

## B. Homeostasis against allocation by excitability

- **Established (rodents, a connected group of laboratories; earlier survey 2.2).** Neurons that are more
  excitable just before an event are the ones recruited to its memory (Han et al. 2007; Yiu et al. 2014), and
  learning itself raises excitability for a while, so a second event soon after lands on overlapping cells:
  overlap of CA1 ensembles is higher for two contexts "acquired within a day" than a week apart, with transfer
  of fear between them (Cai et al. 2016); in the amygdala the process "integrates memories for events occurring
  closely in time ... and separates memories for events occurring at distal times" (Rashid et al. 2016; the
  earlier survey gives 1.5–6 h against 18–24 h). After recall, engram cells are again transiently more
  excitable (Pignatelli et al. 2019).
- **Established: the time course of the excitability bonus.** In CA1 after trace eyeblink conditioning the
  reduced afterhyperpolarisation and reduced spike-frequency adaptation were "seen as early as 1 hr after
  acquisition ..., was maximal in neurons studied 24 hr later, and returned to baseline within 7 d, whereas
  behavioral performance remained asymptotic for months" (Moyer et al. 1996). In piriform cortex after odour
  rule learning the afterhyperpolarisation was reduced by 43% and 36% against controls, stayed reduced "up to 3
  days", recovered by 5 days, and suspension of training for 5 days or more slowed later learning (Saar et al.
  1998). The same reduction follows water-maze learning, and only in animals that learned (Oh et al. 2003;
  review: Disterhoft & Oh 2006). Reviews: excitability "increases transiently within hours and returns to
  baseline within days" (Chen et al. 2020, full text; Hansel & Yuste 2024: "tens of minutes to a few days";
  also Sehgal et al. 2018; Debanne et al. 2019).
- **The opposition is acknowledged.** "This enhancement of excitability by strong neural activity stands in
  contrast to modifications of intrinsic and synaptic conductances that are homeostatic ... CREB-dependent
  increases in excitability are nonhomeostatic" (Lisman et al. 2018, full text). Their proposal: the transient
  change allocates and links; the persistent change is at synapses.
- **Likely: how they coexist.** Three separations, the first two [I] from the numbers above.
  1. *Time.* The bonus is up within an hour and decays in days at most; firing-rate set points are restored over
     2–4 days (A.1). In the hours when linking happens, homeostasis has barely started.
  2. *What is decided.* Inhibition makes allocation a matter of *relative* excitability at one moment and holds
     the size of the set fixed (earlier survey 2.3; in a rate model with excitability that rises when a unit has
     been active and decays, competition "driven by inhibition" decides overlap, Delamare, Tomé & Clopath 2024).
     Homeostasis acts on a cell's absolute long-run rate.
  3. *Order of events, shown once directly.* After taste-aversion conditioning rats at first generalised the
     aversion to other new tastes; specificity "emerged slowly over a time course of many hours and was
     associated with synaptic scaling down of excitatory synapses onto conditioning-active neuronal ensembles";
     blocking scaling down prolonged both the potentiation and the generalisation (Wu et al. 2021, one
     laboratory). So scaling follows learning by hours and sharpens the memory.
- **Likely: the cells that learn are not the busiest.** In hippocampus a "rigid, predominantly fast-firing
  subset" changed little across sleep–experience–sleep while "slow-firing cells, rather than fast-firing cells,
  gained high place specificity" (Grosmark & Buzsáki 2016). High activity and high plasticity are not the same
  cells, which limits rich-get-richer.
- **Contested or open.** Whether intrinsic excitability is only a bias for where potentiation lands or a memory
  mechanism in itself (Titley et al. 2017; Hansel & Yuste 2024). One slice study argues a single burst pattern
  lowers sub-threshold excitability while raising supra-threshold excitability, "concomitant encoding and
  homeostasis" in one cell (Mishra & Narayanan 2022). Slow random drift of excitability is proposed as the motor
  of representational drift (Delamare, Zaki et al. 2024; Mau et al. 2020). **Not found:** a model or experiment
  that puts per-cell rate homeostasis and the allocation bonus in one circuit and measures both.
- **What a small local-rule system should do [I].** Two variables per unit with opposite signs and time
  constants at least ten apart: a bonus that rises when the unit takes part in something learned and decays over
  the learner's "hours", and the slow homeostat of A.4 over its "days". With the homeostat alone, take-over is
  prevented but nothing links events close in time. A hold-back that acts within seconds is the opposite of the
  biology at that scale: after learning, real neurons adapt *less* for hours to days. The observation that
  distinguishes the two regimes is the one the earlier survey named: overlap between the unit sets of two
  events against the interval between them.

## C. Sparseness and readout

### C.1 How many neurons respond

| structure | fraction active | source, grade |
|---|---|---|
| Rat primary auditory cortex, awake, cell-attached | high rates (>20 spikes/s) "in less than 5% of neurons at any instant"; 50% of cells showed no change to any stimulus; lognormal rates | Hromádka et al. 2008, full text; established (sparse firing in sensory cortex generally: Barth & Poulet 2012; Vinje & Gallant 2000) |
| Same, single tones | responses often binary, "0 or 1 action potentials" per stimulus | DeWeese et al. 2003 |
| Dentate gyrus, rat exploring | 163 of 190 juxtacellular recordings silent; active cells about 14%, "likely ... an overestimate" | Diamantaki et al. 2016, full text; established (Arc labelling: Chawla et al. 2005, a few percent [M]) |
| Mushroom body | 5–10% of Kenyon cells per odour (figure from the earlier survey); sparseness constant across odours and concentrations | Lin et al. 2014; Honegger et al. 2011; Perez-Orive et al. 2002; established |
| Piriform cortex | sparse, dispersed ensembles; about 10% per odour [M] | Stettler & Axel 2009; Poo & Isaacson 2009 (abstracts give no figure) |
| Songbird HVC, premotor | each projecting neuron bursts "at a single, precise time" in the song | Hahnloser et al. 2002; established |
| Human medial temporal lobe | sparse, selective to a small fraction of stimuli; under 1% [M] | Waydo et al. 2006; Quiroga et al. 2008 |

- **Theory (models).** For random, unlearned mixing units the best fraction of inputs a unit responds to "is
  close to 0.1" (Barak et al. 2013). Expansion through *random* weights "amplifies variability in the incoming
  stimuli, and this noise enhancement increases with sparseness"; when the weights "encode the clustered
  structure of the input", highly sparse codes become the better ones (Babadi & Sompolinsky 2014). Sparse
  *wiring* is what decorrelates (Cayco-Gajic et al. 2017), and few inputs per unit maximise dimension when the
  input weights are not learned, while "dense wiring becomes advantageous" when they are learned with
  supervision (Litwin-Kumar et al. 2017).
- **[I] Against the findings.** Three active of a thousand (0.3%) is at the sparse end of biology, near dentate
  gyrus and medial temporal lobe and below the mushroom body. Babadi & Sompolinsky predict both finding 4 (very
  sparse codes from random weights are noise) and the direction of finding 2 (with learned weights, sparser is
  better). Finding 3 agrees with the wiring results.

### C.2 How sparse codes are read

- **Established: a weighted sum with learned weights exists.** Mushroom body output neurons pool the Kenyon
  cells; pairing an odour with dopamine depresses the active synapses, and "overlap between sparse
  representations of different odors defines both stimulus specificity of the plasticity and generalizability"
  (Hige et al. 2015). The reader is linear but its weights are learned and it reads one moment, not a sum over
  time.
- **Established in slices, likely in vivo: cortical readers are not linear.** "Nearby inputs on the same branch
  summed sigmoidally, whereas widely separated inputs or inputs to different branches summed linearly" (Polsky
  et al. 2004), so a pyramidal cell behaves as a two-layer network of branch subunits (Poirazi et al. 2003).
  About 20 inputs within about 6 ms on one branch fire a dendritic spike; the same inputs spread in time sum
  linearly (Losonczy & Magee 2006). Single dendrites respond differently to the same synapses activated in
  different *order* (Branco et al. 2010). Review: London & Häusser 2005 (listing only).
- **Established: combination- and order-sensitive neurons in hearing.**
  - Bat: cortical neurons respond to pairs of sonar elements at a particular delay, some tuned to a fixed
    target range (Suga et al. 1978; O'Neill & Suga 1979).
  - Songbird: HVC neurons selective for the bird's own song (Margoliash 1983); temporal combination-sensitive
    neurons need two or more syllables, integrate "over periods ranging from 80 to 350 msec" (Margoliash &
    Fortune 1992), and the sensitivity "results from the interactions of several cells", by syllable-specific
    inhibition, synaptic potentials of different durations and burst firing (Lewicki & Konishi 1995). Order
    selectivity emerges during song learning (Doupe 1997).
  - Cat A1: a preceding tone enhanced the response to a second by a median 340%, best at about 100 ms and about
    an octave away, and such neurons "are quite common" (Brosch & Schreiner 2000).
  - Marmoset A1: many neurons that ignore tones "require precise spectral and temporal combinations of two tone
    pips" (Sadagopan & Wang 2009); context acts for more than 1 s (Bartlett & Wang 2005). Macaque belt neurons
    prefer band-passed noise and particular calls, integrating across frequency (Rauschecker et al. 1995).
    Starling auditory neurons have several distinct features each, reproduced by an unsupervised network with
    one rule enforcing sparseness and divisive normalisation (Kozlov & Gentner 2016).
  - It can be learned: after a three-sound sequence was paired with basal forebrain stimulation, 25% of rat A1
    sites were facilitated for the second sound when preceded by the first, against 5% in controls, and not for
    the reversed order (Kilgard & Merzenich 2002); after training on a target pair, the first sound enlarged
    the representation of the expected second at the expected time (Zhou et al. 2010).
- **Likely: what replaces "sum over time" for syllables and words.**
  - Speech cortex codes features, not whole sounds: electrodes on the superior temporal gyrus are selective for
    phonetic features (Mesgarani et al. 2014), and its single neurons for features, onsets, envelope, pitch and
    "sequence statistics" (Leonard et al. 2024), including the probability of one sound following another
    (Leonard et al. 2015).
  - Integration windows are short and graded: human auditory cortex "integrates hierarchically across diverse
    timescales spanning from ~50 to 400 ms", short-window sites coding spectrotemporal modulation and
    long-window sites categories (Norman-Haignere et al. 2022); beyond auditory cortex, areas need intact
    sentences and then intact paragraphs to respond reliably (Lerner et al. 2011).
  - Order is kept by a moving code: the brain "continuously encodes the three most recently heard speech sounds
    in parallel", each representation changing with "the amount of time elapsed since onset", so that the
    pattern carries content and order together (Gwilliams et al. 2022; magnetoencephalography, one study).
  - Models: order turned into a spatial pattern by slow synaptic states (Buonomano & Merzenich 1995; Buonomano
    & Maass 2009); a neuron that learns decisions from spike timing and tolerates time warping (Gütig &
    Sompolinsky 2006, 2009); transient synchrony (Hopfield & Brody 2001). A taxonomy of sequence codes from
    transitions to trees: Dehaene et al. 2015. docs/RESEARCH_SEQUENCES.md section 2 covers order codes.
- **What a small local-rule system should do [I].** Keep the sparse set. Replace the plain sum over the
  utterance by a reader in two steps that biology shows: units that fire for a *conjunction in order* (unit A
  active some 100 ms before unit B), learnable by a Hebbian rule on a decaying trace of the previous active set,
  the form Kilgard & Merzenich's result suggests; and a reader over those with learned weights and a window of
  a syllable or so (200–400 ms), stacked for longer spans. A decaying trace that tags each active unit with time
  since onset is the smallest version of the code Gwilliams et al. describe. Larger active sets doing worse
  under a flat sum says more about the flat sum than about the right sparseness.

## D. Critical periods of wiring (additions to the earlier survey, sections 1.2, 1.3, 2.4)

- **Established: turnover is high when young and falls with maturity.** Numbers, all two-photon imaging in
  vivo, in mouse cortex unless said:
  - Fraction of spines persistent for at least 8 days: 35% at postnatal days 16–25, 54% at 35–80, 66% at 80–120,
    73% at 175–225 (Holtmaat et al. 2005).
  - Over two weeks, 13–20% of spines eliminated and 5–8% formed at one month of age; 3–5% eliminated and formed
    in adults; over 18 months in adults, 26% eliminated and 19% formed (Zuo et al. 2005).
  - Over one month, about 73% of spines stable in young visual cortex against about 96% in adults, half-life
    over 13 months; filopodia "abundant in young animals but virtually absent from the adult" (Grutzendler et
    al. 2002). In adult barrel cortex about half of spines last a month, the rest "a few days or less"
    (Trachtenberg et al. 2002).
  - In the first two postnatal weeks dynamics fall rapidly "as immature filopodia are replaced by mushroom
    spines" (Cruz-Martín et al. 2010); in rat barrel cortex whisker trimming cut protrusion motility by about
    40% only at days 11–13 (Lendvai et al. 2000).
- **Established: new spines are stabilised by activity and use.** In adult cortex "new spines are mostly
  transient and rarely survive for more than a week"; transient spines are small, persistent ones large; novel
  experience "stabilized new spines and destabilized previously persistent spines" (Holtmaat et al. 2006).
  Stimulation that induces potentiation raised the survival of an individual new spine beyond 14 hours (Hill &
  Zito 2013) and replaced non-activated spines by new ones near the activated ones (De Roo et al. 2008). A
  spine's age and size predict its survival (Loewenstein et al. 2015; Yasumatsu et al. 2008).
- **The number asked for, and its limit.** Survival of *new* spines: "regardless of the animals' ages or
  conditions, a small fraction of new spines formed over 2 days remained over next 2 weeks while most new spines
  (>75%) were eliminated", and "~4–5% of new spines formed over 2 days persisted for at least 3 months" in motor
  cortex and 5 months in barrel cortex (Yang et al. 2009, full text; ages one month and over four months). With
  training on a new task about half of the learning-induced spines survive two weeks against about a fifth in
  controls (Xu et al. 2009, figures as quoted in the earlier survey). So what is shown to fall with age is the
  *amount* of turnover and the transient fraction; a fall in the *survival probability of a new spine* from
  infancy to adulthood was not found in what was read, and Yang et al. report the same loss at one month and
  after four months. **[I]** The layer's 40% early and 1% late sit in the measured ranges for learning-stabilised
  spines (about a half) and for unpractised new spines in adults (a few percent lasting months), but the
  biological curve for new-link survival across age is not established by these sources.
- **Does a model close the period by learning itself?**
  - *Yes, with Hebbian learning (likely as an account of speech).* A network in which "speech categories are
    attractors implemented through interactive activation and Hebbian learning" reproduces how Japanese adults fail
    and succeed at the English r–l contrast, including the advantage of adaptive, initially easy stimuli (Vallabha &
    McClelland 2007). The mechanism, recalled **[M]**: a new sound near a learned category is pulled into it, and
    Hebbian learning then strengthens the old category, so the contrast is not learned although plasticity is
    unchanged (first proposed by McClelland et al. 1999, listing only). Kuhl's "neural commitment" is the same idea
    with infant data: at 7.5 months better native discrimination predicts faster language growth and better
    non-native discrimination predicts slower (Kuhl et al. 2008).
  - *Yes, in gradient-trained networks.* Early-learned items keep an advantage because of "a gradual reduction in
    network plasticity" as weights commit, with no clock (Ellis & Lambon Ralph 2000; Zevin & Seidenberg 2002 and
    Seidenberg & Zevin 2006, listings only). Deep networks show critical periods for a temporary deficit, tied to an
    early rise and later fall of the information in the weights (Achille et al. 2017), and so do deep linear
    networks, where they depend on depth and data structure (Kleinman et al. 2023). These use backpropagation.
  - *Not always.* Language models trained on a first and then a second language showed no critical period unless
    plasticity was reduced by an added regulariser, which the authors read as support for a maturational
    mechanism (Constantinescu et al. 2024).
  - *In synapse-level models,* stability comes from the state itself: connections made of several synapses hold
    information for months while single synapses turn over (Fauth et al. 2015); timing-dependent plasticity
    drives synapses to compete until the winners are strong (Song et al. 2000); a synapse that tracks its own
    uncertainty lowers its learning rate as it becomes certain (Aitchison et al. 2021).
- **Animals: experience sets the time, brakes do the closing.** Dark rearing "slowed the entire time course of
  the critical period" in cat visual cortex, even after it had opened (Mower 1991); noise rearing keeps rat A1
  immature and plastic (Chang & Merzenich 2003); perineuronal nets form at the end of the period, are delayed by
  dark rearing, and their removal restores plasticity (Pizzorusso et al. 2002). The opening is a change in which
  activity drives learning, not in the plasticity rule (Toyoizumi et al. 2013). Adults keep more capacity than
  the closed period suggests when change is asked in small steps (Linkenhoker & Knudsen 2002). Grade: timing by
  experience established; "learning alone closes it" contested, since the visual-cortex closure needs the brakes.
- **What a small local-rule system should do [I].** Nothing needs adding for the fall in survival: a newcomer
  that must outgrow the weakest incumbent faces stronger incumbents as the unit becomes tuned, which is the
  size-dependent survival seen in spines. Three things biology has in addition: stabilisation by *repeated use*
  of the new link, not by weight rank alone; a floor of turnover that never reaches zero (3–5% per two weeks),
  with random birth and death; and reopening by novelty or deprivation. The test that separates learning from
  a hidden clock is the animal one: raised on noise, or deprived, the layer's new-link survival should stay
  high (Chang & Merzenich 2003; Mower 1991).

## E. Adding and removing whole units (additions to the earlier survey, sections 1.5, 4, candidates 9 and 10)

- **Established (rodents): what a young neuron is like.**
  - Excitable: young granule cells have high input resistance and calcium spikes that boost firing, and
    potentiate "more easily" (Schmidt-Hieber et al. 2004); the window of enhanced potentiation is "between 1 and
    1.5 months of the cell age" (Ge et al. 2007). Weak input "recruits few mature GCs while activating a
    substantial proportion of the immature neurons", through a temporarily high excitation-to-inhibition ratio;
    input specificity is low at first and "switches with time toward a highly specific responsiveness"
    (Marín-Burgin et al. 2012). Their excitatory inputs are weaker, yet they fire as readily (Mongiat et al.
    2009).
  - In vivo: young adult-born cells "fire at a higher rate ... but paradoxically exhibit less spatial tuning"
    (Danielson et al. 2016); they are "a subset of high-firing-rate neurons with enhanced activity responses to
    novelty", and activating them at 4–7 weeks makes downstream population activity *sparser* (McHugh et al.
    2022). By four weeks or more they are more likely than old cells to be recruited into a spatial memory (Kee
    et al. 2007). Young cells serve separation of similar contexts, old ones completion (Nakashiba et al. 2012).
    Mature granule cells are mostly silent, "early retirement" (Alme et al. 2010; section C.1).
  - Olfactory bulb: newly arrived granule cells are "robust and broadly tuned" and become selective over about 3
    weeks; an enriched environment prolongs the broad phase (Wallace et al. 2017); responsiveness of new
    periglomerular cells peaks during development and recedes (Livneh et al. 2014).
- **Contested: are young cells really broad responders?** In slices, cortical stimulation fired mature cells
  and not immature ones, because immature cells have few excitatory inputs: "low synaptic connectivity prevents
  immature neurons from responding broadly" (Dieni et al. 2016). High excitability and low connectivity partly
  cancel.
- **Contested: adult humans.** Young neurons "were not detected" in 17 control and 12 surgical adult samples,
  after a sharp fall in the first year (Sorrells et al. 2018); a cross-species transcriptomic study found
  signatures of neurogenesis in adult mouse, pig and macaque "but not humans" (Franjic et al. 2022). Against
  that: thousands of immature neurons from 14 to 79 years (Boldrini et al. 2018) and "up to the ninth decade"
  (Moreno-Jiménez et al. 2019), and proliferating progenitors in adults by single-nucleus sequencing with
  machine-learning classification (Dumitru et al. 2025). Established: it falls steeply after infancy. Open:
  whether the adult rate is low or nil, and whether immature-looking cells are newly born.
- **Model only: recruit on mismatch.** In adaptive resonance a winner whose learned expectation fails to match
  the input is reset and the search ends at an uncommitted unit (Grossberg 2013; earlier survey, section 4). No
  cortical measurement of that reset was found in either survey; the nearest observation is the abrupt switch
  of hippocampal cell sets when an environment changes enough.
- **What a small local-rule system should do [I].** The reserve is already there if A.4 is bidirectional: a
  unit that has never been used sits below its target, so its threshold falls, and a learning rate that falls
  with use gives it the fastest learning. That is a young neuron in function (excitable, plastic, not yet
  tuned), with Dieni's caveat built in: its random weights match nothing well, so it wins only when no tuned
  unit matches, which is recruitment on mismatch without a vigilance parameter. Adding units from outside is
  not asked for by any of this. If a supply of new units is modelled, the biological form is a steady trickle
  with a window of high excitability and removal of the unrecruited, never a response to a score.

## The four findings against the literature [I]

| finding | what biology has | reading |
|---|---|---|
| 1. Twenty units take over; holding back the over-used fixes it | Hebbian runaway is expected (Zenke et al. 2013); every cortical cell regulates its own rate (A.2); use is nonetheless strongly unequal (16% of cells, half the spikes) | the fix has a real counterpart; its biological form is per unit, slow, two-way, and it should leave a skew |
| 2. Larger active sets do worse under a summed reader | under 5% in A1, 5–10% in the fly, sparser in dentate gyrus; learned weights favour very sparse codes (Babadi & Sompolinsky 2014); no known reader is a flat sum over a word (C.2) | consistent; the reader is the part without a counterpart |
| 3. A quarter of the links does nearly as well; new-link survival falls 40% to 1% with no clock | sparse wiring decorrelates (Cayco-Gajic et al. 2017); turnover falls with age; new spines survive by use and size (D) | consistent in direction; the age curve of new-spine survival itself is not established by the sources read |
| 4. Random, never-learned units carry nothing | random expansion amplifies noise, more so the sparser the code (Babadi & Sompolinsky 2014); the fly's random Kenyon cells work at 5–10% active on about 50 already separated channels | expected at 0.3% active on a dense 200-dimensional code |

## Not verified, left out, or uncertain

- The form of the Vogels–Sprekeler rule, the time scales of normalisation and adaptation, the "few percent" for
  dentate Arc labelling, "about 10%" for piriform cortex and "under 1%" for human medial temporal lobe are
  recalled **[M]**; the abstracts read do not give them. A figure of about 4 hours for the fastest scaling in
  culture (Ibata et al. 2008) is also recalled and was left out of the table.
- The mushroom body's 5–10% and the allocation windows (1.5–6 h against 18–24 h; 5 h against 7 days) are taken
  from the earlier survey, which read them in the papers; here only the abstracts were read.
- No age-resolved in-vivo measurement of new-spine *survival* from infancy to adulthood was found. Holtmaat et
  al. 2005 and Zuo et al. 2005 were read as abstracts only (not in PubMed Central); their full texts may hold it.
- No experiment or model was found that combines per-cell firing-rate set points with CREB-type allocation in
  one circuit. The claim that they coexist by time scale is an inference from separate studies.
- Per-cell set points in vivo rest mainly on one laboratory's recordings in rodent visual cortex; nothing was
  read for auditory cortex or for primates.
- The claim that isolation from a tutor keeps the songbird's sensitive period open is well known but its source
  was not located; it is not used.
- A 2026 review of the human neurogenesis dispute turned up in a search and was not opened; it is not cited.
- McClelland et al. 1999, Zevin & Seidenberg 2002, Seidenberg & Zevin 2006, DeSieno 1988 and London & Häusser
  2005 were opened as bibliographic records only; what is said of them is recalled.
- The three arXiv papers were opened through a tool that returns a summary of the page; their sentences here
  are paraphrases of that summary, not quotations.

## References

Europe PMC records were fetched by script with title queries; full texts through Europe PMC or PubMed Central;
five records through Crossref; three arXiv pages through a fetch tool. 160 entries. Status in bold at the end of
each entry.

- Abraham WC (2008). Metaplasticity: tuning synapses and networks for plasticity. *Nature reviews. Neuroscience 9:387*. doi:10.1038/nrn2356. **[abstract]**
- Achille A, Rovere M, Soatto S (2017, revised 2019). Critical learning periods in deep neural networks. arXiv:1711.08856. https://arxiv.org/abs/1711.08856. **[arXiv page; summary of the abstract]**
- Aitchison L, Jegminat J, Menendez JA et al (2021). Synaptic plasticity as Bayesian inference. *Nature neuroscience 24:565-571*. doi:10.1038/s41593-021-00809-5. **[abstract]**
- Alme CB, Buzzetti RA, Marrone DF et al (2010). Hippocampal granule cells opt for early retirement. *Hippocampus 20:1109-1123*. doi:10.1002/hipo.20810. **[abstract]**
- Babadi B, Sompolinsky H (2014). Sparseness and expansion in sensory representations. *Neuron 83:1213-1226*. doi:10.1016/j.neuron.2014.07.035. **[abstract]**
- Barak O, Rigotti M, Fusi S (2013). The sparseness of mixed selectivity neurons controls the generalization-discrimination trade-off. *J Neurosci 33:3844-3856*. doi:10.1523/jneurosci.2753-12.2013. **[abstract]**
- Barnes SJ, Sammons RP, Jacobsen RI et al (2015). Subnetwork-Specific Homeostatic Plasticity in Mouse Visual Cortex In Vivo. *Neuron 86:1290-1303*. doi:10.1016/j.neuron.2015.05.010. **[abstract]**
- Barth AL, Poulet JF (2012). Experimental evidence for sparse firing in the neocortex. *Trends in neurosciences 35:345-355*. doi:10.1016/j.tins.2012.03.008. **[abstract]**
- Bartlett EL, Wang X (2005). Long-lasting modulation by stimulus context in primate auditory cortex. *Journal of neurophysiology 94:83-104*. doi:10.1152/jn.01124.2004. **[abstract]**
- Benda J, Herz AV (2003). A universal model for spike-frequency adaptation. *Neural computation 15:2523-2564*. doi:10.1162/089976603322385063. **[abstract]**
- Bienenstock EL, Cooper LN, Munro PW (1982). Theory for the development of neuron selectivity: orientation specificity and binocular interaction in visual cortex. *J Neurosci 2:32-48*. doi:10.1523/jneurosci.02-01-00032.1982. **[abstract]**
- Boldrini M, Fulmore CA, Tartt AN et al (2018). Human Hippocampal Neurogenesis Persists throughout Aging. *Cell stem cell 22:589-599.e5*. doi:10.1016/j.stem.2018.03.015. **[abstract]**
- Branco T, Clark BA, Häusser M (2010). Dendritic discrimination of temporal input sequences in cortical neurons. *Science 329:1671-1675*. doi:10.1126/science.1189664. **[abstract]**
- Brosch M, Schreiner CE (2000). Sequence sensitivity of neurons in cat primary auditory cortex. *Cereb Cortex 10:1155-1167*. doi:10.1093/cercor/10.12.1155. **[abstract]**
- Buonomano DV, Maass W (2009). State-dependent computations: spatiotemporal processing in cortical networks. *Nature reviews. Neuroscience 10:113-125*. doi:10.1038/nrn2558. **[abstract]**
- Buonomano DV, Merzenich MM (1995). Temporal information transformed into a spatial code by a neural network with realistic properties. *Science 267:1028-1030*. doi:10.1126/science.7863330. **[abstract]**
- Burrone J, O'Byrne M, Murthy VN (2002). Multiple forms of synaptic plasticity triggered by selective suppression of activity in individual neurons. *Nature 420:414-418*. doi:10.1038/nature01242. **[abstract]**
- Buzsáki G, Mizuseki K (2014). The log-dynamic brain: how skewed distributions affect network operations. *Nature reviews. Neuroscience 15:264-278*. doi:10.1038/nrn3687. **[abstract]**
- Cai DJ, Aharoni D, Shuman T et al (2016). A shared neural ensemble links distinct contextual memories encoded close in time. *Nature 534:115-118*. doi:10.1038/nature17955. **[abstract]**
- Carandini M, Heeger DJ (2012). Normalization as a canonical neural computation. *Nature reviews. Neuroscience 13:51-62*. doi:10.1038/nrn3136. **[abstract]**
- Cayco-Gajic NA, Clopath C, Silver RA (2017). Sparse synaptic connectivity is required for decorrelation and pattern separation in feedforward networks. *Nature communications 8:1116*. doi:10.1038/s41467-017-01109-y. **[abstract]**
- Chang EF, Merzenich MM (2003). Environmental noise retards auditory cortical development. *Science 300:498-502*. doi:10.1126/science.1082163. **[abstract]**
- Chawla MK, Guzowski JF, Ramirez-Amaya V et al (2005). Sparse, environmentally selective expression of Arc RNA in the upper blade of the rodent fascia dentata by brief spatial experience. *Hippocampus 15:579-586*. doi:10.1002/hipo.20091. **[abstract]**
- Chen L, Cummings KA, Mau W et al (2020). The role of intrinsic excitability in the evolution of memory: Significance in memory allocation, consolidation, and updating. *Neurobiology of learning and memory 173:107266*. doi:10.1016/j.nlm.2020.107266. **[full text: time course of learning-related excitability]**
- Chistiakova M, Bannon NM, Chen JY et al (2015). Homeostatic role of heterosynaptic plasticity: models and experiments. *Frontiers in computational neuroscience 9:89*. doi:10.3389/fncom.2015.00089. **[abstract]**
- Constantinescu I, Pimentel T, Cotterell R, Warstadt A (2024). Investigating critical period effects in language acquisition through neural language models. *Transactions of the Association for Computational Linguistics*; arXiv:2407.19325. https://arxiv.org/abs/2407.19325. **[arXiv page; summary of the abstract]**
- Cooper LN, Bear MF (2012). The BCM theory of synapse modification at 30: interaction of theory with experiment. *Nature reviews. Neuroscience 13:798-810*. doi:10.1038/nrn3353. **[abstract]**
- Cruz-Martín A, Crespo M, Portera-Cailliau C (2010). Delayed stabilization of dendritic spines in fragile X mice. *J Neurosci 30:7793-7803*. doi:10.1523/jneurosci.0577-10.2010. **[abstract]**
- D'amour JA, Froemke RC (2015). Inhibitory and excitatory spike-timing-dependent plasticity in the auditory cortex. *Neuron 86:514-528*. doi:10.1016/j.neuron.2015.03.014. **[abstract]**
- Danielson NB, Kaifosh P, Zaremba JD et al (2016). Distinct Contribution of Adult-Born Hippocampal Granule Cells to Context Encoding. *Neuron 90:101-112*. doi:10.1016/j.neuron.2016.02.019. **[abstract]**
- De Roo M, Klauser P, Muller D (2008). LTP promotes a selective long-term stabilization and clustering of dendritic spines. *PLoS biology 6:e219*. doi:10.1371/journal.pbio.0060219. **[abstract]**
- Debanne D, Inglebert Y, Russier M (2019). Plasticity of intrinsic neuronal excitability. *Current opinion in neurobiology 54:73-82*. doi:10.1016/j.conb.2018.09.001. **[abstract]**
- Dehaene S, Meyniel F, Wacongne C et al (2015). The Neural Representation of Sequences: From Transition Probabilities to Algebraic Patterns and Linguistic Trees. *Neuron 88:2-19*. doi:10.1016/j.neuron.2015.09.019. **[abstract]**
- Delamare G, Tomé DF, Clopath C (2024). Intrinsic Neural Excitability Biases Allocation and Overlap of Memory Engrams. *J Neurosci 44:e0846232024*. doi:10.1523/jneurosci.0846-23.2024. **[abstract, and full-text passages on how inhibition and excitability enter the model]**
- Delamare G, Zaki Y, Cai DJ, Clopath C (2024). Drift of neural ensembles driven by slow fluctuations of intrinsic excitability. *eLife 12:RP88053*. doi:10.7554/elife.88053. **[abstract]**
- Desai NS, Rutherford LC, Turrigiano GG (1999). Plasticity in the intrinsic excitability of cortical pyramidal neurons. *Nature neuroscience 2:515-520*. doi:10.1038/9165. **[abstract]**
- DeSieno D (1988). Adding a conscience to competitive learning. *IEEE International Conference on Neural Networks*. doi:10.1109/icnn.1988.23839. **[listing only (Crossref)]**
- DeWeese MR, Wehr M, Zador AM (2003). Binary spiking in auditory cortex. *J Neurosci 23:7940-7949*. doi:10.1523/jneurosci.23-21-07940.2003. **[abstract]**
- Diamantaki M, Frey M, Berens P et al (2016). Sparse activity of identified dentate granule cells during spatial exploration. *eLife 5:e20252*. doi:10.7554/elife.20252. **[full text: counts of silent and active granule cells]**
- Dieni CV, Panichi R, Aimone JB et al (2016). Low excitatory innervation balances high intrinsic excitability of immature dentate neurons. *Nature communications 7:11313*. doi:10.1038/ncomms11313. **[abstract]**
- Disterhoft JF, Oh MM (2006). Learning, aging and intrinsic neuronal plasticity. *Trends in neurosciences 29:587-599*. doi:10.1016/j.tins.2006.08.005. **[abstract]**
- Doupe AJ (1997). Song- and order-selective neurons in the songbird anterior forebrain and their emergence during vocal development. *J Neurosci 17:1147-1167*. doi:10.1523/jneurosci.17-03-01147.1997. **[abstract]**
- Dumitru I, Paterlini M, Zamboni M et al (2025). Identification of proliferating neural progenitors in the adult human hippocampus. *Science 389:58-63*. doi:10.1126/science.adu9575. **[abstract]**
- Ellis AW, Lambon Ralph MA (2000). Age of acquisition effects in adult lexical processing reflect loss of plasticity in maturing systems: insights from connectionist networks. *Journal of experimental psychology. Learning, memory, and cognition 26:1103-1123*. doi:10.1037//0278-7393.26.5.1103. **[abstract]**
- Fauth M, Wörgötter F, Tetzlaff C (2015). Formation and Maintenance of Robust Long-Term Information Storage in the Presence of Synaptic Turnover. *PLoS computational biology 11:e1004684*. doi:10.1371/journal.pcbi.1004684. **[abstract]**
- Field RE, D'amour JA, Tremblay R et al (2020). Heterosynaptic Plasticity Determines the Set Point for Cortical Excitatory-Inhibitory Balance. *Neuron 106:842-854.e4*. doi:10.1016/j.neuron.2020.03.002. **[abstract]**
- Franjic D, Skarica M, Ma S et al (2022). Transcriptomic taxonomy and neurogenic trajectories of adult human, macaque, and pig hippocampal and entorhinal cells. *Neuron 110:452-469.e14*. doi:10.1016/j.neuron.2021.10.036. **[abstract]**
- Froemke RC, Merzenich MM, Schreiner CE (2007). A synaptic memory trace for cortical receptive field plasticity. *Nature 450:425-429*. doi:10.1038/nature06289. **[abstract]**
- Földiák P (1990). Forming sparse representations by local anti-Hebbian learning. *Biological cybernetics 64:165-170*. doi:10.1007/bf02331346. **[abstract]**
- Ge S, Yang CH, Hsu KS et al (2007). A critical period for enhanced synaptic plasticity in newly generated neurons of the adult brain. *Neuron 54:559-566*. doi:10.1016/j.neuron.2007.05.002. **[abstract]**
- Goold CP, Nicoll RA (2010). Single-cell optogenetic excitation drives homeostatic synaptic depression. *Neuron 68:512-528*. doi:10.1016/j.neuron.2010.09.020. **[abstract]**
- Grosmark AD, Buzsáki G (2016). Diversity in neural firing dynamics supports both rigid and learned hippocampal sequences. *Science 351:1440-1443*. doi:10.1126/science.aad1935. **[abstract]**
- Grossberg S (2013). Adaptive Resonance Theory: how a brain learns to consciously attend, learn, and recognize a changing world. *Neural Netw 37:1-47*. doi:10.1016/j.neunet.2012.09.017. **[abstract]**
- Grutzendler J, Kasthuri N, Gan WB (2002). Long-term dendritic spine stability in the adult cortex. *Nature 420:812-816*. doi:10.1038/nature01276. **[abstract]**
- Gwilliams L, King JR, Marantz A, Poeppel D (2022). Neural dynamics of phoneme sequences reveal position-invariant code for content and order. *Nature communications 13:6606*. doi:10.1038/s41467-022-34326-1. **[abstract]**
- Gütig R, Sompolinsky H (2006). The tempotron: a neuron that learns spike timing-based decisions. *Nature neuroscience 9:420-428*. doi:10.1038/nn1643. **[abstract]**
- Gütig R, Sompolinsky H (2009). Time-warp-invariant neuronal processing. *PLoS biology 7:e1000141*. doi:10.1371/journal.pbio.1000141. **[abstract]**
- Hahnloser RH, Kozhevnikov AA, Fee MS (2002). An ultra-sparse code underlies the generation of neural sequences in a songbird. *Nature 419:65-70*. doi:10.1038/nature00974. **[abstract]**
- Han JH, Kushner SA, Yiu AP et al (2007). Neuronal competition and selection during memory formation. *Science 316:457-460*. doi:10.1126/science.1139438. **[abstract]**
- Hansel C, Yuste R (2024). Neural ensembles: role of intrinsic excitability and its plasticity. *Frontiers in cellular neuroscience 18:1440588*. doi:10.3389/fncel.2024.1440588. **[abstract]**
- Hengen KB, Lambo ME, Van Hooser SD et al (2013). Firing rate homeostasis in visual cortex of freely behaving rodents. *Neuron 80:335-342*. doi:10.1016/j.neuron.2013.08.038. **[abstract]**
- Hengen KB, Torrado Pacheco A, McGregor JN et al (2016). Neuronal Firing Rate Homeostasis Is Inhibited by Sleep and Promoted by Wake. *Cell 165:180-191*. doi:10.1016/j.cell.2016.01.046. **[full text: set point, range of rates, time course of drop and rebound]**
- Hennequin G, Agnes EJ, Vogels TP (2017). Inhibitory Plasticity: Balance, Control, and Codependence. *Annual review of neuroscience 40:557-579*. doi:10.1146/annurev-neuro-072116-031005. **[abstract]**
- Hige T, Aso Y, Modi MN et al (2015). Heterosynaptic Plasticity Underlies Aversive Olfactory Learning in Drosophila. *Neuron 88:985-998*. doi:10.1016/j.neuron.2015.11.003. **[abstract]**
- Hill TC, Zito K (2013). LTP-induced long-term stabilization of individual nascent dendritic spines. *J Neurosci 33:678-686*. doi:10.1523/jneurosci.1404-12.2013. **[abstract]**
- Holtmaat A, Wilbrecht L, Knott GW et al (2006). Experience-dependent and cell-type-specific spine growth in the neocortex. *Nature 441:979-983*. doi:10.1038/nature04783. **[abstract]**
- Holtmaat AJ, Trachtenberg JT, Wilbrecht L et al (2005). Transient and persistent dendritic spines in the neocortex in vivo. *Neuron 45:279-291*. doi:10.1016/j.neuron.2005.01.003. **[abstract]**
- Honegger KS, Campbell RA, Turner GC (2011). Cellular-resolution population imaging reveals robust sparse coding in the Drosophila mushroom body. *J Neurosci 31:11772-11785*. doi:10.1523/jneurosci.1099-11.2011. **[abstract]**
- Hopfield JJ, Brody CD (2001). What is a moment? Transient synchrony as a collective mechanism for spatiotemporal integration. *PNAS 98:1282-1287*. doi:10.1073/pnas.98.3.1282. **[abstract]**
- Hromádka T, DeWeese MR, Zador AM (2008). Sparse representation of sounds in the unanesthetized auditory cortex. *PLoS biology 6:e16*. doi:10.1371/journal.pbio.0060016. **[full text: fraction active, unresponsive half, lognormal rates]**
- Ibata K, Sun Q, Turrigiano GG (2008). Rapid synaptic scaling induced by changes in postsynaptic firing. *Neuron 57:819-826*. doi:10.1016/j.neuron.2008.02.031. **[abstract]**
- Joseph A, Turrigiano GG (2017). All for One But Not One for All: Excitatory Synaptic Scaling and Intrinsic Excitability Are Coregulated by CaMKIV, Whereas Inhibitory Synaptic Scaling Is Under Independent Control. *J Neurosci 37:6778-6785*. doi:10.1523/jneurosci.0618-17.2017. **[abstract]**
- Keck T, Keller GB, Jacobsen RI et al (2013). Synaptic scaling and homeostatic plasticity in the mouse visual cortex in vivo. *Neuron 80:327-334*. doi:10.1016/j.neuron.2013.08.018. **[abstract]**
- Kee N, Teixeira CM, Wang AH, Frankland PW (2007). Preferential incorporation of adult-generated granule cells into spatial memory networks in the dentate gyrus. *Nature neuroscience 10:355-362*. doi:10.1038/nn1847. **[abstract]**
- Kilgard MP, Merzenich MM (2002). Order-sensitive plasticity in adult primary auditory cortex. *PNAS 99:3205-3209*. doi:10.1073/pnas.261705198. **[abstract]**
- Kirkwood A, Rioult MC, Bear MF (1996). Experience-dependent modification of synaptic plasticity in visual cortex. *Nature 381:526-528*. doi:10.1038/381526a0. **[abstract]**
- Kleinman M, Achille A, Soatto S (2023). Critical learning periods emerge even in deep linear networks. arXiv:2308.12221 (the page lists it as an ICLR 2024 spotlight). https://arxiv.org/abs/2308.12221. **[arXiv page; summary of the abstract]**
- Kozlov AS, Gentner TQ (2016). Central auditory neurons have composite receptive fields. *PNAS 113:1441-1446*. doi:10.1073/pnas.1506903113. **[abstract]**
- Kuhl PK, Conboy BT, Coffey-Corina S et al (2008). Phonetic learning as a pathway to language: new data and native language magnet theory expanded (NLM-e). *Phil Trans R Soc B 363:979-1000*. doi:10.1098/rstb.2007.2154. **[abstract]**
- Lazar A, Pipa G, Triesch J (2009). SORN: a self-organizing recurrent neural network. *Frontiers in computational neuroscience 3:23*. doi:10.3389/neuro.10.023.2009. **[abstract]**
- Lendvai B, Stern EA, Chen B, Svoboda K (2000). Experience-dependent plasticity of dendritic spines in the developing rat barrel cortex in vivo. *Nature 404:876-881*. doi:10.1038/35009107. **[abstract]**
- Leonard MK, Bouchard KE, Tang C, Chang EF (2015). Dynamic encoding of speech sequence probability in human temporal cortex. *J Neurosci 35:7203-7214*. doi:10.1523/jneurosci.4100-14.2015. **[abstract]**
- Leonard MK, Gwilliams L, Sellers KK et al (2024). Large-scale single-neuron speech sound encoding across the depth of human cortex. *Nature 626:593-602*. doi:10.1038/s41586-023-06839-2. **[abstract]**
- Lerner Y, Honey CJ, Silbert LJ, Hasson U (2011). Topographic mapping of a hierarchy of temporal receptive windows using a narrated story. *J Neurosci 31:2906-2915*. doi:10.1523/jneurosci.3684-10.2011. **[abstract]**
- Lewicki MS, Konishi M (1995). Mechanisms underlying the sensitivity of songbird forebrain neurons to temporal order. *PNAS 92:5582-5586*. doi:10.1073/pnas.92.12.5582. **[abstract]**
- Lin AC, Bygrave AM, de Calignon A et al (2014). Sparse, decorrelated odor coding in the mushroom body enhances learned odor discrimination. *Nature neuroscience 17:559-568*. doi:10.1038/nn.3660. **[abstract]**
- Linkenhoker BA, Knudsen EI (2002). Incremental training increases the plasticity of the auditory space map in adult barn owls. *Nature 419:293-296*. doi:10.1038/nature01002. **[abstract]**
- Lisman J, Cooper K, Sehgal M, Silva AJ (2018). Memory formation depends on both synapse-specific modifications of synaptic strength and cell-specific increases in excitability. *Nature neuroscience 21:309-314*. doi:10.1038/s41593-018-0076-6. **[full text: the sentences on homeostatic versus CREB-dependent excitability]**
- Litwin-Kumar A, Harris KD, Axel R et al (2017). Optimal Degrees of Synaptic Connectivity. *Neuron 93:1153-1164.e7*. doi:10.1016/j.neuron.2017.01.030. **[abstract]**
- Livneh Y, Adam Y, Mizrahi A (2014). Odor processing by adult-born neurons. *Neuron 81:1097-1110*. doi:10.1016/j.neuron.2014.01.007. **[abstract]**
- Loewenstein Y, Yanover U, Rumpel S (2015). Predicting the Dynamics of Network Connectivity in the Neocortex. *J Neurosci 35:12535-12544*. doi:10.1523/jneurosci.2917-14.2015. **[abstract]**
- London M, Häusser M (2005). Dendritic computation. *Annual Review of Neuroscience*. doi:10.1146/annurev.neuro.28.061604.135703. **[listing only (Crossref)]**
- Losonczy A, Magee JC (2006). Integrative properties of radial oblique dendrites in hippocampal CA1 pyramidal neurons. *Neuron 50:291-307*. doi:10.1016/j.neuron.2006.03.016. **[abstract]**
- Margoliash D (1983). Acoustic parameters underlying the responses of song-specific neurons in the white-crowned sparrow. *J Neurosci 3:1039-1057*. doi:10.1523/jneurosci.03-05-01039.1983. **[abstract]**
- Margoliash D, Fortune ES (1992). Temporal and harmonic combination-sensitive neurons in the zebra finch's HVc. *J Neurosci 12:4309-4326*. doi:10.1523/jneurosci.12-11-04309.1992. **[abstract]**
- Marín-Burgin A, Mongiat LA, Pardi MB, Schinder AF (2012). Unique processing during a period of high excitation/inhibition balance in adult-born neurons. *Science 335:1238-1242*. doi:10.1126/science.1214956. **[abstract]**
- Mau W, Hasselmo ME, Cai DJ (2020). The brain in motion: How ensemble fluidity drives memory-updating and flexibility. *eLife 9:e63550*. doi:10.7554/elife.63550. **[abstract]**
- McClelland JL, Thomas AG, McCandliss BD, Fiez JA (1999). Understanding failures of learning: Hebbian learning, competition for representational space, and some preliminary experimental data. *Progress in brain research 121:75-80*. doi:10.1016/s0079-6123(08)63068-x. **[listing only (no abstract in the record)]**
- McHugh SB, Lopes-Dos-Santos V, Gava GP et al (2022). Adult-born dentate granule cells promote hippocampal population sparsity. *Nature neuroscience 25:1481-1491*. doi:10.1038/s41593-022-01176-5. **[abstract]**
- Mesgarani N, Cheung C, Johnson K, Chang EF (2014). Phonetic feature encoding in human superior temporal gyrus. *Science 343:1006-1010*. doi:10.1126/science.1245994. **[abstract]**
- Mishra P, Narayanan R (2022). Conjunctive changes in multiple ion channels mediate activity-dependent intrinsic plasticity in hippocampal granule cells. *iScience 25:103922*. doi:10.1016/j.isci.2022.103922. **[abstract]**
- Mizuseki K, Buzsáki G (2013). Preconfigured, skewed distribution of firing rates in the hippocampus and entorhinal cortex. *Cell reports 4:1010-1021*. doi:10.1016/j.celrep.2013.07.039. **[abstract]**
- Mongiat LA, Espósito MS, Lombardi G, Schinder AF (2009). Reliable activation of immature neurons in the adult hippocampus. *PloS one 4:e5320*. doi:10.1371/journal.pone.0005320. **[abstract]**
- Moreno-Jiménez EP, Flor-García M, Terreros-Roncal J et al (2019). Adult hippocampal neurogenesis is abundant in neurologically healthy subjects and drops sharply in patients with Alzheimer's disease. *Nature medicine 25:554-560*. doi:10.1038/s41591-019-0375-9. **[abstract]**
- Mower GD (1991). The effect of dark rearing on the time course of the critical period in cat visual cortex. *Brain research. Developmental brain research 58:151-158*. doi:10.1016/0165-3806(91)90001-y. **[abstract]**
- Moyer JR, Thompson LT, Disterhoft JF (1996). Trace eyeblink conditioning increases CA1 excitability in a transient and learning-specific manner. *J Neurosci 16:5536-5546*. doi:10.1523/jneurosci.16-17-05536.1996. **[abstract]**
- Nakashiba T, Cushman JD, Pelkey KA et al (2012). Young dentate granule cells mediate pattern separation, whereas old granule cells facilitate pattern completion. *Cell 149:188-201*. doi:10.1016/j.cell.2012.01.046. **[abstract]**
- Norman-Haignere SV, Long LK, Devinsky O et al (2022). Multiscale temporal integration organizes hierarchical computation in human auditory cortex. *Nature human behaviour 6:455-469*. doi:10.1038/s41562-021-01261-y. **[abstract]**
- O'Neill WE, Suga N (1979). Target range-sensitive neurons in the auditory cortex of the mustache bat. *Science 203:69-73*. doi:10.1126/science.758681. **[abstract]**
- Oh MM, Kuo AG, Wu WW et al (2003). Watermaze learning enhances excitability of CA1 pyramidal neurons. *Journal of neurophysiology 90:2171-2179*. doi:10.1152/jn.01177.2002. **[abstract]**
- Perez-Orive J, Mazor O, Turner GC et al (2002). Oscillations and sparsening of odor representations in the mushroom body. *Science 297:359-365*. doi:10.1126/science.1070502. **[abstract]**
- Pignatelli M, Ryan TJ, Roy DS et al (2019). Engram Cell Excitability State Determines the Efficacy of Memory Retrieval. *Neuron 101:274-284.e5*. doi:10.1016/j.neuron.2018.11.029. **[abstract]**
- Pizzorusso T, Medini P, Berardi N et al (2002). Reactivation of ocular dominance plasticity in the adult visual cortex. *Science 298:1248-1251*. doi:10.1126/science.1072699. **[abstract]**
- Poirazi P, Brannon T, Mel BW (2003). Pyramidal neuron as two-layer neural network. *Neuron 37:989-999*. doi:10.1016/s0896-6273(03)00149-1. **[abstract]**
- Polsky A, Mel BW, Schiller J (2004). Computational subunits in thin dendrites of pyramidal cells. *Nature neuroscience 7:621-627*. doi:10.1038/nn1253. **[abstract]**
- Poo C, Isaacson JS (2009). Odor representations in olfactory cortex: "sparse" coding, global inhibition, and oscillations. *Neuron 62:850-861*. doi:10.1016/j.neuron.2009.05.022. **[abstract]**
- Quiroga RQ, Kreiman G, Koch C, Fried I (2008). Sparse but not 'grandmother-cell' coding in the medial temporal lobe. *Trends in cognitive sciences 12:87-91*. doi:10.1016/j.tics.2007.12.003. **[abstract]**
- Rashid AJ, Yan C, Mercaldo V et al (2016). Competition between engrams influences fear memory formation and recall. *Science 353:383-387*. doi:10.1126/science.aaf0594. **[abstract]**
- Rauschecker JP, Tian B, Hauser M (1995). Processing of complex sounds in the macaque nonprimary auditory cortex. *Science 268:111-114*. doi:10.1126/science.7701330. **[abstract]**
- Roxin A, Brunel N, Hansel D et al (2011). On the distribution of firing rates in networks of cortical neurons. *J Neurosci 31:16217-16226*. doi:10.1523/jneurosci.1677-11.2011. **[abstract]**
- Saar D, Grossman Y, Barkai E (1998). Reduced after-hyperpolarization in rat piriform cortex pyramidal neurons is associated with increased learning capability during operant conditioning. *The European journal of neuroscience 10:1518-1523*. doi:10.1046/j.1460-9568.1998.00149.x. **[abstract]**
- Sadagopan S, Wang X (2009). Nonlinear spectrotemporal interactions underlying selectivity for complex sounds in auditory cortex. *J Neurosci 29:11192-11202*. doi:10.1523/jneurosci.1286-09.2009. **[abstract]**
- Schmidt-Hieber C, Jonas P, Bischofberger J (2004). Enhanced synaptic plasticity in newly generated granule cells of the adult hippocampus. *Nature 429:184-187*. doi:10.1038/nature02553. **[abstract]**
- Sehgal M, Zhou M, Lavi A et al (2018). Memory allocation mechanisms underlie memory linking across time. *Neurobiology of learning and memory 153:21-25*. doi:10.1016/j.nlm.2018.02.021. **[abstract]**
- Seidenberg MS, Zevin JD (2006). Connectionist models in developmental cognitive neuroscience: critical periods and the paradox of success. In *Processes of Change in Brain and Cognitive Development*. doi:10.1093/oso/9780198568742.003.0025. **[listing only (Crossref)]**
- Slomowitz E, Styr B, Vertkin I et al (2015). Interplay between population firing stability and single neuron dynamics in hippocampal networks. *eLife 4*. doi:10.7554/elife.04378. **[full text: population recovery at 1 and 2 days, single-neuron rates]**
- Song S, Miller KD, Abbott LF (2000). Competitive Hebbian learning through spike-timing-dependent synaptic plasticity. *Nature neuroscience 3:919-926*. doi:10.1038/78829. **[abstract]**
- Sorrells SF, Paredes MF, Cebrian-Silla A et al (2018). Human hippocampal neurogenesis drops sharply in children to undetectable levels in adults. *Nature 555:377-381*. doi:10.1038/nature25975. **[abstract]**
- Stettler DD, Axel R (2009). Representations of odor in the piriform cortex. *Neuron 63:854-864*. doi:10.1016/j.neuron.2009.09.005. **[abstract]**
- Suga N, O'Neill WE, Manabe T (1978). Cortical neurons sensitive to combinations of information-bearing elements of biosonar signals in the mustache bat. *Science 200:778-781*. doi:10.1126/science.644320. **[abstract]**
- Titley HK, Brunel N, Hansel C (2017). Toward a Neurocentric View of Learning. *Neuron 95:19-32*. doi:10.1016/j.neuron.2017.05.021. **[abstract]**
- Torrado Pacheco A, Bottorff J, Gao Y, Turrigiano GG (2021). Sleep Promotes Downward Firing Rate Homeostasis. *Neuron 109:530-544.e6*. doi:10.1016/j.neuron.2020.11.001. **[abstract]**
- Toyoizumi T, Kaneko M, Stryker MP, Miller KD (2014). Modeling the dynamic interaction of Hebbian and homeostatic plasticity. *Neuron 84:497-510*. doi:10.1016/j.neuron.2014.09.036. **[abstract]**
- Toyoizumi T, Miyamoto H, Yazaki-Sugiyama Y et al (2013). A theory of the transition to critical period plasticity: inhibition selectively suppresses spontaneous activity. *Neuron 80:51-63*. doi:10.1016/j.neuron.2013.07.022. **[abstract]**
- Trachtenberg JT, Chen BE, Knott GW et al (2002). Long-term in vivo imaging of experience-dependent synaptic plasticity in adult cortex. *Nature 420:788-794*. doi:10.1038/nature01273. **[abstract]**
- Triesch J (2007). Synergies between intrinsic and synaptic plasticity mechanisms. *Neural computation 19:885-909*. doi:10.1162/neco.2007.19.4.885. **[abstract]**
- Trojanowski NF, Bottorff J, Turrigiano GG (2021). Activity labeling in vivo using CaMPARI2 reveals intrinsic and synaptic differences between neurons with high and low firing rate set points. *Neuron 109:663-676.e5*. doi:10.1016/j.neuron.2020.11.027. **[abstract]**
- Turrigiano G (2012). Homeostatic synaptic plasticity: local and global mechanisms for stabilizing neuronal function. *Cold Spring Harbor perspectives in biology 4:a005736*. doi:10.1101/cshperspect.a005736. **[abstract]**
- Turrigiano GG (2008). The self-tuning neuron: synaptic scaling of excitatory synapses. *Cell 135:422-435*. doi:10.1016/j.cell.2008.10.008. **[abstract]**
- Turrigiano GG, Leslie KR, Desai NS et al (1998). Activity-dependent scaling of quantal amplitude in neocortical neurons. *Nature 391:892-896*. doi:10.1038/36103. **[abstract]**
- Vallabha GK, McClelland JL (2007). Success and failure of new speech category learning in adulthood: consequences of learned Hebbian attractors in topographic maps. *Cognitive, affective & behavioral neuroscience 7:53-73*. doi:10.3758/cabn.7.1.53. **[abstract]**
- Vinje WE, Gallant JL (2000). Sparse coding and decorrelation in primary visual cortex during natural vision. *Science 287:1273-1276*. doi:10.1126/science.287.5456.1273. **[abstract]**
- Vogels TP, Sprekeler H, Zenke F et al (2011). Inhibitory plasticity balances excitation and inhibition in sensory pathways and memory networks. *Science 334:1569-1573*. doi:10.1126/science.1211095. **[abstract]**
- Wallace JL, Wienisch M, Murthy VN (2017). Development and Refinement of Functional Properties of Adult-Born Neurons. *Neuron 96:883-896.e7*. doi:10.1016/j.neuron.2017.09.039. **[abstract]**
- Waydo S, Kraskov A, Quian Quiroga R et al (2006). Sparse representation in the human medial temporal lobe. *J Neurosci 26:10232-10234*. doi:10.1523/jneurosci.2101-06.2006. **[abstract]**
- Wen W, Prada AM, Turrigiano GG (2025). Modular arrangement of synaptic and intrinsic homeostatic plasticity within visual cortical circuits. *PNAS 122:e2504775122*. doi:10.1073/pnas.2504775122. **[abstract]**
- Wu CH, Ramos R, Katz DB, Turrigiano GG (2021). Homeostatic synaptic scaling establishes the specificity of an associative memory. *Curr Biol 31:2274-2285.e5*. doi:10.1016/j.cub.2021.03.024. **[abstract]**
- Wu YK, Hengen KB, Turrigiano GG, Gjorgjieva J (2020). Homeostatic mechanisms regulate distinct aspects of cortical circuit dynamics. *PNAS 117:24514-24525*. doi:10.1073/pnas.1918368117. **[abstract]**
- Xu T, Yu X, Perlik AJ et al (2009). Rapid formation and selective stabilization of synapses for enduring motor memories. *Nature 462:915-919*. doi:10.1038/nature08389. **[abstract, and one full-text passage on spines kept into adulthood]**
- Yang G, Pan F, Gan WB (2009). Stably maintained dendritic spines are associated with lifelong memories. *Nature 462:920-924*. doi:10.1038/nature08577. **[full text: survival of new spines, young and adult]**
- Yassin L, Benedetti BL, Jouhanneau JS et al (2010). An embedded subnetwork of highly active neurons in the neocortex. *Neuron 68:1043-1050*. doi:10.1016/j.neuron.2010.11.029. **[abstract]**
- Yasumatsu N, Matsuzaki M, Miyazaki T et al (2008). Principles of long-term dynamics of dendritic spines. *J Neurosci 28:13592-13608*. doi:10.1523/jneurosci.0603-08.2008. **[abstract]**
- Yiu AP, Mercaldo V, Yan C et al (2014). Neurons are recruited to a memory trace based on relative neuronal excitability immediately before training. *Neuron 83:722-735*. doi:10.1016/j.neuron.2014.07.017. **[abstract]**
- Zenke F, Agnes EJ, Gerstner W (2015). Diverse synaptic plasticity mechanisms orchestrated to form and retrieve memories in spiking neural networks. *Nature communications 6:6922*. doi:10.1038/ncomms7922. **[abstract]**
- Zenke F, Gerstner W (2017). Hebbian plasticity requires compensatory processes on multiple timescales. *Phil Trans R Soc B 372:20160259*. doi:10.1098/rstb.2016.0259. **[abstract]**
- Zenke F, Gerstner W, Ganguli S (2017). The temporal paradox of Hebbian learning and homeostatic plasticity. *Current opinion in neurobiology 43:166-176*. doi:10.1016/j.conb.2017.03.015. **[abstract]**
- Zenke F, Hennequin G, Gerstner W (2013). Synaptic plasticity in neural networks needs homeostasis with a fast rate detector. *PLoS computational biology 9:e1003330*. doi:10.1371/journal.pcbi.1003330. **[abstract]**
- Zevin JD, Seidenberg MS (2002). Age of acquisition effects in word reading and other tasks. *Journal of Memory and Language*. doi:10.1006/jmla.2001.2834. **[listing only (Crossref)]**
- Zhou X, de Villers-Sidani E, Panizzutti R, Merzenich MM (2010). Successive-signal biasing for a learned sound sequence. *PNAS 107:14839-14844*. doi:10.1073/pnas.1009433107. **[abstract]**
- Zuo Y, Lin A, Chang P, Gan WB (2005). Development of long-term dendritic spine stability in diverse regions of cerebral cortex. *Neuron 46:181-189*. doi:10.1016/j.neuron.2005.04.001. **[abstract]**
