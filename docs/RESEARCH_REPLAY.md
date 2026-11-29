# Replay selection: what sleep chooses to consolidate, and by what local signal (literature survey, 2026-11-29)

The question: which recent experiences do animals and people replay and consolidate during sleep or rest, and what
local signal makes that choice? It comes from our sleep result. Replaying every unit's fast-link moments 10 times
each keeps a name taught three times through 300 later sentences (0.91 against 0.66 without sleep). When the sleep
comes after the 300 ordinary sentences too and replays all of them, the gain mostly goes (0.70). Uniform replay of
whatever was heard favours the last stretch of life. This survey looks for the biological rule for what gets tagged
for replay, in a form we can build as a local per-unit or per-synapse signal, with numbers.

Evidence tags:

- **[F]**: read in full text, or a substantial part of it, in this session.
- **[A]**: from the abstract, a search summary or a secondary source (a review) only.
- **[M]**: recalled from the literature and not re-checked in this session.
- **[I]**: my own inference.

Status words: *established* means replicated across labs or methods. *Likely* means consistent but rests on few
labs or small n. *Contested* means there are conflicting results or failed replications.

Time mapping used throughout **[I]**: one heard sentence is about 3–6 s of speech, so 300 sentences are about
15–30 min. An eligibility trace (1–5 s) is about one sentence. A synaptic tag (about 1 h) is about 600–1200
sentences. The behavioural-tagging sweet spot (30 min to 2 h) is about 300–2400 sentences. In biological time our
name was taught 15–30 min before sleep, well inside every window below.

---

## 0. Short answer

1. **No evidence was found that brains replay "everything since the last sleep" uniformly.** Sleep replay is
   biased toward the following, roughly in order of evidence:
   - novelty: familiar experience gets little replay;
   - salience, and especially reward *change*;
   - the number of times an experience was already reactivated while awake (the best single predictor in the two
     most direct rodent studies, R = 0.86 and R² = 0.55);
   - in humans, memories that are still weak (likely, with caveats).
2. **The brain does have frequency and recency biases.** More laps on a track give more sleep replay, and CA1
   reactivation favours the last hour. Novelty discounting and awake tagging counter them, and awake replay actively
   favours places *not* recently visited.
3. **The local signals, from fast to slow:**
   - a seconds-long eligibility trace gated by a neuromodulator burst (dopamine, noradrenaline);
   - a synaptic tag lasting about 1 h (up to 2–3 h) that is made durable when plasticity-related proteins arrive.
     The proteins are made after a novelty or dopamine event within roughly ±30 min to 2 h;
   - at circuit level, a count of awake sharp-wave-ripple reactivations, proposed to leave an excitability trace on
     the cells involved that is "unmasked" in sleep.
4. **In our terms [I]:** give each fast-link moment a tag that grows with how much it surprised the unit's slow link
   and shrinks with the unit's familiarity. Spend a *fixed* sleep budget in proportion to the tags. A frequent unit's
   total share then grows roughly with the log of its frequency, not linearly. Interleave replays generated from the
   slow links of similar units so that old knowledge is not overwritten.

---

## 1. Synaptic tagging and capture (STC), and behavioural tagging

### 1.1 Established

- **The core finding.** A weak tetanus gives early LTP that decays within hours. It also sets a local tag that does
  not need protein synthesis. A strong tetanus to another input of the same neurons triggers synthesis of
  plasticity-related proteins (PRPs). The tagged weak synapse captures them and its potentiation becomes late LTP,
  defined as lasting at least 4–6 h and needing protein synthesis. In the original report the tag decayed within
  3 h [A].
- **The window is asymmetric.**
  - Up to about 1 h when the weak event comes first (weak-before-strong): the tag decays before PRPs arrive.
  - 2–3 h when the strong event comes first (strong-before-weak): the PRPs persist and wait for a tag.
  - The window is thought to track how long early LTP takes to decay [F, Dunsmoor et al. 2022 review].
- **Locality.** Glutamatergic transmission sets the tag. Tagged synapses compete for a limited supply of PRPs, and
  weakly stimulated synapses close together on the same dendritic branch win over those on other branches [F, review].
- **The trigger for PRPs.** Dopamine D1/D5 receptor activation, and in some protocols β-adrenergic activation
  [F, review]. The captured product in one recent behavioural-tagging study was new PKMζ synthesis in hippocampus [A].
- **Time constant.** A review of three-factor rules gives about **1 h** for synaptic tagging, against 0.2–2 s for
  eligibility traces [F, Gerstner et al. 2018].

### 1.2 Behavioural tagging (STC at the level of the animal), established in rodents

- **Inhibitory avoidance.** Weak inhibitory-avoidance training gives only short-term memory. Exploring a *novel*
  (not familiar) open field close in time turns it into a 24 h memory. The groups were tested with exploration
  30, 60 or 120 min before training [A], and also after it [M]. The effect needs protein synthesis induced by the
  exploration, and D1/D5 and β-adrenergic receptors [A, Moncada & Viola 2007].
- **Many tasks.** The same holds across hippocampal and cortical tasks, with a critical window; exploration
  delayed to 4 h had no effect [A, Ballarini et al. 2009].
- **Everyday spatial memory (event arena).** Novelty before *or* after weak encoding rescues 24 h place memory.
  Blocking hippocampal D1/D5 receptors or protein synthesis within 15 min of the exploration prevents both the
  persistent memory and late LTP [A, Wang, Redondo & Morris 2010].
- **Novelty 30 min after encoding.**
  - It rescues 24 h memory, and locus coeruleus TH+ neurons carry the effect [A, Takeuchi et al. 2016].
  - Photo-activating them mimics novelty and is blocked by D1/D5 antagonists but not by β-blockers, which suggests
    that the LC co-releases dopamine.
  - Inactivating the VTA did not block the effect [F, review].
