---
name: charles-launch-videos
description: "Makes motion-design launch films for software at keynote quality: full-text claim screens that say what each feature does and why it matters, each proven by the real interface in close crops, every cut and landing on the song's beats, built in Remotion. Use for a launch video, product announcement, feature teaser or 'a video like this one' for an app or tool. 3D explainers go to charles-3d-explainers."
compatibility: "Needs Node 18+, ffmpeg, uv (Python, for the beat grid) and Google Chrome or Remotion's own headless browser. Run npm install in the copied kit once. Works in any folder."
---

# Goal

A 15 to 32 second film (8, 12 or 16 bars) that tells someone who has never heard of the product what it does and why they'd want it,
and leaves them wanting it. Every few seconds a short full-text claim says what one feature does and why it matters;
then the product proves it, close up, with a cursor or a finger making it happen. Every cut and every landing sits
on the music's beat. Any paused frame could be a poster. The bar is a film that wins design awards; never a
slideshow, a template, or AI slop.

`K` is this skill's `kit/` folder (a Remotion project). Use absolute paths.

# What you are making

| Ask | Output |
|---|---|
| **Launch film** | `out/<film>.mp4`, 1920x1080 at 60 fps with the song, plus a still sheet; a 1:1 or 4:5 cut only if asked |
| **Storyboard first** (or "show me before you build") | `storyboard.json`, `STORYBOARD.md`, style frames (the hardest three shots, rendered), and an animatic: the film at draft quality over a click track. When the user is away and asked for the film too, the storyboard is a record, not a gate, and the animatic is optional |
| **Teaser** | 4 bars (about 8 s) plus the ring: one claim, one proof, the name |

When the user's message holds the brief, references and music, go. If something that changes the film is missing
(what the product does, which song, how long), ask once, all of it in one message.

# Setup (once per project)

```bash
rsync -a --exclude node_modules --exclude out K/ <project>/motion/ && cd <project>/motion && npm install
```

The kit ships an example film, `src/films/ferry/` (a made-up clipboard app, eight bars at 120 BPM over a click
track). Read `Ferry.tsx` before writing your first shot: it shows the core parts (claims with subheads, a camera
travel, the interface answering, a full-bleed tagline, the end card) used the way this file describes; the rest
(cursors, counts, whips, landings, the Mac parts) are in `references/kit.md`, with the feature card (Statement's
`align="left"`, `eyebrow`, `sub` as a list) that Ferry's one-line claims don't use.
Make the click track it plays with `python3 tools/clicktrack.py --bpm 120 --bars 9 --out public/click-120.wav`.
The kit also has parts for a Mac menu bar app (`mac.tsx`) and for developer tools (`code.tsx`); `references/kit.md`
lists everything.

# Workflow

Walk these in order. Never build a shot before step 5 passes, and never deliver before step 8 passes (twice, unless
time runs short: see the end of this list).

1. **The truth.** List every feature as one line: *what it does* → *why the viewer cares*. Get it from the product
   itself (the app, the repo, the site, screenshots), not from adjectives. Nothing on screen may show or claim what
   the product doesn't do. Pick the three to six that matter most to a first-time viewer; drop the rest. With no
   screenshots, icon or numbers (a launch not yet out), follow copy.md's "Stand-ins".
2. **References.** For each reference film the user gives, make contact sheets in the browser and write down its
   grammar (`references/teardown.md`): ground, accent, type, how text arrives, the claim-proof rhythm, the
   transitions, the end. Note what to borrow and what not to. With no references, `references/grammar.md` stands in.
3. **The music.** From `motion/`, run `uv run --no-project --with librosa --with matplotlib python tools/beats.py
   song.mp3 --plot sections.png` (`references/music.md`). Start the film on the downbeat where the
   song is already at full energy (the chorus or the drop), and make it whole phrases long: 8, 12 or 16 bars, plus a
   ring-out of 1 to 1.5 s. If the user's limit falls between two phrase lengths, the limit wins: the shorter phrase.
   Write the song cut with `--cut public/song-cut.wav` and play that: it starts on the downbeat to the sample. Write
   down the bpm, the start second and the hardest hits.
