# Architecture: what the neurons are and how the parts fit (2026-12-02)

Kris (2026-12-02): *"qué neurona component estamos usando? usamos una librería, la iteramos? no entiendo siquiera qué
neurona usas para la arquitectura"*. This page answers that, for the two brains that exist now.

## No library: our own code
There is no neural-network library (no PyTorch, no TensorFlow, no spiking simulator). Everything is written here in
NumPy, and on the GPU with CuPy (one hand-written kernel for the sparse drive). Nothing computes a gradient; every change
to a synapse is computed from what its two ends (and, for three-factor rules, one more local signal) are doing.

## The neuron: a rate unit with inhibition, homeostasis and grown links
Every "unit" in the brains is a **rate neuron**: its output is a firing rate (a number >= 0), not spikes. One unit:

- **Drive**: the sum of its input lines times its link strengths (D = W·x), on inputs scaled to unit length.
- **Held back by homeostasis**: a unit that has been busier than the layer's average is held back in proportion (the
  homeostasis of a cell's firing rate; organic/grown.py `homeo`).
- **Shared inhibition**: one inhibitory unit per layer sums the layer's activity and holds every unit back by a gain
  times the mean; the activity is where that loop comes to rest, solved exactly (organic/grown.py `settle`). With the
  usual gain about 3 units in 1,000 answer: a sparse code, like a cortical layer under feedback inhibition.
- **An evidence floor** (since 2026-12-01): a unit answers only if its drive stands above its own usual drive by a
  few spreads (adaptation to the input's statistics, as stimulus-specific adaptation does).
- **Traces**: what a unit did fades over time constants (10 ms to seconds), and the traces are what learning and
  short-term memory read.

Its **links grow**: a unit is born with links to a share of its input lines at chance strengths; when it answers, its
links move towards the input it saw (Hebbian, competitive: the more it stood above the inhibition, the more), at a rate
that falls with its own use (it matures); the weakest links are pruned to a budget and new ones are tried at chance
places (overproduction and pruning, as in development). organic/grown.py.

The **developing brain** (organic/develop.py) uses the same kind of unit in sparse areas on the GPU: born with 0.35 of
its adult links, overshooting to 1.5 times and pruned by each unit's maturity, new links going to active lines;
activity every 10 ms, learning summed over 100 ms; areas stacked by their time constants; up to 262,144 units and 79
million synapses at 0.87 times the clock on the RTX 3070.

Other cells that are not layers of such units: the **drive to speak** is one leaky stochastic integrator (as the
marmoset model of vocal turn-taking: Takahashi et al.; Grijseels et al. 2024); the **offset unit** and the **turn's
weight** (three-factor learning, 2026-12-01); the **word forms** (one unit per word, formed by use, linked by Hebb to
sound and sight); the **hand** (key units with a mirror map, a chain of transitions and competitive queuing,
2026-12-02).

## The page's brain (kid-a live), part by part
| part | what it is | file |
|---|---|---|
| cochlea | 64 bands, power to the 0.3, 100 frames a second | organic/cochlea.py, organic/live.py LiveEar |
| front adaptation | the background's level and spread followed both ways (a low quantile); a sound is what stands above | organic/stream.py `bg_k`, `bg_q` |
| sound units ("kinds") | grown layers of rate units: singles, pairs, triples of moments; evidence floor | organic/grown.py, organic/stream.py |
| eye | fixed saliency and saccades (colliculus-like), a cortex of 4,096 codes learned by Hebb and decorrelation | organic/eye.py, organic/cortex*.py |
| association | sound units to what the eye holds (Hebb on traces); recall of a picture from a sound or typed letters | organic/stream.py, organic/live.py |
| word forms | a run of keys read twice becomes a unit, linked to sound and sight; the template of a word | organic/word_forms.py |
| channels | heard, read, seen: each weighed by its surprise, divided by their sum | organic/stream.py `_choose_by_channels` |
| hand | key by key: mirror map, chain, plans from templates, practice | organic/hand.py |
| drive and turns | when to speak: a drive, arousal by voices, an offset unit learned from replies, an end-of-turn predictor | organic/stream.py |
| pace | each word typed in the time it was heard | organic/word_forms.py `keep_time` |
| recall display | a recall shown when it builds up and stands out, held | organic/live.py `_settles` |

Size: about 25,000 units and 54 million synapses (220 MB), raised on 66,628 moments (34 hours of speech) from open
data (docs/ROADMAP.md, the deck).

## Iterating the neuron itself (open)
The rate unit is a choice for speed at this scale, not a finding. Finer neuron dynamics that biology suggests and that
could be tried, each measured like any other mechanism:
1. **Spikes** (leaky integrate-and-fire or adaptive exponential, Brette & Gerstner 2005; Izhikevich 2003) with
   spike-timing-dependent plasticity: timing codes and sequence learning (Fiete et al. 2010). Costs: about 10-100 times
   the compute.
2. **Separate excitatory and inhibitory cells** (Dale's law) instead of one inhibitory unit per layer: inhibitory
   plasticity (Vogels et al. 2011), oscillations.
3. **Dendrites**: a unit with a basal (feedforward) and an apical (top-down, predictive) compartment, the apical one
   gating plasticity (Larkum 2013; Urbanczik & Senn 2014; the spiking HTM of Bouhadjar et al. 2022): prediction and
   sequence context in single cells, what the stacked areas lack.
4. **Adaptation currents** per unit (spike-frequency adaptation): fatigue and novelty in each cell.
5. **Neuromodulators** as global signals (dopamine for the three-factor rules, acetylcholine for attention, noradrenaline
   for arousal), so far each written per mechanism.