- **Numbers from the review.**
  - Five minutes of novelty is enough.
  - The sweet spot between the weak and the strong event is about 30 min to 2 h; there is no effect beyond about 3 h.
  - The strong event must engage the same neural system as the weak one (a novel taste rescues a weak taste
    aversion, an open field does not) [F].

### 1.3 Likely and contested

- **Children (likely).** A story heard minutes before a *novel* music lesson was remembered better at 24 h; a
  story heard 4 h before was not. A figure encoded 1 h before or after a novel science lesson was kept up to 45 days
  [F, review].
- **Adults (mixed).**
  - Fear conditioning to one category retroactively and proactively strengthens memory for other exemplars of
    that category, but only when the test comes after a delay (6 h or 24 h), not immediately [F, review].
  - **The enhancement disappears when the earlier items were repeated three times**: only weak traces are rescued.
  - A reward version works.
  - Novelty from virtual reality 45 min after encoding helped only participants with ADHD, and one study found no
    retroactive effect [F, review].
- **Which system supplies the dopamine (contested).**
  - LC or VTA: LC targets give a broader time window than VTA targets [F, review].
  - One proposal [M]: "common" novelty works through the VTA and "distinct" novelty through the LC
    (Duszkiewicz et al. 2019).
- **Selectivity (likely, theory).**
  - Noradrenaline plus *high local glutamate* engages low-affinity β-receptors and creates "hotspots" that are
    strengthened.
  - The same noradrenaline suppresses weakly active inputs through α2 receptors (GANE). This explains why arousal
    does not boost every tag [F, review].
- **How a tag survives until sleep hours later (open).** Three candidates:
  1. The captured late LTP itself.
  2. An excitability trace. Memories 5 h apart share CA1 ensembles and memories 7 days apart do not; CA1 cells
     stay more excitable 5 h after an experience [A, Cai et al. 2016].
  3. Awake-replay tagging (section 2.3).

### 1.4 What to build, strength, test

- **Build [I].**
  - Each fast-link write m of unit u sets a tag equal to the size of the change the write would make to what the
    unit retrieves: tag_m = 1 − cos(F_m, S_u).
  - The tag decays with τ_tag ≈ 600–1200 sentences (about 1 h).
  - A global "PRP" pulse P(t) = max(0, surprise of the whole sentence − θ) decays with τ_P ≈ 1–2 h.
  - Capture accumulates a durable priority c_m += tag_m(t)·P(t). Sleep spends its budget in proportion to c_m, and
    tags that were never captured fade.
- **Biology's strength.** Cellular STC: established (slices and in vivo). Behavioural tagging: established in
  rodents, likely in children, mixed in adults. **Using a captured tag to choose *replay* is my inference**: STC is
  evidence about which traces persist, not about what gets replayed.
- **Cheap test.**
  - Setup: 3× name, then 300 sentences, then sleep. Compare uniform replay with replay ∝ c_m at the *same total
    number of replays*.
  - Predicted: name retention rises from 0.70 toward 0.85.
  - Diagnostic signature: words heard in the roughly 30 sentences after the name lessons should be kept better than
    words from sentences 200–300 (the "penumbra"). Without a penumbra the capture term adds nothing over the plain tag.

---

## 2. Replay selection in the hippocampus (rodents and humans)

### 2.1 Novelty and familiarity: established

- **Novel tracks.** Coordinated activity and reactivation are highest on novel tracks and fall as the track becomes
  familiar over days [A/M, Cheng & Frank 2008].
- **Duration after novelty.** After a *novel* experience, assemblies reactivate in sleep for **up to 10 h, with a
  half-maximum around 6 h**. Reactivation after familiar environments is limited [A, Giri et al. 2019]. This
  contrasts with older reports of reactivation fading within the first 10–30 min of sleep [M, Kudrimoti et al. 1999].
- **Re-exposure to two tracks.** In sleep the *less familiar* track was replayed more: **0.037 against 0.027
  events/s** (p = 0.002), and 0.019 against 0.010 in quiet rest [F, Huelin Gorriz et al. 2023].
- **Novelty in CA3, recency in CA1.** Rats explored five rooms in order (rooms 2 and 4 novel), 10 min each with
  5 min rests. CA3 reactivation tracked **novelty**; CA1 reactivation tracked **recency**: the earliest rooms,
  about an hour before the post-rest, had regression weights below zero. The groups are small (5–12 cells per room
  in CA3) and the room order was fixed [F, preprint 2023].
- **Dopamine.** Burst stimulation of dopaminergic fibres while mice explored novel environments increased later
  reactivation in rest and sleep (D1/D5-dependent) and the persistence of the memory [A, McNamara et al. 2014].

### 2.2 Reward and reward change: established for change, likely for reward as such

- **Rewarded trials.** SWR rate and reactivation are higher after rewarded than unrewarded trials during learning
  [M/A, Singer & Frank 2009].
- **Reward change.** Only *reverse* replay changes with reward: its rate rises when the reward is increased and
  falls when it is decreased; forward replay is unchanged [A, Ambrose et al. 2016]. A later study found that reward
  raises the rate of reverse replay toward the rewarding place and the fidelity of forward replay [A]. Silencing VTA
  dopamine neurons left the ripple increase at increased reward intact. It caused aberrant increases where the
  reward was unchanged, so dopamine localises replay [A, eLife reviewed preprint 2024].
- **Reward size.** The proportion of post-learning replay correlates with reward size. Disrupting ripples during
  post-learning rest impaired memory only for highly rewarded locations [A, Michon et al. 2019].
- **Humans.**
  - Hippocampal patterns of high-reward contexts were preferentially reactivated in 10 min of post-learning rest,
    and the number of reactivations predicted retention [A, Gruber et al. 2016].
  - Resting SN/VTA–hippocampus connectivity also predicted retention.
