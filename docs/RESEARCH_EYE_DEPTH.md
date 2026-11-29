# Growing the eye's windows: depth, receptive fields and shape, in the ventral stream and in local-rule networks (literature survey, 2026-11-29)

Asked for after the depth probe of 2026-11-29 09:44 (docs/VISION.md; `experiments/eye_depth_probe.py`): a second
layer of the eye, developed on stills, on video in order, or on video with a Földiák trace, adds about 0.2 to the
crops' median lift and nothing for dogs. Made by a search agent with generic queries only; nothing from this machine
went into a query. **Not yet read by a person.**

**What this adds, and what it does not repeat.** RESEARCH_VISION.md has the local-rule results on CIFAR-10 (Coates,
Miconi, Krotov, SoftHebb, similarity matching, LPL, CLAPP, forward-forward) and the reasons plain competitive stacks
do not gain from depth. RESEARCH_CORTEX.md has biology's numbers for V1 (expansion, field slopes, pooling,
normalisation, sparseness). RESEARCH_VISION_VIDEO.md §4 and its mechanism 6 have temporal contiguity (Li & DiCarlo,
Wood & Wood, Matteucci & Zoccolan), the trace rule and slowness, with their failures. RESEARCH_BIO_AI.md 2.3 and 3(b)
have SoftHebb's headline numbers, CLAPP's saccade factor, objecthood and motion as a teacher. RESEARCH_ARCH.md has
LPL's three terms, the blurred start and critical periods in sequence. Those are cited here by name and not
re-opened. New here: the stages and fields beyond V1 and where category and shape appear; texture against shape in
brains, infants, chicks and networks; the architecture (windows, pooling, top field) of every local-rule stack that
recognises whole objects; where in a hierarchy temporal learning acts; a stage plan for 64 × 64 with costs; shape
measures other than lift; and a proposal.

**Marks.** For sources: **[O]** opened this session, with what was read; **[O-abs]** opened, abstract page only;
**[S]** not opened: seen only as a search engine's summary of the page (treat as unverified); **[M]** from memory;
**[prev]** taken from an earlier survey in this folder, not re-opened. For claims: **established**, **likely**,
**contested**; **[I]** my inference; "my arithmetic" where I computed from a paper's numbers. **BP** flags anything
that uses backpropagation anywhere.

## Short answer

1. **The primate ventral stream has four cortical stages after V1 before category is easy to read out** (V2, V4,
   TEO/posterior IT, TE/anterior IT), each with fields about 2–2.5 times the last. Field diameter over eccentricity
   is 0.21 in V1, 0.46 in V2, 0.84 in V4 [O]; IT fields cover whole objects. Matching human object recognition with a
   linear readout takes an estimated 529 IT sites against 22,096 V4 sites [O]. *Established.*
2. **Texture comes first, shape two stages later.** 63% of V2 neurons against 15% of V1 neurons prefer naturalistic
   texture to matched noise [O]; sensitivity to texture-scrambling of whole natural images doubles from V4 to IT
   (0.26 to 0.54) and so does tolerance (0.55 to 0.84) [O]. A one-stage "colour and texture" code is what a V1–V2
   stage is expected to give. *Established.* How shape-based IT itself is, is *contested* (category cortex responds
   to texture-like scrambles almost as to objects [S]).
3. **Networks' texture bias is mostly what they are trained on, and their shape information is often present but
   lost at the readout** (shape decoded from AlexNet's conv layers 77.9% against texture 65.6%) [O]. Humans choose by
   shape 95.9% of the time, a standard ResNet-50 22.1% [O]. The cue-conflict measure itself is *contested* [O-abs].
4. **A larger window is necessary for a local learner but not sufficient, and it may not need to be the whole
   dog.** A supervised bag of local features whose patches are 33 × 33 of 224 pixels reaches 87.6% top-5 on
   ImageNet [O]; our second layer's window (10 px of 64; the probe's note says 8) is about the same fraction of the
   image (16% against 15% of the width, my arithmetic). What that layer lacks is as much the depth of processing
   inside its window as the window's size. Three-to-four-month-old infants tell cats from dogs by the head and face
   alone [O], a region about a third of a dog crop (my estimate). In a local stack the two levers come together: each stage adds a
   nonlinearity and about doubles the field. *Likely* [I].
5. **Every local-rule stack that recognises whole objects ends in a stage whose field covers the object**:
   SoftHebb (top field about 30 of 32 px on CIFAR, my arithmetic, from 4 × 4 overlapping max-pools) [O], the STDP
   network of Kheradpisheh et al. (object parts in stage 2, whole faces and motorbikes in stage 3, top field about the
   whole 160 px image) [O], HMAX (S4 = whole 7° image) [O], VisNet (fourth layer "from across the entire input
   retina") [O], hierarchical slow feature analysis (fields 10, 25, 55 px, then the whole 155 px image; my
   arithmetic) [O]. *Established as design; likely as the reason.*
6. **Temporal learning acts at the pooling stages, more strongly higher up**: VisNet uses no trace in its first
   layer and longer traces above, and the trace is "the decisive factor" for fourth-layer invariance [O]; a local
   predictive-coding hierarchy trained on sequences of rotating digits decodes identity at 94% against 13% when
   trained on the same frames as stills [O]. But local temporal stacks are weak on cluttered natural photographs: VisNet reaches 25% on
   grey CIFAR-10, its best 2025 variant 52% [O]; slow feature analysis reached 95–98% only on rendered objects on
   white, after colour was removed because it was "a very strong cue" [O]. *Likely* that time is needed for
   invariance at the top; *contested* that it rescues natural photographs.
7. **For 64 × 64: four filter stages (5 × 5, then 3 × 3, 3 × 3, 3 × 3) with overlapping 3 × 3 stride-2 pooling give
   fields of 5, 11, 23 and 47 px and a global pool over 63 px**, the V1 : V2 : V4 : IT ratio of biology. About
   0.3–0.5 GMAC a picture for the filters (my arithmetic); the existing per-group whitening would cost more than that
   at stage 2 and must be replaced there. Development: about 5,000 updates per stage (SoftHebb) [O].
8. **Proposal** (end of this file): that stack with soft competition at stages 2–4, developed one stage after the
   other on stills; the temporal term only at stage 4 and its pooling, on clips that keep one thing in the window;
   measured by lift per stage and by silhouette retrieval. Predicted dogs 1.45 → 1.6–2.0, cats 1.36 → 1.6–2.2 (same-run
   baselines), with the temporal arm adding 0–0.3 [I]. Cheapest controls: the same stack with random weights at stages
   2–4, and the temporal arm on shuffled frames.

---

## 0. What the probe actually measured (two corrections)

