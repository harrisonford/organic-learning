# The live page: a camera, a microphone and text streamed to the brain (2026-11-27)

Kris, 2026-11-27 16:00 and 21:30: a small app on SpacetimeDB that streams camera, text and sound to kid-a's brain in
real time and lets it do whatever it wants; "it doesn't matter if it's bad, I just want to see hints of something
forming"; SpacetimeDB so the page reacts well; hosting open ("we could host it ourselves but is there a better
quicker option like in spacetimedb itself?"); design decisions delegated while he sleeps. This file is the state
of that build: what runs, every decision and why, what was measured, what is not tested, what comes next.

## Where it is (21:51)

It runs. On the tailnet only: **port 9444 of the server's tailnet address, over https** (open it on a device that is on the
tailnet, press the button, allow camera and microphone). Code: `~/kid-a/live/` (committed there, not pushed);
the brain's side is `organic/live.py` and switches in `organic/stream.py`.

Tested end to end without a person: a synthetic page (a moving square, a tone) through the database to the brain
and back, and the real page in headless Chromium with a fake camera and microphone, over the tailnet address. **Not
tested: a real camera, a real voice, a phone's browser.** That is the first thing to find out in the morning.

## Hosting: the answer to Kris's question

- **The model cannot run inside SpacetimeDB.** A module is a sandboxed function (TypeScript on V8, or WebAssembly):
  no native libraries, no numpy, no state kept between calls, no file or network access in a reducer. SpacetimeDB's
  own guide for models is a "sidecar": a process that connects like any client. So the brain is a process *beside*
  the database wherever the database is.
- **The database could be on their cloud (Maincloud) in one command** (free tier: about 3 million calls a month).
  Not chosen: the brain would still run here, every frame and every 50 ms of sound would go to their cloud and come
  back (two extra trips), a camera's pictures would leave the house, and at 30 calls a second the free tier lasts a
  day of use.
- **Chosen: everything on arch-server.** SpacetimeDB 2.16.3 self-hosted (installed in user space, no root),
  the brain beside it, the page served from the same origin. A reducer call takes 3–4 ms round trip. The licence
  (BSL 1.1) allows one self-hosted instance. Cost: the server's CPU is shared with the lives and probes (below).
- If it ever goes public: Maincloud or a small VPS for the database and page, the brain staying here as a client
  that dials out. The code does not change, only the address.

## Shape

    page (TypeScript)  ──reducers──▶  SpacetimeDB module  ──subscription──▶  bridge (Node)  ──local socket──▶  brain
       ▲   camera 128×128 JPEG, 10 a second        event tables: frame_in, sound_in, text_in                    organic/live.py
       │   sound 16 kHz, 50 ms pieces              gaze_out, voice_out; brain_state (one kept row)              (stream brain,
       └──────────── subscription ◀──────────────────────────────────────────── reducers ◀──────────────────    10 ms clock)

Three user services: `kid-a-live-db` (SpacetimeDB, 127.0.0.1:3000, in memory; publishes the module when it
starts), `kid-a-live-brain` (Python), `kid-a-live-bridge` (Node). Tailscale serve, port 9444, tailnet only: `/` the
built page, `/v1` the database (the Funnel ports were not touched; checked after).

What the page shows: the camera with the eye's window over it and the trail of its jumps; what the cochlea handed
on (64 bands, 24 s); the mouth's 32 gestures in the vowel space, flashing when made and growing with habit; time
lived, counts, and how the brain keeps up with the clock. The brain's babble is played aloud.

## Decisions (mine, 2026-11-27 21:30–21:51; each can be undone)

1. **The brain is the stream brain (`organic/stream.py`) unchanged in what it does**, with the settings the probes
   ended on: both reflexes of the eye (what stands out and what moves; pursuit), eight stretches of bands, habits
   only from sounds heard. Not kid-a's turn-based brain, which has no clock. One brain (seed 0), born at 0 s on the
   page's first use, kept in `out/live/brain_s0.pkl` every five minutes and when it sleeps; it wakes from there.
2. **Sight works beside the clock** (`sight_later`): the visual cortex takes 50–100 ms a view on this machine while
   probes run; done inside the 10 ms step it made a step take 127 ms. Now the fixated window is handed to a thread
   and the sight population gets the answer when it is ready, about a tenth of a second late, which is what a
   visual cortex's latency is; windows that arrive while it is busy are never looked at. This is the first organ
   that is asynchronous in fact (docs/ASYNC.md, step (c)). With it a step takes 3–6 ms. Off by default: every
   probe's path is as before (events, link, sight and habits compared on a small run: the same).
3. **The camera frame is 128 pixels and the eye's window is its own 64**: the fovea gets the picture's real pixels
   instead of 32 enlarged (`view`). Motion is found at the view's scale.
4. **The sight–sound link is kept as a sum and a count** (one pass over 4 million synapses instead of three);
   the same numbers.
5. **A microphone is never silent**, and the stream brain called "sound" anything above digital zero. `room`: the
   ear keeps the quietest level of the last while (rises over 10 s) and the loudest (fades over 10 minutes) and a
   sound is what stands more than a tenth of the way from one to the other: the text-free ear's rule for quiet
   (a tenth of the loudest moment) measured above the background. **Provisional and set by hand** (three numbers);
   the right mechanism is the ear's own adaptation to the sound so far, measured tonight (`LIVE=2`, VISION.md
   19:52). Live page only.
6. **It sleeps when nothing comes in for 3 s**: its age is time lived with a world, and an idle page costs nothing.
7. **Streams are event tables** (broadcast, not kept) and **the database runs in memory**: SpacetimeDB's log is
   never compacted, and frames and sound would write about 9 GB a day. Nothing of the camera or the microphone is
   stored anywhere; the brain keeps only itself.
8. **The bridge is Node with the official client**, not Python: there is no maintained Python client, and the old
   JSON protocol cannot subscribe to event tables. Python and Node talk over a local socket.