- **Against "replay what is wanted".**
  - Replay was biased *away* from the motivationally preferred outcome: food-restricted rats chose food on about
    90% of trials while replay favoured the water arm [A, Carey et al. 2019].
  - Previous goals got about **2×** the replay rate, and this lasted two trial blocks after behaviour had moved on.
    Replay of the current goal grew only gradually with reward experience (trial-by-trial R² 0.01–0.03)
    [F, Gillespie et al. 2021].
- **Emotional material in humans (contested).**
  - Two meta-analyses find no overall sleep advantage for emotional over neutral memories: 31 studies
    [A, Lipinska et al. 2019], and k = 22 sleep–wake comparisons [A, Schäfer et al. 2020].
  - A subset of eight studies hints at an effect of REM sleep.

### 2.3 Amount of experience, and awake replay as the tag: likely

This is the most direct answer to "by what signal".

- **Awake replay predicts sleep replay** [F, preprint of Yang et al. 2024].
  - 26 sessions, 6 mice.
  - About **33% of awake SWRs** were significant maze replays, mostly of the trial in which they occurred.
  - The trial distribution of post-task *sleep* replay correlated with the trial distribution of awake replay at
    **R = 0.86**.
  - In a regression, awake replay was by far the strongest predictor. The number of theta cycles was weak;
    replay in pre-task sleep and theta power were not significant.
  - The authors propose that awake SWRs tag experiences for consolidation.
- **Lap count and cumulative awake replay** [F, Huelin Gorriz et al. 2023].
  - 4 rats, 19 sessions. Track 1: 16 laps; track 2: 1–8 laps.
  - Sleep replay in the first 30 min of cumulative sleep: **0.031 against 0.0185 events/s**, about 56 against 33
    events.
  - Awake replays during the run: 53 ± 35 against 9.5 ± 8.5.
  - Across 76 cases the **cumulative number of awake replays explained R² = 0.55** of the sleep replay rate. Time on
    track explained 0.35, theta sequences 0.39 and the awake replay *rate* 0.22.
  - Sleep replay decayed slowly over sleep with a similar slope on both tracks, so the bias persisted.
  - Recency was confounded with track and not tested.
- **The proposed mechanism** [F, van der Meer & Bendor 2025].
  - The awake replay *rate* stays the same or falls as laps accumulate, while sleep replay rises with laps; only the
    *cumulative* number of awake replays tracks it.
  - The hypothesis: cortico-hippocampal circuits keep a latent excitability that grows with the number of awake
    replays (the tag) and is unmasked in sleep up-states. It is untested.
- **Caveats.** Small n (4–6 animals per study). In both studies reward came on every lap or trial, so reward and
  repetition are not separated.

### 2.4 Recency: awake replay is anti-recency; for sleep replay it is not shown

- **Awake replay avoids the recent** [F, Gillespie et al. 2021].
  - Arms not visited in the last ≥5 trials were replayed more than arms visited 1–2 trials ago (R² 0.01–0.03 per
    rat).
  - The arm just left was replayed **below chance**.
  - **35–47%** of all SWRs were remote replays.
- **Within a session**, replay did not preferentially show the most experienced trajectories, and it built
  never-taken shortcuts [A, Gupta et al. 2010].
- **Humans (MEG).** After reward feedback, replay of the *other* task environment grew with the time since it was
  last experienced: a "memory preservation" signal. Before choices, replay of the current environment grew when
  planning paid off [F abstract and introduction, Wimmer et al. 2023].
- **The opposing bias.** CA1 sleep reactivation within a session favours the last hour (section 2.1). Nothing found
  tests whether *sleep* replay over days favours not-recently-rehearsed memories.

### 2.5 Weakly learned items in humans: likely, with caveats

- **Rest replay.** In fMRI rest after learning 15 objects, the less well remembered items were replayed more. Replay
  predicted memory gains only in participants who slept during the ~12 h interval [A, Schapiro et al. 2018].
- **Targeted memory reactivation (TMR).** Cues during sleep help on average (91 experiments, N = 2004)
  [A, Hu et al. 2020]:

  | Stage | Hedges' g | 95% CI |
  |---|---|---|
  | All sleep pooled | 0.29 | 0.21–0.38 |
  | Slow-wave sleep | 0.27 | 0.20–0.35 |
  | NREM stage 2 | 0.32 | 0.04–0.60 |
  | REM | no effect | — |
  | Wake | no effect | — |

  The TMR benefit goes to items poorly recalled before sleep, with none for near-perfect ones
  [A, Creery et al. 2015; Cairney et al. 2016].
- **Spindles** preferentially consolidate weakly encoded memories [A, Denis et al. 2021]. Behavioural tagging
  leaves items repeated 3× unrescued (section 1.3).
- **Contested.**
  - Many studies split learners at the median after the fact, which confounds weak items with weak learners.
  - An inverted U has been proposed, with middling memories gaining most [A].
  - "Sleep favours what you expect to need" [A, Wilhelm et al. 2011] failed a replication [A, Ashton et al. 2021].

### 2.6 Replay counts per memory per sleep

| Quantity | Value | Source |
|---|---|---|
| SWR rate in NREM, human (similar in rodents) | ~12/min (stage 2 ~9, stage 3 ~15) | [A, preprint, epilepsy patients] |
| Share of awake SWRs that are significant replays | ~33% | [F, Yang et al.] |
| Sleep replay of one track, first 30 min of sleep | 0.019–0.037 events/s, ~33–67 events | [F, Huelin Gorriz et al.] |
| Awake replays of one track during the run | ~10 (1–8 laps) to ~53 (16 laps) | [F, Huelin Gorriz et al.] |
| Duration of reactivation after a novel experience | up to 10 h, half-max ~6 h | [A, Giri et al.] |
| CLS model: offline reinstatement per training trial | p = 0.1 per day, × trace strength | [F, McClelland et al. 1995] |
| CLS model: reinstatements of one fresh 15-trial item | ~1.5/day, falling to ~0.15/day at 10 weeks | [F, McClelland et al. 1995] |

