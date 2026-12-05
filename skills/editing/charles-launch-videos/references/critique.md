Contents: The loop · The rubric · Beside the references · Reading a strip · Faults and fixes

# Critique

## The loop

After the style frames, and after every build pass:

1. `node tools/stills.mjs <Film>`: the story sheet, three frames a shot (just after the cut, the middle, the last
   held frame).
2. `node tools/stills.mjs <Film> --hits` (into `out/stills/<Film>-hits`): one row per cut and per storyboard hit, 8 and
   3 frames before, on the beat, 3 after. A move that lands early or late, or a cut onto empty ground, shows only
   here: a single frame on the beat can look right while the change happened 8 frames earlier or happens 8 later. Do
   this from the first pass.
3. `node tools/stills.mjs <Film> --every 0.1 --range 2.3-3.1 --out out/stills/<Film>-strip`: a strip through each
   transition, camera move and text reveal.
4. `node tools/stills.mjs <Film> --phone` (into `out/stills/<Film>-phone`): the story sheet at the size a feed shows it.
5. Look at every image (open the sheets; zoom into single stills where a detail matters), and measure what the
   rubric counts: `uv run --no-project --with numpy --with pillow --with ocrmac --with matplotlib python
   tools/measure.py out/stills/<Film> --accent '#rrggbb' --text` gives the accent's share of each frame and every text line's size,
   and `uv run --no-project --with numpy python tools/measure.py out/<film>.mp4 --still --bpm <bpm> --bars <bars>` lists
   the quiet spans, where nothing lands for more than two beats. Stills can't show those: a still of a finished
   screen looks the same as one of a screen still arriving. Score each rubric line below as pass or fail, with the
   reason, in `CRITIQUE.md` beside the storyboard.
6. Fix every failure, re-render, score again. At least two full passes; stop when a pass finds nothing that would
   make the film better, not merely nothing broken.
7. On the rendered MP4 (the last pass): pull frames 3 before and 3 after three hits with ffmpeg, and check the sound
   (below).

## The rubric

Every line must pass.

**Story**
1. The claims alone, read in order, say what the product is, what it does and why it matters; by the end of the
   second bar the viewer knows the name and what kind of thing it is. Every feature the brief names has a full-text
   screen that names it (a captioned proof stands in only for a minor feature when the map has no room for another
   pair), and every subhead gives a reason or a number, not the headline again. Every feature card's body ends on a
   reason (what changes for the viewer), never a before-state or the fact again.
2. Every claim is followed by its proof within two bars, and each proof shows exactly what its claim said and ends
   on its outcome, held a beat or more: a number's proof ends on the number, big, beside the evidence.
3. The first frame is designed and already moving with the drop (the type lands with a push, or the product moves
   under it), and the first two seconds give a reason to keep watching.
4. The film ends on a two-line tagline, then the mark and the name with one line (and the address only when the next
   step needs one), its parts arriving until the last downbeat, then nothing: no end card sits finished for more
   than the ring.

**Type**
5. Claims: feature cards of an eyebrow, a headline of two to five words at one size for the film as large as fits
   (10 to 16% of the height; 7 to 9% over a proof) and a body in ink at 4.5 to 6%, the parts landing on successive
   beats; the hook and the tagline centred; one emphasis a screen. No headline set in mono.
6. Everything the viewer must read is at least 3.5% of the height on screen.
7. Each claim is held long enough to read twice (check.mjs passes).

**Image**
8. One focal point per frame; any frame passes the poster test. The film has a point of view (look.md): its claim
   screens fail the template test, and its signature recurs.
9. One ground and one accent; the accent covers under 10% of any frame, except the one full-bleed moment.
10. The interface is the product's, crisp, with real copy, cropped to the part that matters. In every strip through
    a camera move and at every landing, no letter fragments or highlight bars sit at the frame's edges, and the
    evidence (the log line, the toast, the number) is whole in frame when it lands.
11. No slop: no gradient blobs, glows, flares, emoji icons, glass for its own sake, stock 3D, shadows behind text.

**Motion**
12. Every cut on a beat; every landing on a beat or an eighth (check the hit stills frame by frame).
13. One easing family; text never bounces; objects settle; the camera lands on beats.
14. A cursor, caret or finger drives every proof of the interface in use; it hovers before it clicks; the interface answers on that frame.
15. No quiet span over two beats (`measure.py --still` lists none): something lands, lights or answers at least every
    two beats, and a push alone doesn't count. The only exceptions are a dense proof the viewer is still reading and
    the ring-out after the last bar.
16. Hard cuts unless a move carries meaning; no crossfades between busy frames.

**Sound**
17. The film starts on the chosen downbeat to the sample (the `--cut` song), runs whole phrases, and the downbeat after
    the last bar rings under the end card, fading over about a second.
18. The render is about 1 dB under the song and its peaks sit at -1 dB or under (below).
19. With the sound off, every idea is still on screen.

## Checking the sound

