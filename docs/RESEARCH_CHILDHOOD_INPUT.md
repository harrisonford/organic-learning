# How a child is actually raised: the input ecology from birth to 36 months, as a data specification

Literature and data survey, 2026-11-30. The question behind it: until now the learner's childhood was built around
what we wanted it to do (single spoken words with photographs, then spoken captions, then dialogue). From now on the
training data should be structured by **how an infant and toddler is actually raised**: how long it is awake, who
talks, how much, to whom, about what, during which activities, and what is in front of its eyes. Whatever the learner
then does must be a consequence of that childhood, not a target the data was built for. This report gives the numbers,
says how sure they are, turns them into a recommended simulated day per age band (section 8), and says which open
data could stand in for each part (section 9).

## How to read this report

- Nothing was downloaded. Only web pages, abstracts, papers, dataset cards and licence pages were read.
- Every reference at the end is marked:
  - **full text**: the article body was read (some only in part; the part is named). PDFs were converted to text
    locally and searched; tables were read from that text.
  - **full text, earlier report**: read in full for another report in this folder on the same day
    (RESEARCH_DIALOGUE_DATA.md, RESEARCH_DIALOGUE_LEARNING.md, RESEARCH_LLM_CAREGIVER.md, RESEARCH_TURNS.md). The
    article was not re-read today (the PMC site was blocked by a browser check); numbers are carried over from there.
  - **abstract**: only the abstract.
  - **secondary**: the number was read only as cited inside another paper that was read; that paper is named.
  - **press release**: a university release or news summary, not the paper.
  - **landing page**: a dataset card, repository page or licence page.
  - **listed only**: seen in search-result summaries, not opened. Numbers from these are marked "(listed only)" where
    they appear and are never used to size anything.
- Grades: **(a)** well established (many studies, meta-analyses, or textbook consensus), **(b)** a few studies,
  **(c)** a proposal, interpolation or my own calculation (inputs shown).
- SAYCam and BabyView are not used by this project. No number in this report comes from them.
- Most data come from urban, middle-class North American or European homes. Where other communities differ, this is
  said; the cross-cultural spread is large (section 2.3).

## Short answer

1. **Sleep is half the day or more.** Total sleep falls from about 14.6 h at 0–2 months to about 12 h at 2–3 years;
   naps go from about 3 a day before 6 months, to 2 at 6–12 months, to 1 from 12–18 months; about a third of children
   have stopped napping by 3 years. Awake time is therefore about 9.5–10.5 h at birth and about 11–12 h from 6 months
   on. (a; Galland 2012, Staton 2020, full text)
2. **Adult speech: about 12,000–15,000 adult words per 12-hour day at every age** (LENA norms), which is roughly
   1.5–2 h of adult speech audio a day (c). The amount directed to the child stays roughly constant with age; the
   amount of adult-to-adult talk the child overhears falls, so the child-directed share rises, in North American
   homes from about 40–50% in early infancy to 60–70% in the second and third years. (b)
3. **Child-directed speech is a small share of the day in many communities.** Tseltal Mayan children hear about
   3.6 min of directed speech per hour against about 21 min of talk among others; Tsimane infants under 4 get less
   than 1 min of one-on-one speech per daylight hour; Yucatec Mayan children 20% directed at 13 months, 60% at 33
   months. Across 69 children in five language groups: 3.7 min/h target-child-directed against 10.1 min/h
   adult-directed. (b)
4. **Conversational turns grow with age**: about 270 a day at 2 months, 340 at 12 months, 440 at 18–24 months and
   about 530–550 at 2–3 years (LENA counts, which undercount turns). (b)
5. **Few voices, one dominant.** Infants hear 2–3 times more speech from women than from men; one top talker gives
   about two-thirds of the tokens of common words; about 8 different people's faces appear in an infant's view over
   the recordings. In North American homes at 14 months the mother produced 79% of all sentences around the child;
   among Yucatec Maya other children produced 60%. (b)
6. **What the talk is like:** short utterances (MLU about 3–4.5 words in the first 18 months), many questions (a
   quarter to a half of utterances), many interjections and sound effects in the first year (a quarter to a third),
   **only about 10% isolated single words** (7–15%; Brent & Siskind 2001: 9%), only about 15% plain
   subject-verb-object sentences, and half of all utterances starting with one of 52 two-word frames. Caregivers
   shorten utterances until the child starts combining words (about 16 months) and lengthen them afterwards. Pitch is
   higher and more variable, speech slower. (a for the register; b for the numbers)
7. **What is seen:** faces fill about a quarter of the waking view at 1–3 months (about 15 min per hour) and about 8%
   by 11 months; faces or hands are in about 27% of scenes at every age up to 2 years, with hands (mostly other
   people's, holding things) taking over. A handful of household objects dominates: at mealtimes 7 object types (under
   1% of 745 types) make up a third of all object views, and the 15 most frequent are all among the first nouns
   children learn. (b)
8. **Naming is rarely transparent.** At 7–11 months an object is in view in 45% of mealtimes but named in only 7%.
   Only about 7% of parents' naming moments let an observer guess the word from the scene. When toddlers do learn, the
   named object tends to be held, large and central at the moment of naming. (b)
9. **The day's activities (4–13 months, awake time):** play 48%, eating 22%, errands and transport 12%, media 6%,
   comforting 5%, bath and dressing 3%, book reading 2%. Music fills about 55 minutes a day. Children under 2 have
   about 49 minutes of screen time a day in US surveys, 2–4-year-olds about 2.5 h. (b)
10. **What causes language growth (as far as experiments show):** contingent responding to the infant's own sounds
    (experiments), conversational turns (one randomized trial of coaching, many longitudinal studies), and live rather
    than recorded talk (experiments). Quantity of child-directed speech predicts vocabulary; quality (diversity,
    decontextualized talk) predicts it more strongly later. Overheard speech becomes learnable from about 18–30
    months. Naps after learning consolidate and generalize new words. (b; one RCT, several experiments)
11. **Open data**: there is **no open, registration-free source of real all-day home audio or real infant-directed
    speech in quantity** (CHILDES media now needs a sign-in, HomeBank is restricted). The contingent caregiver must be
    the local LLM with Kokoro voices, its utterance statistics taken from real CDS text (CHILDES text inside the BabyLM
    corpus). Open sources exist for overheard talk (podcasts, AMI, Santa Barbara Corpus), songs (Hilton et al.
    infant-directed song corpus, LibriVox), picture books with read-aloud audio (Global Storybooks), faces talking
    (RAVDESS, CREMA-D, GRID), hands and objects (Toybox, CORe50, EPIC-KITCHENS), and for evaluation (Wordbank CDI
    data, Peekbank looking-while-listening data). See section 9.

---

## 1. Time budget

### 1.1 Sleep and naps

| Age | Total sleep per 24 h, mean (range ±1.96 SD) | Naps per day | Daytime nap time | Source |
|---|---|---|---|---|
| 0–2 months | 14.6 h (9.3–20.0) | 3.1 (0–5 months) | 3.1 h (under 12 months, all) | Galland 2012 Table 2 and 3; Staton 2020 |
| about 3 months | 13.6 h (9.4–17.8) | 3.1 (0–5 months) | as above | Galland 2012 |
| about 6 months | 12.9 h (8.8–17.0) | 2.2 (6–11 months) | as above | Galland 2012 |
| about 9 months | 12.6 h (9.4–15.8) | 2.2 | as above | Galland 2012 |
| about 12 months | 12.9 h (10.1–15.8) | 1.2 (1–2 years) | 2.3 h (1–2 years) | Galland 2012; Staton 2020 |
| 1–2 years | 12.6 h (10.0–15.2) | 1.2 | 2.3 h | Galland 2012; Staton 2020 |
| 2–3 years | 12.0 h (9.7–14.2) | about 1 | 1.9 h | Galland 2012; Staton 2020 |

- Night consolidation: the longest sleep period grows from 5.7 h (0–5 months) to 8.3 h (6–24 months); it lengthens by
  39 minutes per month from 1 to 6 months (Galland 2012, full text). (a)
- The switch from two naps to one is concentrated at 12–18 months; fewer than 2.5% of children stop napping before 2,
  33% have stopped by 3 years, 57% by 36–48 months, 94% by 5 years (Staton 2020, full text, meta-analysis). (a)
- Guidelines agree: 14–17 h at 0–3 months, 12–16 h at 4–11 months, 11–14 h at 1–2 years, 10–13 h at 3–4 years,
  naps included (WHO 2019, read through the news release). (a)
- Parent reports overstate sleep: actigraphy gives 14 to 50 min less (as cited in Galland 2012). Predominantly Asian
  samples sleep about an hour less. (b)

### 1.2 Awake time and how it is spent

- **Awake hours** (c, 24 h minus the means above): about 9.5 h at 0–2 months, 10.5 h at 3 months, 11–11.5 h at
  6–24 months, about 12 h at 2–3 years.
- **Crying and fussing** take part of early awake time: 117–133 min per 24 h in the first 6 weeks, 68 min at 10–12
  weeks (Wolke 2017, abstract, 28 diary studies, 8,690 infants). (a)