**[I]** A memory (one track) gets tens of replays per sleep. In the CLS fit to monkey data a single *trial* has
only about a 10% chance per night when fresh. Our "10 replays of every moment" is generous per moment and spread
evenly. The biology spends a bounded budget unevenly.

### 2.7 What to build, strength, tests

- **Build, three alternatives [I].**
  - **(a) Familiarity discount.** Weight each moment by the novelty of its unit, ν_u = 1/(1 + n_u/n0), where n_u is
    the unit's lifetime number of soundings and n0 ≈ 3–10. The biology gives the direction (novel ≫ familiar,
    falling over days) but no per-exposure constant.
  - **(b) Awake reactivation counter.** At each pause (sentence end), re-evoke the 1–3 moments with the highest tag
    (about a third of awake SWRs are replays, mostly of the current trial) and add a_m += 1 for each. Sleep spends a
    fixed budget ∝ a_m. Because the tags are novelty-weighted, a frequent word's share grows sublinearly.
  - **(c) Weakness.** Set w_m = 1 − sim(what S_u retrieves, F_m), which goes to zero for moments the slow link
    already reproduces.
- **Strength.** (a) established; (b) likely (two labs, 2023–24, small n; the mechanism is hypothetical); (c) likely
  in humans and contested in detail.
- **Cheap tests.** All at an equal total replay budget, after 3× name and 300 sentences:

  | Test | Change | Predicted name retention (baseline 0.70) | Also check |
  |---|---|---|---|
  | T2a | familiarity weighting | ≥0.85 | common-word naming unchanged (±0.02) |
  | T2b | awake counter | ≈ T2a | a_m of the name's moments stays high after its lessons |
  | T2c | weakness weighting | ≈ T2a | well-learned words may slip slightly |
  | Control | uniform random subsample to the same budget | ≈0.70 | separates selection from budget |
  | Negative control | tag decaying with recency only (τ ≈ 50 sentences) | ≤0.70 | shows recency is the wrong axis |

---

## 3. Machine learning's prioritised replay and its biological reading

### 3.1 Prioritised experience replay (PER) [F, Schaul et al. 2016]

- **Priority and sampling.**
  - Priority p_i = |δ_i| + ε, where δ is the TD error.
  - Sampling P(i) = p_i^α / Σ_k p_k^α; α = 0 is uniform.
  - The rank-based variant uses p_i = 1/rank(i).
  - The bias is corrected with importance weights (N·P(i))^−β, β annealed linearly to 1.
- **Chosen values.** α = 0.6, β0 = 0.4 for the proportional variant; α = 0.7, β0 = 0.5 for the rank-based one.
- **New transitions** enter at the current *maximal* priority, so every experience is replayed at least once.
- **Results.**
  - Better than uniform replay on 41 of 49 Atari games.
  - The median human-normalised score rose from 48% to 106%; with Double DQN, from 111% to 128%.
  - Learning was about twice as fast.
- **The authors' own biological motivation.** They cite hippocampal replay being more frequent for rewarded sequences
  and for high-TD-error experiences, and they note a rat asymmetry in favour of positive errors.
- **Their warnings.** Greedy TD-error replay loses diversity; they suggest stochastic sampling, possibly mixed with a
  novelty measure, and a fraction of uniform samples.

### 3.2 Prioritised memory access, "gain × need" [F, Mattar & Daw 2018]

- **Priority.** The priority of a backup is its expected value, EVB = Gain × Need.
  - *Gain*: how much the backup would improve the policy at that state. It is large behind the agent after a
    surprise.
  - *Need*: the discounted expected future occupancy of the state, from a successor representation. It is large
    ahead of the agent.
- **Simulation settings.** 20 planning steps at the start and at the end of each episode. A minimum gain of
  10⁻¹⁰ stands for "persistent uncertainty".
- **Predictions.**
  - Significant replay falls as a task becomes familiar, because gain shrinks.
  - Reverse replay rises after a reward increase and falls after a decrease, which fits the reward-change data above.
  - Replay propagates value backward after surprises.
- **Contested.** The need term says replay should favour states the animal is *about to* use. Three results argue
  against it in memory tasks:
  - previous goals and long-unvisited arms dominate replay, and replay does not predict the next choice
    [F, Gillespie et al. 2021];
  - replay favours the non-preferred outcome [A, Carey et al. 2019];
  - post-feedback human replay favours the least-recent environment [F abstract, Wimmer et al. 2023].
  A 2025 opinion finds only marginal evidence for an online planning role. It favours *offline prioritised learning*
  plus *tagging* [F, van der Meer & Bendor 2025].

### 3.3 Continual learning

- **Reservoir sampling** keeps a uniform sample over the whole past, which is the opposite of recency. A buffer
  holding a *single example per class* still improved generalisation by 7–17%. With very small buffers, reservoir
  sampling can lose whole classes, and balanced writing does better [A, Chaudhry et al. 2019].
- **Selective replay [M, Isele & Cosgun 2018].** Buffers chosen by surprise (TD error) or by reward retained old
  tasks *worse* than buffers chosen to match the input distribution or to maximise coverage. Surprise picks what is
  new, not what is at risk.
- **Mixing [M, Rolnick et al. 2019, CLEAR].** About a 50/50 mix of new and replayed experience prevented forgetting
  in reinforcement learning.
- **Generative replay [M, Shin et al. 2017; van de Ven et al. 2020].** The model regenerates old content, so no
  data need to be stored. Replaying *internal* (hidden-layer) representations through feedback connections,
  gated by context, scaled to harder benchmarks.
- **Sleep-like Hebbian replay [A, Tadros et al. 2022].** A sleep phase with noisy input and local unsupervised
  Hebbian plasticity, between ordinary training phases, recovered old tasks that new training had overwritten.

