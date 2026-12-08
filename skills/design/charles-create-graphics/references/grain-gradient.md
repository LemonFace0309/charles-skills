# Grainy gradient

The grainy gradient look: light with no source and no shadow, the sky just before dawn or just after sunset, printed.
One soft field of screen-bright colour under a faint grain falls into a quiet ground of paper or near-black, where
plain type states small true facts and the light gets the better of one display line. No picture but the light.
Read it whole before making one.

**Contents:** Goal · 1. The facts and the idea · 2. The light · 3. The ground and the structure · 4. The type ·
5. Let the light win · 6. Words · 7. Render, check, measure · A set · Never · Deliver

## Goal

A sheet in the line of the glowing gradient posters of Japanese graphic design, in a newer, brighter take: the
light is the whole picture, and one thing it does to the words says the subject. It is judged on a phone beside
the originals it was studied from, where critics ranked first the pieces whose type and light make one idea (a
title set below the horizon with the sun; a sideways numeral and an off-edge sun moving together), and marked ours
down in four ways:

- **Templated.** A piece that rebuilt one known poster's arrangement beat for beat, with every line laid whole and
  crisp over the gradient, was called "a template" on sight.
- **A gradient tool's default.** Level ramps the same at every x, several full-strength stripes, a centred round
  sun, "a stock five-stop sunset ramp", "a stock radial bloom".
- **A software effect on the type.** A glyph faded through a mask, a title run through a transparency ramp, CJK
  tracked apart to fill a height, a title stopping short of the edge: the designer never masks a letter.
- **The wrong voice.** Navy ink, an extended grotesk heavier than the set's, a long dash blown up into a bar, a
  didone at caption size whose hairlines broke on the phone, and a heavy grain that read as a filter.