- **The second layer's window is 10 × 10 pixels, not 8 × 8.** `Layer2` uses valid windows: 5 × 5 filters (field 5),
  average pooling by 2 (field 6, step 2), then 3 × 3 over the pooled map: 6 + 2 × 2 = 10 px (my arithmetic from
  `organic/cortex2.py`). Its 4 × 4 grid code then averages over 7 × 7 of its 28 × 28 positions, so the code that lift
  sees is "which 10-px patterns occur in each quarter-of-a-quarter", a bag of local features per region.
- **Two baselines are in circulation.** The crops bench at 09:16 gave the first layer dogs 1.6 and cats 2.1; the
  probe at 09:44, recomputing it on its own 6,000 crops, gave dogs 1.45 and cats 1.36. Predictions below are against
  the same-run baseline, and any next probe must report its own.

## A. The ventral stream: stages, fields, where category and shape appear

### A1. Stages and field growth (established)

- **Four stages above V1.** V1 → V2 → V4 → TEO (posterior IT) → TE (anterior IT). Rolls (2012) [O] summarises the
  fields as growing "by a factor of approximately 2.5 with each succeeding stage", about 1° in V1 near the fovea, 8° in
  V4, 20° in TEO and 50° in inferior temporal cortex (his figure, from Boussaoud et al. 1991, not re-checked).
- **Slopes.** A meta-analysis of ten physiological data sets gives field diameter / eccentricity of 0.21 ± 0.07 (V1),
  0.46 ± 0.05 (V2), 0.84 ± 0.06 (V4) (Freeman & Simoncelli 2011) [O]: ratios 2.2 and 1.8 per stage. At 4°
  eccentricity that is about 0.8°, 1.8° and 3.4°. Human fMRI estimates order the areas the same way (Smith et al.
  2001) [S].
- **Measured beside each other.** In V2 and V1 recorded at 2–5° eccentricity, "most V2 receptive fields were about
  half the size of the 4° stimulus" and most V1 fields about a quarter (Freeman et al. 2013) [O]. In IT, fields "often
  encompass the entire 5° image" (Rust & DiCarlo 2010) [O].
- **Complexity grows with the field.** Cells in V4 and posterior IT as well as anterior IT respond best to "complex
  shapes, combinations of a shape and texture, and combinations of a shape and color" (Kobatake & Tanaka 1994) [S;
  their field sizes were not seen].
- **Models built to match.** HMAX (Serre, Oliva & Poggio 2007) [O]: on a 256 × 256 image taken as 7° × 7°, fields
  S1 0.2–1.1°, C1 0.4–1.6°, S2 0.6–2.4°, C2 1.1–3.0°, S3 1.2–3.2°, and C2b, C3, S4 7° (the whole image); unit counts
  from 10⁶ (S1) to 10² (S4). In pixels (my arithmetic, 36.6 px per degree): C2 sees 40–110 px of 256 (16–43% of the
  width), the top stages all of it.

### A2. Where category information appears (established for IT; likely for the V4 limit)

- **IT.** About 100 randomly chosen IT sites, read in windows as short as 12.5 ms, carry identity and category of 77
  objects in 8 categories, across position and scale, also for novel objects (Hung, Kreiman, Poggio & DiCarlo 2005)
  [S; accuracy numbers not seen].
- **V4 against IT, matched.** With 140 neurons each, V4 told natural images apart at 81% and their texture-scrambles
  at 60%; IT at 72% and 33%: scrambling sensitivity 0.26 against 0.54, "an increase of 108%" (Rust & DiCarlo 2010)
  [O]. Tolerance (1 = perfect generalisation across a change): small position shift 0.46 against 0.92, large shift
  0.21 against 0.76, background 0.49 against 0.81, mean 0.55 against 0.84. The scrambles were Portilla–Simoncelli
  textures with filters at 0.625–5°, i.e. they keep local statistics and destroy arrangement.
- **What it takes to match behaviour.** 128 V4 and 168 IT sites, 5,760 rendered images of 64 objects in 8
  categories on random natural backgrounds, 64 human tasks: IT's firing in 70–170 ms, read by learned weighted sums,
  matched the human pattern; V4 did not (in a foveal analysis its consistency was −0.196 against IT's 0.868); about
  529 IT sites or an extrapolated 22,096 V4 sites would match human performance (Majaj, Hong, Solomon & DiCarlo 2015)
  [O]. So V4 carries category information, roughly forty times more diluted.
- **Coarse category earlier, from texture-like features.** Unrecognisable "texforms" that keep mid-level features
  reproduce the ventral stream's large-scale organisation by animacy and real-world size (Long, Yu & Konkle 2018) [S].
  Category-selective human cortex "does not discriminate natural images from feature-matched scrambles but can
  discriminate images of different categories" (Jagadeesh & Gardner 2022) [S]. These two make the strong "IT is a
  shape code" reading *contested*.

### A3. Texture against shape (established for the facts below; the measure is contested)

**In brains.** V2 is the first texture stage: 15% of 102 V1 neurons and 63% of 103 V2 neurons respond more to
naturalistic textures than to spectrally matched noise, and V2's response predicts human sensitivity (Freeman et al.
2013) [O]. V4 neurons are tuned to boundary curvature and also to texture statistics (Pasupathy & Connor 2002;
Okazawa, Tajima & Komatsu 2015) [M]. Human LOC responds to perceived shape regardless of the contours that define it
(Kourtzi & Kanwisher 2001) [M]. Arrangement-sensitivity grows two stages after V2 (A2).

**In infants, children and chicks.**
- At 3–4 months infants form a category of cats that excludes dogs, and "information from the facial and head
  region, specifically, the internal features of the face and the external contour of the head, give the infant a
  necessary and sufficient basis" for it (Quinn & Eimas 1996, eight experiments) [O, abstract and first pages]. The
  same age forms cat categories that exclude birds, horses, tigers and dogs (cited there; Quinn, Eimas & Rosenkrantz
  1993) [M].
- At 6–12 months (N = 82) infants generalise novel objects by their skeleton (the internal symmetry axes) better than
  any image-based model tested, including networks "selected for their massive object experience" (Ayzenberg &
  Lourenco 2022) [S].
- Around two to three years children extend a new noun to objects of the same shape rather than the same size or
  texture (Landau, Smith & Jones 1988) [S, secondary sources only]; the bias strengthens just before the noun spurt
  (secondary sources) [S].
- Newborn chicks reared with objects that had surface features (colour, texture, shading) recognised them across
  viewpoints; chicks reared with line drawings of the same objects did not (Experiment 1: 11 of 11 against 4 of 12
  above chance), "despite acquiring over 100 h of visual experience" (Wood & Wood 2024) [O]. Surface features are a
  scaffold for learning shape, not noise to remove.