- **Interaction versus alone versus overhearing.** No source read gives the share of awake time an infant spends
  alone. The nearest measures:
  - In home play sessions with the mother, infants were *unengaged* 21% of the time at 6 months, falling to 3% at 18
    months; engaged with objects alone 37–43%; engaged with the mother's person (face-to-face) 12% at 6 months falling
    to 5% at 18 months; passively jointly engaged 17–23%; and in **coordinated joint engagement** (looking between
    partner and object) 2% at 6 and 9 months, 4% at 12, 11% at 15, **27% at 18 months** (Bakeman & Adamson 1984 Table
    1, full text; 28 infants). With a peer instead of the mother, joint engagement was far rarer. (b)
  - 20–30% of everyday audio samples contain no speech at all (review by de Barbaro & Fausey 2022, full text, citing
    others). Speech is bursty: home routines alternate silence with dense peaks (Tamis-LeMonda et al. 2017, abstract).
    (b)
  - In one family recorded 9.6 h a day from 9 to 24 months, about 1,150 of 4,260 hours of household audio (27%)
    contained speech (Roy, Frank & Roy 2009, full text). (b, one family)
  - Tsimane infants: one-on-one directed speech under 1 min per daylight hour, four times less than for the others
    present in the same moments (Cristia et al. 2019, full text). (b)
- **Activity shares** are in section 5.1.

---

## 2. Speech heard

### 2.1 Amount (LENA-style all-day recordings)

| Age | Adult words per 12-h day | Child vocalisations | Conversational turns | Source |
|---|---|---|---|---|
| 2 months | 15,439 | 776 | 271 | Gilkerson 2017 Table 2 |
| 12 months | 14,136 | 1,245 | 341 | Gilkerson 2017 Table 2 |
| 18–24 months | 11,768 (SD 4,159; range 3,372–21,069) | | 440 (SD 221; range 59–967) | Gilkerson 2018 (n = 44 in that age group) |
| 24 months | 12,977 | 2,197 | 547 | Gilkerson 2017 Table 2 |
| 36 months | 12,990 | 2,401 | 533 | Gilkerson 2017 Table 2 |

- All Gilkerson numbers: 329 children aged 2–48 months, 3,213 twelve-hour recordings; "approximately 12,300 adult
  words over the course of a 12-hr day"; adult words are "age independent after early infancy"; turns grow about 17
  per month up to 26 months, then flatten (full text, earlier report; abstract re-read today). (b)
- Turn counts are LENA's least accurate measure: correlation with human counts about .36 across six validation
  studies, and LENA tends to undercount them (Cristia 2021, full text, earlier report). (b)
- Spread between families is huge: in 29 low-income Spanish-speaking families at 19 months, child-directed words per
  day ranged from 670 to more than 12,000, and all adult words from under 2,000 to almost 29,000 per 10-hour day
  (Weisleder & Fernald 2013, full text, earlier report). (b)
- One talkative family (three caregivers) produced 23,055 words a day of caregiver plus child speech, 9–24 months
  (Roy, Frank & Roy 2009, full text). (b, one family)
- Hart & Risley 1995 (616 to 2,153 words per hour by social class) were not read (listed only).
- **Hours of speech** (c): at 2–2.5 words per second of speaking time (slower in infant-directed speech, which has a
  slower articulation rate; Cox 2023, abstract), 13,000–15,000 words make about **1.5–2 h of adult speech audio a
  day**. Cross-check: random two-minute clips across five language groups contained 3.7 min/h of speech to the
  child plus 10.1 min/h of speech to adults, about 14 min per recorded hour (Bunce et al. 2024, full text in part);
  in LENA's dense conversational blocks, North American infants heard 11.4 min/h child-directed plus 7.3 min/h
  adult-directed (Bergelson et al. 2019, full text). Over 11–12 awake hours that gives 1.5–3.5 h, the upper value
  for dense blocks only. (c)
- **Lexical variety:** about 75 different nouns in one hour and about 200 in 10 hours of an infant's day (de
  Barbaro & Fausey 2022, full text, citing Bergelson et al. 2019 "Day by day, hour by hour"). An hour of video
  contains 2–4 times more nouns per minute than the day-long average. (b)

### 2.2 Child-directed versus overheard

- **North American homes, 3–20 months:** 65% of adult speech sounded child-directed (SD 22%; range 17% to 100%). The
  child-directed amount did not change with age, the adult-directed amount fell (about 45 s less per hour for each
  month of age), so the child-directed share rose by more than 2 percentage points a month; the youngest infants heard
  a share about 40% lower than the oldest. Women produced 2.5 times more child-directed speech than men (8.6 vs 3.2
  min/h). Higher maternal education added 1.3 min/h of child-directed speech per level. Caveat: measured only inside
  LENA "conversational blocks", 61 children, one day each (Bergelson et al. 2019, full text). (b)
- **Five language groups, random clips, 2–36 months** (North American English, UK English, Argentinian Spanish,
  Tseltal, Yélî Dnye; 69 children): target-child-directed 3.66 min/h (median 3.24), adult-directed 10.08 min/h
  (median 8.34). Directed speech did not change with age; adult-directed speech fell (preliminary). Women's speech
  dominated both (Bunce et al. 2024, full text in part). (b)
- **Chicago versus Yucatec Maya** (numbers of utterances in the video samples, units as reported by the original
  study; Shneidman & Goldin-Meadow 2012, as tabulated in Cristia 2019, full text):

  | Group | Age (months) | Overheard | Directed | % directed |
  |---|---|---|---|---|
  | Chicago | 14 / 23 / 30 | 341 / 475 / 631 | 605 / 652 / 970 | 64 / 58 / 61 |
  | Yucatec Maya | 13 / 24 / 33 | 220 / 262 / 142 | 55 / 228 / 209 | 20 / 47 / 60 |

  Rural Mozambique: 43 directed utterances at 13 months against 436 for Dutch infants, same units (Vogt et al. 2015,
  as tabulated in Cristia 2019). (b)
- **US multi-speaker homes at 30 months:** 69% directed, 31% overheard (Shneidman et al. 2013, full text). (b)
- **Tseltal Maya, 0–3 years:** 3.63 min/h directed (range 0.83–6.55) against 21.05 min/h to others (Casillas, Brown &
  Levinson 2020, full text, earlier report). (b)
- **Tsimane (Bolivia):** under 1 min per daylight hour of one-on-one speech to children under 4, the same from birth to
  4 years; earlier observation studies, converted to minutes per hour, range from 0.7 (Tsimane, 0–12 months) through
  2–6 (Guatemala, !Kung, Boston working class) to 10 (Boston middle class) (Cristia et al. 2019 Table 3, full text). (b)
- A systematic review reports consistently more infant-directed input in urban than in rural communities (Cristia
  2023, listed only, as summarized by Bunce et al.). (b)
- **SES:** across 19 studies, SES made a large difference to child-directed speech but none to all speech around the
  child (Dailey & Bergelson 2022, abstract). Across 1,001 children on six continents, adult talk was not predicted by
  maternal education, age, gender or multilingualism (Bergelson et al. 2023, full text in part). (b)

### 2.3 Who talks: number of speakers and the main caregiver's share

- **Gender:** 2–3 times more speech from women than from men; 8 of 61 children heard no male speech in the sampled
  blocks (Bergelson et al. 2019, full text). (b)
- **Top talker:** in 44 infants aged 6–17 months, each of five common nouns was said by about 5 talkers (range 1–13),
  about 9 distinct talkers across the five words, and the top talker produced about 64% of tokens (Bulgarelli, Mielke
  & Bergelson 2021, full text, earlier report). North American infants hear about 6 different people a day (Bergelson
  & Aslin 2017 as cited there; that paper was read for other numbers but this one was not found in what was read, so
  treat it as listed only). (b)
- **Mother's share, North America:** at 14 months 79% of all sentences around the child came from the mother, 13% from
  other adults, 8% from other children; of directed sentences 87% from the mother, about 11% other adults, about 1%
  children (Shneidman 2010, secondary, in Cristia 2019). (b)
- **Yucatec Maya at 13 months:** 60% of all sentences from other children, 31% mother, 9% other adults; of directed
  sentences, 24% mother, 11% other adults, about 65% children; the child source of all sentences reached 90% by 3 years
  among Mayans and stayed about 10% for Americans (same source). About 7 people present against 2.8 in Chicago
  (Shneidman & Goldin-Meadow 2012, full text). (b)
- **Tsimane:** the mother is the main source from birth to 3 years; other children (mostly siblings under 12) give
  about 38% of speech addressed to children under 3 (Cristia et al. 2019, full text). (b)
- **Faces:** about 8.2 different people per infant across the head-camera recordings (range 2–20, the coding cap),
  not changing with age, but the most frequent person's share fell with age (Jayaraman, Fausey & Smith 2015, full
  text). (b)
- Electronic speech (TV, toys) exists in the day but no share was read. (gap)

### 2.4 Conversational turns per day

See the table in 2.1. Turns grow from about 270 to about 550 per 12 hours between 2 and 24 months and then flatten.
Infant turn timing: about a third of infant vocalisations overlap the mother's at 3–5 months, falling to about 20% at
18 months; infants take about 1 s to respond; children's answers to caregivers' questions take a median 867 ms at
1;8 and 523 ms at 3;5, against 371 ms for caregivers. Details and sources are in RESEARCH_TURNS.md and
RESEARCH_DIALOGUE_LEARNING.md (Hilbrink 2015, Gratier 2015, Nguyen 2022, Casillas, Bobb & Clark 2016). (b)