4. **The words.** Pick a story spine and a bar map (`references/grammar.md`), then write the claims
   (`references/copy.md`). Each feature card has an eyebrow (`01 / 03 · Speed`), a headline of two to five words
   naming the feature or carrying its number, and a body: the fact, then why it matters, what changes in the
   viewer's day. A subhead that only restates the headline ("Shared inboxes. / For the whole team.") is an echo, a
   before-state ("It used to be five.") is not a reason, and a line that could close any product's film
   ("Everything, at a glance.") is generic: when the brief gives a fact (4.0 MB down to 1.2 MB, five accounts into
   one list), the words carry it. Tick every clause of the brief that says what the product does against a claim's words.
   One accent word, and no more words than the hold the map gives them can carry (copy.md's table). Read them aloud
   in order with no pictures: they alone must tell what the product is, what it does and why it matters. Then the
   tagline and the end card.
5. **The storyboard.** Make the film's folder from Ferry's (`src/films/<film>/index.ts` exports `film`; add it to
   `films` in `src/Root.tsx`): its id is the composition id the tools take, and the storyboard's `"film"`. Write
   `src/films/<film>/storyboard.json` (`references/kit.md`): every shot starts on a
   bar.beat, every hit inside a shot is named on its beat, every claim followed by its proof, with the `ring` and any
   `limit`. Run `node tools/check.mjs src/films/<film>/storyboard.json --beats beats.json` until it passes, and put a
   cut or a landing on each phrase downbeat and hard hit it lists. Beside it write `STORYBOARD.md`: one row per shot
   with bar.beat, film seconds, what's on screen, its words and its hits. If the user is around and didn't say "just
   do it", show them this before building.
6. **Style frames first.** Write the art direction first (`references/look.md`, "A point of view": the ground
   system, the type voice, the signature), then build the three hardest shots as their real components (one claim
   screen, the busiest proof, the end card), and render their key frames at their beats (`node tools/stills.mjs
   <Film> --beats …`). Look at each at phone size (`--phone`) and fix them until each passes the poster test and the
   template test (`references/look.md`). The look is decided here, not in the edit.
7. **Build.** One component per shot inside a `Shot`, every frame from the grid (`G.bar`, `G.b`): never a raw frame
   number. Read `references/motion.md` before animating and `references/look.md` before laying out a frame.
8. **Critique, then fix.** Render the story sheet, the hits (`--hits`: 8 and 3 frames before each, on it, 3 after)
   and a 0.1 s strip through every transition, look at every image, list the quiet spans of a draft render
   (`npx remotion render src/index.ts <Film> out/<film>.mp4 --scale 0.5 --crf 23`, then `uv run --no-project --with
   numpy python tools/measure.py out/<film>.mp4 --still --bpm <bpm> --bars <bars>`: stills can't show a screen
   sitting finished), and score the film against `references/critique.md` in `CRITIQUE.md` beside the storyboard,
   putting your frames beside the references' at the same size (with no references, against critique.md's numbers).
   Fix every failure and render again. Two full passes at least; stop when a pass finds nothing that would make the
   film better.
9. **Render and deliver.** `npx remotion render src/index.ts <Film> out/<film>.mp4` (or the name the user gave it).
   Check its length with ffprobe, pull frames 3 before and 3 after three hits from the MP4, and check the sound's
   level and sync (critique.md, "Checking the sound"). Hand over the MP4, the still sheet and one line per shot of
   what it shows.

When time runs short, keep the storyboard check, the style frames at phone size, one critique pass with `--hits`, the
quiet spans and the MP4 checks; drop the second pass's transition strips first.

# The rules that make it look expensive

1. **Claim, then proof.** A full-text claim, then the product doing exactly that within two bars. Never two claims
   in a row (the tagline excepted), never a feature shown without the words that frame it.
2. **Claims name the feature, say what it does and why it matters.** A feature card on the ground, on the left
   margin: an eyebrow, a headline at one size for the film as large as fits (`fitSize`, 10 to 16% of the height;
   under 10%, a line is too long), and a body in ink of the fact, then the reason, each part landing on its own
   beat, word by word where it will rest, the first words already legible on the cut frame. One emphasis. The hook
   and the tagline are single centred lines. Held at least 0.3 s plus 0.2 s a word, and never still for more than
   two beats. Every feature the brief names gets its own claim screen; captioned proofs
   (the words above the product while it does them) carry what's left. By the end of the second bar the viewer
   knows the name, what kind of thing it is and where it lives.
3. **Real interface, close.** Rebuild the product's real screens with real copy, then crop to the one thing that
   changes: a caret, a button, a row arriving. Whatever the viewer must read is at least 3.5% of the frame's height
   after the zoom, because the film is watched on a phone.
4. **A protagonist.** A cursor, caret or finger drives every proof of the interface in use (a diagram or a range of
   tiles needs none; a property such as speed is started by it, motion.md): it travels on an arc, hovers, clicks on
   the beat, and the interface answers from the same frame, easing out (an answer starts on the input; only
   choreography lands on the beat). Each proof ends on its outcome: the photo lands in the album, the payment shows
   as sent.
5. **Everything on the beat.** Cuts on beats (most on downbeats), landings on beats or eighths, moves that start
   early and land on the beat. Something happens on every hard hit.
6. **A point of view: one ground system, one accent.** A dark or light ground with one soft light, or two that take
   turns (light claim cards against the dark interface); the product's colour on at most one word per screen and the
   key moment of each proof, plus one full-bleed moment where the colour becomes the ground; a type voice and one
   signature device of the product's own. Defaults alone read as a template.
7. **One motion family.** Arrivals ease out, moves ease in-out, the camera lands softly. Text never bounces, flies or
   spins. Objects may settle with a small overshoot. Held frames keep moving with a slow push.
8. **The end:** a two-line tagline with the second line trailing, then a big lockup, the name sliding out from
   behind the mark in one move, with one line (the address only when the next step needs one: a developer tool's
   install line), while the last downbeat rings out. Then nothing.
9. **Muted works.** Feeds autoplay without sound: every idea is on screen; the music carries only the energy.

What never ships: gradient blobs, glows, lens flares, emoji as icons, lorem ipsum, a whole screen held small,
crossfades between busy frames, letters flying in, stock 3D shapes, a list of features on the end card, any claim
the product can't back.

# Hand-offs

- A 3D explainer or 3D product cutaways → charles-3d-explainers.
- Editing talking-head footage → charles-claude-editing.
