# Two papers read at Kris's request (2026-11-30 12:00)

Kris asked for a brief account of two papers, their references, and an honest reading of how useful their approaches
are to this project. Read by an agent (generic queries only); my reading of usefulness follows. Paper 1 was read in
full (arXiv v1, all 78 references); paper 2 only in its abstract, its reference list (Crossref) and a press account
(the publisher refused automated access): what it argues in detail is not known here.

## 1. Moreno-Bote, Haefner, Galiano-Landeira, Yang & Maldonado (2026), "How intrinsic motivation underlies embodied open-ended behavior"

arXiv:2601.10276 (q-bio.NC), January 2026; a journal version (Cell Press *Trends* format, November 2026, per Kris) not
confirmed by the agent.

**What it is**: a perspective that argues for the authors' own theory. Reward maximisation alone would collapse
behaviour into a few habits, yet infants babble and animals explore; so one permanent intrinsic objective sits at the
top (keep the future varied: the "maximum occupancy principle", MOP), with drives (thirst) and goals (plans) as
temporary helpers and rewards as means. Four theories are written as one equation over future action-state path
entropy, V = Σ γ^t E[H(π(·|s)) + α H(p(·|s,a))]: empowerment (α < 0), information gain (α ≫ 1), the free energy
principle (α ≫ 1 with a homeostatic prior), MOP (α = 1), each with its failure case (the dark room, the noisy TV, the
"grand roulette"). The body enters as states never to be entered (injury). A hypothesis: dopamine reports how
surprising an action was, −log π(a|s). No new data; one qualitative simulation from the authors' earlier work.

**References (78)**: MOP (Ramírez-Ruiz et al. 2024, Nature Communications), empowerment, active inference, curiosity
(Gottlieb et al. 2013; Kidd & Hayden 2015; Pathak 2017), dopamine (Schultz, Bromberg-Martin & Hikosaka, Markowitz
2023), novelty circuits (Ahmadlou 2021; Foley 2014), simulated bodies. Not cited: Hebbian or local learning,
developmental robotics (Oudeyer), infant language.

**For us, honestly**:
- MOP as written needs a value over future paths (a Bellman recursion) and a chosen α: a written global objective,
  which our rule 1 counts as hand-wired. Not adoptable as it is.
- Useful as framing: it names why the retired novelty drive was wrong (an information-gain drive is captured by
  noisy, unpredictable sources; the childhood's overheard adults and screens are exactly such sources), and it agrees
  with our stance that babbling and exploration are not reward-driven.
- One concrete, local idea to keep in mind: **the surprise of the chosen action as the third factor** (−log of the
  chosen saccade's probability under the gaze map's own competition). A hypothesis in the paper, supported only
  indirectly; candidate for the gaze, after its organic check.
- A measure to log, never to optimise: the variety (entropy) of saccades and of babbled sounds across the childhood.
- Nothing on our open problems (a word inside a sentence, function words winning, when to take a turn).

## 2. Devia, Jara Do Nascimento, Madariaga, Maldonado, Murúa & Vergara (2024), "Exploring biological challenges in building a thinking machine"

*Cognitive Systems Research* 87, 101260. doi:10.1016/j.cogsys.2024.101260 (preprint SSRN 4660873).

**What it is**: a perspective comparing cortex's canonical microcircuit with current AI on architecture, learning and
energy; argues for learning not aimed at a goal, connections that never freeze, and local rather than global rules.
No model or experiment, as far as the abstract shows.

**References (about 94)**: canonical microcircuits (Douglas & Martin; Bastos 2012; Potjans & Diesmann), deep nets as
brain models (Yamins; Richards 2019), brain-plausible backpropagation (Lillicrap; Sacramento; forward-forward),
spike-based rules (Masquelier 2007), the free energy principle, empowerment (Klyubin 2005), **the authors' energy
homeostasis principle** (Vergara et al. 2019; Vicencio-Jiménez et al. 2022; Jaras et al. 2021, 2023), pruning (Faust
et al. 2021; microglia), Zador 2019.

**For us, honestly**:
- Its stance is the one this project already holds (local rules, plasticity that never stops, no task objective):
  agreement, not a new tool.
- The concrete thread is in the authors' earlier work: **the energy homeostasis principle** (each neuron keeps its
  synapses within an energy budget; scaling stronger when energy is short). It is the biological ground the scaling
  plan needs for how many links a unit keeps (today a hand-set fan of 128; docs/SCALE.md section 7 point 3 asks for a
  budget set by an energy limit), and possibly a cost that keeps an always-active unit from winning (the "the" problem;
  our homeostasis may already do this). To read in full: Vergara et al. 2019; Jaras et al. 2023.