---

## 3. What child-directed speech is like, by age

### 3.1 Utterance length and form

- **MLU in words, speech to infants** (two mothers, day recordings; Soderstrom, Blossom, Foygel & Morgan 2008 Table 2,
  full text):

  | Mother | 6–10 months | 12 months | 18 months |
  |---|---|---|---|
  | MOT1 (other adults and siblings present) | 4.38 | 4.58 | 4.14 |
  | MOT2 (alone with the infant) | 2.95 | 3.44 | 3.51 |

  Word density 42–90 words per minute of recording; utterance density 12–18 per minute. Speech to adults typically
  has MLU of 8 or more morphemes (as cited there). (b)
- **Fine tuning to the child:** in the one-family dense corpus, all three caregivers' MLU fell until about 16 months,
  when the child began combining words, then rose with the child's MLU (correlations .55–.62). Caregivers shortened the
  utterances containing a particular word just before the child first said it (Roy, Frank & Roy 2009, full text). (b)
- **First-year simplification peaks in the second half of the first year:** 80 Italian mothers at 3, 6, 9 and 12
  months; low lexical variety and syntactic complexity, but many complex and well-formed utterances (Genovese et al.
  2020, abstract). (b)
- **Constructions:** in 12 English mothers' speech to 2-year-olds, only about 15% of utterances had subject-verb-object
  form; most were questions, imperatives, copulas and fragments; 51% of all utterances began with one of 52 item-based
  frames, mostly two words long, and 45% began with one of just 17 words (Cameron-Faulkner, Lieven & Tomasello 2003,
  abstract). (b)

### 3.2 Single-word utterances

- **9.0% of mothers' utterances to 9–15-month-olds were isolated words** (8 mothers; first 600 utterances of each of 3
  sessions; a word counted as isolated if separated by at least 300 ms from all other speech; "yes", "no", "bye-bye",
  "hmm" and 55 other special forms excluded, so the true share of one-word utterances is higher). Every mother used
  them; each child heard about 63 distinct isolated word types, 27% repeated close in time. 40% of the words a child
  said by the first CDI had been heard in isolation from that child's own mother (82% if pooled across mothers), and
  the frequency of hearing a word in isolation predicted whether the child would say it while its total frequency did
  not (Brent & Siskind 2001, full text). (b; the prediction result is disputed by later work, listed only)
- Two other mothers: isolated single words 7% and 15% of utterances at 6–10 months; all word-level utterances 10–19%
  (Soderstrom et al. 2008 Table 3, full text). (b)
- In the one-family corpus caregivers' share of single-word utterances fell over 9–24 months for two of three
  caregivers (Roy, Frank & Roy 2009, full text; values only in a figure). (b)
- **Paralinguistic material**: interjections, laughs, gasps, sound effects and routines were 23% and 31% of utterances
  at 6–10 months, falling to 12–13% for one mother by 12–18 months; earlier studies give 20–40% and 49% (Soderstrom et
  al. 2008, full text, citing Snow and van de Weijer). (b)

### 3.3 Repetition and variation sets

- Variation sets (successive utterances with the same aim, partly repeated and varied: "Where's the ball? Where is it?
  Is it under the chair?") are frequent in CDS and more frequent than in adult-directed speech (Küntay & Slobin 1996,
  listed only; Rosemberg et al. 2026, abstract). One secondary source puts them at 25–30% of Turkish CDS (listed only).
  Rates tend to fall as children get older, though some languages show increases (Lester et al. 2022, abstract). They
  are more frequent in higher-SES caregivers' input in Hebrew and English (Tal & Arnon 2018, abstract) and vary with
  activity (Alam et al. 2022, abstract). Grade (b) that they are frequent; **no reliable percentage was read**.

### 3.4 Questions, naming and routines

- Questions are 25–36% of utterances to 6–10-month-olds and 33–56% at 12–18 months in two mothers, mostly yes/no
  questions (Soderstrom et al. 2008 Table 6, full text). Snow (1977) found above 40% to 3-month-olds; a Dutch case
  study only about 10% (both secondary, in Soderstrom 2008). In noun-containing utterances at 6–7 months, questions were
  26% in an hour of video and 19% over the day (Bergelson et al. 2019 "Day by day", full text). (b)
- Naming: see section 4.2 for how often names coincide with the object.
- **Routines:** speech differs systematically by activity (feeding, grooming, book sharing, object play, transitions) in
  amount, diversity, function and semantic content (Tamis-LeMonda et al. 2019, abstract, 40 mothers of 13-month-olds).
  **The activity-specific word lists and numbers were not accessible.** The CDI itself has a "games and routines"
  section (bath, peekaboo, night-night and similar), which shows that routine words are among the earliest learned (a).
- At 13 months the adult talk is densest in story time and organized play and lowest in travel and outdoor play; at
  daycare: organized play 276 adult words per 5 minutes, mealtime 125, general play 85, personal care 80, outdoor play
  30 (Soderstrom & Wittebolle 2013, full text, 11 children, 12–29 months). (b)

### 3.5 Infant-directed prosody

- Infant-directed speech and song are recognizable from acoustics alone across 21 societies (1,615 recordings, 410
  people), and naive listeners from many countries guess infant-directedness above chance (Hilton et al. 2022,
  abstract). (a)
- Meta-analysis of 88 studies: pitch (f0), articulation rate and vowel duration become more adult-like as the infant
  grows; f0 variability and vowel space area stay exaggerated throughout (Cox et al. 2023, abstract). (a)
- Infants prefer infant-directed speech: d = 0.35 across 67 labs, stronger in older infants and for their native
  language (ManyBabies 2020, listed only). (a for the preference)

### 3.6 Songs and rhymes

- 6–12 months: 9% of everyday seconds are musical, a median of about **55 minutes a day** (about 8 min to 4.3 h);
  51 different tunes and 3 different voices per day; about a third live, about three-quarters recorded (some both);
  vocal music in more than half of bouts; 63% of tunes heard for under 29 seconds a day (Mendoza & Fausey 2021, full
  text, 35 infants). (b)
- Under 2 years: about 34 minutes a day listening to music (Common Sense census 2020, full text). (b)

### 3.7 Shared book reading

- About half of families read to their infant at least once a day (de Barbaro & Fausey 2022, full text, citing
  others). Parent surveys: 28 min a day under 2, 33 min at 2–4 years (Common Sense 2020); momentary sampling gives
  about 2% of awake time at 4–13 months (Franchak et al. 2026, full text). (b)
- Board books about 140 words, picture books about 228; one book a day adds up to about 297,000 book words by age 5
  (Logan et al. 2019, press release). (b)
- **Books are lexically richer than talk:** more word types at any matched number of tokens (Montag, Jones & Smith
  2015, abstract); denser, more diverse, rarer, later-learned and more abstract words, more nouns and adjectives,
  fewer pronouns and questions than CDS (160 books against 3.8 million words of British CHILDES CDS; Dawson et al.
  2021, full text, abstract and introduction). (a/b)

### 3.8 Narratives and talk about absent things

- Using language to talk about the past is a milestone of the second year (one of five tracked in Tamis-LeMonda,
  Bornstein & Baumwell 2001, abstract). Decontextualized language (past, future, pretend, explanations) addressed to
  preschoolers predicts later vocabulary beyond quantity (Rowe 2012, abstract). No numbers on its share by age were
  read. (b) For the spec: almost no talk about absent things before about 18 months, growing over the third year (c).

---

## 4. What is seen

### 4.1 Faces, hands and objects by age

- **Faces:** about 15 minutes of every waking hour (about 25% of frames) at 1–3 months, about 5 minutes (8%) at about
  11 months (22 infants, more than 100 h of head-camera video; Jayaraman, Fausey & Smith 2015, full text). More than
  half of faces are frontal with both eyes visible; early faces are often closer than 2 feet. (b)
- **Faces and hands together:** about 27% of scenes contain a face and/or a hand at every age from 1 to 24 months;
  faces decline and hands increase; 92% of hands seen are other people's, 76% touch something and 48% hold something
  (34 infants, 143 h; Fausey, Jayaraman & Smith 2016, full text; per-age values only in a figure). (b)
- **A few objects dominate:** mealtimes at 8½–10½ months: 745 object types, median 8 objects per image; 7 types (under
  1%) make up 33% of object instances; more than 75% of types appear in 25 images or fewer; power-law distribution. The
  15 most frequent (table, shirt, chair, bowl, cup, bottle, food, window, pants, spoon, toy, plate, door, picture,
  couch) are all among the first nouns children learn (Clerkin et al. 2017, full text). (b)
- **Objects in hand, 13–23 months:** 61% of each hour is spent with objects, about 64 bouts an hour, median bout 9.8 s,
  about 60 different objects per 2 hours, about equal shares of toys and non-toys (Herzberg et al. 2021, full text, 40
  children). (b)

### 4.2 Naming and the named object

- At 6 months the referent of a concrete noun was present and attended in about 50% of utterances over the day (60% in
  an hour of video); the more co-presence, the more words understood (r = .39) (Bergelson & Aslin 2017, full text, 51
  infants). (b)