9. **Private first**: tailnet only. The input tables are public inside the database (any connected page could read
   another's frames), which is acceptable for one viewer on a private network and not for anything public.
10. **Echo**: the browser's echo cancellation is asked for, so the brain's own babble from the loudspeaker should
    not come back through the microphone. Untested on real hardware; if it does come back, the brain hears itself
    twice (it already hears its own voice inside, as before).
11. **Root was used once**, for the Tailscale serve port (the same way port 9443 exists). No system package was
    installed; SpacetimeDB is in `~/.local`.

## Measured

- A 10 ms step: 3–6.6 ms beside three probes and a life (the cortex's look: 50–105 ms, 5–10 views a second);
  no sound lost; the brain's clock level with the wall clock.
- Reducer round trip: median 3–4 ms, worst 15–25 ms (local and through the tailnet address).
- About three eye jumps and two babbles a second, as on recorded video.
- Memory: database 260 MB, brain 140 MB asleep, bridge 30 MB.

## The word-learning ear on the page (2026-11-28 00:50)

The live brain now has the text-free ear and its link to sight (`give_ear` in `organic/stream.py`; the organ is
`organic/hear_stream.py`, checked to give the very same sound kinds as the offline ear). Its hearing cortex and
relay were at first developed on one SpokenCOCO reader before the life (`out/live/ear_born.pkl`); since
2026-11-28 both are born with the brain (decisions 17 and 18) and that file is no longer read. Its 2,048 sound kinds
start empty and are founded by what the microphone brings; every kind heard leaves a trace of about a second,
tied by Hebb's rule to what the eye holds. The page has a new panel, **what a sound reminds it of**: when a kind
is heard, the past view (of the last 300 fixations, kept in memory only, never on disk) most like what the eye
held with the kinds now sounding, and how far it stands out among them. In the first minutes that is chance.

More decisions:

12. **The kinds' ear hears the world without the brain's own babble** (its own voice is taken out, not mixed in):
    otherwise the babble, two a second, would found the kinds and deafen it to the speaker.
13. **The room rule for this ear, changed after a test with recorded speech as the microphone:** the first rule
    (a tenth of the way from the quietest to the loudest level, row by row) let through a fifth of the kinds in
    clean speech, because a row's level dips between syllables and the loudest moment is one voice's peak. Now a
    sound is what stands a quarter above the background on the ear's own smoothed loudness (`room_clear` 1.25, by
    hand): a room's hum alone founds nothing, clean speech keeps 78% of its kinds, quiet speech over a hum 2.5
    kinds a second. Still provisional.
14. **The relay is the reader's, not the speaker's.** A voice through another voice's relay is coded half as
    evenly (VISION.md 2026-11-27 18:34). The relay as a circuit that learns from the microphone would fit itself
    to the speaker (it gives 0.082 against 0.090 on the benchmark) but needs hours of sound to settle; not on the
    page yet. **Corrected 2026-11-28 03:45:** "hours" was a guess and is wrong. Measured: born random, the circuit
    is at rest after three minutes of sound, and on a new voice it is level with that voice's own circuit within
    a minute (VISION.md 03:19). It also forgets the voice it left as fast. What is not known yet is whether the
    sound kinds, founded on the relay's code, follow a relay that moves; two runs are measuring that, and the
    circuit goes on the page when they are read (`relay_learns`, `relay_later` in `organic/hear_stream.py` are
    built for it).
17. **The relay is a circuit born with the brain** (2026-11-28 04:34; replaces 14). The two runs: inside the
    stream brain a circuit born random with the first caption ends at 0.055 against 0.061 for a kept one and
    0.061 for the batch relay, not told apart with 1,000 test pairs (VISION.md 04:30): the kinds follow a relay
    born with them. So the page's ear now has nothing of any speaker in it but the hearing cortex under the
    relay (still developed on a SpokenCOCO reader). The circuit learns only from frames the ear holds to be
    sound, so that a room's hum does not become its world; a change every 3.3 s of sound, worked out beside the
    clock (about 0.1 s). The page shows how much sound it has learned from; it is at rest after about three
    minutes of speech, and follows a new speaker within one. **A second speaker, measured (VISION.md 05:27,
    06:30, 07:37; three pairs of readers, one seed each):** after 2,500 captions of one reader and 2,500 of
    another, the ear with the circuit has learned the second about as well as if born to it (0.95, 0.73 and
    1.02 of what that voice reaches alone; level by median rank in all three) and mostly still finds the
    first (1.00, 0.74, 0.94 of what it had at the change). With the relay it had before (fitted on one voice,
    fixed) the second voice ends at 0.41, 0.66 and 1.04 of alone: shut out when the voices are unlike, no
    harm when they are alike. What I wrote at 05:27 ("the first kept whole; the fixed relay shuts a second
    speaker out") was the first pair alone and too strong.

18. **The hearing cortex is born with the brain too** (2026-11-28 08:58; VISION.md 06:39, 07:51, 08:58). The last
    piece of the ear that was a SpokenCOCO reader's. `HearingLayer` in `organic/hear_stream.py`: the same 128
    kinds of 8 × 8 windows on the cochlea, with the correlations of its windows removed by a circuit of
    interneurons (the relay's rule, at the published rate for tens of cells) and its kinds learning by their
    own rule, each kind's rate falling with its own wins; one window a frame, from the frames the ear holds to
    be sound, learned from every 3.3 s of sound. Measured before it went on the page: in one pass with
    everything born, reader 2 ends at 0.086 against 0.079 with the cortex developed first (no cost; the
    cortex's kinds come to rest by themselves), and inside the stream brain 0.033 / 0.060 at 2,500 / 5,000
    captions against 0.039 / 0.061 for the ear kept from a finished life. Page test with recorded speech
    passes (594 kinds in 112 s; no sound lost). A row through the ear costs the same as before. So whoever
    speaks to the page first is the voice its hearing forms on. Not yet known: a real microphone and room;
    whether the cortex, slowed by then, serves a second speaker as well (runs started 08:59).

15. **Typed letters are a third stream** (2026-11-28 01:32; `give_letters`, `type` in `organic/stream.py`): the
    page sends every keystroke as it is typed; each letter excites the unit of the run of 3 and of 4 letters that
    ends with it (a fixed hash into 2,048 units, as the lives' byte ear codes runs; no word is cut); each unit
    leaves a trace of two seconds tied by Hebb's rule to what the eye holds; Enter or a two-second pause begins a
    new run. On the captions as written this code finds a caption's photograph as well as whole words do
    (0.093 against 0.088, VISION.md 01:29). The recall panel answers letters as it answers sounds. The two-second
    trace is by hand, inside the range measured for sound kinds with pauses.
16. **The recall panel compares against the views it keeps, less their own average** (not the life's average
    view), so that a view stands out for what is particular to it.

Tested again 04:31 with the circuit relay: 593 kinds founded in 112 s, the relay learned from 96 s of sound, a step
4.0 ms on a quiet machine, no sound lost, no errors.

Tested: the page in headless Chromium with 100 s of recorded speech as the microphone: 534 kinds founded, recall
pictures arriving, no errors; a step takes 8.5 ms with the ear (the margin to 10 ms is small on the loaded
server). What the link is worth is measured on the benchmark, not on the page: VISION.md 2026-11-28 00:36, 00:38.

## Limits, said plainly

- **It will not name or answer.** It ties sounds and typed letters to what it sees and shows what they call up;
  it does not say or write anything back but babble.
- What can form in a session: the map from gesture to sound, the babble's habits drifting toward vowels it hears
  (measured on synthetic adults over 600 s, VISION.md 2026-11-26), the sight–sound link (learned, never read out).
- The link's running mean weighs every pairing equally: after an hour a new pairing changes almost nothing.
- One brain for all pages; two pages at once would mix their cameras.
- The page's speed depends on what else the server runs. The probes are at Nice 15 and the brain is not.

## Next (in this order)

1. A real session (Kris): does the camera start on his device, is the gaze sensible, does the babble play, does
   the room rule hold in his room, does echo come back.
2. The word-learning ear inside the stream brain (docs/ASYNC.md, "The ear's way onto the clock"): live bands and
   the relay circuit are running tonight; then the kinds and their link to what the eye holds, and on the page:
   a sound kind heard calls up what was seen with it.
3. (Done 01:32: typed letters as a third stream.) Sounds and letters meeting: a word typed while it is said.
4. Private inputs and one stream a page before anything public.

## Operating it

    systemctl --user status kid-a-live-db kid-a-live-brain kid-a-live-bridge
    journalctl --user -u kid-a-live-brain -f
    cd ~/kid-a/live && npm run build && systemctl --user restart kid-a-live-bridge       # after changing page or bridge
    systemctl --user restart kid-a-live-db                                               # after changing the module
    systemctl --user stop kid-a-live-brain && rm ~/organic-learning/out/live/brain_s0.pkl && systemctl --user start kid-a-live-brain   # a newborn
    sudo tailscale serve --https=9444 off                                                # take the page down

## Kris's first session (2026-11-28, about 10:40 to 10:52) and what was changed after it

**What he found** (his words in the loop's memory; shortened here): it babbles vowels all the time and never
waits for him; he could not tell whether it heard him; typed words ("dog", "banana") seemed to call up only
what it was looking at; the page was too long, too wordy, not on one screen; he had hoped for Svelte 5.

**What the brain's own record of the session says** (its kept state, read at 10:54): it lived 630 s, founded
1,950 of its 2,048 sound units, and its ear held **485 of those 630 s to be sound**. Nobody talks for three
quarters of ten minutes: most of that was very likely its own babble coming back from the loudspeaker into the
microphone (two babbles a second, the browser's echo cancellation notwithstanding), or the room. So the ear
"born with the brain" (decision 18) formed on a mixture in which the brain's own voice may be the largest
part. **Not verified**: there is no recording (nothing is stored); the new page shows it directly (below).

19. **The page is Svelte 5 and one screen** (2026-11-28 11:00; `~/kid-a/live/web/src/App.svelte`; kid-a commit
    8211254, local). The camera with the eye's window on it is the whole stage. Along its lower edge two lines:
    the microphone's wave as the browser gets it (blue), and the brain's own voice (yellow), drawn even when
    its loudspeaker is switched off. The blue line is bright while the brain's ear holds what comes in to be
    sound and dim when it holds it to be quiet, and an ear mark lights with it: that is the answer to "is it
    hearing me", and it also shows the echo (the blue line moving with the yellow one while nobody speaks:
    headphones, or the voice switch, end it). A glass dock at the bottom: three icons (microphone, camera, its
    voice), the field, send. What was typed stays as short lines beside the stage, each with the past view it
    called up if one stood out. What a sound or letters call up, and the mouth's map, are two tiles; the numbers
    are behind an icon. Tested headless at 1440 × 900 and 390 × 844: no scrolling, no console errors.
20. **A recall shows the past, not the present** (`organic/live.py`): views kept since the letters began (for a
    sound: in the last two and a half seconds) are left out of the search. Before, a unit met for the first
    time was tied only to what the eye held at that moment, so the tile showed the present view: what Kris saw.
    Views are kept for ten minutes (1,200, one each half second) in place of two and a half, and the search runs
    beside the clock. A word still means nothing to this brain until its letters have been typed several times
    over the same thing; the tile is faint when the best past view is no more than chance.
21. **The brain says whether it hears** (the state event's `hearing`: the share of the last second its ear held
    to be sound; the state goes out four times a second).

**Not changed yet, on purpose: the babble that never stops.** The mouth is a spontaneous source at a fixed two
gestures a second (`babble_rate`), with nothing that listens. Kris: "we are missing mechanisms to make it
'chill' like wait and respond ... we need to research how human brains grasp this communication dynamic". A
survey is running (how infants and other vocal learners come to stop, wait and answer: docs/RESEARCH_TURNS.md
when it is in); the mechanism goes in after its organic check, not as a rule "be silent while there is sound".
Until then the voice switch on the dock silences the loudspeaker (the brain goes on babbling; its wave shows).

22. **The page hosts a raised brain, not a newborn** (Kris, 2026-11-28 about 11:07: "i want the trained model even if
    its bad"; decision of that hour, VISION.md 11:13 and 11:45). The page's own brain lives a childhood offline
    (`experiments/live_childhood.py`: one reader's captions on the clock, the photograph in view, the letters as
    it is spoken) and is kept at 1,000 / 2,500 / 5,000 / 7,500 captions and the end: levels of one brain, in
    order, in `out/live_raised/`. `~/kid-a/live/host_level.sh <level>` puts one on the page (the brain that was
    there is kept beside it). With it comes `childhood.npz`, the photographs it saw: a recall is searched among
    them and the session's views together, so a typed word shows the photograph of its childhood that those
    letters call up. **Level 1 (1,000 captions) hosted 11:42.** What a visitor should know: it remembers its
    childhood by letters far better than by sound; it was raised on one reader's voice and will find little in
    another's; it still babbles without waiting (decision pending the drive, VISION.md 11:19). A newer level
    replaces the hosted brain and does not contain what a visitor taught the older one (Kris, 13:17: only the
    latest best model is kept; older levels and visitors' session brains are deleted). The childhood
    photographs are COCO's (various Creative Commons licences): fine on a private page, to be checked before
    anything public.
23. **Letters and sound have a tile each** (a sound no longer wipes what a word called up), a typed line keeps
    the picture its own letters called up, and the last letters or sound are always answered (a recall asked for
    within half a second of the last was dropped before).

24. **The hosted brain has a drive to vocalise in place of the endless babble** (2026-11-28 12:53; `VOICE_DRIVE=choi`,
    the default in `~/kid-a/live/brain_service.py`; `voice_drive` in `organic/stream.py`; VISION.md 12:40, 12:54).
    Choi, Takahashi & Ghazanfar 2015, equations and constants unchanged (a marmoset model; my readings of its
    units are in VISION.md 12:40): the urge builds, the mouth opens for 1.5 s when it reaches its threshold
    (about three sounds), the urge is spent, and a heard voice holds it down. Measured on the level-2 brain:
    alone 2.6 openings a minute, 7.9 sounds, 3% of the time (the old mouth: 124.5 sounds a minute, 42%); spoken
    to without pause, silent; spoken to with long gaps, it calls about as often as alone and, against what I
    said, often *on* the voice. On the page the voice icon carries a ring that fills as the urge builds. What a
    visitor should expect: long quiet, a short babble every twenty seconds or so when nothing is heard, nothing
    while they talk without pause, and no answer that comes quickly after they stop. With the loudspeaker on and
    no headphones its own voice comes back through the microphone and holds its urge down like anyone's.
    `VOICE_DRIVE=off` gives the old mouth back.
25. **The eye is drawn as a soft blob** over what it sees sharply, with a trail of at most four lines that fade
    within a second (Kris, 12:46).

26. **The hosted brain's mouth can close** (2026-11-28 15:34; `MOUTH=tube`, the default in `brain_service.py`;
    `organic/vocal_tube.py`, `give_tube` in `organic/stream.py`; VISION.md 14:18, 14:50, 15:34). A tube of an
    infant's length with lips, a tongue and a soft palate in place of two fixed formants. A brain that had the old
    mouth is given the new one when the service starts; its mouth's habits and gesture-to-sound map begin again.
    Step 1 of the path only: it babbles with the new body, hears itself only through the old self-hearing path of
    the mouth, and is taught nothing about closing. What it says is shown as letters for the eye only: a closure
    as "b" (or "m" with the nose open), a vowel by where the tongue is. `MOUTH=formants` gives the old mouth back.

27. **What a word or a sound brings up is shown as a blend, and blank when nothing stands out** (2026-11-28
    16:24; `organic/live.py`; docs/RESEARCH_RECALL.md; VISION.md 16:24). The page's reading of a code, not a
    picture the brain keeps: the six kept views nearest to the code, each weighed by how far it stands above the
    rest, laid over one another. Kris doubted "the pictures type of saving memories" and was right: the brain
    holds a kind per word (an average), no moment, and no picture.
28. **The tube's hiss no longer feeds on itself** (16:19; VISION.md 16:19): the hosted brain ran a tube that could
    blow up to not-a-number from 15:34 to 16:19 and was restarted clean.

29. **The hosted brain speaks on one breath** (2026-11-28 16:38; `BREATH=1`, the default in `brain_service.py`;
    `breath_voice` in `organic/stream.py`; VISION.md 16:19, 16:39). While the mouth is open for a call the voice
    goes on, made 50 ms at a time; gestures move the muscles; pitch and loudness follow the breath, which runs
    down along the call. The page plays the pieces joined (a tenth of a second held back at the start of a call).
    `BREATH=0`: a sound a gesture, as before.
30. **The eye jumps at an infant's rate, 1.6 a second** (`EYE_RATE`; Gharib & Thompson 2022 by way of
    docs/RESEARCH_VISION_VIDEO.md). The rate only.
31. **A map of the brain on the page**, under the two tiles: ten parts and what leads to what, each lit when it
    is used (Kris, 16:27). On a narrow screen it is hidden.
32. **The place the eye is on holds it** (2026-11-29 02:36; `HOLD=1`, the default in `brain_service.py`; organic/
    stream.py `hold`; VISION.md 2026-11-29 00:33 to 02:36). Kris, 22:40: "the fixations are not following my face
    as humans would". The eye's exam (`experiments/gaze_exam.py`: thirty filmed speakers as the page sends them, a
    face detector to measure only) showed an eye that finds the speaker and leaves at its rate whatever it is on: a
    clock. Now another place gathers towards a jump only by what it draws above the place the eye is on. At the
    page's rate: 0.84 jumps a second from 1.74; the face in the eye's window 0.81 of the time from 0.79, and 0.92 in
    the typical clip from 0.84; a stay with the face 0.96 s from 0.71. **Mixed, and said so:** in two clips of
    thirty (one before) the eye is held by something that is not the face. The exam is filmed speakers, not Kris's
    camera; `HOLD=0` puts it back. Two earlier forms failed on the exam and were taken out.
    **Corrected 2026-11-29 08:20:** those numbers were read on a loaded machine that dropped some clips; on the same
    thirty clips, idle: the face in the window 0.89 from 0.86, 0.80 jumps a second from 1.78, a stay 1.24 s from
    0.85 s, and no clip lost to something else (30 of 30 above chance both ways). The hold is a plain gain on this
    exam, not a mixed one. (Habituation to what does not change was tried on top, 08:03 to 08:20: nothing; off.)
    **Corrected again 09:08:** the 08:20 reading was not on the same clips either (the video collection grows, so the
    exam's thirty changed between runs; VISION.md 08:46). On the written list of thirty: the face in the window 0.82
    from 0.78, the typical clip 0.92 from 0.87, 0.84 jumps a second from 1.75, a stay 1.15 s from 0.70 s, and 28
    clips of 30 above chance from 29. A modest gain, mostly in how long it looks.
33. **A thing can be named to it** (2026-11-29 03:12; `SINGLES=1`, `EACH=1`, the defaults in `brain_service.py`;
    organic/hear_stream.py `add_singles`, organic/stream.py `grow_kinds` and `recall_each`; VISION.md 2026-11-29
    00:38 to 03:13). Kris, 22:40: his spoken word is not recognised; "how can we make it so training and then
    experience on kid a app is more aligned". The living hosted brain's ear was given, once, a layer for single
    stretches of sound (shaped by 1,500 of its childhood's captions heard again; its links to sight begin empty and
    are made on the page), and its recall now reads each sounding unit's own link over its own time. Examined first:
    through the brain's own code one person naming a thing three times is found again in their own voice 64 times
    of 64 (as hosted before: 0.15, chance 0.17), and the page exam without any naming reads as before (typed 0.90,
    its own reader's captions 0.56 from 0.52, strangers still at chance). The brain as it was is kept beside it
    (out/live/brain_s0.before-singles.pkl) until Kris has tried it. **To try:** hold a thing to the camera, say its
    name alone, three times a second or two apart; later say the name again with the thing out of view and watch
    what the sound brings up. **Not known:** whether his microphone, room and voice behave as the filmed and
    recorded ones did; that is the test.
34. **A fast link, ready and off** (2026-11-29 07:42; `FAST=1` in `brain_service.py`, default 0; organic/stream.py
    `fast_link`; VISION.md 2026-11-29 07:15 to 07:42). Naming as hosted (decision 33) works while the grafted
    layer's links are empty and fades as the brain lives (1.00 → 0.69 after half an hour of speech heard; 0.34 in
    a brain ten hours old), because each unit's slow link is an average over its whole life. Beside it, a fast link
    that takes in what the eye holds at once and is written over later: 0.92–0.97 after three namings in brains
    that have lived, holding for minutes and fading to the slow link's level in about twenty. Left off so that
    Kris's first try changes one thing; it also changes what a sound brings up on the page. To turn on: the
    service's environment `FAST=1`, restart the brain then the bridge, run the page test.


### Decision 35 (Kris, 2026-11-29 about 22:00): the brain's voice is typed text for now; raise the most trained brain possible

Kris, after the page still babbled ("eeee eeie euee") and did not hear him: *"quiero un cerebro lo más entrenado
posible si me dices que me lo entregas con dataset de 10k muy poco pues dame algo bien entrenado y quizás dejemos el
balbuceo de la voz de lado y su voz es typear texto en la pantalla por ahora ya que se puso muy complex imitar voz
pero a futuro lo retomaremos"*. And on data, every source offered: Speech Commands, single words cut from SpokenCOCO
(aligned by a recogniser outside the brain, for data preparation only), Localized Narratives (its audio included),
and *"youtube videos with captions too i want a lot of diversity we need to be structured in the complexity we expect
from the network so we start with single words but keep in mind the curriculum we are also building"*.
- **The mouth's babble is set aside**; the brain answers by typing text on the page. Imitation of speech is kept for
  later.
- **A new brain raised on far more**: many voices, single words first, then the curriculum's steps (phrases,
  sentences, narratives with pointing, captioned video). Data stays on this machine; no voice of anyone is published.
- His question on the fast link and the rests was not clear to him: to be explained plainly and asked again.
- **(2026-11-30 03:19) The typed voice, built, not hosted.** The turn is the call it had (the drive to vocalise of
  decision 24, held down while someone speaks); in it the mouth stays shut and it types, a key every 0.15 s, the word
  form (organic/word_forms.py) most excited by what it heard in the last seconds (`mind_trace`: the sound units' firings
  fading over 8 s, verbal short-term memory after Peterson and Peterson 1959) and what its eye holds. Its own keys are
  not read back. organic/stream.py `type_voice`, `_begin_typing`, `_type_keys`; on the page's service `TYPE=1` (only a
  brain with word forms types: the hosted one has none and babbles as before); the page shows the last words typed in
  place of the vowels it says, the last with a caret, and "words it knows" in the numbers (committed in kid-a, not
  built). Exam: experiments/typing_exam.py (a stranger's cut word, the room's quiet, the turn, the word typed). On the
  childhood's brain at 3,250 captions (325 forms): 0 of 10, the turn 17 s after the word (median), none within 30 s in
  four. **The wait is the drive's** (constants from marmosets): to be read against infants' answering gaps before the
  page has it.

### Decision 36 (Kris, 2026-11-30 about 08:00): raise it in conversation, with dialogue at scale and live partners

Kris, after the level-20,000 report (a word alone typed back 0.39, inside a sentence 0.09): *"yo creo que hay que darle
dataset de dialogos si queremos que dialogue la cantidad de dialogo tiene que ser grande igual que single words e
imagenes deberíamos buscar dialogos en youtube entrenarlo, si lo entrenamos palabra sueltas solamente se pierde la
capacidad de entender cuando parar de hablar por ejemplo entonces no pueden ser solo frases, y aaprte de eso
necesitamos un modelo que hable con nuestro modelo iterativamentey lo "crie" quizás más de uno hacer de todo un poco y
medirlos modelos llm liteweight openweight ya son super buenos para ahablar deber´pimamos aprovechar feedear como
stream las palabras del modelo y ver cuándo nuestro modelo espera a terminar y cuando no etc y que vaya aprendiendo
como conversar que el entrenamiento se parezca como lo usamos en la vida real porque en los humanos es así itera y
desarrolla research estos ramblings los estructuras según lo que diga el research y si hay modelos que aprovechan
estos mechanisms"*. As I read it:
- **Dialogue at scale**, as much as the single words and the pictures: conversations from YouTube and corpora, so it
  hears turns, their ends, overlaps, answers. Not single words only, not sentences only.
- **Live partners that raise it**: one or more lightweight open-weight LLMs talking to it as a stream (their words as
  speech, on the world's side, like a parent), reading what it types and answering, so that it learns when to wait for
  the end of a turn and when to speak; several partners, a bit of everything, all measured.
- **Training like use**: on the clock, as on the page, where a person talks to it live.
- **Research first**, then structure: three surveys started 08:05 by agents (docs/RESEARCH_DIALOGUE_DATA.md,
  docs/RESEARCH_DIALOGUE_LEARNING.md, docs/RESEARCH_LLM_CAREGIVER.md), building on docs/RESEARCH_TURNS.md. What is
  already here: a local chat model as a parent (`organic-parent`, a 3B model on the GPU, :8791, local only), the drive
  to call with arousal (decision 24; VISION.md 03:22), the typed voice (decision 35).
- To be said to Kris before it is built: a partner's voice from text-to-speech is a synthetic voice on the world's side
  (not the brain's mouth); real conversations from video must stay in the mix so that it understands real people.

### Decision 37 (Kris, 2026-11-30 about 08:50): his four answers, and the childhood's data shaped as a child is raised

Kris, on the four questions of docs/DIALOGUE_PLAN.md: *"1 no quiero inscribirme en datasets que piden inscripción,
2 da igual es mi passion project esto, 3 está bien usar la youtube api con subtitles y todo para tener buenos datasets
sacar quizás podcasts y cosas así, 4 si está bien te doy libertad para decidir, da igual lo del nombre de mi empresa
etc o te preocupes solo yo veo este repo quiero que estructures qué será el dataset de entrenamiento según cómo se cria
un niño más que el target de lo que queremos que kid a live haga, the latter tiene que ser una consecuencia de lo
primero dado que estamos entrenando organicamente también puedo prguntar si tenemos guardado toda la bibliografía que
estamos ocupando para esto? todo incluso lo que falla es importante puede que esto tenga que ser más de un paper al
final si es gigante pero está bien mantener un paper por ahora de ahí vemos si lo modularizamos más adelante"*.
- **No dataset that needs a sign-up** (no TalkBank, Open Yap, CANDOR; nothing gated).
- **Non-commercial licences are fine**: a passion project.
- **YouTube is fine** (videos with their subtitles, podcasts and the like), to build good datasets; he has read that
  its Terms forbid downloading without permission. Kept on this machine, nothing published.
- **Synthetic voices for the partners: yes**, and the choices are mine.
- His company's name in this repository does not matter (he says only he reads it).
- **The training data is to be structured by how a child is raised, not by what the page should do**: what the brain
  does on the page must follow from a childhood, since the training is organic. So the curriculum of decisions 35 and 36
  (single words, then captions, then dialogue) is to be redone from the ecology of a child's input, month by month.
- **The bibliography, all of it, and every failure, are to be kept**: one paper for now, perhaps several later.

### Decision 38 (Kris, 2026-11-30 about 11:05): keep what is organic even when it does not help yet; think at the brain's scale

Kris, after the partner session and the timing bench: *"aunque no ayude a primeras hay que seguir en caso de que a gran
escala sirva ese es el punto si se siente orgánico se hace aunque no suba el performance, es bueno ver las implicancias
en la estructura de este proceso se parece al cerebro humano? qué tal si solo la masividad del cerebro humano
simplemente no es replicado con este modelo scope, en el sentido de que cuántas conexiones tiene el cerebro y neuraronas
cuando empieza este baby stage quizás tenemos que encontrar una manera de llegar a una escala masiva de entrenamiento de
neuronas y hacer que conecten y emergan lentamente analiza bien nuestra dinámica y filosofía de entrenamiento y
arquitectura please suena que a veces perdemos el bigger picture"*.
- **An organic mechanism stays in when it moves no number yet**, because it may serve at scale (rule 8, strengthened):
  the biological switches of the typed voice (form_adapt, recog_tau, form_mind) go on by default in the new childhood;
  the null but biological entries of LEDGER.md are to be measured again at scale.
- **Scale is now an open question, asked by Kris** (rule 7 had put size last): how big the brain is when the baby
  stage starts, and how a learner could be massive and let its connections form and emerge slowly.
- The analysis, with our brain counted and the plan: docs/SCALE.md; the brain's numbers: docs/RESEARCH_SCALE.md.
- **Kris's answer (11:25): go, on every point of docs/SCALE.md.** *"me parece bien, estruja lo que puedas este hardware
  por ahora y buscaré opciones para armar una máquina con capacidad de tener a escala nuestro modelo incluso si el 1 10
  100 1000 veces no ve cambios podría ser que a escala masiva si ocurre algo entonces aunque no se vea algo no
  descartemos la masividad right away estoy de acuerdo con todos tus puntos demosle"*. So: squeeze this machine now
  (my reading: the GPU too, freed of the judge when the brain needs it, since he agreed with every point including
  that one); he is looking into a machine that can hold the model at scale; and **a flat ladder (1, 10, 100, 1,000
  times) does not rule out massiveness**: if nothing changes up to what fits, the question stays open for the bigger
  machine, written as such.

### Decision 39 (Kris, 2026-11-30 about 23:05): the typed-voice brain on the page by tomorrow

Kris, after hearing that the page has not changed since 2026-11-29 and that today's developing brain is not ready for it:
*"puedo esperar a que subas el nuevo modelo hasta mañana voy a dormir ahora"*. My reading: a go to host the offered
brain, the most trained one of the many-voice childhood with the typed voice (TYPE=1 in ~/kid-a/live/brain_service.py,
built but never hosted), by the morning. Plan: when `organic-childhood-many` ends (about 02:30), the typing exam (single
words and words in sentences, strangers' voices) on its last brain and on level 40,000; the better one hosted with the
typed voice through ~/kid-a/live/host_level.sh; the page built and checked as Kris would use it; a note to him with what
to try and what to expect.
- **Hosted (2026-12-01 05:49): the many-voice childhood's brain at level 40,000, with the typed voice.** Chosen by the
  night's typing exams (strangers' single words, arousal on, nothing in view, n=100): level 20,000 0.39 (earlier), level
  40,000 **0.37**, level 60,000 0.19, the last brain (66,628 captions) 0.13; inside the stranger's sentence 0.02-0.06
  (the last brains type "on", "sitting", "of"; level 40,000 types nouns, "bicycle", "motorcycle"): the captions of the
  childhood's later part drowned its single words, as in the developing brain (SCALE.md 04:27). The page rebuilt
  (`npm run build` in ~/kid-a/live: the typed words in place of the vowels); `host_level.sh` with KEEP=1 (the brain of
  2026-11-29 kept as out/live/brain_s0.before-1201-054800.pkl). The brain service's memory cap raised from 2 to 4 GB
  (`systemctl --user set-property kid-a-live-brain MemoryMax=4G`): the childhood's photographs (childhood.npz, 667 MB,
  for showing recalls) did not fit in 2 GB.
- **QA on the page (06:05; ~/kid-a/live/test/words_client.ts: real strangers' words sent through the database as the
  page sends a microphone, each alone, then quiet; what it types read from the page's state)**: with 20 s of quiet after
  each word, the word typed back **8 of 19** (bear, airplane, dog, tennis, frisbee, clock, elephant, laptop); wrong 5 (apple
  → "in", cup → "apple", car → "toy", elephant → "frisbee", man → "banana"); no turn within 20 s 6. With 10 s of quiet only
  2 of 19 (its turn comes about 7 s after a word). As expected from the exams.

### Kris's first try of the typed voice (2026-12-01 about 09:30)

*"why is it taking 7s so long thats weird, ok probando kid a live, se siente que a veces no entiende que un solo canal
de stimuli realmente trae la información para actuar, si escribo y la pantalla no cambia debería ser capaz de dirigir su
atencion plena a lo escrito y viceversa lo mismo con sonido, investigar deep sobre mecanismos biilogicos sobre stimuli
channel, la vista se ve mejor fixation hace mejor su trabajo, todavía escuchar no lo hace muy bien también el hearing
cuando es solo noise hace bailar sus fotos que muestra el ruido no debería hacer eso no? investigar mecanismos igual
sobre estabilidad de sonido ruido atencion etc sigue con lo tuyo igual"*.
- **The wait**: the turn comes from the drive to call (organic/stream.py `voice_drive`), which builds while no one speaks
  and is held down by a voice; it is hand-timed, not learned. On the page arousal (the "R" that a heard voice raises and
  that feeds the drive, VISION.md 2026-11-30 03:22) is **off** (brain_service.py sets the drive without it); the
  exams ran with it on (7 s median). The organic answer is the learned turn-taking of DIALOGUE_PLAN.md (mechanisms 1-3).
- **One channel carries the information**: the brain takes every channel the same way; nothing turns it towards the one
  that is changing (typed letters while the view is still, or the reverse).
- **Noise makes the shown recalls dance**: its competitive code always picks winners, so noise brings up pictures.
- Vision: the fixation does its job better.
- Survey started (an agent): docs/RESEARCH_ATTENTION_CHANNELS.md (selecting a channel; noise invariance and recall gated
  by evidence; fast turns).
- **Survey in (2026-12-01 09:56; docs/RESEARCH_ATTENTION_CHANNELS.md, 70 references)**, read against the code: every
  channel feeds the association equally; the ear normalises each band by its running mean and spread, so steady noise
  looks as active as a word; any stretch above 1.25 times the room's floor gets winners, which learn and drive the
  recall; the recall's display threshold comes after the code has fired; the 7-20 s wait is the drive's marmoset
  constants. Biology: the unused modality is turned down ahead (thalamic reticular nucleus, alpha); without a cue,
  change and surprise take attention; cortex adapts to background noise in 0.1-0.4 s, and what keeps noise from
  becoming a percept is a second, ignition-like threshold; infants call on their own about every 15 s but answer about
  1 s after the adult stops, a separate fast response to the offset. **Plan, each a switch, tested through the page's
  entry points before it goes on the page:** (2) an evidence floor on the code (a unit keeps winning only if its drive
  stands out from its own usual level: noise gives no winner, no learning, no recall) and (5) a shown recall that must
  hold before it appears and changes only when another clearly wins: the dancing; (4) urgency from the partner's offset
  for the turn (rising over about 1 s, multiplying the best word's evidence): the wait; (1) a gain per channel set by its
  own surprise, shared across channels: the still view and the typed letters. Asked Kris whether to turn arousal on now.
- **The noise bench (10:24; experiments/page_noise_bench.py; the hosted level-40,000 brain, not learning; 60 s of each
  background made here, then 30 strangers' words)**: the ear's "kind" events a minute (each asks the page for a recall):

  | evidence floor (organic/grown.py `floor_k`) | room | fan | keys | babble (speech) | strangers' words that bring a kind |
  |---|---|---|---|---|---|
  | none (as hosted) | 1,136 | 2,288 | 812 | 1,904 | 1.00 |
  | 1.5 spreads | 118 | 518 | 240 | 1,853 | 1.00 |
  | **2.5 spreads** | **5** | **31** | **82** | 1,642 | **1.00** |

  As hosted, the faint room alone brings a kind every 50 ms: the dancing. With a winner kept only when its drive stands
  2.5 spreads above its own usual level, steady noise brings almost none, speech still does, and every word still
  brings a kind. Running: the typing exam with the floor (it must not lose the 0.37).
- **Typing with the floor (10:27; level 40,000, n=100, arousal on)**: floor 2.5 **0.35**, floor 1.5 0.38 (none: 0.37):
  the floor does not cost the words. Ready on the page behind two switches of ~/kid-a/live/brain_service.py, off until
  Kris says: `FLOOR_K=2.5` (the evidence floor) and `AROUSAL=1` (the turn sooner). To turn them on:
  `systemctl --user set-property kid-a-live-brain Environment="FLOOR_K=2.5 AROUSAL=1 ..."` (or a drop-in) and a restart.
- **Kris (2026-12-01 about 11:05): "hmm ok pero no quiero hacky fixes recuerda, cómo emerge el control de ruido en el
  ser humano está bien agregarlo a la arquitectura pero no quick fixes recuerda te dejo el OK para que decidas tú"**.
  Taken as: the page's noise problem is answered by the auditory pathway's own mechanisms, added to the architecture and
  measured, not by a switch that patches a symptom. Human noise control has three parts: fast adaptation to the
  background in brainstem, midbrain and cortex (each band less and divided by its recent level, about 0.1 s; there at
  birth); each neuron's firing threshold over its own adapted baseline (stimulus-specific adaptation: the evidence floor
  built at 10:23 is this); and, with experience, representations that become noise-invariant (infants are worse in noise
  and improve with age). So the floor is **not** hosted alone: the front's adaptation (candidate 3) is built and the two
  are tested together (the noise bench, the typing exam with babble) before they go on the page. Arousal, an existing
  mechanism the exams already ran with, is turned on (about 11:04; drop-in arousal.conf): the page now behaves as examined
  (the turn about 7 s after a word, not 10-20); it does not fix the wait. The turn's urgency will be learned from the
  partner's replies (DIALOGUE_PLAN.md mechanism 3), not set by hand. The turn-evidence probe of 11:02 measured nothing (the
  forms read `mind_trace`, which is kept only when the voice is the keys; it was off there): discarded.
- **The ear adapted to its background, at two stages (11:06-11:21)**. The front (organic/stream.py `bg_k`): the log
  level's usual value and spread are kept from the moments that belong to the background (sinking at once when the room
  is quieter), and a sound is what stands 2.5 spreads above them (adaptation to stimulus statistics: Dean, Harper &
  McAlpine 2005; Wen et al. 2009; Rabinowitz et al. 2013), in place of "1.25 times the quietest moment", which every
  fluctuation of a noise passed. The units (organic/grown.py `floor_k`, 10:23): the same rule one stage up. The noise
  bench (out/bench/page_noise_bench3.log; 40 strangers' words; "would type": the word forms on what is in mind half a
  second after the word, nothing in view):

  | stages | room | fan | keys | babble | words bringing a kind | would type the word: clean | over a fan, 10 dB |
  |---|---|---|---|---|---|---|---|
  | neither (as hosted) | 1,136 | 2,288 | 812 | 1,904 | 1.00 | 0.12 | 0.12 |
  | units' floor | 5 | 31 | 82 | 1,642 | 1.00 | 0.17 | 0.15 |
  | front | 0 | 159 | 813 | 1,220 | 0.97 | 0.20 | 0.25 |
  | **both** | **0** | **7** | 61 | 718 | 0.97 | **0.20** | **0.25** |

  Steady noise becomes the background; clicks are heard as brief sounds; speech is still heard; and the words are
  recognised better, most over noise (n=40: indicative, 2 standard errors). The typing exam (clean words, the turn's own
  read-out): 0.35 with both (0.37 without; the exam's silences are digital zeros, so the front does not change it).
  **Hosted 11:14** (drop-in hearing.conf: BG_K=2.5, FLOOR_K=2.5; with arousal). QA through the page (11:21, the same 20
  strangers' words, 20 s of quiet each): 9 of 20 typed back (bear, airplane, dog, tennis, frisbee, clock, elephant,
  bicycle, laptop), every word now brings a turn (before: 8 of 19, 6 with no turn in 20 s). The one shared constant (2.5
  spreads) is provisional: written as such.

### Kris (2026-12-01 about 11:30): "pq no emerge... no está aprendiendo el ritmo de conversación"

*"ok está super que no fixed 7s window y emerga pero pq no emerge no está aprendiendo el ritmo de conversación quizás
7s me parece demasiado algo pasa en el aprendizaje o le falta a la arquitectura biologica para que funcione así"*.
The answer: nothing in the architecture can learn the rhythm. The turn is the marmoset drive with fixed constants (its
own rise, about 14 s from rest; held down by a voice; a word's arousal gives it about 45% of the way; the rest takes 3-7
s), and no learning signal is tied to how a turn went; nor did the childhood hold any contingent conversation to learn
from. What biology has and the brain lacks: (1) a fast response to the partner's stopping, separate from the slow drive
(infants call on their own about every 15 s but answer about 1 s after the adult stops; auditory offset neurons: Scholl
et al. 2010; Kopp-Scheinpflug et al. 2018); (2) learning from the partner's reply, the three-factor rule of
DIALOGUE_PLAN.md mechanism 3 (Goldstein & Schwade 2008; marmoset vocal development shaped by parental feedback,
Takahashi et al. 2015): an eligibility trace of how soon after the offset it answered, a reward when a voice follows its
turn (detected by its own ear: nobody labels anything), and the offset-to-drive synapse strengthened when answering soon
brings an answer; (3) later, predicting the partner's end. Plan: (1) and (2) in the page brain, then many partner sessions
(the local caregiver with its voice), contingent against yoked, three seeds; the gap should fall towards 1 s with the
contingent partner only.

### Kris (2026-12-01 about 11:33): "how is he writing fully words? ... or are we cheating on the kid a live?"

Answered plainly. Not cheating on the exam (no recogniser, no text for the sound, nobody gives the answer; choosing the
word is its own learned association: 0.37 against 0.02). But it never learned to write: in its childhood the talk to it
came with its letters (subtitles: the stand-in of decisions 35 and 37, "letters with the talk to it", the one part of the
day that is not a child's); any run of letters between spaces met twice was kept whole as a form (organic/word_forms.py;
987 of them); at its turn it chooses one whole form and plays its stored letters in order. Like a child pointing at one
of a thousand word cards it has seen while hearing the word, not a child who has learned to spell. Not learned: spelling,
the key sequence, composing a word never seen written. Offered: typing learned as speech is (letters as motor units,
babbled keys shaped by imitation of what is seen typed and by replies), in the developing brain, the whole-form choice
kept meanwhile as the page's read-out; waiting for his word.
Turn learning smoke (11:33, 120 s with the caregiver, partner patience 2-5 s, answering only in the slot): the offset
weight rose 0 → 50; the gap after the partner's end median 1.6 s (0.82 within 2 s), from arousal under frequent talk; the
7 s is what a single word in silence gives.

### Kris (2026-12-01 about 11:34): inner thought

*"we may be missing from the stimuli channels something that generates inner thought for example humans can go deep in
thought and block ear sound vision etc we need to research this architecture we may be missing depth"*. True of the
brain as it is: everything it does is driven by what comes in; nothing it has holds, chains or generates activity of its
own (no recurrence that sustains a thought, no awake replay, no top-down generation, no inner speech), and nothing turns
the senses down while it is busy inside. Survey started (an agent): docs/RESEARCH_INNER_THOUGHT.md (perceptual decoupling
and the default mode network; what generates thought: attractors, sequences and replay, loops gated by the basal
ganglia, imagery and inner speech; its development; local-rule models; what recurrence gives that a stack does not).
Started meanwhile: `organic-turn-learning` (out/tmp/turn_learning.sh), an hour with the contingent caregiver, then the
same hour yoked, the offset weight learning in both.
- **The inner-thought survey (12:08; docs/RESEARCH_INNER_THOUGHT.md, 702 lines).** "Deep in thought" is a measurable
  state in which the senses are turned down (people are off task in 46.9% of random samples; evoked responses shrink
  while the mind wanders; relay regions go quiet during internal replay); but turning the senses down helps only once
  something inside is running, and this learner has nothing inside yet. What generates thought is recurrence: a pattern
  that holds itself after the input stops, switched by ~100 ms inputs, robust only with a slow (~100 ms) loop, settling
  into a few stable states. At the infant stage depth is not the adult default network (primitive at 2 weeks, still loose
  at 7-9 years; inner speech only at 5-7): it is spontaneous activity, long active sleep, and holding a pattern for
  seconds. Recurrence gives depth in time with the same synapses (hard images are solved ~30 ms later in cortex; very
  deep or recurrent networks fit that late response); a loop alone will not make the missing word units: it needs a
  top-down, predictive term. **Ranked, in order to build**: (1) recurrent links within an area, learned by Hebb, with a
  ~100 ms slow trace (a familiar word stays active 1-2 s after it ends and settles cleanly out of noise; a new one does
  not); (2) a gate that lowers the senses while that activity runs, broken by a sudden change in any channel (also Kris's
  "one channel at a time"); (3) the heard word's units reactivated in pauses while awake (while the trace still exists:
  why sleep replay came too late); (4) top-down links into the sensory codes learned by the wake-sleep local delta rule
  (a generated code accepted as real only when input agrees; the predictive term the stacked areas lacked); (5) chaining
  by fatigue (a held pattern tires and activity moves to a linked one). Inner speech last, after talking aloud to itself.
- Turn learning restarted 12:04 after two memory deaths (the voice model leaks 5-7 MB a call; making it again in the
  same process freed nothing): it now speaks from a worker process renewed every 40 calls; memory flat at ~0.8 GB.
- **The holding probe (13:16; experiments/hold_probe.py; 2,048 units, half an hour of 16 nouns)**: 0.5-2 s after a
  word ends, with recurrence a familiar word leaves activity in 3% of moments, a novel one in none, and without
  recurrence nothing is held (0.00); what is held does not tell the word (ABX 0.498). Prediction (12:46): held more for
  familiar and with recurrence, **right** (faintly); telling the word, **wrong**. A start: the loop holds a little of
  what it knows after half an hour; more life and a stronger loop are the next readings.
- The turn sessions had hung (a forked voice worker deadlocks when it is replaced; a spawned one re-ran the session
  script): the voice is now its own process (experiments/tts_worker.py), restarted every 40 calls; restarted 13:27.
- **The turn learned from replies, first hour (13:59; out/bench/partner_turn_{contingent,yoked}_s0.jsonl; the
  level-40,000 brain with arousal; the caregiver patience 2-5 s, answering only in its slot)**:

  | 10-minute block | contingent: gap median (within 1 s), W | yoked: gap median (within 1 s), W |
  |---|---|---|
  | 0-10 | 1.49 s (0.37), 225 | 2.06 s (0.25), 216 |
  | 10-20 | 2.46 s (0.25), 277 | 1.94 s (0.26), 345 |
  | 20-30 | 2.15 s (0.17), 404 | 2.03 s (0.25), 546 |
  | 30-40 | 2.49 s (0.12), 363 | 1.83 s (0.23), 553 |
  | 40-50 | 2.19 s (0.14), 446 | 1.88 s (0.20), 685 |
  | 50-60 | 2.24 s (0.14), 552 | (running) |

  Two failures, read plainly. **The weight grows with the yoked partner too** (faster, even): its reward ("a voice began
  within 3 s after my turn") is met by a talkative partner whatever the brain does, and a turn soon after the partner
  stops is more often followed by the partner's next turn by its own rhythm: the rule cannot tell contingency from
  chance. **And the weight, at 550, moves the gap nowhere**: its push (W times the 0.3 s burst, about 165 of the 1,000 the
  drive needs) is small beside the drive's own course. The fix the biology points to for the first: an infant detects
  contingency against how often the partner speaks anyway (Watson's contingency detection; Gergely & Watson 1999): the
  third factor is the reply less the brain's own running estimate of how often a voice begins in any 3 s, not less the
  usual reply after its turns. Next: that baseline, contingent against yoked again.
- **Turn learning against the base rate (14:32)**: still wrong. Contingent hour: W 10 → 123, gaps 1.5-2.2 s; yoked (to
  35 min): W 168 → 289, gaps 1.6-2.1 s: the yoked partner still grows the weight more. The base rate was measured over 3
  s, and the partner's own regular rhythm (in the contingent session it answered 0.8 s after each word, so its talk
  replayed has short regular gaps) still puts a voice soon after an early turn whatever the brain does. And the turn's
  end was the call's fixed 1.5 s, not its last key, so some real replies (0.8 s after the last key) began before it and
  were missed. Now: the turn ends with its last key, and both the reply and the base rate are counted within 1.5 s
  (caregivers answer infants within about 1 s). `organic-turnc-learning` (contingent then yoked, fresh W) started
  14:32; the base-rate run's yoked hour was stopped at 35 min (its answer already clear).
- **The rhythm learned, with its control (15:03; the reply and the base rate within 1.5 s of the last key)**:

  | 10-minute block | contingent caregiver: gap median (within 1 s), W | yoked: gap median (within 1 s), W |
  |---|---|---|
  | 0-10 | 1.81 s (0.29), 465 | 1.73 s (0.33), 7 |
  | 10-20 | 1.68 s (0.20), 1,108 | 2.00 s (0.35), 0 |
  | 20-30 | **0.97 s (0.51)**, 2,351 | 1.35 s (0.37), 6 |
  | 30-40 | 0.35 s (0.98), 3,376 | 1.67 s (0.35), 15 |
  | 40-50 | 0.20 s (1.00), 3,800 | 1.83 s (0.32), 9 |
  | 50-60 | 0.11 s (0.99), 4,597 | 1.73 s (0.24), 0 |

  **With a caregiver who answers it, the brain learns to answer soon after she stops: the gap falls from 1.8 s to about 1 s
  in 25 minutes and on to 0.1-0.4 s; with the same talk replayed whatever it does, the weight stays at zero and the gap at
  1.7 s.** The offset unit's weight grew only where its turns brought replies more often than voices come anyway: the
  contingency, not the amount of talk. Two things to say plainly: (1) it overshoots, past the infants' ~1 s and the
  adults' ~0.2 s, because nothing bounds the weight; (2) it now begins its turn while the caregiver is still speaking in
  0.59 of its turns (0.18 at the start): every pause inside her sentence fires the offset unit, and it jumps in (its word
  lands after she ends, so she still answers). That is what the missing piece predicts: knowing which stop is the end of
  her turn (DIALOGUE_PLAN.md mechanism 1, a predictor of the partner's voice). **Not hosted yet**: on the page it would
  type into Kris's pauses. One seed so far.
- **The holding probe at two hours (15:03)**: nothing held after a word at either loop gain (familiar 0.00, novel
  0.00-0.01): the faint 0.03 of half an hour went. A negative: the evidence floor is measured against the drive the
  units get with their input, so the loop's own drive, weaker, never clears it; the floor and the loop need their own
  measure before the area can hold anything.
- **With the end-or-pause predictor (16:08; `turnp1`, contingent hour)**: gap median 1.26 → 2.05 → 2.08 → **0.98** →
  0.41 → 0.15 s by 10-minute blocks; begun while the caregiver spoke **0.21 → 0.06-0.13** (it learned from 1,299 stops:
  595 pauses, 704 ends). **The replication without it (`turnr2`, another partner seed)**: gap 1.78 → 0.79 → 0.68 → 0.39 →
  0.28 → 0.23 s; begun while she spoke 0.24 → **0.57-0.66**. So the rhythm is learned again from a contingent partner
  (second seed), and with the predictor it answers soon without jumping into her pauses (overlap about a tenth, where
  without it about two thirds). Yoked halves running; a third seed with the predictor (`turnp2`) started.
- **Hosted 16:09 at Kris's ask ("algo nuevo que probar en kid a live?"), with his standing OK**: the turn learned from
  replies with the end-or-pause predictor (`TURN_LEARN=1`, drop-in turn.conf), **from nothing** (W 0): at first it
  behaves as before; it should come to answer sooner after Kris stops, and not into his pauses, as he answers its words
  by voice within about 1.5 s. Its weight and predictor live in the brain and are kept between sessions. The controls
  (yoked halves, a third seed) are still running; this is the mechanism learning from him, not a trained state.
  What is new on the page since his first try: arousal (every word answered, 11:04), the ear adapted to its background
  (noise should no longer make the recalls dance; words heard better over noise, 11:14), and this.
- **Calm recalls (16:39-16:48; Kris: "todavía se siente random las fotos que muestra en ear y super rapido"; ROADMAP.md
  near 1)**: organic/live.py `_settles`, page switch `STABLE_RECALL=1`. A recall (its six nearest views) is shown only
  when it has built up (two searches in a row bring the same one) and stands out more than recalls usually do, or when
  one search stands out clearly (two spreads above the running mean); a recall like the one shown keeps it; another
  replaces it only by standing out more, or after the shown one has held 3 s (build-up and dwell of auditory objects:
  Micheyl et al. 2005, Pressnitzer & Hupé 2006; serial dependence: Fischer & Whitney 2014). Through the page (20
  strangers' words, 10 s apart, the QA client): **recalls shown 29 as hosted, 0 with the build-up alone (a word heard
  once gives one or two searches, never two alike), 5 with the clear-standing exception**; the word typed back 6/20,
  4/20, 6/20 (unchanged within noise). Hosted (drop-in recall.conf). What it does not fix: whether the picture that
  comes up is the right one; that is the binding, which is weak (ROADMAP.md).
- **The turn learned, all pairs (17:23)**: the contingent hour against its yoked replay, last 10 minutes (gap median;
  begun while the caregiver spoke):

  | run | contingent | yoked |
  |---|---|---|
  | seed 0, no predictor (`turnc`) | 0.11 s; 0.59 (20-min block) | 1.73 s; 0.29 |
  | seed 2, no predictor (`turnr2`) | 0.23 s; 0.65 | 2.02 s; 0.19 |
  | seed 1, predictor (`turnp1`) | 0.15 s; 0.13 | 1.95 s; 0.30 |
  | seed 2, predictor (`turnp2`) | 0.39 s; 0.10 | 1.80 s; 0.32 |

  **Four pairs of four: learned with the contingent caregiver (from 1.3-1.8 s to 0.1-0.4 s), not with the yoked one (W
  stays 0-33, gap 1.7-2.0 s).** The predictor keeps it out of the caregiver's pauses (0.10-0.13 against 0.59-0.65, two
  seeds each). Left: the overshoot (every contingent run ends below an adult's 0.2 s or near it, still falling). Next,
  running: the covariance rule (organic/stream.py, `rule="cov"`: W moves by (r - mean r)(trace - mean trace), the
  contingency itself, which stops once neither varies: the matching law, Loewenstein & Seung 2006), with the predictor,
  three seeds, each contingent then yoked (`organic-turncov1..3`).
- **Its keys at the pace it met them (19:03; Kris: "lo de escribir una tecla cada 0.15 s me parece muy fixed, que
  escriba a la velocidad que los subtítulos hablan las personas que sea entrenado emergente y orgánico el tiempo de
  escritura")**: the fixed 0.15 s a key is gone where `learned_pace` is on. `type` keeps the pace of the keys it meets (a
  running mean of the log interval inside a run) and each word form keeps how long its keys took when it was met
  (organic/word_forms.py `keep_time`: the mean of the first 50 meetings, then a running mean). In childhood its letters
  came spread over the caption as it was spoken, so what it keeps is the pace of speech: a word is typed in about the time
  it was heard (word-specific durations in speech: Gahl 2008; babbling takes the ambient language's timing: Levitt &
  Wang 1991). The hosted brain was raised before this was kept, so its childhood (rebuilt: `DUMP_INDEX`, its numbers
  match the life's log: 12,556 cut words, 32,604 video words, 1,468 words alone among the captions, 66,628 moments) was
  walked with the same rules (experiments/retime_forms.py, the first 40,000 moments): keys met at 0.128 s; all 987
  forms timed; "laptop" 0.60 s (was 1.05 s at the fixed pace), "skateboard" 0.69 s (1.65), "pizza" 0.52 s (0.90), "dog"
  0.57 s (0.60), "the" 0.43 s (0.60). Hosted (drop-in pace.conf); QA through the page: the word typed back 8/20. From
  now on every key typed to it on the page teaches the pace too (it will drift towards Kris's typing: imitation).
- **The page-like exam (19:40; experiments/page_like_exam.py; ROADMAP.md near 3; the hosted brain's level 40,000, not
  learning; 120 strangers' single words, of the 987 forms)**:

  | | the word typed right (chance 0.001) | recall: of its six nearest childhood photographs, share that held the word | chance |
  |---|---|---|---|
  | clean, as the exams give them | 0.22 | 0.008 | 0.010 |
  | as the page hears them (a room of RT60 0.5 s, a laptop microphone, faint noise, a fan at 10 dB one word in three) | **0.12** | 0.004 | 0.010 |

  Two plain answers to Kris's "random photos" and "train and page differ": (1) **the photographs a heard word calls up
  are at chance**, clean or not (and 99% of them would stand out by two spreads, so standing out does not tell a
  meaningful recall from noise); the calm-recall change only makes the noise quieter; (2) **the page's hearing halves the
  typing** (0.22 → 0.12). Running: the same on the raising voices' words (to tell voices from binding) and each part of the
  page's hearing alone (room, microphone, fan).
- **The page-like exam on the raising voices' words (20:12; role "train": some of these very recordings were heard in
  childhood)**: typed 0.33 clean → **0.13** as the page hears; recall's six nearest hold the word 0.028 clean (chance
  0.009: three times chance) → 0.011 as the page hears (chance). So the binding from sound to picture exists, weakly,
  for familiar voices and recordings, is at chance for strangers, and the page's hearing undoes it; the typing falls by
  more than half for both.
- **The ear's adaptation to the room (20:15; organic/room.py `RoomAdapt`, off unless asked)**: a delayed inhibition on
  the cochlea's bands, each band less what the room gives back of its power 50 ms before (Ivanov et al. 2022: cortical
  inhibition comes later in a larger room; Lebart et al. 2001 the arithmetic), with the room learned from how fast energy
  falls when sounds stop. On 150 words (distance of the bands from the dry ones): the room learned from the slow end of
  the falls took dry speech for a 0.5 s room (speech fades slowly by itself) and harmed dry speech; from the fast end it
  leaves dry speech alone (0.0945 → 0.0947) and helps a little in rooms (RT60 0.5 s: 0.243 → 0.238) but learns rooms too
  small (0.25 s for 0.5 s: the direct sound's fall is fast in any room). Running (`organic-pagelike4`): the page-like
  exam with the room given (0.5 s: the most the inhibition can do) and learned, before the estimate is worked on.
- **The covariance rule over three hours (20:45; two seeds, an hour then two more with the contingent caregiver)**: gap
  median by 10-minute block in the last hour, seed 1: 0.72, 0.98, 0.54, 0.80, 0.98, 0.42 s; seed 2: 0.56, 0.79, 0.54,
  0.89, 0.40, 0.45 s; begun while she spoke 0.01-0.11; W 2,550 and 2,680, growing more slowly (seed 2: +1,000 in the
  second hour, +550 in the third). Slower than the base-rate rule (about 2 h to 1 s, against 25 min) and so far it holds
  around half a second where the base-rate rule went on to 0.1 s; whether it stops needs longer. Third seed continued
  (`organic-turncont3`).
- **Which part of the page's hearing costs (20:45; strangers' words, 120)**: the room alone (RT60 0.5 s) typed 0.20 →
  0.13; the laptop microphone alone 0.22 → 0.23 (nothing); the fan alone: running. The room is the cost.
- **A homeostatic room inhibition (20:46; organic/room.py `RoomHomeo`)**: the inhibition's strength moved until the
  bands' likeness to themselves 50 ms before is back at the dry hearing's. It does not work as written: that likeness is
  about the same in every room (0.40-0.44, dry 0.437), so the strength wanders (0.35 dry, 0.01 at 0.5 s). Not used.
  Before more work on learning the room: the page-like exam with the room given tells whether the inhibition helps the
  brain at all (`organic-pagelike4`).
- **The room's inhibition does not help the brain (21:17; raising voices' words, 120, as the page hears them)**: typed
  0.133 with no inhibition (20:12), **0.100 with the room given** (RT60 0.5 s, the most the inhibition can do), 0.133 with
  the room learned (it learned 0.22 s); the recall stays at chance. The fan alone costs a little (strangers 0.23 → 0.21);
  the room alone is the cost (0.20 → 0.13). So taking the room's tail off the bands does not give back to the ear's
  learned units what they knew: they learned on dry recordings. Next (running): the brain hears its raising voices' words
  again, learning as in childhood, for 30 minutes through rooms (`organic-pagelike-x1`) and, the control, 30 minutes dry
  (`organic-pagelike-x0`), then the page-like exam on strangers: does experience of rooms make it hear in rooms?
- **Thirty minutes in rooms (23:05; strangers' words, 120; `organic-pagelike-x1` and `-x0`)**: after 30 minutes of its
  raising voices' words heard again with their letters, learning on, **in rooms** (RT60 0.3-0.8 s): typed 0.29 clean,
  **0.10 as the page hears**; the control, the same 30 minutes **dry**: 0.26 clean, 0.075 as the page hears; no exposure
  (19:40): 0.22 and 0.12. More childhood helps the clean words (0.22 → 0.26-0.29); the rooms did not make it hear in a
  room (0.10 against 0.12 before and 0.075 after dry; differences within about 0.03 of noise at n=120). The recall stays
  at chance. A negative at half an hour: whether a childhood in rooms from the start would differ is the open question
  (the ear's units are formed early and the 30 minutes reshape few of them).
- **The covariance rule, third seed (23:05)**: its third hour, gap median 1.51, 0.80, 0.51, 0.50, 0.86 s by 10-minute
  block, begun while she spoke 0.01-0.18, W 2,078 → 2,221 over the last 40 minutes. **Three of three seeds settle
  between about 0.4 and 0.9 s in their third hour, without jumping into pauses, with W growing ever more slowly**: the
  matching-law settling the rule predicts, where the base-rate rule went on to 0.1 s. It costs time: about two hours to
  reach 1 s, against 25 minutes.
- **Kris's night notes (2026-12-02 00:15): "dice banana todo el rato... no pesca lo que escribo en teclado para nada no
  sale nada... espero que no sea bag of words con extra steps, deja que escriba bytes out"**. Three findings and three
  changes, measured, hosted 21:05:
  1. *Banana*: its state said "hearing 1.0" with nobody speaking. The ear's background (2026-12-01 11:14) moved only on
     moments within three spreads of it, so once the room got louder for good (a microphone's gain, or digital silence
     first) it never moved again: every moment was a sound, the noise's kinds filled its mind, and the drive, held down
     while it hears, rarely let it answer what was typed. Now the background is a running low quantile that follows the
     room both ways (organic/stream.py `bg_q` 0.2; Dean et al. 2008; Martin 2001). Noise bench (40 strangers' words):
     after a step from silence to a fan, and from a room to the same room ten times louder, kind events a minute in the
     last 30 s **16 and 16 → 0 and 0**; babble 718 → 97; the word typed back **0.10 → 0.33 clean, 0.05 → 0.38 over the
     fan** (the old rule's numbers are after the steps had left it stuck).
  2. *Typed words did not reach the answer*: letters only called up pictures. Now a word read is held in mind as a word
     heard is (`read_mind`), and the turn weighs the heard, read and seen channels by their surprise over their sum
     (`_choose_by_channels`; RESEARCH_ATTENTION_CHANNELS.md candidate 1). Typing exam, 40 words each: read **0.00 →
     0.90**; heard 0.30 → 0.33; seen 0.09 → 0.09.
  3. *Bytes out*: a hand that types key by key (organic/hand.py; docs/RESEARCH_KEYS.md): a mirror map learned by
     babbling, a chain of key transitions learned from everything read, plans from the word forms (now templates) and
     from the bytes just read, competitive queuing with the word's end as part of its plan, and practice in which the
     order's strength is moved by how each attempt went (node perturbation). Grown from the childhood's reading
     (experiments/hand_from_childhood.py): its own words typed right 0.64 before practice, 1.00 after; strings never read
     as words copied ("hola", "perro", "kris", "quaxe"); babble when nothing is in mind ("mumb", "basel", "boaig"). In the
     page's own conditions: heard 0.30, read 0.75 (no turn in 30 s for 8 of 40). The first hosting typed "frisbeea" and
     "oheat" (the page holds no forms, so its heard channel was empty; a longer form's tail went on after the word) —
     fixed (the heard channel reads the sounds in mind; the word's end is in its plan), and through the page: 7/20,
     "hearing" 0.0 in silence. Honest note: the forms still hold each word's spelling as a template; what changed is that
     production is key by key, can copy what it never read, can blend and slip, and babbles.
- **2026-12-03 06:57: the eye's window is moved by a learned head** (Kris, 2026-12-02: language shelved, movement of
  the eyes and neck with hearing first; docs/EXPERIMENT_ORIENTING.md). A colliculus-like motor map (organic/orient.py
  `CollicularHead` on a `CameraNeck`), born rough, calibrated by its own movements for 30 minutes in a synthetic 360
  degree world, babbling as turns and holds, its fovea holding what it has been watching, carried to the page's camera
  where it keeps calibrating. On the page's gaze exam (30 clips of one person speaking to a camera) it matches the
  hand-built eye on three seeds: the face in the window 0.80 / 0.81 / 0.81 against 0.82, the typical clip 0.95-0.97
  against 0.92. Switch: drop-in orient.conf (`ORIENT`); the race of nine places and pursuit still run but do not place
  the window. Hearing does not move it yet (the page sends one channel; a two-microphone headset would give the side).
- 2026-12-03 14:00: the page's trail now marks the learned head's turns (a turn begins when its speed crosses 30 degrees a
  second, the usual saccade threshold: Salvucci & Goldberg 2000), not the old race's jumps, which no longer move the
  window. Kris (14:00): he tries the vision first; stereo hearing waits until he has a two-channel microphone.
- 2026-12-03 14:15 (Kris, 14:05: show the real saccades with a smoother blob; the brain's parts down the left with their
  firing, all shown even when quiet; one evoked memory on the right): the page now has its parts in a column on the
  left (head turns, sight, ear, hearing, sounds, keys, letters, memory, urge, hand), each with its firing over the last
  eight seconds; on the right one memory called up (by a sound or by letters, whichever stood out last; the icon says
  which) above what you typed. The head's turns are marked from when it starts to move after resting (speed above 10
  degrees a second from below 5; organic/stream.py), up to eight lines held 2.2 s; the blob glides a little more
  smoothly. The old map's "mouth" was dark because it types now; the "hand" takes its place.
- 2026-12-03 15:10, an audit of what "memory" means on the page (Kris: "solo asegurarme que no estamos guardando
  hardcodeado o fixed words o imagenes ... sustentos biológicos para lo evocado"):
  - *Ties* (sound units to the sight code, letters to the sight code): synaptic weights grown by Hebb's rule; a sound
    calls up a sight code through them (associative recall as pattern completion: Marr 1971, Hopfield 1982; sounds
    reactivate early visual cortex: Vetter, Smith & Muckli 2014). Biological in kind.
  - *The picture shown*: the brain keeps no pictures. The page keeps camera thumbnails with their codes and draws an
    evoked code as the blend of the six nearest, as neuroscientists reconstruct what a brain sees from a library of
    clips (Nishimoto et al. 2011). That list is the observer's decoder, not the brain's memory, and is not
    biological. Candidate: draw it top-down through the brain's own visual features (imagery reactivates the visual
    cortex: Pearson 2019), with no stored pictures.
  - *Word forms*: not a list given to it; a run of keys read twice becomes a unit (989 so far). But each unit is keyed
    by its exact spelling and practice compares with that string: a template stored as a symbol, not as synapses. The
    hand's plan for a word is graded weights grown with each reading (position-coded, competitive queuing: Bohland et
    al. 2010). Candidate when language returns: spellings only in learned weights.
  - *The hand's key chain*: transition strengths counted from what it read: synaptic statistics. *Pace*: one learned
    duration per word. Both biological in kind.
- **2026-12-03 19:05: the evoked picture is drawn by the brain's own feedback (Kris 15:10, 18:40: "si arregla")**
  (organic/imagery.py; switch `IMAGERY=1`, drop-in imagery.conf). Feedback synapses run from the visual code back to a
  coarse 24 x 24 picture at the eye's first stage, learned by Hebb's covariance rule while it sees (its childhood's
  66,128 views first, then the page's): each unit's feedback is what the picture does on average when that unit is
  up. Imagery is the same feedback driven by a code a sound or letters called up (top-down reactivation of early
  visual cortex: Pearson 2019; Vetter, Smith & Muckli 2014). On 500 childhood views it never learned from, what it
  draws from their codes matches their pictures' departure from the usual picture at r 0.69 (median; quartiles 0.61 /
  0.78): the colour layout and gist, blurred as the code is. **No pictures are kept any more**: the childhood's library
  (667 MB of JPEG) is no longer loaded and the page keeps no thumbnails. How far a recall stands out is now the size
  of what the feedback draws against its usual sizes.
- 2026-12-03 19:05: word forms without stored spellings are built (organic/word_forms.py `to_perceptual`, switch
  `WORDS_PERCEPTUAL=1`, not yet on): each form unit's synapses from key-at-place cells hold its word, learned as the
  running mean of the runs it recognised; a run is recognised by the closest unit (cosine >= 0.9) and a run no unit
  knows recruits a weak unit that becomes a form on the second recognition (letter-position coding of written words:
  Dehaene et al. 2005; Grainger & van Heuven 2003); a form's spelling is read out of its synapses. The typing exam with
  and without it is running before it goes on the page.
- 2026-12-03 19:07: **word forms without stored spellings on the page** (drop-in words.conf). Typing exam (40
  strangers' words, read): 0.93 with and without, identical; the pace of all 990 forms carried over. With imagery on
  and the childhood library gone, the brain service's memory peak fell from 3.5 GB to 1.1 GB.