### 3.4 Which of these have biological support

| Idea | Biological support |
|---|---|
| Priority by surprise or prediction error | **Likely**: reward-change effects on reverse replay, novelty effects, dopamine |
| Priority by "need" (future use) | **Contested** |
| Every new experience replayed at least once (max-priority entry) | **Not supported**: in the CLS fit a fresh trial has ~10%/night |
| Uniform over the whole past (reservoir) | **Not supported as such** (CA1 recency bias), but replay of long-unvisited places looks like a coverage term |
| Generative replay from the slow store | **Likely in theory**: spontaneous cortical reactivation, REM; direct data are thin |

### 3.5 What to build, strength, test

- **Build [I].**
  - A moment's gain is how much its replay would change the unit's retrieval: g_m = 1 − cos(S_u, F_m), the local
    prediction error.
  - Need is the unit's expected future use (its running frequency).
  - Sample replays with P ∝ (g_m·need_u^λ)^α, α ≈ 0.6, under a fixed budget.
  - Add 10–20% uniform samples over the stored moments to keep diversity.
- **Strength.** The surprise part is likely. The need part is contested for memory and probably *harmful* for rare
  names [I].
- **Cheap test.**
  - T3a: gain-only sampling (λ = 0, α = 0.6) against α = 0, both at the same budget. Predicted: the name rises to
    about 0.85.
  - T3b: gain × need (λ = 1). Predicted: the name is *lower* than in T3a and common words are slightly better.
  - The pair tells whether need is worth having at all.

---

## 4. Interference: how consolidation avoids overwriting the old

### 4.1 Complementary learning systems: the 1995 numbers [F, McClelland, McNaughton & O'Reilly 1995]

- **The penguin demonstration.** A semantic network was trained 500 epochs on a base corpus, then taught that a
  penguin is a bird that swims but cannot fly.
  - *Focused* learning (only penguin facts, up to 100 presentations) learns fast but damages the 15 existing
    "can" facts.
  - *Interleaved* learning (penguin added to the full corpus) learns slowly with almost no interference.
  - The damage falls on output units where the old answer differs from the penguin's.
- **Fit to monkey consolidation data.**
  - Cortical learning rate ε = 0.03.
  - Hippocampal trace decay D = 0.025 per day; the trace is down to one sixth at 10 weeks.
  - Offline reinstatement probability r = 0.1 per training trial per day, multiplied by the trace's current
    strength. **Selection here is proportional to residual trace strength: a slowly decaying, recency-weighted
    choice.**
  - Background (old) experience continued throughout: **250 background items, each sampled with p = 0.2 per day,
    about 50 old items a day.** Against them, a fresh 15-trial discrimination got about 1.5 reinstatements a day.
    Old content therefore outnumbers new replays by an order of magnitude [I, from these numbers].
  - Total cortical trials per item came to 25–63.
- **Two-compartment summary.** dS_c/dt = C·S_h(t)·(1 − S_c) − D_c·S_c, with C = ε·r. In the fitted table,
  hippocampal decay rates range from about 0.25/day (a rodent study with a gradient of days) to about 0.001/day
  (human electroconvulsive-therapy data spanning years). This is my reading of a garbled table extraction.

### 4.2 Later results

- **Schema-consistent knowledge** can be absorbed quickly. Updated CLS allows replay prioritised by reward, novelty
  and relevance [M, Kumaran, Hassabis & McClelland 2016].
- **Similarity-weighted interleaving (SWIL)** [F, Saxena, Shobe & McNaughton 2022].
  - Setup: a network trained to 87% on nine Fashion-MNIST classes learns a new "boot" class.
  - Full interleaving used 54,000 old and new images per epoch. SWIL used **350** images per epoch, old classes
    weighted by cosine similarity of their mean penultimate-layer activation to the new class.
  - SWIL gave the same new-class learning and similar interference with the similar classes (sneaker, sandal).
  - **Memory reduction 154×, speedup 77×.** Gains grow with the number of known classes.
  - Proposed brain mechanism: a new event leaves an *excitability trace* on the cortical neurons it overlaps. In
    sleep, hippocampus-driven reactivation of the new event is interleaved with spontaneous reactivation of
    pre-existing attractors **in proportion to their overlap** with it.
- **NREM and REM alternation** [A, Singh, Norman & Schapiro 2022, model].
  - In NREM a tightly coupled hippocampus helps the cortex reinstate *recent* patterns.
  - In REM a loosely coupled cortex explores its own *remote* attractors.
  - The alternation gives graceful continual learning. Without the cortex replaying its own content, old knowledge
    is overwritten. This is a prediction; it is not yet tested in animals.
- **Spiking thalamocortical models** [M, González et al. 2020] show spontaneous sleep replay reactivating old *and*
  new memories and reducing their interference.
- **Downscaling as passive selection** [A, de Vivo et al. 2017].
  - Over sleep, cortical axon–spine interfaces shrink by about **18%** on average (6,920 synapses), in proportion to
    their size.
  - The **largest ~20% are largely spared**.
  - Pups show a larger effect (about 34%). SWRs in sleep broadly depress hippocampal synapses [M, Norimoto et al. 2018].

### 4.3 What fraction of replay is of older memories?

| Measure | Value | Source |
|---|---|---|
| Awake SWRs that replay remote arms | 35–47%; previous goals ~20% of pre-choice remote replay | [F, Gillespie et al.] |
| Sleep after re-exposure, share of the familiar track | about 42% (newer, less familiar track about 58%) | [I], from the rates in [F, Huelin Gorriz et al.] |
| CA1 reactivation of rooms about 1 h old | none | [F, preprint 2023] |
| CA3 reactivation | follows novelty, not age | [F, preprint 2023] |
| CLS model, old to new offline exposure | ~50 old items/day against ~1.5 reinstatements per fresh item | [F] |
| Awake replay of a remote environment | common | [M, Karlsson & Frank 2009] |