- At 7–11 months, for 40 early-learned categories, the object was present in 45% of mealtimes but named in 7%; when
  named, the object was present 74% of the time, named about 3.4 times per mealtime (Clerkin & Smith 2022, full
  text). (b)
- At 12–15 months only about 7% of parents' naming moments let observers guess the word from the muted scene; about 90%
  were uninformative (Medina et al. 2011, full text). What made the 7% transparent was the object appearing or being
  attended **at the moment of the word**; shifting by 1–2 s hurt (Trueswell et al. 2016, abstract). (b)
- At 19–25 months, in home toy play (about 5 naming utterances a minute), named objects filled 5.2% of the visual field
  against 1.4% for others and were in view 76% against 51% of the time, mostly because a hand, often the toddler's, was
  holding them (Suanda et al. 2019, full text). In the lab, objects that were large in the toddler's view at naming
  were the ones learned (Yu & Smith 2012, listed only; Pereira, Smith & Yu 2014, abstract; read through Suanda et al.).
  (b)

### 4.3 Joint attention by age

- 9–15 months: infants move from sharing, to following (gaze, point), to directing attention; time in joint engagement
  and mothers' talk that follows the infant's focus predict first gestures and words (Carpenter, Nagell & Tomasello
  1998, abstract). Mothers' references to what the child already attends to correlate with vocabulary at 21 months
  (Tomasello & Farrar 1986, abstract). (a)
- Coordinated joint engagement with the mother: 2% of play time at 6–9 months, 4% at 12, 11% at 15, 27% at 18 months
  (Bakeman & Adamson 1984, full text). (b)
- 11–24 months: joint attention to the same object takes 35% of play time in bouts of about 2 s; in 82% of these
  moments someone holds the object; infants look at the parent's face only 12% of the time, so joint attention runs
  through hands, not eyes (Yu & Smith 2017, full text). (b)

---

## 5. Activities and routines

### 5.1 Share of the day by activity

Text-message sampling once an hour, 10 times a day; 120 infants (Franchak, Ford, Fausey & Luna 2026, full text,
pages 1–3 and 14–21):

| Activity | % of daytime (naps included) | % of awake time |
|---|---|---|
| Play | 33.1 | 48.4 |
| Nap | 32.2 | — |
| Eating, drinking | 15.0 | 22.0 |
| Errands, transport | 8.1 | 12.0 |
| Media | 3.9 | 6.2 |
| Comforting | 3.2 | 4.8 |
| Bathing, dressing | 2.0 | 3.0 |
| Reading | 1.4 | 2.1 |
| Other | 1.0 | 1.5 |

- 4–7 months: play 29.8%, eating 13.6%, nap 35.2%, comforting 6% of daytime. 10–13 months: play 36.3%, eating 16.4%,
  nap 29.5%, comforting 0.5%. (b)
- 12–29 months (11 children, home and daycare): general play and naps together about half the day, meals more than
  10%, outside play 5% at home and 11% at daycare, story time under 2% (Soderstrom & Wittebolle 2013, full text). (b)
- No direct time-use data were found for 0–3 months or 18–36 months at home. (gap)

### 5.2 Screens and the video deficit

- **Exposure:** under 2 years about 49 min a day of screens (TV and video 45 min, video chat under 1 min); 2–4 years
  about 2 h 30 min (Common Sense census 2020, Table B, full text). Only about a quarter of under-2s meet "no screens"
  (2022 meta-analysis, listed only). Guidance: WHO 2019, no screens under 2, at most 1 h at 2–4 years (news release);
  AAP 2016, avoid under 18 months except video chat (press release). (a for the guidance; b for amounts)
- **Video deficit:**
  - 9 months: about 5 hours of live Mandarin (book reading and toy play over 4 weeks) kept a Mandarin sound contrast
    perceivable; the same material by audio-visual recording or audio alone had **no effect** (Kuhl, Tsao & Liu 2003,
    full text, first pages). (a)
  - 12–18 months: a month of a best-selling baby DVD taught no more of its words than not watching it (DeLoache et al.
    2010, press release). (b)
  - Meta-analysis, 0–6 years (59 reports): learning from video is about 0.5 SD worse than live, shrinking with age; it
    did not differ between live-streamed and prerecorded video in that analysis (Strouse & Samson 2021, abstract). (a)
  - **Contingency rescues video:** 24–30-month-olds learned new verbs over video chat (66.9% correct looking) and live
    (64.2%) but not from yoked non-contingent video (50.1%, chance) (Roseberry, Hirsh-Pasek & Golinkoff 2014, full
    text). 12–25-month-olds learned words and the partner from a week of live video chat but not from prerecorded
    video (Myers et al. 2017, press release). (b)

### 5.3 Overheard conversation

- Lab: 18-month-olds learn a label from overheard speech when the task is simple and tested at once (Floor & Akhtar
  2006, secondary, via Shneidman et al. 2013; Gampe et al. 2012, listed only). At about 2;1 overheard learning equals
  addressed learning for nouns, at about 2;6 for nouns and verbs (Akhtar, Jipson & Callanan 2001, abstract). (b)
- Home: 18-month-olds did not recognize words they hear mostly overheard; 24- and 30-month-olds did (Jin, Foushee,
  Casey & Casillas 2026, press release). Overheard speech is lexically more complex than CDS up to at least 30 months
  (Foushee, Griffiths & Srinivasan 2016, abstract). In US homes, overheard words added nothing to predicting vocabulary
  (Weisleder & Fernald 2013; Shneidman et al. 2013). Tseltal infants of 5–15 months understand common nouns although
  most of their input is overheard (Foushee & Srinivasan 2024, full text). (b)

---

## 6. What children understand and say

| Age | Comprehension | Production | Source and grade |
|---|---|---|---|
| 6–9 months | look at the named picture for many common nouns, without lab training | babbling | Bergelson & Swingley 2012, abstract (a); replication 6–16 months, n = 49, rise around 14 months: Bergelson & Swingley 2015, abstract (b) |
| 10 months | abstract words (e.g. all gone, eat, hug) understood on average from 10 months, not earlier | | Bergelson & Swingley 2013, abstract, n = 98 (b) |
| 10–15 months | understands 50 words (Norwegian 25th–75th percentiles) | | Wordbank book, full text (b) |
| about 12 months | | first words; "most children speak at most only a few words before their first birthday" | Wordbank book (a) |
| 13–16 months | | 10 words (Norwegian quartiles) | Wordbank book (b) |
| 16–20 months | most words on the infant form understood by about 18 months | **median child produces 50 words between 16 and 20 months in every language** | Wordbank book (a) |
| 18–23 months | | 100 words (Norwegian quartiles) | Wordbank book (b) |
| 20–26 months | | 200 words (Norwegian quartiles) | Wordbank book (b) |
| 24 months | | **US English mean 319 words (SD 175) of 680 on the form** | Wordbank book (a) |

- Variability is very large at every age (Fenson et al. 1994, abstract, 1,803 children; Wordbank: the
  median-absolute-deviation-to-median ratio is about 1 for production at 12–24 months). Sex, SES and birth order
  explain little (1–2% for sex). (a)
- **Turn-taking development:** see 2.4 and RESEARCH_TURNS.md. Proto-conversation from 2–3 months with much overlap;
  overlap falls in the second year; response latency about 1 s for years, getting faster slowly. (b)
- **Sleep consolidates word learning:**
  - 6 and 12 months: only infants who napped at least 30 min within 4 h after learning remembered new actions after 4
    and 24 h (Seehagen et al. 2015, abstract). (b)
  - 9–16 months: after a nap of about 1.5 h, infants remembered specific word meanings and **generalized** words to new
    category members; those kept awake did not; the effect tracked sleep spindles (Friedrich et al. 2015, abstract).
    (b)
  - 15 months: napping after exposure to an artificial language allowed a more abstract rule to be learned (Gómez,
    Bootzin & Nadel 2006, abstract). (b)
  - 16 months: only the nap group improved on two new word-object pairs after a 2-h delay (Horváth et al. 2015,
    abstract, n = 34). (b)
  - Preschool: reading different stories then napping matched the benefit of repeated reading; reading different
    stories and staying awake never caught up (Williams & Horst 2014, abstract). (b)

---

## 7. What is causal or strongly predictive, and what is only descriptive