`<kit>` is the skill's `kit/` folder (`<kit>/README.md` lists every command). This look's own parts are in the
skill's `style/grain-gradient/` folder (`<style>` below): `field.py` (draws the field and its grain as one picture
under the type), `grain.css` (the palette roles and the three type voices), `template/poster.html` and `check.py`
(measures a render against the originals' numbers and prints a PROBLEM line for each outside them). What every
poster in the newer looks shares is in [words-sets-checks.md](words-sets-checks.md); this page points at it where it
applies, and where both give a number, this page's wins.

## Steps

### 1. The facts and the idea

```bash
node <kit>/print.mjs new <dir> --format poster
cp <style>/grain.css <dir>/
cp <style>/template/poster.html <dir>/piece.html
```

Answer "Whose facts" in words-sets-checks.md first. Then write the idea in one line in `<dir>/notes.md`, before
anything else: one thing the light does to the words that says the subject. A word sets below the horizon with
the sun; a date burns through the glow; a name dissolves into fog at one end. Why: the original the critic ranked
first is the one where light and word make one idea; without one, the sheet reads as a gradient with a label.

### 2. The light

Read the subject for its light (the hour, the weather, the room). That gives the field's shape, its value and its
hues:

```
Where does the subject happen?
├── at a sunset, dusk over water, an open horizon   → a sky down to a level horizon, a wide low sun on it (B)
├── in a lit room, on a stage, at a lamp            → a glow from one edge or corner (D)
├── at night, in a dark room or a club              → dark over light, the field bowed between (C)
└── in daylight, a season, no one light             → bowed bands over pale paper (A)
```

- **The picture is only colour.** One soft field covers 47 to 76% of the sheet, with no object, figure,
  photograph, icon or hard shape in it (5 of 5 originals). Why: anything you can name makes it an illustration.
- **One core, once.** The core is a red-orange (OKLCH hue 28 to 34, chroma 0.18 to 0.25) or a magenta (hue 357,
  chroma 0.24): one band, one glow or one sun, never repeated lower down. At most one other hue reaches chroma
  0.14; everything else is soft companions falling into a cool, pale or dark field (4 of 5). Why: two cores, or
  stripes of equal strength, read as a pattern, not as light.
- **Saturated, never bright.** The core sits at lightness 0.47 to 0.64, below the pale colours round it; the
  lightest things are the ground (0.82 to 0.95) or a pale line where two colours meet (5 of 5). Why: a white-hot
  centre turns the field into a lamp, an orb or a lens flare.
- **The light bends.** The field changes across the width as well as down it: bands bow 0.04 to 0.08 of the height
  toward the middle with their sides lighter than their centre, a glow arcs in from an edge, a sun spreads as a wide
  low dome. Never level bands the same at every x; never a step, a stripe, a dither or a spray. One level horizon is
  the only hard edge allowed (5 of 5). Why: a straight ramp is a gradient tool's default; light seen through air
  curves.
- **Hues round the core**, decided by the subject's place and season: red with cyan or azure; magenta with yellow
  and blue; a warm walk from lavender through peach to red; red to tan to teal; orange through red and maroon to
  pink. A sky or a glow walks one way round the warm side. Green and violet appear only inside a blend.
- **Value**, decided by the hour: dark (median lightness 0.48 to 0.62) or bright (0.73 to 0.86).

Write `<dir>/work/field.json` for `field.py` (its first lines explain every key), and draw it:

```bash
python3 -I <style>/field.py <dir>/work/field.json --out <dir>/pic/field.png --preview <dir>/work/field-780.png
```

```json
{"size": [W, H], "paper": "#ECE5E1", "seed": 3,
 "layers": [{"kind": "bands", "from": 0, "to": 0.74, "edge": "soft", "fade": 0.06, "bow": 0.06, "sides": 0.10,
   "stops": [[0, "#F4EEEA"], [0.45, "#E7A97B"], [0.8, "#F23C14"], [1, "#B45170"]]}],
 "grain": {"sigma": 4, "fade": [[0.89, 1], [0.97, 0.15]]}}
```

- Bands: 2 or 3 hues besides the ground, never 4 or more colour stops down the sheet; the field is one light
  event. Stops 0.06 to 0.18 of the height apart, `bow` 0.04 to 0.08 and `sides` 0.06 to 0.14, the core once.
  Bands bow toward the line at `centre`: those above it sag in the middle (a bowl), those below it lift (a dome),
  and one exactly on it stays level, so put `centre` on a hard horizon; keep it at 0.3 or more, or low bands are
  thrown far up. `"seam": 0.10` darkens a red-to-blue blend to plum.
- A sun: a `glow` wide and low (`"r": [0.8, 0.3]` or wider, as shares of the width), its centre on the horizon 0.03
  to 0.08 of the width off the centre line, clipped at the horizon, over a band of the core running the full width.
- A glow from an edge: its centre on or past the edge and off its middle, its radius at least 0.85 of the width,
  ending at opacity 0. Glows blend `"soft"` by default; `"smooth"` shows rings round a ball.
- The grain: one monochrome per-pixel grain (`size` 0) over field and pale ground alike, `sigma` 3 to 5, thinning
  over the last tenth above a pale foot and by itself on near-black, so a dark ground stays nearly clean. Only one
  of the originals is full size, and its grain is heavy and per-pixel; one web copy keeps a faint grain and three
  show none at their size. Heavy grain read as a filter at phone size, and a coarser grain as a mottle, so the
  grain is faint and fine: its range is a judgment from that one file and those critics, not a measure of the set.
- `size` is the canvas in px, `<print-canvas>`'s `w` and `h` (W and H above); every other number is a share of
  them, so the field carries onto any sheet.

Look at the 780 preview: one core, one quiet field, and the light curving.

### 3. The ground and the structure

A calm ground of one near-neutral colour (chroma under 0.05) covers 15 to 23% of the sheet beside the field: warm
pale paper, lavender, grey or near-black (4 of 5). Put its colour in `<print-canvas ground>` and keep
`ground-texture="flat"`: the grain is in the field picture. Why: the field needs somewhere quiet to fade into;
without it the sheet is a wallpaper.

| Ground | `grain.css` | Choose it when |
| --- | --- | --- |
| Warm pale paper | `--paper` `#ECE5E1` | by default |
| Grey paper | `--paper-grey` `#C6C0BB` | a cool field (teal, azure) wants a quieter foot |
| Lavender | `--paper-lavender` `#DBD2E1` | a sky over a horizon, pale at the top |
| Haze | `--haze` `#F4EEEA` | the lightest strip where a fade ends |
| Near-black | `--dark` `#180C0C` | night: a club, a dark room, a late hour |

Where the ground and the field sit is one of four structures. The core, the display element and the facts are
placed by the idea; never rebuild a known poster's whole arrangement.

- **A, field over ground:** the field fills the top 0.6 to 0.8 and fades into a pale ground at the foot.
- **B, ground over a horizon:** a pale ground holds the top 0.15 to 0.25; the field falls from it to a level horizon
  in the lower third, where the core runs the full width; a second band of the field lies below the horizon.
- **C, dark over light:** near-black holds the top or the foot (0.15 to 0.25); between, the field glows, bowed, its
  sides lighter than its centre.
- **D, glow from one edge:** a pale ground as an L along two sides; the glow comes in from the opposite side or
  corner as arcs round a centre at or beyond the edge.

### 4. The type

One display element against small true facts. The largest type is 7 to 23 times the smallest (5 of 5). Its voice
comes from what the subject is called:

```
What is it called?
├── a name or a title       → THE DIDONE: Bodoni Moda 500 (.gg-serif), one line condensed with .gg-cond (--sq 0.72
│                              to 0.86), capitals or title case, cap height 10 to 11% of the width; or one giant
│                              word up to 28% (.gg-giant too), the darkest mark on the sheet
├── a Japanese name         → THE MINCHO: Shippori Mincho 500 (.gg-mincho), 6 to 13% of the width tall
└── a date and an act       → THE GROTESK: Archivo at regular width, weight 200 (.gg-grot), capitals, slashed zeros,
                               stems about 1/10 of the cap height, blocks at 3.2 to 5.1% cap height set flush left,
                               the date said two or three ways, a long dash only as a small join (NIGHT—SET); and
                               one giant numeral 0.25 to 0.35 of the width wide in the same face, cut by an edge
```

- **Plain, neutral ink.** Near-black with chroma under 0.03 (`--ink-warm`, `--ink-grey`), a warm grey (`--ink-pale`)
  or white at 42% over a dark field (`--lift`), so it takes the hue under it; one small line may be a deep shade of
  the colour it sits on. Never navy or a tint of the field, never on a panel, box or pill, never outlined, shadowed
  or glowing (4 of 5). Why: all the colour is in the light; tinted type competes with it.
- **Small facts** are 22 to 32 px on the template's canvas, scaled by the ratio of the widths on another (cap height
  1.2 to 2.0% of the width), in the grotesk's capitals or in the didone with `.gg-small`, which fixes a small
  optical size so its hairlines stay whole on a phone. They are always in capitals, as every original with Latin
  facts sets them (3 of 3), tracked 0.04 to 0.08 em for a row of labels; mixed case at text size reads as a book's
  colophon. *Untested: the tested page set a block in mixed case, its piece was caught for it, and this is the
  recount after that round.* They run to the trim or sit 0 to 0.04 of the width from it (4 of 5). This is smaller
  than words-sets-checks.md's floor, and this page wins: the facts are the record, set small so the field stays
  whole. Generous margins round them (6 to 10% of the width) read as a template.