**Gap:** no measurement was found of the share of *sleep* replay devoted to days-old memories in rodents.

### 4.4 What to build, strength, tests

- **Build [I].**
  - **Similarity-weighted old replay.** For each replayed new moment of unit u, also replay the *slow-link* pattern
    of the k ≈ 5 units whose slow links are most similar to F_m, about one old replay per new one (SWIL; CLEAR's
    ≈ 1:1).
  - **A REM-like phase.** Every unit replays its own slow link, which anchors the lifetime average against the
    recent stretch.
  - **Downscaling.** After sleep, shrink this sleep's slow-link increments by about 18% except for the top 20% by tag.
- **Strength.** Interleaving: established as theory and in machine learning; biological data on the old-replay share
  are thin. Downscaling: established (structural evidence), its selectivity likely.
- **Cheap tests.** Score both the name and the 300-item vocabulary test, using vocabulary learned before the 300
  sentences.
  - T4a, similarity-weighted old replay. Predicted: the name unchanged or slightly up; old vocabulary up.
  - T4b, REM-like self-replay. Predicted: smaller drift of common words' slow links toward the last stretch.
  - T4c, downscaling. Predicted: a small rise for the name and less noise in competing units.

---

## 5. Prediction error and surprise as a synaptic tag: neuromodulators and their time courses

### 5.1 Time courses

| Signal and site | Window | Status |
|---|---|---|
| Dopamine at striatal spines after a 1 s pairing | works if it starts during the pairing (best at −0.4 s) or up to +1 s; not at −2 s or +4 s; trace ≈ 1 s | established [F, Gerstner review of Yagishita et al. 2014] |
| Noradrenaline, cortical LTP trace | NE works at ≤5 s delay, not at 10 s; trace ≈ 5–10 s | likely [F, review of He et al. 2015] |
| Serotonin, cortical LTD trace | works at ≤2.5 s, not at 5 s; trace ≈ 3 s | likely [F, review of He et al. 2015] |
| Dopamine at hippocampal CA1 | if started within about 1 min, turns timing-dependent depression into potentiation (169 ± 16%); not if started 10 or 30 min later; perfused for 10–12 min, so not phasic | established in slices [A + F review, Brzosko et al. 2015] |
| Plateau-driven plasticity in CA1 | input 1–2 s before or after a plateau potential is potentiated; flag ≈ 2 s | established [F, review of Bittner et al. 2017] |
| Synaptic tag | ≈ 1 h; up to 1 h weak-before-strong, 2–3 h strong-before-weak | established [F] |
| Behavioural tag | sweet spot 30 min–2 h, none beyond 3 h; blockers effective within 15 min of novelty | established in rodents [F, A] |
| LC noradrenaline in NREM | infraslow oscillation ~30–50 s (~0.02 Hz); spindles on the descending phases | likely [A, Kjaerby et al. 2022] |
| Acetylcholine | high in wake and REM, low in NREM; raising it during slow-wave sleep blocks declarative consolidation | established [M, Hasselmo 1999; Gais & Born 2004] |
| Dopamine and replay | reward-responsive VTA units fire with *awake* SWR replay; this coupling is reduced in post-task NREM | likely [A, Gomperts et al. 2015] |

On LC noradrenaline: reducing the amplitude of the oscillation impairs memory, while optogenetic LC suppression,
which induces a noradrenaline descent, improves it.

### 5.2 Prediction error and human memory

- Events with large *unsigned* reward prediction errors are encoded more strongly. They also act as event
  boundaries that break the sequential linking across them [A, Rouhani et al. 2020].
- A model assigns signed errors to linking and unsigned errors to segmentation, carried by different brainstem
  nuclei [A, 2024].
- Positive prediction errors during choice strengthen encoding [M, Jang et al. 2019].

### 5.3 Reading [I]

Neuromodulators decide *at encoding* (seconds) and *at capture* (tens of minutes). During NREM sleep acetylcholine
is low and noradrenaline is low and oscillating, and the coupling of dopamine units to replay is reduced. So the
selection in sleep must ride on traces left during waking: tags, excitability, awake-replay counts. It is not
computed afresh in sleep. This agrees with section 2.3.

### 5.4 What to build, strength, test

- **Build [I], a three-factor tag.**
  - An eligibility e_m that lives about one sentence.
  - A *local* prediction error, the unit's own mismatch 1 − cos(F_m, S_u).
  - An optional *global* broadcast M(t), the whole learner's surprise in this sentence, like LC or VTA.
  - tag_m = e_m · PE_local · (1 + g·M) is set at write time. Section 1 then gives its slow life (≈1 h) and capture.
- **Strength.** That surprise gates plasticity: established, at seconds to minutes. That it decides *replay* in
  sleep: likely, through awake tagging.
- **Cheap test.** T5: the local prediction error alone against local × global (g = 1). Predicted: local alone
  recovers most of the name's loss. The global term adds the penumbra (neighbouring sentences kept better) and is
  worth keeping only if that appears.

---

## 6. Ranking: the top five for our sleep

Ranked by biological strength × expected effect on the 0.70 failure × cost **[I]**.

1. **Novelty and surprise-weighted replay under a fixed budget.** The tag is the unit's local prediction error times
   its familiarity discount (sections 2.1, 3.1, 5.1).
   - Biology: established (novel ≫ familiar; reward *change* drives reverse replay; dopamine/LC novelty).
   - Cost: a few lines.
   - Prediction: name ≥0.85 with ordinary words unchanged; the largest single gain.
2. **Awake reactivation counter as the sleep tag** (section 2.3).
   - Biology: likely (R = 0.86 and R² = 0.55 in two labs, 2023–24).
   - Cost: small. It also gives some consolidation while awake.
   - Prediction: like 1, and it makes the sleep share of frequent words grow sublinearly.