Compare the film with the song over the same span, stopping before the fade (the film's length less 1.5 s), and
read peaks with `astats` (`volumedetect` rounds to 0.1 dB):

```bash
ffmpeg -i out/<film>.mp4 -t <film seconds - 1.5> -af volumedetect -f null - 2>&1 | grep mean
ffmpeg -i public/song-cut.wav -t <film seconds - 1.5> -af volumedetect -f null - 2>&1 | grep mean
ffmpeg -i out/<film>.mp4 -af astats=measure_overall=Peak_level:measure_perchannel=0 -f null - 2>&1 | grep "Peak level"
```

The film's mean should sit about 1 dB under the cut's (Music plays at -1 dB); a gap of 3 dB or more means a mono
song went in uncut. The film's peak should sit at -1 dB or under: AAC adds up to 1 dB to the peaks, so a film that
peaks near 0 dB clips once a feed re-encodes it (cut the song again with `beats.py --cut`, which limits it to -1 dB).

To check the sync, take the sound out and analyse it into its own file, never over the project's `beats.json`:

```bash
ffmpeg -i out/<film>.mp4 -vn out/<film>.wav
uv run --no-project --with librosa --with matplotlib python tools/beats.py out/<film>.wav --start 0 --no-snap \
  --out out/<film>-sync.json
```

Bar 1 beat 1 should list within a few milliseconds of 0.000 s.

## Beside the references

The fastest way to raise the bar is to put your frame beside the reference's at the same size, shot type against
shot type: your claim screen beside theirs, your proof beside theirs, your end card beside theirs. Ask of each pair:

- Is my type as large, as tightly set, as well placed? Is there as much empty space around it?
- Is my crop as close? Is my interface as crisp and as real?
- Does my frame carry anything theirs doesn't need? Remove it.
- Does theirs have a finish mine lacks (a soft light, layered shadows, grain, a slower push)? Add it.

Make the pairs with the teardown sheets and `stills.mjs`, side by side in one image if it helps
(`ffmpeg -i a.png -i b.png -filter_complex hstack pair.png`).

With no references, hold the frames to the numbers the best launch films share: full-text claims at 10 to 16% of the
height (7 to 9% over a proof, a one-word claim up to 15%), everything the viewer reads at 3.5% or more, a new shot every one to two bars, text on
screen 30 to 60% of the time, the accent under 10% of any frame, no frame without a focal point. Then put every claim
screen side by side at phone size: they should read as one family, and none should look like a slide.

## Reading a strip

At 0.1 s a frame, a good move reads as: a couple of frames of anticipation, a fast middle with motion blur, and a
long settle into the beat. A word should appear across two or three strip frames, never pop in one. A cut is the
only thing allowed to change everything between two frames. If the strip shows something arriving after the beat,
move its key earlier; if it shows two things moving at once that aren't one gesture, stagger them by a beat.

## Faults and fixes

| What you see | Fix |
|---|---|
| Looks like slides | Bigger type (`fitSize`), captioned proofs in place of some text screens, no plain text on the ground for more than about two seconds, `Push` on every hold, macro crops instead of whole screens |
| The opening is quiet | The drop takes the boldest frame: words at full size cut in on the beat, something moving with them, the name by the end of bar 2 |
| One dark value throughout | One full-bleed moment in the product's colour, cut in on the tagline's downbeat (or the end card's) |
| Busy, nowhere to look | Remove elements until one focal point is left; dim the context |
| Interface too small to read | Move the camera closer; crop through the window instead of showing it all |
| Off the beat | Put the key's frame on `G.b(...)`: the beat is where the move lands |
| Flat | The ground's top light, layered shadows on cards, one 3D tilt for the hero moment |
| Generic | The product's own interface, colour and words; a human beat only this product could have |
| Mushy motion | Shorter durations, `E.out` arrivals, one thing moving at a time |
| Claims feel like ads | Say what it does in the viewer's words; cut every adjective |
| The end drags | Tagline one bar; the end card's parts land one per beat or two until the last downbeat, then only the ring (1 to 1.5 s), then stop |
| A screen sits finished (`--still` lists a quiet span) | Land the subhead on the backbeat, light the accent on the next downbeat (`accentAt`), set the line one word per eighth (`stagger={G.len(0.5)}`), or cut a beat sooner |
| An empty desktop | A wallpaper (`Wallpaper`) and a frontmost app's menus (`MenuBar menus`) behind the product: a Mac with nothing open reads as a mockup |
| A card lands on words or a number still being read | Clear the first before the second lands, or slide the new card out of the one it comes from |
| The interface's data looks made up (equal bars, round numbers) | Specific rows: names, uneven values, a legend; the numbers agree with each other and with the claims |
| A cut lands on empty ground | Start the incoming shot's first move a few frames before the cut (`lead`), so the cut frame is already designed |
| The interface answers late | An answer to a click starts on the click frame and eases out; only choreography lands on the beat |
| A dark ground shifts colour during camera moves | The motion blur's filter must blur in sRGB (the kit's `MotionBlur` does) |
| The song is quieter than it should be | A mono song upmixed at -3 dB: play the stereo `--cut` from beats.py |
