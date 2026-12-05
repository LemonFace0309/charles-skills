# Airbrush

The airbrush look: one picture painted with an airbrush in code, a hard cut edge against a soft falloff, in two
paints on white paper, under a tidy grid of small grotesk facts. A poster. Read it whole before making one.

**Contents:** Goal · 1. The facts, then the one thing to paint · 2. The move · 3. Two paints · 4. Paint it ·
5. Set the sheet · 6. Words · 7. Render and check · Never · Deliver

## Goal

A sheet that reads from across a room as a painted picture of ONE thing (an object, a sky, a lit opening, a
numeral) and, from a hand's width, as paint: tone built up in passes, a crisp edge where a mask was cut, a soft
fade inside it, a few droplets where a spray thinned out. Beside it, type set as plainly as a timetable. The paint
is loose and the type is strict; that contrast is the look.

It is judged on a phone beside studios' airbrushed posters, and it fails in four ways:

- **It reads as grain, not paint.** One even grain over every area and the same soft glow under everything. Critics
  called that "a grain preset" and named the sheet "grainy Swiss gradients", which is another look's poster.
- **It has only one kind of edge.** All soft is a blur; all hard is a vector drawing with a tint in it.
- **It is quiet.** Pale paint on a small part of the sheet "glows but is quiet" beside a poster carrying a field of
  hot colour.
- **Its small type is static.** A long directory in small type was "grey static on a phone".