| Factor | Kind of evidence | What it shows | Grade |
|---|---|---|---|
| **Contingent response to the infant's own vocalisations** | Experiments with yoked non-contingent controls (Goldstein et al. 2003, listed only; Goldstein & Schwade 2008, abstract); longitudinal (Tamis-LeMonda et al. 2001, abstract, n = 40) | 9.5-month-olds rapidly restructure their babbling toward the phonological pattern of contingent, not non-contingent, speech. Maternal responsiveness at 9 and 13 months predicts the timing of first words, 50 words, combinations and past talk, beyond the child's own behaviour. | (a) short-term causal on babbling form; (b) long-term |
| **Conversational turns** | One randomized trial (Ferjan Ramírez, Lytle & Kuhl 2020, abstract): coaching at 6, 10, 14 months raised parentese and turn-taking, both correlated with language growth at 18 months (about 100 vs 60 words, press release, listed only); longitudinal: turns at 18–24 months explain 14–27% of variance in IQ and vocabulary 10 years later after SES control, adult words much less (Gilkerson 2018, abstract); turns and vocabulary drive each other 9–24 months (Donnelly & Kidd 2021, abstract, n = 122); turns, not adult words, relate to Broca's area activation at 4–6 years (Romeo 2018, abstract) | Strongest predictor among the input measures; the RCT bundles turns with parentese, so the active ingredient is not isolated | (b) |
| **Live and contingent versus recorded** | Experiments (Kuhl 2003; DeLoache 2010; Roseberry 2014; meta-analysis Strouse & Samson 2021) | Little learning from non-contingent video before about 2–3 years; contingent video chat works | (a) |
| **Quantity of CDS** | Correlational (Weisleder & Fernald 2013: r = .57 with 24-month vocabulary, overheard .25 n.s.; mediated by processing speed); meta-analysis r = .20 (Anderson et al. 2021, abstract, 33 studies) | Predictive in industrialized samples; not experimentally isolated. Counterexample: Tseltal children hear very little and still learn on time (Casillas 2020; Foushee & Srinivasan 2024) | (b) |
| **Quality of CDS** (lexical diversity, syntactic complexity, decontextualized talk, fluent connected exchanges) | Meta-analysis r = .33 (Anderson et al. 2021, 35 studies), stronger with age and in naturalistic settings; diversity with toddlers and decontextualized talk with preschoolers predict later vocabulary beyond quantity (Rowe 2012, abstract); quality of interaction at 24 months explained 27% of expressive language a year later in low-income families, more than quantity (Hirsh-Pasek et al. 2015, abstract) | Predictive; becomes more important with age | (b) |
| **Isolated words** | Correlational within children (Brent & Siskind 2001) | Hearing a word alone predicts saying it; disputed | (b) |
| **Joint attention, follow-in naming, held objects** | Correlational and short lab studies (Tomasello & Farrar 1986; Carpenter 1998; Yu & Smith 2012; Suanda 2019) | Naming what the child already attends to, especially a held, large object, goes with learning | (b) |
| **Infant-directed prosody** | Preference experiments (ManyBabies 2020) | Infants attend to it more; effect on learning is plausible but smaller evidence (not read) | (a) preference, (b) learning |
| **Sleep after learning** | Nap versus wake experiments (section 6) | Consolidation and generalization of new words | (b) |
| **Talker variability** | Lab studies (listed only, via Bulgarelli 2021) | Several talkers can help word learning at some ages | (b) |
| Hours awake, number of talkers, speaker gender, activity shares, music time, screen minutes, book minutes, sibling input | Descriptive | Set the ecology, not shown to cause language growth by themselves | descriptive |
| SES | Correlational; meta-analysis | Differences sit in child-directed speech, not in total speech; small next to within-group spread | (b) |

Practical reading for this project (c): the parts of the day that carry causal weight are the **contingent, turn-taking
exchanges** with a live partner, timed to the learner's own vocalisations. Everything else (overheard talk, songs,
screens, books, the visual world) sets the statistics the learner learns from, but should not be expected to drive
production by itself.

---

## 8. Synthesis: the composition of a simulated day, by age band

Default setting: an urban, industrialized household (the best-studied case). A cross-cultural variant follows the
tables. Every number below is a recommendation for the spec, grade (c), built from the sources shown, whose own grades
are in the sections above.

### 8.1 Time and speech budget

| | 0–3 m | 3–6 m | 6–9 m | 9–12 m | 12–18 m | 18–24 m | 24–36 m | Sources |
|---|---|---|---|---|---|---|---|---|
| Asleep per 24 h | 14.5 h | 13.5 h | 13 h | 12.7 h | 12.6 h | 12.6 h | 12 h | Galland 2012 |
| Naps (count, daytime total) | 3–4, about 3 h | 3, about 3 h | 2, about 3 h | 2, about 3 h | 2 then 1, 2.3 h | 1, 2.3 h | 1 (a third stop by 3 y), 1.9 h | Galland 2012; Staton 2020 |
| Awake | 9.5 h | 10.5 h | 11 h | 11.3 h | 11.4 h | 11.4 h | 12 h | derived |
| of which crying/fussing | 1–2 h | under 1 h | small | small | small | small | small | Wolke 2017 |
| Adult words per day | 15,000 | 14,500 | 14,500 | 14,000 | 13,500 | 12,500 | 13,000 | Gilkerson 2017 (interpolated) |
| Adult speech audio per day | 1.7–2.1 h | 1.6–2 h | 1.6–2 h | 1.6–2 h | 1.5–1.9 h | 1.4–1.8 h | 1.4–1.8 h | at 2–2.5 words/s |
| Share child-directed | 40–50% | 45–55% | 50–60% | 55–65% | 60–65% | 60–70% | 60–70% | Bergelson 2019; Shneidman 2012, 2013 |
| Share overheard (adult-to-adult and to siblings) | 50–60% | 45–55% | 40–50% | 35–45% | 35–40% | 30–40% | 30–40% | complement |
| Conversational turns per day | 270 | 300 | 320 | 340 | 400 | 440 | 530–550 | Gilkerson 2017, 2018 (undercounts) |
| Speech-free stretches | 20–30% of awake time; bursty | same | same | same | same | same | same | de Barbaro & Fausey 2022 |
| Voices per day | 1 main (60–80% of CDS), 1 secondary, 2–4 occasional | same | same | same | same, plus more visitors/daycare | same | same | Bergelson 2019; Bulgarelli 2021; Shneidman 2010; Jayaraman 2015 |
| Female to male speech | 2–3 : 1 | same | same | same | same | same | same | Bergelson 2019 |
| Music | about 55 min, about 50 tunes, 3 voices | same | same | same | about 35–55 min | same | same | Mendoza & Fausey 2021; Common Sense 2020 |
| Screens (as in real homes; WHO advises none under 2) | none to little | 15–30 min | 30–40 min | 30–45 min | 40–50 min | 45–60 min | 1–2.5 h | Common Sense 2020 (49 min under 2; 2.5 h at 2–4 y); Franchak 2026 (6% of awake time at 4–13 m, about 40 min) |
| Book reading | a few minutes | about 10 min | about 13 min | about 13 min | 15–28 min | 20–28 min | 30 min | Franchak 2026; Common Sense 2020 |
| Offline consolidation (naps) placed after dense exchanges | yes | yes | yes | yes | yes | yes | yes | section 6 |

### 8.2 What the speech is like

| | 0–3 m | 3–6 m | 6–9 m | 9–12 m | 12–18 m | 18–24 m | 24–36 m | Sources |
|---|---|---|---|---|---|---|---|---|
| MLU of CDS (words) | 3–4 | 3–4 | 3–4.5 | 3–4.5 | 3–4.5, dipping to about 16 m | rising, 3.5–5 | 4–5+ | Soderstrom 2008; Roy 2009; Genovese 2020 |
| Isolated single content words | 7–15% | 7–15% | 7–15% (about 9%) | about 9% | about 9% | falling | falling | Brent & Siskind 2001; Soderstrom 2008; Roy 2009 |
| Interjections, sound effects, quasi-words, routines | 25–35% | 25–30% | 20–30% | 15–25% | 12–15% | about 12% | about 10% | Soderstrom 2008 |
| Questions | 30–40% | 25–35% | 25–35% | 30–40% | 33–50% | 30–50% | 30–40% | Soderstrom 2008; Bergelson 2019b |
| Subject-verb-object sentences | under 15% | | | | about 15% | about 15% | growing | Cameron-Faulkner 2003 |
| Frames: half of utterances start with one of about 50 short frames | yes | yes | yes | yes | yes | yes | yes | Cameron-Faulkner 2003 |
| Variation sets (repeat and vary within a few utterances) | frequent | frequent | frequent | frequent | frequent, slowly falling | | | section 3.3 (no reliable %) |
| Prosody | highest, slowest, widest pitch | | | | pitch and rate less exaggerated; pitch variability and vowel space stay exaggerated | | | Cox 2023 |
| Talk about absent things (past, future, pretend) | none | none | none | rare | rare | some | growing | Rowe 2012; Tamis-LeMonda 2001 |
| Distinct nouns heard | | | about 75 per hour, about 200 per day (6–7 m) | | | | more | Bergelson 2019b |

### 8.3 Contexts and what is seen