- Faust et al. 2021 is a good citation for activity-dependent pruning.

Both papers share an author (P. E. Maldonado) and cite the same energy homeostasis paper: one research circle, not two
independent sources.

## 3. The groups' papers with models (read 12:20 at Kris's question "did they build any model?")

Read by an agent, mostly through page summaries; the Jaras 2021 preprint's methods and results read directly.
- **Ramírez-Ruiz, Grytskyy, Mastrogiuseppe, Habib & Moreno-Bote 2024**, Nat Commun 15:6368 (doi:10.1038/s41467-024-49711-1).
  Real modelling, of agents, not neurons: MOP agents planned by value iteration on a known model (grid world with
  food, predator and prey, cartpole, an agent with a pet and a fence) and a MuJoCo quadruped trained by soft
  actor-critic with no reward. They explore the four rooms where a reward agent stays by one food source and a random
  walker dies; empowerment agents shuttle between two places; expected-free-energy agents collapse to fixed policies
  (proved). Mostly plots, no benchmark. Global: planning or backpropagation.
- **Vergara et al. 2019**, Front Comput Neurosci 13:49 (doi:10.3389/fncom.2019.00049): the energy homeostasis
  principle as hypothesis and theory; conceptual equations, a proposed culture experiment not run; no simulation, no
  data.
- **Jaras, Harada, Orchard, Maldonado & Vergara 2021**, Eur J Neurosci 54:5249 (doi:10.1111/ejn.15326): one
  energy-dependent leaky integrate-and-fire neuron (an ATP pool with production and costs per second and per spike;
  reset voltage a function of ATP), fitted to one recorded pyramidal cell: spike coincidence 0.61 against 0.55 for a
  plain LIF; ATP moved only about 0.4% at 36 Hz; lowering the ATP set point (an ALS proxy) raised firing from about 17
  to 31-43 Hz.
- **Jaras, Orchard, Maldonado & Vergara 2025**, PLoS Comput Biol 21:e1013148 (doi:10.1371/journal.pcbi.1013148): 500
  such neurons, all-to-all (NEST), additive STDP whose potentiation is multiplied by the postsynaptic neuron's own
  energy, exp(−η(A_H − A)/A_H). The equilibrium energy is A_H(1 + ln α/η), independent of production; without the
  coupling rates go to the ceiling and weights saturate; with it rates and weights fall; under impaired production
  subpopulations fall silent, then the network oscillates. No task, no learning measured, no data to compare, no
  pruning, one size. **Local**: a three-factor rule with the neuron's own energy as the third factor.
- **Vicencio-Jiménez, Villalobos, Maldonado & Vergara 2022**, Front Syst Neurosci 15:782781: theory (energy against
  free energy); predicts that synaptic scaling depends on glucose; no model or data.

**What we can take**: the 2025 rule, potentiation gated by the neuron's own energy store, is local, costs one number a
unit, and gives a closed-form operating point: a candidate for setting each unit's link budget and activity by an
energy limit instead of the hand-set fan (docs/SCALE.md section 7 point 3), after its organic check. Cautions from
their own results: the energy signal is weak unless η is large, and under scarcity whole subpopulations go silent (a
failure to watch for at scale). None of their papers tests pruning, growth or sparse links.
