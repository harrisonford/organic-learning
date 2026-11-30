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