**In networks.**
- Cue-conflict images (shape of one class, texture of another): ResNet-50 chooses by shape 22.1% of the time, humans
  95.9% (Geirhos et al. 2019) [O-abs; the numbers from the paper's text as quoted by a search result, and 22.1%
  confirmed in Hermann et al.'s appendix, O]. **BP.**
- The bias comes mostly from the data pipeline (Hermann, Chen & Kornblith 2020) [O]. ResNet-50 with random crops
  19.5% shape; without random crops 28.4%; colour distortion 25.8%, blur 25.2%, noise 30.7%; all three 36.1%; with a
  64% minimum crop area and stronger, longer augmentation 48.7–62.2%. Self-supervised ResNet-50s: SimCLR 37.0%,
  exemplar 14.4%. Shape is decodable from hidden layers: across AlexNet's conv layers shape 77.9% against texture
  65.6%; it is lost in the classifier. **BP.**
- Networks have local edge relations but not global shape: VGG-19 put the right label in its top five for 20 of 40
  black silhouettes, 2 of 40 outlines, and for 5 of 6 part-scrambled silhouettes that humans named only 23% of the
  time; local contour noise that humans ignored (92–97% correct) dropped it to 0 of 6 (Baker, Lu, Erlikhman &
  Kellman 2018) [O]. **BP.**
- A bag of local features is enough for ImageNet: BagNet-33 87.6% top-5, BagNet-17 about AlexNet's level, at 224 px
  (Brendel & Bethge 2019) [O]. **BP.**
- The measure is disputed: tested the way children are tested, networks prefer shape (Tartaglini, Vong & Lake 2022)
  [O-abs]; stylised cue-conflict images often fail to carry a recognisable cue, and ratio-based bias hides absolute
  sensitivity (Kim et al. 2026, REFINED-BIAS) [O-abs].

**What a small local-rule system should do (A).** Treat the present code as a correct V1–V2 stage, not a failure: it
is what the stage is for. Build the stages that come after it, with fields growing about ×2 per stage, and expect
category to become readable only at the last one or two. Keep colour and texture (chicks need them to learn shape);
do not expect a shape code to show up in a measure that concatenates it with a colour code (Hermann's "present but
lost at the readout"): read each stage alone. Expect dogs and cats to part first at a stage that sees a head whole,
about a third of the crop, not necessarily at the stage that sees the whole animal [I].

## B. Deep networks trained by local rules that reach useful object recognition

RESEARCH_VISION.md's table has the CIFAR-10 accuracies. This table adds what it lacked: the shape of each stack, how
far its top stage sees, what data, and what global signal it needs.

| model | stages, windows, pooling | top field / input | rule; global signal? | data | result | BP? |
|---|---|---|---|---|---|---|
| **SoftHebb** (Journé et al. 2023) [O] | CIFAR: 5×5 (96) → 4×4 max s2 → 3×3 (384) → 4×4 max s2 → 3×3 (1536) → 2×2 avg; STL-10 adds 3×3 (6144); ImageNet 5 stages (48→12,288), 160 px input; same padding, stride 1; BatchNorm before each conv | last conv ≈26 of 32 px, ≈30 after its average pool (CIFAR); ≈54 of 96, ≈62 after the pool (STL-10); my arithmetic from Table 4's 4×4 pools (the text says 2×2 in one place) | soft WTA Hebbian, greedy layer by layer, one epoch, ≈5,000 updates; no feedback, target or self-supervision | stills | CIFAR-10 80.3% (1 layer 71.1%, hard WTA 62.7%, random 63.9%; BP on the same net 84.0%); STL-10 76.2%; ImageNet 27.3% | readout only; one side experiment fine-tunes with BP (78.5%) |
| **STDP spiking net** (Kheradpisheh et al. 2018) [O] | DoG 7×7 → conv 5×5 (4 maps) → max 7×7 s6 → conv 16×16 (20; 400 for ETH-80) → max 2×2 s2 → conv 5×5 (10; 400) → global max | ≈161 px, the whole 160-px-high image (fetch agent's arithmetic, conv stride 1 assumed) | STDP with first-spike coding, layer-wise; none | stills | Caltech faces/motorbikes 99.1%, ETH-80 82.8%, MNIST 98.4% (linear SVM) | no |
| **HMAX** (Serre, Oliva & Poggio 2007) [O] | S1–C1–S2–C2–S3–C3 with a bypass S2b–C2b; Gaussian tuning in S, max in C | 7° = whole 256 px | S2/S2b/S3 tuned by "a prior developmental-like unsupervised learning stage" (stored patches; detail in the SI, not read); only S4 → classifier supervised | stills | animal / no animal: model 82%, humans 80% | no |
| **VisNet / VisNetL** (Wallis & Rolls 1997 [M]; Rolls 2012 [O]) | input 256×256×32 Gabor outputs; 4 layers of 128×128; fan-in 272, 100, 100, 100 within radii 24, 24, 36, 48 (67% of connections); lateral inhibition σ 1.38/2.7/4.0/6.0; sparseness set by percentile | "from across the entire input retina" | Hebbian with a trace of the unit's own recent firing (≈0.5 s), local competition; none | object sequences (translation, view) | discrimination of 7 faces × 9 locations, 3 faces × 7 views, 17 faces × 49 locations; no standard benchmark | no |
| **VisNet variants** (Fatan Serj, Parraga & Otazu 2025) [O, pp. 1–2, 17–21] | LGN+V1 Gabor stage, 80×80 maps; RBF neurons, Mahalanobis learning, retina-like preprocessing | – | Hebbian + trace | grey CIFAR-10, MNIST, synthetic symmetric shapes | CIFAR-10: baseline 25%, best variant 52%; MNIST 94% | not stated (not seen) |
| **Hierarchical slow feature analysis** (Franzius, Wilbert & Wiskott 2011) [O, pp. 1–18] | 155×155 grey input; 30×30 nodes on 10×10 patches (step 5) → 14×14 nodes on 4×4 of those → 6×6 nodes on 4×4 → 1 node; each node linear SFA, quadratic expansion, SFA | 10, 25, 55, 155 px (my arithmetic) | slowness, solved per node by an eigen-decomposition (batch, not local in time; Hebbian forms exist, Sprekeler et al. 2007, see RESEARCH_VISION_VIDEO.md); none | 50,000–200,000 frames of random-walk renderings of 3D objects on white | identity (Gaussian classifier on the top SFA output): ≈95% (25 fish), 98% (10 sphere clusters; 99.9% old only, 99.0% new only); position error 7–12%, angle 9–17°. Colour removed: "a very strong cue" | no |
| **Temporal hierarchy** (Lessmann & Würtz 2014) [O, pp. 1–2] | converging hierarchy with feedback prediction; sparse | – | learning temporal sequences; "precondition for successful learning is that training images are presented in an order assuring that images of the same object under similar viewing conditions follow each other" | object image sequences | "very good results on standard object datasets" (numbers not read) | not seen |
| **Local predictive coding** (Brucklacher, Bohté, Mejías & Pennartz 2023) [O] | 4 fully connected areas (≈784–1,156 → 2,000 → 5,000 → 30 neurons per its Methods; a figure caption says 2,000 → 500 → 30), representation and error neurons | whole input (no convolution) | Hebbian on local prediction errors; none | 10 digits × 6 transformed frames; 5 smallNORB toys rotating | top-area decoding, sequences against the same frames as stills: rotating digits 94.2% vs 13.3%; toys 95.8% vs 18.3%; translation 83.8% vs 40.4% | no |
| **Deep gated Hebbian predictive coding** (Dora, Bohte & Pennartz 2021) [S] | areas with growing fields built in (V1→IT) | – | gated Hebbian; none | natural images | selectivity and sparseness rise with the hierarchy (no benchmark) | no |
| **LPL** (Halvagal & Zenke 2023) [O, bioRxiv] | deep conv net (the visible text does not name it; RESEARCH_CORTEX.md says VGG-11 [prev]) | – | Hebbian (variance-scaled) + predictive (−dz/dt) + decorrelation, layer-local; none | **augmentation pairs** of STL-10/CIFAR-10 stills for the deep results; a separate procedurally generated 3D-shapes video | STL-10 63.2% layer-local; 27.0% without the predictive term (pixels ≈32%); "representations improve up to six layers"; 3D shapes: object classification "close to 100%" | end-to-end variant uses BP; layer-local does not cross layers |
| **CLAPP / CLAPP++** (Illing et al. 2021 [S]; Wu, Delrocq, Gerstner & Bellec 2026 [O]) | VGG-6 / VGG-style | – | Hebbian + dendritic prediction + a **broadcast factor** (same thing / new thing); the "DFB" variants add **top-layer feedback** to every layer | stills with SimCLR-style augmentations (no video) | CIFAR-10 80.5–81.2%, STL-10 78.7–79.6%, Tiny ImageNet 36.6–37.8% (BP-InfoNCE 80.7 / 82.0 / 36.8); without "2D spatial dependence" 73.2 / 75.1 / 28.2 | BP only in baselines |
| **Convolutional DBN** (Lee, Grosse, Ranganath & Ng 2009) [S + M] | 2–3 conv layers with probabilistic max-pooling | – | contrastive divergence + sparsity, layer-wise (a two-phase Hebbian difference); none | stills; per-category training sets | object parts in layer 2, whole faces / cars / elephants / chairs in layer 3 when trained on one category [M] | no |
| **Simulated fixations** (Zou, Zhu, Yu & Ng 2012) [O-abs] | 2-layer hierarchy | – | slowness on tracked video patches; each layer optimised by gradient on its own objective [M] | video, tracked "fixations" | +4–5% on COIL-100, Caltech-101, STL-10, PubFig; STL-10 61% | per-layer gradient, not BP across layers |
| **Temporal association in HMAX** (Liao, Leibo & Poggio 2014) [O-abs]; Isik, Leibo & Poggio 2012 [S]; Leibo et al. 2017 [S] | HMAX-like | – | associate nearby frames; Hebb-type rule gives mirror-symmetric face tuning (2017) | internet videos; face sequences | LFW (numbers not in abstract); reproduces Li & DiCarlo's swap effects (2012) | no |

Also relevant, not repeated: Coates & Ng 2011 (restricted, correlation-chosen fan-in 81.2% against full fan-in 77.4%;
three layers 82.0%), Miconi 2021, Krotov & Hopfield, Jiménez Nimmo & Mondragón 2025, similarity matching,
forward-forward and SCFF (RESEARCH_VISION.md, RESEARCH_CORTEX.md) [prev]. Supervised predictive-coding nets clamp the
label at the top, i.e. a global target (RESEARCH_VISION.md, Pinchetti et al.) [prev].

**Random filters are a strong baseline for depth too.** A two-stage system with random filters reached "almost 63%"
on Caltech-101 when it had rectification, local contrast normalisation and pooling, and those nonlinearities mattered
more than learning the filters (Jarrett, Kavukcuoglu, Ranzato & LeCun 2009) [S]; "some convolutional pooling
architectures are inherently frequency selective and translation invariant, even with random weights", and random
weights should be reported beside learned ones (Saxe et al. 2011) [S]. SoftHebb's one-layer random baseline (63.9%)
beat hard WTA (62.7%) [O].

**Evidence strength (B).** That local rules give useful multi-stage features on stills: *established* (SoftHebb,
CLAPP++, SCFF ≈80% CIFAR-10; STDP nets on clean object sets). That they recognise objects in clutter at scale:
*contested* (ImageNet 27%; VisNet 25–52% on grey CIFAR-10). That temporal rules in deep local stacks work on natural
video: *not shown* — every temporal success above is on rendered or controlled object sequences; CLAPP++ and LPL's
deep results use augmentation pairs of stills.

**What a small local-rule system should do (B).** Copy SoftHebb's shape, not only its rule: overlapping max pooling
with stride 2 between stages, width growing with depth, a graded (triangle) response, one stage developed after the
other. Copy Coates & Ng's correlation-chosen fan-in. Put any temporal term at the stage whose field covers the thing.
Report random weights beside learned ones at every stage.

## C. What makes deeper stages learn shape and invariance, and where the temporal signal enters

| teacher | evidence | works with a local rule? | stage where it acts |
|---|---|---|---|
| **temporal contiguity (trace, slowness)** | IT tolerance built and broken within an hour (Li & DiCarlo); chicks need slow, smooth change; rat complex cells (all [prev], RESEARCH_VISION_VIDEO.md §4) | yes: trace rule, Hebbian slowness, LPL | pooling populations: V1 complex cells (rat), IT (monkey). VisNet (Rolls 2012 [O]; paraphrased by the reading, not verbatim): the trace should be absent or short at early stages such as V1; VisNet2 has no trace in layer 1; later layers may gain from longer traces; invariance is learned first over small regions, then over larger ones; the trace is "the decisive factor" for layer-4 invariance (quoted) |
| **predicting the next frame / view** | LPL: without the predictive term the code is below pixels (27.0% vs 63.2%) [O]; local PC: 94% vs 13% sequences vs stills [O] | yes (LPL; local predictive coding) | every layer in both; the gain is reported at the top |
| **saccade-contingent learning** | Li & DiCarlo swaps across saccades [prev]; CLAPP's broadcast sign at a saccade [prev] | yes, with one broadcast factor | all layers in CLAPP |
| **gaze that stays on the thing** | toddler gaze-centred crops beat random saccades and a fixed centre for time-based learning; the small central field is "crucial" (Yu et al. 2024) [S]; object-centred saccades avoid deterioration (arXiv 2205.06198, 2022) [S]; tracked "fixations" +4–5% (Zou et al. 2012) [O-abs] | the learning rules there are BP; the *selection* of what the window holds is rule-independent | the stage that sees the thing |
| **motion segmentation as a teacher** | flow-grouped segments as pseudo-labels train object features (Pathak et al. 2017) [S] **BP**; local-rule versions: none found (RESEARCH_BIO_AI.md 3(b) [prev]) | not published | – |
| **augmentation analogues** | aggressive random crops push networks to texture; less aggressive crops, blur, noise, colour distortion push to shape (Hermann et al. 2020) [O] **BP**; a blurred, pale start helps shape (RESEARCH_ARCH.md, RESEARCH_VISION_VIDEO.md mechanism 7) [prev] | the analogue for an eye: windows that hold the whole thing (less aggressive "crops"), blur and pallor early | input side |
| **similarity without time** | moderate view changes are bridged by shared features without contiguity (Wang et al. 2005; Okamura et al. 2014) [prev] | – | – |

**Evidence strength (C).** That temporal contiguity shapes invariance in IT and complex cells: *established*. That it
acts on pooling stages and not on the first filters: *likely* (rat data, VisNet's design and results). That it is
what turns a texture code into a shape code: *contested*; the contiguity literature is about tolerance across views
and positions ("tolerance, not features", RESEARCH_VISION_VIDEO.md short answer 5). Shape preference in networks moves
most with what the window contains (crops) and with blur — data, not rule.

**What a small local-rule system should do (C).** Put time only at the top filter stage and its pooling, with a
trace or predictive term lasting about 0.5–1 s; reset it at cuts. Feed that stage windows that keep one thing in
view while it changes slowly (the eye's pursuit or gaze window, CORe50's handled objects), not a fixed centre square
of arbitrary video. If the trace is used, guard against collapse with competition and decorrelation, or use LPL's
three terms. Use the eye's blur-first schedule as the augmentation analogue.

## D. Practical: stages, windows, pooling, cost and early shape measures at 64 × 64

### D1. Stage plan (fields from my arithmetic; valid windows, stride 1)

| stage | window | map | field (px) | jump | field / 64 | biology at 4° ecc. |
|---|---|---|---|---|---|---|
| S1 (existing) | 5×5 × 3 colours | 60×60 | 5 | 1 | 8% | V1 simple |
| C1 | max (or L2) 3×3, stride 2 | 29×29 | 7 | 2 | 11% | V1 complex |
| S2 | 3×3 | 27×27 | 11 | 2 | 17% | V2 |
| C2 | 3×3, stride 2 | 13×13 | 15 | 4 | 23% | |
| S3 | 3×3 | 11×11 | 23 | 4 | 36% | V4 (a dog's head) |
| C3 | 3×3, stride 2 | 5×5 | 31 | 8 | 48% | |
| S4 | 3×3 | 3×3 | 47 | 8 | 73% | TEO / posterior IT |
| C4 | global over 3×3 | 1×1 | 63 | – | ≈100% | TE / anterior IT |

Filter-stage fields 5 : 11 : 23 : 47 are 1 : 2.2 : 4.6 : 9.4, against V1 : V2 : V4 of 1 : 2.2 : 4.0 (Freeman &
Simoncelli slopes) [O]. Non-overlapping 2 × 2 pooling (as now) grows fields more slowly (5, 6, 10, 12, 20, 24, 40, 48)
and needs a fifth stage to cover the crop. SoftHebb's 4 × 4 stride-2 pooling grows them faster still.

**Caveat: a field that covers the crop on paper may not use it.** The effective receptive field of a deep net is
Gaussian and "only occupies a fraction of the full theoretical receptive field" (Luo et al. 2016) [O-abs]. Measure it
(D3, item 5) rather than assume it.

### D2. Cost per picture (my arithmetic, multiply-accumulates for the filters)

- S1: 60·60 positions × 256 kinds × 75 inputs = 69 M.
- S2: 27·27 × 512 kinds × (3·3 × 32–64 channels in reach) = 108–215 M.
- S3: 11·11 × 1,024 × (3·3 × 64–128) = 71–143 M.
- S4: 3·3 × 2,048 × (3·3 × 128–256) = 21–42 M.
- **Total 0.27–0.47 GMAC, about 0.5–1 GFLOP**: tens of milliseconds a picture on one CPU thread with BLAS [I].
- **The existing per-group whitening costs more than the filters at S2.** `Layer2` multiplies every window by a
  d × d matrix per group: at S2 with 16 groups of 288-dimensional windows, 729 × 16 × 288² ≈ 0.97 GMAC, nine times the
  filters (my arithmetic). Above S1, use per-channel standardisation plus divisive normalisation (RESEARCH_VISION.md
  item 2; RESEARCH_CORTEX.md), or decorrelate in a reduced space.
- **Development.** SoftHebb's best CIFAR-10 result needed about 5,000 updates of 10 pictures per layer, one epoch
  [O]. Four stages, each developed on 50,000 pictures passed through the stages below: about 2 × 10⁵ forward passes,
  an hour or two on one thread [I]. Memory per picture: the S1 map is 60·60·256·4 B ≈ 3.7 MB. Within this machine's
  budget with `MemoryMax` as usual.
- For comparison: CLAPP trained 300 epochs [S]; hierarchical SFA took "multiple days" on one PC in 2011 [O]; VisNetL
  needs 4 × 128 × 128 neurons [O].

### D3. Measures that say early whether a deeper stage learns shape

All use only what is on disk (COCO instance masks are in `~/datasets/annotations`, and the crops carry each
instance's id); none needs labels for development.

1. **Lift per stage alone** (not only concatenated): a shape signal in S3 or S4 can be swamped by S1's colour code in
   a joint nearest-neighbour search (the network analogue: shape decodable inside, lost at the readout; Hermann et
   al.) [I].
2. **Silhouette retrieval.** Each crop's COCO mask cut with the same square box, black on mid-grey. (a) Lift among
   silhouettes: raw pixels are a fair baseline here, since a silhouette is pure shape. (b) Cross-depiction: a
   silhouette as the query, photographs as the neighbours. A colour-and-texture code should be at chance (lift ≈ 1);
   any rise at a stage is shape. Cheap and the most direct [I]. Humans name silhouettes near 95% (Baker et al.,
   intact silhouettes) [O].
3. **Tile-scramble sensitivity** (the cheap analogue of Rust & DiCarlo's scrambles): the similarity of a crop's code
   to the code of the same crop with its 16 × 16 tiles shuffled, relative to two different crops of the same thing.
   IT's sensitivity was twice V4's (0.54 against 0.26) [O]; a stage that learns arrangement should rise above the one
   below; S1's grid code is position-bound, so compare stages on their globally pooled codes.
4. **Cue-conflict composites from COCO masks** (thing A's mask filled with thing B's texture, e.g. a dog silhouette
   filled with zebra; neighbours among real crops; shape share = A / (A + B)). Report absolute A and B rates, not
   only the ratio (Kim et al. 2026) [O-abs], and keep the background neutral (Tartaglini et al.) [O-abs].
5. **Effective field by occlusion**: for a sample of S3/S4 units, the fraction of the crop where an 8 × 8 grey
   occluder changes the unit's response by more than 10%. Tells whether S4 integrates the crop at all (Luo et al.)
   [I].
6. **Translation tolerance** (Rust & DiCarlo's other axis): code similarity between a crop and the crop shifted by 8
   px, relative to another crop of the same thing. Should rise with stage; S1's grid code is the floor.

Items 2, 3 and 5 can be computed after a few thousand updates of a stage, before any full lift run.

---

## The proposed next probe

**Flagged before building (Kris, 2026-11-28 16:50):** the probe uses fixed widths and fixed pooling, a departure from
the growth philosophy. It is a probe of what depth buys; the organ that follows should grow its units (recruited where
windows are poorly answered) and its fan-in (connections formed by co-activity, the grown form of Coates & Ng's
correlation groups).

**Stages.** As in D1: S1 the eye's existing 256 filters on 5 × 5 colour windows, unchanged; C1–C3 max (or L2) pooling
3 × 3 with stride 2; S2 512 kinds, S3 1,024, S4 2,048, all on 3 × 3 windows; C4 global pooling. Fan-in: S2 groups of
32 kinds hear 64 of S1's channels, S3 groups hear 128 of S2's, S4 256 of S3's, the channels chosen by correlation
(Coates & Ng) rather than at random. Response at every stage: drive above the mean of the kinds at that place,
rectified, raised to a power about 1 (triangle), divisively normalised over neighbouring kinds; per-channel
standardisation in place of per-group whitening above S1.

**Rule per stage.** S2–S4: soft winner-take-all Hebbian learning, Δw_k = η · y_k · (x − u_k · w_k), y = softmax(u/τ),
with the anti-Hebbian sign for non-winners (SoftHebb) [O, RESEARCH_VISION.md], keeping the conscience if units die.
Developed one stage after the other, each frozen before the next starts (critical periods in sequence;
RESEARCH_ARCH.md 3), about 5,000–20,000 updates each, on COCO stills (data is not the limit).

**Where the temporal signal enters.** Only at S4 and a pooling population above it (512 units over S4's 3 × 3 map,
standing for anterior IT), not at S1–S3, following VisNet's no-trace-at-layer-1, longer-trace-higher design and the
rat and monkey data. Rule: LPL's three local terms on those units — predictive (pull this frame's response towards
the last frame's), Hebbian scaled by the unit's own running variance, decorrelation among units — with a time constant
of 0.5–1 s (5–10 frames at 10 frames/s); the plain Földiák trace bias, as used in the second-layer probe, as a side
arm. Reset at cuts and clip boundaries.

**Data for the temporal stage.** Clips in which one thing stays in the 64 × 64 window and changes slowly: first
CORe50 (objects handled and turned in front of the camera; on disk), then Commons video cut by the eye's own pursuit
or gaze window rather than the middle square (the toddler-gaze and simulated-fixation results). Keep change per frame
small (chicks: a turn every 15 s works, every 1 s does not; RESEARCH_VISION_VIDEO.md). The same stack's S2–S4 are
shared between arms.

**Arms.**
- A. Depth only (S2–S4 on stills, no temporal stage; C4 over S4).
- B. A plus the temporal stage on in-order clips.
- C. **Control 1:** B with the same frames shuffled.
- D. **Control 2:** A with S2–S4 left at random unit-norm weights (no development), same pooling and normalisation.

C and D are the two cheapest controls: D costs no development at all and answers whether depth helps through
architecture alone (Jarrett et al.; Saxe et al.; SoftHebb's random row); C costs one more development of the top
stage and answers whether order, not just more frames, does anything.

**Measures.** Crops' lift per stage alone and all stages together, against the same-run S1 baseline; silhouette lift
and silhouette-to-photo lift (D3.2); tile-scramble sensitivity (D3.3); occlusion fields of S3/S4 (D3.5). Three seeds.

**What I predict [I; no published number maps onto kNN lift on COCO crops].**
- A: median lift 3.2 → 3.5–4.2; **dogs 1.45 → 1.6–2.0, cats 1.36 → 1.6–2.2**; the first dog/cat gain at S3 (the
  head-sized stage), not S4. Basis: depth adds 4–9 points of linear accuracy in local stacks with growing width
  (Coates & Ng 78.3 → 82.0; SoftHebb 71.1 → 80.3; Miconi 58.6 → 64.6) [prev/O]; cats and dogs are the classes that
  share colour, texture and setting, so they gain least; the infant result puts their difference in the head.
- B over A: 0 to +0.3 for dogs and cats; most of any gain in tolerance (D3.6), little in silhouette retrieval.
  Basis: temporal successes are on controlled object sequences; on natural video at this scale it is untested.
- C ≈ A; D within 0.2–0.3 of A on the median (random multi-stage features are strong) but lower on silhouette
  retrieval if development taught shape.
- Silhouette-to-photo lift: S1 ≈ 1.0; S4 1.1–1.5 in A or B.
- If dogs stay under 1.6 in A and B while the occlusion fields show S4 integrating the crop, the window was not the
  limit and the next lever is the eye's diet (blurred start; gaze on the whole thing), not more stages.

## Not verified, and gaps

- **Search-text only, not opened:** Hung et al. 2005 (no accuracy numbers seen), Kobatake & Tanaka 1994 (field sizes
  not seen), Jagadeesh & Gardner 2022, Long, Yu & Konkle 2018, Ayzenberg & Lourenco 2022 (the eLife and PMC pages
  failed to load), Landau, Smith & Jones 1988 (secondary sources only), Robinson & Rolls 2015 (Springer redirected to
  a login), Jarrett et al. 2009 (the PDF host refused), Saxe et al. 2011 (only slides downloaded), CLAPP 2021, Leibo et
  al. 2017, Isik et al. 2012, Dora et al. 2021, Pathak et al. 2017, Yu et al. 2024, Lee et al. 2009, Smith et al. 2001.
- Geirhos et al.'s 22.1% / 95.9% come from the paper's text as quoted by a search result; 22.1% is confirmed in
  Hermann et al.'s appendix, 95.9% is not independently confirmed.
- VisNetL's trace equation and η were not rendered in the page read; the 2025 VisNet variants' architecture table was
  not read (only the results paragraph).
- HMAX's unsupervised S2/S3 learning is described in its supplement, not read.
- LPL's deep architecture is not named in the part read; "VGG-11" is from RESEARCH_CORTEX.md.
- No per-class (cat, dog) accuracies of any local-rule network were found, and no study evaluated shape bias in a
  Hebbian or local-rule network (searched; none found). The lift predictions are therefore inference.
- No local-rule network trained on natural video (as opposed to rendered objects or augmentation pairs) with a
  benchmark number was found for 2024–2026.
- The figure "a dog's head is about a third of the crop" is my estimate for COCO crops cut square and a little wider
  than the outline; not measured.

## References

Biology: stages, fields, category, texture and shape
- Rolls ET (2012). Invariant visual object and face recognition: neural and computational bases, and a model,
  VisNet. Front. Comput. Neurosci. 6:35. https://doi.org/10.3389/fncom.2012.00035 — **[O]** full text, characters
  0–200,000 of 393,000: field growth ×2.5 per stage and the V1/V4/TEO/IT values; VisNetL Table 1 (layers, fan-in,
  radii), Gabor input, inhibition and sparseness tables, trace use by layer, results.
- Freeman J, Simoncelli EP (2011). Metamers of the ventral stream. Nat. Neurosci. 14:1195–1201.
  https://doi.org/10.1038/nn.2889 (PMC3164938) — **[O]**: slopes 0.21/0.46/0.84, critical scaling 0.48 (V2).
- Freeman J, Ziemba CM, Heeger DJ, Simoncelli EP, Movshon JA (2013). A functional and perceptual signature of the
  second visual area in primates. Nat. Neurosci. 16:974–981. https://doi.org/10.1038/nn.3402 (PMC3710454) — **[O]**
  first 100,000 characters: 15% V1 vs 63% V2, field sizes, eccentricities.
- Rust NC, DiCarlo JJ (2010). Selectivity and tolerance ("invariance") both increase as visual information
  propagates from cortical area V4 to IT. J. Neurosci. 30:12978–12995. https://doi.org/10.1523/JNEUROSCI.0179-10.2010
  (PMC2975390) — **[O]** first 100,000 characters: scrambling and tolerance numbers, neuron counts.
- Majaj NJ, Hong H, Solomon EA, DiCarlo JJ (2015). Simple learned weighted sums of inferior temporal neuronal firing
  rates accurately predict human core object recognition performance. J. Neurosci. 35:13402–13418.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC4588611 — **[O]** first 100,000 characters: site counts, 529 IT vs 22,096
  V4, window, image set.
- Hung CP, Kreiman G, Poggio T, DiCarlo JJ (2005). Fast readout of object identity from macaque inferior temporal
  cortex. Science 310:863–866. — **[S]**.
- Kobatake E, Tanaka K (1994). Neuronal selectivities to complex object features in the ventral visual pathway of
  the macaque cerebral cortex. J. Neurophysiol. 71:856–867. — **[S]**.
- Smith AT, Singh KD, Williams AL, Greenlee MW (2001). Estimating receptive field size from fMRI data in human
  striate and extrastriate visual cortex. Cereb. Cortex 11:1182–1190. — **[S]**.
- Wallis TSA et al. (2019). eLife 8:e42512 (humans discriminate V2-scaled metamers; challenge to Freeman &
  Simoncelli). https://elifesciences.org/articles/42512 — **[S]**; title not checked.
- Long B, Yu C-P, Konkle T (2018). Mid-level visual features underlie the high-level categorical organization of the
  ventral stream. PNAS 115:E9015–E9024. https://doi.org/10.1073/pnas.1719616115 — **[S]**.
- Jagadeesh AV, Gardner JL (2022). Texture-like representation of objects in human visual cortex. PNAS
  119:e2115302119. https://doi.org/10.1073/pnas.2115302119 — **[S]**.
- Pasupathy A, Connor CE (2002). Population coding of shape in area V4. Nat. Neurosci. 5:1332–1338. — **[M]**.
- Okazawa G, Tajima S, Komatsu H (2015). Image statistics underlying natural texture selectivity of neurons in
  macaque V4. PNAS 112:E351–E360. — **[M]**.
- Kourtzi Z, Kanwisher N (2001). Representation of perceived object shape by the human lateral occipital complex.
  Science 293:1506–1509. — **[M]**.

Infants, children, chicks
- Quinn PC, Eimas PD (1996). Perceptual cues that permit categorical differentiation of animal species by infants.
  J. Exp. Child Psychol. 63:189–211. — **[O]** pages 1–2 (abstract; the 3–4-month cat/dog studies it cites).
- Quinn PC, Eimas PD, Rosenkrantz SL (1993). Evidence for representations of perceptually similar natural
  categories by 3-month-old and 4-month-old infants. Perception 22:463–475. — **[M]** (as cited in the above).
- Ayzenberg V, Lourenco SF (2022). Perception of an object's global shape is best described by a model of skeletal
  structure in human infants. eLife 11:e74943. https://elifesciences.org/articles/74943 — **[S]** (page failed to load).
- Landau B, Smith LB, Jones SS (1988). The importance of shape in early lexical learning. Cogn. Dev. 3:299–321. —
  **[S]**, secondary sources only.
- Wood JN, Wood SMW (2024). The development of object recognition requires experience with the surface features of
  objects. Animals 14:284. https://doi.org/10.3390/ani14020284 (PMC10812816) — **[O]** first 100,000 characters:
  conditions, chick numbers, statistics.

Networks: texture and shape (all BP)
- Geirhos R, Rubisch P, Michaelis C, Bethge M, Wichmann FA, Brendel W (2019). ImageNet-trained CNNs are biased
  towards texture; increasing shape bias improves accuracy and robustness. ICLR. https://arxiv.org/abs/1811.12231 —
  **[O-abs]**; numbers see "Not verified".
- Hermann KL, Chen T, Kornblith S (2020). The origins and prevalence of texture bias in convolutional neural
  networks. NeurIPS. https://arxiv.org/abs/1911.09071 — **[O]** ar5iv full text: Tables 1–4, Appendix E, Section 8.
- Baker N, Lu H, Erlikhman G, Kellman PJ (2018). Deep convolutional networks do not classify based on global object
  shape. PLoS Comput. Biol. 14:e1006613. https://pmc.ncbi.nlm.nih.gov/articles/6306249/ — **[O]** first 100,000
  characters: experiments 1–5b.
- Brendel W, Bethge M (2019). Approximating CNNs with bag-of-local-features models works surprisingly well on
  ImageNet. ICLR. https://arxiv.org/abs/1904.00760 — **[O]** ar5iv: 87.6% top-5, BagNet-17 ≈ AlexNet, 224 px.
- Tartaglini AR, Vong WK, Lake BM (2022). A developmentally-inspired examination of shape versus texture bias in
  machines. https://arxiv.org/abs/2202.08340 — **[O-abs]**.
- Kim PJ, Lee S-A, Park S, Han D, Yoo J (2026). On the reliability of cue conflict and beyond.
  https://arxiv.org/abs/2603.10834 — **[O-abs]**.
- Luo W, Li Y, Urtasun R, Zemel R (2016). Understanding the effective receptive field in deep convolutional neural
  networks. NIPS. https://arxiv.org/abs/1701.04128 — **[O-abs]**.

Local-rule and unsupervised hierarchies
- Journé A, Garcia Rodriguez H, Guo Q, Moraitis T (2023). Hebbian deep learning without feedback (SoftHebb). ICLR.
  https://arxiv.org/abs/2209.11883 — **[O]** ar5iv: Table 4 architectures, pooling, accuracies, training regime.
- Kheradpisheh SR, Ganjtabesh M, Thorpe SJ, Masquelier T (2018). STDP-based spiking deep convolutional neural
  networks for object recognition. Neural Netw. 99:56–67. https://arxiv.org/abs/1611.01421 — **[O]** ar5iv: layer
  tables, accuracies, learned features. (Volume and pages [M].)
- Serre T, Oliva A, Poggio T (2007). A feedforward architecture accounts for rapid categorization. PNAS
  104:6424–6429. https://doi.org/10.1073/pnas.0700622104 — **[O]** pages 1–3: Fig. 1 table of fields and unit counts,
  82% vs 80%.
- Riesenhuber M, Poggio T (1999). Hierarchical models of object recognition in cortex. Nat. Neurosci. 2:1019–1025. —
  **[M]**.
- Wallis G, Rolls ET (1997). Invariant face and object recognition in the visual system. Prog. Neurobiol.
  51:167–194. — **[M]**.
- Földiák P (1991). Learning invariance from transformation sequences. Neural Comput. 3:194–200. — **[M]**.
- Fatan Serj M, Parraga CA, Otazu X (2025, rev. 2026). Improving VisNet for object recognition.
  https://arxiv.org/abs/2511.08897 — **[O]** abstract page and PDF pages 1–2, 17–21: CIFAR-10 25% / 52%, MNIST 94%.
- Robinson L, Rolls ET (2015). Invariant visual object recognition: biologically plausible approaches. Biol. Cybern.
  109:505–535. https://doi.org/10.1007/s00422-015-0658-2 — **[S]** (VisNet vs HMAX; HMAX answers scrambled faces like
  intact ones).
- Franzius M, Wilbert N, Wiskott L (2011). Invariant object recognition and pose estimation with slow feature
  analysis. Neural Comput. 23:2289–2323. — **[O]** PDF pages 1–18: stimuli, colour removed, architecture, training
  sizes, classification and pose results.
- Lessmann M, Würtz RP (2014). Learning invariant object recognition from temporal correlation in a hierarchical
  network. Neural Netw. 54:70–84. https://doi.org/10.1016/j.neunet.2014.02.011 — **[O]** pages 1–2 (abstract,
  related work).
- Brucklacher M, Bohté SM, Mejías JF, Pennartz CMA (2023). Local minimization of prediction errors drives learning of
  invariant object representations in a generative network model of visual perception. Front. Comput. Neurosci.
  17:1207361. https://doi.org/10.3389/fncom.2023.1207361 — **[O]** first 100,000 characters: architecture, rule, Table 1.
- Dora S, Bohte SM, Pennartz CMA (2021). Deep gated Hebbian predictive coding accounts for emergence of complex
  neural response properties along the visual cortical hierarchy. Front. Comput. Neurosci. 15:666131. — **[S]**.
- Halvagal MS, Zenke F (2023). The combination of Hebbian and predictive plasticity learns invariant object
  representations in deep sensory networks. Nat. Neurosci. 26:1906–1915. https://doi.org/10.1038/s41593-023-01460-y;
  bioRxiv https://doi.org/10.1101/2022.03.17.484712 — **[O]** bioRxiv v3, first 100,000 characters: data streams,
  63.2 / 27.0%, depth, 3D-shapes video.
- Illing B, Ventura J, Bellec G, Gerstner W (2021). Local plasticity rules can learn deep representations using
  self-supervised contrastive predictions. NeurIPS. https://arxiv.org/abs/2010.08262 — **[S]** (and [prev]).
- Wu SZ, Delrocq A, Gerstner W, Bellec G (2026). Can local learning match self-supervised backpropagation?
  https://arxiv.org/abs/2601.21683 — **[O]** HTML, first 100,000 characters: Table 2, data, signals.
- Lee H, Grosse R, Ranganath R, Ng AY (2009). Convolutional deep belief networks for scalable unsupervised learning
  of hierarchical representations. ICML. https://doi.org/10.1145/1553374.1553453 — **[S]**; layer contents **[M]**.
- Zou WY, Zhu S, Yu K, Ng AY (2012). Deep learning of invariant features via simulated fixations in video. NIPS.
  https://papers.nips.cc/paper/2012/hash/13d7dc096493e1f77fb4ccf3eaf79df1-Abstract.html — **[O-abs]**; per-layer
  gradient training **[M]**.
- Liao Q, Leibo JZ, Poggio T (2014). Unsupervised learning of clutter-resistant visual representations from natural
  videos. https://arxiv.org/abs/1409.3879 — **[O-abs]**.
- Isik L, Leibo JZ, Poggio T (2012). Learning and disrupting invariance in visual recognition with a temporal
  association rule. Front. Comput. Neurosci. 6:37. https://doi.org/10.3389/fncom.2012.00037 — **[S]**.
- Leibo JZ, Liao Q, Anselmi F, Freiwald WA, Poggio T (2017). View-tolerant face recognition and Hebbian learning
  imply mirror-symmetric neural tuning to head orientation. Curr. Biol. 27:62–67.
  https://doi.org/10.1016/j.cub.2016.10.015 — **[S]** (pages [M]).
- Jarrett K, Kavukcuoglu K, Ranzato M, LeCun Y (2009). What is the best multi-stage architecture for object
  recognition? ICCV, 2146–2153. https://doi.org/10.1109/ICCV.2009.5459469 — **[S]**.
- Saxe AM, Koh PW, Chen Z, Bhand M, Suresh B, Ng AY (2011). On random weights and unsupervised feature learning.
  ICML, 1089–1096. — **[S]**.

Data and gaze (BP)
- Pathak D, Girshick R, Dollár P, Darrell T, Hariharan B (2017). Learning features by watching objects move. CVPR.
  https://arxiv.org/abs/1612.06370 — **[S]**.
- Yu Z, Aubret A, Raabe MC, Yang J, Yu C, Triesch J (2024–25). Toddlers' active gaze behavior supports
  self-supervised object learning. https://arxiv.org/abs/2411.01969 — **[S]**.
- (Authors not checked; a search summary calls it the same group's earlier work; Aubret et al. [M, unverified])
  (2022). Embodied vision for learning object representations. https://arxiv.org/abs/2205.06198 — **[S]**.

From earlier surveys in this folder, not re-opened **[prev]**: Coates & Ng 2011; Miconi 2021; Krotov & Hopfield 2019;
Jiménez Nimmo & Mondragón 2025; Hinton 2022; Chen et al. 2025 (SCFF); Pinchetti et al. 2024; Li & DiCarlo 2008–2012;
Wood & Wood 2016; Matteucci & Zoccolan 2020; Wang et al. 2005; Okamura et al. 2014; Sprekeler, Michaelis & Wiskott
2007; Delrocq et al. 2024/2026; Vogelsang et al. 2018; Lu et al. 2025.