`<kit>` is the skill's `kit/` folder (`<kit>/README.md` lists every command and component). This look's own parts
are in the skill's `style/airbrush/` folder (`<style>` below): `airbrush.py` (the paint; the top of the file lists
every call), `air.css` (the type and the paint layer), `template/poster.html` (the sheet's parts, unplaced) and
`template/paint.py` (a worked still life that uses every call once). What every poster shares (whose facts, a set,
the render's checks, what to deliver) is in [words-sets-checks.md](words-sets-checks.md).

## Steps

### 1. The facts, then the one thing to paint

Start the piece and a notes file before any paint:

```bash
node <kit>/print.mjs new <dir> --format poster
cp <style>/airbrush.py <style>/air.css <dir>/
cp <style>/template/poster.html <dir>/piece.html
cp <style>/template/paint.py <dir>/paint.py
```

Walk words-sets-checks.md, "Whose facts", first. Then in `<dir>/notes.md` write every fact the sheet must carry
(what, when, where, how many, the price), each with where it came from, and three candidates for the picture, each *one thing* + *why only this subject would paint
it*. These questions produce them:

- What does the subject put in a hand? (A potters' market: a glazed vase.)
- What does its light do? (A lake bath open from sunrise to sunset: the sun's whole day. A night of open studios:
  a door left open.)
- Which of its numbers is the news? (A tenth year: a 10 sprayed through a stencil.)

Keep the one a phone would show as a single shape with a shine or a glow on it. Why: the airbrush's whole subject
is light on a surface. A scene of several small things gives it no surface to grade, and at phone size it is
clutter with a tint.

### 2. The move

The airbrush has a canon. Choose the ONE move the thing asks for:

```
What is the one thing?
├── an object with a skin that shines (glazed, lacquered, glass, fruit, a ball)
│        → STILL LIFE: the object through one cut mask, graded in both paints, its shadow side sprayed down in
│          black, a sheen in white (on a skin that mirrors, a window reflected crisp too), light bounced into
│          the shadow side, a cast shadow sprayed freehand on a floor swept in the lead paint
├── light in a sky or on water (a sun, a moon, a day, weather)
│        → SKY: discs through a circle cutter, each dense on the side facing the light's centre and thinning to
│          bare paper on the other, over a taped horizon (one ruled hard edge), a halo round each, water or ground
│          below graded toward the viewer, glints laid in tapered passes
├── light out of an opening (a door, a window, a stage, a screen)
│        → LIGHT IN THE DARK: the sheet sprayed dark in the second paint and black, the opening masked so it stays
│          bare paper, the light falling out of it as one hard-edged shape that fades toward the viewer
└── a number or a short word that is the news (a date, an edition, an age)
         → STENCIL: the figures through a cut mask, 60% of the sheet's width or more, graded from one paint into
           the other inside the cut, one freehand glow behind them
```

- **The reflected window is for a skin that mirrors in life:** lacquer, enamel, glass, a wet fruit, a ball. A
  thing whose point is the hand that made it (a thrown pot, a loaf, a carved spoon) stops at the sheen: no window,
  its surface graded in broad passes. Why: the window says factory-new, and on a potter's vase it was called "a
  glossy CG vase" whose "plastic shine fights a handmade ceramics market".
- **Every picture has both edges:** one cut edge a phone can show, and one freehand coat with no edge at all. Why:
  the hard edge against the soft gradient is the airbrush's signature, and the one thing a blur filter or a vector
  gradient cannot give. Critics ranked a set at the top for craft on this alone: "all three posters use airbrush
  logic".
- **The picture covers 40 to 75% of the sheet,** standing on the foot or cut by an edge. Why: smaller, its edges
  are a pixel wide on a phone and only the tint is left.
- **Three to five discs in a SKY, never a row of equal ones.** Give each its own size and density (the highest the
  densest). Why: seven equal suns on an arc read as "a Ferris wheel" before they read as a day.

### 3. Two paints

```
Does the subject own a colour (a glaze, a club's shirt, a season's fruit, the venue's sign)?
├── Yes → the row below that holds it, or the row nearest to it
└── No  → the row whose "Suits" names the subject's world; when none does, or another sheet of this job has
          taken it, the first row no other sheet uses
```

| Pair | Lead | Second | Where they overlap | Suits |
| --- | --- | --- | --- | --- |
| Hot pink and cobalt | `#ff3f8f` oklch(0.68 0.23 1) | `#143dda` oklch(0.46 0.24 265) | violet | night, music, fashion, glaze |
| Acid green and cobalt | `#00de68` oklch(0.79 0.22 150) | `#143dda` | teal | water, glass, night air, machines |
| Tangerine and hot pink | `#ff7a1a` oklch(0.72 0.19 49) | `#ff3f8f` | coral | heat, summer, food, an evening sky |

With them: black `#141414` for type, and inside a cut mask for a form's shadow side and the contact shadow under
it; white `#fbfaf6`, sprayed last, for highlights; paper `#f6f5f1`.

- **Two paints, never a third.** Their mixture where one is sprayed lightly over the other is the third colour.
- **The lead lies at full strength (a density of 1.5 or more) over a third of the sheet or more:** the sweep, the
  sky or the figures. Why: this is what "quiet" was missing; a poster of pale glows lost the thumb to one field of
  hot pink.
- **A pair sits within 150 degrees of hue** (the rows are 48 to 115 apart). Why: paints mix by coverage, and a
  complementary pair mixes to grey mud wherever one is sprayed over the other.
- **Black never lies on bare paper as a cloud.** It goes inside a cut mask (a shadow side) and tight under a foot
  (a contact shadow), nowhere else. Why: thinned over white paper black is grey, the one colour this look has no
  use for.
- **No haze along a horizon.** Light in a sky is the halo round a disc. Why: a thin speckled band of paint lying on
  a horizon was read as "smog".
- **Type on paint:** black on pink, green and tangerine at full strength; paper white on cobalt deepened with
  black; nothing where a coat is fading from one to the other. Why: type across a fade is dark on one half and
  lost on the other.

### 4. Paint it

Write the picture in `<dir>/paint.py`, starting from the worked still life. The sheet is painted at twice its size,
2480 x 3508, and every length in the script is in those pixels. Coats go on in a painter's order:

| Move | Coats, in order |
| --- | --- |
| STILL LIFE | the floor's sweep (`coat`) · the cast shadow, then a tight contact shadow (`glow`) · the object through one mask from `revolve`: lead paint, second paint, shadow side in black, bounced light, sheen in white (`frisket`) · on a skin that mirrors (step 2), the reflected window through its own cut mask, white · the mouth or the lid |
| SKY | a halo round each disc (`glow` with `inner=1`) · each disc (`frisket`, its density graded across it with `smooth`) · everything under the horizon (`frisket` on `Y > horizon`, deepening toward the foot) · glints (`line` with `taper`) |
| LIGHT IN THE DARK | the wall, over everything but the opening (`frisket` on 1 minus the opening's mask): second paint, then black in uneven passes · light hanging round the frame (`glow`, `inner=1`, lead paint) · the light on the floor (`frisket` on a `poly`, dense at the threshold and fading toward the foot; white over its first tenth) · what stands in the opening, through its own mask |
| STENCIL | one glow behind (lead paint) · the figures (`cut` of `text`): lead paint graded from the top, second paint rising from the foot · a white sheen along their upper edges |

```bash
node <kit>/print.mjs fonts mona-sans        # only for a STENCIL: ab.text reads the face from the kit's cache
uv run <dir>/paint.py                       # 15 to 60 s; writes <dir>/pic/paint.png, transparent where nothing was sprayed
```

- **Cut a mask once.** `m = ab.cut(mask)`, then every coat through it takes `wander=0`. Why: a new cut for each
  coat moves the edge a pixel each time, and the object grows a fringe of its own colours.
- **`revolve` makes turned things only** (a vase, a bell, a ball). The part that names the object and is not turned
  (a handle, a lever, a spout, a stalk) is its own cut mask, an `ab.poly` or an `ab.disc`, painted after the body
  with the same coats: paint, shadow side, sheen. Why: a bicycle bell without its thumb lever was read as a cloche.
- **Grain is the paint's own, and spatter lives only at a fringe.** Freehand coats (a sweep, a halo) take
  `spatter` 0.002 to 0.004; every coat inside a cut mask and every highlight takes `spatter=0`. Nothing else adds
  grain: no `<print-grain>` on the sheet, no noise over a coat. Why: "one coarse noise grain sits everywhere, where
  real airbrush gives smooth gradients and fine spatter".
- **No soft coat repeats.** One sweep and one cast shadow to a picture; where a SKY gives each disc a halo, each
  halo has its own width and strength. Why: "the same speckled glow fades out the same way" under three things was
  the first fault critics named.
- **Everything in the picture is sprayed.** A glint, a ripple or a path is `ab.line` with `taper`, never a drawn
  stroke, an SVG or a CSS shape laid over the paint. Why: glints drawn as flat strokes were "the only marks left
  unsprayed", and they turned the paint round them into a backdrop.
- **A graded coat runs out to bare paper or into the other paint** across a fifth of the form or more. Why: a tint
  held flat inside a cut edge is a vector fill.
- **A form needs four coats to be an object:** the shadow side in black (`(1 - f.lam) ** 1.7`), a strip left light
  at the far rim with the lead paint bounced into it, one sheen (`f.spec ** 14`) and one reflection cut as its own
  mask, crisp toward the light and thinning toward the middle. Why: without them a graded silhouette is all that
  is left, and that is the gradient poster again.
- **Paint at the full size, always.** Droplets are a fixed size in pixels, so a smaller test sheet shows them four
  times coarser than they are and tells you nothing about the grain.
- **Look at the paint before any type.** `paint.py` also writes `pic/paint-look.jpg`, the paint on paper at 620 px
  wide: name the thing in one second, then point to its cut edge and to its soft one. Then enlarge a region of
  `pic/paint.png` (`node <kit>/print.mjs look <dir>/pic/paint.png --box x,y,w,h`): droplets show at fringes and
  nowhere else. If any of these fails, repaint; type will not fix it.

### 5. Set the sheet

The sheet is 1240 x 1754, an A-series sheet (`--w: 1240` in `air.css`; every size follows it). The paint is the
whole-sheet picture `pic/paint.png`, the template's `img.paint`; it is opaque over what comes before it in the page.
Keep its `data-bleed`: it tells the render this picture is a coat that runs off the sheet, so an edge crossing a
fade is not reported as a subject cut by its frame.

**a. The headline's form, from what must be read first:**

```
What must be read first?
├── what it is, in one or two words of nine letters or fewer   → BLACK: .black (weight 880, width 88%, 16.6% of the
│                                                                 sheet's width), two lines at most, on bare paper
└── a longer name, or the name and the date weigh the same     → CAPS: .caps (weight 520, 5.3% of the width) as a
                                                                  frame: what it is top left, when top right
```

A BLACK line is placed by its ink with the kit's fitter (`class="fit"`, `data-x` the margin, `data-y` its cap
top, `data-size`; the second line's `data-y` is the first's plus 0.84 of the size). Why: at 206 px a letter's side
bearing is 6 px or more, and a headline set by its box misses the margin every other block keeps.

**b. One margin, four columns.** `--m` is 3.7% of the width (46 px) on all four sides; the columns have 20 px
gutters. Cap tops sit on the top margin, and every block starts on the margin or on a column line. Blocks in a row
share a baseline. `air.css` trims each `.caps`, `.key` and `.small` block to its ink, so a block's `top` is its
first line's cap top and its `bottom` is its last line's baseline: `top: 46px` or `bottom: 46px` sets it on the
margin, and two blocks with one `bottom` share a baseline. Why: placed by their line boxes, a foot block stood
52 px off the trim beside 46 px sides.

**c. Facts in two sizes and no third:** `.key` (3.4% of the width, bold caps) for what a viewer acts on (when,
where, how much); `.small` (2.4%, sentence case) for everything else. Four blocks at most, one to four lines each.
`.num` (tabular figures) goes only on a column of figures that stack, such as a table of times; a date or an hour
in a line keeps the face's own figures. Why: this face's tabular zero is slashed, and "10:00–18:00" in bold
capitals came out reading as code.

- **A fact is never under paint.** Type on bare paper comes before the paint in the page; every fact that sits on
  paint comes after it. Why: paint is opaque, so a date under a glow is a date half gone.
- **Nothing is set under 2.4% of the width** (30 px here), and a list is six lines at most: this look has no
  furniture size. Why: its type is a timetable's, all of it meant to be read, and a directory of 41 studios set
  smaller was the "grey static".

**d. Nothing else goes on.** No rule, mark, ornament, barcode, second picture or grain layer: the canvas is
`ground="#f6f5f1" ground-texture="paper"` with the type, the paint, and the facts that sit on it. Why: the look is
two things side by side, loose paint and strict type; a third thing has to be explained by neither.

### 6. Words

[words-sets-checks.md](words-sets-checks.md) decides whose facts these are and how a headline is worded. This
look adds:

- 15 to 40 words on the sheet.
- A figure the picture acts out is computed, with its working in notes.md: a sheet that paints a day's arc prints
  sunrise and sunset for that place and date.
- The picture is not captioned. Nothing on the sheet names the painted thing or the move.

### 7. Render and check

```bash
node <kit>/print.mjs render <dir>          # out/piece.png, out/piece-phone.png, check and PROBLEM lines
```

Walk words-sets-checks.md's checks, then this look's own:

1. On `out/piece-phone.png`: name the painted thing, then find its cut edge and its soft one. If the picture reads
   as "a gradient", it has no cut edge at that size: enlarge it, or cut a second shape (a reflection, a horizon).
2. At full size: droplets at fringes only; no tint held flat; each cut edge crisp with a faint mist outside it; no
   type across a fade.
3. The render's lines about type sitting on the picture are expected for facts printed over paint: check each by
   eye for contrast, and move nothing because of the line alone.

**A set:** in words-sets-checks.md's table the second column is the move from step 2, and no two sheets share one.
Two sheets share at most one paint, and never the same soft coat. Why: three sheets that each put one hard shape
over one green glow were "one treatment used three times".

## Never

- **Never a sheet that is only graded colour:** bands, columns or one field of gradient under a headline, with no
  shape cut by a mask. Why: with no cut edge there is no airbrush on the sheet, only its grain.
- **Never spray-can marks:** drips, runs, spits, coarse speckle, a fat fuzzy line. Why: an airbrush never lays
  enough paint to run; those say graffiti.
- **Never blur, a CSS gradient or a vector fill standing in for a coat,** and never an image model for the paint.
  Every coat goes through `airbrush.py`.
- **Never a mirror.** A sheen and one reflected window on paint, never liquid metal, chrome letters or a
  mirror-bright surface. Why: mirror metal reflects a whole world and is a different material; here the subject is
  paint.
- **Never a photograph, a found picture or a generated one.** The picture is painted here, from the subject's own
  thing.
- **Never a third paint, a grain layer, or a fact under paint.**

## Deliver

Everything words-sets-checks.md lists, plus `paint.py` (so the picture can be sprayed again), and the move and
the pair in the line that delivers the piece.