- **The display element runs to the trim:** cut by one or both edges (3 of 5), or set trim to trim with its ink
  within 0.5% of the width of both sides (1 of 5); never whole between margins (4 of 5: the one exception is a
  small mincho title 0.15 of the width in from both sides). *Untested: the tested page said "runs off a trim or
  fills the measure edge to edge (5 of 5)", its piece set a title whole between the margins and was caught, and
  this is the recount after that round.* Giant type is placed by its box; measure where its ink starts
  (`node <kit>/print.mjs look`) before trusting a margin. `.gg.mid` centres a line wider than the sheet. A mincho
  title is set solid, never tracked apart to fill a height.

### 5. Let the light win

In every piece the light takes at least one piece of type, in one of three ways (4 of 5), while the name, the date
and the place still read at 3:1 or more:

- **The trim:** the display element runs off one or both edges; a row of small capitals may run off both.
- **Its own colour:** a word or line set in a colour of the field (the core, or a deep shade of the band it crosses)
  vanishes where it crosses that colour and returns beyond it. Never a word lying wholly on its own colour.
- **A smear:** a copy of one word smeared sideways as if the camera moved (`.gg-smear`, an SVG blur across only,
  which the template carries), under the word, which stays whole.

The type itself stays whole and opaque: never a transparency ramp, a mask or a fade across letters, and never a word
tracked apart to fill a space. Why: type laid whole and crisp over a gradient reads as a template, and a masked or
faded letter as a software effect; critics caught both. Once or twice a sheet, on purpose; never the facts a reader
needs.