| | 0–3 m | 3–6 m | 6–9 m | 9–12 m | 12–18 m | 18–24 m | 24–36 m | Sources |
|---|---|---|---|---|---|---|---|---|
| Activities (share of awake time) | feeding, comforting, face-to-face, held, carried | play about 45%, eating 21%, comforting 9%, outings 12%, media 6%, bath/dressing 3%, books 2% | play about 48%, eating 22%, outings 12%, media 6%, comforting 1–5%, bath/dressing 3%, books 2% | play about 50%, eating 23%, comforting under 1%, rest as before | play about 50%, meals 15–20%, outings and outdoor play 5–11% | same | same, more pretend play and talk | Franchak 2026 (4–7 m and 10–13 m daytime shares divided by awake share; pooled shares for the rest); Soderstrom & Wittebolle 2013 |
| Faces in view | about 25% of frames (15 min/h), close, frontal, few people | about 20% (interpolated) | about 15% | about 8% | under 8% | | | Jayaraman 2015 |
| Faces or hands in view | about 27% | 27% | 27% | 27% | 27%, hands now dominant | 27% | not measured | Fausey 2016 |
| Objects | little | first object engagement | object engagement 37–43% of play; a few objects dominate | power law: 7 types = a third of views, about 8 per scene | objects 61% of each hour, about 60 objects per 2 h, 10-s bouts | same, held objects big and central | same | Bakeman & Adamson 1984; Clerkin 2017; Herzberg 2021 |
| Joint attention (coordinated) | none | none | about 2% | about 2–4% | 4–11% | 11–27%; joint attention to an object about 35% of play | high | Bakeman & Adamson 1984; Yu & Smith 2017 |
| Naming with referent present | | | about 50% of noun utterances | named object present in 74% of naming mealtimes; transparent in about 7% | same | named object in view 76% vs 51%, about 4 times larger, held | | Bergelson & Aslin 2017; Clerkin & Smith 2022; Medina 2011; Suanda 2019 |
| Overheard speech usable | no (exposure only) | no | no | no | not at home at 18 m; lab yes | yes at 24 m | yes, nouns and verbs | section 5.3 |
| Video without contingency | teaches little | little | little | little | little | little | little until about 30 m | section 5.2 |

### 8.4 Cross-cultural variant (high overhearing, many companions)

For a childhood like Tseltal, Yucatec or Tsimane children's: about the same adult speech overall, but directed speech
of 1–4 min per hour (15–20% of what is heard) in the first year, rising to about 50–60% by 2–3 years in Yucatec
families and staying low in Tseltal ones; about 7 people present instead of about 3; other children as the main
directed source from the second year (50–85% of input); more carrying and less face-to-face object play. (b for the
numbers in section 2.2; c for using it as a variant)

### 8.5 Example: one simulated day at 12 months (c)

- 24 h: 12.7 h asleep (night 10.4 h, two naps totalling about 2.3 h, placed after the morning and the afternoon
  exchanges), 11.3 h awake.
- Awake activities: play about 5.4 h, meals about 2.5 h, outings and transport about 1.3 h, media about 0.7 h, bath and
  dressing about 0.3 h, books about 0.2 h, comforting about 0.1 h; 20–30% of the awake time without speech.
- Speech: about 14,000 adult words (about 1.6–2 h of speech audio), about 60% to the child; one main voice giving about
  two-thirds of the child-directed words, one second adult (male voices at a third to half of female), two to four
  occasional voices; about 340 turns; questions about a third of utterances; isolated words about 9%; utterances of
  3–4 words; variation sets common.
- Music about 55 minutes in 50 short tunes, a third live.
- Visual: faces about 8% of frames, hands holding objects frequent; at meals the same 7 object types fill a third of
  views; a named object is present at about half of noun mentions, but transparent naming at only about 7% of naming
  moments.

### 8.6 Design notes, so behaviour stays a consequence (c)

1. Generate the day from activities (meal, play, bath, outing, book, song, overheard conversation), and let the talk
   come from the activity and from the learner's own sounds. Do not schedule lessons.
2. Keep transparent naming at natural rates. Most utterances are not about what is in view; only a few naming moments
   have the object held, large and centred at the time of the word.
3. Keep single-word utterances at about a tenth of CDS, inside variation sets and frames, not as a list of words.
4. Make the contingent partner the only source that reacts to the learner, with responses timed within about 1–2 s of
   the learner's vocalisation (RESEARCH_TURNS.md), as the evidence on causes points there.
5. Evaluate as one evaluates a child (section 9.3), at the same ages, and never feed the evaluation back into the
   composition of the day.

---

## 9. Mapping to open data

Rules for this section: no sign-up, registration, login, access form or click-through agreement; non-commercial
licences are acceptable; YouTube videos with subtitles and podcasts may be downloaded for local use (the owner's
decision). SAYCam and BabyView are excluded. Licence and access statements are quoted as read on the landing pages;
**read the linked page yourself before relying on a licence.**

### 9.1 Component by component

| Component of the day | Best open approximation | Access and licence (as read) | What it lacks |
|---|---|---|---|
| **Contingent, turn-taking caregiver talk** (the causal part) | Local LLM partner with Kokoro voices, talking about the current picture and answering the learner's vocalisations | Local; Kokoro weights Apache-2.0 (RESEARCH_LLM_CAREGIVER.md) | Synthetic voices; infant-directed prosody must be imposed (slower rate, higher and wider pitch); LLM text is longer and more varied than CDS unless constrained |
| Real CDS statistics for that partner (MLU, frames, questions, variation sets, isolated words) | CHILDES text inside the **BabyLM** corpus (Strict-Small: about 2.8 M CHILDES tokens; Strict: about 28 M) used to sample or constrain the partner's utterances | Hugging Face, no gating shown; card says "mit", but the CHILDES part is CC BY-NC-SA 4.0 at source (landing page) | Text only, no situation, no timing, no picture |
| Real infant-directed speech audio | **No good open source.** CHILDES media (Brent, Providence, Thomas): "users need to sign in and register". HomeBank: "password protected and restricted to members" | excluded by the no-registration rule | Real IDS audio in quantity |
| Infant-directed prosody and lullabies, cross-cultural | **Hilton et al. 2022 corpus** (Zenodo 5525161): 1,615 recordings, 410 people, 21 societies, infant- and adult-directed speech and song | "Open"; CC BY-NC-SA 4.0 (landing page) | Short elicited clips, mostly not English, no pictures |
| Overheard adult conversation | Podcasts with two or three hosts (allowed); **Santa Barbara Corpus** (60 recordings of mostly face-to-face conversation, about 249,000 words; CC BY-ND 3.0 US, no registration mentioned: keep local, do not publish clips); **AMI** meetings (CC BY 4.0, room audio, several talkers); People's Speech (CC-BY-SA and CC-BY 4.0) | landing pages | No household setting, no child present; podcasts have long turns and studio sound |
| Many voices, occasional speakers | SpokenCOCO (on the machine), LibriSpeech (about 1,000 h, CC BY 4.0, direct download) | landing page | Read or descriptive speech, not talk to a child |
| Isolated words (about a tenth of CDS) | Speech Commands and single words cut from SpokenCOCO (on the machine) | on the machine | Adult citation forms, not infant-directed; should stay a minority |
| Naming with the referent present and pointed at | Localized Narratives (on the machine): spoken description of a COCO image with the mouse trace aligned to the words, a stand-in for pointing | on the machine | Adult descriptive monologue, long sentences, few isolated names |
| Faces talking and singing (dominant at 0–6 months) | **RAVDESS** (CC BY-NC-SA 4.0, speech and song, 24 actors, open on Zenodo); **CREMA-D** (Open Database License, 91 actors; a form only "to keep a record"); **GRID** (CC BY 4.0, 34 talkers, fixed sentences); YouTube programmes with a presenter talking to camera | landing pages | Adults addressing adults (or a camera), acted; no infant-directed face-to-face video |
| Hands and objects, a few objects dominating | **Toybox** (CC BY 4.0, 360 toys, 12 categories, hand-held manipulation from a head-worn camera); **CORe50** (CC BY 4.0, 50 household objects held at eye level) | Zenodo / direct links | Adult hands, no speech; pairing them with synthetic naming is a construction, not ecology |
| Meals and kitchen scenes from the eyes of a person | **EPIC-KITCHENS-100** (CC BY-NC 4.0, about 100 h head-mounted video with audio, 45 kitchens; registration not mentioned); HD-EPIC (CC BY 4.0, listed only) | landing page | Adult's view and height; narrations recorded afterwards, not talk to a child |
| Household rooms and everyday actions | Charades / Charades-Ego ("academic or non-profit" use, no redistribution; registration not mentioned) | landing page (HF copy of README) | Scripted, short clips, little speech |
| Songs and nursery rhymes | Hilton corpus (above); **LibriVox** (public domain in the USA; nursery-rhyme albums exist, listed only); YouTube nursery-rhyme channels with subtitles; RAVDESS song | landing pages | Mostly recorded, not live; adult performance style |
| Shared picture-book reading | **Global Storybooks English** (40 illustrated stories, one audio track per page; CC BY 4.0, audio CC BY or CC BY-NC); African Storybook (CC BY 4.0, 5,508 books; single downloads appear open, listed only); Book Dash ("freely read, download, adapt"); StoryWeaver text via the pb-source repository (CC BY 4.0); Project Gutenberg illustrated books plus LibriVox readings; YouTube read-alouds | landing pages | One adult reader, no dialogic reading talk (questions, pointing, naming around the page); early-reader level rather than toddler board books |
| Screen exposure | YouTube toddler programmes with subtitles (presenters who name objects, sing and pause for the viewer; nursery-rhyme animation; read-alouds) | allowed by the owner | Non-contingent by nature, which is the point: real children get them too |
| Household non-speech sound | FSD50K ("released under CC-BY"; clips carry their own licences); ESC-50 (CC BY-NC 3.0; includes crying baby, door knock, vacuum cleaner) | Zenodo / GitHub | Not a household recording |
| Not usable here | Common Voice (now only via Mozilla Data Collective, account and terms); Ego4D and Ego-Exo4D (licence agreement); Something-Something (login); ChildLens (record removed) | listed only or landing page | |