3. **Weak-memory priority**, replay ∝ 1 − how well the slow link already reproduces the moment (section 2.5).
   - Biology: likely in humans, contested in detail.
   - Cost: trivial.
   - Prediction: helps the name; it can starve well-learned words, so pair it with 4.
4. **Interleaving with similarity-weighted old replay, plus a REM-like self-replay phase** (section 4).
   - Biology: strong in theory and machine learning, thin in direct data.
   - Cost: moderate.
   - Prediction: protects old vocabulary more than it helps the name.
5. **Tag and capture with a global novelty pulse** (section 1).
   - Biology: established in rodents; its use for *replay* choice is an inference.
   - Cost: moderate.
   - Prediction: adds the penumbra signature, which is a good organic diagnostic.

Not in the five: downscaling of this sleep's increments, sparing the top 20% (established structurally, small
expected effect), and gain × need (need is contested and probably works against rare names).

**First experiment [I].**
- Arms: rule 1 + rule 3 combined, uniform replay, and the uniform-subsample control, all at an equal replay
  budget.
- Schedule: 3× name, then 300 sentences, then sleep.
- Report: the name and the 300-item tests, over 3 seeds.
- What would falsify the biology-based expectation: a subsample control that recovers as much as the tagged
  rule. That would mean the loss came from the *amount* of replay, not from *what* was replayed.

---

## 7. Sources

Tags as above. Abstract-only items are marked [A] and memory-only items [M].

**Tagging and capture**
- Frey & Morris 1997, *Nature* 385:533, synaptic tagging and LTP [A]: https://www.nature.com/articles/385533a0
- Redondo & Morris 2011, *Nat Rev Neurosci*, "Making memories last" [M]: https://doi.org/10.1038/nrn2963
- Dunsmoor, Murty, Clewett, Phelps & Davachi 2022, *Trends Cogn Sci* 26:782, "Tag and capture" [F]:
  https://doi.org/10.1016/j.tics.2022.06.009
- Moncada & Viola 2007, *J Neurosci* 27:7476, behavioural tagging [A]:
  https://pmc.ncbi.nlm.nih.gov/articles/pmid/17626208
- Ballarini et al. 2009, *PNAS*, behavioural tagging is general [A]: https://pmc.ncbi.nlm.nih.gov/articles/2732837
- Wang, Redondo & Morris 2010, *PNAS*, STC and everyday memory [A]: https://pmc.ncbi.nlm.nih.gov/articles/PMC2984182
- Takeuchi et al. 2016, *Nature*, locus coeruleus and dopaminergic consolidation [A]:
  https://doi.org/10.1038/nature19325
- Duszkiewicz et al. 2019, *Trends Neurosci*, novelty and dopamine, two systems [M]:
  https://doi.org/10.1016/j.tins.2018.10.002
- Cai et al. 2016, *Nature*, shared ensembles for memories 5 h apart [A]: https://pubmed.ncbi.nlm.nih.gov/27251287

**Replay selection**
- Yang et al. 2024, *Science*, selection of experience by SWRs (preprint read) [F]:
  https://pmc.ncbi.nlm.nih.gov/articles/PMC10659301/
- Huelin Gorriz, Takigawa & Bendor 2023, *Nat Commun* 14:8157 [F]: https://doi.org/10.1038/s41467-023-43939-z
- van der Meer & Bendor 2025, *Trends Neurosci*, "Awake replay: off the clock but on the job" [F]:
  https://discovery.ucl.ac.uk/id/eprint/10206993/
- Gillespie et al. 2021, *Neuron*, replay reflects past experience, not the next choice (preprint read) [F]:
  https://www.biorxiv.org/content/10.1101/2021.03.09.434621v2
- Giri et al. 2019, *J Neurosci* 39:866, reactivation for hours after novelty [A]:
  https://www.jneurosci.org/content/39/5/866
- Novelty (CA3) and temporal distance (CA1) in post-experience reactivation, preprint 2023 [F]:
  https://www.biorxiv.org/content/10.1101/2023.12.17.572075
- Cheng & Frank 2008, *Neuron* 57:303, new experiences enhance coordinated activity [A/M]:
  https://doi.org/10.1016/j.neuron.2007.11.035
- Kudrimoti, Barnes & McNaughton 1999, *J Neurosci* 19:4090 [M]: https://doi.org/10.1523/JNEUROSCI.19-10-04090.1999
- Singer & Frank 2009, *Neuron* 64:910, rewarded outcomes enhance reactivation [M/A]:
  https://pmc.ncbi.nlm.nih.gov/articles/PMC2807414
- Ambrose, Pfeiffer & Foster 2016, *Neuron*, reverse replay and changing reward [A]:
  https://pmc.ncbi.nlm.nih.gov/articles/PMC6013068
- Reward rate and fidelity of reverse and forward replay, 2020 [A]: https://pmc.ncbi.nlm.nih.gov/articles/PMC6955321
- Dopamine signalling and spatial localisation of replay, *eLife* reviewed preprint 2024 [A]:
  https://elifesciences.org/reviewed-preprints/99678
- Michon et al. 2019, *Curr Biol*, replay for highly rewarded locations [A]: https://ouci.dntb.gov.ua/works/42znn6W4
- Carey, Tanaka & van der Meer 2019, *Nat Neurosci*, replay away from the preferred outcome [A]:
  https://doi.org/10.1038/s41593-019-0464-6
- Gupta et al. 2010, *Neuron*, replay is not a simple function of experience [A/M]:
  https://doi.org/10.1016/j.neuron.2010.01.034
- Karlsson & Frank 2009, *Nat Neurosci*, awake replay of remote experiences [M]: https://doi.org/10.1038/nn.2344
- McNamara et al. 2014, *Nat Neurosci*, dopaminergic neurons promote reactivation [A]:
  https://doi.org/10.1038/nn.3843