### 6. Words

words-sets-checks.md, "Words", holds for every line. This look's own:

- **The title is the name alone,** at most about 16 characters: a series, a play, a night, an act. Never a tagline.
- **Facts check:** dates whose weekdays fit the year, the venue, the city, a street (4 of 5). Set only the facts
  you have; never invent one to fill a slot.
- **Nothing twice,** except the date in the grotesk voice, which may be said two or three ways (13.03——2027 and
  SATURDAY 13): a club night does.

### 7. Render, check, measure

```bash
node <kit>/print.mjs render <dir> --scale 1 > <dir>/work/render.txt 2>&1
python3 -I <style>/check.py <dir>/out/piece.png --render-log <dir>/work/render.txt
```

1. Fix every `PROBLEM` line from both. The render's `text runs off its canvas` is right for type you cut with the
   trim on purpose; its `type overlaps` compares line boxes, so check the ink by eye. Every `check.py` line is a
   number from the originals or a tell a critic caught: the grade, the core, the ground's share, how much the field
   bends across the width, the ink's chroma, the strong hues, the grain and the type's scale.
2. Walk words-sets-checks.md, "Render and check". In its three-second test on `out/piece-phone.png`, the answers
   are: the light, the name, the date.
3. Look at one crop of the type where it meets the light: the cut, the vanishing or the smear should look meant,
   and the facts should still read.

## A set

Write words-sets-checks.md's table first; its second column here is three things: the structure (A to D), the value
(dark or bright) and the voice (didone, mincho or grotesk). No two sheets share a structure, and at most one sheet
carries a giant numeral. What holds the set together is the grain, the plain ink and the palette roles: keep those
identical. Why: three pieces that each followed one original's layout read as "one template filled three times".

## Never

- **Never a picture in the field:** no photograph, object, figure, icon or generated image. The field is drawn.
- **Never an orb or blob whole inside the sheet,** a centred round sun, or a mesh gradient with a blob in each
  corner. Never a rainbow in spectral order.
- **Never a white-hot centre,** bloom, rays or flare: the core is the most saturated colour, never the lightest.
- **Never airbrush spray, polka dots, naive drawing, cross-stitch or chrome lettering.** The softness is grain and
  blur; each of those is another look.
- **Never a heavy, bold or extended grotesk,** a long dash blown up into a bar, rules, grids or boxes: that is
  neo-Swiss. The grotesk here is light, regular in width and small.
- **Never a mask, fade or transparency ramp across letters,** and never type tinted navy or with the field's tint.
- **Never a designer's, maker's or source's name,** handle, logo or signature on a sheet.

## Deliver

What words-sets-checks.md lists, with the idea in one line (what the light does to the words), the structure and
the core's hue, and `check.py`'s last line.