### 9.2 Where no good open approximation exists (honest gaps)

1. **Real all-day home audio** with family voices, overlap, silence and electronic speech: none without registration.
2. **Real infant-directed speech in quantity:** none without registration; the Hilton corpus is small and elicited.
3. **A human caregiver's contingent response to the learner's own babble and gaze:** only the local LLM and Kokoro can
   provide contingency, with synthetic voices.
4. **The infant's own view of faces up close, and a toddler's view of held objects with naming at the moment of
   holding:** excluded (SAYCam, BabyView) or gone (ChildLens); Toybox and CORe50 have no speech.
5. **Face-to-face infant-directed talk on video:** none; acted adult-to-adult faces only.
6. **Siblings' and other children's voices as input:** not checked; no open source was found in this survey.
7. **Activity-specific routine words** (bath, meals, dressing): the study that measured them is not open; the CDI
   games-and-routines items can seed them (c).

### 9.3 Open norms for evaluating the learner like a child

| Norm | What it measures | Access and licence (as read) | Use |
|---|---|---|---|
| **Wordbank** (MacArthur-Bates CDI data) | Share of children who understand or say each word, by month, in many languages; vocabulary percentiles | "freely available for browsing, visualization, and download"; "Most datasets are shared under a CC-BY license; some carry CC-BY-NC". The CDI forms are copyrighted (CDI Advisory Board, sold by Brookes) | Compare the learner's word inventory with children's at the same simulated age; use the item data internally, do not republish the forms (c) |
| **Peekbank** | Looking-while-listening: hear a word, look at the right one of two pictures, by age; 44 datasets, 3,917 children, 134,969 trials, 6 languages | "All datasets are free to use in your own research"; licence not stated (landing page) | A comprehension test the learner can take exactly like an infant: two pictures, one spoken word, measure where its gaze or attention goes |
| Kuperman et al. 2012 age-of-acquisition ratings | Adult-rated age of acquisition for about 30,000 words | not verified (listed only) | Ordering words for later ages; adult estimates, not child data |
| Milestones in section 6 | Comprehension at 6–9 months, 50 words at 16–20 months, about 320 at 24 months | papers | Coarse checkpoints, never gates |

---

## References

Marks as defined at the top. "Earlier report" means read in full for the named file in this folder on 2026-11-30.

- Akhtar N, Jipson J, Callanan MA (2001). Learning words through overhearing. Child Dev 72:416–430. **abstract**
- Alam F, et al. (2022). Variation sets in the speech directed to toddlers in Argentinian households: SES and type of
  activity effects. J Child Lang. **abstract**
- American Academy of Pediatrics (2016). Media and young minds. **press release**
- Anderson NJ, Graham SA, Prime H, Jenkins JM, Madigan S (2021). Linking quality and quantity of parental linguistic
  input to child language skills: a meta-analysis. Child Dev 92(2). **abstract**
- Bakeman R, Adamson LB (1984). Coordinating attention to people and objects in mother-infant and peer-infant
  interaction. Child Dev 55:1278–1289. **full text** (scanned; one cell of Table 1, onlooking with mother at 6 months,
  unreadable)
- Bergelson E, Aslin RN (2017). Nature and origins of the lexicon in 6-mo-olds. PNAS 114:12916. **full text**
- Bergelson E, Amatuni A, Dailey S, Koorathota S, Tor S (2019b). Day by day, hour by hour: naturalistic language input
  to infants. Dev Sci. **full text**
- Bergelson E, Casillas M, Soderstrom M, Seidl A, Warlaumont AS, Amatuni A (2019). What do North American babies hear?
  A large-scale cross-corpus analysis. Dev Sci 22:e12724. **full text**
- Bergelson E, et al. (2023). Everyday language input and production in 1,001 children from six continents. PNAS
  120(52):e2300671120. **full text** (first 56%)
- Bergelson E, Swingley D (2012). At 6–9 months, human infants know the meanings of many common nouns. PNAS 109:3253.
  **abstract**
- Bergelson E, Swingley D (2013). The acquisition of abstract words by young infants. Cognition 127:391. **abstract**
- Bergelson E, Swingley D (2015). Early word comprehension in infants: replication and extension. Lang Learn Dev
  11:369. **abstract**
- Brent MR, Siskind JM (2001). The role of exposure to isolated words in early vocabulary development. Cognition
  81:B33–B44. **full text**
- Bulgarelli F, Mielke J, Bergelson E (2021). Quantifying talker variability in North-American infants' daily input.
  Cogn Sci 46:e13075. **abstract**; numbers from **full text, earlier report** (RESEARCH_LLM_CAREGIVER.md)
- Bunce J, Soderstrom M, Bergelson E, Rosemberg C, Stein A, Alam F, Migdalek MJ, Casillas M (2024/2025). A
  cross-linguistic examination of young children's everyday language experiences. J Child Lang 52(4):786–814.
  **full text** (first 40%; per-group table not read)
- Cameron-Faulkner T, Lieven E, Tomasello M (2003). A construction based analysis of child directed speech. Cogn Sci
  27:843–873. **abstract**
- Carpenter M, Nagell K, Tomasello M (1998). Social cognition, joint attention, and communicative competence from 9 to
  15 months of age. Monogr Soc Res Child Dev 63(4). **abstract**
- Casillas M, Bobb SC, Clark EV (2016). Turn-taking, timing, and planning in early language acquisition. J Child Lang
  43:1310. **full text, earlier report** (RESEARCH_DIALOGUE_LEARNING.md)
- Casillas M, Brown P, Levinson SC (2020). Early language experience in a Tseltal Mayan village. Child Dev 91(5).
  **full text, earlier report** (RESEARCH_DIALOGUE_DATA.md)
- Casillas M, Brown P, Levinson SC (2021). Early language experience in a Papuan community. J Child Lang 48:792.
  **listed only**
- Clerkin EM, Hart E, Rehg JM, Yu C, Smith LB (2017). Real-world visual statistics and infants' first-learned object
  names. Phil Trans R Soc B 372:20160055. **full text**
- Clerkin EM, Smith LB (2022). Real-world statistics at two timescales and a mechanism for infant learning of object
  names. PNAS 119(18). **full text**
- Common Sense Media (2020). The Common Sense census: media use by kids age zero to eight. **full text** (Table B);
  2025 edition **landing page**
- Cox C, et al. (2023). A systematic review and Bayesian meta-analysis of the acoustic features of infant-directed
  speech. Nat Hum Behav. **abstract**
- Cristia A (2023). A systematic review suggests marked differences in the prevalence of infant-directed vocalization
  across groups of populations. Dev Sci e13265. **listed only**
- Cristia A, Dupoux E, Gurven M, Stieglitz J (2019). Child-directed speech is infrequent in a forager-farmer
  population: a time allocation study. Child Dev 90:759–773. **full text**
- Cristia A, et al. (2021). A thorough evaluation of the Language Environment Analysis (LENA) system. Behav Res
  Methods 53. **full text, earlier report** (RESEARCH_DIALOGUE_DATA.md)
- Dailey S, Bergelson E (2022). Language input to infants of different socioeconomic statuses: a quantitative
  meta-analysis. Dev Sci 25:e13192. **abstract**
- Dawson N, Hsiao Y, Tan AWM, Banerji N, Nation K (2021). Features of lexical richness in children's books:
  comparisons with child-directed speech. Lang Dev Res 1. **full text** (abstract and introduction)
- de Barbaro K, Fausey CM (2022). Ten lessons about infants' everyday experiences. Curr Dir Psychol Sci 31:28.
  **full text**
- DeLoache JS, et al. (2010). Do babies learn from baby media? Psychol Sci 21:1570. **press release**
- Donnelly S, Kidd E (2021). The longitudinal relationship between conversational turn-taking and vocabulary growth in
  early language development. Child Dev 92:609. **abstract**
- Fausey CM, Jayaraman S, Smith LB (2016). From faces to hands: changing visual input in the first two years.
  Cognition 152:101. **full text**
- Fenson L, et al. (1994). Variability in early communicative development. Monogr Soc Res Child Dev 59(5).
  **abstract**
- Ferjan Ramírez N, Lytle SR, Kuhl PK (2020). Parent coaching increases conversational turns and advances infant
  language development. PNAS 117:3484. **abstract**; vocabulary figures **press release** (listed only)
- Floor P, Akhtar N (2006). Can 18-month-old infants learn words by listening in on conversations? Infancy 9:327.
  **secondary** (via Shneidman et al. 2013)
- Foushee R, Griffiths T, Srinivasan M (2016). Lexical complexity of child-directed and overheard speech. Proc
  CogSci. **abstract**