- Gomperts, Kloosterman & Wilson 2015, *eLife*, VTA neurons and hippocampal reactivation [A]:
  https://pubmed.ncbi.nlm.nih.gov/26465113/
- Human hippocampal SWR rates in NREM, bioRxiv [A]: https://www.biorxiv.org/content/10.1101/702894v1.full-text

**Humans**
- Schapiro et al. 2018, *Nat Commun*, rest replay prioritises weak items [A]:
  https://pmc.ncbi.nlm.nih.gov/articles/PMC6156217
- Gruber et al. 2016, *Neuron*, post-learning reactivation of rewarding events [A]:
  https://pmc.ncbi.nlm.nih.gov/articles/PMC4777629
- Wimmer, Liu, McNamee & Dolan 2023, *PNAS*, replay for planning and memory preservation [F, abstract and intro]:
  https://doi.org/10.1073/pnas.2205211120
- Hu, Cheng, Chiu & Paller 2020, *Psychol Bull*, TMR meta-analysis [A]: https://pmc.ncbi.nlm.nih.gov/articles/PMC7144680
- Creery et al. 2015, *Sleep*, TMR depends on prior learning [A]: https://pmc.ncbi.nlm.nih.gov/articles/PMC4402655
- Cairney et al. 2016, *Sleep*, TMR benefit contingent on accuracy [A/M]: https://doi.org/10.5665/sleep.5772
- Denis et al. 2021, *J Neurosci*, spindles consolidate weakly encoded memories [A]:
  https://www.biorxiv.org/content/10.1101/2020.04.03.022434
- Denis et al. 2020, *Learn Mem*, item exposure and visualisation success [A]:
  https://eprints.whiterose.ac.uk/202363/
- Wilhelm et al. 2011, *J Neurosci*, future relevance [A]: https://pubmed.ncbi.nlm.nih.gov/21289163/
- Ashton et al. 2021, *PLOS ONE*, failed replication [A]: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8568116/
- Lipinska et al. 2019, *Front Psychol*, emotional memory meta-analysis [A]:
  https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2019.01014/full
- Schäfer et al. 2020, emotional recognition memory meta-analysis [A]:
  https://researchportal.bath.ac.uk/en/publications/sleeps-impact-on-emotional-recognition-memory-a-meta-analysis-of-
- Rouhani, Norman, Niv & Bornstein 2020, *Cognition*, reward prediction errors and event boundaries [A]:
  https://pubmed.ncbi.nlm.nih.gov/32563083/
- Jang et al. 2019, *Nat Hum Behav*, positive prediction errors strengthen encoding [M] (no link checked)

**Machine learning**
- Schaul et al. 2016, prioritised experience replay [F]: https://arxiv.org/abs/1511.05952
- Mattar & Daw 2018, *Nat Neurosci*, prioritised memory access [F, parts]:
  https://pmc.ncbi.nlm.nih.gov/articles/PMC6203620
- Chaudhry et al. 2019, tiny episodic memories [A]: https://arxiv.org/abs/1902.10486
- Isele & Cosgun 2018, selective experience replay [M]: https://arxiv.org/abs/1802.10269
- Rolnick et al. 2019, experience replay for continual learning (CLEAR) [M]: https://arxiv.org/abs/1811.11682
- Shin et al. 2017, deep generative replay [M]: https://arxiv.org/abs/1705.08690
- van de Ven, Siegelmann & Tolias 2020, *Nat Commun*, brain-inspired replay [M]:
  https://doi.org/10.1038/s41467-020-17866-2
- Tadros et al. 2022, *Nat Commun*, sleep-like unsupervised replay [A]: https://doi.org/10.1038/s41467-022-34938-7

**Interference and consolidation**
- McClelland, McNaughton & O'Reilly 1995, *Psychol Rev*, CLS [F]:
  https://stanford.edu/~jlmcc/papers/McCMcNaughtonOReilly95.pdf
- Kumaran, Hassabis & McClelland 2016, *Trends Cogn Sci*, CLS updated [M]:
  https://doi.org/10.1016/j.tics.2016.05.004
- Saxena, Shobe & McNaughton 2022, *PNAS*, similarity-weighted interleaved learning [F]:
  https://doi.org/10.1073/pnas.2115229119
- Singh, Norman & Schapiro 2022, *PNAS*, NREM/REM model [A]: https://pmc.ncbi.nlm.nih.gov/articles/PMC9636926
- González et al. 2020, *eLife*, can sleep protect memories from catastrophic forgetting [M]:
  https://doi.org/10.7554/eLife.51005
- de Vivo et al. 2017, *Science*, synaptic scaling across wake and sleep [A]: https://pubmed.ncbi.nlm.nih.gov/28154076/

**Neuromodulators**
- Gerstner et al. 2018, *Front Neural Circuits*, eligibility traces [F]:
  https://www.frontiersin.org/journals/neural-circuits/articles/10.3389/fncir.2018.00053/full
- Brzosko, Schultz & Paulsen 2015, *eLife*, retroactive modulation of STDP by dopamine [A]:
  https://elifesciences.org/articles/09685
- Kjaerby et al. 2022, *Nat Neurosci*, noradrenaline oscillations in NREM sleep [A]:
  https://www.doi.org/10.1038/s41593-022-01102-9
- Hasselmo 1999, *Trends Cogn Sci*, acetylcholine and consolidation [M]:
  https://doi.org/10.1016/S1364-6613(99)01365-0
- Gais & Born 2004, *PNAS*, low acetylcholine during slow-wave sleep [M]: https://doi.org/10.1073/pnas.0305404101
- Stickgold & Walker 2013, *Nat Neurosci*, sleep-dependent memory triage [M]: https://doi.org/10.1038/nn.3303