- Foushee R, Srinivasan M (2024). PNAS 121(23) (Tseltal infants' word comprehension). **full text**
- Franchak JM, Ford C, Fausey CM, Luna R (2026, accepted). Dev Sci (infants' everyday activities by momentary
  sampling). **full text** (pages 1–3 and 14–21)
- Frank MC, Braginsky M, Yurovsky D, Marchman VA (2021). Variability and Consistency in Early Language Learning: The
  Wordbank Project. MIT Press. **full text** (vocabulary chapter, through a page-reading tool)
- Friedrich M, Wilhelm I, Born J, Friederici AD (2015). Generalization of word meanings during infant sleep. Nat
  Commun. **abstract**
- Galland BC, Taylor BJ, Elder DE, Herbison P (2012). Normal sleep patterns in infants and children: a systematic
  review of observational studies. Sleep Med Rev 16:213–222. **full text**
- Gampe A, Liebal K, Tomasello M (2012). Eighteen-month-olds learn novel words through overhearing. First Lang 32:385.
  **listed only**
- Genovese G, et al. (2020). Infant-directed speech as a simplified but not simple register: a longitudinal study of
  lexical and syntactic features. J Child Lang. **abstract**
- Gilkerson J, et al. (2017). Mapping the early language environment using all-day recordings and automated analysis.
  Am J Speech Lang Pathol 26:248. **abstract**; Table 2 numbers from **full text, earlier report**
  (RESEARCH_DIALOGUE_DATA.md, first 75%)
- Gilkerson J, et al. (2018). Language experience in the second year of life and language outcomes in late childhood.
  Pediatrics 142(4):e20174276. **abstract**; group numbers from **full text, earlier report**
- Goldstein MH, King AP, West MJ (2003). Social interaction shapes babbling. PNAS. **listed only**
- Goldstein MH, Schwade JA (2008). Social feedback to infants' babbling facilitates rapid phonological learning.
  Psychol Sci 19:515. **abstract**
- Gómez RL, Bootzin RR, Nadel L (2006). Naps promote abstraction in language-learning infants. Psychol Sci.
  **abstract**
- Hart B, Risley TR (1995). Meaningful Differences. **listed only**
- Herzberg O, et al. (2021). Infant exuberant object play at home. Child Dev. **full text**
- Hilton CB, et al. (2022). Acoustic regularities in infant-directed speech and song across cultures. Nat Hum Behav
  6:1545. **abstract**; data availability section **full text**
- Hirsh-Pasek K, et al. (2015). The contribution of early communication quality to low-income children's language
  success. Psychol Sci 26. **abstract**
- Horváth K, Myers K, Foster R, Plunkett K (2015). Napping facilitates word learning in early lexical development. J
  Sleep Res. **abstract**
- Jayaraman S, Fausey CM, Smith LB (2015). The faces in infant-perspective scenes change over the first year of life.
  PLoS ONE 10:e0123780. **full text**
- Jin K, Foushee R, Casey K, Casillas M (2026). Child Dev (overheard word recognition at home). **press release**
- Kuhl PK, Tsao FM, Liu HM (2003). Foreign-language experience in infancy. PNAS 100:9096. **full text** (first pages)
- Küntay A, Slobin DI (1996). Listening to a Turkish mother. **listed only**
- Lester NA, Moran S, Allen SEM, Pfeiler B, Stoll S, Küntay AC (2022). Detecting structured repetition in
  child-surrounding speech. Cognition 221:104986. **abstract**
- Logan JAR, et al. (2019). When children are not read to at home: the million word gap. J Dev Behav Pediatr.
  **press release**
- ManyBabies Consortium (2020). Quantifying sources of variability in infancy research using the infant-directed-speech
  preference. AMPPS 3:24. **listed only**
- Medina TN, Snedeker J, Trueswell JC, Gleitman LR (2011). How words can and cannot be learned by observation. PNAS
  108:9014. **full text**
- Mendoza JK, Fausey CM (2021). Everyday music in infancy. Dev Sci. **full text**
- Montag JL, Jones MN, Smith LB (2015). The words children hear: picture books and the statistics for language
  learning. Psychol Sci 26:1489. **abstract**
- Myers LJ, LeWitt RB, Gallo RE, Maselli NM (2017). Baby FaceTime. Dev Sci 20(4). **press release**
- Pereira AF, Smith LB, Yu C (2014). A bottom-up view of toddler word learning. Psychon Bull Rev 21:178. **abstract**
- Romeo RR, et al. (2018). Beyond the 30-million-word gap. Psychol Sci 29. **abstract**
- Rosemberg CR, et al. (2026). Cross-linguistic and socioeconomic differences in the use of variation sets. J Child
  Lang. **abstract**
- Roseberry S, Hirsh-Pasek K, Golinkoff RM (2014). Skype me! Socially contingent interactions help toddlers learn
  language. Child Dev. **full text**
- Rowe ML (2012). A longitudinal investigation of the role of quantity and quality of child-directed speech in
  vocabulary development. Child Dev 83:1762. **abstract**
- Roy BC, Frank MC, Roy D (2009). Exploring word learning in a high-density longitudinal corpus. Proc CogSci 31.
  **full text**
- Seehagen S, Konrad C, Herbert JS, Schneider S (2015). Timely sleep facilitates declarative memory consolidation in
  infants. PNAS. **abstract**
- Shneidman LA, Goldin-Meadow S (2012). Language input and acquisition in a Mayan village. Dev Sci 15:659. **full
  text** (also read as tabulated in Cristia 2019)
- Shneidman LA, Arroyo ME, Levine SC, Goldin-Meadow S (2013). What counts as effective input for word learning? J
  Child Lang. **full text**
- Shneidman LA (2010), dissertation numbers. **secondary** (in Cristia 2019)
- Snow CE (1977); van de Weijer J (2002). **secondary** (in Soderstrom et al. 2008)
- Soderstrom M, Blossom M, Foygel R, Morgan JL (2008). Acoustical cues and grammatical units in speech to two
  preverbal infants. J Child Lang 35:869. **full text**
- Soderstrom M, Wittebolle K (2013). When do caregivers talk? The influences of activity and time of day on
  caregiver speech and child vocalizations in two childcare environments. PLoS ONE 8:e80646. **full text**
- Staton S, et al. (2020). Many naps, one nap, none: a systematic review and meta-analysis of napping patterns in
  children 0–12 years. Sleep Med Rev 50:101247. **full text**
- Strouse GA, Samson JE (2021). Learning from video: a meta-analysis of the video deficit in children ages 0 to 6
  years. Child Dev 92(1). **abstract**
- Suanda SH, Barnhart M, Smith LB, Yu C (2019). The signal in the noise: the visual ecology of parents' object naming.
  Infancy 24:455. **full text** (pages 1–5 and 7–11)
- Tal S, Arnon I (2018). SES effects on the use of variation sets in child-directed speech. J Child Lang.
  **abstract**
- Tamis-LeMonda CS, Bornstein MH, Baumwell L (2001). Maternal responsiveness and children's achievement of language
  milestones. Child Dev 72:748. **abstract**
- Tamis-LeMonda CS, et al. (2017). Power in methods: language to infants in structured and naturalistic contexts. Dev
  Sci. **abstract**
- Tamis-LeMonda CS, Custode S, Kuchirko Y, Escobar K, Lo T (2019). Routine language: speech directed to infants
  during home activities. Child Dev 90:2135. **abstract**
- Tomasello M, Farrar MJ (1986). Joint attention and early language. Child Dev 57:1454. **abstract**
- Trueswell JC, et al. (2016). Perceiving referential intent. Cognition 148:117. **abstract**
- Vogt P, Mastin JD, Schots DMA (2015); Klein et al. (1977); Konner (1977); Tulkin & Kagan (1972). **secondary** (in
  Cristia 2019)
- Weisleder A, Fernald A (2013). Talking to children matters. Psychol Sci 24:2143. **abstract**; numbers from **full
  text, earlier report**
- Williams SE, Horst JS (2014). Goodnight book: sleep consolidation improves word learning via storybooks. Front
  Psychol. **abstract**
- Wolke D, Bilgin A, Samara M (2017). Systematic review and meta-analysis: fussing and crying durations and
  prevalence of colic in infants. J Pediatr 185:55. **abstract**
- World Health Organization (2019). Guidelines on physical activity, sedentary behaviour and sleep for children under
  5. **news release, full text**
- Yu C, Smith LB (2012). Embodied attention and word learning by toddlers. Cognition 125:244. **listed only** (numbers
  via Suanda et al. 2019)
- Yu C, Smith LB (2017). Hand-eye coordination predicts joint attention. Child Dev 88:2060. **full text**

Data sources (section 9), all **landing page** unless marked: TalkBank CHILDES access page and ground rules; HomeBank
home page; childes-db; BabyLM-2026-Strict and Strict-Small dataset cards; Wordbank data pages; mb-cdi.stanford.edu;
Peekbank; Zenodo 5525161 (Hilton corpus); Global Storybooks English and its audio repository; pb-source repository;
African Storybook home; Book Dash home; LibriVox public-domain page; RAVDESS (Zenodo 1188976); CREMA-D (GitHub); GRID
(Zenodo 3625687); AMI licence and download pages; Santa Barbara Corpus (UCSB); LibriSpeech (OpenSLR 12); People's
Speech (HF); EPIC-KITCHENS site; Charades README (HF copy); Toybox (Zenodo 1289936); CORe50 site; FSD50K (Zenodo
4060432); ESC-50 (GitHub); ChildLens (Leuphana and DOI pages). **Listed only:** StoryWeaver site download conditions,
Global Digital Library, LibriVox nursery-rhyme albums, ManyBabies stimuli on OSF, Kuperman 2012 norms, HD-EPIC,
Ego4D, Ego-Exo4D, Something-Something v2, EGTEA Gaze+, Common Voice / Mozilla Data Collective, Brookes Web-CDI terms.
